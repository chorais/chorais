"""X.8.3.7 — Runtime diagnostic model tests."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone

import pytest

from chorais.execution import (
    RuntimeDiagnostic,
    RuntimeEvaluatorInvocation,
    RuntimeMetadataBuilder,
    project_runtime_diagnostics,
)
from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    DiagnosticProvenance,
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
)
from chorais.execution.evaluators.pipeline import EvaluatorInvocationContext
from chorais.runtime.context import ExecutionContext
from chorais.scena.execution_envelope import RuntimeBindingContext, build_scena_execution_envelope
from chorais.scena.registry import ScenaCapabilityContract, ScenaConfig


@dataclass(frozen=True)
class _DiagnosticEvaluator(BaseEvaluator):
    evaluator_name: str
    diagnostics: tuple[EvaluatorDiagnostic, ...]

    def evaluate(
        self,
        *,
        subject: object,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        del subject
        del metadata
        del context
        return EvaluatorResult(allowed=True, diagnostics=self.diagnostics)


class _DiagnosticHub:
    def _canonical_evaluators(self, invocation_context: EvaluatorInvocationContext):
        if invocation_context == EvaluatorInvocationContext.SCENA_REPLAY_SEALING:
            return (
                _DiagnosticEvaluator(
                    "replay_sealing",
                    (
                        EvaluatorDiagnostic(
                            code="X7R90",
                            severity=EvaluatorSeverity.INFO,
                            evaluator_name="replay_sealing",
                            message="Replay sealing passed",
                            boundary="runtime",
                            category="scenas",
                            entry_id="run-x837",
                            provenance=DiagnosticProvenance(workspace_id="ws-x837"),
                        ),
                    ),
                ),
            )
        return (
            _DiagnosticEvaluator(
                "governance",
                (
                    EvaluatorDiagnostic(
                        code="X7G91",
                        severity=EvaluatorSeverity.WARN,
                        evaluator_name="governance",
                        message="Governance warning",
                        boundary="runtime",
                        category="scenas",
                        entry_id="run-x837",
                        provenance=DiagnosticProvenance(workspace_id="ws-x837"),
                    ),
                    EvaluatorDiagnostic(
                        code="X7G05",
                        severity=EvaluatorSeverity.ERROR,
                        evaluator_name="governance",
                        message="Governance error",
                        boundary="runtime",
                        category="scenas",
                        entry_id="run-x837",
                        provenance=DiagnosticProvenance(workspace_id="ws-x837"),
                    ),
                ),
            ),
            _DiagnosticEvaluator(
                "security",
                (
                    EvaluatorDiagnostic(
                        code="X7S90",
                        severity=EvaluatorSeverity.INFO,
                        evaluator_name="security",
                        message="Security info",
                        boundary="runtime",
                        category="scenas",
                        entry_id="run-x837",
                        provenance=DiagnosticProvenance(workspace_id="ws-x837"),
                    ),
                ),
            ),
            _DiagnosticEvaluator("precedence", ()),
            _DiagnosticEvaluator("federation", ()),
            _DiagnosticEvaluator("compatibility", ()),
            _DiagnosticEvaluator(
                "replay_sealing",
                (
                    EvaluatorDiagnostic(
                        code="X7R90",
                        severity=EvaluatorSeverity.INFO,
                        evaluator_name="replay_sealing",
                        message="Replay sealing passed",
                        boundary="runtime",
                        category="scenas",
                        entry_id="run-x837",
                        provenance=DiagnosticProvenance(workspace_id="ws-x837"),
                    ),
                ),
            ),
        )


class _StubProvider:
    def invoke(self, request, context):
        del request
        del context
        return {"output": "ok"}


class _StubPipe:
    def __call__(self, input, *, context=None):
        del context
        return input


def _build_execution_context() -> ExecutionContext:
    context = ExecutionContext(
        request_id="run-x837",
        timestamp=datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc),
        persona_id="persona-x837",
        cluster_id="cluster-x837",
        assembly_id="assembly-x837",
    )
    context.metadata = {
        "workspace_id": "ws-x837",
        "posture": "production",
        "trust_level": "trusted",
        "security_level": "trusted",
        "timestamp_recorded": "2026-04-16T10:00:00+00:00",
        "runtime_version": "1.0.0",
        "scena_lifecycle_state": "ACTIVE",
        "required_capabilities": ["cap-a"],
        "provided_capabilities": ["cap-a"],
    }
    context.registry_hub = _DiagnosticHub()
    return context


def _build_envelope_hub() -> object:
    return (
        RuntimeRegistryHubBuilder()
        .with_provider("openai", _StubProvider(), identity_version="1.0")
        .with_persona("analyst@1.0", {"name": "analyst"})
        .with_pipe("sanitize", _StubPipe(), identity_version="1.0")
        .with_scena_entry(
            "run-x837-env",
            ScenaConfig(
                run_id="run-x837-env",
                assembly_id="asm.x837",
                parameters_hash="sha256:x837",
                created_at=datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc),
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
            metadata_extensions={
                "governance_contract": {
                    "workspace_id": "ws-x837",
                    "execution_allowed": True,
                    "allowed_operations": ["scena_execution", "registry_resolution"],
                    "allowed_registry_categories": ["scenas"],
                    "allowed_assets": ["run-x837-env"],
                    "allowed_scena_states": ["ACTIVE"],
                },
                "security_contract": {
                    "trust_level": "trusted",
                    "workspace_id": "ws-x837",
                    "allowed_postures": ["production", "restricted", "open", "audit"],
                    "allow_remote_execution": False,
                },
                "precedence_contract": {
                    "source_type_priority": {"workspace": 0},
                    "rank_bounds": {"min": 0, "max": 1024},
                    "conflict_resolution_strategy": "deterministic_tiebreak",
                },
                "federation_contract": {
                    "federation_boundary": "local",
                    "allowed_execution_locations": ["local"],
                    "federated_trust_level": "trusted",
                },
                "provenance_contract": {
                    "source_type": "workspace",
                    "source_id": "workspace:ws-x837",
                    "workspace_id": "ws-x837",
                    "trust_level": "trusted",
                },
                "scena_lifecycle_contract": {
                    "state": "ACTIVE",
                    "storage_tier": "HOT",
                },
            },
        )
        .build()
    )


def test_project_runtime_diagnostics_orders_canonically() -> None:
    execution_context = _build_execution_context()
    runtime_metadata = RuntimeMetadataBuilder.build(
        execution_context,
        scena_canonical_hash="scena-hash-x837",
        registry_canonical_hash="registry-hash-x837",
    )
    diagnostics = (
        EvaluatorDiagnostic(
            code="X7S90",
            severity=EvaluatorSeverity.INFO,
            evaluator_name="security",
            message="Security info",
            boundary="runtime",
            category="scenas",
            entry_id="run-x837",
            provenance=DiagnosticProvenance(workspace_id="ws-x837"),
        ),
        EvaluatorDiagnostic(
            code="X7G91",
            severity=EvaluatorSeverity.WARN,
            evaluator_name="governance",
            message="Governance warn",
            boundary="runtime",
            category="scenas",
            entry_id="run-x837",
            provenance=DiagnosticProvenance(workspace_id="ws-x837"),
        ),
        EvaluatorDiagnostic(
            code="X7G05",
            severity=EvaluatorSeverity.ERROR,
            evaluator_name="governance",
            message="Governance error",
            boundary="runtime",
            category="scenas",
            entry_id="run-x837",
            provenance=DiagnosticProvenance(workspace_id="ws-x837"),
        ),
    )

    projected = project_runtime_diagnostics(diagnostics=diagnostics, runtime_metadata=runtime_metadata)

    assert [item.code for item in projected] == ["X7S90", "X7G05", "X7G91"]
    assert [item.posture_domain for item in projected] == ["security", "governance", "governance"]
    assert all(item.timestamp_recorded == "2026-04-16T10:00:00+00:00" for item in projected)


def test_runtime_diagnostic_is_immutable_and_hash_stable() -> None:
    diagnostic = RuntimeDiagnostic(
        code="X7G05",
        severity="ERROR",
        message="Governance error",
        evaluator="governance",
        posture_domain="governance",
        provenance=("evaluator:governance", "scena:abc"),
        timestamp_recorded="2026-04-16T10:00:00+00:00",
    )

    with pytest.raises((AttributeError, TypeError)):
        diagnostic.code = "X7G06"

    assert diagnostic.canonical_payload() == diagnostic.canonical_payload()


def test_runtime_invocation_returns_canonical_runtime_diagnostics() -> None:
    execution_context = _build_execution_context()

    result = RuntimeEvaluatorInvocation.invoke_execution(
        execution_context,
        scena_canonical_hash="scena-hash-x837",
        registry_canonical_hash="registry-hash-x837",
    )

    assert result.diagnostics
    assert all(isinstance(item, RuntimeDiagnostic) for item in result.diagnostics)
    assert [item.code for item in result.diagnostics] == ["X7S90", "X7G05", "X7G91", "X7R90"]


def test_execution_envelope_captures_runtime_diagnostics_deterministically() -> None:
    hub = _build_envelope_hub()
    binding_context = RuntimeBindingContext(
        hub=hub,
        workspace_id="ws-x837",
        posture="production",
        security_level="trusted",
        timestamp=datetime(2026, 4, 16, 10, 0, tzinfo=timezone.utc),
        environment={"runtime_version": "1.0.0", "timestamp_recorded": "2026-04-16T10:00:00+00:00"},
    )

    envelope_a = build_scena_execution_envelope("run-x837-env", binding_context=binding_context)
    envelope_b = build_scena_execution_envelope("run-x837-env", binding_context=binding_context)

    assert envelope_a.evaluator_diagnostics
    assert all(isinstance(item, RuntimeDiagnostic) for item in envelope_a.evaluator_diagnostics)
    assert [item.code for item in envelope_a.evaluator_diagnostics] == [item.code for item in envelope_b.evaluator_diagnostics]
    assert envelope_a.envelope_hash == envelope_b.envelope_hash
