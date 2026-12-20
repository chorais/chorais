"""Authoritative canonical error-family registry (ECOS-A WU-3D D2, DECOR-ECOS.1).

Single implementation of the canonical error-code -> family mapping and the
recoverability classification, previously duplicated between
``chord.pipeline_v2.errors`` (code -> family registry) and
``chorais.runtime.errors_v2`` (recoverability classification). Assimilated
under the ECOS-A convergence mandate so error-family semantics hold one
authority alongside the runtime error hierarchy in ``chorais.runtime.errors``.

The registry is descriptive (lookup/classification only): it introduces no new
emission path and does not alter any existing error emission behaviour.

Recoverability classes:

- ``FAIL_STOP`` — no recovery; terminal for the execution attempt
- ``RETRYABLE_DETERMINISTIC`` — deterministic retry is admissible
- ``RECOVERABLE_FALLBACK`` — deterministic fallback route is admissible
- ``COMPENSATING_ACTION_REQUIRED`` — compensation semantics required
"""

from __future__ import annotations

from typing import Literal, TypedDict

__all__ = [
    "CANONICAL_ERROR_TAXONOMY",
    "CanonicalErrorFamily",
    "ERROR_CODE_FAMILY",
    "RecoverabilityClass",
    "TaxonomyEntry",
    "WS7_CANONICAL_ERROR_FAMILIES",
    "WS7_CANONICAL_ERROR_ALIASES",
    "WS7_DIAGNOSTIC_VOCABULARIES",
    "WS7_ERROR_TAXONOMY_SCHEMA_VERSION",
    "WS7_FAMILY_PREFIX_RULES",
    "WS7_GOVERNANCE_REFUSAL_PREFIXES",
    "WS7_HANDLER_ELIGIBILITY_VOCABULARY",
    "WS7_MCP_RAW_ALIASES",
    "WS7_ORCHESTRATION_CLASSIFICATION_CODES",
    "WS7_RUNTIME_ERROR_CODES",
    "WS7_SEVERITY_V5_VOCABULARY",
    "WS7_TERMINALITY_VOCABULARY",
    "WS7_TYPED_ERROR_CLASS_ALIASES",
    "WS7_X5_TAXONOMY_CODES",
    "canonical_family_for_code",
    "classify_recoverability",
    "describe_canonical_error",
    "family_for_code",
    "taxonomy_entry_for_code",
    "validate_taxonomy",
    "validate_taxonomy_entries",
]


RecoverabilityClass = Literal[
    "FAIL_STOP",
    "RETRYABLE_DETERMINISTIC",
    "RECOVERABLE_FALLBACK",
    "COMPENSATING_ACTION_REQUIRED",
]


ERROR_CODE_FAMILY: dict[str, str] = {
    # IR v2 families.
    "E-IR-METADATA-MISSING-SCHEMA-VERSION": "E-IR-METADATA",
    "E-IR-METADATA-MISSING-DETERMINISM-PROFILE": "E-IR-METADATA",
    "E-IR-IDENTITY-UNKNOWN-ENTRY-STAGE": "E-IR-IDENTITY",
    "E-IR-IDENTITY-UNKNOWN-TRANSITION-TARGET": "E-IR-IDENTITY",
    # EffectiveIR v2 families.
    "E-EIR-METADATA-MISSING-SCHEMA-VERSION": "E-EIR-METADATA",
    "E-EIR-METADATA-INVALID-SCHEMA-VERSION": "E-EIR-METADATA",
    "E-EIR-PROJECTION-DUPLICATE-STAGE-ID": "E-EIR-PROJECTION",
    "E-EIR-PROJECTION-UNKNOWN-ENTRY-STAGE": "E-EIR-PROJECTION",
    "E-EIR-PROJECTION-UNKNOWN-TARGET-STAGE": "E-EIR-PROJECTION",
    "E-EIR-DETERMINISM-MISSING-PROFILE": "E-EIR-DETERMINISM",
    "E-EIR-DETERMINISM-MISSING-ORDERING-PROFILE": "E-EIR-DETERMINISM",
    "E-EIR-DISTRIBUTED-MISSING-KEYS": "E-EIR-DISTRIBUTED",
    "E-EIR-PERSONA-MISSING-PERSONA-ID": "E-EIR-PERSONA",
    "E-EIR-CAPABILITY-MISSING-CAPABILITY-ID": "E-EIR-CAPABILITY",
    "E-EIR-CAPABILITY-PROVIDERS-REQUIRED": "E-EIR-CAPABILITY",
    # Scena v2 semantic families used by compiler pipeline enforcement.
    "E-SCENA-SEMANTIC-MISSING-PERSONA": "E-SCENA-SEMANTIC",
    "E-SCENA-SEMANTIC-MISSING-CAPABILITY": "E-SCENA-SEMANTIC",
    "E-SCENA-SEMANTIC-CAPABILITY-PROVIDERS-REQUIRED": "E-SCENA-SEMANTIC",
}


def family_for_code(code: str) -> str | None:
    """Return the canonical family for a registered error code, else ``None``."""
    return ERROR_CODE_FAMILY.get(str(code).strip().upper())


def classify_recoverability(code: str) -> RecoverabilityClass:
    """Classify an error code into the canonical recoverability classes."""
    normalized = str(code).strip().upper()
    if normalized.startswith("E-PROVIDER-"):
        return "RECOVERABLE_FALLBACK"
    if normalized.startswith("E-ROUTE-"):
        return "RECOVERABLE_FALLBACK"
    if normalized.startswith("E-REPLAY-"):
        return "FAIL_STOP"
    if normalized.startswith("E-PERSONA-"):
        return "FAIL_STOP"
    if normalized.startswith("E-DETERMINISM-"):
        return "FAIL_STOP"
    if normalized.startswith("E-DIST-"):
        return "COMPENSATING_ACTION_REQUIRED"
    return "FAIL_STOP"

