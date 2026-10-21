"""Tests for X.5.1.7 Validation Determinism & Ordering Rules."""

from __future__ import annotations

import unittest

from chorais.scena.ast import MetadataAST, ScenaAST, StageAST, TransitionAST, VersionAST
from chorais.scena.errors import ScenaValidationError
from chorais.scena.validated import ValidatedMetadata, ValidatedStage, ValidatedTransition
from chorais.scena.validation.api import validate_scena
from chorais.scena.validation.context import ValidationContext
from chorais.scena.validation.engine import ValidationEngine
from chorais.scena.validation.passes import DeterminismValidationPass


def _version() -> VersionAST:
    return VersionAST(raw="1.0.0", major=1, minor=0, patch=0)


def _stage(name: str, *, metadata: dict | None = None) -> StageAST:
    return StageAST(name=name, type="persona", config={"kind": "persona"}, metadata=MetadataAST(values=metadata or {}))


def _transition(from_: str, to: str, *, metadata: dict | None = None) -> TransitionAST:
    return TransitionAST(from_=from_, to=to, metadata=MetadataAST(values=metadata or {}))


def _ast(
    *,
    stages: tuple[StageAST, ...] = (),
    transitions: tuple[TransitionAST, ...] = (),
    metadata: dict | None = None,
) -> ScenaAST:
    return ScenaAST(
        name="demo",
        version=_version(),
        stages=stages,
        transitions=transitions,
        metadata=MetadataAST(values=metadata or {}),
    )


class TestX5107PassBasics(unittest.TestCase):
    def test_pass_importable(self) -> None:
        self.assertIsNotNone(DeterminismValidationPass)

    def test_default_engine_registers_determinism_last(self) -> None:
        engine = ValidationEngine.default_engine()
        self.assertEqual(engine.pass_names()[-1], "determinism_validation")
        self.assertIsInstance(engine.passes[-1], DeterminismValidationPass)


class TestX5107StageOrdering(unittest.TestCase):
    def test_stage_ordering_follows_authored_intent(self) -> None:
        # WU-2 §2.2 (S8): authored source_order is the semantics-bearing key;
        # the name is only a deterministic tie-break.
        ast = _ast(stages=(_stage("zeta"), _stage("alpha"), _stage("mid")))
        result = validate_scena(ast)
        self.assertEqual([stage.name for stage in result.stages], ["zeta", "alpha", "mid"])

    def test_stage_indices_are_stable(self) -> None:
        ast = _ast(stages=(_stage("zeta"), _stage("alpha"), _stage("mid")))
        result = validate_scena(ast)
        self.assertEqual([stage.index for stage in result.stages], [0, 1, 2])

    def test_stage_order_follows_ast_declaration_order(self) -> None:
        # WU-2 §2.2 (S8): authored declaration order is ordering intent — two
        # ASTs differing only in declaration order produce differently ordered
        # (but otherwise equivalent) validated output.
        ast1 = _ast(stages=(_stage("b"), _stage("a")))
        ast2 = _ast(stages=(_stage("a"), _stage("b")))
        v1 = validate_scena(ast1)
        v2 = validate_scena(ast2)
        self.assertEqual([stage.name for stage in v1.stages], ["b", "a"])
        self.assertEqual([stage.name for stage in v2.stages], ["a", "b"])
        self.assertNotEqual(v1.to_dict(), v2.to_dict())


class TestX5107TransitionOrdering(unittest.TestCase):
    def test_transition_ordering_follows_authored_intent(self) -> None:
        # WU-2 §2.2 (S8): authored source_order is the semantics-bearing key.
        ast = _ast(
            stages=(_stage("a"), _stage("b"), _stage("c")),
            transitions=(_transition("b", "c"), _transition("a", "c"), _transition("a", "b")),
        )
        result = validate_scena(ast)
        self.assertEqual([(transition.from_, transition.to) for transition in result.transitions], [("b", "c"), ("a", "c"), ("a", "b")])

    def test_transition_indices_are_stable(self) -> None:
        ast = _ast(
            stages=(_stage("a"), _stage("b"), _stage("c")),
            transitions=(_transition("b", "c"), _transition("a", "c"), _transition("a", "b")),
        )
        result = validate_scena(ast)
        self.assertEqual([transition.index for transition in result.transitions], [0, 1, 2])


