"""Public bootstrap execution entrypoints (X.5.4.10.C).

This module exposes the official source-to-runtime APIs:
- ``run_chord_file(path, *, encoding='utf-8', query=None, memory_backend=None, memory_db_path=None)``
- ``run_chord_source(source, *, filename=None, query=None, memory_backend=None, memory_db_path=None)``

Deterministic pipeline:
    source -> canonical scena -> runtime context -> executable plan -> runtime loop

Error surface:
- Ingestion/build errors: canonical ingestion family from ``chord.errors``
  (most commonly ``ChordIRError``).
- Runtime execution failures: ``ChordRuntimeError``.
"""

from __future__ import annotations

import os
from dataclasses import dataclass, replace
from datetime import datetime, timezone
from pathlib import Path
from types import MappingProxyType, SimpleNamespace
from typing import Any, Mapping

from chord.bootstrap.chord_to_scena import chord_to_scena
from chord.errors import ChordIRError, ChordRuntimeError
from chorais.execution.evaluators.contract import EvaluatorContext, EvaluatorMetadata
from chorais.execution.governor.runtime import GovernorRuntime
from chorais.execution.precedence_engine import (
    EvaluatorSignal,
    PrecedenceArbitrationEngine,
    PrecedenceResultState,
)
from chorais.scena.canonical import (
    CanonicalOrigin,
    CanonicalScena,
    CanonicalStage,
    CanonicalTransition,
)
from chorais.runtime.stage_executor import StageExecutor, DefaultStageExecutor
from chorais.runtime.tool_invoker import DefaultToolInvoker
from chorais.runtime.memory_adapter import DefaultMemoryAdapter, InMemoryBackend
from chorais.runtime.sqlite_scope_backend import SQLiteScopeBackend
from chorais.runtime.predicate_evaluator import DefaultPredicateEvaluator
from chorais.runtime.ollama_workspace_bridge import OllamaWorkspaceBridge
from chorais.runtime.provider_adapter import DefaultProviderAdapter
from chorais.runtime.provider_backed_tools import ProviderBackedWorkspaceAdapter
from chorais.runtime.tool_governance import DefaultToolGovernanceEnforcer
from chorais.execution.shim_lifecycle_bridge import (
    RegistryShimForbiddenError,
    ShimLifecycleContext,
    ShimLifecycleViolation,
    evaluate_shim_lifecycle_authoritative,
)
from chorais.governance_metadata_family import ensure_canonical_governance_metadata
from chorais.governor.models import GovernorDecision, TokenUsage
from chorais.runtime.context_builder import RuntimeContext, build_runtime_context
from chorais.runtime.executable_plan import ExecutablePlanBuilder
from chorais.runtime.governance_provider_pipe_contract import parse_governance_schema_version
from chorais.runtime.governance_defaults import (
    resolve_runtime_governance_posture,
    runtime_governance_defaults_from_mapping,
)
from chorais.runtime.runtime_classes import (
    build_runtime_steps_from_plan,
    canonical_error,
    CapabilityProfile,
    NextStep,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeGovernanceMetadata,
    RuntimeState,
    StageResult,
)
from chorais.runtime.runtime_loop import RuntimeResult, DefaultRuntimeLoop
from chorais.runtime.runtime_loop_observability import RuntimeObservabilityReport

from chord.bootstrap.observability import TraceEventCountingToolObserver


class _BootstrapPermissiveGovernorBackend:
    """Deterministic permissive backend for bootstrap governor checks."""

    def evaluate_token_budget(self, usage: TokenUsage, _budget: Any) -> GovernorDecision:
        return GovernorDecision(
            is_allowed=True,
            reason="allowed",
            token_usage=usage,
            metadata={"phase": "token_budget", "violations": []},
            timestamp=datetime.now(timezone.utc),
        )

    def evaluate_concurrency(self, current_count: int, _limit: Any) -> GovernorDecision:
        return GovernorDecision(
            is_allowed=True,
            reason="allowed",
            concurrency_count=current_count,
            metadata={"phase": "concurrency", "violations": []},
            timestamp=datetime.now(timezone.utc),
        )

    def evaluate_rate_limit(self, current_count: int, _limit: Any) -> GovernorDecision:
        return GovernorDecision(
            is_allowed=True,
            reason="allowed",
            rate_limit_count=current_count,
            metadata={"phase": "rate_limit", "violations": []},
            timestamp=datetime.now(timezone.utc),
        )


def _bootstrap_governor_runtime_context(
    context: PersonaRuntimeContext,
    usage: TokenUsage,
) -> Any:
    """Build minimal execution context required by GovernorRuntime."""
    provider_name = usage.provider_name or "bootstrap"
    return SimpleNamespace(
        scena_context=SimpleNamespace(
            resources_effective_ir=SimpleNamespace(name="BootstrapScena"),
            governor_config={
                "backend_name": "bootstrap_permissive",
                "token_budget": {"max_total_tokens": 10_000_000},
                "concurrency_limit": {"max_concurrent_requests": 1000},
                "rate_limit": {"max_requests": 1_000_000, "window_seconds": 60},
            },
        ),
        registry=SimpleNamespace(governors={"bootstrap_permissive": _BootstrapPermissiveGovernorBackend()}),
        metadata={"governor": {}},
        provider_context=SimpleNamespace(active_provider=provider_name),
        current_concurrency=0,
        current_rate_count=0,
    )


