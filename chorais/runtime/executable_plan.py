from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Callable, Literal, Mapping

from chorais.scena.canonical import CanonicalScena, CanonicalTransition

from .runtime_classes import (
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    to_canonical_dict,
    to_canonical_json,
)

# ---------------------------------------------------------------------------
# Predicate IR
# ---------------------------------------------------------------------------

PredicateKind = Literal["always", "conditional", "error"]


@dataclass(frozen=True, slots=True)
class PredicateIR:
    kind: PredicateKind
    expression: str | None = None
    raw: str | None = None

    def __post_init__(self) -> None:
        if self.kind not in ("always", "conditional", "error"):
            raise ValueError(f"invalid PredicateIR.kind: {self.kind!r}")
        if self.kind == "conditional" and not self.expression:
            raise ValueError("conditional predicate requires a non-empty expression")


# ---------------------------------------------------------------------------
# ExecutableTransition
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class ExecutableTransition:
    transition_id: str
    from_stage_id: str
    to_stage_id: str
    predicate_ir: PredicateIR
    priority: int = 0

    def __post_init__(self) -> None:
        if not self.transition_id:
            raise ValueError("transition_id must be non-empty")
        if not self.from_stage_id:
            raise ValueError("from_stage_id must be non-empty")
        if not self.to_stage_id:
            raise ValueError("to_stage_id must be non-empty")


# ---------------------------------------------------------------------------
# Policy contracts
# ---------------------------------------------------------------------------


def _freeze(mapping: Mapping[str, Any]) -> Mapping[str, Any]:
    return MappingProxyType({str(k): v for k, v in mapping.items()})


@dataclass(frozen=True, slots=True)
class StagePolicy:
    stage_id: str
    timeout_ms: int | None = None
    max_retries: int = 0
    max_tool_calls: int | None = None
    circuit_breaker_enabled: bool = False
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.stage_id:
            raise ValueError("StagePolicy.stage_id must be non-empty")
        if self.timeout_ms is not None and self.timeout_ms <= 0:
            raise ValueError("StagePolicy.timeout_ms must be > 0")
        if self.max_retries < 0:
            raise ValueError("StagePolicy.max_retries must be >= 0")
        if self.max_tool_calls is not None and self.max_tool_calls <= 0:
            raise ValueError("StagePolicy.max_tool_calls must be > 0")
        object.__setattr__(self, "metadata", _freeze(self.metadata))


@dataclass(frozen=True, slots=True)
class ToolPolicy:
    tool_id: str
    allowed: bool = True
    rate_limit_per_stage: int | None = None
    argument_constraints: Mapping[str, Any] = field(default_factory=dict)
    sensitivity_labels: Mapping[str, str] = field(default_factory=dict)
    metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.tool_id:
            raise ValueError("ToolPolicy.tool_id must be non-empty")
        if self.rate_limit_per_stage is not None and self.rate_limit_per_stage <= 0:
            raise ValueError("ToolPolicy.rate_limit_per_stage must be > 0")
        object.__setattr__(self, "argument_constraints", _freeze(self.argument_constraints))
        object.__setattr__(self, "sensitivity_labels", _freeze(self.sensitivity_labels))
        object.__setattr__(self, "metadata", _freeze(self.metadata))


# ---------------------------------------------------------------------------
# Errors
# ---------------------------------------------------------------------------


class ExecutablePlanBuildError(RuntimeError):
    """Base error for ExecutablePlan construction failures."""


class ExecutablePlanValidationError(ExecutablePlanBuildError):
    """Raised when CanonicalScena or plan structure is invalid."""


class ExecutablePlanGovernanceError(ExecutablePlanBuildError):
    """Raised when governance constraints cannot be satisfied."""


# ---------------------------------------------------------------------------
# Internal predicate normalisation
# ---------------------------------------------------------------------------


def _normalise_predicate(trans: CanonicalTransition) -> PredicateIR:
    kind = (trans.type or "default").lower()
    if kind == "error":
        return PredicateIR(kind="error")
    if kind == "always":
        return PredicateIR(kind="always")
    if kind == "goto":
        # Authored goto: unconditional edge — always-fires predicate
        # (ratified Batch M / M.2.1 R-C mapping table).
        return PredicateIR(kind="always")
    if trans.condition:
        normalised = trans.condition.strip()
        return PredicateIR(kind="conditional", expression=normalised, raw=trans.condition)
    return PredicateIR(kind="always")


# ---------------------------------------------------------------------------
# ExecutablePlanBuilder
# ---------------------------------------------------------------------------