# ---------------------------------------------------------------------------
# WS-7 W7-M2 canonical error taxonomy (ADDITIVE — commission
# AUTHORITY-CHORAIS-MVP-ER-01-WS7-M2-CANONICAL-ERROR-TAXONOMY-IMPLEMENTATION-
# AND-ACCEPTANCE-COMMISSION-01, sections 3-5; AD-1/AD-2/AD-4).
#
# Descriptive design-time lexicon only: no emission path, no routing change,
# no recoverability-policy change, no new canonical error codes. Existing
# ERROR_CODE_FAMILY / family_for_code / classify_recoverability contracts
# above are untouched and remain authoritative for their own consumers.
#
# Layer model (commission section 2): Layer A canonical execution identity
# (runtime.*), Layer B subsystem diagnostic identity (X5-*, raw MCP codes,
# E-* codes), Layer C compatibility/presentation (Scena canonical codes).
# ---------------------------------------------------------------------------

WS7_ERROR_TAXONOMY_SCHEMA_VERSION = 'ws7-canonical-error-taxonomy:1.0'

CanonicalErrorFamily = Literal[
    'validation_authoring',
    'binding_resolution',
    'governance_admission',
    'provider_tool',
    'execution_orchestration',
    'integrity_replay',
    'determinism_compatibility',
]

WS7_CANONICAL_ERROR_FAMILIES: tuple[CanonicalErrorFamily, ...] = (
    'validation_authoring',
    'binding_resolution',
    'governance_admission',
    'provider_tool',
    'execution_orchestration',
    'integrity_replay',
    'determinism_compatibility',
)

WS7_SEVERITY_V5_VOCABULARY: tuple[str, ...] = (
    'info',
    'warning',
    'error',
    'critical',
)

WS7_TERMINALITY_VOCABULARY: tuple[str, ...] = (
    'terminal',
    'non_terminal',
    'undetermined',
)

WS7_HANDLER_ELIGIBILITY_VOCABULARY: tuple[str, ...] = (
    'eligible',
    'ineligible',
    'undetermined',
)

WS7_GOVERNANCE_EFFECT_VOCABULARY: tuple[str, ...] = (
    'none',
    'admission_refusal',
    'governance_fatal',
)

TaxonomyEntry = TypedDict(
    "TaxonomyEntry",
    {
        "canonical_code": str,
        "original_code": str | None,
        "family": CanonicalErrorFamily,
        "category": str,
        "origin_subsystem": str,
        "severity": str,
        "recoverability": str,
        "terminality": str,
        "governance_effect": str,
        "handler_eligibility": str,
        "legacy_aliases": tuple[str, ...],
        "evidence_source": str,
        "schema_version": str,
    },
)

# Family/category prefix derivation shared by the static lexicon below and by
# taxonomy_entry_for_code for dynamically composed codes (e.g.
# runtime.memory.<operation>_failed at stage_executor.py:9211).
WS7_FAMILY_PREFIX_RULES: tuple[tuple[str, CanonicalErrorFamily], ...] = (
    ('runtime.schema.', 'validation_authoring'),
    ('runtime.policy.', 'governance_admission'),
    ('runtime.governance.', 'governance_admission'),
    ('runtime.admission.', 'governance_admission'),
    ('runtime_ceilings.', 'governance_admission'),
    ('runtime_admissibility.', 'governance_admission'),
    ('runtime_provider_capabilities.', 'governance_admission'),
    ('runtime.binding.', 'binding_resolution'),
    ('runtime.provider.', 'provider_tool'),
    ('runtime.tool.', 'provider_tool'),
    ('runtime.determinism.', 'determinism_compatibility'),
    ('runtime.replay.', 'integrity_replay'),
    ('runtime.snapshot.', 'integrity_replay'),
    ('runtime.audit.', 'integrity_replay'),
    ('runtime.memory.', 'execution_orchestration'),
    ('runtime.join.', 'execution_orchestration'),
    ('runtime.router.', 'execution_orchestration'),
    ('runtime.pipe.', 'execution_orchestration'),
    ('runtime.stage.authored_', 'validation_authoring'),
    ('runtime.plan.', 'validation_authoring'),
    ('runtime.scena.', 'execution_orchestration'),
    ('runtime_failure.', 'execution_orchestration'),
    ('runtime.stage.', 'execution_orchestration'),
    ('runtime.execution.', 'execution_orchestration'),
)

WS7_CATEGORY_PREFIX_RULES: tuple[tuple[str, str], ...] = (
    ('runtime.schema.', 'schema_validation'),
    ('runtime.policy.', 'policy_enforcement'),
    ('runtime.governance.', 'governance_enforcement'),
    ('runtime.admission.', 'admission_validation'),
    ('runtime_ceilings.', 'ceiling_enforcement'),
    ('runtime_admissibility.', 'admission_restriction'),
    ('runtime_provider_capabilities.', 'capability_restriction'),
    ('runtime.binding.', 'binding_resolution'),
    ('runtime.provider.', 'provider_invocation'),
    ('runtime.tool.', 'tool_invocation'),
    ('runtime.determinism.', 'determinism_verification'),
    ('runtime.replay.', 'replay_integrity'),
    ('runtime.snapshot.', 'snapshot_integrity'),
    ('runtime.audit.', 'audit_consistency'),
    ('runtime.memory.', 'memory_operation'),
    ('runtime.join.', 'join_coordination'),
    ('runtime.router.', 'transition_selection'),
    ('runtime.pipe.', 'pipeline_execution'),
    ('runtime.stage.authored_', 'stage_authoring_validation'),
    ('runtime.plan.', 'plan_validation'),
    ('runtime.scena.normalization_failed', 'scena_normalisation'),
    ('runtime.scena.', 'scena_execution'),
    ('runtime_failure.scena_lowering_incompatible', 'scena_lowering_compatibility'),
    ('runtime_failure.identity_propagation_failed', 'identity_propagation'),
    ('runtime.stage.conditional_malformed', 'stage_authoring_validation'),
    ('runtime.stage.conditional_rows_unsupported_stage_type', 'stage_authoring_validation'),
    ('runtime.stage.unsupported_stage_type', 'stage_authoring_validation'),
    ('runtime.stage.unknown_stage', 'stage_authoring_validation'),
    ('runtime.stage.', 'stage_orchestration'),
    ('runtime.execution.', 'execution_control'),
)

def _ws7_derive_family(code: str) -> CanonicalErrorFamily | None:
    for prefix, family in WS7_FAMILY_PREFIX_RULES:
        if code.startswith(prefix):
            return family
    return None


