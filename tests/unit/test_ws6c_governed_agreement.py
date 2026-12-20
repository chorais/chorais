"""WS6-C M6 — Governed collective agreement (runtime-local deterministic).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-
MILESTONE-EXECUTION-COMMISSION-01 (§3.3 O-R10 activation authority; §13,
Milestone M6) under the accepted design instruments (WS6C scoped design;
M5 Authority checkpoint disposition §5, which directs M6).

Covers the M6 checklist:

* Validation gate: the authored agreement configuration is validated
  BEFORE any member dispatch; absent/empty mapping keeps the WS6-A/B
  ``first_non_empty`` default byte-identical; unknown keys, unsupported
  procedures, explicit-null ``abstain_value``, non-string fields and
  auxiliaries-with-``first_non_empty`` all fail closed with zero dispatches.
* Unanimity: reached only over eligible participants; abstention excluded
  from the denominator; single-participant unanimity; not-reached fails
  explicitly (``runtime.stage.agreement_not_reached``) with NO fallback and
  NO journalled collective result.
* Majority: strict majority (strictly greater than one-half); ties produce
  explicit non-success; abstention shrinks the denominator.
* Dissent: authored ``dissent_field`` evidence is recorded but never blocks
  or reclassifies agreement; non-selection is never misclassified as
  dissent; refused/failed members never influence agreement.
* R-28 interplay: the FIRST decision document supplies the value
  (first-doc-wins); multiple-document members remain eligible.
* Journal integration (M5 disposition §6): the collective result is
  journalled under the ACTUAL procedure — a reached unanimous agreement is
  never journalled as a ``first_non_empty`` decision; the default path
  journals ``first_non_empty``; not-reached journals nothing.
* Component matrix: typed value classification, dissent truthiness,
  eligibility reasons, digest-ordered groups, threshold arithmetic.

Evidence classes (WS6B precedent): canonical-mirror (the accepted
``run_chord`` pipeline with the sole permitted persona-executor injection)
and component (direct evaluation over hand-built participant populations).
A weaker class never satisfies a stronger requirement.

No Chairman, privileged Arbiter, institutional voting, blocking veto or
consensus-engine wiring is exercised or authorised (O-R10; pause #5).
"""

from __future__ import annotations

import json
import unittest

from tests.unit.test_ws5a_persona_dispatch import _Stub
from tests.unit.test_ws5a_persona_e2e import _first_error, _narrow_allowlist, run_mirror
from tests.unit.test_ws6a_cluster_dispatch import _error_code, _stage_executor
from tests.unit.test_ws6c_alias_binding import _cluster_provenance
from tests.unit.test_ws6c_r28_multiple_outputs import _docs_text

from chorais.runtime.accepted_output_journal import (
    journals_for_execution_id,
    output_digest,
    release_execution,
)
from chorais.runtime.errors import PersonaProviderError
from chorais.runtime.persona_executor import PersonaResult
from chorais.runtime.stage_executor import DefaultStageExecutor

_MOCK_DOC = {"verdict": "ship", "dissent": []}


def _doc_dict(verdict: str, dissent: list | None = None) -> dict:
    # Zero/empty-string dissent values are meaningful; only None means absent.
    return {"verdict": verdict, "dissent": dissent if dissent is not None else []}


def _doc(verdict: str, dissent: list | None = None) -> str:
    return json.dumps(_doc_dict(verdict, dissent=dissent))


# ---------------------------------------------------------------------------
# Fixture sources
# ---------------------------------------------------------------------------

