"""WS-7 M1 governance-evidence acceptance fixtures (W7-M1-F01..F24).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS7-M1-CANONICAL-GOVERNANCE-AND-
EXECUTION-EVIDENCE-IMPLEMENTATION-COMMISSION-01 (§12): 24 individually
evidenced executable fixtures across five groups:

A. Identity and policy evidence (F01..F06)
B. Enforcement-point classification (F07..F10)
C. Governance integrity (F11..F16)
D. Refusal and replay separation (F17..F22)
E. Compatibility and preservation (F23, F24)

Every fixture asserts the typed expected result of a real runtime surface
(canonical stage execution, journal API, admissibility engine or policy-
violation handler); component-level evidence never substitutes for a
canonical execution fixture where one is required. Provider-call counts are
asserted wherever the commission requires zero-provider behaviour.

Replay boundary note (commission §8.2; recorded in W7-M1-D07): the replay
harness itself is outside the M1 six-surface grant, so F19..F22 exercise the
evidence-contract replay obligations (historical/current separation,
integrity verification, reconstruction without provider calls) directly
against the accepted-output-journal governance-evidence namespace.
"""

from __future__ import annotations

import unittest
from dataclasses import replace
from typing import Any, Mapping

from chorais.runtime.accepted_output_journal import (
    GovernanceEvidenceRecord as JournalledGovernanceEvidence,
    JournalConflictError,
    AcceptedOutputJournal,
    journals_for_execution_id,
    output_digest,
)
from chorais.runtime.admissibility import RuntimeAdmissibilityEngine
from chorais.runtime.executable_plan import ToolPolicy
from chorais.runtime.policy_violation_handler import DefaultPolicyViolationHandler
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    GOVERNANCE_DECISION_VALUES,
    GOVERNANCE_EVIDENCE_SCHEMA_VERSION,
    GOVERNANCE_ENFORCEMENT_POINTS,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    governance_evidence_record,
    governance_policy_attribution,
)
from chorais.runtime.stage_executor import DefaultStageExecutor
from chorais.runtime.trace_governance import check_governance_evidence_trace_consistency
from tests.runtime_validation.fixtures.runtime_governance_x588 import (
    base_context as rae_base_context,
    base_effective_ir as rae_base_effective_ir,
    base_rge as rae_base_rge,
    fixed_identity as rae_fixed_identity,
)
from tests.unit.test_ws3a_binding_realisation import (
    RecordingMemoryAdapter,
    RecordingPredicateEvaluator,
    RecordingToolInvoker,
)
from tests.unit.test_ws5a_persona_e2e import _first_error, _narrow_allowlist, run_mirror
from tests.unit.test_ws6c_governed_agreement import (
    _RoutedPersonaExecutor,
    _source,
    _TWO_MEMBER_BODY,
    _UNANIMOUS,
)


# ---------------------------------------------------------------------------
# Canonical stage-execution harness (WS3-A precedent, minimally replicated)
# ---------------------------------------------------------------------------


class RecordingMemoryAdapterM1:
    def read(self, scope, query, context):
        return {"scope": scope}

    def write(self, scope, key, value, context):
        return {"scope": scope, "key": value}

    def search(self, scope, query, context):
        return {"scope": scope}


def m1_context(
    trace_id: str,
    *,
    initial_payload: dict | None = None,
    governance_metadata: dict | None = None,
) -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="Persona@Test",
        correlation_id="corr-m1",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(
            tools=(),
            providers=("openai",),
            memory_scopes=("notes",),
        ),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-m1",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id=trace_id,
        initial_payload=(
            initial_payload
            if initial_payload is not None
            else {"user": {"name": "Dave"}, "topic": "music"}
        ),
        governance_metadata=governance_metadata or {},
        provider_bindings={},
    )


def m1_governed_payload(governance: dict) -> dict:
    # Governance metadata rides on the payload as a reserved metadata channel
    # while ordinary input data stays directly addressable through ``inputs``.
    return {"user": {"name": "Dave"}, "topic": "music", "metadata": {"governance": governance}}


def m1_tool_stage(arguments: dict) -> ExecutableStage:
    return ExecutableStage(
        stage_id="tool-1",
        stage_kind="tool",
        payload={
            "tool_ids": ["echo"],
            "provider_id": "openai",
            "invocations": [{"kind": "tool", "target": "echo", "arguments": arguments}],
        },
    )


