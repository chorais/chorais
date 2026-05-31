from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass
import hashlib
import json
from typing import Any, Mapping

from chord.pipeline_v2.types import EffectiveScenaIRv2, ScenaIRv2

from .capability_resolution import (
    CapabilityBindings,
    CapabilityInference,
    CapabilityResolution,
    PersonaRouteEdge,
    PersonaRoutingGraph,
)


_REQUIRED_DISTRIBUTED_KEYS = (
    "partition_key",
    "lease_key",
    "commit_key",
    "reconcile_key",
    "replay_collector",
)


@dataclass(frozen=True, slots=True)
class PersonaSemanticDiagnostic:
    code: str
    family: str
    severity: str
    surface: str
    path: str
    message: str
    metadata: dict[str, object]


@dataclass(frozen=True, slots=True)
class PersonaSemanticEnforcementReport:
    diagnostics: tuple[PersonaSemanticDiagnostic, ...]
    grouped: dict[str, tuple[dict[str, object], ...]]
    summary: dict[str, object]


def _canonical_json(payload: Mapping[str, Any]) -> str:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _digest(payload: Mapping[str, Any]) -> str:
    return hashlib.sha256(_canonical_json(payload).encode("utf-8")).hexdigest()


def _as_mapping(value: object) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _diag(
    *,
    code: str,
    family: str,
    severity: str,
    surface: str,
    path: str,
    message: str,
    metadata: Mapping[str, object] | None = None,
) -> PersonaSemanticDiagnostic:
    return PersonaSemanticDiagnostic(
        code=code,
        family=family,
        severity=severity,
        surface=surface,
        path=path,
        message=message,
        metadata=dict(sorted((metadata or {}).items())),
    )


def _keys_sorted(mapping: Mapping[str, Any]) -> bool:
    return list(mapping.keys()) == sorted(mapping.keys())


def _iter_nested_maps(prefix: str, value: object) -> list[tuple[str, Mapping[str, Any]]]:
    mapping = _as_mapping(value)
    if not mapping:
        return []
    items: list[tuple[str, Mapping[str, Any]]] = [(prefix, mapping)]
    for key in sorted(mapping):
        child = mapping[key]
        if isinstance(child, Mapping):
            items.extend(_iter_nested_maps(f"{prefix}.{key}", child))
    return items


def _reachable_nodes(graph: PersonaRoutingGraph, source_persona_id: str) -> set[str]:
    nodes = {node.persona_id for node in graph.nodes}
    edges = sorted(
        (edge for edge in graph.edges if edge.active),
        key=lambda edge: (edge.precedence, edge.to_persona_id, edge.edge_id),
    )
    if source_persona_id not in nodes:
        return set()

    visited: set[str] = set()
    stack = [source_persona_id]
    while stack:
        current = stack.pop()
        if current in visited:
            continue
        visited.add(current)
        for edge in edges:
            if edge.from_persona_id == current and edge.to_persona_id in nodes and edge.to_persona_id not in visited:
                stack.append(edge.to_persona_id)
    return visited


def _edge_index(graph: PersonaRoutingGraph) -> dict[str, PersonaRouteEdge]:
    return {edge.edge_id: edge for edge in graph.edges}


