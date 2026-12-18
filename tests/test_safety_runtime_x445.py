"""Unit tests for SafetyRuntime orchestration layer (X.4.4.5)."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from unittest.mock import MagicMock

from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.safety import SafetyRuntime
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContext, ScenaRuntimeContext
from chorais.safety.models import (
    SafetyEscalation,
    SafetyPipelineConfig,
    SafetyPipelineError,
    SafetyResult,
    SafetySignal,
    SafetySignalError,
    SafetyViolation,
)
from chorais.safety.registry import SafetyRegistry


class _DeterministicSafetyBackend:
    def __init__(self, name: str = "runtime_backend") -> None:
        self.name = name

    def evaluate(self, signal: SafetySignal) -> SafetyResult:
        violations: list[SafetyViolation] = []
        text = signal.text.lower()

        if "critical" in text:
            violations.append(
                SafetyViolation(
                    rule_id="R-CRIT",
                    severity="critical",
                    message="critical violation",
                    source_backend=self.name,
                )
            )
        if "high" in text:
            violations.append(
                SafetyViolation(
                    rule_id="R-HIGH",
                    severity="high",
                    message="high violation",
                    source_backend=self.name,
                )
            )
        if "medium" in text:
            violations.append(
                SafetyViolation(
                    rule_id="R-MED",
                    severity="medium",
                    message="medium violation",
                    source_backend=self.name,
                )
            )

        return SafetyResult(
            signal=signal,
            violations=tuple(violations),
            is_safe=not violations,
            escalation_required=False,
            backend_name=self.name,
            pipeline_name="runtime_pipeline",
            metadata={"origin": "backend"},
        )

    def capabilities(self):
        from chorais.safety.models import SafetyBackendCapabilities

        return SafetyBackendCapabilities()


def _make_hub(backend_name: str = "runtime_backend") -> RuntimeRegistryHub:
    providers = ProviderRegistry()
    memory = MemoryRegistry()
    safety = SafetyRegistry()
    # Fail-closed versioning (c588f9b7, ADR-0151): registrations must declare
    # an identity version; this hub predates that requirement.
    safety.register(backend_name, _DeterministicSafetyBackend(backend_name), identity_version="1.0")
    return RuntimeRegistryHub(providers=providers, memory=memory, safety=safety)


def _make_context(config: SafetyPipelineConfig | None = None) -> ExecutionContext:
    scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())
    if config is not None:
        scena_context.safety_config = config

    hub = _make_hub()
    return ExecutionContext(
        request_id="req-x445",
        timestamp=datetime.now(timezone.utc),
        persona_id="persona-x445",
        cluster_id="cluster-x445",
        assembly_id="assembly-x445",
        registry=hub,
        registry_hub=hub,
        scena_context=scena_context,
    )


class TestSafetyRuntimeComposition(unittest.TestCase):
    def test_runtime_composes_pipeline_and_escalation_layers(self):
        runtime = SafetyRuntime()
        self.assertIsNotNone(runtime.pipeline)
        self.assertIsNotNone(runtime.escalation)


class TestSafetyRuntimeEvaluate(unittest.TestCase):
    def test_evaluate_is_registry_driven_and_policy_applied(self):
        config = SafetyPipelineConfig(
            pipeline_name="runtime_pipeline",
            backend_name="runtime_backend",
            severity_threshold="high",
            escalation_policy="block_and_escalate",
        )
        context = _make_context(config)
        runtime = SafetyRuntime()

        result = runtime.evaluate(context, "critical high medium")

        self.assertEqual([v.rule_id for v in result.violations], ["R-CRIT", "R-HIGH"])
        self.assertFalse(result.is_safe)
        self.assertTrue(result.escalation_required)

    def test_evaluate_updates_context_safety_snapshot(self):
        config = SafetyPipelineConfig(
            pipeline_name="runtime_pipeline",
            backend_name="runtime_backend",
            severity_threshold="low",
            escalation_policy="none",
        )
        context = _make_context(config)
        runtime = SafetyRuntime()

        result = runtime.evaluate(context, "safe")

        self.assertTrue(result.is_safe)
        self.assertIn("safety", context.metadata)
        self.assertEqual(context.metadata["safety"]["pipeline"], "runtime_pipeline")
        self.assertEqual(context.metadata["safety"]["backend"], "runtime_backend")
        self.assertEqual(context.metadata["safety"]["is_safe"], True)
        self.assertIn("timestamp", context.metadata["safety"])

    def test_evaluate_raises_typed_error_for_empty_signal(self):
        config = SafetyPipelineConfig(
            pipeline_name="runtime_pipeline",
            backend_name="runtime_backend",
        )
        context = _make_context(config)
        runtime = SafetyRuntime()

        with self.assertRaises(SafetySignalError):
            runtime.evaluate(context, "")


class TestSafetyRuntimeCheckAndGate(unittest.TestCase):
    def test_check_and_gate_records_gate_for_block_policy(self):
        config = SafetyPipelineConfig(
            pipeline_name="runtime_pipeline",
            backend_name="runtime_backend",
            severity_threshold="high",
            escalation_policy="block",
        )
        context = _make_context(config)
        runtime = SafetyRuntime()

        result = runtime.check_and_gate(context, "high")

        self.assertFalse(result.is_safe)
        self.assertIn("runtime_gates", context.metadata["safety"])
        gate_event = context.metadata["safety"]["runtime_gates"][-1]
        self.assertTrue(gate_event["gated"])

    def test_check_and_gate_not_gated_for_log_policy(self):
        config = SafetyPipelineConfig(
            pipeline_name="runtime_pipeline",
            backend_name="runtime_backend",
            severity_threshold="low",
            escalation_policy="log",
        )
        context = _make_context(config)
        runtime = SafetyRuntime()

        result = runtime.check_and_gate(context, "critical")

        self.assertFalse(result.is_safe)
        gate_event = context.metadata["safety"]["runtime_gates"][-1]
        self.assertFalse(gate_event["gated"])


class TestSafetyRuntimeEscalateAndConvenience(unittest.TestCase):
    def test_escalate_delegates_and_attaches_event(self):
        config = SafetyPipelineConfig(
            pipeline_name="runtime_pipeline",
            backend_name="runtime_backend",
            escalation_policy="block_and_escalate",
        )
        context = _make_context(config)
        runtime = SafetyRuntime()
        violation = SafetyViolation(
            rule_id="R-CRIT",
            severity="critical",
            message="critical violation",
            source_backend="runtime_backend",
        )

        event = runtime.escalate(context, violation)

        self.assertIsInstance(event, SafetyEscalation)
        self.assertIn("safety", context.metadata)
        self.assertIn("escalations", context.metadata["safety"])
        self.assertGreaterEqual(len(context.metadata["safety"]["escalations"]), 1)

    def test_is_safe_wrapper(self):
        config = SafetyPipelineConfig(
            pipeline_name="runtime_pipeline",
            backend_name="runtime_backend",
            escalation_policy="block",
            severity_threshold="high",
        )
        context = _make_context(config)
        runtime = SafetyRuntime()

        self.assertFalse(runtime.is_safe(context, "high"))
        self.assertTrue(runtime.is_safe(context, "safe"))


class TestSafetyRuntimeDeterminismAndErrors(unittest.TestCase):
    def test_deterministic_across_runs(self):
        config = SafetyPipelineConfig(
            pipeline_name="runtime_pipeline",
            backend_name="runtime_backend",
            escalation_policy="block",
            severity_threshold="low",
        )
        context = _make_context(config)
        runtime = SafetyRuntime()

        a = runtime.evaluate(context, "critical high")
        b = runtime.evaluate(context, "critical high")

        self.assertEqual([v.rule_id for v in a.violations], [v.rule_id for v in b.violations])
        self.assertEqual(a.is_safe, b.is_safe)
        self.assertEqual(a.escalation_required, b.escalation_required)

    def test_missing_config_raises_safety_pipeline_error(self):
        context = _make_context(None)
        runtime = SafetyRuntime()

        with self.assertRaises(SafetyPipelineError):
            runtime.evaluate(context, "safe")


if __name__ == "__main__":
    unittest.main()
