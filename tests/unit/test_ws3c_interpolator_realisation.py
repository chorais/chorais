"""WS3-C conformance tests: interpolator consumption and typed transformation.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01.

Covers the INT-01..16 acceptance matrix (commission §8) and the negative-path
integrity contract (§9): an authored ``${reference | filter(args)}`` marker
parses into (reference path, ordered filter chain), the path resolves through
the unchanged WS3-A contract, and the chain applies via FilterRegistry
builtins in authored left-to-right order — or the failure is loud,
attributable and precedes the dependent operation. The legacy colon form
consumes its format segment(s) as a filter chain (opening record §3.3),
deliberately superseding the WS3-A ``binding.reference.filter_deferred``
guard. End-to-end consumption is proven separately via System Probe
(test_ws3c_system_probe_sp_c.py is embedded below as the SP-C suite).

No grammar, parser, Chord AST or EffectiveIR change is exercised here: the
pipe form is the accepted builder contract.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from typing import Mapping

from chorais.runtime.executable_plan import ToolPolicy
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    ExecutableStage,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
)
from chorais.runtime.stage_executor import DefaultStageExecutor, WS3B_JOIN_RESULTS_KEY


# ---------------------------------------------------------------------------
# Recording harness (mirrors the accepted WS3-A/WS3-B test harness)
# ---------------------------------------------------------------------------


class RecordingToolInvoker:
    def __init__(self, responses: dict[str, ToolInvocationResult] | None = None) -> None:
        self.responses = responses or {}
        self.requests = []

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)
        tool_policy = request.policies.get("tool") if isinstance(request.policies, Mapping) else {}
        if isinstance(tool_policy, Mapping) and tool_policy.get("allowed") is False:
            return ToolInvocationResult(
                tool_id=request.tool_id,
                status="error",
                payload={},
                error={"code": "runtime.policy.tool_disallowed", "message": "tool disallowed", "origin": "tool_invoker"},
            )
        return self.responses.get(
            request.tool_id,
            ToolInvocationResult(tool_id=request.tool_id, status="success", payload={"tool_id": request.tool_id}),
        )


class RecordingMemoryAdapter:
    def read(self, scope, query, context):
        return {"scope": scope}

    def write(self, scope, key, value, context):
        return {"scope": scope, "key": key}

    def search(self, scope, query, context):
        return {"scope": scope}


class RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"decision": "default-branch"}


def _ok(tool_id: str, payload: dict) -> ToolInvocationResult:
    return ToolInvocationResult(tool_id=tool_id, status="success", payload=payload)


# ---------------------------------------------------------------------------
# INT-01..16 executor-level conformance
# ---------------------------------------------------------------------------


class WS3CInterpolatorRealisationTest(unittest.TestCase):
    """Runtime consumption of authored transformation chains."""

    # ── harness ───────────────────────────────────────────────────────────

    def _context(
        self,
        *,
        governance_metadata: dict | None = None,
        initial_payload: dict | None = None,
    ) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(
                tools=(),
                providers=("openai",),
                memory_scopes=("notes",),
            ),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            initial_payload=initial_payload if initial_payload is not None else {
                "user": {"name": "Dave"},
                "topic": "music",
                "count": 5,
                "data": {"k": [1, 2]},
                "items": ["a", "b", "c"],
                "padded": "  calum  ",
            },
            governance_metadata=governance_metadata or {},
            provider_bindings={},
        )

    def _tool_stage(self, arguments: dict, stage_id: str = "tool-1") -> ExecutableStage:
        payload: dict = {
            "tool_ids": ["echo"],
            "provider_id": "openai",
            "invocations": [{"kind": "tool", "target": "echo", "arguments": arguments}],
        }
        return ExecutableStage(stage_id=stage_id, stage_kind="tool", payload=payload)

    def _run(
        self,
        arguments: dict,
        *,
        governance_metadata: dict | None = None,
        initial_payload: dict | None = None,
        state: RuntimeState | None = None,
    ):
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = self._tool_stage(arguments)
        plan = ExecutablePlan(
            entry_stage_id=stage.stage_id,
            stages_by_id={stage.stage_id: stage},
            transition_graph={stage.stage_id: ()},
            stage_policies={},
            tool_policies={"echo": ToolPolicy(tool_id="echo", allowed=True)},
        )
        if state is None:
            state = RuntimeState(current_stage_id=stage.stage_id)
        result = executor.execute(
            self._context(governance_metadata=governance_metadata, initial_payload=initial_payload),
            plan,
            state,
            stage.stage_id,
        )
        return result, invoker

    def _resolved_metadata(self, result) -> dict:
        resolved = [e for e in result.events if e["event_kind"] == "binding_resolved"]
        self.assertEqual(len(resolved), 1)
        return resolved[0]["metadata"]

    # ── INT-01: string transformation ─────────────────────────────────────

    def test_int_01_string_transformation(self) -> None:
        result, invoker = self._run({"name": "${inputs.user.name | upper}"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["name"], "DAVE")

    def test_int_01_string_transformation_with_arguments(self) -> None:
        result, invoker = self._run({"name": "${inputs.user.name | replace(\"a\", \"@\")}"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["name"], "D@ve")

    # ── INT-02: structured input, structure and type preserved ────────────

    def test_int_02_structured_input_typed_carriage(self) -> None:
        result, invoker = self._run({"data": "${inputs.data}"})
        self.assertEqual(result.status, "success")
        # The executor canonicalises mapping/list arguments (mappingproxy +
        # tuples) for deterministic carriage; structure and membership are
        # preserved.
        self.assertEqual(
            json.loads(json.dumps(dict(invoker.requests[0].arguments["data"]))),
            {"k": [1, 2]},
        )

    def test_int_02_structured_transformations_type_changing(self) -> None:
        # inputs.items is canonicalised to a tuple by executor argument
        # carriage; length and json both consume the collection contract.
        result, invoker = self._run({"n": "${inputs.items | length}", "j": "${inputs.items | json}"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["n"], 3)
        self.assertIsInstance(invoker.requests[0].arguments["n"], int)
        self.assertEqual(invoker.requests[0].arguments["j"], '["a","b","c"]')

    def test_int_02_list_split_type_carriage(self) -> None:
        result, invoker = self._run({"parts": "${inputs.user.name | split(\"a\")}"})
        self.assertEqual(result.status, "success")
        # The executor canonicalises list arguments to tuples for
        # deterministic carriage; the split output type is a collection.
        self.assertEqual(list(invoker.requests[0].arguments["parts"]), ["D", "ve"])
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["transformation"]["output_type"], "list")

    # ── INT-03: chained transformations honour authored order ─────────────

    def test_int_03_chained_transformations_authored_order(self) -> None:
        # Order-sensitive: replace-before-upper yields D@VE; the reversed
        # chain would yield DAVE (uppercased text contains no lowercase 'a').
        result, invoker = self._run({"name": "${inputs.user.name | replace(\"a\", \"@\") | upper}"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["name"], "D@VE")

    def test_int_03_chain_order_length_after_trim(self) -> None:
        # Order-sensitive on types: trim first → length 5 ("calum"); the
        # reversed chain would measure the padded string (9) and then trim
        # the digit text (no-op), yielding "9" as a string.
        result, invoker = self._run({"n": "${inputs.padded | trim | length}"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["n"], 5)

    def test_int_03_legacy_colon_suffix_then_pipe_filters(self) -> None:
        # Legacy colon form consumes its format segment as the FIRST chain
        # element, then pipe filters follow in authored order (opening
        # record §3.3).
        result, invoker = self._run({"name": "${inputs.user.name:upper | replace(\"D\", \"Z\")}"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["name"], "ZAVE")

    # ── INT-04: invalid input type fails explicitly ───────────────────────

    def test_int_04_invalid_input_type(self) -> None:
        # inputs.data arrives as a mappingproxy (executor canonicalisation);
        # it violates the registry's primitive input contract, so the filter
        # fails explicitly at the registry input gate rather than coercing.
        result, invoker = self._run({"n": "${inputs.data | upper}"})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.interpolation.invalid_input_type")
        self.assertEqual(invoker.requests, [])
        self.assertEqual(result.errors[0]["metadata"]["filter"], "upper")
        self.assertEqual(result.errors[0]["metadata"]["input_type"], "mappingproxy")

    # ── INT-05: missing reference fails before any filter executes ────────

    def test_int_05_missing_reference_before_transformation(self) -> None:
        result, invoker = self._run({"n": "${inputs.absent_value | upper}"})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(result.errors[0]["metadata"]["reference"], "inputs.absent_value")
        self.assertEqual(invoker.requests, [])

    # ── INT-06: attributable transformation failure ────────────────────────

    def test_int_06_transformation_failure_attributable(self) -> None:
        # replace() with a missing second argument raises a raw TypeError
        # inside the filter body → binding.interpolation.failed.
        result, invoker = self._run({"name": "${inputs.user.name | replace(\"a\")}"})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.interpolation.failed")
        metadata = result.errors[0]["metadata"]
        self.assertEqual(metadata["filter"], "replace")
        self.assertEqual(metadata["authored_marker"], "${inputs.user.name | replace(\"a\")}")
        self.assertEqual(metadata["stage_id"], "tool-1")
        self.assertEqual(invoker.requests, [])

    # ── INT-07: transformation provenance preserved ────────────────────────

    def test_int_07_provenance_transformation_block(self) -> None:
        result, _ = self._run({"name": "${inputs.user.name | trim | upper}"})
        self.assertEqual(result.status, "success")
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["authored_marker"], "${inputs.user.name | trim | upper}")
        transformation = metadata["transformation"]
        self.assertEqual(
            transformation["filters"],
            [{"name": "trim", "args": []}, {"name": "upper", "args": []}],
        )
        self.assertEqual(transformation["input_type"], "str")
        self.assertEqual(transformation["output_type"], "str")

    def test_int_07_no_filter_events_byte_identical_shape(self) -> None:
        # No-filter events carry NO authored_marker / transformation keys
        # (WS3-A/WS3-B replay digests preserved).
        result, _ = self._run({"name": "${inputs.user.name}"})
        metadata = self._resolved_metadata(result)
        self.assertNotIn("authored_marker", metadata)
        self.assertNotIn("transformation", metadata)

    # ── INT-08: replay-equivalent transformation decisions ────────────────

    def test_int_08_replay_identical_event_ids_with_chain(self) -> None:
        result_a, _ = self._run({"name": "${inputs.user.name | upper}"})
        result_b, _ = self._run({"name": "${inputs.user.name | upper}"})
        self.assertEqual(result_a.status, "success")
        self.assertEqual(
            [e["event_id"] for e in result_a.events],
            [e["event_id"] for e in result_b.events],
        )
        self.assertEqual(
            self._resolved_metadata(result_a),
            self._resolved_metadata(result_b),
        )

    # ── INT-09: unknown interpolator refused explicitly ───────────────────

    def test_int_09_unknown_interpolator(self) -> None:
        result, invoker = self._run({"name": "${inputs.user.name | shout}"})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.interpolation.filter_not_found")
        self.assertEqual(result.errors[0]["metadata"]["filter"], "shout")
        self.assertEqual(invoker.requests, [])

    def test_int_09_malformed_filter_expression(self) -> None:
        result, invoker = self._run({"name": "${inputs.user.name | 42}"})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.interpolation.invalid_filter_expression")
        self.assertEqual(invoker.requests, [])

    # ── INT-10: invalid arguments fail validation ─────────────────────────

    def test_int_10_invalid_regex_argument(self) -> None:
        result, invoker = self._run({"m": "${inputs.user.name | regex_match(\"[\")}"})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.interpolation.invalid_regex")
        self.assertEqual(result.errors[0]["metadata"]["filter"], "regex_match")
        self.assertEqual(invoker.requests, [])

    def test_int_10_invalid_regex_group_argument(self) -> None:
        result, invoker = self._run({"m": "${inputs.user.name | regex_extract(\"a\", 5)}"})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.interpolation.invalid_regex_group")
        self.assertEqual(invoker.requests, [])

    # ── INT-11: intentional literal untouched ──────────────────────────────

    def test_int_11_literal_value_no_transformation(self) -> None:
        result, invoker = self._run({"name": "plain literal text"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["name"], "plain literal text")
        kinds = [e["event_kind"] for e in result.events]
        self.assertNotIn("binding_resolved", kinds)
        self.assertNotIn("binding_refused", kinds)

    def test_int_11_unmarked_marker_shaped_text_stays_literal(self) -> None:
        result, invoker = self._run({"name": "Hello $5 and {x} stays"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["name"], "Hello $5 and {x} stays")

    # ── INT-12: stage output consumed and transformed ──────────────────────

    def test_int_12_stage_output_transformation(self) -> None:
        state = RuntimeState(current_stage_id="tool-1")
        state.accumulated_outputs["stage_Prev"] = {"echo": {"output_text": "alpha payload"}}
        result, invoker = self._run(
            {"value": "${stages.stage_Prev.echo.output_text | upper}"}, state=state
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "ALPHA PAYLOAD")

    def test_int_12_authored_stage_identity_mapping_with_chain(self) -> None:
        # RC-WS3A-1: authored identity Prev maps to plan id stage_Prev; the
        # chain applies to the mapped value and the provenance records the
        # identity mapping alongside the transformation.
        state = RuntimeState(current_stage_id="tool-1")
        state.accumulated_outputs["stage_Prev"] = {"echo": {"output_text": "alpha"}}
        result, invoker = self._run({"value": "${stages.Prev.echo.output_text | upper}"}, state=state)
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "ALPHA")
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["identity_source"], "authored_stage_mapping")
        self.assertEqual(metadata["transformation"]["output_type"], "str")

    # ── INT-13: join-selected result consumed, eligibility preserved ──────

    def _seed_join_record(self, state: RuntimeState) -> None:
        state.accumulated_outputs[WS3B_JOIN_RESULTS_KEY] = {
            "Fan": {
                "join_id": "Fan",
                "plan_stage_id": "stage_Fan",
                "strategy": "any",
                "decision_kind": "complete",
                "stage_status": "success",
                "winner_pid": "fast-a",
                "eligible_participants": ["fast-a"],
                "selected": {"fast-a": {"fast-a": {"output_text": "alpha payload"}}},
                "evidence": {},
            }
        }

    def test_int_13_join_selected_result_transformation(self) -> None:
        state = RuntimeState(current_stage_id="tool-1")
        self._seed_join_record(state)
        result, invoker = self._run(
            {"value": "${joins.Fan.selected.fast-a.fast-a.output_text | upper}"}, state=state
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["value"], "ALPHA PAYLOAD")
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["root"], "joins")
        self.assertEqual(metadata["join_id"], "Fan")
        self.assertEqual(metadata["transformation"]["output_type"], "str")

    def test_int_13_ineligible_participant_not_rescued_by_transformation(self) -> None:
        # A failed/absent participant cannot be reached via a transformation
        # chain: eligibility is decided by join evidence, before filters.
        state = RuntimeState(current_stage_id="tool-1")
        self._seed_join_record(state)
        result, invoker = self._run(
            {"value": "${joins.Fan.participants.ghost.output_text | upper}"}, state=state
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unknown_participant")
        self.assertEqual(invoker.requests, [])

    # ── INT-14: governance precedes transformation ─────────────────────────

    def test_int_14_governance_refusal_before_transformation(self) -> None:
        result, invoker = self._run(
            {"name": "${inputs.user.name | upper}"},
            governance_metadata={"binding_root_permissions": {"inputs": False}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "runtime.policy.binding_reference_prohibited")
        self.assertEqual(result.errors[0]["metadata"]["governance_outcome"], "prohibited")
        self.assertEqual(invoker.requests, [])
        kinds = [e["event_kind"] for e in result.events]
        self.assertIn("policy_violation", kinds)

    # ── INT-15: type-changing transformation output type honoured ─────────

    def test_int_15_type_changing_output_carried(self) -> None:
        result, invoker = self._run({"n": "${inputs.items | length}"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["n"], 3)
        self.assertIsInstance(invoker.requests[0].arguments["n"], int)
        metadata = self._resolved_metadata(result)
        # Executor canonicalisation presents list inputs as tuples; the
        # length contract accepts the collection either way.
        self.assertEqual(metadata["transformation"]["input_type"], "tuple")
        self.assertEqual(metadata["transformation"]["output_type"], "int")

    # ── INT-16: repeated execution stable ──────────────────────────────────

    def test_int_16_repeated_execution_stable(self) -> None:
        result_a, invoker_a = self._run({"name": "${inputs.user.name | upper}"})
        result_b, invoker_b = self._run({"name": "${inputs.user.name | upper}"})
        self.assertEqual(invoker_a.requests[0].arguments, invoker_b.requests[0].arguments)
        self.assertEqual(
            [e["event_id"] for e in result_a.events],
            [e["event_id"] for e in result_b.events],
        )

    # ── Negative-path additions (commission §9) ────────────────────────────

    def test_absence_whole_marker_typed_carriage(self) -> None:
        # regex_extract miss → None is a typed absence value at whole-marker
        # scope (opening record §3.5).
        result, invoker = self._run({"n": "${inputs.user.name | regex_extract(\"z\")}"})
        self.assertEqual(result.status, "success")
        self.assertIsNone(invoker.requests[0].arguments["n"])
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["transformation"]["output_type"], "NoneType")

    def test_absence_embedded_marker_fails_loudly(self) -> None:
        # An absent value is never substituted into a larger string (no
        # "None" text leak).
        result, invoker = self._run({"n": "x ${inputs.user.name | regex_extract(\"z\")} y"})
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.interpolation.absent_value")
        self.assertEqual(invoker.requests, [])

    def test_embedded_marker_transformation_substitutes(self) -> None:
        result, invoker = self._run({"greeting": "Hello ${inputs.user.name | upper}!"})
        self.assertEqual(result.status, "success")
        self.assertEqual(invoker.requests[0].arguments["greeting"], "Hello DAVE!")
        metadata = self._resolved_metadata(result)
        self.assertEqual(metadata["authored_marker"], "${inputs.user.name | upper}")

    def test_partial_failure_aborts_whole_value(self) -> None:
        # One failing marker aborts the whole value — no partial resolution.
        result, invoker = self._run(
            {"greeting": "Hello ${inputs.user.name | upper} from ${inputs.absent_value | upper}"}
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(invoker.requests, [])


# ---------------------------------------------------------------------------
# SP-C1..SP-C5: System Probe end-to-end conformance (independent subprocess)
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parents[2]
PROBE_DIST = REPO_ROOT / "distributions" / "chorais-probe"
VENV_PYTHON = REPO_ROOT / ".venv" / "bin" / "python"

PROBE_IDENTITY = "probe@0.1.0"
POLICY_RECORD = {
    "distribution": "chorais-probe",
    "version": "0.1.0",
    "basis": "WS3-C interpolator conformance; authorised by figurativelycthulhu",
    "environment": "test",
}
BRIDGE_ENVIRONMENT_VARIABLE = "CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"

_PROFILES = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}

persona > cognition ProbeWorker@1.0.0 {
  profile: "chorais@1.0"
  description: "system probe persona"
}

cluster > cognition ProbeCluster@1.0.0 {
  profile: "chorais@1.0"
  description: "system probe cluster"
}

assembly Main@1.0.0 {
  profile: "chorais@1.0"
  description: "system probe assembly"
}

chorus > ProbeSuite@1.0.0 {
  assemblies {
    main Main@1.0.0
  }
}
"""

