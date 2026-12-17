"""WS6-C M5 — Collective provenance, EMR identity and recorded replay.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-
MILESTONE-EXECUTION-COMMISSION-01 (§12, Milestone M5) under the accepted
design instruments (WS6C scoped design; M4 Authority checkpoint disposition
§5, which directs the per-document identity contract and collective-result
journalling).

Covers the M5 checklist:

* Per-document journal identity: ``{member_id, output_index}`` records with
  canonical persona identity and authored-alias provenance preserved (M5-A).
* Journal integrity: canonical-JSON SHA-256, idempotent same-identity/
  same-digest writes, loud conflict on same-identity/different-digest,
  deep-copy isolation, execution-scope isolation, tamper rejection (M5-B).
* Collective-result journalling: member identities, accepted-output
  references, decision procedure, selected outcome, governance eligibility
  and collective provenance (M5-C).
* Recorded replay: exact member/output identity resolution, integrity
  verification, governance revalidation, zero provider calls, explicit
  absence classification (``member_identity_mismatch`` /
  ``output_index_mismatch``), legacy-record compatibility (M5-D/E).
* PPRST → runtime → journal identity continuity (member IDs equal the M2
  resolution-table bindings).
* Arbitration-empty collectives journal NO collective result.

Evidence classes (WS6B precedent): canonical-mirror (the accepted
``run_chord`` pipeline with the sole permitted persona-executor injection)
and component (hand-built records over the canonical journal API). A weaker
class never satisfies a stronger requirement.
"""

from __future__ import annotations

import copy
import json
import unittest
from dataclasses import replace

from tests.unit.test_emr_replay_reuse import (
    _baseline_provenance,
    _carriage,
    _context,
    _diagnostic_codes,
    _reuse_payload,
)
from tests.unit.test_ws5a_persona_e2e import _spy_for, run_mirror
from tests.unit.test_ws6c_alias_binding import (
    _aliased_persona_row,
    _aliased_source,
    _build_effective,
    _expected_logical_id,
    _mock_registry,
    _MOCK_OUTPUT as _STATEMENT_MOCK_OUTPUT,
    _run_persona,
)
from tests.unit.test_ws6c_r28_multiple_outputs import (
    _CLUSTER_BELOW_MIN_BODY,
    _CLUSTER_EXPLORE_BODY,
    _EXPLORE_DOCS,
    _docs_text,
    _source as _r28_source,
)

from chorais.runtime.accepted_output_journal import (
    AcceptedOutputJournal,
    CollectiveResultRecord,
    JournalConflictError,
    _identity_tuple,
    build_accepted_output_record,
    journals_for_execution_id,
    output_digest,
    release_execution,
)
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.replay_contract import (
    AcceptedOutputCarriage,
    AcceptedOutputSelection,
    ReplayFailureType,
    ScenaOutcome,
)
from chorais.runtime.replay_harness import replay_scena

_MOCK = "mock-llm"
_MOCK_OUTPUT = json.dumps({"summary": "conformed"})
_PLAN = {"rules": {}, "type_tokens": {"summary": "string"}}

# ---------------------------------------------------------------------------
# Local fixture sources (R28/EMR template style)
# ---------------------------------------------------------------------------

_PREAMBLE = """\
persona > cognition Analyst@1.0.0 {
  description: "WS6-C M5 EMR conformance persona."
  reasoning_modality: "analytical"
}

persona > config Analyst@1.0.0 {
  io_schema {
    outputs {
      fields {
        summary: "string"
      }
    }
  }
}

persona > cognition Echo@1.0.0 {
  description: "Downstream consumption persona."
  reasoning_modality: "synthesising"
}

cluster > cognition DeliberationCluster@1.0.0 {
  description: "WS6-C M5 collective conformance cluster."
  reasoning_modality: "adjudicative"
}

cluster > config DeliberationCluster@1.0.0 {
}

scena > @@SCENA_ID@@@1.0 {
  providers {
    mock-llm: {
      provider_id: "mock-llm"
      model: "mock-model"
    }
  }
@@SCENA_BODY@@
  run {
    chorus: Suite@1.0
  }
}

chorus > Suite@1.0 {
  assemblies {
    main Main@1.0
  }
}

assembly Main@1.0 {}

profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
"""


