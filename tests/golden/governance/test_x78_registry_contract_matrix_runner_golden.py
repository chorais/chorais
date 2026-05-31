"""Golden tests for X.7.8 matrix runner summary/hash/diagnostics determinism."""

from __future__ import annotations

import json

from chorais.execution.registry_contract_matrix_runner import (
    evaluate_canonical_conformance_hash,
    emit_matrix_diagnostics,
    run_contract_matrix,
)
from chorais.runtime.replay_contract import canonical_hash


def test_golden_summary_shape_and_contract_order() -> None:
    result = run_contract_matrix()
    summary = result["summary"]

    assert list(summary["contracts"].keys()) == [
        "X.6.0",
        "X.6.1",
        "X.6.2",
        "X.6.3",
        "X.6.4",
        "X.6.5",
        "X.6.6",
        "X.6.7",
        "X.6.8",
        "X.6.9",
    ]
    assert set(summary.keys()) == {
        "contracts",
        "metadata",
        "drift_totals",
        "x8131_structural_determinism",
        "x8132_behavioral_matrix",
        "replay_canonicalization",
        "replay_conformance_gate",
        "golden_regeneration_canonicalization",
        "golden_regeneration_conformance_gate",
        "golden_regeneration_hash_present",
        "golden_regeneration_status",
        "golden_regeneration_gate_status",
        "golden_regeneration_gate_hash_present",
        "canonical_conformance_hash",
        "canonical_conformance_hash_status",
        "canonical_conformance_hash_present",
        "canonical_conformance_hash_gate",
        "canonical_conformance_hash_gate_status",
        "canonical_conformance_hash_gate_hash_present",
        "hash",
    }


def test_golden_hash_is_reproducible() -> None:
    a = run_contract_matrix()["summary"]["hash"]
    b = run_contract_matrix()["summary"]["hash"]
    c = run_contract_matrix()["summary"]["hash"]

    assert a == b == c


def test_golden_diagnostics_are_deterministic() -> None:
    summary = run_contract_matrix()["summary"]
    diagnostics = emit_matrix_diagnostics(summary)

    rendered = json.dumps(diagnostics, sort_keys=True, separators=(",", ":"))
    rendered2 = json.dumps(emit_matrix_diagnostics(summary), sort_keys=True, separators=(",", ":"))
    assert rendered == rendered2

    # Stable prefix assertion for first ordered diagnostic.
    assert diagnostics[0]["category"] == "contract_matrix"
    assert diagnostics[0]["entry_name"] == "X.6.0"


def test_replay_conformance_gate_hash_contributes_to_summary_hash() -> None:
    summary = run_contract_matrix()["summary"]
    expected_hash = str(summary["canonical_conformance_hash"]["conformance_hash"])

    without_gate = dict(summary["replay_conformance_gate"])
    without_gate["gate_hash"] = ""
    evaluated = evaluate_canonical_conformance_hash(
        x8131_structural_determinism=summary["x8131_structural_determinism"],
        x8132_behavioral_matrix=summary["x8132_behavioral_matrix"],
        replay_canonicalization=summary["replay_canonicalization"],
        replay_conformance_gate=without_gate,
        golden_regeneration_canonicalization=summary["golden_regeneration_canonicalization"],
        golden_regeneration_conformance_gate=summary["golden_regeneration_conformance_gate"],
    )
    assert evaluated.conformance_hash != expected_hash


def test_golden_regeneration_canonicalization_hash_contributes_to_summary_hash() -> None:
    summary = run_contract_matrix()["summary"]
    expected_hash = str(summary["canonical_conformance_hash"]["conformance_hash"])

    without_stage = dict(summary["golden_regeneration_canonicalization"])
    without_stage["golden_regeneration_hash"] = ""
    evaluated = evaluate_canonical_conformance_hash(
        x8131_structural_determinism=summary["x8131_structural_determinism"],
        x8132_behavioral_matrix=summary["x8132_behavioral_matrix"],
        replay_canonicalization=summary["replay_canonicalization"],
        replay_conformance_gate=summary["replay_conformance_gate"],
        golden_regeneration_canonicalization=without_stage,
        golden_regeneration_conformance_gate=summary["golden_regeneration_conformance_gate"],
    )
    assert evaluated.conformance_hash != expected_hash


