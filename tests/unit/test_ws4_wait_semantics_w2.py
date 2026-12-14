"""WS-4 RC-WS4-2 wait-semantics conformance: W2-01..W2-12 (Addendum WS4-B).

Authority basis:
    AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
    ADDENDUM WS4-B (RC-WS4-2: zero-deferral wait semantic integrity)

Every authored ``> wait`` join locus must be evaluated against the actual
coordination scope. A wait never silently succeeds merely because the
deferred-participant buffer is empty; success is permitted only where every
named dependency was previously executed and its completion evidence remains
available through an authorised record (accumulated stage outputs, join-flush
outputs, or this run's ``stage_execution_end`` success trace). Unsatisfied
waits fail explicitly with ``runtime.join.wait_without_participants``.

Test families:

    Child-process tests (canonical ``run_chord_source`` pathway with the real
    ``chorais-probe`` wheel installed, mirroring
    ``test_ws4_probe_conformance.py``): W2-01..W2-06, W2-09..W2-12.

    In-process tests (``DefaultRuntimeLoop`` with a recording executor,
    mirroring ``test_ws4_runtime_loop_parallel.py``): W2-07 (required
    participant refused) and W2-08 (required participant timed out). These are
    in-process because the Level-S marker bodies in the child harness are
    goto-only; a tool row inside ``> parallel {}`` makes the stage Level-I
    rather than a deferred marker.

Fixture-design constraint (entry-stage selection): the executable plan's
entry stage is the declared ``entry_stage``, else the unique graph root, else
the lexicographic minimum among multiple roots
(``chorais/runtime/executable_plan.py::ExecutablePlanBuilder._resolve_entry_stage``).
Every fixture below therefore names its intended entry stage so it is either
the unique graph root or the lexicographic minimum among roots (e.g. the
entry stage is named ``A``/``Alpha``/``Fan`` so ``stage_A`` < ``stage_B``).
Stage names in fixture bodies are chosen deliberately; reordering them can
silently change which stage executes first.

Diagnostic surface pinned by the RC-WS4-2 correction
(``chorais/runtime/runtime_loop.py::_validate_empty_scope_wait``):

    - error code ``runtime.join.wait_without_participants`` with metadata
      ``stage_id``, ``required_wait_targets``,
      ``available_deferred_participants``, ``completion_evidence``,
      ``unresolved_targets``, ``reason``.
    - wait-error join-flush evidence keys: ``coordination_scope``
      (``empty_deferral_buffer``), ``deferred_participants``,
      ``required_wait_targets``, ``stage_id``, ``completion_evidence``.
    - wait-success join-flush evidence additionally carries
      ``wait_scope_resolution`` (``completed_dependencies_evidenced``).

Known residual (recorded, deliberately unchanged — RC-WS4-2 scope is
wait-scoped only): an ``> aggregate`` locus reached with an empty deferral
buffer still proceeds without wait validation. See CD1 report observation.
"""

from __future__ import annotations

import unittest
from typing import Any

from tests.unit import test_ws4_probe_conformance as base
from tests.unit.test_ws4_probe_conformance import (
    PROBE_IDENTITY,
    POLICY_RECORD,
    _authorised_child,
    _error_code,
    _governance_deny_delayed_echo,
    _loop_flushes,
    _marker_stage,
    _parallel_block,
    _seq_tool_stage,
    _starts,
    composition,
    decho,
    run_chord_child,
)

# Shared module fixtures: build/install the real probe wheel exactly as the
# conformance module does so child tests execute the canonical runtime.
setUpModule = base.setUpModule
tearDownModule = base.tearDownModule

WAIT_CODE = "runtime.join.wait_without_participants"


# ---------------------------------------------------------------------------
# Child-process payload helpers
# ---------------------------------------------------------------------------

def _flush_for(payload: dict, stage_id: str) -> dict | None:
    """Join-flush evidence emitted at the loop locus for one stage."""
    for flush in _loop_flushes(payload):
        if flush.get("stage_id") == stage_id:
            return flush
    return None


def _last_error(payload: dict) -> dict | None:
    return payload.get("last_error")


def _wait_failure_fingerprint(payload: dict) -> dict:
    """Volatile-free diagnostic fingerprint for repeated-execution comparison.

    Latency values, invocation identifiers and wall-clock fields are excluded;
    only the stable semantic decision surface is compared (W2-10).
    """
    error = _last_error(payload) or {}
    metadata = dict(error.get("metadata") or {})
    return {
        "code": error.get("code"),
        "stage_id": metadata.get("stage_id"),
        "required_wait_targets": metadata.get("required_wait_targets"),
        "available_deferred_participants": metadata.get(
            "available_deferred_participants"
        ),
        "completion_evidence": metadata.get("completion_evidence"),
        "unresolved_targets": metadata.get("unresolved_targets"),
        "reason": metadata.get("reason"),
    }


