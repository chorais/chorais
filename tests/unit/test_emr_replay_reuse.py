"""EMR-II-A same-process journal-backed replay conformance (EMJ-R01..R12,
E2E-J1..J6).

Governing instruments:

- AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-OPENING-ACCEPTANCE-01
- AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-READ-SIDE-REPLAY-IMPLEMENTATION-01
- AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-A-IMPLEMENTATION-CONTINUATION-01

Scope: read-side replay consumption of accepted EMR-I journal outputs via
explicit carriage (R-A). S-1 same-process only; no durable replay across
process restarts (S-2 reserved); ADR-0113 C-1..C-4 binding; ADR-0162
recovery excluded.

E2E-J1..J4 exercise Chord-authored persona execution through the canonical
runtime (``run_chord`` pipeline mirror) which writes an actual EMR-I record
before replay; component tests exercise the replay contract directly.
"""

from __future__ import annotations

import json
import unittest
from dataclasses import replace

from tests.runtime_validation.fixtures.runtime_governance_x588 import (
    base_effective_ir,
    base_rge,
)
from tests.unit.test_ws5a_persona_e2e import (
    _spy_for,
    run_mirror,
)

from chorais.runtime.accepted_output_journal import (
    AcceptedOutputJournal,
    _identity_tuple,
    build_accepted_output_record,
    journals_for_execution_id,
    release_execution,
)
from chorais.runtime.replay_contract import (
    AcceptedOutputCarriage,
    AcceptedOutputSelection,
    CanonicalTimestamp,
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
    ProviderSimulationEvent,
    ProviderSimulationPlan,
    ProvenanceBundle,
    ReplayContext,
    ReplayFailureType,
    ReplayMismatchDomain,
    ReplaySimulationPlan,
    RestartEventChain,
    RetrySchedule,
    BackoffSchedule,
    CeilingStateSnapshot,
    ScenaOutcome,
    ScenaStateSnapshot,
)
from chorais.runtime.replay_harness import (
    DEFAULT_REPLAY_ARTIFACT_REGISTRY,
    replay_scena,
)


# ---------------------------------------------------------------------------
# Chord-authored persona source (EMR-I write-side template, replicated)
# ---------------------------------------------------------------------------

_SRC_STRUCTURED = """
persona > cognition Analyst@1.0.0 {
  description: "EMR-I journal conformance persona."
  reasoning_modality: "analytical"
}

persona > config Analyst@1.0.0 {
  io_schema {
    outputs {
      fields {
        summary: "string"
        count: "int"
        tags: "list"
        meta: "object"
      }
    }
  }
}

scena > EmrScenaId@1.0.0 {
  providers {
    mock-llm: {
      provider_id: "mock-llm"
      model: "mock-model"
    }
  }
  stage Invoke : persona {
    Analyst(question: "hi")
    goto End
  }
  stage End {
  }
  outputs {
    result: "${stages.Invoke.structured.content.summary}"
  }
  run {
    chorus: PatternChorus@1.0.0
  }
}

chorus > PatternChorus@1.0.0 {}
"""

_STRUCTURED_OUTPUT = {
    "summary": "conformed",
    "count": 3,
    "tags": ["a", "b"],
    "meta": {"flag": True, "nothing": None, "nested": [1, {"deep": 2.5}]},
}

_STRUCTURED_PLAN = {"rules": {}, "type_tokens": {"summary": "string"}}


def _source(scena_id: str) -> str:
    return _SRC_STRUCTURED.replace("EmrScenaId@1.0.0", f"{scena_id}@1.0.0")


# ---------------------------------------------------------------------------
# Component replay fixtures (no restart, no lowering, no stasis windows so
# the journal-mode reuse path derives a SUCCESS outcome)
# ---------------------------------------------------------------------------


