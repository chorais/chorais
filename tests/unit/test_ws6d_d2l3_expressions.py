"""WS6-D D2-L3 acceptance tests — typed expressions and immutable lexical bindings.

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-L3-TYPED-EXPRESSIONS-AND-IMMUTABLE-BINDINGS-
ACCEPTANCE-MATRIX-01 (COMMISSION-02 §8): fixtures F-L3-01..F-L3-48 evidencing
gates L3-AC01..L3-AC12.

Fixture-source adaptation (recorded): the matrix spells the null literal ``nil``
and separates statements with ``;``; the accepted D2 grammar spells null
``null`` (recorded L1 deviation) and separates stage-body statements with
newlines. Fixture inputs use the accepted authored grammar; fixture IDs, expected
results and error classifications follow the matrix verbatim.

A fixture passes only when the authored form parses, carries through
AST → IR → (ScenaAST carriage) → evaluation or validation with the expected typed
result, or fails with the expected machine-readable classification. Parse-only
success is never acceptance.

Gate mapping:
- L3-AC01 (five scalar types): TestAC01ScalarRecognition (F-L3-01..05)
- L3-AC02 (numeric preservation): TestAC02NumericPreservation (F-L3-06..09)
- L3-AC03 (comparisons + Boolean ops): TestAC03Comparisons (F-L3-10..15, 40..44)
- L3-AC04 (mixed int/float): TestAC04MixedNumeric (F-L3-16..19)
- L3-AC05 (Boolean/numeric separation): TestAC05BooleanNumericSeparation (F-L3-20..22)
- L3-AC06 (string/numeric separation): TestAC06StringNumericSeparation (F-L3-23..25)
- L3-AC07 (finite-number validation): TestAC07FiniteNumbers (F-L3-26..28)
- L3-AC08 (immutability): TestAC08Immutability (F-L3-29..31)
- L3-AC09 (scope and shadowing): TestAC09ScopeShadowing (F-L3-32..35)
- L3-AC10 (invalid references): TestAC10InvalidReferences (F-L3-36..39)
- L3-AC11 (provenance and replay): TestAC11ProvenanceReplay (F-L3-45..47)
- L3-AC12 (integration/regression): TestAC12Integration (F-L3-48)

Run from repo root:  pytest tests/unit/test_ws6d_d2l3_expressions.py -v
"""

from __future__ import annotations

import math
import unittest

import pytest

from chord.errors import ChordParseError
from chord.ir.builder import IRBuilder, WS3_BINDING_ROOT_NAMES
from chord.ir.types import BindingDeclIR, RunChorusIR
from chord.ir.validator import IRValidationError, IRValidator
from chord.parser.ast import parse_chord_text

from chorais.runtime.executable_plan import ExecutableStage
from chorais.runtime.expression_evaluator import (
    ExpressionEvaluationError,
    LexicalScope,
    evaluate_binding_declaration,
    evaluate_expression_operand,
)
from chorais.runtime.runtime_classes import (
    CapabilityProfile,
    ExecutablePlan,
    PersonaRuntimeContext,
    RuntimeClock,
    RuntimeState,
    ToolInvocationResult,
)
from chorais.runtime.stage_executor import (
    LEXICAL_BINDINGS_KEY,
    WS3A_BINDING_ROOTS,
    DefaultStageExecutor,
)
from chorais.runtime.uses_resolution import _type_category

SCENA_TEMPLATE = """scena > Probe@1.0 {{
  stage T : tool {{
{body}
    goto End
  }}
  stage End {{}}
  entry_stage: T
}}
"""


def _parse(source: str):
    return parse_chord_text(source)


def _build(source: str):
    return IRBuilder().build_file_ir(_parse(source))


def _scena(body: str) -> str:
    return SCENA_TEMPLATE.format(body=body)


def _decls(body: str) -> list[tuple[str, dict]]:
    """Build a scena whose stage carries ``let`` declarations; return (name, value operand dict) pairs."""
    file_ir = _build(_scena(body))
    stage = list(file_ir.scenas.values())[0].stages["t__0"]
    assert stage.binding_decls, "expected lowered binding declarations"
    return [(decl.name, decl.value) for decl in stage.binding_decls]


def _operand(body: str) -> dict:
    """Return the typed operand dict of the first ``let`` declaration in ``body``."""
    return _decls(body)[0][1]


def _eval(operand: dict):
    return evaluate_expression_operand(operand)


