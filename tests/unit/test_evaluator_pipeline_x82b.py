"""X.8.2.B — evaluator invocation pipeline contract tests."""

from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.execution.evaluators.contract import (
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
)
from chorais.execution.evaluators.pipeline import (
    EvaluatorInvocationContext,
    EvaluatorPhase,
    EvaluatorPipelineContractError,
    expected_evaluator_order,
    run_evaluator_pipeline,
)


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


def _base_metadata() -> EvaluatorMetadata:
    return EvaluatorMetadata(metadata_extensions={"k": "v"})


def _base_context() -> EvaluatorContext:
    return EvaluatorContext(
        workspace_id="ws-1",
        posture="default",
        security_level="authorized",
        timestamp=datetime(2026, 4, 15, 11, 0, tzinfo=timezone.utc),
    )


def _all_evaluators(log: list[tuple[str, Any]]) -> tuple[object, ...]:
    return (
        _GovernanceEvaluator(log=log),
        _SecurityEvaluator(log=log),
        _PrecedenceEvaluator(log=log),
        _FederationEvaluator(log=log),
        _CompatibilityEvaluator(log=log),
        _ReplaySealingEvaluator(log=log),
    )


def test_expected_order_locked_for_registry_resolution() -> None:
    assert expected_evaluator_order(EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION) == (
        EvaluatorPhase.GOVERNANCE,
        EvaluatorPhase.SECURITY,
        EvaluatorPhase.PRECEDENCE,
        EvaluatorPhase.FEDERATION,
        EvaluatorPhase.COMPATIBILITY,
        EvaluatorPhase.REPLAY_SEALING,
    )


def test_expected_order_locked_for_scena_creation() -> None:
    assert expected_evaluator_order(EvaluatorInvocationContext.SCENA_CREATION) == (
        EvaluatorPhase.GOVERNANCE,
        EvaluatorPhase.SECURITY,
        EvaluatorPhase.COMPATIBILITY,
        EvaluatorPhase.REPLAY_SEALING,
    )


def test_pipeline_invokes_evaluators_in_canonical_order() -> None:
    log: list[tuple[str, Any]] = []
    result, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=_all_evaluators(log),
        subject={"id": "entry-1"},
        metadata=_base_metadata(),
        context=_base_context(),
    )
    assert result.allowed is True
    assert [name for name, _ in log] == [
        "governance",
        "security",
        "precedence",
        "federation",
        "compatibility",
        "replay_sealing",
    ]
    assert trace.executed_evaluators == tuple(name for name, _ in log)


def test_wrong_order_rejected() -> None:
    log: list[tuple[str, Any]] = []
    evaluators = (
        _SecurityEvaluator(log=log),
        _GovernanceEvaluator(log=log),
        _PrecedenceEvaluator(log=log),
        _FederationEvaluator(log=log),
        _CompatibilityEvaluator(log=log),
        _ReplaySealingEvaluator(log=log),
    )
    with pytest.raises(EvaluatorPipelineContractError, match="ordering mismatch"):
        run_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
            evaluators=evaluators,
            subject={"id": "entry-1"},
            metadata=_base_metadata(),
            context=_base_context(),
        )


def test_hard_block_stops_pipeline_immediately() -> None:
    log: list[tuple[str, Any]] = []
    block_diag = EvaluatorDiagnostic(
        code="X7S90",
        severity=EvaluatorSeverity.BLOCK,
        evaluator_name="security",
        message="blocked",
        boundary="x82b_test",
        category="scenas",
        entry_id="entry-1",
    )
    evaluators = (
        _GovernanceEvaluator(log=log),
        _SecurityEvaluator(log=log, result=EvaluatorResult(allowed=False, diagnostics=(block_diag,))),
        _PrecedenceEvaluator(log=log),
        _FederationEvaluator(log=log),
        _CompatibilityEvaluator(log=log),
        _ReplaySealingEvaluator(log=log),
    )
    result, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=evaluators,
        subject={"id": "entry-1"},
        metadata=_base_metadata(),
        context=_base_context(),
    )
    assert result.allowed is False
    assert [name for name, _ in log] == ["governance", "security"]
    assert trace.executed_evaluators == ("governance", "security")


def test_block_severity_stops_pipeline_even_when_allowed_true() -> None:
    log: list[tuple[str, Any]] = []
    block_diag = EvaluatorDiagnostic(
        code="X7S91",
        severity=EvaluatorSeverity.BLOCK,
        evaluator_name="security",
        message="blocked",
        boundary="x82b_test",
        category="scenas",
        entry_id="entry-1",
    )
    evaluators = (
        _GovernanceEvaluator(log=log),
        _SecurityEvaluator(log=log, result=EvaluatorResult(allowed=True, diagnostics=(block_diag,))),
        _PrecedenceEvaluator(log=log),
        _FederationEvaluator(log=log),
        _CompatibilityEvaluator(log=log),
        _ReplaySealingEvaluator(log=log),
    )
    result, _ = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=evaluators,
        subject={"id": "entry-1"},
        metadata=_base_metadata(),
        context=_base_context(),
    )
    assert result.allowed is False
    assert [name for name, _ in log] == ["governance", "security"]