def _source(scena_id: str, body: str) -> str:
    return _PREAMBLE.replace("@@SCENA_ID@@", scena_id).replace(
        "@@SCENA_BODY@@", body
    )


_UNALIASED_PERSONA_BODY = """\
  stage Invoke : persona {
    Analyst(question: "hi")
    goto End
  }
  stage End {}
"""

_ALIASED_PERSONA_BODY = """\
  stage Invoke : persona {
    Analyst(question: "hi") as A1
    goto End
  }
  stage End {}
"""

_UNALIASED_CLUSTER_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "hi")
    goto End
  }
  stage End {}
"""


class _JournalCleanupMixin:
    """Release every execution journal created by a test (EMJ-S07 contract)."""

    def setUp(self) -> None:
        super().setUp()
        self._scena_ids: list[str] = []

    def run_scena(self, scena_id: str, body: str, **kwargs):
        self._scena_ids.append(scena_id)
        return run_mirror(
            _source(scena_id, body),
            filename=f"{scena_id.lower()}.chord",
            spy=_spy_for({_MOCK: _MOCK_OUTPUT}),
            **kwargs,
        )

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


def _component_record(
    journal: AcceptedOutputJournal,
    *,
    value: dict,
    member_id: str | None = None,
    output_index: int | None = None,
    authored_alias: str | None = None,
    execution_id: str | None = None,
) -> dict:
    return journal.record(
        build_accepted_output_record(
            execution_id=execution_id or journal.execution_id,
            stage_id="stage_Deliberate",
            invocation_index=0,
            persona_name="Analyst",
            persona_version="1.0.0",
            arguments={"question": "hi"},
            schema_plan=_PLAN,
            value=dict(value),
            materialisation="structured",
            provider="mock-llm",
            model=None,
            governance="ungoverned",
            governance_schema_version=None,
            member_id=member_id,
            output_index=output_index,
            authored_alias=authored_alias,
        )
    )


# ---------------------------------------------------------------------------
# Class A — per-document member identity journalling
# ---------------------------------------------------------------------------


class TestWs6cMemberIdentityJournal(_JournalCleanupMixin, unittest.TestCase):
    """M5-A/M5-B: the ``{member_id, output_index}`` per-document identity
    contract, alias provenance and journal integrity."""

    def test_legacy_unaliased_persona_record_shape(self) -> None:
        # An unaliased persona stage records the byte-identical legacy EMR-I
        # shape: no identity dimensions, version 1, no alias provenance.
        self.run_scena("Ws6cEmrA1", _UNALIASED_PERSONA_BODY)
        records = self.journal_for("Ws6cEmrA1").records()
        self.assertEqual(len(records), 1)
        record = records[0]
        self.assertIsNone(record.member_id)
        self.assertIsNone(record.output_index)
        self.assertIsNone(record.authored_alias)
        self.assertEqual(record.record_version, 1)

    def test_aliased_single_mode_record_carries_identity(self) -> None:
        # An aliased single-mode member records version 2 with the stable
        # logical member ID and output_index 0 (runtime output_identity
        # {member_id, output_index: 0}); the alias is provenance only.
        self.run_scena("Ws6cEmrA2", _ALIASED_PERSONA_BODY)
        records = self.journal_for("Ws6cEmrA2").records()
        self.assertEqual(len(records), 1)
        record = records[0]
        self.assertEqual(record.record_version, 2)
        self.assertEqual(
            record.member_id,
            _expected_logical_id("Ws6cEmrA2@1.0", "Invoke", "A1"),
        )
        self.assertEqual(record.output_index, 0)
        self.assertEqual(record.authored_alias, "A1")
        # Canonical persona identity is preserved separately (P5).
        self.assertEqual(record.persona_name, "Analyst")
        self.assertEqual(record.persona_version, "1.0.0")

    def test_multiple_mode_records_one_record_per_document(self) -> None:
        # M4 determination G at the journal boundary: the interim
        # one-record-per-invocation list representation is superseded —
        # multiple mode materialises ONE record PER DOCUMENT.
        # (The shared R28Probe scena ID is released first: earlier M3/M4
        # mirror runs in the same process may have left stale entries.)
        release_execution("trace:R28Probe")
        run_mirror(
            _r28_source(_CLUSTER_EXPLORE_BODY),
            filename="ws6c_m5_r28.chord",
            spy=_spy_for({_MOCK: _docs_text(_EXPLORE_DOCS)}),
        )
        self._scena_ids.append("R28Probe")
        records = sorted(
            (
                record
                for record in self.journal_for("R28Probe").records()
                if record.authored_alias == "Explore"
            ),
            key=lambda record: record.output_index,
        )
        self.assertEqual([r.output_index for r in records], [0, 1])
        self.assertEqual(len({r.member_id for r in records}), 1)
        for record, document in zip(records, _EXPLORE_DOCS):
            self.assertEqual(record.record_version, 2)
            self.assertEqual(record.authored_alias, "Explore")
            self.assertEqual(record.value, document)
            self.assertEqual(record.output_digest, output_digest(document))

    def test_pprst_to_journal_identity_continuity(self) -> None:
        # Identity continuity: the member IDs journalled at runtime equal the
        # M2 resolution-table bindings (deterministic Strategy A derivation).
        self.run_scena("Ws6cEmrA4", _ALIASED_PERSONA_BODY)
        journal_ids = {
            record.authored_alias: record.member_id
            for record in self.journal_for("Ws6cEmrA4").records()
        }
        effective = _build_effective(_source("Ws6cEmrA4", _ALIASED_PERSONA_BODY))
        symbols = next(
            stage for stage in effective.stages.values() if stage.name == "Invoke"
        ).member_resolution_table["symbols"]
        self.assertEqual(
            journal_ids["A1"], symbols["A1"]["binding"]["logical_member_id"]
        )
        self.assertEqual(
            journal_ids["A1"],
            _expected_logical_id("Ws6cEmrA4@1.0", "Invoke", "A1"),
        )

    def test_alias_only_carriage_is_provenance_never_identity(self) -> None:
        # Parallel-action alias carriage (M3): ``authored_alias`` provenance
        # without a member ID records version 1 — provenance never becomes
        # identity and never creates a per-document identity dimension.
        #
        # The journal registry is process-global and accumulates per owner
        # instance (EMR-I Q1; WS6A precedent), so scope to the journals this
        # execution created rather than assuming registration order.
        before = {id(j) for j in journals_for_execution_id("trace-ws5a")}
        result = _run_persona(
            [_aliased_persona_row("Reviewer", alias="Par")], PersonaExecutor(_mock_registry())
        )
        self.assertEqual(result.status, "success")
        records = [
            j
            for j in journals_for_execution_id("trace-ws5a")
            if id(j) not in before
        ]
        self.assertTrue(records)
        aliased = [
            record
            for j in records
            for record in j.records()
            if record.authored_alias == "Par"
        ]
        self.assertTrue(aliased)
        for record in aliased:
            self.assertIsNone(record.member_id)
            self.assertIsNone(record.output_index)
            self.assertEqual(record.record_version, 1)
        release_execution("trace-ws5a")

    # --- integrity (M5-B, component route) --------------------------------

    def test_per_document_conflict_fails_explicitly(self) -> None:
        journal = AcceptedOutputJournal("trace:ComponentExec")
        _component_record(
            journal,
            value={"summary": "first"},
            member_id="member:aaa",
            output_index=0,
            authored_alias="A1",
        )
        with self.assertRaises(JournalConflictError):
            _component_record(
                journal,
                value={"summary": "second"},
                member_id="member:aaa",
                output_index=0,
                authored_alias="A1",
            )
        # The authoritative first record is never overwritten.
        stored = journal.records()[0]
        self.assertEqual(
            journal.lookup(
                "stage_Deliberate",
                0,
                "Analyst",
                "1.0.0",
                stored.input_hash,
                stored.schema_identity,
                member_id="member:aaa",
                output_index=0,
            ).value["summary"],
            "first",
        )

    def test_per_document_idempotent_duplicate(self) -> None:
        journal = AcceptedOutputJournal("trace:ComponentExec")
        first = _component_record(
            journal,
            value={"summary": "same"},
            member_id="member:aaa",
            output_index=1,
        )
        second = _component_record(
            journal,
            value={"summary": "same"},
            member_id="member:aaa",
            output_index=1,
        )
        self.assertEqual(first.output_digest, second.output_digest)
        self.assertEqual(len(journal.records()), 1)

    def test_deep_copy_isolation(self) -> None:
        journal = AcceptedOutputJournal("trace:ComponentExec")
        source = {"summary": "original"}
        record = _component_record(
            journal,
            value=source,
            member_id="member:aaa",
            output_index=0,
        )
        source["summary"] = "mutated-before-store"
        self.assertEqual(record.value["summary"], "original")
        handed = journal.records()[0]
        handed.value["summary"] = "mutated-after-retrieval"
        stored = journal.records()[0]
        self.assertEqual(stored.value["summary"], "original")

    def test_execution_scope_isolation(self) -> None:
        journal = AcceptedOutputJournal("trace:ComponentExec")
        with self.assertRaises(ValueError):
            _component_record(
                journal,
                value={"summary": "foreign"},
                member_id="member:aaa",
                output_index=0,
                execution_id="trace:OtherExecution",
            )
        self.assertEqual(journal.records(), [])


# ---------------------------------------------------------------------------
# Class B — collective-result journalling
# ---------------------------------------------------------------------------


class TestWs6cCollectiveResultJournal(_JournalCleanupMixin, unittest.TestCase):
    """M5-C: one accepted collective decision per stage per decision
    procedure, with member identities, governance eligibility and collective
    provenance."""

    def test_aliased_cluster_collective_result_payload(self) -> None:
        release_execution("trace:AliasBindingProbe")
        # The M3 aliased fixture's Reviewer io_schema requires ``statement``;
        # the Analyst fixtures elsewhere in this file require ``summary``.
        result = run_mirror(
            _aliased_source(),
            filename="ws6c_m5_collective.chord",
            spy=_spy_for({_MOCK: _STATEMENT_MOCK_OUTPUT}),
        )
        self._scena_ids.append("AliasBindingProbe")
        self.assertEqual(result.status, "terminated")
        collective = self.journal_for("AliasBindingProbe").lookup_collective_result(
            "stage_Deliberate", "first_non_empty"
        )
        self.assertIsNotNone(collective)
        self.assertEqual(collective.record_version, 1)
        self.assertEqual(collective.result_digest, output_digest(collective.result))
        payload = collective.result
        self.assertEqual(payload["decision_procedure"], "first_non_empty")
        self.assertEqual(payload["cluster"]["name"], "DeliberationCluster")
        # Member identities: two aliases of one canonical persona remain
        # distinct members with distinct logical IDs (P5/M2 invariants).
        references = payload["member_references"]
        self.assertEqual(len(references), 3)
        by_alias = {ref.get("authored_alias"): ref for ref in references}
        self.assertEqual(
            by_alias["Rev"]["member_id"],
            _expected_logical_id("AliasBindingProbe@1.0", "Deliberate", "Rev"),
        )
        self.assertEqual(
            by_alias["Recheck"]["member_id"],
            _expected_logical_id("AliasBindingProbe@1.0", "Deliberate", "Recheck"),
        )
        self.assertEqual(
            by_alias["Rev"]["canonical_persona"], {"name": "Reviewer", "version": "1.0.0"}
        )
        # Governance eligibility evidence.
        eligibility = payload["governance_eligibility"]
        self.assertEqual(len(eligibility["members_considered"]), 3)
        self.assertEqual(eligibility["failed_members"], [])
        self.assertEqual(eligibility["refused_members"], [])
        # Collective provenance: arbitration, member statuses, multiplicity
        # and dissent evidence are all carried.
        provenance = payload["collective_provenance"]
        self.assertEqual(provenance["arbitration"]["strategy"], "first_non_empty")
        self.assertEqual(
            provenance["member_statuses"],
            {"Reviewer#0": "succeeded", "Reviewer#1": "succeeded", "Skeptic": "succeeded"},
        )
        self.assertIn("multiplicity", provenance)
        self.assertIn("dissent", provenance)

    def test_collective_references_match_member_records(self) -> None:
        # The per-member output digests in the collective record equal the
        # per-document member journal record digests for the same execution
        # (multiple mode: per-document digests, ordered by output index).
        release_execution("trace:R28Probe")
        run_mirror(
            _r28_source(_CLUSTER_EXPLORE_BODY),
            filename="ws6c_m5_refs.chord",
            spy=_spy_for({_MOCK: _docs_text(_EXPLORE_DOCS)}),
        )
        self._scena_ids.append("R28Probe")
        journal = self.journal_for("R28Probe")
        records = sorted(
            (
                record
                for record in journal.records()
                if record.authored_alias == "Explore"
            ),
            key=lambda record: record.output_index,
        )
        collective = journal.lookup_collective_result(
            "stage_Deliberate", "first_non_empty"
        )
        reference = collective.result["member_references"][0]
        self.assertEqual(
            reference["output_digests"], [record.output_digest for record in records]
        )
        self.assertEqual(reference["member_id"], records[0].member_id)
        self.assertEqual(reference["output_count"], 2)
        self.assertEqual(reference["multiplicity_mode"], "multiple")
        multiplicity = collective.result["collective_provenance"]["multiplicity"]
        self.assertEqual(
            multiplicity["classification"], "cardinality_validated_materialisation"
        )

    def test_arbitration_empty_collective_journals_nothing(self) -> None:
        # The arbitration-empty path returns before the collective write
        # point: no collective result is journalled for a failed collective
        # decision, and (with no accepted member output either) no journal
        # exists at all for the execution.
        release_execution("trace:R28Probe")
        result = run_mirror(
            _r28_source(_CLUSTER_BELOW_MIN_BODY),
            filename="ws6c_m5_below_min.chord",
            spy=_spy_for({_MOCK: json.dumps(_EXPLORE_DOCS[0])}),
        )
        self._scena_ids.append("R28Probe")
        self.assertEqual(result.status, "error")
        journals = journals_for_execution_id("trace:R28Probe")
        for journal in journals:
            self.assertEqual(journal.collective_results(), [])
            self.assertEqual(journal.records(), [])

    def test_unaliased_cluster_legacy_compatible(self) -> None:
        # Existing unaliased member-level behaviour remains compatible:
        # version-1 records and collective references without member/alias
        # identity keys.
        self.run_scena("Ws6cEmrB4", _UNALIASED_CLUSTER_BODY)
        journal = self.journal_for("Ws6cEmrB4")
        for record in journal.records():
            self.assertEqual(record.record_version, 1)
            self.assertIsNone(record.member_id)
            self.assertIsNone(record.output_index)
            self.assertIsNone(record.authored_alias)
        collective = journal.lookup_collective_result(
            "stage_Deliberate", "first_non_empty"
        )
        self.assertIsNotNone(collective)
        for reference in collective.result["member_references"]:
            self.assertNotIn("member_id", reference)
            self.assertNotIn("authored_alias", reference)
            self.assertNotIn("canonical_persona", reference)

    # --- collective integrity (component route) ---------------------------

    def _component_collective(self, summary: str) -> CollectiveResultRecord:
        payload = {
            "decision_procedure": "first_non_empty",
            "selected": {"participant_key": "persona:Analyst#0"},
            "note": summary,
        }
        return CollectiveResultRecord(
            execution_id="trace:ComponentExec",
            stage_id="stage_Deliberate",
            decision_procedure="first_non_empty",
            result_digest=output_digest(payload),
            result=payload,
        )

    def test_collective_idempotent_and_conflicting(self) -> None:
        journal = AcceptedOutputJournal("trace:ComponentExec")
        first = journal.record_collective_result(self._component_collective("one"))
        again = journal.record_collective_result(self._component_collective("one"))
        self.assertEqual(first.result_digest, again.result_digest)
        self.assertEqual(len(journal.collective_results()), 1)
        with self.assertRaises(JournalConflictError):
            journal.record_collective_result(self._component_collective("two"))

    def test_collective_deep_copy_isolation(self) -> None:
        # Mirrors the member-record isolation precedent: mutations of the
        # caller's payload before store, and of handed-out copies after
        # retrieval, never reach the authoritative stored record.
        journal = AcceptedOutputJournal("trace:ComponentExec")
        payload = {
            "decision_procedure": "first_non_empty",
            "selected": {"participant_key": "persona:Analyst#0"},
            "note": "isolated",
        }
        record = CollectiveResultRecord(
            execution_id="trace:ComponentExec",
            stage_id="stage_Deliberate",
            decision_procedure="first_non_empty",
            result_digest=output_digest(payload),
            result=copy.deepcopy(payload),
        )
        payload["note"] = "mutated-before-store"
        handed = journal.lookup_collective_result(
            "stage_Deliberate", "first_non_empty"
        )
        self.assertIsNone(handed)
        journal.record_collective_result(record)
        handed = journal.lookup_collective_result(
            "stage_Deliberate", "first_non_empty"
        )
        # Write-time freeze: the caller's pre-store payload mutation never
        # reached the authoritative stored record.
        self.assertIsNotNone(handed)
        handed.result["note"] = "mutated-after-retrieval"
        stored = journal.lookup_collective_result(
            "stage_Deliberate", "first_non_empty"
        )
        # Read-side isolation: handed-out copies never alias the store.
        self.assertEqual(stored.result["note"], "isolated")


# ---------------------------------------------------------------------------
# Class C — recorded replay with WS6-C identity dimensions
# ---------------------------------------------------------------------------


def _member_carriage(
    journal: AcceptedOutputJournal, record
) -> AcceptedOutputCarriage:
    """Carriage whose selection mirrors the record's identity dimensions
    INCLUDING the WS6-C member/output dimensions."""
    return AcceptedOutputCarriage(
        journal=journal,
        selection=AcceptedOutputSelection(
            stage_id=record.stage_id,
            invocation_index=record.invocation_index,
            persona_name=record.persona_name,
            persona_version=record.persona_version,
            input_hash=record.input_hash,
            schema_identity=record.schema_identity,
            member_id=record.member_id,
            output_index=record.output_index,
        ),
    )


def _per_doc_journal() -> tuple[AcceptedOutputJournal, list]:
    """Component journal with two per-document records for one member."""
    journal = AcceptedOutputJournal("trace:ComponentExec")
    documents = [{"summary": "doc zero"}, {"summary": "doc one"}]
    records = [
        _component_record(
            journal,
            value=document,
            member_id="member:aaa",
            output_index=index,
            authored_alias="A1",
        )
        for index, document in enumerate(documents)
    ]
    return journal, records


class TestWs6cCollectiveReplay(unittest.TestCase):
    """M5-D: recorded replay resolves the recorded member and output
    identity, verifies integrity, revalidates governance, preserves the
    recorded typed output and makes ZERO provider calls."""

    def test_replay_payload_carries_member_identity(self) -> None:
        journal, records = _per_doc_journal()
        carriage = _member_carriage(journal, records[1])
        result, _, _ = replay_scena(_context(), _baseline_provenance(), accepted_output_carriage=carriage)
        payload = _reuse_payload(result)
        self.assertIsNotNone(payload)
        identity = payload["identity"]
        self.assertEqual(identity["member_id"], "member:aaa")
        self.assertEqual(identity["output_index"], 1)
        self.assertEqual(identity["authored_alias"], "A1")
        self.assertEqual(payload["integrity"]["output_digest"], records[1].output_digest)
        # The recorded typed output is preserved.
        self.assertEqual(payload["integrity"]["value_type_tokens"], {"summary": "string"})
        self.assertEqual(
            [diag.code for diag in result.diagnostics if diag.code.startswith("provider.simulated.")],
            [],
        )

    def test_per_document_index_selects_the_recorded_document(self) -> None:
        journal, records = _per_doc_journal()
        carriage = _member_carriage(journal, records[1])
        result, _, _ = replay_scena(_context(), _baseline_provenance(), accepted_output_carriage=carriage)
        payload = _reuse_payload(result)
        self.assertEqual(payload["identity"]["output_index"], 1)
        self.assertEqual(payload["integrity"]["output_digest"], records[1].output_digest)

    def test_legacy_selection_payload_unchanged(self) -> None:
        # A legacy six-dimension selection against a legacy record emits the
        # historical identity payload exactly — no new keys (no silent
        # reinterpretation of the legacy shape).
        journal = AcceptedOutputJournal("trace:ComponentExec")
        record = _component_record(journal, value={"summary": "legacy"})
        result, _, _ = replay_scena(
            _context(),
            _baseline_provenance(),
            accepted_output_carriage=_carriage(journal, record),
        )
        payload = _reuse_payload(result)
        self.assertIsNotNone(payload)
        self.assertEqual(
            set(payload["identity"]),
            {
                "execution_id",
                "stage_id",
                "invocation_index",
                "persona_name",
                "persona_version",
                "input_hash",
                "schema_identity",
            },
        )

    def test_invalid_output_index_fails_explicitly(self) -> None:
        journal, records = _per_doc_journal()
        selection = replace(
            _member_carriage(journal, records[0]).selection, output_index=5
        )
        result, _, _ = replay_scena(
            _context(),
            _baseline_provenance(),
            accepted_output_carriage=AcceptedOutputCarriage(
                journal=journal, selection=selection
            ),
        )
        self.assertEqual(result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn("replay.journal.output_index_mismatch", _diagnostic_codes(result))
        self.assertIsNone(_reuse_payload(result))

    def test_member_identity_mismatch_fails_explicitly(self) -> None:
        journal, _ = _per_doc_journal()
        records = journal.records()
        selection = replace(
            _member_carriage(journal, records[0]).selection,
            member_id="member:bbb",
        )
        result, _, _ = replay_scena(
            _context(),
            _baseline_provenance(),
            accepted_output_carriage=AcceptedOutputCarriage(
                journal=journal, selection=selection
            ),
        )
        self.assertEqual(result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn("replay.journal.member_identity_mismatch", _diagnostic_codes(result))

    def test_legacy_selection_cannot_reinterpret_per_document_records(self) -> None:
        # A legacy (None-dimension) selection against per-document records is
        # an explicit member-identity mismatch — never a silent fallback onto
        # an arbitrary recorded document.
        journal, _ = _per_doc_journal()
        legacy_record = journal.records()[0]
        selection = AcceptedOutputSelection(
            stage_id=legacy_record.stage_id,
            invocation_index=legacy_record.invocation_index,
            persona_name=legacy_record.persona_name,
            persona_version=legacy_record.persona_version,
            input_hash=legacy_record.input_hash,
            schema_identity=legacy_record.schema_identity,
        )
        result, _, _ = replay_scena(
            _context(),
            _baseline_provenance(),
            accepted_output_carriage=AcceptedOutputCarriage(
                journal=journal, selection=selection
            ),
        )
        self.assertEqual(result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn("replay.journal.member_identity_mismatch", _diagnostic_codes(result))

    def test_tampered_per_document_record_fails_explicitly(self) -> None:
        journal, records = _per_doc_journal()
        target = records[1]
        key = _identity_tuple(target)
        journal._records[key] = replace(target, value={"summary": "tampered"})
        result, _, _ = replay_scena(
            _context(),
            _baseline_provenance(),
            accepted_output_carriage=_member_carriage(journal, target),
        )
        self.assertEqual(result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn("replay.journal.integrity_mismatch", _diagnostic_codes(result))
        self.assertIsNone(_reuse_payload(result))

    def test_missing_member_record_fails_explicitly(self) -> None:
        journal, records = _per_doc_journal()
        empty = AcceptedOutputJournal("trace:OtherExecution")
        result, _, report = replay_scena(
            _context(),
            _baseline_provenance(),
            accepted_output_carriage=_member_carriage(empty, records[1]),
        )
        self.assertEqual(result.final_outcome, ScenaOutcome.FAILED)
        self.assertIn("replay.journal.missing_record", _diagnostic_codes(result))
        self.assertEqual(
            report.mismatches[0].replay_value["failure_type"],
            ReplayFailureType.JOURNAL_REUSE_FAILURE.value,
        )


if __name__ == "__main__":
    unittest.main()