def _ws7_derive_category(code: str) -> str | None:
    for prefix, category in WS7_CATEGORY_PREFIX_RULES:
        if code.startswith(prefix):
            return category
    return None


def _ws7_entry(
    canonical_code: str,
    family: CanonicalErrorFamily,
    category: str,
    origin_subsystem: str,
    evidence_source: str,
    *,
    original_code: str | None = None,
    severity: str = "error",
    recoverability: str = "undetermined",
    terminality: str = "undetermined",
    governance_effect: str = "none",
    handler_eligibility: str = "undetermined",
    legacy_aliases: tuple[str, ...] = (),
) -> TaxonomyEntry:
    return {
        "canonical_code": canonical_code,
        "original_code": original_code,
        "family": family,
        "category": category,
        "origin_subsystem": origin_subsystem,
        "severity": severity,
        "recoverability": recoverability,
        "terminality": terminality,
        "governance_effect": governance_effect,
        "handler_eligibility": handler_eligibility,
        "legacy_aliases": legacy_aliases,
        "evidence_source": evidence_source,
        "schema_version": WS7_ERROR_TAXONOMY_SCHEMA_VERSION,
    }


# Runtime-family population: 179 codes extracted verbatim from chorais/
# (rg-verified literal set; build/lib excluded; non-code envelope strings,
# trailing-dot prefixes, identity strings and filenames excluded).
WS7_RUNTIME_ERROR_CODES: frozenset[str] = frozenset({
    'runtime.admission.unsupported_mode',
    'runtime.audit.observability_mismatch',
    'runtime.binding.capability_mismatch',
    'runtime.binding.provider_disabled',
    'runtime.binding.provider_not_found',
    'runtime.binding.schema_error',
    'runtime.determinism.execution_drift',
    'runtime.determinism.invalid_input',
    'runtime.determinism.schema_drift',
    'runtime.determinism.termination_drift',
    'runtime.determinism.trace_drift',
    'runtime.execution.invocation_failed',
    'runtime.execution.unsupported_mode',
    'runtime.governance.blocked',
    'runtime.governance.escalated_violation',
    'runtime.governance.incompatible_policy_version',
    'runtime.governance.invalid_profile_id',
    'runtime.governance.invalid_profile_payload',
    'runtime.governance.invalid_violation_payload',
    'runtime.governance.missing_policy_family',
    'runtime.governance.policy_conflict',
    'runtime.governance.profile_id_mismatch',
    'runtime.governance.unknown_profile',
    'runtime.join.aggregate_named_strategy_unsupported',
    'runtime.join.aggregate_without_participants',
    'runtime.join.all_participants_failed',
    'runtime.join.deferral_crossed_termination',
    'runtime.join.determinism_violation',
    'runtime.join.invalid_timeout_mode',
    'runtime.join.invalid_timeout_ms',
    'runtime.join.named_required_set_unresolvable',
    'runtime.join.participant_exception',
    'runtime.join.participant_timeout',
    'runtime.join.quorum_unattainable',
    'runtime.join.required_participant_failed',
    'runtime.join.timeout_freeze',
    'runtime.join.timeout_partial',
    'runtime.join.wait_without_participants',
    'runtime.memory.backend_permission_denied',
    'runtime.memory.backend_unavailable',
    'runtime.memory.delete_failed',
    'runtime.memory.failed',
    'runtime.memory.invalid_arguments',
    'runtime.memory.invalid_operation',
    'runtime.memory.malformed_backend_response',
    'runtime.memory.missing_key',
    'runtime.memory.not_found',
    'runtime.memory.read_failed',
    'runtime.memory.unknown_scope',
    'runtime.memory.vector_index_failed',
    'runtime.memory.write_failed',
    'runtime.pipe.failed',
    'runtime.plan.invalid_entrypoint',
    'runtime.plan.invalid_transition',
    'runtime.policy.binding_reference_prohibited',
    'runtime.policy.binding_reserved_key',
    'runtime.policy.circuit_breaker_open',
    'runtime.policy.max_stage_limit_exceeded',
    'runtime.policy.max_tool_calls_exceeded',
    'runtime.policy.memory_operation_disallowed',
    'runtime.policy.memory_rate_limit_exceeded',
    'runtime.policy.memory_retention_violation',
    'runtime.policy.memory_scope_disallowed',
    'runtime.policy.provider_disallowed',
    'runtime.policy.provider_missing',
    'runtime.policy.sensitive_data_blocked',
    'runtime.policy.tool_disallowed',
    'runtime.provider.failed',
    'runtime.provider.fallback_failed',
    'runtime.provider.malformed_response',
    'runtime.provider.selection_failed',
    'runtime.provider.token_limit_exceeded',
    'runtime.provider.unreachable',
    'runtime.replay.malformed_metadata',
    'runtime.router.ambiguous_unconditional_transitions',
    'runtime.router.no_matching_decision_branch',
    'runtime.router.predicate_evaluation_error',
    'runtime.router.termination_error',
    'runtime.scena.execution_failed',
    'runtime.scena.normalization_failed',
    'runtime.schema.invalid_arguments',
    'runtime.schema.invalid_envelope',
    'runtime.snapshot.authority_failed',
    'runtime.snapshot.integrity_failed',
    'runtime.snapshot.missing',
    'runtime.stage.agreement_not_reached',
    'runtime.stage.agreement_procedure_unsupported',
    'runtime.stage.authored_agreement_invalid',
    'runtime.stage.authored_cluster_carriage_invalid',
    'runtime.stage.authored_cluster_invalid',
    'runtime.stage.authored_cluster_invocation_ambiguous',
    'runtime.stage.authored_cluster_membership_missing',
    'runtime.stage.authored_cluster_missing',
    'runtime.stage.authored_io_schema_invalid',
    'runtime.stage.authored_member_alias_invalid',
    'runtime.stage.authored_persona_carriage_invalid',
    'runtime.stage.authored_persona_invalid',
    'runtime.stage.authored_persona_missing',
    'runtime.stage.cce_integration_failed',
    'runtime.stage.cluster_arbitration_empty',
    'runtime.stage.cluster_selected_member_identity_missing',
    'runtime.stage.collective_decision_authority_ambiguous',
    'runtime.stage.collective_decision_authority_unresolvable',
    'runtime.stage.collective_decision_invalid',
    'runtime.stage.collective_decision_mode_unsupported',
    'runtime.stage.collective_decision_strategy_unsupported',
    'runtime.stage.collective_decision_veto_invalid',
    'runtime.stage.collective_decision_weighting_invalid',
    'runtime.stage.conditional_malformed',
    'runtime.stage.conditional_rows_unsupported_stage_type',
    'runtime.stage.invocations_unexecuted',
    'runtime.stage.member_alias_key_collision',
    'runtime.stage.member_alias_output_identity_collision',
    'runtime.stage.missing_error_context',
    'runtime.stage.parallel_block_empty',
    'runtime.stage.parallel_tools_unsupported',
    'runtime.stage.persona_execution_failed',
    'runtime.stage.persona_invocation_ambiguous',
    'runtime.stage.persona_output_cardinality_failed',
    'runtime.stage.persona_output_parse_failed',
    'runtime.stage.persona_output_schema_failed',
    'runtime.stage.predicate_missing',
    'runtime.stage.recursion_limit_exceeded',
    'runtime.stage.tool_ids_missing',
    'runtime.stage.unexpected_exception',
    'runtime.stage.unknown_stage',
    'runtime.stage.unsupported_stage_type',
    'runtime.tool.capability_mismatch',
    'runtime.tool.decode_error',
    'runtime.tool.error',
    'runtime.tool.failed',
    'runtime.tool.file_not_found',
    'runtime.tool.http_error',
    'runtime.tool.invalid_arguments',
    'runtime.tool.invalid_csv',
    'runtime.tool.invalid_docx',
    'runtime.tool.invalid_json',
    'runtime.tool.invalid_pdf',
    'runtime.tool.invocation_failed',
    'runtime.tool.io_error',
    'runtime.tool.malformed_provider_output',
    'runtime.tool.provider_disabled',
    'runtime.tool.provider_not_found',
    'runtime.tool.replay_metadata_missing',
    'runtime.tool.schema_error',
    'runtime.tool.unknown_provider',
    'runtime.tool.unsupported_capability',
    'runtime.tool.write_conflict',
    'runtime_admissibility.governance_block',
    'runtime_admissibility.governance_block_key_invalid',
    'runtime_admissibility.governance_block_requirement_exceeds_provider_capabilities',
    'runtime_admissibility.governance_block_runtime_policy_mismatch',
    'runtime_admissibility.governance_block_value_null',
    'runtime_admissibility.operator_override_exceeds_registry',
    'runtime_admissibility.posture_requirement',
    'runtime_admissibility.posture_requirement_violation',
    'runtime_admissibility.provider_capability_override_exceeds_registry',
    'runtime_admissibility.scena_override_exceeds_workspace',
    'runtime_admissibility.scena_provider_override_exceeds_workspace',
    'runtime_ceilings.active_task_count_exceeded',
    'runtime_ceilings.assembly_depth_exceeded',
    'runtime_ceilings.chorus_concurrency_exceeded',
    'runtime_ceilings.cluster_fanout_exceeded',
    'runtime_ceilings.persona_hops_exceeded',
    'runtime_ceilings.recursion_depth_exceeded',
    'runtime_ceilings.scena_parallelism_exceeded',
    'runtime_ceilings.spawned_clusters_exceeded',
    'runtime_ceilings.spawned_personas_exceeded',
    'runtime_failure.identity_propagation_failed',
    'runtime_failure.scena_lowering_incompatible',
    'runtime_provider_capabilities.embedding_provider_not_allowed',
    'runtime_provider_capabilities.external_api_class_not_allowed',
    'runtime_provider_capabilities.memory_type_not_allowed',
    'runtime_provider_capabilities.model_family_not_allowed',
    'runtime_provider_capabilities.model_version_not_allowed',
    'runtime_provider_capabilities.plugin_compatibility_class_not_allowed',
    'runtime_provider_capabilities.provider_not_allowed',
    'runtime_provider_capabilities.tool_capability_not_allowed',
    'runtime_provider_capabilities.tool_class_not_allowed',
})

