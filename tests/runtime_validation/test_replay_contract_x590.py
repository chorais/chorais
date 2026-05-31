from __future__ import annotations

from datetime import datetime, timezone
import unittest

from chorais.runtime.replay_contract import (
    BackoffSchedule,
    CanonConfidenceScore,
    CanonicalTimestamp,
    CeilingStateSnapshot,
    ExecutionIdentityEvent,
    GovernanceDecision,
    GovernanceDecisionChain,
    IdentityChain,
    IdentityRef,
    LoweringEventChain,
    OperationalEvent,
    OperationalEventChain,
    OwnershipEvent,
    ProviderSelectionChain,
    ProviderSelectionEvent,
    ProviderSimulationPlan,
    ProvenanceBundle,
    REPLAY_SCHEMA_VERSION,
    ReplayContext,
    ReplaySimulationPlan,
    RestartEventChain,
    RetrySchedule,
    ScenaOutcome,
    ScenaStateSnapshot,
    StasisWindow,
    canonical_hash,
    canonical_json,
    deserialize_provenance_bundle,
    hash_provenance_bundle,
    hash_replay_context,
    is_replay_schema_compatible,
    serialize_provenance_bundle,
    serialize_replay_context,
    serialize_simulation_plan,
)


class TestReplayContractX590(unittest.TestCase):
    def _sample_bundle(self) -> ProvenanceBundle:
        initiator = IdentityRef(id="user.alex", type="user")
        owner_event = OwnershipEvent(
            at=CanonicalTimestamp.from_datetime(datetime(2026, 4, 11, 9, 0, 0, tzinfo=timezone.utc)),
            from_identity=None,
            to_identity=initiator,
            reason="initial_owner",
        )
        exec_event = ExecutionIdentityEvent(
            at=CanonicalTimestamp.from_datetime(datetime(2026, 4, 11, 9, 0, 1, tzinfo=timezone.utc)),
            identity=IdentityRef(id="svc.runtime.main", type="service"),
            scope="scena",
            reason="runtime_start",
        )
        identity_chain = IdentityChain(
            initiator_identity=initiator,
            ownership_events=[owner_event],
            execution_identity_events=[exec_event],
        )

        governance_chain = GovernanceDecisionChain(
            decisions=[
                GovernanceDecision(
                    at=CanonicalTimestamp.from_datetime(datetime(2026, 4, 11, 9, 0, 2, tzinfo=timezone.utc)),
                    stage="admissibility_step_1",
                    decision="allow",
                    reason="stage_passed",
                    diagnostics=[],
                )
            ]
        )

        operational_chain = OperationalEventChain(
            events=[
                OperationalEvent(
                    at=CanonicalTimestamp.from_datetime(datetime(2026, 4, 11, 9, 0, 3, tzinfo=timezone.utc)),
                    kind="retry",
                    details="retry_count=0",
                )
            ]
        )

        return ProvenanceBundle(
            identity_chain=identity_chain,
            governance_chain=governance_chain,
            operational_chain=operational_chain,
            restart_chain=RestartEventChain(events=[]),
            lowering_chain=LoweringEventChain(events=[]),
            provider_chain=ProviderSelectionChain(
                events=[
                    ProviderSelectionEvent(
                        at=CanonicalTimestamp.from_datetime(datetime(2026, 4, 11, 9, 0, 4, tzinfo=timezone.utc)),
                        provider_id="provider.alpha",
                        model_family="gpt-5",
                        model_name="gpt-5.3",
                        tools_used=["filesystem"],
                        memory_used=["kv"],
                        reason="provider_selected",
                    )
                ]
            ),
            final_outcome=ScenaOutcome.SUCCESS,
        )

    def test_canonical_json_is_stable(self) -> None:
        bundle = self._sample_bundle()
        first = canonical_json(bundle)
        second = canonical_json(bundle)
        self.assertEqual(first, second)

    def test_canonical_hash_is_stable(self) -> None:
        bundle = self._sample_bundle()
        self.assertEqual(canonical_hash(bundle), canonical_hash(bundle))
        self.assertEqual(hash_provenance_bundle(bundle), hash_provenance_bundle(bundle))

    def test_provenance_roundtrip_is_lossless(self) -> None:
        bundle = self._sample_bundle()
        payload = serialize_provenance_bundle(bundle)
        restored = deserialize_provenance_bundle(payload)
        self.assertEqual(canonical_json(bundle), canonical_json(restored))

    def test_replay_context_structural_contract(self) -> None:
        simulation_plan = ReplaySimulationPlan(
            retry_schedule=RetrySchedule(attempts=3, pattern="exponential", intervals_ms=[200, 400, 800]),
            backoff_schedule=BackoffSchedule(pattern="exponential", intervals_ms=[200, 400, 800]),
            stasis_windows=[
                StasisWindow(
                    from_ts=CanonicalTimestamp.from_datetime(datetime(2026, 4, 11, 9, 0, 2, tzinfo=timezone.utc)),
                    to_ts=CanonicalTimestamp.from_datetime(datetime(2026, 4, 11, 9, 0, 3, tzinfo=timezone.utc)),
                    reason="retry_backoff_window_active",
                )
            ],
            provider_simulation=ProviderSimulationPlan(events=[]),
        )
        context = ReplayContext(
            effective_ir_hash="effir:hash:v1",
            rge_hash="rge:hash:v1",
            identity_chain=self._sample_bundle().identity_chain,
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
                restart_count=0,
                lowered=False,
                permission_drift_detected=False,
            ),
            simulation_plan=simulation_plan,
        )
        self.assertEqual(context.effective_ir_hash, "effir:hash:v1")

        serialized_context = serialize_replay_context(context)
        serialized_plan = serialize_simulation_plan(simulation_plan)
        self.assertEqual(serialized_context["effective_ir_hash"], "effir:hash:v1")
        self.assertEqual(serialized_plan["retry_schedule"]["attempts"], 3)
        self.assertEqual(hash_replay_context(context), hash_replay_context(context))

    def test_canonical_timestamp_from_datetime_has_stable_second_precision(self) -> None:
        ts = CanonicalTimestamp.from_datetime(datetime(2026, 4, 11, 9, 0, 0, tzinfo=timezone.utc))
        self.assertEqual(ts.iso8601_utc, "2026-04-11T09:00:00Z")

    def test_confidence_scaffolding_structural(self) -> None:
        score = CanonConfidenceScore(score=0.95)
        self.assertAlmostEqual(score.score, 0.95)

    def test_schema_version_is_serialized(self) -> None:
        bundle = self._sample_bundle()
        payload = serialize_provenance_bundle(bundle)
        self.assertEqual(payload["schema_version"], REPLAY_SCHEMA_VERSION)

    def test_schema_version_compatibility_matrix(self) -> None:
        self.assertTrue(is_replay_schema_compatible("1.0.0", "1.0.5"))
        self.assertTrue(is_replay_schema_compatible("1.1.0", "1.0.9"))
        self.assertFalse(is_replay_schema_compatible("2.0.0", "1.1.0"))


if __name__ == "__main__":
    unittest.main()
