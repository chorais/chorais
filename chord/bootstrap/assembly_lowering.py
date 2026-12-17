"""Assembly-graph lowering (ALPHA-DEMO:4 WP1/WP2/WP3).

Lowers hand-authored Chord ``assembly`` graph nodes into canonical runtime
stages so a declared ``run { chorus: X }`` scena executes through the governed
runtime pathway instead of synthesising a pass-through Start→End envelope.

Scope (commission ALPHA-DEMO:4 — wiring gap, not capability expansion):

- WP1: assembly node → ``prompt`` stage (provider/model/prompt carriage,
  provenance preservation, AC-2 node↔stage mapping evidence).
- WP2: transition synthesis ``stage_Start → stage_<node>… → stage_End``.
- WP3: assembly output contract binding (``output { key: "{{node.output.response}}" }``
  → terminal-stage output binding + declared memory-slot write).

Conservative trigger: lowering fires only when the canonical scena has NO
stages AND the scena's ``run`` directive resolves to a chorus whose assemblies
declare at least one graph node.  Empty-node assemblies (golden fixtures) and
host-style scenas are untouched, preserving the existing
``_synthesize_default_stages`` fallback and all golden replay hashes.

Fail-closed fidelity (AP-1): unsupported graph features (edges, node routing/
memory/hooks, interpolated output targets outside the ratified shape) raise a
loud ``ChordIRError`` rather than silently dropping authored intent.  No
implicit execution semantics are introduced.
"""

from __future__ import annotations

from dataclasses import replace
from typing import Any, Mapping

from chord.errors import ChordIRError
from chord.ir.effective_builder import AUTHORED_CLUSTER_ARGUMENT_KEY
from chord.ir.types import (
    BooleanIR,
    InterpolatedStringIR,
    InterpolationIR,
    ListIR,
    MapIR,
    NullIR,
    NumberIR,
    StringIR,
)
from chorais.scena.canonical import (
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalScena,
    CanonicalStage,
    CanonicalTransition,
)

__all__ = ["lower_assembly_stages", "lower_cluster_stages"]

_LOWERING_SCHEMA = "alpha-demo-4/wp1"

_WS6A_CLUSTER_LOWERING_SCHEMA = "ws6a-cluster-lowering/1"


# ── ValueIR → JSON-safe conversion ────────────────────────────────────────────


def _value_to_plain(value: Any) -> Any:
    """Convert Chord ValueIR payloads into JSON-serialisable primitives."""
    if isinstance(value, StringIR):
        return value.value
    if isinstance(value, NumberIR):
        return value.value
    if isinstance(value, BooleanIR):
        return value.value
    if isinstance(value, NullIR):
        return None
    if isinstance(value, ListIR):
        return [_value_to_plain(item) for item in value.items]
    if isinstance(value, MapIR):
        return {key: _value_to_plain(value.entries[key]) for key in sorted(value.entries.keys())}
    if isinstance(value, InterpolatedStringIR):
        return _interpolated_to_plain(value)
    return value


def _interpolated_to_plain(value: InterpolatedStringIR) -> Any:
    """Render a single-part literal to str; single-reference to a reference path.

    Multi-part interpolated strings are not supported by lowering v1 (fail
    closed); single-reference interpolations return the reference path so
    callers can bind them structurally.
    """
    if len(value.parts) == 1 and isinstance(value.parts[0], str):
        return value.parts[0]
    if len(value.parts) == 1 and isinstance(value.parts[0], InterpolationIR):
        return {"__reference_path__": list(value.parts[0].reference.path)}
    raise ChordIRError(
        "assembly lowering v1 supports only single-part literal or "
        "single-reference output values; got a multi-part interpolated string",
    )


# ── Resolution: scena run → chorus → assemblies ──────────────────────────────


