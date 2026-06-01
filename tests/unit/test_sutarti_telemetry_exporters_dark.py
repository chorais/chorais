from __future__ import annotations

import pytest

from sutarti.engine.telemetry import ExportGovernance, InProcessExporter, OTLPLogsExporter, OTLPTracesExporter, PrometheusOpenMetricsExporter
from sutarti.engine.telemetry.errors import TelemetryExportError, TelemetrySafetyError, TelemetryVerificationError


def test_dark_private_sensitive_export_rejected() -> None:
    exporter = OTLPLogsExporter()

    with pytest.raises(TelemetrySafetyError) as exc:
        exporter.export(
            [
                {
                    "log_id": "abc",
                    "timestamp": "2026-01-01T00:00:01Z",
                    "logical_time": 1,
                    "level": "INFO",
                    "message": "private",
                    "subsystem": "telemetry",
                    "correlation_ids": {"trace_id": "0" * 32, "span_id": "0" * 16},
                    "metadata": {"visibility": {"mode": "private", "exported": False}},
                    "safety_metadata": {"privacy_mode": "private"},
                }
            ]
        )

    assert exc.value.envelope.code == "E-SUT-TEL-EXP-SAFETY-PRIVACY"


def test_dark_malformed_otlp_trace_rejected() -> None:
    exporter = OTLPTracesExporter()

    with pytest.raises(TelemetryVerificationError) as exc:
        exporter.export(
            [
                {
                    "trace_id": "bad",
                    "span_id": "bad",
                    "name": "broken",
                    "logical_time": 2,
                    "attributes": {},
                }
            ]
        )

    assert exc.value.envelope.code == "E-SUT-TEL-EXP-VERIFY-OTLP"


def test_dark_nondeterministic_prometheus_labels_rejected() -> None:
    exporter = PrometheusOpenMetricsExporter()

    with pytest.raises(TelemetryExportError) as exc:
        exporter.render_text(
            {
                "counters": {
                    "sutarti_bad_total": [
                        {
                            "labels": {"timestamp": "123"},
                            "value": 1,
                        }
                    ]
                },
                "gauges": {},
                "histograms": {},
            }
        )

    assert exc.value.envelope.code == "E-SUT-TEL-EXPORT-PROM"


def test_dark_broken_correlation_chain_rejected_by_inprocess() -> None:
    inproc = InProcessExporter()

    with pytest.raises(TelemetryVerificationError) as exc:
        inproc.export(
            "logs",
            {
                "log_id": "abc",
                "timestamp": "2026-01-01T00:00:03Z",
                "logical_time": 3,
                "level": "INFO",
                "message": "broken correlation",
                "subsystem": "telemetry",
                "correlation_ids": {"trace_id": "short", "span_id": "short"},
                "metadata": {"visibility": {"mode": "public", "exported": True}},
                "safety_metadata": {"privacy_mode": "public"},
            },
        )

    assert exc.value.envelope.code == "E-SUT-TEL-VERIFY-TRACE"


def test_dark_unsafe_governance_config_rejected() -> None:
    governance = ExportGovernance(inprocess_exporter=InProcessExporter(), sample_rate=2.0)

    with pytest.raises(TelemetryExportError) as exc:
        governance.should_export(
            "logs",
            {
                "log_id": "abc",
                "timestamp": "2026-01-01T00:00:04Z",
                "logical_time": 4,
                "level": "INFO",
                "message": "governance",
                "subsystem": "telemetry",
                "correlation_ids": {"trace_id": "0" * 32, "span_id": "0" * 16},
                "metadata": {"visibility": {"mode": "public", "exported": True}},
                "safety_metadata": {"privacy_mode": "public"},
            },
        )

    assert exc.value.envelope.code == "E-SUT-TEL-EXP-GOVERNANCE"
