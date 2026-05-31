from __future__ import annotations

import copy
import hashlib
import json
from datetime import datetime, timezone


def _utc(ts: str) -> str:
    return datetime.fromisoformat(ts).replace(tzinfo=timezone.utc).isoformat()


def _base_effective_ir() -> dict[str, object]:
    return {
        "hash": "effir:base:v1",
        "governance": {
            "posture_ref": "strict@1.0",
            "profiles": ["base@1.0", "regulated@1.0"],
            "identity": {"owner": "platform"},
            "governance": {"risk_class": "high", "auditability": "full"},
            "compatibility": {
                "provider_tier": "enterprise",
                "required_tool_capabilities": ["file_access", "network_access"],
            },
        },
    }


def _base_rge() -> dict[str, object]:
    return {
        "hash": "rge:base:v1",
        "runtime_version": "X.5.8.5",
        "ceilings": {
            "max_recursion_depth": 10,
            "max_persona_hops": 6,
            "max_cluster_fanout": 12,
            "max_assembly_depth": 6,
            "max_chorus_concurrency": 6,
            "max_scena_parallelism": 4,
            "max_active_tasks": 64,
            "max_spawned_personas": 24,
            "max_spawned_clusters": 12,
        },
        "provider_capabilities": {
            "allowed_providers": ["provider.alpha", "provider.beta"],
            "allowed_model_families": ["gpt-4", "gpt-5"],
            "allowed_model_versions": ["gpt-5.3", "gpt-4.2"],
            "allowed_tool_classes": ["filesystem", "network", "memory"],
            "allowed_tool_capabilities": ["file_access", "network_access", "read_memory"],
            "allowed_memory_types": ["kv", "vector"],
            "allowed_embedding_providers": ["embed.alpha"],
            "allowed_external_api_classes": ["billing", "search"],
            "allowed_plugin_compatibility_classes": ["plugin.v1"],
        },
    }


def _base_identity() -> dict[str, object]:
    return {
        "execution_id": "exec:scena-main:0001",
        "scena_id": "ScenaMain@1.0",
        "workspace_id": "workspace.core",
        "initiator_identity": "user.alex",
        "owner_identity": "user.alex",
        "effective_execution_identity": "svc.runtime.main",
        "operator_id": None,
        "persona_id": "PersonaMain@1.0",
        "cluster_id": "ClusterMain@1.0",
        "assembly_id": "AssemblyMain@1.0",
        "chorus_id": "ChorusMain@1.0",
        "timestamp_started": _utc("2026-04-11T09:00:00"),
    }


def _base_context() -> dict[str, object]:
    return {
        "recursion_depth": 1,
        "persona_hop_count": 1,
        "cluster_fanout": 1,
        "assembly_depth": 1,
        "concurrent_assemblies": 1,
        "parallel_choruses": 1,
        "active_task_count": 2,
        "spawned_persona_count": 1,
        "spawned_cluster_count": 1,
        "selected_provider": "provider.alpha",
        "selected_model_family": "gpt-5",
        "selected_model_version": "gpt-5.3",
        "selected_tool_classes": ["filesystem"],
        "selected_tool_capabilities": ["file_access"],
        "selected_memory_type": "kv",
        "selected_embedding_provider": "embed.alpha",
        "selected_external_api_class": "search",
        "selected_plugin_compatibility_class": "plugin.v1",
        "owner_identity_active": True,
        "effective_execution_identity_active": True,
        "permissions_epoch": 1,
        "workspace_governance_epoch": 1,
        "provider_capability_epoch": 1,
        "scena_override_epoch": 1,
        "retry_count": 0,
        "max_retries": 3,
    }


def _diag(code: str, stage: str, actual: object | None = None) -> dict[str, object]:
    return {
        "code": code,
        "message": code,
        "stage": stage,
        "entity": {"kind": "execution", "name_version": "<runtime>"},
        "source": {"file": "<runtime>", "span": "<runtime>"},
        "governance": {"profiles": [], "posture_ref": None},
        "details": {"actual": actual},
    }