def _collect_routing_diagnostics(
    *,
    graph: PersonaRoutingGraph,
    source_persona_id: str,
    resolution: CapabilityResolution | None,
) -> list[PersonaSemanticDiagnostic]:
    diagnostics: list[PersonaSemanticDiagnostic] = []
    node_ids = [node.persona_id for node in graph.nodes]
    node_set = set(node_ids)

    if len(node_ids) != len(node_set):
        diagnostics.append(
            _diag(
                code="E-PSAF-ROUTING-DUPLICATE-NODE",
                family="E-PSAF-ROUTING",
                severity="error",
                surface="routing",
                path="graph.nodes",
                message="persona node ids must be unique",
                metadata={"node_count": len(node_ids), "unique_count": len(node_set)},
            )
        )

    if source_persona_id not in node_set:
        diagnostics.append(
            _diag(
                code="E-PSAF-ROUTING-SOURCE-MISSING",
                family="E-PSAF-ROUTING",
                severity="error",
                surface="routing",
                path="source_persona_id",
                message="source persona id must reference a declared persona node",
                metadata={"source_persona_id": source_persona_id},
            )
        )

    edge_ids = [edge.edge_id for edge in graph.edges]
    if len(edge_ids) != len(set(edge_ids)):
        diagnostics.append(
            _diag(
                code="E-PSAF-ROUTING-DUPLICATE-EDGE",
                family="E-PSAF-ROUTING",
                severity="error",
                surface="routing",
                path="graph.edges",
                message="routing edge ids must be unique",
                metadata={},
            )
        )

    for index, edge in enumerate(graph.edges):
        edge_path = f"graph.edges[{index}]"
        if edge.from_persona_id not in node_set:
            diagnostics.append(
                _diag(
                    code="E-PSAF-ROUTING-INVALID-TARGET",
                    family="E-PSAF-ROUTING",
                    severity="error",
                    surface="routing",
                    path=f"{edge_path}.from_persona_id",
                    message="edge source persona is not declared",
                    metadata={"from_persona_id": edge.from_persona_id, "edge_id": edge.edge_id},
                )
            )
        if edge.to_persona_id not in node_set:
            diagnostics.append(
                _diag(
                    code="E-PSAF-ROUTING-INVALID-TARGET",
                    family="E-PSAF-ROUTING",
                    severity="error",
                    surface="routing",
                    path=f"{edge_path}.to_persona_id",
                    message="edge target persona is not declared",
                    metadata={"to_persona_id": edge.to_persona_id, "edge_id": edge.edge_id},
                )
            )
        if isinstance(edge.match_all, Mapping) and not _keys_sorted(edge.match_all):
            diagnostics.append(
                _diag(
                    code="E-PSAF-DET-ROUTING-MAP-ORDER",
                    family="E-PSAF-DET",
                    severity="error",
                    surface="determinism",
                    path=f"{edge_path}.match_all",
                    message="routing match metadata keys must be canonical-sorted",
                    metadata={"edge_id": edge.edge_id},
                )
            )

    reachable = _reachable_nodes(graph, source_persona_id)
    for persona_id in sorted(node_set - reachable):
        diagnostics.append(
            _diag(
                code="E-PSAF-ROUTING-UNREACHABLE-NODE",
                family="E-PSAF-ROUTING",
                severity="error",
                surface="routing",
                path="graph.nodes",
                message="persona node is unreachable from source",
                metadata={"persona_id": persona_id},
            )
        )

    for edge in graph.edges:
        if edge.active and edge.from_persona_id not in reachable:
            diagnostics.append(
                _diag(
                    code="E-PSAF-ROUTING-UNREACHABLE-EDGE",
                    family="E-PSAF-ROUTING",
                    severity="error",
                    surface="routing",
                    path=f"graph.edges[{edge.edge_id}]",
                    message="active routing edge is unreachable because source node is unreachable",
                    metadata={"edge_id": edge.edge_id},
                )
            )

    if resolution is not None:
        lineage = resolution.lineage
        if not lineage.persona_path:
            diagnostics.append(
                _diag(
                    code="E-PSAF-LINEAGE-EMPTY",
                    family="E-PSAF-LINEAGE",
                    severity="error",
                    surface="lineage",
                    path="resolution.lineage.persona_path",
                    message="lineage persona path must be non-empty",
                    metadata={},
                )
            )
        else:
            if lineage.persona_path[0] != resolution.root_persona_id:
                diagnostics.append(
                    _diag(
                        code="E-PSAF-LINEAGE-ROOT-MISMATCH",
                        family="E-PSAF-LINEAGE",
                        severity="error",
                        surface="lineage",
                        path="resolution.lineage.persona_path",
                        message="lineage root must equal resolution root persona id",
                        metadata={
                            "lineage_root": lineage.persona_path[0],
                            "resolution_root": resolution.root_persona_id,
                        },
                    )
                )
            if lineage.persona_path[-1] != resolution.resolved_persona_id:
                diagnostics.append(
                    _diag(
                        code="E-PSAF-LINEAGE-RESOLVED-MISMATCH",
                        family="E-PSAF-LINEAGE",
                        severity="error",
                        surface="lineage",
                        path="resolution.lineage.persona_path",
                        message="lineage tail must equal resolved persona id",
                        metadata={
                            "lineage_tail": lineage.persona_path[-1],
                            "resolved_persona_id": resolution.resolved_persona_id,
                        },
                    )
                )
            if len(set(lineage.persona_path)) != len(lineage.persona_path):
                diagnostics.append(
                    _diag(
                        code="E-PSAF-LINEAGE-INVALID-INHERITANCE-CHAIN",
                        family="E-PSAF-LINEAGE",
                        severity="error",
                        surface="lineage",
                        path="resolution.lineage.persona_path",
                        message="lineage path must be acyclic",
                        metadata={"persona_path": list(lineage.persona_path)},
                    )
                )
            for persona_id in lineage.persona_path:
                if persona_id not in node_set:
                    diagnostics.append(
                        _diag(
                            code="E-PSAF-LINEAGE-INVALID-REFERENCE",
                            family="E-PSAF-LINEAGE",
                            severity="error",
                            surface="lineage",
                            path="resolution.lineage.persona_path",
                            message="lineage references undeclared persona node",
                            metadata={"persona_id": persona_id},
                        )
                    )

        if len(lineage.edge_path) != max(len(lineage.persona_path) - 1, 0):
            diagnostics.append(
                _diag(
                    code="E-PSAF-LINEAGE-EDGE-LENGTH",
                    family="E-PSAF-LINEAGE",
                    severity="error",
                    surface="lineage",
                    path="resolution.lineage.edge_path",
                    message="lineage edge path length must equal persona_path length - 1",
                    metadata={
                        "edge_path": len(lineage.edge_path),
                        "persona_path": len(lineage.persona_path),
                    },
                )
            )

        edge_lookup = _edge_index(graph)
        for edge_id in lineage.edge_path:
            edge = edge_lookup.get(edge_id)
            if edge is None:
                diagnostics.append(
                    _diag(
                        code="E-PSAF-LINEAGE-INVALID-REFERENCE",
                        family="E-PSAF-LINEAGE",
                        severity="error",
                        surface="lineage",
                        path="resolution.lineage.edge_path",
                        message="lineage references undeclared routing edge",
                        metadata={"edge_id": edge_id},
                    )
                )

    return diagnostics


