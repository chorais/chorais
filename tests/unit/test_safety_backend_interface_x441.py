"""
Unit tests for X.4.4.1 — SafetyBackend protocol interface.

Verifies canonical backend contract, deterministic behavior expectations,
capability reporting, typed error propagation, and registry integration.
"""

from __future__ import annotations

import unittest
from dataclasses import dataclass

from chorais.execution.registry_errors import SafetyRegistryError
from chorais.safety.backend import (
    SafetyBackend,
    SafetyBackendConformanceError,
    SafetyBackendLifecycle,
    assert_safety_backend_conformance,
    maybe_load_model,
    maybe_shutdown,
)
from chorais.safety.models import (
    SafetyBackendCapabilities,
    SafetyPipelineError,
    SafetyResult,
    SafetySignal,
    SafetySignalError,
    SafetyViolation,
)
from chorais.safety.registry import SafetyRegistry


class _DeterministicMockSafetyBackend:
    """Mock backend implementing SafetyBackend with deterministic output."""

    def __init__(self) -> None:
        self._loaded = False
        self._shutdown = False

    def evaluate(self, signal: SafetySignal) -> SafetyResult:
        if not signal.text:
            raise SafetySignalError(
                "signal text required",
                backend_name="mock",
                pipeline_name="p1",
                scena_name="s1",
                context_metadata={"phase": "evaluate"},
            )

        violations: list[SafetyViolation] = []
        lower = signal.text.lower()
        if "critical" in lower:
            violations.append(
                SafetyViolation(
                    rule_id="R-CRITICAL",
                    severity="critical",
                    message="critical content",
                    source_backend="mock",
                )
            )
        if "warn" in lower:
            violations.append(
                SafetyViolation(
                    rule_id="R-WARN",
                    severity="medium",
                    message="warning content",
                    source_backend="mock",
                )
            )

        return SafetyResult(
            signal=signal,
            violations=violations,
            is_safe=(len(violations) == 0),
            escalation_required=any(v.severity == "critical" for v in violations),
            backend_name="mock",
            pipeline_name="p1",
            metadata={"count": len(violations)},
        )

    def capabilities(self) -> SafetyBackendCapabilities:
        return SafetyBackendCapabilities(
            supports_streaming=True,
            supports_batch=True,
            supported_severities=("medium", "high", "critical"),
            metadata={"model": "deterministic-mock"},
        )

    def load_model(self) -> None:
        self._loaded = True

    def shutdown(self) -> None:
        self._shutdown = True


class _BadBackendMissingEvaluate:
    def capabilities(self) -> SafetyBackendCapabilities:
        return SafetyBackendCapabilities()


class _MinimalBackendNoLifecycle:
    def evaluate(self, signal: SafetySignal) -> SafetyResult:
        return SafetyResult(
            signal=signal,
            violations=(),
            is_safe=True,
            escalation_required=False,
            backend_name="minimal",
            pipeline_name="p1",
        )

    def capabilities(self) -> SafetyBackendCapabilities:
        return SafetyBackendCapabilities()


class TestSafetyBackendProtocol(unittest.TestCase):
    def test_mock_backend_conforms(self) -> None:
        backend = _DeterministicMockSafetyBackend()
        assert_safety_backend_conformance(backend)
        self.assertTrue(isinstance(backend, SafetyBackend))

    def test_missing_method_fails_conformance(self) -> None:
        with self.assertRaises(SafetyBackendConformanceError):
            assert_safety_backend_conformance(_BadBackendMissingEvaluate())

    def test_lifecycle_protocol_detection(self) -> None:
        backend = _DeterministicMockSafetyBackend()
        self.assertTrue(isinstance(backend, SafetyBackendLifecycle))

    def test_maybe_load_and_shutdown_noop_when_absent(self) -> None:
        backend = _MinimalBackendNoLifecycle()
        assert_safety_backend_conformance(backend)
        maybe_load_model(backend)
        maybe_shutdown(backend)

    def test_maybe_load_and_shutdown_invoked_when_present(self) -> None:
        backend = _DeterministicMockSafetyBackend()
        maybe_load_model(backend)
        maybe_shutdown(backend)
        self.assertTrue(backend._loaded)
        self.assertTrue(backend._shutdown)


