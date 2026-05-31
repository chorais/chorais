"""Integration tests for X.7.8 matrix runner diagnostics surfaces."""

from __future__ import annotations

from chorais.execution.registry_contract_matrix_runner import (
    assemble_canonical_conformance_report,
    evaluate_canonical_conformance_hash,
    evaluate_canonical_conformance_hash_gate,
    emit_matrix_diagnostics,
    run_contract_matrix,
    validate_canonical_conformance_report_integrity,
)


def test_emit_matrix_diagnostics_attaches_to_scena_and_runtime_logs() -> None:
    result = run_contract_matrix()
    summary = result["summary"]

    scena_log: dict[str, object] = {"matrix_diagnostics": [], "governance_diagnostics": []}
    runtime_log: dict[str, object] = {"matrix_diagnostics": [], "governance_diagnostics": []}

    diagnostics = emit_matrix_diagnostics(
        summary,
        scena_log=scena_log,
        runtime_governance_log=runtime_log,
    )

    assert diagnostics
    assert len(scena_log["matrix_diagnostics"]) == len(diagnostics)
    assert len(runtime_log["governance_diagnostics"]) == len(diagnostics)


def test_summary_metadata_rollup_contains_required_domains() -> None:
    result = run_contract_matrix()
    metadata = result["summary"]["metadata"]

    assert set(metadata.keys()) == {
        "compatibility",
        "federation",
        "governance",
        "precedence",
        "provenance",
        "security",
        "shim",
    }


def test_bindings_include_file_and_function_mappings() -> None:
    result = run_contract_matrix()
    bindings = result["bindings"]

    x69 = bindings["X.6.9"]
    assert x69
    assert x69[0]["test_files"]
    assert isinstance(x69[0]["test_functions"], list)


def test_canonical_conformance_hash_is_present_and_authoritative() -> None:
    summary = run_contract_matrix()["summary"]

    assert summary["canonical_conformance_hash_present"] is True
    assert summary["canonical_conformance_hash_status"] == "pass"
    assert summary["hash"] == "102a06188a0111241394bc2d48d9cb29ed3bdfca39a61967037fe1abe905c566"
    assert summary["canonical_conformance_hash"]["conformance_hash"] == "4253aa8c08db15ea315fb522346d292bc60b045aae665145eb2e57a7608344e9"


def test_canonical_conformance_hash_is_deterministic_across_runs() -> None:
    a = run_contract_matrix()["summary"]["canonical_conformance_hash"]["conformance_hash"]
    b = run_contract_matrix()["summary"]["canonical_conformance_hash"]["conformance_hash"]
    c = run_contract_matrix()["summary"]["canonical_conformance_hash"]["conformance_hash"]

    assert a == b == c


def test_canonical_conformance_hash_gate_is_present_and_authoritative() -> None:
    summary = run_contract_matrix()["summary"]

    gate = dict(summary["canonical_conformance_hash_gate"])
    assert summary["canonical_conformance_hash_gate_status"] == "pass"
    assert summary["canonical_conformance_hash_gate_hash_present"] is True
    assert gate["status"] == summary["canonical_conformance_hash_gate_status"]
    assert bool(gate["gate_hash"]) is True


def test_canonical_conformance_hash_gate_is_deterministic_across_runs() -> None:
    a = run_contract_matrix()["summary"]["canonical_conformance_hash_gate"]["gate_hash"]
    b = run_contract_matrix()["summary"]["canonical_conformance_hash_gate"]["gate_hash"]
    c = run_contract_matrix()["summary"]["canonical_conformance_hash_gate"]["gate_hash"]

    assert a == b == c


def test_canonical_conformance_report_assembly_is_present_and_authoritative() -> None:
    summary = run_contract_matrix()["summary"]

    report = assemble_canonical_conformance_report(summary=summary)
    payload = report.render_structured_report()

    assert payload["section"] == "Canonical Conformance Report"
    assert payload["governance_schema_version"] == "chorais-governance:1.0.0"
    assert payload["status"] == "pass"
    assert payload["unified_canonical_conformance_hash"]["conformance_hash"] == summary["canonical_conformance_hash"]["conformance_hash"]
    assert payload["canonical_conformance_hash_gate"]["status"] == summary["canonical_conformance_hash_gate_status"]


def test_canonical_conformance_report_assembly_is_deterministic_across_runs() -> None:
    summary = run_contract_matrix()["summary"]

    a = assemble_canonical_conformance_report(summary=summary)
    b = assemble_canonical_conformance_report(summary=summary)

    assert a.render_structured_report() == b.render_structured_report()
    assert a.render_text_report() == b.render_text_report()


def test_canonical_conformance_report_validation_routine_is_present_and_passes() -> None:
    summary = run_contract_matrix()["summary"]
    report = assemble_canonical_conformance_report(summary=summary).render_structured_report()

    validation = validate_canonical_conformance_report_integrity(report)
    assert validation["validation_status"] == "pass"
    assert validation["governance_schema_version_present"] is True
    assert validation["report_valid"] is True
    assert validation["governance_convergence_binding_complete"] is True


def test_canonical_conformance_report_validation_output_is_deterministic() -> None:
    summary = run_contract_matrix()["summary"]
    report = assemble_canonical_conformance_report(summary=summary).render_structured_report()

    a = validate_canonical_conformance_report_integrity(report)
    b = validate_canonical_conformance_report_integrity(report)

    assert a == b