# Governance refusal populations (W7-M1 IMP13 baseline): refusals are
# handler-ineligible; governance-fatal codes terminate execution.
WS7_GOVERNANCE_REFUSAL_PREFIXES: tuple[str, ...] = (
    'runtime.policy.',
    'runtime.governance.',
    'runtime_admissibility.',
    'runtime_provider_capabilities.',
)

WS7_GOVERNANCE_FATAL_CODES: frozenset[str] = frozenset({
    "runtime.governance.escalated_violation",
    'runtime_ceilings.active_task_count_exceeded',
    'runtime_ceilings.assembly_depth_exceeded',
    'runtime_ceilings.chorus_concurrency_exceeded',
    'runtime_ceilings.cluster_fanout_exceeded',
    'runtime_ceilings.persona_hops_exceeded',
    'runtime_ceilings.recursion_depth_exceeded',
    'runtime_ceilings.scena_parallelism_exceeded',
    'runtime_ceilings.spawned_clusters_exceeded',
    'runtime_ceilings.spawned_personas_exceeded',
})

# Family overrides where prefix derivation alone would misplace a code
# (invalid authored/parameterised configuration -> Family A).
WS7_FAMILY_OVERRIDES: dict[str, CanonicalErrorFamily] = {
    'runtime.admission.unsupported_mode': 'validation_authoring',
    'runtime.execution.unsupported_mode': 'validation_authoring',
    'runtime.stage.conditional_malformed': 'validation_authoring',
    'runtime.stage.conditional_rows_unsupported_stage_type': 'validation_authoring',
    'runtime.stage.unsupported_stage_type': 'validation_authoring',
    'runtime.stage.unknown_stage': 'validation_authoring',
    'runtime.scena.normalization_failed': 'validation_authoring',
    'runtime_failure.scena_lowering_incompatible': 'determinism_compatibility',
    'runtime_failure.identity_propagation_failed': 'execution_orchestration',
}