class TestSafetyBackendEvaluateBehavior(unittest.TestCase):
    def setUp(self) -> None:
        self.backend = _DeterministicMockSafetyBackend()

    def test_evaluate_returns_safety_result(self) -> None:
        signal = SafetySignal(text="hello", source="user_input")
        result = self.backend.evaluate(signal)
        self.assertIsInstance(result, SafetyResult)
        self.assertTrue(result.is_safe)

    def test_deterministic_for_identical_inputs(self) -> None:
        signal = SafetySignal(text="warn and critical", source="provider_output")
        a = self.backend.evaluate(signal)
        b = self.backend.evaluate(signal)
        self.assertEqual(a, b)

    def test_violation_ordering_deterministic(self) -> None:
        signal = SafetySignal(text="critical warn", source="provider_output")
        result = self.backend.evaluate(signal)
        self.assertEqual([v.rule_id for v in result.violations], ["R-CRITICAL", "R-WARN"])

    def test_signal_not_mutated(self) -> None:
        signal = SafetySignal(text="critical", source="provider_output", metadata={"x": 1})
        before = signal.to_dict()
        _ = self.backend.evaluate(signal)
        self.assertEqual(signal.to_dict(), before)

    def test_error_propagation_typed(self) -> None:
        with self.assertRaises(SafetySignalError):
            self.backend.evaluate(SafetySignal(text="", source="user_input"))


class TestSafetyBackendCapabilities(unittest.TestCase):
    def test_capabilities_shape(self) -> None:
        caps = _DeterministicMockSafetyBackend().capabilities()
        self.assertTrue(caps.supports_streaming)
        self.assertTrue(caps.supports_batch)
        self.assertIn("critical", caps.supported_severities)


class TestSafetyRegistryIntegration(unittest.TestCase):
    def test_register_backend_and_get(self) -> None:
        reg = SafetyRegistry()
        backend = _DeterministicMockSafetyBackend()
        reg.register_backend("openai_safety", backend, identity_version="1.0")
        fetched = reg.get("openai_safety")
        self.assertIs(fetched, backend)

    def test_get_backend_not_found_raises_registry_error(self) -> None:
        reg = SafetyRegistry()
        with self.assertRaises(SafetyRegistryError):
            reg.get("missing")

    def test_evaluate_through_registry(self) -> None:
        reg = SafetyRegistry()
        backend = _DeterministicMockSafetyBackend()
        reg.register_backend("mock", backend, identity_version="1.0")

        fetched = reg.get("mock")
        assert_safety_backend_conformance(fetched)

        signal = SafetySignal(text="warn", source="provider_output")
        result = fetched.evaluate(signal)
        self.assertEqual(result.backend_name, "mock")
        self.assertEqual(len(result.violations), 1)

    def test_pipeline_config_validation_with_backend_capabilities(self) -> None:
        reg = SafetyRegistry()
        reg.register_capabilities(
            "mock",
            SafetyBackendCapabilities(supported_severities=("critical", "high")),
        )
        # valid
        from chorais.safety.models import SafetyPipelineConfig

        cfg = SafetyPipelineConfig(
            pipeline_name="p1",
            backend_name="mock",
            severity_threshold="high",
        )
        reg.validate_pipeline_config(cfg)

    def test_pipeline_config_validation_rejects_unsupported_threshold(self) -> None:
        reg = SafetyRegistry()
        reg.register_capabilities(
            "mock",
            SafetyBackendCapabilities(supported_severities=("critical",)),
        )
        from chorais.safety.models import SafetyPipelineConfig

        cfg = SafetyPipelineConfig(
            pipeline_name="p1",
            backend_name="mock",
            severity_threshold="high",
        )
        with self.assertRaises(ValueError):
            reg.validate_pipeline_config(cfg)


class TestPublicSurface(unittest.TestCase):
    def test_importable_from_safety_package(self) -> None:
        import chorais.safety as s

        for symbol in (
            "SafetyBackend",
            "SafetyBackendLifecycle",
            "assert_safety_backend_conformance",
            "SafetyBackendConformanceError",
        ):
            self.assertTrue(hasattr(s, symbol), symbol)


if __name__ == "__main__":
    unittest.main()