def _resolve_unified_bootstrap_governance(
    context: PersonaRuntimeContext,
) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    """Resolve governance metadata from canonical bootstrap schema.

    Canonical schema:
        context.initial_payload["metadata"]["governance"]
    """
    payload = context.initial_payload
    if not isinstance(payload, Mapping):
        return {}, None

    metadata = payload.get("metadata")
    if not isinstance(metadata, Mapping):
        return {}, None

    if "governance_metadata" in metadata:
        return None, {
            "code": "bootstrap.governance.invalid_metadata",
            "reason": "deprecated_field",
            "details": {
                "deprecated_field": "governance_metadata",
                "required_field": "governance",
            },
            "message": "Governance metadata uses deprecated field; use metadata['governance']",
        }

    governance = metadata.get("governance")
    if governance is not None and not isinstance(governance, Mapping):
        return None, {
            "code": "bootstrap.governance.invalid_metadata",
            "reason": "invalid_structure",
            "details": {},
            "message": "Governance metadata is malformed",
        }

    governance_map = dict(governance) if isinstance(governance, Mapping) else {}
    if not governance_map:
        defaults = runtime_governance_defaults_from_mapping(
            {
                "default_governance_schema_version": context.default_governance_schema_version,
                "default_governanceMetadata": dict(context.default_governanceMetadata),
            }
        )
        posture = resolve_runtime_governance_posture(
            explicit_governance_schema_version=None,
            explicit_governance_metadata=None,
            defaults=defaults,
            governance_profile_id=context.governance_profile_id,
            namespace="chord.bootstrap",
            policy_set=context.governance_profile_id,
        )
        if posture.governance_schema_version:
            return dict(posture.governanceMetadata), None
        # G3-R1 runtime context compatibility: ungoverned bootstrap contexts are
        # valid when no explicit governance or defaults are present.
        return {}, None

    if any(key in governance_map for key in ("profile_id", "policy_set", "governance_profile_id")):
        return None, {
            "code": "bootstrap.governance.invalid_metadata",
            "reason": "deprecated_field",
            "details": {
                "deprecated_fields": [
                    key for key in ("profile_id", "policy_set", "governance_profile_id") if key in governance_map
                ],
                "required_fields": [
                    "governanceId",
                    "governance_schema_version",
                    "namespace",
                    "policySet",
                ],
            },
            "message": "Governance metadata contains deprecated bootstrap fields",
        }
    try:
        # G3-C2 compatibility surface cleanup: bootstrap governance uses only
        # explicit canonical metadata and never infers legacy profile/policy ids.
        return dict(ensure_canonical_governance_metadata(governance_map, context="chord.bootstrap")), None
    except ValueError as exc:
        return None, {
            "code": "bootstrap.governance.invalid_metadata",
            "reason": "invalid_structure",
            "details": {"cause": str(exc)},
            "message": "Governance metadata is malformed",
        }


@dataclass(slots=True)
class _GovernedBootstrapStageExecutor:
    """Governance gate + pluggable executor delegation.
    
    Flow:
      1. Validate governance metadata (gates execution)
      2. Check token budget, concurrency, rate limits (gates execution)
      3. If all gates pass → delegate to stage_executor for real work
      4. Governance is NEVER weakened; gates are authoritative
    
    This preserves all governance enforcement while enabling real execution
    through any StageExecutor implementation (DefaultStageExecutor, mocks, etc.)
    """

    governor_runtime: GovernorRuntime
    stage_executor: StageExecutor  # Protocol-based: any StageExecutor implementation

    def execute(
        self,
        context: PersonaRuntimeContext,
        plan: Any,
        state: RuntimeState,
        stage_id: str,
    ) -> StageResult:
        """Execute a stage with mandatory governance enforcement."""
        governance, governance_error = _resolve_unified_bootstrap_governance(context)
        if governance is None:
            assert governance_error is not None
            error = canonical_error(
                code=str(governance_error.get("code", "bootstrap.governance.missing_metadata")),
                origin="bootstrap_governance",
                message=str(governance_error.get("message", "Governance metadata is required but missing")),
                metadata={"stage_id": stage_id, "reason": governance_error.get("reason", "missing_metadata"), **dict(governance_error.get("details", {}))},
            )
            return StageResult(status="error", errors=[error])

        # Create a minimal TokenUsage for governance check
        # Bootstrap is single-provider, single-tool environment
        usage = TokenUsage(
            input_tokens=1,
            output_tokens=0,
            total_tokens=1,
            provider_name=next(iter(context.capability_profile.providers or ["bootstrap"]), "bootstrap"),
        )

        # Check governance gate - this enforces token budget, concurrency, rate limits
        governor_context = _bootstrap_governor_runtime_context(context, usage)
        governance_decision = self.governor_runtime.check_and_gate(governor_context, usage)
        if not governance_decision.is_allowed:
            error = canonical_error(
                code="bootstrap.governance.execution_denied",
                origin="bootstrap_governance",
                message=f"Governance denied stage execution: {governance_decision.reason}",
                metadata={
                    "stage_id": stage_id,
                    "reason": governance_decision.reason,
                    "violations": governance_decision.metadata.get("violations", []),
                },
            )
            return StageResult(status="error", errors=[error])

        # Governance checks passed - delegate to real executor
        # (All governance gates have been validated above; execution is authorized)
        return self.stage_executor.execute(context, plan, state, stage_id)