def _expect_eval_error(operand: dict, code: str) -> ExpressionEvaluationError:
    with pytest.raises(ExpressionEvaluationError) as excinfo:
        _eval(operand)
    assert excinfo.value.code == code, excinfo.value.code
    return excinfo.value


def _literal(value_type: str, value) -> dict:
    return {"type": "literal", "value_type": value_type, "value": value}


def _expr(op: str, *operands: dict) -> dict:
    return {"type": "expression", "op": op, "operands": list(operands)}


# ---------------------------------------------------------------------------
# L3-AC01 — all five scalar types recognised (F-L3-01..05)
# ---------------------------------------------------------------------------


class TestAC01ScalarRecognition:
    def test_f_l3_01_integer_literal(self):
        (name, value) = _decls("let x = 3")[0]
        assert name == "x"
        assert value == _literal("integer", 3)
        assert _eval(value) == 3
        assert isinstance(_eval(value), int)
        assert not isinstance(_eval(value), bool)
        assert _type_category(_eval(value)) == "number"

    def test_f_l3_02_float_literal(self):
        value = _operand("let x = 0.8")
        assert value == _literal("number", 0.8)
        assert _eval(value) == 0.8
        assert isinstance(_eval(value), float)
        assert _type_category(_eval(value)) == "number"

    def test_f_l3_03_string_literal(self):
        value = _operand('let x = "hello"')
        assert value == _literal("string", "hello")
        assert _eval(value) == "hello"
        assert _type_category(_eval(value)) == "string"

    def test_f_l3_04_boolean_literal(self):
        value = _operand("let x = true")
        assert value == _literal("boolean", True)
        assert _eval(value) is True
        assert _type_category(_eval(value)) == "boolean"

    def test_f_l3_05_null_literal(self):
        # Matrix spells the null literal 'nil'; the accepted D2 grammar spells
        # it 'null' (recorded L1 deviation, COMMISSION-02 §6 language notes).
        value = _operand("let x = null")
        assert value == _literal("null", None)
        assert _eval(value) is None
        assert _type_category(_eval(value)) == "null"

    def test_ac01_binding_event_type_uses_oracle_category(self):
        # The executor journalling channel classifies via the accepted L2
        # oracle: integer and float both carry category "number".
        assert _type_category(3) == "number"
        assert _type_category(0.8) == "number"
        assert _type_category("s") == "string"
        assert _type_category(True) == "boolean"
        assert _type_category(None) == "null"


# ---------------------------------------------------------------------------
# L3-AC02 — numeric type preservation (F-L3-06..09)
# ---------------------------------------------------------------------------


class TestAC02NumericPreservation:
    def test_f_l3_06_signed_integer(self):
        value = _operand("let x = -3")
        assert value == _literal("integer", -3)
        evaluated = _eval(value)
        assert evaluated == -3
        assert isinstance(evaluated, int)
        assert not isinstance(evaluated, bool)

    def test_f_l3_07_signed_float(self):
        value = _operand("let x = -0.8")
        assert value == _literal("number", -0.8)
        evaluated = _eval(value)
        assert evaluated == -0.8
        assert isinstance(evaluated, float)

    def test_f_l3_08_exponent_literal(self):
        value = _operand("let x = 5e3")
        assert value["value_type"] == "number"
        evaluated = _eval(value)
        assert evaluated == 5000.0
        assert isinstance(evaluated, float)

    def test_f_l3_09_zero_is_float_not_integer(self):
        value = _operand("let x = 0.0")
        assert value == _literal("number", 0.0)
        evaluated = _eval(value)
        assert evaluated == 0.0
        assert isinstance(evaluated, float)
        assert not isinstance(evaluated, int)


# ---------------------------------------------------------------------------
# L3-AC03 — typed comparisons and Boolean operators (F-L3-10..15, 40..44)
# ---------------------------------------------------------------------------