def _collect_capability_diagnostics(
    *,
    inferred: tuple[CapabilityInference, ...] | None,
    resolution: CapabilityResolution | None,
    bindings: CapabilityBindings | None,
    scena_invocations: tuple[Mapping[str, Any], ...] | None,
    ir_v2: ScenaIRv2 | None,
    effective_ir_v2: EffectiveScenaIRv2 | None,
    forbidden_persona_capabilities: tuple[tuple[str, str], ...],
) -> list[PersonaSemanticDiagnostic]:
    diagnostics: list[PersonaSemanticDiagnostic] = []

    inferred_entries = inferred or ()
    inference_keys: set[tuple[str, str, str]] = set()
    for index, item in enumerate(inferred_entries):
        path = f"inferred[{index}]"
        if not item.capability_id.strip():
            diagnostics.append(
                _diag(
                    code="E-PSAF-CAP-INFERENCE-EMPTY",
                    family="E-PSAF-CAPABILITY",
                    severity="error",
                    surface="capability",
                    path=f"{path}.capability_id",
                    message="capability inference capability_id must be non-empty",
                    metadata={"source": item.source},
                )
            )
        key = (item.capability_id, item.source, item.evidence)
        if key in inference_keys:
            diagnostics.append(
                _diag(
                    code="E-PSAF-CAP-INFERENCE-DUPLICATE",
                    family="E-PSAF-CAPABILITY",
                    severity="error",
                    surface="capability",
                    path=path,
                    message="capability inferences must be unique on (capability_id, source, evidence)",
                    metadata={"capability_id": item.capability_id},
                )
            )
        inference_keys.add(key)

    if resolution is None:
        return diagnostics

    resolved_ids = [item.identity.capability_id for item in resolution.ordered_capabilities]
    if not resolved_ids:
        diagnostics.append(
            _diag(
                code="E-PSAF-CAP-RESOLUTION-EMPTY",
                family="E-PSAF-CAPABILITY",
                severity="error",
                surface="capability",
                path="resolution.ordered_capabilities",
                message="resolved capability set must be non-empty",
                metadata={},
            )
        )

    if len(resolved_ids) != len(set(resolved_ids)):
        diagnostics.append(
            _diag(
                code="E-PSAF-CAP-RESOLUTION-DUPLICATE",
                family="E-PSAF-CAPABILITY",
                severity="error",
                surface="capability",
                path="resolution.ordered_capabilities",
                message="resolved capability ids must be unique",
                metadata={"resolved_ids": resolved_ids},
            )
        )

    if tuple(sorted(resolved_ids)) != tuple(resolved_ids):
        diagnostics.append(
            _diag(
                code="E-PSAF-DET-CAPABILITY-ORDER",
                family="E-PSAF-DET",
                severity="error",
                surface="determinism",
                path="resolution.ordered_capabilities",
                message="resolved capabilities must be canonical-sorted",
                metadata={"resolved_ids": resolved_ids},
            )
        )

    for index, record in enumerate(resolution.ordered_capabilities):
        if record.precedence != index:
            diagnostics.append(
                _diag(
                    code="E-PSAF-CAP-RESOLUTION-PRECEDENCE",
                    family="E-PSAF-CAPABILITY",
                    severity="error",
                    surface="capability",
                    path=f"resolution.ordered_capabilities[{index}].precedence",
                    message="capability precedence must match deterministic ordering index",
                    metadata={"precedence": record.precedence, "expected": index},
                )
            )

    expected_digest = _digest(
        {
            "root_persona_id": resolution.lineage.root_persona_id,
            "resolved_persona_id": resolution.lineage.resolved_persona_id,
            "persona_path": list(resolution.lineage.persona_path),
            "edge_path": list(resolution.lineage.edge_path),
            "capability_path": list(resolution.lineage.capability_path),
        }
    )
    if expected_digest != resolution.lineage.lineage_digest:
        diagnostics.append(
            _diag(
                code="E-PSAF-CAP-LINEAGE-DIGEST",
                family="E-PSAF-CAPABILITY",
                severity="error",
                surface="lineage",
                path="resolution.lineage.lineage_digest",
                message="lineage digest must be canonical and reproducible",
                metadata={
                    "lineage_digest": resolution.lineage.lineage_digest,
                    "expected": expected_digest,
                },
            )
        )

    metadata = _as_mapping(resolution.metadata)
    capability_meta = _as_mapping(metadata.get("capability"))
    lineage_meta = _as_mapping(metadata.get("lineage"))
    if capability_meta.get("resolved_count") != len(resolution.ordered_capabilities):
        diagnostics.append(
            _diag(
                code="E-PSAF-CAP-METADATA-COUNT",
                family="E-PSAF-METADATA",
                severity="error",
                surface="metadata",
                path="resolution.metadata.capability.resolved_count",
                message="capability metadata resolved_count must match resolved capability length",
                metadata={
                    "resolved_count": capability_meta.get("resolved_count"),
                    "expected": len(resolution.ordered_capabilities),
                },
            )
        )

    if tuple(capability_meta.get("resolved_ids", ())) != tuple(resolved_ids):
        diagnostics.append(
            _diag(
                code="E-PSAF-CAP-METADATA-IDS",
                family="E-PSAF-METADATA",
                severity="error",
                surface="metadata",
                path="resolution.metadata.capability.resolved_ids",
                message="capability metadata resolved_ids must match resolved capability ids",
                metadata={},
            )
        )

    if lineage_meta.get("lineage_digest") != resolution.lineage.lineage_digest:
        diagnostics.append(
            _diag(
                code="E-PSAF-CAP-METADATA-LINEAGE",
                family="E-PSAF-METADATA",
                severity="error",
                surface="metadata",
                path="resolution.metadata.lineage.lineage_digest",
                message="lineage metadata digest must match resolution lineage digest",
                metadata={},
            )
        )

    persona_scope = _as_mapping(_as_mapping(metadata.get("persona")).get("scope"))
    del persona_scope

    if bindings is not None:
        persona_binding = _as_mapping(bindings.persona_binding)
        if persona_binding.get("persona_id") != resolution.resolved_persona_id:
            diagnostics.append(
                _diag(
                    code="E-PSAF-BIND-PERSONA-ID",
                    family="E-PSAF-BIND",
                    severity="error",
                    surface="binding",
                    path="bindings.persona_binding.persona_id",
                    message="persona binding id must match resolution resolved persona id",
                    metadata={},
                )
            )
        if tuple(persona_binding.get("capability_ids", ())) != tuple(resolved_ids):
            diagnostics.append(
                _diag(
                    code="E-PSAF-BIND-PERSONA-CAPABILITY",
                    family="E-PSAF-BIND",
                    severity="error",
                    surface="binding",
                    path="bindings.persona_binding.capability_ids",
                    message="persona binding capability ids must match resolved capability ids",
                    metadata={},
                )
            )

        if persona_binding.get("lineage_digest") != resolution.lineage.lineage_digest:
            diagnostics.append(
                _diag(
                    code="E-PSAF-BIND-PERSONA-LINEAGE",
                    family="E-PSAF-BIND",
                    severity="error",
                    surface="binding",
                    path="bindings.persona_binding.lineage_digest",
                    message="persona binding lineage digest must match resolution lineage digest",
                    metadata={},
                )
            )

        scena_binding = _as_mapping(bindings.scena_binding)
        invocation_bindings = scena_binding.get("invocation_bindings")
        if not isinstance(invocation_bindings, list):
            diagnostics.append(
                _diag(
                    code="E-PSAF-BIND-SCENA-SHAPE",
                    family="E-PSAF-BIND",
                    severity="error",
                    surface="binding",
                    path="bindings.scena_binding.invocation_bindings",
                    message="scena binding invocation_bindings must be a list",
                    metadata={},
                )
            )
            invocation_bindings = []

        invocation_ids = [str(_as_mapping(item).get("invocation_id") or "") for item in invocation_bindings]
        if invocation_ids != sorted(invocation_ids):
            diagnostics.append(
                _diag(
                    code="E-PSAF-DET-SCENA-BINDING-ORDER",
                    family="E-PSAF-DET",
                    severity="error",
                    surface="determinism",
                    path="bindings.scena_binding.invocation_bindings",
                    message="scena invocation bindings must be canonical-sorted by invocation_id",
                    metadata={"invocation_ids": invocation_ids},
                )
            )

        if len(invocation_ids) != len(set(invocation_ids)):
            diagnostics.append(
                _diag(
                    code="E-PSAF-BIND-SCENA-DUPLICATE",
                    family="E-PSAF-BIND",
                    severity="error",
                    surface="binding",
                    path="bindings.scena_binding.invocation_bindings",
                    message="scena invocation binding ids must be unique",
                    metadata={"invocation_ids": invocation_ids},
                )
            )

        for index, item in enumerate(invocation_bindings):
            binding_item = _as_mapping(item)
            capability_id = str(binding_item.get("capability_id") or "").strip()
            if not capability_id:
                diagnostics.append(
                    _diag(
                        code="E-PSAF-BIND-SCENA-CAPABILITY",
                        family="E-PSAF-BIND",
                        severity="error",
                        surface="binding",
                        path=f"bindings.scena_binding.invocation_bindings[{index}].capability_id",
                        message="scena invocation binding capability_id must be non-empty",
                        metadata={},
                    )
                )
            elif capability_id not in set(resolved_ids):
                diagnostics.append(
                    _diag(
                        code="E-PSAF-BIND-SCENA-CAPABILITY",
                        family="E-PSAF-BIND",
                        severity="error",
                        surface="binding",
                        path=f"bindings.scena_binding.invocation_bindings[{index}].capability_id",
                        message="scena invocation binding capability_id must resolve from capability resolution",
                        metadata={"capability_id": capability_id},
                    )
                )

        if scena_invocations:
            expected_ids = sorted(str(_as_mapping(item).get("id") or _as_mapping(item).get("target") or "invocation") for item in scena_invocations)
            if sorted(invocation_ids) != expected_ids:
                diagnostics.append(
                    _diag(
                        code="E-PSAF-BIND-SCENA-COVERAGE",
                        family="E-PSAF-BIND",
                        severity="error",
                        surface="binding",
                        path="bindings.scena_binding.invocation_bindings",
                        message="scena invocation bindings must cover the input invocation set",
                        metadata={"expected": expected_ids, "actual": sorted(invocation_ids)},
                    )
                )

        ir_binding = _as_mapping(bindings.ir_v2_binding)
        cap_binding = _as_mapping(ir_binding.get("capability"))
        bound_capability_id = str(cap_binding.get("capability_id") or "").strip()
        if scena_invocations and not bound_capability_id:
            diagnostics.append(
                _diag(
                    code="E-PSAF-BIND-IR-CAPABILITY-ID",
                    family="E-PSAF-BIND",
                    severity="error",
                    surface="binding",
                    path="bindings.ir_v2_binding.capability.capability_id",
                    message="IR capability binding requires non-empty capability_id for invocation-bearing graphs",
                    metadata={},
                )
            )

        if bound_capability_id and bound_capability_id not in set(resolved_ids):
            declared_capabilities = {
                cap for cap in (
                    str(ir_v2.capability.capability_id).strip() if ir_v2 is not None else "",
                    str(effective_ir_v2.capability.capability_id).strip() if effective_ir_v2 is not None else "",
                )
                if cap
            }
            if bound_capability_id not in declared_capabilities:
                diagnostics.append(
                    _diag(
                        code="E-PSAF-BIND-IR-CAPABILITY-ID",
                        family="E-PSAF-BIND",
                        severity="error",
                        surface="binding",
                        path="bindings.ir_v2_binding.capability.capability_id",
                        message="IR capability binding must resolve from capability set or declared IR capability surfaces",
                        metadata={"capability_id": bound_capability_id},
                    )
                )

        provider_candidates = cap_binding.get("provider_candidates")
        if scena_invocations and (not isinstance(provider_candidates, list) or not provider_candidates):
            diagnostics.append(
                _diag(
                    code="E-PSAF-BIND-IR-PROVIDERS",
                    family="E-PSAF-BIND",
                    severity="error",
                    surface="binding",
                    path="bindings.ir_v2_binding.capability.provider_candidates",
                    message="IR capability binding requires provider_candidates for invocation-bearing graphs",
                    metadata={},
                )
            )

        if isinstance(provider_candidates, list) and provider_candidates != sorted(set(str(item) for item in provider_candidates)):
            diagnostics.append(
                _diag(
                    code="E-PSAF-DET-IR-PROVIDER-ORDER",
                    family="E-PSAF-DET",
                    severity="error",
                    surface="determinism",
                    path="bindings.ir_v2_binding.capability.provider_candidates",
                    message="IR provider candidates must be canonical-sorted and unique",
                    metadata={"provider_candidates": provider_candidates},
                )
            )

    for persona_id, capability_id in forbidden_persona_capabilities:
        if resolution.resolved_persona_id == persona_id and capability_id in set(resolved_ids):
            diagnostics.append(
                _diag(
                    code="E-PSAF-COMPAT-FORBIDDEN-COMBINATION",
                    family="E-PSAF-COMPAT",
                    severity="error",
                    surface="compatibility",
                    path="resolution.ordered_capabilities",
                    message="forbidden persona/capability combination detected",
                    metadata={"persona_id": persona_id, "capability_id": capability_id},
                )
            )

    return diagnostics


