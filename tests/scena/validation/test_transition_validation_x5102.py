"""Tests for X.5.1.2 Transition Validation Rules."""

from __future__ import annotations

import unittest

from chorais.scena.ast import MetadataAST, ScenaAST, StageAST, TransitionAST, VersionAST
from chorais.scena.validation.context import ValidationContext
from chorais.scena.validation.engine import ValidationEngine
from chorais.scena.validation.passes import TransitionValidationPass
from chorais.scena.validation.passes.transition_validation import validate_condition_syntax


def _version() -> VersionAST:
    return VersionAST(raw="1.0.0", major=1, minor=0, patch=0)


def _stage(name: str, type_: str, *, kind: str | None = None) -> StageAST:
    cfg = {"kind": kind} if kind else {}
    return StageAST(name=name, type=type_, config=cfg)


def _transition(
    from_: str,
    to: str,
    *,
    condition: str | None = None,
    metadata: dict | None = None,
) -> TransitionAST:
    return TransitionAST(
        from_=from_,
        to=to,
        condition=condition,
        metadata=MetadataAST(values=metadata or {}),
    )


def _ast(stages: tuple[StageAST, ...], transitions: tuple[TransitionAST, ...]) -> ScenaAST:
    return ScenaAST(name="demo", version=_version(), stages=stages, transitions=transitions)


class TestX5102TransitionPassBasics(unittest.TestCase):
    def test_transition_validation_pass_importable(self) -> None:
        self.assertIsNotNone(TransitionValidationPass)

    def test_default_engine_registers_transition_validation_pass(self) -> None:
        engine = ValidationEngine.default_engine()
        self.assertEqual(engine.pass_names()[1], "transition_validation")
        self.assertIsInstance(engine.passes[1], TransitionValidationPass)


class TestX5102EndpointValidation(unittest.TestCase):
    def test_unknown_from_stage(self) -> None:
        ast = _ast((_stage("b", "persona"),), (_transition("missing", "b"),))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_TRANSITION_UNKNOWN_FROM_STAGE", [e.code for e in result.errors])

    def test_unknown_to_stage(self) -> None:
        ast = _ast((_stage("a", "persona"),), (_transition("a", "missing"),))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_TRANSITION_UNKNOWN_TO_STAGE", [e.code for e in result.errors])

    def test_transition_between_different_stage_types_is_legal(self) -> None:
        # J.3 4B.2 governance clarification (2026-09-22): transition legality is
        # by edge kind, not kind equality. A persona -> cluster transition is
        # legal; SCENA_TRANSITION_TYPE_MISMATCH no longer exists.
        stages = (_stage("a", "persona"), _stage("b", "cluster"))
        ast = _ast(stages, (_transition("a", "b"),))
        result = ValidationEngine.default_engine().run(ast)
        codes = [e.code for e in result.errors]
        self.assertNotIn("SCENA_TRANSITION_TYPE_MISMATCH", codes)
        self.assertNotIn("SCENA_TRANSITION_ILLEGAL", codes)

    def test_provider_stage_transitions_are_legal(self) -> None:
        # A3/R5 (WU-2 §4.1; ADR-0094 Open Item 2): "provider" is a retained
        # stage category and never gates a transition — the old category-
        # membership legality set flagged provider→X edges (recorded defect).
        stages = (_stage("a", "provider"), _stage("b", "provider"))
        ast = _ast(stages, (_transition("a", "b"),))
        result = ValidationEngine.default_engine().run(ast)
        self.assertNotIn("SCENA_TRANSITION_ILLEGAL", [e.code for e in result.errors])

    def test_illegal_transition_kind_is_flagged(self) -> None:
        # A3/R5: edge-kind legality — unknown authored kinds are illegal.
        stages = (_stage("a", "persona"), _stage("b", "persona"))
        ast = _ast(stages, (_transition("a", "b"),))
        # Hand-build the AST transition with an out-of-vocabulary kind.
        from chorais.scena.ast import TransitionAST as _T

        bad = _T(from_="a", to="b", kind="bogus")
        ast = _ast(stages, (bad,))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_TRANSITION_ILLEGAL", [e.code for e in result.errors])


class TestX5102ConditionValidation(unittest.TestCase):
    def test_validate_condition_syntax_accepts_valid_expression(self) -> None:
        ok, msg = validate_condition_syntax("metadata.score > 0 && stage.alpha == 1")
        self.assertTrue(ok)
        self.assertIsNone(msg)

    def test_validate_condition_syntax_rejects_invalid_chars(self) -> None:
        ok, msg = validate_condition_syntax("x > 1; drop table")
        self.assertFalse(ok)
        self.assertIsNotNone(msg)

    def test_empty_condition_invalid(self) -> None:
        stages = (_stage("a", "persona"), _stage("b", "persona"))
        ast = _ast(stages, (_transition("a", "b", condition="   "),))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_TRANSITION_INVALID_CONDITION", [e.code for e in result.errors])

    def test_condition_syntax_error(self) -> None:
        stages = (_stage("a", "persona"), _stage("b", "persona"))
        ast = _ast(stages, (_transition("a", "b", condition="(x > 1"),))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_TRANSITION_CONDITION_SYNTAX_ERROR", [e.code for e in result.errors])

    def test_condition_unknown_stage_reference(self) -> None:
        stages = (_stage("a", "persona"), _stage("b", "persona"))
        ast = _ast(stages, (_transition("a", "b", condition="stage.ghost == 1"),))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn(
            "SCENA_TRANSITION_CONDITION_UNKNOWN_REFERENCE",
            [e.code for e in result.errors],
        )

    def test_valid_condition_no_condition_errors(self) -> None:
        stages = (_stage("a", "persona"), _stage("b", "persona"))
        ast = _ast(stages, (_transition("a", "b", condition="stage.a != stage.b"),))
        result = ValidationEngine.default_engine().run(ast)
        condition_errors = {
            "SCENA_TRANSITION_INVALID_CONDITION",
            "SCENA_TRANSITION_CONDITION_SYNTAX_ERROR",
            "SCENA_TRANSITION_CONDITION_UNKNOWN_REFERENCE",
        }
        self.assertFalse(any(e.code in condition_errors for e in result.errors))


