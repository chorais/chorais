from __future__ import annotations

from dataclasses import dataclass, field
import hashlib
import json
from typing import Any, Mapping

from chord.pipeline_v2.types import EffectiveScenaIRv2, ScenaIRv2


def _canonical_json(payload: Mapping[str, Any]) -> str:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _digest(payload: Mapping[str, Any]) -> str:
    return hashlib.sha256(_canonical_json(payload).encode("utf-8")).hexdigest()


def _as_mapping(value: object) -> Mapping[str, Any]:
    return value if isinstance(value, Mapping) else {}


def _as_string(value: object) -> str:
    return str(value).strip() if value is not None else ""


def _as_string_tuple(value: object) -> tuple[str, ...]:
    if isinstance(value, str):
        normalized = value.strip()
        return (normalized,) if normalized else ()
    if isinstance(value, (list, tuple, set)):
        collected = sorted({_as_string(item) for item in value if _as_string(item)})
        return tuple(collected)
    return ()


def _canonicalize_map(value: object) -> object:
    if isinstance(value, Mapping):
        return {key: _canonicalize_map(value[key]) for key in sorted(value)}
    if isinstance(value, list):
        return [_canonicalize_map(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_canonicalize_map(item) for item in value)
    return value


def _merge_maps(*maps: Mapping[str, Any]) -> dict[str, Any]:
    merged: dict[str, Any] = {}
    for mapping in maps:
        for key in sorted(mapping):
            current = mapping[key]
            previous = merged.get(key)
            if isinstance(previous, dict) and isinstance(current, Mapping):
                merged[key] = _merge_maps(previous, dict(current))
            elif isinstance(current, Mapping):
                merged[key] = _merge_maps(dict(current))
            else:
                merged[key] = _canonicalize_map(current)
    return dict(sorted(merged.items()))


@dataclass(frozen=True, slots=True)
class CapabilityIdentity:
    capability_id: str
    capability_version: str = "1.0"
    family_id: str = "capability.default"
    namespace: str = "runtime"
    source: str = "unknown"


@dataclass(frozen=True, slots=True)
class CapabilityLineage:
    root_persona_id: str
    resolved_persona_id: str
    persona_path: tuple[str, ...] = ()
    edge_path: tuple[str, ...] = ()
    capability_path: tuple[str, ...] = ()
    lineage_digest: str = ""

    def __post_init__(self) -> None:
        digest = self.lineage_digest
        if not digest:
            digest = _digest(
                {
                    "root_persona_id": self.root_persona_id,
                    "resolved_persona_id": self.resolved_persona_id,
                    "persona_path": list(self.persona_path),
                    "edge_path": list(self.edge_path),
                    "capability_path": list(self.capability_path),
                }
            )
            object.__setattr__(self, "lineage_digest", digest)


@dataclass(frozen=True, slots=True)
class CapabilityRecord:
    identity: CapabilityIdentity
    metadata: Mapping[str, Any] = field(default_factory=dict)
    lineage: CapabilityLineage | None = None
    inherited: bool = False
    precedence: int = 0


@dataclass(frozen=True, slots=True)
class PersonaRouteNode:
    persona_id: str
    capabilities: tuple[str, ...] = ()
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class PersonaRouteEdge:
    edge_id: str
    from_persona_id: str
    to_persona_id: str
    precedence: int = 100
    match_all: Mapping[str, Any] = field(default_factory=dict)
    capability_add: tuple[str, ...] = ()
    capability_remove: tuple[str, ...] = ()
    metadata_delta: Mapping[str, Any] = field(default_factory=dict)
    active: bool = True


@dataclass(frozen=True, slots=True)
class PersonaRoutingGraph:
    nodes: tuple[PersonaRouteNode, ...]
    edges: tuple[PersonaRouteEdge, ...]


@dataclass(frozen=True, slots=True)
class CapabilityInference:
    capability_id: str
    source: str
    evidence: str
    metadata: Mapping[str, Any] = field(default_factory=dict)


@dataclass(frozen=True, slots=True)
class CapabilityResolution:
    root_persona_id: str
    resolved_persona_id: str
    ordered_capabilities: tuple[CapabilityRecord, ...]
    lineage: CapabilityLineage
    metadata: Mapping[str, Any]


@dataclass(frozen=True, slots=True)
class CapabilityBindings:
    persona_binding: Mapping[str, Any]
    scena_binding: Mapping[str, Any]
    ir_v2_binding: Mapping[str, Any]


class PersonaCapabilityResolutionEngine:
    """Deterministic capability inference and resolution for persona/scena/IR surfaces."""

    def infer_capabilities(
        self,
        *,
        persona_metadata: Mapping[str, Any] | None,
        scena_invocations: tuple[Mapping[str, Any], ...] | None,
        ir_v2: ScenaIRv2 | None,
        effective_ir_v2: EffectiveScenaIRv2 | None,
        distributed_metadata: Mapping[str, Any] | None,
    ) -> tuple[CapabilityInference, ...]:
        inferred: list[CapabilityInference] = []

        persona_meta = _as_mapping(persona_metadata)
        persona_capability = _as_mapping(persona_meta.get("capability"))
        capability_ids = _as_string_tuple(persona_capability.get("capability_id"))
        if not capability_ids:
            capability_ids = _as_string_tuple(persona_capability.get("capabilities"))
        for capability_id in capability_ids:
            inferred.append(
                CapabilityInference(
                    capability_id=capability_id,
                    source="persona.metadata",
                    evidence="persona.capability",
                    metadata={"persona_scope": _as_string(_as_mapping(persona_meta.get("persona")).get("scope"))},
                )
            )

        for invocation in sorted(scena_invocations or (), key=lambda item: _as_string(item.get("id") or item.get("target"))):
            capability_id = _as_string(invocation.get("capability_id"))
            if not capability_id:
                kind = _as_string(invocation.get("kind")) or "tool"
                target = _as_string(invocation.get("target"))
                capability_id = f"{kind}.{target}" if target else ""
            if capability_id:
                inferred.append(
                    CapabilityInference(
                        capability_id=capability_id,
                        source="scena.invocation",
                        evidence=_as_string(invocation.get("id") or invocation.get("target") or "invocation"),
                        metadata={"invocation_kind": _as_string(invocation.get("kind") or "tool")},
                    )
                )

        if ir_v2 is not None:
            if _as_string(ir_v2.capability.capability_id):
                inferred.append(
                    CapabilityInference(
                        capability_id=ir_v2.capability.capability_id.strip(),
                        source="ir_v2.capability",
                        evidence="ir_v2.capability.capability_id",
                        metadata={"provider_candidates": list(ir_v2.capability.provider_candidates)},
                    )
                )
            for stage in sorted(ir_v2.stages, key=lambda item: (item.source_order, item.id, item.name)):
                for invocation in sorted(stage.invocations, key=lambda item: (item.source_order, item.kind, item.target)):
                    inferred.append(
                        CapabilityInference(
                            capability_id=f"{invocation.kind}.{invocation.target}",
                            source="ir_v2.invocation",
                            evidence=f"{stage.id}:{invocation.target}",
                            metadata={"stage_id": stage.id},
                        )
                    )

        if effective_ir_v2 is not None:
            if _as_string(effective_ir_v2.capability.capability_id):
                inferred.append(
                    CapabilityInference(
                        capability_id=effective_ir_v2.capability.capability_id.strip(),
                        source="effective_ir_v2.capability",
                        evidence="effective_ir_v2.capability.capability_id",
                        metadata={"provider_candidates": list(effective_ir_v2.capability.provider_candidates)},
                    )
                )
            dist = effective_ir_v2.metadata.extra.get("distributed") if isinstance(effective_ir_v2.metadata.extra, dict) else None
            distributed_hint = _as_mapping(dist).get("capability_hints")
            for hint in _as_string_tuple(distributed_hint):
                inferred.append(
                    CapabilityInference(
                        capability_id=hint,
                        source="effective_ir_v2.metadata",
                        evidence="effective_ir_v2.metadata.extra.distributed.capability_hints",
                        metadata={},
                    )
                )

        distributed_meta = _as_mapping(distributed_metadata)
        for key in (
            "capability_hints",
            "required_capabilities",
            "lineage_capabilities",
        ):
            for capability_id in _as_string_tuple(distributed_meta.get(key)):
                inferred.append(
                    CapabilityInference(
                        capability_id=capability_id,
                        source="distributed.metadata",
                        evidence=key,
                        metadata={},
                    )
                )

        dedup: dict[tuple[str, str, str], CapabilityInference] = {}
        for item in inferred:
            if not item.capability_id:
                continue
            key = (item.capability_id, item.source, item.evidence)
            dedup[key] = item

        ordered = sorted(dedup.values(), key=lambda item: (item.capability_id, item.source, item.evidence))
        return tuple(ordered)

    def resolve_capabilities(
        self,
        *,
        graph: PersonaRoutingGraph,
        source_persona_id: str,
        context_metadata: Mapping[str, Any] | None,
        inferred: tuple[CapabilityInference, ...],
    ) -> CapabilityResolution:
        nodes = {node.persona_id: node for node in graph.nodes}
        edges = tuple(
            sorted(
                (edge for edge in graph.edges if edge.active),
                key=lambda item: (item.precedence, item.to_persona_id, item.edge_id),
            )
        )
        if source_persona_id not in nodes:
            raise ValueError("source_persona_id is not present in the routing graph")

        persona_path = [source_persona_id]
        edge_path: list[str] = []
        aggregated_capabilities = set(nodes[source_persona_id].capabilities)
        aggregated_metadata = dict(nodes[source_persona_id].metadata)
        current = source_persona_id
        visited = {source_persona_id}
        context = _as_mapping(context_metadata)

        while True:
            candidates = [edge for edge in edges if edge.from_persona_id == current]
            selected: PersonaRouteEdge | None = None
            for edge in candidates:
                if self._edge_matches(edge=edge, context=context):
                    selected = edge
                    break
            if selected is None:
                break
            if selected.to_persona_id in visited:
                raise ValueError("routing graph cycle detected without explicit cycle policy")

            current = selected.to_persona_id
            visited.add(current)
            persona_path.append(current)
            edge_path.append(selected.edge_id)
            aggregated_capabilities.update(selected.capability_add)
            for capability_id in selected.capability_remove:
                aggregated_capabilities.discard(capability_id)
            aggregated_metadata = _merge_maps(aggregated_metadata, selected.metadata_delta)
            target_node = nodes.get(current)
            if target_node is None:
                raise ValueError("edge points to unknown persona node")
            aggregated_capabilities.update(target_node.capabilities)
            aggregated_metadata = _merge_maps(aggregated_metadata, target_node.metadata)

        for item in inferred:
            aggregated_capabilities.add(item.capability_id)

        ordered_ids = tuple(sorted(cap for cap in aggregated_capabilities if cap))
        lineage = CapabilityLineage(
            root_persona_id=source_persona_id,
            resolved_persona_id=current,
            persona_path=tuple(persona_path),
            edge_path=tuple(edge_path),
            capability_path=ordered_ids,
        )

        records = tuple(
            CapabilityRecord(
                identity=CapabilityIdentity(
                    capability_id=capability_id,
                    source="inferred" if any(item.capability_id == capability_id for item in inferred) else "lineage",
                ),
                metadata={
                    "resolution_order": index,
                    "lineage_digest": lineage.lineage_digest,
                },
                lineage=lineage,
                inherited=capability_id not in {item.capability_id for item in inferred},
                precedence=index,
            )
            for index, capability_id in enumerate(ordered_ids)
        )

        metadata = _merge_maps(
            aggregated_metadata,
            {
                "capability": {
                    "resolved_count": len(records),
                    "resolved_ids": list(ordered_ids),
                },
                "lineage": {
                    "root_persona_id": lineage.root_persona_id,
                    "resolved_persona_id": lineage.resolved_persona_id,
                    "persona_path": list(lineage.persona_path),
                    "edge_path": list(lineage.edge_path),
                    "lineage_digest": lineage.lineage_digest,
                },
            },
        )

        return CapabilityResolution(
            root_persona_id=source_persona_id,
            resolved_persona_id=current,
            ordered_capabilities=records,
            lineage=lineage,
            metadata=metadata,
        )

    def build_bindings(
        self,
        *,
        resolution: CapabilityResolution,
        scena_invocations: tuple[Mapping[str, Any], ...] | None,
        ir_v2: ScenaIRv2 | None,
        effective_ir_v2: EffectiveScenaIRv2 | None,
    ) -> CapabilityBindings:
        resolved_ids = tuple(item.identity.capability_id for item in resolution.ordered_capabilities)

        persona_binding = _canonicalize_map(
            {
            "persona_id": resolution.resolved_persona_id,
            "lineage_digest": resolution.lineage.lineage_digest,
            "capability_ids": list(resolved_ids),
            "metadata": dict(sorted(resolution.metadata.items())),
            }
        )

        scena_bindings: list[dict[str, Any]] = []
        for invocation in sorted(scena_invocations or (), key=lambda item: (_as_string(item.get("id")), _as_string(item.get("target")))):
            invocation_id = _as_string(invocation.get("id") or invocation.get("target") or "invocation")
            explicit = _as_string(invocation.get("capability_id"))
            if explicit:
                selected = explicit
            else:
                kind = _as_string(invocation.get("kind") or "tool")
                target = _as_string(invocation.get("target"))
                preferred = f"{kind}.{target}" if target else ""
                selected = preferred if preferred in resolved_ids else (resolved_ids[0] if resolved_ids else "")
            scena_bindings.append(
                {
                    "invocation_id": invocation_id,
                    "capability_id": selected,
                    "lineage_digest": resolution.lineage.lineage_digest,
                }
            )

        scena_binding = _canonicalize_map(
            {
            "invocation_bindings": scena_bindings,
            "metadata": {
                "capability_ids": list(resolved_ids),
                "resolved_persona_id": resolution.resolved_persona_id,
                "lineage_digest": resolution.lineage.lineage_digest,
            },
            }
        )

        provider_candidates: tuple[str, ...] = ()
        capability_id = resolved_ids[0] if resolved_ids else ""
        if ir_v2 is not None:
            if ir_v2.capability.provider_candidates:
                provider_candidates = tuple(sorted(set(ir_v2.capability.provider_candidates)))
            if _as_string(ir_v2.capability.capability_id):
                capability_id = ir_v2.capability.capability_id.strip()
        if effective_ir_v2 is not None:
            if effective_ir_v2.capability.provider_candidates:
                provider_candidates = tuple(sorted(set(effective_ir_v2.capability.provider_candidates)))
            if _as_string(effective_ir_v2.capability.capability_id):
                capability_id = effective_ir_v2.capability.capability_id.strip()

        ir_v2_binding = _canonicalize_map(
            {
            "capability": {
                "capability_id": capability_id,
                "provider_candidates": list(provider_candidates),
            },
            "extra": {
                "lineage": {
                    "root_persona_id": resolution.lineage.root_persona_id,
                    "resolved_persona_id": resolution.lineage.resolved_persona_id,
                    "persona_path": list(resolution.lineage.persona_path),
                    "edge_path": list(resolution.lineage.edge_path),
                    "lineage_digest": resolution.lineage.lineage_digest,
                },
                "capability_resolution": {
                    "ordered_capability_ids": list(resolved_ids),
                    "selection_profile": "deterministic.lexical",
                },
            },
            }
        )

        return CapabilityBindings(
            persona_binding=persona_binding,
            scena_binding=scena_binding,
            ir_v2_binding=ir_v2_binding,
        )

    def resolve(
        self,
        *,
        graph: PersonaRoutingGraph,
        source_persona_id: str,
        context_metadata: Mapping[str, Any] | None,
        persona_metadata: Mapping[str, Any] | None,
        scena_invocations: tuple[Mapping[str, Any], ...] | None,
        ir_v2: ScenaIRv2 | None,
        effective_ir_v2: EffectiveScenaIRv2 | None,
        distributed_metadata: Mapping[str, Any] | None,
    ) -> tuple[CapabilityResolution, CapabilityBindings]:
        inferred = self.infer_capabilities(
            persona_metadata=persona_metadata,
            scena_invocations=scena_invocations,
            ir_v2=ir_v2,
            effective_ir_v2=effective_ir_v2,
            distributed_metadata=distributed_metadata,
        )
        resolution = self.resolve_capabilities(
            graph=graph,
            source_persona_id=source_persona_id,
            context_metadata=context_metadata,
            inferred=inferred,
        )
        bindings = self.build_bindings(
            resolution=resolution,
            scena_invocations=scena_invocations,
            ir_v2=ir_v2,
            effective_ir_v2=effective_ir_v2,
        )
        return resolution, bindings

    @staticmethod
    def _edge_matches(*, edge: PersonaRouteEdge, context: Mapping[str, Any]) -> bool:
        if not edge.match_all:
            return True
        for key in sorted(edge.match_all):
            if context.get(key) != edge.match_all[key]:
                return False
        return True


__all__ = [
    "CapabilityBindings",
    "CapabilityIdentity",
    "CapabilityInference",
    "CapabilityLineage",
    "CapabilityRecord",
    "CapabilityResolution",
    "PersonaCapabilityResolutionEngine",
    "PersonaRouteEdge",
    "PersonaRouteNode",
    "PersonaRoutingGraph",
]
