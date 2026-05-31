"""Comprehensive tests for Unified Semantic Pipeline Type (X.5.0.8)."""

import unittest
from typing import Any

from chorais.scena.types import ScenaSemanticPipeline


class MockStage:
    """Mock stage for testing pipeline without importing all semantic modules."""

    def __init__(self, name: str, has_errors: bool = False, errors: list[str] | None = None):
        self.name = name
        self._has_errors = has_errors
        self.errors = errors or []

    @property
    def has_errors(self) -> bool:
        return self._has_errors or bool(self.errors)

    def to_dict(self) -> dict[str, Any]:
        return {"name": self.name, "has_errors": self.has_errors}

    def __repr__(self) -> str:
        return f"MockStage({self.name})"


class TestSemanticPipelineStructure(unittest.TestCase):
    """Test the structure and typing of ScenaSemanticPipeline."""

    def test_pipeline_type_exists(self):
        """Pipeline type should exist and be importable."""
        self.assertIsNotNone(ScenaSemanticPipeline)

    def test_pipeline_is_named_tuple(self):
        """Pipeline should be a NamedTuple with ordered fields."""
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=None, compiled=None
        )
        self.assertEqual(len(pipeline), 5)
        self.assertEqual(pipeline._fields, ("ast", "validated", "expanded", "canonical", "compiled"))

    def test_pipeline_fields_are_accessible(self):
        """All pipeline fields should be accessible by name."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")
        canonical_stage = MockStage("canonical")
        compiled_stage = MockStage("compiled")

        pipeline = ScenaSemanticPipeline(
            ast=ast_stage,
            validated=validated_stage,
            expanded=expanded_stage,
            canonical=canonical_stage,
            compiled=compiled_stage,
        )

        self.assertEqual(pipeline.ast.name, "ast")
        self.assertEqual(pipeline.validated.name, "validated")
        self.assertEqual(pipeline.expanded.name, "expanded")
        self.assertEqual(pipeline.canonical.name, "canonical")
        self.assertEqual(pipeline.compiled.name, "compiled")

    def test_pipeline_with_none_values(self):
        """Pipeline should support None values for unpopulated stages."""
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=None, compiled=None
        )
        self.assertIsNone(pipeline.ast)
        self.assertIsNone(pipeline.validated)
        self.assertIsNone(pipeline.expanded)
        self.assertIsNone(pipeline.canonical)
        self.assertIsNone(pipeline.compiled)

    def test_pipeline_with_partial_stages(self):
        """Pipeline should support partial population of stages."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")

        pipeline = ScenaSemanticPipeline(
            ast=ast_stage, validated=validated_stage, expanded=None, canonical=None, compiled=None
        )

        self.assertIsNotNone(pipeline.ast)
        self.assertIsNotNone(pipeline.validated)
        self.assertIsNone(pipeline.expanded)
        self.assertIsNone(pipeline.canonical)
        self.assertIsNone(pipeline.compiled)