_SCENA_OPEN = "scena > ProbeScena@1.0.0 {\n"
_SCENA_CLOSE = """
  run {
    chorus: ProbeSuite@1.0.0
  }

  metadata {
    example: "ws3c-sp-c"
  }
}
"""


def fixture_source(stages_source: str) -> str:
    """Build a complete Chord source declaring plugin tool stages."""
    return _PROFILES + _SCENA_OPEN + stages_source + _SCENA_CLOSE


_SP_C1_SOURCE = fixture_source(
    """  stage Probe : tool {
    tool greet(value: "${inputs.query | upper}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
"""
)

_SP_C2_SOURCE = fixture_source(
    """  stage Name : tool {
    tool system_name(provider_id: "probe@0.1.0")
    goto Greet
  }
  stage Greet : tool {
    tool greet(value: "${stages.stage_Name.system_name.output_text | upper}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
"""
)


def _fan_stage(consumer_value: str) -> str:
    """Fan-out stage with three delayed participants + consuming greet stage."""
    return (
        "  stage Fan : tool > parallel strategy any {\n"
        f"    tool delayed_echo(identifier: \"A\", delay: 0.6, provider_id: \"{PROBE_IDENTITY}\")\n"
        f"    tool delayed_echo(identifier: \"B\", delay: 0.2, provider_id: \"{PROBE_IDENTITY}\")\n"
        f"    tool delayed_echo(identifier: \"C\", delay: 0.4, provider_id: \"{PROBE_IDENTITY}\")\n"
        "    goto Greet\n"
        "  }\n\n"
        "  stage Greet : tool {\n"
        f"    tool greet(value: \"{consumer_value}\", provider_id: \"{PROBE_IDENTITY}\")\n"
        "    goto End\n"
        "  }\n\n"
        "  stage End {}\n"
    )