def _ws7_runtime_entries() -> dict[str, TaxonomyEntry]:
    entries: dict[str, TaxonomyEntry] = {}
    for code in sorted(WS7_RUNTIME_ERROR_CODES):
        family = WS7_FAMILY_OVERRIDES.get(code) or _ws7_derive_family(code)
        category = _ws7_derive_category(code) or "runtime_error"
        governance_effect = "none"
        handler = "undetermined"
        terminality = "undetermined"
        if code in WS7_GOVERNANCE_FATAL_CODES:
            governance_effect = "governance_fatal"
            handler = "ineligible"
            terminality = "terminal"
        elif code.startswith(WS7_GOVERNANCE_REFUSAL_PREFIXES):
            governance_effect = "admission_refusal"
            handler = "ineligible"
        severity = "critical" if code in WS7_GOVERNANCE_FATAL_CODES else "error"
        entries[code] = _ws7_entry(
            code, family, category, "runtime",
            "chorais/runtime inventory (WS7-M2 D02 extraction)",
            severity=severity, governance_effect=governance_effect,
            handler_eligibility=handler, terminality=terminality,
            legacy_aliases=WS7_CANONICAL_ERROR_ALIASES.get(code, ()),
        )
    return entries

def _ws7_registry_e_entries() -> dict[str, TaxonomyEntry]:
    """E-* compile-pipeline codes already owned by ERROR_CODE_FAMILY above."""
    e_family = {
        "E-IR-METADATA": "validation_authoring",
        "E-IR-IDENTITY": "binding_resolution",
        "E-EIR-METADATA": "validation_authoring",
        "E-EIR-PROJECTION": "validation_authoring",
        "E-EIR-DETERMINISM": "determinism_compatibility",
        "E-EIR-DISTRIBUTED": "determinism_compatibility",
        "E-EIR-PERSONA": "binding_resolution",
        "E-EIR-CAPABILITY": "binding_resolution",
        "E-SCENA-SEMANTIC": "binding_resolution",
    }
    origin = {
        "E-IR-": "chord_ir",
        "E-EIR-": "effective_ir",
        "E-SCENA-SEMANTIC": "scena_semantic",
    }
    entries: dict[str, TaxonomyEntry] = {}
    for code in sorted(ERROR_CODE_FAMILY):
        family_key = ERROR_CODE_FAMILY[code]
        family = e_family[family_key]
        origin_subsystem = next(
            v for prefix, v in origin.items() if code.startswith(prefix)
        )
        recoverability = classify_recoverability(code)
        entries[code] = _ws7_entry(
            code, family, "compile_pipeline_validation", origin_subsystem,
            "chorais/runtime/error_registry.py:ERROR_CODE_FAMILY",
            recoverability=recoverability,
            terminality="terminal" if recoverability == "FAIL_STOP" else "undetermined",
        )
    return entries

# EMR replay-validation codes (Layer B diagnostic identities, own canonical
# owner; fail-stop per classify_recoverability prefix rule).
WS7_EMR_REPLAY_VALIDATION_CODES: frozenset[str] = frozenset({
    'E-REPLAY-VAL-EIR-INVALID',
    'E-REPLAY-VAL-EIR-TOOL',
    'E-REPLAY-VAL-GOVERNANCE-POSTURE',
    'E-REPLAY-VAL-GOVERNANCE-PROFILE',
    'E-REPLAY-VAL-GOVERNANCE-REQUIRED',
    'E-REPLAY-VAL-PERSONA-PROFILE',
    'E-REPLAY-VAL-PERSONA-REQUIRED',
    'E-REPLAY-VAL-PERSONA-VERSION',
    'E-REPLAY-VAL-REGISTRY-ENTRY',
    'E-REPLAY-VAL-REGISTRY-METADATA',
    'E-REPLAY-VAL-SCENA-REQUIRED',
    'E-REPLAY-VAL-SCENA-STRUCTURE',
    'E-REPLAY-VAL-SCENA-TRANSITION',
})

def _ws7_emr_entries() -> dict[str, TaxonomyEntry]:
    entries: dict[str, TaxonomyEntry] = {}
    for code in sorted(WS7_EMR_REPLAY_VALIDATION_CODES):
        entries[code] = _ws7_entry(
            code, "integrity_replay", "replay_validation",
            "emr_replay_validation",
            "chorais/runtime/replay_validation.py",
            recoverability="FAIL_STOP", terminality="terminal",
        )
    return entries

# SCENA canonical-output codes. Registry codes are the canonicalisation error
# normalisation registry (error_normalisation.py) plus the overlay cycle code;
# pass-mapped codes are the authoritative alias targets of X5 diagnostics.
WS7_SCENA_REGISTRY_CODES: frozenset[str] = frozenset({
    'SCENA_VALIDATION_FAILED',
    'EXPANSION_CYCLE_DETECTED',
    'METADATA_TYPE_INVALID',
    'SCENA_UNKNOWN_ERROR',
    'SCENA_EXPANSION_ERROR',
    'SCENA_EXPANSION_CYCLE_DETECTED',
})

WS7_SCENA_PASS_MAPPED_CODES: frozenset[str] = frozenset({
    'SCENA_METADATA_REQUIRED_FIELD_MISSING',
    'SCENA_METADATA_TYPE_MISMATCH',
    'SCENA_METADATA_INVALID_STRUCTURE',
    'SCENA_STAGE_CONFIG_MISSING_REQUIRED',
    'SCENA_STAGE_CONFIG_TYPE_MISMATCH',
    'SCENA_STAGE_CONFIG_INVALID_FIELD',
    'SCENA_STAGE_METADATA_TYPE_MISMATCH',
    'SCENA_STAGE_METADATA_INVALID',
    'SCENA_OVERLAY_TYPE_MISMATCH',
    'SCENA_OVERLAY_INVALID_PATCH',
})

# X5 diagnostic identity population (AD-4; WS7_X5_KNOWN_CODES in
# canonicalisation.passes.error_normalisation is the runtime gate; these are
# their taxonomy entries as Layer B identities preserved through
# canonicalisation).
WS7_X5_TAXONOMY_CODES: frozenset[str] = frozenset({
    'X5-VAL-001',
    'X5-VAL-002',
    'X5-VAL-003',
    'X5-VAL-004',
    'X5-VAL-010',
    'X5-REF-001',
    'X5-REF-002',
    'X5-REF-003',
})

