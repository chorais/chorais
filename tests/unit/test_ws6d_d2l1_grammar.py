"""WS6-D D2-L1 consolidated grammar acceptance tests (COMMISSION-02 §6.5).

Each test class evidences one L1 acceptance gate (L1-AC01..L1-AC10) from
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-
PARSER-REGENERATION-COMMISSION-02 §6.5. A PASS establishes that the
authorised syntax parses into the accepted AST/IR representations and that
unsupported execution remains fail-closed; it is not behavioural acceptance
of the D2-L2..L5 runtime contracts.

Run from repo root:  pytest tests/unit/test_ws6d_d2l1_grammar.py -v
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from chord.errors import ChordParseError
from chord.ir.builder import IRBuilder
from chord.ir.validator import IRValidator
from chord.parser.ast import parse_chord_text

REPO_ROOT = Path(__file__).resolve().parents[2]
SMOKE_FIXTURE = REPO_ROOT / "tests/fixtures/ws6d/d2l1_smoke.chord"
FB02_FIXTURE = REPO_ROOT / "tests/fixtures/runtime/ws3b/fb02_quorum_selected_results.chord"

SCENA_TEMPLATE = """scena > Probe@1.0 {{
  stage T : tool {{
{body}
  }}
  entry_stage: T
}}
"""


def _parse(source: str):
    return parse_chord_text(source)


def _build(source: str):
    return IRBuilder().build_file_ir(_parse(source))


def _walk(node, pred):
    """Yield (path, dict) for every dict in the AST tree matching pred."""
    if isinstance(node, dict):
        if pred(node):
            yield node
        for value in node.values():
            yield from _walk(value, pred)
    elif isinstance(node, list):
        for item in node:
            yield from _walk(item, pred)


def _find_one(source: str, pred):
    hits = list(_walk(_parse(source), pred))
    assert hits, "expected exactly >=1 matching AST node"
    return hits[0]


def _smoke_ast():
    return _parse(SMOKE_FIXTURE.read_text())


def _scena(body: str) -> str:
    return SCENA_TEMPLATE.format(body=body)


# ---------------------------------------------------------------------------
# L1-AC01 — strategy map-key parses correctly
# ---------------------------------------------------------------------------


class TestAC01StrategyMapKey:
    def test_strategy_reserved_token_accepted_as_map_key(self):
        source = """
cluster > config C@1.0.0 {
  consensus_behaviour {
    collective_decision {
      conflict_resolution {
        strategy: "fail_explicit"
      }
    }
  }
}
"""
        node = _find_one(source, lambda n: isinstance(n, dict) and "strategy" in n)
        assert node["strategy"] == "fail_explicit"

    def test_smoke_fixture_carries_strategy_value(self):
        hits = list(_walk(_smoke_ast(), lambda n: isinstance(n, dict) and "strategy" in n))
        assert hits and hits[0]["strategy"] == "fail_explicit"

    def test_newly_reserved_keywords_as_argument_names_unchanged(self):
        # No blanket keyword relaxation: newly reserved tokens (let, if, else,
        # where, select, policy) are admitted in argument-name and map-key
        # positions through the SAME pre-existing keyword mechanism as
        # 'strategy' (mapKey word-literal set), resolving to plain string
        # keys. This is pre-existing behaviour, not a D2-L1 relaxation.
        source = _scena('    tool greet(if: "x", let: "y")')
        inv = _find_one(source, lambda n: isinstance(n, dict) and "arguments" in n)
        assert inv["arguments"] == {"if": "x", "let": "y"}


# ---------------------------------------------------------------------------
# L1-AC02 — predicate-filtered uses parses
# ---------------------------------------------------------------------------


class TestAC02PredicateFilteredUses:
    def test_predicate_clause_carried_as_typed_expression(self):
        source = """
