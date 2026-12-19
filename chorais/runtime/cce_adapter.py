"""WS6-D D4b bounded CCE adapter — consumer-side bridge to the existing
consensus engine.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4B-CCE-INTEGRATION-AND-
THREE-MODE-ACCEPTANCE-COMMISSION-01 (§5 CCE Adapter Contract).

Architectural position (binding, commission §2):

* This adapter is NOT a second consensus engine. It constructs the engine's
  persona-oriented input contract from accepted WS6-C member identities and
  materialised output documents, invokes the EXISTING
  ``cognition.consensus.engine.ConsensusEngine`` unchanged (the engine file
  remains byte-identical under D4B-AC01), and maps the engine result back
  onto per-candidate member/output identity.
* ``cognition.consensus.engine``'s ``selected_persona_id`` is RANKING
  evidence only (commission §3.1). It never silently establishes a
  collective decision; a ranking-to-decision translation requires an
  explicitly authored ranking policy evaluated by the stage executor.
* The engine's document-level ``dissent_ratio`` and ``veto_triggered`` flag
  are engine evidence (commission §6). They are preserved verbatim and
  NEVER substituted for the authoritative member-level governed veto.

Identity preservation (commission §5.1): every candidate retains its logical
member id, authored alias, canonical persona identity, output index and the
materialised document itself. A member producing multiple outputs
contributes one candidate per document (R-28) without ever multiplying its
single Equal-Voice participation unit — participation multiplicity is
enforced in the stage executor, not here.

Determinism (commission §5.2): candidates are canonically ordered by
participant key then document index before invocation, and the engine's
stable ranking sort is reproduced locally so the winner maps back to an
exact ``(member, output_index)`` candidate. The engine's incidental
``persona_id`` string ordering is never used as a tie-break: ties are
detected on the full ``(score, dissent)`` ranking key and surfaced for
explicit non-convergence.

Cycle safety: this module imports nothing from ``stage_executor``. The
WS6-C dissent truthiness and decision value-type semantics are mirrored
locally (textually independent, per the accepted D4a mirror precedent) so
the adapter can never reach back into the executor.
"""

from __future__ import annotations

import math
from typing import Any, Mapping

from .accepted_output_journal import output_digest

__all__ = [
    "AdapterContractError",
    "build_cce_candidates",
    "invoke_cce",
    "detect_top_group",
    "reproduce_ranking",
    "project_decision",
    "typed_compare",
    "effective_score",
]


class AdapterContractError(Exception):
    """Raised when the engine result cannot be mapped back onto candidate
    identity. Fail-closed: an unmappable ranking never silently becomes a
    selected candidate."""


# ---------------------------------------------------------------------------
# Local semantic mirrors (WS6-C authoritative semantics, textually independent)
# ---------------------------------------------------------------------------


def _value_type(value: Any) -> str:
    """Mirror of the executor's ``_ws6c_decision_value_type`` (boolean before
    integer; Mapping before list; unknown types carry their class name)."""
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, Mapping):
        return "object"
    if isinstance(value, list):
        return "array"
    return type(value).__name__


def _truthy(value: Any) -> bool:
    """Mirror of the executor's ``_ws6c_truthy``: only ``None``, ``False``,
    the empty string and empty containers are falsy; ``0``/``0.0`` and
    non-empty strings such as ``"false"`` are truthy."""
    if value is None:
        return False
    if value is False:
        return False
    if isinstance(value, str) and value == "":
        return False
    if isinstance(value, list) and not value:
        return False
    if isinstance(value, Mapping) and not value:
        return False
    return True