def _ws7_scena_entries() -> dict[str, TaxonomyEntry]:
    entries: dict[str, TaxonomyEntry] = {}
    for code in sorted(WS7_SCENA_REGISTRY_CODES):
        entries[code] = _ws7_entry(
            code, "validation_authoring", "scena_canonical_registry",
            "scena_canonicalisation",
            "chorais/scena/canonicalisation/passes/error_normalisation.py",
        )
    pass_mapped_evidence = {
        "SCENA_METADATA_REQUIRED_FIELD_MISSING": "chorais/scena/validation/passes/metadata_validation.py",
        "SCENA_METADATA_TYPE_MISMATCH": "chorais/scena/validation/passes/metadata_validation.py",
        "SCENA_METADATA_INVALID_STRUCTURE": "chorais/scena/validation/passes/metadata_validation.py",
        "SCENA_STAGE_CONFIG_MISSING_REQUIRED": "chorais/scena/validation/passes/stage_validation.py",
        "SCENA_STAGE_CONFIG_TYPE_MISMATCH": "chorais/scena/validation/passes/stage_validation.py",
        "SCENA_STAGE_CONFIG_INVALID_FIELD": "chorais/scena/validation/passes/stage_validation.py",
        "SCENA_STAGE_METADATA_TYPE_MISMATCH": "chorais/scena/validation/passes/stage_validation.py",
        "SCENA_STAGE_METADATA_INVALID": "chorais/scena/validation/passes/stage_validation.py",
        "SCENA_OVERLAY_TYPE_MISMATCH": "chorais/scena/validation/passes/overlay_expansion_prevalidation.py",
        "SCENA_OVERLAY_INVALID_PATCH": "chorais/scena/validation/passes/overlay_expansion_prevalidation.py",
    }
    pass_mapped_original = {
        "SCENA_METADATA_REQUIRED_FIELD_MISSING": "X5-VAL-001",
        "SCENA_METADATA_TYPE_MISMATCH": "X5-VAL-002",
        "SCENA_STAGE_CONFIG_MISSING_REQUIRED": "X5-VAL-001",
        "SCENA_STAGE_CONFIG_TYPE_MISMATCH": "X5-VAL-002",
        "SCENA_STAGE_CONFIG_INVALID_FIELD": "X5-VAL-003",
        "SCENA_STAGE_METADATA_TYPE_MISMATCH": "X5-VAL-002",
        "SCENA_OVERLAY_TYPE_MISMATCH": "X5-VAL-002",
    }
    for code in sorted(WS7_SCENA_PASS_MAPPED_CODES):
        entries[code] = _ws7_entry(
            code, "validation_authoring", "scena_validation_pass",
            "scena_validation", pass_mapped_evidence[code],
            original_code=pass_mapped_original.get(code),
            legacy_aliases=WS7_SCENA_PASS_ALIASES.get(code, ()),
        )
    x5_category = {
        "X5-VAL-001": "scena_field_validation",
        "X5-VAL-002": "scena_field_validation",
        "X5-VAL-003": "scena_field_validation",
        "X5-VAL-004": "scena_field_validation",
        "X5-VAL-010": "scena_field_validation",
        "X5-REF-001": "scena_reference_resolution",
        "X5-REF-002": "scena_reference_resolution",
        "X5-REF-003": "scena_reference_resolution",
    }
    for code in sorted(WS7_X5_TAXONOMY_CODES):
        family = (
            "binding_resolution" if code.startswith("X5-REF-") else "validation_authoring"
        )
        entries[code] = _ws7_entry(
            code, family, x5_category[code], "scena_validation",
            "chorais/scena/validation/errors.py",
        )
    return entries

# Orchestration error-classification catalog codes (Layer B diagnostic
# identities; authoritative source is
# orchestration_surface.py:_ERROR_CLASSIFICATION_CATALOG — the fixture suite
# asserts equality with the live catalog rather than importing it, to avoid
# an import cycle).
WS7_ORCHESTRATION_CLASSIFICATION_CODES: dict[str, tuple[str, ...]] = {
    'scena_error': (
        'internal_engine_error',
        'invalid_scena_lowering',
        'invalid_stage_execution',
        'invalid_transition_evaluation',
        'scena_error',
    ),
    'provider_error': (
        'provider_internal_error',
        'provider_invalid_response',
        'provider_timeout',
        'provider_unavailable',
    ),
    'retry_error': (
        'non_retryable_error',
        'retry_exhausted',
        'retryable_error',
    ),
    'governance_violation': (
        'authority_missing',
        'capability_missing',
        'provider_access_denied',
        'no_valid_provider_path',
        'registry_object_invalid',
        'memory_access_denied',
        'context_access_denied',
        'memory_context_governance_failure',
        'metadata_override_denied',
        'replay_override_denied',
        'forbidden_operation',
    ),
    'safety_violation': (
        'safety_posture_violation',
        'unsafe_operation',
        'unsafe_provider',
    ),
    'memory_context_error': (
        'context_merge_error',
        'context_missing_key',
        'memory_scope_violation',
    ),
    'transition_error': (
        'invalid_transition_target',
        'multiple_transitions_match',
        'no_transitions_match',
        'transition_error',
    ),
    'system_error': (
        'host_shutdown',
        'system_shutdown',
    ),
}

WS7_ORCHESTRATION_FAMILIES: dict[str, CanonicalErrorFamily] = {
    'scena_error': "validation_authoring",
    'provider_error': "provider_tool",
    'retry_error': "execution_orchestration",
    'governance_violation': "governance_admission",
    'safety_violation': "governance_admission",
    'memory_context_error': "execution_orchestration",
    'transition_error': "execution_orchestration",
    'system_error': "execution_orchestration",
}

WS7_ORCHESTRATION_CATEGORIES: dict[str, str] = {
    'scena_error': "scena_error_classification",
    'provider_error': "provider_error_classification",
    'retry_error': "retry_classification",
    'governance_violation': "governance_violation_classification",
    'safety_violation': "safety_violation_classification",
    'memory_context_error': "memory_context_error_classification",
    'transition_error': "transition_error_classification",
    'system_error': "system_error_classification",
}

