"""Authoritative state-transition digest chain (ECOS-A WU-3D D4, DECOR-ECOS.1).

Assimilates the digest-chain concept from the dormant ``state_transition_v2``
engine into an authoritative implementation over the runtime's canonical
execution forms:

- ``RuntimeState`` — the authoritative mutable execution state
- ``ExecutableTransition`` / ``PredicateIR`` — the authoritative transition
  contract, including predicate kind/expression/raw and priority

``state_transition_v2`` consumed compiler-side invocation reports and was
lossy: predicate semantics, priority, and stage topology were collapsed into
opaque route keys. This engine digests the full transition record, so the
chain preserves predicate kind, predicate expression, raw predicate text,
priority, and stage topology losslessly.

Chain semantics (projection only):

- the chain root is the canonical digest of the prior state
- each link binds ``digest(previous, transition_record, evolved_state)``
- evolution advances ``current_stage_id`` and ``stage_counter`` per transition
- digests use the shared canonical family (``chorais.runtime.canonical``,
  ECOS-A WU-3D D1); iteration order is the caller-supplied sequence order

The engine is a pure projection utility: it writes no runtime state and emits
no trace events. Since ECOS-A WU-6 (A5/D5) it is wired into the executed
state-advance path: ``DefaultRuntimeLoop`` records every executed transition
(lossless carriers from the authoritative plan) and folds the canonical chain
at result construction, surfacing the snapshot additively on ``RuntimeResult``
(``state_transition_snapshot``). The loop's mutable ``RuntimeState`` remains
adapter-internal and never appears in the chain — the fold binds the
loop-entry state snapshot plus the transition records.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Sequence

from .canonical import canonical_digest, canonical_json, canonicalize, digest_of_parts
from .executable_plan import ExecutableTransition
from .runtime_classes import RuntimeState

__all__ = [
    "StateTransitionEngine",
    "StateTransitionRecord",
    "StateTransitionSnapshot",
]


@dataclass(frozen=True, slots=True)
class StateTransitionRecord:
    transition_id: str
    from_stage_id: str
    to_stage_id: str
    predicate_kind: str
    predicate_expression: str | None
    predicate_raw: str | None
    priority: int
    state_digest: str


@dataclass(frozen=True, slots=True)
class StateTransitionSnapshot:
    state: Mapping[str, Any]
    transition_digests: tuple[str, ...]
    records: tuple[StateTransitionRecord, ...]


class StateTransitionEngine:
    """Pure deterministic digest chain over authoritative transitions and state."""

    def apply(
        self,
        *,
        prior_state: RuntimeState,
        transitions: Sequence[ExecutableTransition],
    ) -> StateTransitionSnapshot:
        digest_chain: list[str] = []
        records: list[StateTransitionRecord] = []
        previous = canonical_digest(canonicalize(prior_state))
        state: dict[str, Any] = dict(canonicalize(prior_state))

        for transition in transitions:
            record_payload = {
                "transition_id": transition.transition_id,
                "from_stage_id": transition.from_stage_id,
                "to_stage_id": transition.to_stage_id,
                "predicate_kind": transition.predicate_ir.kind,
                "predicate_expression": transition.predicate_ir.expression,
                "predicate_raw": transition.predicate_ir.raw,
                "priority": int(transition.priority),
            }
            state["current_stage_id"] = transition.to_stage_id
            state["stage_counter"] = int(state.get("stage_counter") or 0) + 1
            transition_digest = digest_of_parts(
                previous,
                canonical_json(record_payload),
                canonical_json(state),
            )
            digest_chain.append(transition_digest)
            records.append(
                StateTransitionRecord(
                    transition_id=transition.transition_id,
                    from_stage_id=transition.from_stage_id,
                    to_stage_id=transition.to_stage_id,
                    predicate_kind=transition.predicate_ir.kind,
                    predicate_expression=transition.predicate_ir.expression,
                    predicate_raw=transition.predicate_ir.raw,
                    priority=int(transition.priority),
                    state_digest=transition_digest,
                )
            )
            previous = transition_digest

        return StateTransitionSnapshot(
            state=state,
            transition_digests=tuple(digest_chain),
            records=tuple(records),
        )