def _context(*, ownership_reason="ownership_transfer", execution_reason="ownership_transfer"):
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
                reason=ownership_reason,
            )
        ],
        execution_identity_events=[
            ExecutionIdentityEvent(
                at=CanonicalTimestamp("2026-01-01T00:00:01Z"),
                identity=IdentityRef(id="svc.runtime.ops", type="service"),
                scope="scena",
                reason=execution_reason,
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
            restart_count=0,
            lowered=False,
            permission_drift_detected=False,
        ),
        simulation_plan=ReplaySimulationPlan(
            retry_schedule=RetrySchedule(attempts=1, pattern="fixed", intervals_ms=[200]),
            backoff_schedule=BackoffSchedule(pattern="fixed", intervals_ms=[200]),
            stasis_windows=[],
            provider_simulation=ProviderSimulationPlan(
                events=[ProviderSimulationEvent(at_attempt=1, outcome="success", details="ok")]
            ),
        ),
    )


def _retry_context():
    """Context whose outcome-only plan exercises a transient failure first
    (used to distinguish simulation mode from journal mode, EMJ-R11)."""
    return replace(
        _context(),
        simulation_plan=ReplaySimulationPlan(
            retry_schedule=RetrySchedule(attempts=2, pattern="fixed", intervals_ms=[200, 200]),
            backoff_schedule=BackoffSchedule(pattern="fixed", intervals_ms=[200, 200]),
            stasis_windows=[],
            provider_simulation=ProviderSimulationPlan(
                events=[
                    ProviderSimulationEvent(at_attempt=1, outcome="transient_failure", details="timeout"),
                    ProviderSimulationEvent(at_attempt=2, outcome="success", details="ok"),
                ]
            ),
        ),
    )


def _governance_chain_allow() -> GovernanceDecisionChain:
    return GovernanceDecisionChain(
        decisions=[
            GovernanceDecision(
                at=CanonicalTimestamp(f"2026-01-01T00:00:{10 + index:02d}Z"),
                stage=stage,
                decision="allow",
                reason="stage_passed",
                diagnostics=[],
            )
            for index, stage in enumerate(
                ("admissibility_step_1", "admissibility_step_2", "ceiling_eval", "provider_capability")
            )
        ]
    )


def _baseline_provenance(*, final_outcome=ScenaOutcome.SUCCESS) -> ProvenanceBundle:
    context = _context()
    return ProvenanceBundle(
        identity_chain=context.identity_chain,
        governance_chain=_governance_chain_allow(),
        operational_chain=OperationalEventChain(
            events=[
                OperationalEvent(
                    at=CanonicalTimestamp("2026-01-01T00:00:20Z"),
                    kind="dispatch",
                    details="stage=Invoke",
                ),
            ]
        ),
        restart_chain=RestartEventChain(events=[]),
        lowering_chain=LoweringEventChain(events=[]),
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
        final_outcome=final_outcome,
    )


def _component_journal() -> tuple[AcceptedOutputJournal, AcceptedOutputRecord]:
    """Execution-scoped journal with one accepted structured output.

    The journal is constructed directly (not through the execution registry),
    so no ``release_execution`` teardown is required for it.
    """
    journal = AcceptedOutputJournal("trace:ComponentExec")
    value = dict(_STRUCTURED_OUTPUT)
    record = journal.record(
        build_accepted_output_record(
            execution_id="trace:ComponentExec",
            stage_id="stage_Invoke",
            invocation_index=0,
            persona_name="Analyst",
            persona_version="1.0.0",
            arguments={"question": "hi"},
            schema_plan=_STRUCTURED_PLAN,
            value=value,
            materialisation="structured",
            provider="mock-llm",
            model=None,  # EMR-I qualification Q2: attribution is None where
            # the authored execution pathway supplies no model identity.
            governance="ungoverned",
            governance_schema_version=None,
        )
    )
    return journal, record


def _carriage(journal: AcceptedOutputJournal, record: AcceptedOutputRecord) -> AcceptedOutputCarriage:
    """Carriage whose selection mirrors the record's identity dimensions."""
    return AcceptedOutputCarriage(
        journal=journal,
        selection=AcceptedOutputSelection(
            stage_id=record.stage_id,
            invocation_index=record.invocation_index,
            persona_name=record.persona_name,
            persona_version=record.persona_version,
            input_hash=record.input_hash,
            schema_identity=record.schema_identity,
        ),
    )


