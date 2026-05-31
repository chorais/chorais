from __future__ import annotations

from typing import Any, Mapping

from chorais.pipes.optimizer.optimizer_metadata import build_optimizer_metadata
from chorais.pipes.optimizer.optimizer_rules import (
    apply_branching_optimization,
    apply_dead_hop_elimination,
    apply_metadata_shortcuts,
    apply_pipe_fusion,
)


class PipeOptimizerEngine:
    version = "1.0"

    def optimize(
        self,
        *,
        chain_metadata: Mapping[str, Any],
        execution_metadata: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        optimized = dict(chain_metadata)
        trace: list[dict[str, Any]] = []

        optimized, dead_trace = apply_dead_hop_elimination(optimized)
        trace.extend(dead_trace)

        optimized, fusion_trace = apply_pipe_fusion(optimized)
        trace.extend(fusion_trace)

        optimized, shortcut_trace = apply_metadata_shortcuts(optimized)
        trace.extend(shortcut_trace)

        optimized, branch_trace = apply_branching_optimization(optimized, execution_metadata)
        trace.extend(branch_trace)

        optimizer_metadata = build_optimizer_metadata(
            chain_metadata=chain_metadata,
            optimized_chain_metadata=optimized,
            optimizer_trace=trace,
        )
        optimized_chain_metadata = {
            **optimized,
            "optimizer_contract": {
                "optimizer_version": self.version,
                **optimizer_metadata,
            },
            "optimized_chain_metadata": {
                "ordered_pipe_list": list(optimized.get("ordered_pipe_list") or []),
                "branching_map": dict(optimized.get("branching_map") or {}),
                "merge_strategy": optimized.get("merge_strategy"),
            },
            "optimized_compatibility_contract": {
                "compatibility_level": "stable",
                "compatibility_override": None,
                "compatibility_evaluator_inputs": {
                    "category": "pipe_chain",
                    "chain_name": optimized.get("chain_name"),
                    "chain_version": optimized.get("chain_version"),
                    "optimizer_version": self.version,
                },
            },
        }
        return {
            "optimized_chain_metadata": optimized_chain_metadata,
            "optimizer_identity_hash": optimizer_metadata["optimizer_identity_hash"],
            "optimizer_trace": optimizer_metadata["optimizer_trace"],
        }
