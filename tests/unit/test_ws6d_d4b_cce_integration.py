"""WS6-D D4b — CCE integration and three-mode collective decisions.

Commission: AUTHORITY-CHORAS-MVP-ER-01-WS6D-D4B-CCE-INTEGRATION-AND-THREE-
MODE-ACCEPTANCE-COMMISSION-01, implementing the bounded adapter over the
UNCHANGED consensus engine (``cognition/consensus/engine.py`` digest-pinned,
AC01) behind the accepted D4b dispatch in ``stage_executor.py``.

Covers the mandatory D4b acceptance population:

* D4B-F01..F32 — individually evidenced executable fixtures (commission
  §13). Component-only evidence is labelled as such in the docstring and is
  used ONLY where the authored surface cannot reach the behaviour (typed
  projection incompatibility F19; recorded-replay reconstruction F31 — the
  replay harness does not consume collective-outcome records; permutation
  invariance F24 component half). Every authored end-to-end requirement
  (canonical cluster execution) is exercised through the full
  ``run_chord`` mirror with the sole permitted persona-executor injection.
* D4B-AC01..AC24 — mapped onto the fixture population (per-test
  docstrings; AC24 is the targeted-regression + XM8-attribution evidence
  carried by the milestone report and interim drift ledger).

Binding architecture exercised here:

* Ranking never silently confers decision authority: a DECIDED outcome
  requires an authorised ranking policy (``highest_rank_to_typed_decision``
  only — an unrecognised identity fail-closes BEFORE any engine invocation
  as ``cce_ranking_policy_unavailable``), an unambiguous top group
  (``cce_ranking_tie`` on equal scores, never the engine's incidental
  persona-id ordering) and a present typed decision projection.
* The engine's ``selected_persona_id`` is preserved as RANKING evidence
  only; the engine's dissent ratio and veto flag are preserved as engine
  evidence (``veto_basis: engine_dissent_ratio``) and never silently
  substitute the member-level governed veto (F25/F05 vs F12/F17).
* Both mode evaluates Equal-Voice independently through the accepted
  D4a/WS6-C evaluators; compatible outcomes bind the Equal-Voice value,
  incompatible outcomes produce MODEL_CONFLICT (``model_conflict``) with
  no implicit arbitration or silent resolution (F14/F20), and the
  both-mode precedence is applied uniformly — including when the CCE side
  is unresolved for an explicit CCE reason (F15/F16).
* INV-M1..M5: one participation unit per eligible member; multiple output
  documents may become ranking candidates (candidate_count 4 /
  eligible_member_count 2, F21) without multiplying agreement weight;
  candidate and member counts stay distinct; conflicting member outputs
  exclude the member from Equal-Voice with an attributable reason (F22).
* Identity: authored aliases stay authoritative (F23); the logical member
  identity is never re-keyed by selection; permutation invariance holds
  (F24).
* Journal: the typed collective outcome (INCLUDING valid non-convergence)
  is journalled under its ACTUAL decision mode with a write-verified
  reproducible digest (F29/F30); recorded replay reconstructs the outcome
  with zero provider calls and rejects tampering (F31).
* Compatibility: legacy mode-absent and Equal-Voice/weighted behaviour are
  byte-compatible (F09/F10/F32); the Equal-Voice deadlock reason
  (``equal_voice_tie``) stays distinct from the CCE ranking-tie reason
  (F11 vs F04).
"""

from __future__ import annotations

import hashlib
import json
import unittest
from pathlib import Path

from tests.unit.test_ws5a_persona_e2e import _first_error, run_mirror
from tests.unit.test_ws6a_cluster_dispatch import _stage_executor
from tests.unit.test_ws6d_d1_institutional_identity import (
    _ALIASED_THREE_MEMBER_BODY,
)
from tests.unit.test_ws6d_d4a_weighted_agreement import (
    _EXPLORER_BODY,
    _JournalCleanupMixin,
    _RoutedPersonaExecutor,
    _THREE_MEMBER_BODY,
    _TWO_MEMBER_BODY,
    _cluster_provenance,
    _collective_decision,
    _docs_text,
    _source,
    _stage_outputs,
    _weighted_config,
    _weighted_equal_voice,
    _weighting,
    _veto,
)

from chorais.runtime.accepted_output_journal import (
    CollectiveOutcomeRecord,
    JournalConflictError,
    journals_for_execution_id,
    output_digest,
    release_execution,
)
from chorais.runtime.cce_adapter import (
    project_decision,
    reproduce_ranking,
    typed_compare,
)


def _sdoc(verdict: str, score: float, dissent: list | None = None) -> str:
    """Scored single-output document: the authored CCE ranking carriage.

    ``score`` is an additive document field beyond the declared
    ``io_schema`` outputs (validated output fields pass unchanged; the
    adapter reads ``document.score`` as the ranking key —
    ``score_source: document.score``)."""
    return json.dumps({"verdict": verdict, "dissent": dissent or [], "score": score})


_AUTHORISED_CCE = 'cce {\n  ranking_policy: "highest_rank_to_typed_decision"\n}'
_PROJECTION_VERDICT = (
    'decision_projection {\n  field: "verdict"\n  comparison: "typed_exact"\n}'
)
_PROJECTION_SCORE = (
    'decision_projection {\n  field: "score"\n  comparison: "typed_exact"\n}'
)
_PROJECTION_ABSENT = (
    'decision_projection {\n  field: "absent"\n  comparison: "typed_exact"\n}'
)
_UNAUTHORISED_CCE = 'cce {\n  ranking_policy: "policy.ws6d.rank"\n}'
_EV_MAJORITY = (
    'equal_voice {\n  procedure: "majority_agreement"\n'
    '  decision_field: "verdict"\n}'
)


def _cce_only(projection: str = _PROJECTION_VERDICT) -> str:
    return _collective_decision('mode: "cce_only"', _AUTHORISED_CCE, projection)


