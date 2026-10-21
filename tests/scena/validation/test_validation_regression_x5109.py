"""X.5.1.9 Validation Regression Suite.

Locks validation-layer stability across structural contracts, deterministic
ordering, metadata normalization, snapshot baselines, and fixture-driven
pipeline validation.
"""

from __future__ import annotations

import dataclasses
import difflib
import hashlib
import json
import unittest
from dataclasses import FrozenInstanceError, dataclass
from pathlib import Path
from typing import Any

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.parser.ast import parse_chord_file
from chorais.scena.ast import (
    ExpansionAST,
    MetadataAST,
    OverlayAST,
    ScenaAST,
    StageAST,
    TransitionAST,
    VersionAST,
)
from chorais.scena.validated import (
    ValidatedExpansion,
    ValidatedMetadata,
    ValidatedOverlay,
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
)
from chorais.scena.validation.api import validate_scena
from chorais.scena.validation.engine import ValidationEngine

SNAPSHOT_DIR = Path(__file__).resolve().parents[2] / "fixtures" / "scena" / "validated" / "snapshots"
PIPELINE_FIXTURE_DIR = Path(__file__).resolve().parents[2] / "fixtures" / "scena" / "pipeline"

_SEVERITY_ORDER = {"error": 0, "warning": 1, "info": 2}


@dataclass
class _ScenaRegistry:
    choruses: dict[str, object]
    registry_entries: dict[str, object] | None = None

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, object]:
        return dict(self.registry_entries or {})


def _json_text(payload: Any) -> str:
    return json.dumps(payload, indent=2, sort_keys=True) + "\n"


def _fingerprint(validated: ValidatedScena) -> str:
    payload = _json_text(validated.to_dict()).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _assert_snapshot(test_case: unittest.TestCase, snapshot_name: str, payload: Any) -> None:
    import os
    path = SNAPSHOT_DIR / snapshot_name
    actual = _json_text(payload)
    
    if os.environ.get("UPDATE_SNAPSHOTS") == "1":
        path.write_text(actual, encoding="utf-8")
        return

    expected = path.read_text(encoding="utf-8")

    if expected == actual:
        return

    expected_lines = expected.splitlines()
    actual_lines = actual.splitlines()
    diff = "\n".join(
        difflib.unified_diff(
            expected_lines,
            actual_lines,
            fromfile=f"expected:{snapshot_name}",
            tofile=f"actual:{snapshot_name}",
            lineterm="",
        )
    )

    test_case.fail(
        "Regression snapshot drift detected.\n"
        f"snapshot={snapshot_name}\n"
        "Use the diff below to diagnose ordering/structure/metadata/error drift.\n"
        f"{diff}"
    )


def _schema_map() -> dict[str, Any]:
    return {
        "stage.metadata": {
            "type": "object",
            "properties": {
                "policy": {"type": "string", "default": "default_policy"},
                "mode": {"type": "string", "default": "safe"},
                "a": {"type": "object"},
                "z": {"type": "number"},
            },
            "defaults": {"policy": "default_policy", "mode": "safe"},
            "additionalProperties": True,
        },
        "transition.metadata": {
            "type": "object",
            "properties": {
                "a": {"type": "number"},
                "z": {"type": "number"},
                "k": {"type": "string"},
            },
            "additionalProperties": True,
        },
        "overlay.metadata": {
            "type": "object",
            "properties": {"owner": {"type": "string"}},
            "additionalProperties": True,
        },
        "expansion.metadata": {
            "type": "object",
            "properties": {"priority": {"type": "number"}},
            "additionalProperties": True,
        },
        "metadata": {
            "type": "object",
            "properties": {
                "engine_version": {"type": "string"},
                "a": {"type": "object"},
                "z": {"type": "number"},
                "mode": {"type": "string", "default": "strict"},
            },
            "defaults": {"mode": "strict"},
            "additionalProperties": True,
        },
    }


def _version(raw: str = "1.0.0") -> VersionAST:
    return VersionAST(raw=raw, major=1, minor=0, patch=0)