def test_golden_binding_contributes_to_summary_hash() -> None:
    summary = run_contract_matrix()["summary"]
    expected_hash = str(summary["canonical_conformance_hash"]["conformance_hash"])

    stage = dict(summary.get("golden_regeneration_canonicalization") or {})
    stage.pop("replay_binding", None)
    stage.pop("governance_binding", None)
    stage.pop("behavioral_binding", None)
    evaluated = evaluate_canonical_conformance_hash(
        x8131_structural_determinism=summary["x8131_structural_determinism"],
        x8132_behavioral_matrix=summary["x8132_behavioral_matrix"],
        replay_canonicalization=summary["replay_canonicalization"],
        replay_conformance_gate=summary["replay_conformance_gate"],
        golden_regeneration_canonicalization=stage,
        golden_regeneration_conformance_gate=summary["golden_regeneration_conformance_gate"],
    )
    assert evaluated.conformance_hash != expected_hash


def test_golden_regeneration_conformance_gate_contributes_to_summary_hash() -> None:
    summary = run_contract_matrix()["summary"]
    expected_hash = str(summary["canonical_conformance_hash"]["conformance_hash"])

    without_gate = dict(summary["golden_regeneration_conformance_gate"])
    without_gate["gate_hash"] = ""
    evaluated = evaluate_canonical_conformance_hash(
        x8131_structural_determinism=summary["x8131_structural_determinism"],
        x8132_behavioral_matrix=summary["x8132_behavioral_matrix"],
        replay_canonicalization=summary["replay_canonicalization"],
        replay_conformance_gate=summary["replay_conformance_gate"],
        golden_regeneration_canonicalization=summary["golden_regeneration_canonicalization"],
        golden_regeneration_conformance_gate=without_gate,
    )
    assert evaluated.conformance_hash != expected_hash


def test_unified_canonical_conformance_hash_contributes_to_summary_hash() -> None:
    summary = run_contract_matrix()["summary"]
    expected_hash = str(summary["canonical_conformance_hash"]["conformance_hash"])
    canonical_payload = dict(summary["canonical_conformance_hash"])

    assert canonical_payload["conformance_hash"] == expected_hash

    without_stage = dict(summary["replay_canonicalization"])
    without_stage["replay_canonicalization_hash"] = ""
    stage_eval = evaluate_canonical_conformance_hash(
        x8131_structural_determinism=summary["x8131_structural_determinism"],
        x8132_behavioral_matrix=summary["x8132_behavioral_matrix"],
        replay_canonicalization=without_stage,
        replay_conformance_gate=summary["replay_conformance_gate"],
        golden_regeneration_canonicalization=summary["golden_regeneration_canonicalization"],
        golden_regeneration_conformance_gate=summary["golden_regeneration_conformance_gate"],
    )
    assert stage_eval.conformance_hash != expected_hash

    without_gate = dict(summary["replay_conformance_gate"])
    without_gate["gate_status"] = "fail"
    gate_eval = evaluate_canonical_conformance_hash(
        x8131_structural_determinism=summary["x8131_structural_determinism"],
        x8132_behavioral_matrix=summary["x8132_behavioral_matrix"],
        replay_canonicalization=summary["replay_canonicalization"],
        replay_conformance_gate=without_gate,
        golden_regeneration_canonicalization=summary["golden_regeneration_canonicalization"],
        golden_regeneration_conformance_gate=summary["golden_regeneration_conformance_gate"],
    )
    assert gate_eval.conformance_hash != expected_hash


def test_canonical_conformance_hash_gate_payload_contributes_to_unified_hash() -> None:
    summary = run_contract_matrix()["summary"]
    unified_payload = dict(summary["canonical_conformance_hash"]["payload"])
    expected_hash = str(summary["canonical_conformance_hash"]["conformance_hash"])

    without_gate_payload = dict(unified_payload)
    without_gate_payload.pop("canonical_conformance_hash_gate", None)

    assert canonical_hash(without_gate_payload) != expected_hash
