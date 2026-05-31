from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import datetime, timedelta, timezone
from typing import Iterable

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from chord.ir.effective_builder import GovernanceDiagnostic as _GovernanceDiagnostic


def GovernanceDiagnostic(*args: Any, **kwargs: Any) -> Any:
    from chord.ir.effective_builder import GovernanceDiagnostic as _GovernanceDiagnostic

    return _GovernanceDiagnostic(*args, **kwargs)

from chord.ir.types import GovernanceEnvelopeIR
from chorais.runtime.admissibility import (
    RuntimeAdmissibilityEngine,
    RuntimeContext,
    RuntimeGovernanceEnvelope,
    RuntimeIdentityEnvelope,
)
from chorais.runtime.canon_confidence import attach_canon_confidence
from chorais.runtime.operational_simulation import OperationalSimulator
from chorais.runtime.provider_simulation import (
    ProviderSimulationMissingAttemptError,
    ProviderSimulator,
)
from chorais.runtime.provenance_chain import compare_provenance_bundles
from chorais.runtime.replay_contract import (
    CanonicalTimestamp,
    ExecutionTraceOverlay,
    GovernanceDecision,
    GovernanceDecisionChain,
    IdentityChain,
    IdentityRef,
    OwnershipEvent,
    ExecutionIdentityEvent,
    ProviderSelectionEvent,
    RestartEvent,
    RestartEventChain,
    LoweringEvent,
    LoweringEventChain,
    ProvenanceBundle,
    ReplayContext,
    ReplayEquivalenceReport,
    ReplayFailure,
    ReplayFailureType,
    ReplayMismatch,
    ReplayMismatchDomain,
    ReplayResult,
    ScenaOutcome,
    canonical_hash,
    is_replay_schema_compatible,
)


@dataclass(slots=True)
class ReplayArtifactRegistry:
    """Deterministic in-memory lookup for replay inputs keyed by canonical hash."""

    _effective_ir_by_hash: dict[str, GovernanceEnvelopeIR] = field(default_factory=dict)
    _rge_by_hash: dict[str, RuntimeGovernanceEnvelope] = field(default_factory=dict)

    def register_effective_ir(self, effective_ir_governance: GovernanceEnvelopeIR) -> str:
        payload = {
            "posture_ref": effective_ir_governance.posture_ref,
            "profiles": effective_ir_governance.profiles,
            "identity": effective_ir_governance.identity,
            "governance": effective_ir_governance.governance,
            "behavioral": effective_ir_governance.behavioral,
            "lifecycle": effective_ir_governance.lifecycle,
            "forensics": effective_ir_governance.forensics,
            "ethics": effective_ir_governance.ethics,
            "compatibility": effective_ir_governance.compatibility,
            "metadata": effective_ir_governance.metadata,
        }
        key = canonical_hash(payload)
        self._effective_ir_by_hash[key] = effective_ir_governance
        return key

    def register_rge(self, rge: RuntimeGovernanceEnvelope) -> str:
        payload = {
            "runtime_version": rge.runtime_version,
            "ceilings": {
                "max_recursion_depth": rge.ceilings.max_recursion_depth,
                "max_persona_hops": rge.ceilings.max_persona_hops,
                "max_cluster_fanout": rge.ceilings.max_cluster_fanout,
                "max_assembly_depth": rge.ceilings.max_assembly_depth,
                "max_chorus_concurrency": rge.ceilings.max_chorus_concurrency,
                "max_scena_parallelism": rge.ceilings.max_scena_parallelism,
                "max_active_tasks": rge.ceilings.max_active_tasks,
                "max_spawned_personas": rge.ceilings.max_spawned_personas,
                "max_spawned_clusters": rge.ceilings.max_spawned_clusters,
            },
            "provider_capabilities": {
                "allowed_providers": list(rge.provider_capabilities.allowed_providers),
                "allowed_model_families": list(rge.provider_capabilities.allowed_model_families),
                "allowed_model_versions": list(rge.provider_capabilities.allowed_model_versions),
                "allowed_tool_classes": list(rge.provider_capabilities.allowed_tool_classes),
                "allowed_tool_capabilities": list(rge.provider_capabilities.allowed_tool_capabilities),
                "allowed_memory_types": list(rge.provider_capabilities.allowed_memory_types),
                "allowed_embedding_providers": list(rge.provider_capabilities.allowed_embedding_providers),
                "allowed_external_api_classes": list(rge.provider_capabilities.allowed_external_api_classes),
                "allowed_plugin_compatibility_classes": list(
                    rge.provider_capabilities.allowed_plugin_compatibility_classes
                ),
            },
        }
        key = canonical_hash(payload)
        self._rge_by_hash[key] = rge
        return key

    def resolve_effective_ir(self, hash_value: str) -> GovernanceEnvelopeIR:
        if hash_value not in self._effective_ir_by_hash:
            raise KeyError(f"Unknown effective_ir_hash: {hash_value}")
        return self._effective_ir_by_hash[hash_value]

    def resolve_rge(self, hash_value: str) -> RuntimeGovernanceEnvelope:
        if hash_value not in self._rge_by_hash:
            raise KeyError(f"Unknown rge_hash: {hash_value}")
        return self._rge_by_hash[hash_value]


