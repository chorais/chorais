"""WS6-D D5 — Multi-round deliberation, Chairman procedure, appointed Arbiter
and governed conflict resolution.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D5-MULTIROUND-DELIBERATION-
IMPLEMENTATION-PLAN-AND-ACCEPTANCE-01 (adopted four-increment plan D5-I1..I4),
extending the accepted D4b three-mode foundation WITHOUT activating any
institutional authority that was never authored.

Covers the mandatory D5 acceptance population:

* DS-01..DS-18 — individually evidenced executable fixtures, mapped onto
  the acceptance gates D5-01..D5-18 (18/18 required; see the per-test
  docstrings). DS-17/DS-18 are the preservation pins: the CCE engine
  digest and the frozen XM8 lockdown manifest.
* Component evidence for the D5 institutional validation additions
  (dual-form Chairman/Arbiter appointments, closed permission
  vocabularies, duplicate/unknown/missing permission failure) — the
  authored Chord mapValue carriage carries one permission per appointment,
  so list-form authority is exercised through the programmatic contract
  shape exactly as the D1 reserved-carriage component route does.

Accepted semantics exercised here:

* Round identity is zero-based (plan §5): the initial evaluation is
  round 0 and a three-round ceiling permits rounds 0, 1 and 2 — never
  four evaluations (DS-01). Rounds are deterministic and attributable
  (DS-02, DS-15); governance is revalidated before every round, so a
  member refused after round 0 makes zero round-1 provider calls (DS-03).
* Member revisions keep one logical member identity across rounds with
  immutable earlier evidence and distinct round attribution (DS-04).
* The Chairman is procedural only: an appointed ``manage_rounds``
  Chairman convenes continuation rounds (DS-05) but never casts a vote,
  never vetoes and never adjudicates (DS-06, DS-10).
* The Arbiter requires an explicit appointment AND an authority covering
  the presented conflict class: an authorised adjudication resolves the
  conflict with attributable typed evidence and rationale (DS-08); a
  class outside the declared authority keeps the unresolved outcome
  VERBATIM with explicit not-authorised evidence (DS-06, and the
  MODEL_CONFLICT supplement); a refused or absent Arbiter produces
  AUTHORITY_UNAVAILABLE with no substitute and no implicit fallback
  (DS-09); an authored max_rounds is inert under the single-evaluation
  arbiter strategy.
* Governance refusal is binding everywhere: a refused member is excluded
  from CCE candidates, Equal-Voice eligibility and any veto or Arbiter
  authority (DS-03, DS-09, DS-14).
* Valid non-convergence: CEILING_EXCEEDED (DS-01, DS-12, DS-13) and
  ESCALATED (escalation supplement) are completed collective execution
  outcomes consumable downstream through the accepted WS-3 single
  resolver — never stage failures, never fabricated decisions.
* Legacy compatibility: without D5 deliberation configuration the
  accepted WS6-C/D4a/D4b behaviour is byte-compatible — fail_explicit
  publishes the unresolved outcome with NO deliberation evidence at all
  (DS-10, DS-16).

Preservation boundaries exercised here: the CCE engine remains
byte-identical (DS-17) and the XM8 lockdown manifest remains untouched at
399 members (DS-18).
"""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

from tests.unit.test_ws5a_persona_dispatch import _Stub
from tests.unit.test_ws5a_persona_e2e import _first_error, run_mirror
from tests.unit.test_ws6a_cluster_dispatch import _stage_executor
from tests.unit.test_ws6d_d4a_weighted_agreement import (
    _JournalCleanupMixin,
    _THREE_MEMBER_BODY,
    _TWO_MEMBER_BODY,
    _collective_decision,
    _cluster_provenance,
    _doc,
    _source,
    _stage_outputs,
    _weighted_equal_voice,
    _weighting,
)
from tests.unit.test_ws6d_d4b_cce_integration import (
    _AUTHORISED_CCE,
    _EV_MAJORITY,
    _PROJECTION_VERDICT,
    _both,
    _cce_only,
    _sdoc,
)
from chorais.runtime.errors import PersonaProviderError
from chorais.runtime.persona_executor import PersonaResult
from chorais.runtime.stage_executor import StageResult

_XM8_MANIFEST_SHA256 = (
    "88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922"
)
_CCE_ENGINE_SHA256 = (
    "e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f"
)


# ---------------------------------------------------------------------------
# Round-aware persona-executor injection
# ---------------------------------------------------------------------------
class _RoundRoutedPersonaExecutor:
    """Duck-typed persona-executor injection (the sole permitted run_chord
    difference) with ROUND-AWARE governance refusal: per-persona routed
    outputs (a list is consumed per successful call in declaration order
    and the last entry repeats when exhausted), dispatch+argument capture
    INCLUDING refused dispatches, per-name refusal from an authored call
    threshold (refusal when the prior successful-call count reaches the
    threshold — the refused call itself never completes), and an explicit
    provider-call counter incremented only on COMPLETED provider requests
    (DS-03 wire-call evidence)."""

    def __init__(
        self,
        outputs: dict[str, str | list[str]],
        *,
        refuse=(),
        fail=(),
        refuse_from_round: dict[str, int] | None = None,
    ):
        self._outputs = outputs
        self._refuse = set(refuse)
        self._fail = set(fail)
        self._refuse_from_round = dict(refuse_from_round or {})
        self.captured: list = []
        self.provider_requests = 0
        self.provider_requests_by_name: dict[str, int] = {}
        self._completed_calls: dict[str, int] = {}
        self._diagnostics: list[dict] = []

    @property
    def compatibility_diagnostics(self) -> list:
        return list(self._diagnostics)

    def execute(self, persona_ir, arguments, context):
        name = getattr(persona_ir, "name", "")
        self.captured.append((persona_ir, dict(arguments or {})))
        call_index = self._completed_calls.get(name, 0)
        threshold = self._refuse_from_round.get(name)
        if name in self._refuse or (
            threshold is not None and call_index >= threshold
        ):
            self._diagnostics.append({"code": "X9.E002", "call_site": "persona"})
            raise PersonaProviderError(
                "mock-llm", "mock-model", "refused by narrow governance allowlist"
            )
        self._completed_calls[name] = call_index + 1
        self.provider_requests += 1
        self.provider_requests_by_name[name] = (
            self.provider_requests_by_name.get(name, 0) + 1
        )
        if name in self._fail:
            # Wrong-typed decision field: the persona-output schema boundary
            # fails the member explicitly.
            output = json.dumps({"verdict": 42, "dissent": []})
        else:
            spec = self._outputs.get(name)
            if isinstance(spec, list):
                output = spec[min(call_index, len(spec) - 1)]
            elif spec is None:
                output = json.dumps({"verdict": "ack", "dissent": []})
            else:
                output = spec
        return PersonaResult(
            output=output,
            memory_written=[],
            safety_violations=[],
            provider_metadata={"provider": "mock-llm", "model": "mock-model"},
            logs=[],
        )


