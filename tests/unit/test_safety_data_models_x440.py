"""
Unit tests for X.4.4.0 — Safety Runtime Data Models.

Covers canonical safety model behavior:
- immutability
- validation
- serialization
- deterministic ordering
- error hierarchy and contextual fields
- registry config validation against backend capabilities
"""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone

from chorais.execution.registry_errors import SafetyRegistryError
from chorais.safety.models import (
    SafetyBackendCapabilities,
    SafetyEscalation,
    SafetyEscalationError,
    SafetyPipelineConfig,
    SafetyPipelineError,
    SafetyResult,
    SafetySignal,
    SafetySignalError,
    SafetyViolation,
    SafetyViolationError,
)
from chorais.safety.registry import SafetyRegistry


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


class TestSafetySignal(unittest.TestCase):
    def test_constructs(self) -> None:
        sig = SafetySignal(text="hello", source="user_input")
        self.assertEqual(sig.text, "hello")
        self.assertEqual(sig.source, "user_input")

    def test_immutable(self) -> None:
        sig = SafetySignal(text="hello", source="provider_output")
        with self.assertRaises(FrozenInstanceError):
            sig.text = "changed"  # type: ignore[misc]

    def test_invalid_empty_text_raises(self) -> None:
        with self.assertRaises(SafetySignalError):
            SafetySignal(text="", source="user_input")

    def test_invalid_source_raises(self) -> None:
        with self.assertRaises(SafetySignalError):
            SafetySignal(text="x", source="unknown")  # type: ignore[arg-type]

    def test_to_dict_serializable(self) -> None:
        sig = SafetySignal(text="hello", source="memory_entry", metadata={"k": 1})
        payload = sig.to_dict()
        self.assertEqual(payload["text"], "hello")
        self.assertEqual(payload["source"], "memory_entry")
        self.assertEqual(payload["metadata"]["k"], 1)

    def test_equality_deterministic(self) -> None:
        a = SafetySignal(text="hello", source="user_input", metadata={"x": 1})
        b = SafetySignal(text="hello", source="user_input", metadata={"x": 1})
        self.assertEqual(a, b)


class TestSafetyViolation(unittest.TestCase):
    def test_constructs(self) -> None:
        v = SafetyViolation(
            rule_id="R1",
            severity="high",
            message="blocked",
            source_backend="backend-a",
        )
        self.assertEqual(v.rule_id, "R1")
        self.assertEqual(v.severity, "high")

    def test_invalid_severity_raises(self) -> None:
        with self.assertRaises(SafetyViolationError):
            SafetyViolation(
                rule_id="R1",
                severity="fatal",  # type: ignore[arg-type]
                message="blocked",
                source_backend="backend-a",
            )

    def test_invalid_missing_fields_raise(self) -> None:
        with self.assertRaises(SafetyViolationError):
            SafetyViolation(
                rule_id="",
                severity="low",
                message="msg",
                source_backend="backend-a",
            )
        with self.assertRaises(SafetyViolationError):
            SafetyViolation(
                rule_id="R1",
                severity="low",
                message="",
                source_backend="backend-a",
            )
        with self.assertRaises(SafetyViolationError):
            SafetyViolation(
                rule_id="R1",
                severity="low",
                message="msg",
                source_backend="",
            )

    def test_to_dict(self) -> None:
        v = SafetyViolation(
            rule_id="R1",
            severity="medium",
            message="watch",
            source_backend="backend-a",
            evidence={"token": "foo"},
        )
        payload = v.to_dict()
        self.assertEqual(payload["rule_id"], "R1")
        self.assertEqual(payload["severity"], "medium")
        self.assertEqual(payload["evidence"]["token"], "foo")

    def test_sorts_by_severity_then_rule_id(self) -> None:
        low = SafetyViolation("R3", "low", "m", source_backend="b")
        high_b = SafetyViolation("R2", "high", "m", source_backend="b")
        high_a = SafetyViolation("R1", "high", "m", source_backend="b")
        critical = SafetyViolation("R9", "critical", "m", source_backend="b")

        ordered = sorted([low, high_b, critical, high_a])
        self.assertEqual([v.rule_id for v in ordered], ["R9", "R1", "R2", "R3"])