class TestSemanticPipelineImmutability(unittest.TestCase):
    """Test immutability of ScenaSemanticPipeline."""

    def test_pipeline_is_immutable(self):
        """Pipeline should be immutable (NamedTuple)."""
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=None, compiled=None
        )
        with self.assertRaises((AttributeError, TypeError)):
            pipeline.ast = MockStage("ast")

    def test_constructor_returns_new_instance(self):
        """from_ast() should return a new instance."""
        ast_stage = MockStage("ast")
        pipeline1 = ScenaSemanticPipeline.from_ast(ast_stage)
        pipeline2 = ScenaSemanticPipeline.from_ast(ast_stage)
        self.assertIsNot(pipeline1, pipeline2)

    def test_with_validated_returns_new_instance(self):
        """with_validated() should return a new instance without mutating original."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")

        pipeline1 = ScenaSemanticPipeline.from_ast(ast_stage)
        pipeline2 = pipeline1.with_validated(validated_stage)

        self.assertIsNot(pipeline1, pipeline2)
        self.assertIsNone(pipeline1.validated)
        self.assertIsNotNone(pipeline2.validated)

    def test_with_expanded_returns_new_instance(self):
        """with_expanded() should return a new instance without mutating original."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")

        pipeline1 = ScenaSemanticPipeline.from_ast(ast_stage).with_validated(validated_stage)
        pipeline2 = pipeline1.with_expanded(expanded_stage)

        self.assertIsNot(pipeline1, pipeline2)
        self.assertIsNone(pipeline1.expanded)
        self.assertIsNotNone(pipeline2.expanded)

    def test_with_canonical_returns_new_instance(self):
        """with_canonical() should return a new instance without mutating original."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")
        canonical_stage = MockStage("canonical")

        pipeline1 = (
            ScenaSemanticPipeline.from_ast(ast_stage)
            .with_validated(validated_stage)
            .with_expanded(expanded_stage)
        )
        pipeline2 = pipeline1.with_canonical(canonical_stage)

        self.assertIsNot(pipeline1, pipeline2)
        self.assertIsNone(pipeline1.canonical)
        self.assertIsNotNone(pipeline2.canonical)

    def test_with_compiled_returns_new_instance(self):
        """with_compiled() should return a new instance without mutating original."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")
        canonical_stage = MockStage("canonical")
        compiled_stage = MockStage("compiled")

        pipeline1 = (
            ScenaSemanticPipeline.from_ast(ast_stage)
            .with_validated(validated_stage)
            .with_expanded(expanded_stage)
            .with_canonical(canonical_stage)
        )
        pipeline2 = pipeline1.with_compiled(compiled_stage)

        self.assertIsNot(pipeline1, pipeline2)
        self.assertIsNone(pipeline1.compiled)
        self.assertIsNotNone(pipeline2.compiled)


class TestSemanticPipelineConstructors(unittest.TestCase):
    """Test constructor methods for ScenaSemanticPipeline."""

    def test_from_ast_creates_pipeline_with_ast_only(self):
        """from_ast() should create pipeline with only AST populated."""
        ast_stage = MockStage("ast")
        pipeline = ScenaSemanticPipeline.from_ast(ast_stage)

        self.assertIsNotNone(pipeline.ast)
        self.assertIsNone(pipeline.validated)
        self.assertIsNone(pipeline.expanded)
        self.assertIsNone(pipeline.canonical)
        self.assertIsNone(pipeline.compiled)

    def test_from_ast_preserves_ast_reference(self):
        """from_ast() should preserve the exact AST reference."""
        ast_stage = MockStage("ast")
        pipeline = ScenaSemanticPipeline.from_ast(ast_stage)
        self.assertIs(pipeline.ast, ast_stage)

    def test_with_validated_on_empty_pipeline_fails(self):
        """with_validated() should fail if AST is not populated."""
        validated_stage = MockStage("validated")
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=None, compiled=None
        )
        with self.assertRaises(ValueError) as cm:
            pipeline.with_validated(validated_stage)
        self.assertIn("AST stage", str(cm.exception))

    def test_with_expanded_on_ast_only_fails(self):
        """with_expanded() should fail if validated is not populated."""
        ast_stage = MockStage("ast")
        expanded_stage = MockStage("expanded")
        pipeline = ScenaSemanticPipeline.from_ast(ast_stage)
        with self.assertRaises(ValueError) as cm:
            pipeline.with_expanded(expanded_stage)
        self.assertIn("validated stage", str(cm.exception))

    def test_with_canonical_on_ast_validated_fails(self):
        """with_canonical() should fail if expanded is not populated."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        canonical_stage = MockStage("canonical")
        pipeline = (
            ScenaSemanticPipeline.from_ast(ast_stage).with_validated(validated_stage)
        )
        with self.assertRaises(ValueError) as cm:
            pipeline.with_canonical(canonical_stage)
        self.assertIn("expanded stage", str(cm.exception))

    def test_with_compiled_on_partial_pipeline_fails(self):
        """with_compiled() should fail if canonical is not populated."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")
        compiled_stage = MockStage("compiled")
        pipeline = (
            ScenaSemanticPipeline.from_ast(ast_stage)
            .with_validated(validated_stage)
            .with_expanded(expanded_stage)
        )
        with self.assertRaises(ValueError) as cm:
            pipeline.with_compiled(compiled_stage)
        self.assertIn("canonical stage", str(cm.exception))


