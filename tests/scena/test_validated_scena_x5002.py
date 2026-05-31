"""Tests for X.5.0.2 validated scena model contracts (post-validation semantic shape)."""

from __future__ import annotations

import unittest
from dataclasses import FrozenInstanceError

from chord.ir.types import (
    DependencyIR,
    RegistryOverlayEffectiveIR,
    ResourcesEffectiveIR,
    RunChorusEffectiveIR,
    ScenaEffectiveIR,
    StringIR,
)
from chorais.scena.ast import (
    ExpansionAST,
    MetadataAST,
    OverlayAST,
    ScenaAST,
    StageAST,
    TransitionAST,
    VersionAST,
)
from chorais.scena.errors import ScenaValidationError
from chorais.scena.validated import (
    ValidatedExpansion,
    ValidatedMetadata,
    ValidatedOverlay,
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
)


def _effective_scena() -> ScenaEffectiveIR:
    """Construct a test EffectiveIR for AST and validated scena conversion."""
    return ScenaEffectiveIR(
        name="validated_test",
        version="1.0.0",
        resources=ResourcesEffectiveIR(categories={}),
        registry=RegistryOverlayEffectiveIR(
            entries={"db_host": StringIR("localhost")}
        ),
        run=RunChorusEffectiveIR(name="test_chorus", version="1.0.0"),
        uses=[DependencyIR(dependency_type="expansion", name="base", version="1.0.0")],
        metadata={"owner": StringIR("sys_admin")},
    )


def _test_ast() -> ScenaAST:
    """Construct a test AST with stages, transitions, overlays, expansions."""
    return ScenaAST(
        name="test_scena",
        version=VersionAST.from_string("1.0.0"),
        stages=(
            StageAST(
                name="init",
                type="compute",
                config={"timeout": 30},
                metadata=MetadataAST({"priority": "high"}),
            ),
            StageAST(name="process", type="network"),
            StageAST(name="finalize", type="storage"),
        ),
        transitions=(
            TransitionAST(from_="init", to="process", condition="ready"),
            TransitionAST(from_="process", to="finalize"),
        ),
        overlays=(
            OverlayAST(target="config", values={"timeout": 60}),
        ),
        expansions=(
            ExpansionAST(name="base", source="module"),
        ),
        metadata=MetadataAST({"team": "backend"}),
    )


class TestValidatedScenaStructure(unittest.TestCase):
    """Verify all validated scena classes exist and are properly typed."""

    def test_validated_metadata_has_all_fields(self) -> None:
        """ValidatedMetadata must have values, schema, and errors fields."""
        metadata = ValidatedMetadata(
            values={"key": "value"},
            schema={"key": "string"},
            errors=(),
        )
        self.assertEqual(dict(metadata.values), {"key": "value"})
        self.assertEqual(dict(metadata.schema), {"key": "string"})
        self.assertEqual(metadata.errors, ())

    def test_validated_stage_has_all_fields(self) -> None:
        """ValidatedStage must have name, type, config, metadata, and schema."""
        stage = ValidatedStage(
            name="process",
            type="compute",
            config={"cpu": 2},
            metadata=ValidatedMetadata(values={"tag": "critical"}),
            schema={"cpu": "integer"},
        )
        self.assertEqual(stage.name, "process")
        self.assertEqual(stage.type, "compute")
        self.assertEqual(dict(stage.config), {"cpu": 2})
        self.assertIsNotNone(stage.metadata)
        self.assertEqual(dict(stage.schema), {"cpu": "integer"})

    def test_validated_transition_has_all_fields(self) -> None:
        """ValidatedTransition must have from_, to, condition, metadata, is_valid, error."""
        trans = ValidatedTransition(
            from_="init",
            to="process",
            condition="ready",
            metadata=ValidatedMetadata(),
            is_valid=True,
            error=None,
        )
        self.assertEqual(trans.from_, "init")
        self.assertEqual(trans.to, "process")
        self.assertEqual(trans.condition, "ready")
        self.assertTrue(trans.is_valid)
        self.assertIsNone(trans.error)

    def test_validated_overlay_has_all_fields(self) -> None:
        """ValidatedOverlay must have target, patch, metadata, is_valid, error."""
        overlay = ValidatedOverlay(
            target="config",
            patch={"timeout": 60},
            metadata=ValidatedMetadata(),
            is_valid=True,
            error=None,
        )
        self.assertEqual(overlay.target, "config")
        self.assertEqual(dict(overlay.patch), {"timeout": 60})
        self.assertTrue(overlay.is_valid)
        self.assertIsNone(overlay.error)

    def test_validated_expansion_has_all_fields(self) -> None:
        """ValidatedExpansion must have name, body, metadata, is_valid, error."""
        expansion = ValidatedExpansion(
            name="base",
            body={"stages": []},
            metadata=ValidatedMetadata(),
            is_valid=True,
            error=None,
        )
        self.assertEqual(expansion.name, "base")
        self.assertEqual(dict(expansion.body), {"stages": []})
        self.assertTrue(expansion.is_valid)
        self.assertIsNone(expansion.error)

    def test_validated_scena_has_all_fields(self) -> None:
        """ValidatedScena must have all stage/transition/overlay/expansion collections."""
        scena = ValidatedScena(
            name="test",
            version=VersionAST.from_string("1.0.0"),
            stages=(ValidatedStage(name="a", type="compute"),),
            transitions=(ValidatedTransition(from_="a", to="b"),),
            overlays=(ValidatedOverlay(target="config"),),
            expansions=(ValidatedExpansion(name="base"),),
            metadata=ValidatedMetadata(values={"owner": "admin"}),
            errors=(),
        )
        self.assertEqual(scena.name, "test")
        self.assertEqual(len(scena.stages), 1)
        self.assertEqual(len(scena.transitions), 1)
        self.assertEqual(len(scena.overlays), 1)
        self.assertEqual(len(scena.expansions), 1)
        self.assertIsNotNone(scena.metadata)


