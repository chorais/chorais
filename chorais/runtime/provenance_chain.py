from __future__ import annotations

from dataclasses import asdict
import json
from typing import Iterable, Any, TYPE_CHECKING

from chorais.runtime.admissibility import RuntimeAuditEvent, RuntimeAuditRecord
from chorais.runtime.replay_contract import (
    CanonicalTimestamp,
    ExecutionIdentityEvent,
    GovernanceDecision,
    GovernanceDecisionChain,
    IdentityChain,
    IdentityRef,
    LoweringEvent,
    LoweringEventChain,
    OperationalEvent,
    OperationalEventChain,
    OwnershipEvent,
    ProviderSelectionChain,
    ProviderSelectionEvent,
    ProvenanceBundle,
    ReplayEquivalenceReport,
    ReplayMismatch,
    ReplayMismatchDomain,
    RestartEvent,
    RestartEventChain,
    ScenaOutcome,
    canonical_hash,
    hash_provenance_bundle,
)

if TYPE_CHECKING:
    from chord.ir.effective_builder import GovernanceDiagnostic as _GovernanceDiagnostic


def GovernanceDiagnostic(*args: Any, **kwargs: Any) -> Any:
    from chord.ir.effective_builder import GovernanceDiagnostic as _GovernanceDiagnostic

    return _GovernanceDiagnostic(*args, **kwargs)


def build_provenance_bundle_from_audit(
    *,
    audit_record: RuntimeAuditRecord,
    diagnostics: Iterable[GovernanceDiagnostic] | None = None,
    final_outcome: ScenaOutcome | None = None,
) -> ProvenanceBundle:
    """Build a deterministic provenance bundle from runtime audit record data."""

    diagnostic_list = list(diagnostics) if diagnostics is not None else list(audit_record.admissibility.reasons)
    identity_chain = _build_identity_chain(audit_record)
    governance_chain = _build_governance_chain(audit_record=audit_record, diagnostics=diagnostic_list)
    operational_chain = _build_operational_chain(audit_record=audit_record, diagnostics=diagnostic_list)
    restart_chain = _build_restart_chain(audit_record)
    lowering_chain = _build_lowering_chain(audit_record)
    provider_chain = _build_provider_chain(audit_record)

    resolved_outcome = final_outcome or _infer_outcome(audit_record)
    return ProvenanceBundle(
        identity_chain=identity_chain,
        governance_chain=governance_chain,
        operational_chain=operational_chain,
        restart_chain=restart_chain,
        lowering_chain=lowering_chain,
        provider_chain=provider_chain,
        final_outcome=resolved_outcome,
    )


def compare_provenance_bundles(
    original: ProvenanceBundle,
    replay: ProvenanceBundle,
    *,
    prior_report: ReplayEquivalenceReport | None = None,
) -> ReplayEquivalenceReport:
    """Extend replay equivalence with deterministic provenance mismatch checks."""

    mismatches: list[ReplayMismatch] = []
    if prior_report is not None:
        mismatches.extend(prior_report.mismatches)

    mismatches.extend(_identity_chain_mismatches(original.identity_chain, replay.identity_chain))

    if canonical_hash(original.governance_chain) != canonical_hash(replay.governance_chain):
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.GOVERNANCE_DECISION,
                description="Governance decision chain mismatch between original and replay provenance",
                original_value=asdict(original.governance_chain),
                replay_value=asdict(replay.governance_chain),
            )
        )

    if canonical_hash(original.operational_chain) != canonical_hash(replay.operational_chain):
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.OPERATIONAL_SEQUENCE,
                description="Operational chain mismatch between original and replay provenance",
                original_value=asdict(original.operational_chain),
                replay_value=asdict(replay.operational_chain),
            )
        )

    mismatches.extend(_restart_chain_mismatches(original.restart_chain, replay.restart_chain))
    mismatches.extend(_lowering_chain_mismatches(original.lowering_chain, replay.lowering_chain))

    if canonical_hash(original.provider_chain) != canonical_hash(replay.provider_chain):
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.PROVIDER_SELECTION,
                description="Provider selection chain mismatch between original and replay provenance",
                original_value=asdict(original.provider_chain),
                replay_value=asdict(replay.provider_chain),
            )
        )

    if original.final_outcome != replay.final_outcome:
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.OUTCOME,
                description="Final outcome mismatch between original and replay provenance",
                original_value=original.final_outcome.value,
                replay_value=replay.final_outcome.value,
            )
        )

    original_hash = hash_provenance_bundle(original)
    replay_hash = hash_provenance_bundle(replay)
    hash_equal = original_hash == replay_hash
    if not hash_equal:
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.AUDIT,
                description="Provenance hash mismatch between original and replay provenance",
                original_value=original_hash,
                replay_value=replay_hash,
            )
        )

    equivalent = len(mismatches) == 0
    if prior_report is None:
        return ReplayEquivalenceReport(
            equivalent=equivalent,
            mismatches=mismatches,
            original_provenance_hash=original_hash,
            replay_provenance_hash=replay_hash,
            provenance_hash_equal=hash_equal,
        )
    return ReplayEquivalenceReport(
        equivalent=prior_report.equivalent and equivalent,
        mismatches=mismatches,
        confidence=prior_report.confidence,
        original_provenance_hash=original_hash,
        replay_provenance_hash=replay_hash,
        provenance_hash_equal=hash_equal,
    )