# SP-C3: the ANY-selected eligible participant result (B wins at 0.2s) is
# transformed (lower) and consumed by the downstream tool.
_SP_C3_SOURCE = fixture_source(
    _fan_stage("${joins.Fan.participants.delayed_echo#1.delayed_echo#1.output_text | lower}")
)

# SP-C4: chained transformations in authored order — trim, length, upper.
# The chain ends in a string because the probe's greet performs typed
# fail-closed string validation. Order-sensitive: trim-first measures
# "calum" (5); any ordering that runs length before trim measures the
# padded string (9) — "5" proves trim executed BEFORE length.
_SP_C4_SOURCE = fixture_source(
    """  stage Probe : tool {
    tool greet(value: "${inputs.query | trim | length | upper}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
"""
)

# SP-C5: an invalid transformation (join on a string value) fails
# explicitly BEFORE the dependent subprocess starts. join is authored bare
# because quoted filter arguments are not authorable inside Chord source
# string literals (the embedded quote terminates the literal).
_SP_C5_SOURCE = fixture_source(
    """  stage Probe : tool {
    tool greet(value: "${inputs.query | join}", provider_id: "probe@0.1.0")
    goto End
  }
  stage End {}
"""
)


_CHILD_SCRIPT = r'''
import json
import sys

# Process-boundary observer installed BEFORE any Chorais import: counts every
# subprocess start at the Popen boundary, providing process-non-start
# evidence independent of the returned execution status.
import subprocess

_OBSERVED_STARTS = []
_original_popen_init = subprocess.Popen.__init__


def _observing_popen_init(self, argv, *args, **kwargs):
    _OBSERVED_STARTS.append([str(a) for a in argv])
    _original_popen_init(self, argv, *args, **kwargs)


subprocess.Popen.__init__ = _observing_popen_init

import os

config = json.loads(sys.argv[1])
policy = config["policy"]
if policy is None:
    os.environ.pop("CHORAIS_LOCAL_DEVELOPMENT_PLUGINS", None)
else:
    os.environ["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = json.dumps(policy)

from chord.bootstrap.run_chord import run_chord_source  # noqa: E402

try:
    result = run_chord_source(
        config["source"], filename="ws3c_sp_c.chord", query=config.get("query")
    )
    last_error = None
    for e in result.canonical_errors:
        if isinstance(e, dict):
            last_error = {
                "code": e.get("code"),
                "message": e.get("message"),
                "origin": e.get("origin"),
                "severity": e.get("severity"),
                "metadata": dict(e.get("metadata") or {}),
            }
        else:
            last_error = {
                "code": e.code,
                "message": e.message,
                "origin": getattr(e, "origin", None),
                "severity": getattr(e, "severity", None),
                "metadata": dict(getattr(e, "metadata", {}) or {}),
            }
    binding_events = []
    for t in result.trace:
        kind = t.get("event_kind") if isinstance(t, dict) else t.event_kind
        if kind in ("binding_resolved", "binding_refused"):
            md = (t.get("metadata") if isinstance(t, dict) else t.metadata) or {}
            binding_events.append({"kind": kind, "metadata": dict(md)})
    payload = {
        "raised": False,
        "status": result.status,
        "final_stage": result.final_stage_id,
        "outputs": {
            k: v for k, v in result.accumulated_outputs.items() if k != "__last_error__"
        },
        "last_error": last_error,
        "binding_events": binding_events,
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }
except Exception as exc:  # noqa: BLE001
    payload = {
        "raised": True,
        "exception": f"{type(exc).__name__}: {exc}",
        "observed_subprocess_starts": _OBSERVED_STARTS,
    }

print(json.dumps(payload, indent=1, default=str))
'''