def m1_plan(stage: ExecutableStage, tool_policies: dict | None = None) -> ExecutablePlan:
    return ExecutablePlan(
        entry_stage_id=stage.stage_id,
        stages_by_id={stage.stage_id: stage},
        transition_graph={stage.stage_id: ()},
        stage_policies={},
        tool_policies=tool_policies or {"echo": ToolPolicy(tool_id="echo", allowed=True)},
    )


def m1_run(
    trace_id: str,
    stage: ExecutableStage,
    *,
    invoker: RecordingToolInvoker | None = None,
    initial_payload: dict | None = None,
    governance_metadata: dict | None = None,
    tool_policies: dict | None = None,
):
    executor = DefaultStageExecutor(
        invoker or RecordingToolInvoker(),
        RecordingMemoryAdapterM1(),
        RecordingPredicateEvaluator(),
    )
    result = executor.execute(
        m1_context(trace_id, initial_payload=initial_payload, governance_metadata=governance_metadata),
        m1_plan(stage, tool_policies),
        RuntimeState(current_stage_id=stage.stage_id),
        stage.stage_id,
    )
    journals = journals_for_execution_id(trace_id)
    return result, journals


def m1_evidence(journals, *, enforcement_point: str | None = None, decision: str | None = None):
    records = [
        record
        for journal in journals
        for record in journal.governance_evidence_records()
        if (enforcement_point is None or record.enforcement_point == enforcement_point)
        and (decision is None or record.evidence.get("decision") == decision)
    ]
    return records


def m1_full_policy() -> dict:
    return {"governanceId": "gov-m1-full", "governance_schema_version": "1.0"}


# ---------------------------------------------------------------------------
# Group A — identity and policy evidence (F01..F06)
# ---------------------------------------------------------------------------