@dataclass(slots=True)
class _GovernedBootstrapTransitionRouter:
    """Governance-enforced transition router for bootstrap execution.
    
    Ensures all transitions are subject to:
    - Precedence arbitration (no ambiguous transitions)
    - Shim lifecycle enforcement (no forbidden/removed provider transitions)
    - Deterministic outcome selection
    """

    precedence_engine: PrecedenceArbitrationEngine

    def route(
        self,
        *,
        context: PersonaRuntimeContext,
        plan: Any,
        state: RuntimeState,
        stage_result: StageResult,
    ) -> NextStep:
        """Route to next stage with mandatory governance enforcement."""
        outgoing = tuple(plan.transition_graph.get(state.current_stage_id, ()))
        
        if not outgoing:
            return NextStep(kind="terminate_success", termination_reason="normal_no_transitions")

        # Error-result routing guard (ALPHA-DEMO:4 FAT-1): the pinned
        # DefaultTransitionRouter refuses to progress past an error stage
        # result unless an error-class transition exists; mirror that refusal
        # here so bootstrap routing cannot silently continue (and terminal
        # output bindings cannot execute) after a failed invocation.
        if str(getattr(stage_result, "status", "")) == "error":
            error_candidates = tuple(
                transition
                for transition in outgoing
                if bool(getattr(transition, "on_error", False))
                or str(getattr(getattr(transition, "predicate_ir", None), "kind", "")) == "error"
            )
            if not error_candidates:
                return NextStep(
                    kind="terminate_error",
                    termination_reason="unhandled_error",
                    routing_metadata={
                        "stage_id": str(state.current_stage_id or ""),
                        "status": "error",
                        "message": "Bootstrap routing refused to progress after error stage result (no error-class outgoing transition)",
                    },
                )
            outgoing = error_candidates
        
        # Sort transitions deterministically: first by priority, then by transition_id
        ordered = sorted(
            outgoing,
            key=lambda t: (getattr(t, "priority", 0), getattr(t, "transition_id", "")),
        )

        if len(ordered) > 1:
            signals: list[EvaluatorSignal] = []
            for t in ordered:
                transition_id = str(
                    getattr(t, "transition_id", "")
                    or getattr(t, "to_stage_id", "")
                    or "unknown-transition"
                )
                signals.append(
                    EvaluatorSignal(
                        evaluator_name="precedence",
                        diagnostics=(),
                        provider_id=transition_id,
                        persona_id=context.persona_id,
                        node_id=str(state.current_stage_id or ""),
                        transformed_subject={
                            "transition_id": getattr(t, "transition_id", None),
                            "priority": getattr(t, "priority", 0),
                            "to_stage_id": getattr(t, "to_stage_id", None),
                        },
                    )
                )
            metadata = EvaluatorMetadata(provenance_metadata={"source_type": "workspace"})
            eval_context = EvaluatorContext(
                workspace_id=context.persona_id,
                posture="bootstrap",
                security_level="authorized",
            )
            result = self.precedence_engine.arbitrate(
                signals=signals,
                metadata=metadata,
                context=eval_context,
            )
            if result.terminal_state != PrecedenceResultState.DOMINANT or result.authoritative_outcome is None:
                return NextStep(
                    kind="terminate_error",
                    termination_reason="precedence_conflict",
                    routing_metadata={
                        "stage_ids": [getattr(t, "to_stage_id", None) for t in ordered],
                        "precedence_state": str(result.terminal_state),
                        "message": "Bootstrap stage execution blocked by authoritative precedence conflict",
                        "diagnostics": result.diagnostic_details,  # Include structured diagnostics
                    },
                )
            dominant_transition_id = str(result.authoritative_outcome.details.get("provider_id") or "")
            dominant_transition = next(
                (
                    t
                    for t in ordered
                    if str(
                        getattr(t, "transition_id", "")
                        or getattr(t, "to_stage_id", "")
                        or "unknown-transition"
                    )
                    == dominant_transition_id
                ),
                None,
            )
            if dominant_transition is None:
                return NextStep(
                    kind="terminate_error",
                    termination_reason="precedence_conflict",
                    routing_metadata={
                        "stage_ids": [getattr(t, "to_stage_id", None) for t in ordered],
                        "precedence_state": str(result.terminal_state),
                        "message": "Bootstrap stage execution blocked by unresolved authoritative precedence winner",
                    },
                )
            next_stage_id = str(getattr(dominant_transition, "to_stage_id", ""))
            selected_transition = dominant_transition
        else:
            next_stage_id = str(getattr(ordered[0], "to_stage_id", ""))
            selected_transition = ordered[0]

        if not next_stage_id:
            return NextStep(kind="terminate_error", termination_reason="invalid_transition")

        # Enforce shim lifecycle check on the target stage
        target_stage = plan.stages_by_id.get(next_stage_id) if hasattr(plan, "stages_by_id") else None
        if target_stage is not None:
            try:
                shim_context = ShimLifecycleContext(
                    category="stages",
                    entry_name=next_stage_id,
                    boundary="bootstrap_transition",
                    source_type="bootstrap",
                    lifecycle_stage=getattr(target_stage, "lifecycle_stage", "active"),
                )
                evaluate_shim_lifecycle_authoritative(
                    {
                        "source_type": getattr(target_stage, "source_type", "bootstrap"),
                        "shim_used": getattr(target_stage, "shim_used", False),
                    },
                    shim_context,
                )
            except (RegistryShimForbiddenError, ShimLifecycleViolation) as exc:
                return NextStep(
                    kind="terminate_error",
                    termination_reason="lifecycle_violation",
                    routing_metadata={
                        "stage_id": next_stage_id,
                        "violation_stage": getattr(exc, "stage", "forbidden"),
                        "violation_entry": getattr(exc, "entry_name", next_stage_id),
                    },
                )

        # WU-6 (A5/D5): attribute the executed transition so the runtime loop's
        # canonical state-advance digest chain can record the lossless carrier
        # (predicate IR + priority) of the transition the router selected.
        return NextStep(
            kind="next_stage",
            next_stage_id=next_stage_id,
            routing_metadata={
                "transition_id": str(getattr(selected_transition, "transition_id", "") or ""),
                "route_kind": "bootstrap",
            },
        )



