"""RC-WS4-6 Level-S timeout authoring: LST-01..LST-34 conformance family.

Authority basis:
    AUTHORITY-CHORAIS-MVP-ER-01-RC-WS4-6-LEVEL-S-TIMEOUT-LANGUAGE-REALISATION-01

The commission makes the existing Level-I ``timeoutClause`` authorable on the
Level-S join qualifiers (``scenaWaitQualifier`` / ``scenaAggregateQualifier``)
via a G4-first grammar amendment, exposing the WS-4 coordinator timeout
machinery through Chord authoring. No new tokens, no new timeout modes, no
runtime coordinator changes.

Chain and gate mapping (commission §11):

    LST-01..LST-10 (positive language forms) and LST-11..LST-13/LST-17
    (structural carriage) are exercised in-process by
    ``TestLst01to10AuthoredFormsChain`` — parse -> AST -> StageIR ->
    materialised canonical stage config, mirroring the WS-4 STG chain harness.

    LST-14/LST-15 (IR-to-Chord raising round-trip) are exercised by
    ``TestLst14to18RaisingAndEquivalence``; LST-18 pins the G4/EBNF
    structural equivalence required by commission §6.

    LST-19..LST-23 and LST-25 (runtime consumption through the authored path)
    are exercised in-process by ``TestLst19to23AuthoredPathRuntime``: the
    ``ExecutablePlan`` is built by ``ExecutablePlanBuilder`` from the real
    ``chord_to_scena`` materialisation of authored Chord source, so the join
    payload the runtime consumes is produced by the canonical materialiser —
    no payload injection (unlike WS-4's T3-14, which predated authorability).

    LST-16/LST-19 canonical ``run_chord_source`` demonstration (real probe
    wheel, child process, mirroring ``test_ws4_probe_conformance.py``) is
    exercised by ``TestLstCanonicalChild``. Level-S participants are goto-only
    marker stages and therefore complete before any sane deadline; expiry
    behaviour is proven in-process (above) where a sleeping executor can model
    a slow participant. This mirrors the T3-14 fixture-design constraint.

    LST-24 (governance refusal) maps to existing evidence: T3-11
    (``test_ws4_timeout_modes_t3.py``) and P4-11
    (``test_ws4_probe_conformance.py``).
    LST-26 (Level-I timeout regression) maps to T3-01/T3-13
    (``test_ws4_timeout_modes_t3.py``) and STG timeout chain
    (``test_ws4_probe_conformance.py``); no behavioural regression is also
    pinned here by LST-09 (Level-I authoring form unchanged).
    LST-30/LST-31 (unknown wait target / zero-deferral wait) map to the
    W2 family (``test_ws4_wait_semantics_w2.py``), preserved by RC-WS4-2.
    LST-34 (previously accepted AST behaviour) is satisfied by the combined
    regression matrix (full parser/AST/IR/EffectiveIR/raising suites).

    LST-27..LST-29 and LST-32..LST-33 (negative language forms) are exercised
    by ``TestLst27to33NegativeLanguage``: malformed durations/modes, missing
    duration or mode, qualifier combinations outside the amended grammar, and
    the never-adopted parenthesised ``QUORUM(2)`` form all fail loudly at
    parse time.

Realisation note (LST-11/12/13/16/17 chain gates): every positive form below
asserts the timeout fields at all four carriage loci — parser AST qualifier
dict, ``StageIR`` (EffectiveIR stage), materialised stage config, and (for the
wait/aggregate raise path) regenerated Chord text.
"""

from __future__ import annotations

import unittest

from tests.unit import test_ws4_probe_conformance as base
from tests.unit.test_ws4_probe_conformance import (
    PROBE_IDENTITY,
    _authorised_child,
    _loop_flushes,
    composition,
)

# Shared module fixtures: build/install the real probe wheel exactly as the
# conformance module does so child tests execute the canonical runtime.
setUpModule = base.setUpModule
tearDownModule = base.tearDownModule

PARTIAL_WARNING = "runtime.join.timeout_partial"
FREEZE_ERROR = "runtime.join.timeout_freeze"
CONTINUE_ERRORS = ("runtime.join.participant_timeout", "runtime.join.required_participant_failed")


# ---------------------------------------------------------------------------
# In-process chain harness (mirrors test_ws4_probe_conformance.STG harness)
# ---------------------------------------------------------------------------


def _chain(source: str) -> tuple[dict, dict, dict]:
    """Parse -> AST -> StageIR -> materialised config for every stage."""
    from chord.bootstrap.chord_to_scena import chord_to_scena
    from chord.ir.builder import IRBuilder
    from chord.parser.ast import parse_chord_text

    ast = parse_chord_text(source, filename="lst_conformance.chord")
    scena_decl = next(d for d in ast["declarations"] if d.get("type") == "scena")
    ast_stages = {
        s.get("name"): s for b in scena_decl["body"] if "stages" in b for s in b["stages"]
    }
    file_ir = IRBuilder().build_file_ir(ast)
    scena_ir = next(iter(file_ir.scenas.values()))
    ir_stages = {stage.name: stage for stage in scena_ir.stages.values()}
    plan = chord_to_scena(source, filename="lst_conformance.chord")
    configs = {s.id: dict(s.config) for s in plan.stages}
    return ast_stages, ir_stages, configs