def _collect_metadata_diagnostics(
    *,
    graph: PersonaRoutingGraph,
    resolution: CapabilityResolution | None,
    bindings: CapabilityBindings | None,
) -> list[PersonaSemanticDiagnostic]:
    diagnostics: list[PersonaSemanticDiagnostic] = []

    for index, node in enumerate(graph.nodes):
        if not isinstance(node.metadata, Mapping):
            diagnostics.append(
                _diag(
                    code="E-PSAF-METADATA-NODE-SHAPE",
                    family="E-PSAF-METADATA",
                    severity="error",
                    surface="metadata",
                    path=f"graph.nodes[{index}].metadata",
                    message="persona node metadata must be a map",
                    metadata={"persona_id": node.persona_id},
                )
            )
            continue
        if "persona" not in node.metadata:
            diagnostics.append(
                _diag(
                    code="E-PSAF-COMPAT-PERSONA-METADATA",
                    family="E-PSAF-COMPAT",
                    severity="error",
                    surface="compatibility",
                    path=f"graph.nodes[{index}].metadata",
                    message="capability-bearing persona nodes must include persona metadata domain",
                    metadata={"persona_id": node.persona_id},
                )
            )

    for index, edge in enumerate(graph.edges):
        if isinstance(edge.metadata_delta, Mapping) and not _keys_sorted(edge.metadata_delta):
            diagnostics.append(
                _diag(
                    code="E-PSAF-DET-METADATA-ORDER",
                    family="E-PSAF-DET",
                    severity="error",
                    surface="determinism",
                    path=f"graph.edges[{index}].metadata_delta",
                    message="routing edge metadata_delta keys must be canonical-sorted",
                    metadata={"edge_id": edge.edge_id},
                )
            )

    if resolution is not None:
        for path, mapping in _iter_nested_maps("resolution.metadata", resolution.metadata):
            if not _keys_sorted(mapping):
                diagnostics.append(
                    _diag(
                        code="E-PSAF-DET-METADATA-ORDER",
                        family="E-PSAF-DET",
                        severity="error",
                        surface="determinism",
                        path=path,
                        message="resolution metadata map keys must be canonical-sorted",
                        metadata={},
                    )
                )

    if bindings is not None:
        for section_name, section in (
            ("bindings.persona_binding", bindings.persona_binding),
            ("bindings.scena_binding", bindings.scena_binding),
            ("bindings.ir_v2_binding", bindings.ir_v2_binding),
        ):
            for path, mapping in _iter_nested_maps(section_name, section):
                if not _keys_sorted(mapping):
                    diagnostics.append(
                        _diag(
                            code="E-PSAF-DET-METADATA-ORDER",
                            family="E-PSAF-DET",
                            severity="error",
                            surface="determinism",
                            path=path,
                            message="binding metadata maps must be canonical-sorted",
                            metadata={},
                        )
                    )

    return diagnostics