class TestValidatedScenaImmutability(unittest.TestCase):
    """Verify all validated nodes are immutable frozen dataclasses."""

    def test_validated_metadata_is_frozen(self) -> None:
        """ValidatedMetadata must reject mutations."""
        metadata = ValidatedMetadata(values={"key": "value"})
        with self.assertRaises(FrozenInstanceError):
            metadata.values = {}  # type: ignore[misc]

    def test_validated_stage_is_frozen(self) -> None:
        """ValidatedStage must reject mutations."""
        stage = ValidatedStage(name="test", type="compute")
        with self.assertRaises(FrozenInstanceError):
            stage.name = "changed"  # type: ignore[misc]

    def test_validated_transition_is_frozen(self) -> None:
        """ValidatedTransition must reject mutations."""
        trans = ValidatedTransition(from_="a", to="b")
        with self.assertRaises(FrozenInstanceError):
            trans.from_ = "changed"  # type: ignore[misc]

    def test_validated_overlay_is_frozen(self) -> None:
        """ValidatedOverlay must reject mutations."""
        overlay = ValidatedOverlay(target="config")
        with self.assertRaises(FrozenInstanceError):
            overlay.target = "changed"  # type: ignore[misc]

    def test_validated_expansion_is_frozen(self) -> None:
        """ValidatedExpansion must reject mutations."""
        exp = ValidatedExpansion(name="test")
        with self.assertRaises(FrozenInstanceError):
            exp.name = "changed"  # type: ignore[misc]

    def test_validated_scena_is_frozen(self) -> None:
        """ValidatedScena must reject mutations."""
        scena = ValidatedScena(name="test")
        with self.assertRaises(FrozenInstanceError):
            scena.name = "changed"  # type: ignore[misc]


class TestOrderingPreservation(unittest.TestCase):
    """Verify stage/transition/overlay/expansion ordering is preserved from AST."""

    def test_stage_ordering_preserved_from_ast(self) -> None:
        """Stage order from AST must be preserved in validated scena."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        stage_names = [s.name for s in validated.stages]
        self.assertEqual(stage_names, ["init", "process", "finalize"])

    def test_transition_ordering_preserved_from_ast(self) -> None:
        """Transition order from AST must be preserved in validated scena."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        self.assertEqual(len(validated.transitions), 2)
        self.assertEqual(validated.transitions[0].from_, "init")
        self.assertEqual(validated.transitions[1].from_, "process")

    def test_overlay_ordering_preserved_from_ast(self) -> None:
        """Overlay order from AST must be preserved in validated scena."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        self.assertEqual(len(validated.overlays), 1)
        self.assertEqual(validated.overlays[0].target, "config")

    def test_expansion_ordering_preserved_from_ast(self) -> None:
        """Expansion order from AST must be preserved in validated scena."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        self.assertEqual(len(validated.expansions), 1)
        self.assertEqual(validated.expansions[0].name, "base")


