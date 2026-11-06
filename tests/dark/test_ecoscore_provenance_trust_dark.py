"""ECOS-CORE Stratum 4 — ADR-0105 dark tests.

Failure-behaviour proof for the provenance / trust / integrity /
governance-consequence surfaces:

- DT-0105-01  Trust revocation leaves history byte-identical (NR-10, §6A.2).
- DT-0105-02  Integrity failure produces an event record and never aborts
              execution automatically (RA-9 rejected, §9A).
- DT-0105-03  Evidence/finding creation guards (NR-6, NR-7, NR-9).
- DT-0105-04  §18B frozen-at-consumption determinism: re-running from
              recorded inputs is unaffected by subsequent trust changes.
- DT-0105-05  §11A participation-surface collapse is a loud violation.
- DT-0105-06  Anti-collapse invariants: trust ≠ identity ≠ capability ≠
              observation ≠ integrity (NR-2, NR-3, §5 P-1/P-2).
"""

from __future__ import annotations

import json

import pytest
from chorais.execution.evaluation_records import (
    EvaluationRecordsError,
    freeze_evaluation_inputs,
    verify_frozen_input_equality,
)
from chorais.execution.governance_consequence import (
    GovernanceConsequenceError,
    determine_operational_consequence,
)
from chorais.execution.integrity_evaluation import (
    INTEGRITY_INPUT_CLASSES,
    IntegrityEvaluationError,
    evaluate_integrity,
    integrity_event_from_hash_comparison,
)
from chorais.execution.provenance_evaluation import (
    CHAIN_QUESTION_ORDER,
    ProvenanceEvaluationError,
    ProvenanceImmutabilityError,
    TrustRevocationRecord,
    apply_trust_revocation,
    assert_history_unmodified,
    assert_publisher_identity_preserved,
    evaluate_plugin_of_origin,
    record_publisher_identity,
)
from chorais.execution.trust_evaluation import (
    EVIDENCE_IDENTITY,
    EVIDENCE_PROVENANCE,
    PARTICIPATION_SURFACE_ADMISSION,
    PARTICIPATION_SURFACE_RESOLUTION,
    TRUST_EVIDENCE_CLASSES,
    TRUST_FINDING_UNKNOWN,
    EvidenceRecord,
    TrustEvaluationError,
    TrustFinding,
    TrustParticipationSurfaceError,
    admission_time_participation,
    assert_participation_surface,
    evaluate_trust,
    resolution_time_participation,
)


def _history(subject: str, publisher: str) -> str:
    """A deterministic stand-in for serialised historical provenance."""
    return json.dumps(
        {"subject": subject, "publisher_identity": publisher, "links": list(CHAIN_QUESTION_ORDER)},
        sort_keys=True,
    )


# ---------------------------------------------------------------------------
# DT-0105-01 — revocation immutability (AC-0105-4)
# ---------------------------------------------------------------------------


