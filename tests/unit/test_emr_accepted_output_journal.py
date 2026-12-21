"""EMR-I accepted-output journal conformance (EMJ-W01..W12, EMJ-S01..S10, E2E-I1..I6).

Commission AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-CERTIFIED-SURFACE-AND-STORAGE-
DETERMINATION-01 (§12/§13 write-side and storage acceptance; §14 end-to-end
evidence), under the governing commission
AUTHORITY-CHORAIS-MVP-ER-01-EMR-ACCEPTED-OUTPUT-JOURNAL-IMPLEMENTATION-01 and
the consolidated review AUTHORITY-CHORAIS-MVP-ER-01-EMR-AND-FUTURE-CONCERN-
REVIEW-01 (ADR-0113 conditions C-1..C-4 binding).

Evidence routes:

* E2E gates execute the PINNED ``run_chord`` bootstrap pipeline through the
  WS5-A canonical harness mirror (``run_mirror`` from
  ``test_ws5a_persona_e2e``) with the authorised ``persona_executor``
  injection — the same evidence route accepted for WS5-A — so the journal
  write is exercised through actual Chord-authored persona execution, not
  component-only fixtures (determination §14 evidence standard).
* The journal is read back through ``journals_for_execution_id`` (the
  read-only evidence accessor); ``lookup`` is used for identity-retrieval
  and mutation-isolation evidence only. NO replay surface consumes the
  journal (EMR-II is not authorised to commence; EMJ-W12/EMJ-R boundary).

Scope anchor note: each E2E test uses a DISTINCT authored scena identity so
``journals_for_execution_id`` observes exactly the journal of that test's
execution; E2E-I5 deliberately runs the SAME scena twice to evidence the
two-part ``(execution_id, executor-instance)`` scope anchor. All journals
are explicitly released in teardown (EMJ-S07 lifetime contract).
"""

from __future__ import annotations

import dataclasses
import inspect
import json
import os
import tempfile
import threading
import unittest
from dataclasses import replace

from tests.unit.test_ws5a_persona_e2e import (
    _first_error,
    _narrow_allowlist,
    _provenances,
    _spy_for,
    run_mirror,
)

from chorais.natos.execution_identity import compute_input_hash
from chorais.runtime import accepted_output_journal as aj
from chorais.runtime import replay_contract, replay_harness, stage_executor
from chorais.runtime.accepted_output_journal import (
    AcceptedOutputJournal,
    JournalConflictError,
    _identity_tuple,
    build_accepted_output_record,
    journal_record_count,
    journals_for_execution_id,
    journal_for_execution,
    release_execution,
)


# ---------------------------------------------------------------------------
# Chord sources (accepted syntax only; scena identity is substituted per test)
# ---------------------------------------------------------------------------

# Structured persona: four declared type tokens (string/int/list/object) plus
# a WS-3 declared composition output consuming the structured envelope.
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

# Opaque-text persona: identity/cognition carriage with no config block
# (PM-18 opaque path; no authored io_schema, no declared outputs).
_SRC_OPAQUE = """
persona > cognition Analyst@1.0.0 {
  description: "EMR-I journal conformance persona."
  reasoning_modality: "analytical"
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
  run {
    chorus: PatternChorus@1.0.0
  }
}

chorus > PatternChorus@1.0.0 {}
"""