class TestSemanticPipelineStageOrdering(unittest.TestCase):
    """Test stage ordering enforcement in ScenaSemanticPipeline."""

    def test_cannot_skip_stages(self):
        """Cannot add expanded stage without validated."""
        ast_stage = MockStage("ast")
        expanded_stage = MockStage("expanded")
        pipeline = ScenaSemanticPipeline.from_ast(ast_stage)
        with self.assertRaises(ValueError):
            pipeline.with_expanded(expanded_stage)

    def test_correct_stage_order_succeeds(self):
        """Adding stages in correct order should succeed."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")
        canonical_stage = MockStage("canonical")
        compiled_stage = MockStage("compiled")

        pipeline = (
            ScenaSemanticPipeline.from_ast(ast_stage)
            .with_validated(validated_stage)
            .with_expanded(expanded_stage)
            .with_canonical(canonical_stage)
            .with_compiled(compiled_stage)
        )

        self.assertIsNotNone(pipeline.ast)
        self.assertIsNotNone(pipeline.validated)
        self.assertIsNotNone(pipeline.expanded)
        self.assertIsNotNone(pipeline.canonical)
        self.assertIsNotNone(pipeline.compiled)

    def test_stage_ordering_is_deterministic(self):
        """Stage ordering check should be deterministic."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")

        pipeline1 = (
            ScenaSemanticPipeline.from_ast(ast_stage)
            .with_validated(validated_stage)
            .with_expanded(expanded_stage)
        )
        pipeline2 = (
            ScenaSemanticPipeline.from_ast(ast_stage)
            .with_validated(validated_stage)
            .with_expanded(expanded_stage)
        )

        self.assertEqual(pipeline1, pipeline2)


class TestSemanticPipelineErrorAggregation(unittest.TestCase):
    """Test error aggregation in ScenaSemanticPipeline."""

    def test_has_errors_false_when_all_stages_empty(self):
        """has_errors should return False when all stages are None."""
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=None, compiled=None
        )
        self.assertFalse(pipeline.has_errors)

    def test_has_errors_false_when_no_errors(self):
        """has_errors should return False when all populated stages have no errors."""
        ast_stage = MockStage("ast", has_errors=False)
        validated_stage = MockStage("validated", has_errors=False)
        pipeline = ScenaSemanticPipeline(
            ast=ast_stage, validated=validated_stage, expanded=None, canonical=None, compiled=None
        )
        self.assertFalse(pipeline.has_errors)

    def test_has_errors_true_when_ast_has_errors(self):
        """has_errors should return True if AST stage has errors."""
        ast_stage = MockStage("ast", has_errors=True)
        pipeline = ScenaSemanticPipeline(
            ast=ast_stage, validated=None, expanded=None, canonical=None, compiled=None
        )
        self.assertTrue(pipeline.has_errors)

    def test_has_errors_true_when_validated_has_errors(self):
        """has_errors should return True if validated stage has errors."""
        ast_stage = MockStage("ast", has_errors=False)
        validated_stage = MockStage("validated", has_errors=True)
        pipeline = ScenaSemanticPipeline(
            ast=ast_stage, validated=validated_stage, expanded=None, canonical=None, compiled=None
        )
        self.assertTrue(pipeline.has_errors)

    def test_has_errors_true_when_expanded_has_errors(self):
        """has_errors should return True if expanded stage has errors."""
        ast_stage = MockStage("ast", has_errors=False)
        validated_stage = MockStage("validated", has_errors=False)
        expanded_stage = MockStage("expanded", has_errors=True)
        pipeline = ScenaSemanticPipeline(
            ast=ast_stage,
            validated=validated_stage,
            expanded=expanded_stage,
            canonical=None,
            compiled=None,
        )
        self.assertTrue(pipeline.has_errors)

    def test_has_errors_true_when_canonical_has_errors(self):
        """has_errors should return True if canonical stage has errors."""
        ast_stage = MockStage("ast", has_errors=False)
        validated_stage = MockStage("validated", has_errors=False)
        expanded_stage = MockStage("expanded", has_errors=False)
        canonical_stage = MockStage("canonical", has_errors=True)
        pipeline = ScenaSemanticPipeline(
            ast=ast_stage,
            validated=validated_stage,
            expanded=expanded_stage,
            canonical=canonical_stage,
            compiled=None,
        )
        self.assertTrue(pipeline.has_errors)

    def test_has_errors_true_when_compiled_has_errors(self):
        """has_errors should return True if compiled stage has errors."""
        ast_stage = MockStage("ast", has_errors=False)
        validated_stage = MockStage("validated", has_errors=False)
        expanded_stage = MockStage("expanded", has_errors=False)
        canonical_stage = MockStage("canonical", has_errors=False)
        compiled_stage = MockStage("compiled", has_errors=True)
        pipeline = ScenaSemanticPipeline(
            ast=ast_stage,
            validated=validated_stage,
            expanded=expanded_stage,
            canonical=canonical_stage,
            compiled=compiled_stage,
        )
        self.assertTrue(pipeline.has_errors)

    def test_has_errors_with_errors_list(self):
        """has_errors should detect errors via errors list attribute."""
        ast_stage = MockStage("ast", errors=["error1", "error2"])
        pipeline = ScenaSemanticPipeline(
            ast=ast_stage, validated=None, expanded=None, canonical=None, compiled=None
        )
        self.assertTrue(pipeline.has_errors)

    def test_has_errors_aggregation_is_deterministic(self):
        """Error aggregation should be deterministic."""
        ast_stage = MockStage("ast", has_errors=True)
        pipeline1 = ScenaSemanticPipeline(
            ast=ast_stage, validated=None, expanded=None, canonical=None, compiled=None
        )
        pipeline2 = ScenaSemanticPipeline(
            ast=ast_stage, validated=None, expanded=None, canonical=None, compiled=None
        )
        self.assertEqual(pipeline1.has_errors, pipeline2.has_errors)