def _qualifier_fields(stage_ast: dict) -> dict:
    qualifier = stage_ast.get("qualifier") or {}
    return {
        "type": qualifier.get("type"),
        "timeout_ms": qualifier.get("timeout_ms"),
        "timeout_mode": qualifier.get("timeout_mode"),
        "stages": qualifier.get("stages"),
    }


def _ir_fields(stage) -> dict:
    return {
        "parallel_mode": stage.parallel_mode,
        "parallel_strategy": stage.parallel_strategy,
        "timeout_ms": stage.timeout_ms,
        "timeout_mode": stage.timeout_mode,
        "wait_for": list(stage.wait_for or []),
    }


def _wait_fixture(qualifier: str) -> str:
    return (
        "  stage Fan > parallel { goto J }\n\n"
        f"  stage J {qualifier} {{ goto End }}\n\n"
        "  stage End {}\n"
    )


def _aggregate_fixture(qualifier: str) -> str:
    return (
        "  stage Fan > parallel { goto J }\n\n"
        f"  stage J {qualifier} {{ goto End }}\n\n"
        "  stage End {}\n"
    )


def _parallel_tool_fixture(qualifier: str) -> str:
    row = (
        f'tool delayed_echo(identifier: "P", delay: 0.2, '
        f'provider_id: "{PROBE_IDENTITY}")'
    )
    return (
        f"  stage Fan : tool {qualifier} {{\n    {row}\n    goto End\n  }}\n\n"
        "  stage End {}\n"
    )


# ---------------------------------------------------------------------------
# LST-01..LST-10 + LST-11..LST-13/LST-17: authored forms survive the chain
# ---------------------------------------------------------------------------