_PREAMBLE = """\
persona > cognition Analyst@1.0.0 {
  description: "WS6-C M6 agreement conformance persona (first seat)."
  reasoning_modality: "analytical"
}

persona > config Analyst@1.0.0 {
  io_schema {
    outputs {
      fields {
        verdict: "string"
        dissent: "list"
      }
    }
  }
}

persona > cognition Skeptic@1.0.0 {
  description: "WS6-C M6 agreement conformance persona (second seat)."
  reasoning_modality: "evaluative"
}

persona > config Skeptic@1.0.0 {
  io_schema {
    outputs {
      fields {
        verdict: "string"
        dissent: "list"
      }
    }
  }
}

persona > cognition Echo@1.0.0 {
  description: "WS6-C M6 agreement conformance persona (third seat)."
  reasoning_modality: "synthesising"
}

persona > config Echo@1.0.0 {
  io_schema {
    outputs {
      fields {
        verdict: "string"
        dissent: "list"
      }
    }
  }
}

persona > cognition Explorer@1.0.0 {
  description: "Multiple-output member persona (R-28 interplay)."
  reasoning_modality: "generative"
}

persona > config Explorer@1.0.0 {
  io_multiplicity {
    inputs: "single"
    outputs: "multiple"
    constraints {
      min_outputs: 2
      max_outputs: 3
    }
  }

  io_schema {
    outputs {
      type: "persona_output_list"
      multiplicity: "multiple"

      fields {
        verdict: "string"
        dissent: "list"
      }
    }
  }
}

cluster > cognition DeliberationCluster@1.0.0 {
  description: "WS6-C M6 governed-agreement conformance cluster."
  reasoning_modality: "adjudicative"
}

cluster > config DeliberationCluster@1.0.0 {
@@AGREEMENT@@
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


def _agreement_config(text: str) -> str:
    return "\n".join(f"  {line}" for line in text.splitlines())


def _source(scena_id: str, body: str, agreement: str = "") -> str:
    return (
        _PREAMBLE.replace("@@SCENA_ID@@", scena_id)
        .replace("@@SCENA_BODY@@", body)
        .replace("@@AGREEMENT@@", _agreement_config(agreement) if agreement else "")
    )


def _agreement(procedure: str, *extra: str) -> str:
    """Authored agreement block via the closed cluster-config vocabulary:
    ``consensus_behaviour { agreement { ... } }`` (the grammar's
    ``clusterField`` list is closed; no dedicated ``agreement`` field
    exists)."""
    lines = [
        '  consensus_behaviour {',
        '    agreement {',
        f'      procedure: "{procedure}"',
    ]
    lines.extend(f'      {line}' for line in extra)
    lines.append('    }')
    lines.append('  }')
    return "\n".join(lines)


_UNANIMOUS = _agreement("unanimous_agreement", 'decision_field: "verdict"')

_UNANIMOUS_ABSTAIN = _agreement(
    "unanimous_agreement", 'decision_field: "verdict"', 'abstain_value: "hold"'
)

_UNANIMOUS_DISSENT = _agreement(
    "unanimous_agreement", 'decision_field: "verdict"', 'dissent_field: "dissent"'
)

_MAJORITY = _agreement("majority_agreement", 'decision_field: "verdict"')

_MAJORITY_ABSTAIN = _agreement(
    "majority_agreement",
    'decision_field: "verdict"',
    'abstain_value: "hold"',
    'dissent_field: "dissent"',
)

_TWO_MEMBER_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess")
    persona Skeptic(question: "assess")
    goto End
  }
  stage End {}
"""

_THREE_MEMBER_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess")
    persona Skeptic(question: "assess")
    persona Echo(question: "assess")
    goto End
  }
  stage End {}
"""

_EXPLORER_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Explorer(topic: "explore")
    persona Analyst(question: "assess")
    goto End
  }
  stage End {}
"""


class _JournalCleanupMixin:
    """Release every execution journal created by a test (EMJ-S07 contract)."""

    def setUp(self) -> None:
        super().setUp()
        self._scena_ids: list[str] = []

    def run_scena(self, scena_id: str, body: str, agreement: str, outputs: dict[str, str], **kwargs):
        self._scena_ids.append(scena_id)
        return run_mirror(
            _source(scena_id, body, agreement=agreement),
            filename=f"{scena_id.lower()}.chord",
            spy=_RoutedPersonaExecutor(outputs),
            **kwargs,
        )

    def journal_for(self, scena_id: str):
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


class _RoutedPersonaExecutor:
    """Duck-typed persona-executor injection (the sole permitted run_chord
    difference): per-persona routed outputs, dispatch capture and optional
    provider-gate refusal via the X9.E002 admission diagnostic delta.

    ``compatibility_diagnostics`` is a live-view property so the bridge's
    admission-code detection (a diagnostics-delta scan) observes refusals.
    """

    def __init__(self, outputs: dict[str, str], *, refuse_all: bool = False):
        self._outputs = outputs
        self._refuse_all = refuse_all
        self.captured: list = []
        self._diagnostics: list[dict] = []

    @property
    def compatibility_diagnostics(self) -> list:
        return list(self._diagnostics)

    def execute(self, persona_ir, arguments, context):
        self.captured.append(persona_ir)
        if self._refuse_all:
            self._diagnostics.append({"code": "X9.E002", "call_site": "persona"})
            # PersonaProviderError(provider, model, reason) — the bridge's
            # admission-delta scan classifies this into refusal, not failure.
            raise PersonaProviderError(
                "mock-llm", "mock-model", "refused by narrow governance allowlist"
            )
        name = getattr(persona_ir, "name", "")
        output = self._outputs[name]
        return PersonaResult(
            output=output,
            memory_written=[],
            safety_violations=[],
            provider_metadata={"provider": "mock-llm", "model": "mock-model"},
            logs=[],
        )


def _stage_outputs(result, stage_id: str = "stage_Deliberate") -> dict:
    outputs = result.accumulated_outputs.get(stage_id)
    assert isinstance(outputs, dict), type(outputs)
    return outputs


# ---------------------------------------------------------------------------
# Class A — validation gate (fail-closed BEFORE dispatch; default preserved)
# ---------------------------------------------------------------------------


