from __future__ import annotations

from typing import Any, Callable, Mapping


class LinearChainAdapter:
    version = "1.0"
    category = "pipe_chain"
    chain_type = "linear"

    def __repr__(self) -> str:
        return "LinearChainAdapter(version=1.0)"

    def execute(
        self,
        *,
        ordered_pipe_list: list[str],
        input_payload: Any,
        base_metadata: Mapping[str, Any],
        execute_hop: Callable[[str, int, Any, Mapping[str, Any]], dict[str, Any]],
    ) -> dict[str, Any]:
        current = input_payload
        hop_trace: list[dict[str, Any]] = []
        propagated_metadata = dict(base_metadata)

        for hop_index, pipe_name in enumerate(ordered_pipe_list):
            hop_result = execute_hop(pipe_name, hop_index, current, propagated_metadata)
            current = hop_result["output"]
            propagated_metadata = dict(hop_result.get("metadata") or {})
            replay_contract = dict(propagated_metadata.get("replay_sealing_contract") or {})
            hop_trace.append(
                {
                    "hop_index": hop_index,
                    "pipe_name": pipe_name,
                    "pipe_identity_hash": str(replay_contract.get("pipe_identity_hash") or ""),
                }
            )

        return {
            "output": current,
            "metadata": propagated_metadata,
            "hop_trace": hop_trace,
        }
