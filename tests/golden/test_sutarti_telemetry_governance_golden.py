from __future__ import annotations

from sutarti.engine.telemetry import TelemetryGovernanceEnforcer, TelemetryGovernanceVerifier, TelemetryRetentionGovernance, TelemetryRuntime


def test_golden_deterministic_naming_schema_sampling_privacy_behavior() -> None:
    left = TelemetryGovernanceEnforcer()
    right = TelemetryGovernanceEnforcer()

    left_event = left.enforce_metric_event(
        name="sutarti_engine_events_total",
        value=1.0,
        labels={"operation": "route", "subsystem": "engine"},
    )
    right_event = right.enforce_metric_event(
        name="sutarti_engine_events_total",
        value=1.0,
        labels={"operation": "route", "subsystem": "engine"},
    )

    assert left_event == right_event


def test_golden_deterministic_correlation_governance() -> None:
    left = TelemetryGovernanceEnforcer()
    right = TelemetryGovernanceEnforcer()

    left_trace = left.correlation.map_execution_to_trace("exec-1", lineage={"root": "a"})
    right_trace = right.correlation.map_execution_to_trace("exec-1", lineage={"root": "a"})
    left_span = left.correlation.map_envelope_to_span("env-1")
    right_span = right.correlation.map_envelope_to_span("env-1")

    assert left_trace == right_trace
    assert left_span == right_span


def test_golden_deterministic_retention_rotation_behavior() -> None:
    retention_left = TelemetryRetentionGovernance(rotate_every=100, retain_generations=5, archive_prefix="archive")
    retention_right = TelemetryRetentionGovernance(rotate_every=100, retain_generations=5, archive_prefix="archive")

    retention_left.validate_config()
    retention_right.validate_config()

    assert retention_left.rotation_filename(kind="logs", sequence=3) == retention_right.rotation_filename(kind="logs", sequence=3)
    assert retention_left.archive_name(kind="traces", generation=2) == retention_right.archive_name(kind="traces", generation=2)


def test_golden_deterministic_runtime_enforcement_behavior() -> None:
    left = TelemetryRuntime()
    right = TelemetryRuntime()

    left_log = left.emit_log(
        level="INFO",
        message="governance golden",
        subsystem="engine",
        operation="route",
        logical_time=7,
        metadata={"visibility": {"mode": "public", "exported": True}},
        safety_metadata={"privacy_mode": "public"},
        execution_id="exec-governance",
        envelope_id="env-governance",
    )
    right_log = right.emit_log(
        level="INFO",
        message="governance golden",
        subsystem="engine",
        operation="route",
        logical_time=7,
        metadata={"visibility": {"mode": "public", "exported": True}},
        safety_metadata={"privacy_mode": "public"},
        execution_id="exec-governance",
        envelope_id="env-governance",
    )

    assert left_log is not None
    assert right_log is not None
    assert left_log["log_id"] == right_log["log_id"]


def test_golden_deterministic_governance_verification_hooks() -> None:
    runtime = TelemetryRuntime()
    verifier = TelemetryGovernanceVerifier(enforcer=runtime.governance_enforcer)

    event = runtime.emit_log(
        level="INFO",
        message="verify governance",
        subsystem="telemetry",
        operation="verify",
        logical_time=9,
        metadata={"visibility": {"mode": "public", "exported": True}},
        safety_metadata={"privacy_mode": "public"},
    )

    assert event is not None
    verifier.verify_log_governance(event)
    verifier.verify_retention_rules()
