from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .errors import ScenaExecutionError
from .graph_builder import ScenaExecutionGraph
from .transition_engine import ScenaTransitionEngine


@dataclass(slots=True)
class ScenaFlowController:
    transition_engine: ScenaTransitionEngine
    telemetry: Any | None = None

    def execute_graph(
        self,
        graph: ScenaExecutionGraph,
        *,
        context: dict[str, Any],
    ) -> tuple[list[dict[str, Any]], list[dict[str, Any]], str | None]:
        current_node_id = graph.schema.start_node_id
        rank = {node_id: index for index, node_id in enumerate(graph.topological_order)}
        visited: set[str] = set()
        node_results: list[dict[str, Any]] = []
        transition_results: list[dict[str, Any]] = []
        terminal_transition_id: str | None = None

        while True:
            if current_node_id in visited:
                raise ScenaExecutionError(
                    code="E-SUT-SCENA-FLOW",
                    message="flow control detected invalid repeated node",
                    details={"node_id": current_node_id, "scena_id": graph.contract.scena_id},
                )
            visited.add(current_node_id)
            node = graph.nodes_by_id[current_node_id]
            transition_key: str | None = None
            next_node_id: str | None = None
            decision_inputs = context.get("request", {}).get("decision_inputs", {})
            has_decision_input = isinstance(decision_inputs, dict) and node.node_id in decision_inputs
            if node.node_type == "decision" and has_decision_input:
                transition_key, next_node_id = self.transition_engine.resolve_next(
                    graph,
                    current_node_id=current_node_id,
                    request=context.get("request", {}),
                )
                node_result = {
                    "node_id": node.node_id,
                    "node_type": node.node_type,
                    "status": "decided",
                    "outcome": transition_key,
                }
            else:
                node_result = node.execute(context)
            node_result = {
                **dict(node_result),
                "scena_node_id": current_node_id,
            }
            node_results.append(node_result)

            metadata = node.canonical_projection().get("node_metadata", {})
            if isinstance(metadata, dict) and bool(metadata.get("terminate", False)):
                terminal_transition_id = f"{current_node_id}:terminate"
                break

            if node.node_type == "end":
                terminal_transition_id = (
                    transition_results[-1]["scena_transition_id"]
                    if transition_results
                    else f"{current_node_id}:end"
                )
                break

            if transition_key is None or next_node_id is None:
                transition_key, next_node_id = self.transition_engine.resolve_next(
                    graph,
                    current_node_id=current_node_id,
                    request=context.get("request", {}),
                )
            transition_id = f"{current_node_id}:{transition_key}:{next_node_id}"
            transition_results.append(
                {
                    "scena_transition_id": transition_id,
                    "source_node_id": current_node_id,
                    "transition_key": transition_key,
                    "target_node_id": next_node_id,
                }
            )
            if graph.schema.allow_cycles is False and rank[next_node_id] <= rank[current_node_id]:
                raise ScenaExecutionError(
                    code="E-SUT-SCENA-FLOW",
                    message="flow violates topological ordering",
                    details={"source": current_node_id, "target": next_node_id},
                )
            current_node_id = next_node_id

        return node_results, transition_results, terminal_transition_id


__all__ = ["ScenaFlowController"]