scena > P@1.0 {
  uses {
    persona ReviewerA@1.0.0 where verdict == "yes" as Alpha
  }
  stage T : tool {
    goto End
  }
  stage End {}
  entry_stage: T
}
"""
        entry = _find_one(
            source,
            lambda n: isinstance(n, dict) and n.get("type") == "persona" and n.get("predicate") is not None,
        )
        pred = entry["predicate"]
        assert pred["type"] == "expression"
        assert pred["op"] == "=="
        assert pred["operands"][0]["type"] == "reference"
        assert pred["operands"][1] == {"type": "literal", "value_type": "string", "value": "yes"}

    def test_predicate_boolean_and_compound_forms_parse(self):
        for clause in (
            'persona ReviewerA@1.0.0 where capability == "review" as A',
            'persona ReviewerA@1.0.0 where score >= 0.75 as A',
            'persona ReviewerA@1.0.0 where active == true and score >= 0.5 as A',
        ):
            source = f"""
scena > P@1.0 {{
  uses {{
    {clause}
  }}
  stage T : tool {{
    goto End
  }}
  stage End {{}}
  entry_stage: T
}}
"""
            entry = _find_one(
                source,
                lambda n: isinstance(n, dict) and n.get("type") == "persona" and n.get("predicate") is not None,
            )
            assert entry["predicate"]["type"] == "expression"


# ---------------------------------------------------------------------------
# L1-AC03 — versioned selection-policy references parse
# ---------------------------------------------------------------------------


class TestAC03SelectionPolicyReference:
    def test_select_policy_clause_carried(self):
        source = """
scena > P@1.0 {
  uses {
    persona ReviewerA@1.0.0 select policy "highest_compatible" as Alpha
  }
  stage T : tool {
    goto End
  }
  stage End {}
  entry_stage: T
}
"""
        entry = _find_one(
            source,
            lambda n: isinstance(n, dict) and n.get("type") == "persona" and n.get("select_policy") is not None,
        )
        assert entry["select_policy"] == "highest_compatible"

    def test_policy_and_predicate_combined_parse(self):
        source = """