_REAL_WHEEL_TARGET_DIR: Path | None = None


def setUpModule() -> None:
    global _REAL_WHEEL_TARGET_DIR
    workdir = Path(tempfile.mkdtemp(prefix="ws3c-sp-c-"))
    target = workdir / "target"
    target.mkdir(parents=True)
    try:
        subprocess.run(
            ["uv", "build", "--wheel", "--out-dir", str(workdir / "wheels"), str(PROBE_DIST)],
            capture_output=True,
            text=True,
            cwd=str(REPO_ROOT),
            check=True,
            timeout=300,
        )
        wheel = sorted((workdir / "wheels").glob("chorais_probe-*.whl"))[-1]
        subprocess.run(
            [
                "uv", "pip", "install", "--python", str(VENV_PYTHON),
                "--no-deps", "--target", str(target), str(wheel),
            ],
            capture_output=True,
            text=True,
            check=True,
            timeout=300,
        )
    except Exception:
        shutil.rmtree(workdir, ignore_errors=True)
        raise
    _REAL_WHEEL_TARGET_DIR = target
    globals()["_REAL_WHEEL_WORKDIR"] = workdir


def tearDownModule() -> None:
    workdir = globals().get("_REAL_WHEEL_WORKDIR")
    if workdir is not None:
        shutil.rmtree(workdir, ignore_errors=True)


