"""X.8.2.L — Evaluator cross-interaction contract tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.evaluators.contract import (
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
)
from chorais.execution.evaluators.pipeline import (
    EvaluatorInvocationContext,
    EvaluatorPipelineContractError,
    run_evaluator_pipeline,
)
from chorais.scena.execution_envelope import RuntimeBindingContext, build_scena_execution_envelope
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig


class _RecorderEvaluator:
    evaluator_name = ""

    def __init__(self, *, log: list[tuple[str, Any]], result: EvaluatorResult | None = None) -> None:
        self._log = log
        self._result = result or EvaluatorResult(allowed=True)

    def evaluate(
        self,
        *,
        subject: Any,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        self._log.append((self.evaluator_name, subject))
        assert isinstance(metadata, EvaluatorMetadata)
        assert isinstance(context, EvaluatorContext)
        return self._result


class _GovernanceEvaluator(_RecorderEvaluator):
    evaluator_name = "governance"


class _SecurityEvaluator(_RecorderEvaluator):
    evaluator_name = "security"


class _PrecedenceEvaluator(_RecorderEvaluator):
    evaluator_name = "precedence"


class _FederationEvaluator(_RecorderEvaluator):
    evaluator_name = "federation"


class _CompatibilityEvaluator(_RecorderEvaluator):
    evaluator_name = "compatibility"


class _ReplaySealingEvaluator(_RecorderEvaluator):
    evaluator_name = "replay_sealing"


class _MutatingSubjectEvaluator(_RecorderEvaluator):
    evaluator_name = "security"

    def evaluate(
        self,
        *,
        subject: Any,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        del metadata
        del context
        subject["id"] = "mutated-id"
        return EvaluatorResult(allowed=True)


class _MutatingMetadataEvaluator(_RecorderEvaluator):
    evaluator_name = "security"

    def evaluate(
        self,
        *,
        subject: Any,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        del subject
        del context
        metadata.metadata_extensions["mutable"]["updated"] = True
        return EvaluatorResult(allowed=True)


class _MutatingContextEvaluator(_RecorderEvaluator):
    evaluator_name = "security"

    def evaluate(
        self,
        *,
        subject: Any,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        del subject
        del metadata
        context.federated_context["routing"]["node"] = "other"
        return EvaluatorResult(allowed=True)


class _StubProvider:
    def invoke(self, request: Any, context: Any) -> dict[str, Any]:
        del request
        del context
        return {"output": "ok"}


class _StubPipe:
    def __call__(self, input: Any, *, context: Any = None) -> Any:
        del context
        return input


def _base_metadata() -> EvaluatorMetadata:
    return EvaluatorMetadata(
        metadata_extensions={"mutable": {"updated": False}},
        capability_contracts={"capabilities_contract": {}},
        lifecycle_metadata={"state": "ACTIVE"},
        provenance_metadata={"source_type": "workspace", "source_id": "workspace:ws-1"},
        posture_metadata={"posture": "production", "security_level": "trusted"},
        workspace_metadata={"workspace_id": "ws-1"},
    )


def _base_context() -> EvaluatorContext:
    return EvaluatorContext(
        workspace_id="ws-1",
        posture="production",
        security_level="trusted",
        federated_context={"routing": {"node": "local"}},
        timestamp=datetime(2026, 4, 16, 8, 0, tzinfo=timezone.utc),
        registry_canonical_hash="reg-hash",
        scena_canonical_hash="scena-hash",
    )


def test_subject_mutation_is_rejected() -> None:
    log: list[tuple[str, Any]] = []
    with pytest.raises(EvaluatorPipelineContractError, match="mutated subject"):
        run_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
            evaluators=(
                _GovernanceEvaluator(log=log),
                _MutatingSubjectEvaluator(log=log),
                _PrecedenceEvaluator(log=log),
                _FederationEvaluator(log=log),
                _CompatibilityEvaluator(log=log),
                _ReplaySealingEvaluator(log=log),
            ),
            subject={"id": "entry-1", "candidates": [{"id": "entry-1"}]},
            metadata=_base_metadata(),
            context=_base_context(),
        )


def test_metadata_mutation_is_rejected() -> None:
    log: list[tuple[str, Any]] = []
    with pytest.raises(EvaluatorPipelineContractError, match="mutated metadata"):
        run_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
            evaluators=(
                _GovernanceEvaluator(log=log),
                _MutatingMetadataEvaluator(log=log),
                _PrecedenceEvaluator(log=log),
                _FederationEvaluator(log=log),
                _CompatibilityEvaluator(log=log),
                _ReplaySealingEvaluator(log=log),
            ),
            subject={"id": "entry-1", "candidates": [{"id": "entry-1"}]},
            metadata=_base_metadata(),
            context=_base_context(),
        )


def test_context_mutation_is_rejected() -> None:
    log: list[tuple[str, Any]] = []
    with pytest.raises(EvaluatorPipelineContractError, match="mutated context"):
        run_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
            evaluators=(
                _GovernanceEvaluator(log=log),
                _MutatingContextEvaluator(log=log),
                _PrecedenceEvaluator(log=log),
                _FederationEvaluator(log=log),
                _CompatibilityEvaluator(log=log),
                _ReplaySealingEvaluator(log=log),
            ),
            subject={"id": "entry-1", "candidates": [{"id": "entry-1"}]},
            metadata=_base_metadata(),
            context=_base_context(),
        )


def test_precedence_transformed_subject_is_propagated_without_metadata_change() -> None:
    log: list[tuple[str, Any]] = []
    transformed = {"id": "winner", "candidates": [{"id": "winner"}]}
    result, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=(
            _GovernanceEvaluator(log=log),
            _SecurityEvaluator(log=log),
            _PrecedenceEvaluator(log=log, result=EvaluatorResult(allowed=True, transformed_subject=transformed)),
            _FederationEvaluator(log=log),
            _CompatibilityEvaluator(log=log),
            _ReplaySealingEvaluator(log=log),
        ),
        subject={"id": "entry-1", "candidates": [{"id": "entry-1"}]},
        metadata=_base_metadata(),
        context=_base_context(),
    )

    assert result.allowed is True
    assert result.transformed_subject == transformed
    assert log[3][1] == transformed
    assert trace.cross_interaction_validated is True
    assert trace.metadata_fingerprint
    assert trace.context_fingerprint


def test_diagnostics_preserve_emission_order() -> None:
    log: list[tuple[str, Any]] = []
    governance_diag = EvaluatorDiagnostic(
        code="X7G41",
        severity=EvaluatorSeverity.WARN,
        evaluator_name="governance",
        message="first",
        boundary="x82l_test",
        category="providers",
        entry_id="entry-1",
    )
    security_diag = EvaluatorDiagnostic(
        code="X7S09",
        severity=EvaluatorSeverity.INFO,
        evaluator_name="security",
        message="second",
        boundary="x82l_test",
        category="providers",
        entry_id="entry-1",
    )
    compatibility_diag = EvaluatorDiagnostic(
        code="X7CP03",
        severity=EvaluatorSeverity.WARN,
        evaluator_name="compatibility",
        message="third",
        boundary="x82l_test",
        category="providers",
        entry_id="entry-1",
    )

    result, _ = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=(
            _GovernanceEvaluator(log=log, result=EvaluatorResult(allowed=True, diagnostics=(governance_diag,))),
            _SecurityEvaluator(log=log, result=EvaluatorResult(allowed=True, diagnostics=(security_diag,))),
            _PrecedenceEvaluator(log=log),
            _FederationEvaluator(log=log),
            _CompatibilityEvaluator(log=log, result=EvaluatorResult(allowed=True, diagnostics=(compatibility_diag,))),
            _ReplaySealingEvaluator(log=log),
        ),
        subject={"id": "entry-1", "candidates": [{"id": "entry-1"}]},
        metadata=_base_metadata(),
        context=_base_context(),
    )

    assert [diag.message for diag in result.diagnostics] == ["first", "second", "third"]


def test_cross_interaction_trace_is_deterministic_for_identical_inputs() -> None:
    log_a: list[tuple[str, Any]] = []
    log_b: list[tuple[str, Any]] = []

    args = dict(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        subject={"id": "entry-1", "candidates": [{"id": "entry-1"}]},
        metadata=_base_metadata(),
        context=_base_context(),
    )

    result_a, trace_a = run_evaluator_pipeline(
        evaluators=(
            _GovernanceEvaluator(log=log_a),
            _SecurityEvaluator(log=log_a),
            _PrecedenceEvaluator(log=log_a),
            _FederationEvaluator(log=log_a),
            _CompatibilityEvaluator(log=log_a),
            _ReplaySealingEvaluator(log=log_a),
        ),
        **args,
    )
    result_b, trace_b = run_evaluator_pipeline(
        evaluators=(
            _GovernanceEvaluator(log=log_b),
            _SecurityEvaluator(log=log_b),
            _PrecedenceEvaluator(log=log_b),
            _FederationEvaluator(log=log_b),
            _CompatibilityEvaluator(log=log_b),
            _ReplaySealingEvaluator(log=log_b),
        ),
        **args,
    )

    assert result_a.canonical_hash() == result_b.canonical_hash()
    assert trace_a.subject_fingerprint == trace_b.subject_fingerprint
    assert trace_a.metadata_fingerprint == trace_b.metadata_fingerprint
    assert trace_a.context_fingerprint == trace_b.context_fingerprint


def _hub_with_scena() -> Any:
    return (
        RuntimeRegistryHubBuilder()
        .with_provider("openai", _StubProvider(), identity_version="1.0")
        .with_persona("analyst@1.0", {"name": "analyst"})
        .with_pipe("sanitize", _StubPipe(), identity_version="1.0")
        .with_scena_entry(
            "run-x82l-env",
            ScenaConfig(
                run_id="run-x82l-env",
                assembly_id="asm.cross",
                parameters_hash="sha256:xyz",
                created_at=datetime(2026, 4, 16, 8, 0, tzinfo=timezone.utc),
                owner="tester",
                version="1.0.0",
                posture="production",
            ),
            capabilities=ScenaCapabilityContract(
                required_providers=frozenset({"openai"}),
                required_personas=frozenset({"analyst@1.0"}),
                required_pipes=frozenset({"sanitize"}),
                supports_streaming=True,
            ),
            metadata_extensions={"governance_contract": {"workspace_id": "ws-1"}},
        )
        .build()
    )


def test_registry_hub_records_cross_interaction_validation_on_resolution() -> None:
    hub = RuntimeRegistryHubBuilder().with_provider("openai", _StubProvider(), identity_version="1.0").build()

    _ = hub.get_entry("providers", "openai")

    trace = hub.evaluator_traces["registry_entry_resolution"]
    assert trace["cross_interaction_validated"] is True
    assert isinstance(trace["subject_fingerprint"], str)
    assert isinstance(trace["metadata_fingerprint"], str)
    assert isinstance(trace["context_fingerprint"], str)


def test_execution_envelope_path_records_cross_interaction_validation() -> None:
    hub = _hub_with_scena()

    envelope = build_scena_execution_envelope(
        "run-x82l-env",
        binding_context=RuntimeBindingContext(
            hub=hub,
            workspace_id="ws-1",
            posture="production",
            security_level="trusted",
            parameters={"temperature": 0.2},
            environment={"network": True},
        ),
    )

    assert envelope.run_id == "run-x82l-env"
    trace = hub.evaluator_traces["scena_execution_envelope"]
    assert trace["cross_interaction_validated"] is True


def test_boundary_diagnostics_preserve_pipeline_order() -> None:
    hub = RuntimeRegistryHubBuilder().with_provider("openai", _StubProvider(), identity_version="1.0").build()
    first = EvaluatorDiagnostic(
        code="X7G42",
        severity=EvaluatorSeverity.INFO,
        evaluator_name="governance",
        message="first",
        boundary="x82l_test",
        category="providers",
        entry_id="openai",
    )
    second = EvaluatorDiagnostic(
        code="X7S43",
        severity=EvaluatorSeverity.INFO,
        evaluator_name="security",
        message="second",
        boundary="x82l_test",
        category="providers",
        entry_id="openai",
    )

    hub._record_evaluator_diagnostics(  # noqa: SLF001
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        category="providers",
        entry_id="openai",
        result=EvaluatorResult(allowed=True, diagnostics=(first, second)),
    )

    scoped = [
        item
        for item in hub.boundary_diagnostics
        if item.get("details", {}).get("invocation_context") == "registry_entry_resolution"
    ]
    assert [item["message"] for item in scoped[-2:]] == ["first", "second"]
