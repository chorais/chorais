"""WS-4 RC-WS4-3 timeout-mode runtime consumption: T3-01..T3-16 (Addendum WS4-C).

Authority basis:
    AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
    ADDENDUM WS4-C (RC-WS4-3: partial and freeze timeout runtime consumption)
    D3 contract: WS4-D3-JOIN-SEMANTICS-CONTRACT-01.md §7 (authoritative)

The D3 Join Semantics Contract defines three authored timeout modes —
``continue``, ``partial`` and ``freeze``. Acceptance identified ``partial``
and ``freeze`` as admitted-but-not-consumed (RC-WS4-3). These tests pin the
corrective runtime consumption at both join loci:

    Child-process tests (canonical ``run_chord_source`` pathway with the real
    ``chorais-probe`` wheel installed, Level-I parallel blocks, mirroring
    ``test_ws4_probe_conformance.py``): T3-01..T3-08, T3-11..T3-13, T3-15.

    In-process tests (``DefaultRuntimeLoop`` with recording/sleeping
    executors, Level-S coordination scope, mirroring
    ``test_ws4_wait_semantics_w2.py``): T3-09 (host-limit precedence),
    T3-10 (invalid mode loud refusal) and T3-14 (Level-S timeout behaviour).

Level-S timeouts are injected via the join-stage payload because the Scena
qualifier grammar cannot author a timeout on a Level-S wait/aggregate stage
(recorded language gap, D11/D12 addenda; grammar changes are outside WS-4
authority per WS4-PC-1/WS4-M).

D3 §7 behavioural pins exercised here:

    - ``continue``: per-participant deadline; timed-out participant recorded
      loudly, join continues per strategy (T3-01).
    - ``partial``: scope deadline completes the join with the successful
      subset; ``runtime.join.timeout_partial`` warning rides in
      ``canonical_errors`` while the stage stays SUCCESS; unfinished
      participants are excluded from aggregation but remain attributable
      through bounded-drain evidence (T3-02..T3-04, T3-08, T3-09, T3-14a).
    - ``freeze``: scope deadline fails the stage explicitly with
      ``runtime.join.timeout_freeze``; late results can never convert the
      failure into success (T3-05..T3-07, T3-14b).
    - Host execution limits remain binding: an authored timeout is clamped to
      a tighter host stage policy and can never loosen it (T3-09).
    - Late results never alter completed joins (T3-07, T3-08).

T3-16 (no regression across existing ALL/ANY/NAMED/QUORUM suites) is satisfied
by running this module together with ``test_ws4_probe_conformance.py``,
``test_ws4_wait_semantics_w2.py``, ``test_ws4_runtime_loop_parallel.py`` and
``test_ws4_parallel_coordinator.py`` in the combined acceptance matrix; no
separate test is required.

Fixture-design constraint (entry-stage selection): every child fixture names
its parallel stage ``Fan`` so it is the unique graph root
(``executable_plan.py::ExecutablePlanBuilder._resolve_entry_stage``); the
terminal plain stage is ``End``. Reordering stage names can silently change
which stage executes first.
"""

from __future__ import annotations

import unittest
from typing import Any

from tests.unit import test_ws4_probe_conformance as base
from tests.unit.test_ws4_probe_conformance import (
    PROBE_IDENTITY,
    _authorised_child,
    _canonical_evidence,
    _error_code,
    _executor_evidence,
    _governance_deny_delayed_echo,
    _parallel_block,
    _row_output_text,
    _sleep_starts,
    _starts,
    composition,
    decho,
    run_chord_child,
)

# Shared module fixtures: build/install the real probe wheel exactly as the
# conformance module does so child tests execute the canonical runtime.
setUpModule = base.setUpModule
tearDownModule = base.tearDownModule

PARTIAL_WARNING = "runtime.join.timeout_partial"
FREEZE_ERROR = "runtime.join.timeout_freeze"

QUAL_PARTIAL = "> parallel timeout 500ms partial"
QUAL_FREEZE = "> parallel timeout 500ms freeze"
QUAL_CONTINUE = "> parallel timeout 500ms continue"


# ---------------------------------------------------------------------------
# Child-process payload helpers
# ---------------------------------------------------------------------------

def _last_error(payload: dict) -> dict | None:
    return payload.get("last_error")


def _participants_by_key(evidence: dict) -> dict:
    return {p["key"]: p for p in evidence["participants"]}