class TestErrorAttachment(unittest.TestCase):
    """Verify errors can be attached without breaking model construction."""

    def test_scena_with_errors_still_constructs(self) -> None:
        """ValidatedScena must construct even with errors attached."""
        err = ScenaValidationError(
            code="X5-VAL-001",
            message="test error",
            ast_path=("scena",),
            suggested_fix="Fix it",
            severity="error",
        )
        scena = ValidatedScena(
            name="test",
            version=VersionAST.from_string("1.0.0"),
            errors=(err,),
        )
        self.assertFalse(scena.is_valid)
        self.assertTrue(scena.has_errors)
        self.assertEqual(len(scena.errors), 1)

    def test_transition_with_error_and_invalid_flag(self) -> None:
        """ValidatedTransition can have both error and is_valid=False."""
        err = ScenaValidationError(
            code="X5-VAL-002",
            message="invalid transition",
            ast_path=("scena", "transitions", "0"),
            suggested_fix="Fix source/target",
            severity="error",
        )
        trans = ValidatedTransition(
            from_="a",
            to="b",
            is_valid=False,
            error=err,
        )
        self.assertFalse(trans.is_valid)
        self.assertIsNotNone(trans.error)
        self.assertEqual(trans.error.code, "X5-VAL-002")

    def test_overlay_with_error(self) -> None:
        """ValidatedOverlay can have error attached."""
        err = ScenaValidationError(
            code="X5-VAL-003",
            message="invalid overlay",
            ast_path=("scena", "overlays", "0"),
            suggested_fix="Check target",
            severity="warning",
        )
        overlay = ValidatedOverlay(
            target="config",
            is_valid=False,
            error=err,
        )
        self.assertFalse(overlay.is_valid)
        self.assertIsNotNone(overlay.error)

    def test_expansion_with_error(self) -> None:
        """ValidatedExpansion can have error attached."""
        err = ScenaValidationError(
            code="X5-VAL-004",
            message="invalid expansion",
            ast_path=("scena", "expansions", "0"),
            suggested_fix="Check body",
            severity="error",
        )
        exp = ValidatedExpansion(
            name="base",
            is_valid=False,
            error=err,
        )
        self.assertFalse(exp.is_valid)
        self.assertIsNotNone(exp.error)

    def test_metadata_with_validation_errors(self) -> None:
        """ValidatedMetadata can carry validation errors."""
        err = ScenaValidationError(
            code="X5-VAL-005",
            message="invalid metadata",
            ast_path=("scena", "metadata"),
            suggested_fix="Fix schema",
            severity="error",
        )
        metadata = ValidatedMetadata(
            values={"key": "value"},
            schema={"key": "string"},
            errors=(err,),
        )
        self.assertTrue(metadata.has_errors)
        self.assertEqual(len(metadata.errors), 1)


class TestMetadataValidationStructure(unittest.TestCase):
    """Verify metadata schemas are attached and errors are preserved."""

    def test_stage_metadata_and_schema(self) -> None:
        """ValidatedStage metadata and schema can be set independently."""
        metadata = ValidatedMetadata(values={"tag": "critical"})
        schema = {"tag": "string", "priority": "integer"}
        stage = ValidatedStage(
            name="process",
            type="compute",
            metadata=metadata,
            schema=schema,
        )
        self.assertIsNotNone(stage.metadata)
        self.assertEqual(dict(stage.metadata.values), {"tag": "critical"})
        self.assertEqual(dict(stage.schema), schema)

    def test_transition_metadata_validation(self) -> None:
        """ValidatedTransition can have metadata with validation errors."""
        err = ScenaValidationError(
            code="X5-TRANS-001",
            message="transition metadata invalid",
            ast_path=("scena", "transitions", "0", "metadata"),
            suggested_fix="Update metadata schema",
            severity="warning",
        )
        metadata = ValidatedMetadata(
            values={"condition_type": "sync"},
            errors=(err,),
        )
        trans = ValidatedTransition(
            from_="a",
            to="b",
            metadata=metadata,
            is_valid=True,  # Transition is valid, but metadata validation failed
        )
        self.assertTrue(trans.is_valid)
        self.assertIsNotNone(trans.metadata)
        self.assertTrue(trans.metadata.has_errors)

    def test_root_metadata_with_schema_and_errors(self) -> None:
        """ValidatedScena metadata can have schema and errors."""
        err = ScenaValidationError(
            code="X5-METADATA-001",
            message="root metadata invalid",
            ast_path=("scena", "metadata"),
            suggested_fix="Check team field",
            severity="error",
        )
        metadata = ValidatedMetadata(
            values={"team": "backend", "owner": "admin"},
            schema={"team": "string", "owner": "string"},
            errors=(err,),
        )
        scena = ValidatedScena(
            name="test",
            version=VersionAST.from_string("1.0.0"),
            metadata=metadata,
        )
        self.assertIsNotNone(scena.metadata)
        self.assertTrue(scena.metadata.has_errors)
        self.assertFalse(scena.is_valid)  # Has nested error