def _ws7_orchestration_entries() -> dict[str, TaxonomyEntry]:
    entries: dict[str, TaxonomyEntry] = {}
    for classification, codes_ in WS7_ORCHESTRATION_CLASSIFICATION_CODES.items():
        for code in codes_:
            governance_effect = "admission_refusal" if classification in (
                "governance_violation", "safety_violation"
            ) else "none"
            recoverability = "undetermined"
            if code == "retryable_error":
                recoverability = "RETRYABLE_DETERMINISTIC"
            elif code in ("non_retryable_error", "retry_exhausted"):
                recoverability = "FAIL_STOP"
            entries[code] = _ws7_entry(
                code, WS7_ORCHESTRATION_FAMILIES[classification],
                WS7_ORCHESTRATION_CATEGORIES[classification],
                "orchestration_surface",
                "chorais/runtime/orchestration_surface.py:_ERROR_CLASSIFICATION_CATALOG",
                governance_effect=governance_effect,
                handler_eligibility=(
                    "ineligible" if governance_effect == "admission_refusal" else "undetermined"
                ),
                recoverability=recoverability,
            )
    return entries

# Legacy diagnostic aliases (canonical owner -> legacy identities). Every
# alias record is grounded in an authoritative in-repo table:
#   - raw MCP codes: MCPErrorCodeMapping.MAPPINGS (unified_error_mapping.py)
#   - X5 codes: validation-pass code_map tables (metadata/stage/overlay)
#   - GovernanceBlockedError: chorais/runtime/errors.py:136
# MCP raw codes are Layer B identities whose canonical owner is their alias
# target; they deliberately have no taxonomy entry of their own (one owner).
WS7_MCP_RAW_ALIASES: dict[str, tuple[str, ...]] = {
    "runtime.schema.invalid_envelope": ("invalid_envelope", "malformed_envelope"),
    "runtime.schema.invalid_arguments": ("invalid_arguments", "schema_error"),
    "runtime.binding.capability_mismatch": ("tool_not_found", "capability_mismatch"),
    "runtime.binding.provider_not_found": ("provider_not_found",),
    "runtime.binding.provider_disabled": ("provider_disabled",),
    "runtime.provider.unreachable": (
        "server_unreachable", "connection_error", "timeout", "provider_error",
    ),
    "runtime.replay.malformed_metadata": ("replay_malformed", "replay_metadata_missing"),
    "runtime.execution.invocation_failed": (
        "execution_failed", "invocation_failed", "tool_execution_error",
    ),
}

WS7_SCENA_PASS_ALIASES: dict[str, tuple[str, ...]] = {
    "SCENA_METADATA_REQUIRED_FIELD_MISSING": ("X5-VAL-001",),
    "SCENA_METADATA_TYPE_MISMATCH": ("X5-VAL-002",),
    "SCENA_STAGE_CONFIG_MISSING_REQUIRED": ("X5-VAL-001",),
    "SCENA_STAGE_CONFIG_TYPE_MISMATCH": ("X5-VAL-002",),
    "SCENA_STAGE_CONFIG_INVALID_FIELD": ("X5-VAL-003",),
    "SCENA_STAGE_METADATA_TYPE_MISMATCH": ("X5-VAL-002",),
    "SCENA_OVERLAY_TYPE_MISMATCH": ("X5-VAL-002",),
}

WS7_CANONICAL_ERROR_ALIASES: dict[str, tuple[str, ...]] = {
    **WS7_MCP_RAW_ALIASES,
    **WS7_SCENA_PASS_ALIASES,
    "runtime.governance.blocked": ("GovernanceBlockedError",),
}

# Pass-scoped authoritative reality: one X5 diagnostic can be canonicalised to
# different SCENA codes depending on the validation pass (metadata vs stage vs
# overlay). Only these codes may appear under multiple canonical owners.
WS7_PASS_SCOPED_MULTI_OWNER_ALIASES: frozenset[str] = frozenset({
    "X5-VAL-001", "X5-VAL-002", "X5-VAL-003",
})

# Typed error classes recorded as legacy aliases of their authoritative
# error_code (chorais/runtime/errors.py:136).
WS7_TYPED_ERROR_CLASS_ALIASES: frozenset[str] = frozenset({
    "GovernanceBlockedError",
})

def _ws7_build_taxonomy() -> dict[str, TaxonomyEntry]:
    entries: dict[str, TaxonomyEntry] = {}
    for builder in (
        _ws7_runtime_entries,
        _ws7_registry_e_entries,
        _ws7_emr_entries,
        _ws7_scena_entries,
        _ws7_orchestration_entries,
    ):
        for code, entry in builder().items():
            if code in entries:
                raise ValueError(f"duplicate canonical taxonomy owner: {code}")
            entries[code] = entry
    return entries


CANONICAL_ERROR_TAXONOMY: dict[str, TaxonomyEntry] = _ws7_build_taxonomy()

# Legacy diagnostic vocabularies documented as vocabularies (no code
# equivalence fabricated): ProviderErrorType (providers/models.py) and
# ReplayFailureType (replay_contract.py).
WS7_DIAGNOSTIC_VOCABULARIES: dict[str, dict[str, object]] = {
    "ProviderErrorType": {
        "values": (
            "rate_limit", "timeout", "invalid_request", "backend_error", "unknown",
        ),
        "family": "provider_tool",
        "evidence_source": "chorais/providers/models.py:ProviderErrorType",
    },
    "ReplayFailureType": {
        "values": (
            "replay_admissibility_failure", "provenance_mismatch",
            "determinism_violation", "equivalence_failure", "simulation_failure",
            "journal_reuse_failure",
        ),
        "family": "integrity_replay",
        "evidence_source": "chorais/runtime/replay_contract.py:ReplayFailureType",
    },
}


def canonical_family_for_code(code: str) -> CanonicalErrorFamily | None:
    """Return the canonical taxonomy family for a code, else ``None``.

    Exact lexicon hit first; otherwise prefix derivation (covers dynamically
    composed codes); otherwise ``None`` — callers must treat ``None`` as an
    explicitly unmapped code, not fabricate a family.
    """
    normalized = str(code).strip()
    entry = CANONICAL_ERROR_TAXONOMY.get(normalized)
    if entry is not None:
        return entry["family"]
    return _ws7_derive_family(normalized)


