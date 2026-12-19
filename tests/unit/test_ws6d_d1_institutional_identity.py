"""WS6-D D1 — Authored institutional identity (Arbiter and Chairman).

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-
MILESTONE-EXECUTION-COMMISSION-01 (§5 institutional Arbiter and Chairman;
§8 Tier A ``chorais/runtime/stage_executor.py``; §11 Milestone D1) under the
accepted design instruments (WS6D D0 design package D01..D24; D0 addendum;
D0 Authority review with the F07/F07a/F24 corrections; D1 pre-implementation
approval record determinations #1–#4).

Covers the D1 checklist:

* Authored appointment contract validated BEFORE any member dispatch
  (fail-closed, mirroring the WS6-A ceiling and WS6-C M6 agreement gates):
  the closed ``consensus_behaviour.collective_decision`` vocabulary, the
  mandatory closed three-mode ``mode``, the optional ``chairman`` alias,
  mode-specific ``equal_voice``/``cce``/``decision_projection`` sub-blocks
  (reuse of the WS6-C M6 agreement validator with ``first_non_empty``
  excluded per D0 D04) and the optional ``conflict_resolution`` block with
  its closed strategy vocabulary.
* Alias resolution: an appointed Arbiter or Chairman is identified by an
  authored member alias that must resolve to exactly one declared cluster
  member alias — never by persona name (D-7). Zero resolutions fail as
  unresolvable; more than one fails as ambiguous. "Missing/refused authority
  handled explicitly" at D1 is this pre-dispatch alias validation failure
  (approval-record determination #2).
* Interim gate (approval-record determination #1, amended by the D4a
  commission): a validated WS6-D contract is fail-closed behind
  ``collective_decision_not_active`` with ZERO member dispatches for the
  ``cce_only`` and ``both`` modes; D4b replaces that gate with three-mode
  dispatch. Under WS6-D D4a the ``equal_voice`` mode is ACTIVATED: the
  validated contract evaluates runtime-local deterministic agreement
  (weighted_majority through the D4a evaluator; unweighted Equal-Voice
  through the unchanged WS6-C evaluator) and publishes a D0
  ``collective_outcome`` stage output — non-DECIDED outcomes are valid
  non-converged results, never runtime failures.
* Legacy compatibility: absent or empty collective-decision configuration
  leaves the accepted WS6-C pathway byte-identical (``first_non_empty``
  arbitration, no ``collective_decision`` output key, no CCE invocation).

No CCE invocation occurs and the consensus engine remains unwired (O-R10
activation is authorised for D4b; pause #5 narrow exception unused).
"""

from __future__ import annotations

import json
import unittest

from tests.unit.test_ws5a_persona_dispatch import _Stub
from tests.unit.test_ws5a_persona_e2e import _first_error, run_mirror
from tests.unit.test_ws6a_cluster_dispatch import _stage_executor

from chorais.runtime.accepted_output_journal import (
    journals_for_execution_id,
    release_execution,
)
from chorais.runtime.persona_executor import PersonaResult
from chorais.runtime.stage_executor import StageResult

_MOCK_DOC = {"verdict": "ship", "dissent": []}


def _doc(verdict: str) -> str:
    return json.dumps({"verdict": verdict, "dissent": []})


# ---------------------------------------------------------------------------
# Fixture sources
# ---------------------------------------------------------------------------