# ---------------------------------------------------------------------------
# Chord fixtures (entry-stage rule respected — see module docstring)
# ---------------------------------------------------------------------------

def _w2_01_source() -> str:
    """Valid ``> wait B`` with B deferred: markers A, B buffer; Join waits."""
    return composition(
        _marker_stage("A", "B")
        + _marker_stage("B", "Join")
        + "  stage Join > wait stage_B {\n    goto End\n  }\n\n"
        + "  stage End {}\n"
    )


def _w2_02_source() -> str:
    """Valid multi-name wait: both named participants honoured."""
    return composition(
        _marker_stage("A", "B")
        + _marker_stage("B", "Join")
        + "  stage Join > wait stage_A, stage_B {\n    goto End\n  }\n\n"
        + "  stage End {}\n"
    )


def _w2_03_source() -> str:
    """``> wait B`` with no deferred B (B in plan, never executed).

    Marker A flushes at Mid, so the deferral buffer is empty by the time the
    wait locus is reached; B is declared in-plan but never executed and holds
    no completion evidence -> explicit failure.
    """
    return composition(
        _marker_stage("A", "Mid")
        + "  stage Mid {\n    goto Join\n  }\n\n"
        + "  stage Join > wait stage_B {\n    goto End\n  }\n\n"
        + "  stage B {\n    goto End\n  }\n\n"
        + "  stage End {}\n"
    )


def _w2_04_source() -> str:
    """Pure empty coordination scope: no Level-S markers exist at all.

    Alpha -> Join > wait stage_B with B declared but never deferred and never
    executed. The wait must not silently succeed (WS4-B §3 mandatory rule).
    """
    return composition(
        "  stage Alpha {\n    goto Join\n  }\n\n"
        + "  stage Join > wait stage_B {\n    goto End\n  }\n\n"
        + "  stage B {\n    goto End\n  }\n\n"
        + "  stage End {}\n"
    )


def _w2_05a_source() -> str:
    """Wait over a previously completed tool stage (outputs evidence).

    Alpha executes a real probe ``delayed_echo`` and accumulates outputs under
    its bare plan-stage key; the wait then resolves through
    ``accumulated_stage_outputs`` completion evidence.
    """
    return composition(
        "  stage Alpha : tool {\n"
        f"    {decho('W2-05A', 0.0)}\n"
        "    goto Join\n"
        "  }\n\n"
        + "  stage Join > wait stage_Alpha {\n    goto End\n  }\n\n"
        + "  stage End {}\n"
    )


def _w2_05b_source() -> str:
    """Wait over a previously completed plain stage (trace evidence).

    Alpha produces no outputs, so the wait resolves through this run's own
    ``stage_execution_end`` success trace instead of accumulated outputs.
    """
    return composition(
        "  stage Alpha {\n    goto Join\n  }\n\n"
        + "  stage Join > wait stage_Alpha {\n    goto End\n  }\n\n"
        + "  stage End {}\n"
    )


def _w2_06_source() -> str:
    """Wait over an unknown participant (not declared anywhere)."""
    return composition(
        "  stage Alpha {\n    goto Join\n  }\n\n"
        + "  stage Join > wait stage_Nowhere {\n    goto End\n  }\n\n"
        + "  stage End {}\n"
    )


def _w2_09_source() -> str:
    """No ``> wait`` authored: plain sequential behaviour is unchanged."""
    return composition(
        _seq_tool_stage("Alpha", "Beta", "SEQ-A", 0.0)
        + _seq_tool_stage("Beta", "End", "SEQ-B", 0.0)
        + "  stage End {}\n"
    )


def _w2_11_source() -> str:
    """Canonical Chord execution: markers + multi-name wait + real tool.

    A and B buffer as deferred Level-S participants; the ordinary tool stage T
    flushes them (all-join) into join-flush outputs; the wait at Join then
    resolves through ``join_flush_outputs`` completion evidence. Exercises the
    full source-to-runtime-to-evidence chain with the real plugin imported.
    """
    return composition(
        _marker_stage("A", "B")
        + _marker_stage("B", "T")
        + "  stage T : tool {\n"
        f"    {decho('W2-11', 0.0)}\n"
        "    goto Join\n"
        "  }\n\n"
        + "  stage Join > wait stage_A, stage_B {\n    goto End\n  }\n\n"
        + "  stage End {}\n"
    )