class TestLst01to10AuthoredFormsChain(unittest.TestCase):
    """Every accepted authoring form traces parse -> AST -> EffectiveIR ->
    materialisation without changing any existing form (LST-01..LST-10)."""

    TIMEOUTS = [
        ("500ms", "continue", 500, "continue"),
        ("1s", "partial", 1000, "partial"),
        ("1s", "freeze", 1000, "freeze"),
    ]

    def _assert_chain(self, stages: str, stage_name: str, *,
                      timeout_ms: int | None, timeout_mode: str | None,
                      extra_qualifier: dict | None = None) -> None:
        ast_stages, ir_stages, configs = _chain(composition(stages))
        # LST-11: timeout survives parser AST.
        self.assertIn(stage_name, ast_stages)
        want_qualifier = {"type": None, "timeout_ms": timeout_ms,
                          "timeout_mode": timeout_mode, "stages": None}
        if extra_qualifier:
            want_qualifier.update(extra_qualifier)
        got_qualifier = _qualifier_fields(ast_stages[stage_name])
        # Only compare keys present in the expectation (e.g. wait targets).
        got_qualifier = {k: got_qualifier[k] for k in want_qualifier
                         if want_qualifier[k] is not None or k in got_qualifier}
        self.assertEqual(want_qualifier, got_qualifier,
                         f"LST-11: AST qualifier mismatch on {stage_name}")
        # LST-12/LST-13: timeout survives StageIR (EffectiveIR) construction.
        self.assertIn(stage_name, ir_stages)
        ir = _ir_fields(ir_stages[stage_name])
        self.assertEqual(timeout_ms, ir["timeout_ms"],
                         f"LST-12/13: StageIR timeout_ms mismatch on {stage_name}")
        self.assertEqual(timeout_mode, ir["timeout_mode"],
                         f"LST-12/13: StageIR timeout_mode mismatch on {stage_name}")
        # LST-16: materialisation carries timeout into the stage config.
        cfg = configs[f"stage_{stage_name}"]
        self.assertEqual(timeout_ms, cfg.get("timeout_ms"),
                         f"LST-16: materialised timeout_ms mismatch on {stage_name}")
        self.assertEqual(timeout_mode, cfg.get("timeout_mode"),
                         f"LST-16: materialised timeout_mode mismatch on {stage_name}")

    # -- LST-01: existing > wait A, B parses unchanged (no timeout) ----------

    def test_lst01_existing_wait_form_unchanged(self) -> None:
        self._assert_chain(
            _wait_fixture("> wait stage_Fan"), "J",
            timeout_ms=None, timeout_mode=None,
            extra_qualifier={"type": "wait", "stages": ["stage_Fan"]},
        )
        ast_stages, ir_stages, configs = _chain(composition(_wait_fixture("> wait stage_Fan")))
        # LST-17: the timeout-free form carries no timeout keys anywhere.
        self.assertIsNone(ir_stages["J"].timeout_ms)
        self.assertIsNone(ir_stages["J"].timeout_mode)
        cfg = configs["stage_J"]
        self.assertIsNone(cfg.get("timeout_ms"))
        self.assertIsNone(cfg.get("timeout_mode"))

    # -- LST-02: existing > aggregate parses unchanged (no timeout) ----------

    def test_lst02_existing_aggregate_form_unchanged(self) -> None:
        self._assert_chain(
            _aggregate_fixture("> aggregate"), "J",
            timeout_ms=None, timeout_mode=None,
            extra_qualifier={"type": "aggregate"},
        )

    # -- LST-03..LST-05: wait + timeout {continue, partial, freeze} ----------

    def test_lst03_wait_timeout_continue(self) -> None:
        self._assert_chain(
            _wait_fixture("> wait stage_Fan timeout 500ms continue"), "J",
            timeout_ms=500, timeout_mode="continue",
            extra_qualifier={"type": "wait", "stages": ["stage_Fan"]},
        )

    def test_lst04_wait_timeout_partial(self) -> None:
        self._assert_chain(
            _wait_fixture("> wait stage_Fan timeout 1s partial"), "J",
            timeout_ms=1000, timeout_mode="partial",
            extra_qualifier={"type": "wait", "stages": ["stage_Fan"]},
        )

    def test_lst05_wait_timeout_freeze(self) -> None:
        self._assert_chain(
            _wait_fixture("> wait stage_Fan timeout 1s freeze"), "J",
            timeout_ms=1000, timeout_mode="freeze",
            extra_qualifier={"type": "wait", "stages": ["stage_Fan"]},
        )

    def test_lst03b_wait_multi_target_timeout(self) -> None:
        """Multi-target wait retains its target list alongside the timeout."""
        stages = (
            "  stage Fan > parallel { goto J }\n"
            "  stage Alt > parallel { goto J }\n\n"
            "  stage J > wait stage_Fan, stage_Alt timeout 500ms continue { goto End }\n\n"
            "  stage End {}\n"
        )
        self._assert_chain(
            stages, "J",
            timeout_ms=500, timeout_mode="continue",
            extra_qualifier={"type": "wait", "stages": ["stage_Fan", "stage_Alt"]},
        )

    # -- LST-06..LST-08: aggregate + timeout {continue, partial, freeze} -----

    def test_lst06_aggregate_timeout_continue(self) -> None:
        self._assert_chain(
            _aggregate_fixture("> aggregate timeout 500ms continue"), "J",
            timeout_ms=500, timeout_mode="continue",
            extra_qualifier={"type": "aggregate"},
        )

    def test_lst07_aggregate_timeout_partial(self) -> None:
        self._assert_chain(
            _aggregate_fixture("> aggregate timeout 1s partial"), "J",
            timeout_ms=1000, timeout_mode="partial",
            extra_qualifier={"type": "aggregate"},
        )

    def test_lst08_aggregate_timeout_freeze(self) -> None:
        self._assert_chain(
            _aggregate_fixture("> aggregate timeout 1s freeze"), "J",
            timeout_ms=1000, timeout_mode="freeze",
            extra_qualifier={"type": "aggregate"},
        )

    # -- LST-09: existing > parallel timeout form unchanged (Level-I) --------

    def test_lst09_existing_parallel_timeout_unchanged(self) -> None:
        self._assert_chain(
            _parallel_tool_fixture("> parallel timeout 1s continue"), "Fan",
            timeout_ms=1000, timeout_mode="continue",
            extra_qualifier={"type": "parallel"},
        )
        # Level-I byte-stability pin (ST-10): the parallel qualifier never
        # gained or lost grammar; timeout placement is unchanged.
        ast_stages, _, _ = _chain(composition(_parallel_tool_fixture("> parallel timeout 1s continue")))
        qualifier = ast_stages["Fan"].get("qualifier") or {}
        self.assertEqual("parallel", qualifier.get("type"))
        self.assertEqual(1000, qualifier.get("timeout_ms"))
        self.assertEqual("continue", qualifier.get("timeout_mode"))

    # -- LST-10: existing strategy forms unchanged ---------------------------

    def test_lst10_existing_strategy_forms_unchanged(self) -> None:
        for strategy in ("any", "first", "quorum_2"):
            stages = _parallel_tool_fixture(f"> parallel timeout 1s continue strategy {strategy}")
            ast_stages, ir_stages, configs = _chain(composition(stages))
            qualifier = ast_stages["Fan"].get("qualifier") or {}
            self.assertEqual(strategy, qualifier.get("strategy"),
                             f"LST-10: strategy {strategy} altered by amendment")
            ir = _ir_fields(ir_stages["Fan"])
            self.assertEqual(strategy, ir["parallel_strategy"])
            self.assertEqual(1000, ir["timeout_ms"])
            self.assertEqual("continue", ir["timeout_mode"])


