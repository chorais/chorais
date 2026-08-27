from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .branching import ScenaBranchingResolver
from .errors import ScenaExecutionError
from .graph_builder import ScenaExecutionGraph
from .safety import ScenaSafetyEnforcer
from .verification import ScenaVerifier


@dataclass(slots=True)
class ScenaTransitionEngine:
    branching: ScenaBranchingResolver = field(default_factory=ScenaBranchingResolver)
    safety: ScenaSafetyEnforcer = field(default_factory=ScenaSafetyEnforcer)
    verifier: ScenaVerifier = field(default_factory=ScenaVerifier)
    telemetry: Any | None = None

    def resolve_next(
        self,
        graph: ScenaExecutionGraph,
        *,
        current_node_id: str,
        request: dict[str, Any],
    ) -> tuple[str, str]:
        if current_node_id not in graph.nodes_by_id:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-TRANSITION",
                message="current node is not part of graph",
                details={"node_id": current_node_id, "scena_id": graph.contract.scena_id},
            )
        node = graph.nodes_by_id[current_node_id]
        if node.node_type == "end":
            return ("end", current_node_id)
        edges = graph.schema.edges_for_source(current_node_id)
        if not edges:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-TRANSITION",
                message="node has no outgoing transitions",
                details={"node_id": current_node_id, "scena_id": graph.contract.scena_id},
            )
        transition_map = {edge["transition"]: edge["target"] for edge in edges}
        transition_key = self.branching.validate_branching(
            node,
            available_transitions=tuple(sorted(transition_map.keys())),
            request=request,
        )
        target = transition_map.get(transition_key)
        if target is None:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-TRANSITION",
                message="resolved transition is missing target",
                details={"node_id": current_node_id, "transition_key": transition_key},
            )
        if target not in graph.nodes_by_id:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-TRANSITION",
                message="transition target is invalid",
                details={"node_id": current_node_id, "target": target},
            )
        self._emit_branching_event(
            graph,
            source_node_id=current_node_id,
            transition_key=transition_key,
            target_node_id=target,
        )
        return (transition_key, target)

    def _emit_branching_event(
        self,
        graph: ScenaExecutionGraph,
        *,
        source_node_id: str,
        transition_key: str,
        target_node_id: str,
    ) -> None:
        if self.telemetry is None:
            return
        transition_id = f"{source_node_id}:{transition_key}:{target_node_id}"
        self.telemetry.emit_log(
            level="INFO",
            message="scena branching resolved",
            subsystem="execution",
            operation="scena_branch",
            logical_time=0,
            metadata={
                "scena_id": graph.contract.scena_id,
                "transition_id": transition_id,
                "source_node_id": source_node_id,
                "transition_key": transition_key,
                "target_node_id": target_node_id,
                "visibility": {"mode": "public", "exported": True},
            },
            safety_metadata={"privacy_mode": "public"},
        )


__all__ = ["ScenaTransitionEngine"]