scena > P@1.0 {
  uses {
    persona ReviewerA@1.0.0 where verdict == "yes" select policy "highest_compatible" as Alpha
  }
  stage T : tool {
    goto End
  }
  stage End {}
  entry_stage: T
}
"""
        entry = _find_one(
            source,
            lambda n: isinstance(n, dict) and n.get("type") == "persona",
        )
        assert entry["predicate"] is not None
        assert entry["select_policy"] == "highest_compatible"


# ---------------------------------------------------------------------------
# L1-AC04 — let parses into BindingDeclAST
# ---------------------------------------------------------------------------


class TestAC04LetGrammar:
    def test_let_literal_number(self):
        source = _scena("    let threshold = 0.75")
        decl = _find_one(source, lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
        assert decl["name"] == "threshold"
        assert decl["value"]["type"] == "literal"
        assert decl["value"]["value_type"] == "number"
        assert decl["value"]["value"] == 0.75

    def test_let_integer_string_boolean_null_literals(self):
        # NOTE: the Chord null literal is spelled 'null'; 'nil' is an existing
        # mapKey word and resolves as a reference root (recorded deviation).
        for text, vtype, value in [
            ("3", "integer", 3),
            ('"x"', "string", "x"),
            ("true", "boolean", True),
            ("null", "null", None),
        ]:
            source = _scena(f"    let v = {text}")
            decl = _find_one(source, lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
            assert decl["value"]["value_type"] == vtype, text
            assert decl["value"]["value"] == value, text

    def test_nil_word_is_reference_not_null_literal(self):
        # Recorded finding (L1): 'nil' resolves as a reference root via the
        # existing mapKey word set; the null literal spelling is 'null'.
        source = _scena("    let v = nil")
        decl = _find_one(source, lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
        assert decl["value"] == {"type": "reference", "path": ["nil"], "segment_kinds": ["field"]}

    def test_let_reference_value_preserves_segment_kinds(self):
        source = _scena("    let first = stages.T.results[0]")
        decl = _find_one(source, lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
        assert decl["value"]["type"] == "reference"
        assert decl["value"]["path"] == ["stages", "T", "results", "0"]
        assert decl["value"]["segment_kinds"] == ["field", "field", "field", "index"]


# ---------------------------------------------------------------------------
# L1-AC05 — typed expressions parse into bounded expression nodes
# ---------------------------------------------------------------------------


class TestAC05TypedExpressions:
    @pytest.mark.parametrize(
        "expr,op",
        [("a == b", "=="), ("a != b", "!="), ("a < b", "<"), ("a <= b", "<="), ("a > b", ">"), ("a >= b", ">=")],
    )
    def test_comparison_operators(self, expr, op):
        source = _scena(f"    let v = {expr}")
        decl = _find_one(source, lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
        assert decl["value"]["type"] == "expression"
        assert decl["value"]["op"] == op

    def test_boolean_operators_and_grouping(self):
        source = _scena('    let v = (a == "x" and b != nil) or not c')
        decl = _find_one(source, lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
        assert decl["value"]["type"] == "expression"
        assert decl["value"]["op"] == "or"

    def test_no_arithmetic_operators(self):
        for expr in ("a + b", "a - b", "a * b", "a / b"):
            with pytest.raises(ChordParseError):
                _parse(_scena(f"    let v = {expr}"))

    @pytest.mark.parametrize(
        "text,vtype",
        [("1", "integer"), ("0.8", "number"), ('"s"', "string"), ("true", "boolean"), ("null", "null")],
    )
    def test_scalar_literal_types(self, text, vtype):
        source = _scena(f"    let v = {text}")
        decl = _find_one(source, lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
        assert decl["value"]["value_type"] == vtype

    def test_complexity_depth_ceiling_fails_closed(self):
        # >8 chained not-operators exceed the AST depth ceiling (a 9-not chain
        # reaches depth 8 and is accepted; 10 nots reach depth 9 and fail).
        expr = " ".join(["not"] * 10) + "true"
        with pytest.raises(ChordParseError, match="complexity"):
            _parse(_scena(f"    let v = {expr}"))

    def test_complexity_depth_at_ceiling_accepted(self):
        expr = " ".join(["not"] * 9) + "true"
        decl = _find_one(_scena(f"    let v = {expr}"), lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
        assert decl["value"]["op"] == "not"

    def test_complexity_operand_ceiling_fails_closed(self):
        # >32 operands in one and-chain exceed the operand ceiling.
        expr = " and ".join(["true"] * 33)
        with pytest.raises(ChordParseError, match="complexity"):
            _parse(_scena(f"    let v = {expr}"))


# ---------------------------------------------------------------------------
# L1-AC06 — if / else parses into ConditionalAST
# ---------------------------------------------------------------------------


class TestAC06IfElseGrammar:
    def test_if_else_carried(self):
        source = _scena(
            "    if threshold >= 0.75 {\n"
            '      tool greet(value: "high")\n'
            "    } else {\n"
            '      tool greet(value: "low")\n'
            "    }"
        )
        cond = _find_one(source, lambda n: isinstance(n, dict) and n.get("type") == "if_statement")
        assert cond["condition"]["op"] == ">="
        assert cond["then_branch"] and cond["else_branch"]

    def test_if_without_else(self):
        source = _scena('    if flag {\n      tool greet(value: "x")\n    }')
        cond = _find_one(source, lambda n: isinstance(n, dict) and n.get("type") == "if_statement")
        assert cond["condition"]["type"] == "reference"
        assert cond["then_branch"]
        assert "else_branch" not in cond

    def test_branch_bodies_admit_only_invocations_and_bindings(self):
        # goto/with/as are excluded from branch bodies at grammar level (LANG-D07).
        source = _scena("    if flag {\n      goto End\n    }")
        with pytest.raises(ChordParseError):
            _parse(source)


# ---------------------------------------------------------------------------
# L1-AC07 — literal bracket indexing parses and agrees with numeric segments
# ---------------------------------------------------------------------------


class TestAC07LiteralBracketIndexing:
    def test_bracket_index_segment_kinds(self):
        source = _scena("    let first = a.b[0].c")
        decl = _find_one(source, lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
        assert decl["value"]["segment_kinds"] == ["field", "field", "index", "field"]
        assert decl["value"]["path"] == ["a", "b", "0", "c"]

    def test_nested_bracket_and_field_traversal(self):
        source = _scena("    let v = a.b[0].items[2].value")
        decl = _find_one(source, lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
        assert decl["value"]["path"] == ["a", "b", "0", "items", "2", "value"]
        assert decl["value"]["segment_kinds"] == ["field", "field", "index", "field", "index", "field"]

    def test_bracket_form_agrees_with_numeric_segment_interpolation(self):
        # Numeric-segment references (a.b.0.c) are an interpolation-string
        # surface; bracket form (a.b[0].c) is the code-reference surface.
        # Both must resolve to the same typed path.
        bracket = _find_one(_scena("    let v = a.b[0].c"), lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
        assert bracket["value"]["path"] == ["a", "b", "0", "c"]
        file_ir = _build(_scena('    tool greet(name: "${a.b.0.c}")'))
        stage = list(file_ir.scenas.values())[0].stages["t__0"]
        arg = stage.invocations[0].arguments["name"]
        assert arg.parts[0].reference.path == ["a", "b", "0", "c"]

    def test_numeric_segment_reference_is_not_parseable_in_code_position(self):
        # Recorded finding (L1): bare numeric segments after a dot are not
        # mapKey tokens in code-reference position; bracket indexing is the
        # authorised code-surface form.
        with pytest.raises(ChordParseError):
            _parse(_scena("    let v = a.b.0.c"))

    def test_fractional_index_fails_at_parse(self):
        with pytest.raises(ChordParseError, match="malformed literal index"):
            _parse(_scena("    let v = a.b[0.5].c"))

    def test_negative_index_is_graduated_computed_operand(self):
        """WS-LE LE-M1 graduation (attributed): the computed-index
        expression branch admits signed numeric literals, so ``a.b[-1].c``
        parses as a computed-index reference carrying a literal ``-1``
        operand; the negative index fails at typed evaluation with
        ``binding.index.negative_rejected`` (evaluated by the stage
        executor). The malformed-literal gate remains parse-time for
        fractional and empty literal bracket forms."""
        ast = _parse(_scena("    let v = a.b[-1].c"))
        decls = [
            node
            for node in _walk(ast, lambda n: isinstance(n, dict) and n.get("type") == "binding_decl")
            if isinstance(node, dict)
        ]
        assert len(decls) == 1
        value = decls[0]["value"]
        assert value["segment_kinds"] == ["field", "field", "computed_index", "field"]
        assert value["index_operands"][2] == {
            "type": "literal",
            "value_type": "integer",
            "value": -1,
        }

    def test_leading_zero_index_fails_at_validation(self):
        # [01] parses (integer literal) and is rejected by the validator as
        # reference.index_leading_zero — exactly once, on the ReferenceIR
        # path. Carrier: interpolation string argument (plain args collapse to
        # StringIR; let RHS fails closed at the builder before validation).
        file_ir = _build(_scena('    tool greet(name: "${a.b.01.c}")'))
        stage = list(file_ir.scenas.values())[0].stages["t__0"]
        arg = stage.invocations[0].arguments["name"]
        issues = []
        IRValidator()._validate_value_ir(issues, "test", arg)
        flagged = [i for i in issues if i.code == "reference.index_leading_zero"]
        assert len(flagged) == 1
        assert flagged[0].path.endswith("path[2]")


# ---------------------------------------------------------------------------
# L1-AC08 — existing language fixtures remain compatible
# ---------------------------------------------------------------------------


class TestAC08ExistingFixtureCompatibility:
    def test_smoke_fixture_parses(self):
        ast = _smoke_ast()
        assert ast.get("scenas") or ast.get("declarations")

    def test_fb02_quorum_fixture_unchanged(self):
        # ws3b fan-out stage with per-item 'tool' prefixes must remain valid.
        ast = _parse(FB02_FIXTURE.read_text())
        assert ast
        # Stage-level structure intact: Fan stage with three tool invocations.
        hits = [
            n
            for n in _walk(ast, lambda n: isinstance(n, dict) and n.get("name") == "Fan")
            if isinstance(n, dict)
        ]
        assert hits

    def test_existing_runtime_fixture_corpus_still_parses(self):
        corpus_dir = REPO_ROOT / "tests/fixtures/runtime/ws3b"
        chord_files = sorted(corpus_dir.glob("*.chord"))
        assert chord_files
        for path in chord_files:
            parse_chord_text(path.read_text())


# ---------------------------------------------------------------------------
# L1-AC09 — parser regeneration and grammar reconciliation guards
# ---------------------------------------------------------------------------


class TestAC09ParserRegenerationGuards:
    def test_g3_reserved_words_pin_digest(self):
        import hashlib
        import json

        # Pin advanced additively under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M2-
        # IMMUTABLE-DEFINE-PUBLICATION-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-
        # 01 §8: the reserved-word guard gains the authored ``define``
        # publication keyword (113 → 114 words; no existing word removed).
        # Pin advanced again under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M3-BOUNDED-
        # ITERATION-AND-WITH-REALISATION-IMPLEMENTATION-COMMISSION-01 §19: the
        # reserved-word guard gains the authored ``for``/``each``/``in``
        # bounded-iteration keywords (114 → 117 words; no existing word
        # removed).
        # Pin advanced again under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-AUTHORED-
        # ERROR-STAGE-AND-ON-ERROR-INTEGRATION-COMMISSION-01 §21: the
        # reserved-word guard gains the authored ``error`` stage-anchor
        # keyword (117 → 118 words; no existing word removed; error joins
        # KeyWord/mapKey so the error.* diagnostic-root reference contract
        # and keyword-surface authoring are preserved).
        pin_bytes = (REPO_ROOT / "spec/grammar-guards-reserved-words.pin").read_bytes()
        assert hashlib.sha256(pin_bytes).hexdigest() == (
            "7b54775cde5f7543090f2622d17af786feedaa8d574388a98bc57a8e1dec546a"
        )
        pin = json.loads(pin_bytes)
        assert pin["guard"] == "G3-reserved-words"
        assert len(pin["words"]) == 118
        assert "error" in pin["words"]

    def test_generated_parser_present_and_versioned(self):
        from chord.parser.generated.ChordParser import ChordParser
        from chord.parser.generated.ChordLexer import ChordLexer

        assert ChordParser is not None and ChordLexer is not None
        generated = REPO_ROOT / "chord/parser/generated"
        for name in ("ChordParser.py", "ChordLexer.py", "ast_model_v2.py"):
            assert (generated / name).is_file()

    def test_grammar_specification_reconciles(self):
        import subprocess

        result = subprocess.run(
            ["python", "scripts/reconcile_grammar.py"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            timeout=120,
        )
        assert "RESULT: PASS" in result.stdout, result.stdout + result.stderr


# ---------------------------------------------------------------------------
# L1-AC10 — unsupported execution remains fail-closed
# ---------------------------------------------------------------------------


class TestAC10FailClosedGates:
    # WS6-D D2-L3 supersession (written attribution).
    #
    # The gate below originally asserted that ``let`` bindings fail closed
    # at lowering ("not executable in D2-L1"). The D2-L3 checkpoint
    # disposition (COMMISSION-02 §8) accepted the immutable lexical binding
    # and typed-expression runtime contracts, so lowering now constructs
    # BindingDeclIR carriage and the runtime evaluator is exercised in
    # tests/unit/test_ws6d_d2l3_expressions.py.
    #
    # WS6-D D2-L4 supersession (written attribution): the if/else
    # fail-closed gate below originally asserted that conditional execution
    # remains unimplemented ("not executable in D2-L3"). The D2-L4
    # commission (COMMISSION-02 §§9–11) authorised deterministic if/else
    # execution, so lowering now constructs ConditionalIR carriage and the
    # runtime evaluator is exercised in
    # tests/unit/test_ws6d_d2l4_conditionals.py.
    def test_let_binding_lowered_at_l3(self):
        # D2-L3: authored let bindings lower into BindingDeclIR carriage
        # (typed value operand, deterministic source order) instead of
        # failing closed; runtime evaluation evidence is the L3 suite.
        file_ir = _build(_scena("    let threshold = 0.75\n    goto End"))
        stage = list(file_ir.scenas.values())[0].stages["t__0"]
        assert [d.name for d in stage.binding_decls] == ["threshold"]
        assert stage.binding_decls[0].value["type"] == "literal"

    def test_if_else_carriages_at_l4(self):
        # D2-L4: authored if/else lowers into ConditionalIR carriage
        # (typed condition operand, branch statement lists, source order);
        # Boolean-only conditional admissibility and branch-isolation
        # runtime evidence is the L4 suite.
        file_ir = _build(_scena('    if true {\n      tool greet(value: "x")\n    }'))
        stage = list(file_ir.scenas.values())[0].stages["t__0"]
        assert len(stage.if_statements) == 1
        conditional = stage.if_statements[0]
        assert conditional.condition["type"] == "literal"
        assert conditional.condition["value_type"] == "boolean"
        assert conditional.condition["value"] is True
        assert conditional.then_branch is not None
        assert conditional.else_branch is None
        assert conditional.source_order == 0

    # ------------------------------------------------------------------
    # WS6-D D2-L2 supersession (written attribution).
    #
    # The two gates below originally asserted that predicate-filtered and
    # selection-policy uses entries fail closed at lowering while their
    # runtime contracts were deferred (L1-AC10). The D2-L2 checkpoint
    # disposition (COMMISSION-02 §7) accepted those runtime contracts, so
    # lowering now carriages the typed predicate and versioned policy
    # reference instead of rejecting them; resolution semantics are
    # evidenced in tests/unit/test_ws6d_d2l2_uses.py. The let/if fail-closed
    # gates further below remain binding and untouched: their runtime
    # milestones (D2-L3/L4) are still pending.
    # ------------------------------------------------------------------

    def test_predicate_filtered_uses_carriages_at_l2(self):
        source = """