DEFAULT_REPLAY_ARTIFACT_REGISTRY = ReplayArtifactRegistry()


@dataclass(frozen=True, slots=True)
class IdentityState:
    runtime_identity: RuntimeIdentityEnvelope
    replay_identity_chain: IdentityChain
    drift_owner_inactive: bool
    drift_execution_inactive: bool
    diagnostics: tuple[GovernanceDiagnostic, ...] = ()


@dataclass(slots=True)
class GovernanceInvoker:
    engine: RuntimeAdmissibilityEngine = field(default_factory=RuntimeAdmissibilityEngine)

    def evaluate(
        self,
        *,
        effective_ir: GovernanceEnvelopeIR,
        rge: RuntimeGovernanceEnvelope,
        context: RuntimeContext,
        identity: RuntimeIdentityEnvelope,
    ) -> tuple[bool, list[GovernanceDiagnostic]]:
        result = self.engine.evaluate_admissibility(
            effective_ir_governance=effective_ir,
            rge=rge,
            runtime_context=context,
            identity=identity,
        )
        return result.allowed, list(result.reasons)


@dataclass(slots=True)
class ReplayOrchestrator:
    context: ReplayContext
    original_provenance: ProvenanceBundle
    registry: ReplayArtifactRegistry

    def run(self) -> tuple[ReplayResult, ProvenanceBundle, ReplayEquivalenceReport]:
        effective_ir = self.registry.resolve_effective_ir(self.context.effective_ir_hash)
        rge = self.registry.resolve_rge(self.context.rge_hash)

        runtime_context = _runtime_context_from_snapshot(self.context)
        identity_state = _reconstruct_identity(
            self.context,
            original_provenance=self.original_provenance,
        )
        identity = identity_state.runtime_identity
        runtime_context.owner_identity_active = not identity_state.drift_owner_inactive
        runtime_context.effective_execution_identity_active = not identity_state.drift_execution_inactive

        operational_sim = OperationalSimulator(self.context.simulation_plan)
        provider_sim = ProviderSimulator(self.context.simulation_plan.provider_simulation)
        governance = GovernanceInvoker()

        allowed, governance_diags = governance.evaluate(
            effective_ir=effective_ir,
            rge=rge,
            context=runtime_context,
            identity=identity,
        )

        schema_compatible = is_replay_schema_compatible(
            self.original_provenance.schema_version,
            self.context.schema_version,
        )

        replay_provenance = replace(self.original_provenance)
        replay_provider: list[ProviderSelectionEvent] = []

        diag_accumulator: list[GovernanceDiagnostic] = [*identity_state.diagnostics, *governance_diags]

        if not schema_compatible:
            failure = ReplayFailure(
                type=ReplayFailureType.REPLAY_ADMISSIBILITY_FAILURE,
                diagnostics=[
                    _provider_diagnostic(
                        code="replay.admissibility.schema_version_incompatible",
                        message=(
                            "Replay schema version incompatibility detected"
                        ),
                        details=(
                            "provenance_schema_version="
                            f"{self.original_provenance.schema_version};"
                            f"context_schema_version={self.context.schema_version}"
                        ),
                    )
                ],
            )
            diag_accumulator.extend(failure.diagnostics)
            audit_record = governance.engine.last_audit_record
            if audit_record is None:
                raise RuntimeError("Replay governance evaluation produced no audit record")

            replay_result = ReplayResult(
                governance_decisions=replay_provenance.governance_chain,
                diagnostics=diag_accumulator,
                audit_record=audit_record,
                trace_overlay=ExecutionTraceOverlay(
                    admissibility_decision=False,
                    diagnostics=diag_accumulator,
                ),
                final_outcome=ScenaOutcome.FAILED,
                schema_version=self.context.schema_version,
            )
            replay_provenance = replace(replay_provenance, final_outcome=ScenaOutcome.FAILED)
            report = ReplayEquivalenceReport(
                equivalent=False,
                mismatches=[
                    ReplayMismatch(
                        domain=ReplayMismatchDomain.GOVERNANCE_DECISION,
                        description=(
                            "Replay rejected due to incompatible replay schema versions"
                        ),
                        original_value={
                            "schema_version": self.original_provenance.schema_version,
                        },
                        replay_value={
                            "schema_version": self.context.schema_version,
                            "failure_type": failure.type.value,
                        },
                    )
                ],
            )
            report, replay_provenance = attach_canon_confidence(
                replay_result=replay_result,
                provenance=replay_provenance,
                equivalence=report,
            )
            return replay_result, replay_provenance, report

        # Lifecycle phase: restart handling
        replay_restart_events: list[RestartEvent] = []
        for restart_index in range(max(0, self.context.scena_snapshot.restart_count)):
            if self.context.scena_snapshot.permission_drift_detected:
                previous_permissions_epoch = 0
                previous_workspace_governance_epoch = 0
                previous_provider_capability_epoch = 0
                previous_scena_override_epoch = 0
                runtime_context.owner_identity_active = False
                runtime_context.effective_execution_identity_active = False
                runtime_context.permissions_epoch = max(1, runtime_context.permissions_epoch)
            else:
                previous_permissions_epoch = runtime_context.permissions_epoch
                previous_workspace_governance_epoch = runtime_context.workspace_governance_epoch
                previous_provider_capability_epoch = runtime_context.provider_capability_epoch
                previous_scena_override_epoch = runtime_context.scena_override_epoch

            restart_result = governance.engine.restart_from_stasis(
                effective_ir_governance=effective_ir,
                rge=rge,
                runtime_context=runtime_context,
                identity=identity,
                previous_permissions_epoch=previous_permissions_epoch,
                previous_workspace_governance_epoch=previous_workspace_governance_epoch,
                previous_provider_capability_epoch=previous_provider_capability_epoch,
                previous_scena_override_epoch=previous_scena_override_epoch,
            )
            allowed = allowed and restart_result.allowed
            diag_accumulator.extend(restart_result.reasons)

            authorization_changed = any(
                diag.code == "RESTART_AUTHORIZATION_LEVEL_CHANGED" for diag in restart_result.reasons
            )
            replay_restart_events.append(
                RestartEvent(
                    at=_ts_with_offset(_base_ts(), 7 + restart_index),
                    reason="restart_triggered",
                    authorization_level_changed=authorization_changed,
                    details="{}",
                )
            )

            # Restore identity activity for post-restart replay continuation.
            runtime_context.owner_identity_active = True
            runtime_context.effective_execution_identity_active = True

        # Lifecycle phase: lowering handling
        replay_lowering_events: list[LoweringEvent] = []
        if self.context.scena_snapshot.lowered:
            lowered_rge = _lowered_rge(
                rge,
                hard=self.context.scena_snapshot.permission_drift_detected,
            )
            lowering_result = governance.engine.evaluate_scena_lowering(
                effective_ir_governance=effective_ir,
                previous_rge=rge,
                lowered_rge=lowered_rge,
                runtime_context=runtime_context,
                identity=identity,
            )
            allowed = allowed and lowering_result.allowed
            diag_accumulator.extend(lowering_result.reasons)
            replay_lowering_events.append(
                LoweringEvent(
                    at=_ts_with_offset(_base_ts(), 8),
                    from_level="runtime_default",
                    to_level="runtime_lowered",
                    reason="scena_lowering_detected",
                )
            )

        provider_id, model_family, model_name, tools_used, memory_used = _provider_defaults(
            governance=governance,
            original_provenance=self.original_provenance,
        )

        attempt = 1
        terminal_failure = False
        while True:
            try:
                simulated = provider_sim.next_outcome(attempt)
            except ProviderSimulationMissingAttemptError:
                diagnostic = _provider_diagnostic(
                    code="provider.simulated.missing_attempt",
                    message=f"Missing provider simulation event for attempt {attempt}",
                    details=f"attempt={attempt}",
                )
                diag_accumulator.append(diagnostic)
                operational_sim.record_operational_event(
                    "operational_failure_escalated",
                    f"attempt={attempt};reason=missing_provider_simulation_mapping",
                )
                terminal_failure = True
                break

            replay_provider.append(
                ProviderSelectionEvent(
                    at=_ts_with_offset(_base_ts(), 100 + attempt),
                    provider_id=provider_id,
                    model_family=model_family,
                    model_name=model_name,
                    tools_used=tools_used,
                    memory_used=memory_used,
                    reason=f"replay_simulated_outcome:{simulated.outcome}",
                )
            )

            if simulated.outcome == "success":
                break

            if simulated.outcome in {"transient_failure", "rate_limit"}:
                diag_accumulator.append(
                    _provider_diagnostic(
                        code=f"provider.simulated.{simulated.outcome}",
                        message=f"Simulated provider outcome: {simulated.outcome}",
                        details=simulated.details,
                    )
                )
                operational_sim.record_operational_event(
                    "provider_outage",
                    f"attempt={attempt};outcome={simulated.outcome}",
                )
                retry_delay = operational_sim.next_retry_delay_ms()
                if retry_delay is None:
                    operational_sim.record_operational_event(
                        "operational_failure_escalated",
                        f"attempt={attempt};reason=retry_schedule_exhausted",
                    )
                    terminal_failure = True
                    break
                operational_sim.record_operational_event(
                    "retry",
                    f"attempt={attempt};delay_ms={retry_delay};pattern={self.context.simulation_plan.retry_schedule.pattern}",
                )

                backoff_delay = operational_sim.next_backoff_delay_ms()
                if backoff_delay is not None:
                    operational_sim.record_operational_event(
                        "backoff",
                        f"attempt={attempt};delay_ms={backoff_delay};pattern={self.context.simulation_plan.backoff_schedule.pattern}",
                    )

                window = operational_sim.current_stasis_window()
                if window is not None:
                    index = len([e for e in operational_sim.operational_chain().events if e.kind == "stasis_exit"])
                    operational_sim.record_operational_event(
                        "stasis_enter",
                        f"reason={window.reason};index={index}",
                    )
                    operational_sim.record_operational_event(
                        "stasis_exit",
                        f"reason={window.reason};index={index}",
                    )

                attempt += 1
                continue

            if simulated.outcome == "permanent_failure":
                diag_accumulator.append(
                    _provider_diagnostic(
                        code="provider.simulated.permanent_failure",
                        message="Simulated provider outcome: permanent_failure",
                        details=simulated.details,
                    )
                )
                operational_sim.record_operational_event(
                    "operational_failure_escalated",
                    f"attempt={attempt};reason=permanent_failure",
                )
                terminal_failure = True
                break

            diag_accumulator.append(
                _provider_diagnostic(
                    code="provider.simulated.unknown_outcome",
                    message=f"Unknown simulated provider outcome: {simulated.outcome}",
                    details=simulated.details,
                )
            )
            terminal_failure = True
            break

        if not replay_provider:
            replay_provider = list(replay_provenance.provider_chain.events)

        replay_provenance = replace(
            replay_provenance,
            identity_chain=identity_state.replay_identity_chain,
            restart_chain=RestartEventChain(events=replay_restart_events),
            lowering_chain=LoweringEventChain(events=replay_lowering_events),
            operational_chain=replace(
                replay_provenance.operational_chain,
                events=operational_sim.operational_chain().events
                if operational_sim.operational_chain().events
                else list(replay_provenance.operational_chain.events),
            ),
            provider_chain=replace(
                replay_provenance.provider_chain,
                events=sorted(
                    replay_provider,
                    key=lambda row: (
                        row.at.iso8601_utc,
                        row.provider_id,
                        row.model_family,
                        row.model_name,
                        row.reason,
                    ),
                ),
            ),
            governance_chain=_governance_chain_from_diagnostics(
                diagnostics=diag_accumulator,
                permission_drift_detected=self.context.scena_snapshot.permission_drift_detected,
                lowered=self.context.scena_snapshot.lowered,
            ),
            final_outcome=_derive_outcome(
                allowed=allowed,
                context=self.context,
                diagnostics=diag_accumulator,
                terminal_failure=terminal_failure,
            ),
        )

        audit_record = governance.engine.last_audit_record
        if audit_record is None:
            raise RuntimeError("Replay governance evaluation produced no audit record")

        replay_result = ReplayResult(
            governance_decisions=replay_provenance.governance_chain,
            diagnostics=diag_accumulator,
            audit_record=audit_record,
            trace_overlay=ExecutionTraceOverlay(
                admissibility_decision=allowed,
                diagnostics=diag_accumulator,
            ),
            final_outcome=replay_provenance.final_outcome,
            schema_version=self.context.schema_version,
        )

        report = compare_provenance_bundles(self.original_provenance, replay_provenance)
        report, replay_provenance = attach_canon_confidence(
            replay_result=replay_result,
            provenance=replay_provenance,
            equivalence=report,
        )
        return replay_result, replay_provenance, report


