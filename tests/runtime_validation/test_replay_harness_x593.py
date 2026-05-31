from __future__ import annotations

from dataclasses import replace
import unittest

from tests.runtime_validation.fixtures.runtime_governance_x588 import (
    base_effective_ir,
    base_rge,
)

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
    ProviderSimulationEvent,
    ProviderSimulationPlan,
    ProvenanceBundle,
    ReplayContext,
    ReplayMismatchDomain,
    ReplaySimulationPlan,
    RestartEvent,
    RestartEventChain,
    RetrySchedule,
    BackoffSchedule,
    CeilingStateSnapshot,
    ScenaOutcome,
    ScenaStateSnapshot,
    StasisWindow,
    hash_provenance_bundle,
)
from chorais.runtime.replay_harness import (
    DEFAULT_REPLAY_ARTIFACT_REGISTRY,
    governance_outcome_from_replay,
    replay_scena,
)


class TestReplayHarnessX593(unittest.TestCase):
    def _context(self) -> ReplayContext:
        effective = base_effective_ir()
        rge = base_rge()
        effective_hash = DEFAULT_REPLAY_ARTIFACT_REGISTRY.register_effective_ir(effective)
        rge_hash = DEFAULT_REPLAY_ARTIFACT_REGISTRY.register_rge(rge)

        identity_chain = IdentityChain(
            initiator_identity=IdentityRef(id="user.alex", type="user"),
            ownership_events=[
                OwnershipEvent(
                    at=CanonicalTimestamp("2026-01-01T00:00:00Z"),
                    from_identity=None,
                    to_identity=IdentityRef(id="user.ops", type="user"),
                    reason="ownership_transfer",
                )
            ],
            execution_identity_events=[
                ExecutionIdentityEvent(
                    at=CanonicalTimestamp("2026-01-01T00:00:01Z"),
                    identity=IdentityRef(id="svc.runtime.ops", type="service"),
                    scope="scena",
                    reason="ownership_transfer",
                )
            ],
        )

        return ReplayContext(
            effective_ir_hash=effective_hash,
            rge_hash=rge_hash,
            identity_chain=identity_chain,
            ceiling_snapshot=CeilingStateSnapshot(
                recursion_depth=1,
                persona_hop_count=1,
                cluster_fanout=1,
                assembly_depth=1,
                chorus_concurrency=1,
                scena_parallelism=1,
                active_task_count=1,
                spawned_persona_count=1,
                spawned_cluster_count=1,
            ),
            scena_snapshot=ScenaStateSnapshot(
                scena_id="ScenaMain@1.0",
                state="running",
                restart_count=1,
                lowered=True,
                permission_drift_detected=False,
            ),
            simulation_plan=ReplaySimulationPlan(
                retry_schedule=RetrySchedule(attempts=1, pattern="fixed", intervals_ms=[200]),
                backoff_schedule=BackoffSchedule(pattern="fixed", intervals_ms=[200]),
                stasis_windows=[
                    StasisWindow(
                        from_ts=CanonicalTimestamp("2026-01-01T00:00:05Z"),
                        to_ts=CanonicalTimestamp("2026-01-01T00:00:06Z"),
                        reason="retry_backoff_window_active",
                    )
                ],
                provider_simulation=ProviderSimulationPlan(
                    events=[ProviderSimulationEvent(at_attempt=1, outcome="success", details="ok")]
                ),
            ),
        )

    def _governance_chain_allow(self) -> GovernanceDecisionChain:
        return GovernanceDecisionChain(
            decisions=[
                GovernanceDecision(
                    at=CanonicalTimestamp("2026-01-01T00:00:10Z"),
                    stage="admissibility_step_1",
                    decision="allow",
                    reason="stage_passed",
                    diagnostics=[],
                ),
                GovernanceDecision(
                    at=CanonicalTimestamp("2026-01-01T00:00:11Z"),
                    stage="admissibility_step_2",
                    decision="allow",
                    reason="stage_passed",
                    diagnostics=[],
                ),
                GovernanceDecision(
                    at=CanonicalTimestamp("2026-01-01T00:00:12Z"),
                    stage="ceiling_eval",
                    decision="allow",
                    reason="stage_passed",
                    diagnostics=[],
                ),
                GovernanceDecision(
                    at=CanonicalTimestamp("2026-01-01T00:00:13Z"),
                    stage="provider_capability",
                    decision="allow",
                    reason="stage_passed",
                    diagnostics=[],
                ),
            ]
        )

    def _baseline_provenance(self) -> ProvenanceBundle:
        context = self._context()
        return ProvenanceBundle(
            identity_chain=context.identity_chain,
            governance_chain=self._governance_chain_allow(),
            operational_chain=OperationalEventChain(
                events=[
                    OperationalEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:00Z"),
                        kind="retry",
                        details="attempt=1;pattern=fixed",
                    ),
                    OperationalEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:01Z"),
                        kind="backoff",
                        details="ms=200;pattern=fixed",
                    ),
                    OperationalEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:05Z"),
                        kind="stasis_enter",
                        details="reason=retry_backoff_window_active;index=0",
                    ),
                    OperationalEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:06Z"),
                        kind="stasis_exit",
                        details="reason=retry_backoff_window_active;index=0",
                    ),
                ]
            ),
            restart_chain=RestartEventChain(
                events=[
                    RestartEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:07Z"),
                        reason="restart_triggered",
                        authorization_level_changed=False,
                        details="{}",
                    )
                ]
            ),
            lowering_chain=LoweringEventChain(
                events=[
                    LoweringEvent(
                        at=CanonicalTimestamp("2026-01-01T00:00:08Z"),
                        from_level="runtime_default",
                        to_level="runtime_lowered",
                        reason="scena_lowering_detected",
                    )
                ]
            ),
            provider_chain=ProviderSelectionChain(
                events=[
                    ProviderSelectionEvent(
                        at=CanonicalTimestamp("2026-01-01T00:01:41Z"),
                        provider_id="provider.alpha",
                        model_family="gpt-5",
                        model_name="gpt-5.3",
                        tools_used=["filesystem"],
                        memory_used=["kv"],
                        reason="replay_simulated_outcome:success",
                    )
                ]
            ),
            final_outcome=ScenaOutcome.STASIS,
        )

    def test_replay_scena_equivalent_for_identical_simulation(self) -> None:
        context = self._context()
        original = self._baseline_provenance()

        replay_result, replay_provenance, report = replay_scena(context, original)

        self.assertTrue(report.equivalent)
        self.assertEqual(hash_provenance_bundle(original), hash_provenance_bundle(replay_provenance))
        self.assertEqual(report.original_provenance_hash, hash_provenance_bundle(original))
        self.assertEqual(report.replay_provenance_hash, hash_provenance_bundle(replay_provenance))
        self.assertTrue(report.provenance_hash_equal)
        self.assertGreaterEqual(report.confidence.score, 0.95)
        self.assertEqual(replay_result.final_outcome, ScenaOutcome.STASIS)

    def test_operational_plan_drift_creates_mismatch(self) -> None:
        context = self._context()
        original = self._baseline_provenance()

        simulation_plan = replace(
            context.simulation_plan,
            retry_schedule=RetrySchedule(attempts=2, pattern="fixed", intervals_ms=[200, 200]),
            backoff_schedule=BackoffSchedule(pattern="fixed", intervals_ms=[200, 200]),
            provider_simulation=ProviderSimulationPlan(
                events=[
                    ProviderSimulationEvent(at_attempt=1, outcome="transient_failure", details="timeout"),
                    ProviderSimulationEvent(at_attempt=2, outcome="success", details="ok"),
                ]
            ),
        )
        context = replace(context, simulation_plan=simulation_plan)

        _, replay_provenance, report = replay_scena(context, original)

        self.assertFalse(report.equivalent)
        self.assertTrue(any(row.domain == ReplayMismatchDomain.OPERATIONAL_SEQUENCE for row in report.mismatches))
        self.assertNotEqual(hash_provenance_bundle(original), hash_provenance_bundle(replay_provenance))
        self.assertFalse(report.provenance_hash_equal)
        self.assertLess(report.confidence.score, 0.95)

    def test_provider_plan_drift_creates_mismatch(self) -> None:
        context = self._context()
        original = self._baseline_provenance()

        simulation_plan = replace(
            context.simulation_plan,
            provider_simulation=ProviderSimulationPlan(
                events=[ProviderSimulationEvent(at_attempt=1, outcome="transient_failure", details="timeout")]
            ),
        )
        context = replace(context, simulation_plan=simulation_plan)

        replay_result, replay_provenance, report = replay_scena(context, original)

        self.assertFalse(report.equivalent)
        self.assertTrue(any(row.domain == ReplayMismatchDomain.PROVIDER_SELECTION for row in report.mismatches))
        self.assertNotEqual(hash_provenance_bundle(original), hash_provenance_bundle(replay_provenance))
        self.assertFalse(report.provenance_hash_equal)
        self.assertLess(report.confidence.score, 0.9)
        self.assertEqual(replay_result.final_outcome, ScenaOutcome.FAILED)

    def test_version_boundary_compatible_versions_replay_success(self) -> None:
        context = replace(self._context(), schema_version="1.0.5")
        original = replace(self._baseline_provenance(), schema_version="1.0.0")

        _, _, report = replay_scena(context, original)
        self.assertTrue(report.equivalent)

    def test_version_boundary_incompatible_versions_fail_deterministically(self) -> None:
        context = replace(self._context(), schema_version="2.0.0")
        original = replace(self._baseline_provenance(), schema_version="1.0.0")

        replay_result, replay_provenance, report = replay_scena(context, original)
        self.assertFalse(report.equivalent)
        self.assertEqual(replay_result.final_outcome, ScenaOutcome.FAILED)
        self.assertEqual(replay_provenance.final_outcome, ScenaOutcome.FAILED)
        self.assertLess(report.confidence.score, 0.85)
        self.assertTrue(
            any(
                diag.code == "replay.admissibility.schema_version_incompatible"
                for diag in replay_result.diagnostics
            )
        )
        self.assertEqual(governance_outcome_from_replay(report), "reject_or_escalate")


if __name__ == "__main__":
    unittest.main()