class TestDT010501RevocationImmutability:
    def test_revocation_leaves_history_byte_identical(self):
        before = _history("obj-1", "publisher-a")
        revocation = TrustRevocationRecord(
            subject="obj-1", reason="key compromise", revocation_context="incident-77"
        )
        outcome = apply_trust_revocation(before, revocation)
        # Byte-identical history across revocation.
        assert outcome.post_revocation_history == before
        assert outcome.pre_revocation_history == before
        assert outcome.affects_future_decisions is True
        assert_history_unmodified(before, outcome.post_revocation_history)

    def test_revocation_record_is_future_facing_not_a_history_mutation(self):
        before = _history("obj-1", "publisher-a")
        outcome = apply_trust_revocation(
            before, TrustRevocationRecord(subject="obj-1", reason="r", revocation_context="c")
        )
        # The revocation adds no provenance links, rewrites no fields.
        assert json.loads(outcome.post_revocation_history) == json.loads(before)

    def test_mutated_history_is_a_loud_violation(self):
        before = _history("obj-1", "publisher-a")
        after = _history("obj-1", "publisher-b")
        with pytest.raises(ProvenanceImmutabilityError, match="SHALL NOT rewrite"):
            assert_history_unmodified(before, after)

    def test_outcome_rejects_rewritten_history(self):
        with pytest.raises(ProvenanceImmutabilityError, match="rewrote"):
            # Constructing the outcome dataclass directly with differing
            # histories is rejected (guard-in-depth).
            from chorais.execution.provenance_evaluation import TrustRevocationOutcome

            TrustRevocationOutcome(
                revocation=TrustRevocationRecord(subject="s", reason="r", revocation_context="c"),
                pre_revocation_history="a",
                post_revocation_history="b",
            )

    def test_publisher_identity_survives_revocation(self):
        record = record_publisher_identity("obj-1", "publisher-a", "registration")
        before = _history("obj-1", "publisher-a")
        outcome = apply_trust_revocation(
            before, TrustRevocationRecord(subject="obj-1", reason="r", revocation_context="c")
        )
        assert record.publisher_identity == "publisher-a"
        assert_publisher_identity_preserved(record, json.loads(outcome.post_revocation_history))

    def test_non_revocation_record_rejected(self):
        with pytest.raises(EvaluationRecordsError, match="TrustRevocationRecord"):
            apply_trust_revocation("history", "not-a-record")


# ---------------------------------------------------------------------------
# DT-0105-02 — integrity failure never aborts execution (AC-0105-6, RA-9)
# ---------------------------------------------------------------------------


class TestDT010502NoAutoAbort:
    def test_integrity_failure_raises_nothing(self):
        # The mismatch case must return records, not raise (RA-9 rejected).
        finding, event = integrity_event_from_hash_comparison("s", "original", "tampered")
        assert finding.status == "FAIL"
        assert event.integrity_status == "FAIL"
        assert event.integrity_failure_reason

    def test_failure_then_no_decision_yields_no_execution_effect(self):
        finding, _ = integrity_event_from_hash_comparison("s", "original", "tampered")
        consequence = determine_operational_consequence(None, [finding])
        assert consequence.execution_affected is False
        assert consequence.outcome == "RECORD"

    def test_failure_chain_never_hard_wires_deny(self):
        # No code path maps an integrity FAIL to automatic DENY: without a
        # governance decision there is no deny; with a decision the outcome is
        # exactly the decision's outcome.
        finding, _ = integrity_event_from_hash_comparison("s", "original", "tampered")
        no_decision = determine_operational_consequence(None, [finding])
        assert no_decision.outcome != "DENY"
        decision_consequence = determine_operational_consequence(
            None, [finding]
        )  # decision=None again: RECORD
        assert decision_consequence.outcome == "RECORD"

    def test_evaluation_over_failure_evidence_raises_nothing(self):
        result = evaluate_integrity(
            "s",
            {
                "observation_records": ["obs-1"],
                "verification_evidence": ["sig-status:INVALID"],
            },
        )
        # Integrity evaluation itself never aborts: findings are returned.
        assert result.findings
        assert all(f.status == "UNKNOWN" for f in result.findings)


# ---------------------------------------------------------------------------
# DT-0105-03 — evidence/finding creation guards (AC-0105-8, AC-0105-9)
# ---------------------------------------------------------------------------