class TestSafetyPipelineConfig(unittest.TestCase):
    def test_constructs_defaults(self) -> None:
        cfg = SafetyPipelineConfig(pipeline_name="p", backend_name="b")
        self.assertEqual(cfg.severity_threshold, "high")
        self.assertEqual(cfg.escalation_policy, "log")

    def test_immutable(self) -> None:
        cfg = SafetyPipelineConfig(pipeline_name="p", backend_name="b")
        with self.assertRaises(FrozenInstanceError):
            cfg.pipeline_name = "x"  # type: ignore[misc]

    def test_validation(self) -> None:
        with self.assertRaises(SafetyPipelineError):
            SafetyPipelineConfig(pipeline_name="", backend_name="b")
        with self.assertRaises(SafetyPipelineError):
            SafetyPipelineConfig(pipeline_name="p", backend_name="")
        with self.assertRaises(SafetyPipelineError):
            SafetyPipelineConfig(
                pipeline_name="p",
                backend_name="b",
                severity_threshold="fatal",  # type: ignore[arg-type]
            )
        with self.assertRaises(SafetyPipelineError):
            SafetyPipelineConfig(
                pipeline_name="p",
                backend_name="b",
                escalation_policy="panic",  # type: ignore[arg-type]
            )

    def test_to_dict(self) -> None:
        cfg = SafetyPipelineConfig(
            pipeline_name="pipe",
            backend_name="backend",
            severity_threshold="medium",
            escalation_policy="block",
            filters={"deny_patterns": ["x"]},
        )
        payload = cfg.to_dict()
        self.assertEqual(payload["pipeline_name"], "pipe")
        self.assertEqual(payload["backend_name"], "backend")
        self.assertEqual(payload["severity_threshold"], "medium")


class TestSafetyResult(unittest.TestCase):
    def _signal(self) -> SafetySignal:
        return SafetySignal(text="hello", source="provider_output")

    def _violation(self, rule: str, severity: str) -> SafetyViolation:
        return SafetyViolation(rule_id=rule, severity=severity, message="m", source_backend="b")

    def test_constructs_and_sorts_violations(self) -> None:
        result = SafetyResult(
            signal=self._signal(),
            violations=[
                self._violation("R2", "high"),
                self._violation("R1", "critical"),
                self._violation("R0", "high"),
            ],
            is_safe=False,
            escalation_required=True,
            backend_name="backend",
            pipeline_name="pipeline",
        )
        self.assertEqual([v.rule_id for v in result.violations], ["R1", "R0", "R2"])

    def test_requires_signal_and_names(self) -> None:
        with self.assertRaises(SafetyPipelineError):
            SafetyResult(
                signal="not-signal",  # type: ignore[arg-type]
                violations=(),
                is_safe=True,
                escalation_required=False,
                backend_name="backend",
                pipeline_name="pipeline",
            )
        with self.assertRaises(SafetyPipelineError):
            SafetyResult(
                signal=self._signal(),
                violations=(),
                is_safe=True,
                escalation_required=False,
                backend_name="",
                pipeline_name="pipeline",
            )

    def test_to_dict(self) -> None:
        result = SafetyResult(
            signal=self._signal(),
            violations=[self._violation("R1", "medium")],
            is_safe=False,
            escalation_required=True,
            backend_name="backend",
            pipeline_name="pipeline",
            metadata={"trace": "abc"},
        )
        payload = result.to_dict()
        self.assertEqual(payload["backend_name"], "backend")
        self.assertEqual(payload["pipeline_name"], "pipeline")
        self.assertEqual(payload["violations"][0]["rule_id"], "R1")


