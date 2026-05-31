from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timezone
from typing import Any

from chord.ir.effective_builder import GovernanceDiagnostic
from chord.ir.types import GovernanceEnvelopeIR
from chorais.runtime.admissibility import (
    CeilingEvaluationEngine,
    ProviderCapabilityEnvelope,
    ProviderCapabilityEvaluationEngine,
    RuntimeAdmissibilityEngine,
    RuntimeAuditMetadata,
    RuntimeCeilings,
    RuntimeContext,
    RuntimeGovernanceEnvelope,
    RuntimeIdentityEnvelope,
    ScenaRuntimeOverrides,
    OperatorRuntimeOverrides,
    WorkspaceRuntimeDefaults,
)


def base_effective_ir(*, posture_ref: str = "strict@1.0") -> GovernanceEnvelopeIR:
    return GovernanceEnvelopeIR(
        posture_ref=posture_ref,
        profiles=["base@1.0", "regulated@1.0"],
        identity={"owner": "platform"},
        governance={"risk_class": "high", "auditability": "full"},
        compatibility={
            "provider_tier": "enterprise",
            "required_tool_capabilities": ["file_access", "network_access"],
        },
    )


def base_provider_capabilities() -> ProviderCapabilityEnvelope:
    return ProviderCapabilityEnvelope(
        allowed_providers=("provider.alpha", "provider.beta"),
        allowed_model_families=("gpt-4", "gpt-5"),
        allowed_model_versions=("gpt-4.2", "gpt-5.3"),
        allowed_tool_classes=("filesystem", "network", "memory"),
        allowed_tool_capabilities=("file_access", "network_access", "read_memory"),
        allowed_memory_types=("kv", "vector"),
        allowed_embedding_providers=("embed.alpha",),
        allowed_external_api_classes=("billing", "search"),
        allowed_plugin_compatibility_classes=("plugin.v1",),
    )


def base_rge(*, allow_unsafe_operations: bool = False, require_audit_logging: bool = True) -> RuntimeGovernanceEnvelope:
    ceilings = RuntimeCeilings(
        max_recursion_depth=10,
        max_persona_hops=6,
        max_cluster_fanout=12,
        max_assembly_depth=6,
        max_chorus_concurrency=6,
        max_scena_parallelism=4,
        max_active_tasks=64,
        max_spawned_personas=24,
        max_spawned_clusters=12,
    )
    provider = base_provider_capabilities()
    defaults = WorkspaceRuntimeDefaults(
        ceilings=ceilings,
        provider_capabilities=provider,
        allow_unsafe_operations=allow_unsafe_operations,
        require_audit_logging=require_audit_logging,
    )
    return RuntimeGovernanceEnvelope(
        runtime_version="X.5.8.8",
        ceilings=ceilings,
        provider_capabilities=provider,
        workspace_defaults=defaults,
        scena_overrides=ScenaRuntimeOverrides(),
        operator_overrides=OperatorRuntimeOverrides(),
        audit=RuntimeAuditMetadata(
            created_at=datetime(2026, 4, 11, 12, 0, 0, tzinfo=timezone.utc),
            created_by="user.alex",
            policy_source="workspace.core",
            override_history=("workspace_default",),
        ),
    )


def base_context() -> RuntimeContext:
    return RuntimeContext(
        recursion_depth=1,
        persona_hop_count=1,
        cluster_fanout=1,
        assembly_depth=1,
        concurrent_assemblies=1,
        parallel_choruses=1,
        active_task_count=2,
        spawned_persona_count=1,
        spawned_cluster_count=1,
        selected_provider="provider.alpha",
        selected_model_family="gpt-5",
        selected_model_version="gpt-5.3",
        selected_tool_classes=("filesystem",),
        selected_tool_capabilities=("file_access", "network_access"),
        selected_memory_type="kv",
        selected_embedding_provider="embed.alpha",
        selected_external_api_class="search",
        selected_plugin_compatibility_class="plugin.v1",
        owner_identity_active=True,
        effective_execution_identity_active=True,
        permissions_epoch=1,
        workspace_governance_epoch=1,
        provider_capability_epoch=1,
        scena_override_epoch=1,
        retry_count=0,
        max_retries=3,
    )


def fixed_identity() -> RuntimeIdentityEnvelope:
    return RuntimeIdentityEnvelope(
        execution_id="exec:runtime:x588",
        scena_id="ScenaMain@1.0",
        workspace_id="workspace.core",
        initiator_identity="user.alex",
        owner_identity="user.alex",
        effective_execution_identity="svc.runtime.main",
        operator_id="user.alex",
        persona_id="PersonaMain@1.0",
        cluster_id="ClusterMain@1.0",
        assembly_id="AssemblyMain@1.0",
        chorus_id="ChorusMain@1.0",
        timestamp_started=datetime(2026, 4, 11, 9, 0, 0, tzinfo=timezone.utc),
    )


def summarize_admissibility(result: Any, engine: RuntimeAdmissibilityEngine) -> dict[str, object]:
    reason_codes = sorted(reason.code for reason in result.reasons)
    reason_stages = sorted({reason.stage for reason in result.reasons})
    event_types = []
    if engine.last_audit_record is not None:
        event_types = [event.event_type for event in engine.last_audit_record.events]
    overlay_codes: list[str] = []
    overlay_decision = None
    if engine.last_trace_overlay is not None:
        overlay_decision = engine.last_trace_overlay.admissibility_decision
        overlay_codes = sorted(diag.code for diag in engine.last_trace_overlay.diagnostics)
    return {
        "allowed": result.allowed,
        "reason_codes": reason_codes,
        "reason_stages": reason_stages,
        "event_types": event_types,
        "trace_decision": overlay_decision,
        "trace_codes": overlay_codes,
    }


