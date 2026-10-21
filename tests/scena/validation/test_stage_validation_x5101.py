"""Tests for X.5.1.1 Stage Validation Rules."""

from __future__ import annotations

import unittest
from typing import Any

from chorais.scena.ast import MetadataAST, ScenaAST, StageAST, VersionAST
from chorais.scena.validation.context import ValidationContext
from chorais.scena.validation.engine import ValidationEngine
from chorais.scena.validation.passes import StageValidationPass


class _CategoryRegistry:
    def __init__(self, items: list[str]) -> None:
        self._items = list(items)

    def get(self, name: str) -> dict[str, Any]:
        if name not in self._items:
            raise KeyError(name)
        return {"name": name}

    def list(self) -> list[str]:
        return list(self._items)

    def capabilities(self, name: str) -> dict[str, Any]:
        return {}


class _RegistryHubStub:
    def __init__(self) -> None:
        self._registries = {
            "providers": _CategoryRegistry(["openai", "anthropic"]),
            "memory": _CategoryRegistry(["short_term", "vector"]),
            "personas": _CategoryRegistry(["analyst", "reviewer"]),
            "clusters": _CategoryRegistry(["default", "safety"]),
        }

    def get_registry(self, category: str) -> _CategoryRegistry:
        return self._registries[category]


def _version() -> VersionAST:
    return VersionAST(raw="1.0.0", major=1, minor=0, patch=0)


def _stage(
    name: str,
    type_: str,
    *,
    config: dict[str, Any] | None = None,
    metadata: dict[str, Any] | None = None,
) -> StageAST:
    return StageAST(
        name=name,
        type=type_,
        config=config or {},
        metadata=MetadataAST(values=metadata or {}),
    )


def _ast(stages: tuple[StageAST, ...]) -> ScenaAST:
    return ScenaAST(name="demo", version=_version(), stages=stages)


class TestX5101StageValidationPassBasics(unittest.TestCase):
    def test_stage_validation_pass_importable(self) -> None:
        self.assertIsNotNone(StageValidationPass)

    def test_default_engine_registers_stage_validation_pass(self) -> None:
        engine = ValidationEngine.default_engine()
        self.assertEqual(engine.pass_names()[0], "stage_validation")
        self.assertIsInstance(engine.passes[0], StageValidationPass)


class TestX5101NameValidation(unittest.TestCase):
    def test_invalid_identifier_emits_invalid_name_error(self) -> None:
        ast = _ast((_stage("1bad", "provider"),))
        validated = ValidationEngine.default_engine().run(ast)
        codes = [e.code for e in validated.errors]
        self.assertIn("SCENA_STAGE_INVALID_NAME", codes)

    def test_duplicate_names_emit_duplicate_error(self) -> None:
        ast = _ast((_stage("dup", "provider"), _stage("dup", "memory")))
        validated = ValidationEngine.default_engine().run(ast)
        codes = [e.code for e in validated.errors]
        self.assertIn("SCENA_STAGE_DUPLICATE_NAME", codes)

    def test_reserved_name_emits_reserved_error(self) -> None:
        ast = _ast((_stage("metadata", "provider"),))
        validated = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_STAGE_RESERVED_NAME", [e.code for e in validated.errors])


class TestX5101TypeValidation(unittest.TestCase):
    def test_unknown_type_emits_unknown_type_error(self) -> None:
        ast = _ast((_stage("s1", "totally_unknown"),))
        validated = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_STAGE_UNKNOWN_TYPE", [e.code for e in validated.errors])

    def test_schema_category_mismatch_emits_type_mismatch(self) -> None:
        ast = _ast((_stage("s1", "worker", config={"kind": "provider"}),))
        schemas = {
            "worker": {
                "category": "memory",
                "properties": {"kind": {"type": "string"}},
                "required": ["kind"],
            }
        }
        validated = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_STAGE_TYPE_MISMATCH", [e.code for e in validated.errors])

    def test_schema_resolution_attached_to_validated_stage(self) -> None:
        ast = _ast((_stage("s1", "worker", config={"kind": "provider"}),))
        schemas = {
            "worker": {
                "category": "provider",
                "properties": {"kind": {"type": "string"}},
                "required": ["kind"],
            }
        }
        validated = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertEqual(validated.stages[0].schema["category"], "provider")