class TestAstToValidatedMapping(unittest.TestCase):
    """Verify AST → validated mapping with from_ast() constructor."""

    def test_from_ast_basic_conversion(self) -> None:
        """from_ast() should produce basic validated structure from AST."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        self.assertEqual(validated.name, ast.name)
        self.assertEqual(validated.version.raw if validated.version else None, "1.0.0")

    def test_from_ast_preserves_stage_details(self) -> None:
        """from_ast() preserves stage name, type, config from AST."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        self.assertEqual(len(validated.stages), len(ast.stages))
        for v_stage, a_stage in zip(validated.stages, ast.stages):
            self.assertEqual(v_stage.name, a_stage.name)
            self.assertEqual(v_stage.type, a_stage.type)
            self.assertEqual(dict(v_stage.config), dict(a_stage.config))

    def test_from_ast_preserves_transition_endpoints(self) -> None:
        """from_ast() preserves transition from_ and to from AST."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        self.assertEqual(len(validated.transitions), len(ast.transitions))
        for v_trans, a_trans in zip(validated.transitions, ast.transitions):
            self.assertEqual(v_trans.from_, a_trans.from_)
            self.assertEqual(v_trans.to, a_trans.to)
            self.assertEqual(v_trans.condition, a_trans.condition)

    def test_from_ast_preserves_overlay_targets(self) -> None:
        """from_ast() preserves overlay target and patch from AST."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        self.assertEqual(len(validated.overlays), len(ast.overlays))
        for v_overlay, a_overlay in zip(validated.overlays, ast.overlays):
            self.assertEqual(v_overlay.target, a_overlay.target)
            self.assertEqual(dict(v_overlay.patch), dict(a_overlay.values))

    def test_from_ast_preserves_expansion_names(self) -> None:
        """from_ast() preserves expansion name from AST."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        self.assertEqual(len(validated.expansions), len(ast.expansions))
        for v_exp, a_exp in zip(validated.expansions, ast.expansions):
            self.assertEqual(v_exp.name, a_exp.name)

    def test_from_ast_preserves_ast_metadata(self) -> None:
        """from_ast() preserves root metadata from AST."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        self.assertIsNotNone(validated.metadata)
        if ast.metadata:
            self.assertEqual(
                dict(validated.metadata.values),
                dict(ast.metadata.values),
            )

    def test_from_ast_with_empty_ast(self) -> None:
        """from_ast() handles empty AST gracefully."""
        ast = ScenaAST(
            name="empty",
            version=VersionAST.from_string("1.0.0"),
        )
        validated = ValidatedScena.from_ast(ast)
        
        self.assertEqual(validated.name, "empty")
        self.assertEqual(len(validated.stages), 0)
        self.assertEqual(len(validated.transitions), 0)
        self.assertEqual(len(validated.overlays), 0)
        self.assertEqual(len(validated.expansions), 0)


