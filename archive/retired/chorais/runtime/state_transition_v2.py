from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from .canonical import canonical_json, canonicalize, digest_of_parts
from .invocation_executor_v2 import InvocationExecutionReportV2


@dataclass(frozen=True, slots=True)
class StateTransitionSnapshotV2:
    state: Mapping[str, Any]
    transition_digests: tuple[str, ...]


class StateTransitionEngineV2:
    """Pure deterministic transitions over canonicalized invocation execution reports."""

    def apply(
        self,
        *,
        prior_state: Mapping[str, Any],
        execution_report: InvocationExecutionReportV2,
    ) -> StateTransitionSnapshotV2:
        current_state = canonicalize(dict(prior_state))
        digest_chain: list[str] = []
        previous = digest_of_parts(canonical_json(current_state))

        for record in execution_report.records:
            transition = {
                "invocation_id": record.invocation_id,
                "sequence_index": record.sequence_index,
                "batch_id": record.batch_id,
                "route_key": record.route_key,
                "output": record.output,
            }
            current_state = {
                **current_state,
                "last_invocation_id": record.invocation_id,
                "last_sequence_index": record.sequence_index,
                "outputs": {
                    **dict(current_state.get("outputs") or {}),
                    record.invocation_id: record.output,
                },
            }
            transition_digest = digest_of_parts(previous, canonical_json(transition), canonical_json(current_state))
            digest_chain.append(transition_digest)
            previous = transition_digest

        return StateTransitionSnapshotV2(state=canonicalize(current_state), transition_digests=tuple(digest_chain))