def identity_fixtures() -> list[dict[str, object]]:
    eff = _base_effective_ir()
    rge = _base_rge()
    ctx = _base_context()
    base = _base_identity()
    return [
        {
            "id": "identity_same_owner_and_execution",
            "identity": copy.deepcopy(base),
            "effective_ir": copy.deepcopy(eff),
            "rge": copy.deepcopy(rge),
            "runtime_context": copy.deepcopy(ctx),
            "expected": {"allowed": True},
        },
        {
            "id": "identity_distinct_owner_and_execution",
            "identity": {**copy.deepcopy(base), "effective_execution_identity": "svc.runtime.delegate"},
            "effective_ir": copy.deepcopy(eff),
            "rge": copy.deepcopy(rge),
            "runtime_context": copy.deepcopy(ctx),
            "expected": {"allowed": True},
        },
        {
            "id": "identity_subassembly_distinct_execution",
            "identity": copy.deepcopy(base),
            "effective_ir": {**copy.deepcopy(eff), "sub_assembly_execution_identities": ["svc.sub.a", "svc.sub.b"]},
            "rge": copy.deepcopy(rge),
            "runtime_context": copy.deepcopy(ctx),
            "expected": {"allowed": True},
        },
        {
            "id": "ownership_transfer_valid",
            "identity": {**copy.deepcopy(base), "owner_identity": "user.rina", "effective_execution_identity": "svc.runtime.rina"},
            "effective_ir": copy.deepcopy(eff),
            "rge": copy.deepcopy(rge),
            "runtime_context": copy.deepcopy(ctx),
            "expected": {"allowed": True, "audit_event": "ownership_transfer"},
        },
        {
            "id": "ownership_transfer_invalid",
            "identity": {**copy.deepcopy(base), "owner_identity": "user.revoked"},
            "effective_ir": copy.deepcopy(eff),
            "rge": copy.deepcopy(rge),
            "runtime_context": {**copy.deepcopy(ctx), "owner_identity_active": False},
            "expected": {
                "allowed": False,
                "failure_class": "RuntimeFailure",
                "diagnostics": [_diag("RESTART_AUTHORIZATION_LEVEL_CHANGED", "runtime_failure")],
            },
        },
    ]


def restartability_fixtures() -> list[dict[str, object]]:
    base = {
        "effective_ir": _base_effective_ir(),
        "rge": _base_rge(),
        "identity": _base_identity(),
        "runtime_context": _base_context(),
    }
    return [
        {"id": "restart_resume_success", **copy.deepcopy(base), "expected": {"allowed": True}},
        {
            "id": "restart_owner_permissions_lowered_fatal",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "owner_identity_active": False, "permissions_epoch": 2},
            "expected": {"allowed": False, "code": "RESTART_AUTHORIZATION_LEVEL_CHANGED", "fatal": True},
        },
        {
            "id": "restart_execution_identity_lowered_fatal",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "effective_execution_identity_active": False, "permissions_epoch": 2},
            "expected": {"allowed": False, "code": "RESTART_AUTHORIZATION_LEVEL_CHANGED", "fatal": True},
        },
        {
            "id": "restart_workspace_governance_tightened_fatal",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "workspace_governance_epoch": 2, "permissions_epoch": 2},
            "expected": {"allowed": False, "code": "RESTART_AUTHORIZATION_LEVEL_CHANGED", "fatal": True},
        },
        {
            "id": "restart_provider_ceilings_changed_fatal",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "provider_capability_epoch": 2, "permissions_epoch": 2},
            "expected": {"allowed": False, "code": "RESTART_AUTHORIZATION_LEVEL_CHANGED", "fatal": True},
        },
        {
            "id": "restart_new_owner_valid",
            **copy.deepcopy(base),
            "identity": {**_base_identity(), "owner_identity": "user.new-owner"},
            "expected": {"allowed": True},
        },
        {
            "id": "restart_new_owner_invalid",
            **copy.deepcopy(base),
            "identity": {**_base_identity(), "owner_identity": "user.new-owner"},
            "runtime_context": {**_base_context(), "owner_identity_active": False},
            "expected": {"allowed": False, "code": "RESTART_AUTHORIZATION_LEVEL_CHANGED", "fatal": True},
        },
    ]


