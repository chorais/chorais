"""X.8.3.1/X.8.3.2 tests for runtime evaluator invocation and model surfaces."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

import pytest

from chorais.execution import (
    PrecedenceResultState,
    RuntimeDeterminismError,
    RuntimePostureConstructionError,
    RuntimeContext,
    RuntimeContextBuilder,
    RuntimeEvaluatorInvocation,
    RuntimeEvaluatorInvocationError,
    RuntimeMetadata,
    RuntimeMetadataBuilder,
)
from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
)
from chorais.execution.evaluators.pipeline import EvaluatorInvocationContext
from chorais.runtime.context import ExecutionContext


@dataclass(frozen=True)
class _PassEvaluator(BaseEvaluator):
    evaluator_name: str

    def evaluate(
        self,
        *,
        subject: object,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        return EvaluatorResult(allowed=True)


@dataclass(frozen=True)
class _BlockEvaluator(BaseEvaluator):
    evaluator_name: str

    def evaluate(
        self,
        *,
        subject: object,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        return EvaluatorResult(allowed=False)


@dataclass(frozen=True)
class _DivergentSecurityEvaluator(BaseEvaluator):
    evaluator_name: str

    def evaluate(
        self,
        *,
        subject: object,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        diag_a = EvaluatorDiagnostic(
            code="X7S90",
            severity=EvaluatorSeverity.INFO,
            evaluator_name="security",
            message="security ok persona a",
            boundary="x868-runtime-test",
            category="scenas",
            entry_id="run-001",
            details={"provider_id": "provider-a", "persona_id": "persona-a", "node_id": "node-a"},
        )
        diag_b = EvaluatorDiagnostic(
            code="X7S91",
            severity=EvaluatorSeverity.INFO,
            evaluator_name="security",
            message="security ok persona b",
            boundary="x868-runtime-test",
            category="scenas",
            entry_id="run-001",
            details={"provider_id": "provider-a", "persona_id": "persona-b", "node_id": "node-a"},
        )
        return EvaluatorResult(allowed=True, diagnostics=(diag_a, diag_b))


class _HubWithCanonicalEvaluators:
    def _canonical_evaluators(self, invocation_context: EvaluatorInvocationContext):
        if invocation_context == EvaluatorInvocationContext.SCENA_REPLAY_SEALING:
            return (_PassEvaluator("replay_sealing"),)
        return (
            _PassEvaluator("governance"),
            _PassEvaluator("security"),
            _PassEvaluator("precedence"),
            _PassEvaluator("federation"),
            _PassEvaluator("compatibility"),
            _PassEvaluator("replay_sealing"),
        )


class _HubWithBlock:
    def _canonical_evaluators(self, invocation_context: EvaluatorInvocationContext):
        if invocation_context == EvaluatorInvocationContext.SCENA_REPLAY_SEALING:
            return (_PassEvaluator("replay_sealing"),)
        return (
            _PassEvaluator("governance"),
            _BlockEvaluator("security"),
            _PassEvaluator("precedence"),
            _PassEvaluator("federation"),
            _PassEvaluator("compatibility"),
            _PassEvaluator("replay_sealing"),
        )


class _HubWithDivergentSecurity:
    def _canonical_evaluators(self, invocation_context: EvaluatorInvocationContext):
        if invocation_context == EvaluatorInvocationContext.SCENA_REPLAY_SEALING:
            return (_PassEvaluator("replay_sealing"),)
        return (
            _PassEvaluator("governance"),
            _DivergentSecurityEvaluator("security"),
            _PassEvaluator("precedence"),
            _PassEvaluator("federation"),
            _PassEvaluator("compatibility"),
            _PassEvaluator("replay_sealing"),
        )


def _build_execution_context() -> ExecutionContext:
    context = ExecutionContext(
        request_id="run-001",
        timestamp=datetime(2026, 4, 16, 10, 0, 0, tzinfo=timezone.utc),
        persona_id="persona-a",
        cluster_id="cluster-a",
        assembly_id="assembly-a",
    )
    context.metadata = {
        "workspace_id": "workspace-a",
        "posture": "production",
        "governance_profile_id": "gov-default",
        "trust_level": "trusted",
        "security_level": "hardened",
        "runtime_version": "2.1.0",
        "governance_schema_version": "chorais-governance:1.0.0",
        "governanceMetadata": {
            "governanceId": "gov-default",
            "governance_schema_version": "chorais-governance:1.0.0",
            "namespace": "scena",
            "policySet": "gov-default",
        },
        "timestamp_recorded": "2026-04-16T10:00:00+00:00",
        "scena_lifecycle_state": "ACTIVE",
        "scena_config": {"mode": "strict"},
        "scena_parameters": {"temperature": 0.2},
        "required_capabilities": ["cap-a", "cap-b"],
        "provided_capabilities": ["cap-b", "cap-a"],
    }
    context.registry_hub = _HubWithCanonicalEvaluators()
    return context


def test_runtime_metadata_builder_constructs_canonical_model() -> None:
    execution_context = _build_execution_context()

    metadata = RuntimeMetadataBuilder.build(
        execution_context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        scena_id="scena-001",
        provider_metadata={"provider": "mock"},
        persona_metadata={"persona": "assistant"},
        pipe_metadata={"pipe": "json"},
        federated=False,
    )

    assert isinstance(metadata, RuntimeMetadata)
    assert metadata.execution.workspace_id == "workspace-a"
    assert metadata.execution.runtime_mode == "local"
    assert metadata.scena.scena_hash == "scena-hash-123"
    assert metadata.registry.registry_hash == "registry-hash-456"
    assert metadata.capabilities.required_capabilities == ("cap-a", "cap-b")
    assert metadata.capabilities.provided_capabilities == ("cap-a", "cap-b")
    assert metadata.posture.governance.governance_mode == "standard"
    assert metadata.posture.compatibility.compatibility_mode == "standard"
    assert metadata.posture.security.security_level in {"trusted", "guest", "untrusted"}
    assert metadata.posture.security.loader_trust in {0, 1, 2}
    assert metadata.posture.security.provider_trust in {0, 1, 2}
    assert metadata.posture.security.persona_trust in {0, 1, 2}
    assert metadata.posture.security.pipe_trust in {0, 1, 2}
    assert metadata.posture.security.federated_trust in {0, 1, 2}


def test_runtime_metadata_builder_rejects_non_active_lifecycle() -> None:
    execution_context = _build_execution_context()
    execution_context.metadata["scena_lifecycle_state"] = "ARCHIVED"

    with pytest.raises(Exception, match="ACTIVE"):
        RuntimeMetadataBuilder.build(execution_context)


def test_runtime_metadata_is_immutable() -> None:
    execution_context = _build_execution_context()
    metadata = RuntimeMetadataBuilder.build(execution_context)

    with pytest.raises((AttributeError, TypeError)):
        metadata.execution.workspace_id = "mutated"

    with pytest.raises(TypeError):
        metadata.scena.scena_parameters["x"] = 1


def test_runtime_context_builder_hash_stable() -> None:
    execution_context = _build_execution_context()

    metadata_a = RuntimeMetadataBuilder.build(
        execution_context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
    )
    metadata_b = RuntimeMetadataBuilder.build(
        execution_context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
    )

    context_a = RuntimeContextBuilder.build(metadata_a, envelope_hash="env-hash-789")
    context_b = RuntimeContextBuilder.build(metadata_b, envelope_hash="env-hash-789")

    assert isinstance(context_a, RuntimeContext)
    assert context_a.canonical_payload() == context_b.canonical_payload()
    assert context_a.canonical_hash() == context_b.canonical_hash()
    assert context_a.posture_hash == metadata_a.posture.canonical_hash()
    assert context_a.security_posture_hash == metadata_a.posture.security.canonical_hash()


def test_runtime_posture_is_immutable() -> None:
    execution_context = _build_execution_context()
    metadata = RuntimeMetadataBuilder.build(execution_context)

    with pytest.raises((AttributeError, TypeError)):
        metadata.posture.governance.governance_mode = "strict"

    with pytest.raises((AttributeError, TypeError)):
        metadata.posture.security.loader_trust = 0


def test_runtime_posture_trust_monotonicity_violation_raises() -> None:
    execution_context = _build_execution_context()
    execution_context.metadata["scena_trust"] = "trusted"
    execution_context.metadata["binding_trust"] = "guest"
    execution_context.metadata["registry_trust"] = "trusted"

    with pytest.raises(RuntimePostureConstructionError, match="Trust levels must be monotonic"):
        RuntimeMetadataBuilder.build(execution_context)


def test_runtime_posture_compatibility_subset_violation_raises() -> None:
    execution_context = _build_execution_context()
    execution_context.metadata["required_capabilities"] = ["cap-a", "cap-c"]
    execution_context.metadata["provided_capabilities"] = ["cap-a"]

    with pytest.raises(RuntimePostureConstructionError, match="required_capabilities subset"):
        RuntimeMetadataBuilder.build(execution_context)


def test_runtime_posture_federated_node_violation_raises() -> None:
    execution_context = _build_execution_context()
    execution_context.metadata["federated_node_id"] = "node-x"
    execution_context.metadata["federated"] = True
    execution_context.metadata["allowed_nodes"] = ["node-y"]
    execution_context.metadata["routing_policy"] = "remote"

    with pytest.raises(RuntimePostureConstructionError, match="Federated node is not allowed"):
        RuntimeMetadataBuilder.build(execution_context)


def test_runtime_posture_security_monotonicity_violation_raises() -> None:
    execution_context = _build_execution_context()
    execution_context.metadata["loader_trust"] = 1
    execution_context.metadata["provider_metadata"] = {
        "openai": {"loader_trust_level": "trusted"}
    }
    execution_context.metadata["persona_metadata"] = {
        "analyst@1.0": {"loader_trust_level": "trusted"}
    }
    execution_context.metadata["pipe_metadata"] = {
        "sanitize": {"loader_trust_level": "trusted"}
    }

    with pytest.raises(RuntimePostureConstructionError, match="loader >= provider >= persona >= pipe"):
        RuntimeMetadataBuilder.build(
            execution_context,
            provider_metadata={"openai": {"loader_trust_level": "trusted"}},
            persona_metadata={"analyst@1.0": {"loader_trust_level": "trusted"}},
            pipe_metadata={"sanitize": {"loader_trust_level": "trusted"}},
        )


def test_runtime_invocation_pre_execution_passes() -> None:
    execution_context = _build_execution_context()

    result = RuntimeEvaluatorInvocation.invoke_pre_execution(
        execution_context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
    )

    assert result.allowed is True
    assert result.blocked is False
    assert result.runtime_metadata is not None
    assert result.runtime_context is not None
    assert result.determinism_evidence is not None


def test_runtime_invocation_keeps_ungoverned_flow_without_defaults() -> None:
    execution_context = _build_execution_context()
    execution_context.metadata.pop("governance_schema_version")
    execution_context.metadata.pop("governanceMetadata")

    result = RuntimeEvaluatorInvocation.invoke_execution(
        execution_context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )

    assert result.allowed is True
    assert result.canonical_runtime_steps
    step = result.canonical_runtime_steps[0]
    # G3-T2 governance schema version convergence: ungoverned flows remain
    # ungoverned unless explicit/default schema posture is provided.
    assert step.governanceMetadata is None


def test_runtime_invocation_determinism_fingerprint_is_stable() -> None:
    execution_context_a = _build_execution_context()
    execution_context_b = _build_execution_context()

    result_a = RuntimeEvaluatorInvocation.invoke_execution(
        execution_context_a,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )
    result_b = RuntimeEvaluatorInvocation.invoke_execution(
        execution_context_b,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )

    assert result_a.determinism_evidence is not None
    assert result_b.determinism_evidence is not None
    assert result_a.determinism_evidence.input_fingerprint == result_b.determinism_evidence.input_fingerprint
    assert result_a.determinism_evidence.output_fingerprint == result_b.determinism_evidence.output_fingerprint


def test_runtime_invocation_execution_can_block() -> None:
    execution_context = _build_execution_context()
    execution_context.registry_hub = _HubWithBlock()

    result = RuntimeEvaluatorInvocation.invoke_execution(
        execution_context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
    )

    assert result.allowed is False
    assert result.blocked is True


def test_runtime_invocation_binds_authoritative_outcome_to_behavioural_matrix() -> None:
    execution_context = _build_execution_context()

    result = RuntimeEvaluatorInvocation.invoke_execution(
        execution_context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )

    assert result.precedence_arbitration is not None
    assert result.behavioural_matrix_binding is not None
    assert result.behavioural_matrix_binding.get("mode") == "authoritative"
    assert result.behavioural_matrix_result is not None
    assert result.behavioural_matrix_result.get("evaluation_result") == "pass"
    assert result.behavioural_trace is not None
    assert result.behavioural_trace.get("determinism_hash") == result.behavioural_matrix_result.get("behavioral_determinism_hash")
    authoritative = dict(result.behavioural_matrix_binding.get("authoritative_outcome", {}))
    assert "evaluator_name" in authoritative
    assert "suppressed" not in authoritative
    assert "ambiguous" not in authoritative


def test_runtime_invocation_propagates_escalation_to_behavioural_matrix() -> None:
    execution_context = _build_execution_context()
    execution_context.registry_hub = _HubWithDivergentSecurity()

    result = RuntimeEvaluatorInvocation.invoke_execution(
        execution_context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )

    assert result.precedence_arbitration is not None
    assert result.precedence_arbitration.terminal_state == PrecedenceResultState.ESCALATE
    assert result.behavioural_matrix_binding is not None
    assert result.behavioural_matrix_binding.get("mode") == "escalate"
    assert result.behavioural_matrix_result is not None
    assert result.behavioural_matrix_result.get("evaluation_result") == "escalate"
    escalation = dict(result.behavioural_matrix_binding.get("escalation", {}))
    assert escalation.get("reason") == "provider_persona_node_divergence_unresolved"
    assert isinstance(escalation.get("suppressed_candidates"), list)
    assert isinstance(escalation.get("ambiguous_candidates"), list)


def test_runtime_invocation_post_execution_replay_context() -> None:
    execution_context = _build_execution_context()

    result = RuntimeEvaluatorInvocation.invoke_post_execution(
        execution_context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
        envelope_canonical_hash="env-hash-789",
    )

    assert result.allowed is True
    assert result.runtime_context is not None
    assert result.runtime_context.envelope_hash == "env-hash-789"


def test_runtime_invocation_post_execution_requires_envelope_hash() -> None:
    execution_context = _build_execution_context()

    with pytest.raises(RuntimeDeterminismError, match="requires envelope_hash"):
        RuntimeEvaluatorInvocation.invoke_post_execution(
            execution_context,
            scena_canonical_hash="scena-hash-123",
            registry_canonical_hash="registry-hash-456",
            envelope_canonical_hash=None,
        )


def test_runtime_invocation_rejects_nondeterministic_token_payload() -> None:
    execution_context = _build_execution_context()
    execution_context.metadata["scena_parameters"] = {"seed": "uuid4"}

    with pytest.raises(RuntimeDeterminismError, match="nondeterministic token"):
        RuntimeEvaluatorInvocation.invoke_execution(
            execution_context,
            scena_canonical_hash="scena-hash-123",
            registry_canonical_hash="registry-hash-456",
            envelope_canonical_hash="env-hash-789",
        )


def test_runtime_invocation_requires_registry_hub_canonical_evaluators() -> None:
    execution_context = _build_execution_context()
    execution_context.registry_hub = object()

    with pytest.raises(RuntimeEvaluatorInvocationError, match="canonical evaluators"):
        RuntimeEvaluatorInvocation.invoke_execution(execution_context)


def test_runtime_metadata_to_evaluator_metadata_contains_runtime_payload() -> None:
    execution_context = _build_execution_context()
    metadata = RuntimeMetadataBuilder.build(
        execution_context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
    )

    evaluator_metadata = metadata.to_evaluator_metadata()

    assert "runtime_metadata" in evaluator_metadata.metadata_extensions
    assert "authoritative_security_posture" in evaluator_metadata.metadata_extensions
    assert "security_posture_hash" in evaluator_metadata.posture_metadata
    assert evaluator_metadata.provenance_metadata["scena_hash"] == "scena-hash-123"
    assert evaluator_metadata.provenance_metadata["registry_hash"] == "registry-hash-456"


def test_runtime_context_to_evaluator_context_projects_fields() -> None:
    execution_context = _build_execution_context()
    metadata = RuntimeMetadataBuilder.build(
        execution_context,
        scena_canonical_hash="scena-hash-123",
        registry_canonical_hash="registry-hash-456",
    )
    runtime_context = RuntimeContextBuilder.build(metadata)

    evaluator_context = runtime_context.to_evaluator_context(
        timestamp=execution_context.timestamp,
        security_level=metadata.execution.runtime_security_level,
    )

    assert evaluator_context.workspace_id == "workspace-a"
    assert evaluator_context.posture == "production"
    assert evaluator_context.security_level == "hardened"
    assert evaluator_context.scena_canonical_hash == "scena-hash-123"
    assert evaluator_context.registry_canonical_hash == "registry-hash-456"
