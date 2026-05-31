from __future__ import annotations

from typing import Any, Callable, Mapping


class BranchingChainAdapter:
    version = "1.0"
    category = "pipe_chain"
    chain_type = "branching"

    def __repr__(self) -> str:
        return "BranchingChainAdapter(version=1.0)"

    def execute(
        self,
        *,
        input_payload: Any,
        base_metadata: Mapping[str, Any],
        branching_map: Mapping[str, Any],
        merge_strategy: str,
        branch_order: list[str] | None,
        execute_hop: Callable[[str, int, int, str, Any, Mapping[str, Any]], dict[str, Any]],
    ) -> dict[str, Any]:
        deterministic_branch_ids = self._deterministic_branch_ids(branching_map, branch_order)

        selected_branch_ids: list[str] = []
        branch_outputs: dict[str, Any] = {}
        branch_hop_traces: dict[str, list[dict[str, Any]]] = {}
        branch_execution_plan: dict[str, list[str]] = {}

        for branch_id in deterministic_branch_ids:
            branch_config = self._as_map(branching_map.get(branch_id))
            if not self._branch_selected(branch_config, input_payload, base_metadata):
                continue

            selected_branch_ids.append(branch_id)
            branch_sequence = self._branch_sequence(branch_config)
            branch_execution_plan[branch_id] = list(branch_sequence)

            current = input_payload
            propagated_metadata = dict(base_metadata)
            hop_trace: list[dict[str, Any]] = []
            for branch_hop_index, pipe_name in enumerate(branch_sequence):
                hop_result = execute_hop(
                    branch_id,
                    deterministic_branch_ids.index(branch_id),
                    branch_hop_index,
                    pipe_name,
                    current,
                    propagated_metadata,
                )
                current = hop_result["output"]
                propagated_metadata = dict(hop_result.get("metadata") or {})
                replay_contract = dict(propagated_metadata.get("replay_sealing_contract") or {})
                hop_trace.append(
                    {
                        "hop_index": branch_hop_index,
                        "pipe_name": pipe_name,
                        "pipe_identity_hash": str(replay_contract.get("pipe_identity_hash") or ""),
                    }
                )

            branch_outputs[branch_id] = current
            branch_hop_traces[branch_id] = hop_trace

        merged_output = self._merge_branch_outputs(
            merge_strategy=merge_strategy,
            branch_ids=selected_branch_ids,
            branch_outputs=branch_outputs,
        )

        return {
            "output": merged_output,
            "branch_ids": selected_branch_ids,
            "branch_outputs": branch_outputs,
            "branch_hop_traces": branch_hop_traces,
            "branch_execution_plan": branch_execution_plan,
            "merge_strategy": merge_strategy,
        }

    @staticmethod
    def _as_map(value: Any) -> dict[str, Any]:
        return dict(value) if isinstance(value, Mapping) else {}

    @staticmethod
    def _deterministic_branch_ids(branching_map: Mapping[str, Any], branch_order: list[str] | None) -> list[str]:
        branch_ids = sorted(str(key).strip() for key in branching_map.keys() if str(key).strip())
        if not branch_order:
            return branch_ids
        normalized_order = [str(item).strip() for item in branch_order if str(item).strip()]
        known = [item for item in normalized_order if item in branch_ids]
        remaining = [item for item in branch_ids if item not in known]
        return [*known, *remaining]

    @staticmethod
    def _branch_sequence(branch_config: Mapping[str, Any]) -> list[str]:
        sequence_raw = branch_config.get("ordered_pipe_list")
        if not isinstance(sequence_raw, list):
            return []
        return [str(item).strip() for item in sequence_raw if str(item).strip()]

    @classmethod
    def _branch_selected(
        cls,
        branch_config: Mapping[str, Any],
        input_payload: Any,
        metadata: Mapping[str, Any],
    ) -> bool:
        predicate = cls._as_map(branch_config.get("predicate"))
        if not predicate:
            return True
        source = str(predicate.get("source") or "metadata").strip().lower()
        key = str(predicate.get("key") or "").strip()
        expected = predicate.get("equals")
        if source == "metadata":
            observed = metadata.get(key)
        elif isinstance(input_payload, Mapping):
            observed = input_payload.get(key)
        else:
            observed = None
        return observed == expected

    @staticmethod
    def _merge_branch_outputs(
        *,
        merge_strategy: str,
        branch_ids: list[str],
        branch_outputs: Mapping[str, Any],
    ) -> Any:
        strategy = str(merge_strategy or "map_by_branch").strip().lower()
        if strategy == "list_by_branch":
            return [branch_outputs.get(branch_id) for branch_id in branch_ids]
        if strategy == "first_non_null":
            for branch_id in branch_ids:
                value = branch_outputs.get(branch_id)
                if value is not None:
                    return value
            return None
        # default: stable map order by deterministic branch_ids
        return {branch_id: branch_outputs.get(branch_id) for branch_id in branch_ids}
