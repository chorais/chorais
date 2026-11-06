"""ECOS-CORE Stratum 4 — ADR-0105 unit tests.

Behavioural coverage for the provenance / trust / integrity /
governance-consequence evaluation surfaces (AC-0105-1…3, 5, 7, 8, 10, 13,
14, 16, 17 plus §18B frozen-input composition and §11A carrier construction).
"""

from __future__ import annotations

import pytest
from chorais.execution.evaluation_records import (
    AUDIT_FLOW_GOVERNANCE_CONSEQUENCE,
    AUDIT_FLOW_INTEGRITY_EVALUATION,
    AUDIT_FLOW_PROVENANCE_EVALUATION,
    AUDIT_FLOW_TRUST_PARTICIPATION,
    freeze_evaluation_inputs,
    verify_frozen_input_equality,
)
from chorais.execution.governance_consequence import (
    ESTATE_FAIL_STOP_REFERENCE,
    OUTCOME_RECORD,
    OUTCOME_REQUIRE_REVIEW,
    OUTCOME_RESTRICT,
    GovernanceConsequenceError,
    GovernanceDecision,
    determine_operational_consequence,
)
from chorais.execution.integrity_evaluation import (
    INTEGRITY_INPUT_CLASSES,
    INTEGRITY_STATUS_FAIL,
    INTEGRITY_STATUS_PASS,
    INTEGRITY_STATUS_UNKNOWN,
    SYNC_ENGINE_VERIFY_SIGNATURES_HAZARD,
    TRANSPORT_POSTURE_EXPLICITLY_GOVERNED,
    TRANSPORT_POSTURE_VERIFIED,
    IntegrityEvaluationError,
    assess_observation_transport_posture,
    evaluate_integrity,
    integrity_event_from_hash_comparison,
)
from chorais.execution.plugin_admission import PluginOrigin
from chorais.execution.provenance_evaluation import (
    CHAIN_QUESTION_ORDER,
    CHAIN_QUESTION_PLUGIN_DISTRIBUTION,
    CHAIN_QUESTION_PLUGIN_VERSION,
    PROVENANCE_UNKNOWN,
    ProvenanceEvaluationError,
    ProvenanceImmutabilityError,
    assert_publisher_identity_preserved,
    evaluate_plugin_of_origin,
    evaluate_provenance_chain,
    evaluate_replay_under_current_trust,
    record_publisher_identity,
)
from chorais.execution.resource_contract import ObservationTransportIntegrityError
from chorais.execution.trust_evaluation import (
    CONFIDENCE_LOW,
    EVIDENCE_IDENTITY,
    EVIDENCE_INTEGRITY_FINDINGS,
    EVIDENCE_PROVENANCE,
    PARTICIPATION_SURFACE_ADMISSION,
    PARTICIPATION_SURFACE_RESOLUTION,
    TRUST_EVIDENCE_CLASSES,
    TRUST_FINDING_NO_FINDING,
    TRUST_FINDING_UNKNOWN,
    EvidenceRecord,
    TrustEvaluationError,
    TrustFinding,
    admission_time_participation,
    declaration_as_evidence,
    evaluate_trust,
    resolution_time_participation,
)

# ---------------------------------------------------------------------------
# AC-0105-1 — §6B chain capability with representable unknown (NR-1)
# ---------------------------------------------------------------------------


