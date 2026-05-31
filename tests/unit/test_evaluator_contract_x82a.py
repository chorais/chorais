"""X.8.2.A — evaluator canonical interface contract tests."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import FrozenInstanceError
from datetime import datetime, timezone
from typing import Any

import pytest

from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
    ensure_evaluator_contract,
)


class _DeterministicPassEvaluator:
    evaluator_name = "governance"

    def evaluate(
        self,
        *,
        subject: Any,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        # Uses only explicit deterministic inputs; no side effects.
        digest_input = {
            "subject": subject,
            "workspace_id": context.workspace_id,
            "posture": context.posture,
            "security_level": context.security_level,
            "metadata_keys": sorted(metadata.metadata_extensions.keys()),
        }
        diag = EvaluatorDiagnostic(
            code="X7G80",
            severity=EvaluatorSeverity.INFO,
            evaluator_name=self.evaluator_name,
            message="deterministic pass",
            boundary="x82a_test",
            category="scenas",
            entry_id=str(subject.get("id", "*")) if isinstance(subject, dict) else "*",
            details={"digest_input": digest_input},
        )
        return EvaluatorResult(allowed=True, diagnostics=(diag,), transformed_subject=None)


class _BlockingEvaluator:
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
        diag = EvaluatorDiagnostic(
            code="X7S81",
            severity=EvaluatorSeverity.BLOCK,
            evaluator_name=self.evaluator_name,
            message="blocked",
            boundary="x82a_test",
            category="scenas",
            entry_id=str(subject.get("id", "*")) if isinstance(subject, dict) else "*",
            details={},
        )
        return EvaluatorResult(allowed=False, diagnostics=(diag,))


def test_protocol_compliance() -> None:
    evaluator = _DeterministicPassEvaluator()
    ensure_evaluator_contract(evaluator)
    assert isinstance(evaluator, BaseEvaluator)


def test_non_compliant_evaluator_rejected() -> None:
    class _Invalid:
        pass

    with pytest.raises(TypeError):
        ensure_evaluator_contract(_Invalid())  # type: ignore[arg-type]


def test_metadata_is_immutable() -> None:
    metadata = EvaluatorMetadata(metadata_extensions={"a": 1})
    with pytest.raises(TypeError):
        metadata.metadata_extensions["b"] = 2  # type: ignore[index]


def test_context_is_immutable() -> None:
    context = EvaluatorContext(
        workspace_id="ws-1",
        posture="default",
        security_level="authorized",
        federated_context={"mode": "local"},
        timestamp=datetime(2026, 4, 15, 10, 0, tzinfo=timezone.utc),
    )
    with pytest.raises(FrozenInstanceError):
        context.posture = "strict"  # type: ignore[misc]
    with pytest.raises(TypeError):
        context.federated_context["mode"] = "remote"  # type: ignore[index]


def test_result_is_immutable_and_block_property() -> None:
    result = EvaluatorResult(allowed=False)
    assert result.blocked is True
    with pytest.raises(FrozenInstanceError):
        result.allowed = True  # type: ignore[misc]


def test_determinism_same_inputs_same_hash() -> None:
    evaluator = _DeterministicPassEvaluator()
    subject = {"id": "entry-1", "kind": "scena"}
    metadata = EvaluatorMetadata(metadata_extensions={"k": "v"})
    context = EvaluatorContext(
        workspace_id="ws-1",
        posture="default",
        security_level="authorized",
        federated_context={"boundary": "local"},
        timestamp=datetime(2026, 4, 15, 10, 0, tzinfo=timezone.utc),
    )

    r1 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    r2 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    assert r1.canonical_hash() == r2.canonical_hash()


def test_no_mutation_of_inputs() -> None:
    evaluator = _DeterministicPassEvaluator()
    subject = {"id": "entry-1", "data": {"x": 1}}
    metadata = EvaluatorMetadata(metadata_extensions={"k": "v"})
    context = EvaluatorContext(
        workspace_id="ws-1",
        posture="default",
        security_level="authorized",
        federated_context={"boundary": "local"},
        timestamp=datetime(2026, 4, 15, 10, 0, tzinfo=timezone.utc),
    )

    subject_before = deepcopy(subject)
    metadata_before = dict(metadata.metadata_extensions)
    context_before = dict(context.federated_context)

    _ = evaluator.evaluate(subject=subject, metadata=metadata, context=context)

    assert subject == subject_before
    assert dict(metadata.metadata_extensions) == metadata_before
    assert dict(context.federated_context) == context_before


def test_blocking_behavior_and_diagnostics() -> None:
    evaluator = _BlockingEvaluator()
    subject = {"id": "entry-2"}
    result = evaluator.evaluate(
        subject=subject,
        metadata=EvaluatorMetadata(),
        context=EvaluatorContext(
            workspace_id="ws-1",
            posture="strict",
            security_level="high",
            timestamp=datetime(2026, 4, 15, 10, 0, tzinfo=timezone.utc),
        ),
    )
    assert result.allowed is False
    assert result.blocked is True
    assert len(result.diagnostics) == 1
    assert result.diagnostics[0].severity == EvaluatorSeverity.BLOCK


def test_diagnostic_includes_evaluator_provenance() -> None:
    evaluator = _DeterministicPassEvaluator()
    result = evaluator.evaluate(
        subject={"id": "entry-3"},
        metadata=EvaluatorMetadata(),
        context=EvaluatorContext(
            workspace_id="ws-1",
            posture="default",
            security_level="authorized",
            timestamp=datetime(2026, 4, 15, 10, 0, tzinfo=timezone.utc),
        ),
    )
    assert result.diagnostics[0].evaluator_name == "governance"


def test_result_canonical_payload_is_serializable() -> None:
    import json

    result = EvaluatorResult(
        allowed=True,
        diagnostics=(
            EvaluatorDiagnostic(
                code="X7P82",
                severity=EvaluatorSeverity.WARN,
                evaluator_name="precedence",
                message="warning",
                boundary="x82a_test",
                category="scenas",
                entry_id="entry-4",
                details={"reason": "conflict"},
            ),
        ),
    )
    payload = result.canonical_payload()
    dumped = json.dumps(payload, sort_keys=True)
    assert "X7P82" in dumped