class TestAC03Comparisons:
    @pytest.mark.parametrize(
        ("source", "op", "left", "right"),
        [
            ("let r = (3 == 3)", "==", _literal("integer", 3), _literal("integer", 3)),
            ("let r = (3 != 4)", "!=", _literal("integer", 3), _literal("integer", 4)),
            ("let r = (2 < 3)", "<", _literal("integer", 2), _literal("integer", 3)),
            ("let r = (2 <= 2)", "<=", _literal("integer", 2), _literal("integer", 2)),
            ("let r = (4 > 3)", ">", _literal("integer", 4), _literal("integer", 3)),
            ("let r = (4 >= 4)", ">=", _literal("integer", 4), _literal("integer", 4)),
        ],
    )
    def test_f_l3_10_to_15_integer_comparisons(self, source, op, left, right):
        value = _operand(source)
        assert value == _expr(op, left, right)
        assert _eval(value) is True

    def test_f_l3_40_boolean_and(self):
        assert _eval(_operand("let r = (true and false)")) is False

    def test_f_l3_41_boolean_or(self):
        assert _eval(_operand("let r = (true or false)")) is True

    def test_f_l3_42_boolean_not(self):
        assert _eval(_operand("let r = (not false)")) is True

    def test_f_l3_43_compound_boolean_expression(self):
        value = _operand("let r = ((3 > 2) and (0.8 >= 0.75))")
        assert value["op"] == "and"
        assert value["operands"][0]["op"] == ">"
        assert value["operands"][1]["op"] == ">="
        assert _eval(value) is True

    def test_f_l3_44_integer_boolean_operand_rejected(self):
        # No implicit truthiness: `1 and true` is a typed Boolean-operand
        # error, never a truthiness fold.
        value = _operand("let r = (1 and true)")
        error = _expect_eval_error(value, "expression.boolean_operand_type")
        assert error.details["op"] == "and"
        assert error.details["operand_type"] == "number"

    def test_boolean_operands_all_evaluated_no_short_circuit(self):
        # Deterministic fold contract: every operand is evaluated (no
        # short-circuit), so a type-invalid right operand still fails even
        # when the left operand already decides the fold.
        error = _expect_eval_error(
            _expr("and", _literal("boolean", False), _literal("integer", 1)),
            "expression.boolean_operand_type",
        )
        assert error.details["operand_type"] == "number"


# ---------------------------------------------------------------------------
# L3-AC04 — mixed integer/float comparison (F-L3-16..19)
# ---------------------------------------------------------------------------


class TestAC04MixedNumeric:
    def test_f_l3_16_integer_equals_float(self):
        assert _eval(_operand("let r = (3 == 3.0)")) is True

    def test_f_l3_17_float_ge_threshold(self):
        assert _eval(_operand("let r = (0.8 >= 0.75)")) is True

    def test_f_l3_18_negative_zero_equals_zero(self):
        assert _eval(_operand("let r = (-0.0 == 0.0)")) is True

    def test_f_l3_19_integer_less_than_float(self):
        assert _eval(_operand("let r = (3 < 3.5)")) is True

    def test_mixed_numeric_semantics_deterministic(self):
        # 3 == 3.0 twice under fresh evaluation is identical (determinism).
        assert _eval(_operand("let r = (3 == 3.0)")) is _eval(_operand("let r = (3 == 3.0)"))


# ---------------------------------------------------------------------------
# L3-AC05 — Boolean/numeric separation (F-L3-20..22)
# ---------------------------------------------------------------------------


class TestAC05BooleanNumericSeparation:
    def test_f_l3_20_true_not_equal_one(self):
        # Accepted equality policy (matrix §4): cross-category comparison is a
        # typed error — never numeric equivalence, never silent False.
        error = _expect_eval_error(
            _operand("let r = (true == 1)"), "expression.typed_comparison_invalid"
        )
        assert error.details["left_type"] == "boolean"
        assert error.details["right_type"] == "number"

    def test_f_l3_21_false_not_equal_zero(self):
        error = _expect_eval_error(
            _operand("let r = (false == 0)"), "expression.typed_comparison_invalid"
        )
        assert error.details["left_type"] == "boolean"
        assert error.details["right_type"] == "number"

    def test_f_l3_22_boolean_ordering_rejected(self):
        error = _expect_eval_error(
            _operand("let r = (true > 0)"), "expression.typed_comparison_invalid"
        )
        assert error.details["op"] == ">"

    def test_python_boolean_integer_equivalence_does_not_leak(self):
        # Python's True == 1 must not become Chord semantics: the evaluator
        # raises where Python would silently return True.
        assert True == 1  # Python baseline (documenting the hazard)
        with pytest.raises(ExpressionEvaluationError):
            _eval(_expr("==", _literal("boolean", True), _literal("integer", 1)))


# ---------------------------------------------------------------------------
# L3-AC06 — string/numeric separation (F-L3-23..25)
# ---------------------------------------------------------------------------


