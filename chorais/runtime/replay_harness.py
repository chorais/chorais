from __future__ import annotations

from dataclasses import dataclass, field, replace
from datetime import datetime, timedelta, timezone
from typing import Iterable

from typing import Any, Mapping, TYPE_CHECKING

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
    AcceptedOutputCarriage,
    AcceptedOutputSelection,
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
    OperationalEvent,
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
    canonical_json,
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
    # EMR-II-A: optional explicit journal carriage (R-A). When present, the
    # orchestrator consumes the carriage's accepted-output journal after
    # governance revalidation instead of running the provider simulation
    # loop. The outcome-only simulation path is byte-identical when this is
    # None.
    accepted_output_carriage: AcceptedOutputCarriage | None = None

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

        # EMR-II-A: journal-backed replay. The carriage is consumed only
        # after governance revalidation (ADR-0113 C-4) — the admissibility
        # evaluation and restart/lowering phases above have already run. No
        # provider simulation is executed in this mode; the accepted output
        # is selected by deterministic identity and reused without provider
        # reinvocation (ADR-0113 C-1/C-2/C-3).
        if self.accepted_output_carriage is not None:
            carriage = self.accepted_output_carriage
            # WS6-D D6 (D6-09): collective-outcome replay consumption is
            # dispatched BEFORE the accepted-output path — one carriage can
            # carry only one selection kind, and the collective-outcome path
            # never falls through to provider simulation either.
            if carriage.collective_outcome_selection is not None:
                return self._run_collective_outcome_replay(
                    allowed=allowed,
                    diag_accumulator=diag_accumulator,
                    identity_state=identity_state,
                    replay_restart_events=replay_restart_events,
                    replay_lowering_events=replay_lowering_events,
                    governance=governance,
                )
            # W7-M6 additive: error-termination evidence replay is dispatched
            # BEFORE the accepted-output path — one carriage can carry only
            # one selection kind, and the error-termination path never falls
            # through to provider simulation either.
            if carriage.error_termination_selection is not None:
                return self._run_error_termination_replay(
                    allowed=allowed,
                    diag_accumulator=diag_accumulator,
                    identity_state=identity_state,
                    replay_restart_events=replay_restart_events,
                    replay_lowering_events=replay_lowering_events,
                    governance=governance,
                )
            return self._run_journal_backed_replay(
                allowed=allowed,
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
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

    # ------------------------------------------------------------------
    # EMR-II-A: journal-backed replay (explicit carriage, R-A)
    # ------------------------------------------------------------------

    def _run_journal_backed_replay(
        self,
        *,
        allowed: bool,
        diag_accumulator: list[GovernanceDiagnostic],
        identity_state: IdentityState,
        replay_restart_events: list[RestartEvent],
        replay_lowering_events: list[LoweringEvent],
        governance: GovernanceInvoker,
    ) -> tuple[ReplayResult, ProvenanceBundle, ReplayEquivalenceReport]:
        """Reuse an accepted persona output from the carried journal.

        Governance has already been re-evaluated by ``run`` (admissibility,
        restart and lowering phases). Consumption order (commission §4/§6):

        1. Refusal: current governance did not allow the replay — the
           accepted output is NOT consumed and NOT published (C-4).
        2. Selection: deterministic identity lookup in the journal.
        3. Isolation + integrity verification of the found record.
        4. Reuse: typed value carried as reuse evidence; the provider is
           never invoked; a distinct reuse event is recorded.

        Missing, corrupted, incompatible or conflicting records fail
        EXPLICITLY — there is no silent fallback to outcome simulation or
        provider regeneration (commission §4 mandatory safeguard).
        """
        carriage = self.accepted_output_carriage
        assert carriage is not None
        selection = carriage.selection

        if not allowed:
            refusal = _provider_diagnostic(
                code="replay.journal.governance_refused",
                message=(
                    "Journal-backed replay refused by current governance; "
                    "accepted output not published"
                ),
                details="accepted_output_reuse=false;governance_revalidated=true",
            )
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=refusal,
                admissibility_allowed=False,
                mismatch_description=(
                    "Journal-backed replay refused by current governance; "
                    "accepted output not published"
                ),
                mismatch_original={"admissibility_decision": True},
                mismatch_replay={
                    "admissibility_decision": False,
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                },
            )

        record = carriage.journal.lookup(
            selection.stage_id,
            selection.invocation_index,
            selection.persona_name,
            selection.persona_version,
            selection.input_hash,
            selection.schema_identity,
            member_id=selection.member_id,
            output_index=selection.output_index,
        )
        if record is None:
            code, reason = _classify_journal_absence(carriage.journal, selection)
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code=code,
                    message=(
                        "Journal-backed replay could not reuse an accepted "
                        "output: no record matches the selection identity"
                    ),
                    details=reason,
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed to reuse the accepted "
                    f"output ({code})"
                ),
                mismatch_original={
                    "expected_selection": {
                        "stage_id": selection.stage_id,
                        "invocation_index": selection.invocation_index,
                        "persona_name": selection.persona_name,
                        "persona_version": selection.persona_version,
                        "input_hash": selection.input_hash,
                        "schema_identity": selection.schema_identity,
                        # WS6-C M5: identity dimensions added ONLY when the
                        # selection carries them, so legacy mismatch payloads
                        # stay byte-identical.
                        **(
                            {"member_id": selection.member_id}
                            if selection.member_id is not None
                            else {}
                        ),
                        **(
                            {"output_index": selection.output_index}
                            if selection.output_index is not None
                            else {}
                        ),
                    }
                },
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": code,
                },
            )

        # Defence in depth (EMJ-S01): the journal scope guard already pins
        # records to the journal's execution identity; a mismatch here means
        # the storage contract was violated upstream and must fail loudly.
        if record.execution_id != carriage.journal.execution_id:
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code="replay.journal.execution_isolation_mismatch",
                    message=(
                        "Journal-backed replay found a record belonging to "
                        "another execution"
                    ),
                    details=(
                        f"record_execution_id={record.execution_id};"
                        f"journal_execution_id={carriage.journal.execution_id}"
                    ),
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed execution isolation "
                    "verification for the accepted output"
                ),
                mismatch_original={
                    "expected_execution_id": carriage.journal.execution_id
                },
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": "replay.journal.execution_isolation_mismatch",
                },
            )

        if not carriage.journal.verify_integrity(record):
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code="replay.journal.integrity_mismatch",
                    message=(
                        "Journal-backed replay found a corrupted accepted "
                        "output record"
                    ),
                    details=(
                        f"record_output_digest={record.output_digest};"
                        "integrity=failed"
                    ),
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed integrity verification "
                    "for the accepted output"
                ),
                mismatch_original={
                    "expected_output_digest": record.output_digest
                },
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": "replay.journal.integrity_mismatch",
                },
            )

        # Reuse path: distinct, attributable reuse evidence (EMJ-R09/R10).
        # Type tokens evidence the preserved structure WITHOUT leaking the
        # payload's values into governance diagnostics surfaces.
        payload = {
            "identity": {
                "execution_id": record.execution_id,
                "stage_id": record.stage_id,
                "invocation_index": record.invocation_index,
                "persona_name": record.persona_name,
                "persona_version": record.persona_version,
                "input_hash": record.input_hash,
                "schema_identity": record.schema_identity,
                # WS6-C M5: per-document identity and alias provenance added
                # ONLY when present, so legacy reuse payloads stay
                # byte-identical.
                **(
                    {"member_id": record.member_id}
                    if record.member_id is not None
                    else {}
                ),
                **(
                    {"output_index": record.output_index}
                    if record.output_index is not None
                    else {}
                ),
                **(
                    {"authored_alias": record.authored_alias}
                    if record.authored_alias is not None
                    else {}
                ),
            },
            "integrity": {
                "output_digest": record.output_digest,
                "materialisation": record.materialisation,
                "value_type_tokens": _type_tokens(record.value),
            },
            "provenance": {
                "provider": record.provider,
                "model": record.model,
                "governance": record.governance,
                "governance_schema_version": record.governance_schema_version,
                "acceptance": record.acceptance,
            },
            "flags": {
                "reuse": True,
                "governance_revalidated": True,
                "admissibility_allowed": True,
                "provider_reinvocation": False,
            },
        }
        payload_json = canonical_json(payload)
        diag_accumulator.append(
            _provider_diagnostic(
                code="replay.journal.accepted_output_reuse",
                message=(
                    "Accepted output reused from the execution journal; "
                    "provider not reinvoked"
                ),
                details=payload_json,
            )
        )
        reuse_event = OperationalEvent(
            at=_ts_with_offset(_base_ts(), 50),
            kind="accepted_output_reuse",
            details=payload_json,
        )

        replay_provenance = replace(
            self.original_provenance,
            identity_chain=identity_state.replay_identity_chain,
            restart_chain=RestartEventChain(events=replay_restart_events),
            lowering_chain=LoweringEventChain(events=replay_lowering_events),
            operational_chain=replace(
                self.original_provenance.operational_chain,
                events=[
                    *self.original_provenance.operational_chain.events,
                    reuse_event,
                ],
            ),
            # Provider chain remains the ORIGINAL events: nothing was
            # invoked during journal-backed replay.
            governance_chain=_governance_chain_from_diagnostics(
                diagnostics=diag_accumulator,
                permission_drift_detected=self.context.scena_snapshot.permission_drift_detected,
                lowered=self.context.scena_snapshot.lowered,
            ),
            final_outcome=_derive_outcome(
                allowed=True,
                context=self.context,
                diagnostics=diag_accumulator,
                terminal_failure=False,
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
                admissibility_decision=True,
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

    def _run_collective_outcome_replay(
        self,
        *,
        allowed: bool,
        diag_accumulator: list[GovernanceDiagnostic],
        identity_state: IdentityState,
        replay_restart_events: list[RestartEvent],
        replay_lowering_events: list[LoweringEvent],
        governance: GovernanceInvoker,
    ) -> tuple[ReplayResult, ProvenanceBundle, ReplayEquivalenceReport]:
        """Consume a journalled WS6-D collective outcome from the carried
        journal (WS6-D D6, D6-09 — the mandatory replay-harness integration).

        Mirrors ``_run_journal_backed_replay``'s consumption order and
        fail-explicit posture; NO provider or Registry rediscovery call is
        ever made (D6-10/D6-11) and the result/bundle shapes are unchanged.

        1. Refusal: current governance did not allow the replay — the
           recorded outcome is NOT consumed and NOT published (C-4).
        2. Selection: ``(stage_id, decision_mode)`` lookup in the journal's
           execution scope; absence is classified explicitly (mode
           mismatch, stage mismatch, missing record) — never substituted.
        3. Execution-isolation, record integrity (outcome + provenance
           digests), provenance-chain validation and outcome-schema checks.
        4. Optional round-count assertion when the selection carries
           ``expected_round_count``.
        5. Reuse: the typed recorded outcome is reconstructed by the
           CALLING surface from the returned record boundary evidence — the
           harness itself evidences reuse with structural tokens only
           (decision STATUS tokens, digests, counts) and never leaks raw
           decision values into governance diagnostics.
        """
        carriage = self.accepted_output_carriage
        assert carriage is not None
        selection = carriage.collective_outcome_selection
        assert selection is not None

        if not allowed:
            refusal = _provider_diagnostic(
                code="replay.journal.governance_refused",
                message=(
                    "Journal-backed replay refused by current governance; "
                    "collective outcome not published"
                ),
                details="collective_outcome_reuse=false;governance_revalidated=true",
            )
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=refusal,
                admissibility_allowed=False,
                mismatch_description=(
                    "Journal-backed replay refused by current governance; "
                    "collective outcome not published"
                ),
                mismatch_original={"admissibility_decision": True},
                mismatch_replay={
                    "admissibility_decision": False,
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                },
            )

        record = carriage.journal.lookup_collective_outcome(
            selection.stage_id, selection.decision_mode
        )
        if record is None:
            outcomes = carriage.journal.collective_outcomes()
            if any(
                existing.stage_id == selection.stage_id
                and existing.decision_mode != selection.decision_mode
                for existing in outcomes
            ):
                code = "replay.journal.collective_mode_mismatch"
                reason = (
                    "recorded collective outcomes for stage "
                    f"{selection.stage_id!r} use different decision modes"
                )
            elif any(
                existing.decision_mode == selection.decision_mode
                and existing.stage_id != selection.stage_id
                for existing in outcomes
            ):
                code = "replay.journal.collective_stage_mismatch"
                reason = (
                    "recorded collective outcomes for decision mode "
                    f"{selection.decision_mode!r} belong to different stages"
                )
            else:
                code = "replay.journal.collective_missing_record"
                reason = "no collective-outcome record matches the selection identity"
            expected_selection: dict[str, object] = {
                "stage_id": selection.stage_id,
                "decision_mode": selection.decision_mode,
            }
            if selection.expected_round_count is not None:
                expected_selection["expected_round_count"] = (
                    selection.expected_round_count
                )
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code=code,
                    message=(
                        "Journal-backed replay could not reuse a collective "
                        "outcome: no record matches the selection identity"
                    ),
                    details=reason,
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed to reuse the collective "
                    f"outcome ({code})"
                ),
                mismatch_original={"expected_selection": expected_selection},
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": code,
                },
            )

        # Defence in depth (EMJ-S01): the journal scope guard already pins
        # records to the journal's execution identity; a mismatch here means
        # the storage contract was violated upstream and must fail loudly.
        if record.execution_id != carriage.journal.execution_id:
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code="replay.journal.execution_isolation_mismatch",
                    message=(
                        "Journal-backed replay found a collective-outcome "
                        "record belonging to another execution"
                    ),
                    details=(
                        f"record_execution_id={record.execution_id};"
                        f"journal_execution_id={carriage.journal.execution_id}"
                    ),
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed execution isolation "
                    "verification for the collective outcome"
                ),
                mismatch_original={
                    "expected_execution_id": carriage.journal.execution_id
                },
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": "replay.journal.execution_isolation_mismatch",
                },
            )

        if not carriage.journal.verify_collective_outcome_integrity(record):
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code="replay.journal.collective_integrity_mismatch",
                    message=(
                        "Journal-backed replay found a corrupted "
                        "collective-outcome record"
                    ),
                    details=(
                        f"record_outcome_digest={record.outcome_digest};"
                        "integrity=failed"
                    ),
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed integrity verification "
                    "for the collective outcome"
                ),
                mismatch_original={
                    "expected_outcome_digest": record.outcome_digest
                },
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": "replay.journal.collective_integrity_mismatch",
                },
            )

        provenance = record.provenance
        if provenance is not None:
            # Lazy local import: the provenance module is a runtime-local
            # evidence helper, not a replay-surface dependency (same
            # discipline as the stage executor's EMJ-W12 boundary).
            from chorais.runtime.institutional_provenance import (
                validate_chain,
                verify_chain_digest,
            )

            violations = validate_chain(provenance)
            if violations:
                return self._journal_failure_exit(
                    diag_accumulator=diag_accumulator,
                    identity_state=identity_state,
                    replay_restart_events=replay_restart_events,
                    replay_lowering_events=replay_lowering_events,
                    governance=governance,
                    diagnostic=_provider_diagnostic(
                        code="replay.journal.collective_provenance_invalid",
                        message=(
                            "Journal-backed replay found an invalid "
                            "institutional provenance chain"
                        ),
                        details="violations=" + ",".join(sorted(violations)),
                    ),
                    admissibility_allowed=True,
                    mismatch_description=(
                        "Journal-backed replay failed provenance-chain "
                        "validation for the collective outcome"
                    ),
                    mismatch_original={"expected_chain_valid": True},
                    mismatch_replay={
                        "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                        "code": "replay.journal.collective_provenance_invalid",
                        "violations": sorted(violations),
                    },
                )
            if not verify_chain_digest(provenance, record.provenance_digest or ""):
                return self._journal_failure_exit(
                    diag_accumulator=diag_accumulator,
                    identity_state=identity_state,
                    replay_restart_events=replay_restart_events,
                    replay_lowering_events=replay_lowering_events,
                    governance=governance,
                    diagnostic=_provider_diagnostic(
                        code="replay.journal.collective_provenance_invalid",
                        message=(
                            "Journal-backed replay found a collective-outcome "
                            "record whose provenance chain digest does not "
                            "recompute"
                        ),
                        details="chain_digest=failed",
                    ),
                    admissibility_allowed=True,
                    mismatch_description=(
                        "Journal-backed replay failed provenance-chain digest "
                        "verification for the collective outcome"
                    ),
                    mismatch_original={
                        "expected_provenance_digest": record.provenance_digest
                    },
                    mismatch_replay={
                        "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                        "code": "replay.journal.collective_provenance_invalid",
                    },
                )

        outcome_payload = record.outcome
        recorded_schema = outcome_payload.get("schema_version")
        if recorded_schema != "ws6d-collective-outcome:1.0":
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code="replay.journal.collective_schema_mismatch",
                    message=(
                        "Journal-backed replay found a collective-outcome "
                        "record with an unknown outcome schema"
                    ),
                    details=f"recorded_schema={recorded_schema!r}",
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed schema verification for "
                    "the collective outcome"
                ),
                mismatch_original={
                    "expected_schema": "ws6d-collective-outcome:1.0"
                },
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": "replay.journal.collective_schema_mismatch",
                },
            )

        deliberation_entry = record.round_provenance.get("deliberation")
        recorded_round_count: int | None = None
        if isinstance(deliberation_entry, Mapping):
            rounds_executed = deliberation_entry.get("rounds_executed")
            if isinstance(rounds_executed, int) and not isinstance(
                rounds_executed, bool
            ):
                recorded_round_count = rounds_executed
        if (
            selection.expected_round_count is not None
            and recorded_round_count != selection.expected_round_count
        ):
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code="replay.journal.collective_round_mismatch",
                    message=(
                        "Journal-backed replay found a collective-outcome "
                        "record whose deliberation round count does not "
                        "match the selection"
                    ),
                    details=(
                        f"recorded_round_count={recorded_round_count!r};"
                        f"expected_round_count={selection.expected_round_count!r}"
                    ),
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed the round-count assertion "
                    "for the collective outcome"
                ),
                mismatch_original={
                    "expected_round_count": selection.expected_round_count
                },
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": "replay.journal.collective_round_mismatch",
                    "recorded_round_count": recorded_round_count,
                },
            )

        # Reuse path: distinct, attributable reuse evidence (D6-09/D6-14).
        # Structural tokens only — decision STATUS tokens, digests and
        # counts; raw decision values NEVER enter governance diagnostics.
        evaluations = record.round_provenance.get("evaluations")
        evaluated_flags: dict[str, bool] = {}
        if isinstance(evaluations, Mapping):
            for evaluation_name in sorted(evaluations):
                entry = evaluations.get(evaluation_name)
                if isinstance(entry, Mapping):
                    evaluated_flags[str(evaluation_name)] = bool(
                        entry.get("evaluated", False)
                    )
        evidence_payload: dict[str, object] = {
            "round_count": recorded_round_count,
            "evaluated": evaluated_flags,
        }
        provenance_payload: dict[str, object] = {}
        if provenance is not None:
            integrity_block = provenance.get("integrity")
            chain_digest_value = (
                integrity_block.get("digest")
                if isinstance(integrity_block, Mapping)
                else None
            )
            provenance_payload = {
                **(
                    {"chain_digest": chain_digest_value}
                    if chain_digest_value is not None
                    else {}
                ),
                **(
                    {"node_count": len(provenance.get("nodes", []))}
                    if isinstance(provenance.get("nodes"), list)
                    else {}
                ),
                **(
                    {"edge_count": len(provenance.get("edges", []))}
                    if isinstance(provenance.get("edges"), list)
                    else {}
                ),
            }
        payload = {
            "identity": {
                "execution_id": record.execution_id,
                "stage_id": record.stage_id,
                "decision_mode": record.decision_mode,
                "record_version": record.record_version,
            },
            "integrity": {
                "outcome_digest": record.outcome_digest,
                **(
                    {"provenance_digest": record.provenance_digest}
                    if record.provenance_digest is not None
                    else {}
                ),
                "decision_status": outcome_payload.get("decision_status"),
            },
            "evidence": evidence_payload,
            **(
                {"provenance": provenance_payload}
                if provenance_payload
                else {}
            ),
            "flags": {
                "reuse": True,
                "governance_revalidated": True,
                "admissibility_allowed": True,
                "provider_reinvocation": False,
                "registry_rediscovery": False,
            },
        }
        payload_json = canonical_json(payload)
        diag_accumulator.append(
            _provider_diagnostic(
                code="replay.journal.collective_outcome_reuse",
                message=(
                    "Collective outcome reused from the execution journal; "
                    "provider and Registry rediscovery not invoked"
                ),
                details=payload_json,
            )
        )
        reuse_event = OperationalEvent(
            at=_ts_with_offset(_base_ts(), 50),
            kind="collective_outcome_reuse",
            details=payload_json,
        )

        replay_provenance = replace(
            self.original_provenance,
            identity_chain=identity_state.replay_identity_chain,
            restart_chain=RestartEventChain(events=replay_restart_events),
            lowering_chain=LoweringEventChain(events=replay_lowering_events),
            operational_chain=replace(
                self.original_provenance.operational_chain,
                events=[
                    *self.original_provenance.operational_chain.events,
                    reuse_event,
                ],
            ),
            # Provider chain remains the ORIGINAL events: nothing was
            # invoked during collective-outcome replay.
            governance_chain=_governance_chain_from_diagnostics(
                diagnostics=diag_accumulator,
                permission_drift_detected=self.context.scena_snapshot.permission_drift_detected,
                lowered=self.context.scena_snapshot.lowered,
            ),
            final_outcome=_derive_outcome(
                allowed=True,
                context=self.context,
                diagnostics=diag_accumulator,
                terminal_failure=False,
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
                admissibility_decision=True,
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

    def _run_error_termination_replay(
        self,
        *,
        allowed: bool,
        diag_accumulator: list[GovernanceDiagnostic],
        identity_state: IdentityState,
        replay_restart_events: list[RestartEvent],
        replay_lowering_events: list[LoweringEvent],
        governance: GovernanceInvoker,
    ) -> tuple[ReplayResult, ProvenanceBundle, ReplayEquivalenceReport]:
        """Consume one journalled WS7 error-termination record from the
        carried journal (W7-M6 evidence-integrity commission — the mandatory
        replay-harness consumption of ``ErrorTerminationRecord``).

        Mirrors ``_run_collective_outcome_replay``'s consumption order and
        fail-explicit posture; NO provider, tool or Registry/CSP call is
        ever made and the result/bundle shapes are unchanged.

        1. Refusal: current governance did not allow the replay — the
           recorded evidence is NOT consumed and NOT published (C-4).
        2. Selection: ``(stage_id, invocation_index, event_kind,
           event_sequence)`` lookup in the journal's execution scope;
           absence is classified explicitly (sequence, kind, invocation,
           stage mismatch, missing record) — never substituted.
        3. Execution-isolation, record integrity (stored payload digest vs
           recorded digest) and schema-version verification
           (``ws7-error-termination:1.0``).
        4. Reuse: the recorded evidence is reconstructed as structural
           evidence tokens (canonical/original error identities, severity,
           origin, causal reference, handling/termination/transition
           evidence) — recorded values are carried VERBATIM, never
           re-resolved, re-classified or fabricated; absent optional
           evidence is carried as absent.

        Historical/current governance separation: the record's own
        ``governance_disposition`` is preserved verbatim (historical);
        current revalidation is evidenced separately by the payload flags.
        """
        carriage = self.accepted_output_carriage
        assert carriage is not None
        selection = carriage.error_termination_selection
        assert selection is not None

        if not allowed:
            refusal = _provider_diagnostic(
                code="replay.journal.governance_refused",
                message=(
                    "Journal-backed replay refused by current governance; "
                    "error-termination evidence not published"
                ),
                details="error_termination_reuse=false;governance_revalidated=true",
            )
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=refusal,
                admissibility_allowed=False,
                mismatch_description=(
                    "Journal-backed replay refused by current governance; "
                    "error-termination evidence not published"
                ),
                mismatch_original={"admissibility_decision": True},
                mismatch_replay={
                    "admissibility_decision": False,
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                },
            )

        record = carriage.journal.lookup_error_termination(
            selection.stage_id,
            selection.invocation_index,
            selection.event_kind,
            selection.event_sequence,
        )
        if record is None:
            # Explicit absence is classified against the journal's PUBLIC
            # records accessor — never substituted, never fabricated.
            recorded = carriage.journal.error_termination_records()
            if any(
                existing.stage_id == selection.stage_id
                and existing.invocation_index == selection.invocation_index
                and existing.event_kind == selection.event_kind
                and existing.event_sequence != selection.event_sequence
                for existing in recorded
            ):
                code = "replay.journal.error_termination_sequence_mismatch"
                reason = (
                    "recorded error-termination events for the selected "
                    "(stage, invocation, kind) scope use different event "
                    f"sequences than {selection.event_sequence!r}"
                )
            elif any(
                existing.stage_id == selection.stage_id
                and existing.invocation_index == selection.invocation_index
                and existing.event_kind != selection.event_kind
                for existing in recorded
            ):
                code = "replay.journal.error_termination_kind_mismatch"
                reason = (
                    "recorded error-termination events for the selected "
                    "(stage, invocation) scope use different event kinds "
                    f"than {selection.event_kind!r}"
                )
            elif any(
                existing.stage_id == selection.stage_id
                and existing.invocation_index != selection.invocation_index
                for existing in recorded
            ):
                code = "replay.journal.error_termination_invocation_mismatch"
                reason = (
                    "recorded error-termination events for stage "
                    f"{selection.stage_id!r} belong to different invocations "
                    f"than {selection.invocation_index!r}"
                )
            elif any(existing.stage_id == selection.stage_id for existing in recorded):
                code = "replay.journal.error_termination_stage_present"
                reason = (
                    "recorded error-termination events exist for stage "
                    f"{selection.stage_id!r} but none matches the selection "
                    "identity"
                )
            else:
                code = "replay.journal.error_termination_missing_record"
                reason = "no error-termination record matches the selection identity"
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code=code,
                    message=(
                        "Journal-backed replay could not reuse error-termination "
                        "evidence: no record matches the selection identity"
                    ),
                    details=reason,
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed to reuse the error-termination "
                    f"evidence ({code})"
                ),
                mismatch_original={
                    "expected_selection": {
                        "stage_id": selection.stage_id,
                        "invocation_index": selection.invocation_index,
                        "event_kind": selection.event_kind,
                        "event_sequence": selection.event_sequence,
                    }
                },
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": code,
                },
            )

        # Defence in depth (EMJ-S01): the journal scope guard already pins
        # records to the journal's execution identity; a mismatch here means
        # the storage contract was violated upstream and must fail loudly.
        if record.execution_id != carriage.journal.execution_id:
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code="replay.journal.execution_isolation_mismatch",
                    message=(
                        "Journal-backed replay found an error-termination "
                        "record belonging to another execution"
                    ),
                    details=(
                        f"record_execution_id={record.execution_id};"
                        f"journal_execution_id={carriage.journal.execution_id}"
                    ),
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed execution isolation "
                    "verification for the error-termination evidence"
                ),
                mismatch_original={
                    "expected_execution_id": carriage.journal.execution_id
                },
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": "replay.journal.execution_isolation_mismatch",
                },
            )

        if not carriage.journal.verify_error_termination_integrity(record):
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code="replay.journal.error_termination_integrity_mismatch",
                    message=(
                        "Journal-backed replay found a corrupted "
                        "error-termination record"
                    ),
                    details=(
                        f"record_digest={record.record_digest};"
                        "integrity=failed"
                    ),
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed integrity verification "
                    "for the error-termination evidence"
                ),
                mismatch_original={
                    "expected_record_digest": record.record_digest
                },
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": "replay.journal.error_termination_integrity_mismatch",
                },
            )

        payload_data = record.payload
        recorded_schema = payload_data.get("schema_version")
        if recorded_schema != "ws7-error-termination:1.0":
            return self._journal_failure_exit(
                diag_accumulator=diag_accumulator,
                identity_state=identity_state,
                replay_restart_events=replay_restart_events,
                replay_lowering_events=replay_lowering_events,
                governance=governance,
                diagnostic=_provider_diagnostic(
                    code="replay.journal.error_termination_schema_mismatch",
                    message=(
                        "Journal-backed replay found an error-termination "
                        "record with an unknown record schema"
                    ),
                    details=f"recorded_schema={recorded_schema!r}",
                ),
                admissibility_allowed=True,
                mismatch_description=(
                    "Journal-backed replay failed schema verification for "
                    "the error-termination evidence"
                ),
                mismatch_original={
                    "expected_schema": "ws7-error-termination:1.0"
                },
                mismatch_replay={
                    "failure_type": ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
                    "code": "replay.journal.error_termination_schema_mismatch",
                },
            )

        # Reuse path: distinct, attributable reuse evidence. Recorded
        # evidence identities are carried VERBATIM — never re-resolved,
        # re-classified or fabricated; absent optional evidence is omitted
        # (mandatory absence semantics).
        evidence_payload: dict[str, object] = {
            "canonical_error_code": payload_data.get("canonical_error_code"),
            "severity": payload_data.get("severity"),
            "origin_subsystem": payload_data.get("origin_subsystem"),
            "origin_execution_scope": payload_data.get("origin_execution_scope"),
            "causal_chain_reference": payload_data.get("causal_chain_reference"),
            "handling_disposition": payload_data.get("handling_disposition"),
            "governance_disposition": payload_data.get("governance_disposition"),
            # Exactly one of the two original-identity dimensions is present
            # by construction (builder XOR contract); both keys are carried
            # only when the record carries them.
            **(
                {"original_error_code": payload_data["original_error_code"]}
                if "original_error_code" in payload_data
                else {}
            ),
            **(
                {
                    "original_code_absent_reason": payload_data[
                        "original_code_absent_reason"
                    ]
                }
                if "original_code_absent_reason" in payload_data
                else {}
            ),
            **(
                {"termination_kind": payload_data["termination_kind"]}
                if "termination_kind" in payload_data
                else {}
            ),
            **(
                {"termination_reason": payload_data["termination_reason"]}
                if "termination_reason" in payload_data
                else {}
            ),
            **(
                {"transition_reference": payload_data["transition_reference"]}
                if "transition_reference" in payload_data
                else {}
            ),
            **(
                {"effective_priority": payload_data["effective_priority"]}
                if "effective_priority" in payload_data
                else {}
            ),
            **(
                {"selection_reason": payload_data["selection_reason"]}
                if "selection_reason" in payload_data
                else {}
            ),
        }
        payload = {
            "identity": {
                "execution_id": record.execution_id,
                "stage_id": record.stage_id,
                "invocation_index": record.invocation_index,
                "event_kind": record.event_kind,
                "event_sequence": record.event_sequence,
                "record_version": record.record_version,
                "event_reference": payload_data.get("event_reference"),
            },
            "integrity": {
                "record_digest": record.record_digest,
            },
            "evidence": evidence_payload,
            "flags": {
                "reuse": True,
                "governance_revalidated": True,
                "admissibility_allowed": True,
                "provider_reinvocation": False,
                "registry_rediscovery": False,
            },
        }
        payload_json = canonical_json(payload)
        diag_accumulator.append(
            _provider_diagnostic(
                code="replay.journal.error_termination_reuse",
                message=(
                    "Error-termination evidence reused from the execution "
                    "journal; provider, tool and Registry rediscovery not "
                    "invoked"
                ),
                details=payload_json,
            )
        )
        reuse_event = OperationalEvent(
            at=_ts_with_offset(_base_ts(), 50),
            kind="error_termination_reuse",
            details=payload_json,
        )

        # Recorded termination semantics are RECONSTRUCTED, not re-derived:
        # a recorded terminate_error/terminate_success event maps to the
        # matching outcome; every other recorded event (error_raised,
        # error_classified, transition_selected, next_stage) left the
        # recorded execution running, so the replay outcome derives from
        # current revalidation exactly as the other reuse paths do.
        if (
            record.event_kind == "termination"
            and payload_data.get("termination_kind") == "terminate_error"
        ):
            replay_outcome = ScenaOutcome.FAILED
        elif (
            record.event_kind == "termination"
            and payload_data.get("termination_kind") == "terminate_success"
        ):
            replay_outcome = ScenaOutcome.SUCCESS
        else:
            replay_outcome = _derive_outcome(
                allowed=True,
                context=self.context,
                diagnostics=diag_accumulator,
                terminal_failure=False,
            )

        replay_provenance = replace(
            self.original_provenance,
            identity_chain=identity_state.replay_identity_chain,
            restart_chain=RestartEventChain(events=replay_restart_events),
            lowering_chain=LoweringEventChain(events=replay_lowering_events),
            operational_chain=replace(
                self.original_provenance.operational_chain,
                events=[
                    *self.original_provenance.operational_chain.events,
                    reuse_event,
                ],
            ),
            # Provider chain remains the ORIGINAL events: nothing was
            # invoked during error-termination evidence replay.
            governance_chain=_governance_chain_from_diagnostics(
                diagnostics=diag_accumulator,
                permission_drift_detected=self.context.scena_snapshot.permission_drift_detected,
                lowered=self.context.scena_snapshot.lowered,
            ),
            final_outcome=replay_outcome,
        )

        audit_record = governance.engine.last_audit_record
        if audit_record is None:
            raise RuntimeError("Replay governance evaluation produced no audit record")

        replay_result = ReplayResult(
            governance_decisions=replay_provenance.governance_chain,
            diagnostics=diag_accumulator,
            audit_record=audit_record,
            trace_overlay=ExecutionTraceOverlay(
                admissibility_decision=True,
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

    def _journal_failure_exit(
        self,
        *,
        diag_accumulator: list[GovernanceDiagnostic],
        identity_state: IdentityState,
        replay_restart_events: list[RestartEvent],
        replay_lowering_events: list[LoweringEvent],
        governance: GovernanceInvoker,
        diagnostic: GovernanceDiagnostic,
        admissibility_allowed: bool,
        mismatch_description: str,
        mismatch_original: object,
        mismatch_replay: object,
    ) -> tuple[ReplayResult, ProvenanceBundle, ReplayEquivalenceReport]:
        """Explicit journal-reuse failure exit (mirrors the schema-
        incompatibility precedent). Governance PASSED for record-level
        failures (admissibility_allowed=True — the refusal is journal-level,
        not governance-level); the governance refusal exit reports the
        current governance decision instead.
        """
        diag_accumulator.append(diagnostic)
        failure = ReplayFailure(
            type=ReplayFailureType.JOURNAL_REUSE_FAILURE,
            diagnostics=[diagnostic],
        )

        replay_provenance = replace(
            self.original_provenance,
            identity_chain=identity_state.replay_identity_chain,
            restart_chain=RestartEventChain(events=replay_restart_events),
            lowering_chain=LoweringEventChain(events=replay_lowering_events),
            governance_chain=_governance_chain_from_diagnostics(
                diagnostics=diag_accumulator,
                permission_drift_detected=self.context.scena_snapshot.permission_drift_detected,
                lowered=self.context.scena_snapshot.lowered,
            ),
            final_outcome=ScenaOutcome.FAILED,
        )

        audit_record = governance.engine.last_audit_record
        if audit_record is None:
            raise RuntimeError("Replay governance evaluation produced no audit record")

        replay_result = ReplayResult(
            governance_decisions=replay_provenance.governance_chain,
            diagnostics=diag_accumulator,
            audit_record=audit_record,
            trace_overlay=ExecutionTraceOverlay(
                admissibility_decision=admissibility_allowed,
                diagnostics=diag_accumulator,
            ),
            final_outcome=ScenaOutcome.FAILED,
            schema_version=self.context.schema_version,
        )

        report = ReplayEquivalenceReport(
            equivalent=False,
            mismatches=[
                ReplayMismatch(
                    domain=(
                        ReplayMismatchDomain.GOVERNANCE_DECISION
                        if not admissibility_allowed
                        else ReplayMismatchDomain.OUTCOME
                    ),
                    description=mismatch_description,
                    original_value=mismatch_original,
                    replay_value=mismatch_replay,
                )
            ],
        )
        report, replay_provenance = attach_canon_confidence(
            replay_result=replay_result,
            provenance=replay_provenance,
            equivalence=report,
        )
        return replay_result, replay_provenance, report


def _classify_journal_absence(
    journal: Any,
    selection: AcceptedOutputSelection,
) -> tuple[str, str]:
    """Classify why a selection matched no exact record (EMJ-R04..R07).

    Uses only the journal's public ``records()`` accessor so the replay
    surface never touches journal internals. Classification order mirrors
    the identity dimensions: full-partial matches first (stage, invocation,
    persona, input), then a probe that drops the input identity to detect
    execution-plan divergence.

    WS6-C M5: the WS6-C per-document identity dimensions
    ``(member_id, output_index)`` refine the classification additively.
    Multiple records can share one legacy partial key legitimately (the
    per-document records of one multiple-output member), so conflict is
    only reported among records matching the selection's identity
    dimensions; a differing member identity or output index classifies as
    an explicit identity mismatch rather than a conflict. Legacy selections
    (both dimensions ``None``) against legacy records classify exactly as
    before this extension — no historical reinterpretation.
    """
    partial_key = (
        selection.stage_id,
        selection.invocation_index,
        selection.persona_name,
        selection.input_hash,
    )
    candidates = [
        record
        for record in journal.records()
        if (
            record.stage_id,
            record.invocation_index,
            record.persona_name,
            record.input_hash,
        )
        == partial_key
    ]
    member_output_candidates = [
        record
        for record in candidates
        if record.member_id == selection.member_id
        and record.output_index == selection.output_index
    ]
    if len(member_output_candidates) > 1:
        return (
            "replay.journal.conflicting_records",
            "multiple conflicting records match the selection identity",
        )
    if len(member_output_candidates) == 1:
        candidate = member_output_candidates[0]
        if candidate.persona_version != selection.persona_version:
            return (
                "replay.journal.persona_version_mismatch",
                f"recorded persona version {candidate.persona_version!r} does "
                f"not match selection {selection.persona_version!r}",
            )
        return (
            "replay.journal.schema_mismatch",
            f"recorded schema identity {candidate.schema_identity!r} does not "
            f"match selection {selection.schema_identity!r}",
        )
    if candidates:
        # Records exist for the legacy partial key but none carries the
        # selection's WS6-C identity dimensions — classify WHICH dimension
        # diverged, explicitly (M5: no silent fallback, no misclassification
        # of per-document siblings as conflicts).
        if any(record.member_id != selection.member_id for record in candidates):
            recorded = sorted(
                {record.member_id for record in candidates}, key=str
            )
            return (
                "replay.journal.member_identity_mismatch",
                "recorded member identity does not match the selection: "
                f"recorded {recorded!r} vs selection member_id "
                f"{selection.member_id!r}",
            )
        recorded_indices = sorted(
            {record.output_index for record in candidates}, key=str
        )
        return (
            "replay.journal.output_index_mismatch",
            "recorded output index does not match the selection: recorded "
            f"{recorded_indices!r} vs selection output_index "
            f"{selection.output_index!r}",
        )
    probe_key = (
        selection.stage_id,
        selection.invocation_index,
        selection.persona_name,
        selection.persona_version,
        selection.schema_identity,
    )
    probe = [
        record
        for record in journal.records()
        if (
            record.stage_id,
            record.invocation_index,
            record.persona_name,
            record.persona_version,
            record.schema_identity,
        )
        == probe_key
    ]
    if probe:
        return (
            "replay.journal.execution_plan_mismatch",
            "recorded input identity differs from the selection input identity",
        )
    return (
        "replay.journal.missing_record",
        "no accepted-output record matches the selection identity",
    )


def _type_tokens(value: Any) -> Any:
    """Structural type evidence for a reused value (EMJ-R02/E2E-J2).

    Returns the type skeleton of a JSON-compatible value — the payload
    shape is evidenced without carrying the payload's values into the
    governance diagnostics surface.
    """
    if value is None:
        return None
    if isinstance(value, bool):
        return "bool"
    if isinstance(value, int):
        return "int"
    if isinstance(value, float):
        return "float"
    if isinstance(value, str):
        return "string"
    if isinstance(value, list):
        return [_type_tokens(item) for item in value]
    if isinstance(value, dict):
        return {key: _type_tokens(item) for key, item in value.items()}
    return type(value).__name__


def replay_scena(
    context: ReplayContext,
    original_provenance: ProvenanceBundle,
    *,
    accepted_output_carriage: AcceptedOutputCarriage | None = None,
) -> tuple[ReplayResult, ProvenanceBundle, ReplayEquivalenceReport]:
    """Replay a Scena against original provenance.

    Pass ``accepted_output_carriage`` to select journal-backed replay
    (EMR-II-A): previously accepted persona outputs are reused from the
    explicitly carried journal instead of being regenerated. Without the
    carriage the historical outcome-only simulation behaviour is unchanged.
    """
    orchestrator = ReplayOrchestrator(
        context=context,
        original_provenance=original_provenance,
        registry=DEFAULT_REPLAY_ARTIFACT_REGISTRY,
        accepted_output_carriage=accepted_output_carriage,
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
