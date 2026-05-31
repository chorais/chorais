"""Tests for X.5.1.6 Validation Error Aggregation & Mapping."""

from __future__ import annotations

import unittest

from chorais.scena.ast import ExpansionAST, MetadataAST, OverlayAST, ScenaAST, StageAST, TransitionAST, VersionAST
from chorais.scena.errors import ErrorOrigin, ScenaValidationError
from chorais.scena.validated import ValidatedScena
from chorais.scena.validation.context import ValidationContext
from chorais.scena.validation.engine import ValidationEngine
from chorais.scena.validation.passes import ErrorAggregationPass


class _InjectingPass:
    name = "injecting"

    def __init__(self, errors: list[ScenaValidationError]) -> None:
        self._errors = errors

    def run(self, ctx: ValidationContext) -> None:
        for err in self._errors:
            ctx.add_error(err)


def _version(raw: str = "1.0.0", *, major: int = 1, minor: int = 0, patch: int = 0) -> VersionAST:
    return VersionAST(raw=raw, major=major, minor=minor, patch=patch)


def _stage(name: str, type_: str = "persona") -> StageAST:
    return StageAST(name=name, type=type_, config={"kind": type_})


def _ast() -> ScenaAST:
    return ScenaAST(
        name="demo",
        version=_version(),
        stages=(StageAST(name="bad name", type="persona", config={"kind": "persona"}), _stage("a")),
        transitions=(TransitionAST(from_="a", to="missing"),),
        overlays=(OverlayAST(target="ghost_overlay"),),
        expansions=(ExpansionAST(name="macro", source="ghost"),),
        metadata=MetadataAST(values={"engine_version": "1.2.0"}),
    )


class TestX5106PassBasics(unittest.TestCase):
    def test_pass_importable(self) -> None:
        self.assertIsNotNone(ErrorAggregationPass)

    def test_default_engine_registers_error_aggregation_last(self) -> None:
        engine = ValidationEngine.default_engine()
        self.assertEqual(engine.pass_names()[-2], "error_aggregation")
        self.assertIsInstance(engine.passes[-2], ErrorAggregationPass)