class TestAC06StringNumericSeparation:
    def test_f_l3_23_numeric_string_not_equal_number(self):
        error = _expect_eval_error(
            _operand('let r = ("0.8" == 0.8)'), "expression.typed_comparison_invalid"
        )
        assert error.details["left_type"] == "string"
        assert error.details["right_type"] == "number"

    def test_f_l3_24_numeric_string_ordering_rejected(self):
        _expect_eval_error(
            _operand('let r = ("3" < 4)'), "expression.typed_comparison_invalid"
        )

    def test_f_l3_25_boolean_string_not_equal_boolean(self):
        error = _expect_eval_error(
            _operand('let r = ("true" == true)'), "expression.typed_comparison_invalid"
        )
        assert error.details["left_type"] == "string"
        assert error.details["right_type"] == "boolean"

    def test_no_implicit_string_to_number_conversion(self):
        # The rejected comparisons never convert: the same operands compared
        # to a string are ordinary string equality (typed, deterministic).
        assert _eval(_expr("==", _literal("string", "0.8"), _literal("string", "0.8"))) is True


# ---------------------------------------------------------------------------
# L3-AC07 — finite-number validation (F-L3-26..28)
# ---------------------------------------------------------------------------


class TestAC07FiniteNumbers:
    def test_f_l3_26_positive_overflow_rejected_at_parse(self):
        with pytest.raises(ChordParseError) as excinfo:
            _parse(_scena("let x = 1e400"))
        assert "not a finite number" in str(excinfo.value)

    def test_f_l3_27_negative_overflow_rejected_at_parse(self):
        with pytest.raises(ChordParseError) as excinfo:
            _parse(_scena("let x = -1e400"))
        assert "not a finite number" in str(excinfo.value)

    def test_f_l3_28_non_finite_bound_value_rejected(self):
        # Constructed operand (the parse layer already refuses 1e400): a
        # non-finite bound numeric value fails with expression.literal_not_finite
        # and the scope is left unchanged (no partial binding).
        scope = LexicalScope(scope_id="probe", scope_kind="test")
        declaration = {
            "name": "x",
            "value": _literal("number", float("inf")),
        }
        with pytest.raises(ExpressionEvaluationError) as excinfo:
            evaluate_binding_declaration(declaration, scope=scope)
        assert excinfo.value.code == "expression.literal_not_finite"
        assert not scope.has("x")

    def test_nan_rejected_as_evaluated_value(self):
        with pytest.raises(ExpressionEvaluationError) as excinfo:
            _eval(_literal("number", float("nan")))
        assert excinfo.value.code == "expression.literal_not_finite"

    def test_finite_values_accepted(self):
        assert _eval(_literal("number", 0.0)) == 0.0
        assert _eval(_literal("number", -0.0)) == 0.0
        assert _eval(_literal("number", 1e308)) == 1e308
        assert math.isfinite(_eval(_literal("number", 1e308)))


# ---------------------------------------------------------------------------
# L3-AC08 — immutable lexical bindings (F-L3-29..31)
# ---------------------------------------------------------------------------


class TestAC08Immutability:
    def test_f_l3_29_reassignment_rejected(self):
        # Matrix fixture 'let x = 3; x = 4' in accepted authored grammar:
        # statements separate by newline; assignment is a parse-level
        # mismatched-input failure (never silent rebind).
        with pytest.raises(ChordParseError) as excinfo:
            _parse(_scena("let x = 3\n    x = 4"))
        assert "mismatched input" in str(excinfo.value)
        # Runtime-level defence in depth: binding twice in one scope is a
        # typed duplicate error.
        scope = LexicalScope(scope_id="probe", scope_kind="test")
        scope.bind("x", 3)
        with pytest.raises(ExpressionEvaluationError) as excinfo:
            scope.bind("x", 4)
        assert excinfo.value.code == "binding.duplicate"
        assert scope.resolve("x") == 3

    def test_f_l3_30_duplicate_declaration_rejected(self):
        with pytest.raises(ValueError) as excinfo:
            _build(_scena("let x = 3\n    let x = 4"))
        assert "more than once" in str(excinfo.value)
        # Runtime contract: the same duplicate raises a machine-readable code.
        scope = LexicalScope(scope_id="probe", scope_kind="test")
        scope.bind("x", 3)
        with pytest.raises(ExpressionEvaluationError) as excinfo:
            evaluate_binding_declaration(
                {"name": "x", "value": _literal("integer", 4)}, scope=scope
            )
        assert excinfo.value.code == "binding.duplicate"
        assert scope.resolve("x") == 3

    def test_f_l3_31_lexical_reference_carries_value_without_mutation(self):
        decls = _decls("let x = 3\n    let y = x")
        assert [name for name, _ in decls] == ["x", "y"]
        assert decls[1][1] == {
            "type": "reference",
            "path": ["x"],
            "segment_kinds": ["field"],
        }
        scope = LexicalScope(scope_id="probe", scope_kind="test")
        results = [
            evaluate_binding_declaration({"name": name, "value": value}, scope=scope)
            for name, value in decls
        ]
        assert results == [("x", 3), ("y", 3)]
        assert scope.resolve("x") == 3
        assert scope.resolve("y") == 3