def _w2_12_source() -> str:
    """Governance refusal during coordination: refused operation never joins.

    The Level-I parallel block Fan is denied by the authored governance block;
    the runtime must refuse at Fan (before dispatch), never reach the Join
    wait locus, and record zero subprocess starts.
    """
    return composition(
        _parallel_block("Fan", "Join", [("DENIED", 0.0)])
        + "  stage Join > wait stage_Fan {\n    goto End\n  }\n\n"
        + "  stage End {}\n",
        governance=_governance_deny_delayed_echo(),
    )


# ---------------------------------------------------------------------------
# Child-process tests (W2-01..W2-06, W2-09..W2-12)
# ---------------------------------------------------------------------------

class TestWs4WaitSemanticsChild(unittest.TestCase):
    """W2 family through the canonical Chord-to-Chorais execution pathway."""

    # -- positive coordination ------------------------------------------------

    def test_w2_01_valid_wait_waits_for_deferred_b(self) -> None:
        payload = _authorised_child({"source": _w2_01_source()})

        self.assertFalse(payload["raised"])
        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["final_stage"], "stage_End")
        self.assertEqual(payload["termination_reason"], "normal_no_transitions")
        self.assertIsNone(payload["last_error"])

        flush = _flush_for(payload, "stage_Join")
        self.assertIsNotNone(flush)
        self.assertEqual(flush["join_strategy"], "named")
        self.assertEqual(flush["deferred_participants"], ["stage_A", "stage_B"])
        self.assertEqual(flush["decision"]["kind"], "complete")
        participants = {
            record["key"]: record["terminal_status"]
            for record in flush["participants"]
        }
        self.assertEqual(participants["stage:stage_B"], "succeeded")

    def test_w2_02_multi_name_wait_honours_both(self) -> None:
        payload = _authorised_child({"source": _w2_02_source()})

        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["final_stage"], "stage_End")
        self.assertIsNone(payload["last_error"])

        flush = _flush_for(payload, "stage_Join")
        self.assertEqual(flush["join_strategy"], "named")
        self.assertEqual(
            flush["merge_order"], ["stage:stage_A", "stage:stage_B"]
        )
        participants = {
            record["key"]: record["terminal_status"]
            for record in flush["participants"]
        }
        self.assertEqual(
            participants,
            {"stage:stage_A": "succeeded", "stage:stage_B": "succeeded"},
        )

    # -- explicit failure (no silent success) ----------------------------------

    def test_w2_03_wait_with_no_deferred_b_fails_explicitly(self) -> None:
        payload = _authorised_child({"source": _w2_03_source()})

        self.assertEqual(payload["status"], "error")
        self.assertEqual(_error_code(payload), WAIT_CODE)
        self.assertEqual(payload["final_stage"], "stage_Join")
        self.assertEqual(payload["termination_reason"], "unhandled_error")

        error = _last_error(payload)
        metadata = error["metadata"]
        self.assertEqual(metadata["stage_id"], "stage_Join")
        self.assertEqual(metadata["required_wait_targets"], ["stage_B"])
        self.assertEqual(metadata["available_deferred_participants"], [])
        self.assertEqual(metadata["unresolved_targets"], ["stage_B"])
        self.assertEqual(
            metadata["completion_evidence"],
            {
                "stage_B": {
                    "in_plan": True,
                    "state": "no_pending_no_completion_evidence",
                    "evidence_record": None,
                }
            },
        )

        flush = _flush_for(payload, "stage_Join")
        self.assertIsNotNone(flush)
        self.assertEqual(flush["coordination_scope"], "empty_deferral_buffer")
        self.assertEqual(flush["deferred_participants"], [])
        self.assertEqual(flush["required_wait_targets"], ["stage_B"])
        self.assertEqual(
            flush["completion_evidence"]["stage_B"]["state"],
            "no_pending_no_completion_evidence",
        )
        # The join stage's body never executes on an unsatisfied wait (D2 §3).
        self.assertNotIn("stage:stage_End", payload["outputs"])

    def test_w2_04_empty_coordination_scope_never_silently_succeeds(self) -> None:
        payload = _authorised_child({"source": _w2_04_source()})

        self.assertEqual(payload["status"], "error")
        self.assertEqual(_error_code(payload), WAIT_CODE)
        self.assertEqual(payload["final_stage"], "stage_Join")

        error = _last_error(payload)
        metadata = error["metadata"]
        self.assertEqual(metadata["available_deferred_participants"], [])
        self.assertEqual(metadata["unresolved_targets"], ["stage_B"])
        self.assertEqual(
            metadata["completion_evidence"]["stage_B"]["state"],
            "no_pending_no_completion_evidence",
        )

        flush = _flush_for(payload, "stage_Join")
        self.assertEqual(flush["coordination_scope"], "empty_deferral_buffer")

    def test_w2_05a_completed_tool_stage_satisfies_wait_via_outputs(self) -> None:
        payload = _authorised_child({"source": _w2_05a_source()})

        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["final_stage"], "stage_End")
        self.assertIsNone(payload["last_error"])
        self.assertTrue(payload["plugin_imported"])

        flush = _flush_for(payload, "stage_Join")
        self.assertEqual(
            flush["wait_scope_resolution"], "completed_dependencies_evidenced"
        )
        evidence = flush["completion_evidence"]["stage_Alpha"]
        self.assertEqual(evidence["state"], "completed_with_evidence")
        self.assertEqual(evidence["in_plan"], True)
        self.assertEqual(evidence["evidence_record"], "accumulated_stage_outputs")

    def test_w2_05b_completed_plain_stage_satisfies_wait_via_trace(self) -> None:
        payload = _authorised_child({"source": _w2_05b_source()})

        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["final_stage"], "stage_End")
        self.assertIsNone(payload["last_error"])

        flush = _flush_for(payload, "stage_Join")
        self.assertEqual(
            flush["wait_scope_resolution"], "completed_dependencies_evidenced"
        )
        evidence = flush["completion_evidence"]["stage_Alpha"]
        self.assertEqual(evidence["state"], "completed_with_evidence")
        self.assertEqual(evidence["in_plan"], True)
        self.assertEqual(evidence["evidence_record"], "stage_execution_trace")

    def test_w2_06_unknown_participant_fails_explicitly(self) -> None:
        payload = _authorised_child({"source": _w2_06_source()})

        self.assertEqual(payload["status"], "error")
        self.assertEqual(_error_code(payload), WAIT_CODE)
        self.assertEqual(payload["final_stage"], "stage_Join")

        metadata = _last_error(payload)["metadata"]
        self.assertEqual(metadata["unresolved_targets"], ["stage_Nowhere"])
        self.assertEqual(
            metadata["completion_evidence"],
            {
                "stage_Nowhere": {
                    "in_plan": False,
                    "state": "unknown_participant",
                    "evidence_record": None,
                }
            },
        )

        flush = _flush_for(payload, "stage_Join")
        self.assertEqual(
            flush["completion_evidence"]["stage_Nowhere"]["state"],
            "unknown_participant",
        )

    # -- preservation of existing behaviour ------------------------------------

    def test_w2_09_no_wait_authored_keeps_sequential_behaviour(self) -> None:
        payload = _authorised_child({"source": _w2_09_source()})

        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["final_stage"], "stage_End")
        self.assertIsNone(payload["last_error"])
        # The wait-validation path never fires when no wait is authored.
        self.assertEqual(_loop_flushes(payload), [])
        self.assertEqual(payload["join_evidence"], [])

    # -- determinism and governance --------------------------------------------

    def test_w2_10_repeated_execution_is_deterministic(self) -> None:
        first = _authorised_child({"source": _w2_03_source()})
        second = _authorised_child({"source": _w2_03_source()})

        self.assertEqual(
            _wait_failure_fingerprint(first), _wait_failure_fingerprint(second)
        )
        self.assertEqual(_error_code(first), WAIT_CODE)
        self.assertEqual(_error_code(second), WAIT_CODE)

    def test_w2_11_canonical_chord_execution_realises_wait_semantics(self) -> None:
        payload = _authorised_child({"source": _w2_11_source()})

        self.assertEqual(payload["status"], "terminated")
        self.assertEqual(payload["final_stage"], "stage_End")
        self.assertIsNone(payload["last_error"])
        # Real independently installed plugin distribution participates.
        self.assertTrue(payload["plugin_imported"])

        # The ordinary tool stage flushed both deferred markers; the wait at
        # Join resolved through join-flush completion evidence.
        flush = _flush_for(payload, "stage_Join")
        self.assertEqual(
            flush["wait_scope_resolution"], "completed_dependencies_evidenced"
        )
        for name in ("stage_A", "stage_B"):
            evidence = flush["completion_evidence"][name]
            self.assertEqual(evidence["state"], "completed_with_evidence")
            self.assertEqual(evidence["evidence_record"], "join_flush_outputs")

    def test_w2_12_governance_refusal_preserved_under_coordination(self) -> None:
        payload = _authorised_child({"source": _w2_12_source()})

        self.assertEqual(payload["status"], "error")
        self.assertEqual(_error_code(payload), "runtime.policy.tool_disallowed")
        self.assertEqual(payload["final_stage"], "stage_Fan")
        self.assertEqual(payload["termination_reason"], "unhandled_error")
        # Refused operation never executes: zero subprocess starts.
        self.assertEqual(_starts(payload), [])
        # The Join wait locus is never reached; no wait bypass occurred.
        self.assertIsNone(_flush_for(payload, "stage_Join"))