def _to_persona_runtime_context(runtime_context: RuntimeContext) -> PersonaRuntimeContext:
    """Convert deterministic RuntimeContext -> deterministic PersonaRuntimeContext."""
    provider_names = sorted(str(k) for k in runtime_context.provider_registry.keys())
    tool_names = sorted(str(k) for k in runtime_context.tool_registry.keys())
    memory_scopes = sorted(str(k) for k in runtime_context.memory_registry.keys())

    # RC-WS5A-TOOL-BINDING-01 (Option C identity-namespace join,
    # AUTHORITY-CHORAIS-MVP-ER-01-RC-WS5A-OPTION-C-PROVIDER-IDENTITY-BINDING-
    # IMPLEMENTATION-COMMISSION-01): the providers-block map keys and the
    # authored inner provider_id VALUES form two namespaces that never joined;
    # bound-tool provider discovery/registration consumes only this profile,
    # so authored value identities (e.g. "provider.default") were invisible to
    # the plain CLI. Join the EBC-1B-accepted declared value identities into
    # the runtime identity population: (a) inner provider_id values declared
    # inside providers-block entries, and (b) authored stage/invocation-level
    # provider_id values. Collection mirrors EBC-1B accepted semantics
    # (chorais/runtime/context_builder.py): string, non-empty, and the
    # synthetic "default" (nothing authored) is exempt. When a providers block
    # exists, EBC-1B has already rejected unresolvable authored values before
    # this seam; with no block, no validation applies and the values are the
    # authored declarations themselves. No implicit substitution, no fallback:
    # identities not declared/accepted remain outside the profile and keep
    # failing membership/binding as before. Key semantics, the synthetic
    # "default"->first-key binding and governance admission are unchanged.
    declared_provider_ids: set[str] = set(provider_names)
    for registry_entry in runtime_context.provider_registry.values():
        if isinstance(registry_entry, Mapping):
            declared_provider_id = registry_entry.get("provider_id")
            if isinstance(declared_provider_id, str) and declared_provider_id:
                declared_provider_ids.add(declared_provider_id)
    for stage in runtime_context.stage_graph.values():
        stage_config = getattr(stage, "config", None)
        if not isinstance(stage_config, Mapping):
            continue
        authored_candidates = [stage_config.get("provider_id")]
        authored_candidates.extend(
            inv.get("provider_id")
            for inv in stage_config.get("invocations", ())
            if isinstance(inv, Mapping)
        )
        authored_candidates.extend(
            inv.get("provider_id")
            for inv in stage_config.get("parallel_invocations", ())
            if isinstance(inv, Mapping)
        )
        for authored_provider_id in authored_candidates:
            if (
                isinstance(authored_provider_id, str)
                and authored_provider_id
                and authored_provider_id != "default"
            ):
                declared_provider_ids.add(authored_provider_id)
    provider_identities = sorted(declared_provider_ids)

    provider_bindings: dict[str, str] = {name: name for name in provider_names}
    if provider_names and "default" not in provider_bindings:
        provider_bindings["default"] = provider_names[0]
    for provider_identity in provider_identities:
        provider_bindings.setdefault(provider_identity, provider_identity)

    memory_bindings: dict[str, str] = {scope: scope for scope in memory_scopes}

    governance = dict(runtime_context.governance)
    initial_payload = dict(runtime_context.scena_metadata)
    payload_metadata_raw = initial_payload.get("metadata")
    payload_metadata: dict[str, Any]
    if isinstance(payload_metadata_raw, Mapping):
        payload_metadata = dict(payload_metadata_raw)
    else:
        payload_metadata = {}
    payload_metadata["governance"] = dict(governance)
    initial_payload["metadata"] = payload_metadata
    execution_limits_raw = governance.get("execution_limits", {})
    execution_limits: dict[str, int] = {}
    if isinstance(execution_limits_raw, Mapping):
        for key in ("timeout_ms", "max_stages", "max_tool_calls"):
            value = execution_limits_raw.get(key)
            if isinstance(value, int) and value > 0:
                execution_limits[key] = value

    max_stages = governance.get("max_stages_executed")
    if not isinstance(max_stages, int) or max_stages <= 0:
        max_stages = execution_limits.get("max_stages", 100)

    max_depth = governance.get("max_composite_recursion_depth")
    if not isinstance(max_depth, int) or max_depth <= 0:
        max_depth = 32

    tool_denylist = governance.get("tool_denylist", [])
    # Authored Chord lists materialise as tuples; accept both so governance
    # denylists are never silently dropped (WS1 Phase 4 SP-08B).
    if not isinstance(tool_denylist, (list, tuple)):
        tool_denylist = []

    governance_metadata: dict[str, Any] = {
        "max_stages_executed": max_stages,
        "max_composite_recursion_depth": max_depth,
        "tool_allowlist": tool_names,
        "tool_denylist": sorted(str(t) for t in tool_denylist),
        "provider_allowlist": provider_identities,
        "memory_scope_permissions": memory_scopes,
    }
    # WS3-A / MVP-GOV1-01: author-facing binding-root permissions declared in
    # authored governance are carried into the governance metadata consumed
    # by the canonical resolution locus. Strictly additive: absent for
    # ungoverned contexts (default-open), never synthesised when undeclared.
    binding_root_permissions = governance.get("binding_root_permissions")
    if isinstance(binding_root_permissions, Mapping):
        governance_metadata["binding_root_permissions"] = dict(
            binding_root_permissions
        )

    return PersonaRuntimeContext(
        persona_id=f"persona:{runtime_context.scena_id}",
        correlation_id=f"corr:{runtime_context.scena_id}",
        governance_profile_id=str(governance.get("governanceId", "default")),
        initial_payload=initial_payload,
        initial_memory_handles=tuple(),
        capability_profile=CapabilityProfile(
            tools=tuple(tool_names),
            providers=tuple(provider_identities),
            memory_scopes=tuple(memory_scopes),
        ),
        provider_registry_ref=f"provider-registry:{runtime_context.scena_id}",
        randomness_seed=f"seed:{runtime_context.scena_id}",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id=f"trace:{runtime_context.scena_id}",
        execution_limits=execution_limits,
        provider_bindings=provider_bindings,
        memory_bindings=memory_bindings,
        governance_metadata=governance_metadata,
        default_governance_schema_version=runtime_governance_defaults_from_mapping(
            runtime_context.scena_metadata
        ).default_governance_schema_version,
        default_governanceMetadata=runtime_governance_defaults_from_mapping(
            runtime_context.scena_metadata
        ).default_governanceMetadata or {},
    )