# Structured persona with a SINGLE declared field — used for the parse-fail
# and schema-fail negative gates (W10).
_SRC_SINGLE_FIELD = """
persona > cognition Analyst@1.0.0 {
  description: "EMR-I journal conformance persona."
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


def _source(scena_id: str, template: str) -> str:
    return template.replace("EmrScenaId@1.0.0", f"{scena_id}@1.0.0")


def _admit_mock(pc):
    """Governance ADMITTING override (the governed half of EMJ-W08).

    Same envelope shape as the E2E-P7 refusing override, but the allowlist
    contains the actually-selected provider so admission succeeds and the
    dispatch carries a governance envelope.
    """
    return replace(
        pc,
        governanceMetadata={
            **pc.governanceMetadata,
            "provider_allowlist": ["mock-llm"],
        },
        default_governance_schema_version="chorais-governance:1.0.0",
    )


def _make_record(
    *,
    value,
    materialisation="structured",
    execution_id="trace:ComponentExec",
    stage_id="stage_Invoke",
    invocation_index=0,
    persona_name="Analyst",
    persona_version="1.0.0",
    arguments=None,
    schema_plan=None,
    provider="mock-llm",
    model="mock-model",
    governance="ungoverned",
    governance_schema_version=None,
):
    """Component-path record factory (journal API conformance)."""
    if materialisation == "structured" and schema_plan is None:
        schema_plan = _STRUCTURED_PLAN
    return build_accepted_output_record(
        execution_id=execution_id,
        stage_id=stage_id,
        invocation_index=invocation_index,
        persona_name=persona_name,
        persona_version=persona_version,
        arguments={"question": "hi"} if arguments is None else arguments,
        schema_plan=schema_plan,
        value=value,
        materialisation=materialisation,
        provider=provider,
        model=model,
        governance=governance,
        governance_schema_version=governance_schema_version,
    )


_STRUCTURED_PLAN = {"rules": {}, "type_tokens": {"summary": "string"}}


class _JournalCleanupMixin:
    """Release every journal created by a test (EMJ-S07 lifetime contract)."""

    def setUp(self) -> None:
        super().setUp()
        self._scena_ids: list[str] = []

    def run_scena(self, scena_id: str, template: str, **kwargs):
        self._scena_ids.append(scena_id)
        return run_mirror(
            _source(scena_id, template), filename=f"{scena_id.lower()}.chord", **kwargs
        )

    def tearDown(self) -> None:
        for scena_id in self._scena_ids:
            release_execution(f"trace:{scena_id}")
        self._scena_ids.clear()
        super().tearDown()

    def journal_for(self, scena_id: str) -> AcceptedOutputJournal:
        journals = journals_for_execution_id(f"trace:{scena_id}")
        self.assertEqual(
            len(journals), 1, f"expected exactly one journal for trace:{scena_id}"
        )
        return journals[0]


# ---------------------------------------------------------------------------
# EMJ-W01..W12 write-side acceptance
# ---------------------------------------------------------------------------


class EMJWriteSideConformance(_JournalCleanupMixin, unittest.TestCase):
    """Accepted-output journalling through Chord-authored persona execution."""

    def test_emj_w01_e2e_i1_accepted_output_journalled(self) -> None:
        # EMJ-W01 / E2E-I1: a successful Chord-authored persona execution
        # produces exactly one accepted-output journal record, written at the
        # acceptance boundary after validation and materialisation.
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        result = self.run_scena("EmrW01", _SRC_STRUCTURED, spy=spy)
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("EmrW01")
        records = journal.records()
        self.assertEqual(len(records), 1)
        record = records[0]
        self.assertEqual(record.materialisation, "structured")
        self.assertEqual(record.acceptance, "accepted")
        self.assertEqual(record.value, _STRUCTURED_OUTPUT)

    def test_emj_w02_e2e_i2_typed_values_preserved(self) -> None:
        # EMJ-W02 / E2E-I2: the accepted structured document preserves JSON
        # types value-for-value — strings, integers, lists, mappings, nested
        # booleans, nulls and floats. No opaque-string coercion.
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        result = self.run_scena("EmrW02", _SRC_STRUCTURED, spy=spy)
        self.assertEqual(result.status, "terminated")
        value = self.journal_for("EmrW02").records()[0].value
        self.assertEqual(value, _STRUCTURED_OUTPUT)
        self.assertIsInstance(value["summary"], str)
        self.assertIs(type(value["count"]), int)
        self.assertIsInstance(value["tags"], list)
        self.assertIsInstance(value["meta"], dict)
        self.assertIs(value["meta"]["flag"], True)
        self.assertIsNone(value["meta"]["nothing"])
        self.assertIsInstance(value["meta"]["nested"][1]["deep"], float)
        # Component-side: the journal API preserves a nested typed value too.
        component = _make_record(value=dict(_STRUCTURED_OUTPUT), schema_plan=_STRUCTURED_PLAN)
        journal = AcceptedOutputJournal("trace:ComponentExec")
        stored = journal.record(component)
        self.assertEqual(stored.value, _STRUCTURED_OUTPUT)
        self.assertIs(type(stored.value["count"]), int)
        self.assertIs(stored.value["meta"]["flag"], True)

    def test_emj_w03_execution_identity_recorded(self) -> None:
        # EMJ-W03: the canonical execution identity (trace_id) is recorded.
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        result = self.run_scena("EmrW03", _SRC_STRUCTURED, spy=spy)
        self.assertEqual(result.status, "terminated")
        record = self.journal_for("EmrW03").records()[0]
        self.assertEqual(record.execution_id, "trace:EmrW03")

    def test_emj_w04_stage_and_invocation_identity_recorded(self) -> None:
        # EMJ-W04: stage identity and the invocation index are recorded; the
        # first persona invocation of a stage is index 0.
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        result = self.run_scena("EmrW04", _SRC_STRUCTURED, spy=spy)
        self.assertEqual(result.status, "terminated")
        record = self.journal_for("EmrW04").records()[0]
        self.assertEqual(record.stage_id, "stage_Invoke")
        self.assertEqual(record.invocation_index, 0)
        # Component-side: distinct invocation indices of the same stage are
        # distinct identity keys, never collapsed.
        journal = AcceptedOutputJournal("trace:ComponentExec")
        first = _make_record(value={"summary": "one"})
        second = _make_record(value={"summary": "two"}, invocation_index=1)
        journal.record(first)
        journal.record(second)
        self.assertEqual(len(journal.records()), 2)

    def test_emj_w05_persona_identity_version_preserved(self) -> None:
        # EMJ-W05: authored persona identity and version are preserved.
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        result = self.run_scena("EmrW05", _SRC_STRUCTURED, spy=spy)
        self.assertEqual(result.status, "terminated")
        record = self.journal_for("EmrW05").records()[0]
        self.assertEqual(record.persona_name, "Analyst")
        self.assertEqual(record.persona_version, "1.0.0")

    def test_emj_w06_provider_model_attribution_preserved(self) -> None:
        # EMJ-W06: provider and model attribution are preserved WHERE
        # AVAILABLE. On the canonical authored path the accepted provider
        # identity is recorded; the persona carriage carries no authored
        # ``model_id`` (no accepted fixture declares one — WS5-A evidence
        # estate), so the model attribution is None-when-absent and is never
        # fabricated from the providers block. The component path evidences
        # preservation when a model IS available.
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        result = self.run_scena("EmrW06", _SRC_STRUCTURED, spy=spy)
        self.assertEqual(result.status, "terminated")
        record = self.journal_for("EmrW06").records()[0]
        self.assertEqual(record.provider, "mock-llm")
        self.assertIsNone(record.model)
        with_model = _make_record(value={"summary": "s"}, model="mock-model")
        self.assertEqual(with_model.model, "mock-model")
        component = _make_record(value={"summary": "s"}, model=None)
        self.assertIsNone(component.model)
        self.assertEqual(component.provider, "mock-llm")

    def test_emj_w07_schema_identity_preserved(self) -> None:
        # EMJ-W07: structured outputs carry a deterministic schema identity
        # (digest of the normalised schema plan); opaque-text outputs carry
        # schema_identity=None (no authored schema declared, PM-18). The same
        # authored schema yields the SAME identity across executions.
        spy_structured = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        result_a = self.run_scena("EmrW07a", _SRC_STRUCTURED, spy=spy_structured)
        result_b = self.run_scena("EmrW07b", _SRC_STRUCTURED, spy=spy_structured)
        self.assertEqual(result_a.status, "terminated")
        self.assertEqual(result_b.status, "terminated")
        identity_a = self.journal_for("EmrW07a").records()[0].schema_identity
        identity_b = self.journal_for("EmrW07b").records()[0].schema_identity
        self.assertIsInstance(identity_a, str)
        self.assertTrue(identity_a)
        self.assertEqual(identity_a, identity_b)
        spy_opaque = _spy_for({"mock-llm": "FROM-MOCK"})
        result_c = self.run_scena("EmrW07c", _SRC_OPAQUE, spy=spy_opaque)
        self.assertEqual(result_c.status, "terminated")
        opaque = self.journal_for("EmrW07c").records()[0]
        self.assertEqual(opaque.materialisation, "opaque_text")
        self.assertIsNone(opaque.schema_identity)
        self.assertEqual(opaque.value, "FROM-MOCK")

    def test_emj_w08_governance_acceptance_recorded(self) -> None:
        # EMJ-W08: governance attribution and acceptance status are recorded.
        # Ungoverned default dispatch records governance="ungoverned" with no
        # schema version; an admitting governance envelope records
        # governance="governed" with the envelope's schema version. The
        # acceptance marker is always "accepted" on the canonical path.
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        result_ungoverned = self.run_scena("EmrW08u", _SRC_STRUCTURED, spy=spy)
        self.assertEqual(result_ungoverned.status, "terminated")
        ungoverned = self.journal_for("EmrW08u").records()[0]
        self.assertEqual(ungoverned.governance, "ungoverned")
        self.assertIsNone(ungoverned.governance_schema_version)
        self.assertEqual(ungoverned.acceptance, "accepted")
        result_governed = self.run_scena(
            "EmrW08g", _SRC_STRUCTURED, spy=spy, persona_context_override=_admit_mock
        )
        self.assertEqual(result_governed.status, "terminated")
        governed = self.journal_for("EmrW08g").records()[0]
        self.assertEqual(governed.governance, "governed")
        self.assertEqual(
            governed.governance_schema_version, "chorais-governance:1.0.0"
        )
        self.assertEqual(governed.acceptance, "accepted")

    def test_emj_w09_output_integrity_verified(self) -> None:
        # EMJ-W09: every recorded output carries integrity information that
        # verifies; a hand-built record whose digest contradicts its value is
        # rejected loudly at write time, never stored.
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        result = self.run_scena("EmrW09", _SRC_STRUCTURED, spy=spy)
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("EmrW09")
        record = journal.records()[0]
        self.assertTrue(record.output_digest)
        self.assertTrue(journal.verify_integrity(record))
        # Component-side: digest/value mismatch is a loud ValueError.
        bogus = _make_record(value={"summary": "real"})
        inconsistent = replace(bogus, output_digest="0" * 64)
        journal_component = AcceptedOutputJournal("trace:ComponentExec")
        with self.assertRaises(ValueError):
            journal_component.record(inconsistent)
        self.assertEqual(len(journal_component.records()), 0)

    def test_emj_w10_e2e_i3_failed_output_excluded(self) -> None:
        # EMJ-W10 / E2E-I3: a parse failure and a schema-validation failure
        # produce NO successful accepted-output record — the journal holds
        # nothing for either execution.
        spy = _spy_for({"mock-llm": "definitely not json at all"})
        result_parse = self.run_scena("EmrW10a", _SRC_SINGLE_FIELD, spy=spy)
        self.assertEqual(result_parse.status, "error")
        self.assertEqual(
            _first_error(result_parse).get("code"),
            "runtime.stage.persona_output_parse_failed",
        )
        self.assertEqual(
            journals_for_execution_id("trace:EmrW10a"), [], "parse failure must not journal"
        )
        spy_schema = _spy_for({"mock-llm": json.dumps({"score": 0.5})})
        result_schema = self.run_scena("EmrW10b", _SRC_SINGLE_FIELD, spy=spy_schema)
        self.assertEqual(result_schema.status, "error")
        self.assertEqual(
            _first_error(result_schema).get("code"),
            "runtime.stage.persona_output_schema_failed",
        )
        self.assertEqual(
            journals_for_execution_id("trace:EmrW10b"),
            [],
            "schema-invalid output must not journal",
        )

    def test_emj_w11_e2e_i4_governance_refusal_excluded(self) -> None:
        # EMJ-W11 / E2E-I4: a governance refusal (X9.E002 before provider
        # execution) produces NO accepted-output record.
        spy = _spy_for({"mock-llm": json.dumps({"summary": "never"})})
        result = self.run_scena(
            "EmrW11",
            _SRC_SINGLE_FIELD,
            spy=spy,
            # Governance-narrowing override (E2E-P7 pattern): the allowlist
            # excludes the selected provider, so admission refuses the persona
            # BEFORE provider execution (X9.E002).
            persona_context_override=_narrow_allowlist,
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.termination_reason, "unhandled_error")
        error = _first_error(result)
        self.assertEqual(error.get("code"), "runtime.stage.persona_execution_failed")
        metadata = error.get("metadata") or {}
        self.assertEqual(metadata.get("admission_code"), "X9.E002")
        self.assertIs(metadata.get("refused_before_provider_execution"), True)
        provs = _provenances(result)
        self.assertEqual(provs[0]["status"], "refused")
        self.assertNotIn("materialisation", provs[0])
        # EMJ-W11 promise: a refused persona must not produce an accepted-
        # output record. WS-7 M1 reconciliation (commission AUTHORITY-
        # CHORAIS-MVP-ER-01-WS7-M1-...-COMMISSION-01 §3/§8/§9): governance-
        # refusal evidence (DP-5) now lives in the journal's dedicated
        # governance-evidence namespace, so the journal object may exist for
        # a refused execution. The promise is asserted verbatim: zero
        # accepted-output records, zero collective records. Flagged for
        # Authority ratification at the W7-M1 checkpoint (W7-M1-D12).
        for journal in journals_for_execution_id("trace:EmrW11"):
            self.assertEqual(journal.records(), [])
            self.assertEqual(journal.collective_results(), [])
            self.assertEqual(journal.collective_outcomes(), [])

    def test_emj_w12_no_second_binding_resolver_and_no_replay_wiring(self) -> None:
        # EMJ-W12: the journal module introduces no second binding resolver
        # and no replay wiring. Structural evidence:
        # (a) the journal module's imports are confined to stdlib plus the
        #     existing execution-identity machinery — it imports no binding,
        #     runtime or replay surface;
        # (b) stage_executor.py consumes exactly the journal write API;
        # (c) [SUPERSEDED — AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-READ-SIDE-
        #     REPLAY-IMPLEMENTATION-01, §3, as confirmed by the EMR-II-A
        #     continuation direction: the narrow EMR-II-A certified-surface
        #     exception authorises carriage-mediated journal consumption via
        #     replay_contract.py and replay_harness.py. The original blanket
        #     "no journal reference" assertion is replaced by the two bounded
        #     invariants enforced below: the contract's sole journal reference
        #     is its TYPE_CHECKING import, and the harness holds none at all.]
        #     Read-side behavioural implementation remains gated to those two
        #     surfaces; all other replay exclusions are unchanged.
        journal_imports = [
            line.strip()
            for line in inspect.getsource(aj).splitlines()
            if line.strip().startswith(("import ", "from "))
        ]
        allowed = {
            "from __future__ import annotations",
            "import copy",
            "import json",
            "import threading",
            "import hashlib",
            "from dataclasses import dataclass, field, replace",
            "from typing import Any, Mapping",
            "from chorais.natos.execution_identity import compute_input_hash",
        }
        self.assertEqual(sorted(set(journal_imports)), sorted(allowed))
        stage_lines = inspect.getsource(stage_executor).splitlines()
        # Window graduated 4 → 12 lines under WS-LE LE-M3 (commission §17):
        # the additive iteration_record import (per-iteration evidence) grew
        # the multi-line ``accepted_output_journal`` import block beyond the
        # original 4-line window. The bounded invariant itself is unchanged:
        # stage_executor.py consumes exactly the journal write API imported
        # from ``.accepted_output_journal`` (plus stdlib).
        stage_import_block = "\n".join(
            "\n".join(stage_lines[index : index + 12])
            for index, line in enumerate(stage_lines)
            if "accepted_output_journal" in line
        )
        self.assertIn("build_accepted_output_record", stage_import_block)
        self.assertIn("journal_for_execution", stage_import_block)
        self.assertNotIn("lookup", stage_import_block)
        # Public API surface (declared __all__): no resolver, no replay
        # engine, no checkpoint.
        # [WS6-C M5 ADDITIVE UPDATE — AUTHORITY-CHORAIS-MVP-ER-01-WS6C-
        # CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01,
        # Group C: the WS6-C per-document identity and collective-result
        # journalling extension additively declares
        # ACCEPTED_OUTPUT_JOURNAL_SCHEMA_VERSION, CollectiveResultRecord and
        # output_digest. No resolver, replay engine or checkpoint is added.]
        # [WS6-D D4b ADDITIVE UPDATE — AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4B-
        # CCE-INTEGRATION-AND-THREE-MODE-ACCEPTANCE-COMMISSION-01 (§9, §15
        # D4B-D11): the typed collective-outcome journalling extension
        # additively declares CollectiveOutcomeRecord (identity
        # ``(execution_id, stage_id, decision_mode)``). No resolver, replay
        # engine or checkpoint is added.]
        public = list(aj.__all__)
        self.assertEqual(
            sorted(public),
            sorted(
                [
                    "ACCEPTED_OUTPUT_JOURNAL_SCHEMA_VERSION",
                    "AcceptedOutputJournal",
                    "AcceptedOutputRecord",
                    "CollectiveOutcomeRecord",
                    "CollectiveResultRecord",
                    "JournalConflictError",
                    "build_accepted_output_record",
                    "journal_for_execution",
                    "journal_record_count",
                    "journals_for_execution_id",
                    "output_digest",
                    "release_execution",
                ]
            ),
        )
        # (i) replay_contract.py's ONLY journal-module reference is the exact
        #     TYPE_CHECKING import line — no runtime import, no other module
        #     path reference anywhere in the source.
        contract_lines = inspect.getsource(replay_contract).splitlines()
        contract_refs = [
            (index, line)
            for index, line in enumerate(contract_lines)
            if "accepted_output_journal" in line
        ]
        self.assertEqual(
            len(contract_refs),
            1,
            "replay_contract.py must reference the journal module exactly once",
        )
        ref_index, ref_line = contract_refs[0]
        self.assertEqual(
            ref_line.strip(),
            "from chorais.runtime.accepted_output_journal import AcceptedOutputJournal",
            "the sole journal-module reference must be the TYPE_CHECKING import",
        )
        # The import must sit inside a `if TYPE_CHECKING:` block: scan back
        # from the import until the enclosing block header or an unindented
        # (module-level) statement is reached.
        guard_found = False
        for line in reversed(contract_lines[:ref_index]):
            if line.strip() == "if TYPE_CHECKING:":
                guard_found = True
                break
            if line and not line[0].isspace():
                break
        self.assertTrue(
            guard_found,
            "the journal import must be guarded by TYPE_CHECKING",
        )
        # (ii) replay_harness.py contains ZERO journal-module references.
        #     Carriage-mediated: the harness imports AcceptedOutputCarriage
        #     from replay_contract only, and consumes journal records solely
        #     through the carriage handle.
        self.assertNotIn(
            "accepted_output_journal",
            inspect.getsource(replay_harness),
            "replay_harness.py must never reference the journal module directly "
            "(carriage-mediated consumption only)",
        )


# ---------------------------------------------------------------------------
# EMJ-S01..S10 storage acceptance (component path, journal API)
# ---------------------------------------------------------------------------


class EMJStorageConformance(unittest.TestCase):
    """S-1 execution-scoped in-memory storage contract."""

    def _fresh_journal(self) -> AcceptedOutputJournal:
        return AcceptedOutputJournal("trace:ComponentExec")

    def test_emj_s01_execution_isolation(self) -> None:
        # EMJ-S01: two execution scopes (distinct owners, same execution
        # identity string) hold distinct journals; a record in one is
        # invisible to the other.
        owner_one, owner_two = object(), object()
        journal_one = journal_for_execution("trace:ScopedExec", owner_one)
        journal_two = journal_for_execution("trace:ScopedExec", owner_two)
        self.assertIsNot(journal_one, journal_two)
        record = _make_record(
            execution_id="trace:ScopedExec", value={"summary": "one"}
        )
        journal_one.record(record)
        self.assertEqual(len(journal_one.records()), 1)
        self.assertEqual(journal_two.records(), [])
        self.assertIsNone(
            journal_two.lookup(
                record.stage_id,
                record.invocation_index,
                record.persona_name,
                record.persona_version,
                record.input_hash,
                record.schema_identity,
            )
        )
        # A record carrying ANOTHER execution identity is never silently
        # admitted into this execution-private scope (determination §3.1).
        foreign = _make_record(
            execution_id="trace:OtherExec", value={"summary": "foreign"}
        )
        with self.assertRaises(ValueError):
            journal_one.record(foreign)
        self.assertEqual(len(journal_one.records()), 1)

    def test_emj_s02_stable_record_identity(self) -> None:
        # EMJ-S02: identity is deterministic — two independently built
        # records for the same execution/stage/invocation/persona/input/
        # schema carry the same identity tuple and the same output digest;
        # different inputs produce different identity.
        first = _make_record(value={"summary": "same"})
        second = _make_record(value={"summary": "same"})
        self.assertEqual(_identity_tuple(first), _identity_tuple(second))
        self.assertEqual(first.output_digest, second.output_digest)
        self.assertEqual(first.input_hash, compute_input_hash({"question": "hi"}))
        other_input = _make_record(
            value={"summary": "same"}, arguments={"question": "different"}
        )
        self.assertNotEqual(_identity_tuple(first), _identity_tuple(other_input))
        other_schema = _make_record(
            value={"summary": "same"},
            schema_plan={"rules": {}, "type_tokens": {"summary": "string", "n": "int"}},
        )
        self.assertNotEqual(first.schema_identity, other_schema.schema_identity)

    def test_emj_s03_identical_duplicate_is_idempotent(self) -> None:
        # EMJ-S03: an identical record (same identity tuple, same digest) is
        # an idempotent no-op returning the EXISTING stored record; the
        # journal never grows and never overwrites.
        journal = self._fresh_journal()
        first = journal.record(_make_record(value={"summary": "one"}))
        again = journal.record(_make_record(value={"summary": "one"}))
        self.assertIs(again, first)
        self.assertEqual(len(journal.records()), 1)

    def test_emj_s04_conflicting_duplicate_rejected(self) -> None:
        # EMJ-S04: a conflicting record (same identity tuple, different
        # digest) is rejected loudly; the existing record survives unchanged.
        journal = self._fresh_journal()
        first = journal.record(_make_record(value={"summary": "original"}))
        conflicting = _make_record(value={"summary": "different"})
        self.assertEqual(
            _identity_tuple(first), _identity_tuple(conflicting), "precondition"
        )
        self.assertNotEqual(first.output_digest, conflicting.output_digest)
        with self.assertRaises(JournalConflictError):
            journal.record(conflicting)
        self.assertEqual(len(journal.records()), 1)
        self.assertEqual(journal.records()[0].value, {"summary": "original"})

    def test_emj_s05_stored_value_protected_against_mutation(self) -> None:
        # EMJ-S05: the authoritative stored value is independent of the
        # caller's object graph in BOTH directions — mutating the caller's
        # value after recording, or the retrieved copy after lookup, never
        # changes the recorded value. The record instance itself is frozen.
        journal = self._fresh_journal()
        caller_value = {"summary": "original", "tags": ["kept"]}
        record_in = _make_record(value=dict(caller_value))
        schema_identity = record_in.schema_identity
        journal.record(record_in)
        # Mutating the caller's graph after recording must not touch the
        # authoritative stored value.
        caller_value["tags"].append("mutated")
        caller_value["summary"] = "mutated"
        record = journal.lookup(
            "stage_Invoke",
            0,
            "Analyst",
            "1.0.0",
            compute_input_hash({"question": "hi"}),
            schema_identity,
        )
        self.assertIsNotNone(record)
        self.assertEqual(record.value, {"summary": "original", "tags": ["kept"]})
        record.value["tags"].append("post-retrieval")
        record.value["summary"] = "post-retrieval"
        stored = journal.records()[0]
        self.assertEqual(stored.value, {"summary": "original", "tags": ["kept"]})
        with self.assertRaises(dataclasses.FrozenInstanceError):
            stored.value = "reassigned"

    def test_emj_s06_corruption_detection(self) -> None:
        # EMJ-S06: integrity verification detects a stored record whose value
        # no longer matches its recorded digest.
        journal = self._fresh_journal()
        record = journal.record(_make_record(value={"summary": "intact"}))
        self.assertTrue(journal.verify_integrity(record))
        key = _identity_tuple(record)
        journal._records[key] = dataclasses.replace(record, value={"summary": "tampered"})
        self.assertFalse(journal.verify_integrity(record))
        # Unknown identity also fails verification (never True-by-default).
        self.assertFalse(journal.verify_integrity(_make_record(value={"x": 1})))

    def test_emj_s07_lifetime_and_cleanup(self) -> None:
        # EMJ-S07: journals are created on first record for an execution and
        # released explicitly; after release the scope is empty and the next
        # record creates a NEW journal.
        owner = object()
        execution_id = "trace:LifetimeExec"
        journal = journal_for_execution(execution_id, owner)
        journal.record(
            _make_record(execution_id=execution_id, value={"summary": "s"})
        )
        self.assertEqual(journal_record_count(execution_id, owner), 1)
        release_execution(execution_id)
        self.assertEqual(journal_record_count(execution_id, owner), 0)
        self.assertEqual(journals_for_execution_id(execution_id), [])
        successor = journal_for_execution(execution_id, owner)
        self.assertIsNot(successor, journal)
        self.assertEqual(successor.records(), [])

    def test_emj_s08_no_durable_side_effect(self) -> None:
        # EMJ-S08: the S-1 journal performs no durable I/O. Structural: the
        # module performs no file, path or socket operations. Behavioural:
        # recording and retrieving from a working directory that starts
        # empty leaves the directory empty.
        source = inspect.getsource(aj)
        for token in ("open(", "Path(", "write_text", "os.remove", "socket", "sqlite"):
            self.assertNotIn(token, source)
        journal = self._fresh_journal()
        probe = _make_record(value={"summary": "s"})
        journal.record(probe)
        journal.records()
        journal.lookup(
            probe.stage_id,
            probe.invocation_index,
            probe.persona_name,
            probe.persona_version,
            probe.input_hash,
            probe.schema_identity,
        )
        original_cwd = os.getcwd()
        with tempfile.TemporaryDirectory() as tmp:
            os.chdir(tmp)
            try:
                journal.record(
                    _make_record(value={"summary": "s"}, invocation_index=1)
                )
                journal.records()
            finally:
                os.chdir(original_cwd)
            self.assertEqual(os.listdir(tmp), [])

    def test_emj_s09_no_provider_conversation_memory_dependency(self) -> None:
        # EMJ-S09: the journal is not provider conversation memory — it
        # imports no provider/session machinery and carries no session,
        # conversation, history or message state.
        journal_imports = [
            line.strip()
            for line in inspect.getsource(aj).splitlines()
            if line.strip().startswith(("import ", "from "))
        ]
        for imported in journal_imports:
            self.assertNotIn("provider", imported)
            self.assertNotIn("session", imported)
        journal = self._fresh_journal()
        for attribute in dir(journal):
            lowered = attribute.lower()
            for banned in ("session", "conversation", "history", "message"):
                self.assertNotIn(banned, lowered)

    def test_concurrent_participants_record_race_free(self) -> None:
        # WS5-B parallel participants record through the same dispatch
        # boundary concurrently; identical-duplicate and distinct-record
        # writes are race-free under the journal lock.
        journal = self._fresh_journal()
        barrier = threading.Barrier(8)
        errors: list[Exception] = []

        def _worker(index: int) -> None:
            try:
                barrier.wait()
                journal.record(
                    _make_record(
                        invocation_index=index, value={"summary": f"v{index}"}
                    )
                )
            except Exception as exc:  # noqa: BLE001 - surfaced below
                errors.append(exc)

        threads = [
            threading.Thread(target=_worker, args=(index,)) for index in range(8)
        ]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
        self.assertEqual(errors, [])
        self.assertEqual(len(journal.records()), 8)
# ---------------------------------------------------------------------------


class EMREndToEndIsolation(_JournalCleanupMixin, unittest.TestCase):
    """Execution isolation and WS-3 compatibility through the canonical runtime."""

    def test_e2e_i5_same_scena_executions_are_isolated(self) -> None:
        # E2E-I5: the SAME authored scena executed twice within one process
        # has a deterministic execution identity (trace:EmrI5 twice), yet the
        # two executions record into SEPARATE journals and neither execution
        # can observe the other's accepted output. No cross-execution
        # collision, no silent conflation (determination §3.1/§9).
        result_one = self.run_scena(
            "EmrI5", _SRC_OPAQUE, spy=_spy_for({"mock-llm": "FROM-FIRST"})
        )
        result_two = self.run_scena(
            "EmrI5", _SRC_OPAQUE, spy=_spy_for({"mock-llm": "FROM-SECOND"})
        )
        self.assertEqual(result_one.status, "terminated")
        self.assertEqual(result_two.status, "terminated")
        journals = journals_for_execution_id("trace:EmrI5")
        self.assertEqual(len(journals), 2, "one journal per executing executor")
        values = sorted(record.value for journal in journals for record in journal.records())
        self.assertEqual(values, ["FROM-FIRST", "FROM-SECOND"])
        for journal in journals:
            self.assertEqual(len(journal.records()), 1)

    def test_e2e_i6_s10_existing_persona_execution_and_ws3_binding_unchanged(self) -> None:
        # E2E-I6 / EMJ-S10: journalling is additive — the same persona
        # execution materialises exactly as before and remains consumable
        # through the existing WS-3 declared composition-output model, with
        # unchanged provenance.
        spy = _spy_for({"mock-llm": json.dumps(_STRUCTURED_OUTPUT)})
        result = self.run_scena("EmrI6", _SRC_STRUCTURED, spy=spy)
        self.assertEqual(result.status, "terminated")
        self.assertEqual(result.final_stage_id, "stage_ScenaOutputs")
        invoke = result.accumulated_outputs.get("stage_Invoke") or {}
        self.assertEqual(
            invoke.get("output"), json.dumps(_STRUCTURED_OUTPUT)
        )
        structured = invoke.get("structured") or {}
        self.assertEqual(structured.get("persona"), {"name": "Analyst", "version": "1.0.0"})
        self.assertEqual(structured.get("status"), "success")
        self.assertEqual(structured.get("content"), _STRUCTURED_OUTPUT)
        # WS-3 declared composition output still resolves.
        terminal = result.accumulated_outputs.get("stage_ScenaOutputs") or {}
        self.assertEqual(terminal, {"result": _STRUCTURED_OUTPUT["summary"]})
        # Provenance is unchanged by the journal write.
        provs = _provenances(result)
        self.assertEqual(len(provs), 1)
        self.assertEqual(provs[0]["materialisation"], "validated")
        self.assertEqual(provs[0]["status"], "executed")
        self.assertEqual(provs[0]["persona"], {"name": "Analyst", "version": "1.0.0"})
        # And exactly one journal record was written alongside.
        journal = self.journal_for("EmrI6")
        self.assertEqual(len(journal.records()), 1)
        self.assertEqual(journal.records()[0].value, _STRUCTURED_OUTPUT)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