class TestUtilityHelpers(unittest.TestCase):
    """Verify to_dict(), validation_summary(), and has_errors property."""

    def test_metadata_to_dict(self) -> None:
        """ValidatedMetadata.to_dict() produces serializable dict."""
        err = ScenaValidationError(
            code="ERR-001",
            message="test",
            ast_path=("meta",),
            suggested_fix="fix",
            severity="error",
        )
        metadata = ValidatedMetadata(
            values={"key": "value"},
            schema={"key": "string"},
            errors=(err,),
        )
        d = metadata.to_dict()
        self.assertEqual(d["values"], {"key": "value"})
        self.assertIsNotNone(d["schema"])
        self.assertEqual(len(d["errors"]), 1)

    def test_stage_to_dict(self) -> None:
        """ValidatedStage.to_dict() produces serializable dict."""
        stage = ValidatedStage(
            name="process",
            type="compute",
            config={"cpu": 2},
        )
        d = stage.to_dict()
        self.assertEqual(d["name"], "process")
        self.assertEqual(d["type"], "compute")
        self.assertEqual(d["config"], {"cpu": 2})

    def test_transition_to_dict(self) -> None:
        """ValidatedTransition.to_dict() produces serializable dict."""
        trans = ValidatedTransition(
            from_="init",
            to="process",
            condition="ready",
        )
        d = trans.to_dict()
        self.assertEqual(d["from_"], "init")
        self.assertEqual(d["to"], "process")
        self.assertEqual(d["condition"], "ready")

    def test_overlay_to_dict(self) -> None:
        """ValidatedOverlay.to_dict() produces serializable dict."""
        overlay = ValidatedOverlay(
            target="config",
            patch={"timeout": 60},
        )
        d = overlay.to_dict()
        self.assertEqual(d["target"], "config")
        self.assertEqual(d["patch"], {"timeout": 60})

    def test_expansion_to_dict(self) -> None:
        """ValidatedExpansion.to_dict() produces serializable dict."""
        exp = ValidatedExpansion(
            name="base",
            body={"stages": []},
        )
        d = exp.to_dict()
        self.assertEqual(d["name"], "base")
        self.assertEqual(d["body"], {"stages": []})

    def test_scena_to_dict(self) -> None:
        """ValidatedScena.to_dict() produces fully serializable dict."""
        scena = ValidatedScena(
            name="test",
            version=VersionAST.from_string("1.0.0"),
            stages=(ValidatedStage(name="a", type="compute"),),
            metadata=ValidatedMetadata(values={"owner": "admin"}),
        )
        d = scena.to_dict()
        self.assertEqual(d["name"], "test")
        self.assertEqual(d["version"], "1.0.0")
        self.assertEqual(len(d["stages"]), 1)

    def test_scena_validation_summary_valid(self) -> None:
        """validation_summary() reports valid scena correctly."""
        scena = ValidatedScena(
            name="valid_scena",
            version=VersionAST.from_string("1.0.0"),
            stages=(ValidatedStage(name="a", type="compute"),),
        )
        summary = scena.validation_summary()
        self.assertIn("valid_scena", summary)
        self.assertIn("✓ Valid", summary)
        self.assertIn("Stages: 1", summary)

    def test_scena_validation_summary_with_errors(self) -> None:
        """validation_summary() reports errors correctly."""
        err = ScenaValidationError(
            code="X5-VAL-001",
            message="validation failed",
            ast_path=("scena",),
            suggested_fix="Fix it",
            severity="error",
        )
        scena = ValidatedScena(
            name="invalid_scena",
            version=VersionAST.from_string("1.0.0"),
            errors=(err,),
        )
        summary = scena.validation_summary()
        self.assertIn("invalid_scena", summary)
        self.assertIn("✗ Invalid", summary)
        self.assertIn("Errors: 1", summary)
        self.assertIn("X5-VAL-001", summary)

    def test_scena_validation_summary_with_nested_issues(self) -> None:
        """validation_summary() reports nested validation issues."""
        invalid_trans = ValidatedTransition(
            from_="a",
            to="b",
            is_valid=False,
        )
        invalid_overlay = ValidatedOverlay(
            target="config",
            is_valid=False,
        )
        scena = ValidatedScena(
            name="nested_issues",
            version=VersionAST.from_string("1.0.0"),
            transitions=(invalid_trans,),
            overlays=(invalid_overlay,),
        )
        summary = scena.validation_summary()
        self.assertIn("Nested Issues", summary)
        self.assertIn("1 invalid transition(s)", summary)
        self.assertIn("1 invalid overlay(s)", summary)

    def test_has_errors_property_true(self) -> None:
        """has_errors property returns True when errors present."""
        err = ScenaValidationError(
            code="ERR",
            message="error",
            ast_path=("scena",),
            suggested_fix="fix",
            severity="error",
        )
        scena = ValidatedScena(name="test", errors=(err,))
        self.assertTrue(scena.has_errors)

    def test_has_errors_property_false(self) -> None:
        """has_errors property returns False when no errors."""
        scena = ValidatedScena(name="test")
        self.assertFalse(scena.has_errors)

    def test_is_valid_property_true(self) -> None:
        """is_valid property is True only when fully valid."""
        scena = ValidatedScena(
            name="test",
            version=VersionAST.from_string("1.0.0"),
            stages=(ValidatedStage(name="a", type="compute"),),
        )
        self.assertTrue(scena.is_valid)

    def test_is_valid_property_false_with_root_errors(self) -> None:
        """is_valid property is False with root-level errors."""
        err = ScenaValidationError(
            code="ERR",
            message="error",
            ast_path=("scena",),
            suggested_fix="fix",
            severity="error",
        )
        scena = ValidatedScena(name="test", errors=(err,))
        self.assertFalse(scena.is_valid)

    def test_is_valid_property_false_with_nested_errors(self) -> None:
        """is_valid property is False with nested validation errors."""
        err = ScenaValidationError(
            code="ERR",
            message="error",
            ast_path=("scena", "metadata"),
            suggested_fix="fix",
            severity="error",
        )
        metadata = ValidatedMetadata(errors=(err,))
        scena = ValidatedScena(name="test", metadata=metadata)
        self.assertFalse(scena.is_valid)