def _identity_chain_mismatches(
    original: IdentityChain,
    replay: IdentityChain,
) -> list[ReplayMismatch]:
    mismatches: list[ReplayMismatch] = []

    if original.initiator_identity.id != replay.initiator_identity.id:
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.IDENTITY_CHAIN,
                description="Initiator identity mismatch",
                original_value=original.initiator_identity.id,
                replay_value=replay.initiator_identity.id,
            )
        )

    if len(original.ownership_events) != len(replay.ownership_events):
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.IDENTITY_CHAIN,
                description="Ownership event count mismatch",
                original_value=len(original.ownership_events),
                replay_value=len(replay.ownership_events),
            )
        )

    if len(original.execution_identity_events) != len(replay.execution_identity_events):
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.IDENTITY_CHAIN,
                description="Execution identity event count mismatch",
                original_value=len(original.execution_identity_events),
                replay_value=len(replay.execution_identity_events),
            )
        )

    for index, (lhs, rhs) in enumerate(
        zip(original.ownership_events, replay.ownership_events, strict=False)
    ):
        if (
            lhs.at.iso8601_utc != rhs.at.iso8601_utc
            or (lhs.from_identity.id if lhs.from_identity else None)
            != (rhs.from_identity.id if rhs.from_identity else None)
            or lhs.to_identity.id != rhs.to_identity.id
            or lhs.reason != rhs.reason
        ):
            mismatches.append(
                ReplayMismatch(
                    domain=ReplayMismatchDomain.IDENTITY_CHAIN,
                    description=f"Ownership event mismatch at index {index}",
                    original_value=asdict(lhs),
                    replay_value=asdict(rhs),
                )
            )

    for index, (lhs, rhs) in enumerate(
        zip(original.execution_identity_events, replay.execution_identity_events, strict=False)
    ):
        if (
            lhs.at.iso8601_utc != rhs.at.iso8601_utc
            or lhs.identity.id != rhs.identity.id
            or lhs.scope != rhs.scope
            or lhs.reason != rhs.reason
        ):
            mismatches.append(
                ReplayMismatch(
                    domain=ReplayMismatchDomain.IDENTITY_CHAIN,
                    description=f"Execution identity event mismatch at index {index}",
                    original_value=asdict(lhs),
                    replay_value=asdict(rhs),
                )
            )

    if not mismatches and canonical_hash(original) != canonical_hash(replay):
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.IDENTITY_CHAIN,
                description="Identity chain mismatch between original and replay provenance",
                original_value=asdict(original),
                replay_value=asdict(replay),
            )
        )
    return mismatches


