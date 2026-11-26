"""Unit tests for SafetyEscalationRuntime (X.4.4.3)."""

from __future__ import annotations

import unittest
from datetime import datetime, timezone
from unittest.mock import MagicMock

from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.safety import SafetyEscalationRuntime
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContext, ScenaRuntimeContext
from chorais.safety.registry import SafetyRegistry
from chorais.safety.models import (
    SafetyPipelineConfig,
    SafetyPipelineError,
    SafetyResult,
    SafetySignal,
    SafetyViolation,
)


def _make_violation(rule_id: str, severity: str, message: str) -> SafetyViolation:
    return SafetyViolation(
        rule_id=rule_id,
        severity=severity,
        message=message,
        evidence={"topic": "test"},
        source_backend="mock_backend",
    )


def _make_result(
    *,
    text: str = "hello",
    violations: tuple[SafetyViolation, ...] = (),
) -> SafetyResult:
    signal = SafetySignal(
        text=text,
        metadata={"channel": "test"},
        source="provider_output",
    )
    return SafetyResult(
        signal=signal,
        violations=violations,
        is_safe=not bool(violations),
        escalation_required=False,
        backend_name="mock_backend",
        pipeline_name="mock_pipeline",
        metadata={},
    )


class _PassthroughMockBackend:
    def evaluate(self, signal: SafetySignal) -> SafetyResult:
        return _make_result(text=signal.text)

    def capabilities(self):
        from chorais.safety.models import SafetyBackendCapabilities

        return SafetyBackendCapabilities()


def _make_hub() -> RuntimeRegistryHub:
    providers = ProviderRegistry()
    memory = MemoryRegistry()
    safety = SafetyRegistry()
    safety.register("mock_backend", _PassthroughMockBackend(), identity_version="1.0")
    return RuntimeRegistryHub(providers=providers, memory=memory, safety=safety)


def _make_context(config: SafetyPipelineConfig) -> ExecutionContext:
    scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())
    scena_context.ingress_map["safety"] = config
    hub = _make_hub()
    return ExecutionContext(
        request_id="req-443",
        timestamp=datetime.now(timezone.utc),
        persona_id="persona-443",
        cluster_id="cluster-443",
        assembly_id="assembly-443",
        registry=hub,
        registry_hub=hub,
        scena_context=scena_context,
    )


class TestSafetyEscalationRuntimeSeverityThreshold(unittest.TestCase):
    def test_filters_below_threshold_deterministically(self):
        runtime = SafetyEscalationRuntime()
        config = SafetyPipelineConfig(
            pipeline_name="mock_pipeline",
            backend_name="mock_backend",
            severity_threshold="high",
            escalation_policy="block",
        )
        context = _make_context(config)
        result = _make_result(
            violations=(
                _make_violation("R-LOW", "low", "low issue"),
                _make_violation("R-HIGH", "high", "high issue"),
                _make_violation("R-CRIT", "critical", "critical issue"),
                _make_violation("R-MED", "medium", "medium issue"),
            )
        )

        out = runtime.apply_policies(context, result)
        self.assertEqual([v.rule_id for v in out.violations], ["R-CRIT", "R-HIGH"])


class TestSafetyEscalationRuntimeAllowDeny(unittest.TestCase):
    def test_allow_filter_overrides_backend_violation(self):
        runtime = SafetyEscalationRuntime()
        config = SafetyPipelineConfig(
            pipeline_name="mock_pipeline",
            backend_name="mock_backend",
            severity_threshold="low",
            escalation_policy="block",
            filters={"allow_patterns": ["allowlisted"]},
        )
        context = _make_context(config)
        result = _make_result(
            text="allowlisted content",
            violations=(
                _make_violation("R-ALLOW", "high", "allowlisted content matched"),
            ),
        )

        out = runtime.apply_policies(context, result)
        self.assertEqual(len(out.violations), 0)
        self.assertTrue(out.is_safe)

    def test_deny_filter_marks_unsafe(self):
        runtime = SafetyEscalationRuntime()
        config = SafetyPipelineConfig(
            pipeline_name="mock_pipeline",
            backend_name="mock_backend",
            severity_threshold="low",
            escalation_policy="none",
            filters={"deny_patterns": ["danger"]},
        )
        context = _make_context(config)
        result = _make_result(
            text="danger payload",
            violations=(
                _make_violation("R-DENY", "high", "danger payload detected"),
            ),
        )

        out = runtime.apply_policies(context, result)
        self.assertFalse(out.is_safe)
        self.assertFalse(out.escalation_required)


