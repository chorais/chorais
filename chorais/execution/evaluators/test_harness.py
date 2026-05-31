"""X.8.2.K — Unified evaluator test harness and determinism helpers."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime
from typing import Any, Callable

from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorDiagnostic,
    EvaluatorContext,
    EvaluatorMetadata,
    EvaluatorResult,
)


@dataclass(frozen=True, slots=True)
class HarnessInput:
    """Immutable harness input payload for deterministic evaluator checks."""

    subject: dict[str, Any]
    metadata: EvaluatorMetadata
    context: EvaluatorContext


@dataclass(frozen=True, slots=True)
class HarnessReport:
    """Determinism report for one evaluator harness run."""

    evaluator_name: str
    output_hashes: tuple[str, ...]
    diagnostic_snapshots: tuple[tuple[tuple[str, str, str, str], ...], ...]


class DeterministicInputFactory:
    """Build deterministic evaluator contexts and timestamp-fixed inputs."""

    @staticmethod
    def context(
        *,
        workspace_id: str = "ws-1",
        posture: str = "production",
        security_level: str = "trusted",
        timestamp: datetime,
    ) -> EvaluatorContext:
        return EvaluatorContext(
            workspace_id=workspace_id,
            posture=posture,
            security_level=security_level,
            timestamp=timestamp,
            federated_context={
                "workspace_id": workspace_id,
                "posture": posture,
                "security_level": security_level,
            },
        )


class MutationGuard:
    """Detect input mutations across evaluator invocations."""

    @staticmethod
    def snapshot(subject: dict[str, Any], metadata: EvaluatorMetadata, context: EvaluatorContext) -> tuple[Any, Any, Any]:
        return (
            deepcopy(subject),
            {
                "metadata_extensions": dict(metadata.metadata_extensions),
                "capability_contracts": dict(metadata.capability_contracts),
                "lifecycle_metadata": dict(metadata.lifecycle_metadata),
                "provenance_metadata": dict(metadata.provenance_metadata),
                "posture_metadata": dict(metadata.posture_metadata),
                "workspace_metadata": dict(metadata.workspace_metadata),
            },
            {
                "workspace_id": context.workspace_id,
                "posture": context.posture,
                "security_level": context.security_level,
                "federated_context": dict(context.federated_context),
                "timestamp": context.timestamp,
                "registry_canonical_hash": context.registry_canonical_hash,
                "scena_canonical_hash": context.scena_canonical_hash,
            },
        )

    @staticmethod
    def assert_unchanged(
        *,
        subject: dict[str, Any],
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
        snapshot: tuple[Any, Any, Any],
    ) -> None:
        subject_before, metadata_before, context_before = snapshot
        assert subject == subject_before
        assert {
            "metadata_extensions": dict(metadata.metadata_extensions),
            "capability_contracts": dict(metadata.capability_contracts),
            "lifecycle_metadata": dict(metadata.lifecycle_metadata),
            "provenance_metadata": dict(metadata.provenance_metadata),
            "posture_metadata": dict(metadata.posture_metadata),
            "workspace_metadata": dict(metadata.workspace_metadata),
        } == metadata_before
        assert {
            "workspace_id": context.workspace_id,
            "posture": context.posture,
            "security_level": context.security_level,
            "federated_context": dict(context.federated_context),
            "timestamp": context.timestamp,
            "registry_canonical_hash": context.registry_canonical_hash,
            "scena_canonical_hash": context.scena_canonical_hash,
        } == context_before


class HashStabilityValidator:
    """Validate deterministic result hash stability across repeated runs."""

    @staticmethod
    def assert_stable(results: tuple[EvaluatorResult, ...]) -> None:
        hashes = tuple(result.canonical_hash() for result in results)
        assert len(set(hashes)) == 1


class DiagnosticStabilityValidator:
    """Validate diagnostic order, code, and provenance stability across runs."""

    @staticmethod
    def snapshot(result: EvaluatorResult) -> tuple[tuple[str, str, str, str], ...]:
        rows: list[tuple[str, str, str, str]] = []
        for diag in result.diagnostics:
            rows.append(
                (
                    diag.code,
                    diag.severity.value,
                    diag.message,
                    str(diag.provenance.canonical_payload()),
                )
            )
        return tuple(rows)

    @staticmethod
    def assert_stable(results: tuple[EvaluatorResult, ...]) -> None:
        snapshots = tuple(DiagnosticStabilityValidator.snapshot(result) for result in results)
        assert len(set(snapshots)) == 1


def run_determinism_harness(
    *,
    evaluator: BaseEvaluator,
    harness_input: HarnessInput,
    runs: int = 3,
    pre_run_hook: Callable[[int], None] | None = None,
) -> HarnessReport:
    """Execute evaluator repeatedly and validate deterministic behavior."""
    if runs < 2:
        raise ValueError("runs must be >= 2 for determinism validation")

    result_list: list[EvaluatorResult] = []
    diagnostic_snapshots: list[tuple[tuple[str, str, str, str], ...]] = []

    for run_index in range(runs):
        if pre_run_hook is not None:
            pre_run_hook(run_index)

        subject = deepcopy(harness_input.subject)
        metadata = harness_input.metadata
        context = harness_input.context
        frozen_snapshot = MutationGuard.snapshot(subject, metadata, context)

        result = evaluator.evaluate(subject=subject, metadata=metadata, context=context)

        MutationGuard.assert_unchanged(
            subject=subject,
            metadata=metadata,
            context=context,
            snapshot=frozen_snapshot,
        )
        result_list.append(result)
        diagnostic_snapshots.append(DiagnosticStabilityValidator.snapshot(result))

    results = tuple(result_list)
    HashStabilityValidator.assert_stable(results)
    DiagnosticStabilityValidator.assert_stable(results)

    return HarnessReport(
        evaluator_name=getattr(evaluator, "evaluator_name", type(evaluator).__name__),
        output_hashes=tuple(result.canonical_hash() for result in results),
        diagnostic_snapshots=tuple(diagnostic_snapshots),
    )


def assert_diagnostics_sorted_by_code(result: EvaluatorResult) -> None:
    """Check deterministic diagnostic ordering by emitted sequence and code shape."""
    codes = [diag.code for diag in result.diagnostics]
    assert all(code.startswith("X7") for code in codes)
    assert codes == sorted(codes) or len(codes) <= 1


def run_pipeline_replay(
    *,
    pipeline_fn: Callable[[], tuple[EvaluatorResult, Any]],
    runs: int = 3,
) -> tuple[tuple[str, ...], tuple[tuple[str, ...], ...]]:
    """Execute a pipeline callback repeatedly and return hash/trace snapshots."""
    hashes: list[str] = []
    traces: list[tuple[str, ...]] = []
    for _ in range(runs):
        result, trace = pipeline_fn()
        hashes.append(result.canonical_hash())
        traces.append(tuple(getattr(trace, "executed_evaluators", ())))
    assert len(set(hashes)) == 1
    assert len(set(traces)) == 1
    return tuple(hashes), tuple(traces)


def diagnostic_signature(diag: EvaluatorDiagnostic) -> tuple[str, str, str, str]:
    """Canonical stable diagnostic signature for differential testing."""
    return (
        diag.code,
        diag.severity.value,
        diag.message,
        str(diag.provenance.canonical_payload()),
    )