def _snapshot_ast() -> ScenaAST:
    return ScenaAST(
        name="regression_demo",
        version=_version(),
        stages=(
            StageAST(
                name="beta",
                type="persona",
                config={"kind": "persona"},
                metadata=MetadataAST(values={"z": 1, "a": {"y": 2, "x": 1}}),
            ),
            StageAST(
                name="alpha",
                type="persona",
                config={"kind": "persona"},
                metadata=MetadataAST(values={}),
            ),
        ),
        transitions=(
            TransitionAST(
                from_="beta",
                to="alpha",
                condition="stages.alpha.ready == true",
                metadata=MetadataAST(values={"z": 2, "a": 1}),
            ),
            TransitionAST(
                from_="alpha",
                to="beta",
                metadata=MetadataAST(values={"k": "v"}),
            ),
        ),
        overlays=(
            OverlayAST(
                target="alpha",
                values={"temperature": 0.9},
                metadata=MetadataAST(values={"owner": "ops"}),
            ),
        ),
        expansions=(
            ExpansionAST(
                name="base_chain",
                source="alpha",
                stages=(StageAST(name="omega", type="persona", config={"kind": "persona"}),),
                metadata=MetadataAST(values={"priority": 1}),
            ),
        ),
        metadata=MetadataAST(values={"engine_version": "1.0.0", "z": 9, "a": {"k2": 2, "k1": 1}}),
    )


def _error_ast() -> ScenaAST:
    return ScenaAST(
        name="regression_errors",
        version=_version(),
        stages=(
            StageAST(name="bad name", type="persona", config={"kind": "persona", "depends_on": ["missing_stage"]}),
            StageAST(name="ok", type="persona", config={"kind": "persona"}),
        ),
        transitions=(TransitionAST(from_="ok", to="missing_stage", condition="stage.unknown and ???"),),
        metadata=MetadataAST(values={"engine_version": "2.0.0"}),
    )


from chord.lowering.scena_merge import ScenaMerger

def _validate_fixture_pipeline(fixture_name: str) -> ValidatedScena:
    path = PIPELINE_FIXTURE_DIR / fixture_name
    parsed_ast = parse_chord_file(str(path))
    file_ir = IRBuilder().build_file_ir(parsed_ast)
    scena_ir = next(iter(file_ir.scenas.values()))
    
    registry = _ScenaRegistry(choruses=dict(file_ir.choruses))
    effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
        scena_ir,
        registry,
    )
    ast = ScenaAST.from_effective_ir(effective)
    return validate_scena(ast, registry=None)
    return validate_scena(semantic_ast)


class TestX5109StructuralRegression(unittest.TestCase):
    def test_validated_structure_contracts_are_stable(self) -> None:
        validated = validate_scena(_snapshot_ast(), metadata_schemas=_schema_map())

        self.assertIsInstance(validated, ValidatedScena)
        self.assertIsInstance(validated.stages[0], ValidatedStage)
        self.assertIsInstance(validated.transitions[0], ValidatedTransition)
        self.assertIsInstance(validated.metadata, ValidatedMetadata)
        self.assertIsInstance(validated.overlays[0], ValidatedOverlay)
        self.assertIsInstance(validated.expansions[0], ValidatedExpansion)

        self.assertEqual(
            tuple(field.name for field in dataclasses.fields(ValidatedScena)),
            ("name", "version", "extends", "stages", "transitions", "overlays", "expansions", "metadata", "errors", "origins"),
        )
        self.assertEqual(
            tuple(field.name for field in dataclasses.fields(ValidatedStage)),
            ("name", "type", "index", "config", "metadata", "schema", "source_order"),
        )
        self.assertEqual(
            tuple(field.name for field in dataclasses.fields(ValidatedTransition)),
            ("from_", "to", "index", "condition", "kind", "metadata", "is_valid", "error", "source_order"),
        )
        self.assertEqual(
            tuple(field.name for field in dataclasses.fields(ValidatedMetadata)),
            ("values", "schema", "errors"),
        )

    def test_immutability_contracts_hold(self) -> None:
        validated = validate_scena(_snapshot_ast(), metadata_schemas=_schema_map())

        with self.assertRaises(FrozenInstanceError):
            validated.name = "mutated"
        with self.assertRaises(FrozenInstanceError):
            validated.stages[0].name = "mutated"
        with self.assertRaises(FrozenInstanceError):
            validated.transitions[0].to = "mutated"
        with self.assertRaises(TypeError):
            validated.stages[0].config["new"] = 1


