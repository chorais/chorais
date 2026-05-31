from __future__ import annotations

from dataclasses import dataclass, replace
import copy

import tests.runtime_validation.test_replay_harness_x593 as replay_harness_fixture
from chorais.runtime.replay_contract import (
    CanonicalTimestamp,
    ExecutionIdentityEvent,
    IdentityChain,
    IdentityRef,
    LoweringEventChain,
    OperationalEventChain,
    OwnershipEvent,
    ProviderSimulationEvent,
    ProviderSimulationPlan,
    ReplayContext,
    ReplaySimulationPlan,
    RestartEventChain,
    RetrySchedule,
    BackoffSchedule,
)
from chorais.runtime.replay_harness import replay_scena


@dataclass(frozen=True, slots=True)
class ReplayGoldenCase:
    name: str
    expected_equivalent: bool
    context: ReplayContext
    original_provenance: object


@dataclass(frozen=True, slots=True)
class ReplayGoldenRun:
    case: ReplayGoldenCase
    replay_result: object
    replay_provenance: object
    report: object


def run_case(case: ReplayGoldenCase) -> ReplayGoldenRun:
    # Deep copy to ensure isolation if run concurrently
    isolated_context = copy.deepcopy(case.context)
    isolated_provenance = copy.deepcopy(case.original_provenance)
    replay_result, replay_provenance, report = replay_scena(isolated_context, isolated_provenance)
    return ReplayGoldenRun(
        case=case,
        replay_result=replay_result,
        replay_provenance=replay_provenance,
        report=report,
    )


def positive_cases() -> list[ReplayGoldenCase]:
    return [
        _baseline_equivalence_case(),
        _identity_transitions_case(),
        _operational_retry_backoff_case(),
        _provider_rate_limit_permanent_case(),
        _restart_lowering_drift_case(),
    ]


def negative_cases() -> list[ReplayGoldenCase]:
    return [
        _negative_identity_event_case(),
        _negative_provider_outcome_case(),
        _negative_operational_sequence_case(),
        _negative_restart_lowering_case(),
        _negative_governance_decision_case(),
    ]


def all_cases() -> list[ReplayGoldenCase]:
    return [*positive_cases(), *negative_cases()]


def _baseline_context_and_provenance() -> tuple[ReplayContext, object]:
    fixture = replay_harness_fixture.TestReplayHarnessX593()
    return fixture._context(), fixture._baseline_provenance()


def _prime_original(context: ReplayContext, seed_original: object) -> object:
    _, replay_provenance, _ = replay_scena(context, seed_original)
    return replay_provenance


def _baseline_equivalence_case() -> ReplayGoldenCase:
    context, original = _baseline_context_and_provenance()
    return ReplayGoldenCase(
        name="baseline_equivalence",
        expected_equivalent=True,
        context=context,
        original_provenance=original,
    )


def _identity_transitions_case() -> ReplayGoldenCase:
    context, original = _baseline_context_and_provenance()
    identity_chain = IdentityChain(
        initiator_identity=IdentityRef(id="user.alex", type="user"),
        ownership_events=[
            OwnershipEvent(
                at=CanonicalTimestamp("2026-01-01T00:00:00Z"),
                from_identity=None,
                to_identity=IdentityRef(id="user.ops", type="user"),
                reason="ownership_transfer",
            ),
            OwnershipEvent(
                at=CanonicalTimestamp("2026-01-01T00:00:02Z"),
                from_identity=IdentityRef(id="user.ops", type="user"),
                to_identity=IdentityRef(id="user.audit", type="user"),
                reason="ownership_transfer",
            ),
        ],
        execution_identity_events=[
            ExecutionIdentityEvent(
                at=CanonicalTimestamp("2026-01-01T00:00:01Z"),
                identity=IdentityRef(id="svc.runtime.ops", type="service"),
                scope="scena",
                reason="ownership_transfer",
            ),
            ExecutionIdentityEvent(
                at=CanonicalTimestamp("2026-01-01T00:00:03Z"),
                identity=IdentityRef(id="svc.runtime.audit", type="service"),
                scope="assembly",
                reason="execution_shift",
            ),
        ],
    )
    context = replace(context, identity_chain=identity_chain)
    original = replace(original, identity_chain=identity_chain)
    return ReplayGoldenCase(
        name="identity_transitions",
        expected_equivalent=True,
        context=context,
        original_provenance=original,
    )


def _operational_retry_backoff_case() -> ReplayGoldenCase:
    context, seed_original = _baseline_context_and_provenance()
    context = replace(
        context,
        scena_snapshot=replace(context.scena_snapshot, restart_count=0, lowered=False),
        simulation_plan=ReplaySimulationPlan(
            retry_schedule=RetrySchedule(attempts=2, pattern="fixed", intervals_ms=[200, 200]),
            backoff_schedule=BackoffSchedule(pattern="fixed", intervals_ms=[200, 200]),
            stasis_windows=context.simulation_plan.stasis_windows,
            provider_simulation=ProviderSimulationPlan(
                events=[
                    ProviderSimulationEvent(at_attempt=1, outcome="transient_failure", details="timeout"),
                    ProviderSimulationEvent(at_attempt=2, outcome="success", details="ok"),
                ]
            ),
        ),
    )
    original = _prime_original(context, seed_original)
    return ReplayGoldenCase(
        name="operational_retry_backoff",
        expected_equivalent=True,
        context=context,
        original_provenance=original,
    )