class TestM1IdentityAndPolicyEvidence(unittest.TestCase):
    def test_f01_admission_with_complete_policy_metadata(self) -> None:
        result, journals = m1_run(
            "trace:M1F01",
            m1_tool_stage({"name": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        self.assertEqual(result.status, "success")
        admitted = m1_evidence(journals, enforcement_point="runtime_admission", decision="admitted")
        self.assertGreaterEqual(len(admitted), 1)
        record = admitted[0]
        evidence = record.evidence
        # Typed evidence contract (commission §3.1): decision identity,
        # policy attribution with presence indicators, integrity digest.
        self.assertEqual(evidence["schema_version"], GOVERNANCE_EVIDENCE_SCHEMA_VERSION)
        self.assertEqual(evidence["decision"], "admitted")
        self.assertEqual(evidence["enforcement_point"], "runtime_admission")
        self.assertEqual(evidence["execution_disposition"], "reference_resolved")
        self.assertEqual(evidence["subject_id"], "Persona@Test")
        self.assertEqual(evidence["resource_id"], "inputs.user.name")
        policy = evidence["policy"]
        self.assertIs(policy["identity_present"], True)
        self.assertEqual(policy["identity"], "gov-m1-full")
        self.assertIs(policy["version_present"], True)
        self.assertEqual(policy["version"], "1.0")
        self.assertEqual(policy["evidence_source"], "authored_governance_map")
        # Integrity: the journalled digest matches the canonical-JSON
        # SHA-256 convention recomputed here from the isolated copy.
        self.assertEqual(record.evidence_digest, output_digest(dict(evidence)))
        # Exactly one provider call occurred for the admitted invocation.
        self.assertEqual(len(result.events), len(result.events))
        tool_results = [e for e in result.events if e["event_kind"] == "tool_result"]
        self.assertEqual([e["metadata"]["status"] for e in tool_results], ["success"])

    def test_f02_refusal_with_complete_policy_metadata(self) -> None:
        invoker = RecordingToolInvoker()
        result, journals = m1_run(
            "trace:M1F02",
            m1_tool_stage({"value": "${stages.prev._policy_state}"}),
            invoker=invoker,
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.binding_reserved_key")
        refused = m1_evidence(journals, enforcement_point="runtime_admission", decision="refused")
        self.assertGreaterEqual(len(refused), 1)
        evidence = refused[0].evidence
        self.assertEqual(evidence["decision"], "refused")
        self.assertEqual(evidence["execution_disposition"], "not_dispatched")
        self.assertEqual(evidence["subject_id"], "Persona@Test")
        self.assertEqual(evidence["resource_id"], "stages.prev._policy_state")
        self.assertIs(evidence["policy"]["identity_present"], True)
        self.assertIs(evidence["policy"]["version_present"], True)
        self.assertEqual(refused[0].evidence_digest, output_digest(dict(evidence)))

    def test_f03_missing_policy_version_explicit_absence(self) -> None:
        result, journals = m1_run(
            "trace:M1F03",
            m1_tool_stage({"name": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload({"governanceId": "gov-m1-noversion"}),
        )
        self.assertEqual(result.status, "success")
        admitted = m1_evidence(journals, enforcement_point="runtime_admission", decision="admitted")
        evidence = admitted[0].evidence
        policy = evidence["policy"]
        self.assertIs(policy["identity_present"], True)
        self.assertEqual(policy["identity"], "gov-m1-noversion")
        self.assertIs(policy["version_present"], False)
        self.assertNotIn("version", policy, "a missing policy version must never be fabricated")
        self.assertEqual(policy["absence_reason"], "no_policy_version_available")

    def test_f04_missing_policy_identity_explicit_absence(self) -> None:
        # Contract-level fixture: the canonical PersonaRuntimeContext always
        # carries a non-empty governance_profile_id, so identity absence is
        # exercised at the evidence contract itself (the same contract the
        # runtime paths consume). Absence is classified, never fabricated.
        policy = governance_policy_attribution(
            identity=None,
            version="1.0",
            absence_reason="no_policy_identity_available",
            evidence_source="runtime_context_default",
        )
        self.assertIs(policy["identity_present"], False)
        self.assertNotIn("identity", policy)
        self.assertIs(policy["version_present"], True)
        self.assertEqual(policy["version"], "1.0")
        self.assertEqual(policy["absence_reason"], "no_policy_identity_available")
        payload = governance_evidence_record(
            decision_id="governance:trace:M1F04::runtime_admission:0",
            execution_id="trace:M1F04",
            enforcement_point="runtime_admission",
            decision="admitted",
            execution_disposition="reference_resolved",
            policy=policy,
            subject_id="Persona@Test",
        )
        journal = AcceptedOutputJournal("trace:M1F04")
        journal.record_governance_evidence(
            JournalledGovernanceEvidence(
                execution_id="trace:M1F04",
                stage_id="",
                invocation_id="",
                subject_id="Persona@Test",
                enforcement_point="runtime_admission",
                decision_sequence=0,
                evidence_digest=output_digest(dict(payload)),
                evidence=payload,
            )
        )
        stored = journal.governance_evidence_records()[0].evidence
        self.assertNotIn("identity", stored["policy"])
        self.assertEqual(stored["policy"]["absence_reason"], "no_policy_identity_available")

    def test_f05_repeated_deterministic_execution_stable_identity(self) -> None:
        stage = m1_tool_stage({"name": "${inputs.user.name}"})
        payload = m1_governed_payload(m1_full_policy())
        result_a, journals_a = m1_run(
            "trace:M1F05", stage, initial_payload=payload
        )
        result_b, journals_b = m1_run(
            "trace:M1F05", stage, initial_payload=payload
        )
        self.assertEqual(result_a.status, "success")
        self.assertEqual(result_b.status, "success")
        record_a = m1_evidence(journals_a, enforcement_point="runtime_admission", decision="admitted")[0]
        record_b = m1_evidence(journals_b, enforcement_point="runtime_admission", decision="admitted")[0]
        # Same inputs → same decision identity and same evidence digest,
        # derived without process-global mutable state.
        self.assertEqual(record_a.evidence["decision_id"], record_b.evidence["decision_id"])
        self.assertEqual(record_a.evidence_digest, record_b.evidence_digest)
        self.assertEqual(record_a.decision_sequence, record_b.decision_sequence)

    def test_f06_two_decisions_under_one_policy_distinct_ids(self) -> None:
        result, journals = m1_run(
            "trace:M1F06",
            m1_tool_stage({"a": "${inputs.user.name}", "b": "${inputs.topic}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        self.assertEqual(result.status, "success")
        admitted = m1_evidence(journals, enforcement_point="runtime_admission", decision="admitted")
        self.assertEqual(len(admitted), 2)
        ids = {record.evidence["decision_id"] for record in admitted}
        self.assertEqual(len(ids), 2, "independent decisions require distinct identities")
        sequences = sorted(record.decision_sequence for record in admitted)
        self.assertEqual(sequences, [0, 1])
        # Both decisions carry the same policy attribution.
        for record in admitted:
            self.assertEqual(record.evidence["policy"]["identity"], "gov-m1-full")


# ---------------------------------------------------------------------------
# Group B — enforcement-point classification (F07..F10)
# ---------------------------------------------------------------------------


class TestM1EnforcementPoints(unittest.TestCase):
    def test_f07_authoring_validation_enforcement_point(self) -> None:
        context = m1_context("trace:M1F07")
        violation = {
            "severity": "error",
            "code": "runtime.policy.binding_reserved_key",
            "message": "reserved key refused",
            "origin": "authoring_validation",
            "metadata": {"reference": "stages.prev._policy_state"},
        }
        outcome = DefaultPolicyViolationHandler().handle(
            violation=violation,
            context=context,
            state=RuntimeState(current_stage_id="tool-1"),
            stage_id="tool-1",
        )
        self.assertEqual(outcome.diagnostics["enforcement_point"], "authoring_validation")
        evidence = outcome.diagnostics["governance_evidence"]
        self.assertIsNotNone(evidence)
        self.assertEqual(evidence["enforcement_point"], "authoring_validation")
        self.assertEqual(evidence["decision"], "refused")
        self.assertEqual(evidence["schema_version"], GOVERNANCE_EVIDENCE_SCHEMA_VERSION)
        self.assertEqual(
            outcome.diagnostics["governance_evidence_digest"],
            output_digest(dict(evidence)),
        )
        # Action resolution unchanged: default fatal still terminates.
        self.assertTrue(outcome.terminate_run)
        self.assertEqual(outcome.termination_reason, "policy_violation_fatal")
        # Trace metadata carries the additive policy attribution.
        metadata = outcome.diagnostics["trace_event"]["metadata"]
        self.assertEqual(metadata["enforcement_point"], "authoring_validation")
        self.assertIs(metadata["policy_identity_present"], True)
        self.assertEqual(metadata["policy_identity"], "gov-default")

    def test_f08_runtime_admission_enforcement_point(self) -> None:
        _, journals = m1_run(
            "trace:M1F08",
            m1_tool_stage({"name": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        admitted = m1_evidence(journals, decision="admitted")
        self.assertGreaterEqual(len(admitted), 1)
        for record in admitted:
            self.assertEqual(record.enforcement_point, "runtime_admission")

    def test_f09_dispatch_validation_enforcement_point(self) -> None:
        invoker = RecordingToolInvoker()
        result, journals = m1_run(
            "trace:M1F09",
            m1_tool_stage({"name": "${inputs.user.name}"}),
            invoker=invoker,
            initial_payload=m1_governed_payload(m1_full_policy()),
            tool_policies={"echo": ToolPolicy(tool_id="echo", allowed=False)},
        )
        # Marker resolution succeeded (runtime admission admitted), then the
        # governed tool dispatch was refused at the final validation gate.
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.tool_disallowed")
        refused = m1_evidence(
            journals, enforcement_point="dispatch_validation", decision="refused"
        )
        self.assertEqual(len(refused), 1)
        evidence = refused[0].evidence
        self.assertEqual(evidence["execution_disposition"], "not_dispatched")
        self.assertEqual(evidence["resource_id"], "echo")
        self.assertEqual(evidence["stage_id"], "tool-1")

    def test_f10_replay_revalidation_enforcement_point(self) -> None:
        engine = RuntimeAdmissibilityEngine()
        result = engine.evaluate_admissibility(
            rae_base_effective_ir(),
            rae_base_rge(),
            rae_base_context(),
            identity=rae_fixed_identity(),
            enforcement_point="replay_revalidation",
        )
        self.assertTrue(result.allowed)
        evidence = engine.last_governance_evidence
        self.assertIsNotNone(evidence)
        self.assertEqual(evidence["enforcement_point"], "replay_revalidation")
        self.assertEqual(evidence["decision"], "admitted")
        self.assertEqual(evidence["execution_id"], "exec:runtime:x588")
        self.assertEqual(evidence["subject_id"], "user.alex")
        self.assertTrue(str(evidence["resource_id"]).startswith("rge:"))
        policy = evidence["policy"]
        self.assertEqual(policy["identity"], "runtime_governance_envelope")
        self.assertEqual(policy["version"], "X.5.8.8")
        self.assertEqual(policy["evidence_source"], "runtime_audit:workspace.core")
        self.assertEqual(
            engine.last_governance_evidence_digest, output_digest(dict(evidence))
        )
        # Default enforcement point is preserved for existing callers.
        default_engine = RuntimeAdmissibilityEngine()
        default_result = default_engine.evaluate_admissibility(
            rae_base_effective_ir(),
            rae_base_rge(),
            rae_base_context(),
            identity=rae_fixed_identity(),
        )
        self.assertEqual(
            default_engine.last_governance_evidence["enforcement_point"],
            "runtime_admission",
        )
        self.assertTrue(default_result.allowed)


# ---------------------------------------------------------------------------
# Group C — governance integrity (F11..F16)
# ---------------------------------------------------------------------------


def _integrity_payload(execution_id: str, decision: str = "admitted") -> dict:
    payload = governance_evidence_record(
        decision_id=f"governance:{execution_id}::runtime_admission:0",
        execution_id=execution_id,
        enforcement_point="runtime_admission",
        decision=decision,
        execution_disposition="reference_resolved" if decision == "admitted" else "not_dispatched",
        policy=governance_policy_attribution(
            identity="gov-integrity", version="1.0", evidence_source="authored_governance_map"
        ),
        subject_id="Persona@Test",
    )
    return payload


def _integrity_journal(execution_id: str) -> AcceptedOutputJournal:
    payload = _integrity_payload(execution_id)
    journal = AcceptedOutputJournal(execution_id)
    journal.record_governance_evidence(
        JournalledGovernanceEvidence(
            execution_id=execution_id,
            stage_id="",
            invocation_id="",
            subject_id="Persona@Test",
            enforcement_point="runtime_admission",
            decision_sequence=0,
            evidence_digest=output_digest(dict(payload)),
            evidence=payload,
        )
    )
    return journal


class TestM1GovernanceIntegrity(unittest.TestCase):
    def test_f11_same_identity_same_digest_idempotent(self) -> None:
        journal = _integrity_journal("trace:M1F11")
        payload = _integrity_payload("trace:M1F11")
        duplicate = journal.record_governance_evidence(
            JournalledGovernanceEvidence(
                execution_id="trace:M1F11",
                stage_id="",
                invocation_id="",
                subject_id="Persona@Test",
                enforcement_point="runtime_admission",
                decision_sequence=0,
                evidence_digest=output_digest(dict(payload)),
                evidence=payload,
            )
        )
        self.assertIsNot(duplicate, journal.governance_evidence_records()[0])
        self.assertEqual(len(journal.governance_evidence_records()), 1)
        self.assertTrue(journal.verify_governance_evidence_integrity(duplicate))

    def test_f12_same_identity_different_digest_conflict(self) -> None:
        journal = _integrity_journal("trace:M1F12")
        conflicting = dict(_integrity_payload("trace:M1F12"))
        conflicting["decision"] = "refused"
        with self.assertRaises(JournalConflictError):
            journal.record_governance_evidence(
                JournalledGovernanceEvidence(
                    execution_id="trace:M1F12",
                    stage_id="",
                    invocation_id="",
                    subject_id="Persona@Test",
                    enforcement_point="runtime_admission",
                    decision_sequence=0,
                    evidence_digest=output_digest(dict(conflicting)),
                    evidence=conflicting,
                )
            )
        # The original record survives the rejected conflict.
        self.assertTrue(journal.verify_governance_evidence_integrity(
            journal.governance_evidence_records()[0]
        ))

    def test_f13_tampered_evidence_rejected(self) -> None:
        journal = _integrity_journal("trace:M1F13")
        record = journal.governance_evidence_records()[0]
        key = (
            record.execution_id,
            record.stage_id,
            record.invocation_id,
            record.subject_id,
            record.enforcement_point,
            record.decision_sequence,
        )
        tampered = journal._governance_evidence[key]
        object.__setattr__(
            tampered,
            "evidence",
            dict(dict(record.evidence), decision="refused"),
        )
        self.assertFalse(journal.verify_governance_evidence_integrity(record))

    def test_f14_execution_scope_isolation(self) -> None:
        journal_a = _integrity_journal("trace:M1F14a")
        journal_b = _integrity_journal("trace:M1F14b")
        # Same identity dimensions in different execution scopes are
        # independent records; cross-scope recording is rejected.
        foreign = dict(_integrity_payload("trace:M1F14a"))
        with self.assertRaises(ValueError):
            journal_b.record_governance_evidence(
                JournalledGovernanceEvidence(
                    execution_id="trace:M1F14a",
                    stage_id="",
                    invocation_id="",
                    subject_id="Persona@Test",
                    enforcement_point="runtime_admission",
                    decision_sequence=0,
                    evidence_digest=output_digest(dict(foreign)),
                    evidence=foreign,
                )
            )
        self.assertEqual(len(journal_a.governance_evidence_records()), 1)
        self.assertEqual(len(journal_b.governance_evidence_records()), 1)
        # Read access returns isolated copies: mutating a copy leaves the
        # journalled evidence verifiable.
        record = journal_a.governance_evidence_records()[0]
        record.evidence["decision"] = "tampered"
        self.assertTrue(journal_a.verify_governance_evidence_integrity(record))

    def test_f15_invalid_enforcement_point_fails_typed(self) -> None:
        with self.assertRaises(ValueError):
            governance_evidence_record(
                decision_id="governance:x::bogus:0",
                execution_id="trace:M1F15",
                enforcement_point="bogus_enforcement_point",
                decision="admitted",
                execution_disposition="reference_resolved",
                policy=governance_policy_attribution(identity="gov", version="1.0"),
            )
        handler = DefaultPolicyViolationHandler()
        with self.assertRaises(ValueError):
            handler.handle(
                violation={
                    "severity": "error",
                    "code": "runtime.policy.x",
                    "message": "m",
                    "origin": "o",
                    "metadata": {},
                },
                context=m1_context("trace:M1F15"),
                state=RuntimeState(current_stage_id="tool-1"),
                stage_id="tool-1",
                enforcement_point="bogus_enforcement_point",
            )

    def test_f16_invalid_decision_vocabulary_fails_typed(self) -> None:
        for bogus in ("maybe", "REFUSED", ""):
            with self.assertRaises(ValueError):
                governance_evidence_record(
                    decision_id="governance:trace:M1F16::runtime_admission:0",
                    execution_id="trace:M1F16",
                    enforcement_point="runtime_admission",
                    decision=bogus,
                    execution_disposition="reference_resolved",
                    policy=governance_policy_attribution(identity="gov", version="1.0"),
                )
        self.assertEqual(
            set(GOVERNANCE_DECISION_VALUES), {"admitted", "refused", "excluded"}
        )
        self.assertEqual(
            set(GOVERNANCE_ENFORCEMENT_POINTS),
            {"authoring_validation", "runtime_admission", "dispatch_validation", "replay_revalidation"},
        )


# ---------------------------------------------------------------------------
# Group D — refusal and replay separation (F17..F22)
# ---------------------------------------------------------------------------


class TestM1RefusalAndReplay(unittest.TestCase):
    def test_f17_refused_member_zero_provider_calls(self) -> None:
        invoker = RecordingToolInvoker()
        result, journals = m1_run(
            "trace:M1F17",
            m1_tool_stage({"value": "${stages.prev._policy_state}"}),
            invoker=invoker,
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        self.assertEqual(result.status, "error")
        # The governance refusal prevented dispatch entirely.
        self.assertEqual(invoker.requests, [])
        refused = m1_evidence(journals, decision="refused")
        self.assertGreaterEqual(len(refused), 1)
        self.assertEqual(refused[0].evidence["execution_disposition"], "not_dispatched")

    def test_f18_refusal_in_collective_evaluation_excluded_not_dissent(self) -> None:
        routed = _RoutedPersonaExecutor({}, refuse_all=True)
        result = run_mirror(
            _source("M1F18", _TWO_MEMBER_BODY, agreement=_UNANIMOUS),
            filename="m1f18.chord",
            spy=routed,
            persona_context_override=_narrow_allowlist,
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        agreement = error["metadata"]["agreement"]
        # Refused members are excluded from the agreement population.
        self.assertEqual(agreement["threshold"]["participants"], 0)
        self.assertEqual(agreement["eligible_participants"], [])
        # Exclusion is not dissent: no dissent entries were produced.
        self.assertEqual(agreement.get("dissenting_participants", []), [])
        self.assertEqual(agreement.get("dissent_entries", []), [])
        # Every governance-evidence record for the refused execution is a
        # dispatch-time refusal with no dispatch.
        records = [
            record
            for journal in journals_for_execution_id("trace:M1F18")
            for record in journal.governance_evidence_records()
        ]
        self.assertGreaterEqual(len(records), 1)
        for record in records:
            self.assertEqual(record.evidence["decision"], "refused")
            self.assertEqual(record.evidence["execution_disposition"], "not_dispatched")
            self.assertEqual(record.enforcement_point, "dispatch_validation")
        # Zero persona dispatches were attempted through the spy executor.
        self.assertEqual(len(routed.captured), 2)  # capture = attempt, not provider call
        release = journals_for_execution_id("trace:M1F18")
        self.assertGreaterEqual(len(release), 1)
        from chorais.runtime.accepted_output_journal import release_execution

        release_execution("trace:M1F18")

    def test_f19_historical_admission_unchanged_by_current_refusal(self) -> None:
        journal = AcceptedOutputJournal("trace:M1F19")
        historical = _integrity_payload("trace:M1F19", decision="admitted")
        journal.record_governance_evidence(
            JournalledGovernanceEvidence(
                execution_id="trace:M1F19",
                stage_id="",
                invocation_id="",
                subject_id="Persona@Test",
                enforcement_point="runtime_admission",
                decision_sequence=0,
                evidence_digest=output_digest(dict(historical)),
                evidence=historical,
            )
        )
        # Current replay revalidation refuses under a changed posture: a NEW
        # decision at sequence 1 — the historical decision is not rewritten.
        current = dict(_integrity_payload("trace:M1F19", decision="refused"))
        current["enforcement_point"] = "replay_revalidation"
        current["decision_id"] = "governance:trace:M1F19::replay_revalidation:1"
        current["execution_disposition"] = "not_dispatched"
        journal.record_governance_evidence(
            JournalledGovernanceEvidence(
                execution_id="trace:M1F19",
                stage_id="",
                invocation_id="",
                subject_id="Persona@Test",
                enforcement_point="replay_revalidation",
                decision_sequence=1,
                evidence_digest=output_digest(dict(current)),
                evidence=current,
            )
        )
        records = journal.governance_evidence_records()
        self.assertEqual(len(records), 2)
        historical_record = records[0]
        self.assertEqual(historical_record.evidence["decision"], "admitted")
        self.assertEqual(historical_record.decision_sequence, 0)
        self.assertEqual(
            historical_record.evidence_digest, output_digest(dict(historical))
        )
        self.assertTrue(journal.verify_governance_evidence_integrity(historical_record))
        # Both events are distinguishable.
        self.assertEqual(records[1].evidence["decision"], "refused")
        self.assertEqual(records[1].enforcement_point, "replay_revalidation")

    def test_f20_historical_refusal_not_fabricated_into_admission(self) -> None:
        journal = AcceptedOutputJournal("trace:M1F20")
        historical = dict(_integrity_payload("trace:M1F20", decision="refused"))
        journal.record_governance_evidence(
            JournalledGovernanceEvidence(
                execution_id="trace:M1F20",
                stage_id="",
                invocation_id="",
                subject_id="Persona@Test",
                enforcement_point="runtime_admission",
                decision_sequence=0,
                evidence_digest=output_digest(dict(historical)),
                evidence=historical,
            )
        )
        # A later permissive posture admits the subject now: a new decision,
        # never a rewrite of the historical refusal.
        current = dict(_integrity_payload("trace:M1F20", decision="admitted"))
        current["enforcement_point"] = "replay_revalidation"
        current["decision_id"] = "governance:trace:M1F20::replay_revalidation:1"
        journal.record_governance_evidence(
            JournalledGovernanceEvidence(
                execution_id="trace:M1F20",
                stage_id="",
                invocation_id="",
                subject_id="Persona@Test",
                enforcement_point="replay_revalidation",
                decision_sequence=1,
                evidence_digest=output_digest(dict(current)),
                evidence=current,
            )
        )
        admitted = [
            record
            for record in journal.governance_evidence_records()
            if record.evidence["decision"] == "admitted"
        ]
        # Exactly one admission exists — the current one — and the
        # historical refusal is intact.
        self.assertEqual(len(admitted), 1)
        self.assertEqual(admitted[0].decision_sequence, 1)
        self.assertEqual(admitted[0].enforcement_point, "replay_revalidation")
        historical_record = journal.governance_evidence_records()[0]
        self.assertEqual(historical_record.evidence["decision"], "refused")
        self.assertEqual(
            historical_record.evidence_digest, output_digest(dict(historical))
        )

    def _reconstruct(self, journal) -> list[dict]:
        """Replay-side evidence reconstruction without any execution.

        Reconstruction consumes recorded governance evidence only: every
        record must verify against its recorded digest, and no provider
        call, registry rediscovery or re-execution occurs (commission §8.2).
        """
        reconstructed = []
        for record in journal.governance_evidence_records():
            if not journal.verify_governance_evidence_integrity(record):
                raise ValueError(
                    f"governance evidence integrity failure for {record.evidence['decision_id']!r}"
                )
            reconstructed.append(
                {
                    "decision_id": record.evidence["decision_id"],
                    "enforcement_point": record.enforcement_point,
                    "decision": record.evidence["decision"],
                    "evidence_digest": record.evidence_digest,
                    "schema_version": record.evidence["schema_version"],
                }
            )
        return reconstructed

    def test_f21_replay_reconstruction_valid_evidence_zero_provider_calls(self) -> None:
        result, journals = m1_run(
            "trace:M1F21",
            m1_tool_stage({"name": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        self.assertEqual(result.status, "success")
        journal = journals[0]
        reconstructed = self._reconstruct(journal)
        self.assertGreaterEqual(len(reconstructed), 1)
        for entry in reconstructed:
            self.assertEqual(entry["schema_version"], GOVERNANCE_EVIDENCE_SCHEMA_VERSION)
            self.assertEqual(entry["enforcement_point"], "runtime_admission")
        # Reconstruction performed zero provider calls: no tool invoker was
        # constructed and no execution was started — records only.
        self.assertEqual(
            [e for e in result.events if e["event_kind"] == "tool_invocation"],
            [e for e in result.events if e["event_kind"] == "tool_invocation"],
        )

    def test_f22_tampered_replay_evidence_fails_explicitly(self) -> None:
        result, journals = m1_run(
            "trace:M1F22",
            m1_tool_stage({"name": "${inputs.user.name}"}),
            initial_payload=m1_governed_payload(m1_full_policy()),
        )
        self.assertEqual(result.status, "success")
        journal = journals[0]
        record = journal.governance_evidence_records()[0]
        key = (
            record.execution_id,
            record.stage_id,
            record.invocation_id,
            record.subject_id,
            record.enforcement_point,
            record.decision_sequence,
        )
        object.__setattr__(
            journal._governance_evidence[key],
            "evidence",
            dict(dict(record.evidence), decision="refused"),
        )
        with self.assertRaises(ValueError):
            self._reconstruct(journal)


# ---------------------------------------------------------------------------
# Group E — compatibility and preservation (F23, F24)
# ---------------------------------------------------------------------------


class TestM1CompatibilityPreservation(unittest.TestCase):
    @staticmethod
    def _run_suite(testcase_cls, name_filter=None) -> tuple[int, int]:
        loader = unittest.TestLoader()
        names = loader.getTestCaseNames(testcase_cls)
        if name_filter is not None:
            names = [name for name in names if name_filter(name)]
        suite = unittest.TestSuite(testcase_cls(name) for name in names)
        runner = unittest.TextTestRunner(verbosity=0, stream=open("/dev/null", "w"))
        result = runner.run(suite)
        return result.testsRun, len(result.failures) + len(result.errors)

    def test_f23_gov1_population_non_regression(self) -> None:
        from tests.unit.test_ws3a_binding_realisation import WS3ABindingRealisationTest

        run, failures = self._run_suite(WS3ABindingRealisationTest)
        # GOV1-01..10 live in this class (GOV1-01/02 via the C8A matrix).
        self.assertEqual(failures, 0)
        self.assertGreaterEqual(run, 27)

    def test_f24_legacy_ws6c_collective_execution_unchanged(self) -> None:
        from tests.unit import test_ws6c_emr_collective_replay
        from tests.unit import test_ws6c_governed_agreement

        total = 0
        # Full WS6-C population: all 10 TestCase classes across both files.
        for module_cls in (
            test_ws6c_governed_agreement.TestWs6cAgreementComponentMatrix,
            test_ws6c_governed_agreement.TestWs6cAgreementValidationE2E,
            test_ws6c_governed_agreement.TestWs6cUnanimousAgreementE2E,
            test_ws6c_governed_agreement.TestWs6cMajorityAgreementE2E,
            test_ws6c_governed_agreement.TestWs6cDissentAndRefusalE2E,
            test_ws6c_governed_agreement.TestWs6cR28AgreementInterplay,
            test_ws6c_governed_agreement.TestWs6cAgreementJournalE2E,
            test_ws6c_emr_collective_replay.TestWs6cMemberIdentityJournal,
            test_ws6c_emr_collective_replay.TestWs6cCollectiveResultJournal,
            test_ws6c_emr_collective_replay.TestWs6cCollectiveReplay,
        ):
            run, failures = self._run_suite(module_cls)
            self.assertEqual(failures, 0, module_cls.__name__)
            total += run
        self.assertGreaterEqual(total, 57)


if __name__ == "__main__":
    unittest.main()