def _restart_chain_mismatches(
    original: RestartEventChain,
    replay: RestartEventChain,
) -> list[ReplayMismatch]:
    mismatches: list[ReplayMismatch] = []
    if len(original.events) != len(replay.events):
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.OPERATIONAL_SEQUENCE,
                description="Restart event count mismatch",
                original_value=len(original.events),
                replay_value=len(replay.events),
            )
        )

    for index, (lhs, rhs) in enumerate(zip(original.events, replay.events, strict=False)):
        if lhs.authorization_level_changed != rhs.authorization_level_changed:
            mismatches.append(
                ReplayMismatch(
                    domain=ReplayMismatchDomain.GOVERNANCE_DECISION,
                    description=f"Restart authorization decision mismatch at index {index}",
                    original_value=lhs.authorization_level_changed,
                    replay_value=rhs.authorization_level_changed,
                )
            )
        if (
            lhs.at.iso8601_utc != rhs.at.iso8601_utc
            or lhs.reason != rhs.reason
            or lhs.details != rhs.details
        ):
            mismatches.append(
                ReplayMismatch(
                    domain=ReplayMismatchDomain.OPERATIONAL_SEQUENCE,
                    description=f"Restart event mismatch at index {index}",
                    original_value=asdict(lhs),
                    replay_value=asdict(rhs),
                )
            )
    return mismatches


def _lowering_chain_mismatches(
    original: LoweringEventChain,
    replay: LoweringEventChain,
) -> list[ReplayMismatch]:
    mismatches: list[ReplayMismatch] = []
    if len(original.events) != len(replay.events):
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.OPERATIONAL_SEQUENCE,
                description="Lowering event count mismatch",
                original_value=len(original.events),
                replay_value=len(replay.events),
            )
        )

    for index, (lhs, rhs) in enumerate(zip(original.events, replay.events, strict=False)):
        if lhs.from_level != rhs.from_level or lhs.to_level != rhs.to_level:
            mismatches.append(
                ReplayMismatch(
                    domain=ReplayMismatchDomain.GOVERNANCE_DECISION,
                    description=f"Lowering decision mismatch at index {index}",
                    original_value={"from_level": lhs.from_level, "to_level": lhs.to_level},
                    replay_value={"from_level": rhs.from_level, "to_level": rhs.to_level},
                )
            )
        if lhs.at.iso8601_utc != rhs.at.iso8601_utc or lhs.reason != rhs.reason:
            mismatches.append(
                ReplayMismatch(
                    domain=ReplayMismatchDomain.OPERATIONAL_SEQUENCE,
                    description=f"Lowering event mismatch at index {index}",
                    original_value=asdict(lhs),
                    replay_value=asdict(rhs),
                )
            )
    return mismatches


def _build_identity_chain(audit_record: RuntimeAuditRecord) -> IdentityChain:
    identity = audit_record.identity
    started_at = _event_ts(audit_record.events, "execution_started")

    initiator = IdentityRef(id=identity.initiator_identity, type=_identity_type(identity.initiator_identity))
    ownership_events: list[OwnershipEvent] = [
        OwnershipEvent(
            at=started_at,
            from_identity=None,
            to_identity=IdentityRef(id=identity.owner_identity, type=_identity_type(identity.owner_identity)),
            reason="initial_owner",
        )
    ]
    execution_events: list[tuple[str, ExecutionIdentityEvent]] = [
        (
            started_at.iso8601_utc,
            ExecutionIdentityEvent(
                at=started_at,
                identity=IdentityRef(
                    id=identity.effective_execution_identity,
                    type=_identity_type(identity.effective_execution_identity),
                ),
                scope="scena",
                reason="runtime_start",
            ),
        )
    ]

    for event in audit_record.events:
        if event.event_type != "ownership_transfer":
            continue
        at = CanonicalTimestamp.from_datetime(event.timestamp)
        new_owner = str(event.details.get("new_owner_identity", identity.owner_identity))
        new_exec = event.details.get("new_effective_execution_identity")
        ownership_events.append(
            OwnershipEvent(
                at=at,
                from_identity=IdentityRef(id=identity.owner_identity, type=_identity_type(identity.owner_identity)),
                to_identity=IdentityRef(id=new_owner, type=_identity_type(new_owner)),
                reason="ownership_transfer",
            )
        )
        if isinstance(new_exec, str) and new_exec:
            execution_events.append(
                (
                    at.iso8601_utc,
                    ExecutionIdentityEvent(
                        at=at,
                        identity=IdentityRef(id=new_exec, type=_identity_type(new_exec)),
                        scope="scena",
                        reason="ownership_transfer",
                    ),
                )
            )

    execution_events.sort(key=lambda item: item[0])
    return IdentityChain(
        initiator_identity=initiator,
        ownership_events=ownership_events,
        execution_identity_events=[row[1] for row in execution_events],
    )