# ---------------------------------------------------------------------------
# LST-14/15 raising round-trip; LST-18 G4/EBNF structural equivalence
# ---------------------------------------------------------------------------


class TestLst14to18RaisingAndEquivalence(unittest.TestCase):
    """LST-14: IR-to-Chord raising preserves the authored timeout.
    LST-15: raised source re-parses with equivalent qualifier fields.
    LST-18: G4 and EBNF representations remain aligned."""

    SOURCE = _wait_fixture("> wait stage_Fan timeout 500ms continue")

    def test_lst14_raising_preserves_timeout(self) -> None:
        from chord.ir.builder import IRBuilder
        from chord.ir.raising import raise_chord_file
        from chord.parser.ast import parse_chord_text

        ast = parse_chord_text(composition(self.SOURCE), filename="lst.chord")
        file_ir = IRBuilder().build_file_ir(ast)
        raised = raise_chord_file(file_ir)
        # The wait qualifier round-trips its authored timeout clause.
        self.assertIn("> wait stage_Fan timeout 500ms continue", raised,
                      f"LST-14: raised source lost the authored timeout:\n{raised}")

    def test_lst15_raised_source_reparses_equivalently(self) -> None:
        from chord.ir.builder import IRBuilder
        from chord.ir.raising import raise_chord_file
        from chord.parser.ast import parse_chord_text

        ast = parse_chord_text(composition(self.SOURCE), filename="lst.chord")
        file_ir = IRBuilder().build_file_ir(ast)
        raised = raise_chord_file(file_ir)
        # LST-15: the raised source is valid Chord and re-parses equivalently.
        reparse = parse_chord_text(raised, filename="lst-raised.chord")
        scena_decl = next(d for d in reparse["declarations"] if d.get("type") == "scena")
        join_stage = next(
            s for b in scena_decl["body"] if "stages" in b for s in b["stages"]
            if (s.get("qualifier") or {}).get("type") == "wait"
        )
        qualifier = join_stage["qualifier"]
        self.assertEqual(500, qualifier.get("timeout_ms"))
        self.assertEqual("continue", qualifier.get("timeout_mode"))
        self.assertEqual(["stage_Fan"], qualifier.get("stages"))

    def test_lst15b_aggregate_raising_round_trip(self) -> None:
        from chord.ir.builder import IRBuilder
        from chord.ir.raising import raise_chord_file
        from chord.parser.ast import parse_chord_text

        source = _aggregate_fixture("> aggregate timeout 1s freeze")
        ast = parse_chord_text(composition(source), filename="lst.chord")
        file_ir = IRBuilder().build_file_ir(ast)
        raised = raise_chord_file(file_ir)
        self.assertIn("> aggregate timeout 1s freeze", raised,
                      f"LST-14: aggregate raise lost the authored timeout:\n{raised}")
        reparse = parse_chord_text(raised, filename="lst-raised.chord")
        scena_decl = next(d for d in reparse["declarations"] if d.get("type") == "scena")
        join_stage = next(
            s for b in scena_decl["body"] if "stages" in b for s in b["stages"]
            if (s.get("qualifier") or {}).get("type") == "aggregate"
        )
        self.assertEqual(1000, join_stage["qualifier"].get("timeout_ms"))
        self.assertEqual("freeze", join_stage["qualifier"].get("timeout_mode"))

    def test_lst18_g4_ebnf_equivalence(self) -> None:
        """LST-18: the amended G4 productions and their EBNF counterparts both
        carry the optional timeout clause on wait and aggregate qualifiers
        (structural equivalence pin; the full correspondence matrix is
        deliverable D4)."""
        from pathlib import Path

        repo = Path(__file__).resolve().parents[2]
        g4 = (repo / "chord" / "grammar" / "Chord.g4").read_text()
        ebnf = (repo / "spec" / "chord.ebnf").read_text()

        # G4: wait/aggregate qualifiers carry (timeoutClause)?.
        self.assertIn(
            "GT WAIT IDENTIFIER (COMMA IDENTIFIER)* (timeoutClause)?", g4,
            "LST-18: scenaWaitQualifier lost the optional timeoutClause",
        )
        self.assertIn(
            "GT AGGREGATE (timeoutClause)?", g4,
            "LST-18: scenaAggregateQualifier lost the optional timeoutClause",
        )
        # G4: timeoutClause is unchanged (duration + mode, no new vocabulary).
        self.assertIn("TIMEOUT DURATION_LITERAL timeoutMode", g4)

        # EBNF: corresponding wait/aggregate productions carry the timeout.
        # The EBNF mirrors the G4 semantics; assert the timeout optional term
        # appears in both qualifier productions.
        ebnf_wait = self._ebnf_production(ebnf, "ScenaWaitQualifier")
        ebnf_aggregate = self._ebnf_production(ebnf, "ScenaAggregateQualifier")
        self.assertIn("(TimeoutClause)?", ebnf_wait,
                      "LST-18: EBNF wait qualifier lost the optional TimeoutClause")
        self.assertIn("(TimeoutClause)?", ebnf_aggregate,
                      "LST-18: EBNF aggregate qualifier lost the optional TimeoutClause")
        # The EBNF TimeoutClause production mirrors the G4 clause: duration
        # plus mode, with exactly the three D3 modes and no new vocabulary.
        ebnf_timeout = self._ebnf_production(ebnf, "TimeoutClause")
        self.assertIn("Duration", ebnf_timeout)
        self.assertIn("TimeoutMode", ebnf_timeout)
        ebnf_mode = self._ebnf_production(ebnf, "TimeoutMode")
        for mode in ("continue", "partial", "freeze"):
            self.assertIn(mode, ebnf_mode)
        self.assertNotIn("reasoning", ebnf_mode)

    @staticmethod
    def _ebnf_production(text: str, name: str) -> str:
        """Extract one EBNF production; the repo style puts the production
        name on its own line with ``::=`` on the following line(s)."""
        lines = text.splitlines()
        for index, line in enumerate(lines):
            if line.strip() == name or line.strip().startswith(name + " "):
                collected = [line]
                for following in lines[index + 1:]:
                    collected.append(following)
                    if following.rstrip().endswith(";"):
                        break
                return "\n".join(collected)
        raise AssertionError(f"EBNF production {name} not found")