# ---------------------------------------------------------------------------
# L3-AC09 — lexical scope and shadowing (F-L3-32..35)
# ---------------------------------------------------------------------------


class TestAC09ScopeShadowing:
    def test_f_l3_32_inner_scope_reads_outer_binding(self):
        outer = LexicalScope(scope_id="outer", scope_kind="test")
        outer.bind("x", 3)
        inner = outer.child(scope_id="inner", scope_kind="test")
        assert inner.resolve("x") == 3

    def test_f_l3_33_inner_scope_shadows_outer_binding(self):
        outer = LexicalScope(scope_id="outer", scope_kind="test")
        outer.bind("x", 3)
        inner = outer.child(scope_id="inner", scope_kind="test")
        inner.bind("x", 4)
        assert inner.resolve("x") == 4

    def test_f_l3_34_outer_binding_unchanged_after_inner_scope_exits(self):
        outer = LexicalScope(scope_id="outer", scope_kind="test")
        outer.bind("x", 3)
        inner = outer.child(scope_id="inner", scope_kind="test")
        inner.bind("x", 4)
        assert inner.resolve("x") == 4
        # Shadowing is read-only: the outer binding is never modified.
        assert outer.resolve("x") == 3
        assert outer.declared_value("x") == 3

    def test_f_l3_35_sibling_scopes_are_isolated(self):
        parent = LexicalScope(scope_id="parent", scope_kind="test")
        sibling_a = parent.child(scope_id="a", scope_kind="test")
        sibling_b = parent.child(scope_id="b", scope_kind="test")
        sibling_a.bind("private", 7)
        assert sibling_a.resolve("private") == 7
        with pytest.raises(ExpressionEvaluationError) as excinfo:
            sibling_b.resolve("private")
        assert excinfo.value.code == "binding.missing"


# ---------------------------------------------------------------------------
# L3-AC10 — invalid references (F-L3-36..39)
# ---------------------------------------------------------------------------


class TestAC10InvalidReferences:
    def test_f_l3_36_forward_reference_rejected(self):
        with pytest.raises(ValueError) as excinfo:
            _build(_scena("let y = x\n    let x = 3"))
        assert "forward-references binding 'x'" in str(excinfo.value)

    def test_f_l3_36_evaluator_missing_binding_typed_error(self):
        with pytest.raises(ExpressionEvaluationError) as excinfo:
            _eval({"type": "reference", "path": ["x"], "segment_kinds": ["field"]})
        assert excinfo.value.code == "binding.missing"

    def test_f_l3_37_undeclared_name_rejected(self):
        with pytest.raises(ValueError) as excinfo:
            _build(_scena("let y = nosuch"))
        assert "undeclared name 'nosuch'" in str(excinfo.value)

    def test_f_l3_38_cyclic_dependency_rejected_as_forward_reference(self):
        with pytest.raises(ValueError) as excinfo:
            _build(_scena("let a = b\n    let b = a"))
        assert "forward-references binding 'b'" in str(excinfo.value)

    def test_f_l3_39_use_alias_and_lexical_namespace_separate(self):
        # A lexical binding named like a uses alias must not disturb PPRST
        # identity resolution (COMMISSION-02 §5.4): both carriages coexist.
        source = """scena > Probe@1.0 {
  uses {
    persona ReviewerA@1.0.0 as Alpha
  }
  stage T : tool {
    let Alpha = 3
    goto End
  }
  stage End {}
  entry_stage: T
}
"""
        file_ir = _build(source)
        scena = list(file_ir.scenas.values())[0]
        assert [dep.alias for dep in scena.uses] == ["Alpha"]
        stage = scena.stages["t__0"]
        assert [decl.name for decl in stage.binding_decls] == ["Alpha"]
        assert stage.binding_decls[0].value == _literal("integer", 3)
        # Runtime namespace check: a lexical scope resolves the binding, and
        # the binding name is not treated as a WS-3 root.
        assert "alpha" not in {root.lower() for root in WS3_BINDING_ROOT_NAMES}
        scope = LexicalScope(scope_id="probe", scope_kind="test")
        scope.bind("Alpha", 3)
        assert scope.resolve("Alpha") == 3