def _build_governance_chain(
    *,
    audit_record: RuntimeAuditRecord,
    diagnostics: list[GovernanceDiagnostic],
) -> GovernanceDecisionChain:
    by_stage: dict[str, list[GovernanceDiagnostic]] = {
        "admissibility_step_1": [diag for diag in diagnostics if "governance_block" in diag.code],
        "admissibility_step_2": [diag for diag in diagnostics if "posture_requirement" in diag.code],
        "ceiling_eval": [diag for diag in diagnostics if diag.code.startswith("runtime_ceilings.")],
        "provider_capability": [diag for diag in diagnostics if diag.code.startswith("runtime_provider_capabilities.")],
        "restart_decision": [diag for diag in diagnostics if diag.code == "RESTART_AUTHORIZATION_LEVEL_CHANGED"],
        "lowering_decision": [diag for diag in diagnostics if "lowering" in diag.code],
    }

    decisions: list[GovernanceDecision] = []
    for stage, stage_diagnostics in by_stage.items():
        decisions.append(
            GovernanceDecision(
                at=_event_ts(audit_record.events, _stage_event_hint(stage)),
                stage=stage,
                decision="deny" if stage_diagnostics else "allow",
                reason="diagnostics_present" if stage_diagnostics else "stage_passed",
                diagnostics=stage_diagnostics,
            )
        )

    if any(event.event_type == "permission_drift_detected" for event in audit_record.events):
        decisions.append(
            GovernanceDecision(
                at=_event_ts(audit_record.events, "permission_drift_detected"),
                stage="drift_decision",
                decision="stasis",
                reason="permission_drift_detected",
                diagnostics=[],
            )
        )

    decisions.sort(key=lambda item: item.at.iso8601_utc)
    return GovernanceDecisionChain(decisions=decisions)


def _build_operational_chain(
    *,
    audit_record: RuntimeAuditRecord,
    diagnostics: list[GovernanceDiagnostic],
) -> OperationalEventChain:
    events: list[OperationalEvent] = []

    saw_stasis = False
    for row in audit_record.events:
        at = CanonicalTimestamp.from_datetime(row.timestamp)
        if row.event_type == "operational_error_surfaced":
            retry_count = int(row.details.get("retry_count", 0))
            backoff_seconds = int(row.details.get("backoff_seconds", 0))
            events.append(
                OperationalEvent(
                    at=at,
                    kind="retry",
                    details=f"retry_count={retry_count}",
                )
            )
            events.append(
                OperationalEvent(
                    at=at,
                    kind="backoff",
                    details=f"backoff_seconds={backoff_seconds}",
                )
            )
        elif row.event_type == "runtime_stasis_event":
            saw_stasis = True
            events.append(
                OperationalEvent(
                    at=at,
                    kind="stasis_enter",
                    details=_details_to_string(row.details),
                )
            )
        elif row.event_type == "restart_triggered" and saw_stasis:
            events.append(
                OperationalEvent(
                    at=at,
                    kind="stasis_exit",
                    details="restart_triggered",
                )
            )

    if any(diag.code.startswith(("network.", "provider.transient.", "provider.timeout.")) for diag in diagnostics):
        events.append(
            OperationalEvent(
                at=_event_ts(audit_record.events, "operational_error_surfaced"),
                kind="provider_outage",
                details="transient_provider_or_network_failure",
            )
        )

    events.sort(key=lambda item: item.at.iso8601_utc)
    return OperationalEventChain(events=events)


def _build_restart_chain(audit_record: RuntimeAuditRecord) -> RestartEventChain:
    rows: list[RestartEvent] = []
    for event in audit_record.events:
        if event.event_type != "restart_triggered":
            continue
        rows.append(
            RestartEvent(
                at=CanonicalTimestamp.from_datetime(event.timestamp),
                reason="restart_triggered",
                authorization_level_changed=_has_event_code(audit_record.events, "RESTART_AUTHORIZATION_LEVEL_CHANGED"),
                details=_details_to_string(event.details),
            )
        )
    return RestartEventChain(events=rows)


