"""C-7a named aggregate correction: C7A-01..C7A-14 acceptance family.

Authority basis:
    AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01

Commission §2.2 binding determination: an aggregate declaring
``strategy named`` is REFUSED-LOUD unless an authoritative, non-empty
required-participant set exists under an accepted contract. Because the
present aggregate language provides no such contract (C-7b / FCQR Stream G),
the required immediate behaviour is an explicit refusal before participant
execution, with no synthetic required set and no fallback to ALL.

Correction locus (D1 §5): the runtime join path
(``chorais/runtime/runtime_loop.py`` ``_flush_deferred_participants``,
aggregate strategy-resolution branch) — the authoritative existing aggregate
strategy validation pathway under the accepted WS-4 L-ADMIT decision, which
keeps materialisation strategy-neutral. The coordinator is pinned and
untouched; its ``_decide_named`` empty-required-set silent-success path is
never reached. The wait branch legitimately derives ``strategy="named"``
from ``wait_for`` (D3 §4 NAMED semantics) and is structurally unreachable
from this refusal.

Diagnostic: ``runtime.join.aggregate_named_strategy_unsupported``.

C7A-14 (regression) is satisfied by the WS-4 / aggregate-strategy / full unit
suites remaining green; recorded in D9 of the commission work directory.
"""

from __future__ import annotations

import unittest

from tests.unit import test_ws4_probe_conformance as base
from tests.unit.test_aggregate_strategy import (
    AGG_EMPTY,
    PARTIAL_WARNING,
    PROBE_MARKERS,
    _agg_body,
    _probe_rows,
)
from tests.unit.test_lst_level_s_timeout import (
    _chain,
    _SleepingStageExecutor,
)
from tests.unit.test_ws4_probe_conformance import (
    _authorised_child,
    _loop_flushes,
    _sleep_starts,
    composition,
)

setUpModule = base.setUpModule
tearDownModule = base.tearDownModule

NAMED_AGG = "runtime.join.aggregate_named_strategy_unsupported"

NAMED_SCOPE = (
    "  stage J > aggregate strategy named { goto End }\n\n  stage End {}\n"
)


def _named_flush(result) -> dict:
    """The join_flush evidence for the refused named aggregate (the early
    return carries base_evidence: stage_id + deferred_participants)."""
    event = next(
        event
        for event in result.trace
        if event["event_kind"] == "stage_execution_end"
        and event["metadata"].get("stage_id") == "stage_J"
    )
    return event["metadata"]["join_flush"]


class TestC7aChainCarriage(unittest.TestCase):
    """`strategy named` remains grammatically and materially accepted — the
    hole was runtime admission, not authoring. Grammar/EBNF untouched."""

    def test_named_parses_and_carries_through_chain(self) -> None:
        ast_stages, ir_stages, configs = _chain(composition(_agg_body("> aggregate strategy named")))
        qualifier = ast_stages["J"].get("qualifier") or {}
        self.assertEqual("aggregate", qualifier.get("type"))
        self.assertEqual("named", qualifier.get("strategy"))
        self.assertEqual("named", ir_stages["J"].parallel_strategy)
        self.assertEqual("named", configs["stage_J"].get("parallel_strategy"))