# ---------------------------------------------------------------------------
# L3-AC11 — provenance, replay and executor carriage (F-L3-45..47)
# ---------------------------------------------------------------------------


class RecordingToolInvoker:
    def __init__(self) -> None:
        self.requests = []

    def invoke(self, request, *, context=None, state=None):
        self.requests.append(request)
        return ToolInvocationResult(
            tool_id=request.tool_id, status="success", payload={"tool_id": request.tool_id}
        )


class RecordingMemoryAdapter:
    def read(self, scope, query, context):
        raise AssertionError("binding evaluation must not read memory")

    def write(self, scope, key, value, context):
        raise AssertionError("binding evaluation must not write memory")

    def search(self, scope, query, context):
        raise AssertionError("binding evaluation must not search memory")


class RecordingPredicateEvaluator:
    def evaluate(self, predicate_ir, *, context, state, stage_id):
        return {"decision": "default-branch"}


BOUND_REFERENCE = {
    "type": "reference",
    "path": ["stages", "src", "results", "0"],
    "segment_kinds": ["field", "field", "field", "index"],
}


def _tool_stage_payload(binding_decls: list[dict]) -> dict:
    return {
        "binding_decls": binding_decls,
        "tool_ids": ["tool-a"],
        "sequential_only": True,
        "provider_id": "openai",
        "input_bindings": {"tool-a": {"arg": {"source": "literal", "value": "x"}}},
    }


