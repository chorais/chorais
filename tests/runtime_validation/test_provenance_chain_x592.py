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
from chorais.runtime.provenance_chain import (
    build_provenance_bundle_from_audit,
    compare_provenance_bundles,
)
from chorais.runtime.replay_contract import (
    CanonConfidenceScore,
    ExecutionTraceOverlay,
    ReplayEquivalenceReport,
    ReplayResult,
    ScenaOutcome,
    deserialize_provenance_bundle,
    hash_provenance_bundle,
    serialize_provenance_bundle,
)


def _diag(code: str, stage: str) -> GovernanceDiagnostic:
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


class TestProvenanceChainX592(unittest.TestCase):
    def _audit_record(self, *, provider_id: str = "provider.alpha") -> RuntimeAuditRecord:
        ts = datetime(2026, 4, 11, 12, 0, 0, tzinfo=timezone.utc)
        identity = RuntimeIdentityEnvelope(
            execution_id="exec:provenance:1",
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
            timestamp_started=ts,
        )
        diagnostics = [
            _diag("runtime_admissibility.governance_block_requirement_exceeds_provider_capabilities", "runtime_admissibility"),
            _diag("runtime_ceilings.active_task_count_exceeded", "runtime_ceilings"),
            _diag("runtime_provider_capabilities.provider_not_allowed", "runtime_provider_capabilities"),
            _diag("RESTART_AUTHORIZATION_LEVEL_CHANGED", "runtime_failure"),
        ]

        events = (
            RuntimeAuditEvent(timestamp=ts, event_type="execution_started", details={"execution_id": "exec:provenance:1"}),
            RuntimeAuditEvent(timestamp=ts, event_type="provider_selected", details={"provider": provider_id, "model_family": "gpt-5", "model_version": "gpt-5.3", "tool_classes": ["filesystem"], "memory_type": "kv"}),
            RuntimeAuditEvent(timestamp=ts, event_type="ownership_transfer", details={"new_owner_identity": "user.ops", "new_effective_execution_identity": "svc.runtime.ops"}),
            RuntimeAuditEvent(timestamp=ts, event_type="operational_error_surfaced", details={"code": "provider.transient.timeout", "retry_count": 1, "backoff_seconds": 2}),
            RuntimeAuditEvent(timestamp=ts, event_type="runtime_stasis_event", details={"reason": "retry_backoff_window_active", "backoff_seconds": 2}),
            RuntimeAuditEvent(timestamp=ts, event_type="restart_triggered", details={"execution_id": "exec:provenance:1"}),
            RuntimeAuditEvent(timestamp=ts, event_type="permission_drift_detected", details={"drift_detected": True}),
            RuntimeAuditEvent(timestamp=ts, event_type="scena_lowering_detected", details={"lowered": True}),
            RuntimeAuditEvent(timestamp=ts, event_type="execution_finished", details={"execution_id": "exec:provenance:1"}),
            RuntimeAuditEvent(timestamp=ts, event_type="runtime_failure_surfaced", details={"code": "RESTART_AUTHORIZATION_LEVEL_CHANGED", "fatal": True}),
        )

        return RuntimeAuditRecord(
            execution_id="exec:provenance:1",
            rge_hash="rge:hash:1",
            effective_ir_hash="effir:hash:1",
            admissibility=AdmissibilityResult(allowed=False, reasons=diagnostics, envelope_hash="env:1"),
            provider_selection=ProviderSelectionRecord(
                provider=provider_id,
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
            events=events,
        )

    def _replay_result(self, audit_record: RuntimeAuditRecord) -> ReplayResult:
        return ReplayResult(
            governance_decisions=build_provenance_bundle_from_audit(audit_record=audit_record).governance_chain,
            diagnostics=list(audit_record.admissibility.reasons),
            audit_record=audit_record,
            trace_overlay=ExecutionTraceOverlay(
                admissibility_decision=audit_record.admissibility.allowed,
                diagnostics=list(audit_record.admissibility.reasons),
            ),
            final_outcome=ScenaOutcome.SUCCESS,
        )

    def test_bundle_populates_all_chains(self) -> None:
        bundle = build_provenance_bundle_from_audit(audit_record=self._audit_record(), final_outcome=ScenaOutcome.SUCCESS)
        self.assertGreaterEqual(len(bundle.identity_chain.ownership_events), 1)
        self.assertGreaterEqual(len(bundle.governance_chain.decisions), 4)
        self.assertGreaterEqual(len(bundle.operational_chain.events), 3)
        self.assertGreaterEqual(len(bundle.restart_chain.events), 1)
        self.assertGreaterEqual(len(bundle.lowering_chain.events), 1)
        self.assertGreaterEqual(len(bundle.provider_chain.events), 1)

    def test_serialization_roundtrip_is_lossless(self) -> None:
        bundle = build_provenance_bundle_from_audit(audit_record=self._audit_record(), final_outcome=ScenaOutcome.SUCCESS)
        payload = serialize_provenance_bundle(bundle)
        restored = deserialize_provenance_bundle(payload)
        self.assertEqual(hash_provenance_bundle(bundle), hash_provenance_bundle(restored))

    def test_hash_is_deterministic_for_identical_runs(self) -> None:
        first = build_provenance_bundle_from_audit(audit_record=self._audit_record(), final_outcome=ScenaOutcome.SUCCESS)
        second = build_provenance_bundle_from_audit(audit_record=self._audit_record(), final_outcome=ScenaOutcome.SUCCESS)
        self.assertEqual(hash_provenance_bundle(first), hash_provenance_bundle(second))

    def test_provider_change_updates_hash_and_equivalence(self) -> None:
        original = build_provenance_bundle_from_audit(audit_record=self._audit_record(provider_id="provider.alpha"), final_outcome=ScenaOutcome.SUCCESS)
        replay = build_provenance_bundle_from_audit(audit_record=self._audit_record(provider_id="provider.beta"), final_outcome=ScenaOutcome.SUCCESS)

        self.assertNotEqual(hash_provenance_bundle(original), hash_provenance_bundle(replay))

        report = compare_provenance_bundles(
            original,
            replay,
            prior_report=ReplayEquivalenceReport(
                equivalent=True,
                mismatches=[],
                confidence=CanonConfidenceScore(score=0.0),
            ),
        )
        self.assertFalse(report.equivalent)
        self.assertTrue(any(row.domain.value == "provider_selection" for row in report.mismatches))

    def test_confidence_consumes_provenance_consistency(self) -> None:
        original_audit = self._audit_record(provider_id="provider.alpha")
        replay_audit = self._audit_record(provider_id="provider.beta")

        original = build_provenance_bundle_from_audit(audit_record=original_audit, final_outcome=ScenaOutcome.SUCCESS)
        replay = build_provenance_bundle_from_audit(audit_record=replay_audit, final_outcome=ScenaOutcome.SUCCESS)
        report = compare_provenance_bundles(
            original,
            replay,
            prior_report=ReplayEquivalenceReport(
                equivalent=True,
                mismatches=[],
                confidence=CanonConfidenceScore(score=0.0),
            ),
        )
        score = compute_canon_confidence(
            self._replay_result(replay_audit),
            replay,
            report,
        )
        self.assertLess(score.score, 0.9)


if __name__ == "__main__":
    unittest.main()
