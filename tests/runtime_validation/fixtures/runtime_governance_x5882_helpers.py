from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timezone
import json
import uuid

from chord.ir.effective_builder import GovernanceDiagnostic
from chord.ir.types import GovernanceEnvelopeIR
from chorais.runtime.admissibility import (
    CeilingEvaluationEngine,
    OperationalError,
    ProviderCapabilityEnvelope,
    ProviderCapabilityEvaluationEngine,
    RuntimeAdmissibilityEngine,
    RuntimeAuditMetadata,
    RuntimeCeilings,
    RuntimeContext,
    RuntimeFailure,
    RuntimeGovernanceEnvelope,
    RuntimeIdentityEnvelope,
    RuntimeStasisEvent,
    ScenaRuntimeOverrides,
    OperatorRuntimeOverrides,
    WorkspaceRuntimeDefaults,
)
from tests.runtime.fixtures_x58 import canonical_runtime_governance_fixtures as fx


def deterministic_uuid(seed: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_URL, seed))


def deterministic_timestamp(offset_seconds: int = 0) -> datetime:
    return datetime(2026, 4, 11, 9, 0, 0 + offset_seconds, tzinfo=timezone.utc)


def governance_from_effective_ir(effective_ir: dict[str, object]) -> GovernanceEnvelopeIR:
    gov = dict(effective_ir.get("governance", {}))
    return GovernanceEnvelopeIR(
        posture_ref=gov.get("posture_ref"),
        profiles=list(gov.get("profiles", [])),
        identity=dict(gov.get("identity", {})),
        governance=dict(gov.get("governance", {})),
        compatibility=dict(gov.get("compatibility", {})),
        behavioral=dict(gov.get("behavioral", {})),
        lifecycle=dict(gov.get("lifecycle", {})),
        forensics=dict(gov.get("forensics", {})),
        ethics=dict(gov.get("ethics", {})),
        metadata=dict(gov.get("metadata", {})),
    )


def rge_from_fixture(row: dict[str, object]) -> RuntimeGovernanceEnvelope:
    data = dict(row["rge"])
    ceilings_data = dict(data["ceilings"])
    provider_data = dict(data["provider_capabilities"])
    ceilings = RuntimeCeilings(**ceilings_data)
    provider = ProviderCapabilityEnvelope(
        allowed_providers=tuple(provider_data.get("allowed_providers", [])),
        allowed_model_families=tuple(provider_data.get("allowed_model_families", [])),
        allowed_model_versions=tuple(provider_data.get("allowed_model_versions", [])),
        allowed_tool_classes=tuple(provider_data.get("allowed_tool_classes", [])),
        allowed_tool_capabilities=tuple(provider_data.get("allowed_tool_capabilities", [])),
        allowed_memory_types=tuple(provider_data.get("allowed_memory_types", [])),
        allowed_embedding_providers=tuple(provider_data.get("allowed_embedding_providers", [])),
        allowed_external_api_classes=tuple(provider_data.get("allowed_external_api_classes", [])),
        allowed_plugin_compatibility_classes=tuple(
            provider_data.get("allowed_plugin_compatibility_classes", [])
        ),
    )
    defaults = WorkspaceRuntimeDefaults(
        ceilings=ceilings,
        provider_capabilities=provider,
        allow_unsafe_operations=False,
        require_audit_logging=True,
    )
    return RuntimeGovernanceEnvelope(
        runtime_version=str(data.get("runtime_version", "X.5.8.8.2")),
        ceilings=ceilings,
        provider_capabilities=provider,
        workspace_defaults=defaults,
        scena_overrides=ScenaRuntimeOverrides(),
        operator_overrides=OperatorRuntimeOverrides(),
        audit=RuntimeAuditMetadata(
            created_at=deterministic_timestamp(0),
            created_by="user.alex",
            policy_source="workspace.core",
            override_history=("workspace_default",),
        ),
    )