def _drain_outcome(evidence: dict, key: str) -> str | None:
    return ((evidence.get("drain") or {}).get(key) or {}).get("abandoned_outcome")


# ---------------------------------------------------------------------------
# Child tests: Level-I parallel blocks through the canonical runtime
# ---------------------------------------------------------------------------


class TestT3ContinueMode(unittest.TestCase):
    """T3-01: ``continue`` participant-level behaviour is preserved."""

    def test_t3_01_continue_participant_timeout_preserved(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 1.5), ("FAST", 0.2)],
                            qualifier=QUAL_CONTINUE)
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("error", payload["status"])
        self.assertEqual("runtime.join.participant_timeout", _error_code(payload))

        evidence = _executor_evidence(payload)[0]
        self.assertEqual("continue", evidence["timeout_mode"])
        self.assertEqual(0.5, evidence["participant_deadline_s"])
        self.assertIsNone(evidence["scope_deadline_s"])
        statuses = {p["key"]: p["terminal_status"]
                    for p in evidence["participants"]}
        self.assertEqual("timeout", statuses["tool:delayed_echo#0"])
        self.assertEqual("succeeded", statuses["tool:delayed_echo#1"])
        self.assertEqual("error", evidence["decision"]["stage_status"])
        # continue-drain: the slow participant still finished after its
        # deadline, excluded from aggregation, outcome recorded (D3 §7).
        self.assertEqual("succeeded",
                         _drain_outcome(evidence, "tool:delayed_echo#0"))