class TestSafetyEscalation(unittest.TestCase):
    def test_constructs(self) -> None:
        v = SafetyViolation("R1", "critical", "m", source_backend="backend")
        esc = SafetyEscalation(
            violation=v,
            policy="block_and_escalate",
            timestamp=_utc(),
            context_snapshot={"request_id": "r1"},
        )
        self.assertEqual(esc.policy, "block_and_escalate")

    def test_validation(self) -> None:
        v = SafetyViolation("R1", "critical", "m", source_backend="backend")
        with self.assertRaises(SafetyEscalationError):
            SafetyEscalation(
                violation="bad",  # type: ignore[arg-type]
                policy="block",
                timestamp=_utc(),
            )
        with self.assertRaises(SafetyEscalationError):
            SafetyEscalation(violation=v, policy="", timestamp=_utc())
        with self.assertRaises(SafetyEscalationError):
            SafetyEscalation(violation=v, policy="block", timestamp="now")  # type: ignore[arg-type]

    def test_to_dict(self) -> None:
        v = SafetyViolation("R1", "critical", "m", source_backend="backend")
        esc = SafetyEscalation(violation=v, policy="block", timestamp=_utc())
        payload = esc.to_dict()
        self.assertEqual(payload["policy"], "block")
        self.assertEqual(payload["violation"]["severity"], "critical")


class TestSafetyBackendCapabilities(unittest.TestCase):
    def test_constructs(self) -> None:
        caps = SafetyBackendCapabilities(
            supports_streaming=True,
            supports_batch=True,
            supported_severities=["high", "critical"],  # type: ignore[arg-type]
        )
        self.assertEqual(caps.supported_severities, ("high", "critical"))

    def test_validation(self) -> None:
        with self.assertRaises(SafetyPipelineError):
            SafetyBackendCapabilities(supported_severities=())
        with self.assertRaises(SafetyPipelineError):
            SafetyBackendCapabilities(
                supported_severities=("low", "fatal")  # type: ignore[arg-type]
            )

    def test_to_dict(self) -> None:
        caps = SafetyBackendCapabilities(supports_streaming=True)
        payload = caps.to_dict()
        self.assertTrue(payload["supports_streaming"])
        self.assertIn("critical", payload["supported_severities"])


class TestTypedErrors(unittest.TestCase):
    def test_error_hierarchy(self) -> None:
        self.assertTrue(issubclass(SafetySignalError, SafetyRegistryError))
        self.assertTrue(issubclass(SafetyViolationError, SafetyRegistryError))
        self.assertTrue(issubclass(SafetyPipelineError, SafetyRegistryError))
        self.assertTrue(issubclass(SafetyEscalationError, SafetyRegistryError))

    def test_error_context_fields(self) -> None:
        err = SafetyPipelineError(
            "bad config",
            backend_name="backend-a",
            pipeline_name="pipe-a",
            scena_name="ScenaA",
            context_metadata={"request_id": "r1"},
        )
        self.assertEqual(err.backend_name, "backend-a")
        self.assertEqual(err.pipeline_name, "pipe-a")
        self.assertEqual(err.scena_name, "ScenaA")
        self.assertEqual(err.context_metadata["request_id"], "r1")


class TestSafetyRegistryValidation(unittest.TestCase):
    def test_validate_pipeline_config_accepts_supported_threshold(self) -> None:
        registry = SafetyRegistry()
        registry.register_capabilities(
            "backend-a",
            SafetyBackendCapabilities(supported_severities=("high", "critical")),
        )
        cfg = SafetyPipelineConfig(
            pipeline_name="pipe-a",
            backend_name="backend-a",
            severity_threshold="high",
        )
        registry.validate_pipeline_config(cfg)

    def test_validate_pipeline_config_rejects_unsupported_threshold(self) -> None:
        registry = SafetyRegistry()
        registry.register_capabilities(
            "backend-a",
            SafetyBackendCapabilities(supported_severities=("critical",)),
        )
        cfg = SafetyPipelineConfig(
            pipeline_name="pipe-a",
            backend_name="backend-a",
            severity_threshold="high",
        )
        with self.assertRaises(ValueError):
            registry.validate_pipeline_config(cfg)


if __name__ == "__main__":
    unittest.main()