class TestX5101ConfigValidation(unittest.TestCase):
    def test_missing_required_field(self) -> None:
        ast = _ast((_stage("s1", "worker", config={}),))
        schemas = {"worker": {"required": ["provider"], "properties": {"provider": {"type": "string"}}}}
        validated = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_STAGE_CONFIG_MISSING_REQUIRED", [e.code for e in validated.errors])

    def test_type_mismatch_field(self) -> None:
        ast = _ast((_stage("s1", "worker", config={"retries": "three"}),))
        schemas = {"worker": {"properties": {"retries": {"type": "number"}}}}
        validated = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_STAGE_CONFIG_TYPE_MISMATCH", [e.code for e in validated.errors])

    def test_unknown_field_errors_when_additional_properties_false(self) -> None:
        ast = _ast((_stage("s1", "worker", config={"known": 1, "mystery": 2}),))
        schemas = {
            "worker": {
                "properties": {"known": {"type": "number"}},
                "additionalProperties": False,
            }
        }
        validated = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_STAGE_CONFIG_UNKNOWN_FIELD", [e.code for e in validated.errors])

    def test_unknown_field_warning_mode(self) -> None:
        ast = _ast((_stage("s1", "worker", config={"known": 1, "mystery": 2}),))
        schemas = {
            "worker": {
                "properties": {"known": {"type": "number"}},
                "additionalProperties": "warning",
            }
        }
        validated = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        unknown = [e for e in validated.errors if e.code == "SCENA_STAGE_CONFIG_UNKNOWN_FIELD"]
        self.assertEqual(len(unknown), 1)
        self.assertEqual(unknown[0].severity, "warning")

    def test_default_resolution_applies_schema_defaults(self) -> None:
        ast = _ast((_stage("s1", "worker", config={"provider": "openai"}),))
        schemas = {
            "worker": {
                "required": ["provider", "timeout"],
                "properties": {
                    "provider": {"type": "string"},
                    "timeout": {"type": "number"},
                },
                "defaults": {"timeout": 30},
            }
        }
        validated = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertEqual(validated.stages[0].config["timeout"], 30)

    def test_nested_schema_validation(self) -> None:
        ast = _ast((_stage("s1", "worker", config={"options": {}}),))
        schemas = {
            "worker": {
                "properties": {
                    "options": {
                        "type": "dict",
                        "required": ["mode"],
                        "properties": {"mode": {"type": "string"}},
                    }
                }
            }
        }
        validated = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_STAGE_CONFIG_MISSING_REQUIRED", [e.code for e in validated.errors])


class TestX5101MetadataValidation(unittest.TestCase):
    def test_metadata_type_mismatch(self) -> None:
        ast = _ast((_stage("s1", "worker", metadata={"owner": 123}),))
        schemas = {
            "worker": {
                "metadata_schema": {
                    "properties": {"owner": {"type": "string"}},
                }
            }
        }
        validated = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_STAGE_METADATA_TYPE_MISMATCH", [e.code for e in validated.errors])

    def test_metadata_invalid_unknown_key(self) -> None:
        ast = _ast((_stage("s1", "worker", metadata={"foo": "x"}),))
        schemas = {
            "worker": {
                "metadata_schema": {
                    "required": ["owner"],
                    "properties": {"owner": {"type": "string"}},
                }
            }
        }
        validated = ValidationEngine.default_engine().run(ast, metadata_schemas=schemas)
        self.assertIn("SCENA_STAGE_METADATA_INVALID", [e.code for e in validated.errors])


