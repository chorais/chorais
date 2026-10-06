"""Batch I — Phase I.5: Runtime CLI Integration tests.

Verifies the runtime CLI layer: the full pipeline (hydrate → envelope → validate →
diagnostics), replay eligibility, drift detection, replay contract integration,
replay-golden validation, deterministic output, and assembly handling.
"""

import json

import pytest

from chorais.cli.runtime_cli import (
    ReplayEligibilityError,
    RuntimeCliError,
    build_debug_output,
    build_governance_output,
    build_replay_contract,
    build_runtime_cli_output,
    build_trace_output,
    canonical_sha256,
    format_output,
    load_effective_ir,
    replay_eligibility_check,
    replay_golden_validate,
    run_drift_detection,
    run_runtime_pipeline,
)


TEST_CHORD = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > Flow@1.0 {
  run { chorus: Suite@1.0 }
  uses {
    persona Analyst@1.0 as analyst
  }
  providers {
    llm: { provider: "openai-gpt4" }
    search: { provider: "google" }
  }
  safety {
    guard: {
      pipeline: "default"
    }
  }
  resources {
    compute {
      cores: 4
    }
  }
  stage Start {
    tool greet_user(text: "hello", provider_id: "llm")
    goto End
  }
  stage End {}
}
"""


@pytest.fixture(scope="module")
def chord_path(tmp_path_factory) -> str:
    path = tmp_path_factory.mktemp("cli") / "flow.chord"
    path.write_text(TEST_CHORD, encoding="utf-8")
    return str(path)


@pytest.fixture(scope="module")
def new_envelope(chord_path) -> dict:
    output = build_runtime_cli_output(
        chord_path,
        mode="new",
        run_id="run-001",
        timestamp="t0",
    )
    return output["envelope"]


# ---------------------------------------------------------------------------
# Pipeline
# ---------------------------------------------------------------------------

def test_pipeline_new_execution(chord_path):
    result = run_runtime_pipeline(chord_path, mode="new", run_id="run-001", timestamp="t0")
    envelope = result["execution_envelope"]
    assert envelope.execution_mode == "new"
    assert envelope.scena_id == "Flow@1.0"
    assert result["validation_report"].is_valid is True
    assert result["validation_report"].status == "pass"
    assert len(result["diagnostics_bundle"].hydration_events) > 0
    assert len(result["diagnostics_bundle"].validation_events) > 0


def test_pipeline_replay_preserves_identity(chord_path, new_envelope):
    import tempfile
    import os

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        json.dump(new_envelope, f, sort_keys=True)
        env_path = f.name
    try:
        result = run_runtime_pipeline(
            chord_path,
            mode="replay",
            envelope_in=env_path,
            timestamp="t0",
        )
        envelope = result["execution_envelope"]
        assert envelope.execution_mode == "replay"
        # Replay MUST reuse identity and determinism metadata.
        assert envelope.envelope_id == new_envelope["envelope_id"]
        assert envelope.envelope_determinism_hash == new_envelope["envelope_determinism_hash"]
        assert result["validation_report"].is_valid is True
    finally:
        os.unlink(env_path)


def test_pipeline_replay_requires_envelope_in(chord_path):
    with pytest.raises(RuntimeCliError):
        run_runtime_pipeline(chord_path, mode="replay", timestamp="t0")


def test_load_effective_ir(chord_path):
    effective_ir = load_effective_ir(chord_path)
    assert effective_ir.name == "Flow"
    assert effective_ir.version == "1.0"


def test_load_effective_ir_missing_file():
    with pytest.raises(RuntimeCliError):
        load_effective_ir("/nonexistent/file.chord")


# ---------------------------------------------------------------------------
# Replay Eligibility Check
# ---------------------------------------------------------------------------

def test_eligibility_accepts_valid_envelope(new_envelope):
    result = replay_eligibility_check(new_envelope)
    assert result["eligible"] is True
    assert result["reasons"] == []
    assert "envelope_id" in result["checked_keys"]


def test_eligibility_rejects_missing_metadata():
    result = replay_eligibility_check({})
    assert result["eligible"] is False
    assert any("envelope_id" in r for r in result["reasons"])


def test_eligibility_rejects_partial_envelope(new_envelope):
    partial = dict(new_envelope)
    partial.pop("lineage_id")
    result = replay_eligibility_check(partial)
    assert result["eligible"] is False
    assert any("lineage_id" in r for r in result["reasons"])


def test_eligibility_rejects_failed_envelope(new_envelope):
    failed = dict(new_envelope)
    failed["status"] = "failed"
    result = replay_eligibility_check(failed)
    assert result["eligible"] is False
    assert any("status" in r for r in result["reasons"])


def test_eligibility_rejects_drifted_envelope(new_envelope):
    drifted = dict(new_envelope)
    drifted["drifted"] = True
    result = replay_eligibility_check(drifted)
    assert result["eligible"] is False
    assert any("drifted" in r for r in result["reasons"])


def test_eligibility_rejects_schema_incompatible(new_envelope):
    incompatible = dict(new_envelope)
    incompatible["schema_version"] = "9.9.9"
    result = replay_eligibility_check(incompatible)
    assert result["eligible"] is False
    assert any("schema" in r for r in result["reasons"])


def test_eligibility_allows_empty_conflicts(new_envelope):
    # Empty-but-present conflicts/inheritance_traces are valid (no conflicts).
    assert new_envelope["conflicts"] == []
    result = replay_eligibility_check(new_envelope)
    assert result["eligible"] is True


# ---------------------------------------------------------------------------
# Drift Detection
# ---------------------------------------------------------------------------

def test_drift_detection_runs_all_detectors(new_envelope):
    result = run_drift_detection(new_envelope)
    assert "drift_detected" in result
    assert "total_drifts" in result
    assert "drift_events" in result
    assert "statistics" in result
    assert isinstance(result["drift_events"], list)


def test_drift_detection_clean_envelope(new_envelope):
    result = run_drift_detection(new_envelope)
    assert result["drift_detected"] is False
    assert result["total_drifts"] == 0


# ---------------------------------------------------------------------------
# Replay Contract integration
# ---------------------------------------------------------------------------

def test_replay_contract_structure(chord_path, new_envelope):
    result = run_runtime_pipeline(chord_path, mode="new", run_id="run-001", timestamp="t0")
    envelope = result["execution_envelope"]
    contract = build_replay_contract(envelope)
    assert "replay_context" in contract
    assert "replay_result" in contract
    assert "provenance_bundle" in contract
    assert "equivalence_report" in contract
    assert "canon_confidence" in contract
    assert contract["equivalence_report"]["provenance_hash_equal"] is True
    assert contract["equivalence_report"]["equivalent"] is True
    assert 0.0 <= contract["canon_confidence"]["score"] <= 1.0


def test_replay_contract_hashes_deterministic(chord_path):
    result = run_runtime_pipeline(chord_path, mode="new", run_id="run-001", timestamp="t0")
    envelope = result["execution_envelope"]
    c1 = build_replay_contract(envelope, timestamp="t0")
    c2 = build_replay_contract(envelope, timestamp="t0")
    assert c1["replay_context_hash"] == c2["replay_context_hash"]
    assert c1["provenance_bundle_hash"] == c2["provenance_bundle_hash"]


# ---------------------------------------------------------------------------
# Replay Goldens
# ---------------------------------------------------------------------------

def test_replay_golden_validate_parity(new_envelope):
    result = replay_golden_validate(new_envelope)
    assert result["provenance_hash_parity"] is True
    assert result["valid"] is True
    assert result["mismatch_count"] == 0


def test_replay_golden_validate_mismatch(new_envelope):
    replay = dict(new_envelope)
    replay["envelope_determinism_hash"] = "0" * 64
    result = replay_golden_validate(new_envelope, replay)
    assert result["provenance_hash_parity"] is False
    assert result["valid"] is False
    assert result["mismatch_count"] == 1


# ---------------------------------------------------------------------------
# Deterministic output
# ---------------------------------------------------------------------------

def test_format_output_canonical_json():
    data = {"b": 2, "a": 1, "c": [3, 1]}
    out = format_output(data, "json")
    assert out == '{"a":1,"b":2,"c":[3,1]}'


def test_format_output_yaml_fallback():
    data = {"a": 1}
    out = format_output(data, "yaml")
    assert "a" in out


def test_canonical_sha256_deterministic():
    assert canonical_sha256({"a": 1}) == canonical_sha256({"a": 1})
    assert canonical_sha256({"a": 1}) != canonical_sha256({"a": 2})


def test_pipeline_output_deterministic(chord_path):
    o1 = build_runtime_cli_output(chord_path, mode="new", run_id="run-001", timestamp="t0")
    o2 = build_runtime_cli_output(chord_path, mode="new", run_id="run-001", timestamp="t0")
    assert json.dumps(o1, sort_keys=True) == json.dumps(o2, sort_keys=True)


# ---------------------------------------------------------------------------
# CLI output builders
# ---------------------------------------------------------------------------

def test_build_debug_output(new_envelope):
    out = build_debug_output(new_envelope, hydration=True, validation=True, drift=True)
    assert out["envelope_id"] == new_envelope["envelope_id"]
    assert "hydration" in out
    assert "validation" in out
    assert "drift" in out


def test_build_trace_output(new_envelope):
    out = build_trace_output(new_envelope, drift_events=True, envelope_events=True)
    assert out["envelope_id"] == new_envelope["envelope_id"]
    assert "drift_events" in out
    assert "envelope_events" in out


def test_build_governance_output(new_envelope):
    out = build_governance_output(
        new_envelope,
        posture=True,
        requirements=True,
        forbids=True,
        compatibility=True,
        drift=True,
    )
    assert out["posture"] == new_envelope["governance_posture"]
    assert "requirements" in out
    assert "forbids" in out
    assert "compatibility" in out
    assert "drift" in out


# ---------------------------------------------------------------------------
# Assembly handling (as-is, no inheritance resolution)
# ---------------------------------------------------------------------------

def test_assembly_handled_as_is(chord_path):
    # The pipeline hydrates assemblies as-is; no AssemblyMerger is invoked.
    result = run_runtime_pipeline(chord_path, mode="new", run_id="run-001", timestamp="t0")
    envelope = result["execution_envelope"]
    # Provenance (origins/conflicts/inheritance_traces) is carried forward.
    assert "origins" in envelope.to_canonical_dict()
    assert "conflicts" in envelope.to_canonical_dict()
    assert "inheritance_traces" in envelope.to_canonical_dict()