class TestT3PartialMode(unittest.TestCase):
    """T3-02..T3-04, T3-08, T3-12, T3-13: ``partial`` scope-deadline
    consumption — successful subset aggregated, warning carried in
    ``canonical_errors``, stage stays SUCCESS, unfinished participants
    excluded but attributable through bounded-drain evidence."""

    def test_t3_02_partial_all_complete_before_deadline(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("A", 0.2), ("B", 0.25), ("C", 0.3)],
                            qualifier=QUAL_PARTIAL)
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])
        self.assertIsNone(_error_code(payload))

        evidence = _executor_evidence(payload)[0]
        self.assertEqual("partial", evidence["timeout_mode"])
        self.assertEqual(0.5, evidence["scope_deadline_s"])
        self.assertIsNone(evidence["participant_deadline_s"])
        # The strategy-terminal ALL decision fired before the deadline: a
        # plain complete decision with no partial metadata and no warning.
        self.assertEqual("complete", evidence["decision"]["kind"])
        self.assertEqual("success", evidence["decision"]["stage_status"])
        self.assertFalse(evidence["decision"].get("metadata"))
        self.assertEqual(
            ["succeeded"] * 3,
            [p["terminal_status"] for p in evidence["participants"]],
        )
        self.assertEqual(
            {"A", "B", "C"},
            {_row_output_text(payload, "stage_Fan", f"delayed_echo#{i}")
             for i in range(3)},
        )

    def test_t3_03_partial_some_complete(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 1.5), ("FAST", 0.2)],
                            qualifier=QUAL_PARTIAL)
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        # Stage SUCCESS: the partial warning is warning-severity, never a
        # stage failure (D3 §7; the RC-WS4-3 flush-locus correction).
        self.assertEqual("terminated", payload["status"])
        self.assertEqual(PARTIAL_WARNING, _error_code(payload))

        evidence = _executor_evidence(payload)[0]
        self.assertEqual("partial", evidence["timeout_mode"])
        self.assertEqual(0.5, evidence["scope_deadline_s"])
        self.assertEqual(
            {"timeout_partial": True}, evidence["decision"]["metadata"]
        )
        self.assertEqual("complete", evidence["decision"]["kind"])
        self.assertEqual("success", evidence["decision"]["stage_status"])
        # Only the completed participant is aggregated.
        self.assertEqual(["tool:delayed_echo#1"], evidence["merge_order"])
        self.assertEqual(
            ["delayed_echo#1"], sorted(_base_stage_outputs(payload, "stage_Fan"))
        )
        self.assertEqual("FAST", _row_output_text(payload, "stage_Fan", "delayed_echo#1"))
        participants = _participants_by_key(evidence)
        self.assertEqual("succeeded", participants["tool:delayed_echo#1"]["terminal_status"])
        slow = participants["tool:delayed_echo#0"]
        self.assertEqual("abandoned", slow["terminal_status"])
        self.assertTrue(slow["post_join"])
        # Bounded-drain evidence keeps the excluded participant attributable.
        self.assertEqual("succeeded", _drain_outcome(evidence, "tool:delayed_echo#0"))

    def test_t3_04_partial_none_complete_is_explicit_empty_outcome(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("SLOW1", 1.5), ("SLOW2", 1.5)],
                            qualifier=QUAL_PARTIAL)
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        # Explicit attributable partial/empty outcome (D3 §7): the stage
        # completes with the partial warning; nothing is silently dropped.
        self.assertEqual("terminated", payload["status"])
        self.assertEqual(PARTIAL_WARNING, _error_code(payload))

        evidence = _executor_evidence(payload)[0]
        self.assertEqual("partial", evidence["timeout_mode"])
        self.assertEqual({"timeout_partial": True}, evidence["decision"]["metadata"])
        self.assertEqual([], evidence["merge_order"])
        self.assertEqual([], sorted(_base_stage_outputs(payload, "stage_Fan")))
        participants = _participants_by_key(evidence)
        self.assertEqual(
            {"abandoned", "abandoned"},
            {p["terminal_status"] for p in participants.values()},
        )
        for key in ("tool:delayed_echo#0", "tool:delayed_echo#1"):
            self.assertTrue(participants[key]["post_join"])
            self.assertEqual("succeeded", _drain_outcome(evidence, key))

    def test_t3_08_partial_late_participant_excluded_from_aggregation(self) -> None:
        """T3-08: a participant completing after the partial deadline is
        recorded through drain evidence but can never enter the join."""
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 1.5), ("FAST", 0.2)],
                            qualifier=QUAL_PARTIAL)
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])

        evidence = _executor_evidence(payload)[0]
        # The late result is excluded from aggregation: only the FAST row is
        # user-visible, and the SLOW row appears solely as post-join drain
        # evidence with its outcome recorded.
        self.assertEqual(
            ["delayed_echo#1"], sorted(_base_stage_outputs(payload, "stage_Fan"))
        )
        self.assertEqual(["tool:delayed_echo#1"], evidence["merge_order"])
        slow = _participants_by_key(evidence)["tool:delayed_echo#0"]
        self.assertEqual("abandoned", slow["terminal_status"])
        self.assertTrue(slow["post_join"])
        self.assertEqual("succeeded", _drain_outcome(evidence, "tool:delayed_echo#0"))

    def test_t3_12_repeated_partial_execution_stable(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 1.5), ("FAST", 0.2)],
                            qualifier=QUAL_PARTIAL)
            + "  stage End {}\n"
        )
        fingerprints = []
        for _ in range(2):
            payload = _authorised_child({"source": source})
            self.assertFalse(payload["raised"], payload.get("exception"))
            self.assertEqual("terminated", payload["status"])
            self.assertEqual(PARTIAL_WARNING, _error_code(payload))
            fingerprints.append(_canonical_evidence(_executor_evidence(payload)[0]))
        self.assertEqual(fingerprints[0], fingerprints[1])

    def test_t3_13_level_i_scope_deadline_carriage(self) -> None:
        """T3-13: the authored Level-I scope deadline survives source to
        runtime evidence with the participant deadline unused."""
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 1.5), ("FAST", 0.2)],
                            qualifier=QUAL_PARTIAL)
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        evidence = _executor_evidence(payload)[0]
        self.assertEqual("partial", evidence["timeout_mode"])
        self.assertEqual(0.5, evidence["scope_deadline_s"])
        self.assertIsNone(evidence["participant_deadline_s"])


