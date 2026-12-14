"""RC-FCP-1 aggregate strategy authoring: AG-01..AG-18 conformance family.

Authority basis:
    AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01
    (+ Addendum AG-A: System Probe end-to-end conformance)

The commission makes the existing strategy qualifier authorable on the Level-S
aggregate join locus (``scenaAggregateQualifier``) via a G4-first grammar
amendment reusing ``scenaStrategyQualifier``. No new tokens, no coordinator
changes, no wait-semantics changes (D3 §4 preserved).

Chain and gate mapping (commission §10, §17):

    AG-01..AG-06 + AG-10..AG-12 chain carriage are exercised in-process by
    ``TestAggregateStrategyChain`` (parse -> AST -> StageIR -> materialised
    config), mirroring the LST chain harness.

    AG-07..AG-09 (impossible/malformed/unknown strategies) and the full
    authored-path runtime consumption (AG-01..AG-18) are exercised by
    ``TestAggregateStrategyAuthoredPathRuntime`` and
    ``TestAggregateScopeIntegrity`` through ``_StrategyHarness``: the
    ``ExecutablePlan`` is built by ``ExecutablePlanBuilder`` from the real
    ``chord_to_scena`` materialisation — no payload injection.

    Addendum AG-A end-to-end conformance (AG-SP-01..AG-SP-08, AG-SP-12,
    AG-SP-17) runs the canonical ``run_chord_source`` pathway in child
    processes with the real probe wheel (mirroring
    ``test_ws4_probe_conformance.py``); ``delayed_echo`` is the conformance
    instrument with the authorised A/B/C delay scenario (A=0.6s, B=0.2s,
    C=0.4s). The aggregate-locus surface executes the canonical rows as real
    subprocesses in the post-join aggregate body; the Level-I timing surface
    makes the same rows the join participants so real subprocess durations
    differentiate FIRST/ANY/QUORUM completion order. Deferred Level-S
    participants cannot carry tool work in the accepted language (any tool
    rows in a ``> parallel`` body become a Level-B block) — recorded in D16.

    Binding evidence (AB-01..AB-12, AG-SP-21..28) is assessed in
    deliverable D8; ``TestAggregateBindingPins`` pins the *current* carriage
    behaviour (WS-1 2a serialisation) without claiming interpolation
    realisation — participant outputs are NOT authorable-reachable, and this
    suite must never silently become a claim that they are.

Recorded holes deliberately NOT enshrined as passing tests (mirroring the
WS-4 precedent for the zero-deferral wait):

    - ``> aggregate strategy named`` with a non-empty deferral buffer
      silently succeeded (empty required set; D7 C-7a, returned for
      Authority) — since CORRECTED by
      AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01:
      the composition is now refused loudly at the flush locus with
      ``runtime.join.aggregate_named_strategy_unsupported`` before any
      participant execution. Acceptance family:
      ``tests/unit/test_c7a_named_aggregate.py`` (C7A-01..14).
    - ``{{name}}``-style references in aggregate bodies are carried as
      literal ``${name}`` text with no resolution and no diagnostic
      (D8 C-8a; pinned explicitly, not presented as realisation).
"""

from __future__ import annotations

import unittest

from tests.unit import test_ws4_probe_conformance as base
from tests.unit.test_lst_level_s_timeout import (
    _chain,
    _runtime_context,
    _RecordingPredicateEvaluator,
    _SleepingStageExecutor,
)
from tests.unit.test_ws4_probe_conformance import (
    PROBE_IDENTITY,
    _authorised_child,
    _canonical_evidence,
    _executor_evidence,
    _loop_flushes,
    _sleep_starts,
    composition,
    decho,
)

setUpModule = base.setUpModule
tearDownModule = base.tearDownModule

AGG_EMPTY = "runtime.join.aggregate_without_participants"
IMPOSSIBLE_QUORUM = "scena.materialisation.impossible_quorum"
UNKNOWN_STRATEGY = "scena.materialisation.unknown_parallel_strategy"
MALFORMED_STRATEGY = "scena.materialisation.malformed_parallel_strategy"
PARTIAL_WARNING = "runtime.join.timeout_partial"
FREEZE_ERROR = "runtime.join.timeout_freeze"
CONTINUE_ERRORS = ("runtime.join.participant_timeout", "runtime.join.required_participant_failed")


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


def _agg_body(qualifier: str, body: str = "goto End") -> str:
    """Two chained Level-S participants draining into an aggregate locus."""
    return (
        "  stage Fan > parallel { goto Alt }\n\n"
        "  stage Alt > parallel { goto J }\n\n"
        f"  stage J {qualifier} {{ {body} }}\n\n"
        "  stage End {}\n"
    )


def _agg_body3(qualifier: str) -> str:
    """Three chained Level-S participants draining into an aggregate locus."""
    return (
        "  stage Fan > parallel { goto Alt }\n\n"
        "  stage Alt > parallel { goto Tert }\n\n"
        "  stage Tert > parallel { goto J }\n\n"
        f"  stage J {qualifier} {{ goto End }}\n\n"
        "  stage End {}\n"
    )