class TestC7aRefusal(unittest.TestCase):
    """C7A-01, 02, 04, 11, 12, 13: explicit refusal before execution."""

    def test_c7a_01_non_empty_buffer_explicit_refusal(self) -> None:
        executor = _SleepingStageExecutor(None, 0.0)
        result, executor = _StrategyHarness_run(_agg_body("> aggregate strategy named"), executor)
        codes = [error["code"] for error in result.canonical_errors]
        self.assertIn(NAMED_AGG, codes)
        self.assertEqual(1, len(codes), f"single attributable diagnostic expected, got {codes}")
        error = result.canonical_errors[0]
        self.assertEqual("runtime", error["origin"])
        self.assertIn("stage_J", error["message"])
        self.assertIn("named", error["message"])
        self.assertEqual("named", error["metadata"]["parallel_strategy"])
        self.assertEqual(
            ["stage_Fan", "stage_Alt"],
            error["metadata"]["available_deferred_participants"],
        )
        # No synthetic required set, no fallback: the refusal code is the
        # named-specific one, not an ALL-join success or generic failure.
        self.assertNotIn(AGG_EMPTY, codes)
        # Participant scope is attributable in the flush evidence.
        flush = _named_flush(result)
        self.assertEqual(["stage_Fan", "stage_Alt"], flush["deferred_participants"])
        self.assertEqual("stage_J", flush["stage_id"])

    def test_c7a_01_no_participant_execution(self) -> None:
        executor = _SleepingStageExecutor(None, 0.0)
        result, executor = _StrategyHarness_run(_agg_body("> aggregate strategy named"), executor)
        # Refusal precedes the participant fork/exec: neither deferred
        # participant NOR the aggregate body ever runs.
        self.assertNotIn("stage_Fan", executor.calls)
        self.assertNotIn("stage_Alt", executor.calls)
        self.assertNotIn("stage_J", executor.calls)
        self.assertNotIn("stage_End", executor.calls)
        self.assertEqual("error", result.status)

    def test_c7a_02_empty_buffer_explicit_failure(self) -> None:
        # An aggregate reached with an empty deferral buffer routes to the
        # RC-FCP-1 §7.1 empty-scope refusal (it never enters the flush locus).
        # Explicit failure, authored strategy visible, body never executes.
        executor = _SleepingStageExecutor(None, 0.0)
        result, executor = _StrategyHarness_run(NAMED_SCOPE, executor)
        codes = [error["code"] for error in result.canonical_errors]
        self.assertIn(AGG_EMPTY, codes)
        self.assertNotIn("stage_J", executor.calls)
        self.assertNotIn("stage_End", executor.calls)
        flush = _named_flush(result)
        self.assertEqual("empty_deferral_buffer", flush["coordination_scope"])
        self.assertEqual("named", flush["authored_strategy"])

    def test_c7a_04_timeout_does_not_bypass_refusal(self) -> None:
        # The refusal fires BEFORE timeout resolution: named + timeout is the
        # same loud refusal, and no timeout-mode diagnostics can appear.
        executor = _SleepingStageExecutor("stage_Fan", 0.8)
        result, executor = _StrategyHarness_run(
            _agg_body("> aggregate timeout 200ms partial strategy named"), executor
        )
        codes = [error["code"] for error in result.canonical_errors]
        self.assertIn(NAMED_AGG, codes)
        self.assertNotIn(PARTIAL_WARNING, codes)
        # No timeout bypass and no participant execution.
        self.assertNotIn("stage_Fan", executor.calls)
        self.assertNotIn("stage_Alt", executor.calls)

    def test_c7a_11_body_never_executes_on_invalid_named(self) -> None:
        # goto End body: on refusal the body is substituted with the
        # precomputed error result (D2 §3), so neither the body stage nor any
        # successor runs.
        executor = _SleepingStageExecutor(None, 0.0)
        result, executor = _StrategyHarness_run(_agg_body("> aggregate strategy named"), executor)
        self.assertNotIn("stage_J", executor.calls)
        self.assertNotIn("stage_End", executor.calls)

    def test_c7a_12_repeated_execution_stable(self) -> None:
        def once():
            result, _ = _StrategyHarness_run(_agg_body("> aggregate strategy named"), None)
            return [dict(error) for error in result.canonical_errors], _named_flush(result)

        errors_a, flush_a = once()
        errors_b, flush_b = once()
        self.assertEqual(errors_a, errors_b)
        self.assertEqual(flush_a, flush_b)


def _StrategyHarness_run(stages_body: str, executor):
    # Local import indirection keeps this file self-documenting: the harness
    # is shared with the RC-FCP-1A acceptance family (no payload injection;
    # plan built from real chord_to_scena materialisation of authored Chord).
    from tests.unit.test_aggregate_strategy import _StrategyHarness

    return _StrategyHarness.run(stages_body, executor=executor)