def _build_persona_executor(runtime_context: RuntimeContext) -> Any:
    """Build the canonical persona-execution dependency (SF-3(b) correction).

    AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-
    DIRECTION-01 D-5 authorises the minimum dependency-wiring change that
    supplies the existing ``PersonaExecutor`` to the canonical stage executor.
    The registry materialises a deterministic ``MockProviderAdapter`` backend
    under each provider name declared by the scena (mock/injectable provider
    first; real transport remains default OFF — no live cognition transport is
    registered, and the mock's provider metadata honestly records the
    "mock" backend identity). Provider selection, governance admission and
    refusal are unaffected: resolution and admission stay inside the existing
    ``PersonaExecutor`` contract.
    """
    from chord.defaults import get_defaults
    from chorais.providers.mock_provider import MockProviderAdapter
    from chorais.providers.ollama_runtime_transport import (
        register_ollama_production_provider,
    )
    from chorais.providers.registry import ProviderRegistry
    from chorais.runtime.persona_executor import PersonaExecutor

    # Defaults subsystem wiring (AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-
    # SUBSYSTEM-INTEGRATION-COMMISSION-01, DM-M3): defaults are loaded at the
    # same time as the provider registry — one deterministic load at runtime
    # construction, outside the import-time best-effort auto-load, so a
    # malformed defaults file fails loudly here (DP-11) rather than being
    # swallowed at import. The registry supplies the persona-metadata and
    # llm-provider default layers; empty/absent defaults leave the executor
    # byte-identical.
    get_defaults().load_from_files()
    defaults_registry = get_defaults()

    registry = ProviderRegistry()
    # Providers-block declared model carriage for LIVE providers: the authored
    # providers-block entry's declared model becomes the persona-execution
    # model when the declared provider activated a live backend, so the
    # dispatched request carries the authored model and the R29 attribution
    # stays truthful. Only consulted at the terminal "default" model fallback
    # (authored declarations always win); the mock population never carries
    # declared-model entries, so its accepted "default" resolution is
    # byte-identical.
    declared_provider_models: dict[str, str] = {}
    for provider_name in sorted(str(k) for k in runtime_context.provider_registry.keys()):
        if provider_name == "ollama":
            # WP4/ALPHA-DEMO:4 fail-closed activation — the endpoint check at
            # the workspace-adapter seam already rejected an absent endpoint
            # before this builder runs; the re-check keeps the persona-executor
            # seam independently loud (no provider substitution, FAT-2).
            endpoint = str(os.environ.get("CHORAIS_OLLAMA_ENDPOINT", "")).strip()
            if not endpoint:
                raise ChordRuntimeError(
                    "Provider 'ollama' is declared but CHORAIS_OLLAMA_ENDPOINT is "
                    "not set; fail-closed activation requires an explicit endpoint "
                    "(no provider substitution is permitted)",
                    filename=getattr(runtime_context, "filename", None),
                )
            register_ollama_production_provider(
                registry,
                provider_name,
                endpoint,
                identity_version="1.0",
                timeout_seconds=float(os.environ.get("OLLAMA_TIMEOUT_SECONDS", "600")),
            )
            registry_entry = runtime_context.provider_registry.get(provider_name)
            declared_model = (
                registry_entry.get("model")
                if isinstance(registry_entry, Mapping)
                else None
            )
            if isinstance(declared_model, str) and declared_model.strip():
                declared_provider_models[provider_name] = declared_model.strip()
        else:
            registry.register(provider_name, MockProviderAdapter(), identity_version="1.0")
    return PersonaExecutor(
        registry,
        declared_provider_models=declared_provider_models,
        runtime_defaults={
            "persona_metadata": defaults_registry.get_persona_metadata_defaults(),
            "llm_providers": defaults_registry.get_llm_provider_defaults(),
        },
    )