def _provider_rate_limit_permanent_case() -> ReplayGoldenCase:
    context, seed_original = _baseline_context_and_provenance()
    context = replace(
        context,
        scena_snapshot=replace(context.scena_snapshot, restart_count=0, lowered=False),
        simulation_plan=replace(
            context.simulation_plan,
            provider_simulation=ProviderSimulationPlan(
                events=[
                    ProviderSimulationEvent(at_attempt=1, outcome="rate_limit", details="429"),
                    ProviderSimulationEvent(at_attempt=2, outcome="permanent_failure", details="fatal"),
                ]
            ),
        ),
    )
    original = _prime_original(context, seed_original)
    return ReplayGoldenCase(
        name="provider_rate_limit_permanent_failure",
        expected_equivalent=True,
        context=context,
        original_provenance=original,
    )


def _restart_lowering_drift_case() -> ReplayGoldenCase:
    context, seed_original = _baseline_context_and_provenance()
    drift_chain = IdentityChain(
        initiator_identity=context.identity_chain.initiator_identity,
        ownership_events=[replace(context.identity_chain.ownership_events[0], reason="owner_inactive")],
        execution_identity_events=[
            replace(context.identity_chain.execution_identity_events[0], reason="identity_invalid")
        ],
    )
    context = replace(
        context,
        identity_chain=drift_chain,
        scena_snapshot=replace(
            context.scena_snapshot,
            permission_drift_detected=True,
            restart_count=1,
            lowered=True,
        ),
        simulation_plan=replace(
            context.simulation_plan,
            provider_simulation=ProviderSimulationPlan(
                events=[ProviderSimulationEvent(at_attempt=1, outcome="success")]
            ),
        ),
    )
    seed_original = replace(seed_original, identity_chain=drift_chain)
    original = _prime_original(context, seed_original)
    return ReplayGoldenCase(
        name="restart_lowering_permission_drift",
        expected_equivalent=True,
        context=context,
        original_provenance=original,
    )


def _negative_identity_event_case() -> ReplayGoldenCase:
    positive = _identity_transitions_case()
    original = replace(
        positive.original_provenance,
        identity_chain=replace(
            positive.original_provenance.identity_chain,
            ownership_events=[
                replace(
                    positive.original_provenance.identity_chain.ownership_events[0],
                    to_identity=IdentityRef(id="user.mutated", type="user"),
                ),
                *positive.original_provenance.identity_chain.ownership_events[1:],
            ],
        ),
    )
    return ReplayGoldenCase(
        name="negative_identity_event_mutation",
        expected_equivalent=False,
        context=positive.context,
        original_provenance=original,
    )


def _negative_provider_outcome_case() -> ReplayGoldenCase:
    context, original = _baseline_context_and_provenance()
    context = replace(
        context,
        simulation_plan=replace(
            context.simulation_plan,
            provider_simulation=ProviderSimulationPlan(
                events=[
                    ProviderSimulationEvent(at_attempt=1, outcome="transient_failure", details="timeout"),
                    ProviderSimulationEvent(at_attempt=2, outcome="success", details="ok"),
                ]
            ),
        ),
    )
    return ReplayGoldenCase(
        name="negative_provider_outcome_mutation",
        expected_equivalent=False,
        context=context,
        original_provenance=original,
    )


def _negative_operational_sequence_case() -> ReplayGoldenCase:
    context, original = _baseline_context_and_provenance()
    context = replace(
        context,
        scena_snapshot=replace(context.scena_snapshot, restart_count=0, lowered=False),
        simulation_plan=replace(
            context.simulation_plan,
            provider_simulation=ProviderSimulationPlan(
                events=[
                    ProviderSimulationEvent(at_attempt=1, outcome="transient_failure", details="timeout"),
                    ProviderSimulationEvent(at_attempt=2, outcome="success", details="ok"),
                ]
            ),
        ),
    )
    original = replace(original, operational_chain=OperationalEventChain(events=[]))
    return ReplayGoldenCase(
        name="negative_operational_sequence_mutation",
        expected_equivalent=False,
        context=context,
        original_provenance=original,
    )


def _negative_restart_lowering_case() -> ReplayGoldenCase:
    context, original = _baseline_context_and_provenance()
    original = replace(
        original,
        restart_chain=RestartEventChain(events=[]),
        lowering_chain=LoweringEventChain(events=[]),
    )
    return ReplayGoldenCase(
        name="negative_restart_lowering_mutation",
        expected_equivalent=False,
        context=context,
        original_provenance=original,
    )


def _negative_governance_decision_case() -> ReplayGoldenCase:
    context, original = _baseline_context_and_provenance()
    first = original.governance_chain.decisions[0]
    original = replace(
        original,
        governance_chain=replace(
            original.governance_chain,
            decisions=[replace(first, decision="deny", reason="mutated"), *original.governance_chain.decisions[1:]],
        ),
    )
    return ReplayGoldenCase(
        name="negative_governance_decision_mutation",
        expected_equivalent=False,
        context=context,
        original_provenance=original,
    )
