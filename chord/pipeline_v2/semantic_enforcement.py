from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

from chord.pipeline_v2.ordering import canonical_digest
from chord.pipeline_v2.types import EffectiveScenaIRv2, ScenaIRv2


_JSON_SCALAR = (str, int, float, bool, type(None))


@dataclass(frozen=True, slots=True)
class SemanticDiagnosticV2:
    code: str
    family: str
    severity: str
    surface: str
    path: str
    message: str
    metadata: dict[str, object]


@dataclass(frozen=True, slots=True)
class SemanticEnforcementReportV2:
    diagnostics: tuple[SemanticDiagnosticV2, ...]
    grouped: dict[str, tuple[dict[str, object], ...]]
    summary: dict[str, object]


def _diag(
    *,
    code: str,
    family: str,
    severity: str,
    surface: str,
    path: str,
    message: str,
    metadata: dict[str, object] | None = None,
) -> SemanticDiagnosticV2:
    return SemanticDiagnosticV2(
        code=code,
        family=family,
        severity=severity,
        surface=surface,
        path=path,
        message=message,
        metadata=dict(sorted((metadata or {}).items())),
    )


def _is_json_like(value: object) -> bool:
    if isinstance(value, _JSON_SCALAR):
        return True
    if isinstance(value, list):
        return all(_is_json_like(item) for item in value)
    if isinstance(value, dict):
        return all(isinstance(key, str) and _is_json_like(item) for key, item in value.items())
    return False


def _keys_sorted(mapping: dict[str, object]) -> bool:
    return list(mapping.keys()) == sorted(mapping.keys())


def _reachable_stage_ids(ir_v2: ScenaIRv2) -> set[str]:
    known = {stage.id for stage in ir_v2.stages}
    entry = ir_v2.entry_stage_id
    if not entry or entry not in known:
        return set()

    stage_map = {stage.id: stage for stage in ir_v2.stages}
    visited: set[str] = set()
    stack = [entry]
    while stack:
        current = stack.pop()
        if current in visited or current not in stage_map:
            continue
        visited.add(current)
        for transition in stage_map[current].transitions:
            if transition.target_stage_id in known and transition.target_stage_id not in visited:
                stack.append(transition.target_stage_id)
    return visited


def _collect_stage_and_transition_diagnostics(ir_v2: ScenaIRv2) -> list[SemanticDiagnosticV2]:
    diagnostics: list[SemanticDiagnosticV2] = []
    known = {stage.id for stage in ir_v2.stages}
    reachable = _reachable_stage_ids(ir_v2)

    if ir_v2.entry_stage_id and ir_v2.entry_stage_id not in known:
        diagnostics.append(
            _diag(
                code="E-CSAF-TRANSITION-INVALID-TARGET",
                family="E-CSAF-TRANSITION",
                severity="error",
                surface="scena",
                path="ir_v2.entry_stage_id",
                message="Entry stage does not resolve to a known stage id",
                metadata={"entry_stage_id": ir_v2.entry_stage_id},
            )
        )

    for stage in ir_v2.stages:
        stage_path = f"ir_v2.stages[{stage.id}]"
        if stage.id not in reachable:
            diagnostics.append(
                _diag(
                    code="E-CSAF-STAGE-UNREACHABLE",
                    family="E-CSAF-STAGE",
                    severity="error",
                    surface="scena",
                    path=stage_path,
                    message="Stage is unreachable from entry stage",
                    metadata={"stage_id": stage.id},
                )
            )

        goto_count = 0
        on_error_count = 0
        when_predicates: set[str] = set()
        for idx, transition in enumerate(stage.transitions):
            transition_path = f"{stage_path}.transitions[{idx}]"
            if stage.id not in reachable:
                diagnostics.append(
                    _diag(
                        code="E-CSAF-TRANSITION-UNREACHABLE",
                        family="E-CSAF-TRANSITION",
                        severity="error",
                        surface="scena",
                        path=transition_path,
                        message="Transition is unreachable because source stage is unreachable",
                        metadata={"stage_id": stage.id},
                    )
                )

            if transition.target_stage_id not in known:
                diagnostics.append(
                    _diag(
                        code="E-CSAF-TRANSITION-INVALID-TARGET",
                        family="E-CSAF-TRANSITION",
                        severity="error",
                        surface="scena",
                        path=transition_path,
                        message="Transition target does not resolve to a known stage id",
                        metadata={"target_stage_id": transition.target_stage_id},
                    )
                )

            if transition.kind == "goto":
                goto_count += 1
            elif transition.kind == "on_error":
                on_error_count += 1
            elif transition.kind == "when":
                predicate = transition.predicate or ""
                if predicate in when_predicates:
                    diagnostics.append(
                        _diag(
                            code="E-CSAF-DET-NONDETERMINISTIC-TRANSITION",
                            family="E-CSAF-DET",
                            severity="error",
                            surface="determinism",
                            path=transition_path,
                            message="Duplicate when predicate introduces nondeterministic transition selection",
                            metadata={"predicate": predicate},
                        )
                    )
                when_predicates.add(predicate)

        if goto_count > 1:
            diagnostics.append(
                _diag(
                    code="E-CSAF-DET-NONDETERMINISTIC-TRANSITION",
                    family="E-CSAF-DET",
                    severity="error",
                    surface="determinism",
                    path=f"{stage_path}.transitions",
                    message="Multiple goto transitions in the same stage are nondeterministic",
                    metadata={"goto_count": goto_count},
                )
            )
        if on_error_count > 1:
            diagnostics.append(
                _diag(
                    code="E-CSAF-DET-NONDETERMINISTIC-TRANSITION",
                    family="E-CSAF-DET",
                    severity="error",
                    surface="determinism",
                    path=f"{stage_path}.transitions",
                    message="Multiple on_error transitions in the same stage are nondeterministic",
                    metadata={"on_error_count": on_error_count},
                )
            )

    return diagnostics