EMPTY_SCOPE = "  stage J > aggregate { goto End }\n\n  stage End {}\n"

PROBE_MARKERS = (
    "  stage A > parallel { goto B }\n\n"
    "  stage B > parallel { goto C }\n\n"
    "  stage C > parallel { goto J }\n\n"
)


def _probe_rows() -> str:
    """The AG-A canonical delayed_echo rows: A=0.6s, B=0.2s, C=0.4s."""
    return (
        f"    {decho('A', 0.6)}\n    {decho('B', 0.2)}\n    {decho('C', 0.4)}\n"
    )


def _probe_scenario(qualifier: str) -> str:
    """Addendum AG-A aggregate-locus scenario.

    Three Level-S marker participants defer into the ambient buffer and drain
    at the ``> aggregate`` locus; after the valid join decision the composition
    proceeds into a ``: tool`` stage whose three canonical delayed_echo rows
    (A=0.6s, B=0.2s, C=0.4s) execute as real probe subprocesses — so a refused
    join never reaches the tool stage and no subprocess starts (AG-SP-07/08).
    The rows cannot live in the aggregate stage body itself: the runtime
    refuses invocations on non-tool stages
    (``runtime.stage.invocations_unexecuted``).

    Language boundary (recorded in D16): deferred Level-S participants are
    marker stages by construction (any tool rows in a ``> parallel`` body
    become a Level-B parallel block, ``_extract_parallel_qualifier``), so real
    timed work cannot attach to deferred participants. Delay-differentiated
    strategy decisions over the canonical rows are therefore proven on the
    Level-I surface (``_probe_level1_scenario``), where the same rows ARE the
    join participants; strategy consumption over deferred Level-S participants
    with real timing is proven in-process by ``TestAggregateStrategyAuthoredPath``
    (sleeping executor). The accepted WS-4 precedent (test_p403) asserts
    deterministic authored-order completion for trivial marker participants.
    """
    return (
        PROBE_MARKERS
        + f"  stage J {qualifier} {{ goto Work }}\n\n"
        + "  stage Work : tool {\n" + _probe_rows() + "    goto End\n  }\n\n"
        + "  stage End {}\n"
    )


def _probe_level1_scenario(qualifier: str) -> str:
    """Level-I companion scenario: the canonical A/B/C delayed_echo rows ARE
    the join participants (keys ``tool:delayed_echo#0..2``), so the real
    subprocess durations differentiate completion order for first/any/quorum
    decisions (AG-SP-03..05 timing evidence)."""
    return (
        f"  stage Fan : tool {qualifier} {{\n{_probe_rows()}    goto End\n  }}\n\n"
        "  stage End {}\n"
    )


# ---------------------------------------------------------------------------
# AG-01..AG-06 + AG-10..AG-12 chain carriage
# ---------------------------------------------------------------------------


class TestAggregateStrategyChain(unittest.TestCase):
    """Every accepted aggregate strategy authoring form traces parse -> AST ->
    StageIR -> materialisation without changing any existing form."""

    FORMS = [
        ("strategy ALL", "ALL"),
        ("strategy first", "first"),
        ("strategy any", "any"),
        ("strategy quorum_2", "quorum_2"),
        ("strategy quorum_3", "quorum_3"),
        ("timeout 1s partial strategy quorum_2", None),
    ]

    def _assert_chain(self, stages: str, *, strategy: str | None,
                      timeout_ms: int | None = None,
                      timeout_mode: str | None = None) -> None:
        ast_stages, ir_stages, configs = _chain(composition(stages))
        qualifier = (ast_stages["J"].get("qualifier") or {})
        self.assertEqual("aggregate", qualifier.get("type"))
        self.assertEqual(strategy, qualifier.get("strategy"),
                         "AG-G1: AST qualifier strategy mismatch")
        self.assertEqual(timeout_ms, qualifier.get("timeout_ms"))
        self.assertEqual(timeout_mode, qualifier.get("timeout_mode"))
        ir = ir_stages["J"]
        self.assertEqual(strategy, ir.parallel_strategy,
                         "AG-G1: StageIR parallel_strategy mismatch")
        self.assertEqual(timeout_ms, ir.timeout_ms)
        self.assertEqual(timeout_mode, ir.timeout_mode)
        cfg = configs["stage_J"]
        self.assertEqual(strategy, cfg.get("parallel_strategy"),
                         "AG-G1: materialised parallel_strategy mismatch")
        self.assertEqual(timeout_ms, cfg.get("timeout_ms"))
        self.assertEqual(timeout_mode, cfg.get("timeout_mode"))

    def test_ag01_no_strategy_carries_none_default_all(self) -> None:
        # AG-01: absent strategy leaves parallel_strategy unset; the runtime
        # flush locus maps None to the ALL default (asserted at runtime below).
        self._assert_chain(_agg_body("> aggregate"), strategy=None)

    def test_ag02_strategy_all(self) -> None:
        self._assert_chain(_agg_body("> aggregate strategy ALL"), strategy="ALL")

    def test_ag03_strategy_first(self) -> None:
        self._assert_chain(_agg_body("> aggregate strategy first"), strategy="first")

    def test_ag04_strategy_any(self) -> None:
        self._assert_chain(_agg_body("> aggregate strategy any"), strategy="any")

    def test_ag05_strategy_quorum_2(self) -> None:
        self._assert_chain(_agg_body("> aggregate strategy quorum_2"), strategy="quorum_2")

    def test_ag06_strategy_quorum_3(self) -> None:
        self._assert_chain(_agg_body3("> aggregate strategy quorum_3"), strategy="quorum_3")

    def test_ag10_timeout_continue_with_strategy(self) -> None:
        self._assert_chain(
            _agg_body("> aggregate timeout 500ms continue strategy quorum_2"),
            strategy="quorum_2", timeout_ms=500, timeout_mode="continue",
        )

    def test_ag11_timeout_partial_with_strategy(self) -> None:
        self._assert_chain(
            _agg_body("> aggregate timeout 1s partial strategy quorum_2"),
            strategy="quorum_2", timeout_ms=1000, timeout_mode="partial",
        )

    def test_ag12_timeout_freeze_with_strategy(self) -> None:
        self._assert_chain(
            _agg_body("> aggregate timeout 1s freeze strategy quorum_2"),
            strategy="quorum_2", timeout_ms=1000, timeout_mode="freeze",
        )

    def test_ag_wait_and_parallel_qualifiers_unchanged(self) -> None:
        # AG-G2 parser integrity: the amendment touches only
        # scenaAggregateQualifier; wait and parallel forms are byte-identical
        # in behaviour (pinned in-process; LST suite remains authoritative).
        ast_stages, ir_stages, _ = _chain(
            composition(_agg_body("> wait stage_Fan, stage_Alt"))
        )
        qualifier = ast_stages["J"].get("qualifier") or {}
        self.assertEqual("wait", qualifier.get("type"))
        self.assertEqual(["stage_Fan", "stage_Alt"], qualifier.get("stages"))
        self.assertIsNone(qualifier.get("strategy"))
        self.assertIsNone(ir_stages["J"].parallel_strategy)