def context_from_fixture(row: dict[str, object]) -> RuntimeContext:
    data = dict(row["runtime_context"])
    return RuntimeContext(
        recursion_depth=int(data.get("recursion_depth", 0)),
        persona_hop_count=int(data.get("persona_hop_count", 0)),
        cluster_fanout=int(data.get("cluster_fanout", 0)),
        assembly_depth=int(data.get("assembly_depth", 0)),
        concurrent_assemblies=int(data.get("concurrent_assemblies", 0)),
        parallel_choruses=int(data.get("parallel_choruses", 0)),
        active_task_count=int(data.get("active_task_count", 0)),
        spawned_persona_count=int(data.get("spawned_persona_count", 0)),
        spawned_cluster_count=int(data.get("spawned_cluster_count", 0)),
        selected_provider=data.get("selected_provider"),
        selected_model_family=data.get("selected_model_family"),
        selected_model_version=data.get("selected_model_version"),
        selected_tool_classes=tuple(data.get("selected_tool_classes", [])),
        selected_tool_capabilities=tuple(data.get("selected_tool_capabilities", [])),
        selected_memory_type=data.get("selected_memory_type"),
        selected_embedding_provider=data.get("selected_embedding_provider"),
        selected_external_api_class=data.get("selected_external_api_class"),
        selected_plugin_compatibility_class=data.get("selected_plugin_compatibility_class"),
        owner_identity_active=bool(data.get("owner_identity_active", True)),
        effective_execution_identity_active=bool(data.get("effective_execution_identity_active", True)),
        permissions_epoch=int(data.get("permissions_epoch", 0)),
        workspace_governance_epoch=int(data.get("workspace_governance_epoch", 0)),
        provider_capability_epoch=int(data.get("provider_capability_epoch", 0)),
        scena_override_epoch=int(data.get("scena_override_epoch", 0)),
        retry_count=int(data.get("retry_count", 0)),
        max_retries=int(data.get("max_retries", 3)),
    )


def identity_from_fixture(row: dict[str, object], case_seed: str) -> RuntimeIdentityEnvelope:
    data = dict(row["identity"])
    started = datetime.fromisoformat(str(data["timestamp_started"]))
    return RuntimeIdentityEnvelope(
        execution_id=deterministic_uuid(f"x5882:{case_seed}:exec"),
        scena_id=str(data["scena_id"]),
        workspace_id=str(data["workspace_id"]),
        initiator_identity=str(data["initiator_identity"]),
        owner_identity=str(data["owner_identity"]),
        effective_execution_identity=str(data["effective_execution_identity"]),
        operator_id=data.get("operator_id"),
        persona_id=data.get("persona_id"),
        cluster_id=data.get("cluster_id"),
        assembly_id=data.get("assembly_id"),
        chorus_id=data.get("chorus_id"),
        timestamp_started=started,
    )


def diagnostics_from_fixture(rows: list[dict[str, object]]) -> list[GovernanceDiagnostic]:
    diagnostics: list[GovernanceDiagnostic] = []
    for row in rows:
        source = dict(row.get("source", {}))
        entity = dict(row.get("entity", {}))
        governance = dict(row.get("governance", {}))
        diagnostics.append(
            GovernanceDiagnostic(
                code=str(row["code"]),
                message=str(row["message"]),
                stage=str(row["stage"]),
                entity_kind=str(entity.get("kind", "execution")),
                entity_name_version=str(entity.get("name_version", "<runtime>")),
                source_file=str(source.get("file", "<runtime>")),
                source_span=str(source.get("span", "<runtime>")),
                profiles=tuple(governance.get("profiles", [])),
                posture_ref=governance.get("posture_ref"),
                details=dict(row.get("details", {})),
            )
        )
    return diagnostics


def normalize_diagnostic(diag: GovernanceDiagnostic) -> dict[str, object]:
    return {
        "code": diag.code,
        "stage": diag.stage,
        "details": json.loads(json.dumps(diag.details, sort_keys=True, default=str)),
    }


def normalize_events(events: tuple | list) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for event in events:
        rows.append(
            {
                "event_type": event.event_type,
                "details": json.loads(json.dumps(event.details, sort_keys=True, default=str)),
            }
        )
    return rows


def normalize_admissibility(engine: RuntimeAdmissibilityEngine, result: object) -> dict[str, object]:
    reasons = sorted((normalize_diagnostic(diag) for diag in result.reasons), key=lambda row: row["code"])
    events = []
    if engine.last_audit_record is not None:
        events = normalize_events(engine.last_audit_record.events)
    overlay = {
        "admissibility_decision": None,
        "diagnostics": [],
    }
    if engine.last_trace_overlay is not None:
        overlay = {
            "admissibility_decision": engine.last_trace_overlay.admissibility_decision,
            "diagnostics": sorted(
                [normalize_diagnostic(diag) for diag in engine.last_trace_overlay.diagnostics],
                key=lambda row: row["code"],
            ),
        }
    outcome = "success" if result.allowed else "aborted"
    if any(event["event_type"] == "runtime_stasis_event" for event in events):
        outcome = "stasis"
    return {
        "allowed": result.allowed,
        "reasons": reasons,
        "event_types": [row["event_type"] for row in events],
        "events": events,
        "trace_overlay": overlay,
        "final_outcome": outcome,
    }


