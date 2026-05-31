"""Tests for X.5.1.4 Overlay & Expansion Pre-Validation."""

from __future__ import annotations

import unittest

from chorais.scena.ast import (
    ExpansionAST,
    MetadataAST,
    OverlayAST,
    ScenaAST,
    StageAST,
    VersionAST,
)
from chorais.scena.validation.context import ValidationContext
from chorais.scena.validation.engine import ValidationEngine
from chorais.scena.validation.passes import OverlayExpansionPreValidationPass


def _version() -> VersionAST:
    return VersionAST(raw="1.0.0", major=1, minor=0, patch=0)


def _stage(name: str, type_: str, *, kind: str | None = None, metadata: dict | None = None) -> StageAST:
    cfg = {"kind": kind} if kind is not None else {"kind": type_}
    return StageAST(name=name, type=type_, config=cfg, metadata=MetadataAST(values=metadata or {}))


def _overlay(target: str, values: dict | None = None, metadata: dict | None = None) -> OverlayAST:
    return OverlayAST(target=target, values=values or {}, metadata=MetadataAST(values=metadata or {}))


def _expansion(
    name: str,
    *,
    source: str | None = None,
    stages: tuple[StageAST, ...] = (),
    metadata: dict | None = None,
) -> ExpansionAST:
    return ExpansionAST(name=name, source=source, stages=stages, metadata=MetadataAST(values=metadata or {}))


def _ast(
    *,
    stages: tuple[StageAST, ...] = (),
    overlays: tuple[OverlayAST, ...] = (),
    expansions: tuple[ExpansionAST, ...] = (),
) -> ScenaAST:
    return ScenaAST(name="demo", version=_version(), stages=stages, overlays=overlays, expansions=expansions)


class TestX5104PassBasics(unittest.TestCase):
    def test_pass_importable(self) -> None:
        self.assertIsNotNone(OverlayExpansionPreValidationPass)

    def test_default_engine_registers_pass(self) -> None:
        engine = ValidationEngine.default_engine()
        self.assertEqual(engine.pass_names()[3], "overlay_expansion_prevalidation")
        self.assertIsInstance(engine.passes[3], OverlayExpansionPreValidationPass)