class TestX5107MetadataOrdering(unittest.TestCase):
    def test_root_metadata_sorted_recursively(self) -> None:
        ctx = ValidationContext.for_ast(_ast())
        ctx.validated_metadata = ValidatedMetadata(values={"z": 1, "a": {"y": 2, "x": 1}})
        DeterminismValidationPass().run(ctx)
        self.assertEqual(list(ctx.validated_metadata.values.keys()), ["a", "z"])
        self.assertEqual(list(ctx.validated_metadata.values["a"].keys()), ["x", "y"])

    def test_metadata_ordering_stable_across_runs(self) -> None:
        ast = _ast(metadata={"z": 1, "a": {"y": 2, "x": 1}})
        result1 = validate_scena(ast)
        result2 = validate_scena(ast)
        self.assertEqual(result1.to_dict(), result2.to_dict())


class TestX5107ErrorOrdering(unittest.TestCase):
    def test_error_ordering_is_stable(self) -> None:
        ast = _ast(
            stages=(_stage("bad name"), _stage("a")),
            transitions=(_transition("a", "missing"),),
            metadata={"engine_version": "1.2.0"},
        )
        r1 = validate_scena(ast)
        r2 = validate_scena(ast)
        self.assertEqual(
            [(err.code, err.severity, err.semantic_path) for err in r1.errors],
            [(err.code, err.severity, err.semantic_path) for err in r2.errors],
        )

    def test_error_ordering_conflict_emits_determinism_warning(self) -> None:
        ctx = ValidationContext.for_ast(_ast())
        ctx.aggregated_errors = (
            ScenaValidationError(code="Z", message="later", ast_path=("scena", "z"), semantic_path="scena.z"),
            ScenaValidationError(code="A", message="earlier", ast_path=("scena", "a"), semantic_path="scena.a"),
        )
        DeterminismValidationPass().run(ctx)
        codes = [err.code for err in ctx.aggregated_errors]
        self.assertIn("SCENA_DETERMINISM_ERROR_ORDERING_CONFLICT", codes)
        self.assertEqual(codes[0], "A")


class TestX5107ConflictDetection(unittest.TestCase):
    def test_duplicate_stage_names_emit_conflict(self) -> None:
        ctx = ValidationContext.for_ast(_ast())
        ctx.validated_stages = (
            ValidatedStage(name="dup", type="persona"),
            ValidatedStage(name="dup", type="persona"),
        )
        DeterminismValidationPass().run(ctx)
        self.assertIn("SCENA_DETERMINISM_STAGE_ORDERING_CONFLICT", [err.code for err in ctx.aggregated_errors])

    def test_duplicate_transitions_emit_conflict(self) -> None:
        ctx = ValidationContext.for_ast(_ast())
        ctx.validated_transitions = (
            ValidatedTransition(from_="a", to="b"),
            ValidatedTransition(from_="a", to="b"),
        )
        DeterminismValidationPass().run(ctx)
        self.assertIn("SCENA_DETERMINISM_TRANSITION_ORDERING_CONFLICT", [err.code for err in ctx.aggregated_errors])

    def test_metadata_reordering_emits_conflict_warning(self) -> None:
        ctx = ValidationContext.for_ast(_ast())
        ctx.validated_metadata = ValidatedMetadata(values={"z": 1, "a": 2})
        DeterminismValidationPass().run(ctx)
        self.assertIn("SCENA_DETERMINISM_METADATA_ORDERING_CONFLICT", [err.code for err in ctx.aggregated_errors])


class TestX5107DeterministicScenaOutput(unittest.TestCase):
    def test_identical_asts_produce_identical_validated_scenas(self) -> None:
        ast = _ast(
            stages=(_stage("b"), _stage("a")),
            transitions=(_transition("b", "a"), _transition("a", "b")),
            metadata={"engine_version": "1.0.0", "z": 1, "a": 2},
        )
        self.assertEqual(validate_scena(ast).to_dict(), validate_scena(ast).to_dict())

    def test_dict_insertion_order_does_not_change_output(self) -> None:
        ast1 = _ast(metadata={"engine_version": "1.0.0", "z": 1, "a": 2})
        ast2 = _ast(metadata={"a": 2, "engine_version": "1.0.0", "z": 1})
        self.assertEqual(validate_scena(ast1).to_dict(), validate_scena(ast2).to_dict())


if __name__ == "__main__":
    unittest.main()