def run_chord_child(config: dict) -> dict:
    env = dict(os.environ)
    env.pop(BRIDGE_ENVIRONMENT_VARIABLE, None)
    env["PYTHONPATH"] = str(_REAL_WHEEL_TARGET_DIR)
    proc = subprocess.run(
        [str(VENV_PYTHON), "-c", _CHILD_SCRIPT, json.dumps(config)],
        capture_output=True,
        text=True,
        env=env,
        timeout=180,
        check=True,
    )
    return json.loads(proc.stdout)


def _authorised_child(config: dict) -> dict:
    return run_chord_child({**config, "policy": {PROBE_IDENTITY: dict(POLICY_RECORD)}})


def _stage_tool_output(payload: dict, stage_id: str, tool_id: str) -> dict:
    stage_outputs = payload["outputs"].get(stage_id) or {}
    return stage_outputs.get(tool_id) or {}


def _resolved_events(payload: dict) -> list[dict]:
    return [e for e in payload["binding_events"] if e["kind"] == "binding_resolved"]


def _refused_events(payload: dict) -> list[dict]:
    return [e for e in payload["binding_events"] if e["kind"] == "binding_refused"]


class TestWS3CSystemProbeSPC(unittest.TestCase):
    """System Probe proves actual transformed-value consumption."""

    def test_sp_c1_input_transformation_reaches_subprocess(self) -> None:
        payload = _authorised_child({"source": _SP_C1_SOURCE, "query": "calum"})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # The independent subprocess received the TRANSFORMED value.
        self.assertEqual(
            payload["observed_subprocess_starts"],
            [["printf", "Hello %s", "CALUM"]],
        )
        greet = _stage_tool_output(payload, "stage_Probe", "greet")
        self.assertEqual(greet.get("output_text"), "Hello CALUM")

        # Transformation provenance recorded at the canonical locus.
        resolved = _resolved_events(payload)
        self.assertEqual(len(resolved), 1)
        self.assertEqual(resolved[0]["metadata"]["reference"], "inputs.query")
        self.assertEqual(resolved[0]["metadata"]["authored_marker"], "${inputs.query | upper}")
        self.assertEqual(
            resolved[0]["metadata"]["transformation"],
            {"filters": [{"name": "upper", "args": []}], "input_type": "str", "output_type": "str"},
        )

    def test_sp_c2_stage_output_transformation_reaches_subprocess(self) -> None:
        payload = _authorised_child({"source": _SP_C2_SOURCE})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        starts = payload["observed_subprocess_starts"]
        self.assertEqual(len(starts), 2)
        self.assertEqual(starts[0], ["uname", "-s"])
        self.assertEqual(starts[1][0:2], ["printf", "Hello %s"])
        # The second subprocess received the TRANSFORMED first result.
        self.assertEqual(starts[1][2], starts[1][2].upper())
        self.assertNotEqual(starts[1][2], "")

        resolved = _resolved_events(payload)
        self.assertEqual(len(resolved), 1)
        self.assertEqual(
            resolved[0]["metadata"]["reference"],
            "stages.stage_Name.system_name.output_text",
        )
        self.assertEqual(resolved[0]["metadata"]["transformation"]["output_type"], "str")

    def test_sp_c3_join_selected_result_transformation(self) -> None:
        payload = _authorised_child({"source": _SP_C3_SOURCE})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # B (0.2s) wins the ANY join; its eligible output_text is transformed
        # to lowercase and reaches the dependent subprocess. Participant echo
        # subprocesses (sleep + printf) precede it; greet is the last start.
        participant_b = _stage_tool_output(payload, "stage_Fan", "delayed_echo#1")
        greet_argv = payload["observed_subprocess_starts"][-1]
        self.assertEqual(greet_argv, ["printf", "Hello %s", participant_b["output_text"].lower()])
        self.assertEqual(greet_argv[2], "b")

        resolved = _resolved_events(payload)
        self.assertEqual(len(resolved), 1)
        metadata = resolved[0]["metadata"]
        self.assertEqual(metadata["root"], "joins")
        self.assertEqual(metadata["join_id"], "Fan")
        self.assertEqual(metadata["transformation"]["output_type"], "str")

    def test_sp_c4_chained_transformations_authored_order(self) -> None:
        payload = _authorised_child({"source": _SP_C4_SOURCE, "query": "  calum  "})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "terminated")

        # trim → length → upper: "5" proves trim executed BEFORE length
        # (length-first would measure the padded string and yield "9").
        self.assertEqual(
            payload["observed_subprocess_starts"],
            [["printf", "Hello %s", "5"]],
        )
        resolved = _resolved_events(payload)
        self.assertEqual(len(resolved), 1)
        self.assertEqual(
            resolved[0]["metadata"]["transformation"]["filters"],
            [
                {"name": "trim", "args": []},
                {"name": "length", "args": []},
                {"name": "upper", "args": []},
            ],
        )
        self.assertEqual(resolved[0]["metadata"]["transformation"]["input_type"], "str")
        self.assertEqual(resolved[0]["metadata"]["transformation"]["output_type"], "str")

    def test_sp_c5_invalid_transformation_prevents_subprocess(self) -> None:
        payload = _authorised_child({"source": _SP_C5_SOURCE, "query": "calum"})
        self.assertFalse(payload["raised"], payload.get("exception"))
        self.assertEqual(payload["status"], "error")
        self.assertEqual(payload["last_error"]["code"], "binding.interpolation.failed")
        self.assertEqual(payload["last_error"]["metadata"]["filter"], "join")
        self.assertEqual(payload["last_error"]["metadata"]["reference"], "inputs.query")

        # The dependent subprocess never started (explicit failure before
        # dependent execution, SP-C5 pass condition).
        self.assertEqual(payload["observed_subprocess_starts"], [])
        self.assertEqual(len(_refused_events(payload)), 1)

        # The dependent subprocess never started (explicit failure before
        # dependent execution, SP-C5 pass condition).
        self.assertEqual(payload["observed_subprocess_starts"], [])
        self.assertEqual(len(_refused_events(payload)), 1)


if __name__ == "__main__":
    unittest.main()