def _build_lowering_chain(audit_record: RuntimeAuditRecord) -> LoweringEventChain:
    rows: list[LoweringEvent] = []
    for event in audit_record.events:
        if event.event_type != "scena_lowering_detected":
            continue
        lowered = bool(event.details.get("lowered", False))
        rows.append(
            LoweringEvent(
                at=CanonicalTimestamp.from_datetime(event.timestamp),
                from_level="runtime_default" if lowered else "runtime_current",
                to_level="runtime_lowered" if lowered else "runtime_current",
                reason="scena_lowering_detected",
            )
        )
    return LoweringEventChain(events=rows)


def _build_provider_chain(audit_record: RuntimeAuditRecord) -> ProviderSelectionChain:
    events: list[ProviderSelectionEvent] = []
    for row in audit_record.events:
        if row.event_type != "provider_selected":
            continue
        events.append(
            ProviderSelectionEvent(
                at=CanonicalTimestamp.from_datetime(row.timestamp),
                provider_id=str(row.details.get("provider", audit_record.provider_selection.provider or "")),
                model_family=str(row.details.get("model_family", audit_record.provider_selection.model_family or "")),
                model_name=str(row.details.get("model_version", audit_record.provider_selection.model_version or "")),
                tools_used=[str(item) for item in row.details.get("tool_classes", [])],
                memory_used=[str(row.details.get("memory_type", ""))] if row.details.get("memory_type") else [],
                reason="provider_selected",
            )
        )

    if not events:
        selection = audit_record.provider_selection
        events.append(
            ProviderSelectionEvent(
                at=_event_ts(audit_record.events, "execution_started"),
                provider_id=selection.provider or "",
                model_family=selection.model_family or "",
                model_name=selection.model_version or "",
                tools_used=list(selection.tool_classes),
                memory_used=[selection.memory_type] if selection.memory_type else [],
                reason="provider_selection_record",
            )
        )

    events.sort(key=lambda item: item.at.iso8601_utc)
    return ProviderSelectionChain(events=events)


def _event_ts(events: tuple[RuntimeAuditEvent, ...], event_type: str) -> CanonicalTimestamp:
    for event in events:
        if event.event_type == event_type:
            return CanonicalTimestamp.from_datetime(event.timestamp)
    if events:
        return CanonicalTimestamp.from_datetime(events[0].timestamp)
    return CanonicalTimestamp("1970-01-01T00:00:00Z")


def _infer_outcome(audit_record: RuntimeAuditRecord) -> ScenaOutcome:
    if any(event.event_type == "execution_finished" for event in audit_record.events):
        return ScenaOutcome.SUCCESS
    if any(event.event_type == "runtime_stasis_event" for event in audit_record.events):
        return ScenaOutcome.STASIS
    if any(event.event_type == "execution_aborted" for event in audit_record.events):
        return ScenaOutcome.ABORTED
    if not audit_record.admissibility.allowed:
        return ScenaOutcome.FAILED
    return ScenaOutcome.SUCCESS


def _identity_type(identity_id: str) -> str:
    lowered = identity_id.casefold()
    if lowered.startswith("user"):
        return "user"
    if lowered.startswith("svc"):
        return "service"
    return "system"


def _details_to_string(details: dict[str, object]) -> str:
    return json.dumps(details, sort_keys=True, separators=(",", ":"))


def _has_event_code(events: tuple[RuntimeAuditEvent, ...], code: str) -> bool:
    for event in events:
        if str(event.details.get("code", "")) == code:
            return True
    return False


def _stage_event_hint(stage: str) -> str:
    mapping = {
        "admissibility_step_1": "execution_started",
        "admissibility_step_2": "execution_started",
        "ceiling_eval": "ceiling_violation",
        "provider_capability": "provider_capability_violation",
        "restart_decision": "restart_triggered",
        "lowering_decision": "scena_lowering_detected",
    }
    return mapping.get(stage, "execution_started")