def deterministic_retry_backoff_sequence(max_retries: int) -> list[int]:
    engine = RuntimeAdmissibilityEngine().failure_engine
    return [engine.compute_backoff_seconds(idx) for idx in range(max_retries + 1)]


def deterministic_provider_selection_snapshot(row: dict[str, object]) -> dict[str, object]:
    effective = governance_from_effective_ir(dict(row["effective_ir"]))
    rge = rge_from_fixture(row)
    context = context_from_fixture(row)
    context = replace(
        context,
        selected_provider=None,
        selected_model_family=None,
        selected_model_version=None,
        selected_memory_type=None,
        selected_embedding_provider=None,
        selected_external_api_class=None,
        selected_plugin_compatibility_class=None,
        selected_tool_capabilities=(),
    )
    engine = ProviderCapabilityEvaluationEngine()
    diagnostics = engine.evaluate_provider_capabilities(effective, rge, context)
    return {
        "selection": {
            "provider": context.selected_provider,
            "model_family": context.selected_model_family,
            "model_version": context.selected_model_version,
            "memory_type": context.selected_memory_type,
            "embedding_provider": context.selected_embedding_provider,
            "external_api_class": context.selected_external_api_class,
            "plugin_compatibility_class": context.selected_plugin_compatibility_class,
            "tool_capabilities": list(context.selected_tool_capabilities),
        },
        "diagnostics": sorted(diag.code for diag in diagnostics),
        "events": [row["event_type"] for row in normalize_events(engine.events)],
    }


def run_admissibility_case(row: dict[str, object], *, case_seed: str) -> dict[str, object]:
    effective = governance_from_effective_ir(dict(row["effective_ir"]))
    rge = rge_from_fixture(row)
    context = context_from_fixture(row)
    identity = identity_from_fixture(row, case_seed)
    engine = RuntimeAdmissibilityEngine()
    result = engine.evaluate_admissibility(effective, rge, context, identity=identity)
    return normalize_admissibility(engine, result)


def run_restart_case(row: dict[str, object], *, case_seed: str) -> dict[str, object]:
    effective = governance_from_effective_ir(dict(row["effective_ir"]))
    rge = rge_from_fixture(row)
    context = context_from_fixture(row)
    identity = identity_from_fixture(row, case_seed)
    engine = RuntimeAdmissibilityEngine()
    result = engine.restart_from_stasis(
        effective_ir_governance=effective,
        rge=rge,
        runtime_context=context,
        identity=identity,
        previous_permissions_epoch=1,
        previous_workspace_governance_epoch=1,
        previous_provider_capability_epoch=1,
        previous_scena_override_epoch=1,
    )
    return normalize_admissibility(engine, result)


def run_lowering_case(row: dict[str, object], *, case_seed: str, force_violation: bool) -> dict[str, object]:
    effective = governance_from_effective_ir(dict(row["effective_ir"]))
    base = rge_from_fixture(row)
    lowered = base
    if force_violation:
        lowered = RuntimeGovernanceEnvelope(
            runtime_version=base.runtime_version,
            ceilings=replace(base.ceilings, max_recursion_depth=0),
            provider_capabilities=base.provider_capabilities,
            workspace_defaults=base.workspace_defaults,
            scena_overrides=base.scena_overrides,
            operator_overrides=base.operator_overrides,
            audit=base.audit,
        )
    context = context_from_fixture(row)
    identity = identity_from_fixture(row, case_seed)
    engine = RuntimeAdmissibilityEngine()
    result = engine.evaluate_scena_lowering(
        effective_ir_governance=effective,
        previous_rge=base,
        lowered_rge=lowered,
        runtime_context=context,
        identity=identity,
    )
    return normalize_admissibility(engine, result)


