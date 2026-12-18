"""
Unit tests for SafetyPipelineRuntime (X.4.4.2).

Tests validate:
- Correct backend resolution via registry hub
- Correct SafetySignal construction with runtime metadata
- Deterministic violation ordering
- Scena severity threshold enforcement
- Scena allow/deny filter behaviour
- Escalation policy behaviour
- Gating decisions
- Correct propagation of backend errors
- Correct behavior with mock backends
"""

import unittest
from datetime import datetime, timezone
from unittest.mock import MagicMock

from chorais.execution.registry_errors import SafetyRegistryError
from chorais.execution.hub import RuntimeRegistryHub
from chorais.execution.safety import (
    SafetyBackendResolutionError,
    SafetyOrchestrationError,
    SafetyPipelineRuntime,
)
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContext, ProviderContext, ScenaRuntimeContext
from chorais.safety.registry import SafetyRegistry
from chorais.safety.backend.interface import SafetyBackend
from chorais.safety.models import (
    SafetyPipelineConfig,
    SafetyResult,
    SafetySignal,
    SafetyViolation,
)


# ── Test utilities ────────────────────────────────────────────────────────────


class _DeterministicMockSafetyBackend:
    """Mock backend that produces deterministic violations based on signal text."""

    def __init__(self, name: str = "test_backend"):
        self.name = name

    def evaluate(self, signal: SafetySignal) -> SafetyResult:
        """Return deterministic violations based on signal text content."""
        violations = []

        # Produce violations based on keywords in text
        if "critical" in signal.text.lower():
            violations.append(
                SafetyViolation(
                    rule_id="R-CRITICAL",
                    severity="critical",
                    message="Critical rule violated",
                    evidence={"text": signal.text},
                    source_backend=self.name,
                )
            )

        if "high" in signal.text.lower():
            violations.append(
                SafetyViolation(
                    rule_id="R-HIGH",
                    severity="high",
                    message="High rule violated",
                    evidence={"text": signal.text},
                    source_backend=self.name,
                )
            )

        if "medium" in signal.text.lower():
            violations.append(
                SafetyViolation(
                    rule_id="R-MEDIUM",
                    severity="medium",
                    message="Medium rule violated",
                    evidence={"text": signal.text},
                    source_backend=self.name,
                )
            )

        if "low" in signal.text.lower():
            violations.append(
                SafetyViolation(
                    rule_id="R-LOW",
                    severity="low",
                    message="Low rule violated",
                    evidence={"text": signal.text},
                    source_backend=self.name,
                )
            )

        # Violations are auto-sorted by SafetyResult
        is_safe = len(violations) == 0

        return SafetyResult(
            signal=signal,
            violations=violations,
            is_safe=is_safe,
            escalation_required=False,
            backend_name=self.name,
            pipeline_name="test_pipeline",
            metadata={"mock": True},
        )

    def capabilities(self):
        """Return mock capabilities."""
        from chorais.safety.models import SafetyBackendCapabilities

        return SafetyBackendCapabilities(
            supports_streaming=False,
            supports_batch=True,
            supported_severities=("low", "medium", "high", "critical"),
        )


def _build_runtime_hub(
    *,
    backend_name: str = "test_backend",
    backend: _DeterministicMockSafetyBackend | None = None,
) -> RuntimeRegistryHub:
    providers = ProviderRegistry()
    memory = MemoryRegistry()
    safety = SafetyRegistry()
    # Fail-closed versioning (c588f9b7, ADR-0151): registrations must declare
    # an identity version; this hub predates that requirement.
    safety.register(backend_name, backend or _DeterministicMockSafetyBackend(backend_name), identity_version="1.0")
    return RuntimeRegistryHub(providers=providers, memory=memory, safety=safety)


# ── Test cases ────────────────────────────────────────────────────────────────


