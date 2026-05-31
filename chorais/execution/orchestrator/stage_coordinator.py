"""Deterministic orchestrator graph construction and validation (X.4.8.2)."""

from __future__ import annotations

from collections import deque
from typing import Any, Mapping

from chorais.orchestrator.models import (
    ExecutionGraph,
    ExecutionGraphCursor,
    OrchestratorGraphError,
    OrchestratorStage,
    OrchestratorTransitionError,
)


_STAGE_RANK: dict[str, int] = {
    "ingress": 0,
    "safety": 1,
    "governor": 2,
    "provider": 3,
    "memory": 4,
    "persona": 5,
    "cluster": 6,
    "finalize": 7,
}
_DEFAULT_CUSTOM_STAGE_RANK = 6
_SINGLETON_STAGE_TYPES: frozenset[str] = frozenset({"ingress", "safety", "governor", "finalize"})


class OrchestratorStageCoordinator:
    """Single source of truth for scena execution graph construction."""

    __slots__ = ()

    def build_graph(self, scena_config: Any) -> ExecutionGraph:
        """Build deterministic execution graph from scena config."""
        scena_name = self._resolve_scena_name(scena_config)
        stage_specs = self._normalize_stage_specs(scena_config)
        if not stage_specs:
            stage_specs = self._default_stage_specs()

        ordered_specs = sorted(
            stage_specs,
            key=lambda spec: (
                spec["rank"],
                spec["explicit_order"] if spec["explicit_order"] is not None else 10_000_000,
                spec["declaration_index"],
                spec["name"],
            ),
        )

        stages: list[OrchestratorStage] = []
        for idx, spec in enumerate(ordered_specs):
            stages.append(
                OrchestratorStage(
                    name=spec["name"],
                    stage_type=spec["stage_type"],
                    metadata=spec["metadata"],
                    order=idx,
                )
            )

        transitions = self._build_transitions(scena_config, ordered_specs)
        entrypoint = self._resolve_entrypoint(scena_config, ordered_specs)

        graph_metadata = self._graph_metadata(scena_config, scena_name)
        graph = ExecutionGraph(
            stages=tuple(stages),
            transitions=transitions,
            entrypoint=entrypoint,
            metadata=graph_metadata,
        )
        self.validate_graph(graph)
        self._attach_optional_context_graph(scena_config, graph)
        return graph

    def validate_graph(self, graph: ExecutionGraph) -> None:
        """Validate graph invariants required by orchestrator runtime."""
        if not isinstance(graph, ExecutionGraph):
            raise OrchestratorGraphError(
                "validate_graph requires ExecutionGraph",
                context_metadata={"graph_type": type(graph).__name__},
            )

        stage_by_name = {stage.name: stage for stage in graph.stages}
        if graph.entrypoint not in stage_by_name:
            raise OrchestratorGraphError(
                "Graph entrypoint does not resolve to a stage",
                scena_name=self._metadata_value(graph.metadata, "scena_name"),
                stage_name=graph.entrypoint,
            )

        for source, targets in graph.transitions.items():
            if source not in stage_by_name:
                raise OrchestratorTransitionError(
                    "Transition source stage not found in stage list",
                    scena_name=self._metadata_value(graph.metadata, "scena_name"),
                    stage_name=source,
                )
            for target in targets:
                if target not in stage_by_name:
                    raise OrchestratorTransitionError(
                        "Transition target stage not found in stage list",
                        scena_name=self._metadata_value(graph.metadata, "scena_name"),
                        stage_name=source,
                        context_metadata={"target": target},
                    )

        allow_unreachable = bool(graph.metadata.get("allow_unreachable_stages", False))
        reachable = self._reachable(graph)
        unreachable = [name for name in stage_by_name.keys() if name not in reachable]
        if unreachable and not allow_unreachable:
            raise OrchestratorGraphError(
                "ExecutionGraph contains unreachable stages",
                scena_name=self._metadata_value(graph.metadata, "scena_name"),
                context_metadata={"unreachable": unreachable},
            )

        self._validate_stage_count_constraints(graph)
        self._validate_persona_cluster_positions(graph)

    def build_cursor(self, graph: ExecutionGraph) -> ExecutionGraphCursor:
        """Build deterministic initial execution cursor for one graph run."""
        self.validate_graph(graph)
        stage_by_name = {stage.name: stage for stage in graph.stages}
        entry_stage = stage_by_name.get(graph.entrypoint)
        if entry_stage is None:
            raise OrchestratorGraphError(
                "Cannot build cursor: entrypoint stage missing",
                scena_name=self._metadata_value(graph.metadata, "scena_name"),
                stage_name=graph.entrypoint,
            )

        return ExecutionGraphCursor(
            current_stage=entry_stage,
            visited=(),
            metadata={
                "entrypoint": graph.entrypoint,
                "scena_name": self._metadata_value(graph.metadata, "scena_name"),
            },
        )

    def _normalize_stage_specs(self, scena_config: Any) -> list[dict[str, Any]]:
        raw_stages = self._config_value(scena_config, "stages")
        if raw_stages is None:
            return []
        if not isinstance(raw_stages, (list, tuple)):
            raise OrchestratorGraphError("scena_config.stages must be a list/tuple")

        specs: list[dict[str, Any]] = []
        used_names: set[str] = set()
        type_counts: dict[str, int] = {}
        custom_rank_map = self._custom_stage_ranks(scena_config)

        for index, raw in enumerate(raw_stages):
            if isinstance(raw, str):
                stage_type = raw
                if not isinstance(stage_type, str) or not stage_type:
                    raise OrchestratorGraphError(
                        "Each stage must declare valid stage_type",
                        context_metadata={"stage_type": stage_type},
                    )
                count = type_counts.get(stage_type, 0) + 1
                type_counts[stage_type] = count
                name = stage_type if count == 1 else f"{stage_type}_{count}"
                explicit_order = None
                rank = self._resolve_stage_rank(stage_type, None, custom_rank_map, stage_name=name)
                metadata = {}
                transitions = None
                is_entrypoint = False
            else:
                stage_type = self._config_value(raw, "stage_type")
                if not isinstance(stage_type, str) or not stage_type:
                    raise OrchestratorGraphError(
                        "Each stage must declare valid stage_type",
                        context_metadata={"stage_type": stage_type},
                    )
                count = type_counts.get(stage_type, 0) + 1
                type_counts[stage_type] = count
                default_name = stage_type if count == 1 else f"{stage_type}_{count}"
                name = self._config_value(raw, "name") or default_name
                if not isinstance(name, str) or not name:
                    raise OrchestratorGraphError(
                        "Stage name must be non-empty string",
                        context_metadata={"stage_type": stage_type},
                    )
                explicit_order = self._config_value(raw, "order")
                if explicit_order is not None and not isinstance(explicit_order, int):
                    raise OrchestratorGraphError(
                        "Stage order must be integer when provided",
                        stage_name=name,
                    )
                raw_rank = self._config_value(raw, "rank")
                rank = self._resolve_stage_rank(stage_type, raw_rank, custom_rank_map, stage_name=name)
                metadata = self._config_value(raw, "metadata")
                if metadata is None:
                    metadata = {}
                if not isinstance(metadata, Mapping):
                    raise OrchestratorGraphError(
                        "Stage metadata must be mapping",
                        stage_name=name,
                    )
                metadata = dict(metadata)
                transitions = self._config_value(raw, "transitions")
                if transitions is None:
                    transitions = self._config_value(raw, "next")
                is_entrypoint = bool(self._config_value(raw, "entrypoint") is True)

            if name in used_names:
                raise OrchestratorGraphError(
                    "Stage names must be unique in scena config",
                    stage_name=name,
                )
            used_names.add(name)
            specs.append(
                {
                    "name": name,
                    "stage_type": stage_type,
                    "rank": rank,
                    "explicit_order": explicit_order,
                    "declaration_index": index,
                    "metadata": metadata,
                    "declared_transitions": transitions,
                    "is_entrypoint": is_entrypoint,
                }
            )

        return specs

    def _default_stage_specs(self) -> list[dict[str, Any]]:
        ordered_types = [
            "ingress",
            "safety",
            "governor",
            "provider",
            "memory",
            "persona",
            "cluster",
            "finalize",
        ]
        return [
            {
                "name": stage_type,
                "stage_type": stage_type,
                "rank": _STAGE_RANK[stage_type],
                "explicit_order": None,
                "declaration_index": idx,
                "metadata": {},
                "declared_transitions": None,
                "is_entrypoint": idx == 0,
            }
            for idx, stage_type in enumerate(ordered_types)
        ]

    def _build_transitions(
        self,
        scena_config: Any,
        ordered_specs: list[dict[str, Any]],
    ) -> dict[str, tuple[str, ...]]:
        names = [spec["name"] for spec in ordered_specs]
        top_level = self._config_value(scena_config, "transitions")
        transitions: dict[str, tuple[str, ...]] = {name: () for name in names}

        if top_level is not None:
            if not isinstance(top_level, Mapping):
                raise OrchestratorTransitionError(
                    "scena_config.transitions must be a mapping"
                )
            for source, targets in top_level.items():
                if not isinstance(source, str) or not source:
                    raise OrchestratorTransitionError(
                        "Transition source keys must be non-empty strings"
                    )
                transitions[source] = self._normalize_targets(targets, source)
            return transitions

        for idx, spec in enumerate(ordered_specs):
            source = spec["name"]
            declared_targets = spec.get("declared_transitions")
            if declared_targets is not None:
                transitions[source] = self._normalize_targets(declared_targets, source)
                continue
            if idx + 1 < len(ordered_specs):
                transitions[source] = (ordered_specs[idx + 1]["name"],)
            else:
                transitions[source] = ()

        return transitions

    def _resolve_entrypoint(
        self,
        scena_config: Any,
        ordered_specs: list[dict[str, Any]],
    ) -> str:
        entrypoint = self._config_value(scena_config, "entrypoint")
        if isinstance(entrypoint, str) and entrypoint:
            return entrypoint

        explicit = [spec["name"] for spec in ordered_specs if spec.get("is_entrypoint")]
        if len(explicit) > 1:
            raise OrchestratorGraphError(
                "Multiple stages marked as entrypoint",
                context_metadata={"entrypoints": explicit},
            )
        if explicit:
            return explicit[0]

        if not ordered_specs:
            raise OrchestratorGraphError("Cannot resolve entrypoint: no stages configured")
        return ordered_specs[0]["name"]

    def _normalize_targets(self, targets: Any, source: str) -> tuple[str, ...]:
        if targets is None:
            return ()
        if isinstance(targets, str):
            return (targets,)
        if not isinstance(targets, (list, tuple)):
            raise OrchestratorTransitionError(
                "Transition targets must be string/list/tuple",
                stage_name=source,
            )
        normalized: list[str] = []
        for item in targets:
            if not isinstance(item, str) or not item:
                raise OrchestratorTransitionError(
                    "Transition target names must be non-empty strings",
                    stage_name=source,
                )
            normalized.append(item)
        return tuple(normalized)

    def _graph_metadata(self, scena_config: Any, scena_name: str | None) -> dict[str, Any]:
        metadata = self._config_value(scena_config, "metadata")
        out: dict[str, Any] = dict(metadata) if isinstance(metadata, Mapping) else {}
        out.setdefault("scena_name", scena_name)
        out.setdefault("builder", "OrchestratorStageCoordinator")

        if "allow_unreachable_stages" not in out:
            allow_unreachable = self._config_value(scena_config, "allow_unreachable_stages")
            out["allow_unreachable_stages"] = bool(allow_unreachable)

        if "allow_multiple_stage_types" not in out:
            allow_multi = self._config_value(scena_config, "allow_multiple_stage_types")
            if isinstance(allow_multi, (list, tuple)):
                out["allow_multiple_stage_types"] = [
                    item for item in allow_multi if isinstance(item, str)
                ]
            else:
                out["allow_multiple_stage_types"] = []

        return out

    def _custom_stage_ranks(self, scena_config: Any) -> dict[str, int]:
        raw = self._config_value(scena_config, "custom_stage_ranks")
        if raw is None:
            return {}
        if not isinstance(raw, Mapping):
            raise OrchestratorGraphError("custom_stage_ranks must be a mapping")
        out: dict[str, int] = {}
        for key, value in raw.items():
            if not isinstance(key, str) or not key:
                raise OrchestratorGraphError("custom_stage_ranks keys must be non-empty strings")
            if not isinstance(value, int):
                raise OrchestratorGraphError(
                    "custom_stage_ranks values must be integers",
                    context_metadata={"stage_type": key, "rank": value},
                )
            out[key] = value
        return out

    def _resolve_stage_rank(
        self,
        stage_type: str,
        explicit_rank: Any,
        custom_rank_map: Mapping[str, int],
        *,
        stage_name: str,
    ) -> int:
        if stage_type in _STAGE_RANK:
            if explicit_rank is not None and not isinstance(explicit_rank, int):
                raise OrchestratorGraphError(
                    "Stage rank must be integer when provided",
                    stage_name=stage_name,
                )
            if isinstance(explicit_rank, int):
                raise OrchestratorGraphError(
                    "Canonical stage types cannot override rank; use order for tie-breaking",
                    stage_name=stage_name,
                    context_metadata={"stage_type": stage_type, "rank": explicit_rank},
                )
            return _STAGE_RANK[stage_type]

        if explicit_rank is not None:
            if not isinstance(explicit_rank, int):
                raise OrchestratorGraphError(
                    "Stage rank must be integer when provided",
                    stage_name=stage_name,
                )
            return explicit_rank

        mapped = custom_rank_map.get(stage_type)
        if isinstance(mapped, int):
            return mapped

        return _DEFAULT_CUSTOM_STAGE_RANK

    def _validate_stage_count_constraints(self, graph: ExecutionGraph) -> None:
        allow_multi = set()
        raw_allow = graph.metadata.get("allow_multiple_stage_types")
        if isinstance(raw_allow, (list, tuple)):
            allow_multi = {item for item in raw_allow if isinstance(item, str)}

        counts: dict[str, int] = {}
        for stage in graph.stages:
            counts[stage.stage_type] = counts.get(stage.stage_type, 0) + 1

        for stage_type in _SINGLETON_STAGE_TYPES:
            if counts.get(stage_type, 0) > 1 and stage_type not in allow_multi:
                raise OrchestratorGraphError(
                    "Stage type exceeds singleton constraint",
                    scena_name=self._metadata_value(graph.metadata, "scena_name"),
                    context_metadata={"stage_type": stage_type, "count": counts.get(stage_type, 0)},
                )

    def _validate_persona_cluster_positions(self, graph: ExecutionGraph) -> None:
        provider_or_memory_orders = [
            stage.order for stage in graph.stages if stage.stage_type in {"provider", "memory"}
        ]
        finalize_orders = [stage.order for stage in graph.stages if stage.stage_type == "finalize"]
        max_provider_memory = max(provider_or_memory_orders) if provider_or_memory_orders else None
        min_finalize = min(finalize_orders) if finalize_orders else None

        for stage in graph.stages:
            if stage.stage_type not in {"persona", "cluster"}:
                continue
            if max_provider_memory is None:
                raise OrchestratorGraphError(
                    "persona/cluster stage requires provider or memory stage before it",
                    scena_name=self._metadata_value(graph.metadata, "scena_name"),
                    stage_name=stage.name,
                )
            if stage.order <= max_provider_memory:
                raise OrchestratorTransitionError(
                    "persona/cluster stage must appear after provider/memory stages",
                    scena_name=self._metadata_value(graph.metadata, "scena_name"),
                    stage_name=stage.name,
                    context_metadata={"provider_memory_order": max_provider_memory},
                )
            if min_finalize is not None and stage.order >= min_finalize:
                raise OrchestratorTransitionError(
                    "persona/cluster stage must appear before finalize stage",
                    scena_name=self._metadata_value(graph.metadata, "scena_name"),
                    stage_name=stage.name,
                    context_metadata={"finalize_order": min_finalize},
                )

    def _reachable(self, graph: ExecutionGraph) -> set[str]:
        visited: set[str] = set()
        queue: deque[str] = deque([graph.entrypoint])
        while queue:
            name = queue.popleft()
            if name in visited:
                continue
            visited.add(name)
            for nxt in graph.transitions.get(name, ()):
                if nxt not in visited:
                    queue.append(nxt)
        return visited

    def _attach_optional_context_graph(self, scena_config: Any, graph: ExecutionGraph) -> None:
        context = self._config_value(scena_config, "context")
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, dict):
            return
        orchestrator = metadata.setdefault("orchestrator", {})
        if not isinstance(orchestrator, dict):
            orchestrator = {}
            metadata["orchestrator"] = orchestrator
        orchestrator["graph"] = graph.to_dict()

    def _resolve_scena_name(self, scena_config: Any) -> str | None:
        name = self._config_value(scena_config, "name")
        if isinstance(name, str) and name:
            return name
        resources = self._config_value(scena_config, "resources_effective_ir")
        ir_name = getattr(resources, "name", None)
        if isinstance(ir_name, str) and ir_name:
            return ir_name
        return None

    def _metadata_value(self, metadata: Mapping[str, Any], key: str) -> str | None:
        value = metadata.get(key)
        return value if isinstance(value, str) and value else None

    def _config_value(self, obj: Any, key: str) -> Any:
        if isinstance(obj, Mapping):
            return obj.get(key)
        return getattr(obj, key, None)


__all__ = ["OrchestratorStageCoordinator"]