class TestSemanticPipelineStageMethod(unittest.TestCase):
    """Test stage() method for retrieving stages by name."""

    def test_stage_retrieves_ast(self):
        """stage('ast') should retrieve AST stage."""
        ast_stage = MockStage("ast")
        pipeline = ScenaSemanticPipeline(
            ast=ast_stage, validated=None, expanded=None, canonical=None, compiled=None
        )
        self.assertIs(pipeline.stage("ast"), ast_stage)

    def test_stage_retrieves_validated(self):
        """stage('validated') should retrieve validated stage."""
        validated_stage = MockStage("validated")
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=validated_stage, expanded=None, canonical=None, compiled=None
        )
        self.assertIs(pipeline.stage("validated"), validated_stage)

    def test_stage_retrieves_expanded(self):
        """stage('expanded') should retrieve expanded stage."""
        expanded_stage = MockStage("expanded")
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=expanded_stage, canonical=None, compiled=None
        )
        self.assertIs(pipeline.stage("expanded"), expanded_stage)

    def test_stage_retrieves_canonical(self):
        """stage('canonical') should retrieve canonical stage."""
        canonical_stage = MockStage("canonical")
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=canonical_stage, compiled=None
        )
        self.assertIs(pipeline.stage("canonical"), canonical_stage)

    def test_stage_retrieves_compiled(self):
        """stage('compiled') should retrieve compiled stage."""
        compiled_stage = MockStage("compiled")
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=None, compiled=compiled_stage
        )
        self.assertIs(pipeline.stage("compiled"), compiled_stage)

    def test_stage_returns_none_when_not_populated(self):
        """stage() should return None if stage is not populated."""
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=None, compiled=None
        )
        self.assertIsNone(pipeline.stage("ast"))
        self.assertIsNone(pipeline.stage("validated"))
        self.assertIsNone(pipeline.stage("expanded"))
        self.assertIsNone(pipeline.stage("canonical"))
        self.assertIsNone(pipeline.stage("compiled"))

    def test_stage_raises_keyerror_for_unknown_stage(self):
        """stage() should raise KeyError for unknown stage names."""
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=None, compiled=None
        )
        with self.assertRaises(KeyError) as cm:
            pipeline.stage("unknown")
        self.assertIn("unknown", str(cm.exception))