class TestX5106ErrorCollection(unittest.TestCase):
    def test_errors_from_multiple_passes_are_collected(self) -> None:
        ast = _ast()
        schemas = {
            "metadata": {
                "required": ["owner"],
                "properties": {"owner": {"type": "string"}, "engine_version": {"type": "string"}},
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        codes = {e.code for e in result.errors}
        self.assertIn("SCENA_STAGE_INVALID_NAME", codes)
        self.assertIn("SCENA_TRANSITION_UNKNOWN_TO_STAGE", codes)
        self.assertIn("SCENA_METADATA_REQUIRED_FIELD_MISSING", codes)
        self.assertIn("SCENA_OVERLAY_UNKNOWN_TARGET", codes)
        self.assertIn("SCENA_EXPANSION_UNKNOWN_REFERENCE", codes)
        self.assertIn("SCENA_VERSION_MINOR_MISMATCH", codes)


class TestX5106NormalizationAndPathMapping(unittest.TestCase):
    def test_missing_fields_are_normalized(self) -> None:
        raw = ScenaValidationError(code="X5-TST-001", message="raw")
        engine = ValidationEngine(passes=[_InjectingPass([raw]), ErrorAggregationPass()])
        result = engine.run(_ast())
        err = result.errors[0]
        self.assertEqual(err.severity, "error")
        self.assertEqual(err.ast_path, ("scena",))
        self.assertEqual(err.semantic_path, "scena")
        self.assertEqual(err.origin.source_type, "validated")

    def test_ast_path_maps_to_semantic_path(self) -> None:
        raw = ScenaValidationError(
            code="X5-TST-002",
            message="mapped",
            ast_path=("scena", "stages", "alpha"),
        )
        engine = ValidationEngine(passes=[_InjectingPass([raw]), ErrorAggregationPass()])
        result = engine.run(_ast())
        self.assertEqual(result.errors[0].semantic_path, "scena.stages.alpha")

    def test_semantic_path_maps_back_to_ast_path(self) -> None:
        raw = ScenaValidationError(
            code="X5-TST-003",
            message="mapped back",
            ast_path=(),
            semantic_path="scena.transitions.a.b",
        )
        engine = ValidationEngine(passes=[_InjectingPass([raw]), ErrorAggregationPass()])
        result = engine.run(_ast())
        self.assertEqual(result.errors[0].ast_path, ("scena", "transitions", "a", "b"))


class TestX5106SeverityRules(unittest.TestCase):
    def test_unknown_field_becomes_warning(self) -> None:
        raw = ScenaValidationError(
            code="SCENA_STAGE_CONFIG_UNKNOWN_FIELD",
            message="unknown field",
            ast_path=("scena", "stages", "a", "config", "x"),
        )
        result = ValidationEngine(passes=[_InjectingPass([raw]), ErrorAggregationPass()]).run(_ast())
        self.assertEqual(result.errors[0].severity, "warning")

    def test_deprecated_feature_is_warning(self) -> None:
        raw = ScenaValidationError(
            code="SCENA_VERSION_FEATURE_DEPRECATED",
            message="deprecated",
            ast_path=("scena", "metadata", "features", "legacy"),
        )
        result = ValidationEngine(passes=[_InjectingPass([raw]), ErrorAggregationPass()]).run(_ast())
        self.assertEqual(result.errors[0].severity, "warning")

    def test_minor_version_mismatch_is_info(self) -> None:
        raw = ScenaValidationError(
            code="SCENA_VERSION_MINOR_MISMATCH",
            message="minor mismatch",
            ast_path=("scena", "version", "compatibility"),
            severity="warning",
        )
        result = ValidationEngine(passes=[_InjectingPass([raw]), ErrorAggregationPass()]).run(_ast())
        self.assertEqual(result.errors[0].severity, "info")


class TestX5106GroupingAndSorting(unittest.TestCase):
    def test_errors_grouped_by_category_path_and_code(self) -> None:
        errors = [
            ScenaValidationError(code="SCENA_STAGE_INVALID_NAME", message="one", ast_path=("scena", "stages", "a")),
            ScenaValidationError(code="SCENA_STAGE_INVALID_NAME", message="two", ast_path=("scena", "stages", "a")),
            ScenaValidationError(code="SCENA_OVERLAY_UNKNOWN_TARGET", message="three", ast_path=("scena", "overlays", "x")),
        ]
        ctx = ValidationContext.for_ast(_ast())
        for err in errors:
            ctx.add_error(err)
        ErrorAggregationPass().run(ctx)
        self.assertIn(("stage", "scena.stages.a", "SCENA_STAGE_INVALID_NAME"), ctx.grouped_errors)
        self.assertEqual(
            len(ctx.grouped_errors[("stage", "scena.stages.a", "SCENA_STAGE_INVALID_NAME")]),
            2,
        )

    def test_deterministic_sorting_uses_semantic_then_ast_path(self) -> None:
        errors = [
            ScenaValidationError(code="B", message="b", ast_path=("scena", "stages", "b"), semantic_path="scena.stages.b"),
            ScenaValidationError(code="A", message="a", ast_path=("scena", "stages", "a"), semantic_path="scena.stages.a"),
        ]
        engine = ValidationEngine(passes=[_InjectingPass(errors), ErrorAggregationPass()])
        result = engine.run(_ast())
        self.assertEqual([e.code for e in result.errors], ["A", "B"])

    def test_sorting_is_stable_across_runs(self) -> None:
        errors = [
            ScenaValidationError(code="SCENA_VERSION_MINOR_MISMATCH", message="warn", ast_path=("scena", "version"), severity="warning"),
            ScenaValidationError(code="SCENA_STAGE_INVALID_NAME", message="err", ast_path=("scena", "stages", "bad")),
        ]
        engine = ValidationEngine(passes=[_InjectingPass(errors), ErrorAggregationPass()])
        r1 = engine.run(_ast())
        r2 = engine.run(_ast())
        self.assertEqual(
            [(e.code, e.severity, e.semantic_path) for e in r1.errors],
            [(e.code, e.severity, e.semantic_path) for e in r2.errors],
        )


class TestX5106ValidatedScenaAttachment(unittest.TestCase):
    def test_errors_attached_to_validated_scena(self) -> None:
        raw = ScenaValidationError(code="SCENA_STAGE_INVALID_NAME", message="bad", ast_path=("scena", "stages", "bad"))
        result = ValidationEngine(passes=[_InjectingPass([raw]), ErrorAggregationPass()]).run(_ast())
        self.assertIsInstance(result, ValidatedScena)
        self.assertEqual(len(result.errors), 1)
        self.assertTrue(result.has_errors)

    def test_error_summary_helpers(self) -> None:
        errors = [
            ScenaValidationError(code="SCENA_STAGE_INVALID_NAME", message="bad", ast_path=("scena", "stages", "bad")),
            ScenaValidationError(code="SCENA_STAGE_CONFIG_UNKNOWN_FIELD", message="warn", ast_path=("scena", "stages", "bad", "config")),
            ScenaValidationError(code="SCENA_VERSION_MINOR_MISMATCH", message="info", ast_path=("scena", "version"), severity="warning"),
        ]
        result = ValidationEngine(passes=[_InjectingPass(errors), ErrorAggregationPass()]).run(_ast())
        self.assertEqual(result.error_count("error"), 1)
        self.assertEqual(result.error_count("warning"), 1)
        self.assertEqual(result.error_count("info"), 1)
        self.assertTrue(result.has_warnings)
        self.assertIn("errors=1", result.error_summary())


if __name__ == "__main__":
    unittest.main()