def _build_executable_plan(runtime_context: RuntimeContext, canonical_scena: Any) -> Any:
    """Build a deterministic executable plan from canonical scena + context."""

    def _governance_resolver(_: str) -> Mapping[str, Any] | None:
        stage_policies = runtime_context.governance.get("stage_policies", {})
        if not isinstance(stage_policies, Mapping):
            stage_policies = {}
        return {"stage_policies": dict(stage_policies)}

    builder = ExecutablePlanBuilder(
        governance_resolver=_governance_resolver,
        tool_registry=dict(runtime_context.tool_registry),
    )
    persona_context = _to_persona_runtime_context(runtime_context)
    return builder.build(canonical_scena, persona_context)


def _synthesize_default_stages(host_style_scena: CanonicalScena) -> CanonicalScena:
    """Synthesize default stages for host-style scenas (backward compatibility via generation).
    
    Creates a minimal two-stage structure:
      Start (composite, no-op) -> End (terminal, output)
    
    This enables host-style scenas to execute deterministically rather than
    short-circuiting with a trivial result.
    
    Stage types are selected from supported DefaultStageExecutor types:
    - Start: "composite" with no sub-stages (acts as entry point, no-op)
    - End: "terminal" (binds outputs, normal completion)
    """
    start_stage = CanonicalStage(
        id="stage_Start",
        name="Start",
        type="composite",  # Changed from "custom" - composite with no sub-stages is a no-op
        config={"sub_stage_ids": []},  # Empty sub-stages means this is a pass-through
        index=0,
        origin=CanonicalOrigin("bootstrap_default"),
    )
    
    end_stage = CanonicalStage(
        id="stage_End",
        name="End",
        type="terminal",  # Changed from "custom" - terminal stage outputs final results
        config={"output_bindings": {}},  # Empty output bindings returns accumulated_outputs
        index=1,
        origin=CanonicalOrigin("bootstrap_default"),
    )
    
    transition = CanonicalTransition(
        from_="stage_Start",
        to="stage_End",
        type="default",
        index=0,
        origin=CanonicalOrigin("bootstrap_default"),
    )
    
    # Preserve original metadata and scena info, but add synthesized stages
    return CanonicalScena(
        name=host_style_scena.name,
        schema_version=host_style_scena.schema_version,
        scena_id=host_style_scena.scena_id,
        version=host_style_scena.version,
        stages=(start_stage, end_stage),
        transitions=(transition,),
        metadata=host_style_scena.metadata,
        trace=host_style_scena.trace,
        hash=host_style_scena.hash,
        errors=host_style_scena.errors,
    )


