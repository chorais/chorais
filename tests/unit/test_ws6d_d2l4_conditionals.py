"""WS6-D D2-L4 acceptance tests — deterministic conditional execution (if/else).

COMMISSION-02 §§9–11 (AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-
IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02): fixtures F-C01..F-C32
evidencing gates L4-AC01..L4-AC14.

Fixture-source adaptations (recorded, carried from the L1/L3 records):
- The matrix spells the null literal ``nil``; the accepted D2 grammar spells
  null ``null`` (recorded L1 deviation).
- The matrix separates statements with ``;``; the accepted grammar separates
  stage-body statements with newlines.
- ``${...}`` is not authored in condition position (recorded L1 parse
  contract): conditions author bare references — lexical bindings by name
  (``if flag``) and WS-3 references via dotted root paths
  (``if stages.src.reached``).
- F-C05/F-C06: the matrix's ``${decision.reached}`` collective-outcome
  reference is adapted to the WS-3 reference condition
  ``stages.src.reached`` with accumulated stage outputs supplying the
  decision value; the accepted grammar cannot author ``${...}`` in
  condition position and ``decision`` is not a WS-3 root (F-C19 root
  vocabulary: error, inputs, joins, memory, stages).
- F-C21: the authored form ``if 1e400`` is rejected at parse time (finite
  number validation, evidenced in L1/L3); the runtime-level fixture feeds a
  non-finite numeric condition operand directly to the executor to prove
  the conditional pre-pass also refuses non-finite conditions.

A fixture passes only when the conditional pre-pass evaluates, types and
journalls the condition, selects exactly one branch, executes the selected
branch's tool rows through the existing sequential invocation machinery and
produces the expected result or typed, machine-readable failure. Parse-only
success is never acceptance.

Gate mapping:
- L4-AC01 (Boolean literal conditions): TestAC01BooleanLiteralConditions (F-C01, F-C02)
- L4-AC02 (Boolean lexical bindings): TestAC02BooleanLexicalBindings (F-C03)
- L4-AC03 (Boolean WS-3 references): TestAC03BooleanWS3References (F-C04..F-C06)
- L4-AC04 (single-scalar conditions): TestAC01BooleanLiteralConditions, TestAC02, TestAC03
- L4-AC05 (five scalar types recognised): TestAC06NonBooleanRejection (F-C11..F-C18)
- L4-AC06 (non-Boolean conditions fail): TestAC06NonBooleanRejection
- L4-AC07 (no implicit truthiness): TestAC06NonBooleanRejection (zero/empty/negative-zero cases)
- L4-AC08 (comparison conditions): TestAC04ComparisonConditions (F-C07, F-C08)
- L4-AC09 (compound Boolean conditions): TestAC05CompoundAndNested (F-C09, F-C10)
- L4-AC10 (exactly one branch): TestAC01..TestAC05 + TestAC08BranchIsolation (F-C23, F-C24)
- L4-AC11 (branch-local scope isolation): TestAC08BranchIsolation (F-C25, F-C26)
- L4-AC12 (governance admission): TestAC09Governance (F-C28)
- L4-AC13 (journalling and replay): TestAC10JournalReplay (F-C29, F-C30, F-C31)
- L4-AC14 (F-C01..F-C32 + targeted regression): whole file + F-C27, F-C32

Run from repo root:  pytest tests/unit/test_ws6d_d2l4_conditionals.py -v
"""

from __future__ import annotations

import unittest
from typing import Mapping

from chorais.runtime.executable_plan import ExecutableStage, ToolPolicy
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    MemoryReadResult,
    MemorySearchResult,
    MemoryWriteResult,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
)
from chorais.runtime.stage_executor import (
    CONDITIONAL_ROWS_KEY,
    DefaultStageExecutor,
)


# ---------------------------------------------------------------------------
# Typed operand constructors (mirror the materialised ConditionalIR shapes)
# ---------------------------------------------------------------------------


def _bool(value) -> dict:
    return {"type": "literal", "value_type": "boolean", "value": bool(value)}


def _int(value) -> dict:
    return {"type": "literal", "value_type": "integer", "value": int(value)}


def _num(value) -> dict:
    return {"type": "literal", "value_type": "number", "value": value}