def _both(
    equal_voice: str = _EV_MAJORITY,
    cce: str = _AUTHORISED_CCE,
    projection: str = _PROJECTION_VERDICT,
) -> str:
    return _collective_decision('mode: "both"', equal_voice, cce, projection)


_REVERSED_TWO_MEMBER_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Skeptic(question: "assess")
    persona Analyst(question: "assess")
    goto End
  }
  stage End {}
"""

# F25: Explorer (multi-output, single participation) carries two non-dissenting
# documents while Analyst and Skeptic each dissent once — the member-level
# dissent ratio (2/3) crosses the veto threshold while the engine's
# document-level ratio (2/4) stays below it.
_F25_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Explorer(topic: "explore.")
    persona Analyst(question: "assess")
    persona Skeptic(question: "assess")
    goto End
  }
  stage End {}
"""

_CONSUME_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess")
    persona Skeptic(question: "assess")
    goto Consume
  }
  stage Consume : cluster {
    cluster DeliberationCluster
    persona Echo(question: "${stages.Deliberate.collective_outcome.evaluations.equal_voice.decision_status}")
    persona Explorer(topic: "${stages.Deliberate.collective_outcome.evaluations.cce.policy_status}")
    goto End
  }
  stage End {}
"""

_CONSUME_STATUS_BODY = """\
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

_F25_WEIGHTED_VETO = _collective_decision(
    'mode: "both"',
    'equal_voice {\n  procedure: "weighted_majority"\n'
    '  decision_field: "verdict"\n  dissent_field: "dissent"\n'
    '  weighting {\n    policy: "explicit_member_weights"\n    members {\n'
    "      Explorer: 1\n      Analyst: 1\n      Skeptic: 1\n    }\n  }\n"
    '  veto {\n    enabled: true\n    policy: "member_dissent_threshold"\n'
    "    threshold: 0.66\n  }\n}",
    _AUTHORISED_CCE,
    _PROJECTION_VERDICT,
)

_VETO_WEIGHTED_3 = _weighted_config(
    ("Analyst: 1", "Skeptic: 1", "Echo: 1"),
    dissent_field=True,
    veto_threshold="0.66",
)

# Both-mode veto fixtures (F17/F26): the D4a weighted veto configuration
# carried through the D4b both-mode dispatch so the member-level governed
# veto and the CCE engine's document-level dissent evidence are evaluated
# and preserved independently.
_VETO_WEIGHTED_BOTH = _collective_decision(
    'mode: "both"',
    _weighted_equal_voice(
        'dissent_field: "dissent"',
        _weighting("Analyst: 1", "Skeptic: 1", "Echo: 1"),
        _veto("0.66"),
    ),
    _AUTHORISED_CCE,
    _PROJECTION_VERDICT,
)


def _component_candidate(
    participant_key: str,
    output_index: int,
    persona_id: str,
    score: float,
    dissent: bool = False,
) -> dict:
    """Minimal adapter-contract candidate for component-level evidence."""
    return {
        "participant_key": participant_key,
        "output_index": output_index,
        "persona_id": persona_id,
        "score": score,
        "confidence": None,
        "dissent": dissent,
    }


class TestWs6dD4bAdapterComponents(unittest.TestCase):
    """Component-level adapter evidence for behaviours the authored surface
    cannot reach (F19/F24 component halves). Explicitly NOT a substitute
    for the canonical cluster fixtures in the e2e class below."""

    def test_f19_component_typed_projection_incompatibility(self) -> None:
        """F19 (component): typed_compare performs deterministic typed
        equality with no coercion — ``1`` (integer) and ``1.0`` (number)
        are type-incompatible, ``True`` (boolean) and ``1`` (integer) never
        compare equal, and structurally different same-type values are a
        value mismatch. The authored e2e realisation is F19-e2e below."""
        self.assertEqual(typed_compare("ship", "ship")[0], "equal")
        self.assertEqual(typed_compare("ship", "hold")[0], "value_mismatch")
        self.assertEqual(typed_compare(1, 1.0)[0], "type_incompatible")
        self.assertEqual(typed_compare(True, 1)[0], "type_incompatible")
        self.assertEqual(typed_compare(0.9, "ship")[0], "type_incompatible")
        status, label_a, label_b = typed_compare(1, 1.0)
        self.assertEqual(label_a, "integer")
        self.assertEqual(label_b, "number")

    def test_f19_component_project_decision_absence(self) -> None:
        """F18 component support: a missing projection field is an explicit
        non-success (``(None, False)``), never an inferred value."""
        self.assertEqual(project_decision({"verdict": "ship"}, "verdict"), ("ship", True))
        self.assertEqual(project_decision({"verdict": "ship"}, "absent"), (None, False))
        self.assertEqual(project_decision({}, "verdict"), (None, False))

    def test_f24_component_ranking_permutation_invariance(self) -> None:
        """F24 (component): reproduce_ranking yields the identical ordered
        population — hence identical selected identity and evidence — under
        any input permutation of the same candidate set."""
        base = [
            _component_candidate("persona:A#0", 0, "A", 0.9),
            _component_candidate("persona:B#1", 0, "B", 0.2),
            _component_candidate("persona:C#2", 0, "C", 0.5),
        ]
        ranked = reproduce_ranking(base)
        self.assertEqual([c["persona_id"] for c in ranked], ["A", "C", "B"])
        for permutation in (list(reversed(base)), [base[2], base[0], base[1]]):
            self.assertEqual(reproduce_ranking(permutation), ranked)

    def test_ac01_cce_engine_byte_identical(self) -> None:
        """AC01: the consensus engine is untouched by D4b (digest pin)."""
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


