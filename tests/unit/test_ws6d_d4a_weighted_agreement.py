"""WS6-D D4a — Explicit weighted agreement and governed veto.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4A-WEIGHTED-AGREEMENT-AND-
GOVERNED-VETO-IMPLEMENTATION-COMMISSION-01 (Instrument 2 of the D3
Acceptance and D4a Progression record), extending the accepted WS6-C
Equal-Voice foundation WITHOUT activating the CCE consensus engine (AC19).

Covers the mandatory D4a acceptance population:

* D4A-F01..F24 — individually evidenced executable fixtures.
* D4A-AC01..AC20 — mapped onto the fixture population (see the per-test
  docstrings; AC20 is the targeted-regression + XM8-attribution evidence
  carried by the milestone report and the interim drift ledger).

Accepted semantics exercised here:

* Explicit member weighting only (``explicit_member_weights``); weights are
  never invented and every declared member reference must carry one
  (F10/F13). Invalid weights (bool/negative/non-finite) fail closed at the
  component validator (F11/F12). Duplicate authored weight keys collapse
  last-wins at IR construction — recorded as a diagnostic qualification,
  not fabricated detection (F14).
* Strict weighted majority over typed decision values; a weighted 50/50 is
  DEADLOCK (``equal_voice_tie``, no implicit tie-break, F03); no threshold
  satisfaction is NO_AGREEMENT (F04); abstention reduces participating
  weight under an authored ``abstain_value`` (F05).
* INV-M1/M3/M4 member-level participation: one participation unit per
  eligible member, the decision value collected from EVERY document with
  digest-agreement participation (conflicting outputs excluded, F09) and
  multiple outputs never multiplying weight (F08).
* Member-level dissent (denominator: eligible non-abstaining members;
  failed/refused members never dissent, non-selection never dissent —
  F06/F07/F19) and the governed veto: only under an explicitly authored
  ``member_dissent_threshold`` policy, only over a REACHED agreement, only
  from the member-level ratio (F16/F17/F18); no authored policy means no
  implicit veto (F21) and a governance-refused member can never veto (F20).
* Valid non-convergence: VETOED, DEADLOCK and NO_AGREEMENT are typed
  outcomes consumable downstream (F22), never stage failures and never
  fabricated selections.
* Journal-backed evidence and replay integrity for the weighted procedure
  (F23) and legacy byte-compatibility of the mode-absent WS6-C pathway
  (F24).

The consensus engine remains UNWIRED (``evaluations.cce.evaluated`` is
False; AC19 pins the engine digest). D4b (CCE wiring) is NOT implemented
here.
"""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

from tests.unit.test_ws5a_persona_dispatch import _Stub, _error_code
from tests.unit.test_ws5a_persona_e2e import _first_error, run_mirror
from tests.unit.test_ws6a_cluster_dispatch import _stage_executor

from chorais.runtime.accepted_output_journal import (
    AcceptedOutputJournal,
    CollectiveResultRecord,
    JournalConflictError,
    journals_for_execution_id,
    output_digest,
    release_execution,
)
from chorais.runtime.errors import PersonaProviderError
from chorais.runtime.persona_executor import PersonaResult


def _doc(verdict: str, dissent: list | None = None) -> str:
    return json.dumps({"verdict": verdict, "dissent": dissent or []})


def _docs_text(docs: list[dict]) -> str:
    """Multiple-mode persona output: newline-joined JSON documents (the
    accepted R-28 document-array carriage)."""
    return "\n".join(json.dumps(doc) for doc in docs)


# ---------------------------------------------------------------------------
# Fixture sources
# ---------------------------------------------------------------------------

_PREAMBLE = """\
persona > cognition Analyst@1.0.0 {
  description: "WS6-D D4a weighted-agreement persona (first seat)."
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
  description: "WS6-D D4a weighted-agreement persona (second seat)."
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
  description: "WS6-D D4a weighted-agreement persona (third seat)."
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
  description: "WS6-D D4a multiple-output deliberation member (INV-M1/M3/M4 evidence)."
  reasoning_modality: "analytical"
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
  description: "WS6-D D4a weighted-agreement conformance cluster."
  reasoning_modality: "adjudicative"
}

cluster > config DeliberationCluster@1.0.0 {
@@DECISION@@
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


def _decision_config(text: str) -> str:
    return "\n".join(f"  {line}" for line in text.splitlines())


def _source(scena_id: str, body: str, decision: str = "") -> str:
    return (
        _PREAMBLE.replace("@@SCENA_ID@@", scena_id)
        .replace("@@SCENA_BODY@@", body)
        .replace("@@DECISION@@", _decision_config(decision) if decision else "")
    )


def _collective_decision(*body_lines: str) -> str:
    lines = ["consensus_behaviour {", "  collective_decision {"]
    lines.extend(body_lines)
    lines.append("  }")
    lines.append("}")
    return "\n".join(lines)


def _weighted_equal_voice(*lines: str) -> str:
    return "\n".join(
        [
            "equal_voice {",
            '  procedure: "weighted_majority"',
            '  decision_field: "verdict"',
            *lines,
            "}",
        ]
    )


def _weighting(*member_lines: str, policy: str = "explicit_member_weights") -> str:
    return "\n".join(
        [
            "weighting {",
            f'  policy: "{policy}"',
            "  members {",
            *(f"    {line}" for line in member_lines),
            "  }",
            "}",
        ]
    )


def _veto(threshold: str) -> str:
    return "\n".join(
        [
            "veto {",
            "  enabled: true",
            '  policy: "member_dissent_threshold"',
            f"  threshold: {threshold}",
            "}",
        ]
    )


def _weighted_config(
    members: tuple[str, ...],
    *,
    abstain: str | None = None,
    veto_threshold: str | None = None,
    dissent_field: bool = False,
) -> str:
    # D4a weighting/veto keys live INSIDE the equal_voice agreement block
    # (the closed WS6D_WEIGHTED_AGREEMENT_KEYS vocabulary), not at the
    # collective_decision level.
    inner = []
    if dissent_field or veto_threshold is not None:
        inner.append('dissent_field: "dissent"')
    if abstain is not None:
        inner.append(f'abstain_value: "{abstain}"')
    inner.append(_weighting(*members))
    if veto_threshold is not None:
        inner.append(_veto(veto_threshold))
    return _collective_decision(
        'mode: "equal_voice"', _weighted_equal_voice(*inner)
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
    persona Explorer(topic: "explore.")
    persona Analyst(question: "assess")
    goto End
  }
  stage End {}
"""