class TestSafetyPipelineRuntimeConstruction(unittest.TestCase):
    """Test SafetyPipelineRuntime construction and validation."""

    def test_construction_with_valid_context(self):
        """SafetyPipelineRuntime constructs with valid ExecutionContext."""
        context = self._make_context()
        runtime = SafetyPipelineRuntime(context)
        self.assertIsNotNone(runtime)

    def test_construction_with_none_context(self):
        """SafetyPipelineRuntime raises SafetyOrchestrationError for None context."""
        with self.assertRaises(SafetyOrchestrationError) as cm:
            SafetyPipelineRuntime(None)
        self.assertIn("ExecutionContext cannot be None", str(cm.exception))

    def test_construction_with_missing_registry_hub(self):
        """SafetyPipelineRuntime raises SafetyOrchestrationError if registry is None."""
        context = self._make_context()
        context.registry = None
        context.registry_hub = None
        with self.assertRaises(SafetyOrchestrationError) as cm:
            SafetyPipelineRuntime(context)
        self.assertIn("registry", str(cm.exception))

    # ───────────────────────────────────────────────────────────────────────

    def _make_context(self) -> ExecutionContext:
        """Helper: create a valid ExecutionContext for testing."""
        hub = _build_runtime_hub()

        provider_context = ProviderContext()
        provider_context.active_provider = "test_provider"

        scena_context = ScenaRuntimeContext(
            resources_effective_ir=MagicMock(),
        )

        return ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="test_persona",
            cluster_id="test_cluster",
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
            provider_context=provider_context,
        )


class TestSafetyConfigResolution(unittest.TestCase):
    """Test SafetyPipelineConfig resolution."""

    def test_resolve_config_from_scena_ingress_map(self):
        """SafetyPipelineRuntime resolves config from scena.ingress_map['safety']."""
        context = self._make_context()
        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
            severity_threshold="high",
            escalation_policy="log",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        resolved = runtime._resolve_safety_config()

        self.assertEqual(resolved.pipeline_name, "test_pipeline")
        self.assertEqual(resolved.backend_name, "test_backend")
        self.assertEqual(resolved.severity_threshold, "high")
        self.assertEqual(resolved.escalation_policy, "log")

    def test_resolve_config_from_safety_context(self):
        """SafetyPipelineRuntime resolves config from safety_context['config']."""
        context = self._make_context()
        config = SafetyPipelineConfig(
            pipeline_name="alt_pipeline",
            backend_name="alt_backend",
        )
        context.safety_context["config"] = config

        runtime = SafetyPipelineRuntime(context)
        resolved = runtime._resolve_safety_config()

        self.assertEqual(resolved.pipeline_name, "alt_pipeline")

    def test_resolve_config_raises_when_not_found(self):
        """SafetyPipelineRuntime raises SafetyOrchestrationError if no config found."""
        context = self._make_context()
        runtime = SafetyPipelineRuntime(context)

        with self.assertRaises(SafetyOrchestrationError) as cm:
            runtime._resolve_safety_config()
        self.assertIn("No safety config found", str(cm.exception))

    # ───────────────────────────────────────────────────────────────────────

    def _make_context(self) -> ExecutionContext:
        """Helper: create a valid ExecutionContext for testing."""
        hub = _build_runtime_hub()

        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        return ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="test_persona",
            cluster_id="test_cluster",
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
        )