def _diagnostic_codes(result) -> list[str]:
    return [diag.code for diag in result.diagnostics]


def _reuse_payload(result) -> dict | None:
    """Parse the reuse-evidence payload from the reuse diagnostic."""
    for diag in result.diagnostics:
        if diag.code != "replay.journal.accepted_output_reuse":
            continue
        details = diag.details.get("details")
        assert isinstance(details, str), type(details)
        return json.loads(details)
    return None


# ---------------------------------------------------------------------------
# EMJ-R01..R12 component conformance
# ---------------------------------------------------------------------------


class EMRReplayReuseConformance(unittest.TestCase):
    """Same-process journal-backed replay through the replay contract."""

    def setUp(self) -> None:
        self.journal, self.record = _component_journal()
        self.carriage = _carriage(self.journal, self.record)

    def _replay(self, *, context=None, provenance=None, carriage="default"):
        return replay_scena(
            context if context is not None else _context(),
            provenance if provenance is not None else _baseline_provenance(),
            accepted_output_carriage=self.carriage if carriage == "default" else carriage,
        )

    def test_emj_r01_accepted_record_retrieved_by_identity(self) -> None:
        result, _, _ = self._replay()
        payload = _reuse_payload(result)
        self.assertIsNotNone(payload, "reuse diagnostic must be present")
        identity = payload["identity"]
        self.assertEqual(identity["execution_id"], "trace:ComponentExec")
        self.assertEqual(identity["stage_id"], "stage_Invoke")
        self.assertEqual(identity["invocation_index"], 0)
        self.assertEqual(identity["persona_name"], "Analyst")
        self.assertEqual(identity["persona_version"], "1.0.0")
        self.assertEqual(identity["input_hash"], self.record.input_hash)
        self.assertEqual(identity["schema_identity"], self.record.schema_identity)

    def test_emj_r02_typed_output_reused(self) -> None:
        result, _, _ = self._replay()
        payload = _reuse_payload(result)
        # The reused value's type skeleton is evidenced without leaking the
        # payload values into governance diagnostics.
        self.assertEqual(
            payload["integrity"]["value_type_tokens"],
            {
                "summary": "string",
                "count": "int",
                "tags": ["string", "string"],
                "meta": {"flag": "bool", "nothing": None, "nested": ["int", {"deep": "float"}]},
            },
        )
        # The journal still hands out the original typed value, isolated.
        stored = self.journal.records()[0].value
        self.assertEqual(stored, _STRUCTURED_OUTPUT)
        stored["summary"] = "mutated"
        self.assertEqual(self.journal.records()[0].value["summary"], "conformed")

    def test_emj_r03_provider_not_reinvoked(self) -> None:
        original = _baseline_provenance()
        result, replay_provenance, _ = self._replay(provenance=original)
        codes = _diagnostic_codes(result)
        self.assertFalse(
            [code for code in codes if code.startswith("provider.simulated.")],
            "journal-backed replay must not run the provider simulation",
        )
        self.assertEqual(
            [event.reason for event in replay_provenance.provider_chain.events],
            [event.reason for event in original.provider_chain.events],
            "provider chain must remain the ORIGINAL events (nothing invoked)",
        )

    def test_emj_r04_missing_record_fails_explicitly(self) -> None:
        empty_journal = AcceptedOutputJournal("trace:OtherExecution")
        result, _, report = self._replay(carriage=_carriage(empty_journal, self.record))
        self.assertEqual(result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn("replay.journal.missing_record", _diagnostic_codes(result))
        self.assertEqual(result.trace_overlay.admissibility_decision, True)
        mismatch = report.mismatches[0]
        self.assertEqual(mismatch.domain, ReplayMismatchDomain.OUTCOME)
        self.assertEqual(
            mismatch.replay_value["failure_type"],
            ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
        )

    def test_emj_r05_corrupted_record_fails_explicitly(self) -> None:
        # Test-side corruption injection: swap the stored value without
        # touching its recorded digest (mirrors storage-level tampering).
        key = _identity_tuple(self.record)
        self.journal._records[key] = replace(self.record, value={"tampered": True})
        result, _, report = self._replay()
        self.assertEqual(result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn("replay.journal.integrity_mismatch", _diagnostic_codes(result))
        self.assertIsNone(_reuse_payload(result), "corrupted record must never be reused")
        self.assertEqual(report.mismatches[0].replay_value["code"], "replay.journal.integrity_mismatch")

    def test_emj_r06_schema_mismatch_fails_explicitly(self) -> None:
        selection = replace(self.carriage.selection, schema_identity=None)
        result, _, report = self._replay(
            carriage=AcceptedOutputCarriage(journal=self.journal, selection=selection)
        )
        self.assertEqual(result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn("replay.journal.schema_mismatch", _diagnostic_codes(result))
        self.assertEqual(report.mismatches[0].replay_value["code"], "replay.journal.schema_mismatch")

    def test_emj_r07_execution_plan_mismatch_fails_explicitly(self) -> None:
        selection = replace(self.carriage.selection, input_hash="deadbeef" * 8)
        result, _, report = self._replay(
            carriage=AcceptedOutputCarriage(journal=self.journal, selection=selection)
        )
        self.assertEqual(result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn("replay.journal.execution_plan_mismatch", _diagnostic_codes(result))
        self.assertEqual(report.mismatches[0].replay_value["code"], "replay.journal.execution_plan_mismatch")

    def test_emj_r08_governance_revalidation_refuses_reuse(self) -> None:
        # Identity drift (owner_inactive / identity_invalid reasons) makes the
        # CURRENT governance evaluation refuse the replay; the accepted output
        # is NOT consumed and NOT published (ADR-0113 C-4).
        result, _, report = self._replay(
            context=_context(ownership_reason="owner_inactive", execution_reason="identity_invalid")
        )
        codes = _diagnostic_codes(result)
        self.assertIn("replay.journal.governance_refused", codes)
        self.assertNotIn("replay.journal.accepted_output_reuse", codes)
        self.assertEqual(result.final_outcome, ScenaOutcome.FAILED)
        self.assertEqual(result.trace_overlay.admissibility_decision, False)
        mismatch = report.mismatches[0]
        self.assertEqual(mismatch.domain, ReplayMismatchDomain.GOVERNANCE_DECISION)
        self.assertEqual(mismatch.replay_value["failure_type"], ReplayFailureType.JOURNAL_REUSE_FAILURE.value)

    def test_emj_r09_original_provenance_preserved(self) -> None:
        result, _, _ = self._replay()
        payload = _reuse_payload(result)
        provenance = payload["provenance"]
        self.assertEqual(provenance["provider"], "mock-llm")
        self.assertIsNone(provenance["model"])  # accepted Q2 qualification
        self.assertEqual(provenance["governance"], "ungoverned")
        self.assertIsNone(provenance["governance_schema_version"])
        self.assertEqual(provenance["acceptance"], "accepted")
        self.assertEqual(payload["integrity"]["output_digest"], self.record.output_digest)
        self.assertEqual(payload["integrity"]["materialisation"], "structured")

    def test_emj_r10_reuse_event_attributable(self) -> None:
        original = _baseline_provenance()
        result, replay_provenance, _ = self._replay(provenance=original)
        payload = _reuse_payload(result)
        self.assertTrue(payload["flags"]["reuse"])
        self.assertTrue(payload["flags"]["governance_revalidated"])
        self.assertFalse(payload["flags"]["provider_reinvocation"])
        reuse_events = [
            event
            for event in replay_provenance.operational_chain.events
            if event.kind == "accepted_output_reuse"
        ]
        self.assertEqual(len(reuse_events), 1)
        self.assertEqual(json.loads(reuse_events[0].details)["identity"]["input_hash"], self.record.input_hash)

    def test_emj_r11_existing_simulation_distinguished(self) -> None:
        context = _retry_context()
        original = replace(_baseline_provenance(), final_outcome=ScenaOutcome.STASIS)
        # WITHOUT carriage: outcome-only simulation runs the provider plan.
        sim_result, sim_provenance, _ = self._replay(
            context=context, provenance=original, carriage=None
        )
        sim_codes = _diagnostic_codes(sim_result)
        self.assertIn("provider.simulated.transient_failure", sim_codes)
        self.assertFalse([code for code in sim_codes if code.startswith("replay.journal.")])
        self.assertFalse(
            [event for event in sim_provenance.operational_chain.events if event.kind == "accepted_output_reuse"]
        )
        # WITH carriage: journal mode; no provider simulation diagnostics.
        journal_result, journal_provenance, _ = self._replay(context=context, provenance=original)
        journal_codes = _diagnostic_codes(journal_result)
        self.assertFalse([code for code in journal_codes if code.startswith("provider.simulated.")])
        self.assertIn("replay.journal.accepted_output_reuse", journal_codes)
        self.assertTrue(
            [
                event
                for event in journal_provenance.operational_chain.events
                if event.kind == "accepted_output_reuse"
            ]
        )

    def test_emj_r12_existing_replay_regression_preserved(self) -> None:
        # Without carriage the historical outcome-only behaviour is unchanged
        # for a consistent baseline: equivalent replay, SUCCESS outcome.
        context = _context()
        original = _baseline_provenance()
        result, replay_provenance, report = self._replay(context=context, provenance=original, carriage=None)
        self.assertEqual(result.final_outcome, ScenaOutcome.SUCCESS)
        self.assertEqual(replay_provenance.final_outcome, ScenaOutcome.SUCCESS)
        self.assertTrue(report.equivalent, [m.description for m in report.mismatches])


# ---------------------------------------------------------------------------
# E2E-J1..J6: Chord-authored execution writing an actual EMR-I record
# ---------------------------------------------------------------------------


class _JournalCleanupMixin:
    """Release every execution journal created by a test (EMJ-S07 contract)."""

    def setUp(self) -> None:
        super().setUp()
        self._scena_ids: list[str] = []

    def run_scena(self, scena_id: str, **kwargs):
        self._scena_ids.append(scena_id)
        return run_mirror(_source(scena_id), filename=f"{scena_id.lower()}.chord", **kwargs)

    def journal_for(self, scena_id: str) -> AcceptedOutputJournal:
        journals = journals_for_execution_id(f"trace:{scena_id}")
        self.assertEqual(
            len(journals), 1, f"expected exactly one journal for trace:{scena_id}"
        )
        return journals[0]

    def tearDown(self) -> None:
        for scena_id in self._scena_ids:
            release_execution(f"trace:{scena_id}")
        self._scena_ids.clear()
        super().tearDown()


class EMRReplayReuseEndToEnd(_JournalCleanupMixin, unittest.TestCase):
    """Chord-authored persona execution through the canonical runtime,
    journalled at the EMR-I acceptance boundary, then reused via the
    EMR-II-A carriage during authorised same-process replay."""

    def _e2e_replay(self, journal, record, *, carriage=True):
        selected = _carriage(journal, record) if carriage else None
        return replay_scena(
            _context(),
            _baseline_provenance(),
            accepted_output_carriage=selected,
        )

    def test_e2e_j1_j2_accepted_structured_output_reused(self) -> None:
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        result = self.run_scena("EmrJ1", spy=spy)
        self.assertTrue(result.canonical_errors == [] or not result.canonical_errors)
        journal = self.journal_for("EmrJ1")
        records = journal.records()
        self.assertEqual(len(records), 1, "the successful persona execution must journal exactly one record")
        record = records[0]
        self.assertEqual(record.execution_id, "trace:EmrJ1")
        self.assertEqual(record.stage_id, "stage_Invoke")
        self.assertEqual(record.invocation_index, 0)
        self.assertEqual(record.persona_name, "Analyst")
        self.assertEqual(record.persona_version, "1.0.0")
        # E2E-J2: the authored structured output is preserved with its types.
        self.assertEqual(record.value, _STRUCTURED_OUTPUT)

        replay_result, replay_provenance, _ = self._e2e_replay(journal, record)
        payload = _reuse_payload(replay_result)
        self.assertIsNotNone(payload, "journal-backed replay must emit the reuse diagnostic")
        self.assertEqual(payload["identity"]["execution_id"], "trace:EmrJ1")
        self.assertEqual(payload["identity"]["persona_name"], "Analyst")
        self.assertEqual(payload["identity"]["schema_identity"], record.schema_identity)
        self.assertEqual(
            payload["integrity"]["value_type_tokens"],
            {
                "summary": "string",
                "count": "int",
                "tags": ["string", "string"],
                "meta": {"flag": "bool", "nothing": None, "nested": ["int", {"deep": "float"}]},
            },
        )
        reuse_events = [
            event
            for event in replay_provenance.operational_chain.events
            if event.kind == "accepted_output_reuse"
        ]
        self.assertEqual(len(reuse_events), 1)
        self.assertFalse(
            [diag.code for diag in replay_result.diagnostics if diag.code.startswith("provider.simulated.")]
        )

    def test_e2e_j3_missing_record_rejected(self) -> None:
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        self.run_scena("EmrJ3", spy=spy)
        journal = self.journal_for("EmrJ3")
        record = journal.records()[0]
        empty = AcceptedOutputJournal("trace:EmrJ3EmptyScope")
        replay_result, _, report = self._e2e_replay(empty, record)
        self.assertEqual(replay_result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn("replay.journal.missing_record", _diagnostic_codes(replay_result))
        self.assertEqual(report.mismatches[0].replay_value["failure_type"], ReplayFailureType.JOURNAL_REUSE_FAILURE.value)

    def test_e2e_j4_corrupted_record_rejected(self) -> None:
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        self.run_scena("EmrJ4", spy=spy)
        journal = self.journal_for("EmrJ4")
        record = journal.records()[0]
        key = _identity_tuple(record)
        journal._records[key] = replace(record, value={"tampered": True})
        replay_result, _, _ = self._e2e_replay(journal, record)
        self.assertEqual(replay_result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn("replay.journal.integrity_mismatch", _diagnostic_codes(replay_result))
        self.assertIsNone(_reuse_payload(replay_result))

    def test_e2e_j5_changed_governance_refuses_reuse(self) -> None:
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        self.run_scena("EmrJ5", spy=spy)
        journal = self.journal_for("EmrJ5")
        record = journal.records()[0]
        # Current governance refuses (identity drift); the accepted output is
        # not consumed and not published.
        replay_result, _, report = replay_scena(
            _context(ownership_reason="owner_inactive", execution_reason="identity_invalid"),
            _baseline_provenance(),
            accepted_output_carriage=_carriage(journal, record),
        )
        codes = _diagnostic_codes(replay_result)
        self.assertIn("replay.journal.governance_refused", codes)
        self.assertNotIn("replay.journal.accepted_output_reuse", codes)
        self.assertEqual(replay_result.final_outcome, ScenaOutcome.FAILED)
        self.assertEqual(replay_result.trace_overlay.admissibility_decision, False)
        self.assertEqual(report.mismatches[0].domain, ReplayMismatchDomain.GOVERNANCE_DECISION)

    def test_e2e_j6_existing_replay_without_journal_compatible(self) -> None:
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        self.run_scena("EmrJ6", spy=spy)
        journal = self.journal_for("EmrJ6")
        record = journal.records()[0]
        # Same replay context WITHOUT carriage: historical outcome-only
        # simulation remains available and unchanged.
        sim_result, sim_provenance, sim_report = self._e2e_replay(journal, record, carriage=False)
        self.assertFalse([diag.code for diag in sim_result.diagnostics if diag.code.startswith("replay.journal.")])
        self.assertFalse(
            [
                event
                for event in sim_provenance.operational_chain.events
                if event.kind == "accepted_output_reuse"
            ]
        )
        # ... and WITH carriage the journal path takes over explicitly.
        journal_result, _, _ = self._e2e_replay(journal, record, carriage=True)
        self.assertIn("replay.journal.accepted_output_reuse", _diagnostic_codes(journal_result))
        del sim_report, record


if __name__ == "__main__":
    unittest.main()
