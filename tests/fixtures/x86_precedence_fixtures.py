"""
Shared fixture helpers for X.8.6 tranche test suite.

Provides evaluator stubs, hub factories, and execution context builder
used across domain-split test categories: runtime, runtime_validation,
runtime_failure, runtime_restart, runtime_behaviour, and compatibility.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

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


ROOT = Path(__file__).resolve().parents[2]
TRANCHE_ROOT = ROOT / "fugue_docs" / "tickets" / "tranche-X.8.6"
DECOR_ROOT = ROOT / "fugue_docs" / "decors" / "tranche-X.8.6"


def make_diag(
    *,
    code: str,
    severity: EvaluatorSeverity,
    evaluator: str,
    details: Mapping[str, Any] | None = None,
    message: str = "diagnostic",
) -> EvaluatorDiagnostic:
    return EvaluatorDiagnostic(
        code=code,
        severity=severity,
        evaluator_name=evaluator,
        message=message,
        boundary="x869-suite",
        category="scenas",
        entry_id="run-001",
        details=dict(details or {}),
        provenance=DiagnosticProvenance(
            workspace_id="workspace-a",
            scena_id="run-001",
            registry_entry_id="run-001",
            federated_node_id="node-a",
            posture="production",
            trust_level="trusted",
        ),
    )


@dataclass(frozen=True)
class PassEvaluator(BaseEvaluator):
    evaluator_name: str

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
        return EvaluatorResult(allowed=True)


@dataclass(frozen=True)
class BlockEvaluator(BaseEvaluator):
    evaluator_name: str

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
        return EvaluatorResult(allowed=False)


@dataclass(frozen=True)
class DivergentSecurityEvaluator(BaseEvaluator):
    evaluator_name: str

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
        return EvaluatorResult(
            allowed=True,
            diagnostics=(
                make_diag(
                    code="X7S90",
                    severity=EvaluatorSeverity.INFO,
                    evaluator="security",
                    message="security persona a",
                    details={"provider_id": "provider-a", "persona_id": "persona-a", "node_id": "node-a"},
                ),
                make_diag(
                    code="X7S91",
                    severity=EvaluatorSeverity.INFO,
                    evaluator="security",
                    message="security persona b",
                    details={"provider_id": "provider-a", "persona_id": "persona-b", "node_id": "node-a"},
                ),
            ),
        )


class HubCanonical:
    def _canonical_evaluators(self, invocation_context: EvaluatorInvocationContext):
        if invocation_context == EvaluatorInvocationContext.SCENA_REPLAY_SEALING:
            return (PassEvaluator("replay_sealing"),)
        return (
            PassEvaluator("governance"),
            PassEvaluator("security"),
            PassEvaluator("precedence"),
            PassEvaluator("federation"),
            PassEvaluator("compatibility"),
            PassEvaluator("replay_sealing"),
        )


class HubBlock:
    def _canonical_evaluators(self, invocation_context: EvaluatorInvocationContext):
        if invocation_context == EvaluatorInvocationContext.SCENA_REPLAY_SEALING:
            return (PassEvaluator("replay_sealing"),)
        return (
            PassEvaluator("governance"),
            BlockEvaluator("security"),
            PassEvaluator("precedence"),
            PassEvaluator("federation"),
            PassEvaluator("compatibility"),
            PassEvaluator("replay_sealing"),
        )


class HubDivergent:
    def _canonical_evaluators(self, invocation_context: EvaluatorInvocationContext):
        if invocation_context == EvaluatorInvocationContext.SCENA_REPLAY_SEALING:
            return (PassEvaluator("replay_sealing"),)
        return (
            PassEvaluator("governance"),
            DivergentSecurityEvaluator("security"),
            PassEvaluator("precedence"),
            PassEvaluator("federation"),
            PassEvaluator("compatibility"),
            PassEvaluator("replay_sealing"),
        )


def build_execution_context(
    *,
    registry_hub: Any,
    metadata_overrides: Mapping[str, Any] | None = None,
) -> ExecutionContext:
    context = ExecutionContext(
        request_id="run-001",
        timestamp=datetime(2026, 4, 21, 12, 0, tzinfo=timezone.utc),
        persona_id="persona-a",
        cluster_id="cluster-a",
        assembly_id="assembly-a",
    )
    base_meta = {
        "workspace_id": "workspace-a",
        "posture": "production",
        "trust_level": "trusted",
        "security_level": "hardened",
        "runtime_version": "2.1.0",
        "timestamp_recorded": "2026-04-21T12:00:00+00:00",
        "scena_lifecycle_state": "ACTIVE",
        "scena_config": {"mode": "strict"},
        "scena_parameters": {"temperature": 0.2},
        "required_capabilities": ["cap-a", "cap-b"],
        "provided_capabilities": ["cap-a", "cap-b"],
        "provider_metadata": {"provider-a": {"trust_level": "trusted"}},
        "persona_metadata": {"persona-a": {"trust_level": "trusted"}},
        "pipe_metadata": {"pipe-a": {"trust_level": "trusted"}},
        "allowed_nodes": ["node-a"],
        "routing_policy": "local",
    }
    if metadata_overrides:
        base_meta.update(dict(metadata_overrides))
    context.metadata = base_meta
    context.registry_hub = registry_hub
    return context
