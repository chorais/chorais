"""X.8.2.H — Replay sealing evaluator canonicalization tests."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from chorais.execution.evaluators.contract import (
    EvaluatorContext,
    EvaluatorMetadata,
    EvaluatorResult,
)
from chorais.execution.evaluators.pipeline import (
    EvaluatorInvocationContext,
    run_evaluator_pipeline,
)
from chorais.execution.evaluators.replay_sealing import ReplaySealingEvaluator
from chorais.runtime.replay_contract import canonical_hash


def _payloads() -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    scena = {"scena_id": "scena-1", "steps": ["a", "b"], "version": "1.0.0"}
    registry = {"providers": ["openai"], "personas": ["analyst"], "version": "2.0.0"}
    envelope = {"bindings": {"provider": "openai", "persona": "analyst"}, "run_id": "run-1"}
    return scena, registry, envelope


def _contract(
    *,
    scena_hash: str,
    registry_hash: str,
    envelope_hash: str,
    **overrides: Any,
) -> dict[str, Any]:
    base = {
        "scena_canonical_hash": scena_hash,
        "registry_canonical_hash": registry_hash,
        "execution_envelope_hash": envelope_hash,
        "sealing_timestamp": "2026-04-15T18:30:00Z",
        "sealing_posture": "production",
        "sealing_provenance": {
            "source_type": "workspace",
            "source_id": "ws",
            "workspace_id": "ws-1",
        },
        "sealing_version": "1.0.0",
        "supported_sealing_versions": ["1.0.0"],
        "federated_sealing_metadata": {
            "scena_hash": scena_hash,
            "registry_hash": registry_hash,
            "envelope_hash": envelope_hash,
            "provenance": {"source_type": "workspace", "source_id": "ws"},
        },
    }
    base.update(overrides)
    return base


def _metadata(*, contract: dict[str, Any] | None = None) -> EvaluatorMetadata:
    return EvaluatorMetadata(
        metadata_extensions={"replay_sealing_contract": contract} if contract is not None else {},
        provenance_metadata={
            "source_type": "workspace",
            "source_id": "ws",
            "workspace_id": "ws-1",
            "trust_level": "trusted",
        },
    )


def _context(*, posture: str = "production") -> EvaluatorContext:
    return EvaluatorContext(
        workspace_id="ws-1",
        posture=posture,
        security_level="trusted",
        timestamp=datetime(2026, 4, 15, 18, 30, tzinfo=timezone.utc),
    )


def _subject(
    *,
    scena_payload: dict[str, Any],
    registry_payload: dict[str, Any],
    envelope_payload: dict[str, Any],
    **overrides: Any,
) -> dict[str, Any]:
    base = {
        "id": "run-1",
        "name": "run-1",
        "category": "scenas",
        "operation": "scena_execution",
        "scena_payload": scena_payload,
        "registry_payload": registry_payload,
        "execution_envelope_payload": envelope_payload,
        "persisted_scena_hash": canonical_hash(scena_payload),
        "retrieved_scena_hash": canonical_hash(scena_payload),
        "execution_envelope_scena_hash": canonical_hash(scena_payload),
        "persisted_registry_hash": canonical_hash(registry_payload),
        "execution_envelope_registry_hash": canonical_hash(registry_payload),
        "persisted_envelope_hash": canonical_hash(envelope_payload),
        "replay_envelope_hash": canonical_hash(envelope_payload),
        "is_federated": True,
    }
    base.update(overrides)
    return base


class _PassthroughEvaluator:
    def __init__(self, name: str, calls: list[str]) -> None:
        self.evaluator_name = name
        self._calls = calls

    def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
        del subject
        del metadata
        del context
        self._calls.append(self.evaluator_name)
        return EvaluatorResult(allowed=True)


def test_missing_replay_sealing_contract_blocks() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    result = evaluator.evaluate(
        subject=_subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope),
        metadata=EvaluatorMetadata(),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7R01" for d in result.diagnostics)


def test_malformed_replay_sealing_contract_blocks() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    result = evaluator.evaluate(
        subject=_subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope),
        metadata=_metadata(contract={"scena_canonical_hash": "x"}),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7R03" for d in result.diagnostics)


def test_scena_hash_mismatch_blocks() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    contract = _contract(
        scena_hash="bad",
        registry_hash=canonical_hash(registry),
        envelope_hash=canonical_hash(envelope),
    )
    result = evaluator.evaluate(
        subject=_subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope),
        metadata=_metadata(contract=contract),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7R10" for d in result.diagnostics)


def test_registry_hash_mismatch_blocks() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    contract = _contract(
        scena_hash=canonical_hash(scena),
        registry_hash="bad",
        envelope_hash=canonical_hash(envelope),
    )
    result = evaluator.evaluate(
        subject=_subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope),
        metadata=_metadata(contract=contract),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7R20" for d in result.diagnostics)


def test_envelope_hash_mismatch_blocks() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    contract = _contract(
        scena_hash=canonical_hash(scena),
        registry_hash=canonical_hash(registry),
        envelope_hash="bad",
    )
    result = evaluator.evaluate(
        subject=_subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope),
        metadata=_metadata(contract=contract),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7R30" for d in result.diagnostics)


def test_replay_divergence_blocks() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    contract = _contract(
        scena_hash=canonical_hash(scena),
        registry_hash=canonical_hash(registry),
        envelope_hash=canonical_hash(envelope),
    )
    subject = _subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope)
    subject["replay_divergence"] = True
    result = evaluator.evaluate(subject=subject, metadata=_metadata(contract=contract), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7R40" for d in result.diagnostics)


def test_tamper_detection_blocks() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    contract = _contract(
        scena_hash=canonical_hash(scena),
        registry_hash=canonical_hash(registry),
        envelope_hash=canonical_hash(envelope),
    )
    subject = _subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope)
    subject["metadata_mutated"] = True
    result = evaluator.evaluate(subject=subject, metadata=_metadata(contract=contract), context=_context())
    assert result.allowed is False
    assert any(d.code == "X7R50" for d in result.diagnostics)


def test_federated_hash_mismatch_blocks() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    contract = _contract(
        scena_hash=canonical_hash(scena),
        registry_hash=canonical_hash(registry),
        envelope_hash=canonical_hash(envelope),
        federated_sealing_metadata={
            "scena_hash": "mismatch",
            "registry_hash": canonical_hash(registry),
            "envelope_hash": canonical_hash(envelope),
            "provenance": {"source_type": "workspace", "source_id": "ws"},
        },
    )
    result = evaluator.evaluate(
        subject=_subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope),
        metadata=_metadata(contract=contract),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7R60" for d in result.diagnostics)


def test_federated_core_identity_hash_mismatch_blocks() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    contract = _contract(
        scena_hash=canonical_hash(scena),
        registry_hash=canonical_hash(registry),
        envelope_hash=canonical_hash(envelope),
        core_identity_hash="a" * 64,
        federated_sealing_metadata={
            "scena_hash": canonical_hash(scena),
            "registry_hash": canonical_hash(registry),
            "envelope_hash": canonical_hash(envelope),
            "core_identity_hash": "b" * 64,
            "provenance": {"source_type": "workspace", "source_id": "ws"},
        },
    )
    result = evaluator.evaluate(
        subject=_subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope),
        metadata=_metadata(contract=contract),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7R64" for d in result.diagnostics)


def test_sealing_posture_mismatch_blocks() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    contract = _contract(
        scena_hash=canonical_hash(scena),
        registry_hash=canonical_hash(registry),
        envelope_hash=canonical_hash(envelope),
        sealing_posture="audit",
    )
    result = evaluator.evaluate(
        subject=_subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope),
        metadata=_metadata(contract=contract),
        context=_context(posture="production"),
    )
    assert result.allowed is False
    assert any(d.code == "X7R71" for d in result.diagnostics)


def test_sealing_provenance_mismatch_blocks() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    contract = _contract(
        scena_hash=canonical_hash(scena),
        registry_hash=canonical_hash(registry),
        envelope_hash=canonical_hash(envelope),
        sealing_provenance={"source_type": "workspace", "source_id": "other", "workspace_id": "ws-1"},
    )
    result = evaluator.evaluate(
        subject=_subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope),
        metadata=_metadata(contract=contract),
        context=_context(),
    )
    assert result.allowed is False
    assert any(d.code == "X7R72" for d in result.diagnostics)


def test_determinism_same_inputs_same_hash() -> None:
    evaluator = ReplaySealingEvaluator()
    scena, registry, envelope = _payloads()
    contract = _contract(
        scena_hash=canonical_hash(scena),
        registry_hash=canonical_hash(registry),
        envelope_hash=canonical_hash(envelope),
    )
    subject = _subject(scena_payload=scena, registry_payload=registry, envelope_payload=envelope)
    metadata = _metadata(contract=contract)
    context = _context()
    r1 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    r2 = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
    assert r1.canonical_hash() == r2.canonical_hash()


def test_pipeline_integration_replay_sealing_runs_last_and_blocks() -> None:
    calls: list[str] = []

    gov = _PassthroughEvaluator("governance", calls)
    sec = _PassthroughEvaluator("security", calls)

    class _PrecedencePass:
        evaluator_name = "precedence"

        def evaluate(self, *, subject: Any, metadata: EvaluatorMetadata, context: EvaluatorContext) -> EvaluatorResult:
            del metadata
            del context
            transformed = dict(subject)
            transformed["selected_candidate"] = {"name": "winner", "source_type": "workspace"}
            calls.append("precedence")
            return EvaluatorResult(allowed=True, transformed_subject=transformed)

    fed = _PassthroughEvaluator("federation", calls)
    comp = _PassthroughEvaluator("compatibility", calls)
    replay = ReplaySealingEvaluator()

    scena, registry, envelope = _payloads()
    contract = _contract(
        scena_hash=canonical_hash(scena),
        registry_hash=canonical_hash(registry),
        envelope_hash=canonical_hash(envelope),
    )
    subject = _subject(
        scena_payload=scena,
        registry_payload=registry,
        envelope_payload=envelope,
        replay_divergence=True,
    )

    result, trace = run_evaluator_pipeline(
        invocation_context=EvaluatorInvocationContext.SCENA_EXECUTION_ENVELOPE,
        evaluators=(gov, sec, _PrecedencePass(), fed, comp, replay),
        subject=subject,
        metadata=_metadata(contract=contract),
        context=_context(),
    )

    assert result.allowed is False
    assert trace.executed_evaluators == (
        "governance",
        "security",
        "precedence",
        "federation",
        "compatibility",
        "replay_sealing",
    )
    assert calls == ["governance", "security", "precedence", "federation", "compatibility"]