def _str(value) -> dict:
    return {"type": "literal", "value_type": "string", "value": str(value)}


def _null() -> dict:
    return {"type": "literal", "value_type": "null", "value": None}


def _ref(segments, kinds=None) -> dict:
    return {
        "type": "reference",
        "path": list(segments),
        "segment_kinds": list(kinds or ["field"] * len(segments)),
    }


def _cmp(op: str, left: dict, right: dict) -> dict:
    return {"type": "expression", "op": op, "operands": [left, right]}


def _fold(op: str, *operands: dict) -> dict:
    return {"type": "expression", "op": op, "operands": list(operands)}


def _not(operand: dict) -> dict:
    return {"type": "expression", "op": "not", "operands": [operand]}


def _inv(target: str, arguments=None, source_order: int = 0, provider_id=None) -> dict:
    payload = {
        "type": "invocation",
        "kind": "tool",
        "target": target,
        "arguments": dict(arguments or {}),
        "source_order": source_order,
    }
    if provider_id is not None:
        payload["provider_id"] = provider_id
    return payload


def _decl(name: str, value: dict, source_order: int = 0) -> dict:
    return {"type": "binding_decl", "name": name, "value": value, "source_order": source_order}


def _ifs(condition: dict, then_branch, else_branch=None, source_order: int = 0) -> dict:
    payload = {
        "type": "if_statement",
        "condition": condition,
        "then_branch": list(then_branch),
        "source_order": source_order,
    }
    if else_branch is not None:
        payload["else_branch"] = list(else_branch)
    return payload


def _stage_payload(
    if_statements,
    tool_ids,
    invocations=(),
    binding_decls=(),
) -> dict:
    """Materialised conditional tool-stage payload.

    ``tool_ids`` carries the union of direct and branch tool targets in walk
    order (then before else, depth-first), exactly as the D2-L4 scena
    materialisation emits it. With conditional carriage present the
    synthetic tool_ids fallback must never fire, so an unselected-branch
    stage executes nothing.
    """
    return {
        "if_statements": list(if_statements),
        "tool_ids": list(tool_ids),
        "invocations": list(invocations),
        "binding_decls": list(binding_decls),
        "sequential_only": True,
        "provider_id": "openai",
        "input_bindings": {},
    }


# ---------------------------------------------------------------------------
# Recording harness (L3 precedent: zero unexpected side effects)
# ---------------------------------------------------------------------------


class RecordingToolInvoker:
    """Records requests; honours tool policies (governance refusal path)."""

    def __init__(self) -> None:
        self.requests = []

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)
        tool_policy = request.policies.get("tool") if isinstance(request.policies, Mapping) else {}
        if isinstance(tool_policy, Mapping) and tool_policy.get("allowed") is False:
            return ToolInvocationResult(
                tool_id=request.tool_id,
                status="error",
                payload={},
                error={
                    "code": "runtime.policy.tool_disallowed",
                    "message": "tool disallowed",
                    "origin": "tool_invoker",
                },
            )
        return ToolInvocationResult(
            tool_id=request.tool_id, status="success", payload={"tool_id": request.tool_id}
        )


class RecordingMemoryAdapter:
    """Fails the test on ANY memory interaction — binding/conditional
    evaluation and branch execution must never touch memory directly
    (zero provider rediscovery, F-C30)."""

    def read(self, scope, query, context):
        raise AssertionError("conditional execution must not read memory")

    def write(self, scope, key, value, context):
        raise AssertionError("conditional execution must not write memory")

    def search(self, scope, query, context):
        raise AssertionError("conditional execution must not search memory")


class RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"decision": "default-branch"}


def _requested_tools(invoker) -> list:
    return [request.tool_id for request in invoker.requests]


def _condition_events(result) -> list:
    return [
        event
        for event in result.events
        if event["event_kind"] in ("binding_resolved", "binding_refused")
        and event.get("metadata", {}).get("provenance") == "conditional_condition"
    ]


def _branch_binding_events(result) -> list:
    return [
        event
        for event in result.events
        if event["event_kind"] in ("binding_resolved", "binding_refused")
        and event.get("metadata", {}).get("provenance") == "lexical_binding"
        and event.get("metadata", {}).get("scope") == "branch"
    ]