_PREAMBLE = """\
persona > cognition Analyst@1.0.0 {
  description: "WS6-D D1 institutional-identity persona (first seat)."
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
  description: "WS6-D D1 institutional-identity persona (second seat)."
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
  description: "WS6-D D1 institutional-identity persona (third seat)."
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

cluster > cognition DeliberationCluster@1.0.0 {
  description: "WS6-D D1 institutional-identity conformance cluster."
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
    """Authored collective-decision block via the closed cluster-config
    vocabulary: ``consensus_behaviour { collective_decision { ... } }``."""
    lines = ["consensus_behaviour {", "  collective_decision {"]
    lines.extend(body_lines)
    lines.append("  }")
    lines.append("}")
    return "\n".join(lines)


def _equal_voice_block(procedure: str | None = "majority_agreement") -> str:
    lines = ["equal_voice {"]
    if procedure is not None:
        lines.append(f'  procedure: "{procedure}"')
    lines.append('  decision_field: "verdict"')
    lines.append("}")
    return "\n".join(lines)


_CCE_BLOCK = "cce {\n  ranking_policy: \"policy.ws6d.rank\"\n}"
# D4b-authorised ranking policy (WS6D_CCE_RANKING_POLICIES).
_AUTHORISED_CCE_BLOCK = (
    "cce {\n  ranking_policy: \"highest_rank_to_typed_decision\"\n}"
)
_PROJECTION_BLOCK = (
    "decision_projection {\n  field: \"verdict\"\n  comparison: \"typed_exact\"\n}"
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

_ALIASED_THREE_MEMBER_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess") as Chair
    persona Skeptic(question: "assess") as Arb
    persona Echo(question: "assess")
    goto End
  }
  stage End {}
"""

_AMBIGUOUS_ALIAS_BODY = """\
  stage Deliberate : cluster {
    cluster DeliberationCluster
    persona Analyst(question: "assess") as Twin
    persona Skeptic(question: "assess") as Twin
    persona Echo(question: "assess")
    goto End
  }
  stage End {}
"""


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
    ):
        self._scena_ids.append(scena_id)
        self._last_spy = _RoutedPersonaExecutor(outputs)
        return run_mirror(
            _source(scena_id, body, decision=decision),
            filename=f"{scena_id.lower()}.chord",
            spy=self._last_spy,
        )

    def tearDown(self) -> None:
        for scena_id in self._scena_ids:
            release_execution(f"trace:{scena_id}")
        self._scena_ids.clear()
        super().tearDown()


class _RoutedPersonaExecutor:
    """Duck-typed persona-executor injection (the sole permitted run_chord
    difference): per-persona routed outputs and dispatch capture."""

    def __init__(self, outputs: dict[str, str]):
        self._outputs = outputs
        self.captured: list = []

    @property
    def compatibility_diagnostics(self) -> list:
        return []

    def execute(self, persona_ir, arguments, context):
        self.captured.append(persona_ir)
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


def _cluster_provenance(result, stage_id: str = "stage_Deliberate") -> dict:
    """Read the D4a collective-decision provenance from the ``stage_end``
    event metadata (the stage-executor pops the reserved ``stage_locals``
    key at stage end; the mirror ``RuntimeResult`` carries no ``stage_locals``)."""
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


# ---------------------------------------------------------------------------
# Class A — legacy compatibility (absent / empty configuration)
# ---------------------------------------------------------------------------


