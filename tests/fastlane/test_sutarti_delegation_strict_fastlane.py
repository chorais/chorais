from __future__ import annotations

from sutarti.engine.execution import ExecutionEnvelopeBuilder
from sutarti.engine.runtime import EngineConfig, SutartiEngine


def test_fastlane_delegation_mode_config_defaults_permissive() -> None:
    config = EngineConfig()
    assert config.delegation_mode == "permissive"


def test_fastlane_engine_delegation_mode_override() -> None:
    engine = SutartiEngine(config=EngineConfig(delegation_mode="strict"))
    assert engine._delegation_mode() == "strict"


def test_fastlane_permissive_identity_fallback_allows_envelope_build() -> None:
    builder = ExecutionEnvelopeBuilder(delegation_mode="permissive")
    envelope = builder.build(
        payload={"steps": [{"step_id": "a"}]},
        execution_id="exec-1",
        step_id="execution.plan",
        step_version="1.0.0",
        lineage={"execution_id": "exec-1", "logical_time": 1, "records": [{"id": 1}], "chain_hash": "ok"},
        input_metadata={},
        timing_metadata={"logical_time": 1},
        instance_id="remote-a",
    )

    assert envelope["execution_id"] == "exec-1"