class TestBackendResolution(unittest.TestCase):
    """Test SafetyPipelineRuntime backend resolution."""

    def test_resolve_backend_via_registry_hub(self):
        """SafetyPipelineRuntime resolves backend via registry_hub.safety.get()."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend("resolved_backend")
        context.registry.safety.register("resolved_backend", backend, identity_version="1.0")

        runtime = SafetyPipelineRuntime(context)
        resolved = runtime._resolve_backend("resolved_backend")

        self.assertIs(resolved, backend)

    def test_resolve_backend_raises_when_not_found(self):
        """SafetyPipelineRuntime raises SafetyBackendResolutionError if backend not in registry."""
        context = self._make_context()

        runtime = SafetyPipelineRuntime(context)

        with self.assertRaises(SafetyBackendResolutionError) as cm:
            runtime._resolve_backend("missing_backend")
        self.assertIn("not registered", str(cm.exception))

    def test_resolve_backend_raises_when_registry_hub_missing(self):
        """SafetyPipelineRuntime raises SafetyOrchestrationError if registry missing on construction."""
        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        context = ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="test_persona",
            cluster_id="test_cluster",
            assembly_id="test_assembly",
            registry=None,
            registry_hub=None,
            scena_context=scena_context,
        )

        with self.assertRaises(SafetyOrchestrationError) as cm:
            SafetyPipelineRuntime(context)
        self.assertIn("registry", str(cm.exception))

    # ───────────────────────────────────────────────────────────────────────

    def _make_context(self) -> ExecutionContext:
        """Helper: create a valid ExecutionContext for testing."""
        hub = _build_runtime_hub()

        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        return ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="test_persona",
            cluster_id="test_cluster",
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
        )


class TestSignalConstruction(unittest.TestCase):
    """Test SafetySignal construction with runtime metadata."""

    def test_construct_signal_with_metadata(self):
        """SafetyPipelineRuntime constructs SafetySignal with runtime metadata."""
        hub = _build_runtime_hub()

        provider_context = ProviderContext()
        provider_context.active_provider = "gpt-4"

        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        context = ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="persona_001",
            cluster_id="cluster_001",
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
            provider_context=provider_context,
        )
        context.trace_id = "trace_001"

        runtime = SafetyPipelineRuntime(context)
        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
        )

        signal = runtime._construct_signal("test text", config)

        self.assertEqual(signal.text, "test text")
        self.assertIn("request_id", signal.metadata)
        self.assertIn("persona_id", signal.metadata)
        self.assertIn("cluster_id", signal.metadata)
        self.assertIn("provider", signal.metadata)
        self.assertIn("trace_id", signal.metadata)
        self.assertEqual(signal.metadata["persona_id"], "persona_001")
        self.assertEqual(signal.metadata["cluster_id"], "cluster_001")
        self.assertEqual(signal.metadata["provider"], "gpt-4")
        self.assertEqual(signal.source, "provider_output")

    def test_construct_signal_empty_text_raises_error(self):
        """SafetyPipelineRuntime raises SafetySignalError for empty text."""
        from chorais.safety.models import SafetySignalError

        context = self._make_context()
        runtime = SafetyPipelineRuntime(context)
        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
        )

        with self.assertRaises(SafetySignalError):
            runtime._construct_signal("", config)

    # ───────────────────────────────────────────────────────────────────────

    def _make_context(self) -> ExecutionContext:
        """Helper: create a valid ExecutionContext for testing."""
        hub = _build_runtime_hub()

        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        return ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id=None,
            cluster_id=None,
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
        )


class TestEvaluateMethod(unittest.TestCase):
    """Test SafetyPipelineRuntime.evaluate()."""

    def test_evaluate_returns_safety_result(self):
        """evaluate() returns a SafetyResult from backend."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        result = runtime.evaluate("no violations here")

        self.assertIsInstance(result, SafetyResult)
        self.assertTrue(result.is_safe)
        self.assertEqual(len(result.violations), 0)

    def test_evaluate_with_violations(self):
        """evaluate() returns violations when backend detects them."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        result = runtime.evaluate("this is CRITICAL and HIGH and MEDIUM")

        self.assertFalse(result.is_safe)
        self.assertEqual(len(result.violations), 3)
        # Violations should be sorted by severity (critical first)
        self.assertEqual(result.violations[0].severity, "critical")
        self.assertEqual(result.violations[1].severity, "high")
        self.assertEqual(result.violations[2].severity, "medium")

    def test_evaluate_updates_context_metadata(self):
        """evaluate() attaches safety metadata to ExecutionContext."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        runtime.evaluate("critical issue")

        self.assertIn("safety_operations", context.metadata)
        self.assertEqual(len(context.metadata["safety_operations"]), 1)
        op = context.metadata["safety_operations"][0]
        self.assertEqual(op["type"], "evaluate")
        self.assertEqual(op["pipeline_name"], "test_pipeline")

    # ───────────────────────────────────────────────────────────────────────

    def _make_context(self) -> ExecutionContext:
        """Helper: create a valid ExecutionContext for testing."""
        hub = _build_runtime_hub()

        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        return ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="test_persona",
            cluster_id="test_cluster",
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
        )