def summarize_diagnostics(diagnostics: list[GovernanceDiagnostic]) -> dict[str, object]:
    return {
        "codes": sorted(diag.code for diag in diagnostics),
        "stages": sorted({diag.stage for diag in diagnostics}),
    }


def evaluate_engine_matrix() -> dict[str, object]:
    effective = base_effective_ir()
    rge = base_rge()
    context = base_context()

    base_engine = RuntimeAdmissibilityEngine()
    base_result = base_engine.evaluate_admissibility(effective, rge, context, identity=fixed_identity())

    posture_engine = RuntimeAdmissibilityEngine()
    posture_result = posture_engine.evaluate_admissibility(
        base_effective_ir(posture_ref="strict@1.0"),
        base_rge(require_audit_logging=False),
        context,
        identity=fixed_identity(),
    )

    compat_engine = RuntimeAdmissibilityEngine()
    compat_effective = base_effective_ir()
    compat_effective.compatibility["required_tool_capabilities"] = ["file_access", "shell_exec"]
    compat_result = compat_engine.evaluate_admissibility(
        compat_effective,
        rge,
        context,
        identity=fixed_identity(),
    )

    ceiling_engine = CeilingEvaluationEngine()
    ceiling_context = replace(base_context(), recursion_depth=99)
    ceiling_diags = ceiling_engine.evaluate_ceilings(effective, rge, ceiling_context)

    provider_engine = ProviderCapabilityEvaluationEngine()
    provider_context = replace(base_context(), selected_provider="provider.unsafe")
    provider_diags = provider_engine.evaluate_provider_capabilities(effective, rge, provider_context)

    restart_engine = RuntimeAdmissibilityEngine()
    restart_context = base_context()
    restart_context.permissions_epoch = 2
    restart_context.selected_provider = "provider.unsafe"
    restart_result = restart_engine.restart_from_stasis(
        effective_ir_governance=effective,
        rge=rge,
        runtime_context=restart_context,
        identity=fixed_identity(),
        previous_permissions_epoch=1,
        previous_workspace_governance_epoch=1,
        previous_provider_capability_epoch=1,
        previous_scena_override_epoch=1,
    )

    lowering_engine = RuntimeAdmissibilityEngine()
    lowered = base_rge()
    lowered = RuntimeGovernanceEnvelope(
        runtime_version=lowered.runtime_version,
        ceilings=replace(lowered.ceilings, max_recursion_depth=0),
        provider_capabilities=lowered.provider_capabilities,
        workspace_defaults=lowered.workspace_defaults,
        scena_overrides=lowered.scena_overrides,
        operator_overrides=lowered.operator_overrides,
        audit=lowered.audit,
    )
    lowering_result = lowering_engine.evaluate_scena_lowering(
        effective_ir_governance=effective,
        previous_rge=rge,
        lowered_rge=lowered,
        runtime_context=context,
        identity=fixed_identity(),
    )

    failure_engine = RuntimeAdmissibilityEngine().failure_engine
    governance_outcome = failure_engine.classify_outcome(
        diagnostics=[
            GovernanceDiagnostic(
                code="runtime_ceilings.recursion_depth_exceeded",
                message="violation",
                stage="runtime_ceilings",
                entity_kind="execution",
                entity_name_version="<runtime>",
                source_file="<runtime>",
                source_span="<runtime>",
                profiles=(),
                posture_ref=None,
                details={"actual": 99, "expected": 10},
            )
        ],
        runtime_context=base_context(),
    )
    operational_outcome = failure_engine.classify_outcome(
        diagnostics=[
            GovernanceDiagnostic(
                code="network.unavailable",
                message="network unavailable",
                stage="runtime_failure",
                entity_kind="execution",
                entity_name_version="<runtime>",
                source_file="<runtime>",
                source_span="<runtime>",
                profiles=(),
                posture_ref=None,
                details={},
            )
        ],
        runtime_context=replace(base_context(), retry_count=1, max_retries=3),
    )

    return {
        "admissibility_baseline": summarize_admissibility(base_result, base_engine),
        "admissibility_posture_violation": summarize_admissibility(posture_result, posture_engine),
        "admissibility_compatibility_violation": summarize_admissibility(compat_result, compat_engine),
        "ceiling_engine_violation": summarize_diagnostics(ceiling_diags),
        "provider_engine_violation": summarize_diagnostics(provider_diags),
        "restart_permission_drift_violation": summarize_admissibility(restart_result, restart_engine),
        "scena_lowering_violation": summarize_admissibility(lowering_result, lowering_engine),
        "governance_failure_class": {
            "kind": type(governance_outcome).__name__ if governance_outcome is not None else None,
            "code": None if governance_outcome is None else governance_outcome.code,
            "fatal": None if governance_outcome is None else getattr(governance_outcome, "fatal", None),
        },
        "operational_failure_class": {
            "kind": type(operational_outcome).__name__ if operational_outcome is not None else None,
            "code": None if operational_outcome is None else operational_outcome.code,
            "retryable": None if operational_outcome is None else getattr(operational_outcome, "retryable", None),
            "backoff_seconds": None if operational_outcome is None else getattr(operational_outcome, "backoff_seconds", None),
        },
    }