class TestT3FreezeMode(unittest.TestCase):
    """T3-05..T3-07: ``freeze`` scope-deadline consumption — explicit
    timeout failure; late results can never convert the failure."""

    def test_t3_05_freeze_all_complete_before_deadline(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("A", 0.2), ("B", 0.25), ("C", 0.3)],
                            qualifier=QUAL_FREEZE)
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])
        self.assertIsNone(_error_code(payload))

        evidence = _executor_evidence(payload)[0]
        self.assertEqual("freeze", evidence["timeout_mode"])
        self.assertEqual(0.5, evidence["scope_deadline_s"])
        self.assertEqual("complete", evidence["decision"]["kind"])
        self.assertEqual("success", evidence["decision"]["stage_status"])
        self.assertEqual(
            ["succeeded"] * 3,
            [p["terminal_status"] for p in evidence["participants"]],
        )

    def test_t3_06_freeze_deadline_expiry_fails_explicitly(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 1.5), ("FAST", 0.2)],
                            qualifier=QUAL_FREEZE)
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("error", payload["status"])
        self.assertEqual(FREEZE_ERROR, _error_code(payload))

        evidence = _executor_evidence(payload)[0]
        self.assertEqual("freeze", evidence["timeout_mode"])
        self.assertEqual(0.5, evidence["scope_deadline_s"])
        self.assertEqual("fail", evidence["decision"]["kind"])
        self.assertEqual("error", evidence["decision"]["stage_status"])
        self.assertEqual("timeout_freeze", evidence["decision"]["cause"])
        # The already-succeeded participant still merges under the ALL
        # strategy; the unfinished participant is excluded.
        self.assertEqual(["tool:delayed_echo#1"], evidence["merge_order"])
        self.assertEqual("FAST", _row_output_text(payload, "stage_Fan", "delayed_echo#1"))
        participants = _participants_by_key(evidence)
        self.assertEqual("succeeded", participants["tool:delayed_echo#1"]["terminal_status"])
        slow = participants["tool:delayed_echo#0"]
        self.assertEqual("abandoned", slow["terminal_status"])
        self.assertTrue(slow["post_join"])
        self.assertEqual("succeeded", _drain_outcome(evidence, "tool:delayed_echo#0"))

    def test_t3_07_freeze_late_participant_cannot_convert_failure(self) -> None:
        """T3-07: the SLOW participant finishes during bounded drain after the
        freeze failure; its late result is post-join evidence only — the stage
        stays failed and no late output can enter the join."""
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 1.5), ("FAST", 0.2)],
                            qualifier=QUAL_FREEZE)
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("error", payload["status"])
        self.assertEqual(FREEZE_ERROR, _error_code(payload))

        # The late result is excluded: only the pre-decision FAST row is
        # user-visible; the SLOW row appears solely as drain evidence.
        self.assertEqual(
            ["delayed_echo#1"], sorted(_base_stage_outputs(payload, "stage_Fan"))
        )
        evidence = _executor_evidence(payload)[0]
        self.assertEqual("fail", evidence["decision"]["kind"])
        slow = _participants_by_key(evidence)["tool:delayed_echo#0"]
        self.assertEqual("abandoned", slow["terminal_status"])
        self.assertTrue(slow["post_join"])
        self.assertEqual("succeeded", _drain_outcome(evidence, "tool:delayed_echo#0"))