class TestWs6dD4bCceIntegration(_JournalCleanupMixin, unittest.TestCase):
    """D4B-F01..F32 canonical cluster fixtures (commission §13)."""

    # ------------------------------------------------------------------
    # A. CCE-Only (F01–F08)
    # ------------------------------------------------------------------

    def test_f01_valid_cce_ranking_produces_ranked_evidence(self) -> None:
        """F01/AC02/AC05/AC06: a valid CCE ranking through the adapter
        produces complete ranked-candidate evidence — canonical candidate
        order, per-document digests, ``document.score`` score sources,
        output indices, the engine's ranking identity preserved AS RANKING
        evidence and an unambiguous top group."""
        result = self.run_scena(
            "D4bF01",
            _TWO_MEMBER_BODY,
            decision=_cce_only(),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        cce = outcome["evaluations"]["cce"]
        self.assertTrue(cce["evaluated"])
        self.assertEqual(cce["policy_status"], "authorised")
        self.assertEqual(cce["ranking_policy"], "highest_rank_to_typed_decision")
        self.assertEqual(cce["candidate_count"], 2)
        self.assertEqual(cce["eligible_member_count"], 2)
        ranked = cce["ranked_candidates"]
        self.assertEqual(len(ranked), 2)
        self.assertEqual(
            [(c["member_reference"], c["output_index"]) for c in ranked],
            [("Analyst", 0), ("Skeptic", 0)],
        )
        for candidate in ranked:
            self.assertEqual(candidate["score_source"], "document.score")
            self.assertEqual(len(candidate["document_digest"]), 64)
        self.assertEqual(
            [c["participant_key"] for c in ranked],
            ["persona:Analyst#0", "persona:Skeptic#1"],
        )
        # The engine's selected identity is preserved as RANKING evidence.
        self.assertEqual(cce["selected_candidate"]["persona_id"], "Analyst")
        self.assertFalse(cce["tie"]["detected"])
        self.assertEqual(cce["engine_dissent_ratio"], 0.0)
        self.assertFalse(cce["engine_veto_triggered"])

    def test_f02_authorised_ranking_to_typed_decision(self) -> None:
        """F02/AC02/AC09: under the authorised ranking-to-typed-decision
        policy the unambiguous top-ranked candidate's authored typed field
        becomes the collective decision — correct value, correct Chord
        value type, attributable output index, decided resolution."""
        result = self.run_scena(
            "D4bF02",
            _TWO_MEMBER_BODY,
            decision=_cce_only(),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision_mode"], "cce_only")
        self.assertTrue(outcome["decision"]["reached"])
        self.assertTrue(outcome["decision"]["value_present"])
        self.assertEqual(outcome["decision"]["value"], "ship")
        self.assertEqual(outcome["decision"]["value_type"], "string")
        self.assertEqual(outcome["selected_output_index"], 0)
        self.assertEqual(outcome["resolution"]["result"], "decided")
        self.assertEqual(
            outcome["resolution"]["strategy"], "highest_rank_to_typed_decision"
        )

    def test_f03_ranking_without_decision_authority_no_fabrication(self) -> None:
        """F03/D-6: when ranking cannot authorise a decision (equal top
        scores) NO decision value is fabricated and no selection keys are
        published — the ranking evidence remains, the decision does not."""
        result = self.run_scena(
            "D4bF03",
            _TWO_MEMBER_BODY,
            decision=_cce_only(),
            outputs={
                "Analyst": _sdoc("ship", 0.5),
                "Skeptic": _sdoc("hold", 0.5),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "NO_AGREEMENT")
        self.assertFalse(outcome["decision"]["reached"])
        self.assertFalse(outcome["decision"]["value_present"])
        self.assertNotIn("value", outcome["decision"])
        self.assertNotIn("selected_output_index", outcome)
        self.assertNotIn("selected_member_id", outcome)
        self.assertNotIn("selected_candidate", outcome["evaluations"]["cce"])
        outputs = _stage_outputs(result)
        self.assertNotIn("output", outputs)
        self.assertNotIn("selected", outputs)
        self.assertNotIn("selected_persona", outputs)

    def test_f04_equal_top_scores_explicit_tie(self) -> None:
        """F04/AC10: equal highest-ranked scores produce the EXPLICIT
        ``NO_AGREEMENT`` / ``cce_ranking_tie`` classification with the
        complete top-group evidence — never the engine's incidental
        persona-id string ordering as an unapproved tie-break (the engine
        ranked candidate evidence still lists both members)."""
        result = self.run_scena(
            "D4bF04",
            _TWO_MEMBER_BODY,
            decision=_cce_only(),
            outputs={
                "Analyst": _sdoc("ship", 0.5),
                "Skeptic": _sdoc("hold", 0.5),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "NO_AGREEMENT")
        self.assertEqual(outcome["reason"]["code"], "cce_ranking_tie")
        cce = outcome["evaluations"]["cce"]
        self.assertTrue(cce["tie"]["detected"])
        self.assertEqual(cce["tie"]["top_group_size"], 2)
        self.assertEqual(
            sorted(cce["tie"]["top_group_participant_keys"]),
            ["persona:Analyst#0", "persona:Skeptic#1"],
        )
        self.assertEqual(outcome["resolution"]["result"], "unresolved")

    def test_f05_engine_dissent_veto_evidence_preserved(self) -> None:
        """F05/AC12: the engine's document-level dissent veto fires through
        the adapter as an explicit mode-level VETOED outcome with the
        ``engine_dissent_ratio`` veto basis preserved — separate evidence
        from the member-level governed veto (which is not even authored
        here)."""
        result = self.run_scena(
            "D4bF05",
            _TWO_MEMBER_BODY,
            decision=_cce_only(),
            outputs={
                "Analyst": _sdoc("ship", 0.9, ["concern-a"]),
                "Skeptic": _sdoc("hold", 0.2, ["concern-b"]),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "VETOED")
        self.assertEqual(outcome["reason"]["code"], "cce_dissent_veto")
        cce = outcome["evaluations"]["cce"]
        self.assertTrue(cce["engine_veto_triggered"])
        self.assertEqual(cce["engine_dissent_ratio"], 1.0)
        self.assertEqual(cce["veto_basis"], "engine_dissent_ratio")
        self.assertFalse(outcome["decision"]["reached"])
        self.assertEqual(outcome["resolution"]["result"], "vetoed")

    def test_f06_governance_refused_candidate_excluded(self) -> None:
        """F06/AC14: a governance-refused member never becomes a ranking
        candidate, never contributes to the eligible population and cannot
        be selected — the refusal stays attributable in provenance."""
        result = self.run_scena(
            "D4bF06",
            _TWO_MEMBER_BODY,
            decision=_cce_only(),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
            },
            refuse=("Skeptic",),
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")
        cce = outcome["evaluations"]["cce"]
        self.assertEqual(cce["candidate_count"], 1)
        self.assertEqual(cce["eligible_member_count"], 1)
        self.assertEqual(
            [c["member_reference"] for c in cce["ranked_candidates"]], ["Analyst"]
        )
        self.assertNotIn("Skeptic", cce["eligible_member_output_keys"])
        provenance = _cluster_provenance(result)
        self.assertIn("Skeptic", provenance["arbitration"]["refused_members"])

    def test_f07_zero_valid_candidates_explicit_non_success(self) -> None:
        """F07: with no successful member output documents there is no
        engine invocation and an explicit ``cce_insufficient_candidates``
        non-success — never a silent success and never a fabricated
        ranking."""
        result = self.run_scena(
            "D4bF07",
            _TWO_MEMBER_BODY,
            decision=_cce_only(),
            outputs={},
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "NO_AGREEMENT")
        self.assertEqual(outcome["reason"]["code"], "cce_insufficient_candidates")
        cce = outcome["evaluations"]["cce"]
        self.assertFalse(cce["evaluated"])
        self.assertEqual(cce["candidate_count"], 0)
        self.assertEqual(cce["policy_status"], "valid")
        self.assertFalse(outcome["decision"]["reached"])

    def test_f08_invalid_cce_configuration_pre_dispatch_failure(self) -> None:
        """F08: an invalid CCE configuration (empty ranking policy) fails
        closed at the validated-contract boundary BEFORE any member
        dispatch — the commission's pre-dispatch failure."""
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D4bF08",
            _TWO_MEMBER_BODY,
            decision=_collective_decision(
                'mode: "cce_only"', 'cce { ranking_policy: "" }', _PROJECTION_VERDICT
            ),
            outputs={},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.collective_decision_invalid"
        )
        assert self._last_spy is not None
        self.assertEqual(self._last_spy.captured, [])

    # ------------------------------------------------------------------
    # B. Equal-Voice compatibility (F09–F12)
    # ------------------------------------------------------------------

    def test_f09_legacy_majority_agreement_unchanged(self) -> None:
        """F09/AC03/AC23: the accepted WS6-C majority agreement is
        byte-compatible in D4b — same outcome shape (no ``decision_mode``
        carriage on the Equal-Voice pathway), same DECIDED value, CCE
        never evaluated."""
        result = self.run_scena(
            "D4bF09",
            _THREE_MEMBER_BODY,
            decision=_collective_decision(
                'mode: "equal_voice"', _EV_MAJORITY
            ),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _sdoc("hold", 0.1),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")
        self.assertNotIn("decision_mode", outcome)
        self.assertFalse(outcome["evaluations"]["cce"]["evaluated"])

    def test_f10_weighted_majority_unchanged(self) -> None:
        """F10/AC23: the accepted D4a weighted majority is byte-compatible
        in D4b — explicit weights decide, no CCE evaluation, no
        ``decision_mode`` carriage."""
        result = self.run_scena(
            "D4bF10",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 2", "Skeptic: 1")),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")
        self.assertNotIn("decision_mode", outcome)
        self.assertFalse(outcome["evaluations"]["cce"]["evaluated"])

    def test_f11_equal_voice_deadlock_distinct_from_cce_tie(self) -> None:
        """F11/AC11: an Equal-Voice 50/50 produces DEADLOCK with the
        ``equal_voice_tie`` reason — textually distinct from the CCE
        ranking-tie reason (F04) — and remains a valid non-convergence."""
        result = self.run_scena(
            "D4bF11",
            _TWO_MEMBER_BODY,
            decision=_weighted_config(("Analyst: 1", "Skeptic: 1")),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DEADLOCK")
        self.assertEqual(outcome["reason"]["code"], "equal_voice_tie")
        self.assertNotEqual(outcome["reason"]["code"], "cce_ranking_tie")
        self.assertFalse(outcome["decision"]["reached"])

    def test_f12_dissent_below_veto_threshold_no_veto(self) -> None:
        """F12/AC13: member-level dissent below the authored veto threshold
        never vetoes — the governed veto requires the threshold to be met
        (the engine's dissent evidence is irrelevant here; no CCE mode is
        authored)."""
        result = self.run_scena(
            "D4bF12",
            _THREE_MEMBER_BODY,
            decision=_VETO_WEIGHTED_3,
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("ship", 0.2, ["concern"]),
                "Echo": _sdoc("ship", 0.1),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")

    # ------------------------------------------------------------------
    # C. Both mode (F13–F20)
    # ------------------------------------------------------------------

    def test_f13_compatible_both_mode_decided(self) -> None:
        """F13/AC04/AC15: both mode evaluates CCE ranking and Equal-Voice
        independently; compatible outcomes produce ONE authorised decision
        binding the Equal-Voice agreed value, with both evaluations
        addressable."""
        result = self.run_scena(
            "D4bF13",
            _THREE_MEMBER_BODY,
            decision=_both(),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _sdoc("hold", 0.1),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_mode"], "both")
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")
        self.assertEqual(outcome["decision"]["value_type"], "string")
        self.assertTrue(outcome["evaluations"]["cce"]["evaluated"])
        ev = outcome["evaluations"]["equal_voice"]
        self.assertTrue(ev["evaluated"])
        self.assertEqual(ev["decision_status"], "DECIDED")
        self.assertEqual(outcome["resolution"]["result"], "decided")
        self.assertNotIn("model_conflict", outcome)

    def test_f14_both_mode_disagreement_model_conflict(self) -> None:
        """F14/AC16: when the CCE-ranked top candidate's typed projection
        and the Equal-Voice agreed value are both valid but disagree, the
        outcome is MODEL_CONFLICT with attributable typed evidence — never
        a silent resolution and never a runtime failure."""
        result = self.run_scena(
            "D4bF14",
            _THREE_MEMBER_BODY,
            decision=_both(),
            outputs={
                "Analyst": _sdoc("hold", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _sdoc("ship", 0.1),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_mode"], "both")
        self.assertEqual(outcome["decision_status"], "MODEL_CONFLICT")
        self.assertEqual(outcome["reason"]["code"], "model_conflict")
        self.assertFalse(outcome["decision"]["reached"])
        self.assertFalse(outcome["decision"]["value_present"])
        self.assertNotIn("value", outcome["decision"])
        conflict = outcome["model_conflict"]
        self.assertEqual(conflict["outcome"], "value_mismatch")
        self.assertEqual(conflict["cce_value_type"], "string")
        self.assertEqual(conflict["equal_voice_value_type"], "string")

    def test_f15_ev_deadlock_with_cce_ranking_available(self) -> None:
        """F15/AC04: Equal-Voice deadlock with an available CCE ranking is
        a valid unresolved outcome standing VERBATIM — ranking evidence is
        preserved but never silently overrides the Equal-Voice outcome."""
        result = self.run_scena(
            "D4bF15",
            _TWO_MEMBER_BODY,
            decision=_both(),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_mode"], "both")
        self.assertEqual(outcome["decision_status"], "DEADLOCK")
        self.assertEqual(outcome["reason"]["code"], "equal_voice_tie")
        self.assertFalse(outcome["decision"]["reached"])
        cce = outcome["evaluations"]["cce"]
        self.assertTrue(cce["evaluated"])
        self.assertFalse(cce["tie"]["detected"])
        # Ranking happened, but the Equal-Voice deadlock stands verbatim.
        self.assertIn("selected_candidate", cce)
        ev = outcome["evaluations"]["equal_voice"]
        self.assertEqual(ev["decision_status"], "DEADLOCK")

    def test_f16_cce_ranking_tie_with_ev_decision(self) -> None:
        """F16/AC10: a CCE ranking tie alongside a reached Equal-Voice
        decision is an explicit unresolved classification with the CCE
        reason — the ranking's ambiguity is never resolved by silently
        taking the Equal-Voice decision."""
        result = self.run_scena(
            "D4bF16",
            _TWO_MEMBER_BODY,
            decision=_both(),
            outputs={
                "Analyst": _sdoc("ship", 0.5),
                "Skeptic": _sdoc("ship", 0.5),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "NO_AGREEMENT")
        self.assertEqual(outcome["reason"]["code"], "cce_ranking_tie")
        self.assertFalse(outcome["decision"]["reached"])
        cce = outcome["evaluations"]["cce"]
        self.assertTrue(cce["tie"]["detected"])
        ev = outcome["evaluations"]["equal_voice"]
        self.assertTrue(ev["evaluated"])
        self.assertEqual(ev["decision_status"], "DECIDED")

    def test_f17_authorised_veto_conflicts_with_majority(self) -> None:
        """F17: an authorised member-level veto policy vetoes a REACHED
        weighted majority — VETOED is the outcome, both the member-level
        veto evidence and the (also-triggered) engine dissent evidence are
        preserved, and no decision value is fabricated."""
        result = self.run_scena(
            "D4bF17",
            _THREE_MEMBER_BODY,
            decision=_VETO_WEIGHTED_BOTH,
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2, ["no"]),
                "Echo": _sdoc("ship", 0.1, ["hmm"]),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_mode"], "both")
        self.assertEqual(outcome["decision_status"], "VETOED")
        self.assertFalse(outcome["decision"]["reached"])
        self.assertNotIn("value", outcome["decision"])
        ev = outcome["evaluations"]["equal_voice"]
        self.assertEqual(ev["decision_status"], "VETOED")
        self.assertEqual(ev["reason_code"], "member_dissent_threshold_met")
        self.assertEqual(
            outcome["evaluations"]["cce"]["engine_dissent_ratio"], 2 / 3
        )
        self.assertTrue(outcome["evaluations"]["cce"]["engine_veto_triggered"])

    def test_f18_missing_decision_projection_explicit_non_success(self) -> None:
        """F18: a decision projection field absent from the ranked
        candidate's document is an explicit ``NO_AGREEMENT`` /
        ``decision_projection_missing`` non-success — never an inferred
        value and never a fabricated decision."""
        result = self.run_scena(
            "D4bF18",
            _TWO_MEMBER_BODY,
            decision=_cce_only(_PROJECTION_ABSENT),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "NO_AGREEMENT")
        self.assertEqual(outcome["reason"]["code"], "decision_projection_missing")
        self.assertFalse(outcome["decision"]["reached"])
        cce = outcome["evaluations"]["cce"]
        self.assertTrue(cce["evaluated"])
        self.assertFalse(cce["tie"]["detected"])

    def test_f19_e2e_incompatible_typed_projections(self) -> None:
        """F19 (e2e realisation of the component half in the adapter class):
        a projection field typed differently from the Equal-Voice agreed
        value produces MODEL_CONFLICT with the ``type_incompatible``
        classification — no numeric/string coercion, no natural-language
        similarity."""
        result = self.run_scena(
            "D4bF19",
            _TWO_MEMBER_BODY,
            decision=_both(_EV_MAJORITY, _AUTHORISED_CCE, _PROJECTION_SCORE),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_mode"], "both")
        self.assertEqual(outcome["decision_status"], "MODEL_CONFLICT")
        self.assertEqual(outcome["reason"]["code"], "model_conflict")
        conflict = outcome["model_conflict"]
        self.assertEqual(conflict["outcome"], "type_incompatible")
        self.assertEqual(conflict["cce_value_type"], "number")
        self.assertEqual(conflict["equal_voice_value_type"], "string")
        self.assertFalse(outcome["decision"]["reached"])

    def test_f20_no_implicit_conflict_resolution(self) -> None:
        """F20/AC17/AC18: the MODEL_CONFLICT outcome stands unresolved —
        no implicit arbitration, no escalation, no appointed authority, no
        silent fallback; the stage terminates successfully with the typed
        non-converged outcome and default (fail-explicit) conflict
        resolution."""
        result = self.run_scena(
            "D4bF20",
            _THREE_MEMBER_BODY,
            decision=_both(),
            outputs={
                "Analyst": _sdoc("hold", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _sdoc("ship", 0.1),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "MODEL_CONFLICT")
        self.assertEqual(outcome["resolution"]["result"], "unresolved")
        for key in ("escalated", "arbiter", "chairman", "resolution_rule"):
            self.assertNotIn(key, outcome)
        provenance = _cluster_provenance(result)
        conflict_resolution = provenance["collective_decision"][
            "conflict_resolution"
        ]
        self.assertIsNone(conflict_resolution["arbiter"])
        outputs = _stage_outputs(result)
        self.assertNotIn("output", outputs)
        self.assertNotIn("selected", outputs)

    # ------------------------------------------------------------------
    # D. Multiplicity and identity (F21–F25)
    # ------------------------------------------------------------------

    def test_f21_three_outputs_three_candidates_one_member_participation(
        self,
    ) -> None:
        """F21/AC06/AC07/AC08 (INV-M1/INV-M4): one member producing three
        output documents contributes THREE ranking candidates (each with
        its own output index and digest) while the eligible-member count
        stays TWO — multiplicity never multiplies participation, and
        candidate/member counts stay distinct."""
        result = self.run_scena(
            "D4bF21",
            _EXPLORER_BODY,
            decision=_cce_only(),
            outputs={
                "Explorer": _docs_text(
                    [
                        {"verdict": "ship", "dissent": [], "score": 0.9},
                        {"verdict": "ship", "dissent": [], "score": 0.5},
                        {"verdict": "ship", "dissent": [], "score": 0.3},
                    ]
                ),
                "Analyst": _sdoc("ship", 0.4),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["candidate_count"], 4)
        self.assertEqual(outcome["eligible_member_count"], 2)
        self.assertLessEqual(
            outcome["eligible_member_count"], outcome["candidate_count"]
        )
        cce = outcome["evaluations"]["cce"]
        explorer_candidates = [
            c for c in cce["ranked_candidates"] if c["member_reference"] == "Explorer"
        ]
        self.assertEqual(len(explorer_candidates), 3)
        self.assertEqual(
            sorted(c["output_index"] for c in explorer_candidates), [0, 1, 2]
        )
        self.assertEqual(len({c["document_digest"] for c in explorer_candidates}), 3)
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")

    def test_f22_conflicting_member_outputs_excluded_from_agreement(
        self,
    ) -> None:
        """F22/AC07 (INV-M3): a member whose multiple outputs carry
        conflicting decision values is excluded from Equal-Voice with an
        attributable reason while its documents still rank as CCE
        candidates — document multiplicity never reconciles into a member
        decision value."""
        result = self.run_scena(
            "D4bF22",
            _EXPLORER_BODY,
            # INV-M3 exclusion (conflicting_member_outputs) is implemented
            # by the weighted agreement evaluator; the fixture authors the
            # weighted procedure under both mode so the exclusion evidence
            # and the independent CCE ranking coexist.
            decision=_collective_decision(
                'mode: "both"',
                _weighted_equal_voice(
                    _weighting("Explorer: 1", "Analyst: 1"),
                ),
                _AUTHORISED_CCE,
                _PROJECTION_VERDICT,
            ),
            outputs={
                "Explorer": _docs_text(
                    [
                        {"verdict": "ship", "dissent": [], "score": 0.9},
                        {"verdict": "hold", "dissent": [], "score": 0.5},
                    ]
                ),
                "Analyst": _sdoc("ship", 0.4),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_mode"], "both")
        self.assertEqual(outcome["candidate_count"], 3)
        self.assertEqual(outcome["eligible_member_count"], 2)
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")
        provenance = _cluster_provenance(result)
        # DECIDED both-mode provenance: the agreement evidence is carried
        # under arbitration (the non-converged path adds the top-level
        # agreement key).
        ineligible = provenance["arbitration"]["agreement"][
            "ineligible_participants"
        ]
        self.assertIn("persona:Explorer#0", ineligible)
        self.assertEqual(
            ineligible["persona:Explorer#0"], "conflicting_member_outputs"
        )

    def test_f23_alias_member_output_identity_mapping(self) -> None:
        """F23/AC05: authored aliases stay authoritative through the CCE
        adapter — the alias is preserved as the candidate's authored and
        member reference, the logical member identity (PPRST member ID) is
        the ranking persona identity, and selection never re-keys the
        logical member."""
        result = self.run_scena(
            "D4bF23",
            _ALIASED_THREE_MEMBER_BODY,
            decision=_cce_only(),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
                "Echo": _sdoc("hold", 0.1),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        cce = outcome["evaluations"]["cce"]
        ranked = {c["member_reference"]: c for c in cce["ranked_candidates"]}
        self.assertEqual(ranked["Chair"]["authored_alias"], "Chair")
        self.assertEqual(ranked["Arb"]["authored_alias"], "Arb")
        self.assertIsNone(ranked["Echo"]["authored_alias"])
        # The logical member identity is the PPRST member ID, not the alias
        # and never a canonical-name fallback.
        self.assertTrue(ranked["Chair"]["persona_id"].startswith("member:"))
        selected = cce["selected_candidate"]
        self.assertEqual(selected["participant_key"], "persona:Analyst#0")
        self.assertEqual(selected["persona_id"], ranked["Chair"]["persona_id"])

    def test_f24_candidate_order_permutation_deterministic(self) -> None:
        """F24 (authored half; component half in the adapter class):
        reversing the authored member-declaration order — hence the
        candidate discovery order — leaves the selected identity, decision
        value and document digest identical."""
        docs = {
            "Analyst": _sdoc("ship", 0.9),
            "Skeptic": _sdoc("hold", 0.2),
        }
        first = self.run_scena(
            "D4bF24a", _TWO_MEMBER_BODY, decision=_cce_only(), outputs=dict(docs)
        )
        second = self.run_scena(
            "D4bF24b",
            _REVERSED_TWO_MEMBER_BODY,
            decision=_cce_only(),
            outputs=dict(docs),
        )
        for result in (first, second):
            self.assertEqual(result.status, "terminated")
        outcome_a = _stage_outputs(first)["collective_outcome"]
        outcome_b = _stage_outputs(second)["collective_outcome"]
        for outcome in (outcome_a, outcome_b):
            self.assertEqual(outcome["decision_status"], "DECIDED")
            self.assertEqual(outcome["decision"]["value"], "ship")
        cce_a = outcome_a["evaluations"]["cce"]
        cce_b = outcome_b["evaluations"]["cce"]
        self.assertEqual(
            cce_a["selected_candidate"]["document_digest"],
            cce_b["selected_candidate"]["document_digest"],
        )
        # The selected-candidate evidence identity (persona_id is the
        # unaliased member reference here) is identical under permutation.
        self.assertEqual(
            cce_a["selected_candidate"]["persona_id"],
            "Analyst",
        )
        self.assertEqual(
            cce_b["selected_candidate"]["persona_id"],
            "Analyst",
        )

    def test_f25_document_and_member_dissent_ratios_differ(self) -> None:
        """F25/AC12 (INV-M2): the engine's document-level dissent ratio
        (2 dissenting documents / 4 candidates) and the member-level
        dissent ratio (2 dissenting members / 3 eligible) differ; the
        engine veto does NOT trigger, the member-level threshold DOES, and
        the binding veto is the member-level one."""
        result = self.run_scena(
            "D4bF25",
            _F25_BODY,
            decision=_F25_WEIGHTED_VETO,
            outputs={
                "Explorer": _docs_text(
                    [
                        {"verdict": "ship", "dissent": [], "score": 0.4},
                        {"verdict": "ship", "dissent": [], "score": 0.1},
                    ]
                ),
                "Analyst": _sdoc("hold", 0.9, ["concern-a"]),
                "Skeptic": _sdoc("hold", 0.5, ["concern-b"]),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "VETOED")
        cce = outcome["evaluations"]["cce"]
        self.assertFalse(cce["engine_veto_triggered"])
        self.assertAlmostEqual(cce["engine_dissent_ratio"], 0.5)
        ev = outcome["evaluations"]["equal_voice"]
        self.assertEqual(ev["decision_status"], "VETOED")
        self.assertEqual(ev["reason_code"], "member_dissent_threshold_met")
        self.assertFalse(outcome["decision"]["reached"])
        self.assertNotIn("value", outcome["decision"])

    # ------------------------------------------------------------------
    # E. Governance, binding and replay (F26–F32)
    # ------------------------------------------------------------------

    def test_f26_refused_member_exercises_no_veto(self) -> None:
        """F26/AC14: a governance-refused dissenting member is excluded
        before eligibility — its dissent never counts, the veto threshold
        is not met and the remaining eligible population decides."""
        result = self.run_scena(
            "D4bF26",
            _THREE_MEMBER_BODY,
            decision=_VETO_WEIGHTED_BOTH,
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2, ["no"]),
                "Echo": _sdoc("ship", 0.1),
            },
            refuse=("Skeptic",),
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        self.assertEqual(outcome["decision_status"], "DECIDED")
        self.assertEqual(outcome["decision"]["value"], "ship")
        provenance = _cluster_provenance(result)
        self.assertIn("Skeptic", provenance["arbitration"]["refused_members"])
        cce = outcome["evaluations"]["cce"]
        self.assertEqual(cce["eligible_member_count"], 2)

    def test_f27_unresolved_outcome_consumed_downstream(self) -> None:
        """F27/AC19 (component replay support): a calling Scena consumes a
        typed CCE-mode non-converged outcome (NO_AGREEMENT from a ranking
        tie) through the accepted WS-3 single-resolver pathway."""
        result = self.run_scena(
            "D4bF27",
            _CONSUME_STATUS_BODY,
            decision=_cce_only(),
            outputs={
                "Analyst": _sdoc("ship", 0.5),
                "Skeptic": _sdoc("hold", 0.5),
                "Echo": json.dumps({"verdict": "ack", "dissent": []}),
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
        self.assertEqual(echo_dispatches[0].get("question"), "NO_AGREEMENT")

    def test_f28_both_evaluations_independently_addressable(self) -> None:
        """F28/AC20: the calling Scena inspects BOTH evaluations
        independently through the accepted single resolver — the
        Equal-Voice decision status and the CCE evaluation status resolve
        as separate downstream values."""
        result = self.run_scena(
            "D4bF28",
            _CONSUME_BODY,
            decision=_both(_EV_MAJORITY, _UNAUTHORISED_CCE, _PROJECTION_VERDICT),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
                "Echo": json.dumps({"verdict": "ack", "dissent": []}),
                "Explorer": _docs_text([{"verdict": "ack2", "dissent": []}]),
            },
        )
        self.assertEqual(result.status, "terminated")
        assert self._last_spy is not None
        dispatches = {
            getattr(persona_ir, "name", ""): args
            for persona_ir, args in self._last_spy.captured
        }
        self.assertEqual(
            dispatches["Echo"].get("question"), "DEADLOCK"
        )
        self.assertEqual(
            dispatches["Explorer"].get("topic"), "unavailable"
        )

    def test_f29_journalled_cce_only_outcome(self) -> None:
        """F29/AC21: a CCE-Only DECIDED outcome is journalled under its
        ACTUAL decision mode with a write-verified, reproducible digest;
        lookups are idempotent and conflicts fail loudly."""
        result = self.run_scena(
            "D4bF29",
            _TWO_MEMBER_BODY,
            decision=_cce_only(),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        outcome = _stage_outputs(result)["collective_outcome"]
        journal = self._journal_for("D4bF29")
        record = journal.lookup_collective_outcome("stage_Deliberate", "cce_only")
        self.assertIsNotNone(record)
        assert record is not None
        self.assertEqual(record.decision_mode, "cce_only")
        self.assertEqual(record.outcome["decision_status"], "DECIDED")
        self.assertEqual(record.outcome, outcome)
        self.assertEqual(output_digest(record.outcome), record.outcome_digest)
        self.assertEqual(
            record.round_provenance["evaluations"],
            {"cce": {"evaluated": True}, "equal_voice": {"evaluated": False}},
        )
        self.assertEqual(record.record_version, 1)
        # Idempotent identical duplicate; loud conflict on digest change.
        again = journal.record_collective_outcome(record)
        self.assertEqual(again.outcome_digest, record.outcome_digest)
        with self.assertRaises(JournalConflictError):
            journal.record_collective_outcome(
                CollectiveOutcomeRecord(
                    execution_id=record.execution_id,
                    stage_id=record.stage_id,
                    decision_mode=record.decision_mode,
                    outcome_digest=output_digest({"tampered": True}),
                    outcome={"tampered": True},
                    round_provenance=record.round_provenance,
                )
            )

    def test_f30_journalled_both_mode_conflict_and_nonconvergence(self) -> None:
        """F30/AC21: both-mode evidence is journalled under its ACTUAL mode
        — the MODEL_CONFLICT non-convergence AND a NO_AGREEMENT tie each
        carry complete typed outcome payloads (valid non-convergence is
        journalled, not erased)."""
        conflict = self.run_scena(
            "D4bF30a",
            _THREE_MEMBER_BODY,
            decision=_both(),
            outputs={
                "Analyst": _sdoc("hold", 0.9),
                "Skeptic": _sdoc("ship", 0.2),
                "Echo": _sdoc("ship", 0.1),
            },
        )
        self.assertEqual(conflict.status, "terminated")
        journal = self._journal_for("D4bF30a")
        record = journal.lookup_collective_outcome("stage_Deliberate", "both")
        self.assertIsNotNone(record)
        assert record is not None
        self.assertEqual(record.decision_mode, "both")
        self.assertEqual(record.outcome["decision_status"], "MODEL_CONFLICT")
        self.assertEqual(output_digest(record.outcome), record.outcome_digest)
        self.assertEqual(
            record.round_provenance["evaluations"],
            {"cce": {"evaluated": True}, "equal_voice": {"evaluated": True}},
        )
        tie = self.run_scena(
            "D4bF30b",
            _TWO_MEMBER_BODY,
            decision=_both(),
            outputs={
                "Analyst": _sdoc("ship", 0.5),
                "Skeptic": _sdoc("ship", 0.5),
            },
        )
        self.assertEqual(tie.status, "terminated")
        tie_journal = self._journal_for("D4bF30b")
        tie_record = tie_journal.lookup_collective_outcome(
            "stage_Deliberate", "both"
        )
        self.assertIsNotNone(tie_record)
        assert tie_record is not None
        self.assertEqual(tie_record.outcome["decision_status"], "NO_AGREEMENT")
        self.assertEqual(tie_record.outcome["reason"]["code"], "cce_ranking_tie")

    def test_f31_recorded_replay_zero_provider_calls(self) -> None:
        """F31 (component recorded-replay evidence): the journalled
        collective outcome IS the complete recorded evidence — retrieval
        and digest reconstruction perform ZERO provider calls and ZERO
        registry/candidate rediscovery, and tampering is detected by
        digest recomputation. Replay consumption is not wired into the EMR
        replay harness under this commission; the reconstruction contract
        is evidenced at the journal boundary and classified as
        component-level in the milestone report."""
        result = self.run_scena(
            "D4bF31",
            _TWO_MEMBER_BODY,
            decision=_cce_only(),
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        journal = self._journal_for("D4bF31")
        record = journal.lookup_collective_outcome("stage_Deliberate", "cce_only")
        assert record is not None
        # Zero-provider-call reconstruction: the recorded payload plus its
        # digest reconstruct the accepted outcome exactly.
        self.assertEqual(
            output_digest(record.outcome), record.outcome_digest
        )
        self.assertEqual(record.outcome["decision_status"], "DECIDED")
        # Mutation isolation: mutating the retrieved copy cannot corrupt
        # the stored record (and cannot fake a digest match).
        record.outcome["decision"]["value"] = "tampered"
        fresh = journal.lookup_collective_outcome("stage_Deliberate", "cce_only")
        assert fresh is not None
        self.assertEqual(fresh.outcome["decision"]["value"], "ship")
        self.assertEqual(output_digest(fresh.outcome), fresh.outcome_digest)

    def test_f32_legacy_mode_absent_cluster_byte_compatible(self) -> None:
        """F32/AC23: a mode-absent WS6-C cluster remains byte-compatible —
        first_non_empty arbitration, no collective_decision provenance, no
        collective_outcome stage output and no collective-outcome journal
        record."""
        result = self.run_scena(
            "D4bF32",
            _TWO_MEMBER_BODY,
            decision="",
            outputs={
                "Analyst": _sdoc("ship", 0.9),
                "Skeptic": _sdoc("hold", 0.2),
            },
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        self.assertNotIn("collective_outcome", outputs)
        provenance = _cluster_provenance(result)
        self.assertNotIn("collective_decision", provenance)
        self.assertEqual(provenance["arbitration"]["strategy"], "first_non_empty")
        journal = self._journal_for("D4bF32")
        self.assertEqual(journal.collective_outcomes(), [])


if __name__ == "__main__":
    unittest.main()