class TestSeverityThresholdFiltering(unittest.TestCase):
    """Test severity threshold enforcement."""

    def test_severity_threshold_high_filters_low_medium(self):
        """Severity threshold 'high' filters out 'low' and 'medium' violations."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
            severity_threshold="high",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        result = runtime.check_and_gate("critical high medium low")

        # Only critical and high should remain
        self.assertEqual(len(result.violations), 2)
        self.assertEqual(result.violations[0].severity, "critical")
        self.assertEqual(result.violations[1].severity, "high")

    def test_severity_threshold_medium_filters_low(self):
        """Severity threshold 'medium' filters out 'low' violations."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
            severity_threshold="medium",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        result = runtime.check_and_gate("medium low")

        self.assertEqual(len(result.violations), 1)
        self.assertEqual(result.violations[0].severity, "medium")

    # ───────────────────────────────────────────────────────────────────────

    def _make_context(self) -> ExecutionContext:
        """Helper: create a valid ExecutionContext for testing."""
        hub = _build_runtime_hub()

        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        return ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="test_persona",
            cluster_id="test_cluster",
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
        )


class TestAllowDenyFilters(unittest.TestCase):
    """Test scena-level allow/deny filter behavior."""

    def test_deny_patterns_filter_violations(self):
        """Deny patterns filter out matching violations."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
            filters={
                "deny_patterns": ["rule violated"],  # Matches "High rule violated" etc
            },
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        result = runtime.evaluate("critical high medium")

        # Deny pattern should filter out all violations matching "rule violated"
        self.assertEqual(len(result.violations), 0)

    def test_allow_patterns_keep_matched_violations(self):
        """Allow patterns keep only violations matching the pattern."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
            filters={
                "allow_patterns": ["critical"],  # Only violations with rule_id containing critical
            },
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        result = runtime.evaluate("critical high medium")

        # Only critical rule should remain
        self.assertEqual(len(result.violations), 1)
        self.assertEqual(result.violations[0].rule_id, "R-CRITICAL")

    # ───────────────────────────────────────────────────────────────────────

    def _make_context(self) -> ExecutionContext:
        """Helper: create a valid ExecutionContext for testing."""
        hub = _build_runtime_hub()

        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        return ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="test_persona",
            cluster_id="test_cluster",
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
        )