def _collect_invocation_and_argument_diagnostics(ir_v2: ScenaIRv2) -> list[SemanticDiagnosticV2]:
    diagnostics: list[SemanticDiagnosticV2] = []
    valid_kinds = {"tool", "memory"}

    for stage in ir_v2.stages:
        for idx, invocation in enumerate(stage.invocations):
            path = f"ir_v2.stages[{stage.id}].invocations[{idx}]"
            if invocation.kind not in valid_kinds:
                diagnostics.append(
                    _diag(
                        code="E-CSAF-INVOCATION-INVALID-KIND",
                        family="E-CSAF-INVOCATION",
                        severity="error",
                        surface="invocation",
                        path=path,
                        message="Invocation kind must be tool or memory",
                        metadata={"kind": invocation.kind},
                    )
                )
            if not invocation.target.strip():
                diagnostics.append(
                    _diag(
                        code="E-CSAF-INVOCATION-INVALID-SIGNATURE",
                        family="E-CSAF-INVOCATION",
                        severity="error",
                        surface="invocation",
                        path=path,
                        message="Invocation target must be non-empty",
                        metadata={},
                    )
                )
            if not isinstance(invocation.arguments, dict):
                diagnostics.append(
                    _diag(
                        code="E-CSAF-INVOCATION-INVALID-SIGNATURE",
                        family="E-CSAF-INVOCATION",
                        severity="error",
                        surface="invocation",
                        path=f"{path}.arguments",
                        message="Invocation arguments must be a map",
                        metadata={},
                    )
                )
                continue

            if not _keys_sorted(invocation.arguments):
                diagnostics.append(
                    _diag(
                        code="E-CSAF-DET-NONDETERMINISTIC-ORDER",
                        family="E-CSAF-DET",
                        severity="error",
                        surface="determinism",
                        path=f"{path}.arguments",
                        message="Invocation argument keys must be canonical-sorted",
                        metadata={"keys": list(invocation.arguments.keys())},
                    )
                )

            for key, value in invocation.arguments.items():
                if not _is_json_like(value):
                    diagnostics.append(
                        _diag(
                            code="E-CSAF-ARGUMENT-INVALID-TYPE",
                            family="E-CSAF-ARGUMENT",
                            severity="error",
                            surface="invocation",
                            path=f"{path}.arguments[{key}]",
                            message="Invocation argument value must be JSON-like deterministic data",
                            metadata={"argument": key, "value_type": type(value).__name__},
                        )
                    )

    return diagnostics


