"""X.8.2.B — Evaluator invocation pipeline and ordering contract.

Defines the canonical ordering, invocation contexts, blocking semantics, and
result accumulation rules for all X.8.2 evaluators.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from enum import Enum
from typing import Iterable

from chorais.execution.evaluators.cache import (
    EvaluatorCacheStore,
    build_cache_scope,
    build_evaluator_cache_key,
    build_pipeline_cache_key,
)
from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorContext,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
    EvaluatorSubject,
    ensure_evaluator_contract,
)


class EvaluatorPhase(str, Enum):
    """Stable canonical evaluator identifiers in strict pipeline order."""

    GOVERNANCE = "governance"
    SECURITY = "security"
    PRECEDENCE = "precedence"
    FEDERATION = "federation"
    COMPATIBILITY = "compatibility"
    REPLAY_SEALING = "replay_sealing"


class EvaluatorInvocationContext(str, Enum):
    """Canonical invocation contexts for evaluator pipeline execution."""

    REGISTRY_ENTRY_RESOLUTION = "registry_entry_resolution"
    SCENA_CREATION = "scena_creation"
    SCENA_INGESTION_MATERIALIZATION = "scena_ingestion_materialization"
    SCENA_PERSISTENCE_RETRIEVAL = "scena_persistence_retrieval"
    SCENA_EXECUTION_ENVELOPE = "scena_execution_envelope"
    SCENA_REPLAY_SEALING = "scena_replay_sealing"


CANONICAL_EVALUATOR_ORDER: tuple[EvaluatorPhase, ...] = (
    EvaluatorPhase.GOVERNANCE,
    EvaluatorPhase.SECURITY,
    EvaluatorPhase.PRECEDENCE,
    EvaluatorPhase.FEDERATION,
    EvaluatorPhase.COMPATIBILITY,
    EvaluatorPhase.REPLAY_SEALING,
)

INVOCATION_CONTEXT_ORDER: dict[EvaluatorInvocationContext, tuple[EvaluatorPhase, ...]] = {
    EvaluatorInvocationContext.REGISTRY_ENTRY_RESOLUTION: CANONICAL_EVALUATOR_ORDER,
    EvaluatorInvocationContext.SCENA_CREATION: (
        EvaluatorPhase.GOVERNANCE,
        EvaluatorPhase.SECURITY,
        EvaluatorPhase.COMPATIBILITY,
        EvaluatorPhase.REPLAY_SEALING,
    ),
    EvaluatorInvocationContext.SCENA_INGESTION_MATERIALIZATION: CANONICAL_EVALUATOR_ORDER,
    EvaluatorInvocationContext.SCENA_PERSISTENCE_RETRIEVAL: (
        EvaluatorPhase.GOVERNANCE,
        EvaluatorPhase.SECURITY,
        EvaluatorPhase.REPLAY_SEALING,
    ),
    EvaluatorInvocationContext.SCENA_EXECUTION_ENVELOPE: CANONICAL_EVALUATOR_ORDER,
    EvaluatorInvocationContext.SCENA_REPLAY_SEALING: (
        EvaluatorPhase.REPLAY_SEALING,
    ),
}


@dataclass(frozen=True, slots=True)
class EvaluatorPipelineTrace:
    """Minimal deterministic execution trace for one pipeline run."""

    invocation_context: EvaluatorInvocationContext
    executed_evaluators: tuple[str, ...]
    cross_interaction_validated: bool = True
    subject_fingerprint: str = ""
    metadata_fingerprint: str = ""
    context_fingerprint: str = ""


class EvaluatorPipelineContractError(ValueError):
    """Raised when evaluator pipeline ordering or semantics are violated."""


def expected_evaluator_order(
    invocation_context: EvaluatorInvocationContext,
) -> tuple[EvaluatorPhase, ...]:
    """Return the locked evaluator order for an invocation context."""
    return INVOCATION_CONTEXT_ORDER[invocation_context]


def run_evaluator_pipeline(
    *,
    invocation_context: EvaluatorInvocationContext,
    evaluators: Iterable[BaseEvaluator],
    subject: EvaluatorSubject,
    metadata: EvaluatorMetadata,
    context: EvaluatorContext,
    cache_store: EvaluatorCacheStore | None = None,
) -> tuple[EvaluatorResult, EvaluatorPipelineTrace]:
    """Run evaluators sequentially under the X.8.2.B contract.

    Contract rules enforced:
    - strict evaluator order by invocation context
    - synchronous sequential execution
    - immediate stop on `allowed=False`
    - immediate stop on any BLOCK severity diagnostic
    - only precedence evaluator may return transformed_subject
    - transformed precedence subject becomes input to later evaluators
    """
    evaluator_list = tuple(evaluators)
    for evaluator in evaluator_list:
        ensure_evaluator_contract(evaluator)

    expected = tuple(phase.value for phase in expected_evaluator_order(invocation_context))
    actual = tuple(getattr(evaluator, "evaluator_name", "") for evaluator in evaluator_list)
    if actual != expected:
        raise EvaluatorPipelineContractError(
            "Evaluator ordering mismatch for "
            f"{invocation_context.value}: expected {expected}, got {actual}"
        )

    current_subject = subject
    diagnostics = []
    executed = []
    subject_transformed = False
    metadata_payload = _metadata_payload(metadata)
    metadata_payload_for_cache = _metadata_payload_without_volatiles(metadata_payload)
    context_payload = _context_payload(context)
    context_payload_for_cache = dict(context_payload)
    context_payload_for_cache["timestamp"] = None
    metadata_fingerprint = _canonical_fingerprint(metadata_payload)
    context_fingerprint = _canonical_fingerprint(context_payload)
    posture = str(context_payload.get("posture") or "")
    trust_level = str(context_payload.get("security_level") or "")
    federated_context = context_payload.get("federated_context")
    federated_node_id = None
    if isinstance(federated_context, dict):
        federated_node_id = str(federated_context.get("node_id") or "").strip() or None

    pipeline_cache_key = build_pipeline_cache_key(
        invocation_context=invocation_context.value,
        evaluator_order=actual,
        subject=subject,
        metadata_payload=metadata_payload_for_cache,
        context_payload=context_payload_for_cache,
        posture=posture,
        trust_level=trust_level,
        federated_node_id=federated_node_id,
    )
    cache_scope = build_cache_scope(
        subject=subject,
        metadata_payload=metadata_payload_for_cache,
        context_payload=context_payload_for_cache,
        posture=posture,
        trust_level=trust_level,
        federated_node_id=federated_node_id,
    )
    if cache_store is not None:
        cached_pipeline = cache_store.get_pipeline(pipeline_cache_key)
        if cached_pipeline is not None:
            return cached_pipeline

    for evaluator in evaluator_list:
        evaluator_cache_key = build_evaluator_cache_key(
            invocation_context=invocation_context.value,
            evaluator_name=evaluator.evaluator_name,
            subject=current_subject,
            metadata_payload=metadata_payload_for_cache,
            context_payload=context_payload_for_cache,
            posture=posture,
            trust_level=trust_level,
            federated_node_id=federated_node_id,
        )

        result = cache_store.get_evaluator(evaluator_cache_key) if cache_store is not None else None
        if result is None:
            subject_before = _clone_subject(current_subject)
            result = evaluator.evaluate(
                subject=current_subject,
                metadata=metadata,
                context=context,
            )
            subject_after_evaluation = current_subject

            if not _subjects_equal(subject_before, subject_after_evaluation):
                raise EvaluatorPipelineContractError(
                    "Evaluator mutated subject in-place; transformed subject must be returned explicitly"
                )

            if cache_store is not None:
                cache_store.set_evaluator(evaluator_cache_key, result, scope=cache_scope)

        executed.append(evaluator.evaluator_name)
        diagnostics.extend(result.diagnostics)

        if result.transformed_subject is not None:
            if evaluator.evaluator_name != EvaluatorPhase.PRECEDENCE.value:
                raise EvaluatorPipelineContractError(
                    "Only precedence evaluator may return transformed_subject"
                )
            current_subject = result.transformed_subject
            subject_transformed = True

        if _canonical_fingerprint(_metadata_payload(metadata)) != metadata_fingerprint:
            raise EvaluatorPipelineContractError("Evaluator mutated metadata")

        if _canonical_fingerprint(_context_payload(context)) != context_fingerprint:
            raise EvaluatorPipelineContractError("Evaluator mutated context")

        if any(diag.severity == EvaluatorSeverity.BLOCK for diag in result.diagnostics):
            blocked = (
                EvaluatorResult(
                    allowed=False,
                    diagnostics=tuple(diagnostics),
                    transformed_subject=current_subject if subject_transformed else None,
                ),
                EvaluatorPipelineTrace(
                    invocation_context=invocation_context,
                    executed_evaluators=tuple(executed),
                    cross_interaction_validated=True,
                    subject_fingerprint=_canonical_fingerprint(current_subject),
                    metadata_fingerprint=metadata_fingerprint,
                    context_fingerprint=context_fingerprint,
                ),
            )
            if cache_store is not None:
                cache_store.set_pipeline(
                    pipeline_cache_key,
                    blocked,
                    scope=cache_scope,
                )
            return blocked

        if not result.allowed:
            denied = (
                EvaluatorResult(
                    allowed=False,
                    diagnostics=tuple(diagnostics),
                    transformed_subject=current_subject if subject_transformed else None,
                ),
                EvaluatorPipelineTrace(
                    invocation_context=invocation_context,
                    executed_evaluators=tuple(executed),
                    cross_interaction_validated=True,
                    subject_fingerprint=_canonical_fingerprint(current_subject),
                    metadata_fingerprint=metadata_fingerprint,
                    context_fingerprint=context_fingerprint,
                ),
            )
            if cache_store is not None:
                cache_store.set_pipeline(
                    pipeline_cache_key,
                    denied,
                    scope=cache_scope,
                )
            return denied

    success = (
        EvaluatorResult(
            allowed=True,
            diagnostics=tuple(diagnostics),
            transformed_subject=current_subject if subject_transformed else None,
        ),
        EvaluatorPipelineTrace(
            invocation_context=invocation_context,
            executed_evaluators=tuple(executed),
            cross_interaction_validated=True,
            subject_fingerprint=_canonical_fingerprint(current_subject),
            metadata_fingerprint=metadata_fingerprint,
            context_fingerprint=context_fingerprint,
        ),
    )
    if cache_store is not None:
        cache_store.set_pipeline(
            pipeline_cache_key,
            success,
            scope=cache_scope,
        )
    return success


def _clone_subject(subject: EvaluatorSubject) -> EvaluatorSubject:
    return json.loads(json.dumps(_normalize(subject), sort_keys=True, separators=(",", ":"), default=str))


def _subjects_equal(left: EvaluatorSubject, right: EvaluatorSubject) -> bool:
    return _canonical_fingerprint(left) == _canonical_fingerprint(right)


def _metadata_payload(metadata: EvaluatorMetadata) -> dict[str, object]:
    return {
        "metadata_extensions": dict(metadata.metadata_extensions),
        "capability_contracts": dict(metadata.capability_contracts),
        "lifecycle_metadata": dict(metadata.lifecycle_metadata),
        "provenance_metadata": dict(metadata.provenance_metadata),
        "posture_metadata": dict(metadata.posture_metadata),
        "workspace_metadata": dict(metadata.workspace_metadata),
    }


def _context_payload(context: EvaluatorContext) -> dict[str, object]:
    return {
        "workspace_id": context.workspace_id,
        "posture": context.posture,
        "security_level": context.security_level,
        "federated_context": dict(context.federated_context),
        "timestamp": context.timestamp.isoformat() if context.timestamp is not None else None,
        "registry_canonical_hash": context.registry_canonical_hash,
        "scena_canonical_hash": context.scena_canonical_hash,
    }


def _metadata_payload_without_volatiles(payload: dict[str, object]) -> dict[str, object]:
    normalized = json.loads(
        json.dumps(_normalize(payload), sort_keys=True, separators=(",", ":"), default=str)
    )
    metadata_extensions = normalized.get("metadata_extensions")
    if isinstance(metadata_extensions, dict):
        replay = metadata_extensions.get("replay_sealing_contract")
        if isinstance(replay, dict):
            replay.pop("sealing_timestamp", None)
    return normalized


def _canonical_fingerprint(payload: object) -> str:
    canonical = json.dumps(_normalize(payload), sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _normalize(value: object) -> object:
    if value is None or isinstance(value, (bool, int, float, str)):
        return value
    if isinstance(value, dict):
        return {str(key): _normalize(val) for key, val in value.items()}
    if isinstance(value, (list, tuple, set, frozenset)):
        normalized_items = [_normalize(item) for item in value]
        if isinstance(value, (set, frozenset)):
            normalized_items = sorted(normalized_items, key=lambda item: json.dumps(item, sort_keys=True, separators=(",", ":"), default=str))
        return normalized_items
    return str(value)