class TestX5102MetadataValidation(unittest.TestCase):
    def test_transition_metadata_type_mismatch(self) -> None:
        stages = (_stage("a", "persona"), _stage("b", "persona"))
        transitions = (_transition("a", "b", metadata={"priority": "high"}),)
        ast = _ast(stages, transitions)
        schemas = {
            "transition.metadata": {
                "properties": {"priority": {"type": "number"}},
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn(
            "SCENA_TRANSITION_METADATA_TYPE_MISMATCH",
            [e.code for e in result.errors],
        )

    def test_transition_metadata_invalid_schema(self) -> None:
        stages = (_stage("a", "persona"), _stage("b", "persona"))
        transitions = (_transition("a", "b", metadata={}),)
        ast = _ast(stages, transitions)
        schemas = {
            "transition.metadata": {
                "required": ["owner"],
                "properties": {"owner": {"type": "string"}},
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_TRANSITION_METADATA_INVALID", [e.code for e in result.errors])


class TestX5102ValidatedTransitionConstruction(unittest.TestCase):
    def test_transition_mapping(self) -> None:
        stages = (_stage("a", "persona"), _stage("b", "persona"))
        transitions = (_transition("a", "b", condition="x == 1"),)
        ast = _ast(stages, transitions)
        result = ValidationEngine.default_engine().run(ast)
        self.assertEqual(len(result.transitions), 1)
        self.assertEqual(result.transitions[0].from_, "a")
        self.assertEqual(result.transitions[0].to, "b")
        self.assertEqual(result.transitions[0].condition, "x == 1")

    def test_transition_error_attached(self) -> None:
        stages = (_stage("a", "persona"),)
        transitions = (_transition("a", "missing"),)
        ast = _ast(stages, transitions)
        result = ValidationEngine.default_engine().run(ast)
        self.assertFalse(result.transitions[0].is_valid)
        self.assertIsNotNone(result.transitions[0].error)

    def test_transition_metadata_attached(self) -> None:
        stages = (_stage("a", "persona"), _stage("b", "persona"))
        transitions = (_transition("a", "b", metadata={"owner": "team"}),)
        ast = _ast(stages, transitions)
        result = ValidationEngine.default_engine().run(ast)
        self.assertEqual(dict(result.transitions[0].metadata.values), {"owner": "team"})


class TestX5102Determinism(unittest.TestCase):
    def test_transition_ordering_stable(self) -> None:
        stages = (
            _stage("a", "persona"),
            _stage("b", "persona"),
            _stage("c", "persona"),
        )
        transitions = (
            _transition("b", "c"),
            _transition("a", "c"),
            _transition("a", "b"),
        )
        ast = _ast(stages, transitions)
        result = ValidationEngine.default_engine().run(ast)
        # WU-2 §2.2 (S8): authored position is the ordering intent — the
        # (from_, to) pair is only a deterministic tie-break.
        self.assertEqual(
            [(t.from_, t.to) for t in result.transitions],
            [("b", "c"), ("a", "c"), ("a", "b")],
        )

    def test_error_ordering_stable(self) -> None:
        stages = (_stage("a", "persona"),)
        transitions = (_transition("a", "missing"), _transition("missing", "a"))
        ast = _ast(stages, transitions)
        r1 = ValidationEngine.default_engine().run(ast)
        r2 = ValidationEngine.default_engine().run(ast)
        self.assertEqual(
            [(e.code, e.message, e.ast_path) for e in r1.errors],
            [(e.code, e.message, e.ast_path) for e in r2.errors],
        )

    def test_validated_scena_stable(self) -> None:
        stages = (_stage("a", "persona"), _stage("b", "persona"))
        transitions = (_transition("a", "b", condition="stage.a != stage.b"),)
        ast = _ast(stages, transitions)
        r1 = ValidationEngine.default_engine().run(ast)
        r2 = ValidationEngine.default_engine().run(ast)
        self.assertEqual(r1.to_dict(), r2.to_dict())


class TestX5102ContextAttachment(unittest.TestCase):
    def test_pass_populates_transition_index(self) -> None:
        stages = (_stage("a", "persona"), _stage("b", "persona"))
        transitions = (_transition("b", "a"), _transition("a", "b"))
        ast = _ast(stages, transitions)
        ctx = ValidationContext.for_ast(ast)
        TransitionValidationPass().run(ctx)
        # WU-2 §2.2 (S8): authored order preserved.
        self.assertEqual(
            list(ctx.transition_index.keys()),
            ["b:a", "a:b"],
        )


if __name__ == "__main__":
    unittest.main()