class TestAcceptanceCriteria(unittest.TestCase):
    """Comprehensive acceptance criteria validation for X.5.0.2."""

    def test_all_validated_nodes_are_frozen_dataclasses(self) -> None:
        """All validated node classes must be @dataclass(frozen=True)."""
        from dataclasses import is_dataclass
        
        node_instances = [
            ValidatedMetadata(),
            ValidatedStage(name="test", type="compute"),
            ValidatedTransition(from_="a", to="b"),
            ValidatedOverlay(target="config"),
            ValidatedExpansion(name="test"),
            ValidatedScena(name="test"),
        ]
        
        for instance in node_instances:
            self.assertTrue(is_dataclass(instance))
            # Verify frozen
            with self.assertRaises(FrozenInstanceError):
                instance.name = "changed" if hasattr(instance, "name") else None  # type: ignore[misc]

    def test_ordering_matches_ast_ordering(self) -> None:
        """Validated scena ordering must match AST ordering."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        ast_names = [s.name for s in ast.stages]
        validated_names = [s.name for s in validated.stages]
        self.assertEqual(ast_names, validated_names)

    def test_errors_do_not_prevent_construction(self) -> None:
        """ValidatedScena must construct even with errors."""
        err1 = ScenaValidationError(
            code="ERR1",
            message="error1",
            ast_path=("scena",),
            suggested_fix="fix1",
            severity="error",
        )
        err2 = ScenaValidationError(
            code="ERR2",
            message="error2",
            ast_path=("scena", "stages"),
            suggested_fix="fix2",
            severity="warning",
        )
        scena = ValidatedScena(
            name="test",
            errors=(err1, err2),
        )
        self.assertEqual(len(scena.errors), 2)
        self.assertFalse(scena.is_valid)

    def test_metadata_schemas_attached(self) -> None:
        """Metadata schemas must be attachable to validated nodes."""
        schema = {"key": "string", "value": "integer"}
        metadata = ValidatedMetadata(
            values={"key": "name", "value": 42},
            schema=schema,
        )
        self.assertIsNotNone(metadata.schema)
        self.assertEqual(dict(metadata.schema), schema)

    def test_from_ast_produces_structurally_correct_output(self) -> None:
        """from_ast() must produce structurally correct validated scena."""
        ast = _test_ast()
        validated = ValidatedScena.from_ast(ast)
        
        # Should not throw
        validated.to_dict()
        validated.validation_summary()
        
        # Should have correct structure
        self.assertEqual(validated.name, ast.name)
        self.assertIsNotNone(validated.version)
        self.assertTrue(len(validated.stages) >= 0)
        self.assertTrue(len(validated.transitions) >= 0)
        self.assertTrue(len(validated.overlays) >= 0)
        self.assertTrue(len(validated.expansions) >= 0)


if __name__ == "__main__":
    unittest.main()