class TestProvenanceChainCapability:
    def test_all_seven_questions_answered_in_order(self):
        provided = {
            CHAIN_QUESTION_PLUGIN_DISTRIBUTION: "dist-01",
            CHAIN_QUESTION_PLUGIN_VERSION: "1.2.3",
            "assembly": "asm-7",
            "scena": "scena-9",
        }
        evaluation = evaluate_provenance_chain("obj-1", provided)
        assert [link.question for link in evaluation.links] == list(CHAIN_QUESTION_ORDER)
        assert not evaluation.complete

    def test_known_links_carry_values(self):
        evaluation = evaluate_provenance_chain(
            "obj-1", {CHAIN_QUESTION_PLUGIN_DISTRIBUTION: "dist-01"}
        )
        link = evaluation.link(CHAIN_QUESTION_PLUGIN_DISTRIBUTION)
        assert link.known is True
        assert link.value == "dist-01"
        assert link.represented_value == "dist-01"

    def test_unknown_links_represented_distinctly(self):
        evaluation = evaluate_provenance_chain("obj-1", {})
        for link in evaluation.links:
            assert link.known is False
            assert link.value is None
            assert link.represented_value == PROVENANCE_UNKNOWN
        assert PROVENANCE_UNKNOWN == "UNKNOWN"

    def test_fully_populated_chain_is_complete(self):
        provided = {question: f"value-{question}" for question in CHAIN_QUESTION_ORDER}
        evaluation = evaluate_provenance_chain("obj-1", provided)
        assert evaluation.complete is True

    def test_non_chain_questions_rejected(self):
        with pytest.raises(ProvenanceEvaluationError, match="non-§6B questions"):
            evaluate_provenance_chain("obj-1", {"mood": "sunny"})

    def test_emits_provenance_audit_record(self):
        evaluation = evaluate_provenance_chain("obj-1", {})
        assert evaluation.audit_record.flow == AUDIT_FLOW_PROVENANCE_EVALUATION


# ---------------------------------------------------------------------------
# AC-0105-2 — Plugin-of-Origin determination
# ---------------------------------------------------------------------------


class TestPluginOfOrigin:
    def _origin(self) -> PluginOrigin:
        return PluginOrigin(
            distribution="dist-01",
            plugin_identity="my-plugin@1.0.0",
            plugin_name="my-plugin",
            plugin_version="1.0.0",
            namespace="plugins",
        )

    def test_plugin_originated_resolves_distribution(self):
        link = evaluate_plugin_of_origin(True, self._origin())
        assert link.question == CHAIN_QUESTION_PLUGIN_DISTRIBUTION
        assert link.known is True
        assert link.value == "dist-01"

    def test_plugin_originated_from_metadata(self):
        link = evaluate_plugin_of_origin(True, None, {"plugin_origin": self._origin().to_metadata_dict()})
        assert link.known is True
        assert link.value == "dist-01"

    def test_non_plugin_originated_is_unknown_not_guessed(self):
        link = evaluate_plugin_of_origin(False, None)
        assert link.known is False
        assert link.represented_value == PROVENANCE_UNKNOWN

    def test_plugin_originated_without_origin_is_loud(self):
        with pytest.raises(ProvenanceEvaluationError, match="architecturally invalid"):
            evaluate_plugin_of_origin(True, None)

    def test_contradictory_carriage_is_loud(self):
        with pytest.raises(ProvenanceEvaluationError, match="contradict"):
            evaluate_plugin_of_origin(False, self._origin())


# ---------------------------------------------------------------------------
# AC-0105-3 — Publisher identity historically preserved
# ---------------------------------------------------------------------------


class TestPublisherIdentityPreservation:
    def test_recorded_identity_immutable_across_changes(self):
        record = record_publisher_identity("obj-1", "publisher-a", "at registration")
        # Subsequent current-state change must not rewrite the record.
        assert record.publisher_identity == "publisher-a"
        assert_publisher_identity_preserved(record, {"publisher_identity": "publisher-a", "status": "changed"})

    def test_changed_identity_rejected(self):
        record = record_publisher_identity("obj-1", "publisher-a", "at registration")
        with pytest.raises(ProvenanceImmutabilityError, match="historically preserved"):
            assert_publisher_identity_preserved(record, {"publisher_identity": "publisher-b"})

    def test_empty_publisher_identity_not_recorded(self):
        with pytest.raises(ProvenanceEvaluationError, match="non-empty"):
            record_publisher_identity("obj-1", "", "ctx")


# ---------------------------------------------------------------------------
# AC-0105-5 — Replay under current trust (§6A.3 participation posture)
# ---------------------------------------------------------------------------