def run_chord_source(
    source: str,
    *,
    filename: str | None = None,
    query: str | None = None,
    memory_backend: str | None = None,
    memory_db_path: str | None = None,
) -> RuntimeResult:
    """Run Chord source end-to-end through the X.5 bootstrap pipeline with governance enforcement.
    
    Args:
        source: Chord source code
        filename: Filename for error reporting
        query: Optional query string to inject into execution context
        memory_backend: Optional explicit backend name (``in_memory`` or
            ``sqlite``). Defaults to ``CHORAIS_MEMORY_BACKEND``, then the
            default in-memory backend. SQLite persistence is strictly opt-in.
        memory_db_path: Database path for the ``sqlite`` backend. Defaults to
            ``CHORAIS_MEMORY_DB_PATH``. Required (loud failure) when the
            sqlite backend is selected; a path without an explicit backend is
            also a loud failure (no implicit backend inference).
    """
    canonical_scena = chord_to_scena(source, filename=filename)

    runtime_context = build_runtime_context(canonical_scena, filename=filename)

    # ── Governance Validation ───────────────────────────────────────────────
    if "governance_metadata" in runtime_context.scena_metadata:
        raise ChordRuntimeError(
            "Deprecated governance metadata field detected; use metadata['governance']",
            filename=filename,
        )

    governance = dict(runtime_context.governance)
    if any(key in governance for key in ("profile_id", "policy_set", "governance_profile_id")):
        # G3-R1 runtime context compatibility: preserve governed bootstrap
        # execution by canonicalizing legacy profile/policy aliases.
        profile_id = str(
            governance.get("governance_profile_id")
            or governance.get("profile_id")
            or ""
        ).strip()
        policy_set = str(
            governance.get("policy_set")
            or governance.get("policySet")
            or profile_id
            or ""
        ).strip()
        if profile_id:
            governance.setdefault("governanceId", profile_id)
        if policy_set:
            governance.setdefault("policySet", policy_set)
        governance.setdefault("namespace", "chord.bootstrap")
        governance.pop("governance_profile_id", None)
        governance.pop("profile_id", None)
        governance.pop("policy_set", None)

    # Backward compatibility: host-style scena (no stages) synthesizes default stages.
    # This enables host-style scenas to execute with a minimal two-stage structure
    # (Start -> End) rather than returning a trivial result.
    if not canonical_scena.stages:
        canonical_scena = _synthesize_default_stages(canonical_scena)
        # Rebuild runtime context with synthesized stages
        runtime_context = build_runtime_context(canonical_scena, filename=filename)

    # WS3-A / AD-16 (hosted-input carriage): a caller-supplied ``query``
    # enters the canonical binding environment as ``inputs.query``. Carriage
    # is strictly additive — an authored scena_metadata ``query`` key is
    # never silently overridden, and no other request parameter is
    # reinterpreted as a composition input.
    if query is not None and "query" not in runtime_context.scena_metadata:
        runtime_context = replace(
            runtime_context,
            scena_metadata=MappingProxyType(
                {**dict(runtime_context.scena_metadata), "query": query}
            ),
        )

    # ── WP4 (ALPHA-DEMO:4): explicit, fail-closed Ollama activation ─────────
    # A scena that declares provider "ollama" gains the ratified production
    # transport only when CHORAIS_OLLAMA_ENDPOINT is set.  Absent endpoint is a
    # loud failure: no provider substitution, no fabricated execution (FAT-2).
    # ── A2 (WS-1 Phase 3): canonical plugin-invocation bridge ──────────────
    # The workspace adapter is wrapped by the A2 plugin-invocation bridge,
    # which routes canonically admitted plugin capabilities (I-11
    # local-development policy) through the governed seam. With no admitted
    # plugins the factory returns the inner adapter unchanged.
    from chorais.runtime.plugin_invocation_bridge import (
        PluginInvocationBridge,
        create_plugin_invocation_bridge,
    )

    workspace_adapter: (
        ProviderBackedWorkspaceAdapter | OllamaWorkspaceBridge | PluginInvocationBridge
    )
    if "ollama" in runtime_context.provider_registry:
        endpoint = str(os.environ.get("CHORAIS_OLLAMA_ENDPOINT", "")).strip()
        if not endpoint:
            raise ChordRuntimeError(
                "Provider 'ollama' is declared but CHORAIS_OLLAMA_ENDPOINT is "
                "not set; fail-closed activation requires an explicit endpoint "
                "(no provider substitution is permitted)",
                filename=filename,
            )
        workspace_adapter = create_plugin_invocation_bridge(
            inner=OllamaWorkspaceBridge(
                inner=ProviderBackedWorkspaceAdapter(),
                endpoint=endpoint,
            )
        )
    else:
        workspace_adapter = create_plugin_invocation_bridge(
            inner=ProviderBackedWorkspaceAdapter()
        )

    try:
        persona_context = _to_persona_runtime_context(runtime_context)
    except Exception as exc:
        raise ChordIRError(
            str(exc) or exc.__class__.__name__,
            filename=filename,
            underlying=exc,
        ) from exc

    try:
        plan = _build_executable_plan(runtime_context, canonical_scena)
    except Exception as exc:
        raise ChordIRError(
            str(exc) or exc.__class__.__name__,
            filename=filename,
            underlying=exc,
        ) from exc

    # ── Governance-Enforced Runtime ─────────────────────────────────────────
    # Create governed executor and router with mandatory governance checks
    governor_runtime = GovernorRuntime()
    precedence_engine = PrecedenceArbitrationEngine()
    
    # ── WS3-D (D3): explicit, fail-closed memory backend selection ──────────
    # Selection order is explicit kwargs > environment > default InMemory,
    # mirroring the WP4 Ollama fail-closed precedent. SQLite persistence is
    # strictly opt-in so the default execution path remains byte-identical.
    # A database path without an explicit backend is a loud failure: no
    # implicit backend inference is permitted.
    resolved_backend_name = (
        str(memory_backend).strip().lower()
        if memory_backend is not None
        else str(os.environ.get("CHORAIS_MEMORY_BACKEND", "")).strip().lower()
    )
    resolved_db_path = (
        str(memory_db_path).strip()
        if memory_db_path is not None
        else str(os.environ.get("CHORAIS_MEMORY_DB_PATH", "")).strip()
    )
    if resolved_db_path and resolved_backend_name != "sqlite":
        raise ChordRuntimeError(
            "memory_db_path was provided but the memory backend is not "
            "'sqlite'; no implicit backend inference is permitted (pass "
            "memory_backend='sqlite' or set CHORAIS_MEMORY_BACKEND=sqlite)",
            filename=filename,
        )
    if resolved_backend_name in ("", "in_memory", "memory"):
        resolved_memory_backend: InMemoryBackend | SQLiteScopeBackend = InMemoryBackend()
    elif resolved_backend_name == "sqlite":
        if not resolved_db_path:
            raise ChordRuntimeError(
                "Memory backend 'sqlite' requires an explicit database path "
                "(memory_db_path or CHORAIS_MEMORY_DB_PATH); fail-closed "
                "persistence activation prohibits an implicit location",
                filename=filename,
            )
        resolved_memory_backend = SQLiteScopeBackend(db_path=resolved_db_path)
    else:
        raise ChordRuntimeError(
            f"Unknown memory backend '{resolved_backend_name}'; supported "
            "backends are 'in_memory' and 'sqlite'",
            filename=filename,
        )

    # Create default stage executor with real tool invocation and memory adapters
    # (all governance gates are enforced by _GovernedBootstrapStageExecutor wrapper)
    # SF-3(b) narrow correction: the existing PersonaExecutor dependency is
    # supplied through the accepted injection contract so Chord-authored
    # personas execute through the canonical bootstrap pathway.
    memory_adapter = DefaultMemoryAdapter(backend=resolved_memory_backend)
    default_stage_executor = DefaultStageExecutor(
        tool_invoker=DefaultToolInvoker(
            provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace_adapter),
            governance_enforcer=DefaultToolGovernanceEnforcer(),
        ),
        memory_adapter=memory_adapter,
        predicate_evaluator=DefaultPredicateEvaluator(memory_adapter=memory_adapter),
        persona_executor=_build_persona_executor(runtime_context),
    )
    
    loop = DefaultRuntimeLoop(
        stage_executor=_GovernedBootstrapStageExecutor(
            governor_runtime=governor_runtime,
            stage_executor=default_stage_executor,
        ),
        transition_router=_GovernedBootstrapTransitionRouter(precedence_engine=precedence_engine),
        observer=TraceEventCountingToolObserver(),
    )
    state = RuntimeState(current_stage_id=str(plan.entry_stage_id or ""))
    runtime_governance: RuntimeGovernanceMetadata | None = None
    bootstrap_defaults = runtime_governance_defaults_from_mapping(
        {
            "default_governance_schema_version": getattr(
                runtime_context,
                "default_governance_schema_version",
                None,
            ),
            "default_governanceMetadata": dict(
                getattr(runtime_context, "default_governanceMetadata", {}) or {}
            ),
        }
    )
    profile_id = str(
        governance.get("governanceId")
        or governance.get("governance_profile_id")
        or ""
    ).strip() or None
    posture = resolve_runtime_governance_posture(
        explicit_governance_schema_version=str(governance.get("governance_schema_version") or "").strip() or None,
        explicit_governance_metadata=governance if governance else None,
        defaults=bootstrap_defaults,
        governance_profile_id=profile_id,
        namespace=str(governance.get("namespace") or "chord.bootstrap"),
        policy_set=str(governance.get("policySet") or governance.get("policy_set") or profile_id or "").strip() or None,
    )
    if posture.governance_schema_version:
        try:
            resolved_governance = dict(
                ensure_canonical_governance_metadata(
                    posture.governanceMetadata,
                    context="chord.bootstrap.runtime",
                )
            )
        except ValueError as exc:
            raise ChordIRError(str(exc), filename=filename) from exc
        governance_schema_version = str(resolved_governance.get("governance_schema_version") or "").strip()
        parse_governance_schema_version(governance_schema_version)
        runtime_governance = RuntimeGovernanceMetadata(
            governanceId=str(resolved_governance.get("governanceId") or ""),
            governance_schema_version=governance_schema_version,
            namespace=str(resolved_governance.get("namespace") or ""),
            policySet=str(resolved_governance.get("policySet") or ""),
        )

    runtime_steps = build_runtime_steps_from_plan(
        plan=plan,
        governance=runtime_governance,
        persona_id=persona_context.persona_id,
        cluster_id="cluster:default",
    )

    try:
        return loop.run(
            context=persona_context,
            plan=plan,
            state=state,
            runtime_steps=runtime_steps,
        )
    except Exception as exc:
        raise ChordRuntimeError(
            str(exc) or exc.__class__.__name__,
            filename=filename,
            underlying=exc,
        ) from exc


def run_chord_file(
    path: str,
    *,
    encoding: str = "utf-8",
    query: str | None = None,
    memory_backend: str | None = None,
    memory_db_path: str | None = None,
) -> RuntimeResult:
    """Run a Chord file end-to-end through the public bootstrap pipeline.
    
    Args:
        path: Path to Chord file
        encoding: Text encoding for reading file
        query: Optional query string to inject into execution context
        memory_backend: Optional explicit backend name (see run_chord_source)
        memory_db_path: Database path for the sqlite backend (see run_chord_source)
    """
    source_path = Path(path)
    source = source_path.read_text(encoding=encoding)
    return run_chord_source(
        source,
        filename=str(source_path),
        query=query,
        memory_backend=memory_backend,
        memory_db_path=memory_db_path,
    )


__all__ = ["run_chord_file", "run_chord_source"]