def _collect_metadata_and_block_diagnostics(ir_v2: ScenaIRv2) -> list[SemanticDiagnosticV2]:
    diagnostics: list[SemanticDiagnosticV2] = []

    if not ir_v2.metadata.schema_version.strip():
        diagnostics.append(
            _diag(
                code="E-CSAF-METADATA-INVALID",
                family="E-CSAF-METADATA",
                severity="error",
                surface="metadata",
                path="ir_v2.metadata.schema_version",
                message="metadata.schema_version must be non-empty",
                metadata={},
            )
        )

    if not isinstance(ir_v2.metadata.governance, dict) or not isinstance(ir_v2.metadata.replay, dict):
        diagnostics.append(
            _diag(
                code="E-CSAF-METADATA-INVALID",
                family="E-CSAF-METADATA",
                severity="error",
                surface="metadata",
                path="ir_v2.metadata",
                message="metadata.governance and metadata.replay must be maps",
                metadata={},
            )
        )

    for key in ("governance", "replay", "diagnostics", "extra"):
        value = getattr(ir_v2.metadata, key)
        if isinstance(value, dict) and not _keys_sorted(value):
            diagnostics.append(
                _diag(
                    code="E-CSAF-DET-NONDETERMINISTIC-ORDER",
                    family="E-CSAF-DET",
                    severity="error",
                    surface="determinism",
                    path=f"ir_v2.metadata.{key}",
                    message="Metadata map keys must be canonical-sorted",
                    metadata={"keys": list(value.keys())},
                )
            )

    extra = ir_v2.metadata.extra
    scena_surfaces = extra.get("scena_surfaces") if isinstance(extra, dict) else None
    if not isinstance(scena_surfaces, dict):
        diagnostics.append(
            _diag(
                code="E-CSAF-SCENA-BLOCK-INVALID",
                family="E-CSAF-SCENA-BLOCK",
                severity="error",
                surface="scena",
                path="ir_v2.metadata.extra.scena_surfaces",
                message="scena_surfaces must be present as a map",
                metadata={},
            )
        )
        return diagnostics

    required_blocks = {
        "resources": dict,
        "providers": dict,
        "memory": dict,
        "safety": dict,
        "ingress": dict,
        "allow": dict,
        "deny": dict,
        "registry": dict,
        "run": dict,
        "uses": dict,
        "identity": dict,
        "governance": dict,
        "compatibility": dict,
    }

    for block, expected_type in required_blocks.items():
        value = scena_surfaces.get(block)
        if not isinstance(value, expected_type):
            diagnostics.append(
                _diag(
                    code="E-CSAF-SCENA-BLOCK-INVALID",
                    family="E-CSAF-SCENA-BLOCK",
                    severity="error",
                    surface="scena",
                    path=f"ir_v2.metadata.extra.scena_surfaces.{block}",
                    message=f"{block} block must be a map",
                    metadata={"actual_type": type(value).__name__},
                )
            )

    run = scena_surfaces.get("run", {})
    run_target = run.get("target") if isinstance(run, dict) else None
    if not isinstance(run_target, str) or (run_target and "@" not in run_target):
        diagnostics.append(
            _diag(
                code="E-CSAF-RUN-BINDING-INVALID",
                family="E-CSAF-RUN-BINDING",
                severity="error",
                surface="binding",
                path="ir_v2.metadata.extra.scena_surfaces.run.target",
                message="run.target must be Name@Version",
                metadata={"run_target": run_target},
            )
        )

    if run_target and run_target != ir_v2.run_target:
        diagnostics.append(
            _diag(
                code="E-CSAF-RUN-BINDING-INVALID",
                family="E-CSAF-RUN-BINDING",
                severity="error",
                surface="binding",
                path="ir_v2.run_target",
                message="IR run_target must match scena_surfaces.run.target",
                metadata={"run_target": ir_v2.run_target, "surface_run_target": run_target},
            )
        )

    uses = scena_surfaces.get("uses")
    if isinstance(uses, dict):
        invalid_kinds = sorted(kind for kind in uses if kind not in {"persona", "cluster", "assembly"})
        if invalid_kinds:
            diagnostics.append(
                _diag(
                    code="E-CSAF-ASSEMBLY-EXPANSION-INVALID",
                    family="E-CSAF-ASSEMBLY-EXPANSION",
                    severity="error",
                    surface="binding",
                    path="ir_v2.metadata.extra.scena_surfaces.uses",
                    message="uses contains unsupported dependency kinds",
                    metadata={"invalid_kinds": invalid_kinds},
                )
            )

    governance = scena_surfaces.get("governance") if isinstance(scena_surfaces.get("governance"), dict) else {}
    compatibility = scena_surfaces.get("compatibility") if isinstance(scena_surfaces.get("compatibility"), dict) else {}
    if governance and compatibility:
        overlapping = sorted(key for key in governance if key in compatibility and governance[key] != compatibility[key])
        if overlapping:
            diagnostics.append(
                _diag(
                    code="E-CSAF-DET-NONDETERMINISTIC-MERGE",
                    family="E-CSAF-DET",
                    severity="error",
                    surface="determinism",
                    path="ir_v2.metadata.extra.scena_surfaces",
                    message="governance/compatibility overlap with conflicting values introduces nondeterministic merge semantics",
                    metadata={"keys": overlapping},
                )
            )

    allow = scena_surfaces.get("allow") if isinstance(scena_surfaces.get("allow"), dict) else {}
    deny = scena_surfaces.get("deny") if isinstance(scena_surfaces.get("deny"), dict) else {}
    conflicts: list[str] = []
    for kind in sorted(set(allow).intersection(deny)):
        allow_value = allow[kind]
        deny_value = deny[kind]
        allow_set = set(allow_value) if isinstance(allow_value, list) else {allow_value}
        deny_set = set(deny_value) if isinstance(deny_value, list) else {deny_value}
        if allow_set.intersection(deny_set):
            conflicts.append(kind)
    if conflicts:
        diagnostics.append(
            _diag(
                code="E-CSAF-DIST-SAFETY-CONFLICT",
                family="E-CSAF-DIST",
                severity="error",
                surface="distributed",
                path="ir_v2.metadata.extra.scena_surfaces.allow_deny",
                message="allow/deny artifact surfaces conflict for one or more kinds",
                metadata={"kinds": conflicts},
            )
        )

    ingress = scena_surfaces.get("ingress") if isinstance(scena_surfaces.get("ingress"), dict) else {}
    for entry_name, fields in sorted(ingress.items()):
        if not isinstance(fields, dict):
            diagnostics.append(
                _diag(
                    code="E-CSAF-DIST-INGRESS-SAFETY",
                    family="E-CSAF-DIST",
                    severity="error",
                    surface="distributed",
                    path=f"ir_v2.metadata.extra.scena_surfaces.ingress[{entry_name}]",
                    message="ingress entries must be maps",
                    metadata={"actual_type": type(fields).__name__},
                )
            )
            continue
        for field_name, field_value in sorted(fields.items()):
            if not isinstance(field_value, _JSON_SCALAR):
                diagnostics.append(
                    _diag(
                        code="E-CSAF-DIST-INGRESS-SAFETY",
                        family="E-CSAF-DIST",
                        severity="error",
                        surface="distributed",
                        path=f"ir_v2.metadata.extra.scena_surfaces.ingress[{entry_name}][{field_name}]",
                        message="ingress fields must be scalar deterministic values",
                        metadata={"value_type": type(field_value).__name__},
                    )
                )

    return diagnostics