# ---------------------------------------------------------------------------
# LST-19..LST-23 + LST-25: runtime consumption through the authored path
# ---------------------------------------------------------------------------


def _runtime_context():
    from chorais.runtime.runtime_classes import (
        CapabilityProfile,
        PersonaRuntimeContext,
        RuntimeClock,
    )

    return PersonaRuntimeContext(
        persona_id="Persona@Test",
        correlation_id="corr-lst",
        governance_profile_id="gov-default",
        capability_profile=CapabilityProfile(tools=(), providers=("openai",), memory_scopes=()),
        provider_registry_ref="providers:v1",
        randomness_seed="seed-1",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace-lst",
        governance_metadata={"max_stages_executed": 50},
    )


class _SleepingStageExecutor:
    """Executor fake: sleeps on one stage to model a slow participant."""

    def __init__(self, slow_stage: str | None, delay_s: float) -> None:
        self.slow_stage = slow_stage
        self.delay_s = delay_s
        self.calls: list[str] = []

    def execute(self, context, plan, state, stage_id):
        import time

        self.calls.append(stage_id)
        if stage_id == self.slow_stage:
            time.sleep(self.delay_s)
        state.stage_counter += 1
        return type(
            "StageResult",
            (),
            {"status": "success", "outputs": {"stage": stage_id}, "events": [], "errors": []},
        )()


class _RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"value": True}


class _AuthoredPathHarness:
    """Builds the ExecutablePlan from real ``chord_to_scena`` materialisation
    of authored Chord source — the join payload the runtime consumes is
    produced by the canonical materialiser (no payload injection)."""

    @staticmethod
    def run(stages_body: str, *, slow_stage: str | None = "stage_Fan",
            delay_s: float = 0.8, stage_policies: dict | None = None):
        from chord.bootstrap.chord_to_scena import chord_to_scena
        from chorais.runtime.executable_plan import ExecutablePlanBuilder
        from chorais.runtime.runtime_classes import (
            RuntimeGovernanceMetadata,
            RuntimeState,
            build_runtime_steps_from_plan,
        )
        from chorais.runtime.runtime_loop import DefaultRuntimeLoop
        from chorais.runtime.transition_router import DefaultTransitionRouter

        canonical = chord_to_scena(composition(stages_body), filename="lst.chord")
        builder = ExecutablePlanBuilder(
            governance_resolver=lambda _: {"stage_policies": dict(stage_policies or {})},
            tool_registry={},
        )
        plan = builder.build(canonical, _runtime_context())
        steps = build_runtime_steps_from_plan(
            plan=plan,
            governance=RuntimeGovernanceMetadata(
                governanceId="gov-default",
                governance_schema_version="chorais-governance:1.0.0",
                namespace="tests.lst",
                policySet="gov-default",
            ),
            persona_id="Persona@Test",
            cluster_id="Cluster@Test",
        )
        state = RuntimeState(current_stage_id=plan.entry_stage_id)
        loop = DefaultRuntimeLoop(
            stage_executor=_SleepingStageExecutor(slow_stage, delay_s),
            transition_router=DefaultTransitionRouter(
                predicate_evaluator=_RecordingPredicateEvaluator()
            ),
        )
        result = loop.run(
            context=_runtime_context(),
            plan=plan,
            state=state,
            runtime_steps=steps,
        )
        return result

    @staticmethod
    def join_flush(result, stage_id: str) -> dict:
        event = next(
            event
            for event in result.trace
            if event["event_kind"] == "stage_execution_end"
            and event["metadata"].get("stage_id") == stage_id
        )
        return event["metadata"]["join_flush"]

    @staticmethod
    def error_codes(result) -> list[str]:
        return [error["code"] for error in result.canonical_errors]


