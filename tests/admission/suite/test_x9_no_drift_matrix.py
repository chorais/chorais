from __future__ import annotations

from copy import deepcopy

from ._admission_suite_helpers import (
    build_envelope,
    execute_traced_decision,
    governed_metadata,
)


def test_x96_no_drift_matrix_allowed_path_metadata() -> None:
    metadata = governed_metadata()
    baseline = deepcopy(metadata)
    _ = execute_traced_decision(
        call_site="hub",
        category="providers",
        entry_name="drift-allowed",
        metadata=metadata,
    )
    assert metadata == baseline


def test_x96_no_drift_matrix_rejected_path_metadata() -> None:
    metadata = {
        "governance_contract": {
            "governanceId": "gov-drift-dark",
            "governance_schema_version": "chorais-governance:0.9.0",
        }
    }
    baseline = deepcopy(metadata)
    _ = execute_traced_decision(
        call_site="loader",
        category="providers",
        entry_name="drift-rejected",
        metadata=metadata,
    )
    assert metadata == baseline


def test_x96_no_drift_matrix_ir_state_unchanged() -> None:
    envelope = build_envelope(run_id="run-x96-no-drift")
    before = {
        "run_id": envelope.scena_config.run_id,
        "assembly_id": envelope.scena_config.assembly_id,
        "parameters_hash": envelope.scena_config.parameters_hash,
        "version": envelope.scena_config.version,
        "posture": envelope.scena_config.posture,
    }
    _ = execute_traced_decision(
        call_site="hub",
        category="providers",
        entry_name="ir-no-drift",
        metadata=governed_metadata(),
    )
    after = {
        "run_id": envelope.scena_config.run_id,
        "assembly_id": envelope.scena_config.assembly_id,
        "parameters_hash": envelope.scena_config.parameters_hash,
        "version": envelope.scena_config.version,
        "posture": envelope.scena_config.posture,
    }
    assert after == before
