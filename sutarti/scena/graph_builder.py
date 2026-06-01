from __future__ import annotations

from dataclasses import dataclass, field

from ..engine.telemetry.runtime import TelemetryRuntime
from .contracts import ScenaContract
from .errors import ScenaExecutionError
from .graph_schema import ScenaGraphSchema
from .nodes import ScenaNode


@dataclass(frozen=True, slots=True)
class ScenaExecutionGraph:
    contract: ScenaContract
    schema: ScenaGraphSchema
    nodes_by_id: dict[str, ScenaNode]
    topological_order: tuple[str, ...]


@dataclass(slots=True)
class ScenaGraphBuilder:
    telemetry: TelemetryRuntime | None = None
    graph_cache: dict[str, ScenaExecutionGraph] = field(default_factory=dict)

    def build(self, contract: ScenaContract) -> ScenaExecutionGraph:
        try:
            nodes_by_id = {node.node_id: node for node in contract.scena_nodes}
            edges = self._build_edges(contract)
            start_node_id = self._resolve_start(contract)
            end_node_ids = self._resolve_ends(contract)
            allow_cycles = "allow_cycles" in contract.scena_metadata.scena_constraints
            schema = ScenaGraphSchema.from_definition(
                scena_id=contract.scena_id,
                scena_version=contract.scena_version,
                nodes=list(nodes_by_id.keys()),
                edges=edges,
                start_node_id=start_node_id,
                end_node_ids=end_node_ids,
                allow_cycles=allow_cycles,
            )
            graph = ScenaExecutionGraph(
                contract=contract,
                schema=schema,
                nodes_by_id=nodes_by_id,
                topological_order=schema.topological_order(),
            )
            self.graph_cache[contract.scena_id] = graph
            self._emit_graph_event(contract=contract, graph=graph)
            return graph
        except Exception as exc:
            if isinstance(exc, ScenaExecutionError):
                raise
            raise ScenaExecutionError(
                code="E-SUT-SCENA-GRAPH-BUILD",
                message="failed to build scena execution graph",
                details={"scena_id": contract.scena_id, "error": str(exc)},
            ) from exc

    def _build_edges(self, contract: ScenaContract) -> list[dict[str, str]]:
        edges: list[dict[str, str]] = []
        for source in sorted(contract.scena_transitions.keys()):
            mapping = contract.scena_transitions[source]
            for transition in sorted(mapping.keys()):
                target = str(mapping[transition])
                edges.append(
                    {
                        "source": str(source),
                        "transition": str(transition),
                        "target": target,
                    }
                )
        return edges

    def _resolve_start(self, contract: ScenaContract) -> str:
        starts = [node.node_id for node in contract.scena_nodes if node.node_type == "start"]
        if len(starts) != 1:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-GRAPH-BUILD",
                message="scena graph requires exactly one start node",
                details={"scena_id": contract.scena_id},
            )
        return starts[0]

    def _resolve_ends(self, contract: ScenaContract) -> list[str]:
        ends = sorted(node.node_id for node in contract.scena_nodes if node.node_type == "end")
        if not ends:
            raise ScenaExecutionError(
                code="E-SUT-SCENA-GRAPH-BUILD",
                message="scena graph requires at least one end node",
                details={"scena_id": contract.scena_id},
            )
        return ends

    def _emit_graph_event(self, *, contract: ScenaContract, graph: ScenaExecutionGraph) -> None:
        if self.telemetry is None:
            return
        self.telemetry.emit_log(
            level="INFO",
            message="scena graph loaded",
            subsystem="execution",
            operation="scena_graph_load",
            logical_time=0,
            metadata={
                "scena_id": contract.scena_id,
                "scena_version": contract.scena_version,
                "graph_hash": graph.schema.graph_hash,
                "node_count": len(graph.schema.nodes),
                "edge_count": len(graph.schema.edges),
                "visibility": {"mode": "public", "exported": True},
            },
            safety_metadata={"privacy_mode": "public"},
        )


__all__ = ["ScenaExecutionGraph", "ScenaGraphBuilder"]