def _collect_distributed_diagnostics(
    *,
    resolution: CapabilityResolution | None,
    bindings: CapabilityBindings | None,
    distributed_metadata: Mapping[str, Any] | None,
    ir_v2: ScenaIRv2 | None,
    effective_ir_v2: EffectiveScenaIRv2 | None,
) -> list[PersonaSemanticDiagnostic]:
    diagnostics: list[PersonaSemanticDiagnostic] = []

    distributed_source = _as_mapping(distributed_metadata)
    if not distributed_source and ir_v2 is not None:
        distributed_source = {
            "partition_key": ir_v2.distributed.partition_key,
            "lease_key": ir_v2.distributed.lease_key,
            "commit_key": ir_v2.distributed.commit_key,
            "reconcile_key": ir_v2.distributed.reconcile_key,
            "replay_collector": ir_v2.distributed.replay_collector,
        }
    if not distributed_source and effective_ir_v2 is not None:
        distributed_source = {
            "partition_key": effective_ir_v2.distributed.partition_key,
            "lease_key": effective_ir_v2.distributed.lease_key,
            "commit_key": effective_ir_v2.distributed.commit_key,
            "reconcile_key": effective_ir_v2.distributed.reconcile_key,
            "replay_collector": effective_ir_v2.distributed.replay_collector,
        }

    for key in _REQUIRED_DISTRIBUTED_KEYS:
        value = str(distributed_source.get(key) or "").strip()
        if not value:
            diagnostics.append(
                _diag(
                    code="E-PSAF-DIST-MISSING-KEY",
                    family="E-PSAF-DIST",
                    severity="error",
                    surface="distributed",
                    path=f"distributed_metadata.{key}",
                    message="distributed persona safety key is required",
                    metadata={"key": key},
                )
            )

    if ir_v2 is not None and effective_ir_v2 is not None:
        for key in _REQUIRED_DISTRIBUTED_KEYS:
            ir_value = str(getattr(ir_v2.distributed, key)).strip()
            effective_value = str(getattr(effective_ir_v2.distributed, key)).strip()
            if ir_value != effective_value:
                diagnostics.append(
                    _diag(
                        code="E-PSAF-DIST-CROSS-NODE-MISMATCH",
                        family="E-PSAF-DIST",
                        severity="error",
                        surface="distributed",
                        path=f"distributed.{key}",
                        message="IR v2 and EffectiveIR v2 distributed keys must match",
                        metadata={"ir_v2": ir_value, "effective_ir_v2": effective_value},
                    )
                )

    if resolution is not None and bindings is not None:
        lineage_extra = _as_mapping(_as_mapping(bindings.ir_v2_binding).get("extra"))
        binding_lineage = _as_mapping(lineage_extra.get("lineage"))
        if binding_lineage.get("lineage_digest") != resolution.lineage.lineage_digest:
            diagnostics.append(
                _diag(
                    code="E-PSAF-DIST-LINEAGE-MISMATCH",
                    family="E-PSAF-DIST",
                    severity="error",
                    surface="distributed",
                    path="bindings.ir_v2_binding.extra.lineage.lineage_digest",
                    message="binding lineage digest must match resolution lineage digest",
                    metadata={},
                )
            )

    return diagnostics