def classify_failure_case(row: dict[str, object]) -> dict[str, object]:
    context = context_from_fixture(row)
    diagnostics = diagnostics_from_fixture(list(row.get("diagnostics", [])))
    source_code = diagnostics[0].code if diagnostics else None
    outcome = RuntimeAdmissibilityEngine().failure_engine.classify_outcome(
        diagnostics=diagnostics,
        runtime_context=context,
    )
    payload: dict[str, object] = {
        "source_code": source_code,
        "kind": type(outcome).__name__ if outcome is not None else None,
        "code": None,
        "fatal": None,
        "retryable": None,
        "backoff_seconds": None,
        "reason": None,
    }
    if isinstance(outcome, RuntimeFailure):
        payload["code"] = outcome.code
        payload["fatal"] = outcome.fatal
    elif isinstance(outcome, OperationalError):
        payload["code"] = outcome.code
        payload["retryable"] = outcome.retryable
        payload["backoff_seconds"] = outcome.backoff_seconds
    elif isinstance(outcome, RuntimeStasisEvent):
        payload["reason"] = outcome.reason
        payload["backoff_seconds"] = outcome.backoff_seconds
    return payload


def build_execution_driven_matrix() -> dict[str, object]:
    matrix: dict[str, object] = {
        "identity": {},
        "restartability": {},
        "provider_capabilities": {},
        "runtime_ceilings": {},
        "runtime_admissibility": {},
        "operational_failures": {},
        "governance_failures": {},
        "stasis": {},
        "scena_lowering": {},
        "audit_trace": {},
        "determinism_helpers": {
            "retry_backoff": deterministic_retry_backoff_sequence(3),
        },
    }

    for row in fx.identity_fixtures():
        matrix["identity"][row["id"]] = run_admissibility_case(row, case_seed=f"identity:{row['id']}")

    for row in fx.restartability_fixtures():
        matrix["restartability"][row["id"]] = run_restart_case(row, case_seed=f"restart:{row['id']}")

    for row in fx.provider_capability_fixtures():
        matrix["provider_capabilities"][row["id"]] = run_admissibility_case(
            row,
            case_seed=f"provider:{row['id']}",
        )

    for row in fx.recursion_concurrency_ceiling_fixtures():
        matrix["runtime_ceilings"][row["id"]] = run_admissibility_case(
            row,
            case_seed=f"ceil:{row['id']}",
        )

    for row in fx.runtime_admissibility_fixtures():
        matrix["runtime_admissibility"][row["id"]] = run_admissibility_case(
            row,
            case_seed=f"admissibility:{row['id']}",
        )

    for row in fx.operational_failure_fixtures():
        matrix["operational_failures"][row["id"]] = classify_failure_case(row)

    for row in fx.governance_failure_fixtures():
        matrix["governance_failures"][row["id"]] = classify_failure_case(row)

    for row in fx.stasis_fixtures():
        matrix["stasis"][row["id"]] = classify_failure_case(row)

    baseline = fx.runtime_admissibility_fixtures()[0]
    matrix["scena_lowering"]["lowering_success"] = run_lowering_case(
        baseline,
        case_seed="lowering:success",
        force_violation=False,
    )
    matrix["scena_lowering"]["lowering_violation"] = run_lowering_case(
        baseline,
        case_seed="lowering:violation",
        force_violation=True,
    )

    matrix["audit_trace"]["scena_start"] = run_admissibility_case(
        baseline,
        case_seed="audit:start",
    )
    matrix["audit_trace"]["scena_stasis"] = run_admissibility_case(
        {
            **baseline,
            "runtime_context": {
                **baseline["runtime_context"],
                "retry_count": 1,
            },
        },
        case_seed="audit:stasis",
    )
    matrix["audit_trace"]["scena_restart"] = run_restart_case(
        fx.restartability_fixtures()[0],
        case_seed="audit:restart",
    )
    matrix["audit_trace"]["scena_lowering"] = matrix["scena_lowering"]["lowering_violation"]
    matrix["audit_trace"]["scena_failure"] = run_admissibility_case(
        fx.provider_capability_fixtures()[1],
        case_seed="audit:failure",
    )
    matrix["audit_trace"]["scena_success"] = run_admissibility_case(
        baseline,
        case_seed="audit:success",
    )

    provider_seed_row = fx.provider_capability_fixtures()[0]
    matrix["determinism_helpers"]["provider_selection"] = deterministic_provider_selection_snapshot(
        provider_seed_row
    )

    return matrix