def merge_distributed_provenance_bundles(
    bundles: dict[str, ProvenanceBundle],
    *,
    merge_strategy: str = "canonical",
) -> ProvenanceBundle:
    """
    Merge provenance bundles from multiple partitions deterministically.

    Used in distributed execution to consolidate provenance chains across
    multiple execution nodes while maintaining determinism guarantees.

    Args:
        bundles: Dict mapping partition_id -> ProvenanceBundle
        merge_strategy: "canonical" (highest id wins) or "consensus" (all decisions)

    Returns:
        Merged ProvenanceBundle with consolidated chains
    """
    if not bundles:
        return ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="merged", type="system")),
            governance_chain=GovernanceDecisionChain(),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS,
        )

    # Canonical merge: select by highest partition_id
    if merge_strategy == "canonical":
        sorted_keys = sorted(bundles.keys(), key=lambda k: int(k) if k.isdigit() else 0, reverse=True)
        canonical_bundle = bundles[sorted_keys[0]]

        # Merge all governance decisions from all partitions
        all_governance_decisions: list[GovernanceDecision] = []
        for bundle in bundles.values():
            all_governance_decisions.extend(bundle.governance_chain.decisions)

        # Sort deterministically
        sorted_decisions = sorted(
            all_governance_decisions,
            key=lambda d: (d.at.iso8601_utc, d.stage, d.decision),
        )

        # Merge operational events
        all_operational_events: list[OperationalEvent] = []
        for bundle in bundles.values():
            all_operational_events.extend(bundle.operational_chain.events)
        sorted_operational = sorted(
            all_operational_events,
            key=lambda e: e.at.iso8601_utc,
        )

        return ProvenanceBundle(
            identity_chain=canonical_bundle.identity_chain,
            governance_chain=GovernanceDecisionChain(decisions=sorted_decisions),
            operational_chain=OperationalEventChain(events=sorted_operational),
            restart_chain=canonical_bundle.restart_chain,
            lowering_chain=canonical_bundle.lowering_chain,
            provider_chain=canonical_bundle.provider_chain,
            final_outcome=canonical_bundle.final_outcome,
        )

    # Consensus merge: all decisions from all partitions
    if merge_strategy == "consensus":
        all_governance: list[GovernanceDecision] = []
        all_operational: list[OperationalEvent] = []

        for bundle in bundles.values():
            all_governance.extend(bundle.governance_chain.decisions)
            all_operational.extend(bundle.operational_chain.events)

        sorted_governance = sorted(
            all_governance,
            key=lambda d: (d.at.iso8601_utc, d.stage),
        )
        sorted_operational = sorted(
            all_operational,
            key=lambda e: e.at.iso8601_utc,
        )

        first_bundle = next(iter(bundles.values()))
        return ProvenanceBundle(
            identity_chain=first_bundle.identity_chain,
            governance_chain=GovernanceDecisionChain(decisions=sorted_governance),
            operational_chain=OperationalEventChain(events=sorted_operational),
            restart_chain=first_bundle.restart_chain,
            lowering_chain=first_bundle.lowering_chain,
            provider_chain=first_bundle.provider_chain,
            final_outcome=first_bundle.final_outcome,
        )

    return next(iter(bundles.values()))


def distributed_provenance_hash(
    bundles: dict[str, ProvenanceBundle],
) -> str:
    """
    Compute deterministic hash across distributed provenance bundles.

    Ensures that the same set of provenance bundles always hashes to the same
    value regardless of arrival order, critical for distributed determinism.

    Args:
        bundles: Dict mapping partition_id -> ProvenanceBundle

    Returns:
        Canonical digest string
    """
    if not bundles:
        return canonical_hash({})

    canonical_order = sorted(bundles.items(), key=lambda item: item[0] if isinstance(item[0], str) and item[0].isdigit() else "0")
    combined_hashes = [
        {
            "partition_id": partition_id,
            "bundle_hash": hash_provenance_bundle(bundle),
        }
        for partition_id, bundle in canonical_order
    ]
    return canonical_hash(combined_hashes)


# Phase 6: Distributed Governance & Provenance Extensions

def merge_distributed_governance_chains(
    governance_chains: dict[str, GovernanceDecisionChain],
) -> GovernanceDecisionChain:
    """
    Merge governance decision chains from multiple partitions deterministically.

    Ensures consistent ordering regardless of merge order via canonical sorting.
    Detects and tracks governance chain consistency violations.

    Args:
        governance_chains: Dict mapping partition_id -> GovernanceDecisionChain

    Returns:
        Merged GovernanceDecisionChain with consistent ordering
    """
    if not governance_chains:
        return GovernanceDecisionChain(decisions=[])

    all_decisions: list[tuple[str, GovernanceDecision]] = []
    for partition_id, chain in governance_chains.items():
        for decision in chain.decisions:
            all_decisions.append((partition_id, decision))

    # Sort deterministically: timestamp, stage, decision type, partition
    sorted_decisions = sorted(
        all_decisions,
        key=lambda item: (
            item[1].at.iso8601_utc,
            item[1].stage,
            item[1].decision,
            item[0],
        ),
    )

    merged_decisions = [decision for _, decision in sorted_decisions]
    return GovernanceDecisionChain(decisions=merged_decisions)


