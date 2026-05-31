"""Tests for X.5.1.3 Metadata Validation Rules."""

from __future__ import annotations

import unittest
from typing import Any

from chorais.scena.ast import (
    ExpansionAST,
    MetadataAST,
    OverlayAST,
    ScenaAST,
    StageAST,
    TransitionAST,
    VersionAST,
)
from chorais.scena.validation.context import ValidationContext
from chorais.scena.validation.engine import ValidationEngine
from chorais.scena.validation.passes import MetadataValidationPass


class _CategoryRegistry:
    def __init__(self, payloads: dict[str, dict[str, Any]]) -> None:
        self._payloads = dict(payloads)

    def get(self, name: str) -> dict[str, Any]:
        if name not in self._payloads:
            raise KeyError(name)
        return self._payloads[name]

    def list(self) -> list[str]:
        return sorted(self._payloads)

    def capabilities(self, name: str) -> dict[str, Any]:
        return {}


class _RegistryHubStub:
    def __init__(self) -> None:
        schema_payload = {
            "metadata_schema": {
                "properties": {"owner": {"type": "string"}},
                "required": ["owner"],
            }
        }
        self._registries = {
            "providers": _CategoryRegistry({"provider_meta": schema_payload}),
            "memory": _CategoryRegistry({}),
            "personas": _CategoryRegistry({}),
            "clusters": _CategoryRegistry({}),
        }

    def get_registry(self, category: str) -> _CategoryRegistry:
        return self._registries[category]


def _version() -> VersionAST:
    return VersionAST(raw="1.0.0", major=1, minor=0, patch=0)


def _stage(name: str, type_: str = "persona", *, metadata: dict[str, Any] | None = None) -> StageAST:
    return StageAST(name=name, type=type_, metadata=MetadataAST(values=metadata or {}), config={"kind": type_})


def _transition(
    from_: str,
    to: str,
    *,
    metadata: dict[str, Any] | None = None,
) -> TransitionAST:
    return TransitionAST(from_=from_, to=to, metadata=MetadataAST(values=metadata or {}))


def _overlay(target: str, *, metadata: dict[str, Any] | None = None) -> OverlayAST:
    return OverlayAST(target=target, metadata=MetadataAST(values=metadata or {}), values={})


def _expansion(name: str, *, source: str | None = None, metadata: dict[str, Any] | None = None) -> ExpansionAST:
    return ExpansionAST(name=name, source=source, metadata=MetadataAST(values=metadata or {}))


def _ast(
    *,
    root_metadata: dict[str, Any] | None = None,
    stages: tuple[StageAST, ...] = (),
    transitions: tuple[TransitionAST, ...] = (),
    overlays: tuple[OverlayAST, ...] = (),
    expansions: tuple[ExpansionAST, ...] = (),
) -> ScenaAST:
    return ScenaAST(
        name="demo",
        version=_version(),
        metadata=MetadataAST(values=root_metadata or {}),
        stages=stages,
        transitions=transitions,
        overlays=overlays,
        expansions=expansions,
    )


class TestX5103MetadataPassBasics(unittest.TestCase):
    def test_metadata_validation_pass_importable(self) -> None:
        self.assertIsNotNone(MetadataValidationPass)

    def test_default_engine_registers_metadata_pass(self) -> None:
        engine = ValidationEngine.default_engine()
        self.assertEqual(engine.pass_names()[2], "metadata_validation")
        self.assertIsInstance(engine.passes[2], MetadataValidationPass)