class TestWs6cAgreementValidationE2E(_JournalCleanupMixin, unittest.TestCase):
    """Authored-agreement validation: unknown keys, unsupported procedures,
    auxiliary misuse and explicit-null abstention fail closed with zero
    dispatches; the absent/empty default stays byte-identical."""

    def test_absent_agreement_default_byte_identical(self) -> None:
        result = self.run_scena(
            "M6ValAbsent",
            _TWO_MEMBER_BODY,
            agreement="",
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        arbitration = outputs["arbitration"]
        self.assertEqual(arbitration["strategy"], "first_non_empty")
        self.assertEqual(
            arbitration["classification"], "deterministic_minimal_arbitration"
        )
        self.assertNotIn("agreement", outputs)

    def test_empty_agreement_mapping_treated_as_absent(self) -> None:
        result = self.run_scena(
            "M6ValEmpty",
            _TWO_MEMBER_BODY,
            agreement="  consensus_behaviour { agreement {} }",
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        self.assertEqual(outputs["arbitration"]["strategy"], "first_non_empty")
        self.assertNotIn("agreement", outputs)

    def test_unknown_keys_fail_closed_before_dispatch(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = run_mirror(
            _source(
                "M6ValUnknown",
                _TWO_MEMBER_BODY,
                agreement=(
                    '  consensus_behaviour {\n    agreement {\n'
                    '      procedure: "unanimous_agreement"\n'
                    '      decision_field: "verdict"\n'
                    '      bogus_key: "x"\n    }\n  }'
                ),
            ),
            filename="m6valunknown.chord",
            spy=routed,
        )
        self._scena_ids.append("M6ValUnknown")
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.authored_agreement_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_unsupported_procedure_fails_explicitly(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = run_mirror(
            _source(
                "M6ValUnsupported",
                _TWO_MEMBER_BODY,
                agreement=(
                    '  consensus_behaviour {\n    agreement {\n'
                    '      procedure: "weighted_vote"\n'
                    '      decision_field: "verdict"\n    }\n  }'
                ),
            ),
            filename="m6valunsupported.chord",
            spy=routed,
        )
        self._scena_ids.append("M6ValUnsupported")
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"],
            "runtime.stage.agreement_procedure_unsupported",
        )
        self.assertEqual(routed.captured, [])

    def test_unanimous_without_decision_field_invalid(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = run_mirror(
            _source(
                "M6ValNoField",
                _TWO_MEMBER_BODY,
                agreement=(
                    '  consensus_behaviour {\n    agreement {\n'
                    '      procedure: "unanimous_agreement"\n    }\n  }'
                ),
            ),
            filename="m6valnofield.chord",
            spy=routed,
        )
        self._scena_ids.append("M6ValNoField")
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.authored_agreement_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_non_string_decision_field_invalid(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = run_mirror(
            _source(
                "M6ValBadField",
                _TWO_MEMBER_BODY,
                agreement=(
                    '  consensus_behaviour {\n    agreement {\n'
                    '      procedure: "unanimous_agreement"\n'
                    "      decision_field: 5\n    }\n  }"
                ),
            ),
            filename="m6valbadfield.chord",
            spy=routed,
        )
        self._scena_ids.append("M6ValBadField")
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.authored_agreement_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_explicit_null_abstain_value_invalid(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = run_mirror(
            _source(
                "M6ValNullAbstain",
                _TWO_MEMBER_BODY,
                agreement=(
                    '  consensus_behaviour {\n    agreement {\n'
                    '      procedure: "unanimous_agreement"\n'
                    '      decision_field: "verdict"\n'
                    '      abstain_value: null\n    }\n  }'
                ),
            ),
            filename="m6valnullabstain.chord",
            spy=routed,
        )
        self._scena_ids.append("M6ValNullAbstain")
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.authored_agreement_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_non_scalar_abstain_value_invalid(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = run_mirror(
            _source(
                "M6ValListAbstain",
                _TWO_MEMBER_BODY,
                agreement=(
                    '  consensus_behaviour {\n    agreement {\n'
                    '      procedure: "unanimous_agreement"\n'
                    '      decision_field: "verdict"\n'
                    '      abstain_value: []\n    }\n  }'
                ),
            ),
            filename="m6vallistabstain.chord",
            spy=routed,
        )
        self._scena_ids.append("M6ValListAbstain")
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.authored_agreement_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_auxiliaries_with_first_non_empty_invalid(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = run_mirror(
            _source(
                "M6ValAuxDefault",
                _TWO_MEMBER_BODY,
                agreement=(
                    '  consensus_behaviour {\n    agreement {\n'
                    '      decision_field: "verdict"\n'
                    '      abstain_value: "hold"\n    }\n  }'
                ),
            ),
            filename="m6valauxdefault.chord",
            spy=routed,
        )
        self._scena_ids.append("M6ValAuxDefault")
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.authored_agreement_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_explicit_first_non_empty_without_auxiliaries_byte_identical(self) -> None:
        result = self.run_scena(
            "M6ValExplicitDefault",
            _TWO_MEMBER_BODY,
            agreement=(
                '  consensus_behaviour {\n    agreement {\n'
                '      procedure: "first_non_empty"\n    }\n  }'
            ),
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        self.assertEqual(outputs["arbitration"]["strategy"], "first_non_empty")
        self.assertEqual(
            outputs["arbitration"]["classification"],
            "deterministic_minimal_arbitration",
        )
        self.assertNotIn("agreement", outputs)


# ---------------------------------------------------------------------------
# Class B — unanimous agreement
# ---------------------------------------------------------------------------


class TestWs6cUnanimousAgreementE2E(_JournalCleanupMixin, unittest.TestCase):
    """Unanimity over eligible participants; abstention excluded from the
    denominator; not-reached fails explicitly with no fallback."""

    def test_unanimity_reached(self) -> None:
        result = self.run_scena(
            "M6UniReached",
            _TWO_MEMBER_BODY,
            agreement=_UNANIMOUS,
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("ship")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        agreement = outputs["agreement"]
        self.assertEqual(agreement["result"], "reached")
        self.assertEqual(agreement["procedure"], "unanimous_agreement")
        self.assertEqual(agreement["agreed_value"], "ship")
        self.assertEqual(agreement["agreed_value_type"], "string")
        arbitration = outputs["arbitration"]
        self.assertEqual(arbitration["strategy"], "unanimous_agreement")
        self.assertEqual(
            arbitration["classification"], "runtime_local_deterministic_agreement"
        )
        self.assertEqual(outputs["selected"]["participant_key"], "persona:Analyst#0")
        self.assertEqual(agreement["eligible_participants"], sorted(
            ["persona:Analyst#0", "persona:Skeptic#1"]
        ))

    def test_unanimity_not_reached_no_fallback(self) -> None:
        result = self.run_scena(
            "M6UniNotReached",
            _TWO_MEMBER_BODY,
            agreement=_UNANIMOUS,
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.agreement_not_reached")
        self.assertEqual(error["metadata"]["procedure"], "unanimous_agreement")
        self.assertEqual(error["metadata"]["decision_field"], "verdict")
        self.assertEqual(
            error["metadata"]["agreement"]["result"], "not_reached"
        )
        provenance = _cluster_provenance(result)
        self.assertEqual(provenance["status"], "agreement_not_reached")
        self.assertEqual(provenance["agreement"]["result"], "not_reached")
        journal = self.journal_for("M6UniNotReached")
        self.assertEqual(journal.collective_results(), [])

    def test_unanimity_abstention_excluded_from_denominator(self) -> None:
        result = self.run_scena(
            "M6UniAbstain",
            _TWO_MEMBER_BODY,
            agreement=_UNANIMOUS_ABSTAIN,
            outputs={"Analyst": _doc("hold"), "Skeptic": _doc("ship")},
        )
        self.assertEqual(result.status, "terminated")
        agreement = _stage_outputs(result)["agreement"]
        self.assertEqual(agreement["result"], "reached")
        self.assertEqual(agreement["agreed_value"], "ship")
        self.assertEqual(
            agreement["abstained_participants"], ["persona:Analyst#0"]
        )
        self.assertEqual(agreement["eligible_participants"], ["persona:Skeptic#1"])
        self.assertEqual(agreement["threshold"]["participants"], 1)
        self.assertEqual(agreement["threshold"]["required"], 1)

    def test_single_member_unanimity(self) -> None:
        body = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess")
    goto End
  }
  stage End {}
"""
        result = self.run_scena(
            "M6UniSingle",
            body,
            agreement=_UNANIMOUS,
            outputs={"Analyst": _doc("ship")},
        )
        self.assertEqual(result.status, "terminated")
        agreement = _stage_outputs(result)["agreement"]
        self.assertEqual(agreement["result"], "reached")
        self.assertEqual(agreement["agreed_value"], "ship")
        self.assertEqual(agreement["threshold"]["participants"], 1)


# ---------------------------------------------------------------------------
# Class C — majority agreement
# ---------------------------------------------------------------------------


class TestWs6cMajorityAgreementE2E(_JournalCleanupMixin, unittest.TestCase):
    """Strict majority over eligible participants; ties produce explicit
    non-success; abstention shrinks the denominator."""

    def test_majority_reached(self) -> None:
        result = self.run_scena(
            "M6MajReached",
            _THREE_MEMBER_BODY,
            agreement=_MAJORITY,
            outputs={
                "Analyst": _doc("ship"),
                "Skeptic": _doc("ship"),
                "Echo": _doc("hold"),
            },
        )
        self.assertEqual(result.status, "terminated")
        agreement = _stage_outputs(result)["agreement"]
        self.assertEqual(agreement["result"], "reached")
        self.assertEqual(agreement["agreed_value"], "ship")
        self.assertEqual(agreement["threshold"]["participants"], 3)
        self.assertEqual(agreement["threshold"]["required"], 2)
        # Non-selection is never misclassified as dissent.
        self.assertEqual(agreement["dissenting_participants"], [])
        selected = _stage_outputs(result)["selected"]
        self.assertEqual(selected["participant_key"], "persona:Analyst#0")
        # ``non_selected`` carries bare output keys (WS6A/WS6B precedent).
        self.assertIn("Echo", selected["non_selected"])

    def test_majority_tie_not_reached(self) -> None:
        result = self.run_scena(
            "M6MajTie",
            _TWO_MEMBER_BODY,
            agreement=_MAJORITY,
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.agreement_not_reached")
        agreement = error["metadata"]["agreement"]
        self.assertEqual(agreement["threshold"]["participants"], 2)
        self.assertEqual(agreement["threshold"]["required"], 2)
        self.assertEqual(agreement["threshold"]["top_group_size"], 1)
        journal = self.journal_for("M6MajTie")
        self.assertEqual(journal.collective_results(), [])

    def test_majority_abstention_shrinks_denominator(self) -> None:
        result = self.run_scena(
            "M6MajAbstain",
            _THREE_MEMBER_BODY,
            agreement=_MAJORITY_ABSTAIN,
            outputs={
                "Analyst": _doc("hold"),
                "Skeptic": _doc("ship"),
                "Echo": _doc("ship"),
            },
        )
        self.assertEqual(result.status, "terminated")
        agreement = _stage_outputs(result)["agreement"]
        self.assertEqual(agreement["result"], "reached")
        self.assertEqual(agreement["agreed_value"], "ship")
        self.assertEqual(
            agreement["abstained_participants"], ["persona:Analyst#0"]
        )
        self.assertEqual(agreement["threshold"]["participants"], 2)
        self.assertEqual(agreement["threshold"]["required"], 2)


# ---------------------------------------------------------------------------
# Class D — dissent evidence and governance refusal
# ---------------------------------------------------------------------------


class TestWs6cDissentAndRefusalE2E(_JournalCleanupMixin, unittest.TestCase):
    """Authored dissent is evidence-only; non-selection is never dissent;
    refused members cannot influence agreement."""

    def test_dissent_recorded_evidence_only(self) -> None:
        result = self.run_scena(
            "M6Dissent",
            _TWO_MEMBER_BODY,
            agreement=_UNANIMOUS_DISSENT,
            outputs={
                "Analyst": _doc("ship"),
                "Skeptic": _doc("ship", dissent=["I object to the verdict"]),
            },
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        agreement = outputs["agreement"]
        self.assertEqual(agreement["result"], "reached")
        self.assertEqual(
            agreement["dissenting_participants"], ["persona:Skeptic#1"]
        )
        self.assertEqual(len(agreement["dissent_entries"]), 1)
        entry = agreement["dissent_entries"][0]
        self.assertEqual(entry["participant_key"], "persona:Skeptic#1")
        self.assertEqual(entry["dissent_field"], "dissent")
        self.assertEqual(entry["dissent_value"], ["I object to the verdict"])
        dissent = outputs["dissent"]
        self.assertTrue(dissent["available"])
        self.assertEqual(dissent["mechanism"], "authored_dissent_field")

    def test_non_selection_is_not_dissent(self) -> None:
        result = self.run_scena(
            "M6NonSelection",
            _THREE_MEMBER_BODY,
            agreement=_MAJORITY_ABSTAIN,
            outputs={
                "Analyst": _doc("ship"),
                "Skeptic": _doc("ship"),
                "Echo": _doc("hold"),
            },
        )
        self.assertEqual(result.status, "terminated")
        agreement = _stage_outputs(result)["agreement"]
        self.assertEqual(agreement["result"], "reached")
        self.assertEqual(agreement["dissenting_participants"], [])
        self.assertEqual(agreement["dissent_entries"], [])
        # Echo's verdict "hold" equals the authored abstain_value: abstained,
        # not ineligible, and never dissent.
        self.assertIn("persona:Echo#2", agreement["abstained_participants"])

    def test_refused_members_cannot_reach_agreement(self) -> None:
        routed = _RoutedPersonaExecutor({}, refuse_all=True)
        result = run_mirror(
            _source("M6Refused", _TWO_MEMBER_BODY, agreement=_UNANIMOUS),
            filename="m6refused.chord",
            spy=routed,
            persona_context_override=_narrow_allowlist,
        )
        self._scena_ids.append("M6Refused")
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.agreement_not_reached")
        agreement = error["metadata"]["agreement"]
        self.assertEqual(agreement["threshold"]["participants"], 0)
        self.assertEqual(agreement["eligible_participants"], [])
        provenance = _cluster_provenance(result)
        arbitration = provenance["arbitration"]
        # Arbitration refusal/failure lists carry bare output keys
        # (WS6A/WS6B precedent).
        self.assertEqual(
            sorted(arbitration["refused_members"]), ["Analyst", "Skeptic"]
        )
        # Dispatch was ATTEMPTED (two calls) and admission-refused at the
        # provider gate — the refusal is governance, not a silent skip.
        self.assertEqual(len(routed.captured), 2)
        # EMJ-W11 precedent: a refused persona produces no accepted-output
        # record, so an all-refused execution journals NOTHING — neither
        # member records nor a collective result.
        #
        # WS-7 M1 reconciliation (commission AUTHORITY-CHORAIS-MVP-ER-01-WS7-
        # M1-CANONICAL-GOVERNANCE-AND-EXECUTION-EVIDENCE-IMPLEMENTATION-
        # COMMISSION-01 §3/§8/§9): governance-refusal evidence (DP-5) is now
        # recorded in the per-execution journal's dedicated governance-
        # evidence namespace, so the journal object itself may exist for an
        # all-refused execution. The EMJ-W11 promise is preserved verbatim:
        # zero accepted-output records, zero collective records. Flagged for
        # Authority ratification at the W7-M1 checkpoint (W7-M1-D12).
        for journal in journals_for_execution_id("trace:M6Refused"):
            self.assertEqual(journal.records(), [])
            self.assertEqual(journal.collective_results(), [])
            self.assertEqual(journal.collective_outcomes(), [])


# ---------------------------------------------------------------------------
# Class E — R-28 multiple-output interplay
# ---------------------------------------------------------------------------


class TestWs6cR28AgreementInterplay(_JournalCleanupMixin, unittest.TestCase):
    """The FIRST decision document supplies the member's decision value
    (first-doc-wins); multiple-document members remain eligible."""

    def test_r28_first_doc_wins_unanimity(self) -> None:
        docs = [_doc_dict("ship"), _doc_dict("hold")]
        result = self.run_scena(
            "M6R28FirstDoc",
            _EXPLORER_BODY,
            agreement=_UNANIMOUS,
            outputs={"Explorer": _docs_text(docs), "Analyst": _doc("ship")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        agreement = outputs["agreement"]
        self.assertEqual(agreement["result"], "reached")
        self.assertEqual(agreement["agreed_value"], "ship")
        self.assertEqual(agreement["eligible_participants"], sorted(
            ["persona:Analyst#1", "persona:Explorer#0"]
        ))
        explorer_decisions = agreement["participant_decisions"]["persona:Explorer#0"]
        self.assertEqual(explorer_decisions["value"], "ship")

    def test_r28_member_references_journal_both_documents(self) -> None:
        docs = [_doc_dict("ship"), _doc_dict("hold")]
        result = self.run_scena(
            "M6R28Journal",
            _EXPLORER_BODY,
            agreement=_UNANIMOUS,
            outputs={"Explorer": _docs_text(docs), "Analyst": _doc("ship")},
        )
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("M6R28Journal")
        record = journal.lookup_collective_result(
            "stage_Deliberate", "unanimous_agreement"
        )
        self.assertIsNotNone(record)
        references = {
            ref["participant_key"]: ref for ref in record.result["member_references"]
        }
        explorer = references["persona:Explorer#0"]
        self.assertEqual(explorer["output_count"], 2)
        self.assertEqual(explorer["multiplicity_mode"], "multiple")
        self.assertEqual(len(explorer["output_digests"]), 2)


# ---------------------------------------------------------------------------
# Class F — journal integration (M5 disposition §6)
# ---------------------------------------------------------------------------


class TestWs6cAgreementJournalE2E(_JournalCleanupMixin, unittest.TestCase):
    """The collective result is journalled under the ACTUAL decision
    procedure: a reached unanimous agreement is never journalled as a
    first_non_empty decision; the default path journals first_non_empty;
    not-reached journals nothing."""

    def test_default_path_journals_first_non_empty(self) -> None:
        result = self.run_scena(
            "M6JrnDefault",
            _TWO_MEMBER_BODY,
            agreement="",
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("M6JrnDefault")
        record = journal.lookup_collective_result(
            "stage_Deliberate", "first_non_empty"
        )
        self.assertIsNotNone(record)
        self.assertEqual(record.result["decision_procedure"], "first_non_empty")
        self.assertIsNone(
            journal.lookup_collective_result("stage_Deliberate", "unanimous_agreement")
        )

    def test_unanimous_journalled_under_actual_procedure(self) -> None:
        result = self.run_scena(
            "M6JrnUnanimous",
            _TWO_MEMBER_BODY,
            agreement=_UNANIMOUS,
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("ship")},
        )
        self.assertEqual(result.status, "terminated")
        journal = self.journal_for("M6JrnUnanimous")
        record = journal.lookup_collective_result(
            "stage_Deliberate", "unanimous_agreement"
        )
        self.assertIsNotNone(record)
        self.assertEqual(record.decision_procedure, "unanimous_agreement")
        self.assertEqual(
            record.result["decision_procedure"], "unanimous_agreement"
        )
        self.assertEqual(
            record.result["selected"]["participant_key"], "persona:Analyst#0"
        )
        arbitration = record.result["collective_provenance"]["arbitration"]
        self.assertEqual(arbitration["strategy"], "unanimous_agreement")
        self.assertEqual(
            arbitration["agreement"]["result"], "reached"
        )
        self.assertIsNone(
            journal.lookup_collective_result("stage_Deliberate", "first_non_empty")
        )


# ---------------------------------------------------------------------------
# Class G — component matrix (direct evaluation over hand-built populations)
# ---------------------------------------------------------------------------


def _participant(
    key: str, verdict: str, dissent: list | None = None
) -> tuple[str, str, dict]:
    return (
        key,
        key.split("#")[0],
        {
            "output": json.dumps(_doc_dict(verdict, dissent=dissent)),
            "structured": {
                "content": _doc_dict(verdict, dissent=dissent)
            },
        },
    )


class TestWs6cAgreementComponentMatrix(unittest.TestCase):
    """Direct component evaluation over hand-built succeeded populations:
    typed classification, dissent truthiness, eligibility reasons, digest
    ordering and threshold arithmetic."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.executor = _stage_executor(_Stub())

    def _evaluate(self, authored: dict, succeeded: list) -> dict:
        result = self.executor._ws6c_evaluate_agreement(authored, succeeded)
        return result

    def test_decision_value_type_matrix(self) -> None:
        from chorais.runtime.stage_executor import _ws6c_decision_value_type

        self.assertEqual(_ws6c_decision_value_type(None), "null")
        self.assertEqual(_ws6c_decision_value_type(True), "boolean")
        self.assertEqual(_ws6c_decision_value_type(1), "integer")
        self.assertEqual(_ws6c_decision_value_type(1.5), "number")
        self.assertEqual(_ws6c_decision_value_type("x"), "string")
        self.assertEqual(_ws6c_decision_value_type({"a": 1}), "object")
        self.assertEqual(_ws6c_decision_value_type([1]), "array")

    def test_truthy_dissent_matrix(self) -> None:
        from chorais.runtime.stage_executor import _ws6c_truthy

        for falsy in (None, False, "", [], {}):
            self.assertFalse(_ws6c_truthy(falsy), repr(falsy))
        for truthy in (0, 0.0, "false", [0], {"a": 1}, True):
            self.assertTrue(_ws6c_truthy(truthy), repr(truthy))

    def test_eligibility_reasons(self) -> None:
        authored = {
            "procedure": "unanimous_agreement",
            "decision_field": "verdict",
            "abstain_value": None,
            "dissent_field": None,
        }
        succeeded = [
            ("persona:A#0", "A", {"output": "opaque"}),
            ("persona:B#1", "B", {"structured": {"content": "scalar"}}),
            ("persona:C#2", "C", {"structured": {"content": {}}}),
        ]
        evidence = self._evaluate(authored, succeeded)["evidence"]
        self.assertEqual(
            evidence["ineligible_participants"]["persona:A#0"],
            "no_structured_output",
        )
        self.assertEqual(
            evidence["ineligible_participants"]["persona:B#1"],
            "content_not_object",
        )
        self.assertEqual(
            evidence["ineligible_participants"]["persona:C#2"],
            "decision_field_absent",
        )
        self.assertEqual(evidence["threshold"]["participants"], 0)
        self.assertEqual(evidence["result"], "not_reached")

    def test_first_doc_wins_multi_doc_content(self) -> None:
        authored = {
            "procedure": "unanimous_agreement",
            "decision_field": "verdict",
            "abstain_value": None,
            "dissent_field": "dissent",
        }
        succeeded = [
            (
                "persona:A#0",
                "A",
                {
                    "output": "docs",
                    "structured": {
                        "content": [
                            {"verdict": "ship", "dissent": []},
                            {"verdict": "hold", "dissent": ["late dissent"]},
                        ]
                    },
                },
            ),
            _participant("persona:B#1", "ship"),
        ]
        outcome = self._evaluate(authored, succeeded)
        self.assertTrue(outcome["reached"])
        evidence = outcome["evidence"]
        self.assertEqual(evidence["agreed_value"], "ship")
        decisions = evidence["participant_decisions"]["persona:A#0"]
        self.assertEqual(decisions["value"], "ship")
        # Dissent is read from the SAME (first) decision document only.
        self.assertEqual(evidence["dissent_entries"], [])

    def test_truthy_dissent_zero_and_false_string(self) -> None:
        authored = {
            "procedure": "unanimous_agreement",
            "decision_field": "verdict",
            "abstain_value": None,
            "dissent_field": "dissent",
        }
        succeeded = [
            _participant("persona:A#0", "ship", dissent=0),
            _participant("persona:B#1", "ship", dissent="false"),
            _participant("persona:C#2", "ship", dissent=[]),
        ]
        evidence = self._evaluate(authored, succeeded)["evidence"]
        self.assertEqual(evidence["result"], "reached")
        self.assertEqual(
            evidence["dissenting_participants"],
            ["persona:A#0", "persona:B#1"],
        )
        by_key = {e["participant_key"]: e for e in evidence["dissent_entries"]}
        self.assertEqual(by_key["persona:A#0"]["dissent_value"], 0)
        self.assertEqual(by_key["persona:B#1"]["dissent_value"], "false")

    def test_digest_ordered_groups(self) -> None:
        authored = {
            "procedure": "majority_agreement",
            "decision_field": "verdict",
            "abstain_value": None,
            "dissent_field": None,
        }
        succeeded = [
            _participant("persona:A#0", "bravo"),
            _participant("persona:B#1", "alpha"),
        ]
        evidence = self._evaluate(authored, succeeded)["evidence"]
        digests = [group["digest"] for group in evidence["groups"]]
        self.assertEqual(digests, sorted(digests))
        by_digest = {group["digest"]: group["value"] for group in evidence["groups"]}
        self.assertEqual(by_digest[output_digest("alpha")], "alpha")
        self.assertEqual(by_digest[output_digest("bravo")], "bravo")

    def test_majority_threshold_n4(self) -> None:
        authored = {
            "procedure": "majority_agreement",
            "decision_field": "verdict",
            "abstain_value": None,
            "dissent_field": None,
        }
        tie = [
            _participant("persona:A#0", "ship"),
            _participant("persona:B#1", "ship"),
            _participant("persona:C#2", "hold"),
            _participant("persona:D#3", "hold"),
        ]
        outcome = self._evaluate(authored, tie)
        self.assertFalse(outcome["reached"])
        self.assertEqual(outcome["evidence"]["threshold"]["required"], 3)
        self.assertEqual(outcome["evidence"]["threshold"]["top_group_size"], 2)

        majority = [
            _participant("persona:A#0", "ship"),
            _participant("persona:B#1", "ship"),
            _participant("persona:C#2", "ship"),
            _participant("persona:D#3", "hold"),
        ]
        outcome = self._evaluate(authored, majority)
        self.assertTrue(outcome["reached"])
        self.assertEqual(outcome["evidence"]["agreed_value"], "ship")
        self.assertEqual(outcome["evidence"]["threshold"]["required"], 3)

    def test_single_participant_unanimity(self) -> None:
        authored = {
            "procedure": "unanimous_agreement",
            "decision_field": "verdict",
            "abstain_value": None,
            "dissent_field": None,
        }
        outcome = self._evaluate(authored, [_participant("persona:A#0", "ship")])
        self.assertTrue(outcome["reached"])
        self.assertEqual(outcome["evidence"]["agreed_value"], "ship")
        self.assertEqual(
            outcome["selected"][0], "persona:A#0"
        )

    def test_abstention_contract(self) -> None:
        authored = {
            "procedure": "unanimous_agreement",
            "decision_field": "verdict",
            "abstain_value": "hold",
            "dissent_field": None,
        }
        succeeded = [
            _participant("persona:A#0", "hold"),
            _participant("persona:B#1", "ship"),
        ]
        evidence = self._evaluate(authored, succeeded)["evidence"]
        self.assertEqual(evidence["abstained_participants"], ["persona:A#0"])
        self.assertEqual(evidence["eligible_participants"], ["persona:B#1"])
        self.assertEqual(evidence["result"], "reached")

    def test_validation_matrix(self) -> None:
        validate = self.executor._ws6c_validate_authored_agreement
        self.assertIsNone(validate(None, "stage_cluster"))
        self.assertIsNone(validate({}, "stage_cluster"))
        invalid = validate({"bogus": "x"}, "stage_cluster")
        self.assertEqual(invalid.status, "error")
        self.assertEqual(
            _error_code(invalid), "runtime.stage.authored_agreement_invalid"
        )
        unsupported = validate(
            {"procedure": "weighted_vote", "decision_field": "verdict"},
            "stage_cluster",
        )
        self.assertEqual(
            _error_code(unsupported),
            "runtime.stage.agreement_procedure_unsupported",
        )
        null_abstain = validate(
            {
                "procedure": "unanimous_agreement",
                "decision_field": "verdict",
                "abstain_value": None,
            },
            "stage_cluster",
        )
        self.assertEqual(_error_code(null_abstain), "runtime.stage.authored_agreement_invalid")
        aux_default = validate({"decision_field": "verdict"}, "stage_cluster")
        self.assertEqual(_error_code(aux_default), "runtime.stage.authored_agreement_invalid")
        contract = validate(
            {
                "procedure": "majority_agreement",
                "decision_field": "verdict",
                "abstain_value": "hold",
                "dissent_field": "dissent",
            },
            "stage_cluster",
        )
        self.assertEqual(
            contract,
            {
                "procedure": "majority_agreement",
                "decision_field": "verdict",
                "abstain_value": "hold",
                "dissent_field": "dissent",
            },
        )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