class ConditionalHarness(unittest.TestCase):
    def _context(self) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(
                tools=("tool-a",), providers=("openai",), memory_scopes=()
            ),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            initial_payload={"user": {"name": "Dave"}},
            governance_metadata={},
            provider_bindings={},
        )

    def _run(self, payload, *, accumulated=None, tool_policies=None):
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(stage_id="s1", stage_kind="tool", payload=payload)
        plan = ExecutablePlan(
            entry_stage_id="s1",
            stages_by_id={"s1": stage},
            transition_graph={"s1": ()},
            stage_policies={},
            tool_policies=tool_policies or {},
        )
        state = RuntimeState(current_stage_id="s1")
        if accumulated:
            state.accumulated_outputs.update(accumulated)
        result = executor.execute(self._context(), plan, state, "s1")
        return result, invoker, state


# ---------------------------------------------------------------------------
# L4-AC01 / L4-AC04 — Boolean literal conditions (F-C01, F-C02)
# ---------------------------------------------------------------------------


class TestAC01BooleanLiteralConditions(ConditionalHarness):
    def test_f_c01_if_true_selects_then_branch(self):
        """F-C01 — ``if true`` executes the true branch only."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_bool(True), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            )
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])
        condition_events = _condition_events(result)
        self.assertEqual(len(condition_events), 1)
        self.assertEqual(condition_events[0]["event_kind"], "binding_resolved")
        metadata = condition_events[0]["metadata"]
        self.assertEqual(metadata["type"], "boolean")
        self.assertIs(metadata["value"], True)
        self.assertEqual(metadata["conditional"], 0)
        self.assertEqual(metadata["conditional_path"], "if[0]")

    def test_f_c02_if_false_selects_else_branch(self):
        """F-C02 — ``if false`` executes the else branch; the then branch
        makes zero provider calls (L4-AC10)."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_bool(False), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            )
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["bye"])

    def test_f_c02_else_absent_executes_nothing(self):
        """F-C02 (companion) — ``if false`` with no authored else branch
        executes zero rows: the synthetic tool_ids fallback must not fire
        for a conditional-carriage stage (F-C23 discipline)."""
        result, invoker, _ = self._run(
            _stage_payload([_ifs(_bool(False), [_inv("greet")])], ["greet"])
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), [])


# ---------------------------------------------------------------------------
# L4-AC02 — Boolean lexical bindings (F-C03)
# ---------------------------------------------------------------------------


class TestAC02BooleanLexicalBindings(ConditionalHarness):
    def test_f_c03_boolean_let_binding_condition(self):
        """F-C03 — ``let flag = true`` then ``if flag`` selects the then
        branch through the immutable lexical scope."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_ref(["flag"]), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
                binding_decls=[_decl("flag", _bool(True))],
            )
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])
        stage_binding_events = [
            event
            for event in result.events
            if event["event_kind"] == "binding_resolved"
            and event.get("metadata", {}).get("provenance") == "lexical_binding"
        ]
        self.assertEqual(len(stage_binding_events), 1)
        self.assertEqual(stage_binding_events[0]["metadata"]["binding"], "flag")
        self.assertEqual(stage_binding_events[0]["metadata"]["type"], "boolean")

    def test_f_c03_false_binding_selects_else(self):
        """F-C03 (companion) — ``let flag = false`` selects the else branch."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_ref(["flag"]), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
                binding_decls=[_decl("flag", _bool(False))],
            )
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["bye"])


# ---------------------------------------------------------------------------
# L4-AC03 — Boolean WS-3 references (F-C04..F-C06)
# ---------------------------------------------------------------------------