class TestX5109SnapshotRegression(unittest.TestCase):
    def test_validated_scena_snapshot(self) -> None:
        validated = validate_scena(_snapshot_ast(), metadata_schemas=_schema_map())
        _assert_snapshot(self, "validated_scena_snapshot.json", validated.to_dict())

    def test_validated_metadata_snapshot(self) -> None:
        validated = validate_scena(_snapshot_ast(), metadata_schemas=_schema_map())
        _assert_snapshot(self, "validated_metadata_snapshot.json", validated.metadata.to_dict() if validated.metadata else {})

    def test_validated_transition_snapshot(self) -> None:
        validated = validate_scena(_snapshot_ast(), metadata_schemas=_schema_map())
        _assert_snapshot(self, "validated_transitions_snapshot.json", [t.to_dict() for t in validated.transitions])

    def test_error_snapshot(self) -> None:
        validated = validate_scena(_error_ast())
        _assert_snapshot(self, "validated_errors_snapshot.json", [err.to_dict() for err in validated.errors])


class TestX5109DeterminismRegression(unittest.TestCase):
    def test_repeat_validation_is_identical_and_fingerprint_stable(self) -> None:
        validated1 = validate_scena(_snapshot_ast(), metadata_schemas=_schema_map())
        validated2 = validate_scena(_snapshot_ast(), metadata_schemas=_schema_map())

        self.assertEqual(validated1, validated2)
        self.assertEqual(validated1.to_dict(), validated2.to_dict())
        self.assertEqual(_fingerprint(validated1), _fingerprint(validated2))

    def test_ast_declaration_order_is_ordering_intent(self) -> None:
        # WU-2 §2.2 (S8): authored declaration order is the semantics-bearing
        # ordering key; metadata key order is normalised, stage/transition order
        # follows declaration order.
        ast_a = ScenaAST(
            name="order_demo",
            version=_version(),
            stages=(
                StageAST(name="b", type="persona", config={"kind": "persona"}),
                StageAST(name="a", type="persona", config={"kind": "persona"}),
            ),
            transitions=(TransitionAST(from_="b", to="a"), TransitionAST(from_="a", to="b")),
            metadata=MetadataAST(values={"engine_version": "1.0.0", "z": 1, "a": 2}),
        )
        ast_b = ScenaAST(
            name="order_demo",
            version=_version(),
            stages=(
                StageAST(name="a", type="persona", config={"kind": "persona"}),
                StageAST(name="b", type="persona", config={"kind": "persona"}),
            ),
            transitions=(TransitionAST(from_="a", to="b"), TransitionAST(from_="b", to="a")),
            metadata=MetadataAST(values={"a": 2, "engine_version": "1.0.0", "z": 1}),
        )

        v1 = validate_scena(ast_a)
        v2 = validate_scena(ast_b)

        self.assertEqual([s.name for s in v1.stages], ["b", "a"])
        self.assertEqual([s.name for s in v2.stages], ["a", "b"])
        self.assertNotEqual(v1.to_dict(), v2.to_dict())
        self.assertEqual(
            [(t.from_, t.to) for t in v1.transitions],
            [("b", "a"), ("a", "b")],
        )

    def test_indices_are_deterministic(self) -> None:
        validated = validate_scena(_snapshot_ast(), metadata_schemas=_schema_map())
        self.assertEqual([stage.index for stage in validated.stages], list(range(len(validated.stages))))
        self.assertEqual(
            [transition.index for transition in validated.transitions],
            list(range(len(validated.transitions))),
        )


class TestX5109MetadataNormalizationRegression(unittest.TestCase):
    def test_nested_metadata_keys_are_lexicographically_normalized(self) -> None:
        validated = validate_scena(_snapshot_ast(), metadata_schemas=_schema_map())

        root_keys = list(validated.metadata.values.keys())
        self.assertEqual(root_keys, sorted(root_keys))

        nested_root_keys = list(validated.metadata.values["a"].keys())
        self.assertEqual(nested_root_keys, sorted(nested_root_keys))

    def test_precedence_lattice_local_then_inherited_then_default(self) -> None:
        ast = ScenaAST(
            name="precedence_demo",
            version=_version(),
            stages=(
                StageAST(
                    name="local_stage",
                    type="persona",
                    config={"kind": "persona"},
                    metadata=MetadataAST(values={"policy": "local_policy"}),
                ),
                StageAST(
                    name="inherited_stage",
                    type="persona",
                    config={"kind": "persona"},
                    metadata=MetadataAST(values={}),
                ),
            ),
            metadata=MetadataAST(values={"policy": "root_policy"}),
        )
        schemas = {
            "stage.metadata": {
                "type": "object",
                "properties": {
                    "policy": {"type": "string", "default": "default_policy"},
                    "mode": {"type": "string", "default": "safe"},
                },
                "defaults": {"policy": "default_policy", "mode": "safe"},
                "additionalProperties": True,
            },
            "metadata": {
                "type": "object",
                "properties": {
                    "policy": {"type": "string", "default": "default_policy"},
                    "mode": {"type": "string", "default": "strict"},
                },
                "defaults": {"policy": "default_policy", "mode": "strict"},
                "additionalProperties": True,
            },
        }

        validated = validate_scena(ast, metadata_schemas=schemas)
        by_name = {stage.name: stage for stage in validated.stages}

        self.assertEqual(by_name["local_stage"].metadata.values["policy"], "local_policy")
        self.assertEqual(by_name["inherited_stage"].metadata.values["policy"], "root_policy")
        self.assertEqual(by_name["local_stage"].metadata.values["mode"], "strict")
        self.assertEqual(by_name["inherited_stage"].metadata.values["mode"], "strict")