def stasis_fixtures() -> list[dict[str, object]]:
    base = {
        "effective_ir": _base_effective_ir(),
        "rge": _base_rge(),
        "identity": _base_identity(),
    }
    return [
        {
            "id": "stasis_retry_window",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "retry_count": 1},
            "expected": {"state": "stasis", "reason": "retry_backoff_window_active"},
        },
        {
            "id": "stasis_backoff_window",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "retry_count": 2},
            "expected": {"state": "stasis", "reason": "retry_backoff_window_active"},
        },
        {
            "id": "stasis_provider_outage",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "retry_count": 1},
            "diagnostics": [_diag("provider.transient.unavailable", "runtime_failure")],
            "expected": {"state": "stasis"},
        },
        {
            "id": "stasis_exit_after_readmissibility",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "retry_count": 0},
            "expected": {"state": "resumed", "allowed": True},
        },
        {
            "id": "stasis_exit_permission_drift_fail",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "owner_identity_active": False, "permissions_epoch": 2},
            "expected": {"state": "failed", "code": "RESTART_AUTHORIZATION_LEVEL_CHANGED"},
        },
    ]


def operational_failure_fixtures() -> list[dict[str, object]]:
    base = {
        "effective_ir": _base_effective_ir(),
        "rge": _base_rge(),
        "identity": _base_identity(),
        "runtime_context": _base_context(),
    }
    return [
        {
            "id": "network_transient_retry_success",
            **copy.deepcopy(base),
            "diagnostics": [_diag("network.unavailable", "runtime_failure")],
            "expected": {"class": "OperationalError", "retryable": True, "eventual": "success"},
        },
        {
            "id": "provider_transient_retry_success",
            **copy.deepcopy(base),
            "diagnostics": [_diag("provider.transient.unavailable", "runtime_failure")],
            "expected": {"class": "OperationalError", "retryable": True, "eventual": "success"},
        },
        {
            "id": "rate_limit_backoff_retry_success",
            **copy.deepcopy(base),
            "diagnostics": [_diag("provider.rate_limit.hit", "runtime_failure")],
            "expected": {"class": "OperationalError", "retryable": True, "eventual": "success"},
        },
        {
            "id": "retry_exhaustion_operational_failure",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "retry_count": 3, "max_retries": 3},
            "diagnostics": [_diag("provider.timeout", "runtime_failure")],
            "expected": {"class": "RuntimeFailure", "code": "OPERATIONAL_MAX_RETRIES_EXCEEDED"},
        },
        {
            "id": "operational_failure_continue_if_allowed",
            **copy.deepcopy(base),
            "diagnostics": [_diag("external_api.timeout", "runtime_failure")],
            "expected": {"class": "OperationalError", "continue": True},
        },
    ]


def governance_failure_fixtures() -> list[dict[str, object]]:
    base = {
        "effective_ir": _base_effective_ir(),
        "rge": _base_rge(),
        "identity": _base_identity(),
        "runtime_context": _base_context(),
    }
    cases = [
        "runtime_admissibility.scena_override_exceeds_workspace",
        "runtime_ceilings.recursion_depth_exceeded",
        "runtime_provider_capabilities.provider_not_allowed",
        "runtime_admissibility.operator_override_exceeds_registry",
        "runtime_failure.identity_propagation_failed",
        "runtime_failure.scena_lowering_incompatible",
        "RESTART_AUTHORIZATION_LEVEL_CHANGED",
        "runtime_failure.unsafe_provider_selection",
        "runtime_failure.execution_context_corrupted",
    ]
    rows: list[dict[str, object]] = []
    for code in cases:
        rows.append(
            {
                "id": f"governance_failure:{code}",
                **copy.deepcopy(base),
                "diagnostics": [_diag(code, "runtime_failure")],
                "expected": {
                    "allowed": False,
                    "failure_class": "RuntimeFailure",
                    "fatal": True,
                    "audit": True,
                    "trace_overlay": True,
                },
            }
        )
    return rows