class TestAC03BooleanWS3References(ConditionalHarness):
    def test_f_c04_boolean_ws3_reference_condition(self):
        """F-C04 — ``if stages.src.reached`` resolves through the accepted
        WS-3 binding machinery (no second resolver) and selects the branch."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_ref(["stages", "src", "reached"]), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            ),
            accumulated={"src": {"reached": True}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])

    def test_f_c05_collective_decision_reference_true(self):
        """F-C05 — ``${decision.reached}`` is true: then branch (adapted to
        the bare-reference WS-3 form; see module docstring)."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_ref(["stages", "src", "reached"]), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            ),
            accumulated={"src": {"reached": True}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])
        condition_events = _condition_events(result)
        self.assertEqual(condition_events[0]["metadata"]["value"], True)

    def test_f_c06_collective_decision_reference_false(self):
        """F-C06 — ``${decision.reached}`` is false: else branch (adapted;
        see module docstring)."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_ref(["stages", "src", "reached"]), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            ),
            accumulated={"src": {"reached": False}},
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["bye"])


# ---------------------------------------------------------------------------
# L4-AC08 — comparison conditions (F-C07, F-C08)
# ---------------------------------------------------------------------------


class TestAC04ComparisonConditions(ConditionalHarness):
    def test_f_c07_numeric_comparison_condition(self):
        """F-C07 — ``0.8 >= 0.75`` selects the then branch."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_cmp(">=", _num(0.8), _num(0.75)), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            )
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])

    def test_f_c08_mixed_integer_float_equality_condition(self):
        """F-C08 — ``3 == 3.0`` evaluates true (integer/float numeric
        equivalence, no Boolean/integer coercion involved)."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_cmp("==", _int(3), _num(3.0)), [_inv("greet")])],
                ["greet"],
            )
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])

    def test_f_c07_false_comparison_selects_else(self):
        """F-C07 (companion) — ``0.8 < 0.75`` selects the else branch."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_cmp("<", _num(0.8), _num(0.75)), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            )
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["bye"])


# ---------------------------------------------------------------------------
# L4-AC09 — compound Boolean and nested conditionals (F-C09, F-C10)
# ---------------------------------------------------------------------------


class TestAC05CompoundAndNested(ConditionalHarness):
    def test_f_c09_compound_boolean_condition(self):
        """F-C09 — ``true and (0.8 >= 0.75)`` selects the then branch."""
        condition = _fold("and", _bool(True), _cmp(">=", _num(0.8), _num(0.75)))
        result, invoker, _ = self._run(
            _stage_payload([_ifs(condition, [_inv("greet")], [_inv("bye")])], ["greet", "bye"])
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["greet"])

    def test_f_c09_compound_condition_false_side(self):
        """F-C09 (companion) — ``true and (0.8 < 0.75)`` selects the else
        branch (deterministic non-short-circuit fold, L3 frozen)."""
        condition = _fold("and", _bool(True), _cmp("<", _num(0.8), _num(0.75)))
        result, invoker, _ = self._run(
            _stage_payload([_ifs(condition, [_inv("greet")], [_inv("bye")])], ["greet", "bye"])
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["bye"])

    def test_f_c10_nested_conditional(self):
        """F-C10 — a conditional inside a selected branch executes the
        correct nested branch; nested condition evidence carries the
        branch-qualified conditional path."""
        nested = _ifs(
            _cmp("<", _num(0.8), _num(1.0)),
            [_inv("inner-greet")],
            [_inv("inner-bye")],
            source_order=0,
        )
        outer = _ifs(
            _bool(True),
            [nested],
            [_inv("outer-bye")],
            source_order=0,
        )
        result, invoker, _ = self._run(
            _stage_payload([outer], ["inner-greet", "inner-bye", "outer-bye"])
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["inner-greet"])
        paths = [event["metadata"]["conditional_path"] for event in _condition_events(result)]
        self.assertEqual(paths, ["if[0]", "if[0].then.if[0]"])

    def test_f_c10_nested_conditional_unselected_outer(self):
        """F-C10 (companion) — when the outer condition is false, the nested
        conditional inside the then branch is never evaluated or walked."""
        nested = _ifs(_bool(True), [_inv("inner-greet")], source_order=0)
        outer = _ifs(_bool(False), [nested], [_inv("outer-bye")], source_order=0)
        result, invoker, _ = self._run(
            _stage_payload([outer], ["inner-greet", "outer-bye"])
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["outer-bye"])
        paths = [event["metadata"]["conditional_path"] for event in _condition_events(result)]
        self.assertEqual(paths, ["if[0]"])


# ---------------------------------------------------------------------------
# L4-AC05/AC06/AC07 — non-Boolean conditions fail explicitly (F-C11..F-C22)
# ---------------------------------------------------------------------------