def _finite_number(value: Any) -> float | None:
    """Return the value as a finite float when it is a real number
    (``int``/``float``, never ``bool``); otherwise ``None``. Non-finite
    numbers (``NaN``/infinities) are treated as absent so the engine's
    documented fallback applies deterministically."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    number = float(value)
    if not math.isfinite(number):
        return None
    return number


def effective_score(score: Any, confidence: Any) -> float:
    """Mirror of the engine's score fallback: an explicit score wins;
    otherwise confidence; otherwise 0.0. Used to reproduce the engine's
    stable ranking sort locally."""
    explicit = _finite_number(score)
    if explicit is not None:
        return explicit
    fallback = _finite_number(confidence)
    if fallback is not None:
        return fallback
    return 0.0


# ---------------------------------------------------------------------------
# Candidate construction (commission §5.1)
# ---------------------------------------------------------------------------


def _parse_participant_key(participant_key: str) -> tuple[str, int]:
    """Split the accepted ``persona:<target>#<index>`` participant key into
    its member target and dispatch index. Malformed keys fail closed."""
    prefix = "persona:"
    if not participant_key.startswith(prefix):
        raise AdapterContractError(
            f"malformed participant key {participant_key!r}: "
            "expected 'persona:<target>#<index>'"
        )
    remainder = participant_key[len(prefix) :]
    target, separator, index_text = remainder.rpartition("#")
    if not separator or not index_text.isdigit():
        raise AdapterContractError(
            f"malformed participant key {participant_key!r}: missing '#<index>'"
        )
    return target, int(index_text)


def build_cce_candidates(
    succeeded: list[tuple[str, str, Mapping[str, Any]]],
    alias_info: Mapping[str, Mapping[str, Any]],
    member_id_by_output_key: Mapping[str, str],
) -> list[dict[str, Any]]:
    """Build one ranking candidate per materialised output document (R-28).

    Args:
        succeeded: the accepted ``[(participant_key, output_key, payload)]``
            population produced by the stage executor after governance and
            member-status filtering.
        alias_info: the executor's alias-carriage view keyed by output key
            (``authored_alias``, ``member_id``, ``participant_key``,
            ``canonical_persona``).
        member_id_by_output_key: the executor's logical-member-id carriage
            keyed by output key.

    Returns:
        Candidates in canonical order (participant key, then document
        index). Each candidate is a plain dict of typed identity and
        evidence fields; ``document_digest`` uses the accepted canonical
        serialisation convention.

    Documents that cannot be materialised (no structured carriage, or
    non-object content) contribute no candidate; a population that yields
    zero candidates is an explicit insufficient-candidates outcome handled
    by the caller BEFORE any engine invocation.
    """
    candidates: list[dict[str, Any]] = []
    for participant_key, output_key, payload in succeeded:
        if not isinstance(payload, Mapping):
            continue
        structured = payload.get("structured")
        if not isinstance(structured, Mapping) or "content" not in structured:
            continue
        content = structured.get("content")
        if isinstance(content, Mapping):
            documents: list[Any] = [content]
        elif isinstance(content, list):
            documents = content
        else:
            continue
        target, _dispatch_index = _parse_participant_key(participant_key)
        member_reference, authored_alias, canonical_persona = _member_reference(
            output_key, alias_info, participant_key
        )
        member_id = member_id_by_output_key.get(output_key)
        if member_id is None and isinstance(alias_info.get(output_key), Mapping):
            carried = alias_info[output_key].get("member_id")
            if isinstance(carried, str) and carried:
                member_id = carried
        # Engine persona_id carriage (D4b binding decision 1): the logical
        # member id when authored, otherwise the member reference (alias
        # else canonical target).
        persona_id = member_id if member_id else member_reference
        for document_index, document in enumerate(documents):
            if not isinstance(document, Mapping):
                continue
            score = _finite_number(document.get("score"))
            confidence = _finite_number(document.get("confidence"))
            if score is not None:
                score_source = "document.score"
            elif confidence is not None:
                score_source = "document.confidence"
            else:
                score_source = "engine_fallback"
            candidates.append(
                {
                    "persona_id": str(persona_id),
                    "member_id": member_id,
                    "member_reference": member_reference,
                    "authored_alias": authored_alias,
                    "canonical_persona": canonical_persona,
                    "participant_key": participant_key,
                    "output_key": output_key,
                    "output_index": document_index,
                    "document": dict(document),
                    "document_digest": output_digest(dict(document)),
                    "score": score,
                    "confidence": confidence,
                    "score_source": score_source,
                    "dissent": _truthy(document.get("dissent")),
                }
            )
    # Canonical discovery order: participant key, then document index.
    # Candidate discovery order never determines the winner (commission
    # §5.2); canonicalisation makes the recorded evidence reproducible
    # under input-order permutation.
    candidates.sort(key=lambda c: (str(c["participant_key"]), int(c["output_index"])))
    return candidates


def _member_reference(
    output_key: str,
    alias_info: Mapping[str, Mapping[str, Any]],
    participant_key: str,
) -> tuple[str, str | None, Mapping[str, Any]]:
    """Return ``(member_reference, authored_alias, canonical_persona)``.

    The member reference is the authored alias when present, otherwise the
    canonical member target parsed from the participant key. No
    canonical-name fallback bypasses an alias (commission §7 requirements)."""
    info = alias_info.get(output_key)
    if not isinstance(info, Mapping):
        target, _ = _parse_participant_key(participant_key)
        return target, None, {}
    alias = info.get("authored_alias")
    canonical = info.get("canonical_persona")
    if isinstance(alias, str) and alias:
        reference: str = alias
    else:
        reference, _ = _parse_participant_key(participant_key)
    return (
        reference,
        alias if isinstance(alias, str) and alias else None,
        dict(canonical) if isinstance(canonical, Mapping) else {},
    )


# ---------------------------------------------------------------------------
# Engine invocation and result mapping (commission §5.2–§5.3)
# ---------------------------------------------------------------------------


def invoke_cce(
    candidates: list[dict[str, Any]],
    execution_id: str,
    request_id: str,
    risk_level: str,
    governance_profile_id: str,
    policy_version: str,
    determinism_seed: str = "",
) -> dict[str, Any]:
    """Invoke the EXISTING consensus engine over the candidate population and
    map the result back onto exact candidate identity.

    The engine is imported lazily and called unchanged. The adapter
    reproduces the engine's stable ranking sort locally (identical key:
    ``(-effective_score, dissent, persona_id)`` over the canonical input
    order) to obtain a 1:1 index mapping between engine-ranked entries and
    candidate identity, then verifies the mapping and the engine's own
    ``selected_persona_id`` consistency before returning.

    Raises:
        AdapterContractError: on a zero-candidate population, or when the
            engine result cannot be mapped onto candidate identity
            (fail-closed; never silently resolved).
        cognition.engine.exceptions.ConsensusComputationError: propagated
            from the engine unchanged; the caller converts it into an
            explicit stage error (never a silent non-convergence).
    """
    if not candidates:
        raise AdapterContractError(
            "cce adapter invoked with zero candidates; the caller must guard "
            "insufficient candidate populations before engine invocation"
        )

    # Lazy imports keep the engine boundary explicit and cycle-safe.
    from cognition.engine.contracts import (
        ExecutionContext,
        GovernanceContext,
        PersonaExecutionResult,
        PersonaModel,
    )
    from cognition.consensus.engine import ConsensusEngine

    models: dict[str, PersonaModel] = {}
    results: list[PersonaExecutionResult] = []
    for candidate in candidates:
        persona_id = str(candidate["persona_id"])
        if persona_id not in models:
            canonical = candidate.get("canonical_persona")
            version = ""
            if isinstance(canonical, Mapping):
                version = str(canonical.get("version") or "")
            models[persona_id] = PersonaModel(
                persona_id=persona_id,
                version=version,
                cognition={},
                config={},
            )
        results.append(
            PersonaExecutionResult(
                persona_id=persona_id,
                output_payload=dict(candidate["document"]),
                metadata={
                    "member_id": candidate.get("member_id"),
                    "member_reference": candidate.get("member_reference"),
                    "authored_alias": candidate.get("authored_alias"),
                    "participant_key": candidate.get("participant_key"),
                    "output_key": candidate.get("output_key"),
                    "output_index": candidate.get("output_index"),
                    "score_source": candidate.get("score_source"),
                },
                confidence=candidate.get("confidence"),
                dissent=bool(candidate.get("dissent")),
                trace_event_ids=[],
                score=candidate.get("score"),
            )
        )

    execution_context = ExecutionContext(
        execution_id=str(execution_id or ""),
        request_id=str(request_id or ""),
        input_payload={},
        user_intent="",
        risk_level=str(risk_level or ""),
        cluster_type=None,
        governance=GovernanceContext(
            profile_id=str(governance_profile_id or ""),
            policy_version=str(policy_version or ""),
            rights={},
        ),
        determinism_seed=str(determinism_seed or ""),
        routing_metadata={},
    )

    engine_result = ConsensusEngine().aggregate(results, models, execution_context)

    # Reproduce the engine's stable sort over the canonical candidate order.
    ordered = sorted(
        candidates,
        key=lambda c: (
            -effective_score(c.get("score"), c.get("confidence")),
            bool(c.get("dissent")),
            str(c["persona_id"]),
        ),
    )

    # 1:1 mapping verification against the engine's own ranked population.
    engine_ranked = list(engine_result.ranked_candidates)
    if len(engine_ranked) != len(ordered):
        raise AdapterContractError(
            "engine ranked-population size "
            f"{len(engine_ranked)} does not match the candidate population "
            f"{len(ordered)}; ranking cannot be attributed fail-closed"
        )
    for position, (engine_entry, candidate) in enumerate(
        zip(engine_ranked, ordered)
    ):
        if str(engine_entry.get("persona_id")) != str(candidate["persona_id"]):
            raise AdapterContractError(
                f"engine ranking position {position} persona_id "
                f"{engine_entry.get('persona_id')!r} does not match the "
                f"reproduced candidate {candidate['persona_id']!r}; ranking "
                "cannot be attributed fail-closed"
            )
        if float(engine_entry.get("score")) != effective_score(
            candidate.get("score"), candidate.get("confidence")
        ):
            raise AdapterContractError(
                f"engine ranking position {position} score does not match "
                "the reproduced candidate score; ranking cannot be "
                "attributed fail-closed"
            )

    veto_triggered = bool(engine_result.veto_triggered)
    selected_persona_id = engine_result.selected_persona_id
    selected_candidate: dict[str, Any] | None = None
    if not veto_triggered:
        if selected_persona_id is None:
            raise AdapterContractError(
                "engine returned no selected persona without a veto; "
                "ranking cannot be attributed fail-closed"
            )
        # The engine selects ranked[0] unless vetoed; the reproduced order's
        # first entry is that winner mapped to exact candidate identity.
        top = ordered[0]
        if str(selected_persona_id) != str(top["persona_id"]):
            raise AdapterContractError(
                f"engine selected_persona_id {selected_persona_id!r} does "
                f"not match the reproduced top candidate "
                f"{top['persona_id']!r}; ranking cannot be attributed "
                "fail-closed"
            )
        selected_candidate = top

    return {
        "engine_result": engine_result,
        "ordered_candidates": ordered,
        "selected_candidate": selected_candidate,
        "veto_triggered": veto_triggered,
        "dissent_ratio": float(engine_result.dissent_ratio),
        "selected_persona_id": selected_persona_id,
        "aggregation_mode": str(engine_result.aggregation_mode),
        "rationale": dict(engine_result.rationale),
        "ranked_candidates": [dict(entry) for entry in engine_ranked],
        "metadata": dict(engine_result.metadata),
    }


# ---------------------------------------------------------------------------
# Tie detection and ranking reproduction (commission §7, fixture F24)
# ---------------------------------------------------------------------------


def detect_top_group(ordered_candidates: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return every candidate tied with the top-ranked candidate on the full
    ranking key ``(effective_score, dissent)``.

    The engine's incidental ``persona_id`` string ordering is NEVER a
    tie-break: an undistinguished top group is surfaced for explicit
    non-convergence (``NO_AGREEMENT`` / ``cce_ranking_tie``)."""
    if not ordered_candidates:
        return []
    top = ordered_candidates[0]
    top_key = (
        effective_score(top.get("score"), top.get("confidence")),
        bool(top.get("dissent")),
    )
    group: list[dict[str, Any]] = []
    for candidate in ordered_candidates:
        key = (
            effective_score(candidate.get("score"), candidate.get("confidence")),
            bool(candidate.get("dissent")),
        )
        if key == top_key:
            group.append(candidate)
    return group