def _collect_determinism_diagnostics(ir_v2: ScenaIRv2) -> list[SemanticDiagnosticV2]:
    diagnostics: list[SemanticDiagnosticV2] = []

    expected_stage_order = sorted(ir_v2.stages, key=lambda stage: (stage.source_order, stage.name, stage.id))
    if list(ir_v2.stages) != expected_stage_order:
        diagnostics.append(
            _diag(
                code="E-CSAF-DET-NONDETERMINISTIC-ORDER",
                family="E-CSAF-DET",
                severity="error",
                surface="determinism",
                path="ir_v2.stages",
                message="IR stage order must be canonical by source_order/name/id",
                metadata={"stage_order": [stage.id for stage in ir_v2.stages]},
            )
        )

    for stage in ir_v2.stages:
        expected_invocations = sorted(stage.invocations, key=lambda item: (item.source_order, item.kind, item.target))
        if list(stage.invocations) != expected_invocations:
            diagnostics.append(
                _diag(
                    code="E-CSAF-DET-NONDETERMINISTIC-ORDER",
                    family="E-CSAF-DET",
                    severity="error",
                    surface="determinism",
                    path=f"ir_v2.stages[{stage.id}].invocations",
                    message="Stage invocations must be canonical-ordered",
                    metadata={},
                )
            )

        expected_transitions = sorted(stage.transitions, key=lambda item: (item.source_order, item.target_stage_id))
        if list(stage.transitions) != expected_transitions:
            diagnostics.append(
                _diag(
                    code="E-CSAF-DET-NONDETERMINISTIC-ORDER",
                    family="E-CSAF-DET",
                    severity="error",
                    surface="determinism",
                    path=f"ir_v2.stages[{stage.id}].transitions",
                    message="Stage transitions must be canonical-ordered",
                    metadata={},
                )
            )

    providers = ir_v2.capability.provider_candidates
    if tuple(sorted(set(providers))) != providers:
        diagnostics.append(
            _diag(
                code="E-CSAF-DET-NONDETERMINISTIC-CAP-ROUTING",
                family="E-CSAF-DET",
                severity="error",
                surface="determinism",
                path="ir_v2.capability.provider_candidates",
                message="provider_candidates must be unique and canonical-sorted",
                metadata={"provider_candidates": list(providers)},
            )
        )

    lineage_vector = ir_v2.distributed.vector
    if tuple(sorted(set(lineage_vector))) != lineage_vector:
        diagnostics.append(
            _diag(
                code="E-CSAF-DET-NONDETERMINISTIC-LINEAGE",
                family="E-CSAF-DET",
                severity="error",
                surface="determinism",
                path="ir_v2.distributed.vector",
                message="distributed lineage vector must be unique and canonical-sorted",
                metadata={"vector": list(lineage_vector)},
            )
        )

    return diagnostics