# ---------------------------------------------------------------------------
# AG-07..AG-09 + AG-10..AG-12: authored-path runtime consumption
# ---------------------------------------------------------------------------


class _FailingStageExecutor(_SleepingStageExecutor):
    """Executor fake: sleeps on one stage, fails or refuses on others."""

    def __init__(self, slow_stage: str | None = None, delay_s: float = 0.8,
                 failing: tuple[str, ...] = (), refused: tuple[str, ...] = ()) -> None:
        super().__init__(slow_stage, delay_s)
        self.failing = failing
        self.refused = refused

    def execute(self, context, plan, state, stage_id):
        self.calls.append(stage_id)
        if stage_id in self.refused:
            return type("StageResult", (), {
                "status": "error",
                "outputs": {},
                "events": [],
                "errors": [{"code": "runtime.policy.tool_denied",
                            "message": "refused", "origin": "test"}],
            })()
        if stage_id in self.failing:
            return type("StageResult", (), {
                "status": "error",
                "outputs": {},
                "events": [],
                "errors": [{"code": "runtime.stage.tool_failed",
                            "message": "failed", "origin": "test"}],
            })()
        return super().execute(context, plan, state, stage_id)


class _StrategyHarness:
    """Builds the ExecutablePlan from real ``chord_to_scena`` materialisation
    of authored Chord source (no payload injection) and exposes the executor
    for call-order evidence."""

    @staticmethod
    def run(stages_body: str, *, executor: _SleepingStageExecutor | None = None,
            stage_policies: dict | None = None):
        from chord.bootstrap.chord_to_scena import chord_to_scena
        from chorais.runtime.executable_plan import ExecutablePlanBuilder
        from chorais.runtime.runtime_classes import (
            RuntimeGovernanceMetadata,
            RuntimeState,
            build_runtime_steps_from_plan,
        )
        from chorais.runtime.runtime_loop import DefaultRuntimeLoop
        from chorais.runtime.transition_router import DefaultTransitionRouter

        if executor is None:
            executor = _SleepingStageExecutor(None, 0.0)
        canonical = chord_to_scena(composition(stages_body), filename="agg.chord")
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
                namespace="tests.agg",
                policySet="gov-default",
            ),
            persona_id="Persona@Test",
            cluster_id="Cluster@Test",
        )
        state = RuntimeState(current_stage_id=plan.entry_stage_id)
        loop = DefaultRuntimeLoop(
            stage_executor=executor,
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
        return result, executor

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


class TestAggregateStrategyAuthoredPathRuntime(unittest.TestCase):
    """AG-01..AG-18: authored aggregate strategies are consumed by the
    existing WS-4 coordinator through the canonical authored path."""

    def test_ag01_default_strategy_is_all(self) -> None:
        result, _ = _StrategyHarness.run(_agg_body("> aggregate"))
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertEqual("all", flush["join_strategy"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        self.assertEqual({"stage:stage_Fan", "stage:stage_Alt"}, set(flush["merge_order"]))

    def test_ag02_strategy_all(self) -> None:
        result, _ = _StrategyHarness.run(_agg_body("> aggregate strategy ALL"))
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertEqual("all", flush["join_strategy"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        self.assertEqual({"stage:stage_Fan", "stage:stage_Alt"}, set(flush["merge_order"]))

    def test_ag03_strategy_first(self) -> None:
        # Fan sleeps (0.8s); Alt terminates first and decides the join.
        result, _ = _StrategyHarness.run(
            _agg_body("> aggregate strategy first"), executor=_SleepingStageExecutor("stage_Fan", 0.8)
        )
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertEqual("first", flush["join_strategy"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        self.assertEqual("stage:stage_Alt", flush["decision"]["winner"])

    def test_ag04_strategy_any(self) -> None:
        result, _ = _StrategyHarness.run(
            _agg_body("> aggregate strategy any"), executor=_SleepingStageExecutor("stage_Fan", 0.8)
        )
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertEqual("any", flush["join_strategy"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        self.assertEqual("stage:stage_Alt", flush["decision"]["winner"])

    def test_ag05_strategy_quorum_2(self) -> None:
        result, _ = _StrategyHarness.run(_agg_body("> aggregate strategy quorum_2"))
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertEqual("quorum", flush["join_strategy"])
        self.assertEqual(2, flush["quorum_n"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        self.assertEqual({"stage:stage_Fan", "stage:stage_Alt"}, set(flush["merge_order"]))

    def test_ag06_strategy_quorum_3_three_participants(self) -> None:
        result, _ = _StrategyHarness.run(_agg_body3("> aggregate strategy quorum_3"))
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertEqual("quorum", flush["join_strategy"])
        self.assertEqual(3, flush["quorum_n"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        self.assertEqual(
            {"stage:stage_Fan", "stage:stage_Alt", "stage:stage_Tert"},
            set(flush["merge_order"]),
        )

    def test_ag07_impossible_quorum_fails_before_execution(self) -> None:
        # quorum_3 over two deferred participants is statically unattainable.
        executor = _SleepingStageExecutor(None, 0.0)
        result, executor = _StrategyHarness.run(
            _agg_body("> aggregate strategy quorum_3"), executor=executor
        )
        codes = _StrategyHarness.error_codes(result)
        self.assertIn(IMPOSSIBLE_QUORUM, codes)
        # No participant work and no body execution before the refusal.
        self.assertNotIn("stage_J", executor.calls)
        self.assertNotIn("stage_Fan", executor.calls)

    def test_ag08_unknown_strategy_refused(self) -> None:
        # fanout/race are historical identifiers outside the accepted
        # vocabulary (L-5): they parse (IDENTIFIER) and are refused loudly.
        executor = _SleepingStageExecutor(None, 0.0)
        result, executor = _StrategyHarness.run(
            _agg_body("> aggregate strategy fanout"), executor=executor
        )
        codes = _StrategyHarness.error_codes(result)
        self.assertIn(UNKNOWN_STRATEGY, codes)
        self.assertNotIn("stage_J", executor.calls)

    def test_ag09_malformed_quorum_refused(self) -> None:
        executor = _SleepingStageExecutor(None, 0.0)
        result, executor = _StrategyHarness.run(
            _agg_body("> aggregate strategy quorum_x"), executor=executor
        )
        codes = _StrategyHarness.error_codes(result)
        self.assertIn(MALFORMED_STRATEGY, codes)
        self.assertNotIn("stage_J", executor.calls)

    # -- AG-10..AG-12: timeout modes combined with a strategy ----------------

    def test_ag10_quorum_continue_expiry_fails_explicitly(self) -> None:
        # quorum_2 requires both; Fan exceeds the deadline under continue.
        result, _ = _StrategyHarness.run(
            _agg_body("> aggregate timeout 200ms continue strategy quorum_2"),
            executor=_SleepingStageExecutor("stage_Fan", 0.8),
        )
        codes = _StrategyHarness.error_codes(result)
        self.assertTrue(
            any(code in CONTINUE_ERRORS for code in codes),
            f"expected continue-mode expiry diagnostics, got {codes}",
        )
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertEqual("quorum", flush["join_strategy"])

    def test_ag11_quorum_partial_expiry_completes_with_warning(self) -> None:
        result, _ = _StrategyHarness.run(
            _agg_body("> aggregate timeout 200ms partial strategy quorum_2"),
            executor=_SleepingStageExecutor("stage_Fan", 0.8),
        )
        codes = _StrategyHarness.error_codes(result)
        self.assertIn(PARTIAL_WARNING, codes)
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertTrue(flush["timeout_partial"])
        # Only the eligible (pre-deadline) participant is merged.
        self.assertEqual(["stage:stage_Alt"], flush["merge_order"])

    def test_ag12_quorum_freeze_expiry_fails_explicitly(self) -> None:
        result, _ = _StrategyHarness.run(
            _agg_body("> aggregate timeout 200ms freeze strategy quorum_2"),
            executor=_SleepingStageExecutor("stage_Fan", 0.8),
        )
        codes = _StrategyHarness.error_codes(result)
        self.assertIn(FREEZE_ERROR, codes)

    def test_ag17_body_executes_only_after_valid_join(self) -> None:
        executor = _SleepingStageExecutor(None, 0.0)
        result, executor = _StrategyHarness.run(
            _agg_body("> aggregate strategy quorum_2"), executor=executor
        )
        # Both participants execute before the aggregate body (call order).
        self.assertLess(executor.calls.index("stage_Fan"), executor.calls.index("stage_J"))
        self.assertLess(executor.calls.index("stage_Alt"), executor.calls.index("stage_J"))
        self.assertIn("stage_End", executor.calls)

    def test_ag17b_body_blocked_on_failed_join(self) -> None:
        executor = _FailingStageExecutor(failing=("stage_Fan",))
        result, executor = _StrategyHarness.run(
            _agg_body("> aggregate strategy ALL"), executor=executor
        )
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertNotEqual("success", flush["decision"]["stage_status"])
        self.assertNotIn("stage_J", executor.calls)
        self.assertNotIn("stage_End", executor.calls)

    def test_ag18_wait_named_semantics_unchanged(self) -> None:
        result, _ = _StrategyHarness.run(_agg_body("> wait stage_Fan, stage_Alt"))
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertEqual("named", flush["join_strategy"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        self.assertEqual({"stage:stage_Fan", "stage:stage_Alt"}, set(flush["merge_order"]))


class TestAggregateScopeIntegrity(unittest.TestCase):
    """AG-13..AG-16 + AG-SP-13..15/17/18: participant-scope integrity."""

    def test_ag13_empty_scope_refusal_blocks_body(self) -> None:
        executor = _SleepingStageExecutor(None, 0.0)
        result, executor = _StrategyHarness.run(EMPTY_SCOPE, executor=executor)
        codes = _StrategyHarness.error_codes(result)
        self.assertIn(AGG_EMPTY, codes)
        # The aggregate body never executes on silent success (§7.1).
        self.assertNotIn("stage_J", executor.calls)
        self.assertNotIn("stage_End", executor.calls)
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertEqual("empty_deferral_buffer", flush["coordination_scope"])
        self.assertEqual([], flush["deferred_participants"])
        self.assertEqual(0, flush["available_deferred_participant_count"])
        self.assertIsNone(flush["authored_strategy"])

    def test_ag13b_empty_scope_refusal_names_authored_strategy(self) -> None:
        executor = _SleepingStageExecutor(None, 0.0)
        result, _ = _StrategyHarness.run(
            "  stage J > aggregate strategy quorum_2 { goto End }\n\n  stage End {}\n",
            executor=executor,
        )
        self.assertIn(AGG_EMPTY, _StrategyHarness.error_codes(result))
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertEqual("quorum_2", flush["authored_strategy"])

    def test_ag14_additional_ambient_participant_is_attributed(self) -> None:
        # Three markers drain into a quorum_2 aggregate: the third is visible
        # in both the buffer and coordinator evidence (§7.3 observable scope).
        result, _ = _StrategyHarness.run(_agg_body3("> aggregate strategy quorum_2"))
        flush = _StrategyHarness.join_flush(result, "stage_J")
        self.assertEqual(3, len(flush["deferred_participants"]))
        self.assertEqual(3, len(flush["participants"]))
        self.assertEqual("success", flush["decision"]["stage_status"])
        presented = {p["key"] for p in flush["participants"]}
        self.assertEqual(
            {"stage:stage_Fan", "stage:stage_Alt", "stage:stage_Tert"}, presented
        )

    def test_ag15_refused_participant_classified_and_counted(self) -> None:
        # Fan is governance-refused; quorum_2 over {refused, success} is
        # unattainable, so the join fails explicitly.
        executor = _FailingStageExecutor(refused=("stage_Fan",))
        result, _ = _StrategyHarness.run(
            _agg_body("> aggregate strategy quorum_2"), executor=executor
        )
        flush = _StrategyHarness.join_flush(result, "stage_J")
        statuses = {p["key"]: p["terminal_status"] for p in flush["participants"]}
        self.assertEqual("refused", statuses["stage:stage_Fan"])
        self.assertNotEqual("success", flush["decision"]["stage_status"])

    def test_ag16_repeated_execution_deterministic(self) -> None:
        def once():
            result, _ = _StrategyHarness.run(_agg_body3("> aggregate strategy quorum_2"))
            flush = _StrategyHarness.join_flush(result, "stage_J")
            core = {k: v for k, v in flush.items()
                    if k not in ("completion_order_observed", "drain", "scope_deadline_s",
                                 "participant_deadline_s")}
            core["drain_outcomes"] = {
                key: d.get("abandoned_outcome") for key, d in (flush.get("drain") or {}).items()
            }
            core["participants"] = [
                {k: p.get(k) for k in ("key", "terminal_status", "authored_order",
                                       "post_join", "drain_expired")}
                for p in flush["participants"]
            ]
            return core

        self.assertEqual(once(), once())


class TestAggregateStrategyNegativeLanguage(unittest.TestCase):
    """Parser-level negatives: the amended aggregate qualifier accepts only
    (timeoutClause)? (scenaStrategyQualifier)? in that order."""

    def _assert_parse_error(self, stages: str, label: str) -> None:
        from chord.parser.ast import parse_chord_text

        with self.assertRaises(Exception, msg=label):
            parse_chord_text(composition(stages), filename="agg_negative.chord")

    def test_strategy_before_timeout_rejected(self) -> None:
        self._assert_parse_error(
            _agg_body("> aggregate strategy quorum_2 timeout 1s partial"),
            "clause order is (timeoutClause)? (scenaStrategyQualifier)?",
        )

    def test_lowercase_all_rejected(self) -> None:
        # 'all' is a lexer keyword; lowercase authoring is a parse error (the
        # accepted G3 authoring asymmetry — uppercase ALL is the authoring form).
        self._assert_parse_error(_agg_body("> aggregate strategy all"), "all keyword")

    def test_bare_strategy_rejected(self) -> None:
        self._assert_parse_error(_agg_body("> aggregate strategy"), "missing identifier")

    def test_parenthesised_quorum_rejected(self) -> None:
        self._assert_parse_error(
            _agg_body("> aggregate strategy quorum(2)"), "never-adopted QUORUM(2) form"
        )


class TestAggregateBindingPins(unittest.TestCase):
    """AB pins: current carriage behaviour, not interpolation realisation.

    D8 establishes that aggregate-stage interpolation does NOT exist; these
    tests pin the accepted WS-1 2a serialisation so a future change is loud.
    """

    def test_ab09_unresolved_reference_carried_literally(self) -> None:
        # D8 §3: {{name}} serialises to the authored ${name} form and travels
        # verbatim into the invocation arguments. No resolution, no diagnostic.
        _, _, configs = _chain(composition(
            _agg_body(
                "> aggregate strategy quorum_2",
                body='tool Hello_you(value: "{{name}}")\n    goto End',
            )
        ))
        invocations = configs["stage_J"]["invocations"]
        self.assertEqual(1, len(invocations))
        self.assertEqual("${name}", invocations[0]["arguments"]["value"])

    def test_ab02_participant_outputs_stage_keyed_distinct(self) -> None:
        result, _ = _StrategyHarness.run(_agg_body("> aggregate strategy ALL"))
        flush = _StrategyHarness.join_flush(result, "stage_J")
        merge_keys = set(flush["merge_order"])
        self.assertEqual(
            {"stage:stage_Fan", "stage:stage_Alt"}, merge_keys,
            "participant outputs are keyed stage:<id>; no silent overwrite",
        )


# ---------------------------------------------------------------------------
# Addendum AG-A: canonical System Probe end-to-end conformance
# (AG-SP-01..08, AG-SP-12, AG-SP-17; A=0.6s B=0.2s C=0.4s delayed_echo
# scenario). Two complementary surfaces within the accepted language:
#
#   1. TestAggregateProbeEndToEnd — the aggregate locus over deferred Level-S
#      markers, with the canonical rows executing as real probe subprocesses
#      in the post-join aggregate body. Proves the full deferral → flush →
#      strategy join → body chain through the real probe wheel (mirrors the
#      WS-4 P403 precedent).
#   2. TestAggregateStrategyLevel1Timing — the same canonical rows as Level-I
#      invocation participants, where real subprocess durations differentiate
#      FIRST/ANY/QUORUM completion order (B 0.2s < C 0.4s < A 0.6s).
# ---------------------------------------------------------------------------


class TestAggregateProbeEndToEnd(unittest.TestCase):
    """AG-SP aggregate-locus conformance: Chord-authored aggregate strategies
    consumed at the runtime flush locus through the canonical
    run_chord_source path with the real probe wheel. Direct coordinator tests
    do not satisfy this gate (Addendum §4)."""

    def _run(self, qualifier: str) -> dict:
        return _authorised_child({"source": composition(_probe_scenario(qualifier))})

    def _flush(self, payload: dict) -> dict:
        flushes = _loop_flushes(payload)
        self.assertEqual(1, len(flushes))
        return flushes[0]

    def test_ag_sp_01_02_default_and_all_complete(self) -> None:
        for qualifier in ("> aggregate", "> aggregate strategy ALL"):
            with self.subTest(qualifier=qualifier):
                payload = self._run(qualifier)
                self.assertEqual("terminated", payload["status"])
                self.assertEqual("stage_End", payload["final_stage"])
                flush = self._flush(payload)
                self.assertEqual("all", flush["join_strategy"])
                self.assertEqual("success", flush["decision"]["stage_status"])
                self.assertEqual(
                    {"stage:stage_A", "stage:stage_B", "stage:stage_C"},
                    set(flush["merge_order"]),
                )
                self.assertEqual(
                    {"stage:stage_A", "stage:stage_B", "stage:stage_C"},
                    {p["key"] for p in flush["participants"]},
                )
                # AG-SP-17: the composition proceeds into the post-join tool
                # stage — three real delayed_echo probe subprocesses — only
                # after the valid ALL decision.
                self.assertEqual(3, len(_sleep_starts(payload)))

    def test_ag_sp_03_first(self) -> None:
        payload = self._run("> aggregate strategy first")
        self.assertEqual("terminated", payload["status"])
        flush = self._flush(payload)
        self.assertEqual("first", flush["join_strategy"])
        # Marker participants complete trivially; the FIRST decision merges
        # exactly the first terminal participant and excludes the rest
        # post-join. Delay-differentiated winner selection (B first) is proven
        # on the Level-I timing surface below.
        winner = flush["decision"]["winner"]
        self.assertIn(winner, {"stage:stage_A", "stage:stage_B", "stage:stage_C"})
        self.assertEqual([winner], flush["merge_order"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        others = [p for p in flush["participants"] if p["key"] != winner]
        self.assertEqual(2, len(others))
        self.assertTrue(all(p["post_join"] for p in others))
        # The post-join tool stage still executes after the valid join.
        self.assertEqual(3, len(_sleep_starts(payload)))

    def test_ag_sp_04_any(self) -> None:
        payload = self._run("> aggregate strategy any")
        self.assertEqual("terminated", payload["status"])
        flush = self._flush(payload)
        self.assertEqual("any", flush["join_strategy"])
        winner = flush["decision"]["winner"]
        self.assertIn(winner, {"stage:stage_A", "stage:stage_B", "stage:stage_C"})
        self.assertEqual([winner], flush["merge_order"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        others = [p for p in flush["participants"] if p["key"] != winner]
        self.assertTrue(all(p["post_join"] for p in others))
        self.assertEqual(3, len(_sleep_starts(payload)))

    def test_ag_sp_05_quorum_2(self) -> None:
        payload = self._run("> aggregate strategy quorum_2")
        self.assertEqual("terminated", payload["status"])
        flush = self._flush(payload)
        self.assertEqual("quorum", flush["join_strategy"])
        self.assertEqual(2, flush["quorum_n"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        # Exactly the quorum population merges; the third participant is
        # excluded post-join. Marker completion follows authored start order
        # (WS-4 P403 precedent), so the excluded one is C.
        self.assertEqual(2, len(flush["merge_order"]))
        self.assertEqual(
            {"stage:stage_A", "stage:stage_B"}, set(flush["merge_order"])
        )
        excluded = [p for p in flush["participants"]
                    if p["key"] == "stage:stage_C"][0]
        self.assertTrue(excluded["post_join"])
        self.assertEqual(3, len(_sleep_starts(payload)))

    def test_ag_sp_06_quorum_3(self) -> None:
        payload = self._run("> aggregate strategy quorum_3")
        self.assertEqual("terminated", payload["status"])
        flush = self._flush(payload)
        self.assertEqual("quorum", flush["join_strategy"])
        self.assertEqual(3, flush["quorum_n"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        self.assertEqual(
            {"stage:stage_A", "stage:stage_B", "stage:stage_C"},
            set(flush["merge_order"]),
        )

    def test_ag_sp_07_impossible_quorum_refused_before_execution(self) -> None:
        payload = self._run("> aggregate strategy quorum_4")
        self.assertEqual("error", payload["status"])
        self.assertEqual(IMPOSSIBLE_QUORUM, payload["last_error"]["code"])
        # The static guard precedes participant execution AND the aggregate
        # body: no probe subprocess ever starts.
        self.assertEqual([], _sleep_starts(payload))

    def test_ag_sp_08_unknown_strategy_refused(self) -> None:
        payload = self._run("> aggregate strategy fanout")
        self.assertEqual("error", payload["status"])
        self.assertEqual(UNKNOWN_STRATEGY, payload["last_error"]["code"])
        self.assertEqual([], _sleep_starts(payload))

    def test_ag_sp_12_replay_evidence_stable(self) -> None:
        first = _canonical_evidence(self._flush(self._run("> aggregate strategy quorum_2")))
        second = _canonical_evidence(self._flush(self._run("> aggregate strategy quorum_2")))
        self.assertEqual(first, second)


class TestAggregateStrategyLevel1Timing(unittest.TestCase):
    """AG-SP-03..05 timing evidence: the canonical A(0.6s)/B(0.2s)/C(0.4s)
    delayed_echo rows ARE the Level-I invocation participants, so real
    subprocess durations determine completion order. These tests prove that
    Chord-authored strategies control real, independently executing probe
    subprocesses (delay-differentiated); the aggregate-locus surface above
    proves the same strategy vocabulary consumed over the deferred Level-S
    participant pathway."""

    ALL_KEYS = {"tool:delayed_echo#0", "tool:delayed_echo#1", "tool:delayed_echo#2"}

    def _run(self, qualifier: str) -> dict:
        source = composition(_probe_level1_scenario(qualifier))
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        return payload

    def _evidence(self, payload: dict) -> dict:
        evidence = _executor_evidence(payload)
        self.assertEqual(1, len(evidence))
        return evidence[0]

    def test_ag_sp_03t_first_real_subprocess_timing(self) -> None:
        payload = self._run("> parallel strategy first")
        self.assertEqual("terminated", payload["status"])
        evidence = self._evidence(payload)
        self.assertEqual("first", evidence["join_strategy"])
        # B (0.2s) reaches terminal status first; A and C are excluded
        # post-join and drained (continue semantics).
        self.assertEqual("tool:delayed_echo#1", evidence["decision"]["winner"])
        self.assertEqual(["tool:delayed_echo#1"], evidence["merge_order"])
        self.assertEqual({"tool:delayed_echo#0", "tool:delayed_echo#2"},
                         set(evidence["cancelled_keys"]))
        drain = evidence.get("drain") or {}
        self.assertEqual(
            {"tool:delayed_echo#0": "succeeded", "tool:delayed_echo#2": "succeeded"},
            {k: v.get("abandoned_outcome") for k, v in drain.items()
             if k in {"tool:delayed_echo#0", "tool:delayed_echo#2"}},
        )
        self.assertEqual(3, len(_sleep_starts(payload)))

    def test_ag_sp_04t_any_real_subprocess_timing(self) -> None:
        payload = self._run("> parallel strategy any")
        self.assertEqual("terminated", payload["status"])
        evidence = self._evidence(payload)
        self.assertEqual("any", evidence["join_strategy"])
        # B (0.2s) succeeds first; selection is explicit and attributable.
        self.assertEqual("tool:delayed_echo#1", evidence["decision"]["winner"])
        self.assertEqual(["tool:delayed_echo#1"], evidence["merge_order"])
        self.assertEqual({"tool:delayed_echo#0", "tool:delayed_echo#2"},
                         set(evidence["cancelled_keys"]))
        self.assertEqual(3, len(_sleep_starts(payload)))

    def test_ag_sp_05t_quorum_2_real_subprocess_timing(self) -> None:
        payload = self._run("> parallel strategy quorum_2")
        self.assertEqual("terminated", payload["status"])
        evidence = self._evidence(payload)
        self.assertEqual("quorum", evidence["join_strategy"])
        self.assertEqual(2, evidence["quorum_n"])
        self.assertEqual("success", evidence["decision"]["stage_status"])
        # B (0.2s) and C (0.4s) satisfy the quorum, in completion order; A
        # (0.6s) is excluded post-join and drained.
        self.assertEqual(["tool:delayed_echo#1", "tool:delayed_echo#2"],
                         evidence["merge_order"])
        self.assertEqual(["tool:delayed_echo#0"], evidence["cancelled_keys"])
        drain = evidence.get("drain") or {}
        self.assertEqual(
            "succeeded",
            (drain.get("tool:delayed_echo#0") or {}).get("abandoned_outcome"),
        )
        self.assertEqual(3, len(_sleep_starts(payload)))

    def test_ag_sp_06t_quorum_3_real_subprocess_timing(self) -> None:
        payload = self._run("> parallel strategy quorum_3")
        self.assertEqual("terminated", payload["status"])
        evidence = self._evidence(payload)
        self.assertEqual("quorum", evidence["join_strategy"])
        self.assertEqual(3, evidence["quorum_n"])
        self.assertEqual("success", evidence["decision"]["stage_status"])
        # merge_order follows authored order; real completion order is the
        # delay-differentiated evidence: B (0.2s), C (0.4s), A (0.6s).
        self.assertEqual(self.ALL_KEYS, set(evidence["merge_order"]))
        self.assertEqual(
            ["tool:delayed_echo#1", "tool:delayed_echo#2", "tool:delayed_echo#0"],
            evidence.get("completion_order_observed"),
        )
        self.assertEqual(3, len(_sleep_starts(payload)))

    def test_ag_sp_01t_default_all_real_subprocess_timing(self) -> None:
        payload = self._run("> parallel")
        self.assertEqual("terminated", payload["status"])
        evidence = self._evidence(payload)
        self.assertEqual("all", evidence["join_strategy"])
        self.assertEqual("success", evidence["decision"]["stage_status"])
        self.assertEqual(self.ALL_KEYS, set(evidence["merge_order"]))
        self.assertEqual(3, len(_sleep_starts(payload)))

    def test_ag_sp_07t_impossible_quorum_no_subprocess_starts(self) -> None:
        payload = self._run("> parallel strategy quorum_4")
        self.assertEqual("error", payload["status"])
        self.assertEqual(IMPOSSIBLE_QUORUM, payload["last_error"]["code"])
        self.assertEqual([], _sleep_starts(payload))

    def test_ag_sp_08t_unknown_strategy_no_subprocess_starts(self) -> None:
        payload = self._run("> parallel strategy fanout")
        self.assertEqual("error", payload["status"])
        self.assertEqual(UNKNOWN_STRATEGY, payload["last_error"]["code"])
        self.assertEqual([], _sleep_starts(payload))


if __name__ == "__main__":
    unittest.main()