def taxonomy_entry_for_code(code: str) -> TaxonomyEntry | None:
    """Return the taxonomy entry for a code, or ``None`` if unmapped.

    An exact lexicon hit returns the recorded entry. An unrecorded code that
    matches a family prefix rule returns a derived entry (original/alias
    fields absent, classification ``prefix_derived`` via
    ``describe_canonical_error``). Anything else returns ``None`` — no
    fabricated entry.
    """
    normalized = str(code).strip()
    entry = CANONICAL_ERROR_TAXONOMY.get(normalized)
    if entry is not None:
        return entry
    family = _ws7_derive_family(normalized)
    if family is None:
        return None
    category = _ws7_derive_category(normalized) or "runtime_error"
    governance_effect = "none"
    handler = "undetermined"
    terminality = "undetermined"
    severity = "error"
    if normalized.startswith(WS7_GOVERNANCE_REFUSAL_PREFIXES):
        governance_effect = "admission_refusal"
        handler = "ineligible"
    if normalized in WS7_GOVERNANCE_FATAL_CODES:
        governance_effect = "governance_fatal"
        handler = "ineligible"
        terminality = "terminal"
        severity = "critical"
    return _ws7_entry(
        normalized, family, category, "runtime",
        "chorais/runtime/error_registry.py:WS7_FAMILY_PREFIX_RULES",
        severity=severity, governance_effect=governance_effect,
        handler_eligibility=handler, terminality=terminality,
    )


def describe_canonical_error(code: str) -> dict[str, object]:
    """Describe a code's identity with an explicit classification.

    ``identity_classification`` is one of ``canonical`` (recorded lexicon
    entry), ``prefix_derived`` (rule-derived entry, no recorded aliases) or
    ``unknown_unmapped`` (explicit unknown; no fabricated fields). This is
    the machine-readable unknown classification required by commission
    fixture F04.
    """
    normalized = str(code).strip()
    entry = CANONICAL_ERROR_TAXONOMY.get(normalized)
    if entry is not None:
        classification = "canonical"
    else:
        entry = taxonomy_entry_for_code(normalized)
        classification = "prefix_derived" if entry is not None else "unknown_unmapped"
    return {
        "schema_version": WS7_ERROR_TAXONOMY_SCHEMA_VERSION,
        "code": normalized,
        "identity_classification": classification,
        "taxonomy_entry": entry,
        "family": entry["family"] if entry is not None else None,
    }


def validate_taxonomy_entries(
    entries: object,
    *,
    allow_pass_scoped_multi_owner: bool = True,
) -> tuple[str, ...]:
    """Validate a taxonomy population; return violations (empty = valid).

    Accepts any mapping of canonical_code -> entry so conflicting candidate
    populations can be tested explicitly (fixture F06). The live lexicon is
    validated by ``validate_taxonomy``.
    """
    violations: list[str] = []
    try:
        items = list(entries.items())  # type: ignore[attr-defined]
    except AttributeError:
        return ("entries is not a mapping",)
    alias_owners: dict[str, set[str]] = {}
    seen: dict[str, str] = {}
    for code, entry in items:
        if code in seen:
            violations.append(
                f"duplicate canonical owner: {code!r} (also owned by {seen[code]!r})"
            )
            continue
        seen[code] = code
        if entry.get("canonical_code") != code:
            violations.append(f"entry key/code mismatch: {code!r}")
        if entry.get("family") not in WS7_CANONICAL_ERROR_FAMILIES:
            violations.append(f"invalid family for {code!r}")
        if entry.get("severity") not in WS7_SEVERITY_V5_VOCABULARY:
            violations.append(f"invalid severity for {code!r}")
        if entry.get("terminality") not in WS7_TERMINALITY_VOCABULARY:
            violations.append(f"invalid terminality for {code!r}")
        if entry.get("handler_eligibility") not in WS7_HANDLER_ELIGIBILITY_VOCABULARY:
            violations.append(f"invalid handler_eligibility for {code!r}")
        if entry.get("governance_effect") not in WS7_GOVERNANCE_EFFECT_VOCABULARY:
            violations.append(f"invalid governance_effect for {code!r}")
        if entry.get("schema_version") != WS7_ERROR_TAXONOMY_SCHEMA_VERSION:
            violations.append(f"invalid schema_version for {code!r}")
        for alias in entry.get("legacy_aliases", ()):
            if not isinstance(alias, str) or not alias.strip():
                violations.append(f"empty alias on {code!r}")
                continue
            alias_owners.setdefault(alias, set()).add(code)
    for alias, owners in sorted(alias_owners.items()):
        if len(owners) > 1:
            if not (allow_pass_scoped_multi_owner and owners <= {
                *[c for c, e in items if alias in e.get("legacy_aliases", ())]
            } and alias in WS7_PASS_SCOPED_MULTI_OWNER_ALIASES):
                violations.append(
                    f"alias {alias!r} claimed by multiple owners: {sorted(owners)!r}"
                )
    return tuple(violations)


def validate_taxonomy() -> tuple[str, ...]:
    """Validate the live lexicon; empty result means the taxonomy is sound."""
    violations = list(validate_taxonomy_entries(CANONICAL_ERROR_TAXONOMY))
    if violations:
        return tuple(violations)
    # Alias resolvability: aliases must resolve to a recorded canonical owner,
    # be an MCP raw diagnostic (owner = alias target) or be a typed error
    # class name recorded against its authoritative error_code.
    mcp_raw = {a for aliases in WS7_MCP_RAW_ALIASES.values() for a in aliases}
    for code, entry in CANONICAL_ERROR_TAXONOMY.items():
        for alias in entry["legacy_aliases"]:
            if (
                alias in CANONICAL_ERROR_TAXONOMY
                or alias in mcp_raw
                or alias in WS7_TYPED_ERROR_CLASS_ALIASES
            ):
                continue
            violations.append(f"unresolvable alias {alias!r} on {code!r}")
    # AD-4 gate: all eight known X5 codes must be recorded.
    missing_x5 = sorted(WS7_X5_TAXONOMY_CODES - set(CANONICAL_ERROR_TAXONOMY))
    for code in missing_x5:
        violations.append(f"missing X5 taxonomy entry: {code!r}")
    return tuple(violations)