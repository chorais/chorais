from __future__ import annotations

from sutarti.engine.telemetry import TelemetryGovernanceEnforcer, TelemetryPrivacyGovernance, TelemetryRuntime


def test_fastlane_minimal_governance_determinism_check() -> None:
    left = TelemetryGovernanceEnforcer()
    right = TelemetryGovernanceEnforcer()

    left_result = left.enforce_metric_event(
        name="sutarti_fastlane_governance_total",
        value=1.0,
        labels={"subsystem": "telemetry"},
    )
    right_result = right.enforce_metric_event(
        name="sutarti_fastlane_governance_total",
        value=1.0,
        labels={"subsystem": "telemetry"},
    )

    assert left_result == right_result


def test_fastlane_minimal_privacy_enforcement_check() -> None:
    privacy = TelemetryPrivacyGovernance()

    sanitized = privacy.enforce(
        {
            "timestamp": "2026-01-01T00:00:01Z",
            "logical_time": 1,
            "level": "INFO",
            "message": "secret payload",
            "subsystem": "telemetry",
            "operation": "emit",
            "correlation_ids": {"trace_id": "0" * 32, "span_id": "0" * 16},
            "metadata": {"visibility": {"mode": "public", "exported": True}},
        }
    )

    assert sanitized["message"] == "[redacted]"


def test_fastlane_minimal_naming_schema_runtime_check() -> None:
    runtime = TelemetryRuntime()
    result = runtime.increment_counter(
        "sutarti_fastlane_runtime_total",
        labels={"subsystem": "telemetry"},
    )

    assert result == 1.0