def provider_capability_fixtures() -> list[dict[str, object]]:
    base = {
        "effective_ir": _base_effective_ir(),
        "rge": _base_rge(),
        "identity": _base_identity(),
        "runtime_context": _base_context(),
    }
    return [
        {"id": "provider_allowed", **copy.deepcopy(base), "expected": {"allowed": True}},
        {
            "id": "provider_forbidden",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "selected_provider": "provider.unsafe"},
            "expected": {"allowed": False, "code": "runtime_provider_capabilities.provider_not_allowed"},
        },
        {
            "id": "model_family_allowed",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "selected_model_family": "gpt-4"},
            "expected": {"allowed": True},
        },
        {
            "id": "model_family_forbidden",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "selected_model_family": "legacy"},
            "expected": {"allowed": False, "code": "runtime_provider_capabilities.model_family_not_allowed"},
        },
        {
            "id": "tool_class_allowed",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "selected_tool_classes": ["filesystem", "memory"]},
            "expected": {"allowed": True},
        },
        {
            "id": "tool_class_forbidden",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "selected_tool_classes": ["shell_exec"]},
            "expected": {"allowed": False, "code": "runtime_provider_capabilities.tool_class_not_allowed"},
        },
        {
            "id": "memory_type_allowed",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "selected_memory_type": "vector"},
            "expected": {"allowed": True},
        },
        {
            "id": "memory_type_forbidden",
            **copy.deepcopy(base),
            "runtime_context": {**_base_context(), "selected_memory_type": "graph"},
            "expected": {"allowed": False, "code": "runtime_provider_capabilities.memory_type_not_allowed"},
        },
    ]


def recursion_concurrency_ceiling_fixtures() -> list[dict[str, object]]:
    base = {
        "effective_ir": _base_effective_ir(),
        "rge": _base_rge(),
        "identity": _base_identity(),
    }
    return [
        {"id": "recursion_valid", **copy.deepcopy(base), "runtime_context": _base_context(), "expected": {"allowed": True}},
        {"id": "recursion_violation", **copy.deepcopy(base), "runtime_context": {**_base_context(), "recursion_depth": 11}, "expected": {"allowed": False, "code": "runtime_ceilings.recursion_depth_exceeded"}},
        {"id": "persona_hops_valid", **copy.deepcopy(base), "runtime_context": _base_context(), "expected": {"allowed": True}},
        {"id": "persona_hops_violation", **copy.deepcopy(base), "runtime_context": {**_base_context(), "persona_hop_count": 7}, "expected": {"allowed": False, "code": "runtime_ceilings.persona_hops_exceeded"}},
        {"id": "cluster_fanout_valid", **copy.deepcopy(base), "runtime_context": _base_context(), "expected": {"allowed": True}},
        {"id": "cluster_fanout_violation", **copy.deepcopy(base), "runtime_context": {**_base_context(), "cluster_fanout": 20}, "expected": {"allowed": False, "code": "runtime_ceilings.cluster_fanout_exceeded"}},
        {"id": "assembly_depth_valid", **copy.deepcopy(base), "runtime_context": _base_context(), "expected": {"allowed": True}},
        {"id": "assembly_depth_violation", **copy.deepcopy(base), "runtime_context": {**_base_context(), "assembly_depth": 8}, "expected": {"allowed": False, "code": "runtime_ceilings.assembly_depth_exceeded"}},
        {"id": "chorus_concurrency_valid", **copy.deepcopy(base), "runtime_context": _base_context(), "expected": {"allowed": True}},
        {"id": "chorus_concurrency_violation", **copy.deepcopy(base), "runtime_context": {**_base_context(), "concurrent_assemblies": 9}, "expected": {"allowed": False, "code": "runtime_ceilings.chorus_concurrency_exceeded"}},
        {"id": "scena_parallelism_valid", **copy.deepcopy(base), "runtime_context": _base_context(), "expected": {"allowed": True}},
        {"id": "scena_parallelism_violation", **copy.deepcopy(base), "runtime_context": {**_base_context(), "parallel_choruses": 8}, "expected": {"allowed": False, "code": "runtime_ceilings.scena_parallelism_exceeded"}},
        {"id": "active_tasks_valid", **copy.deepcopy(base), "runtime_context": _base_context(), "expected": {"allowed": True}},
        {"id": "active_tasks_violation", **copy.deepcopy(base), "runtime_context": {**_base_context(), "active_task_count": 128}, "expected": {"allowed": False, "code": "runtime_ceilings.active_task_count_exceeded"}},
        {"id": "spawned_personas_valid", **copy.deepcopy(base), "runtime_context": _base_context(), "expected": {"allowed": True}},
        {"id": "spawned_personas_violation", **copy.deepcopy(base), "runtime_context": {**_base_context(), "spawned_persona_count": 40}, "expected": {"allowed": False, "code": "runtime_ceilings.spawned_personas_exceeded"}},
        {"id": "spawned_clusters_valid", **copy.deepcopy(base), "runtime_context": _base_context(), "expected": {"allowed": True}},
        {"id": "spawned_clusters_violation", **copy.deepcopy(base), "runtime_context": {**_base_context(), "spawned_cluster_count": 30}, "expected": {"allowed": False, "code": "runtime_ceilings.spawned_clusters_exceeded"}},
    ]