class TestT3GovernanceAndCanonicalChain(unittest.TestCase):
    """T3-11 (governance refusal under a scope-timeout mode) and T3-15
    (canonical Chord-to-Chorais chain evidence for a timeout mode)."""

    def test_t3_11_governance_refusal_preserved_under_partial_timeout(self) -> None:
        source = composition(
            _parallel_block("Fan", "End",
                            [("DENIED", 0.3), ("PERMITTED-GREET", 0.0)],
                            qualifier=QUAL_PARTIAL)
            + "  stage End {}\n",
            governance=_governance_deny_delayed_echo(),
        )
        source = source.replace(
            decho("PERMITTED-GREET", 0.0),
            f'tool greet(value: "Calum", provider_id: "{PROBE_IDENTITY}")',
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("error", payload["status"])
        self.assertEqual("runtime.policy.tool_disallowed", _error_code(payload))

        evidence = _executor_evidence(payload)[0]
        self.assertEqual("partial", evidence["timeout_mode"])
        participants = _participants_by_key(evidence)
        denied = participants["tool:delayed_echo#0"]
        self.assertEqual("refused", denied["terminal_status"])
        self.assertIn("runtime.policy.tool_disallowed", denied["attribution_codes"])
        permitted = participants["tool:greet#1"]
        self.assertEqual("succeeded", permitted["terminal_status"])

        # Exactly one subprocess started (the permitted greet); the denied
        # delayed_echo row never reached the shell boundary (refusal before
        # subprocess invocation, preserved under scope-timeout modes).
        starts = _starts(payload)
        self.assertEqual(1, len(starts))
        self.assertEqual("printf", starts[0]["argv"][0])
        self.assertEqual("Hello %s", starts[0]["argv"][1])

    def test_t3_15_canonical_chain_evidence_for_partial_mode(self) -> None:
        source = composition(
            _parallel_block("Fan", "End", [("SLOW", 1.5), ("FAST", 0.2)],
                            qualifier=QUAL_PARTIAL)
            + "  stage End {}\n"
        )
        payload = _authorised_child({"source": source})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual("terminated", payload["status"])
        # The real probe distribution participated and real subprocess
        # execution was observed at the Popen boundary.
        self.assertTrue(payload["plugin_imported"])
        self.assertEqual(2, len(_sleep_starts(payload)))
        # Full evidence chain: strategy, timeout mode, deadlines, per-
        # participant attribution, decision and merge order.
        evidence = _executor_evidence(payload)[0]
        self.assertEqual("all", evidence["join_strategy"])
        self.assertEqual("partial", evidence["timeout_mode"])
        self.assertEqual(0.5, evidence["scope_deadline_s"])
        self.assertIn("decision", evidence)
        self.assertIn("participants", evidence)
        self.assertIn("merge_order", evidence)
        for record in evidence["participants"]:
            self.assertIn("attribution_codes", record)
            self.assertIn("authored_order", record)


# ---------------------------------------------------------------------------
# In-process harness (mirrors test_ws4_wait_semantics_w2.py)
# ---------------------------------------------------------------------------


class _RecordingStageExecutor:
    """Stage executor fake recording call order with scripted results."""

    def __init__(self, results_by_stage: dict[str, list] | None = None) -> None:
        self.results_by_stage = {
            key: list(value) for key, value in (results_by_stage or {}).items()
        }
        self.calls: list[str] = []

    def execute(self, context, plan, state, stage_id):
        self.calls.append(stage_id)
        state.stage_counter += 1
        queue = self.results_by_stage.get(stage_id)
        if queue:
            return queue.pop(0)
        return type(
            "StageResult",
            (),
            {
                "status": "success",
                "outputs": {"stage": stage_id},
                "events": [],
                "errors": [],
            },
        )()


class _SleepingStageExecutor:
    """Executor that delays one stage to exercise participant deadlines."""

    def __init__(self, slow_stage: str, delay_s: float) -> None:
        self.slow_stage = slow_stage
        self.delay_s = delay_s
        self.calls: list[str] = []

    def execute(self, context, plan, state, stage_id):
        self.calls.append(stage_id)
        if stage_id == self.slow_stage:
            import time

            time.sleep(self.delay_s)
        state.stage_counter += 1
        return type(
            "StageResult",
            (),
            {
                "status": "success",
                "outputs": {"stage": stage_id},
                "events": [],
                "errors": [],
            },
        )()


class _RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"value": True}