class TestReplayUnderCurrentTrust:
    def test_previously_valid_may_become_non_replayable(self):
        eligibility = evaluate_replay_under_current_trust(
            "replay-1", "current trust: subject revoked", current_trust_admits=False
        )
        assert eligibility.replayable is False
        assert "non-replayable" in eligibility.reason
        assert eligibility.evaluated_under == "current trust: subject revoked"

    def test_current_trust_admitting_replays(self):
        eligibility = evaluate_replay_under_current_trust(
            "replay-1", "current trust: subject valid", current_trust_admits=True
        )
        assert eligibility.replayable is True

    def test_requires_current_trust_input(self):
        with pytest.raises(ProvenanceEvaluationError, match="current-trust"):
            evaluate_replay_under_current_trust("replay-1", "", True)


# ---------------------------------------------------------------------------
# AC-0105-7 — §8.3 integrity/trust independence
# ---------------------------------------------------------------------------


class TestIntegrityTrustIndependence:
    def test_trust_finding_is_not_an_integrity_input(self):
        from chorais.execution.trust_evaluation import TrustFinding

        finding = TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b",))
        with pytest.raises(IntegrityEvaluationError, match="§8.3"):
            evaluate_integrity("s", {"observation_records": [finding]})

    def test_integrity_findings_are_a_trust_evidence_class(self):

        evidence = {
            EVIDENCE_INTEGRITY_FINDINGS: [
                EvidenceRecord(
                    evidence_class=EVIDENCE_INTEGRITY_FINDINGS,
                    source_ref="integrity-event:1",
                )
            ]
        }
        result = evaluate_trust("s", evidence)
        assert any(f.stance == TRUST_FINDING_UNKNOWN for f in result.trust_findings)

    def test_independent_combinations_coexist(self):
        # §8.3 exercised through the real evaluation paths: a FAIL integrity
        # finding (hash comparison) and a trust finding for the same subject
        # coexist without either being derived from the other.
        from chorais.execution.trust_evaluation import (
            EVIDENCE_INTEGRITY_FINDINGS,
            TRUST_FINDING_UNKNOWN,
            EvidenceRecord,
            evaluate_trust,
        )

        integrity_finding, _event = integrity_event_from_hash_comparison("s", "aaa", "bbb")
        assert integrity_finding.status == INTEGRITY_STATUS_FAIL

        evidence = {
            EVIDENCE_INTEGRITY_FINDINGS: [
                EvidenceRecord(
                    evidence_class=EVIDENCE_INTEGRITY_FINDINGS,
                    source_ref="integrity-event:1",
                )
            ]
        }
        result = evaluate_trust("s", evidence)
        trust_unknown = [f for f in result.trust_findings if f.stance == TRUST_FINDING_UNKNOWN]
        assert trust_unknown
        # Coexistence without derivation: the integrity FAIL stands on its own
        # hash basis; the trust finding stands on its own evidence class.
        assert integrity_finding.status == INTEGRITY_STATUS_FAIL
        assert trust_unknown[0].stance == TRUST_FINDING_UNKNOWN
        assert integrity_finding.subject == trust_unknown[0].subject == "s"


# ---------------------------------------------------------------------------
# AC-0105-8 — NR-7 integrity consumes, never fabricates
# ---------------------------------------------------------------------------


class TestIntegrityConsumesOnly:
    def test_absent_inputs_yield_unknown_not_fabrication(self):
        result = evaluate_integrity("s", {})
        assert len(result.findings) == len(INTEGRITY_INPUT_CLASSES)
        assert all(f.status == INTEGRITY_STATUS_UNKNOWN for f in result.findings)
        assert result.events == ()

    def test_unknown_class_rejected(self):
        with pytest.raises(IntegrityEvaluationError, match="non-§8.2"):
            evaluate_integrity("s", {"mood": "sunny"})

    def test_emits_integrity_audit_record(self):
        result = evaluate_integrity("s", {})
        assert result.audit_record.flow == AUDIT_FLOW_INTEGRITY_EVALUATION