def enforce_persona_semantic_safety(
    *,
    graph: PersonaRoutingGraph,
    source_persona_id: str,
    inferred: tuple[CapabilityInference, ...] | None = None,
    resolution: CapabilityResolution | None = None,
    bindings: CapabilityBindings | None = None,
    scena_invocations: tuple[Mapping[str, Any], ...] | None = None,
    ir_v2: ScenaIRv2 | None = None,
    effective_ir_v2: EffectiveScenaIRv2 | None = None,
    distributed_metadata: Mapping[str, Any] | None = None,
    forbidden_persona_capabilities: tuple[tuple[str, str], ...] = (),
) -> PersonaSemanticEnforcementReport:
    diagnostics: list[PersonaSemanticDiagnostic] = []

    diagnostics.extend(
        _collect_routing_diagnostics(
            graph=graph,
            source_persona_id=source_persona_id,
            resolution=resolution,
        )
    )
    diagnostics.extend(
        _collect_capability_diagnostics(
            inferred=inferred,
            resolution=resolution,
            bindings=bindings,
            scena_invocations=scena_invocations,
            ir_v2=ir_v2,
            effective_ir_v2=effective_ir_v2,
            forbidden_persona_capabilities=forbidden_persona_capabilities,
        )
    )
    diagnostics.extend(
        _collect_metadata_diagnostics(
            graph=graph,
            resolution=resolution,
            bindings=bindings,
        )
    )
    diagnostics.extend(
        _collect_distributed_diagnostics(
            resolution=resolution,
            bindings=bindings,
            distributed_metadata=distributed_metadata,
            ir_v2=ir_v2,
            effective_ir_v2=effective_ir_v2,
        )
    )

    ordered = tuple(
        sorted(
            diagnostics,
            key=lambda item: (item.severity, item.family, item.code, item.surface, item.path, item.message),
        )
    )

    grouped: dict[str, tuple[dict[str, object], ...]] = {}
    grouped_build: defaultdict[str, list[dict[str, object]]] = defaultdict(list)
    for diagnostic in ordered:
        grouped_build[diagnostic.family].append(asdict(diagnostic))

    for family in sorted(grouped_build):
        grouped[family] = tuple(grouped_build[family])

    summary_payload = {
        "diagnostics": [asdict(item) for item in ordered],
        "families": sorted(grouped.keys()),
    }
    summary = {
        "total": len(ordered),
        "error_count": sum(1 for item in ordered if item.severity == "error"),
        "warning_count": sum(1 for item in ordered if item.severity == "warning"),
        "info_count": sum(1 for item in ordered if item.severity == "info"),
        "digest": _digest(summary_payload),
    }

    return PersonaSemanticEnforcementReport(
        diagnostics=ordered,
        grouped=grouped,
        summary=summary,
    )


__all__ = [
    "PersonaSemanticDiagnostic",
    "PersonaSemanticEnforcementReport",
    "enforce_persona_semantic_safety",
]