def replay_scena(
    context: ReplayContext,
    original_provenance: ProvenanceBundle,
) -> tuple[ReplayResult, ProvenanceBundle, ReplayEquivalenceReport]:
    orchestrator = ReplayOrchestrator(
        context=context,
        original_provenance=original_provenance,
        registry=DEFAULT_REPLAY_ARTIFACT_REGISTRY,
    )
    return orchestrator.run()


def governance_outcome_from_replay(
    report: ReplayEquivalenceReport,
    *,
    approval_threshold: float = 0.85,
) -> str:
    """Map replay evidence into governance outcome."""

    has_concurrency_drift = any(
        mismatch.domain == ReplayMismatchDomain.CONCURRENCY_DRIFT
        for mismatch in report.mismatches
    )
    if (not report.equivalent and has_concurrency_drift) or report.confidence.score < approval_threshold:
        return "reject_or_escalate"
    return "approve"


def _runtime_context_from_snapshot(context: ReplayContext) -> RuntimeContext:
    return RuntimeContext(
        recursion_depth=context.ceiling_snapshot.recursion_depth,
        persona_hop_count=context.ceiling_snapshot.persona_hop_count,
        cluster_fanout=context.ceiling_snapshot.cluster_fanout,
        assembly_depth=context.ceiling_snapshot.assembly_depth,
        concurrent_assemblies=context.ceiling_snapshot.chorus_concurrency,
        parallel_choruses=context.ceiling_snapshot.scena_parallelism,
        active_task_count=context.ceiling_snapshot.active_task_count,
        spawned_persona_count=context.ceiling_snapshot.spawned_persona_count,
        spawned_cluster_count=context.ceiling_snapshot.spawned_cluster_count,
        selected_provider=None,
        selected_model_family=None,
        selected_model_version=None,
        selected_tool_classes=(),
        selected_tool_capabilities=(),
        selected_memory_type=None,
        selected_embedding_provider=None,
        selected_external_api_class=None,
        selected_plugin_compatibility_class=None,
        owner_identity_active=True,
        effective_execution_identity_active=True,
        permissions_epoch=1,
        workspace_governance_epoch=1,
        provider_capability_epoch=1,
        scena_override_epoch=1,
        retry_count=max(0, context.simulation_plan.retry_schedule.attempts - 1),
        max_retries=max(1, context.simulation_plan.retry_schedule.attempts + 1),
    )