# ---------------------------------------------------------------------------
# §8A — hash comparison event records (unit-level; RA-9 dark in dark suite)
# ---------------------------------------------------------------------------


class TestIntegrityHashComparison:
    def test_match_yields_pass(self):
        finding, event = integrity_event_from_hash_comparison("s", "aaa", "aaa")
        assert finding.status == INTEGRITY_STATUS_PASS
        assert event.integrity_status == INTEGRITY_STATUS_PASS

    def test_mismatch_yields_fail_with_reason(self):
        finding, event = integrity_event_from_hash_comparison("s", "aaa", "bbb")
        assert finding.status == INTEGRITY_STATUS_FAIL
        assert event.original_hash == "aaa"
        assert event.current_hash == "bbb"
        assert event.integrity_failure_reason

    def test_empty_hash_is_absent_input_not_empty_record(self):
        with pytest.raises(IntegrityEvaluationError, match="absent"):
            integrity_event_from_hash_comparison("s", "", "bbb")


# ---------------------------------------------------------------------------
# AC-0105-10 — NR-5 audit records on every flow
# ---------------------------------------------------------------------------


class TestAuditCoverage:
    def test_all_four_flows_emit_audit_records(self):
        chain = evaluate_provenance_chain("s", {})
        trust = evaluate_trust("s", {})
        integrity = evaluate_integrity("s", {})
        consequence = determine_operational_consequence(None, [])
        assert chain.audit_record.flow == AUDIT_FLOW_PROVENANCE_EVALUATION
        assert trust.audit_record.flow == AUDIT_FLOW_TRUST_PARTICIPATION
        assert integrity.audit_record.flow == AUDIT_FLOW_INTEGRITY_EVALUATION
        assert consequence.audit_record.flow == AUDIT_FLOW_GOVERNANCE_CONSEQUENCE


# ---------------------------------------------------------------------------
# AC-0105-13 — §10.1 observation transport posture (contract level)
# ---------------------------------------------------------------------------


class TestObservationTransportPosture:
    def test_verified_transport(self):
        posture = assess_observation_transport_posture({"verify_signatures": True})
        assert posture.posture == TRANSPORT_POSTURE_VERIFIED
        assert posture.hazard_recorded is True

    def test_disabled_with_governance_record_is_explicitly_governed(self):
        posture = assess_observation_transport_posture(
            {"verify_signatures": False, "governance_record": "ADR-0105-GOV-01"}
        )
        assert posture.posture == TRANSPORT_POSTURE_EXPLICITLY_GOVERNED
        assert posture.governance_record == "ADR-0105-GOV-01"

    def test_disabled_without_governance_record_raises(self):
        with pytest.raises(ObservationTransportIntegrityError, match="§11.6"):
            assess_observation_transport_posture({"verify_signatures": False})

    def test_absent_posture_cannot_silently_inherit(self):
        with pytest.raises(ObservationTransportIntegrityError, match="silently inherit"):
            assess_observation_transport_posture({"endpoint": "x"})

    def test_absent_posture_with_governance_record_is_explicitly_governed(self):
        posture = assess_observation_transport_posture({"governance_record": "ADR-0105-GOV-02"})
        assert posture.posture == TRANSPORT_POSTURE_EXPLICITLY_GOVERNED

    def test_estate_hazard_constant_recorded(self):
        assert "verify_signatures=False" in SYNC_ENGINE_VERIFY_SIGNATURES_HAZARD
        assert "ADR-0103" in SYNC_ENGINE_VERIFY_SIGNATURES_HAZARD


# ---------------------------------------------------------------------------
# AC-0105-14 — §7A declaration is evidence, not evaluation
# ---------------------------------------------------------------------------