def runtime_admissibility_fixtures() -> list[dict[str, object]]:
    base = {
        "effective_ir": _base_effective_ir(),
        "rge": _base_rge(),
        "identity": _base_identity(),
        "runtime_context": _base_context(),
    }
    return [
        {"id": "admissibility_baseline_success", **copy.deepcopy(base), "expected": {"allowed": True}},
        {"id": "admissibility_posture_requirement_violation", **copy.deepcopy(base), "diagnostics": [_diag("runtime_admissibility.posture_requirement_violation", "runtime_admissibility")], "expected": {"allowed": False}},
        {"id": "admissibility_provider_ceiling_violation", **copy.deepcopy(base), "runtime_context": {**_base_context(), "selected_provider": "provider.unsafe"}, "expected": {"allowed": False, "code": "runtime_provider_capabilities.provider_not_allowed"}},
        {"id": "admissibility_runtime_ceiling_violation", **copy.deepcopy(base), "runtime_context": {**_base_context(), "recursion_depth": 99}, "expected": {"allowed": False, "code": "runtime_ceilings.recursion_depth_exceeded"}},
        {"id": "admissibility_scena_override_violation", **copy.deepcopy(base), "diagnostics": [_diag("runtime_admissibility.scena_override_exceeds_workspace", "runtime_admissibility")], "expected": {"allowed": False}},
        {"id": "admissibility_operator_override_violation", **copy.deepcopy(base), "diagnostics": [_diag("runtime_admissibility.operator_override_exceeds_registry", "runtime_admissibility")], "expected": {"allowed": False}},
    ]


def runtime_audit_fixtures() -> list[dict[str, object]]:
    identity = _base_identity()
    base_record = {
        "execution_id": identity["execution_id"],
        "rge_hash": "rge:base:v1",
        "effective_ir_hash": "effir:base:v1",
        "identity": copy.deepcopy(identity),
        "provider_selection": {
            "provider": "provider.alpha",
            "model_family": "gpt-5",
            "model_version": "gpt-5.3",
            "tool_classes": ["filesystem"],
            "memory_type": "kv",
        },
        "ceiling_state": {
            "recursion_depth": 1,
            "persona_hops": 1,
            "cluster_fanout": 1,
            "assembly_depth": 1,
            "chorus_concurrency": 1,
            "scena_parallelism": 1,
            "active_tasks": 2,
            "spawned_personas": 1,
            "spawned_clusters": 1,
        },
        "trace_overlay": {
            "governance_overlay": {
                "rge_hash": "rge:base:v1",
                "effective_ir_hash": "effir:base:v1",
                "admissibility_decision": True,
                "diagnostics": [],
            }
        },
    }
    return [
        {"id": "audit_scena_start", **copy.deepcopy(base_record), "events": [{"event_type": "execution_started", "timestamp": _utc("2026-04-11T09:00:00"), "details": {"execution_id": identity["execution_id"]}}]},
        {"id": "audit_scena_stasis", **copy.deepcopy(base_record), "events": [{"event_type": "runtime_stasis_event", "timestamp": _utc("2026-04-11T09:01:00"), "details": {"reason": "retry_backoff_window_active"}}]},
        {"id": "audit_scena_restart", **copy.deepcopy(base_record), "events": [{"event_type": "restart_triggered", "timestamp": _utc("2026-04-11T09:02:00"), "details": {"execution_id": identity["execution_id"]}}]},
        {"id": "audit_scena_lowering", **copy.deepcopy(base_record), "events": [{"event_type": "scena_lowering_detected", "timestamp": _utc("2026-04-11T09:03:00"), "details": {"fatal": False}}]},
        {"id": "audit_scena_failure", **copy.deepcopy(base_record), "events": [{"event_type": "execution_aborted", "timestamp": _utc("2026-04-11T09:04:00"), "details": {"reason": "governance_failure"}}], "trace_overlay": {"governance_overlay": {"rge_hash": "rge:base:v1", "effective_ir_hash": "effir:base:v1", "admissibility_decision": False, "diagnostics": [_diag("runtime_ceilings.recursion_depth_exceeded", "runtime_ceilings", actual=99)]}}},
        {"id": "audit_scena_success", **copy.deepcopy(base_record), "events": [{"event_type": "execution_finished", "timestamp": _utc("2026-04-11T09:05:00"), "details": {"status": "success"}}]},
    ]