class TestC7aProbeEndToEnd(unittest.TestCase):
    """C7A-03 + C7A-13: canonical Chord-source execution through the real
    probe wheel proves no prohibited subprocess starts and the refusal is
    attributable through the run_chord_source pathway."""

    def _run(self, qualifier: str) -> dict:
        scenario = (
            PROBE_MARKERS
            + f"  stage J {qualifier} {{ goto Work }}\n\n"
            + "  stage Work : tool {\n" + _probe_rows() + "    goto End\n  }\n\n"
            + "  stage End {}\n"
        )
        return _authorised_child({"source": composition(scenario)})

    def test_c7a_03_no_prohibited_subprocess_starts(self) -> None:
        payload = self._run("> aggregate strategy named")
        self.assertEqual("error", payload["status"])
        self.assertEqual(NAMED_AGG, payload["last_error"]["code"])
        # The post-join tool stage (three delayed_echo probe subprocesses) is
        # never reached: no subprocess starts (§4 mandatory negative-path
        # evidence).
        self.assertEqual([], _sleep_starts(payload))

    def test_c7a_13_refusal_attributable_through_canonical_path(self) -> None:
        payload = self._run("> aggregate strategy named")
        flushes = _loop_flushes(payload)
        self.assertEqual(1, len(flushes))
        flush = flushes[0]
        self.assertEqual(["stage_A", "stage_B", "stage_C"], flush["deferred_participants"])
        self.assertEqual("stage_J", flush["stage_id"])


class TestC7aBehaviourPreservation(unittest.TestCase):
    """C7A-05..10: accepted aggregate strategies and wait NAMED semantics
    are unchanged by the correction."""

    def test_c7a_05_default_all_preserved(self) -> None:
        result, _ = _StrategyHarness_run(_agg_body("> aggregate"), None)
        flush = _StrategyHarness_join_flush(result)
        self.assertEqual("all", flush["join_strategy"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        self.assertEqual({"stage:stage_Fan", "stage:stage_Alt"}, set(flush["merge_order"]))

    def test_c7a_06_strategy_all_preserved(self) -> None:
        result, _ = _StrategyHarness_run(_agg_body("> aggregate strategy ALL"), None)
        flush = _StrategyHarness_join_flush(result)
        self.assertEqual("all", flush["join_strategy"])
        self.assertEqual("success", flush["decision"]["stage_status"])

    def test_c7a_07_strategy_first_preserved(self) -> None:
        result, _ = _StrategyHarness_run(
            _agg_body("> aggregate strategy first"),
            _SleepingStageExecutor("stage_Fan", 0.8),
        )
        flush = _StrategyHarness_join_flush(result)
        self.assertEqual("first", flush["join_strategy"])
        self.assertEqual("stage:stage_Alt", flush["decision"]["winner"])

    def test_c7a_08_strategy_any_preserved(self) -> None:
        result, _ = _StrategyHarness_run(
            _agg_body("> aggregate strategy any"),
            _SleepingStageExecutor("stage_Fan", 0.8),
        )
        flush = _StrategyHarness_join_flush(result)
        self.assertEqual("any", flush["join_strategy"])
        self.assertEqual("stage:stage_Alt", flush["decision"]["winner"])

    def test_c7a_09_strategy_quorum_2_preserved(self) -> None:
        result, _ = _StrategyHarness_run(_agg_body("> aggregate strategy quorum_2"), None)
        flush = _StrategyHarness_join_flush(result)
        self.assertEqual("quorum", flush["join_strategy"])
        self.assertEqual(2, flush["quorum_n"])
        self.assertEqual("success", flush["decision"]["stage_status"])

    def test_c7a_10_wait_named_semantics_unchanged(self) -> None:
        result, _ = _StrategyHarness_run(_agg_body("> wait stage_Fan, stage_Alt"), None)
        flush = _StrategyHarness_join_flush(result)
        self.assertEqual("named", flush["join_strategy"])
        self.assertEqual("success", flush["decision"]["stage_status"])
        self.assertEqual({"stage:stage_Fan", "stage:stage_Alt"}, set(flush["merge_order"]))


def _StrategyHarness_join_flush(result) -> dict:
    from tests.unit.test_aggregate_strategy import _StrategyHarness

    return _StrategyHarness.join_flush(result, "stage_J")


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