JOIN_WAIT_TIMEOUT = (
    "  stage Fan > parallel { goto J }\n\n"
    "  stage J > wait stage_Fan timeout 500ms {mode} { goto End }\n\n"
    "  stage End {}\n"
)
JOIN_AGG_TIMEOUT = (
    "  stage Fan > parallel { goto J }\n\n"
    "  stage J > aggregate timeout 500ms {mode} { goto End }\n\n"
    "  stage End {}\n"
)


def _mode_fixture(template: str, mode: str) -> str:
    # str.format would misinterpret the authored stage-body braces; a literal
    # substitution keeps the Chord fixtures byte-faithful.
    return template.replace("{mode}", mode)


class TestLst19to23AuthoredPathRuntime(unittest.TestCase):
    """LST-19..LST-23: authored Level-S timeouts execute through the existing
    WS-4 coordinator, matching the payload-injected T3-14 behaviour."""

    # -- LST-19/20/21 positive consumption: all complete before deadline -----

    def test_lst19_wait_continue_all_complete_plain_success(self) -> None:
        result = _AuthoredPathHarness.run(_mode_fixture(JOIN_WAIT_TIMEOUT, "continue"), delay_s=0.0)
        self.assertEqual("terminated", result.status)
        self.assertEqual([], _AuthoredPathHarness.error_codes(result))
        flush = _AuthoredPathHarness.join_flush(result, "stage_J")
        self.assertEqual("continue", flush["timeout_mode"])
        self.assertIsNone(flush["scope_deadline_s"])
        self.assertEqual(["stage:stage_Fan"], flush["merge_order"])

    def test_lst20_wait_partial_all_complete_plain_success(self) -> None:
        result = _AuthoredPathHarness.run(_mode_fixture(JOIN_WAIT_TIMEOUT, "partial"), delay_s=0.0)
        self.assertEqual("terminated", result.status)
        self.assertEqual([], _AuthoredPathHarness.error_codes(result))
        flush = _AuthoredPathHarness.join_flush(result, "stage_J")
        self.assertEqual("partial", flush["timeout_mode"])
        self.assertEqual(0.5, flush["scope_deadline_s"])
        self.assertEqual("complete", flush["decision"]["kind"])
        self.assertEqual(["stage:stage_Fan"], flush["merge_order"])

    def test_lst21_wait_freeze_all_complete_plain_success(self) -> None:
        result = _AuthoredPathHarness.run(_mode_fixture(JOIN_WAIT_TIMEOUT, "freeze"), delay_s=0.0)
        self.assertEqual("terminated", result.status)
        self.assertEqual([], _AuthoredPathHarness.error_codes(result))
        flush = _AuthoredPathHarness.join_flush(result, "stage_J")
        self.assertEqual("freeze", flush["timeout_mode"])
        self.assertEqual(0.5, flush["scope_deadline_s"])

    # -- LST-20 expiry: partial completes with the successful subset ---------

    def test_lst20_partial_expiry_completes_with_warning(self) -> None:
        result = _AuthoredPathHarness.run(_mode_fixture(JOIN_WAIT_TIMEOUT, "partial"))
        self.assertEqual("terminated", result.status)
        self.assertIn(PARTIAL_WARNING, _AuthoredPathHarness.error_codes(result))
        flush = _AuthoredPathHarness.join_flush(result, "stage_J")
        self.assertEqual("partial", flush["timeout_mode"])
        self.assertEqual(0.5, flush["scope_deadline_s"])
        self.assertEqual({"timeout_partial": True}, flush["decision"]["metadata"])
        # No late result may alter the completed join: the participant is
        # excluded from aggregation but stays attributable via drain evidence.
        self.assertEqual([], flush["merge_order"])
        participants = {p["key"]: p for p in flush["participants"]}
        self.assertEqual("abandoned", participants["stage:stage_Fan"]["terminal_status"])
        self.assertEqual(
            "succeeded",
            ((flush.get("drain") or {}).get("stage:stage_Fan") or {}).get("abandoned_outcome"),
        )

    def test_lst20_aggregate_partial_expiry_completes_with_warning(self) -> None:
        result = _AuthoredPathHarness.run(_mode_fixture(JOIN_AGG_TIMEOUT, "partial"))
        self.assertEqual("terminated", result.status)
        self.assertIn(PARTIAL_WARNING, _AuthoredPathHarness.error_codes(result))
        flush = _AuthoredPathHarness.join_flush(result, "stage_J")
        self.assertEqual("partial", flush["timeout_mode"])
        self.assertEqual(0.5, flush["scope_deadline_s"])
        self.assertEqual({"timeout_partial": True}, flush["decision"]["metadata"])

    # -- LST-21 expiry: freeze fails explicitly; late results cannot convert -

    def test_lst21_freeze_expiry_fails_explicitly(self) -> None:
        result = _AuthoredPathHarness.run(_mode_fixture(JOIN_WAIT_TIMEOUT, "freeze"))
        self.assertEqual("error", result.status)
        self.assertIn(FREEZE_ERROR, _AuthoredPathHarness.error_codes(result))
        flush = _AuthoredPathHarness.join_flush(result, "stage_J")
        self.assertEqual("freeze", flush["timeout_mode"])
        self.assertEqual("fail", flush["decision"]["kind"])
        self.assertEqual("timeout_freeze", flush["decision"]["cause"])
        self.assertEqual([], flush["merge_order"])
        participants = {p["key"]: p for p in flush["participants"]}
        self.assertEqual("abandoned", participants["stage:stage_Fan"]["terminal_status"])

    def test_lst21_aggregate_freeze_expiry_fails_explicitly(self) -> None:
        result = _AuthoredPathHarness.run(_mode_fixture(JOIN_AGG_TIMEOUT, "freeze"))
        self.assertEqual("error", result.status)
        self.assertIn(FREEZE_ERROR, _AuthoredPathHarness.error_codes(result))
        flush = _AuthoredPathHarness.join_flush(result, "stage_J")
        self.assertEqual("freeze", flush["timeout_mode"])

    # -- LST-22: late participant completion cannot mutate the join ----------

    def test_lst22_late_result_excluded_from_completed_join(self) -> None:
        """The slow participant finishes (0.8s) after both deadlines (0.5s);
        its result never enters merge_order for the already-completed join."""
        result = _AuthoredPathHarness.run(_mode_fixture(JOIN_WAIT_TIMEOUT, "partial"))
        flush = _AuthoredPathHarness.join_flush(result, "stage_J")
        self.assertEqual([], flush["merge_order"])
        participants = {p["key"]: p for p in flush["participants"]}
        self.assertEqual("abandoned", participants["stage:stage_Fan"]["terminal_status"])
        self.assertTrue(participants["stage:stage_Fan"].get("post_join"))
        # Drain evidence attributes the late completion without mutating the join.
        self.assertEqual(
            "succeeded",
            ((flush.get("drain") or {}).get("stage:stage_Fan") or {}).get("abandoned_outcome"),
        )

    # -- LST-19 continue expiry: participant deadline, loud attribution ------

    def test_lst19_continue_expiry_participant_timeout(self) -> None:
        result = _AuthoredPathHarness.run(_mode_fixture(JOIN_WAIT_TIMEOUT, "continue"))
        self.assertEqual("error", result.status)
        codes = _AuthoredPathHarness.error_codes(result)
        for expected in CONTINUE_ERRORS:
            self.assertIn(expected, codes)
        flush = _AuthoredPathHarness.join_flush(result, "stage_J")
        self.assertEqual("continue", flush["timeout_mode"])
        self.assertIsNone(flush["scope_deadline_s"])
        self.assertEqual(0.5, flush["participant_deadline_s"])
        participants = {p["key"]: p for p in flush["participants"]}
        self.assertEqual("timeout", participants["stage:stage_Fan"]["terminal_status"])

    # -- LST-23: host limit precedence through the authored path -------------

    def test_lst23_host_limit_clamps_authored_deadline(self) -> None:
        """Authored 500ms partial vs a tighter 50ms host stage policy: the
        effective deadline is clamped to 0.05s and never loosened."""
        result = _AuthoredPathHarness.run(
            _mode_fixture(JOIN_WAIT_TIMEOUT, "partial"),
            stage_policies={"stage_J": {"timeout_ms": 50}},
        )
        self.assertEqual("terminated", result.status)
        self.assertIn(PARTIAL_WARNING, _AuthoredPathHarness.error_codes(result))
        flush = _AuthoredPathHarness.join_flush(result, "stage_J")
        self.assertEqual(0.05, flush["scope_deadline_s"])
        self.assertEqual({"timeout_partial": True}, flush["decision"]["metadata"])

    # -- LST-25: repeated execution is deterministic --------------------------

    def test_lst25_repeated_execution_deterministic(self) -> None:
        runs = [
            _AuthoredPathHarness.run(_mode_fixture(JOIN_WAIT_TIMEOUT, "partial"))
            for _ in range(2)
        ]
        digests = []
        for result in runs:
            flush = _AuthoredPathHarness.join_flush(result, "stage_J")
            participants = {
                p["key"]: p["terminal_status"] for p in flush["participants"]
            }
            digests.append({
                "status": result.status,
                "codes": sorted(_AuthoredPathHarness.error_codes(result)),
                "timeout_mode": flush["timeout_mode"],
                "scope_deadline_s": flush["scope_deadline_s"],
                "decision_kind": flush["decision"]["kind"],
                "decision_metadata": flush["decision"].get("metadata"),
                "merge_order": flush["merge_order"],
                "participants": participants,
                "drain": {
                    key: value.get("abandoned_outcome")
                    for key, value in (flush.get("drain") or {}).items()
                },
            })
        # Wall-clock timestamps may vary; the recorded semantic decision must
        # be identical across repeated execution (commission §6 evidence rule).
        self.assertEqual(digests[0], digests[1])