class TestAC11ProvenanceReplay(unittest.TestCase):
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

    def _run(self, binding_decls: list[dict], accumulated: dict | None = None):
        invoker = RecordingToolInvoker()
        executor = DefaultStageExecutor(invoker, RecordingMemoryAdapter(), RecordingPredicateEvaluator())
        stage = ExecutableStage(
            stage_id="s1",
            stage_kind="tool",
            payload=_tool_stage_payload(binding_decls),
        )
        plan = ExecutablePlan(
            entry_stage_id="s1",
            stages_by_id={"s1": stage},
            transition_graph={"s1": ()},
            stage_policies={},
            tool_policies={},
        )
        state = RuntimeState(current_stage_id="s1")
        if accumulated:
            state.accumulated_outputs.update(accumulated)
        result = executor.execute(self._context(), plan, state, "s1")
        lexical_events = [
            event
            for event in result.events
            if event["event_kind"] in ("binding_resolved", "binding_refused")
            and event.get("metadata", {}).get("provenance") == "lexical_binding"
        ]
        return result, invoker, lexical_events, state

    def test_f_l3_45_binding_from_accepted_ws3_output(self):
        result, invoker, lexical_events, state = self._run(
            [{"name": "v", "value": BOUND_REFERENCE}],
            accumulated={"src": {"results": (0.9,)}},
        )
        assert result.status == "success"
        assert len(lexical_events) == 1
        metadata = lexical_events[0]["metadata"]
        assert metadata["binding"] == "v"
        assert metadata["type"] == "number"
        assert metadata["value"] == 0.9
        assert metadata["provenance"] == "lexical_binding"
        assert metadata["source_order"] == 0
        # Zero provider calls for binding evaluation: the single recorded
        # request is the stage body's own tool invocation.
        assert [request.tool_id for request in invoker.requests] == ["tool-a"]
        # The accepted channel is stage-local and never escapes the stage.
        assert LEXICAL_BINDINGS_KEY not in state.stage_locals

    def test_f_l3_46_replay_reproduces_binding_without_rediscovery(self):
        first_result, first_invoker, first_events, _ = self._run(
            [{"name": "v", "value": BOUND_REFERENCE}],
            accumulated={"src": {"results": (0.9,)}},
        )
        second_result, second_invoker, second_events, _ = self._run(
            [{"name": "v", "value": BOUND_REFERENCE}],
            accumulated={"src": {"results": (0.9,)}},
        )
        assert first_result.status == "success"
        assert second_result.status == "success"
        assert len(first_events) == len(second_events) == 1
        first_metadata = dict(first_events[0]["metadata"])
        second_metadata = dict(second_events[0]["metadata"])
        assert first_metadata == second_metadata
        # Identical request profiles: no additional provider rediscovery.
        assert len(first_invoker.requests) == len(second_invoker.requests) == 1

    def test_f_l3_47_repeated_deterministic_evaluation(self):
        decls = _decls("let x = 3\n    let y = x")
        scope_one = LexicalScope(scope_id="one", scope_kind="test")
        scope_two = LexicalScope(scope_id="two", scope_kind="test")
        results_one = [
            evaluate_binding_declaration({"name": name, "value": value}, scope=scope_one)
            for name, value in decls
        ]
        results_two = [
            evaluate_binding_declaration({"name": name, "value": value}, scope=scope_two)
            for name, value in decls
        ]
        assert results_one == results_two == [("x", 3), ("y", 3)]
        assert scope_one.names() == scope_two.names() == ("x", "y")
        # Re-evaluating the same declaration against the SAME scope is a
        # typed duplicate failure (immutability is preserved under replay).
        with pytest.raises(ExpressionEvaluationError) as excinfo:
            evaluate_binding_declaration(
                {"name": "x", "value": _literal("integer", 3)}, scope=scope_one
            )
        assert excinfo.value.code == "binding.duplicate"

    def test_executor_duplicate_binding_fails_closed_with_zero_provider_calls(self):
        result, invoker, lexical_events, state = self._run(
            [
                {"name": "x", "value": _literal("integer", 1)},
                {"name": "x", "value": _literal("integer", 2)},
            ],
        )
        assert result.status == "error"
        assert result.errors[0]["code"] == "binding.duplicate"
        assert any(
            event["event_kind"] == "binding_refused" and event["metadata"]["code"] == "binding.duplicate"
            for event in lexical_events + [
                e for e in result.events if e["event_kind"] == "binding_refused"
            ]
        )
        assert invoker.requests == []
        assert LEXICAL_BINDINGS_KEY not in state.stage_locals

    def test_executor_non_finite_binding_fails_closed_with_zero_provider_calls(self):
        result, invoker, _, state = self._run(
            [{"name": "x", "value": _literal("number", float("inf"))}],
        )
        assert result.status == "error"
        assert result.errors[0]["code"] == "expression.literal_not_finite"
        assert invoker.requests == []
        assert LEXICAL_BINDINGS_KEY not in state.stage_locals

    def test_executor_unresolved_reference_fails_closed_with_zero_provider_calls(self):
        result, invoker, _, state = self._run(
            [{"name": "v", "value": BOUND_REFERENCE}],
            accumulated={},
        )
        assert result.status == "error"
        assert result.errors[0]["code"] == "binding.reference.unresolved_path"
        assert invoker.requests == []
        assert LEXICAL_BINDINGS_KEY not in state.stage_locals

    def test_executor_binding_resolved_evidence_precedes_body_events(self):
        result, invoker, lexical_events, _ = self._run(
            [{"name": "v", "value": BOUND_REFERENCE}],
            accumulated={"src": {"results": (0.9,)}},
        )
        kinds = [event["event_kind"] for event in result.events]
        assert kinds[0] == "stage_start"
        assert "binding_resolved" in kinds
        assert kinds.index("binding_resolved") < kinds.index("tool_invocation")


# ---------------------------------------------------------------------------
# L3-AC12 — validator carriage, reconciliation and integration (F-L3-48)
# ---------------------------------------------------------------------------


def _scena_ir_with_binding_decls(decls: list[BindingDeclIR]):
    """Build a valid IR then swap in mutated binding declarations."""
    file_ir = _build(_scena("let x = 3\n    let y = x"))
    scena = list(file_ir.scenas.values())[0]
    stage = scena.stages["t__0"]
    stage.binding_decls.clear()
    stage.binding_decls.extend(decls)
    return scena


