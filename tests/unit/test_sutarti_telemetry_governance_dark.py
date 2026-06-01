from __future__ import annotations

import pytest

from sutarti.engine.telemetry import (
    TelemetryCorrelationGovernance,
    TelemetryNamingGovernance,
    TelemetryPrivacyGovernance,
    TelemetryRetentionGovernance,
    TelemetrySamplingGovernance,
)
from sutarti.engine.telemetry.errors import TelemetryCorrelationError, TelemetryError


def test_dark_private_sensitive_data_rejected() -> None:
    privacy = TelemetryPrivacyGovernance()

    with pytest.raises(TelemetryError) as exc:
        privacy.enforce(
            {
                "timestamp": "2026-01-01T00:00:01Z",
                "logical_time": 1,
                "level": "INFO",
                "message": "private token present",
                "subsystem": "telemetry",
                "operation": "emit",
                "correlation_ids": {"trace_id": "0" * 32, "span_id": "0" * 16},
                "metadata": {"visibility": {"mode": "public", "exported": True}},
                "token": "abc",
            }
        )

    assert exc.value.envelope.code == "E-SUT-TEL-GOV-PRIVACY"


def test_dark_nondeterministic_name_or_label_rejected() -> None:
    naming = TelemetryNamingGovernance()

    with pytest.raises(TelemetryError) as name_exc:
        naming.validate_metric_name("sutarti_dynamic_${user}_total")

    with pytest.raises(TelemetryError) as label_exc:
        naming.canonicalize_label_keys({"timestamp": "1"})

    assert name_exc.value.envelope.code == "E-SUT-TEL-GOV-NAMING"
    assert label_exc.value.envelope.code == "E-SUT-TEL-GOV-NAMING"


def test_dark_nondeterministic_sampling_rejected() -> None:
    sampling = TelemetrySamplingGovernance(mode="rate", rate_numerator=1, rate_denominator=2)

    with pytest.raises(TelemetryError) as exc:
        sampling.should_sample(kind="logs", record={"random_seed": "123", "operation": "emit"})

    assert exc.value.envelope.code == "E-SUT-TEL-GOV-SAMPLING"


def test_dark_invalid_correlation_rejected() -> None:
    correlation = TelemetryCorrelationGovernance()

    with pytest.raises(TelemetryCorrelationError) as exc:
        correlation.map_execution_to_trace("")

    assert exc.value.envelope.code == "E-SUT-TEL-GOV-CORRELATION"


def test_dark_invalid_retention_definition_rejected() -> None:
    retention = TelemetryRetentionGovernance(rotate_every=0)

    with pytest.raises(TelemetryError) as exc:
        retention.validate_config()

    assert exc.value.envelope.code == "E-SUT-TEL-GOV-RETENTION"