class TestDeclarationAsEvidence:
    def test_declaration_produces_evidence_record_not_finding(self):
        record = declaration_as_evidence(
            "s", {"declared_trust": "high"}, source_ref="manifest:my-plugin"
        )
        assert isinstance(record, EvidenceRecord)
        assert record.evidence_class == EVIDENCE_IDENTITY
        assert "declaration-side trust metadata" in record.description
        from chorais.execution.trust_evaluation import TrustFinding

        assert not isinstance(record, TrustFinding)

    def test_declaration_then_evaluation_keeps_ownership_separate(self):
        record = declaration_as_evidence("s", {"declared_trust": "high"}, "manifest:1")
        result = evaluate_trust("s", {EVIDENCE_IDENTITY: [record]})
        # The evaluation output is ADR-0105-owned findings distinct from the
        # declaration evidence input: the consumed identity class yields a
        # finding; absent classes yield NO_FINDING rather than fabricated ones.
        identity_finding = result.trust_findings[TRUST_EVIDENCE_CLASSES.index(EVIDENCE_IDENTITY)]
        assert identity_finding.stance == TRUST_FINDING_UNKNOWN
        absent = result.trust_findings[TRUST_EVIDENCE_CLASSES.index(EVIDENCE_PROVENANCE)]
        assert absent.stance == TRUST_FINDING_NO_FINDING

    def test_empty_declaration_is_not_evidence(self):
        with pytest.raises(TrustEvaluationError, match="non-empty mapping"):
            declaration_as_evidence("s", {}, "manifest:1")


# ---------------------------------------------------------------------------
# AC-0105-16 — §9A change-tolerance chain exercisable
# ---------------------------------------------------------------------------


class TestChangeToleranceChain:
    def _integrity_fail(self):
        from chorais.execution.integrity_evaluation import IntegrityFinding

        return IntegrityFinding(subject="s", status=INTEGRITY_STATUS_FAIL, basis=("hash",))

    def test_restrict_is_a_valid_consequence_of_integrity_failure(self):
        decision = GovernanceDecision(
            outcome=OUTCOME_RESTRICT,
            rationale="integrity failure under investigation; restrict usage",
            finding_refs=("finding:IntegrityFinding:0",),
        )
        consequence = determine_operational_consequence(decision, [self._integrity_fail()])
        assert consequence.outcome == OUTCOME_RESTRICT
        assert consequence.execution_affected is True
        assert consequence.recovery_action_ref is None

    def test_record_and_require_review_do_not_affect_execution(self):
        integrity_fail = self._integrity_fail()
        for outcome in (OUTCOME_RECORD, OUTCOME_REQUIRE_REVIEW):
            decision = GovernanceDecision(
                outcome=outcome, rationale="record only", finding_refs=("ref",)
            )
            consequence = determine_operational_consequence(decision, [integrity_fail])
            assert consequence.outcome == outcome
            assert consequence.execution_affected is False

    def test_no_decision_means_no_automatic_consequence(self):
        consequence = determine_operational_consequence(None, [self._integrity_fail()])
        assert consequence.outcome == OUTCOME_RECORD
        assert consequence.execution_affected is False
        assert "RA-9" in consequence.rationale

    def test_no_findings_no_decision_records_nothing_fabricated(self):
        consequence = determine_operational_consequence(None, [])
        assert consequence.outcome == OUTCOME_RECORD
        assert consequence.finding_refs == ()

    def test_deny_references_estate_fail_stop_by_reference_only(self):
        decision = GovernanceDecision(
            outcome="DENY", rationale="authority decision", finding_refs=("ref",)
        )
        consequence = determine_operational_consequence(decision, [self._integrity_fail()])
        assert consequence.recovery_action_ref == ESTATE_FAIL_STOP_REFERENCE

    def test_raw_evidence_is_not_a_finding(self):
        from chorais.execution.trust_evaluation import EvidenceRecord

        with pytest.raises(GovernanceConsequenceError, match="not findings"):
            determine_operational_consequence(
                None, [EvidenceRecord(evidence_class=EVIDENCE_PROVENANCE, source_ref="x")]
            )

    def test_decision_requires_finding_refs(self):
        with pytest.raises(GovernanceConsequenceError, match="at least one existing finding"):
            GovernanceDecision(outcome=OUTCOME_RESTRICT, rationale="r", finding_refs=())

    def test_decision_requires_rationale(self):
        with pytest.raises(GovernanceConsequenceError, match="explicit"):
            GovernanceDecision(outcome=OUTCOME_RESTRICT, rationale="  ", finding_refs=("r",))

    def test_unknown_outcome_rejected(self):
        with pytest.raises(GovernanceConsequenceError, match="OQ-2"):
            GovernanceDecision(outcome="TRANSMUTE", rationale="r", finding_refs=("r",))