def _reconstruct_identity(
    context: ReplayContext,
    *,
    original_provenance: ProvenanceBundle | None = None,
) -> IdentityState:
    initiator = context.identity_chain.initiator_identity.id
    owner = initiator
    execution_identity = initiator

    diagnostics: list[GovernanceDiagnostic] = []
    if original_provenance is not None and initiator != original_provenance.identity_chain.initiator_identity.id:
        diagnostics.append(
            GovernanceDiagnostic(
                code="replay.provenance_mismatch.initiator_identity",
                message="Replay initiator identity does not match original provenance initiator",
                stage="runtime_failure",
                entity_kind="execution",
                entity_name_version="<replay>",
                source_file="<replay>",
                source_span="<replay>",
                profiles=(),
                posture_ref=None,
                details={
                    "expected": original_provenance.identity_chain.initiator_identity.id,
                    "actual": initiator,
                },
            )
        )

    ownership_events: list[OwnershipEvent] = []
    for event in sorted(context.identity_chain.ownership_events, key=lambda row: row.at.iso8601_utc):
        owner = event.to_identity.id
        ownership_events.append(event)

    execution_events: list[ExecutionIdentityEvent] = []
    for event in sorted(context.identity_chain.execution_identity_events, key=lambda row: row.at.iso8601_utc):
        execution_identity = event.identity.id
        execution_events.append(event)

    drift_owner_inactive = any("owner_inactive" in event.reason for event in ownership_events)
    drift_execution_inactive = any(
        "execution_invalid" in event.reason or "identity_invalid" in event.reason
        for event in execution_events
    )

    runtime_identity = RuntimeIdentityEnvelope(
        execution_id=f"replay:{context.scena_snapshot.scena_id}:{context.effective_ir_hash[:8]}",
        scena_id=context.scena_snapshot.scena_id,
        workspace_id="workspace.replay",
        initiator_identity=initiator,
        owner_identity=owner,
        effective_execution_identity=execution_identity,
        operator_id=initiator,
        persona_id="PersonaReplay@1.0",
        cluster_id="ClusterReplay@1.0",
        assembly_id="AssemblyReplay@1.0",
        chorus_id="ChorusReplay@1.0",
        timestamp_started=datetime(2026, 1, 1, tzinfo=timezone.utc),
    )
    return IdentityState(
        runtime_identity=runtime_identity,
        replay_identity_chain=IdentityChain(
            initiator_identity=IdentityRef(
                id=context.identity_chain.initiator_identity.id,
                type=context.identity_chain.initiator_identity.type,
            ),
            ownership_events=ownership_events,
            execution_identity_events=execution_events,
        ),
        drift_owner_inactive=drift_owner_inactive,
        drift_execution_inactive=drift_execution_inactive,
        diagnostics=tuple(diagnostics),
    )


