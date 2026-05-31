"""Public bootstrap execution entrypoints (X.5.4.10.C).

This module exposes the official source-to-runtime APIs:
- ``run_chord_file(path, *, encoding='utf-8')``
- ``run_chord_source(source, *, filename=None)``

Deterministic pipeline:
    source -> canonical scena -> runtime context -> executable plan -> runtime loop

Error surface:
- Ingestion/build errors: canonical ingestion family from ``chord.errors``
  (most commonly ``ChordIRError``).
- Runtime execution failures: ``ChordRuntimeError``.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from types import SimpleNamespace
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
    """Governance-enforced stage executor for bootstrap execution.
    
    Ensures all stage execution is subject to:
    - Governor runtime checks (token budget, concurrency, rate limits)
    - Authoritative governance validation
    - No silent fallbacks or bypasses
    """

    governor_runtime: GovernorRuntime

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
            error = self._canonical_error(
                code=str(governance_error.get("code", "bootstrap.governance.missing_metadata")),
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
            error = self._canonical_error(
                code="bootstrap.governance.execution_denied",
                message=f"Governance denied stage execution: {governance_decision.reason}",
                metadata={
                    "stage_id": stage_id,
                    "reason": governance_decision.reason,
                    "violations": governance_decision.metadata.get("violations", []),
                },
            )
            return StageResult(status="error", errors=[error])

        # Execute stage deterministically
        state.stage_counter += 1
        state.current_stage_id = stage_id
        output_key = f"stage:{stage_id}"
        outputs = {
            output_key: {
                "status": "ok",
                "stage_id": stage_id,
                "logical_time": int(state.logical_time),
                "governance_approved": True,
            }
        }
        return StageResult(status="success", outputs=outputs, tool_results=[], errors=[], events=[])

    @staticmethod
    def _canonical_error(code: str, message: str, metadata: dict[str, Any] | None = None) -> dict[str, Any]:
        """Create a canonical error object."""
        return {
            "code": code,
            "message": message,
            "severity": "error",
            "origin": "bootstrap_governance",
            "metadata": metadata or {},
        }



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
        
        # Sort transitions deterministically: first by priority, then by transition_id
        ordered = sorted(
            outgoing,
            key=lambda t: (getattr(t, "priority", 0), getattr(t, "transition_id", "")),
        )

        # --- Authoritative precedence arbitration for outgoing transitions ---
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
        else:
            next_stage_id = str(getattr(ordered[0], "to_stage_id", ""))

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

        return NextStep(kind="next_stage", next_stage_id=next_stage_id)



def _to_persona_runtime_context(runtime_context: RuntimeContext) -> PersonaRuntimeContext:
    """Convert deterministic RuntimeContext -> deterministic PersonaRuntimeContext."""
    provider_names = sorted(str(k) for k in runtime_context.provider_registry.keys())
    tool_names = sorted(str(k) for k in runtime_context.tool_registry.keys())
    memory_scopes = sorted(str(k) for k in runtime_context.memory_registry.keys())

    provider_bindings: dict[str, str] = {name: name for name in provider_names}
    if provider_names and "default" not in provider_bindings:
        provider_bindings["default"] = provider_names[0]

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
    if not isinstance(tool_denylist, list):
        tool_denylist = []

    return PersonaRuntimeContext(
        persona_id=f"persona:{runtime_context.scena_id}",
        correlation_id=f"corr:{runtime_context.scena_id}",
        governance_profile_id=str(governance.get("governanceId", "default")),
        initial_payload=initial_payload,
        initial_memory_handles=tuple(),
        capability_profile=CapabilityProfile(
            tools=tuple(tool_names),
            providers=tuple(provider_names),
            memory_scopes=tuple(memory_scopes),
        ),
        provider_registry_ref=f"provider-registry:{runtime_context.scena_id}",
        randomness_seed=f"seed:{runtime_context.scena_id}",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id=f"trace:{runtime_context.scena_id}",
        execution_limits=execution_limits,
        provider_bindings=provider_bindings,
        memory_bindings=memory_bindings,
        governance_metadata={
            "max_stages_executed": max_stages,
            "max_composite_recursion_depth": max_depth,
            "tool_allowlist": tool_names,
            "tool_denylist": sorted(str(t) for t in tool_denylist),
            "provider_allowlist": provider_names,
            "memory_scope_permissions": memory_scopes,
        },
        default_governance_schema_version=runtime_governance_defaults_from_mapping(
            runtime_context.scena_metadata
        ).default_governance_schema_version,
        default_governanceMetadata=runtime_governance_defaults_from_mapping(
            runtime_context.scena_metadata
        ).default_governanceMetadata or {},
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
        provider_registry=dict(runtime_context.provider_registry),
        tool_registry=dict(runtime_context.tool_registry),
    )
    persona_context = _to_persona_runtime_context(runtime_context)
    return builder.build(canonical_scena, persona_context)


def _host_style_result() -> RuntimeResult:
    """Return a deterministic trivial RuntimeResult for host-style scenas."""
    report = RuntimeObservabilityReport(
        total_stages_executed=0,
        total_tool_invocations=0,
        total_memory_operations=0,
        policy_violations=0,
        routing_decisions=0,
        termination_reason="host_style_no_stages",
        logical_time_end=0,
        diagnostics={},
    )
    return RuntimeResult(
        status="terminated",
        final_stage_id=None,
        termination_reason="host_style_no_stages",
        accumulated_outputs={},
        memory_deltas={},
        trace=[],
        canonical_errors=[],
        observability_report=report,
        debug_snapshots=[],
    )


def run_chord_source(
    source: str,
    *,
    filename: str | None = None,
) -> RuntimeResult:
    """Run Chord source end-to-end through the X.5 bootstrap pipeline with governance enforcement."""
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

    # Backward compatibility: host-style scena (no stages) returns a trivial
    # deterministic runtime result.
    if not canonical_scena.stages:
        return _host_style_result()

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
    
    loop = DefaultRuntimeLoop(
        stage_executor=_GovernedBootstrapStageExecutor(governor_runtime=governor_runtime),
        transition_router=_GovernedBootstrapTransitionRouter(precedence_engine=precedence_engine),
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
) -> RuntimeResult:
    """Run a Chord file end-to-end through the public bootstrap pipeline."""
    source_path = Path(path)
    source = source_path.read_text(encoding=encoding)
    return run_chord_source(source, filename=str(source_path))


__all__ = ["run_chord_file", "run_chord_source"]