class TestX5101ReferenceValidation(unittest.TestCase):
    def test_unknown_provider_reference(self) -> None:
        ast = _ast((_stage("s1", "provider", config={"provider": "does_not_exist"}),))
        validated = ValidationEngine.default_engine().run(ast, registry=_RegistryHubStub())
        self.assertIn("SCENA_STAGE_REFERENCE_UNKNOWN", [e.code for e in validated.errors])

    def test_invalid_reference_type(self) -> None:
        ast = _ast((_stage("s1", "provider", config={"provider": 42}),))
        validated = ValidationEngine.default_engine().run(ast, registry=_RegistryHubStub())
        self.assertIn("SCENA_STAGE_REFERENCE_INVALID", [e.code for e in validated.errors])

    def test_unknown_cross_stage_reference(self) -> None:
        ast = _ast((_stage("s1", "provider", config={"depends_on": ["ghost"]}),))
        validated = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_STAGE_REFERENCE_UNKNOWN", [e.code for e in validated.errors])

    def test_self_reference_invalid(self) -> None:
        ast = _ast((_stage("s1", "provider", config={"depends_on": ["s1"]}),))
        validated = ValidationEngine.default_engine().run(ast)
        self.assertIn("SCENA_STAGE_REFERENCE_INVALID", [e.code for e in validated.errors])


class TestX5101ValidatedStageConstruction(unittest.TestCase):
    def test_validated_stage_maps_name_type_config(self) -> None:
        ast = _ast((_stage("alpha", "provider", config={"provider": "openai"}),))
        validated = ValidationEngine.default_engine().run(ast)
        stage = validated.stages[0]
        self.assertEqual(stage.name, "alpha")
        self.assertEqual(stage.type, "provider")
        self.assertEqual(dict(stage.config), {"provider": "openai"})

    def test_validated_stage_metadata_attached(self) -> None:
        ast = _ast((_stage("alpha", "provider", metadata={"owner": "team"}),))
        validated = ValidationEngine.default_engine().run(ast)
        self.assertEqual(dict(validated.stages[0].metadata.values), {"owner": "team"})


class TestX5101Determinism(unittest.TestCase):
    def test_stage_ordering_stable(self) -> None:
        ast = _ast((
            _stage("zeta", "provider"),
            _stage("alpha", "provider"),
            _stage("mid", "provider"),
        ))
        validated = ValidationEngine.default_engine().run(ast)
        # WU-2 §2.2 (S8): authored declaration order is the ordering intent.
        self.assertEqual([s.name for s in validated.stages], ["zeta", "alpha", "mid"])

    def test_error_ordering_stable(self) -> None:
        ast = _ast((_stage("1bad", "totally_unknown"), _stage("1bad", "totally_unknown")))
        validated1 = ValidationEngine.default_engine().run(ast)
        validated2 = ValidationEngine.default_engine().run(ast)
        self.assertEqual(
            [(e.code, e.message, e.severity, e.ast_path) for e in validated1.errors],
            [(e.code, e.message, e.severity, e.ast_path) for e in validated2.errors],
        )

    def test_validated_scena_stable_across_runs(self) -> None:
        ast = _ast((_stage("alpha", "provider", config={"provider": "openai"}),))
        v1 = ValidationEngine.default_engine().run(ast)
        v2 = ValidationEngine.default_engine().run(ast)
        self.assertEqual(v1.to_dict(), v2.to_dict())


class TestX5101ContextAttachment(unittest.TestCase):
    def test_pass_populates_ctx_validated_stages_and_index(self) -> None:
        ast = _ast((_stage("zeta", "provider"), _stage("alpha", "provider")))
        ctx = ValidationContext.for_ast(ast)
        StageValidationPass().run(ctx)
        # WU-2 §2.2 (S8): authored position is the ordering intent — zeta was
        # authored first, so it keeps index 0 (name is only a tie-break).
        self.assertEqual([s.name for s in ctx.validated_stages], ["zeta", "alpha"])
        self.assertEqual(ctx.stage_index, {"zeta": 0, "alpha": 1})


if __name__ == "__main__":
    unittest.main()
