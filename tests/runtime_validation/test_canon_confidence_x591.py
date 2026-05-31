from __future__ import annotations

from datetime import datetime, timezone
import unittest

from chord.ir.effective_builder import GovernanceDiagnostic
from chorais.runtime.admissibility import (
    AdmissibilityResult,
    CeilingStateRecord,
    ProviderSelectionRecord,
    RuntimeAuditEvent,
    RuntimeAuditRecord,
    RuntimeIdentityEnvelope,
)
from chorais.runtime.canon_confidence import (
    attach_canon_confidence,
    compute_canon_confidence,
    confidence_delta,
    confidence_delta_policy_outcome,
)
from chorais.runtime.replay_contract import (
    CanonConfidenceScore,
    CanonicalTimestamp,
    ExecutionIdentityEvent,
    ExecutionTraceOverlay,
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
    ProvenanceBundle,
    ReplayEquivalenceReport,
    ReplayMismatch,
    ReplayMismatchDomain,
    ReplayResult,
    RestartEventChain,
    ScenaOutcome,
)


def _diag(code: str, *, stage: str = "runtime_admissibility") -> GovernanceDiagnostic:
    return GovernanceDiagnostic(
        code=code,
        message=code,
        stage=stage,
        entity_kind="execution",
        entity_name_version="<runtime>",
        source_file="<runtime>",
        source_span="<runtime>",
        profiles=(),
        posture_ref=None,
        details={},
    )