def _derive_outcome(
    *,
    allowed: bool,
    context: ReplayContext,
    diagnostics: Iterable[GovernanceDiagnostic],
    terminal_failure: bool,
) -> ScenaOutcome:
    if not allowed:
        return ScenaOutcome.FAILED
    if terminal_failure:
        return ScenaOutcome.FAILED
    if any(diag.code.startswith("provider.simulated.") for diag in diagnostics):
        if context.simulation_plan.stasis_windows:
            return ScenaOutcome.STASIS
        return ScenaOutcome.FAILED
    if context.simulation_plan.stasis_windows:
        return ScenaOutcome.STASIS
    return ScenaOutcome.SUCCESS


def _provider_defaults(
    *,
    governance: GovernanceInvoker,
    original_provenance: ProvenanceBundle,
) -> tuple[str, str, str, list[str], list[str]]:
    if original_provenance.provider_chain.events:
        event = original_provenance.provider_chain.events[0]
        return (
            event.provider_id,
            event.model_family,
            event.model_name,
            list(event.tools_used),
            list(event.memory_used),
        )

    selection = governance.engine.last_audit_record.provider_selection if governance.engine.last_audit_record else None
    if selection is None:
        return ("", "", "", [], [])
    return (
        selection.provider or "",
        selection.model_family or "",
        selection.model_version or "",
        list(selection.tool_classes),
        [selection.memory_type] if selection.memory_type else [],
    )