def retroactive_x57_updates() -> dict[str, object]:
    return {
        "x57_requirements_alignment": {
            "diagnostics_include_stage": True,
            "source_provenance_populated": True,
            "golden_diagnostics_expanded": True,
            "gate1_scope_reflected": ["persona", "cluster"],
            "effective_ir_governance_envelope_version": "X.5.7.3",
            "posture_validation_contract": "X.5.7.3",
            "failure_semantics_contract": "X.5.7.7a",
        },
        "retroactive_cases": [
            {
                "id": "x57_unknown_profile_stage_source",
                "diagnostic": _diag("governance.profile.unknown_reference", "load"),
            },
            {
                "id": "x57_unknown_posture_stage_source",
                "diagnostic": _diag("governance.posture.unknown_reference", "load"),
            },
            {
                "id": "x57_requires_violation_stage_source",
                "diagnostic": _diag("governance.posture.requires_violation", "posture_validation"),
            },
            {
                "id": "x57_forbids_violation_stage_source",
                "diagnostic": _diag("governance.posture.forbids_violation", "posture_validation"),
            },
            {
                "id": "x57_non_deterministic_merge_reserved",
                "diagnostic": _diag("governance.merge.non_deterministic", "merge"),
            },
        ],
    }


def build_fixture_bundle() -> dict[str, object]:
    return {
        "meta": {
            "ticket": "X.5.8.6",
            "version": "X.5.8.6",
            "status": "implemented",
            "generated_at": _utc("2026-04-11T12:30:00"),
            "deterministic": True,
            "json_serializable": True,
        },
        "canonical_entities": {
            "scena_definitions": [
                {
                    "id": "ScenaMain@1.0",
                    "run": {"chorus": "ChorusMain@1.0"},
                }
            ],
            "effective_ir_envelopes": [_base_effective_ir()],
            "runtime_governance_envelopes": [_base_rge()],
            "identity_envelopes": [_base_identity()],
            "execution_contexts": [_base_context()],
        },
        "identity_fixtures": identity_fixtures(),
        "restartability_fixtures": restartability_fixtures(),
        "stasis_fixtures": stasis_fixtures(),
        "operational_failure_fixtures": operational_failure_fixtures(),
        "governance_failure_fixtures": governance_failure_fixtures(),
        "provider_capability_fixtures": provider_capability_fixtures(),
        "recursion_concurrency_ceiling_fixtures": recursion_concurrency_ceiling_fixtures(),
        "runtime_admissibility_fixtures": runtime_admissibility_fixtures(),
        "runtime_audit_fixtures": runtime_audit_fixtures(),
        "retroactive_x57_updates": retroactive_x57_updates(),
    }


def bundle_json() -> str:
    return json.dumps(build_fixture_bundle(), sort_keys=True, separators=(",", ":"))


def bundle_sha256() -> str:
    return hashlib.sha256(bundle_json().encode()).hexdigest()
