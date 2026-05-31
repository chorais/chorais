from __future__ import annotations

from typing import Any, Callable, Mapping


class ConditionalChainAdapter:
    version = "1.0"
    category = "pipe_chain"
    chain_type = "conditional"

    def __repr__(self) -> str:
        return "ConditionalChainAdapter(version=1.0)"

    def execute(
        self,
        *,
        ordered_pipe_list: list[str],
        input_payload: Any,
        base_metadata: Mapping[str, Any],
        conditions: list[Mapping[str, Any]] | None,
        fallback_pipe: str | None,
        execute_hop: Callable[[str, int, Any, Mapping[str, Any]], dict[str, Any]],
    ) -> dict[str, Any]:
        condition_map: dict[str, Mapping[str, Any]] = {}
        for item in conditions or []:
            pipe_name = str(item.get("pipe") or "").strip()
            if pipe_name and pipe_name not in condition_map:
                condition_map[pipe_name] = item

        current = input_payload
        propagated_metadata = dict(base_metadata)
        hop_trace: list[dict[str, Any]] = []
        executed_any = False

        for candidate_index, pipe_name in enumerate(ordered_pipe_list):
            if not self._condition_matches(condition_map.get(pipe_name), current, propagated_metadata):
                continue
            executed_any = True
            hop_result = execute_hop(pipe_name, candidate_index, current, propagated_metadata)
            current = hop_result["output"]
            propagated_metadata = dict(hop_result.get("metadata") or {})
            replay_contract = dict(propagated_metadata.get("replay_sealing_contract") or {})
            hop_trace.append(
                {
                    "hop_index": candidate_index,
                    "pipe_name": pipe_name,
                    "pipe_identity_hash": str(replay_contract.get("pipe_identity_hash") or ""),
                }
            )

        if not executed_any and fallback_pipe:
            hop_result = execute_hop(fallback_pipe, 0, current, propagated_metadata)
            current = hop_result["output"]
            propagated_metadata = dict(hop_result.get("metadata") or {})
            replay_contract = dict(propagated_metadata.get("replay_sealing_contract") or {})
            hop_trace.append(
                {
                    "hop_index": 0,
                    "pipe_name": fallback_pipe,
                    "pipe_identity_hash": str(replay_contract.get("pipe_identity_hash") or ""),
                }
            )

        return {
            "output": current,
            "metadata": propagated_metadata,
            "hop_trace": hop_trace,
        }

    @staticmethod
    def _condition_matches(
        condition: Mapping[str, Any] | None,
        current_payload: Any,
        metadata: Mapping[str, Any],
    ) -> bool:
        if not condition:
            return True

        source = str(condition.get("source") or "payload").strip().lower()
        key = str(condition.get("key") or "").strip()
        expected = condition.get("equals")

        if source == "metadata":
            observed = metadata.get(key)
        elif isinstance(current_payload, Mapping):
            observed = current_payload.get(key)
        else:
            observed = None
        return observed == expected