def _capture_names(spy: _RoundRoutedPersonaExecutor) -> list:
    """Dispatch-order fingerprint: (persona name, arguments) per captured
    dispatch, used for the determinism comparison (DS-02)."""
    return [
        (getattr(persona_ir, "name", ""), dict(arguments or {}))
        for persona_ir, arguments in spy.captured
    ]


# ---------------------------------------------------------------------------
# Authored Chord bodies (aliases are DECLARED member identities — persona
# names never confer institutional authority by themselves)
# ---------------------------------------------------------------------------
_CHAIR_TWO_MEMBER_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess") as Chair
    persona Skeptic(question: "assess")
    goto End
  }
  stage End {}
"""

_CHAIR_ARB_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess") as Chair
    persona Skeptic(question: "assess") as Arb
    persona Echo(question: "assess")
    goto End
  }
  stage End {}
"""

_ARB_THREE_MEMBER_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess")
    persona Skeptic(question: "assess")
    persona Echo(question: "assess") as Arb
    goto End
  }
  stage End {}
"""

_ARBITER_FOUR_MEMBER_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess")
    persona Skeptic(question: "assess")
    persona Echo(question: "assess") as Arb
    persona Explorer(topic: "explore.")
    goto End
  }
  stage End {}
"""

# DS-12: the calling Scena consumes BOTH the ceiling-exhausted decision
# status AND its explicit reason code through the accepted WS-3 resolver.
_D5_CONSUME_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess")
    persona Skeptic(question: "assess")
    goto Consume
  }
  stage Consume : persona {
    Echo(question: "${stages.Deliberate.collective_outcome.decision_status}")
    goto ConsumeReason
  }
  stage ConsumeReason : persona {
    Explorer(topic: "${stages.Deliberate.collective_outcome.reason.code}")
    goto End
  }
  stage End {}