# ---------------------------------------------------------------------------
# AC-0105-11 / §18B — frozen-at-consumption inputs
# ---------------------------------------------------------------------------


class TestFrozenInputs:
    def test_freeze_and_verify_roundtrip(self):
        findings = [
            TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b",)),
            TrustFinding(subject="s", stance=TRUST_FINDING_NO_FINDING, basis=("a",)),
        ]
        frozen = freeze_evaluation_inputs(findings)
        assert verify_frozen_input_equality(frozen, findings) is True

    def test_changed_payload_fails_verification(self):
        findings = [TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b",))]
        frozen = freeze_evaluation_inputs(findings)
        changed = [TrustFinding(subject="s", stance="NEGATIVE", basis=("b",))]
        assert verify_frozen_input_equality(frozen, changed) is False

    def test_subsequent_trust_change_does_not_alter_recorded_inputs(self):
        findings = [TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b",))]
        frozen = freeze_evaluation_inputs(findings)
        # Trust changes afterwards (revocation etc.): the recorded input is
        # byte-identical and still verifies against the original findings.
        assert verify_frozen_input_equality(frozen, findings) is True
        assert frozen.input_hash == freeze_evaluation_inputs(findings).input_hash

    def test_empty_freeze_rejected(self):
        from chorais.execution.evaluation_records import EvaluationRecordsError

        with pytest.raises(EvaluationRecordsError, match="at least one"):
            freeze_evaluation_inputs([])


# ---------------------------------------------------------------------------
# AC-0105-17 / §11A — participation carriers (construction; misuse dark)
# ---------------------------------------------------------------------------


class TestParticipationCarriers:
    def test_resolution_time_carrier(self):
        findings = [TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b",))]
        carrier = resolution_time_participation("s", findings)
        assert carrier.surface == PARTICIPATION_SURFACE_RESOLUTION
        assert carrier.frozen_inputs

    def test_admission_time_carrier(self):
        findings = [TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b",))]
        carrier = admission_time_participation("s", findings)
        assert carrier.surface == PARTICIPATION_SURFACE_ADMISSION

    def test_trust_evaluation_requires_evidence_records(self):
        with pytest.raises(TrustEvaluationError, match="EvidenceRecords"):
            evaluate_trust("s", {EVIDENCE_PROVENANCE: ["not-an-evidence-record"]})

    def test_evidence_class_mismatch_rejected(self):
        with pytest.raises(TrustEvaluationError, match="must match"):
            evaluate_trust(
                "s",
                {
                    EVIDENCE_PROVENANCE: [
                        EvidenceRecord(evidence_class=EVIDENCE_IDENTITY, source_ref="x")
                    ]
                },
            )

    def test_trust_evaluation_unknown_class_rejected(self):
        with pytest.raises(TrustEvaluationError, match="non-§7.2"):
            evaluate_trust("s", {"mood": "sunny"})

    def test_absent_evidence_classes_emit_no_finding(self):
        result = evaluate_trust("s", {})
        assert len(result.trust_findings) == len(TRUST_EVIDENCE_CLASSES)
        assert all(f.stance == TRUST_FINDING_NO_FINDING for f in result.trust_findings)
        assert all(c.level == CONFIDENCE_LOW for c in result.confidence_findings)

    def test_governance_inputs_reference_findings(self):
        result = evaluate_trust("s", {})
        assert result.governance_inputs
        assert all(g.finding_refs for g in result.governance_inputs)

    def test_evidence_without_source_rejected(self):
        with pytest.raises(TrustEvaluationError, match="source_ref"):
            EvidenceRecord(evidence_class=EVIDENCE_IDENTITY, source_ref="  ")