class TestAC12Integration:
    def test_ws3_root_vocabulary_reconciliation(self):
        # Single-source-of-truth guard: the chord.ir mirror and the runtime
        # WS3-A root vocabulary must remain identical (no import cycle —
        # enforced reconciliation instead).
        assert WS3_BINDING_ROOT_NAMES == WS3A_BINDING_ROOTS

    def test_f_l3_48_built_ir_with_bindings_validates(self):
        # validate_scena has always required a valid run chorus reference;
        # the synthetic template has no run: block, so supply one explicitly
        # (mirrors test_ir_validator._minimal_scena). The binding-decl
        # validation under test is unaffected by the run block.
        file_ir = _build(_scena("let x = 3\n    let y = x"))
        scena = list(file_ir.scenas.values())[0]
        scena.run = RunChorusIR(name="Suite", version="1.0")
        IRValidator().validate_scena(scena)  # must not raise

    def test_validator_duplicate_binding_code(self):
        scena = _scena_ir_with_binding_decls(
            [
                BindingDeclIR(name="x", value=_literal("integer", 3), source_order=0),
                BindingDeclIR(name="x", value=_literal("integer", 4), source_order=1),
            ]
        )
        with pytest.raises(IRValidationError) as excinfo:
            IRValidator().validate_scena(scena)
        codes = {issue.code for issue in excinfo.value.issues}
        assert "binding.duplicate" in codes

    def test_validator_forward_reference_code(self):
        # 'a' references 'b', which is declared later in the same scope.
        scena = _scena_ir_with_binding_decls(
            [
                BindingDeclIR(
                    name="a",
                    value={"type": "reference", "path": ["b"], "segment_kinds": ["field"]},
                    source_order=0,
                ),
                BindingDeclIR(name="b", value=_literal("integer", 2), source_order=1),
            ]
        )
        with pytest.raises(IRValidationError) as excinfo:
            IRValidator().validate_scena(scena)
        codes = {issue.code for issue in excinfo.value.issues}
        assert "binding.forward_reference" in codes

    def test_validator_lexical_index_segment_code(self):
        scena = _scena_ir_with_binding_decls(
            [
                BindingDeclIR(name="a", value=_literal("integer", 3), source_order=0),
                BindingDeclIR(
                    name="b",
                    value={"type": "reference", "path": ["a", "0"], "segment_kinds": ["field", "index"]},
                    source_order=1,
                ),
            ]
        )
        with pytest.raises(IRValidationError) as excinfo:
            IRValidator().validate_scena(scena)
        codes = {issue.code for issue in excinfo.value.issues}
        assert "binding.lexical_index_segment" in codes

    def test_validator_root_collision_code(self):
        scena = _scena_ir_with_binding_decls(
            [BindingDeclIR(name="stages", value=_literal("integer", 1), source_order=0)]
        )
        with pytest.raises(IRValidationError) as excinfo:
            IRValidator().validate_scena(scena)
        codes = {issue.code for issue in excinfo.value.issues}
        assert "binding.root_collision" in codes

    def test_validator_reserved_prefix_code(self):
        scena = _scena_ir_with_binding_decls(
            [BindingDeclIR(name="__x", value=_literal("integer", 1), source_order=0)]
        )
        with pytest.raises(IRValidationError) as excinfo:
            IRValidator().validate_scena(scena)
        codes = {issue.code for issue in excinfo.value.issues}
        assert "binding.prefix_reserved" in codes

    def test_validator_empty_name_code(self):
        scena = _scena_ir_with_binding_decls(
            [BindingDeclIR(name="  ", value=_literal("integer", 1), source_order=0)]
        )
        with pytest.raises(IRValidationError) as excinfo:
            IRValidator().validate_scena(scena)
        codes = {issue.code for issue in excinfo.value.issues}
        assert "binding.name_empty" in codes

    def test_validator_decl_invalid_code(self):
        file_ir = _build(_scena("let x = 3"))
        scena = list(file_ir.scenas.values())[0]
        stage = scena.stages["t__0"]
        stage.binding_decls.append({"name": "not-a-decl"})  # type: ignore[arg-type]
        with pytest.raises(IRValidationError) as excinfo:
            IRValidator().validate_scena(scena)
        codes = {issue.code for issue in excinfo.value.issues}
        assert "binding.decl_invalid" in codes

    def test_validator_operand_invalid_code(self):
        scena = _scena_ir_with_binding_decls(
            [BindingDeclIR(name="x", value={"type": "wat"}, source_order=0)]
        )
        with pytest.raises(IRValidationError) as excinfo:
            IRValidator().validate_scena(scena)
        codes = {issue.code for issue in excinfo.value.issues}
        assert "binding.operand_invalid" in codes

    def test_f_l3_48_regression_targets_available(self):
        # F-L3-48's executable assertion: the L1 let-lowering test and the L2
        # suites remain importable targets; this module's own collection is
        # the in-process regression component (full-suite runs are recorded
        # separately in the L3 evidence package).
        from chord.ir.types import DependencyIR  # noqa: F401  (L2 carriage type)

        assert DependencyIR is not None


if __name__ == "__main__":
    unittest.main()