@dataclass(slots=True)
class ExecutablePlanBuilder:
    """Transforms a CanonicalScena + PersonaRuntimeContext into a deterministic ExecutablePlan."""

    governance_resolver: Callable[[str], Mapping[str, Any] | None]
    tool_registry: Mapping[str, Any]

    def build(
        self,
        canonical_scena: CanonicalScena,
        context: PersonaRuntimeContext,
    ) -> ExecutablePlan:
        # 1. Validate CanonicalScena.
        self._validate_canonical_scena(canonical_scena)

        # 2. Build stage index (lexicographic by stage.id for determinism).
        stages_by_id = self._build_stages(canonical_scena)

        # 3+4. Build transition graph with pre-computed predicate IR.
        stage_id_lookup = self._build_stage_id_lookup(canonical_scena)
        transition_graph = self._build_transition_graph(
            canonical_scena, stages_by_id, stage_id_lookup
        )

        # 5. Resolve entry stage.
        entry_stage_id = self._resolve_entry_stage(canonical_scena, stages_by_id, transition_graph)

        # 6. Bind stage policies.
        stage_policies = self._build_stage_policies(canonical_scena, context)

        # 7. Bind tool policies.
        tool_policies = self._build_tool_policies(context)

        # 8. Construct ExecutablePlan and validate invariants.
        plan = ExecutablePlan(
            entry_stage_id=entry_stage_id,
            stages_by_id=stages_by_id,
            transition_graph={
                sid: tuple(transitions)
                for sid, transitions in transition_graph.items()
            },
            stage_policies=stage_policies,
            tool_policies=tool_policies,
        )
        self._validate_invariants(canonical_scena, plan)
        return plan

    def to_canonical_dict(self, plan: ExecutablePlan) -> dict[str, Any]:
        return to_canonical_dict(plan)

    def to_canonical_json(self, plan: ExecutablePlan) -> str:
        return to_canonical_json(plan)

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _validate_canonical_scena(self, scena: CanonicalScena) -> None:
        if not scena.name:
            raise ExecutablePlanValidationError("CanonicalScena.name must be non-empty")
        if not scena.stages:
            raise ExecutablePlanValidationError("CanonicalScena must have at least one stage")
        fatal_errors = [e for e in scena.errors if e.severity == "fatal"]
        if fatal_errors:
            codes = [e.code for e in fatal_errors]
            raise ExecutablePlanValidationError(
                f"CanonicalScena has unresolved fatal errors: {codes!r}"
            )

    def _build_stages(self, scena: CanonicalScena) -> dict[str, ExecutableStage]:
        return {
            stage.id: ExecutableStage(
                stage_id=stage.id,
                stage_kind=stage.type,
                payload=dict(stage.config),
            )
            for stage in sorted(scena.stages, key=lambda s: s.id)
        }

    def _build_stage_id_lookup(self, scena: CanonicalScena) -> dict[str, str]:
        """Return a mapping from both stage.id and stage.name to stage.id."""
        lookup: dict[str, str] = {}
        for stage in scena.stages:
            lookup[stage.id] = stage.id
            lookup[stage.name] = stage.id
        return lookup

    def _build_transition_graph(
        self,
        scena: CanonicalScena,
        stages_by_id: dict[str, ExecutableStage],
        stage_id_lookup: dict[str, str],
    ) -> dict[str, list[ExecutableTransition]]:
        graph: dict[str, list[ExecutableTransition]] = {sid: [] for sid in stages_by_id}

        # Sort canonically before processing to ensure deterministic IDs.
        sorted_transitions = sorted(
            scena.transitions,
            key=lambda t: (t.from_, t.to, t.index),
        )
        for canon_trans in sorted_transitions:
            from_id = stage_id_lookup.get(canon_trans.from_)
            to_id = stage_id_lookup.get(canon_trans.to)

            if from_id is None:
                raise ExecutablePlanValidationError(
                    f"transition references unknown source stage {canon_trans.from_!r}"
                )
            if to_id is None:
                raise ExecutablePlanValidationError(
                    f"transition references unknown target stage {canon_trans.to!r}"
                )

            predicate_ir = _normalise_predicate(canon_trans)
            transition_id = f"{from_id}:{to_id}:{canon_trans.index}"

            graph[from_id].append(
                ExecutableTransition(
                    transition_id=transition_id,
                    from_stage_id=from_id,
                    to_stage_id=to_id,
                    predicate_ir=predicate_ir,
                    priority=canon_trans.index,
                )
            )

        # Sort each outgoing list deterministically (by transition_id).
        for stage_id in graph:
            graph[stage_id].sort(key=lambda t: t.transition_id)

        return graph

    def _resolve_entry_stage(
        self,
        scena: CanonicalScena,
        stages_by_id: dict[str, ExecutableStage],
        transition_graph: dict[str, list[ExecutableTransition]],
    ) -> str:
        # Consume the declared L2 entry stage (WU-2 §2.2 / S10; wired WU-6).
        # ``derive_entry_stage`` is the only conformant entry rule and the
        # canonical form carries its result; the bridge consumes it rather
        # than re-deriving. Legacy forms without a declared value fall back
        # to the bridge's own chain below.
        declared = scena.entry_stage
        if declared:
            if declared not in stages_by_id:
                raise ExecutablePlanValidationError(
                    f"declared entry_stage {declared!r} does not exist in plan stages"
                )
            return declared

        # Prefer an explicit hint in metadata.
        if scena.metadata and "entry_stage_id" in scena.metadata.values:
            entry = str(scena.metadata.values["entry_stage_id"])
            if entry not in stages_by_id:
                raise ExecutablePlanValidationError(
                    f"metadata entry_stage_id {entry!r} does not exist in plan stages"
                )
            return entry

        # Find stages with no incoming edges.
        target_ids: set[str] = set()
        for transitions in transition_graph.values():
            for t in transitions:
                target_ids.add(t.to_stage_id)

        root_candidates = sorted(sid for sid in stages_by_id if sid not in target_ids)

        if len(root_candidates) == 1:
            return root_candidates[0]

        if len(root_candidates) > 1:
            # Deterministic: lexicographic minimum among root candidates.
            return root_candidates[0]

        # Full cycle — fall back to stage with lowest canonical index.
        return sorted(scena.stages, key=lambda s: (s.index, s.id))[0].id

    def _resolve_governance(self, context: PersonaRuntimeContext) -> Mapping[str, Any]:
        profile = self.governance_resolver(context.governance_profile_id)
        if profile is None:
            raise ExecutablePlanGovernanceError(
                f"governance profile {context.governance_profile_id!r} could not be resolved"
            )
        return profile

    def _build_stage_policies(
        self,
        scena: CanonicalScena,
        context: PersonaRuntimeContext,
    ) -> dict[str, StagePolicy]:
        governance = self._resolve_governance(context)
        stage_policy_defaults: Mapping[str, Any] = governance.get("stage_policies", {})
        exec_limits: Mapping[str, Any] = context.execution_limits

        policies: dict[str, StagePolicy] = {}
        for stage in sorted(scena.stages, key=lambda s: s.id):
            overrides: Mapping[str, Any] = stage_policy_defaults.get(stage.id, {})

            timeout_ms = overrides.get("timeout_ms", exec_limits.get("timeout_ms"))
            max_tool_calls = overrides.get(
                "max_tool_calls", exec_limits.get("max_tool_calls")
            )
            policies[stage.id] = StagePolicy(
                stage_id=stage.id,
                timeout_ms=int(timeout_ms) if timeout_ms is not None else None,
                max_retries=int(overrides.get("max_retries", 0)),
                max_tool_calls=int(max_tool_calls) if max_tool_calls is not None else None,
                circuit_breaker_enabled=bool(overrides.get("circuit_breaker_enabled", False)),
            )
        return policies

    def _build_tool_policies(self, context: PersonaRuntimeContext) -> dict[str, ToolPolicy]:
        allowed_tools: frozenset[str] = frozenset(context.capability_profile.tools)
        denied_tools: frozenset[str] = frozenset(
            str(t) for t in context.governanceMetadata.get("tool_denylist", [])
        )

        policies: dict[str, ToolPolicy] = {}
        for tool_id in sorted(self.tool_registry.keys()):
            in_allowlist = not allowed_tools or tool_id in allowed_tools
            not_denied = tool_id not in denied_tools
            allowed = in_allowlist and not_denied

            tool_config: Any = self.tool_registry[tool_id]
            rate_limit: int | None = None
            sensitivity: dict[str, str] = {}
            if isinstance(tool_config, Mapping):
                raw_rate = tool_config.get("rate_limit_per_stage")
                rate_limit = int(raw_rate) if raw_rate is not None else None
                raw_labels = tool_config.get("sensitivity_labels", {})
                if isinstance(raw_labels, Mapping):
                    sensitivity = {str(k): str(v) for k, v in raw_labels.items()}

            policies[tool_id] = ToolPolicy(
                tool_id=tool_id,
                allowed=allowed,
                rate_limit_per_stage=rate_limit,
                sensitivity_labels=sensitivity,
            )
        return policies

    def _validate_invariants(
        self,
        scena: CanonicalScena,
        plan: ExecutablePlan,
    ) -> None:
        scena_ids = {s.id for s in scena.stages}
        plan_ids = set(plan.stages_by_id.keys())
        if scena_ids != plan_ids:
            raise ExecutablePlanBuildError(
                f"stage set mismatch: scena={sorted(scena_ids)}, plan={sorted(plan_ids)}"
            )

        graph_ids = set(plan.transition_graph.keys())
        if graph_ids != plan_ids:
            raise ExecutablePlanBuildError(
                "transition graph stage keys do not match stage index"
            )

        for from_id, transitions in plan.transition_graph.items():
            for t in transitions:
                if t.to_stage_id not in plan_ids:
                    raise ExecutablePlanBuildError(
                        f"transition target {t.to_stage_id!r} not in plan stages"
                    )

        if plan.entry_stage_id not in plan_ids:
            raise ExecutablePlanBuildError(
                f"entry_stage_id {plan.entry_stage_id!r} not in plan stages"
            )


__all__ = [
    "ExecutablePlanBuildError",
    "ExecutablePlanBuilder",
    "ExecutablePlanGovernanceError",
    "ExecutablePlanValidationError",
    "ExecutableTransition",
    "PredicateIR",
    "PredicateKind",
    "StagePolicy",
    "ToolPolicy",
]