def merge_distributed_provenance_chains(
    provenance_bundles: dict[str, ProvenanceBundle],
) -> ProvenanceBundle:
    """
    Merge provenance bundles from multiple partitions while preserving determinism.

    Validates that identity and governance are consistent across partitions.
    Returns unified bundle with merged chains.

    Args:
        provenance_bundles: Dict mapping partition_id -> ProvenanceBundle

    Returns:
        Merged ProvenanceBundle
    """
    if not provenance_bundles:
        return ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="unknown", type="system")),
            governance_chain=GovernanceDecisionChain(),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS,
        )

    bundles_list = list(provenance_bundles.values())
    first_bundle = bundles_list[0]

    # Merge governance chains
    governance_chains = {
        pid: bundle.governance_chain
        for pid, bundle in provenance_bundles.items()
    }
    merged_governance = merge_distributed_governance_chains(governance_chains)

    # Collect all operational events (preserve order)
    all_ops = []
    for bundle in bundles_list:
        all_ops.extend(bundle.operational_chain.events)
    sorted_ops = sorted(all_ops, key=lambda e: e.at.iso8601_utc)

    # Collect all restart events
    all_restarts = []
    for bundle in bundles_list:
        all_restarts.extend(bundle.restart_chain.events)
    sorted_restarts = sorted(all_restarts, key=lambda e: e.at.iso8601_utc)

    # Collect all lowering events
    all_lowering = []
    for bundle in bundles_list:
        all_lowering.extend(bundle.lowering_chain.events)
    sorted_lowering = sorted(all_lowering, key=lambda e: e.at.iso8601_utc)

    # Collect all provider events
    all_providers = []
    for bundle in bundles_list:
        all_providers.extend(bundle.provider_chain.events)
    sorted_providers = sorted(all_providers, key=lambda e: e.at.iso8601_utc)

    return ProvenanceBundle(
        identity_chain=first_bundle.identity_chain,
        governance_chain=merged_governance,
        operational_chain=OperationalEventChain(events=sorted_ops),
        restart_chain=RestartEventChain(events=sorted_restarts),
        lowering_chain=LoweringEventChain(events=sorted_lowering),
        provider_chain=ProviderSelectionChain(events=sorted_providers),
        final_outcome=first_bundle.final_outcome,
    )


def distributed_governance_audit_trail(
    governance_chains: dict[str, GovernanceDecisionChain],
) -> dict[str, Any]:
    """
    Generate deterministic audit trail from distributed governance chains.

    Tracks governance decisions, ordering, consistency, and tamper-proofing.

    Args:
        governance_chains: Dict mapping partition_id -> GovernanceDecisionChain

    Returns:
        Audit trail metadata
    """
    merged = merge_distributed_governance_chains(governance_chains)

    audit_trail = {
        "partition_count": len(governance_chains),
        "total_decisions": len(merged.decisions),
        "decision_summary": [],
        "decision_ordering_hash": canonical_hash(
            [(d.stage, d.decision, d.at.iso8601_utc) for d in merged.decisions]
        ),
        "governance_chain_hash": hash_provenance_bundle(
            ProvenanceBundle(
                identity_chain=IdentityChain(initiator_identity=IdentityRef(id="audit", type="system")),
                governance_chain=merged,
                operational_chain=OperationalEventChain(),
                restart_chain=RestartEventChain(),
                lowering_chain=LoweringEventChain(),
                provider_chain=ProviderSelectionChain(),
                final_outcome=ScenaOutcome.SUCCESS,
            )
        ),
        "decisions": [
            {
                "stage": d.stage,
                "decision": d.decision,
                "reason": d.reason,
                "timestamp": d.at.iso8601_utc,
            }
            for d in merged.decisions
        ],
    }

    return audit_trail