class TestX5103SchemaResolution(unittest.TestCase):
    def test_unknown_metadata_type(self) -> None:
        ast = _ast(root_metadata={"type": "unknown"})
        result = ValidationEngine.default_engine().run(ast)
        codes = [e.code for e in result.errors]
        self.assertIn("SCENA_METADATA_UNKNOWN_TYPE", codes)
        self.assertIn("SCENA_METADATA_SCHEMA_NOT_FOUND", codes)

    def test_schema_resolved_from_context(self) -> None:
        ast = _ast(root_metadata={"type": "root_meta", "owner": "team"})
        schemas = {
            "root_meta": {
                "properties": {"type": {"type": "string"}, "owner": {"type": "string"}},
                "required": ["owner"],
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertEqual(result.metadata.schema["required"], ["owner"])

    def test_schema_resolved_from_registry(self) -> None:
        ast = _ast(root_metadata={"type": "provider_meta", "owner": "team"})
        result = ValidationEngine.default_engine().run(ast, registry=_RegistryHubStub())
        self.assertEqual(result.metadata.schema["required"], ["owner"])


class TestX5103StructureAndTypeValidation(unittest.TestCase):
    def test_unknown_field_error(self) -> None:
        ast = _ast(root_metadata={"owner": "team", "extra": 1})
        schemas = {
            "metadata": {
                "properties": {"owner": {"type": "string"}},
                "additionalProperties": False,
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_METADATA_UNKNOWN_FIELD", [e.code for e in result.errors])

    def test_required_field_missing(self) -> None:
        ast = _ast(root_metadata={})
        schemas = {
            "metadata": {
                "properties": {"owner": {"type": "string"}},
                "required": ["owner"],
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_METADATA_REQUIRED_FIELD_MISSING", [e.code for e in result.errors])

    def test_type_mismatch(self) -> None:
        ast = _ast(root_metadata={"owner": 99})
        schemas = {
            "metadata": {
                "properties": {"owner": {"type": "string"}},
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_METADATA_TYPE_MISMATCH", [e.code for e in result.errors])

    def test_nested_metadata_validation(self) -> None:
        ast = _ast(root_metadata={"settings": {}})
        schemas = {
            "metadata": {
                "properties": {
                    "settings": {
                        "type": "dict",
                        "required": ["mode"],
                        "properties": {"mode": {"type": "string"}},
                    }
                }
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_METADATA_REQUIRED_FIELD_MISSING", [e.code for e in result.errors])


class TestX5103DefaultResolution(unittest.TestCase):
    def test_defaults_applied(self) -> None:
        ast = _ast(root_metadata={})
        schemas = {
            "metadata": {
                "properties": {"owner": {"type": "string"}},
                "defaults": {"owner": "platform"},
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertEqual(result.metadata.values["owner"], "platform")

    def test_defaults_do_not_override_user_values(self) -> None:
        ast = _ast(root_metadata={"owner": "custom"})
        schemas = {
            "metadata": {
                "properties": {"owner": {"type": "string"}},
                "defaults": {"owner": "platform"},
            }
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertEqual(result.metadata.values["owner"], "custom")


class TestX5103InheritanceRules(unittest.TestCase):
    def test_scena_to_stage_inheritance(self) -> None:
        ast = _ast(
            root_metadata={"owner": "root_team"},
            stages=(_stage("s1", metadata={}),),
        )
        schemas = {
            "metadata": {"properties": {"owner": {"type": "string"}}},
            "stage.metadata": {"properties": {"owner": {"type": "string"}}},
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertEqual(result.stages[0].metadata.values["owner"], "root_team")

    def test_stage_to_transition_inheritance(self) -> None:
        ast = _ast(
            stages=(_stage("s1", metadata={"owner": "stage_team"}), _stage("s2", metadata={})),
            transitions=(_transition("s1", "s2", metadata={}),),
        )
        schemas = {
            "stage.metadata": {"properties": {"owner": {"type": "string"}}},
            "transition.metadata": {"properties": {"owner": {"type": "string"}}},
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertEqual(result.transitions[0].metadata.values["owner"], "stage_team")

    def test_overlay_inherits_from_target_stage(self) -> None:
        ast = _ast(
            stages=(_stage("target", metadata={"owner": "stage_owner"}),),
            overlays=(_overlay("target", metadata={}),),
        )
        schemas = {
            "stage.metadata": {"properties": {"owner": {"type": "string"}}},
            "overlay.metadata": {"properties": {"owner": {"type": "string"}}},
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertEqual(result.overlays[0].metadata.values["owner"], "stage_owner")

    def test_expansion_inherits_from_source_stage(self) -> None:
        ast = _ast(
            stages=(_stage("base", metadata={"owner": "stage_owner"}),),
            expansions=(_expansion("macro", source="base", metadata={}),),
        )
        schemas = {
            "stage.metadata": {"properties": {"owner": {"type": "string"}}},
            "expansion.metadata": {"properties": {"owner": {"type": "string"}}},
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertEqual(result.expansions[0].metadata.values["owner"], "stage_owner")

    def test_inheritance_conflict_warning(self) -> None:
        ast = _ast(
            root_metadata={"owner": "root"},
            stages=(_stage("s1", metadata={"owner": "stage"}),),
        )
        schemas = {
            "metadata": {"properties": {"owner": {"type": "string"}}},
            "stage.metadata": {"properties": {"owner": {"type": "string"}}},
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        conflicts = [e for e in result.errors if e.code == "SCENA_METADATA_INHERITANCE_CONFLICT"]
        self.assertEqual(len(conflicts), 1)
        self.assertEqual(conflicts[0].severity, "warning")

    def test_inheritance_type_mismatch_error(self) -> None:
        ast = _ast(
            root_metadata={"owner": "root"},
            stages=(_stage("s1", metadata={"owner": 123}),),
        )
        schemas = {
            "metadata": {"properties": {"owner": {"type": "string"}}},
            "stage.metadata": {"properties": {"owner": {"type": "number"}}},
        }
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn(
            "SCENA_METADATA_INHERITANCE_TYPE_MISMATCH",
            [e.code for e in result.errors],
        )


class TestX5103ValidatedMetadataConstruction(unittest.TestCase):
    def test_root_metadata_attached(self) -> None:
        ast = _ast(root_metadata={"owner": "team"})
        schemas = {"metadata": {"properties": {"owner": {"type": "string"}}}}
        result = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertEqual(dict(result.metadata.values), {"owner": "team"})

    def test_stage_transition_overlay_expansion_metadata_attached(self) -> None:
        ast = _ast(
            stages=(_stage("s1", metadata={"a": 1}), _stage("s2", metadata={})),
            transitions=(_transition("s1", "s2", metadata={"b": 2}),),
            overlays=(_overlay("s1", metadata={"c": 3}),),
            expansions=(_expansion("e1", source="s1", metadata={"d": 4}),),
        )
        result = ValidationEngine.default_engine().run(ast)
        self.assertEqual(dict(result.stages[0].metadata.values)["a"], 1)
        self.assertEqual(dict(result.transitions[0].metadata.values)["b"], 2)
        self.assertEqual(dict(result.overlays[0].metadata.values)["c"], 3)
        self.assertEqual(dict(result.expansions[0].metadata.values)["d"], 4)


class TestX5103Determinism(unittest.TestCase):
    def test_metadata_values_order_stable(self) -> None:
        ast = _ast(root_metadata={"z": 1, "a": 2, "m": 3})
        r1 = ValidationEngine.default_engine().run(ast)
        r2 = ValidationEngine.default_engine().run(ast)
        self.assertEqual(list(r1.metadata.values.keys()), ["a", "m", "z"])
        self.assertEqual(r1.to_dict(), r2.to_dict())

    def test_errors_stable(self) -> None:
        ast = _ast(root_metadata={"type": "unknown"})
        r1 = ValidationEngine.default_engine().run(ast)
        r2 = ValidationEngine.default_engine().run(ast)
        self.assertEqual(
            [(e.code, e.message, e.severity, e.ast_path) for e in r1.errors],
            [(e.code, e.message, e.severity, e.ast_path) for e in r2.errors],
        )


class TestX5103ContextAttachment(unittest.TestCase):
    def test_pass_populates_context_metadata_fields(self) -> None:
        ast = _ast(stages=(_stage("s1", metadata={"k": "v"}),), transitions=(_transition("s1", "s1"),))
        ctx = ValidationContext.for_ast(ast)
        MetadataValidationPass().run(ctx)
        self.assertIsNotNone(ctx.validated_metadata)
        self.assertEqual(len(ctx.validated_stages), 1)
        self.assertEqual(len(ctx.validated_transitions), 1)


if __name__ == "__main__":
    unittest.main()