class TestAC06NonBooleanRejection(ConditionalHarness):
    def _assert_condition_rejected(self, condition, condition_type):
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(condition, [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            )
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_requested_tools(invoker), [])
        errors = result.errors
        self.assertEqual(len(errors), 1)
        self.assertEqual(errors[0]["code"], "expression.condition_not_boolean")
        self.assertEqual(errors[0]["metadata"]["condition_type"], condition_type)
        self.assertEqual(errors[0]["metadata"]["conditional"], 0)
        refusals = [
            event
            for event in result.events
            if event["event_kind"] == "binding_refused"
            and event.get("metadata", {}).get("provenance") == "conditional_condition"
        ]
        self.assertEqual(len(refusals), 1)
        self.assertEqual(refusals[0]["metadata"]["code"], "expression.condition_not_boolean")

    def test_f_c11_integer_one_condition_rejected(self):
        """F-C11 — ``if 1`` is a typed condition error (no truthiness)."""
        self._assert_condition_rejected(_int(1), "number")

    def test_f_c12_integer_zero_condition_rejected(self):
        """F-C12 — ``if 0`` is a typed condition error; zero acquires no
        implicit false semantics."""
        self._assert_condition_rejected(_int(0), "number")

    def test_f_c13_float_condition_rejected(self):
        """F-C13 — ``if 0.8`` is a typed condition error."""
        self._assert_condition_rejected(_num(0.8), "number")

    def test_f_c14_float_zero_condition_rejected(self):
        """F-C14 — ``if 0.0`` is a typed condition error."""
        self._assert_condition_rejected(_num(0.0), "number")

    def test_f_c15_negative_zero_condition_rejected(self):
        """F-C15 — ``if -0.0`` is a typed condition error."""
        self._assert_condition_rejected(_num(-0.0), "number")

    def test_f_c16_string_condition_rejected(self):
        """F-C16 — ``if "true"`` is a typed condition error; strings never
        coerce to Booleans."""
        self._assert_condition_rejected(_str("true"), "string")

    def test_f_c17_empty_string_condition_rejected(self):
        """F-C17 — ``if ""`` is a typed condition error; empty strings
        acquire no implicit false semantics."""
        self._assert_condition_rejected(_str(""), "string")

    def test_f_c18_null_condition_rejected(self):
        """F-C18 — ``if null`` is a typed condition error (matrix ``nil``;
        accepted grammar spelling ``null``)."""
        self._assert_condition_rejected(_null(), "null")

    def test_f_c19_missing_reference_condition_fails_explicitly(self):
        """F-C19 — a missing WS-3 reference fails with an explicit reference
        error before either branch executes."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_ref(["stages", "src", "missing"]), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            ),
            accumulated={"src": {"reached": True}},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_requested_tools(invoker), [])
        self.assertEqual(len(result.errors), 1)
        self.assertEqual(result.errors[0]["code"], "binding.reference.unresolved_path")
        self.assertEqual(result.errors[0]["metadata"]["conditional"], 0)
        refusals = [
            event
            for event in result.events
            if event["event_kind"] == "binding_refused"
            and event.get("metadata", {}).get("provenance") == "conditional_condition"
        ]
        self.assertEqual(len(refusals), 1)

    def test_f_c20_invalid_comparison_types_fail_explicitly(self):
        """F-C20 — ``"a" < 1`` is an explicit expression-type error."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_cmp("<", _str("a"), _int(1)), [_inv("greet")])],
                ["greet"],
            )
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_requested_tools(invoker), [])
        self.assertEqual(len(result.errors), 1)
        self.assertEqual(result.errors[0]["code"], "expression.typed_comparison_invalid")

    def test_f_c21_non_finite_condition_rejected(self):
        """F-C21 — a non-finite numeric condition (``1e400``) is refused by
        the conditional pre-pass. The authored form is rejected at parse
        time (finite-number validation, evidenced in L1/L3); this fixture
        proves the runtime evaluator enforces the same contract on the
        staged condition operand."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_num(float("inf")), [_inv("greet")])],
                ["greet"],
            )
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_requested_tools(invoker), [])
        self.assertEqual(len(result.errors), 1)
        self.assertEqual(result.errors[0]["code"], "expression.literal_not_finite")

    def test_f_c22_boolean_integer_equality_has_no_numeric_equivalence(self):
        """F-C22 — ``true == 1`` is NOT numeric equivalence: the accepted
        D2-L3 typed-equality oracle fixes this policy as an explicit typed
        error, so the condition fails and neither branch executes."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_cmp("==", _bool(True), _int(1)), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            )
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_requested_tools(invoker), [])
        self.assertEqual(len(result.errors), 1)
        self.assertEqual(result.errors[0]["code"], "expression.typed_comparison_invalid")



