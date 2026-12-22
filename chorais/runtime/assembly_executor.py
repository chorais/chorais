from __future__ import annotations

from collections import deque
from dataclasses import dataclass, field
from typing import Any

from chord.ir.types import (
    AssemblyIR,
    ClusterIR,
    EdgeIR,
    AssemblyEffectiveIR,
    GraphIR,
    NameVersionRef,
    NodeIR,
    NormalizedGraph,
    PersonaIR,
    StringIR,
    UseIR,
)
from chorais.runtime.errors import (
    AssemblyDataPropagationError,
    AssemblyExecutionError,
    AssemblyGraphError,
    AssemblyNodeError,
    context_snapshot_from_context,
)
from chorais.runtime.cluster_executor import (
    ClusterExecutionError,
    ClusterExecutor,
    ClusterResult,
    _declared_payload_fields,
    _plain_value_to_value_ir,
)
from chorais.runtime.persona_executor import (
    PersonaExecutionError,
    PersonaExecutor,
    PersonaResult,
)


# ---------------------------------------------------------------------------
# Result and typed errors
# ---------------------------------------------------------------------------


@dataclass
class AssemblyResult:
    output: Any
    node_outputs: dict[str, Any]
    graph_metadata: dict
    safety_violations: list
    logs: list[str]


# ---------------------------------------------------------------------------
# Node-type enumeration
# ---------------------------------------------------------------------------

_NODE_KIND_PERSONA = "persona"
_NODE_KIND_CLUSTER = "cluster"
_NODE_KIND_UNKNOWN = "unknown"


# ---------------------------------------------------------------------------
# Assembly executor
# ---------------------------------------------------------------------------