def _resolve_run_assemblies(file_ir: Any, scena_ir: Any) -> list[tuple[str, Any]]:
    """Resolve the scena ``run`` directive to (qualified_name, AssemblyIR) pairs.

    Returns an empty list when there is nothing to lower (no run directive,
    unresolvable chorus, or chorus without assembly references) — matching the
    pre-existing pass-through semantics rather than inventing new failure
    modes for existing fixtures.
    """
    run = getattr(scena_ir, "run", None)
    chorus_name = getattr(run, "name", None)
    if not chorus_name:
        return []
    chorus_version = getattr(run, "version", None)
    chorus_key = f"{chorus_name}@{chorus_version}" if chorus_version else chorus_name
    chorus = file_ir.choruses.get(chorus_key)
    if chorus is None:
        return []

    assemblies: list[tuple[str, Any]] = []
    for ref in chorus.assemblies.values():
        assembly_key = f"{ref.name}@{ref.version}"
        assembly = file_ir.assemblies.get(assembly_key)
        if assembly is None:
            return []
        assemblies.append((assembly_key, assembly))
    return assemblies


def _collect_nodes(assemblies: list[tuple[str, Any]]) -> list[tuple[str, str, Any]]:
    """Collect (assembly_key, node_id, NodeIR) across assemblies in declaration order."""
    collected: list[tuple[str, str, Any]] = []
    seen_ids: dict[str, str] = {}
    for assembly_key, assembly in assemblies:
        graph = assembly.graph
        if getattr(graph, "edges", None):
            raise ChordIRError(
                "assembly lowering v1 supports linear node order only; "
                f"assembly '{assembly_key}' declares graph edges",
            )
        for node_id, node in assembly.nodes.items():
            stage_id = f"stage_{node_id}"
            if node_id in seen_ids:
                raise ChordIRError(
                    "assembly lowering v1 requires unique node ids across "
                    f"lowered assemblies; '{node_id}' is declared by both "
                    f"'{seen_ids[node_id]}' and '{assembly_key}'",
                )
            seen_ids[node_id] = assembly_key
            collected.append((assembly_key, node_id, node))
    return collected


# ── Node lowering (WP1) ───────────────────────────────────────────────────────


def _supported_field_error(assembly_key: str, node_id: str, field: str) -> ChordIRError:
    return ChordIRError(
        "assembly lowering v1 does not support node-level "
        f"'{field}' declarations (assembly '{assembly_key}', node '{node_id}'); "
        "refusing to lower rather than silently dropping authored intent",
    )


def _lower_node(
    assembly_key: str,
    node_id: str,
    node: Any,
    assembly: Any,
    *,
    index: int,
) -> CanonicalStage:
    for field in ("routing", "memory", "hooks", "generic_blocks", "execution"):
        payload = getattr(node, field, None)
        if payload:
            raise _supported_field_error(assembly_key, node_id, field)

    provider_id = _plain_scalar(node.providers.get("primary"))
    if not provider_id:
        raise ChordIRError(
            f"assembly node '{node_id}' (assembly '{assembly_key}') declares no "
            "primary provider; prompt-stage lowering requires one",
        )
    model_id = _plain_scalar(node.models.get("primary"))

    prompt_value = node.args.get("prompt")
    if not isinstance(prompt_value, StringIR):
        raise ChordIRError(
            f"assembly node '{node_id}' (assembly '{assembly_key}') prompt must "
            "be a literal string in lowering v1",
        )

    persona_alias = str(node.using) if node.using else None
    persona_name = _persona_name(assembly, persona_alias)

    provenance = {
        "lowering_schema": _LOWERING_SCHEMA,
        "assembly": assembly_key,
        "node": node_id,
        "provider": provider_id,
        "model": model_id,
        "persona_alias": persona_alias,
        "persona": persona_name,
        "args": {key: _value_to_plain(value) for key, value in sorted(node.args.items())},
        "providers": {key: _value_to_plain(value) for key, value in sorted(node.providers.items())},
        "models": {key: _value_to_plain(value) for key, value in sorted(node.models.items())},
    }

    config: dict[str, Any] = {
        "model_provider_id": str(provider_id),
        "prompt_template": prompt_value.value,
        "input_bindings": {},
        "structured_output_schema": {},
    }
    if model_id:
        config["model_id"] = str(model_id)

    return CanonicalStage(
        id=f"stage_{node_id}",
        name=node_id,
        type="prompt",
        config=config,
        metadata=CanonicalMetadata(values={"provenance": provenance}),
        index=index,
        origin=CanonicalOrigin(
            "expansion",
            source_name=node_id,
            path=f"assemblies.{assembly_key}.graph.{node_id}",
        ),
    )