# F22: a calling Scena inspects the typed non-converged outcome through the
# accepted WS-3 single-resolver pathway.
_CONSUME_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess")
    persona Skeptic(question: "assess")
    goto Consume
  }
  stage Consume : persona {
    Echo(question: "${stages.Deliberate.collective_outcome.decision_status}")
    goto End
  }
  stage End {}
"""


class _RoutedPersonaExecutor:
    """Duck-typed persona-executor injection (the sole permitted run_chord
    difference): per-persona routed outputs, dispatch+argument capture,
    per-name provider-gate refusal (X9.E002 diagnostic delta → PersonaProviderError,
    the accepted ws6c refusal mechanism) and per-name schema-failure injection
    (an invalid typed output → persona_output_schema_failed → member failed).
    ``compatibility_diagnostics`` is a live-view property so the bridge's
    admission-delta scan observes refusals.
    """

    def __init__(self, outputs: dict[str, str], *, refuse=(), fail=()):
        self._outputs = outputs
        self._refuse = set(refuse)
        self._fail = set(fail)
        self.captured: list = []
        self._diagnostics: list[dict] = []

    @property
    def compatibility_diagnostics(self) -> list:
        return list(self._diagnostics)

    def execute(self, persona_ir, arguments, context):
        name = getattr(persona_ir, "name", "")
        self.captured.append((persona_ir, dict(arguments or {})))
        if name in self._refuse:
            self._diagnostics.append({"code": "X9.E002", "call_site": "persona"})
            raise PersonaProviderError(
                "mock-llm", "mock-model", "refused by narrow governance allowlist"
            )
        if name in self._fail:
            # Wrong-typed decision field (verdict must be a string): the
            # persona-output schema boundary fails the member explicitly.
            output = json.dumps({"verdict": 42, "dissent": []})
        else:
            output = self._outputs[name]
        return PersonaResult(
            output=output,
            memory_written=[],
            safety_violations=[],
            provider_metadata={"provider": "mock-llm", "model": "mock-model"},
            logs=[],
        )


class _JournalCleanupMixin:
    """Release every execution journal created by a test (EMJ-S07 contract)."""

    def setUp(self) -> None:
        super().setUp()
        self._scena_ids: list[str] = []
        self._last_spy: _RoutedPersonaExecutor | None = None

    def run_scena(
        self,
        scena_id: str,
        body: str,
        decision: str,
        outputs: dict[str, str],
        *,
        refuse=(),
        fail=(),
    ):
        self._scena_ids.append(scena_id)
        self._last_spy = _RoutedPersonaExecutor(
            outputs, refuse=refuse, fail=fail
        )
        return run_mirror(
            _source(scena_id, body, decision=decision),
            filename=f"{scena_id.lower()}.chord",
            spy=self._last_spy,
        )

    def _journal_for(self, scena_id: str) -> AcceptedOutputJournal:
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


def _stage_outputs(result, stage_id: str = "stage_Deliberate") -> dict:
    outputs = result.accumulated_outputs.get(stage_id)
    assert isinstance(outputs, dict), type(outputs)
    return outputs


def _cluster_provenance(result, stage_id: str = "stage_Deliberate") -> dict:
    """Read the collective-decision provenance from the ``stage_end`` event
    metadata (the mirror ``RuntimeResult`` carries no ``stage_locals``)."""
    for event in result.trace:
        if not isinstance(event, dict):
            continue
        metadata = event.get("metadata") or {}
        if (
            event.get("event_kind") == "stage_end"
            and metadata.get("stage_id") == stage_id
            and "cluster_provenance" in metadata
        ):
            return metadata["cluster_provenance"]
    raise AssertionError(f"no cluster_provenance in {stage_id} stage_end event")


def _assert_no_fabricated_selection(test, outputs: dict) -> None:
    test.assertNotIn("output", outputs)
    test.assertNotIn("selected", outputs)
    test.assertNotIn("selected_persona", outputs)


_SHIP_DIGEST = output_digest("ship")
_HOLD_DIGEST = output_digest("hold")


# ---------------------------------------------------------------------------
# D4A-F01..F24 — end-to-end authored Chord execution fixtures
# ---------------------------------------------------------------------------


class TestWs6dD4aFixtureMatrix(_JournalCleanupMixin, unittest.TestCase):
    """Mandatory e2e fixtures over the authored weighted-majority contract.
    Each test maps its AC gate in the docstring."""

    # --- Class A — positive agreement (AC01/AC06/AC07/AC08) ---------------

    def test_f01_explicit_weights_majority_decided(self) -> None:
        """AC01/AC06/AC07/AC08: weights {Analyst: 2, Skeptic: 1} over
        ship/hold reach a strict weighted majority for ``ship`` (support 4,
        total 3); the typed value, applied weighting policy, member weights,
        per-group support weights and total participating weight are all
        addressable."""
        result = self.run_scena(
            "D4aF01",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 2", "Skeptic: 1")),
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 2)
        outputs = _stage_outputs(result)
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["schema_version"], "ws6d-collective-outcome:1.0")
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertTrue(outcome["decision"]["reached"])
        self.assertEqual(outcome["decision"]["value"], "ship")
        self.assertEqual(outcome["decision"]["value_type"], "string")
        self.assertEqual(outcome["resolution"]["result"], "decided")
        self.assertEqual(outcome["eligible_member_count"], 2)
        self.assertEqual(outcome["candidate_count"], 2)
        self.assertEqual(
            outcome["evaluations"], {"cce": {"evaluated": False}}
        )
        agreement = outputs["agreement"]
        self.assertEqual(agreement["result"], "reached")
        self.assertEqual(agreement["agreed_value"], "ship")
        self.assertEqual(agreement["agreed_value_type"], "string")
        weighting = agreement["weighting"]
        self.assertEqual(weighting["policy"], "explicit_member_weights")
        self.assertEqual(weighting["member_weights"], {"Analyst": 2, "Skeptic": 1})
        self.assertEqual(weighting["total_participating_weight"], 3)
        self.assertEqual(
            weighting["support_weights"],
            {_SHIP_DIGEST: 2, _HOLD_DIGEST: 1},
        )
        self.assertEqual(
            weighting["agreement_threshold"], "strict_weighted_majority"
        )
        arbitration = outputs["arbitration"]
        self.assertEqual(arbitration["strategy"], "weighted_majority")
        self.assertEqual(
            arbitration["classification"], "runtime_local_deterministic_agreement"
        )

    def test_f02_weighted_unanimous_agreement(self) -> None:
        """AC01/AC07: a weighted unanimous vote decides with the full
        participating weight behind one candidate."""
        result = self.run_scena(
            "D4aF02",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 1", "Skeptic: 1")),
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("ship")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["candidate_count"], 1)
        weighting = outputs["agreement"]["weighting"]
        self.assertEqual(weighting["support_weights"], {_SHIP_DIGEST: 2})
        self.assertEqual(weighting["total_participating_weight"], 2)

    # --- Class B — valid non-convergence (AC09/AC15/AC16) -----------------

    def test_f03_weighted_fifty_fifty_deadlock(self) -> None:
        """AC09: a weighted 50/50 split produces DEADLOCK with
        ``equal_voice_tie`` — no implicit tie-break, no Arbiter appointment,
        no fabricated selection."""
        result = self.run_scena(
            "D4aF03",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 2", "Skeptic: 2")),
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DEADLOCK")
        self.assertEqual(outcome["reason"]["code"], "equal_voice_tie")
        self.assertEqual(outcome["resolution"]["result"], "unresolved")
        self.assertFalse(outcome["decision"]["reached"])
        _assert_no_fabricated_selection(self, outputs)
        agreement = outputs["agreement"]
        self.assertEqual(agreement["result"], "not_reached")
        self.assertEqual(agreement["weighting"]["total_participating_weight"], 4)
        self.assertEqual(
            agreement["weighting"]["support_weights"],
            {_SHIP_DIGEST: 2, _HOLD_DIGEST: 2},
        )
        provenance = _cluster_provenance(result)
        self.assertEqual(provenance["status"], "collective_decision_not_converged")

    def test_f04_three_way_split_no_agreement(self) -> None:
        """AC08/AC09: a three-way 1/1/1 split satisfies no strict weighted
        majority — NO_AGREEMENT with the full candidate population recorded."""
        result = self.run_scena(
            "D4aF04",
            _THREE_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 1", "Skeptic: 1", "Echo: 1")),
            outputs={
                "Analyst": _doc("ship"),
                "Skeptic": _doc("hold"),
                "Echo": _doc("kill"),
            },
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "NO_AGREEMENT")
        self.assertEqual(
            outcome["reason"]["code"], "weighted_majority_not_reached"
        )
        self.assertFalse(outcome["decision"]["reached"])
        self.assertEqual(outcome["candidate_count"], 3)
        _assert_no_fabricated_selection(self, outputs)
        self.assertEqual(
            outputs["agreement"]["weighting"]["total_participating_weight"], 3
        )

    def test_f05_abstention_reduces_participating_weight(self) -> None:
        """AC10: an authored ``abstain_value`` removes the member from the
        participating population (total weight 2, not 3) while the decision
        is evaluated over the reduced denominator."""
        result = self.run_scena(
            "D4aF05",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(
                ("Analyst: 2", "Skeptic: 1"), abstain="hold"
            ),
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")
        self.assertEqual(outcome["eligible_member_count"], 1)
        agreement = outputs["agreement"]
        self.assertEqual(agreement["abstained_participants"], ["persona:Skeptic#1"])
        self.assertEqual(agreement["eligible_participants"], ["persona:Analyst#0"])
        weighting = agreement["weighting"]
        self.assertEqual(weighting["total_participating_weight"], 2)
        self.assertEqual(weighting["support_weights"], {_SHIP_DIGEST: 2})

    # --- Class C — participation, multiplicity and eligibility ------------

    def test_f06_refused_member_excluded_and_never_dissent(self) -> None:
        """AC11/AC12: a governance-refused member is excluded from the
        agreement, never counted as dissent and never blocks; the remaining
        population still decides."""
        result = self.run_scena(
            "D4aF06",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 1", "Skeptic: 1")),
            outputs={"Skeptic": _doc("ship")},
            refuse=("Analyst",),
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        self.assertEqual(outputs["members"]["Analyst"]["status"], "refused")
        self.assertEqual(outputs["arbitration"]["refused_members"], ["Analyst"])
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["eligible_member_count"], 1)
        self.assertEqual(
            outputs["agreement"]["weighting"]["total_participating_weight"], 1
        )
        self.assertEqual(
            outputs["agreement"]["dissent_ratio"]["dissenting_eligible_members"],
            [],
        )

    def test_f07_failed_member_excluded(self) -> None:
        """AC11: a member whose output fails the persona-output schema
        boundary fails explicitly, is excluded from the agreement and never
        counts as dissent; the remaining member decides."""
        result = self.run_scena(
            "D4aF07",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 1", "Skeptic: 1")),
            outputs={"Skeptic": _doc("ship")},
            fail=("Analyst",),
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        self.assertEqual(outputs["members"]["Analyst"]["status"], "failed")
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["eligible_member_count"], 1)
        dissent_ratio = outputs["agreement"]["dissent_ratio"]
        self.assertEqual(dissent_ratio["numerator"], 0)
        self.assertEqual(dissent_ratio["denominator"], 1)

    def test_f08_multiple_outputs_one_participation(self) -> None:
        """AC04/AC05/INV-M1/M3/M4: a multiple-output member with two
        agreeing documents contributes exactly ONE participation unit at its
        authored weight; group participants count members, not documents."""
        result = self.run_scena(
            "D4aF08",
            _EXPLORER_BODY,
            decision=_weighted_config(("Explorer: 2", "Analyst: 1")),
            outputs={
                "Explorer": _docs_text(
                    [{"verdict": "ship", "dissent": []},
                     {"verdict": "ship", "dissent": []}]
                ),
                "Analyst": _doc("ship"),
            },
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")
        self.assertEqual(outcome["eligible_member_count"], 2)
        self.assertEqual(outcome["candidate_count"], 1)
        weighting = outputs["agreement"]["weighting"]
        self.assertEqual(weighting["member_weights"], {"Explorer": 2, "Analyst": 1})
        self.assertEqual(weighting["total_participating_weight"], 3)
        self.assertEqual(weighting["support_weights"], {_SHIP_DIGEST: 3})
        ship_group = next(
            group
            for group in outputs["agreement"]["groups"]
            if group["value"] == "ship"
        )
        # INV-M4: one participation unit per member despite two documents.
        # Participant keys carry declaration-order indices (Explorer is the
        # first declared member in _EXPLORER_BODY).
        self.assertEqual(len(ship_group["participants"]), 2)
        self.assertEqual(
            sorted(ship_group["participants"]),
            ["persona:Analyst#1", "persona:Explorer#0"],
        )

    def test_f09_conflicting_member_outputs_excluded(self) -> None:
        """AC05/INV-M3: a multiple-output member whose documents disagree is
        excluded with an attributable reason (``conflicting_member_outputs``)
        and contributes no weight; the remaining member decides."""
        result = self.run_scena(
            "D4aF09",
            _EXPLORER_BODY,
            decision=_weighted_config(("Explorer: 2", "Analyst: 1")),
            outputs={
                "Explorer": _docs_text(
                    [{"verdict": "ship", "dissent": []},
                     {"verdict": "hold", "dissent": []}]
                ),
                "Analyst": _doc("ship"),
            },
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        agreement = outputs["agreement"]
        self.assertEqual(
            agreement["ineligible_participants"]["persona:Explorer#0"],
            "conflicting_member_outputs",
        )
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["eligible_member_count"], 1)
        self.assertEqual(
            agreement["weighting"]["total_participating_weight"], 1
        )
        self.assertEqual(agreement["agreed_value"], "ship")

    # --- Class D — validation before dispatch (AC02) -----------------------

    def test_f10_missing_member_weight_fails_before_dispatch(self) -> None:
        """AC02: every declared member requires an explicit weight; the
        missing declaration fails closed BEFORE any member dispatch."""
        spy = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D4aF10",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 1",)),
            outputs={},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_weighting_invalid"
        )
        self.assertIn("Skeptic", error["metadata"]["missing_member_references"])
        assert self._last_spy is not None
        self.assertEqual(self._last_spy.captured, [])

    def test_f13_unknown_member_weight_fails_before_dispatch(self) -> None:
        """AC02: a weight declared for a member that is not part of the
        declared cluster population fails closed with the offending
        reference attributable."""
        result = self.run_scena(
            "D4aF13",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 1", "Nobody: 1")),
            outputs={},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_weighting_invalid"
        )
        self.assertEqual(error["metadata"]["member_reference"], "Nobody")
        self.assertIn(
            "Analyst", error["metadata"]["declared_references"]
        )
        self.assertIn(
            "Skeptic", error["metadata"]["declared_references"]
        )
        assert self._last_spy is not None
        self.assertEqual(self._last_spy.captured, [])

    def test_f14_duplicate_weight_declaration_collapses_last_wins(self) -> None:
        """D4a diagnostic qualification (recorded, not fabricated): duplicate
        authored weight keys collapse deterministically LAST-WINS at AST/IR
        construction BEFORE the validator boundary, so the effective weight
        is the last declaration. The runtime must never silently invent or
        average weights; this test evidences the accepted collapse and the
        qualification is carried in the milestone report."""
        result = self.run_scena(
            "D4aF14",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(
                ("Analyst: 1", "Analyst: 2", "Skeptic: 1")
            ),
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("ship")},
        )
        self.assertEqual(result.status, "terminated")
        weighting = _stage_outputs(result)["agreement"]["weighting"]
        self.assertEqual(
            weighting["member_weights"], {"Analyst": 2, "Skeptic": 1}
        )
        self.assertEqual(weighting["total_participating_weight"], 3)

    def test_f15_invalid_veto_thresholds_fail_before_dispatch(self) -> None:
        """AC02/AC14: veto thresholds outside (0, 1] fail closed at the
        pre-dispatch validator (both an above-1 and a zero threshold)."""
        for scena_id, threshold in (("D4aF15a", "1.5"), ("D4aF15b", "0")):
            with self.subTest(threshold=threshold):
                result = self.run_scena(
                    scena_id,
                    _TWO_MEMBER_BODY,
                    decision=_weighted_config(
                        ("Analyst: 1", "Skeptic: 1"), veto_threshold=threshold
                    ),
                    outputs={},
                )
                self.assertEqual(result.status, "error")
                error = _first_error(result)
                self.assertEqual(
                    error["code"],
                    "runtime.stage.collective_decision_veto_invalid",
                )
                assert self._last_spy is not None
                self.assertEqual(self._last_spy.captured, [])

    # --- Class E — dissent and governed veto (AC12/AC13/AC14/AC15) --------

    def test_f16_dissent_below_veto_threshold_no_veto(self) -> None:
        """AC12/AC13/AC15: explicit member dissent below the authored
        threshold is recorded as attributable evidence but does not veto a
        reached agreement (ratio 1/3 < 0.66)."""
        result = self.run_scena(
            "D4aF16",
            _THREE_MEMBER_BODY,
            decision=_weighted_config(
                ("Analyst: 1", "Skeptic: 1", "Echo: 1"),
                veto_threshold="0.66",
            ),
            outputs={
                "Analyst": _doc("ship"),
                "Skeptic": _doc("ship", ["objection"]),
                "Echo": _doc("ship"),
            },
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        agreement = outputs["agreement"]
        self.assertEqual(len(agreement["dissent_entries"]), 1)
        self.assertEqual(
            agreement["dissent_entries"][0]["participant_key"],
            "persona:Skeptic#1",
        )
        dissent_ratio = agreement["dissent_ratio"]
        self.assertEqual(dissent_ratio["numerator"], 1)
        self.assertEqual(dissent_ratio["denominator"], 3)
        dissent_ratio_ratio = dissent_ratio["ratio"]
        assert dissent_ratio_ratio is not None
        self.assertLess(dissent_ratio_ratio, 0.66)
        self.assertEqual(agreement["veto"]["status"], "not_triggered")
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["agreement"]["veto_status"], "not_triggered")
        # The outcome's agreement summary carries the dissent RATIO as a
        # scalar addressable field; the full numerator/denominator evidence
        # remains at the stage ``agreement`` level (asserted above).
        outcome_dissent_ratio = outcome["agreement"]["dissent_ratio"]
        assert outcome_dissent_ratio is not None
        self.assertLess(outcome_dissent_ratio, 0.66)

    def test_f17_member_dissent_meets_threshold_vetoed(self) -> None:
        """AC15: member-level dissent at/above the authored threshold over a
        REACHED agreement yields VETOED — a valid non-converged outcome with
        explicit attribution, no fabricated selection and the reached
        agreement preserved as evidence."""
        result = self.run_scena(
            "D4aF17",
            _THREE_MEMBER_BODY,
            decision=_weighted_config(
                ("Analyst: 1", "Skeptic: 1", "Echo: 1"),
                veto_threshold="0.66",
            ),
            outputs={
                "Analyst": _doc("ship"),
                "Skeptic": _doc("ship", ["objection"]),
                "Echo": _doc("ship", ["objection"]),
            },
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "VETOED")
        self.assertEqual(
            outcome["reason"]["code"], "member_dissent_threshold_met"
        )
        self.assertEqual(outcome["resolution"]["result"], "vetoed")
        self.assertFalse(outcome["decision"]["reached"])
        # The agreement itself was reached; the veto is a separate, recorded
        # institutional outcome — never conflated with the agreement result.
        agreement = outputs["agreement"]
        self.assertEqual(agreement["result"], "reached")
        self.assertEqual(agreement["agreed_value"], "ship")
        self.assertTrue(agreement["veto"]["triggered"])
        self.assertEqual(
            agreement["dissent_ratio"]["dissenting_eligible_members"],
            ["persona:Echo#2", "persona:Skeptic#1"],
        )
        _assert_no_fabricated_selection(self, outputs)
        provenance = _cluster_provenance(result)
        self.assertEqual(provenance["status"], "collective_decision_not_converged")

    def test_f18_member_level_dissent_ratio_is_authoritative(self) -> None:
        """AC13 (D0 INV-M2): the member-level dissent ratio is calculated
        from the FIRST decision-bearing document of each member — dissent
        appearing only in a non-decision document is not member dissent. The
        member-level ratio (0/2) is authoritative for the institutional
        veto even where a document-level ratio would differ."""
        result = self.run_scena(
            "D4aF18",
            _EXPLORER_BODY,
            decision=_weighted_config(
                ("Explorer: 1", "Analyst: 1"), veto_threshold="0.5"
            ),
            outputs={
                "Explorer": _docs_text(
                    [{"verdict": "ship", "dissent": []},
                     {"verdict": "ship", "dissent": ["note"]}]
                ),
                "Analyst": _doc("ship"),
            },
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        agreement = outputs["agreement"]
        self.assertEqual(agreement["dissent_entries"], [])
        dissent_ratio = agreement["dissent_ratio"]
        self.assertEqual(dissent_ratio["numerator"], 0)
        self.assertEqual(dissent_ratio["denominator"], 2)
        self.assertEqual(dissent_ratio["ratio"], 0.0)
        self.assertEqual(agreement["veto"]["status"], "not_triggered")
        self.assertEqual(
            outputs["collective_outcome"]["decision_status"], "DECIDED"
        )

    def test_f19_non_selection_is_not_dissent(self) -> None:
        """AC12: losing a vote is not dissent; the non-selected member is
        classified as NOT-dissent in the honest dissent record."""
        result = self.run_scena(
            "D4aF19",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 2", "Skeptic: 1")),
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        agreement = outputs["agreement"]
        self.assertEqual(agreement["dissenting_participants"], [])
        dissent = outputs["dissent"]
        self.assertIn("Skeptic", dissent["not_dissent"]["non_selected_members"])
        self.assertEqual(
            outputs["collective_outcome"]["decision_status"], "DECIDED"
        )

    def test_f20_governance_refused_member_cannot_veto(self) -> None:
        """AC14/AC11: a refused member can neither vote nor veto; an authored
        veto policy evaluates only over the eligible non-refused population."""
        result = self.run_scena(
            "D4aF20",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(
                ("Analyst: 1", "Skeptic: 1"), veto_threshold="0.66"
            ),
            outputs={"Skeptic": _doc("ship")},
            refuse=("Analyst",),
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        agreement = outputs["agreement"]
        self.assertEqual(outputs["members"]["Analyst"]["status"], "refused")
        dissent_ratio = agreement["dissent_ratio"]
        self.assertEqual(dissent_ratio["numerator"], 0)
        self.assertEqual(dissent_ratio["denominator"], 1)
        self.assertEqual(agreement["veto"]["status"], "not_triggered")
        self.assertEqual(
            outputs["collective_outcome"]["decision_status"], "DECIDED"
        )

    def test_f21_no_authored_veto_policy_no_implicit_veto(self) -> None:
        """AC14: without an authored veto policy there is no implicit veto
        and no automatic blocking authority for a dissenting member — the
        recorded status is ``no_authored_veto_policy``."""
        result = self.run_scena(
            "D4aF21",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 2", "Skeptic: 1")),
            outputs={
                "Analyst": _doc("ship", ["veto-claim"]),
                "Skeptic": _doc("hold"),
            },
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        agreement = outputs["agreement"]
        veto = agreement["veto"]
        self.assertFalse(veto["authored"])
        self.assertIsNone(veto["policy"])
        self.assertEqual(veto["status"], "no_authored_veto_policy")
        self.assertFalse(veto["triggered"])
        # Without an authored ``dissent_field`` member dissent is NOT
        # attributable (dissent is never inferred — commission §6.1), so the
        # Analyst's emitted veto claim produces no dissent evidence and no
        # blocking authority.
        self.assertEqual(len(agreement["dissent_entries"]), 0)
        self.assertEqual(
            outputs["collective_outcome"]["decision_status"], "DECIDED"
        )

    # --- Class F — downstream consumption, journal and legacy (AC17/AC18) --

    def test_f22_downstream_scena_inspects_unresolved_outcome(self) -> None:
        """AC17: a calling Scena consumes a typed non-converged outcome
        (DEADLOCK) through the accepted WS-3 single-resolver reference and
        the resolved value reaches the downstream dispatch boundary."""
        result = self.run_scena(
            "D4aF22",
            _CONSUME_BODY,
            decision=_weighted_config(("Analyst: 1", "Skeptic: 1")),
            outputs={
                "Analyst": _doc("ship"),
                "Skeptic": _doc("hold"),
                "Echo": _doc("ack"),
            },
        )
        self.assertEqual(result.status, "terminated")
        assert self._last_spy is not None
        echo_dispatches = [
            args
            for persona_ir, args in self._last_spy.captured
            if getattr(persona_ir, "name", "") == "Echo"
        ]
        self.assertEqual(len(echo_dispatches), 1)
        self.assertEqual(echo_dispatches[0].get("question"), "DEADLOCK")

    def test_f23_journal_backed_weighted_decision_and_replay(self) -> None:
        """AC18: a reached weighted decision is journalled under its ACTUAL
        procedure (``weighted_majority``, never reclassified), the recorded
        digest is reproducible from the recorded payload, lookups are
        idempotent and component replay integrity is fail-closed (idempotent
        duplicates, loud conflicts, deep-copy isolation)."""
        result = self.run_scena(
            "D4aF23",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 2", "Skeptic: 1")),
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        journal = self._journal_for("D4aF23")
        collective = journal.lookup_collective_result(
            "stage_Deliberate", "weighted_majority"
        )
        self.assertIsNotNone(collective)
        assert collective is not None
        self.assertEqual(collective.result["decision_procedure"], "weighted_majority")
        self.assertEqual(
            output_digest(collective.result), collective.result_digest
        )
        # Non-DECIDED outcomes are not journalled (M6 precedent): the
        # DEADLOCK fixture's journal carries no collective record.
        deadlock_result = self.run_scena(
            "D4aF23b",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 1", "Skeptic: 1")),
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(deadlock_result.status, "terminated")
        deadlock_journal = self._journal_for("D4aF23b")
        self.assertEqual(deadlock_journal.collective_results(), [])

        # Component replay integrity (accepted-output journal contract).
        component_journal = AcceptedOutputJournal("trace:D4aF23Component")
        payload = {
            "decision_procedure": "weighted_majority",
            "selected": {"participant_key": "persona:Analyst#0"},
        }
        record = CollectiveResultRecord(
            execution_id="trace:D4aF23Component",
            stage_id="stage_Deliberate",
            decision_procedure="weighted_majority",
            result_digest=output_digest(payload),
            result=payload,
        )
        first = component_journal.record_collective_result(record)
        again = component_journal.record_collective_result(record)
        self.assertEqual(first.result_digest, again.result_digest)
        with self.assertRaises(JournalConflictError):
            component_journal.record_collective_result(
                CollectiveResultRecord(
                    execution_id="trace:D4aF23Component",
                    stage_id="stage_Deliberate",
                    decision_procedure="weighted_majority",
                    result_digest=output_digest({"changed": True}),
                    result={"changed": True},
                )
            )
        handed = component_journal.lookup_collective_result(
            "stage_Deliberate", "weighted_majority"
        )
        assert handed is not None
        handed.result["selected"]["participant_key"] = "mutated"
        stored = component_journal.lookup_collective_result(
            "stage_Deliberate", "weighted_majority"
        )
        assert stored is not None
        self.assertEqual(
            stored.result["selected"]["participant_key"], "persona:Analyst#0"
        )

    def test_f24_legacy_mode_absent_cluster_byte_compatible(self) -> None:
        """AC03/AC19: a mode-absent ``consensus_behaviour { agreement }``
        cluster keeps the accepted WS6-C pathway — no weighting, no veto, no
        dissent ratio, no collective_outcome key and no CCE evaluation."""
        result = self.run_scena(
            "D4aF24",
            _TWO_MEMBER_BODY,
            # The accepted legacy WS6-C carriage is ``consensus_behaviour {
            # agreement }`` (agreement DIRECTLY under consensus_behaviour);
            # the ``collective_decision`` wrapper is the D0 mode-based
            # carriage and is not part of the legacy pathway.
            decision=(
                "consensus_behaviour {\n"
                "  agreement {\n"
                "    procedure: \"majority_agreement\"\n"
                "    decision_field: \"verdict\"\n"
                "  }\n"
                "}"
            ),
            outputs={"Analyst": _doc("ship"), "Skeptic": _doc("ship")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        self.assertNotIn("collective_outcome", outputs)
        agreement = outputs["agreement"]
        self.assertEqual(agreement["procedure"], "majority_agreement")
        self.assertEqual(agreement["result"], "reached")
        self.assertNotIn("weighting", agreement)
        self.assertNotIn("dissent_ratio", agreement)
        self.assertNotIn("veto", agreement)
        self.assertEqual(
            outputs["arbitration"]["classification"],
            "runtime_local_deterministic_agreement",
        )


# ---------------------------------------------------------------------------
# Component matrix — validator arithmetic, evaluator determinism, CCE pin
# ---------------------------------------------------------------------------


class TestWs6dD4aComponentMatrix(unittest.TestCase):
    """Direct component evaluation over hand-built populations: closed
    weight validation (F11/F12), typed decision projection, deterministic
    evaluation under input permutation (AC16), NO_AGREEMENT arithmetic and
    the unwired consensus engine pin (AC19)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.executor = _stage_executor(_Stub())

    @staticmethod
    def _participant(key: str, value):
        return (
            key,
            key.split(":")[1].split("#")[0],
            {"structured": {"content": {"verdict": value, "dissent": []}}},
        )

    @staticmethod
    def _authored(
        weights: dict[str, int | float],
        *,
        veto: dict | None = None,
        dissent_field: str | None = None,
    ) -> dict:
        authored = {
            "procedure": "weighted_majority",
            "decision_field": "verdict",
            "dissent_field": dissent_field,
            "weighting": {"policy": "explicit_member_weights", "members": dict(weights)},
            "veto": veto,
        }
        return authored

    def _evaluate(self, authored: dict, succeeded: list) -> dict:
        member_reference_by_index = {
            index: self._participant(key, "x")[1]
            for index, (key, _, _) in enumerate(succeeded)
        }
        return self.executor._ws6d_evaluate_weighted_agreement(
            authored, succeeded, member_reference_by_index
        )

    def test_f11_invalid_weight_values_fail_closed(self) -> None:
        """F11 (component route — the Chord grammar carries no negative
        numeric literal, so the negative-weight path is exercised directly
        at the validator boundary): negative weights fail closed with the
        ``_weighting_invalid`` classification."""
        validate = self.executor._ws6d_validate_weighted_agreement
        negative = validate(
            self._authored({"A": -1}), "stage_Deliberate", {"A": 1}
        )
        self.assertEqual(negative.status, "error")
        self.assertEqual(
            _error_code(negative),
            "runtime.stage.collective_decision_weighting_invalid",
        )
        boolean = validate(self._authored({"A": True}), "stage_Deliberate", {"A": 1})
        self.assertEqual(
            _error_code(boolean),
            "runtime.stage.collective_decision_weighting_invalid",
        )

    def test_f12_non_finite_weights_fail_closed(self) -> None:
        """F12 (component route — NaN/Inf are not authorable literals):
        non-finite weights fail closed."""
        validate = self.executor._ws6d_validate_weighted_agreement
        for bad in (float("nan"), float("inf")):
            with self.subTest(weight=bad):
                invalid = validate(
                    self._authored({"A": bad}), "stage_Deliberate", {"A": 1}
                )
                self.assertEqual(invalid.status, "error")
                self.assertEqual(
                    _error_code(invalid),
                    "runtime.stage.collective_decision_weighting_invalid",
                )

    def test_component_validator_contract(self) -> None:
        """AC02 (component support): the valid authored contract round-trips;
        missing weighting, unknown weighting keys, an inert veto declaration
        and a veto without a dissent field each fail closed."""
        validate = self.executor._ws6d_validate_weighted_agreement
        contract = validate(
            self._authored(
                {"A": 2, "B": 1},
                veto={
                    "enabled": True,
                    "policy": "member_dissent_threshold",
                    "threshold": 0.66,
                },
                dissent_field="dissent",
            ),
            "stage_Deliberate",
            {"A": 1, "B": 1},
        )
        self.assertEqual(
            contract,
            {
                "procedure": "weighted_majority",
                "decision_field": "verdict",
                "abstain_value": None,
                "dissent_field": "dissent",
                "weighting": {
                    "policy": "explicit_member_weights",
                    "members": {"A": 2, "B": 1},
                },
                "veto": {
                    "enabled": True,
                    "policy": "member_dissent_threshold",
                    "threshold": 0.66,
                },
            },
        )
        missing = validate({}, "stage_Deliberate", {"A": 1})
        self.assertEqual(
            _error_code(missing),
            "runtime.stage.collective_decision_invalid",
        )
        missing_weighting = validate(
            {"procedure": "weighted_majority", "decision_field": "verdict"},
            "stage_Deliberate",
            {"A": 1},
        )
        self.assertEqual(
            _error_code(missing_weighting),
            "runtime.stage.collective_decision_weighting_invalid",
        )
        inert_veto = validate(
            self._authored(
                {"A": 1},
                veto={"enabled": False, "policy": "member_dissent_threshold",
                      "threshold": 0.5},
                dissent_field="dissent",
            ),
            "stage_Deliberate",
            {"A": 1},
        )
        self.assertEqual(
            _error_code(inert_veto),
            "runtime.stage.collective_decision_veto_invalid",
        )
        veto_without_dissent = validate(
            self._authored(
                {"A": 1},
                veto={
                    "enabled": True,
                    "policy": "member_dissent_threshold",
                    "threshold": 0.5,
                },
            ),
            "stage_Deliberate",
            {"A": 1},
        )
        self.assertEqual(
            _error_code(veto_without_dissent),
            "runtime.stage.collective_decision_veto_invalid",
        )

    def test_ac16_deterministic_under_input_permutation(self) -> None:
        """AC16: candidate discovery order never determines the winner —
        permuting the succeeded population yields identical evidence and the
        same selected identity."""
        authored = self._authored({"A": 1, "B": 2, "C": 1})
        succeeded = [
            self._participant("persona:A#0", "ship"),
            self._participant("persona:B#1", "hold"),
            self._participant("persona:C#2", "hold"),
        ]
        member_reference_by_index = {0: "A", 1: "B", 2: "C"}
        forward = self.executor._ws6d_evaluate_weighted_agreement(
            authored, succeeded, member_reference_by_index
        )
        reversed_succeeded = list(reversed(succeeded))
        backward = self.executor._ws6d_evaluate_weighted_agreement(
            authored, reversed_succeeded, member_reference_by_index
        )
        self.assertEqual(
            json.dumps(forward["evidence"], sort_keys=True),
            json.dumps(backward["evidence"], sort_keys=True),
        )
        self.assertEqual(forward["decision_status"], "DECIDED")
        self.assertEqual(forward["evidence"]["agreed_value"], "hold")
        selected_key = forward["selected"][0]
        self.assertEqual(selected_key, backward["selected"][0])
        # The selected identity is deterministic — sorted participant keys.
        self.assertEqual(selected_key, "persona:B#1")

    def test_component_three_way_no_agreement(self) -> None:
        """AC08/AC09 (component support): three equally weighted candidates
        satisfy no strict weighted majority."""
        result = self._evaluate(
            self._authored({"A": 1, "B": 1, "C": 1}),
            [
                self._participant("persona:A#0", "ship"),
                self._participant("persona:B#1", "hold"),
                self._participant("persona:C#2", "kill"),
            ],
        )
        self.assertEqual(result["decision_status"], "NO_AGREEMENT")
        self.assertEqual(
            result["reason_code"], "weighted_majority_not_reached"
        )
        self.assertFalse(result["reached"])
        self.assertIsNone(result["selected"])
        self.assertEqual(result["evidence"]["threshold"]["participants"], 3)
        self.assertEqual(
            result["evidence"]["threshold"]["total_participating_weight"], 3
        )

    def test_component_integer_typed_decision_projection(self) -> None:
        """AC06 (component support): non-string typed decision values keep
        their type through the weighted projection."""
        result = self._evaluate(
            self._authored({"A": 1, "B": 2}),
            [
                self._participant("persona:A#0", 1),
                self._participant("persona:B#1", 1),
            ],
        )
        self.assertEqual(result["decision_status"], "DECIDED")
        self.assertEqual(result["evidence"]["agreed_value"], 1)
        self.assertEqual(result["evidence"]["agreed_value_type"], "integer")

    def test_ac19_cce_engine_unchanged_and_unwired(self) -> None:
        """AC19: the consensus engine is untouched (digest pin) and the
        weighted pathway never evaluates it (e2e: ``evaluations.cce`` is
        ``{"evaluated": False}``, asserted in F01)."""
        engine_path = (
            Path(__file__).resolve().parents[2]
            / "cognition"
            / "consensus"
            / "engine.py"
        )
        digest = hashlib.sha256(engine_path.read_bytes()).hexdigest()
        self.assertEqual(
            digest,
            "e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f",
        )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