# ---------------------------------------------------------------------------
# L4-AC10/AC11 — branch isolation (F-C23..F-C27, F-C32)
# ---------------------------------------------------------------------------


class TestAC08BranchIsolation(ConditionalHarness):
    def test_f_c23_unselected_branch_makes_zero_provider_calls(self):
        """F-C23 — the unselected branch makes zero provider calls, even
        though its tool target is carried in ``tool_ids`` by materialisation."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_bool(False), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            )
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["bye"])
        self.assertNotIn("greet", _requested_tools(invoker))

    def test_f_c24_unselected_branch_produces_no_side_effects(self):
        """F-C24 — no invocation row is created for the unselected branch:
        with no selected branch at all, no tool executes and the stage
        completes with zero provider interactions."""
        result, invoker, _ = self._run(
            _stage_payload([_ifs(_bool(False), [_inv("greet")])], ["greet"])
        )
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), [])
        self.assertEqual(len(invoker.requests), 0)

    def test_f_c25_branch_local_binding_does_not_leak(self):
        """F-C25 — a binding declared in one conditional's branch scope is
        not visible to a sibling stage-level conditional."""
        first = _ifs(
            _bool(True),
            [_decl("local", _str("inner")), _inv("greet")],
            source_order=0,
        )
        second = _ifs(
            _ref(["local"]),
            [_inv("sibling")],
            source_order=1,
        )
        result, invoker, _ = self._run(
            _stage_payload([first, second], ["greet", "sibling"])
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_requested_tools(invoker), [])
        self.assertEqual(len(result.errors), 1)
        # The undeclared root is refused by the WS-3 root-vocabulary guard:
        # the branch-local binding did not leak into the stage scope, so
        # ``local`` is neither a visible lexical binding nor a WS-3 root
        # (explicit typed failure — no silent fallback, L4-AC11).
        self.assertEqual(result.errors[0]["code"], "binding.reference.unknown_root")
        self.assertEqual(result.errors[0]["metadata"]["conditional"], 1)

    def test_f_c26_nested_shadowing_preserves_outer_binding(self):
        """F-C26 — a branch binding shadows the stage binding inside the
        branch; after the branch, a sibling conditional reads the unshadowed
        outer value."""
        stage_decls = [_decl("x", _int(3))]
        shadow_branch = [
            _decl("x", _int(4)),
            _ifs(
                _bool(True),
                [_decl("y", _ref(["x"]))],
                source_order=0,
            ),
        ]
        first = _ifs(_bool(True), shadow_branch, source_order=0)
        sibling = _ifs(_bool(True), [_decl("z", _ref(["x"])), _inv("greet")], source_order=1)
        result, invoker, _ = self._run(
            _stage_payload(
                [first, sibling],
                ["greet"],
                binding_decls=stage_decls,
            )
        )
        self.assertEqual(result.status, "success")
        branch_events = _branch_binding_events(result)
        values = {event["metadata"]["binding"]: event["metadata"]["value"] for event in branch_events}
        # Inner branch reads the shadowed x (4); the sibling conditional
        # reads the unshadowed stage binding x (3).
        self.assertEqual(values.get("y"), 4)
        self.assertEqual(values.get("z"), 3)

    def test_f_c27_invalid_condition_prevents_both_branches(self):
        """F-C27 — an invalid condition fails the stage before either branch
        body runs; both branches' tool targets stay unexecuted."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_int(1), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            )
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_requested_tools(invoker), [])
        self.assertEqual(result.errors[0]["code"], "expression.condition_not_boolean")

    def test_f_c32_sequential_invocation_ordering_preserved(self):
        """F-C32 — direct rows execute in authored order BEFORE the
        selected branch rows; existing sequential ordering is preserved."""
        payload = _stage_payload(
            [_ifs(_bool(True), [_inv("cond-a")], [_inv("cond-b")])],
            ["direct-b", "cond-a", "cond-b"],
            invocations=[_inv("direct-b", source_order=0)],
        )
        result, invoker, _ = self._run(payload)
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["direct-b", "cond-a"])