def _collect_persona_and_capability_diagnostics(ir_v2: ScenaIRv2) -> list[SemanticDiagnosticV2]:
    diagnostics: list[SemanticDiagnosticV2] = []

    if not ir_v2.persona.persona_id.strip() or not ir_v2.persona.policy_version.strip() or not ir_v2.persona.scope.strip():
        diagnostics.append(
            _diag(
                code="E-CSAF-PERSONA-INVALID",
                family="E-CSAF-PERSONA",
                severity="error",
                surface="persona",
                path="ir_v2.persona",
                message="persona_id, policy_version, and scope are required",
                metadata={
                    "persona_id": ir_v2.persona.persona_id,
                    "policy_version": ir_v2.persona.policy_version,
                    "scope": ir_v2.persona.scope,
                },
            )
        )

    has_invocations = any(stage.invocations for stage in ir_v2.stages)
    if has_invocations and not ir_v2.capability.capability_id.strip():
        diagnostics.append(
            _diag(
                code="E-CSAF-CAPABILITY-INVALID",
                family="E-CSAF-CAPABILITY",
                severity="error",
                surface="capability",
                path="ir_v2.capability.capability_id",
                message="capability_id is required for invocation-bearing scena graphs",
                metadata={},
            )
        )

    if has_invocations and not ir_v2.capability.provider_candidates:
        diagnostics.append(
            _diag(
                code="E-CSAF-CAPABILITY-INVALID",
                family="E-CSAF-CAPABILITY",
                severity="error",
                surface="capability",
                path="ir_v2.capability.provider_candidates",
                message="provider_candidates are required for invocation-bearing scena graphs",
                metadata={},
            )
        )

    persona_surfaces = ir_v2.metadata.extra.get("persona_surfaces") if isinstance(ir_v2.metadata.extra, dict) else None
    aliases_in_scope: list[str] = []
    if isinstance(persona_surfaces, dict):
        aliases = persona_surfaces.get("aliases_in_scope")
        if isinstance(aliases, list):
            aliases_in_scope = [str(item) for item in aliases]
            if aliases_in_scope != sorted(set(aliases_in_scope)):
                diagnostics.append(
                    _diag(
                        code="E-CSAF-DET-NONDETERMINISTIC-ORDER",
                        family="E-CSAF-DET",
                        severity="error",
                        surface="determinism",
                        path="ir_v2.metadata.extra.persona_surfaces.aliases_in_scope",
                        message="aliases_in_scope must be unique and canonical-sorted",
                        metadata={"aliases": aliases_in_scope},
                    )
                )

    return diagnostics