def reproduce_ranking(candidates: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Deterministically reproduce the complete engine ranking from a
    candidate population, independent of the population's input order.

    Canonicalises by ``(participant_key, output_index)`` first (so any
    input permutation yields identical output), then applies the engine's
    stable ranking sort. Used to evidence candidate-order-permutation
    invariance (fixture F24)."""
    canonical = sorted(
        candidates,
        key=lambda c: (str(c["participant_key"]), int(c["output_index"])),
    )
    return sorted(
        canonical,
        key=lambda c: (
            -effective_score(c.get("score"), c.get("confidence")),
            bool(c.get("dissent")),
            str(c["persona_id"]),
        ),
    )


# ---------------------------------------------------------------------------
# Typed decision projection and comparison (commission §8)
# ---------------------------------------------------------------------------


def project_decision(
    document: Mapping[str, Any], field: str
) -> tuple[Any, bool]:
    """Extract the authored decision-projection field from a document.

    Returns ``(value, present)``. A missing field is an explicit
    non-success at the caller (``NO_AGREEMENT`` /
    ``decision_projection_missing``), never an inferred value."""
    if not isinstance(document, Mapping) or field not in document:
        return None, False
    return document[field], True


def typed_compare(a: Any, b: Any) -> tuple[str, str, str]:
    """Deterministic typed equality over two decision values.

    Returns ``(status, type_label_a, type_label_b)`` where status is one of
    ``equal``, ``value_mismatch`` or ``type_incompatible``.

    Type labels mirror the accepted WS6-C value classification, so ``1``
    (integer) and ``1.0`` (number) are type-incompatible, and ``True``
    (boolean) and ``1`` (integer) never compare equal. No natural-language
    similarity, coercion or cross-type equality is performed (commission
    §8): values compare equal only when their type labels match AND the
    values are structurally equal."""
    label_a = _value_type(a)
    label_b = _value_type(b)
    if label_a != label_b:
        return "type_incompatible", label_a, label_b
    if a == b:
        return "equal", label_a, label_b
    return "value_mismatch", label_a, label_b