class TestEscalationPolicies(unittest.TestCase):
    """Test escalation policy behavior."""

    def test_escalation_policy_none(self):
        """Escalation policy 'none' does not force gating."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
            escalation_policy="none",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        result = runtime.check_and_gate("no violations")

        self.assertTrue(result.is_safe)
        self.assertFalse(result.escalation_required)

    def test_escalation_policy_log(self):
        """Escalation policy 'log' records escalation but doesn't block."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
            escalation_policy="log",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        result = runtime.check_and_gate("critical")

        self.assertFalse(result.is_safe)  # Backend detected violation
        self.assertTrue(result.escalation_required)  # Escalation triggered

    def test_escalation_policy_block(self):
        """Escalation policy 'block' gates unsafe results."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
            escalation_policy="block",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        result = runtime.check_and_gate("critical")

        self.assertFalse(result.is_safe)
        self.assertFalse(result.escalation_required)

    # ───────────────────────────────────────────────────────────────────────

    def _make_context(self) -> ExecutionContext:
        """Helper: create a valid ExecutionContext for testing."""
        hub = _build_runtime_hub()

        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        return ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="test_persona",
            cluster_id="test_cluster",
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
        )


class TestGatingDecisions(unittest.TestCase):
    """Test gating decision logic."""

    def test_gating_blocks_on_violations(self):
        """check_and_gate() blocks (is_safe=False) when violations remain after filtering."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
            escalation_policy="block",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        result = runtime.check_and_gate("critical violation")

        self.assertFalse(result.is_safe)
        self.assertFalse(result.escalation_required)

    def test_gating_allows_on_no_violations(self):
        """check_and_gate() allows (is_safe=True) when no violations remain."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
            escalation_policy="block",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)
        result = runtime.check_and_gate("safe text")

        self.assertTrue(result.is_safe)
        self.assertFalse(result.escalation_required)

    # ───────────────────────────────────────────────────────────────────────

    def _make_context(self) -> ExecutionContext:
        """Helper: create a valid ExecutionContext for testing."""
        hub = _build_runtime_hub()

        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        return ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="test_persona",
            cluster_id="test_cluster",
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
        )


class TestEscalationCreation(unittest.TestCase):
    """Test SafetyEscalation creation."""

    def test_escalate_creates_escalation_event(self):
        """escalate() creates a SafetyEscalation with context snapshot."""
        context = self._make_context()
        runtime = SafetyPipelineRuntime(context)

        violation = SafetyViolation(
            rule_id="R-TEST",
            severity="high",
            message="Test violation",
            source_backend="test_backend",
        )

        escalation = runtime.escalate(violation)

        self.assertEqual(escalation.violation.rule_id, "R-TEST")
        self.assertEqual(escalation.policy, "safety_escalation")
        self.assertIn("request_id", escalation.context_snapshot)
        self.assertIn("persona_id", escalation.context_snapshot)

    def test_escalate_with_custom_policy(self):
        """escalate() accepts custom policy name."""
        context = self._make_context()
        runtime = SafetyPipelineRuntime(context)

        violation = SafetyViolation(
            rule_id="R-TEST",
            severity="critical",
            message="Critical issue",
            source_backend="test_backend",
        )

        escalation = runtime.escalate(violation, policy="custom_policy")

        self.assertEqual(escalation.policy, "custom_policy")

    # ───────────────────────────────────────────────────────────────────────

    def _make_context(self) -> ExecutionContext:
        """Helper: create a valid ExecutionContext for testing."""
        hub = _build_runtime_hub()

        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        return ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="test_persona",
            cluster_id="test_cluster",
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
        )


class TestDeterministicViolationOrdering(unittest.TestCase):
    """Test deterministic violation ordering."""

    def test_violations_ordered_by_severity_then_rule_id(self):
        """Violations are ordered by severity (desc) then rule_id (asc)."""
        context = self._make_context()
        backend = _DeterministicMockSafetyBackend()
        context.registry.safety.register("test_backend", backend, identity_version="1.0")

        config = SafetyPipelineConfig(
            pipeline_name="test_pipeline",
            backend_name="test_backend",
        )
        context.scena_context.ingress_map["safety"] = config

        runtime = SafetyPipelineRuntime(context)

        # Retrieve all violation types in random order from text
        result = runtime.evaluate("low medium high critical")

        # Should be ordered: critical, high, medium, low
        self.assertEqual(result.violations[0].severity, "critical")
        self.assertEqual(result.violations[1].severity, "high")
        self.assertEqual(result.violations[2].severity, "medium")
        self.assertEqual(result.violations[3].severity, "low")

    # ───────────────────────────────────────────────────────────────────────

    def _make_context(self) -> ExecutionContext:
        """Helper: create a valid ExecutionContext for testing."""
        hub = _build_runtime_hub()

        scena_context = ScenaRuntimeContext(resources_effective_ir=MagicMock())

        return ExecutionContext(
            request_id="test-req-001",
            timestamp=datetime.now(timezone.utc),
            persona_id="test_persona",
            cluster_id="test_cluster",
            assembly_id="test_assembly",
            registry=hub,
            registry_hub=hub,
            scena_context=scena_context,
        )


if __name__ == "__main__":
    unittest.main()
