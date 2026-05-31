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
from chorais.runtime.canon_confidence import compute_canon_confidence
from chorais.runtime.replay_contract import (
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
from chorais.runtime.replay_harness import governance_outcome_from_replay


class TestConcurrencyGovernanceIntegrationX5912(unittest.TestCase):
    def _diagnostic(self, code: str) -> GovernanceDiagnostic:
        return GovernanceDiagnostic(
            code=code,
            message=code,
            stage="runtime_failure",
            entity_kind="execution",
            entity_name_version="<runtime>",
            source_file="<runtime>",
            source_span="<runtime>",
            profiles=(),
            posture_ref=None,
            details={},
        )

    def _replay_result(self, diagnostics: list[GovernanceDiagnostic]) -> ReplayResult:
        identity = RuntimeIdentityEnvelope(
            execution_id="exec:concurrency:1",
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
            execution_id="exec:concurrency:1",
            rge_hash="rge:hash",
            effective_ir_hash="effir:hash",
            admissibility=AdmissibilityResult(
                allowed=False,
                reasons=list(diagnostics),
                envelope_hash="env:1",
            ),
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
                    details={"execution_id": "exec:concurrency:1"},
                ),
            ),
        )
        return ReplayResult(
            governance_decisions=GovernanceDecisionChain(
                decisions=[
                    GovernanceDecision(
                        at=CanonicalTimestamp("2026-04-11T09:00:00Z"),
                        stage="admissibility_step_1",
                        decision="deny",
                        reason="concurrency_drift_detected",
                        diagnostics=list(diagnostics),
                    )
                ]
            ),
            diagnostics=list(diagnostics),
            audit_record=audit_record,
            trace_overlay=ExecutionTraceOverlay(
                admissibility_decision=False,
                diagnostics=list(diagnostics),
            ),
            final_outcome=ScenaOutcome.FAILED,
        )

    def _provenance_bundle(self) -> ProvenanceBundle:
        return ProvenanceBundle(
            identity_chain=IdentityChain(
                initiator_identity=IdentityRef(id="user.alex", type="user"),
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
            ),
            governance_chain=GovernanceDecisionChain(decisions=[]),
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
                events=[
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
            final_outcome=ScenaOutcome.FAILED,
        )

    def test_concurrency_drift_triggers_reject_or_escalate(self) -> None:
        replay = self._replay_result(
            diagnostics=[
                self._diagnostic("runtime_determinism.concurrent_drift_detected"),
                self._diagnostic("replay.admissibility.concurrency_drift"),
            ]
        )
        provenance = self._provenance_bundle()
        report = ReplayEquivalenceReport(
            equivalent=False,
            mismatches=[
                ReplayMismatch(
                    domain=ReplayMismatchDomain.CONCURRENCY_DRIFT,
                    description="Concurrent replay produced non-identical canonical hashes",
                    original_value={"hash": "abc"},
                    replay_value={"hash": "def"},
                )
            ],
        )

        score = compute_canon_confidence(replay, provenance, report)
        report = ReplayEquivalenceReport(
            equivalent=report.equivalent,
            mismatches=report.mismatches,
            confidence=score,
        )

        self.assertFalse(report.equivalent)
        self.assertLess(report.confidence.score, 0.85)
        self.assertEqual(governance_outcome_from_replay(report), "reject_or_escalate")


if __name__ == "__main__":
    unittest.main()