# ---------------------------------------------------------------------------
# L4-AC12 — governance admission (F-C28)
# ---------------------------------------------------------------------------


class TestAC09Governance(ConditionalHarness):
    def test_f_c28_governance_refusal_cannot_be_bypassed_by_branching(self):
        """F-C28 — a governance-refused tool inside the selected branch
        produces the canonical policy error; the refusal is not bypassed by
        branching and the unselected (allowed) branch is not substituted."""
        result, invoker, _ = self._run(
            _stage_payload(
                [_ifs(_bool(True), [_inv("greet")], [_inv("bye")])],
                ["greet", "bye"],
            ),
            tool_policies={"greet": ToolPolicy(tool_id="greet", allowed=False)},
        )
        self.assertEqual(result.status, "error")
        self.assertEqual(_requested_tools(invoker), ["greet"])
        self.assertEqual(len(result.errors), 1)
        self.assertEqual(result.errors[0]["code"], "runtime.policy.tool_disallowed")
        self.assertNotIn("bye", _requested_tools(invoker))


# ---------------------------------------------------------------------------
# L4-AC13 — journalling, replay and ordinary collective values (F-C29..F-C31)
# ---------------------------------------------------------------------------


class TestAC10JournalReplay(ConditionalHarness):
    def _payload(self):
        return _stage_payload(
            [_ifs(_ref(["stages", "src", "reached"]), [_inv("greet")], [_inv("bye")])],
            ["greet", "bye"],
        )

    def test_f_c29_branch_selection_journalled_deterministically(self):
        """F-C29 — branch selection is journalled as a typed condition
        evidence event and is identical across two executions."""
        first, invoker_first, _ = self._run(self._payload(), accumulated={"src": {"reached": False}})
        second, invoker_second, _ = self._run(self._payload(), accumulated={"src": {"reached": False}})
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        first_events = [
            (event["event_kind"], tuple(sorted((event.get("metadata") or {}).items())))
            for event in first.events
            if event["event_kind"] in ("binding_resolved", "binding_refused")
        ]
        second_events = [
            (event["event_kind"], tuple(sorted((event.get("metadata") or {}).items())))
            for event in second.events
            if event["event_kind"] in ("binding_resolved", "binding_refused")
        ]
        self.assertEqual(first_events, second_events)
        self.assertEqual(_requested_tools(invoker_first), _requested_tools(invoker_second))
        condition_events = _condition_events(first)
        self.assertEqual(condition_events[0]["metadata"]["value"], False)

    def test_f_c30_replay_selects_same_branch_with_zero_rediscovery(self):
        """F-C30 — replaying the same stage selects the same branch with
        zero provider rediscovery and zero memory interaction (the recording
        memory adapter raises on ANY access)."""
        first, first_invoker, _ = self._run(self._payload(), accumulated={"src": {"reached": True}})
        second, second_invoker, _ = self._run(self._payload(), accumulated={"src": {"reached": True}})
        self.assertEqual(first.status, "success")
        self.assertEqual(second.status, "success")
        self.assertEqual(_requested_tools(first_invoker), ["greet"])
        self.assertEqual(_requested_tools(first_invoker), _requested_tools(second_invoker))
        # Zero provider rediscovery: each replay performs exactly one tool
        # call (the selected branch row), resolved from the accepted
        # reference — no re-discovery reads.
        self.assertEqual(len(first_invoker.requests), 1)
        self.assertEqual(len(second_invoker.requests), 1)

    def test_f_c31_valid_non_convergence_is_ordinary_conditional_data(self):
        """F-C31 — a valid collective non-convergence (decision value
        ``false``) is an ordinary value: it follows the else branch through
        ordinary conditional logic, not an exception path."""
        result, invoker, _ = self._run(self._payload(), accumulated={"src": {"reached": False}})
        self.assertEqual(result.status, "success")
        self.assertEqual(_requested_tools(invoker), ["bye"])
        errors = [event for event in result.events if event["event_kind"] == "binding_refused"]
        self.assertEqual(errors, [])
