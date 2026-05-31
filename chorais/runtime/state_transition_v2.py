from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from typing import Any, Mapping

from .invocation_executor_v2 import InvocationExecutionReportV2


def _canonical(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(key): _canonical(value[key]) for key in sorted(value.keys(), key=lambda item: str(item))}
    if isinstance(value, list):
        return [_canonical(item) for item in value]
    return value


def _canonical_json(value: Any) -> str:
    return json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _digest(*parts: str) -> str:
    joined = "|".join(parts)
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()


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
        current_state = _canonical(dict(prior_state))
        digest_chain: list[str] = []
        previous = _digest(_canonical_json(current_state))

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
            transition_digest = _digest(previous, _canonical_json(transition), _canonical_json(current_state))
            digest_chain.append(transition_digest)
            previous = transition_digest

        return StateTransitionSnapshotV2(state=_canonical(current_state), transition_digests=tuple(digest_chain))