"""


# ---------------------------------------------------------------------------
# Authored conflict-resolution configuration builders
# ---------------------------------------------------------------------------
def _bounded(max_rounds: int) -> str:
    return (
        "conflict_resolution {\n"
        '  strategy: "bounded_deliberation"\n'
        f"  max_rounds: {max_rounds}\n"
        "}"
    )


_ESCALATION = 'conflict_resolution {\n  strategy: "escalation"\n}'


def _appointed_arbiter(authority: str, *, alias: str = "Arb") -> str:
    return (
        "conflict_resolution {\n"
        '  strategy: "appointed_arbiter"\n'
        f'  arbiter {{\n    member_alias: "{alias}"\n    authority: "{authority}"\n  }}\n'
        "}"
    )


def _chairman(authority: str = "manage_rounds", *, alias: str = "Chair") -> str:
    return (
        f'chairman {{\n  member_alias: "{alias}"\n  authority: "{authority}"\n}}'
    )


def _weighted_equal_voice_decision(*member_weights: str) -> str:
    return _collective_decision(
        'mode: "equal_voice"',
        _weighted_equal_voice(_weighting(*member_weights)),
    )


def _both_with_arbiter(authority: str) -> str:
    return _collective_decision(
        'mode: "both"',
        _EV_MAJORITY,
        _AUTHORISED_CCE,
        _PROJECTION_VERDICT,
        _appointed_arbiter(authority),
    )


def _arbiter_payload(
    verdict: str, score: float, rationale: str | None = None
) -> str:
    document: dict = {"verdict": verdict, "dissent": [], "score": score}
    if rationale is not None:
        document["rationale"] = rationale
    return json.dumps(document)


# ---------------------------------------------------------------------------
# DS-01..DS-18 — end-to-end authored Chord execution fixtures
# ---------------------------------------------------------------------------
class TestWs6dD5MultiroundDeliberation(_JournalCleanupMixin, unittest.TestCase):
    def run_scena(
        self,
        scena_id: str,
        body: str,
        decision: str,
        outputs: dict[str, str | list[str]],
        *,
        refuse=(),
        fail=(),
        refuse_from_round: dict[str, int] | None = None,
    ):
        self._scena_ids.append(scena_id)
        self._last_spy = _RoundRoutedPersonaExecutor(
            outputs,
            refuse=refuse,
            fail=fail,
            refuse_from_round=refuse_from_round,
        )
        return run_mirror(
            _source(scena_id, body, decision=decision),
            filename=f"{scena_id.lower()}.chord",
            spy=self._last_spy,
        )

    @staticmethod
    def _collective_outcome(result) -> dict:
        assert result.status == "terminated", (
            result.status,
            getattr(result, "errors", None),
        )
        return _stage_outputs(result)["collective_outcome"]

    # -- DS-01 / D5-01: round ceiling ------------------------------------
    def test_ds01_round_ceiling_enforcement(self) -> None:
        """DS-01/D5-01: a two-round-deadlocked cluster under a THREE-round
        ceiling executes exactly rounds 0, 1 and 2 — no fourth round, a
        CEILING_EXCEEDED terminal classification with no fabricated
        decision value, and one journalled record per dispatch."""
        result = self.run_scena(
            "D5DS01",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Analyst: 2", "Skeptic: 2")),
                _bounded(3),
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "CEILING_EXCEEDED")
        self.assertEqual(
            outcome["reason"]["code"], "deliberation_ceiling_exhausted"
        )
        self.assertFalse(outcome["decision"]["reached"])
        self.assertFalse(outcome["decision"]["value_present"])
        self.assertNotIn("value", outcome["decision"])
        self.assertNotIn("output", outcome)
        self.assertNotIn("selected", outcome)
        self.assertNotIn("selected_persona", outcome)
        deliberation = outcome["deliberation"]
        self.assertEqual(deliberation["strategy"], "bounded_deliberation")
        self.assertEqual(deliberation["round_ceiling"], 3)
        self.assertEqual(deliberation["rounds_executed"], 3)
        self.assertEqual(deliberation["final_round_index"], 2)
        self.assertEqual(deliberation["termination"], "ceiling_exhausted")
        self.assertEqual(
            [round_["round_index"] for round_ in deliberation["rounds"]],
            [0, 1, 2],
        )
        self.assertTrue(
            all(
                round_["decision_status"] == "DEADLOCK"
                and round_["reason_code"] == "equal_voice_tie"
                for round_ in deliberation["rounds"]
            )
        )
        self.assertEqual(
            [round_["termination"] for round_ in deliberation["rounds"]],
            ["continued", "continued", "ceiling_exhausted"],
        )
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 6)
        self.assertEqual(self._last_spy.provider_requests, 6)
        journal = self._journal_for("D5DS01")
        self.assertEqual(len(journal.records()), 6)

    # -- DS-02 / D5-02: deterministic ordering ----------------------------
    def test_ds02_deterministic_round_ordering(self) -> None:
        """DS-02/D5-02: repeated execution of the same authored cluster
        produces identical dispatch ordering and identical round records —
        the deliberation progression is deterministic, never ambient."""
        decision = _collective_decision(
            'mode: "equal_voice"',
            _weighted_equal_voice(
                _weighting("Analyst: 2", "Skeptic: 1", "Echo: 1")
            ),
            _bounded(2),
        )
        outputs = {
            "Analyst": _doc("ship"),
            "Skeptic": _doc("hold"),
            "Echo": _doc("hold"),
        }
        first = self.run_scena("D5DS02A", _THREE_MEMBER_BODY, decision, outputs)
        assert self._last_spy is not None
        first_spy = self._last_spy
        first_outcome = self._collective_outcome(first)
        second = self.run_scena("D5DS02B", _THREE_MEMBER_BODY, decision, outputs)
        for outcome in (first_outcome, self._collective_outcome(second)):
            self.assertEqual(outcome["decision_status"], "CEILING_EXCEEDED")
            self.assertEqual(
                [round_["round_index"] for round_ in outcome["deliberation"]["rounds"]],
                [0, 1],
            )
        assert self._last_spy is not None
        self.assertEqual(
            _capture_names(first_spy), _capture_names(self._last_spy)
        )
        self.assertEqual(
            first_outcome["deliberation"]["rounds"],
            self._collective_outcome(second)["deliberation"]["rounds"],
        )

    # -- DS-03 / D5-03: governance revalidation ---------------------------
    def test_ds03_governance_revalidation_per_round(self) -> None:
        """DS-03/D5-03: a member admitted in round 0 and refused before
        round 1 makes ZERO round-1 provider calls — governance is
        revalidated per round, the refusal stays attributable in the
        round record and the surviving eligible population decides."""
        result = self.run_scena(
            "D5DS03",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Analyst: 1", "Skeptic: 1")),
                _bounded(2),
            ),
            {"Analyst": _doc("hold"), "Skeptic": _doc("ship")},
            refuse_from_round={"Skeptic": 1},
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "hold")
        self.assertTrue(outcome["decision"]["reached"])
        deliberation = outcome["deliberation"]
        self.assertEqual(deliberation["rounds_executed"], 2)
        round_0, round_1 = deliberation["rounds"]
        self.assertEqual(round_0["decision_status"], "DEADLOCK")
        self.assertEqual(round_0["termination"], "continued")
        self.assertEqual(round_1["decision_status"], "DECIDED")
        self.assertEqual(round_1["termination"], "decided")
        self.assertEqual(round_1["eligible_member_count"], 1)
        self.assertEqual(round_1["member_statuses"]["Skeptic"], "refused")
        self.assertEqual(round_1["member_statuses"]["Analyst"], "succeeded")
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 4)
        self.assertEqual(self._last_spy.provider_requests, 3)
        self.assertEqual(
            self._last_spy.provider_requests_by_name,
            {"Analyst": 2, "Skeptic": 1},
        )

    # -- DS-04 / D5-04: member revision attribution ------------------------
    def test_ds04_member_revision_attribution(self) -> None:
        """DS-04/D5-04: a member changing its typed decision between rounds
        keeps ONE logical identity — both contributions are journalled
        under distinct invocation indices with distinct digests, the round
        records distinguish the versions and the earlier evidence is
        immutable."""
        result = self.run_scena(
            "D5DS04",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Analyst: 1", "Skeptic: 1")),
                _bounded(3),
            ),
            {
                "Analyst": _doc("hold"),
                "Skeptic": [_doc("ship"), _doc("hold")],
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "hold")
        deliberation = outcome["deliberation"]
        self.assertEqual(deliberation["rounds_executed"], 2)
        round_0, round_1 = deliberation["rounds"]
        self.assertEqual(round_0["decision_status"], "DEADLOCK")
        self.assertEqual(round_0["member_statuses"]["Skeptic"], "succeeded")
        self.assertEqual(round_1["decision_status"], "DECIDED")
        journal = self._journal_for("D5DS04")
        records = journal.records()
        self.assertEqual(len(records), 4)
        invocation_indices = sorted(
            record.invocation_index for record in records
        )
        self.assertEqual(invocation_indices, [1, 2, 3, 4])
        skeptic_records = [
            record for record in records if record.persona_name == "Skeptic"
        ]
        self.assertEqual(len(skeptic_records), 2)
        self.assertNotEqual(
            skeptic_records[0].output_digest,
            skeptic_records[1].output_digest,
            "the round-1 revision must carry a distinct output digest",
        )
        analyst_records = [
            record for record in records if record.persona_name == "Analyst"
        ]
        self.assertEqual(
            analyst_records[0].output_digest,
            analyst_records[1].output_digest,
            "the static member's evidence must be reproducible across rounds",
        )

    # -- DS-05 / D5-05: chairman appointment -------------------------------
    def test_ds05_chairman_appointment_and_convening(self) -> None:
        """DS-05/D5-05: a declared member alias appointed Chairman with an
        explicit ``manage_rounds`` authority convenes the continuation
        rounds — the round records attribute convening to the authored
        alias, round 0 convenes nobody and the provenance carries the
        appointment."""
        result = self.run_scena(
            "D5DS05",
            _CHAIR_TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Chair: 2", "Skeptic: 2")),
                _chairman(),
                _bounded(2),
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "CEILING_EXCEEDED")
        rounds = outcome["deliberation"]["rounds"]
        self.assertEqual(len(rounds), 2)
        self.assertIsNone(rounds[0]["convened_by"])
        self.assertEqual(rounds[1]["convened_by"], "Chair")
        provenance = _cluster_provenance(result)
        self.assertEqual(provenance["collective_decision"]["chairman"], "Chair")

    # -- DS-06 / D5-06: chairman authority boundary -------------------------
    def test_ds06_chairman_has_no_casting_vote_or_veto(self) -> None:
        """DS-06/D5-10 (chairman boundary): a Chairman present under an
        Equal-Voice 50/50 deadlock cannot cast a deciding vote, veto or
        adjudicate — and an Arbiter appointment whose authority does not
        cover DEADLOCK keeps the unresolved outcome VERBATIM with explicit
        not-authorised evidence."""
        result = self.run_scena(
            "D5DS06",
            _CHAIR_ARB_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(
                    _weighting("Chair: 2", "Arb: 1", "Echo: 1")
                ),
                _chairman(),
                _appointed_arbiter("resolve_model_conflict"),
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold"), "Echo": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "DEADLOCK")
        self.assertEqual(outcome["reason"]["code"], "equal_voice_tie")
        self.assertFalse(outcome["decision"]["reached"])
        self.assertNotIn("value", outcome["decision"])
        deliberation = outcome["deliberation"]
        self.assertEqual(deliberation["rounds_executed"], 1)
        self.assertEqual(deliberation["termination"], "unresolved")
        self.assertIsNone(deliberation["rounds"][0]["convened_by"])
        adjudication = outcome["arbiter_adjudication"]
        self.assertTrue(adjudication["attempted"])
        self.assertFalse(adjudication["authorised"])
        self.assertEqual(adjudication["conflict_class"], "DEADLOCK")
        self.assertEqual(
            adjudication["permission_required"], "resolve_deadlock"
        )
        self.assertEqual(adjudication["authority"], ["resolve_model_conflict"])
        self.assertEqual(
            adjudication["reason_code"], "arbiter_class_not_authorised"
        )
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 3)

    # -- DS-07 / D5-07: invalid appointment fails before dispatch ----------
    def test_ds07_invalid_appointment_fails_before_dispatch(self) -> None:
        """DS-07/D5-07 (negative appointment): an arbiter authority outside
        the closed permission vocabulary fails validation BEFORE any
        member dispatch — zero captured dispatches, zero provider
        calls."""
        result = self.run_scena(
            "D5DS07",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Analyst: 1", "Skeptic: 1")),
                _appointed_arbiter("cast_vote"),
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("ship")},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(error["metadata"]["authority"], "cast_vote")
        assert self._last_spy is not None
        self.assertEqual(self._last_spy.captured, [])
        self.assertEqual(self._last_spy.provider_requests, 0)

    # -- DS-08 / D5-08: bounded arbiter adjudication ------------------------
    def test_ds08_bounded_arbiter_adjudication(self) -> None:
        """DS-08/D5-08: Both mode produces MODEL_CONFLICT (CCE top
        ``hold`` vs Equal-Voice majority ``ship``) and the APPOINTED
        Arbiter — with declared ``resolve_model_conflict`` authority and
        governance admission — resolves it with typed evidence and a
        recorded rationale. Exactly one round executes and the final
        outcome identifies the adjudicating authority."""
        result = self.run_scena(
            "D5DS08",
            _ARB_THREE_MEMBER_BODY,
            _collective_decision(
                'mode: "both"',
                _EV_MAJORITY,
                _AUTHORISED_CCE,
                _PROJECTION_VERDICT,
                _appointed_arbiter("resolve_model_conflict"),
            ),
            {
                "Analyst": _sdoc("hold", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _arbiter_payload(
                    "ship",
                    0.1,
                    rationale="the equal-voice majority verdict stands",
                ),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")
        self.assertTrue(outcome["decision"]["reached"])
        deliberation = outcome["deliberation"]
        self.assertEqual(deliberation["rounds_executed"], 1)
        self.assertEqual(deliberation["termination"], "arbiter_adjudication")
        round_0 = deliberation["rounds"][0]
        self.assertEqual(round_0["decision_status"], "MODEL_CONFLICT")
        self.assertEqual(round_0["reason_code"], "model_conflict")
        self.assertEqual(round_0["termination"], "arbiter_adjudication")
        adjudication = outcome["arbiter_adjudication"]
        self.assertTrue(adjudication["attempted"])
        self.assertTrue(adjudication["authorised"])
        self.assertEqual(adjudication["arbiter_alias"], "Arb")
        self.assertEqual(adjudication["conflict_class"], "MODEL_CONFLICT")
        self.assertEqual(
            adjudication["permission"], "resolve_model_conflict"
        )
        self.assertEqual(adjudication["adjudicated_value"], "ship")
        self.assertEqual(adjudication["value_type"], "string")
        self.assertTrue(adjudication["governance_admitted"])
        self.assertEqual(
            adjudication["rationale"],
            "the equal-voice majority verdict stands",
        )
        self.assertIn("member_id", adjudication)
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 3)

    # -- DS-09 / D5-09: missing or refused arbiter --------------------------
    def test_ds09_missing_or_refused_arbiter(self) -> None:
        """DS-09/D5-09: a governance-refused Arbiter is never substituted —
        no implicit fallback, no unauthorised provider call and an
        AUTHORITY_UNAVAILABLE outcome (the evaluation itself completed
        correctly)."""
        result = self.run_scena(
            "D5DS09",
            _ARB_THREE_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _EV_MAJORITY,
                _appointed_arbiter("resolve_deadlock"),
            ),
            {
                "Analyst": _doc("ship"),
                "Skeptic": _doc("hold"),
                "Echo": _doc("ship"),
            },
            refuse=("Echo",),
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "AUTHORITY_UNAVAILABLE")
        self.assertEqual(outcome["reason"]["code"], "arbiter_unavailable")
        self.assertFalse(outcome["decision"]["reached"])
        self.assertEqual(
            outcome["resolution"]["result"], "authority_unavailable"
        )
        deliberation = outcome["deliberation"]
        self.assertEqual(deliberation["rounds_executed"], 1)
        self.assertEqual(deliberation["termination"], "authority_unavailable")
        adjudication = outcome["arbiter_adjudication"]
        self.assertTrue(adjudication["attempted"])
        self.assertTrue(adjudication["authorised"])
        self.assertEqual(adjudication["arbiter_alias"], "Arb")
        self.assertEqual(adjudication["conflict_class"], "DEADLOCK")
        self.assertEqual(adjudication["reason_code"], "arbiter_unavailable")
        assert self._last_spy is not None
        # Echo's refusal is captured but never completes a provider call.
        self.assertEqual(len(self._last_spy.captured), 3)
        self.assertEqual(self._last_spy.provider_requests, 2)
        self.assertNotIn("Echo", self._last_spy.provider_requests_by_name)

    # -- DS-10 / D5-10: no implicit casting vote ----------------------------
    def test_ds10_no_implicit_casting_vote(self) -> None:
        """DS-10/D5-10: an Equal-Voice 50/50 deadlock with a Chairman
        PRESENT but no authored conflict-resolution strategy publishes the
        legacy DEADLOCK verbatim — no deliberation evidence is produced,
        the chairman casts no implicit vote and no arbiter is invoked."""
        result = self.run_scena(
            "D5DS10",
            _CHAIR_TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Chair: 1", "Skeptic: 1")),
                _chairman(),
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "DEADLOCK")
        self.assertEqual(outcome["reason"]["code"], "equal_voice_tie")
        self.assertFalse(outcome["decision"]["reached"])
        self.assertNotIn("value", outcome["decision"])
        self.assertNotIn("deliberation", outcome)
        self.assertNotIn("arbiter_adjudication", outcome)
        provenance = _cluster_provenance(result)
        self.assertEqual(provenance["collective_decision"]["chairman"], "Chair")
        self.assertNotIn("deliberation", provenance)
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 2)

    # -- DS-11 / D5-11: successful bounded deliberation ---------------------
    def test_ds11_bounded_deliberation_reaches_agreement(self) -> None:
        """DS-11/D5-11: disagreement in round 0 and agreement in round 1
        converge after EXACTLY two rounds — no unnecessary third round,
        revised contributions attributable and the deciding round recorded
        as a DECIDED round."""
        result = self.run_scena(
            "D5DS11",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Analyst: 1", "Skeptic: 1")),
                _bounded(3),
            ),
            {
                "Analyst": _doc("hold"),
                "Skeptic": [_doc("ship"), _doc("hold")],
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "hold")
        deliberation = outcome["deliberation"]
        self.assertEqual(deliberation["rounds_executed"], 2)
        self.assertEqual(deliberation["final_round_index"], 1)
        self.assertEqual(deliberation["termination"], "decided")
        round_0, round_1 = deliberation["rounds"]
        self.assertEqual(round_0["decision_status"], "DEADLOCK")
        self.assertEqual(round_0["termination"], "continued")
        self.assertEqual(round_1["decision_status"], "DECIDED")
        self.assertEqual(round_1["termination"], "decided")
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 4)
        self.assertEqual(self._last_spy.provider_requests, 4)
        journal = self._journal_for("D5DS11")
        self.assertEqual(len(journal.records()), 4)

    # -- DS-12 / D5-12: ceiling exhaustion consumed downstream ---------------
    def test_ds12_ceiling_exhaustion_consumed_downstream(self) -> None:
        """DS-12/D5-12: a ceiling-exhausted non-convergence is a VALID
        collective outcome consumable by the calling Scena — both the
        decision status and the explicit reason code resolve through the
        accepted WS-3 single resolver."""
        result = self.run_scena(
            "D5DS12",
            _D5_CONSUME_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Analyst: 2", "Skeptic: 2")),
                _bounded(2),
            ),
            {
                "Analyst": _doc("ship"),
                "Skeptic": _doc("hold"),
                # Explorer is a multiple-mode persona (preamble min_outputs 2):
                # one dispatch must materialise two documents via the accepted
                # R-28 newline-joined carriage.
                "Explorer": "\n".join(
                    [_doc("hold"), _doc("hold")]
                ),
            },
        )
        self.assertEqual(result.status, "terminated")
        assert self._last_spy is not None
        dispatches = {
            getattr(persona_ir, "name", ""): dict(arguments or {})
            for persona_ir, arguments in self._last_spy.captured
            if getattr(persona_ir, "name", "") in ("Echo", "Explorer")
        }
        self.assertEqual(
            dispatches["Echo"].get("question"), "CEILING_EXCEEDED"
        )
        self.assertEqual(
            dispatches["Explorer"].get("topic"),
            "deliberation_ceiling_exhausted",
        )

    # -- DS-13 / D5-13: model-conflict preservation across rounds ------------
    def test_ds13_model_conflict_preserved_across_rounds(self) -> None:
        """DS-13/D5-13: a persistent Both-mode conflict (CCE top ``hold``
        vs Equal-Voice majority ``ship``) survives every round
        independently — no silent preference, round-specific evidence and
        a final CEILING_EXCEEDED with both evaluations preserved."""
        result = self.run_scena(
            "D5DS13",
            _THREE_MEMBER_BODY,
            _collective_decision(
                'mode: "both"',
                _EV_MAJORITY,
                _AUTHORISED_CCE,
                _PROJECTION_VERDICT,
                _bounded(2),
            ),
            {
                "Analyst": _sdoc("hold", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _sdoc("ship", 0.1),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "CEILING_EXCEEDED")
        self.assertEqual(
            outcome["reason"]["code"], "deliberation_ceiling_exhausted"
        )
        self.assertFalse(outcome["decision"]["reached"])
        deliberation = outcome["deliberation"]
        self.assertEqual(deliberation["rounds_executed"], 2)
        for round_ in deliberation["rounds"]:
            self.assertEqual(round_["decision_status"], "MODEL_CONFLICT")
            self.assertEqual(round_["reason_code"], "model_conflict")
        evaluations = outcome["evaluations"]
        self.assertTrue(evaluations["cce"]["evaluated"])
        self.assertIn("equal_voice", evaluations)
        conflict = outcome["model_conflict"]
        self.assertEqual(conflict["outcome"], "value_mismatch")

    # -- DS-14 / D5-14: governance refusal cannot be overridden --------------
    def test_ds14_governance_refusal_cannot_be_overridden(self) -> None:
        """DS-14/D5-14: a governance-refused member stays ineligible
        everywhere — absent from CCE ranking candidates, absent from the
        Equal-Voice eligible population, attributable in provenance — and
        the appointed Arbiter decides only over the admitted population."""
        result = self.run_scena(
            "D5DS14",
            _ARBITER_FOUR_MEMBER_BODY,
            _collective_decision(
                'mode: "both"',
                _EV_MAJORITY,
                _AUTHORISED_CCE,
                _PROJECTION_VERDICT,
                _appointed_arbiter("resolve_model_conflict"),
            ),
            {
                "Analyst": _sdoc("hold", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _arbiter_payload(
                    "ship", 0.1, rationale="refusal is binding; the majority stands"
                ),
                "Explorer": _sdoc("hold", 0.05),
            },
            refuse=("Explorer",),
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")
        cce = outcome["evaluations"]["cce"]
        ranked_references = [
            candidate["member_reference"]
            for candidate in cce["ranked_candidates"]
        ]
        self.assertNotIn("Explorer", ranked_references)
        for output_key in cce["eligible_member_output_keys"]:
            self.assertNotIn("Explorer", str(output_key))
        provenance = _cluster_provenance(result)
        self.assertIn("Explorer", provenance["arbitration"]["refused_members"])
        agreement = provenance["arbitration"]["agreement"]
        for participant in agreement["eligible_participants"]:
            self.assertNotIn("Explorer", str(participant))
        self.assertEqual(
            outcome["arbiter_adjudication"]["adjudicated_value"], "ship"
        )

    # -- DS-15 / D5-15: round identity and provenance ------------------------
    def test_ds15_round_identity_and_provenance(self) -> None:
        """DS-15/D5-15: every round is uniquely attributable — journal
        invocation indices are distinct across rounds, round records carry
        unique monotonic indices, member identities stay stable and each
        member's per-round evidence is reproducible."""
        result = self.run_scena(
            "D5DS15",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Analyst: 2", "Skeptic: 2")),
                _bounded(3),
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        rounds = outcome["deliberation"]["rounds"]
        self.assertEqual(
            [round_["round_index"] for round_ in rounds], [0, 1, 2]
        )
        journal = self._journal_for("D5DS15")
        records = journal.records()
        invocation_indices = sorted(
            record.invocation_index for record in records
        )
        self.assertEqual(invocation_indices, [1, 2, 3, 4, 5, 6])
        for record in records:
            self.assertIn(record.persona_name, ("Analyst", "Skeptic"))
        by_name: dict[str, list] = {}
        for record in records:
            by_name.setdefault(record.persona_name, []).append(record)
        for name, name_records in by_name.items():
            digests = {record.output_digest for record in name_records}
            self.assertEqual(
                len(digests),
                1,
                f"{name} produced identical static output per round",
            )
            self.assertEqual(len(name_records), 3)
            # Legacy single-output records carry no per-document output
            # index (EMR record_version 1); round identity is carried by
            # the deliberation round records, and per-persona dispatch
            # identity by the distinct, deterministically interleaved
            # invocation indices asserted above.
            self.assertEqual(
                {record.output_index for record in name_records}, {None}
            )
            self.assertEqual(
                [record.invocation_index for record in name_records],
                sorted(record.invocation_index for record in name_records),
            )

    # -- DS-16 / D5-16: legacy three-mode compatibility ----------------------
    def test_ds16_legacy_three_mode_compatibility(self) -> None:
        """DS-16/D5-16: without D5 deliberation configuration the accepted
        WS6-C/D4a/D4b behaviour is unchanged — CCE-Only decides, weighted
        Equal-Voice decides, Both-mode conflicts — with NO deliberation
        evidence keys anywhere and exactly one dispatch per member."""
        cce_result = self.run_scena(
            "D5DS16A",
            _TWO_MEMBER_BODY,
            _cce_only(),
            {"Analyst": _sdoc("ship", 0.9), "Skeptic": _sdoc("hold", 0.2)},
        )
        self.assertEqual(cce_result.status, "terminated")
        cce_outcome = self._collective_outcome(cce_result)
        self.assertEqual(cce_outcome["decision_status"], "DECIDED")
        self.assertEqual(cce_outcome["decision"]["value"], "ship")
        self.assertNotIn("deliberation", cce_outcome)
        self.assertNotIn("deliberation", _cluster_provenance(cce_result))

        ev_result = self.run_scena(
            "D5DS16B",
            _TWO_MEMBER_BODY,
            _weighted_equal_voice_decision("Analyst: 2", "Skeptic: 1"),
            {"Analyst": _doc("ship"), "Skeptic": _doc("ship")},
        )
        self.assertEqual(ev_result.status, "terminated")
        ev_outcome = self._collective_outcome(ev_result)
        self.assertEqual(ev_outcome["decision_status"], "DECIDED")
        self.assertEqual(ev_outcome["decision"]["value"], "ship")
        self.assertNotIn("deliberation", ev_outcome)
        self.assertNotIn("deliberation", _cluster_provenance(ev_result))

        conflict_result = self.run_scena(
            "D5DS16C",
            _THREE_MEMBER_BODY,
            _both(),
            {
                "Analyst": _sdoc("hold", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _sdoc("ship", 0.1),
            },
        )
        self.assertEqual(conflict_result.status, "terminated")
        conflict_outcome = self._collective_outcome(conflict_result)
        self.assertEqual(conflict_outcome["decision_status"], "MODEL_CONFLICT")
        self.assertNotIn("deliberation", conflict_outcome)
        self.assertNotIn("deliberation", _cluster_provenance(conflict_result))

        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 3)

    # -- DS-18 / D5-18: XM8 preservation and milestone boundary --------------
    def test_ds18_xm8_manifest_unchanged(self) -> None:
        """DS-18/D5-18: the frozen XM8 lockdown manifest is byte-identical
        at 399 members — no D5 re-freeze, no membership change."""
        manifest_path = (
            Path(__file__).resolve().parents[1]
            / "fixtures"
            / "mvp"
            / "lockdown_manifest.json"
        )
        digest = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
        self.assertEqual(digest, _XM8_MANIFEST_SHA256)
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], "X.M.8")
        self.assertEqual(manifest["status"], "locked")
        files = manifest["files"]
        self.assertIsInstance(files, dict)
        self.assertEqual(len(files), 399)