scena > P@1.0 {
  uses {
    persona ReviewerA@1.0.0 where verdict == "yes" as Alpha
  }
  stage T : tool {
    goto End
  }
  stage End {}
  entry_stage: T
}
"""
        file_ir = _build(source)
        dep = file_ir.scenas["P@1.0"].uses[0]
        assert dep.predicate is not None
        assert dep.predicate["type"] == "expression"
        assert dep.predicate["op"] == "=="

    def test_selection_policy_uses_carriages_at_l2(self):
        source = """
scena > P@1.0 {
  uses {
    persona ReviewerA@1.0.0 select policy "highest_compatible@1.0" as Alpha
  }
  stage T : tool {
    goto End
  }
  stage End {}
  entry_stage: T
}
"""
        file_ir = _build(source)
        dep = file_ir.scenas["P@1.0"].uses[0]
        assert dep.select_policy == "highest_compatible@1.0"
        assert dep.predicate is None

    def test_unversioned_selection_policy_still_fails_closed(self):
        # Carriage accepts only versioned policy references; an unversioned
        # string is rejected explicitly at lowering (L2-AC04/L2-AC05).
        source = """
scena > P@1.0 {
  uses {
    persona ReviewerA@1.0.0 select policy "highest_compatible" as Alpha
  }
  stage T : tool {
    goto End
  }
  stage End {}
  entry_stage: T
}
"""
        with pytest.raises(ValueError, match="versioned"):
            _build(source)

    def test_successful_parse_is_not_execution_authorisation(self):
        # Parse succeeds for every authorised D2 syntax shape, but lowering
        # rejects every construct whose runtime contract is deferred.
        #
        # WS6-D D2-L4 supersession (written attribution): the smoke
        # fixture's let bindings (D2-L3) and if/else (D2-L4) now lower
        # successfully, so the fail-closed if/else gate no longer fires.
        # The remaining lowering failure is the fixture's pre-existing
        # unversioned selection-policy reference ``highest_compatible``
        # (L2 gate, masked until now by the if/else gate). Fixture
        # re-authoring is diagnostic-only and remains Authority-reserved;
        # the versioned-policy carriage requirement is evidenced in
        # tests/unit/test_ws6d_d2l2_uses.py.
        parsed = _parse(SMOKE_FIXTURE.read_text())
        assert parsed
        with pytest.raises(ValueError, match="versioned reference"):
            _build(SMOKE_FIXTURE.read_text())