class TestSafetyEscalationRuntimeGatingPolicies(unittest.TestCase):
    def setUp(self) -> None:
        self.runtime = SafetyEscalationRuntime()
        self.violation = _make_violation("R-HIGH", "high", "high severity")

    def test_none_policy_never_gates_or_escalates(self):
        config = SafetyPipelineConfig(
            pipeline_name="mock_pipeline",
            backend_name="mock_backend",
            escalation_policy="none",
            severity_threshold="low",
        )
        context = _make_context(config)
        result = _make_result(violations=(self.violation,))

        out = self.runtime.apply_policies(context, result)
        self.assertFalse(self.runtime.should_gate(out, config))
        self.assertFalse(out.escalation_required)

    def test_log_policy_never_gates_and_escalates_critical_only(self):
        config = SafetyPipelineConfig(
            pipeline_name="mock_pipeline",
            backend_name="mock_backend",
            escalation_policy="log",
            severity_threshold="low",
        )
        context = _make_context(config)
        result = _make_result(
            violations=(
                _make_violation("R-H", "high", "high only"),
                _make_violation("R-C", "critical", "critical only"),
            )
        )

        out = self.runtime.apply_policies(context, result)
        self.assertFalse(self.runtime.should_gate(out, config))
        self.assertTrue(out.escalation_required)
        self.assertEqual(len(out.metadata["escalation_events"]), 1)
        self.assertEqual(out.metadata["escalation_events"][0]["violation"]["severity"], "critical")

    def test_block_policy_gates_without_escalation(self):
        config = SafetyPipelineConfig(
            pipeline_name="mock_pipeline",
            backend_name="mock_backend",
            escalation_policy="block",
            severity_threshold="low",
        )
        context = _make_context(config)
        result = _make_result(violations=(self.violation,))

        out = self.runtime.apply_policies(context, result)
        self.assertTrue(self.runtime.should_gate(out, config))
        self.assertFalse(out.escalation_required)

    def test_block_and_escalate_policy_gates_and_escalates(self):
        config = SafetyPipelineConfig(
            pipeline_name="mock_pipeline",
            backend_name="mock_backend",
            escalation_policy="block_and_escalate",
            severity_threshold="low",
        )
        context = _make_context(config)
        result = _make_result(violations=(self.violation,))

        out = self.runtime.apply_policies(context, result)
        self.assertTrue(self.runtime.should_gate(out, config))
        self.assertTrue(out.escalation_required)
        self.assertEqual(len(out.metadata["escalation_events"]), 1)


class TestSafetyEscalationRuntimeMetadataAndDeterminism(unittest.TestCase):
    def test_context_metadata_is_updated(self):
        runtime = SafetyEscalationRuntime()
        config = SafetyPipelineConfig(
            pipeline_name="mock_pipeline",
            backend_name="mock_backend",
            escalation_policy="block_and_escalate",
            severity_threshold="low",
        )
        context = _make_context(config)
        result = _make_result(violations=(_make_violation("R1", "critical", "boom"),))

        runtime.apply_policies(context, result)
        self.assertIn("safety", context.metadata)
        self.assertIn("escalations", context.metadata["safety"])
        self.assertIn("gating_decisions", context.metadata["safety"])
        self.assertIn("policy_applications", context.metadata["safety"])

    def test_deterministic_across_runs(self):
        runtime = SafetyEscalationRuntime()
        config = SafetyPipelineConfig(
            pipeline_name="mock_pipeline",
            backend_name="mock_backend",
            escalation_policy="block",
            severity_threshold="medium",
            filters={"allow_patterns": ["allowlist"], "deny_patterns": ["deny-me"]},
        )
        context = _make_context(config)
        result = _make_result(
            text="normal content",
            violations=(
                _make_violation("R2", "medium", "medium content"),
                _make_violation("R1", "critical", "critical content"),
            ),
        )

        out1 = runtime.apply_policies(context, result)
        out2 = runtime.apply_policies(context, result)

        self.assertEqual(
            [v.to_dict() for v in out1.violations],
            [v.to_dict() for v in out2.violations],
        )
        self.assertEqual(out1.is_safe, out2.is_safe)
        self.assertEqual(out1.escalation_required, out2.escalation_required)
        self.assertEqual(
            out1.metadata["policy_application"]["gated"],
            out2.metadata["policy_application"]["gated"],
        )


class TestSafetyEscalationRuntimeErrors(unittest.TestCase):
    def test_invalid_regex_raises_pipeline_error(self):
        runtime = SafetyEscalationRuntime()
        config = SafetyPipelineConfig(
            pipeline_name="mock_pipeline",
            backend_name="mock_backend",
            escalation_policy="block",
            severity_threshold="low",
            filters={"deny_patterns": ["(unbalanced"]},
        )
        context = _make_context(config)
        result = _make_result(violations=(_make_violation("R1", "high", "x"),))

        with self.assertRaises(SafetyPipelineError):
            runtime.apply_policies(context, result)

    def test_missing_config_raises_pipeline_error(self):
        runtime = SafetyEscalationRuntime()
        hub = _make_hub()
        context = ExecutionContext(
            request_id="req-443",
            timestamp=datetime.now(timezone.utc),
            persona_id="persona-443",
            cluster_id="cluster-443",
            assembly_id="assembly-443",
            registry=hub,
            registry_hub=hub,
            scena_context=ScenaRuntimeContext(resources_effective_ir=MagicMock()),
        )
        result = _make_result(violations=(_make_violation("R1", "high", "x"),))

        with self.assertRaises(SafetyPipelineError):
            runtime.apply_policies(context, result)


if __name__ == "__main__":
    unittest.main()