# ---------------------------------------------------------------------------
# LST-16/LST-19: canonical run_chord_source demonstration (child process)
# ---------------------------------------------------------------------------


class TestLstCanonicalChild(unittest.TestCase):
    """Canonical execution of authored Level-S timeouts through
    ``run_chord_source`` with the real probe wheel: the authored timeout flows
    Chord -> parse -> AST -> EffectiveIR -> materialisation -> runtime and is
    observable in the join evidence."""

    def test_lst16_canonical_wait_partial_authored_timeout(self) -> None:
        payload = _authorised_child({
            "source": composition(_mode_fixture(JOIN_WAIT_TIMEOUT, "partial")),
        })
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])
        self.assertIsNone(payload["last_error"])
        evidence = _loop_flushes(payload)[0]
        self.assertEqual("partial", evidence["timeout_mode"])
        self.assertEqual(0.5, evidence["scope_deadline_s"])
        # All participants completed before the deadline: plain success.
        self.assertEqual(["stage:stage_Fan"], evidence["merge_order"])

    def test_lst16_canonical_aggregate_freeze_authored_timeout(self) -> None:
        payload = _authorised_child({
            "source": composition(_mode_fixture(JOIN_AGG_TIMEOUT, "freeze")),
        })
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])
        evidence = _loop_flushes(payload)[0]
        self.assertEqual("freeze", evidence["timeout_mode"])
        self.assertEqual(0.5, evidence["scope_deadline_s"])