class TestWs6dLegacyCompatibility(_JournalCleanupMixin, unittest.TestCase):
    """Absent or empty collective-decision configuration keeps the accepted
    WS6-C pathway byte-identical: ``first_non_empty`` arbitration, no
    ``collective_decision`` output key, normal member dispatch."""

    def test_absent_decision_config_legacy_byte_identical(self) -> None:
        result = self.run_scena(
            "D1LegacyAbsent",
            _TWO_MEMBER_BODY,
            "",
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        arbitration = outputs["arbitration"]
        self.assertEqual(arbitration["strategy"], "first_non_empty")
        self.assertEqual(
            arbitration["classification"], "deterministic_minimal_arbitration"
        )
        self.assertNotIn("collective_decision", outputs)
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 2)

    def test_empty_collective_decision_mapping_treated_as_absent(self) -> None:
        result = self.run_scena(
            "D1LegacyEmpty",
            _TWO_MEMBER_BODY,
            "consensus_behaviour { collective_decision {} }",
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        outputs = _stage_outputs(result)
        self.assertEqual(outputs["arbitration"]["strategy"], "first_non_empty")
        self.assertNotIn("collective_decision", outputs)


# ---------------------------------------------------------------------------
# Class B — structural validation (fail-closed BEFORE dispatch)
# ---------------------------------------------------------------------------


class TestWs6dStructuralValidation(_JournalCleanupMixin, unittest.TestCase):
    """Closed top-level vocabulary, mandatory mode and chairman typing fail
    closed with zero member dispatches."""

    def test_unknown_top_level_key_fails_closed(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValUnknownKey",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _equal_voice_block(),
                'bogus_key: "x"',
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertIn("bogus_key", error["metadata"]["unknown_keys"])
        self.assertEqual(routed.captured, [])

    def test_missing_mode_fails_closed(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValMissingMode",
            _TWO_MEMBER_BODY,
            _collective_decision(_equal_voice_block()),
            {},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_unsupported_mode_fails_explicitly(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValUnsupportedMode",
            _TWO_MEMBER_BODY,
            _collective_decision('mode: "weighted_vote"', _equal_voice_block()),
            {},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_mode_unsupported"
        )
        self.assertEqual(error["metadata"]["mode"], "weighted_vote")
        self.assertEqual(
            error["metadata"]["accepted_modes"],
            ["both", "cce_only", "equal_voice"],
        )
        self.assertEqual(routed.captured, [])

    def test_chairman_non_string_fails_closed(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValChairmanType",
            _TWO_MEMBER_BODY,
            _collective_decision('mode: "equal_voice"', 'chairman: 7'),
            {},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(routed.captured, [])


# ---------------------------------------------------------------------------
# Class C — mode-specific sub-block contracts
# ---------------------------------------------------------------------------


class TestWs6dModeSubBlockValidation(_JournalCleanupMixin, unittest.TestCase):
    """The equal_voice / cce / decision_projection sub-blocks are required,
    forbidden or inert per the authored mode (never silently absorbed)."""

    def test_equal_voice_sub_block_required_for_equal_voice_mode(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValEvMissing",
            _TWO_MEMBER_BODY,
            _collective_decision('mode: "equal_voice"'),
            {},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_equal_voice_sub_block_forbidden_under_cce_only(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValEvForbiddenCceOnly",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "cce_only"',
                _equal_voice_block(),
                _CCE_BLOCK,
                _PROJECTION_BLOCK,
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["mode"], "cce_only")
        self.assertEqual(routed.captured, [])

    def test_cce_sub_block_forbidden_under_equal_voice_mode(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValCceForbiddenEv",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _equal_voice_block(),
                _CCE_BLOCK,
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["forbidden_keys"], ["cce"])
        self.assertEqual(routed.captured, [])

    def test_projection_sub_block_forbidden_under_equal_voice_mode(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValProjForbiddenEv",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _equal_voice_block(),
                _PROJECTION_BLOCK,
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["forbidden_keys"], ["decision_projection"])
        self.assertEqual(routed.captured, [])

    def test_cce_sub_block_required_for_both_mode(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValCceMissingBoth",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "both"', _equal_voice_block(), _PROJECTION_BLOCK
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["mode"], "both")
        self.assertEqual(routed.captured, [])

    def test_projection_sub_block_required_for_both_mode(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValProjMissingBoth",
            _TWO_MEMBER_BODY,
            _collective_decision('mode: "both"', _equal_voice_block(), _CCE_BLOCK),
            {},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_bad_ranking_policy_fails_closed(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValRankingPolicy",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "cce_only"',
                'cce { ranking_policy: "" }',
                _PROJECTION_BLOCK,
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_comparison_must_be_explicit(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValComparisonImplicit",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "cce_only"',
                _CCE_BLOCK,
                'decision_projection { field: "verdict" }',
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.collective_decision_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_comparison_must_be_typed_exact(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValComparisonValue",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "cce_only"',
                _CCE_BLOCK,
                'decision_projection { field: "verdict" comparison: "semantic" }',
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["comparison"], "semantic")
        self.assertEqual(routed.captured, [])


# ---------------------------------------------------------------------------
# Class D — Equal-Voice procedure vocabulary (D0 D04)
# ---------------------------------------------------------------------------


class TestWs6dEqualVoiceProcedureValidation(_JournalCleanupMixin, unittest.TestCase):
    """``first_non_empty`` is excluded from the WS6-D Equal-Voice procedure
    vocabulary — including the M6 implicit default (approval-record
    determination #3)."""

    def test_implicit_first_non_empty_default_rejected(self) -> None:
        """An equal_voice sub-block without an explicit procedure would
        silently default to ``first_non_empty``; with auxiliaries authored
        (decision_field) the reused M6 validator fails closed FIRST and its
        ``authored_agreement_invalid`` error propagates — the M6 default is
        never silently admitted into a WS6-D Equal-Voice sub-block."""
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValEvImplicitDefault",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                'equal_voice { decision_field: "verdict" }',
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.authored_agreement_invalid"
        )
        self.assertEqual(routed.captured, [])

    def test_explicit_first_non_empty_rejected(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValEvExplicitDefault",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                'equal_voice { procedure: "first_non_empty" }',
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["procedure"], "first_non_empty")
        self.assertEqual(routed.captured, [])

    def test_first_non_empty_with_auxiliaries_fails_via_m6_validator(self) -> None:
        """An explicit ``first_non_empty`` WITH agreement auxiliaries fails
        closed through the reused WS6-C M6 agreement validator before the
        WS6-D procedure rejection is reached (fail-closed either way)."""
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValEvExplicitDefaultAux",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _equal_voice_block("first_non_empty"),
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(
            _first_error(result)["code"], "runtime.stage.authored_agreement_invalid"
        )
        self.assertEqual(routed.captured, [])


# ---------------------------------------------------------------------------
# Class E — conflict-resolution contracts
#
# NOTE (D1 authoring boundary): the ``strategy`` key is a reserved Chord
# lexer keyword (``STRATEGY : 'strategy'``) and is NOT in the closed
# ``mapKey`` alternatives, so a ``conflict_resolution`` sub-block carrying
# ``strategy`` cannot be expressed in authored Chord text at D1 (Tier B
# grammar is frozen at this milestone). Those validation paths are exercised
# through the PROGRAMMATIC direct route's validated contract shape via the
# component evidence class — direct calls to
# ``_ws6d_validate_collective_decision`` over hand-built authored mappings,
# exactly as the reserved-carriage programmatic route would deliver them.
# The mirror route covers every authorable surface.
# ---------------------------------------------------------------------------


class TestWs6dConflictResolutionMirror(_JournalCleanupMixin, unittest.TestCase):
    """Mirror-route conflict-resolution surfaces authorable in Chord text."""

    def test_unknown_conflict_resolution_key_fails_closed(self) -> None:
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1ValCrUnknownKey",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _equal_voice_block(),
                'conflict_resolution { bogus: "x" }',
            ),
            {},
        )
        self.assertEqual(result.status, "error")
        error = _first_error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertIn("bogus", error["metadata"]["unknown_keys"])
        self.assertEqual(routed.captured, [])

    def test_explicit_null_conflict_resolution_falls_back_to_default(self) -> None:
        """An explicit null records no override: the fail_explicit default is
        applied and, under D4a activation, the institutional identity is
        carried in stage provenance (the D1-era interim-gate metadata was
        the previous carrier)."""
        result = self.run_scena(
            "D1ValCrNull",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _equal_voice_block(),
                "conflict_resolution: null",
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("ship")},
        )
        self.assertEqual(result.status, "terminated")
        provenance = _cluster_provenance(result)
        identity = provenance["collective_decision"]
        self.assertEqual(identity["mode"], "equal_voice")
        self.assertIsNone(identity["chairman"])
        self.assertEqual(identity["conflict_resolution"]["strategy"], "fail_explicit")
        self.assertIsNone(identity["conflict_resolution"]["arbiter"])


# The authored SOURCE shape consumed by the reused WS6-C M6 agreement
# validator (NOT the validated contract output shape).
_EV_SOURCE = {"procedure": "majority_agreement", "decision_field": "verdict"}


def _equal_voice_authored(**cr) -> dict:
    authored = {
        "mode": "equal_voice",
        "equal_voice": dict(_EV_SOURCE),
    }
    if cr:
        authored["conflict_resolution"] = cr
    return authored


class TestWs6dConflictResolutionComponent(unittest.TestCase):
    """Component evidence over hand-built authored mappings (the programmatic
    direct route's contract shape): closed strategy vocabulary, the
    arbiter/strategy and max_rounds mutual constraints and the fail_explicit
    default."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.executor = _stage_executor(_Stub())

    def _validate(self, authored: dict, alias_counts: dict | None = None):
        return self.executor._ws6d_validate_collective_decision(
            authored, "Deliberate", alias_counts or {}
        )

    @staticmethod
    def _equal_voice_contract(**cr) -> dict:
        return _equal_voice_authored(**cr)

    def _error(self, result):
        assert isinstance(result, StageResult) and result.status == "error", result
        return result.errors[0]

    def test_default_contract_when_conflict_resolution_absent(self) -> None:
        contract = self._validate(self._equal_voice_contract())
        self.assertIsInstance(contract, dict)
        self.assertEqual(
            contract["conflict_resolution"],
            {"strategy": "fail_explicit", "arbiter": None, "max_rounds": None},
        )

    def test_unsupported_strategy_fails_explicitly(self) -> None:
        result = self._validate(
            self._equal_voice_contract(strategy="coin_flip")
        )
        error = self._error(result)
        self.assertEqual(
            error["code"], "runtime.stage.collective_decision_strategy_unsupported"
        )
        self.assertEqual(error["metadata"]["strategy"], "coin_flip")
        self.assertEqual(
            error["metadata"]["accepted_strategies"],
            [
                "appointed_arbiter",
                "bounded_deliberation",
                "escalation",
                "fail_explicit",
            ],
        )

    def test_appointed_arbiter_without_arbiter_fails_closed(self) -> None:
        result = self._validate(
            self._equal_voice_contract(strategy="appointed_arbiter")
        )
        error = self._error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["strategy"], "appointed_arbiter")

    def test_arbiter_without_appointed_arbiter_strategy_fails_closed(self) -> None:
        result = self._validate(
            self._equal_voice_contract(strategy="fail_explicit", arbiter="Arb")
        )
        error = self._error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["strategy"], "fail_explicit")

    def test_bounded_deliberation_without_max_rounds_fails_closed(self) -> None:
        result = self._validate(
            self._equal_voice_contract(strategy="bounded_deliberation")
        )
        error = self._error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["strategy"], "bounded_deliberation")

    def test_bounded_deliberation_zero_max_rounds_fails_closed(self) -> None:
        result = self._validate(
            self._equal_voice_contract(
                strategy="bounded_deliberation", max_rounds=0
            )
        )
        error = self._error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["max_rounds"], 0)

    def test_bool_max_rounds_fails_closed(self) -> None:
        result = self._validate(
            self._equal_voice_contract(strategy="fail_explicit", max_rounds=True)
        )
        error = self._error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["max_rounds_type"], "bool")

    def test_negative_max_rounds_fails_closed(self) -> None:
        result = self._validate(
            self._equal_voice_contract(strategy="fail_explicit", max_rounds=-1)
        )
        error = self._error(result)
        self.assertEqual(error["code"], "runtime.stage.collective_decision_invalid")
        self.assertEqual(error["metadata"]["max_rounds_type"], "int")

    def test_fail_explicit_accepts_zero_max_rounds(self) -> None:
        contract = self._validate(
            self._equal_voice_contract(strategy="fail_explicit", max_rounds=0)
        )
        self.assertIsInstance(contract, dict)
        self.assertEqual(contract["conflict_resolution"]["max_rounds"], 0)


# ---------------------------------------------------------------------------
# Class F — authority-alias resolution (fail-closed, D-7)
# ---------------------------------------------------------------------------


class TestWs6dAuthorityAliasResolution(unittest.TestCase):
    """An appointed Arbiter or Chairman is identified by an authored member
    alias resolving to exactly one declared cluster member alias — never by
    persona name, member count or implicit default. Component evidence over
    the programmatic direct route's contract shape (the arbiter appointment
    requires the reserved ``strategy`` keyword, unauthorable in Chord text
    at D1); the mirror route covers the authorable chairman appointment."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.executor = _stage_executor(_Stub())

    def _validate(self, authored: dict, alias_counts: dict | None = None):
        return self.executor._ws6d_validate_collective_decision(
            authored, "Deliberate", alias_counts or {}
        )

    def _error(self, result):
        assert isinstance(result, StageResult) and result.status == "error", result
        return result.errors[0]

    def _arbiter_contract(self, alias: str) -> dict:
        return {
            "mode": "equal_voice",
            "equal_voice": dict(_EV_SOURCE),
            "conflict_resolution": {
                "strategy": "appointed_arbiter",
                "arbiter": alias,
                "max_rounds": None,
            },
        }

    def test_unresolvable_arbiter_alias_fails_closed(self) -> None:
        result = self._validate(self._arbiter_contract("Arb"), {"Chair": 1})
        error = self._error(result)
        self.assertEqual(
            error["code"],
            "runtime.stage.collective_decision_authority_unresolvable",
        )
        self.assertEqual(error["metadata"]["role"], "arbiter")
        self.assertEqual(error["metadata"]["alias"], "Arb")
        self.assertEqual(error["metadata"]["declared_aliases"], ["Chair"])

    def test_ambiguous_arbiter_alias_fails_closed(self) -> None:
        result = self._validate(self._arbiter_contract("Twin"), {"Twin": 2})
        error = self._error(result)
        self.assertEqual(
            error["code"],
            "runtime.stage.collective_decision_authority_ambiguous",
        )
        self.assertEqual(error["metadata"]["role"], "arbiter")
        self.assertEqual(error["metadata"]["alias"], "Twin")
        self.assertEqual(error["metadata"]["alias_count"], 2)

    def test_resolved_arbiter_alias_produces_contract(self) -> None:
        contract = self._validate(self._arbiter_contract("Arb"), {"Arb": 1})
        self.assertIsInstance(contract, dict)
        self.assertEqual(contract["conflict_resolution"]["arbiter"], "Arb")

    def test_persona_name_is_never_an_implicit_authority(self) -> None:
        """A canonical persona NAME that matches the appointed alias is not
        sufficient: authority resolves through declared member ALIASES only
        (D-7) — the alias population comes from authored alias carriage."""
        result = self._validate(self._arbiter_contract("Analyst"), {"Rev": 1})
        error = self._error(result)
        self.assertEqual(
            error["code"],
            "runtime.stage.collective_decision_authority_unresolvable",
        )
        self.assertEqual(error["metadata"]["alias"], "Analyst")
        self.assertEqual(error["metadata"]["declared_aliases"], ["Rev"])

    def test_ambiguous_chairman_alias_fails_closed(self) -> None:
        result = self._validate(
            {"mode": "equal_voice", "chairman": "Twin", "equal_voice": dict(_EV_SOURCE)},
            {"Twin": 2},
        )
        error = self._error(result)
        self.assertEqual(
            error["code"],
            "runtime.stage.collective_decision_authority_ambiguous",
        )
        self.assertEqual(error["metadata"]["role"], "chairman")
        self.assertEqual(error["metadata"]["alias_count"], 2)

    def test_resolved_chairman_alias_produces_contract(self) -> None:
        contract = self._validate(
            {"mode": "equal_voice", "chairman": "Chair", "equal_voice": dict(_EV_SOURCE)},
            {"Chair": 1},
        )
        self.assertIsInstance(contract, dict)
        self.assertEqual(contract["chairman"], "Chair")


# ---------------------------------------------------------------------------
# Class G — validated contracts reach the interim gate (zero dispatches)
# ---------------------------------------------------------------------------


class TestWs6dInterimGate(_JournalCleanupMixin, unittest.TestCase):
    """WS6-D D4b supersession evidence for the D1 interim gate.

    D1 (approval-record determination #1, as amended by the D4a commission)
    fail-closed the validated ``cce_only`` and ``both`` contracts behind
    ``collective_decision_not_active`` with ZERO member dispatches. The D4b
    commission (§3.1/§3.3) retired that gate: the validated contract now
    dispatches members and evaluates CCE-integrated decisions through the
    bounded adapter over the UNCHANGED consensus engine. These tests record
    the supersession: the retired gate's guarded contracts now produce real
    dispatches and D0 collective outcomes, with the fail-closed behaviour
    preserved at the authorised boundaries (unauthorised ranking policy →
    ``cce_ranking_policy_unavailable`` before any engine invocation; zero
    valid candidates → ``cce_insufficient_candidates``). Non-DECIDED
    outcomes remain valid non-converged results, never stage failures.
    Under D4a the ``equal_voice`` mode was ACTIVATED: runtime-local
    deterministic agreement evaluates and the D0 ``collective_outcome`` is
    published — a 2-member majority split is a valid DEADLOCK
    non-convergence, never a stage failure (Instrument 2 §7)."""

    def test_valid_equal_voice_contract_activates_d4a(self) -> None:
        """A validated equal_voice contract dispatches both members and
        publishes a valid non-converged DEADLOCK outcome for a 2-member
        majority split (1/1: no strict majority, tied top groups).
        ``weighted_majority``/activation behaviour is exhausted in the
        dedicated D4a suite; this is the D1-gate replacement evidence."""
        result = self.run_scena(
            "D1GateEqualVoice",
            _TWO_MEMBER_BODY,
            _collective_decision('mode: "equal_voice"', _equal_voice_block()),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 2)
        outputs = _stage_outputs(result)
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["schema_version"], "ws6d-collective-outcome:1.0")
        self.assertEqual(outcome["decision_status"], "DEADLOCK")
        self.assertEqual(outcome["reason"]["code"], "equal_voice_tie")
        self.assertEqual(outcome["resolution"]["result"], "unresolved")
        self.assertFalse(outcome["decision"]["reached"])
        # Valid non-convergence publishes no fabricated selection.
        self.assertNotIn("output", outputs)
        self.assertNotIn("selected", outputs)
        self.assertNotIn("selected_persona", outputs)

    def test_cce_only_policy_unavailable_fails_closed_before_engine(self) -> None:
        """D4b supersession of ``test_valid_cce_only_contract_interim_gated``:
        the formerly gated ``cce_only`` contract now dispatches members and
        evaluates. With an unauthorised ranking policy the evaluator
        fail-closes BEFORE any engine invocation (commission §5.1) as a
        valid ``cce_ranking_policy_unavailable`` non-convergence — never a
        stage failure and never an implicit ordering fallback."""
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1GateCceOnly",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "cce_only"', _CCE_BLOCK, _PROJECTION_BLOCK
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 2)
        outputs = _stage_outputs(result)
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_mode"], "cce_only")
        self.assertEqual(
            outcome["reason"]["code"], "cce_ranking_policy_unavailable"
        )
        self.assertFalse(outcome["decision"]["reached"])
        cce_eval = outcome["evaluations"]["cce"]
        self.assertFalse(cce_eval["evaluated"])
        self.assertEqual(cce_eval["policy_status"], "unavailable")
        self.assertNotIn("output", outputs)
        self.assertNotIn("selected", outputs)

    def test_both_mode_policy_unavailable_preserves_equal_voice_evaluation(
        self,
    ) -> None:
        """D4b supersession of ``test_valid_both_contract_interim_gated``:
        the formerly gated ``both`` contract now dispatches and evaluates
        Equal-Voice independently. With an unauthorised ranking policy the
        CCE evaluation is not performed, and the two-valid-unresolved
        precedence returns the Equal-Voice outcome verbatim (DEADLOCK for
        the 2-member split) while keeping both evaluations addressable."""
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1GateBoth",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "both"',
                _equal_voice_block(),
                _CCE_BLOCK,
                _PROJECTION_BLOCK,
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("hold")},
        )
        self.assertEqual(result.status, "terminated")
        assert self._last_spy is not None
        self.assertEqual(len(self._last_spy.captured), 2)
        outputs = _stage_outputs(result)
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_mode"], "both")
        self.assertEqual(outcome["decision_status"], "DEADLOCK")
        self.assertEqual(outcome["reason"]["code"], "equal_voice_tie")
        ev_eval = outcome["evaluations"]["equal_voice"]
        self.assertTrue(ev_eval["evaluated"])
        self.assertEqual(ev_eval["decision_status"], "DEADLOCK")
        cce_eval = outcome["evaluations"]["cce"]
        self.assertFalse(cce_eval["evaluated"])
        self.assertEqual(cce_eval["policy_status"], "unavailable")
        self.assertFalse(outcome["decision"]["reached"])
        self.assertNotIn("output", outputs)
        self.assertNotIn("selected", outputs)

    def test_explicit_null_chairman_activated_provenance(self) -> None:
        """An explicit null chairman records no appointment (determination
        #4); the contract is validated and, under D4a activation, the null
        appointment is carried in stage provenance."""
        result = self.run_scena(
            "D1GateChairmanNull",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _equal_voice_block(),
                "chairman: null",
            ),
            {"Analyst": _doc("ship"), "Skeptic": _doc("ship")},
        )
        self.assertEqual(result.status, "terminated")
        provenance = _cluster_provenance(result)
        self.assertIsNone(provenance["collective_decision"]["chairman"])
        outputs = _stage_outputs(result)
        self.assertEqual(outputs["collective_outcome"]["decision_status"], "DECIDED")

    def test_resolved_chairman_activated_provenance(self) -> None:
        """An authored chairman alias resolving to exactly one declared
        member alias is accepted; under D4a activation the appointment
        metadata is carried in stage provenance. (Arbiter appointments
        carry the reserved ``strategy`` keyword and are exercised through
        the component evidence class.)"""
        result = self.run_scena(
            "D1GateResolvedAuthorities",
            _ALIASED_THREE_MEMBER_BODY,
            _collective_decision(
                'mode: "equal_voice"',
                _equal_voice_block(),
                'chairman: "Chair"',
            ),
            {
                "Analyst": _doc("ship"),
                "Skeptic": _doc("ship"),
                "Echo": _doc("ship"),
            },
        )
        self.assertEqual(result.status, "terminated")
        provenance = _cluster_provenance(result)
        self.assertEqual(provenance["collective_decision"]["chairman"], "Chair")
        self.assertIsNone(
            provenance["collective_decision"]["conflict_resolution"]["arbiter"]
        )
        outputs = _stage_outputs(result)
        self.assertEqual(outputs["collective_outcome"]["decision_status"], "DECIDED")

    def test_cce_only_zero_candidates_fails_explicitly(self) -> None:
        """D4b supersession of ``test_cce_only_gated_emits_no_collective_outcome``:
        the formerly gated ``cce_only`` mode now publishes a D0
        ``collective_outcome`` on non-convergence. With an authorised policy
        and NO successful members the evaluator returns an explicit
        ``cce_insufficient_candidates`` non-convergence with
        ``candidate_count: 0`` — zero engine invocations, no fabricated
        selection."""
        routed = _RoutedPersonaExecutor({})
        result = self.run_scena(
            "D1GateNoOutcomeKey",
            _TWO_MEMBER_BODY,
            _collective_decision(
                'mode: "cce_only"',
                _AUTHORISED_CCE_BLOCK,
                _PROJECTION_BLOCK,
            ),
            {},
        )
        self.assertEqual(result.status, "terminated")
        assert self._last_spy is not None
        # Both members were dispatched (and failed, producing no successful
        # output documents); zero valid ranking candidates remain.
        self.assertEqual(len(self._last_spy.captured), 2)
        outputs = _stage_outputs(result)
        outcome = outputs["collective_outcome"]
        self.assertEqual(outcome["decision_mode"], "cce_only")
        self.assertEqual(outcome["decision_status"], "NO_AGREEMENT")
        self.assertEqual(
            outcome["reason"]["code"], "cce_insufficient_candidates"
        )
        self.assertEqual(outcome["candidate_count"], 0)
        self.assertFalse(outcome["evaluations"]["cce"]["evaluated"])
        self.assertFalse(outcome["decision"]["reached"])
        self.assertNotIn("output", outputs)
        self.assertNotIn("selected", outputs)


if __name__ == "__main__":
    unittest.main()