class TestX5104OverlayValidation(unittest.TestCase):
    def test_overlay_unknown_target(self) -> None:
        ast = _ast(overlays=(_overlay("missing", {"timeout": 10}),))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_OVERLAY_UNKNOWN_TARGET", [e.code for e in result.errors])

    def test_overlay_invalid_target_type(self) -> None:
        ast = _ast(
            stages=(_stage("s1", "provider", kind="invalid_kind"),),
            overlays=(_overlay("s1", {"timeout": 10}),),
        )
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_OVERLAY_INVALID_TARGET_TYPE", [e.code for e in result.errors])

    def test_overlay_schema_mismatch_and_unknown_field(self) -> None:
        ast = _ast(
            stages=(_stage("s1", "persona"),),
            overlays=(_overlay("s1", {"retries": "many", "extra": 1}),),
        )
        schemas = {
            "persona": {
                "properties": {
                    "kind": {"type": "string"},
                    "retries": {"type": "number"},
                },
                "additionalProperties": False,
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        codes = [e.code for e in result.errors]
        self.assertIn("SCENA_OVERLAY_TYPE_MISMATCH", codes)
        self.assertIn("SCENA_OVERLAY_UNKNOWN_FIELD", codes)

    def test_overlay_immutable_field_rejected(self) -> None:
        ast = _ast(
            stages=(_stage("s1", "persona"),),
            overlays=(_overlay("s1", {"id": "new"}),),
        )
        schemas = {
            "persona": {
                "properties": {
                    "kind": {"type": "string"},
                    "id": {"type": "string"},
                },
                "immutable_fields": ["id"],
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_OVERLAY_INVALID_PATCH", [e.code for e in result.errors])

    def test_overlay_metadata_validation(self) -> None:
        ast = _ast(
            stages=(_stage("s1", "persona"),),
            overlays=(_overlay("s1", metadata={"priority": "high"}),),
        )
        schemas = {
            "overlay.metadata": {
                "properties": {"priority": {"type": "number"}},
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_OVERLAY_METADATA_INVALID", [e.code for e in result.errors])


class TestX5104ExpansionValidation(unittest.TestCase):
    def test_expansion_unknown_reference(self) -> None:
        ast = _ast(expansions=(_expansion("macro", source="ghost"),))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_EXPANSION_UNKNOWN_REFERENCE", [e.code for e in result.errors])

    def test_expansion_invalid_reference_overlay_target(self) -> None:
        ast = _ast(
            stages=(_stage("base", "persona"),),
            overlays=(_overlay("base"),),
            expansions=(_expansion("macro", source="base"),),
        )
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_EXPANSION_INVALID_REFERENCE", [e.code for e in result.errors])

    def test_expansion_self_reference(self) -> None:
        ast = _ast(expansions=(_expansion("loop", source="loop"),))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_EXPANSION_SELF_REFERENCE", [e.code for e in result.errors])

    def test_expansion_two_node_cycle(self) -> None:
        ast = _ast(
            expansions=(
                _expansion("a", source="b"),
                _expansion("b", source="a"),
            )
        )
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_EXPANSION_CYCLE_DETECTED", [e.code for e in result.errors])

    def test_expansion_invalid_stage_name(self) -> None:
        bad_stage = _stage("bad name", "persona")
        ast = _ast(expansions=(_expansion("macro", stages=(bad_stage,)),))
        result = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_EXPANSION_SCHEMA_MISMATCH", [e.code for e in result.errors])

    def test_expansion_metadata_validation(self) -> None:
        ast = _ast(expansions=(_expansion("macro", metadata={"flag": "yes"}),))
        schemas = {
            "expansion.metadata": {
                "properties": {"flag": {"type": "boolean"}},
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_EXPANSION_METADATA_INVALID", [e.code for e in result.errors])


class TestX5104ValidatedArtifactConstruction(unittest.TestCase):
    def test_validated_overlay_and_expansion_have_attached_errors(self) -> None:
        ast = _ast(
            overlays=(_overlay("missing", {"x": 1}),),
            expansions=(_expansion("e1", source="ghost"),),
        )
        result = ValidationEngine.default_engine().run(ast)
        self.assertEqual(len(result.overlays), 1)
        self.assertEqual(len(result.expansions), 1)
        self.assertFalse(result.overlays[0].is_valid)
        self.assertFalse(result.expansions[0].is_valid)
        self.assertIsNotNone(result.overlays[0].error)
        self.assertIsNotNone(result.expansions[0].error)

    def test_ordering_stable(self) -> None:
        ast = _ast(
            stages=(_stage("s1", "persona"), _stage("s2", "persona")),
            overlays=(_overlay("s2"), _overlay("s1")),
            expansions=(_expansion("z"), _expansion("a")),
        )
        result = ValidationEngine.default_engine().run(ast)
        self.assertEqual([o.target for o in result.overlays], ["s1", "s2"])
        self.assertEqual([e.name for e in result.expansions], ["a", "z"])

    def test_context_attachment(self) -> None:
        ast = _ast(
            stages=(_stage("s1", "persona"),),
            overlays=(_overlay("s1", {"k": 1}),),
            expansions=(_expansion("macro", source="s1"),),
        )
        ctx = ValidationContext.for_ast(ast)
        engine = ValidationEngine.default_engine()
        engine.passes[0].run(ctx)
        engine.passes[1].run(ctx)
        engine.passes[2].run(ctx)
        engine.passes[3].run(ctx)
        self.assertEqual(len(ctx.validated_overlays), 1)
        self.assertEqual(len(ctx.validated_expansions), 1)


if __name__ == "__main__":
    unittest.main()