class TestT3LevelSTimeoutBehaviour(unittest.TestCase):
    """T3-09, T3-10, T3-14: Level-S coordination scope timeout consumption.

    In-process because Level-S timeout authoring cannot be expressed in Chord
    today (ScenaWaitQualifier/ScenaAggregateQualifier carry no TimeoutClause —
    recorded language gap, D11/D12); timeouts are injected via the join-stage
    payload exactly as the runtime would receive them once materialised.
    """

    def _context(self):
        from chorais.runtime.runtime_classes import (
            CapabilityProfile,
            PersonaRuntimeContext,
            RuntimeClock,
        )

        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-ws4-timeout-t3",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=(), providers=("openai",), memory_scopes=()),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-ws4-timeout-t3",
            governance_metadata={"max_stages_executed": 50},
        )

    def _runtime_steps(self, plan):
        from chorais.runtime.runtime_classes import (
            RuntimeGovernanceMetadata,
            build_runtime_steps_from_plan,
        )

        return build_runtime_steps_from_plan(
            plan=plan,
            governance=RuntimeGovernanceMetadata(
                governanceId="gov-default",
                governance_schema_version="chorais-governance:1.0.0",
                namespace="tests.ws4.timeout_modes",
                policySet="gov-default",
            ),
            persona_id="Persona@Test",
            cluster_id="Cluster@Test",
        )

    @staticmethod
    def _marker(stage_id: str):
        from chorais.runtime.runtime_classes import ExecutableStage

        return ExecutableStage(
            stage_id=stage_id, stage_kind="prompt", payload={"execution_parallel": True}
        )

    @staticmethod
    def _join(stage_id: str, wait_for: tuple[str, ...], **extra: Any):
        from chorais.runtime.runtime_classes import ExecutableStage

        payload: dict[str, Any] = {"aggregate_mode": True, "wait_for": list(wait_for)}
        payload.update(extra)
        return ExecutableStage(stage_id=stage_id, stage_kind="prompt", payload=payload)

    def _plan(self, stages: tuple, stage_policies: dict | None = None):
        from chorais.runtime.executable_plan import ExecutableTransition, PredicateIR
        from chorais.runtime.runtime_classes import ExecutablePlan

        ids = [stage.stage_id for stage in stages]
        graph = {}
        for index, stage_id in enumerate(ids):
            if index + 1 < len(ids):
                graph[stage_id] = (
                    ExecutableTransition(
                        transition_id=f"{stage_id}:{ids[index + 1]}:0",
                        from_stage_id=stage_id,
                        to_stage_id=ids[index + 1],
                        predicate_ir=PredicateIR(kind="always"),
                        priority=0,
                    ),
                )
            else:
                graph[stage_id] = ()
        return ExecutablePlan(
            entry_stage_id=ids[0],
            stages_by_id={stage.stage_id: stage for stage in stages},
            transition_graph=graph,
            stage_policies=dict(stage_policies or {}),
            tool_policies={},
        )

    def _run(self, plan, executor):
        from chorais.runtime.runtime_classes import RuntimeState
        from chorais.runtime.runtime_loop import DefaultRuntimeLoop
        from chorais.runtime.transition_router import DefaultTransitionRouter

        state = RuntimeState(current_stage_id=plan.entry_stage_id)
        loop = DefaultRuntimeLoop(
            stage_executor=executor,
            transition_router=DefaultTransitionRouter(
                predicate_evaluator=_RecordingPredicateEvaluator()
            ),
        )
        result = loop.run(
            context=self._context(),
            plan=plan,
            state=state,
            runtime_steps=self._runtime_steps(plan),
        )
        return result, state

    @staticmethod
    def _error(result, code: str) -> dict | None:
        for error in result.canonical_errors:
            if error["code"] == code:
                return error
        return None

    @staticmethod
    def _join_flush(result, stage_id: str) -> dict:
        event = next(
            event
            for event in result.trace
            if event["event_kind"] == "stage_execution_end"
            and event["metadata"].get("stage_id") == stage_id
        )
        return event["metadata"]["join_flush"]

    # -- T3-09: host-limit precedence -----------------------------------------

    def test_t3_09_host_stage_policy_clamps_authored_scope_deadline(self) -> None:
        """T3-09: a tighter host StagePolicy clamps the authored partial
        deadline (0.1s authored -> 0.05s effective) and the partial outcome
        completes the stage with the warning riding in canonical_errors."""
        from chorais.runtime.executable_plan import StagePolicy

        executor = _SleepingStageExecutor("A", 0.2)
        plan = self._plan(
            (self._marker("A"), self._join("J", ("A",), timeout_ms=100,
                                           timeout_mode="partial")),
            stage_policies={
                # In-process stage ids are exactly the authored id ("J"); the
                # "stage_" prefix appears only in scena-materialised fixtures.
                "J": StagePolicy(stage_id="J", timeout_ms=50),
            },
        )

        result, _ = self._run(plan, executor)

        # Normal loop termination after a successful join (no explicit goto:
        # the router terminates normally after the final stage, "terminated").
        self.assertEqual("terminated", result.status)
        warning = self._error(result, PARTIAL_WARNING)
        self.assertIsNotNone(warning)
        flush = self._join_flush(result, "J")
        self.assertEqual("partial", flush["timeout_mode"])
        # Host ceiling enforced: the authored 100ms scope deadline was
        # clamped to the tighter 50ms host policy, never loosened (D3 §7).
        self.assertEqual(0.05, flush["scope_deadline_s"])
        self.assertEqual({"timeout_partial": True}, flush["decision"]["metadata"])
        participants = {p["key"]: p for p in flush["participants"]}
        slow = participants["stage:A"]
        self.assertEqual("abandoned", slow["terminal_status"])
        self.assertTrue(slow["post_join"])
        self.assertEqual(
            "succeeded",
            ((flush.get("drain") or {}).get("stage:A") or {}).get("abandoned_outcome"),
        )
        # The join stage's body executed after the successful partial join.
        self.assertEqual(["A", "J"], executor.calls)

    # -- T3-10: invalid mode loud refusal -------------------------------------

    def test_t3_10_invalid_timeout_mode_refused_before_dispatch(self) -> None:
        executor = _RecordingStageExecutor()
        plan = self._plan(
            (self._marker("A"), self._join("J", ("A",), timeout_ms=100,
                                           timeout_mode="obliterate")),
        )

        result, _ = self._run(plan, executor)

        self.assertEqual("error", result.status)
        error = self._error(result, "runtime.join.invalid_timeout_mode")
        self.assertIsNotNone(error)
        self.assertEqual(error["metadata"]["stage_id"], "J")
        self.assertEqual(error["metadata"]["timeout_mode"], "obliterate")
        # Refusal before dispatch: no participant work and no join body ran.
        self.assertEqual([], executor.calls)

    # -- T3-14: Level-S scope timeout behaviour --------------------------------

    def test_t3_14a_level_s_partial_expiry_completes_with_warning(self) -> None:
        executor = _SleepingStageExecutor("A", 0.2)
        plan = self._plan(
            (self._marker("A"), self._join("J", ("A",), timeout_ms=100,
                                           timeout_mode="partial")),
        )

        result, _ = self._run(plan, executor)

        self.assertEqual("terminated", result.status)
        self.assertIsNotNone(self._error(result, PARTIAL_WARNING))
        flush = self._join_flush(result, "J")
        self.assertEqual("partial", flush["timeout_mode"])
        self.assertEqual(0.1, flush["scope_deadline_s"])
        self.assertEqual({"timeout_partial": True}, flush["decision"]["metadata"])
        self.assertEqual([], flush["merge_order"])
        participants = {p["key"]: p for p in flush["participants"]}
        self.assertEqual("abandoned", participants["stage:A"]["terminal_status"])
        self.assertEqual(["A", "J"], executor.calls)

    def test_t3_14b_level_s_freeze_expiry_fails_before_body(self) -> None:
        executor = _SleepingStageExecutor("A", 0.2)
        plan = self._plan(
            (self._marker("A"), self._join("J", ("A",), timeout_ms=100,
                                           timeout_mode="freeze")),
        )

        result, _ = self._run(plan, executor)

        self.assertEqual("error", result.status)
        freeze_error = self._error(result, FREEZE_ERROR)
        self.assertIsNotNone(freeze_error)
        flush = self._join_flush(result, "J")
        self.assertEqual("freeze", flush["timeout_mode"])
        self.assertEqual(0.1, flush["scope_deadline_s"])
        self.assertEqual("fail", flush["decision"]["kind"])
        self.assertEqual("timeout_freeze", flush["decision"]["cause"])
        self.assertEqual([], flush["merge_order"])
        participants = {p["key"]: p for p in flush["participants"]}
        self.assertEqual("abandoned", participants["stage:A"]["terminal_status"])
        # The participant was dispatched; the join stage's body never executed
        # (a failed flush substitutes the precomputed error result, D2 §3).
        self.assertEqual(["A"], executor.calls)

    def test_t3_14c_level_s_partial_all_complete_plain_success(self) -> None:
        executor = _RecordingStageExecutor()
        plan = self._plan(
            (self._marker("A"), self._join("J", ("A",), timeout_ms=100,
                                           timeout_mode="partial")),
        )

        result, _ = self._run(plan, executor)

        self.assertEqual("terminated", result.status)
        self.assertIsNone(self._error(result, PARTIAL_WARNING))
        flush = self._join_flush(result, "J")
        self.assertEqual("partial", flush["timeout_mode"])
        # The strategy-terminal named decision fired before the deadline: a
        # plain complete decision without partial metadata.
        self.assertEqual("complete", flush["decision"]["kind"])
        self.assertFalse(flush["decision"].get("metadata"))
        self.assertEqual(["stage:A"], flush["merge_order"])
        self.assertEqual(["A", "J"], executor.calls)


# ---------------------------------------------------------------------------
# Child payload helper used by the Level-I assertions above
# ---------------------------------------------------------------------------

def _base_stage_outputs(payload: dict, stage_id: str) -> dict:
    return payload["outputs"].get(stage_id) or {}


if __name__ == "__main__":
    unittest.main()