def _collect_distributed_diagnostics(ir_v2: ScenaIRv2, effective_ir_v2: EffectiveScenaIRv2) -> list[SemanticDiagnosticV2]:
    diagnostics: list[SemanticDiagnosticV2] = []

    required_fields = {
        "partition_key": ir_v2.distributed.partition_key,
        "lease_key": ir_v2.distributed.lease_key,
        "commit_key": ir_v2.distributed.commit_key,
        "reconcile_key": ir_v2.distributed.reconcile_key,
        "replay_collector": ir_v2.distributed.replay_collector,
    }
    missing = [name for name, value in required_fields.items() if not str(value).strip()]
    if missing:
        diagnostics.append(
            _diag(
                code="E-CSAF-DIST-METADATA-INVALID",
                family="E-CSAF-DIST",
                severity="error",
                surface="distributed",
                path="ir_v2.distributed",
                message="distributed metadata keys must be complete",
                metadata={"missing": missing},
            )
        )

    ir_stage_ids = {stage.id for stage in ir_v2.stages}
    effective_stage_ids = {stage.id for stage in effective_ir_v2.stages}
    if ir_stage_ids != effective_stage_ids:
        diagnostics.append(
            _diag(
                code="E-CSAF-DIST-CROSSNODE-INVALID",
                family="E-CSAF-DIST",
                severity="error",
                surface="distributed",
                path="effective_ir_v2.stages",
                message="EffectiveIR stage ids must preserve IR v2 stage ids",
                metadata={
                    "ir_stage_ids": sorted(ir_stage_ids),
                    "effective_stage_ids": sorted(effective_stage_ids),
                },
            )
        )

    if ir_v2.run_target != effective_ir_v2.run_target:
        diagnostics.append(
            _diag(
                code="E-CSAF-DIST-CROSSNODE-INVALID",
                family="E-CSAF-DIST",
                severity="error",
                surface="distributed",
                path="effective_ir_v2.run_target",
                message="EffectiveIR run_target must preserve IR v2 run_target",
                metadata={"ir_run_target": ir_v2.run_target, "effective_run_target": effective_ir_v2.run_target},
            )
        )

    return diagnostics


def enforce_semantic_safety(
    ir_v2: ScenaIRv2,
    effective_ir_v2: EffectiveScenaIRv2,
) -> SemanticEnforcementReportV2:
    diagnostics = []
    diagnostics.extend(_collect_stage_and_transition_diagnostics(ir_v2))
    diagnostics.extend(_collect_invocation_and_argument_diagnostics(ir_v2))
    diagnostics.extend(_collect_metadata_and_block_diagnostics(ir_v2))
    diagnostics.extend(_collect_determinism_diagnostics(ir_v2))
    diagnostics.extend(_collect_persona_and_capability_diagnostics(ir_v2))
    diagnostics.extend(_collect_distributed_diagnostics(ir_v2, effective_ir_v2))

    diagnostics_sorted = tuple(
        sorted(
            diagnostics,
            key=lambda item: (
                item.severity,
                item.family,
                item.code,
                item.surface,
                item.path,
                item.message,
                canonical_digest(item.metadata),
            ),
        )
    )

    grouped: dict[str, tuple[dict[str, object], ...]] = {}
    for family in sorted({item.family for item in diagnostics_sorted}):
        family_items = [
            {
                "code": item.code,
                "severity": item.severity,
                "surface": item.surface,
                "path": item.path,
                "message": item.message,
                "metadata": dict(item.metadata),
            }
            for item in diagnostics_sorted
            if item.family == family
        ]
        grouped[family] = tuple(family_items)

    summary = {
        "total": len(diagnostics_sorted),
        "families": sorted(grouped.keys()),
        "error_count": sum(1 for item in diagnostics_sorted if item.severity == "error"),
        "digest": canonical_digest([asdict(item) for item in diagnostics_sorted]),
    }

    return SemanticEnforcementReportV2(
        diagnostics=diagnostics_sorted,
        grouped=grouped,
        summary=summary,
    )