def test_soft_diagnostics_accumulate_and_continue() -> None:
    log: list[tuple[str, Any]] = []
    warn_1 = EvaluatorDiagnostic(
        code="X7G92",
        severity=EvaluatorSeverity.WARN,
        evaluator_name="governance",
        message="warn-1",
        boundary="x82b_test",
        category="scenas",
        entry_id="entry-1",
    )
    warn_2 = EvaluatorDiagnostic(
        code="X7CP93",
        severity=EvaluatorSeverity.INFO,
        evaluator_name="compatibility",
        message="warn-2",
        boundary="x82b_test",
        category="scenas",
        entry_id="entry-1",
    )
    evaluators = (
        _GovernanceEvaluator(log=log, result=EvaluatorResult(allowed=True, diagnostics=(warn_1,))),
        _SecurityEvaluator(log=log),
        _PrecedenceEvaluator(log=log),
        _FederationEvaluator(log=log),
        _CompatibilityEvaluator(log=log, result=EvaluatorResult(allowed=True, diagnostics=(warn_2,))),
        _ReplaySealingEvaluator(log=log),
    )
    result, _ = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=evaluators,
        subject={"id": "entry-1"},
        metadata=_base_metadata(),
        context=_base_context(),
    )
    assert result.allowed is True
    assert [d.code for d in result.diagnostics] == ["X7G92", "X7CP93"]
    assert len(log) == 6


def test_precedence_transform_becomes_input_to_later_evaluators() -> None:
    log: list[tuple[str, Any]] = []
    transformed = {"id": "winning-entry"}
    evaluators = (
        _GovernanceEvaluator(log=log),
        _SecurityEvaluator(log=log),
        _PrecedenceEvaluator(
            log=log,
            result=EvaluatorResult(allowed=True, transformed_subject=transformed),
        ),
        _FederationEvaluator(log=log),
        _CompatibilityEvaluator(log=log),
        _ReplaySealingEvaluator(log=log),
    )
    result, _ = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=evaluators,
        subject={"id": "original-entry"},
        metadata=_base_metadata(),
        context=_base_context(),
    )
    assert result.allowed is True
    assert result.transformed_subject == transformed
    assert log[3][1] == transformed
    assert log[4][1] == transformed
    assert log[5][1] == transformed


def test_non_precedence_transform_rejected() -> None:
    log: list[tuple[str, Any]] = []
    evaluators = (
        _GovernanceEvaluator(log=log),
        _SecurityEvaluator(log=log, result=EvaluatorResult(allowed=True, transformed_subject={"id": "bad"})),
        _PrecedenceEvaluator(log=log),
        _FederationEvaluator(log=log),
        _CompatibilityEvaluator(log=log),
        _ReplaySealingEvaluator(log=log),
    )
    with pytest.raises(EvaluatorPipelineContractError, match="Only precedence evaluator"):
        run_evaluator_pipeline(
            invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
            evaluators=evaluators,
            subject={"id": "entry-1"},
            metadata=_base_metadata(),
            context=_base_context(),
        )


def test_replay_sealing_runs_last_and_receives_final_subject() -> None:
    log: list[tuple[str, Any]] = []
    transformed = {"id": "winning-entry"}
    replay_eval = _ReplaySealingEvaluator(log=log)
    evaluators = (
        _GovernanceEvaluator(log=log),
        _SecurityEvaluator(log=log),
        _PrecedenceEvaluator(log=log, result=EvaluatorResult(allowed=True, transformed_subject=transformed)),
        _FederationEvaluator(log=log),
        _CompatibilityEvaluator(log=log),
        replay_eval,
    )
    _, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        evaluators=evaluators,
        subject={"id": "original-entry"},
        metadata=_base_metadata(),
        context=_base_context(),
    )
    assert trace.executed_evaluators[-1] == "replay_sealing"
    assert log[-1] == ("replay_sealing", transformed)


def test_scena_creation_context_uses_required_subset_only() -> None:
    log: list[tuple[str, Any]] = []
    evaluators = (
        _GovernanceEvaluator(log=log),
        _SecurityEvaluator(log=log),
        _CompatibilityEvaluator(log=log),
        _ReplaySealingEvaluator(log=log),
    )
    result, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.SCENA_CREATION,
        evaluators=evaluators,
        subject={"id": "scena-create"},
        metadata=_base_metadata(),
        context=_base_context(),
    )
    assert result.allowed is True
    assert trace.executed_evaluators == (
        "governance",
        "security",
        "compatibility",
        "replay_sealing",
    )


def test_pipeline_is_deterministic_for_same_inputs() -> None:
    log_a: list[tuple[str, Any]] = []
    log_b: list[tuple[str, Any]] = []
    args = dict(
        invocation_context=EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION,
        subject={"id": "entry-1"},
        metadata=_base_metadata(),
        context=_base_context(),
    )
    result_a, trace_a = run_evaluator_pipeline(evaluators=_all_evaluators(log_a), **args)
    result_b, trace_b = run_evaluator_pipeline(evaluators=_all_evaluators(log_b), **args)
    assert result_a.canonical_hash() == result_b.canonical_hash()
    assert trace_a == trace_b