class TestCanonConfidenceX591(unittest.TestCase):
    def _replay_result(self, diagnostics: list[GovernanceDiagnostic] | None = None, outcome: ScenaOutcome = ScenaOutcome.SUCCESS) -> ReplayResult:
        diagnostics = diagnostics or []
        identity = RuntimeIdentityEnvelope(
            execution_id="exec:1",
            scena_id="ScenaMain@1.0",
            workspace_id="workspace.core",
            initiator_identity="user.alex",
            owner_identity="user.alex",
            effective_execution_identity="svc.runtime.main",
            operator_id="user.alex",
            persona_id="PersonaMain@1.0",
            cluster_id="ClusterMain@1.0",
            assembly_id="AssemblyMain@1.0",
            chorus_id="ChorusMain@1.0",
            timestamp_started=datetime(2026, 4, 11, 9, 0, 0, tzinfo=timezone.utc),
        )
        audit_record = RuntimeAuditRecord(
            execution_id="exec:1",
            rge_hash="rge:hash",
            effective_ir_hash="effir:hash",
            admissibility=AdmissibilityResult(allowed=not diagnostics, reasons=list(diagnostics), envelope_hash="env:1"),
            provider_selection=ProviderSelectionRecord(
                provider="provider.alpha",
                model_family="gpt-5",
                model_version="gpt-5.3",
                tool_classes=("filesystem",),
                tool_capabilities=("file_access",),
                memory_type="kv",
                embedding_provider="embed.alpha",
                external_api_class="search",
                plugin_compatibility_class="plugin.v1",
            ),
            ceiling_state=CeilingStateRecord(
                recursion_depth=1,
                persona_hops=1,
                cluster_fanout=1,
                assembly_depth=1,
                chorus_concurrency=1,
                scena_parallelism=1,
                active_tasks=1,
                spawned_personas=1,
                spawned_clusters=1,
            ),
            identity=identity,
            events=(
                RuntimeAuditEvent(
                    timestamp=datetime(2026, 4, 11, 9, 0, 0, tzinfo=timezone.utc),
                    event_type="execution_started",
                    details={"execution_id": "exec:1"},
                ),
                RuntimeAuditEvent(
                    timestamp=datetime(2026, 4, 11, 9, 0, 1, tzinfo=timezone.utc),
                    event_type="provider_selected",
                    details={"provider": "provider.alpha"},
                ),
            ),
        )
        return ReplayResult(
            governance_decisions=GovernanceDecisionChain(
                decisions=[
                    GovernanceDecision(
                        at=CanonicalTimestamp("2026-04-11T09:00:00Z"),
                        stage="admissibility_step_1",
                        decision="allow" if not diagnostics else "deny",
                        reason="stage_passed" if not diagnostics else "diagnostics_present",
                        diagnostics=list(diagnostics),
                    )
                ]
            ),
            diagnostics=list(diagnostics),
            audit_record=audit_record,
            trace_overlay=ExecutionTraceOverlay(admissibility_decision=not diagnostics, diagnostics=list(diagnostics)),
            final_outcome=outcome,
        )

    def _provenance_bundle(self, *, missing_provider_chain: bool = False, identity_mismatch: bool = False) -> ProvenanceBundle:
        initiator = IdentityRef(id="user.other" if identity_mismatch else "user.alex", type="user")
        identity_chain = IdentityChain(
            initiator_identity=initiator,
            ownership_events=[
                OwnershipEvent(
                    at=CanonicalTimestamp("2026-04-11T09:00:00Z"),
                    from_identity=None,
                    to_identity=IdentityRef(id="user.alex", type="user"),
                    reason="initial",
                )
            ],
            execution_identity_events=[
                ExecutionIdentityEvent(
                    at=CanonicalTimestamp("2026-04-11T09:00:01Z"),
                    identity=IdentityRef(id="svc.runtime.main", type="service"),
                    scope="scena",
                    reason="start",
                )
            ],
        )
        return ProvenanceBundle(
            identity_chain=identity_chain,
            governance_chain=GovernanceDecisionChain(
                decisions=[
                    GovernanceDecision(
                        at=CanonicalTimestamp("2026-04-11T09:00:00Z"),
                        stage="admissibility_step_1",
                        decision="allow",
                        reason="stage_passed",
                        diagnostics=[],
                    )
                ]
            ),
            operational_chain=OperationalEventChain(
                events=[
                    OperationalEvent(
                        at=CanonicalTimestamp("2026-04-11T09:00:01Z"),
                        kind="retry",
                        details="retry_count=0",
                    )
                ]
            ),
            restart_chain=RestartEventChain(events=[]),
            lowering_chain=LoweringEventChain(events=[]),
            provider_chain=ProviderSelectionChain(
                events=[]
                if missing_provider_chain
                else [
                    ProviderSelectionEvent(
                        at=CanonicalTimestamp("2026-04-11T09:00:01Z"),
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

    def test_perfect_inputs_score_high(self) -> None:
        replay = self._replay_result()
        provenance = self._provenance_bundle()
        equivalence = ReplayEquivalenceReport(equivalent=True, mismatches=[], confidence=CanonConfidenceScore(score=0.0))
        score = compute_canon_confidence(replay, provenance, equivalence)
        self.assertGreaterEqual(score.score, 0.80)

    def test_missing_provenance_segments_degrade_score(self) -> None:
        replay = self._replay_result()
        provenance = self._provenance_bundle(missing_provider_chain=True)
        equivalence = ReplayEquivalenceReport(equivalent=True, mismatches=[], confidence=CanonConfidenceScore(score=0.0))
        score = compute_canon_confidence(replay, provenance, equivalence)
        self.assertLess(score.score, 0.90)
        self.assertTrue(any("missing_provenance_segment" in row.reason for row in score.degradation_reasons))

    def test_governance_mismatch_degrades_score(self) -> None:
        replay = self._replay_result()
        provenance = self._provenance_bundle()
        equivalence = ReplayEquivalenceReport(
            equivalent=False,
            mismatches=[
                ReplayMismatch(
                    domain=ReplayMismatchDomain.GOVERNANCE_DECISION,
                    description="decision mismatch",
                    original_value=True,
                    replay_value=False,
                )
            ],
            confidence=CanonConfidenceScore(score=0.0),
        )
        score = compute_canon_confidence(replay, provenance, equivalence)
        self.assertLess(score.score, 0.90)
        self.assertTrue(any("replay_mismatch_governance_decision" == row.reason for row in score.degradation_reasons))

    def test_identity_mismatch_degrades_score(self) -> None:
        replay = self._replay_result()
        provenance = self._provenance_bundle(identity_mismatch=True)
        equivalence = ReplayEquivalenceReport(equivalent=True, mismatches=[], confidence=CanonConfidenceScore(score=0.0))
        score = compute_canon_confidence(replay, provenance, equivalence)
        self.assertLess(score.score, 0.85)
        self.assertTrue(any("identity_chain" in row.reason for row in score.degradation_reasons))

    def test_determinism_violation_strong_degradation(self) -> None:
        replay = self._replay_result(diagnostics=[_diag("replay.determinism.violation", stage="runtime_failure")], outcome=ScenaOutcome.ABORTED)
        provenance = self._provenance_bundle()
        equivalence = ReplayEquivalenceReport(equivalent=True, mismatches=[], confidence=CanonConfidenceScore(score=0.0))
        score = compute_canon_confidence(replay, provenance, equivalence)
        self.assertLess(score.score, 0.60)
        self.assertTrue(any(row.reason == "determinism_violation" for row in score.degradation_reasons))

    def test_score_wiring_updates_equivalence_and_provenance(self) -> None:
        replay = self._replay_result()
        provenance = self._provenance_bundle()
        equivalence = ReplayEquivalenceReport(equivalent=True, mismatches=[], confidence=CanonConfidenceScore(score=0.0))
        wired_equivalence, wired_provenance = attach_canon_confidence(
            replay_result=replay,
            provenance=provenance,
            equivalence=equivalence,
        )
        self.assertAlmostEqual(wired_equivalence.confidence.score, wired_provenance.canon_confidence.score)
        self.assertIsNotNone(wired_provenance.canon_confidence)

    def test_confidence_model_version_is_wired(self) -> None:
        replay = self._replay_result()
        provenance = self._provenance_bundle()
        equivalence = ReplayEquivalenceReport(equivalent=True, mismatches=[], confidence=CanonConfidenceScore(score=0.0))
        score = compute_canon_confidence(
            replay,
            provenance,
            equivalence,
            confidence_model_version="1.1.0",
        )
        self.assertEqual(score.confidence_model_version, "1.1.0")

    def test_confidence_delta_policy_review_required(self) -> None:
        previous = CanonConfidenceScore(score=0.92, confidence_model_version="1.0.0")
        current = CanonConfidenceScore(score=0.85, confidence_model_version="1.1.0")

        self.assertAlmostEqual(confidence_delta(previous, current), 0.07)
        self.assertEqual(confidence_delta_policy_outcome(previous, current), "review_required")

    def test_confidence_delta_policy_reject(self) -> None:
        previous = CanonConfidenceScore(score=0.95, confidence_model_version="1.0.0")
        current = CanonConfidenceScore(score=0.80, confidence_model_version="2.0.0")
        self.assertEqual(confidence_delta_policy_outcome(previous, current), "reject")


if __name__ == "__main__":
    unittest.main()