class TestX5109ErrorOrderingRegression(unittest.TestCase):
    def test_error_ordering_remains_canonical(self) -> None:
        validated = validate_scena(_error_ast())
        rows = [
            (
                err.severity,
                err.semantic_path or "scena",
                ".".join(err.ast_path),
                err.code,
                err.message,
            )
            for err in validated.errors
        ]

        expected = sorted(
            rows,
            key=lambda row: (
                _SEVERITY_ORDER.get(row[0], 99),
                row[1],
                row[2],
                row[3],
                row[4],
            ),
        )
        self.assertEqual(rows, expected)

    def test_all_errors_provide_actionable_suggested_fix(self) -> None:
        validated = validate_scena(_error_ast())
        self.assertGreater(len(validated.errors), 0)
        for err in validated.errors:
            self.assertIsNotNone(err.suggested_fix, msg=f"missing fix for {err.code}")
            self.assertTrue(str(err.suggested_fix).strip(), msg=f"blank fix for {err.code}")

    def test_schema_remap_preserves_specific_fix_hints(self) -> None:
        ast = ScenaAST(
            name="schema_fix_demo",
            version=_version(),
            stages=(StageAST(name="s1", type="persona", config={"kind": "persona"}),),
        )
        validated = validate_scena(
            ast,
            metadata_schemas={
                "persona": {
                    "type": "object",
                    "properties": {
                        "kind": {"type": "string"},
                        "model": {"type": "string"},
                    },
                    "required": ["model"],
                    "additionalProperties": True,
                }
            },
        )

        target = [err for err in validated.errors if err.code == "SCENA_STAGE_CONFIG_MISSING_REQUIRED"]
        self.assertGreater(len(target), 0)
        self.assertIn("required", (target[0].suggested_fix or "").lower())


class TestX5109CrossPassRegression(unittest.TestCase):
    def test_default_engine_pass_contract_and_combined_stability(self) -> None:
        engine = ValidationEngine.default_engine()
        self.assertEqual(
            engine.pass_names(),
            [
                "stage_validation",
                "transition_validation",
                "metadata_validation",
                "overlay_expansion_prevalidation",
                "version_validation",
                "error_aggregation",
                "determinism_validation",
            ],
        )

        v1 = validate_scena(_snapshot_ast(), metadata_schemas=_schema_map())
        v2 = validate_scena(_snapshot_ast(), metadata_schemas=_schema_map())
        self.assertEqual(v1.to_dict(), v2.to_dict())
        self.assertEqual(_fingerprint(v1), _fingerprint(v2))


class TestX5109FullPipelineRegression(unittest.TestCase):
    def test_pipeline_minimal_fixture_snapshot(self) -> None:
        validated = _validate_fixture_pipeline("minimal.chorais")
        _assert_snapshot(self, "pipeline_minimal_validated_snapshot.json", validated.to_dict())

    def test_pipeline_full_fixture_is_deterministic(self) -> None:
        first = _validate_fixture_pipeline("full.chorais")
        second = _validate_fixture_pipeline("full.chorais")
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(_fingerprint(first), _fingerprint(second))

    def test_all_pipeline_fixtures_are_deterministic(self) -> None:
        fixtures = sorted(path for path in PIPELINE_FIXTURE_DIR.glob("*.chorais"))
        self.assertGreater(len(fixtures), 0)
        for path in fixtures:
            first = _validate_fixture_pipeline(path.name)
            second = _validate_fixture_pipeline(path.name)
            self.assertEqual(
                first.to_dict(),
                second.to_dict(),
                msg=f"non-deterministic validated output for fixture {path.name}",
            )


if __name__ == "__main__":
    unittest.main()