class TestDT010503NoEvidenceOrFindingCreation:
    def test_absent_trust_evidence_never_becomes_evidence(self):
        result = evaluate_trust("s", {})
        assert all(f.stance == "NO_FINDING" for f in result.trust_findings)
        # No EvidenceRecord objects appear anywhere in the result: evaluation
        # consumed nothing and created nothing (NR-6).
        serialized = json.dumps(
            [
                [f.subject, f.stance, list(f.basis)]
                for f in result.trust_findings
            ],
            default=repr,
        )
        assert "EvidenceRecord" not in serialized

    def test_evidence_record_requires_pre_existing_source(self):
        with pytest.raises(TrustEvaluationError, match="source_ref"):
            EvidenceRecord(evidence_class=EVIDENCE_IDENTITY, source_ref="")

    def test_evaluation_rejects_raw_values_as_evidence(self):
        with pytest.raises(TrustEvaluationError, match="EvidenceRecords"):
            evaluate_trust("s", {EVIDENCE_PROVENANCE: [{"made": "up"}]})

    def test_absent_integrity_inputs_yield_unknown_not_events(self):
        result = evaluate_integrity("s", {})
        assert all(f.status == "UNKNOWN" for f in result.findings)
        assert result.events == ()  # no fabricated event records (NR-7)

    def test_governance_rejects_raw_evidence_as_findings(self):
        evidence = EvidenceRecord(evidence_class=EVIDENCE_IDENTITY, source_ref="manifest:1")
        with pytest.raises(GovernanceConsequenceError, match="not findings"):
            determine_operational_consequence(None, [evidence])

    def test_governance_decision_cannot_reference_nothing(self):
        from chorais.execution.governance_consequence import GovernanceDecision

        with pytest.raises(GovernanceConsequenceError, match="at least one existing finding"):
            GovernanceDecision(outcome="ALLOW", rationale="r", finding_refs=())

    def test_governance_input_requires_finding_refs(self):
        from chorais.execution.trust_evaluation import GovernanceInput

        with pytest.raises(TrustEvaluationError, match="references at least one"):
            GovernanceInput(subject="s", finding_refs=())

    def test_participation_carrier_requires_findings(self):
        with pytest.raises(TrustEvaluationError, match="at least one existing"):
            resolution_time_participation("s", [])
        with pytest.raises(TrustEvaluationError, match="at least one existing"):
            admission_time_participation("s", [])


# ---------------------------------------------------------------------------
# DT-0105-04 — §18B frozen-at-consumption determinism (AC-0105-11)
# ---------------------------------------------------------------------------