class AssemblyExecutor:
    """
    DAG-based orchestration layer that executes nodes according to graph semantics.

    Execution lifecycle:
    1. Context initialisation — attaches assembly metadata.
    2. Graph validation    — checks for cycles, missing nodes, invalid edges.
    3. Topological ordering — deterministic Kahn's-algorithm sort.
    4. Node execution      — delegates to PersonaExecutor or ClusterExecutor.
    5. Data propagation    — upstream outputs fed downstream as input_data.
    6. AssemblyResult construction.
    """

    def __init__(
        self,
        persona_executor: PersonaExecutor,
        cluster_executor: ClusterExecutor | None = None,
    ) -> None:
        self._persona_executor = persona_executor
        self._cluster_executor = cluster_executor or ClusterExecutor(persona_executor)

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def execute(
        self,
        assembly_ir: AssemblyIR | AssemblyEffectiveIR,
        input_data: Any,
        context: Any,
    ) -> AssemblyResult:
        logs: list[str] = []
        safety_violations: list[str] = []

        self._initialize_context(assembly_ir, context, logs)

        nodes, adjacency, reverse_adjacency = self._extract_graph(assembly_ir)

        self._validate_graph(nodes, adjacency, reverse_adjacency, assembly_ir)

        ordered_nodes = self._topological_sort(nodes, adjacency)

        self._emit_log(context, logs, f"assembly.graph.ordered count={len(ordered_nodes)}")

        node_outputs: dict[str, Any] = {}
        # Only root nodes (no predecessors) receive the assembly input_data directly.
        # Non-root nodes receive their input exclusively via upstream propagation.
        root_nodes = {n for n in ordered_nodes if not reverse_adjacency.get(n)}
        node_inputs: dict[str, Any] = {n: input_data for n in root_nodes}

        for node_id in ordered_nodes:
            node_ir = self._resolve_node(node_id, assembly_ir)
            node_input = node_inputs.get(node_id, input_data)

            self._emit_log(context, logs, f"assembly.node.execute.start node={node_id}")

            try:
                raw_output = self._execute_node(node_ir, node_input, context, assembly_ir)
            except (PersonaExecutionError, ClusterExecutionError) as exc:
                raise AssemblyNodeError(
                    node_id,
                    str(exc),
                    cause=exc,
                    context_snapshot=context_snapshot_from_context(context),
                ) from exc
            except AssemblyExecutionError:
                raise
            except Exception as exc:
                raise AssemblyNodeError(
                    node_id,
                    str(exc),
                    cause=exc,
                    context_snapshot=context_snapshot_from_context(context),
                ) from exc

            output_value = self._extract_output(raw_output)
            node_outputs[node_id] = output_value

            if hasattr(raw_output, "safety_violations"):
                safety_violations.extend(raw_output.safety_violations)

            self._emit_log(context, logs, f"assembly.node.execute.ok node={node_id}")

            self._propagate(
                node_id,
                output_value,
                adjacency.get(node_id, []),
                node_inputs,
                logs,
                context,
            )

        final_output = self._collect_final_output(ordered_nodes, node_outputs, assembly_ir)

        graph_metadata = {
            "assembly": assembly_ir.name,
            "version": assembly_ir.version,
            "node_count": len(ordered_nodes),
            "execution_order": ordered_nodes,
        }

        self._emit_log(context, logs, "assembly.execute.complete")

        return AssemblyResult(
            output=final_output,
            node_outputs=node_outputs,
            graph_metadata=graph_metadata,
            safety_violations=safety_violations,
            logs=logs,
        )

    # ------------------------------------------------------------------
    # Context initialisation
    # ------------------------------------------------------------------

    def _initialize_context(
        self,
        assembly_ir: AssemblyIR | AssemblyEffectiveIR,
        context: Any,
        logs: list[str],
    ) -> None:
        metadata = self._ensure_metadata(context)
        # G3-C1 compatibility surface normalisation: assembly runtime metadata
        # must not carry deprecated snake_case governance keys.
        if "governance_metadata" in metadata:
            raise AssemblyExecutionError(
                "Deprecated governance field 'governance_metadata' is not allowed; use 'governanceMetadata'"
            )
        metadata["assembly"] = {
            "name": assembly_ir.name,
            "version": assembly_ir.version,
            "profile": getattr(assembly_ir, "profile", None),
        }
        metadata.setdefault("runtime", {})
        self._emit_log(context, logs, "assembly.context.initialized")

    # ------------------------------------------------------------------
    # Graph extraction
    # ------------------------------------------------------------------

    def _extract_graph(
        self,
        assembly_ir: AssemblyIR | AssemblyEffectiveIR,
    ) -> tuple[list[str], dict[str, list[str]], dict[str, list[str]]]:
        """
        Return (node_ids, adjacency, reverse_adjacency) from whatever graph
        representation is stored in the assembly IR.
        """
        graph = assembly_ir.graph

        if isinstance(graph, NormalizedGraph):
            nodes = list(graph.nodes)
            adjacency: dict[str, list[str]] = {k: list(v) for k, v in graph.adjacency.items()}
            reverse_adjacency: dict[str, list[str]] = {
                k: list(v) for k, v in graph.reverse_adjacency.items()
            }
            # Ensure every node appears in both dicts
            for n in nodes:
                adjacency.setdefault(n, [])
                reverse_adjacency.setdefault(n, [])
            return nodes, adjacency, reverse_adjacency

        if isinstance(graph, GraphIR):
            return self._build_from_graphir(graph, assembly_ir)

        # Fallback: derive node list from assembly.nodes dict
        node_dict = getattr(assembly_ir, "nodes", {}) or {}
        nodes = sorted(node_dict.keys())
        adjacency = {n: [] for n in nodes}
        reverse_adjacency = {n: [] for n in nodes}
        return nodes, adjacency, reverse_adjacency

    def _build_from_graphir(
        self,
        graph: GraphIR,
        assembly_ir: AssemblyIR | AssemblyEffectiveIR,
    ) -> tuple[list[str], dict[str, list[str]], dict[str, list[str]]]:
        node_dict = getattr(assembly_ir, "nodes", {}) or {}
        graph_node_dict = getattr(graph, "nodes", {}) or {}
        all_node_ids: set[str] = set(node_dict.keys()) | set(graph_node_dict.keys())

        adjacency: dict[str, list[str]] = {n: [] for n in all_node_ids}
        reverse_adjacency: dict[str, list[str]] = {n: [] for n in all_node_ids}

        for edge in graph.edges:
            src, tgt = edge.source, edge.target
            adjacency.setdefault(src, [])
            reverse_adjacency.setdefault(tgt, [])
            if tgt not in adjacency[src]:
                adjacency[src].append(tgt)
            if src not in reverse_adjacency[tgt]:
                reverse_adjacency[tgt].append(src)

        return sorted(all_node_ids), adjacency, reverse_adjacency

    # ------------------------------------------------------------------
    # Graph validation
    # ------------------------------------------------------------------

    def _validate_graph(
        self,
        nodes: list[str],
        adjacency: dict[str, list[str]],
        reverse_adjacency: dict[str, list[str]],
        assembly_ir: AssemblyIR | AssemblyEffectiveIR,
    ) -> None:
        node_set = set(nodes)
        assembly_nodes = getattr(assembly_ir, "nodes", {}) or {}

        # All nodes referenced in the graph must exist in assembly.nodes
        for node_id in nodes:
            if node_id not in assembly_nodes:
                raise AssemblyGraphError(
                    f"Node '{node_id}' referenced in graph but not defined in assembly",
                    context_snapshot=context_snapshot_from_context(assembly_ir),
                )

        # All edge targets/sources must be declared nodes
        for src, targets in adjacency.items():
            for tgt in targets:
                if tgt not in node_set:
                    raise AssemblyGraphError(
                        f"Edge '{src}' → '{tgt}' references unknown node '{tgt}'",
                        context_snapshot=context_snapshot_from_context(assembly_ir),
                    )
            if src not in node_set:
                raise AssemblyGraphError(
                    f"Edge source '{src}' references unknown node '{src}'",
                    context_snapshot=context_snapshot_from_context(assembly_ir),
                )

        # Cycle detection via DFS
        self._assert_acyclic(nodes, adjacency)

    def _assert_acyclic(
        self,
        nodes: list[str],
        adjacency: dict[str, list[str]],
    ) -> None:
        WHITE, GREY, BLACK = 0, 1, 2
        colour: dict[str, int] = {n: WHITE for n in nodes}

        def dfs(node: str) -> None:
            colour[node] = GREY
            for neighbour in sorted(adjacency.get(node, [])):
                if colour[neighbour] == GREY:
                    raise AssemblyGraphError(
                        f"Cycle detected in assembly graph involving node '{neighbour}'"
                    )
                if colour[neighbour] == WHITE:
                    dfs(neighbour)
            colour[node] = BLACK

        for n in nodes:
            if colour[n] == WHITE:
                dfs(n)

    # ------------------------------------------------------------------
    # Topological sort (Kahn's algorithm — deterministic)
    # ------------------------------------------------------------------

    def _topological_sort(
        self,
        nodes: list[str],
        adjacency: dict[str, list[str]],
    ) -> list[str]:
        in_degree: dict[str, int] = {n: 0 for n in nodes}
        for src in nodes:
            for tgt in adjacency.get(src, []):
                in_degree[tgt] = in_degree.get(tgt, 0) + 1

        # Initialise queue with zero-in-degree nodes in sorted order (determinism)
        queue: deque[str] = deque(sorted(n for n in nodes if in_degree[n] == 0))
        order: list[str] = []

        while queue:
            node = queue.popleft()
            order.append(node)
            for neighbour in sorted(adjacency.get(node, [])):
                in_degree[neighbour] -= 1
                if in_degree[neighbour] == 0:
                    # Insert in sorted position to maintain determinism
                    inserted = False
                    for i, q in enumerate(queue):
                        if neighbour < q:
                            queue.insert(i, neighbour)
                            inserted = True
                            break
                    if not inserted:
                        queue.append(neighbour)

        if len(order) != len(nodes):
            raise AssemblyGraphError(
                "Topological sort incomplete — graph contains a cycle"
            )

        return order

    # ------------------------------------------------------------------
    # Node resolution and execution
    # ------------------------------------------------------------------

    def _resolve_node(
        self,
        node_id: str,
        assembly_ir: AssemblyIR | AssemblyEffectiveIR,
    ) -> NodeIR:
        nodes = getattr(assembly_ir, "nodes", {}) or {}
        if node_id not in nodes:
            raise AssemblyGraphError(
                f"Node '{node_id}' not found in assembly",
                context_snapshot=context_snapshot_from_context(assembly_ir),
            )
        return nodes[node_id]

    def _execute_node(
        self,
        node_ir: NodeIR,
        input_data: Any,
        context: Any,
        assembly_ir: AssemblyIR | AssemblyEffectiveIR,
    ) -> PersonaResult | ClusterResult | Any:
        kind = self._determine_node_kind(node_ir, assembly_ir)

        if kind == _NODE_KIND_PERSONA:
            persona_ir = self._build_persona_ir(node_ir)
            return self._persona_executor.execute(persona_ir, input_data, context)

        if kind == _NODE_KIND_CLUSTER:
            cluster_ir = self._build_cluster_ir(node_ir)
            return self._cluster_executor.execute(cluster_ir, input_data, context)

        # Unknown / tool / pipe — defer to persona executor for now so the
        # lifecycle still fires; the node's provider/model fields drive dispatch.
        persona_ir = self._build_persona_ir(node_ir)
        return self._persona_executor.execute(persona_ir, input_data, context)

    def _determine_node_kind(
        self,
        node_ir: NodeIR,
        assembly_ir: AssemblyIR | AssemblyEffectiveIR,
    ) -> str:
        using = node_ir.using

        # Resolve using to (name, version) pair
        if isinstance(using, NameVersionRef):
            name, version = using.name, using.version
        elif isinstance(using, str) and "@" in using:
            name, version = using.split("@", 1)
        else:
            name = str(using)
            version = None

        # Check uses list (AssemblyIR) or uses dict (AssemblyEffectiveIR)
        uses = getattr(assembly_ir, "uses", None)
        if isinstance(uses, list):
            for use in uses:
                if isinstance(use, UseIR) and use.name == name:
                    return use.kind
        elif isinstance(uses, dict):
            for alias, ref in uses.items():
                if isinstance(ref, NameVersionRef) and ref.name == name:
                    # AssemblyEffectiveIR doesn't carry kind; infer from context key
                    return _NODE_KIND_PERSONA

        # Fallback: treat as persona
        return _NODE_KIND_PERSONA

    def _resolve_declared_payload(self, registry: Any, key: str) -> dict[str, Any] | None:
        """W2-M1 M1-A: resolve a declared registry payload, or None when absent.

        Lookup failure (payload absent, registry missing or unreadable)
        preserves the pre-W2-M1 behaviour exactly — declared cognition is
        carried only when a declaration actually exists; values are never
        fabricated (commission AC-01/AC-04).
        """
        if registry is None:
            return None
        get = getattr(registry, "get", None)
        if not callable(get):
            return None
        try:
            payload = get(key)
        except Exception:
            return None
        return payload if isinstance(payload, dict) else None

    def _build_persona_ir(self, node_ir: NodeIR) -> PersonaIR:
        """Build a PersonaIR from a NodeIR for execution."""
        using = node_ir.using
        if isinstance(using, NameVersionRef):
            name, version = using.name, using.version
        elif isinstance(using, str) and "@" in using:
            name, version = using.split("@", 1)
        else:
            # PC-2 fail-closed versioning (ADR-0151): versionless `using`
            # references are rejected; no silent default version. W2-M1 M1-A:
            # correct typed-error construction (node_id + reason) so the
            # documented fail-closed rejection surfaces as AssemblyNodeError,
            # not a TypeError.
            raise AssemblyNodeError(
                node_ir.id,
                f"using reference '{using}' is versionless; expected Name@Version",
            )

        # W2-M1 M1-A: carry the declared cognition (including
        # Merge providers/models into config alongside any node args
        config: dict = {}
        for key, val in node_ir.providers.items():
            config["provider"] = val
            break
        for key, val in node_ir.models.items():
            config["model"] = val
            break
        config.update(node_ir.args)

        # W2-M1 M1-A: carry the declared cognition (and declared
        # provider/model config) of the referenced persona payload. Node-level
        # config overrides the declaration (config-overrides-cognition
        # precedence preserved); absence keeps the prior behaviour.
        # Declared precedence: node config > payload top-level binding
        # (`provider`/`model`, matching the registry's established binding
        # view) > payload `config` block. The binding never loses to a
        # supplementary config field of the same declaration.
        cognition: dict = {}
        hub = getattr(self._persona_executor, "registry_hub", None)
        personas_registry = getattr(hub, "personas", None) if hub is not None else None
        payload = self._resolve_declared_payload(personas_registry, f"{name}@{version}")
        if payload is not None:
            cognition = _declared_payload_fields(payload, "cognition")
            for field_name in ("provider", "model"):
                if field_name not in config and isinstance(payload.get(field_name), str):
                    config[field_name] = StringIR(payload[field_name])
            declared_config = _declared_payload_fields(payload, "config")
            for field_name, value in declared_config.items():
                config.setdefault(field_name, value)

        return PersonaIR(
            name=name,
            version=version,
            cognition=cognition,
            config=config,
            profile="major",
        )

    def _build_cluster_ir(self, node_ir: NodeIR) -> ClusterIR:
        """Build a minimal ClusterIR from a NodeIR for execution."""
        using = node_ir.using
        if isinstance(using, NameVersionRef):
            name, version = using.name, using.version
        elif isinstance(using, str) and "@" in using:
            name, version = using.split("@", 1)
        else:
            # PC-2 fail-closed versioning (ADR-0151): versionless `using`
            # references are rejected; no silent default version. W2-M1 M1-A:
            # correct typed-error construction (node_id + reason) so the
            # documented fail-closed rejection surfaces as AssemblyNodeError,
            # not a TypeError.
            raise AssemblyNodeError(
                node_ir.id,
                f"using reference '{using}' is versionless; expected Name@Version",
            )

        # W2-M1 M1-A: carry the declared cognition (and declared
        # provider/model config)
        # `persona_ids` member list, carried verbatim under its declared key)
        # and declared config of the referenced cluster payload. Node args
        # override the declaration; absence keeps the prior behaviour.
        cognition: dict = {}
        config: dict = dict(node_ir.args)
        hub = getattr(self._persona_executor, "registry_hub", None)
        clusters_registry = getattr(hub, "clusters", None) if hub is not None else None
        payload = self._resolve_declared_payload(clusters_registry, f"{name}@{version}")
        if payload is not None:
            cognition = _declared_payload_fields(payload, "cognition")
            member_ids = payload.get("persona_ids")
            if isinstance(member_ids, list):
                converted_members = _plain_value_to_value_ir(member_ids)
                if converted_members is not None:
                    cognition.setdefault("persona_ids", converted_members)
            # W2-M3 M3-B/M3-C: declared top-level `weights`/`strategy` carried
            # verbatim under their declared keys (same precedence and
            # never-fabricate convention as the scena carriage — see
            # scena_executor._resolve_stage_cluster).
            for declared_key in ("weights", "strategy"):
                declared_value = payload.get(declared_key)
                if declared_value is None:
                    continue
                converted = _plain_value_to_value_ir(declared_value)
                if converted is not None:
                    cognition.setdefault(declared_key, converted)
            declared_config = _declared_payload_fields(payload, "config")
            for field_name, value in declared_config.items():
                config.setdefault(field_name, value)

        return ClusterIR(
            name=name,
            version=version,
            cognition=cognition,
            config=config,
            profile="major",
        )

    # ------------------------------------------------------------------
    # Output extraction and data propagation
    # ------------------------------------------------------------------

    def _extract_output(self, raw_output: Any) -> Any:
        """Normalise executor result to a plain Python value."""
        if isinstance(raw_output, (PersonaResult, ClusterResult)):
            return raw_output.output
        return raw_output

    def _propagate(
        self,
        source_node: str,
        output_value: Any,
        downstream_nodes: list[str],
        node_inputs: dict[str, Any],
        logs: list[str],
        context: Any,
    ) -> None:
        for target_node in downstream_nodes:
            existing = node_inputs.get(target_node)
            if existing is None:
                node_inputs[target_node] = output_value
            elif isinstance(existing, list):
                existing.append(output_value)
            else:
                # Fan-in: multiple upstream inputs — collect as list
                node_inputs[target_node] = [existing, output_value]
            self._emit_log(
                context,
                logs,
                f"assembly.data.propagate source={source_node} target={target_node}",
            )

    def _collect_final_output(
        self,
        ordered_nodes: list[str],
        node_outputs: dict[str, Any],
        assembly_ir: AssemblyIR | AssemblyEffectiveIR,
    ) -> Any:
        """
        The final output is the output of the last node in execution order
        that has no outgoing edges (a terminal/sink node).

        Falls back to the last executed node if no explicit sink exists.
        """
        graph = assembly_ir.graph
        adjacency: dict[str, list[str]] = {}

        if isinstance(graph, NormalizedGraph):
            adjacency = {k: list(v) for k, v in graph.adjacency.items()}
        elif isinstance(graph, GraphIR):
            for edge in graph.edges:
                adjacency.setdefault(edge.source, []).append(edge.target)

        sink_nodes = [n for n in ordered_nodes if not adjacency.get(n)]

        # Return the last sink's output in execution order
        for node_id in reversed(ordered_nodes):
            if node_id in sink_nodes and node_id in node_outputs:
                return node_outputs[node_id]

        # Fallback: last executed node
        for node_id in reversed(ordered_nodes):
            if node_id in node_outputs:
                return node_outputs[node_id]

        return None

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _ensure_metadata(
        self, context: Any, context_obj: Any = None
    ) -> dict[str, Any]:
        obj = context_obj if context_obj is not None else context
        if obj is None:
            return {}
        if isinstance(obj, dict):
            metadata = obj.setdefault("metadata", {})
            if isinstance(metadata, dict):
                return metadata
            raise AssemblyExecutionError("Execution context metadata must be a dictionary")

        metadata = getattr(obj, "metadata", None)
        if metadata is None:
            setattr(obj, "metadata", {})
            metadata = getattr(obj, "metadata")

        if not isinstance(metadata, dict):
            raise AssemblyExecutionError("Execution context metadata must be a dictionary")
        return metadata

    def _emit_log(self, context: Any, logs: list[str], message: str) -> None:
        logs.append(message)
        log_func = getattr(context, "log", None)
        if callable(log_func):
            log_func(
                level="INFO",
                message=message,
                source="AssemblyExecutor",
                category="assembly",
            )


__all__ = [
    "AssemblyDataPropagationError",
    "AssemblyExecutionError",
    "AssemblyExecutor",
    "AssemblyGraphError",
    "AssemblyNodeError",
    "AssemblyResult",
]