# ---------------------------------------------------------------------------
# D5 institutional configuration — component validation evidence
# ---------------------------------------------------------------------------
class TestWs6dD5InstitutionalValidation(unittest.TestCase):
    """Direct component validation over hand-built authored mappings (the
    programmatic direct route's contract shape): the dual-form
    Chairman/Arbiter appointments, the closed permission vocabularies and
    the fail-closed appointment rules that the authored Chord mapValue
    carriage cannot express (list-form authority, duplicate entries)."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.executor = _stage_executor(_Stub())

    def _validate(self, authored: dict, alias_counts: dict | None = None):
        return self.executor._ws6d_validate_collective_decision(
            authored, "Deliberate", alias_counts or {}
        )

    def _error(self, result):
        assert isinstance(result, StageResult) and result.status == "error", (
            result
        )
        return result.errors[0]

    @staticmethod
    def _equal_voice_authored(**extra) -> dict:
        authored: dict = {
            "mode": "equal_voice",
            "equal_voice": {
                "procedure": "majority_agreement",
                "decision_field": "verdict",
            },
        }
        authored.update(extra)
        return authored

    def test_chairman_mapping_appointment_valid(self) -> None:
        contract = self._validate(
            self._equal_voice_authored(
                chairman={"member_alias": "Chair", "authority": "manage_rounds"}
            ),
            {"Chair": 1},
        )
        self.assertIsInstance(contract, dict)
        self.assertEqual(contract["chairman"], "Chair")
        self.assertEqual(contract["chairman_authority"], ("manage_rounds",))

    def test_chairman_mapping_list_authority_valid(self) -> None:
        """The programmatic route may carry a permission list; the validated
        contract preserves the declared order."""
        contract = self._validate(
            self._equal_voice_authored(
                chairman={
                    "member_alias": "Chair",
                    "authority": ["manage_rounds"],
                }
            ),
            {"Chair": 1},
        )
        self.assertEqual(contract["chairman_authority"], ("manage_rounds",))

    def test_chairman_unknown_permission_fails(self) -> None:
        result = self._validate(
            self._equal_voice_authored(
                chairman={"member_alias": "Chair", "authority": "cast_vote"}
            ),
            {"Chair": 1},
        )
        error = self._error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(error["metadata"]["authority"], "cast_vote")
        self.assertEqual(error["metadata"]["role"], "chairman")

    def test_chairman_unknown_appointment_keys_fail(self) -> None:
        result = self._validate(
            self._equal_voice_authored(
                chairman={"member_alias": "Chair", "vote": True}
            ),
            {"Chair": 1},
        )
        error = self._error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertIn("vote", error["metadata"]["unknown_keys"])

    def test_chairman_missing_member_alias_fails(self) -> None:
        result = self._validate(
            self._equal_voice_authored(
                chairman={"authority": "manage_rounds"}
            ),
            {"Chair": 1},
        )
        error = self._error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_invalid"
        )

    def test_arbiter_mapping_appointment_valid(self) -> None:
        contract = self._validate(
            self._equal_voice_authored(
                conflict_resolution={
                    "strategy": "appointed_arbiter",
                    "arbiter": {
                        "member_alias": "Arb",
                        "authority": [
                            "resolve_deadlock",
                            "resolve_model_conflict",
                        ],
                    },
                }
            ),
            {"Arb": 1},
        )
        self.assertIsInstance(contract, dict)
        self.assertEqual(contract["conflict_resolution"]["arbiter"], "Arb")
        self.assertEqual(
            contract["arbiter_authority"],
            ("resolve_deadlock", "resolve_model_conflict"),
        )

    def test_arbiter_unknown_permission_fails(self) -> None:
        result = self._validate(
            self._equal_voice_authored(
                conflict_resolution={
                    "strategy": "appointed_arbiter",
                    "arbiter": {
                        "member_alias": "Arb",
                        "authority": "cast_vote",
                    },
                }
            ),
            {"Arb": 1},
        )
        error = self._error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(error["metadata"]["authority"], "cast_vote")
        self.assertEqual(error["metadata"]["role"], "arbiter")

    def test_arbiter_unknown_appointment_keys_fail(self) -> None:
        result = self._validate(
            self._equal_voice_authored(
                conflict_resolution={
                    "strategy": "appointed_arbiter",
                    "arbiter": {"member_alias": "Arb", "weight": 3},
                }
            ),
            {"Arb": 1},
        )
        error = self._error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertIn("weight", error["metadata"]["unknown_keys"])

    def test_arbiter_missing_member_alias_fails(self) -> None:
        result = self._validate(
            self._equal_voice_authored(
                conflict_resolution={
                    "strategy": "appointed_arbiter",
                    "arbiter": {"authority": "resolve_deadlock"},
                }
            ),
            {"Arb": 1},
        )
        self.assertEqual(
            self._error(result)["code"],
            "runtime.stage.collective_decision_invalid",
        )

    def test_arbiter_undeclared_authority_fails(self) -> None:
        """Authority is never inferred and never defaulted: an appointment
        mapping without an authority declaration fails closed."""
        result = self._validate(
            self._equal_voice_authored(
                conflict_resolution={
                    "strategy": "appointed_arbiter",
                    "arbiter": {"member_alias": "Arb", "authority": None},
                }
            ),
            {"Arb": 1},
        )
        error = self._error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(error["metadata"]["role"], "arbiter")

    def test_arbiter_duplicate_authority_entries_fail(self) -> None:
        """Duplicate permission entries are never silently collapsed (the
        Q-D4A-1 lesson applied at the authority boundary)."""
        result = self._validate(
            self._equal_voice_authored(
                conflict_resolution={
                    "strategy": "appointed_arbiter",
                    "arbiter": {
                        "member_alias": "Arb",
                        "authority": [
                            "resolve_deadlock",
                            "resolve_deadlock",
                        ],
                    },
                }
            ),
            {"Arb": 1},
        )
        error = self._error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(error["metadata"]["authority"], "resolve_deadlock")

    def test_arbiter_list_authority_unknown_entry_fails(self) -> None:
        result = self._validate(
            self._equal_voice_authored(
                conflict_resolution={
                    "strategy": "appointed_arbiter",
                    "arbiter": {
                        "member_alias": "Arb",
                        "authority": ["resolve_deadlock", "escalate_all"],
                    },
                }
            ),
            {"Arb": 1},
        )
        error = self._error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(error["metadata"]["authority"], "escalate_all")

    def test_legacy_string_arbiter_valid_without_authority(self) -> None:
        """The legacy D1 string appointment names the arbiter with NO
        declared authority: valid, but the arbiter exercises NO
        adjudication (recorded D5 qualification)."""
        contract = self._validate(
            self._equal_voice_authored(
                conflict_resolution={
                    "strategy": "appointed_arbiter",
                    "arbiter": "Arb",
                }
            ),
            {"Arb": 1},
        )
        self.assertIsInstance(contract, dict)
        self.assertEqual(contract["conflict_resolution"]["arbiter"], "Arb")
        self.assertEqual(contract["arbiter_authority"], ())


# ---------------------------------------------------------------------------
# D5 supplements — escalation, legacy arbiter form, inert max_rounds,
# MODEL_CONFLICT class boundary
# ---------------------------------------------------------------------------
class TestWs6dD5StrategySupplements(_JournalCleanupMixin, unittest.TestCase):
    def run_scena(
        self,
        scena_id: str,
        body: str,
        decision: str,
        outputs: dict[str, str | list[str]],
        *,
        refuse=(),
    ):
        self._scena_ids.append(scena_id)
        self._last_spy = _RoundRoutedPersonaExecutor(outputs, refuse=refuse)
        return run_mirror(
            _source(scena_id, body, decision=decision),
            filename=f"{scena_id.lower()}.chord",
            spy=self._last_spy,
        )

    @staticmethod
    def _collective_outcome(result) -> dict:
        assert result.status == "terminated", (
            result.status,
            getattr(result, "errors", None),
        )
        return _stage_outputs(result)["collective_outcome"]

    def test_d5_escalation_produces_attributable_outcome(self) -> None:
        """The authored ``escalation`` strategy realises the plan's
        conceptual ``escalate``: a continuable unresolved conflict produces
        the attributable ESCALATED outcome — a valid non-convergence,
        never a runtime failure and never an implicit adjudication."""
        result = self.run_scena(
            "D5Escalation",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(_weighting("Analyst: 1", "Skeptic: 1")),
                _ESCALATION,
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "ESCALATED")
        self.assertEqual(
            outcome["reason"]["code"], "unresolved_conflict_escalated"
        )
        self.assertEqual(outcome["resolution"]["result"], "escalated")
        self.assertFalse(outcome["decision"]["reached"])
        self.assertNotIn("value", outcome["decision"])
        self.assertEqual(outcome["deliberation"]["strategy"], "escalation")
        self.assertEqual(outcome["deliberation"]["termination"], "escalated")
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 2)

    def test_d5_legacy_string_arbiter_exercises_no_adjudication(self) -> None:
        """The legacy string arbiter appointment declares NO authority: the
        unresolved outcome stands VERBATIM with not-authorised evidence
        carrying the empty authority set — no adjudication, no implicit
        permission."""
        result = self.run_scena(
            "D5LegacyArb",
            _ARB_THREE_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _weighted_equal_voice(
                    _weighting("Analyst: 2", "Skeptic: 1", "Arb: 1")
                ),
                'conflict_resolution {\n  strategy: "appointed_arbiter"\n  arbiter: "Arb"\n}',
            ),
            {
                "Analyst": _doc("ship"),
                "Skeptic": _doc("hold"),
                "Echo": _doc("hold"),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "DEADLOCK")
        self.assertEqual(outcome["reason"]["code"], "equal_voice_tie")
        adjudication = outcome["arbiter_adjudication"]
        self.assertTrue(adjudication["attempted"])
        self.assertFalse(adjudication["authorised"])
        self.assertEqual(adjudication["arbiter_alias"], "Arb")
        self.assertEqual(adjudication["authority"], [])
        self.assertEqual(
            adjudication["reason_code"], "arbiter_class_not_authorised"
        )
        self.assertEqual(outcome["deliberation"]["rounds_executed"], 1)

    def test_d5_appointed_arbiter_max_rounds_inert(self) -> None:
        """``appointed_arbiter`` is a single-evaluation strategy: an
        authored ``max_rounds`` is inert — one round executes and the
        unavailable arbiter produces AUTHORITY_UNAVAILABLE regardless of
        the ceiling."""
        result = self.run_scena(
            "D5ArbInert",
            _ARB_THREE_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _EV_MAJORITY,
                'conflict_resolution {\n  strategy: "appointed_arbiter"\n  max_rounds: 3\n  arbiter {\n    member_alias: "Arb"\n    authority: "resolve_deadlock"\n  }\n}',
            ),
            {
                "Analyst": _doc("ship"),
                "Skeptic": _doc("hold"),
                "Echo": _doc("ship"),
            },
            refuse=("Echo",),
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "AUTHORITY_UNAVAILABLE")
        self.assertEqual(outcome["reason"]["code"], "arbiter_unavailable")
        deliberation = outcome["deliberation"]
        self.assertEqual(deliberation["rounds_executed"], 1)
        self.assertNotIn("round_ceiling", deliberation)
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 3)

    def test_d5_arbiter_class_not_authorised_for_model_conflict(self) -> None:
        """An Arbiter appointed only for DEADLOCK cannot resolve a
        MODEL_CONFLICT: the conflict outcome stands VERBATIM with explicit
        not-authorised evidence naming the required permission — never an
        implicit authority expansion, never a silent fallback."""
        result = self.run_scena(
            "D5ArbClassBound",
            _ARB_THREE_MEMBER_BODY,
            _collective_decision(
                'mode: "both"',
                _EV_MAJORITY,
                _AUTHORISED_CCE,
                _PROJECTION_VERDICT,
                _appointed_arbiter("resolve_deadlock"),
            ),
            {
                "Analyst": _sdoc("hold", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _sdoc("ship", 0.1),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = self._collective_outcome(result)
        self.assertEqual(outcome["decision_status"], "MODEL_CONFLICT")
        self.assertEqual(outcome["reason"]["code"], "model_conflict")
        adjudication = outcome["arbiter_adjudication"]
        self.assertTrue(adjudication["attempted"])
        self.assertFalse(adjudication["authorised"])
        self.assertEqual(adjudication["conflict_class"], "MODEL_CONFLICT")
        self.assertEqual(
            adjudication["permission_required"], "resolve_model_conflict"
        )
        self.assertEqual(adjudication["authority"], ["resolve_deadlock"])
        self.assertEqual(
            adjudication["reason_code"], "arbiter_class_not_authorised"
        )
        self.assertEqual(outcome["deliberation"]["rounds_executed"], 1)
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 3)


# ---------------------------------------------------------------------------
# Preservation pins (DS-17) — the CCE engine remains byte-identical
# ---------------------------------------------------------------------------
class TestWs6dD5Preservation(unittest.TestCase):
    def test_ds17_cce_engine_byte_identical(self) -> None:
        """DS-17/D5-17 (engine-immutability component; also DS-18/D5-18
        preservation): the consensus engine is untouched by D5 (digest
        pin) — D5 deliberation wraps the accepted D4b adapter, never the
        engine."""
        engine_path = (
            Path(__file__).resolve().parents[2]
            / "cognition"
            / "consensus"
            / "engine.py"
        )
        digest = hashlib.sha256(engine_path.read_bytes()).hexdigest()
        self.assertEqual(digest, _CCE_ENGINE_SHA256)