# ---------------------------------------------------------------------------
# LST-27..LST-33: negative language forms fail loudly at parse time
# ---------------------------------------------------------------------------


class TestLst27to33NegativeLanguage(unittest.TestCase):
    """Malformed or unsupported authoring forms are refused before dispatch;
    previously refused forms remain refused (no silent carriage)."""

    def _assert_parse_error(self, stages: str, label: str) -> None:
        from chord.errors import ChordParseError
        from chord.parser.ast import parse_chord_text

        with self.assertRaises(ChordParseError, msg=label):
            parse_chord_text(composition(stages), filename="lst_negative.chord")

    # LST-27: invalid duration.
    def test_lst27_invalid_duration_rejected(self) -> None:
        self._assert_parse_error(_wait_fixture("> wait stage_Fan timeout abc continue"),
                                 "LST-27 invalid duration")

    # LST-28: invalid timeout mode.
    def test_lst28_invalid_mode_rejected(self) -> None:
        self._assert_parse_error(_wait_fixture("> wait stage_Fan timeout 1s yolo"),
                                 "LST-28 invalid mode")
        self._assert_parse_error(_aggregate_fixture("> aggregate timeout 1s yolo"),
                                 "LST-28 invalid mode (aggregate)")

    # LST-29: timeout without the required duration (mode alone is refused).
    def test_lst29_timeout_without_duration_rejected(self) -> None:
        self._assert_parse_error(_wait_fixture("> wait stage_Fan timeout continue"),
                                 "LST-29 missing duration")
        # Symmetric: duration without the required mode is equally refused.
        self._assert_parse_error(_wait_fixture("> wait stage_Fan timeout 1s"),
                                 "LST-29 missing mode")

    # LST-32: qualifier combinations outside the amended grammar.
    def test_lst32_unsupported_qualifier_combination_rejected(self) -> None:
        # A strategy term is not part of the wait qualifier grammar; the
        # amended grammar does not introduce general multi-qualifier composition.
        self._assert_parse_error(
            _wait_fixture("> wait stage_Fan timeout 500ms continue strategy quorum_2"),
            "LST-32 strategy appended to wait qualifier",
        )

    # LST-33: the parenthesised QUORUM(2) form is never adopted.
    def test_lst33_parenthesised_quorum_rejected(self) -> None:
        self._assert_parse_error(
            _parallel_tool_fixture("> parallel strategy quorum(2)"),
            "LST-33 parenthesised QUORUM(2)",
        )


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