def test_canonical_conformance_hash_negative_path_classifies_divergence() -> None:
    result = run_contract_matrix()
    summary = result["summary"]

    broken_replay = dict(summary["replay_canonicalization"])
    broken_replay["replay_canonicalization_hash"] = ""
    broken_replay["status"] = "fail"

    evaluated = evaluate_canonical_conformance_hash(
        x8131_structural_determinism=summary["x8131_structural_determinism"],
        x8132_behavioral_matrix=summary["x8132_behavioral_matrix"],
        replay_canonicalization=broken_replay,
        replay_conformance_gate=summary["replay_conformance_gate"],
        golden_regeneration_canonicalization=summary["golden_regeneration_canonicalization"],
        golden_regeneration_conformance_gate=summary["golden_regeneration_conformance_gate"],
    )

    assert evaluated.status == "fail"
    rendered = [item.canonical_payload() for item in evaluated.failures]
    assert any(item["divergence_classification"] == "stage_status_failure" for item in rendered)
    assert any(item["divergence_classification"] == "missing_required_field" for item in rendered)


def test_canonical_conformance_report_negative_path_classifies_divergence() -> None:
    summary = run_contract_matrix()["summary"]
    broken_summary = dict(summary)

    canonical = dict(summary["canonical_conformance_hash"])
    payload = dict(canonical["payload"])
    stage_statuses = dict(payload["stage_statuses"])
    stage_statuses["x8133"] = "fail"
    payload["stage_statuses"] = stage_statuses
    failures = list(canonical.get("failures") or [])
    failures.append(
        {
            "phase": "x8133",
            "aspect": "replay_canonicalization_hash",
            "divergence_classification": "missing_required_field",
        }
    )
    canonical["status"] = "fail"
    canonical["payload"] = payload
    canonical["failures"] = failures
    broken_summary["canonical_conformance_hash"] = canonical

    gate = dict(summary["canonical_conformance_hash_gate"])
    gate["status"] = "fail"
    gate["failures"] = [
        {
            "phase": "conformance_gate",
            "aspect": "replay",
            "divergence_classification": "gate_status_failure",
        }
    ]
    broken_summary["canonical_conformance_hash_gate"] = gate

    report = assemble_canonical_conformance_report(summary=broken_summary)
    rendered = report.render_structured_report()
    integrity = dict(rendered["conformance_integrity_summary"])

    assert rendered["status"] == "fail"
    assert integrity["all_stages_passed"] is False
    assert integrity["all_gates_passed"] is False
    assert "replay_canonicalization_hash" in rendered["divergence_aspects"]
    assert "replay" in rendered["divergence_aspects"]


def test_canonical_conformance_report_validation_negative_path_missing_sections() -> None:
    summary = run_contract_matrix()["summary"]
    report = assemble_canonical_conformance_report(summary=summary).render_structured_report()
    broken = dict(report)
    broken.pop("continuity_matrix_summaries", None)

    validation = validate_canonical_conformance_report_integrity(broken)
    assert validation["validation_status"] == "fail"
    assert validation["required_sections_present"] is False
    assert "continuity_matrix_summaries" in validation["missing_sections"]


def test_canonical_conformance_report_validation_negative_path_missing_fingerprint() -> None:
    summary = run_contract_matrix()["summary"]
    report = assemble_canonical_conformance_report(summary=summary).render_structured_report()
    broken = dict(report)
    fingerprints = dict(broken["determinism_fingerprints"])
    replay = dict(fingerprints["replay_determinism"])
    replay["fingerprint_present"] = False
    fingerprints["replay_determinism"] = replay
    broken["determinism_fingerprints"] = fingerprints

    validation = validate_canonical_conformance_report_integrity(broken)
    assert validation["validation_status"] == "fail"
    assert validation["determinism_fingerprints_complete"] is False
    assert validation["report_valid"] is False


def test_canonical_conformance_hash_gate_negative_path_classifies_divergence() -> None:
    summary = run_contract_matrix()["summary"]
    payload = dict(summary["canonical_conformance_hash"]["payload"])
    stages = dict(payload["canonicalization_stages"])
    gates = dict(payload["conformance_gates"])

    stage_statuses = dict(payload["stage_statuses"])
    stage_statuses["x8133"] = "fail"
    conformance_gate_statuses = dict(payload["gate_statuses"])
    conformance_gate_statuses["replay"] = "fail"

    determinism = dict(payload["determinism_fingerprints"])
    replay_determinism = dict(determinism.get("replay_determinism") or {})
    replay_determinism["fingerprint_present"] = False
    determinism["replay_determinism"] = replay_determinism

    continuity = dict(payload["continuity_matrices"])
    governance_security = dict(payload["governance_security_enforcement"])

    evaluated = evaluate_canonical_conformance_hash_gate(
        structural_presence_fields=dict(stages["structural_determinism"].get("structural_presence_fields") or {}),
        canonicalization_stage_statuses=stage_statuses,
        conformance_gate_statuses=conformance_gate_statuses,
        determinism_fingerprints=determinism,
        continuity_matrices=continuity,
        governance_security_enforcement=governance_security,
        divergence_aspects=["replay_canonicalization_hash"],
    )

    assert evaluated.status == "fail"
    rendered = [item.canonical_payload() for item in evaluated.failures]
    assert any(item["divergence_classification"] == "stage_status_failure" for item in rendered)
    assert any(item["divergence_classification"] == "gate_status_failure" for item in rendered)
    assert any(item["divergence_classification"] == "determinism_fingerprint_missing" for item in rendered)
