"""Deterministic Runtime Context Builder — X.5.4.10.B.

Implements :func:`build_runtime_context`, the canonical, deterministic path
from a :class:`~chorais.scena.canonical.CanonicalScena` to a
:class:`RuntimeContext`.

Design goals (from the X.5.4.10.B ticket):
- No UUIDs, no timestamps, no random ordering.
- Same ``CanonicalScena`` always produces the same ``RuntimeContext``
  (replay-safe).
- All dict projections sorted by key.
- Provider, tool, and memory registries derived from scena metadata and
  stage invocations only — no external registry calls.
- Clean error surface: all errors raised are :class:`ChordIRError`
  (from ``chord.errors``, X.5.4.10.A.2).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Mapping

from chorais.core_identity import split_name_and_version
from chorais.registry_entry_boundary_adapter import (
    BoundaryContext,
    construct_registry_entry,
    validate_registry_entry,
)
from chorais.scena.canonical import CanonicalScena, CanonicalStage
from chord.errors import ChordIRError


# ---------------------------------------------------------------------------
# RuntimeContext
# ---------------------------------------------------------------------------


@dataclass(frozen=True, slots=True)
class RuntimeContext:
    """Deterministic, replay-safe runtime context derived from a CanonicalScena.

    All fields are computed deterministically from the source
    :class:`~chorais.scena.canonical.CanonicalScena`.  No UUIDs, no timestamps,
    no random ordering.  Same scena → same :class:`RuntimeContext`.

    Fields:
        scena_id:          Stable identifier for the scena (from ``scena.scena_id``
                           or ``scena.name`` when scena_id is empty).
        scena_name:        Canonical scena name.
        scena_version:     Version string ``"major.minor.patch"`` or ``""`` when
                           the scena carries no version.
        stage_graph:       Immutable mapping of stage-id → :class:`CanonicalStage`,
                           sorted lexicographically by stage-id.
        transition_graph:  Immutable mapping of stage-id → sorted tuple of
                           reachable stage-ids, for graph traversal.
        initial_stage_id:  Deterministically resolved entry stage id, or ``None``
                           for host-style scenas (no stages).
        governance:        Governance profile extracted from scena metadata
                           (``metadata.values["governance"]``), or ``{}`` when
                           absent.
        provider_registry: Provider declarations from scena metadata
                           (``metadata.values["providers"]``), or ``{}`` when
                           absent.
        tool_registry:     Tool declarations built by scanning all stage
                           invocations whose ``kind == "tool"``.
        memory_registry:   Memory scope declarations from scena metadata
                           (``metadata.values["memory_scopes"]``) or
                           auto-discovered from stage invocations when no
                           explicit declaration exists.
        scena_metadata:    Full ``scena.metadata.values`` dict (or ``{}``) for
                           downstream consumers.
        execution_state:   Initial execution state — always an empty frozen
                           mapping at construction; populated at runtime.
    """

    scena_id: str
    scena_name: str
    scena_version: str
    stage_graph: Mapping[str, CanonicalStage]
    transition_graph: Mapping[str, tuple[str, ...]]
    initial_stage_id: str | None
    governance: Mapping[str, Any]
    provider_registry: Mapping[str, Any]
    tool_registry: Mapping[str, Any]
    memory_registry: Mapping[str, Any]
    scena_metadata: Mapping[str, Any]
    execution_state: Mapping[str, Any] = field(default_factory=lambda: MappingProxyType({}))

    def to_dict(self) -> dict[str, Any]:
        """Return a deterministic plain-dict representation."""
        return {
            "scena_id": self.scena_id,
            "scena_name": self.scena_name,
            "scena_version": self.scena_version,
            "stage_graph": {k: v.to_dict() for k, v in self.stage_graph.items()},
            "transition_graph": {k: list(v) for k, v in self.transition_graph.items()},
            "initial_stage_id": self.initial_stage_id,
            "governance": dict(self.governance),
            "provider_registry": dict(self.provider_registry),
            "tool_registry": dict(self.tool_registry),
            "memory_registry": dict(self.memory_registry),
            "scena_metadata": dict(self.scena_metadata),
            "execution_state": dict(self.execution_state),
        }


# ---------------------------------------------------------------------------
# Builder
# ---------------------------------------------------------------------------


def build_runtime_context(
    scena: CanonicalScena,
    *,
    filename: str | None = None,
) -> RuntimeContext:
    """Build a deterministic :class:`RuntimeContext` from a
    :class:`~chorais.scena.canonical.CanonicalScena` (X.5.4.10.B).

    The pipeline is deterministic: same ``scena`` and ``filename`` always
    produce the same :class:`RuntimeContext`.  No UUIDs, no timestamps, no
    random ordering.

    Pipeline:
        1. Extract scena identity (id, name, version).
        2. Build ``stage_graph`` — sorted by ``stage.id`` (lexicographic).
        3. Build ``transition_graph`` — per-stage outgoing edge lists.
        4. Extract ``scena_metadata`` from ``scena.metadata.values``.
        5. Extract ``governance`` from ``scena_metadata["governance"]``.
        6. Build ``provider_registry`` from ``scena_metadata["providers"]``.
        7. Build ``tool_registry`` by scanning stage invocations (kind=tool).
        8. Build ``memory_registry`` from ``scena_metadata["memory_scopes"]``
           or auto-discover from stage invocations when no declaration exists.
        9. Validate provider references in stage configs.
        10. Resolve ``initial_stage_id`` deterministically.

    Args:
        scena:    Canonical scena to build context from.
        filename: Optional source filename attached to raised errors for
                  attribution (X.5.4.10.A.2).

    Returns:
        A frozen, deterministic :class:`RuntimeContext`.

    Raises:
        ChordIRError: If ``entry_stage_id`` metadata points to an unknown
                      stage, a tool invocation has an empty target, a stage
                      references a provider not in the declared provider
                      registry, or a memory invocation targets a scope not in
                      the declared memory registry.
    """
    # ── 1. Scena identity ─────────────────────────────────────────────────────
    scena_id = scena.scena_id or scena.name
    scena_name = scena.name
    scena_version = scena.version.to_string() if scena.version else ""

    # ── 2. Stage graph (sorted by id, deterministic) ──────────────────────────
    stage_graph: dict[str, CanonicalStage] = {
        stage.id: stage
        for stage in sorted(scena.stages, key=lambda s: s.id)
    }

    # Build a lookup that resolves both stage.name and stage.id to stage.id.
    stage_id_lookup: dict[str, str] = {}
    for stage_id, stage in stage_graph.items():
        stage_id_lookup[stage.id] = stage.id
        stage_id_lookup[stage.name] = stage.id

    # ── 3. Transition graph ───────────────────────────────────────────────────
    # Keyed by stage.id; values are ordered outgoing stage ids (deduped).
    transition_graph: dict[str, list[str]] = {sid: [] for sid in stage_graph}
    for trans in sorted(scena.transitions, key=lambda t: (t.from_, t.to, t.index)):
        from_id = stage_id_lookup.get(trans.from_)
        to_id = stage_id_lookup.get(trans.to)
        if from_id and to_id and to_id not in transition_graph[from_id]:
            transition_graph[from_id].append(to_id)

    # ── 4. Scena metadata ─────────────────────────────────────────────────────
    scena_metadata_values: dict[str, Any] = (
        dict(scena.metadata.values) if scena.metadata else {}
    )

    if "governance_metadata" in scena_metadata_values:
        raise ChordIRError(
            "deprecated metadata field 'governance_metadata'; use metadata['governance']",
            filename=filename,
        )

    # ── 5. Governance ─────────────────────────────────────────────────────────
    raw_gov = scena_metadata_values.get("governance", {})
    governance: dict[str, Any] = dict(raw_gov) if isinstance(raw_gov, Mapping) else {}

    # ── 6. Provider registry (from scena metadata) ────────────────────────────
    raw_providers = scena_metadata_values.get("providers", {})
    provider_registry: dict[str, Any] = (
        dict(raw_providers) if isinstance(raw_providers, Mapping) else {}
    )

    # ── 7. Tool registry (from stage invocations, kind=tool) ──────────────────
    # Parallel-block tool rows share the invocation row shape but are carried
    # in ``parallel_invocations``; they MUST register too, otherwise any
    # composition mixing a parallel tool block with a sequential tool stage
    # yields an allowlist that omits the parallel targets (WS3-B SP-B
    # discovery; interim XM8 ledger row 13).
    tool_registry: dict[str, Any] = {}
    for stage in sorted(scena.stages, key=lambda s: s.id):
        invocations = list(stage.config.get("invocations", ()))
        invocations.extend(stage.config.get("parallel_invocations", ()))
        for inv in invocations:
            if not isinstance(inv, Mapping):
                continue
            if inv.get("kind") == "tool":
                target = inv.get("target", "")
                if not target:
                    raise ChordIRError(
                        f"stage '{stage.id}': tool invocation has no target",
                        filename=filename,
                    )
                if target not in tool_registry:
                    raw_args = inv.get("arguments", {})
                    tool_registry[target] = {
                        "stage_id": stage.id,
                        "args_schema": dict(raw_args) if isinstance(raw_args, Mapping) else {},
                    }

    # ── 8. Memory registry ────────────────────────────────────────────────────
    # Prefer explicit declarations from scena metadata; fall back to
    # auto-load from stage invocations if no declaration exists.
    raw_memory_scopes = scena_metadata_values.get("memory_scopes", {})
    memory_registry: dict[str, Any] = (
        dict(raw_memory_scopes) if isinstance(raw_memory_scopes, Mapping) else {}
    )

    if memory_registry:
        # Validate: every memory invocation must reference a declared scope.
        for stage in sorted(scena.stages, key=lambda s: s.id):
            for inv in stage.config.get("invocations", ()):
                if not isinstance(inv, Mapping):
                    continue
                if inv.get("kind") == "memory":
                    target = inv.get("target", "")
                    if target and target not in memory_registry:
                        raise ChordIRError(
                            f"missing memory scope: '{target}' referenced in stage "
                            f"'{stage.id}' is not declared in memory_scopes",
                            filename=filename,
                        )
    else:
        # Auto-discover memory scopes from stage invocations.
        for stage in sorted(scena.stages, key=lambda s: s.id):
            for inv in stage.config.get("invocations", ()):
                if not isinstance(inv, Mapping):
                    continue
                if inv.get("kind") == "memory":
                    target = inv.get("target", "")
                    if target and target not in memory_registry:
                        memory_registry[target] = {"stage_id": stage.id}

    # ── 9. Provider reference validation ──────────────────────────────────────
    # Only validated when the scena explicitly declares a providers registry,
    # since bootstrapped scenas may not declare providers at all.
    if provider_registry:
        # EBC-1B (WS-1, D6 Area 4b): authored provider selection must resolve
        # against the declared registry instead of silently falling through to
        # the runtime's fabricated default. An authored identity is resolvable
        # when it is either a registry key or the runtime provider id declared
        # inside a registry entry. Intrinsic providers are resolved by the
        # workspace-adapter seam without scena declaration, matching the
        # adapter convention (provider_id.startswith("intrinsic")), and are
        # therefore exempt.
        resolvable_providers: set[str] = set(provider_registry)
        for registry_entry in provider_registry.values():
            if isinstance(registry_entry, Mapping):
                declared_provider_id = registry_entry.get("provider_id")
                if isinstance(declared_provider_id, str) and declared_provider_id:
                    resolvable_providers.add(declared_provider_id)

        def _authored_provider_resolves(provider_ref: Any) -> bool:
            return (
                isinstance(provider_ref, str)
                and bool(provider_ref)
                and (
                    provider_ref in resolvable_providers
                    or provider_ref.startswith("intrinsic")
                )
            )

        for stage in sorted(scena.stages, key=lambda s: s.id):
            provider_ref = stage.config.get("provider")
            if provider_ref and isinstance(provider_ref, str):
                if provider_ref not in provider_registry:
                    raise ChordIRError(
                        f"missing provider: '{provider_ref}' referenced in stage "
                        f"'{stage.id}' is not in the provider registry",
                        filename=filename,
                    )
            # Stage-level provider_id is authored (first invocation hoist) or
            # the synthetic "default" written when nothing was authored; the
            # synthetic value is not an authored reference and is exempt.
            stage_provider_id = stage.config.get("provider_id")
            if (
                isinstance(stage_provider_id, str)
                and stage_provider_id
                and stage_provider_id != "default"
                and not _authored_provider_resolves(stage_provider_id)
            ):
                raise ChordIRError(
                    f"missing provider: '{stage_provider_id}' selected in stage "
                    f"'{stage.id}' is not declared in the provider registry",
                    filename=filename,
                )
            for invocation in stage.config.get("invocations", ()):
                if not isinstance(invocation, Mapping):
                    continue
                invocation_provider_id = invocation.get("provider_id")
                # EBC-1B (WS-1, D6 Area 4b): a falsy invocation-level value is
                # the unauthored state — the synthetic stage-level "default"
                # (exempt above) already represents "nothing authored" — so it
                # is not an authored reference and must not be diagnosed as a
                # missing provider named 'None'.
                if invocation_provider_id and not _authored_provider_resolves(
                    invocation_provider_id
                ):
                    raise ChordIRError(
                        f"missing provider: '{invocation_provider_id}' selected "
                        f"in stage '{stage.id}' is not declared in the provider "
                        f"registry",
                        filename=filename,
                    )

    # ── 10. Initial stage resolution ──────────────────────────────────────────
    if not stage_graph:
        # Host-style scena: no stages → no initial stage.
        initial_stage_id: str | None = None
    else:
        entry_hint = scena_metadata_values.get("entry_stage_id")
        if entry_hint is not None:
            entry_str = str(entry_hint)
            if entry_str not in stage_graph:
                raise ChordIRError(
                    f"entry stage '{entry_str}' is not in the stage graph",
                    filename=filename,
                )
            initial_stage_id = entry_str
        else:
            # Heuristic: the stage with no incoming edges (topological root).
            # When multiple roots exist, pick the lexicographic minimum.
            target_ids: set[str] = set()
            for to_list in transition_graph.values():
                target_ids.update(to_list)
            root_candidates = sorted(
                sid for sid in stage_graph if sid not in target_ids
            )
            if root_candidates:
                initial_stage_id = root_candidates[0]
            else:
                # Full cycle: fall back to the stage with the lowest
                # canonical index (then id for tie-breaking).
                initial_stage_id = sorted(
                    scena.stages, key=lambda s: (s.index, s.id)
                )[0].id

    _shadow_validate_registry_boundaries(provider_registry, tool_registry, memory_registry)

    # ── Construct and return ──────────────────────────────────────────────────
    return RuntimeContext(
        scena_id=scena_id,
        scena_name=scena_name,
        scena_version=scena_version,
        stage_graph=MappingProxyType(stage_graph),
        transition_graph=MappingProxyType(
            {k: tuple(v) for k, v in transition_graph.items()}
        ),
        initial_stage_id=initial_stage_id,
        governance=MappingProxyType(governance),
        provider_registry=MappingProxyType(provider_registry),
        tool_registry=MappingProxyType(tool_registry),
        memory_registry=MappingProxyType(memory_registry),
        scena_metadata=MappingProxyType(scena_metadata_values),
        execution_state=MappingProxyType({}),
    )


def _shadow_validate_registry_boundaries(
    provider_registry: Mapping[str, Any],
    tool_registry: Mapping[str, Any],
    memory_registry: Mapping[str, Any],
) -> None:
    for category, registry in (
        ("provider", provider_registry),
        ("governor", tool_registry),
        ("memory", memory_registry),
    ):
        for key in sorted(registry):
            # PC-2 fail-closed versioning (ADR-0151): no fabricated default.
            # A key that declares a version (Name@Version) is probed strictly.
            # Versionless keys are scena invocation targets — DSL references,
            # not registry identities; the scena grammar cannot express
            # Name@Version targets (addressability, out of PC-2 scope), so no
            # declared version exists to probe and none is fabricated.
            # (Doctrine question routed to authority: ambiguity A4,
            # D-REAL-CHO-5.)
            if "@" not in key:
                continue
            key_name, key_version = split_name_and_version(key)
            entry = construct_registry_entry(
                {"name": key_name, "version": key_version},
                BoundaryContext(
                    boundary="runtime_context_build",
                    category=category,
                    namespace="scena",
                    entry_id=key,
                    source="context_builder",
                ),
            )
            # Authoritative validation: diagnostics may block runtime.
            validate_registry_entry(entry)


__all__ = ["RuntimeContext", "build_runtime_context"]