# ---------------------------------------------------------------------------
# In-process harness (mirrors test_ws4_runtime_loop_parallel.py)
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


class TestWs4WaitSemanticsInProcess(unittest.TestCase):
    """W2-07/W2-08: required-participant failure and timeout propagation.

    In-process because child-process Level-S marker bodies are goto-only;
    scripting a refused/timed-out deferred participant requires a recording
    executor at the loop boundary (mirrors
    ``test_ws4_runtime_loop_parallel.py::TestRuntimeLoopLevelSParallel``).
    """

    def _context(self):
        from chorais.runtime.runtime_classes import (
            CapabilityProfile,
            PersonaRuntimeContext,
            RuntimeClock,
        )

        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-ws4-wait-w2",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(tools=(), providers=("openai",), memory_scopes=()),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-ws4-wait-w2",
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
                namespace="tests.ws4.wait_semantics",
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

    def _plan(self, stages: tuple):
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
            stage_policies={},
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
    def _codes(result) -> list[str]:
        return [error["code"] for error in result.canonical_errors]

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

    # -- W2-07 -----------------------------------------------------------------

    def test_w2_07_required_participant_refused_is_attributable(self) -> None:
        from chorais.runtime.runtime_classes import StageResult, canonical_error

        executor = _RecordingStageExecutor(
            results_by_stage={
                "A": [
                    StageResult(
                        status="error",
                        outputs={},
                        events=[],
                        errors=[
                            canonical_error(
                                origin="stage_executor",
                                code="runtime.policy.tool_denied",
                                message="participant refused",
                                metadata={"stage_id": "A"},
                            )
                        ],
                    )
                ]
            }
        )
        plan = self._plan((self._marker("A"), self._join("J", ("A",))))

        result, _ = self._run(plan, executor)

        self.assertEqual(result.status, "error")
        required_error = self._error(result, "runtime.join.required_participant_failed")
        self.assertIsNotNone(required_error)
        self.assertEqual(required_error["metadata"]["required_participant"], "stage:A")
        self.assertEqual(required_error["metadata"]["required_status"], "refused")
        flush = self._join_flush(result, "J")
        participants = {
            record["key"]: record["terminal_status"] for record in flush["participants"]
        }
        self.assertEqual(participants, {"stage:A": "refused"})
        # The join stage's body never executes: the refused participant failed
        # the required-wait join before the body ran (D2 §3).
        self.assertEqual(executor.calls, ["A"])

    # -- W2-08 -----------------------------------------------------------------

    def test_w2_08_required_participant_timeout_propagates(self) -> None:
        executor = _SleepingStageExecutor("A", 0.5)
        plan = self._plan(
            (self._marker("A"), self._join("J", ("A",), timeout_ms=100))
        )

        result, _ = self._run(plan, executor)

        self.assertEqual(result.status, "error")
        timeout_error = self._error(result, "runtime.join.participant_timeout")
        self.assertIsNotNone(timeout_error)
        required_error = self._error(result, "runtime.join.required_participant_failed")
        self.assertIsNotNone(required_error)
        self.assertEqual(required_error["metadata"]["required_participant"], "stage:A")
        self.assertEqual(required_error["metadata"]["required_status"], "timeout")
        flush = self._join_flush(result, "J")
        participants = {
            record["key"]: record["terminal_status"] for record in flush["participants"]
        }
        self.assertEqual(participants, {"stage:A": "timeout"})
        self.assertEqual(executor.calls, ["A"])


__all__ = [
    "PROBE_IDENTITY",
    "POLICY_RECORD",
    "WAIT_CODE",
    "TestWs4WaitSemanticsChild",
    "TestWs4WaitSemanticsInProcess",
]
