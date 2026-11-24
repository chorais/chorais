from __future__ import annotations

from copy import deepcopy

from chorais.scena.execution_envelope import validate_replay_envelope, validate_runtime_determinism
from chorais.execution.admission_runtime import validate_admission_replay_oracle

from ._admission_suite_helpers import (
    bind_temp_log,
    build_envelope,
    conformance_report_from_snapshot,
    execute_coverage_trace,
    trace_payload,
)


def test_x96_golden_pipeline_all_hooks_pass(monkeypatch, tmp_path) -> None:
    tmp_log = bind_temp_log(monkeypatch, tmp_path, "x96-golden-log.md")
    snapshot = execute_coverage_trace()
    payload = trace_payload(snapshot)

    assert len(payload["enforcement_decisions"]) == 5
    assert len(payload["enforcement_diagnostics"]) == 0
    assert tmp_log.exists()


def test_x96_golden_pipeline_trace_replay_determinism_and_no_drift() -> None:
    envelope = build_envelope(run_id="run-x96-golden")
    before_scena = {
        "run_id": envelope.scena_config.run_id,
        "assembly_id": envelope.scena_config.assembly_id,
        "parameters_hash": envelope.scena_config.parameters_hash,
        "version": envelope.scena_config.version,
        "posture": envelope.scena_config.posture,
    }
    before_metadata = deepcopy(dict(envelope.runtime_metadata))

    validate_replay_envelope(envelope)
    validate_runtime_determinism(envelope)
    validate_admission_replay_oracle(
        enforcement_decisions=list(envelope.enforcement_decisions),
        enforcement_diagnostics=list(envelope.enforcement_diagnostics),
    )

    after_scena = {
        "run_id": envelope.scena_config.run_id,
        "assembly_id": envelope.scena_config.assembly_id,
        "parameters_hash": envelope.scena_config.parameters_hash,
        "version": envelope.scena_config.version,
        "posture": envelope.scena_config.posture,
    }
    assert after_scena == before_scena
    assert dict(envelope.runtime_metadata) == before_metadata


def test_x96_golden_pipeline_conformance_report_shape() -> None:
    snapshot = execute_coverage_trace()
    report = conformance_report_from_snapshot(snapshot)

    assert report["schema_version"] == "x9.enforcement.conformance.1"
    assert report["enforcement_summary"]["total_decisions"] == 5
    assert report["enforcement_summary"]["allowed"] == 5
    assert report["enforcement_summary"]["rejected"] == 0
    assert report["diagnostics_summary"]["total_diagnostics"] == 0
    assert report["trace_alignment"]["ordering_matches"] is True
    assert report["replay_alignment"]["replay_matches_trace"] is True
    assert report["determinism"]["deterministic"] is True