class TestSemanticPipelineToDictMethod(unittest.TestCase):
    """Test to_dict() method for serialization."""

    def test_to_dict_with_none_stages(self):
        """to_dict() should work with None stages."""
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=None, compiled=None
        )
        result = pipeline.to_dict()
        self.assertEqual(result["ast"], None)
        self.assertEqual(result["validated"], None)
        self.assertEqual(result["expanded"], None)
        self.assertEqual(result["canonical"], None)
        self.assertEqual(result["compiled"], None)

    def test_to_dict_with_populated_stages(self):
        """to_dict() should serialize all populated stages."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")
        canonical_stage = MockStage("canonical")
        compiled_stage = MockStage("compiled")

        pipeline = ScenaSemanticPipeline(
            ast=ast_stage,
            validated=validated_stage,
            expanded=expanded_stage,
            canonical=canonical_stage,
            compiled=compiled_stage,
        )
        result = pipeline.to_dict()

        self.assertIsNotNone(result["ast"])
        self.assertIsNotNone(result["validated"])
        self.assertIsNotNone(result["expanded"])
        self.assertIsNotNone(result["canonical"])
        self.assertIsNotNone(result["compiled"])

    def test_to_dict_output_is_stable(self):
        """to_dict() output should be stable/deterministic."""
        ast_stage = MockStage("ast")
        pipeline1 = ScenaSemanticPipeline(
            ast=ast_stage, validated=None, expanded=None, canonical=None, compiled=None
        )
        pipeline2 = ScenaSemanticPipeline(
            ast=ast_stage, validated=None, expanded=None, canonical=None, compiled=None
        )
        self.assertEqual(pipeline1.to_dict(), pipeline2.to_dict())

    def test_to_dict_preserves_nested_structure(self):
        """to_dict() should preserve nested to_dict() calls."""
        ast_stage = MockStage("ast")
        pipeline = ScenaSemanticPipeline(
            ast=ast_stage, validated=None, expanded=None, canonical=None, compiled=None
        )
        result = pipeline.to_dict()
        # MockStage.to_dict() returns {"name": ..., "has_errors": ...}
        self.assertIn("name", result["ast"])


class TestSemanticPipelineSummaryMethod(unittest.TestCase):
    """Test summary() method for developer introspection."""

    def test_summary_with_empty_pipeline(self):
        """summary() should describe empty stages."""
        pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=None, compiled=None
        )
        summary = pipeline.summary()
        self.assertIn("ast", summary)
        self.assertIn("validated", summary)
        self.assertIn("expanded", summary)
        self.assertIn("canonical", summary)
        self.assertIn("compiled", summary)
        self.assertIn("<not populated>", summary)

    def test_summary_with_populated_stages(self):
        """summary() should describe populated stages."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        pipeline = ScenaSemanticPipeline(
            ast=ast_stage, validated=validated_stage, expanded=None, canonical=None, compiled=None
        )
        summary = pipeline.summary()
        self.assertIn("MockStage", summary)
        self.assertIn("<not populated>", summary)

    def test_summary_indicates_errors(self):
        """summary() should indicate stages with errors."""
        ast_stage = MockStage("ast", has_errors=True)
        validated_stage = MockStage("validated", has_errors=False)
        pipeline = ScenaSemanticPipeline(
            ast=ast_stage, validated=validated_stage, expanded=None, canonical=None, compiled=None
        )
        summary = pipeline.summary()
        self.assertIn("[HAS ERRORS]", summary)

    def test_summary_is_readable(self):
        """summary() should be human-readable."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")
        canonical_stage = MockStage("canonical")
        compiled_stage = MockStage("compiled")

        pipeline = ScenaSemanticPipeline(
            ast=ast_stage,
            validated=validated_stage,
            expanded=expanded_stage,
            canonical=canonical_stage,
            compiled=compiled_stage,
        )
        summary = pipeline.summary()
        lines = summary.split("\n")
        self.assertGreater(len(lines), 4)
        self.assertIn("ScenaSemanticPipeline", summary)


class TestSemanticPipelineAcceptanceCriteria(unittest.TestCase):
    """Test acceptance criteria for X.5.0.8."""

    def test_pipeline_is_immutable_typed_deterministic_serializable(self):
        """Pipeline must be immutable, typed, deterministic, and serializable."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")
        canonical_stage = MockStage("canonical")
        compiled_stage = MockStage("compiled")

        pipeline = (
            ScenaSemanticPipeline.from_ast(ast_stage)
            .with_validated(validated_stage)
            .with_expanded(expanded_stage)
            .with_canonical(canonical_stage)
            .with_compiled(compiled_stage)
        )

        # Immutable: cannot mutate
        with self.assertRaises((AttributeError, TypeError)):
            pipeline.ast = None

        # Typed: has correct field types
        self.assertIsNotNone(pipeline.ast)
        self.assertIsNotNone(pipeline.validated)
        self.assertIsNotNone(pipeline.expanded)
        self.assertIsNotNone(pipeline.canonical)
        self.assertIsNotNone(pipeline.compiled)

        # Deterministic: two identical pipelines are equal
        pipeline2 = (
            ScenaSemanticPipeline.from_ast(ast_stage)
            .with_validated(validated_stage)
            .with_expanded(expanded_stage)
            .with_canonical(canonical_stage)
            .with_compiled(compiled_stage)
        )
        self.assertEqual(pipeline, pipeline2)

        # Serializable: to_dict() works
        serialized = pipeline.to_dict()
        self.assertIsInstance(serialized, dict)
        self.assertIn("ast", serialized)

    def test_helper_constructors_and_utilities_exist_and_work(self):
        """All required helper constructors and utilities must exist and work."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")
        canonical_stage = MockStage("canonical")
        compiled_stage = MockStage("compiled")

        # Constructors
        pipeline = ScenaSemanticPipeline.from_ast(ast_stage)
        self.assertIsNotNone(pipeline)

        pipeline = pipeline.with_validated(validated_stage)
        self.assertIsNotNone(pipeline)

        pipeline = pipeline.with_expanded(expanded_stage)
        self.assertIsNotNone(pipeline)

        pipeline = pipeline.with_canonical(canonical_stage)
        self.assertIsNotNone(pipeline)

        pipeline = pipeline.with_compiled(compiled_stage)
        self.assertIsNotNone(pipeline)

        # Utilities
        self.assertIsNotNone(pipeline.to_dict())
        self.assertIsNotNone(pipeline.stage("ast"))
        self.assertIsInstance(pipeline.has_errors, bool)
        self.assertIsNotNone(pipeline.summary())

    def test_pipeline_enforces_correct_semantic_stage_ordering(self):
        """Pipeline must enforce correct semantic stage ordering."""
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")
        canonical_stage = MockStage("canonical")
        compiled_stage = MockStage("compiled")

        # Correct order should work
        pipeline = (
            ScenaSemanticPipeline.from_ast(ast_stage)
            .with_validated(validated_stage)
            .with_expanded(expanded_stage)
            .with_canonical(canonical_stage)
            .with_compiled(compiled_stage)
        )
        self.assertIsNotNone(pipeline)

        # Incorrect order should fail
        empty_pipeline = ScenaSemanticPipeline(
            ast=None, validated=None, expanded=None, canonical=None, compiled=None
        )
        with self.assertRaises(ValueError):
            empty_pipeline.with_expanded(expanded_stage)

    def test_pipeline_ready_for_x51_through_x54_usage(self):
        """Pipeline type must be ready for X.5.1–X.5.4 semantic pass consumption."""
        # Create a complete pipeline
        ast_stage = MockStage("ast")
        validated_stage = MockStage("validated")
        expanded_stage = MockStage("expanded")
        canonical_stage = MockStage("canonical")
        compiled_stage = MockStage("compiled")

        pipeline = (
            ScenaSemanticPipeline.from_ast(ast_stage)
            .with_validated(validated_stage)
            .with_expanded(expanded_stage)
            .with_canonical(canonical_stage)
            .with_compiled(compiled_stage)
        )

        # Should be passable to semantic passes
        # (They would access stages by name or attribute)
        self.assertEqual(pipeline.ast, ast_stage)
        self.assertEqual(pipeline.validated, validated_stage)
        self.assertEqual(pipeline.expanded, expanded_stage)
        self.assertEqual(pipeline.canonical, canonical_stage)
        self.assertEqual(pipeline.compiled, compiled_stage)


if __name__ == "__main__":
    unittest.main()