def _provider_diagnostic(*, code: str, message: str, details: str | None) -> GovernanceDiagnostic:
    return GovernanceDiagnostic(
        code=code,
        message=message,
        stage="runtime_provider_capabilities",
        entity_kind="execution",
        entity_name_version="<runtime>",
        source_file="<replay>",
        source_span="<replay>",
        profiles=(),
        posture_ref=None,
        details={"details": details},
    )


def _governance_chain_from_diagnostics(
    diagnostics: list[GovernanceDiagnostic],
    *,
    permission_drift_detected: bool,
    lowered: bool,
) -> GovernanceDecisionChain:
    stage_rules: list[tuple[str, tuple[str, ...]]] = [
        ("admissibility_step_1", ("runtime_admissibility.governance_block",)),
        ("admissibility_step_2", ("runtime_admissibility.posture_requirement",)),
        ("ceiling_eval", ("runtime_ceilings.",)),
        ("provider_capability", ("runtime_provider_capabilities.", "provider.simulated.")),
    ]
    base = _base_ts()
    decisions: list[GovernanceDecision] = []
    for index, (stage, prefixes) in enumerate(stage_rules):
        stage_diagnostics = [
            diag for diag in diagnostics if any(diag.code.startswith(prefix) for prefix in prefixes)
        ]
        decisions.append(
            GovernanceDecision(
                at=_ts_with_offset(base, 10 + index),
                stage=stage,
                decision="deny" if stage_diagnostics else "allow",
                reason="diagnostics_present" if stage_diagnostics else "stage_passed",
                diagnostics=stage_diagnostics,
            )
        )
    if permission_drift_detected and any(diag.code == "RESTART_AUTHORIZATION_LEVEL_CHANGED" for diag in diagnostics):
        decisions.append(
            GovernanceDecision(
                at=_ts_with_offset(base, 99),
                stage="restart_decision",
                decision="deny",
                reason="authorization_level_changed",
                diagnostics=[
                    diag for diag in diagnostics if diag.code == "RESTART_AUTHORIZATION_LEVEL_CHANGED"
                ],
            )
        )
        decisions.append(
            GovernanceDecision(
                at=_ts_with_offset(base, 100),
                stage="drift_decision",
                decision="stasis",
                reason="permission_drift_detected",
                diagnostics=[],
            )
        )
    if lowered and any("lowering" in diag.code for diag in diagnostics) and not any(
        row.stage == "lowering_decision" for row in decisions
    ):
        decisions.append(
            GovernanceDecision(
                at=_ts_with_offset(base, 98),
                stage="lowering_decision",
                decision="lower",
                reason="scena_lowering_detected",
                diagnostics=[],
            )
        )
    decisions.sort(key=lambda item: item.at.iso8601_utc)
    return GovernanceDecisionChain(decisions=decisions)


def _lowered_rge(rge: RuntimeGovernanceEnvelope, *, hard: bool = False) -> RuntimeGovernanceEnvelope:
    lowered = replace(
        rge.ceilings,
        max_recursion_depth=0 if hard else max(0, rge.ceilings.max_recursion_depth - 1),
    )
    return replace(rge, ceilings=lowered)


def _base_ts() -> CanonicalTimestamp:
    return CanonicalTimestamp("2026-01-01T00:00:00Z")


def _ts_with_offset(base: CanonicalTimestamp, seconds: int) -> CanonicalTimestamp:
    value = datetime.fromisoformat(base.iso8601_utc.replace("Z", "+00:00"))
    return CanonicalTimestamp.from_datetime(value + timedelta(seconds=seconds))