def _persona_name(assembly: Any, alias: str | None) -> str | None:
    if not alias:
        return None
    for use in assembly.uses:
        use_alias = getattr(use, "alias", None)
        if use_alias != alias:
            continue
        for attr in ("persona", "name", "ref"):
            candidate = getattr(use, attr, None)
            if isinstance(candidate, str) and candidate:
                return candidate
        text = str(use)
        return text if "@" in text else None
    return None


def _plain_scalar(value: Any) -> str | None:
    if isinstance(value, StringIR):
        text = value.value
        return text if text else None
    if value is None:
        return None
    text = str(value)
    return text if text else None


# ── Output binding (WP3) ──────────────────────────────────────────────────────


def _node_response_binding(node_id: str) -> dict[str, Any]:
    return {
        "source": "accumulated_outputs",
        "path": f"stage_{node_id}.output_payload.text",
    }


def _lower_outputs(
    assemblies: list[tuple[str, Any]],
    memory_slots: dict[str, dict[str, Any]],
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Lower assembly ``output`` declarations into terminal output bindings.

    Returns (output_bindings, binding_evidence).  Each output value must be a
    literal or a single ``{{node.output.response}}`` reference (the ratified
    prompt-stage response shape).
    """
    output_bindings: dict[str, Any] = {}
    binding_evidence: dict[str, Any] = {}
    for assembly_key, assembly in assemblies:
        for output_key, output_value in sorted(assembly.outputs.items()):
            plain = _value_to_plain(output_value)
            if isinstance(plain, dict) and "__reference_path__" in plain:
                path = list(plain["__reference_path__"])
                if len(path) != 3 or path[1] != "output" or path[2] != "response":
                    raise ChordIRError(
                        f"assembly output '{output_key}' (assembly "
                        f"'{assembly_key}') references '{'.'.join(path)}'; "
                        "lowering v1 binds only '<node>.output.response'",
                    )
                binding: dict[str, Any] = _node_response_binding(path[0])
                binding_evidence[output_key] = {
                    "source_stage": f"stage_{path[0]}",
                    "reference": list(path),
                }
            elif isinstance(plain, str):
                binding = {"source": "literal", "value": plain}
                binding_evidence[output_key] = {"literal": plain}
            else:
                raise ChordIRError(
                    f"assembly output '{output_key}' (assembly "
                    f"'{assembly_key}') is not a lowerable value",
                )
            output_bindings[output_key] = binding

            slot = memory_slots.get(output_key)
            if slot is not None:
                write_key = f"_{output_key}_memory_write"
                output_bindings[write_key] = {
                    "source": "memory_write",
                    "scope": slot["scope"],
                    "key": output_key,
                    "value": dict(binding),
                }
                binding_evidence[output_key]["memory_write"] = {
                    "binding_key": write_key,
                    "scope": slot["scope"],
                }
    return output_bindings, binding_evidence


# ── Scena metadata seeding ────────────────────────────────────────────────────


def _declared_memory_slots(scena_ir: Any) -> dict[str, dict[str, Any]]:
    slots: dict[str, dict[str, Any]] = {}
    memory_values = getattr(getattr(scena_ir, "memory", None), "values", None) or {}
    for slot_name, slot_value in memory_values.items():
        entries = slot_value.entries if isinstance(slot_value, MapIR) else {}
        scope = "session"
        writable = True
        for key, value in entries.items():
            if key == "scope":
                scope = str(_value_to_plain(value) or scope)
            elif key == "writable":
                writable = bool(_value_to_plain(value))
        slots[slot_name] = {"scope": scope, "writable": writable}
    return slots


def _memory_scopes_metadata(slots: dict[str, dict[str, Any]]) -> dict[str, Any]:
    scopes: dict[str, Any] = {}
    for slot_name in sorted(slots.keys()):
        slot = slots[slot_name]
        scopes.setdefault(slot["scope"], {"slots": {}})
        scopes[slot["scope"]]["slots"][slot_name] = {"writable": slot["writable"]}
    return scopes


def _providers_metadata(scena_ir: Any, nodes: list[tuple[str, str, Any]]) -> dict[str, Any]:
    declared = getattr(getattr(scena_ir, "providers", None), "values", None) or {}
    if declared:
        return {key: _value_to_plain(value) for key, value in sorted(declared.items())}
    # No scena-level declaration: derive from node-level provider selections so
    # the provider allowlist stays truthful to authored intent.
    derived: dict[str, Any] = {}
    for _assembly_key, _node_id, node in nodes:
        provider_id = _plain_scalar(node.providers.get("primary"))
        if provider_id and provider_id not in derived:
            model_id = _plain_scalar(node.models.get("primary"))
            derived[provider_id] = {
                "source": "assembly_node",
                "model": model_id,
            }
    return derived


def _lowering_metadata(
    chorus_key: str,
    assemblies: list[tuple[str, Any]],
    nodes: list[tuple[str, str, Any]],
    memory_slots: dict[str, dict[str, Any]],
    binding_evidence: dict[str, Any],
) -> dict[str, Any]:
    node_stage_map: dict[str, Any] = {}
    for assembly_key, node_id, node in nodes:
        node_stage_map[node_id] = {
            "stage_id": f"stage_{node_id}",
            "assembly": assembly_key,
            "provider": _plain_scalar(node.providers.get("primary")),
            "model": _plain_scalar(node.models.get("primary")),
        }
    return {
        "schema": _LOWERING_SCHEMA,
        "chorus": chorus_key,
        "assemblies": [assembly_key for assembly_key, _ in assemblies],
        "node_stage_map": node_stage_map,
        "memory_slots": {
            name: {"scope": slot["scope"], "writable": slot["writable"]}
            for name, slot in sorted(memory_slots.items())
        },
        "output_bindings": binding_evidence,
    }


# ── Entry point ───────────────────────────────────────────────────────────────


def lower_assembly_stages(
    canonical_scena: CanonicalScena,
    file_ir: Any,
    scena_ir: Any,
    *,
    filename: str | None = None,
) -> CanonicalScena:
    """Lower the scena's declared assembly graph into canonical runtime stages.

    Returns ``canonical_scena`` unchanged when lowering does not apply (stages
    already present, no run directive, unresolvable chorus, or assemblies
    without graph nodes).  Raises ``ChordIRError`` (loud, fail-closed) when an
    assembly declares constructs lowering v1 does not support.
    """
    if canonical_scena.stages:
        return canonical_scena

    assemblies = _resolve_run_assemblies(file_ir, scena_ir)
    if not assemblies:
        return canonical_scena

    nodes = _collect_nodes(assemblies)
    if not nodes:
        return canonical_scena

    run = getattr(scena_ir, "run", None)
    chorus_name = str(getattr(run, "name", "") or "")
    chorus_version = getattr(run, "version", None)
    chorus_key = f"{chorus_name}@{chorus_version}" if chorus_version else chorus_name

    memory_slots = _declared_memory_slots(scena_ir)
    output_bindings, binding_evidence = _lower_outputs(assemblies, memory_slots)

    stages: list[CanonicalStage] = [
        CanonicalStage(
            id="stage_Start",
            name="Start",
            type="composite",
            config={"sub_stage_ids": []},
            index=0,
            origin=CanonicalOrigin(
                "expansion",
                source_name="assembly_lowering",
                path="assembly_lowering.stage_Start",
            ),
        )
    ]
    node_stages = [
        _lower_node(
            assembly_key,
            node_id,
            node,
            _assembly_by_key(assemblies, assembly_key),
            index=position,
        )
        for position, (assembly_key, node_id, node) in enumerate(nodes, start=1)
    ]
    stages.extend(node_stages)
    stages.append(
        CanonicalStage(
            id="stage_End",
            name="End",
            type="terminal",
            config={"output_bindings": output_bindings},
            index=len(stages),
            origin=CanonicalOrigin(
                "expansion",
                source_name="assembly_lowering",
                path="assembly_lowering.stage_End",
            ),
        )
    )

    transitions: list[CanonicalTransition] = []
    for position in range(len(stages) - 1):
        transitions.append(
            CanonicalTransition(
                from_=stages[position].id,
                to=stages[position + 1].id,
                type="default",
                index=position,
                origin=CanonicalOrigin(
                    "expansion",
                    source_name="assembly_lowering",
                    path=f"assembly_lowering.transition[{position}]",
                ),
            )
        )

    metadata_values = dict(canonical_scena.metadata.values) if canonical_scena.metadata else {}
    for key, value in (
        ("providers", _providers_metadata(scena_ir, nodes)),
        ("memory_scopes", _memory_scopes_metadata(memory_slots)),
        ("assembly_lowering", _lowering_metadata(chorus_key, assemblies, nodes, memory_slots, binding_evidence)),
    ):
        if key in metadata_values:
            raise ChordIRError(
                f"assembly lowering would overwrite existing scena metadata "
                f"key '{key}'; refusing to clobber authored metadata",
            )
        metadata_values[key] = value

    # Provenance carriage follows the ratified synthesis pattern
    # (_synthesize_default_stages): the canonical structure hash is preserved
    # as-is; lowering evidence is carried in metadata (AC-2/AC-8).
    return replace(
        canonical_scena,
        stages=tuple(stages),
        transitions=tuple(transitions),
        metadata=CanonicalMetadata(values=metadata_values),
    )


def _assembly_by_key(assemblies: list[tuple[str, Any]], assembly_key: str) -> Any:
    for key, assembly in assemblies:
        if key == assembly_key:
            return assembly
    raise ChordIRError(f"internal: assembly '{assembly_key}' not found during lowering")


# ── WS6-A cluster-stage lowering ─────────────────────────────────────────────


def lower_cluster_stages(
    canonical_scena: CanonicalScena,
    file_ir: Any,
    scena_ir: Any,
    *,
    filename: str | None = None,
) -> CanonicalScena:
    """Attest and carry evidence for Chord-authored cluster stages (WS6-A).

    Conservative trigger: only canonical stages whose type is ``cluster`` are
    touched; scenas without authored cluster stages are returned unchanged
    (golden byte-identity preserved). The canonicalisation chain already
    carries the authored cluster/persona invocation rows and their reserved
    carriage arguments (``__authored_cluster__`` attached by the
    effective builder's WS6-A carriage, ``__ws5a_authored_persona__`` by the
    accepted WS5-A carriage), so this pass is an attestation + evidence pass,
    not an execution-semantics transformation:

    1. Attestation (loud, fail-closed): a cluster-anchored stage must declare
       exactly one cluster-kind invocation row carrying the authored cluster
       carriage, and at least one persona-kind member row. Zero or multiple
       cluster rows, absent/invalid carriage, or a memberless cluster fail
       loudly at the L1→L2 boundary (A-G01/A-G02) instead of deferring to
       runtime dispatch.
    2. Evidence carriage: the resolved cluster identity and member targets
       are recorded in stage metadata (``cluster_lowering``) and scena-level
       metadata, following the ratified synthesis pattern (AC-2/AC-8): the
       canonical structure hash is preserved; lowering evidence lives in
       metadata only.

    No grammar or parser change; no new stage kinds; no implicit execution
    semantics are introduced.
    """
    cluster_stages = [stage for stage in canonical_scena.stages if stage.type == "cluster"]
    if not cluster_stages:
        return canonical_scena

    lowered_stages: dict[str, CanonicalStage] = {}
    scena_clusters: list[dict[str, Any]] = []
    for stage in cluster_stages:
        config = stage.config if isinstance(stage.config, Mapping) else {}
        invocations = list(config.get("invocations") or [])
        cluster_rows = [
            inv
            for inv in invocations
            if isinstance(inv, Mapping) and str(inv.get("kind") or "") == "cluster"
        ]
        member_rows = [
            inv
            for inv in invocations
            if isinstance(inv, Mapping) and str(inv.get("kind") or "") == "persona"
        ]
        if len(cluster_rows) != 1:
            raise ChordIRError(
                f"Cluster stage '{stage.name}' must declare exactly one "
                f"cluster invocation row; found {len(cluster_rows)}",
                filename=filename,
            )
        if not member_rows:
            raise ChordIRError(
                f"Cluster stage '{stage.name}' declares no persona member "
                "invocation rows; an authored cluster must execute at least "
                "one declared persona member",
                filename=filename,
            )
        cluster_row = cluster_rows[0]
        arguments = cluster_row.get("arguments")
        carriage = (
            arguments.get(AUTHORED_CLUSTER_ARGUMENT_KEY)
            if isinstance(arguments, Mapping)
            else None
        )
        if not isinstance(carriage, Mapping):
            raise ChordIRError(
                f"Cluster stage '{stage.name}' cluster invocation target "
                f"'{cluster_row.get('target')}' carries no authored cluster "
                f"carriage argument ('{AUTHORED_CLUSTER_ARGUMENT_KEY}'); "
                "authored identity is not silently replaced by a synthetic "
                "default",
                filename=filename,
            )
        cluster_name = str(carriage.get("name") or "")
        cluster_version = str(carriage.get("version") or "")
        if not cluster_name or not cluster_version:
            raise ChordIRError(
                f"Cluster stage '{stage.name}' carries an authored cluster "
                "carriage argument without non-empty string name and version",
                filename=filename,
            )

        member_targets = [str(row.get("target") or "") for row in member_rows]
        stage_evidence = {
            "lowering_schema": _WS6A_CLUSTER_LOWERING_SCHEMA,
            "stage_id": stage.id,
            "cluster": {"name": cluster_name, "version": cluster_version},
            "members": member_targets,
            "member_count": len(member_targets),
        }
        scena_clusters.append(
            {
                "stage": stage.name,
                "cluster": f"{cluster_name}@{cluster_version}",
                "member_count": len(member_targets),
            }
        )

        existing_metadata = stage.metadata
        existing_values = dict(existing_metadata.values) if existing_metadata else {}
        if "cluster_lowering" in existing_values:
            raise ChordIRError(
                f"Cluster lowering would overwrite existing stage metadata "
                f"key 'cluster_lowering' on stage '{stage.name}'; refusing "
                "to clobber authored metadata",
                filename=filename,
            )
        existing_values["cluster_lowering"] = stage_evidence
        lowered_stages[stage.id] = replace(
            stage,
            metadata=CanonicalMetadata(values=existing_values),
        )

    metadata_values = dict(canonical_scena.metadata.values) if canonical_scena.metadata else {}
    if "cluster_lowering" in metadata_values:
        raise ChordIRError(
            "Cluster lowering would overwrite existing scena metadata key "
            "'cluster_lowering'; refusing to clobber authored metadata",
            filename=filename,
        )
    metadata_values["cluster_lowering"] = {
        "lowering_schema": _WS6A_CLUSTER_LOWERING_SCHEMA,
        "clusters": scena_clusters,
    }

    stages = tuple(lowered_stages.get(stage.id, stage) for stage in canonical_scena.stages)
    return replace(
        canonical_scena,
        stages=stages,
        metadata=CanonicalMetadata(values=metadata_values),
    )