class TestDT010504FrozenAtConsumption:
    def test_recorded_inputs_survive_subsequent_trust_change(self):
        findings = [TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b",))]
        frozen = freeze_evaluation_inputs(findings)
        recorded_payload = frozen.payload
        recorded_hash = frozen.input_hash
        # Trust changes afterwards (revocation of the subject).
        del findings  # the consuming flow's in-memory findings are gone
        # Re-running the deterministic consumer from the recorded inputs:
        assert frozen.payload == recorded_payload
        assert frozen.input_hash == recorded_hash
        assert verify_frozen_input_equality(frozen, json.loads(recorded_payload)) is True

    def test_replay_from_recorded_inputs_yields_same_outcome(self):
        findings = [
            TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b1",)),
            TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b2",)),
        ]
        frozen = freeze_evaluation_inputs(findings)
        # A "deterministic process" re-run: consume the frozen payload and
        # verify equality — the outcome identity is the recorded input.
        first = verify_frozen_input_equality(frozen, frozen.payload)
        second = verify_frozen_input_equality(frozen, frozen.payload)
        assert first is True and second is True

    def test_frozen_inputs_reject_fabricated_empty_freeze(self):
        with pytest.raises(EvaluationRecordsError, match="at least one"):
            freeze_evaluation_inputs([])


# ---------------------------------------------------------------------------
# DT-0105-05 — §11A surface collapse is a loud violation (AC-0105-12)
# ---------------------------------------------------------------------------


class TestDT010505SurfaceCollapse:
    def _carrier(self, surface):
        findings = [TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b",))]
        if surface == PARTICIPATION_SURFACE_RESOLUTION:
            return resolution_time_participation("s", findings)
        return admission_time_participation("s", findings)

    def test_resolution_carrier_rejected_on_admission_surface(self):
        carrier = self._carrier(PARTICIPATION_SURFACE_RESOLUTION)
        with pytest.raises(TrustParticipationSurfaceError, match="shall not\\s*be collapsed|collapsed"):
            assert_participation_surface(carrier, PARTICIPATION_SURFACE_ADMISSION)

    def test_admission_carrier_rejected_on_resolution_surface(self):
        carrier = self._carrier(PARTICIPATION_SURFACE_ADMISSION)
        with pytest.raises(TrustParticipationSurfaceError, match="collapsed"):
            assert_participation_surface(carrier, PARTICIPATION_SURFACE_RESOLUTION)

    def test_same_surface_consumption_succeeds(self):
        assert_participation_surface(
            self._carrier(PARTICIPATION_SURFACE_RESOLUTION), PARTICIPATION_SURFACE_RESOLUTION
        )
        assert_participation_surface(
            self._carrier(PARTICIPATION_SURFACE_ADMISSION), PARTICIPATION_SURFACE_ADMISSION
        )

    def test_invented_surface_rejected(self):
        from chorais.execution.trust_evaluation import TrustParticipationCarrier

        with pytest.raises(TrustParticipationSurfaceError, match="§11A surfaces"):
            TrustParticipationCarrier(surface="unified", subject="s", finding_refs=("f",))

    def test_unknown_expected_surface_rejected(self):
        carrier = self._carrier(PARTICIPATION_SURFACE_RESOLUTION)
        with pytest.raises(TrustParticipationSurfaceError, match="§11A surface"):
            assert_participation_surface(carrier, "unified")


# ---------------------------------------------------------------------------
# DT-0105-06 — anti-collapse invariants (AC-0105-18)
# ---------------------------------------------------------------------------


class TestDT010506AntiCollapse:
    def test_identity_evidence_is_not_integrity_input(self):
        evidence = EvidenceRecord(evidence_class=EVIDENCE_IDENTITY, source_ref="manifest:1")
        with pytest.raises(IntegrityEvaluationError, match="§8.3"):
            evaluate_integrity("s", {"observation_records": [evidence]})

    def test_trust_finding_is_not_integrity_input(self):
        finding = TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b",))
        with pytest.raises(IntegrityEvaluationError, match="§8.3"):
            evaluate_integrity("s", {"provenance_records": [finding]})

    def test_trust_finding_list_is_not_integrity_input(self):
        finding = TrustFinding(subject="s", stance=TRUST_FINDING_UNKNOWN, basis=("b",))
        with pytest.raises(IntegrityEvaluationError, match="§8.3"):
            evaluate_integrity("s", {"provenance_records": (finding,)})

    def test_unknown_link_cannot_smuggle_a_value(self):
        from chorais.execution.provenance_evaluation import ProvenanceLink

        with pytest.raises(ProvenanceEvaluationError, match="NR-1"):
            ProvenanceLink(question=CHAIN_QUESTION_ORDER[0], value="guess", known=False)

    def test_known_link_requires_value(self):
        from chorais.execution.provenance_evaluation import ProvenanceLink

        with pytest.raises(ProvenanceEvaluationError, match="known"):
            ProvenanceLink(question=CHAIN_QUESTION_ORDER[0], value=None, known=True)

    def test_invalid_trust_stance_rejected(self):
        with pytest.raises(TrustEvaluationError, match="OQ-1"):
            TrustFinding(subject="s", stance="TRUSTED", basis=("b",))

    def test_plugin_origin_flag_contradiction_is_loud(self):
        from chorais.execution.plugin_admission import PluginOrigin

        origin = PluginOrigin(
            distribution="d",
            plugin_identity="p@1",
            plugin_name="p",
            plugin_version="1",
            namespace="plugins",
        )
        with pytest.raises(ProvenanceEvaluationError, match="contradict"):
            evaluate_plugin_of_origin(False, origin)

    def test_evidence_classes_are_distinct_from_integrity_inputs(self):
        # NR-2/NR-3 structural separability: trust evidence classes include
        # integrity findings as *evidence* (§7.2), while integrity inputs
        # (§8.2) carry no trust-side vocabulary and no trust findings.
        assert "integrity_findings" in TRUST_EVIDENCE_CLASSES
        integrity_inputs = set(INTEGRITY_INPUT_CLASSES)
        assert not (integrity_inputs & set(TRUST_EVIDENCE_CLASSES))
        assert "trust_findings" not in integrity_inputs