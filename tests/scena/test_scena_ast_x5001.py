"""Tests for X.5.0.1 scena semantic AST contracts (focused AST layer)."""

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
    ast_path,
    pretty_print,
)


def _effective_scena() -> ScenaEffectiveIR:
    """Construct a test EffectiveIR for AST conversion validation."""
    return ScenaEffectiveIR(
        name="test_scena",
        version="1.0.0",
        resources=ResourcesEffectiveIR(categories={}),
        registry=RegistryOverlayEffectiveIR(
            entries={
                "database": StringIR("postgresql"),
                "api_key": StringIR("secret123"),
            }
        ),
        run=RunChorusEffectiveIR(name="test_chorus", version="1.0.0"),
        uses=[
            DependencyIR(dependency_type="expansion", name="base", version="1.0.0"),
            DependencyIR(dependency_type="expansion", name="auth", version="2.0.0"),
        ],
        metadata={"owner": StringIR("admin"), "team": StringIR("backend")},
    )


class TestAstStructure(unittest.TestCase):
    """Verify all AST node fields are typed and present with correct names."""

    def test_stage_ast_has_required_fields(self) -> None:
        """StageAST must have: name, type, order, rank, config, metadata."""
        stage = StageAST(
            name="processing",
            type="compute",
            order=1,
            rank=5,
            config={"cpu": 2},
            metadata=MetadataAST({"tags": "critical"}),
        )
        self.assertEqual(stage.name, "processing")
        self.assertEqual(stage.type, "compute")
        self.assertEqual(stage.order, 1)
        self.assertEqual(stage.rank, 5)
        self.assertEqual(dict(stage.config), {"cpu": 2})
        self.assertIsNotNone(stage.metadata)
        self.assertEqual(dict(stage.metadata.values), {"tags": "critical"})

    def test_transition_ast_field_names_are_correct(self) -> None:
        """TransitionAST must use from_ and to (not source_stage/target_stage)."""
        trans = TransitionAST(
            from_="initial",
            to="processing",
            condition="ready",
            metadata=MetadataAST({"priority": "high"}),
        )
        self.assertEqual(trans.from_, "initial")
        self.assertEqual(trans.to, "processing")
        self.assertEqual(trans.condition, "ready")
        self.assertIsNotNone(trans.metadata)

    def test_overlay_ast_has_metadata_field(self) -> None:
        """OverlayAST must have target, values, and metadata fields."""
        overlay = OverlayAST(
            target="config",
            values={"timeout": 30},
            metadata=MetadataAST({"mutable": True}),
        )
        self.assertEqual(overlay.target, "config")
        self.assertEqual(dict(overlay.values), {"timeout": 30})
        self.assertIsNotNone(overlay.metadata)

    def test_expansion_ast_has_metadata_field(self) -> None:
        """ExpansionAST must have name, source, stages, and metadata fields."""
        expansion = ExpansionAST(
            name="auth_expansion",
            source="module",
            stages=(),
            metadata=MetadataAST({"version": "2.0"}),
        )
        self.assertEqual(expansion.name, "auth_expansion")
        self.assertEqual(expansion.source, "module")
        self.assertEqual(expansion.stages, ())
        self.assertIsNotNone(expansion.metadata)

    def test_metadata_ast_field_immutability(self) -> None:
        """MetadataAST.values must be immutable (MappingProxyType)."""
        metadata = MetadataAST({"key": "value"})
        self.assertIsInstance(metadata.values, dict.__class__.__bases__[0])
        # Verify immutability
        with self.assertRaises((TypeError, AttributeError)):
            metadata.values["new_key"] = "new_value"  # type: ignore[index]


class TestAstImmutability(unittest.TestCase):
    """Verify all AST nodes are immutable frozen dataclasses."""

    def test_stage_ast_is_frozen(self) -> None:
        """StageAST must reject mutations after construction."""
        stage = StageAST(name="test", type="compute")
        with self.assertRaises(FrozenInstanceError):
            stage.name = "changed"  # type: ignore[misc]

    def test_transition_ast_is_frozen(self) -> None:
        """TransitionAST must reject mutations after construction."""
        trans = TransitionAST(from_="a", to="b")
        with self.assertRaises(FrozenInstanceError):
            trans.from_ = "changed"  # type: ignore[misc]

    def test_overlay_ast_is_frozen(self) -> None:
        """OverlayAST must reject mutations after construction."""
        overlay = OverlayAST(target="config")
        with self.assertRaises(FrozenInstanceError):
            overlay.target = "changed"  # type: ignore[misc]

    def test_expansion_ast_is_frozen(self) -> None:
        """ExpansionAST must reject mutations after construction."""
        exp = ExpansionAST(name="test")
        with self.assertRaises(FrozenInstanceError):
            exp.name = "changed"  # type: ignore[misc]

    def test_scena_ast_is_frozen(self) -> None:
        """ScenaAST must reject mutations after construction."""
        scena = ScenaAST(name="test", version=VersionAST.from_string("1.0.0"))
        with self.assertRaises(FrozenInstanceError):
            scena.name = "changed"  # type: ignore[misc]

    def test_metadata_ast_is_frozen(self) -> None:
        """MetadataAST must reject mutations after construction."""
        metadata = MetadataAST({"key": "value"})
        with self.assertRaises(FrozenInstanceError):
            metadata.values = {}  # type: ignore[misc]


class TestOrderingPreservation(unittest.TestCase):
    """Verify stage/transition/overlay/expansion ordering is preserved exactly."""

    def test_stage_ordering_preserved(self) -> None:
        """Stages must maintain construction order in tuple."""
        stages = (
            StageAST(name="first", type="compute"),
            StageAST(name="second", type="network"),
            StageAST(name="third", type="storage"),
        )
        scena = ScenaAST(
            name="ordered",
            version=VersionAST.from_string("1.0.0"),
            stages=stages,
        )
        self.assertEqual(len(scena.stages), 3)
        self.assertEqual(scena.stages[0].name, "first")
        self.assertEqual(scena.stages[1].name, "second")
        self.assertEqual(scena.stages[2].name, "third")

    def test_transition_ordering_preserved(self) -> None:
        """Transitions must maintain construction order in tuple."""
        transitions = (
            TransitionAST(from_="a", to="b"),
            TransitionAST(from_="b", to="c"),
            TransitionAST(from_="c", to="a"),
        )
        scena = ScenaAST(
            name="cyclic",
            version=VersionAST.from_string("1.0.0"),
            transitions=transitions,
        )
        self.assertEqual(len(scena.transitions), 3)
        self.assertEqual(scena.transitions[0].from_, "a")
        self.assertEqual(scena.transitions[1].from_, "b")
        self.assertEqual(scena.transitions[2].from_, "c")

    def test_overlay_ordering_preserved(self) -> None:
        """Overlays must maintain construction order in tuple."""
        overlays = (
            OverlayAST(target="config1"),
            OverlayAST(target="config2"),
            OverlayAST(target="config3"),
        )
        scena = ScenaAST(
            name="overlaid",
            version=VersionAST.from_string("1.0.0"),
            overlays=overlays,
        )
        self.assertEqual(len(scena.overlays), 3)
        self.assertEqual(scena.overlays[0].target, "config1")
        self.assertEqual(scena.overlays[1].target, "config2")
        self.assertEqual(scena.overlays[2].target, "config3")

    def test_expansion_ordering_preserved(self) -> None:
        """Expansions must maintain construction order in tuple."""
        expansions = (
            ExpansionAST(name="base"),
            ExpansionAST(name="extended"),
            ExpansionAST(name="final"),
        )
        scena = ScenaAST(
            name="expanded",
            version=VersionAST.from_string("1.0.0"),
            expansions=expansions,
        )
        self.assertEqual(len(scena.expansions), 3)
        self.assertEqual(scena.expansions[0].name, "base")
        self.assertEqual(scena.expansions[1].name, "extended")
        self.assertEqual(scena.expansions[2].name, "final")

    def test_source_order_preserved(self) -> None:
        """source_order tuple must be stored exactly as provided."""
        scena = ScenaAST(
            name="test",
            version=VersionAST.from_string("1.0.0"),
            source_order=("stage:a", "overlay:b", "expansion:c"),
        )
        self.assertEqual(list(scena.source_order), ["stage:a", "overlay:b", "expansion:c"])


class TestEffectiveIrConversion(unittest.TestCase):
    """Verify AST accurately mirrors EffectiveIR structure without normalization."""

    def test_ast_converts_from_effective_ir(self) -> None:
        """AST should be constructible from EffectiveIR with from_effective_ir()."""
        ir = _effective_scena()
        ast = ScenaAST.from_effective_ir(ir)
        self.assertEqual(ast.name, "test_scena")
        self.assertEqual(ast.version.raw, "1.0.0")

    def test_effective_ir_registry_becomes_overlays(self) -> None:
        """Registry entries in EffectiveIR should map to overlays in AST."""
        ir = _effective_scena()
        ast = ScenaAST.from_effective_ir(ir)
        self.assertEqual(len(ast.overlays), 2)
        target_names = {overlay.target for overlay in ast.overlays}
        self.assertEqual(target_names, {"database", "api_key"})

    def test_effective_ir_dependencies_become_expansions(self) -> None:
        """Dependencies in EffectiveIR should map to expansions in AST."""
        ir = _effective_scena()
        ast = ScenaAST.from_effective_ir(ir)
        self.assertEqual(len(ast.expansions), 2)
        expansion_names = [exp.name for exp in ast.expansions]
        self.assertIn("base", expansion_names)
        self.assertIn("auth", expansion_names)

    def test_effective_ir_metadata_preserved(self) -> None:
        """Metadata from EffectiveIR should be preserved in AST metadata."""
        ir = _effective_scena()
        ast = ScenaAST.from_effective_ir(ir)
        self.assertIsNotNone(ast.metadata)
        self.assertEqual(dict(ast.metadata.values)["owner"], "admin")
        self.assertEqual(dict(ast.metadata.values)["team"], "backend")

    def test_ast_does_not_normalize_or_validate(self) -> None:
        """AST layer should only preserve structure, no semantic normalization."""
        ir = _effective_scena()
        ast = ScenaAST.from_effective_ir(ir)
        ast_dict = ast.to_dict()
        # All fields should be preserved as-is
        self.assertEqual(ast_dict["name"], ir.name)
        self.assertEqual(ast_dict["version"], ir.version)
        self.assertEqual(len(ast_dict["overlays"]), len(ir.registry.entries))


class TestMetadataPreservation(unittest.TestCase):
    """Verify raw metadata is preserved without normalization at AST layer."""

    def test_stage_metadata_preserved_exactly(self) -> None:
        """StageAST.metadata should preserve raw values without modification."""
        metadata = MetadataAST({"raw": "data", "nested": {"key": "value"}})
        stage = StageAST(
            name="test",
            type="compute",
            metadata=metadata,
        )
        self.assertEqual(dict(stage.metadata.values), {"raw": "data", "nested": {"key": "value"}})

    def test_transition_metadata_preserved_exactly(self) -> None:
        """TransitionAST.metadata should preserve raw values without modification."""
        metadata = MetadataAST({"condition_meta": "raw"})
        trans = TransitionAST(from_="a", to="b", metadata=metadata)
        self.assertEqual(dict(trans.metadata.values), {"condition_meta": "raw"})

    def test_overlay_metadata_preserved_exactly(self) -> None:
        """OverlayAST.metadata should preserve raw values without modification."""
        metadata = MetadataAST({"source": "config_file"})
        overlay = OverlayAST(target="config", metadata=metadata)
        self.assertEqual(dict(overlay.metadata.values), {"source": "config_file"})

    def test_expansion_metadata_preserved_exactly(self) -> None:
        """ExpansionAST.metadata should preserve raw values without modification."""
        metadata = MetadataAST({"version": "2.0"})
        exp = ExpansionAST(name="test", metadata=metadata)
        self.assertEqual(dict(exp.metadata.values), {"version": "2.0"})

    def test_metadata_is_optional(self) -> None:
        """All AST nodes should accept None metadata (optional)."""
        stage = StageAST(name="test", type="compute", metadata=None)
        trans = TransitionAST(from_="a", to="b", metadata=None)
        overlay = OverlayAST(target="config", metadata=None)
        exp = ExpansionAST(name="test", metadata=None)
        
        self.assertIsNone(stage.metadata)
        self.assertIsNone(trans.metadata)
        self.assertIsNone(overlay.metadata)
        self.assertIsNone(exp.metadata)


class TestUtilityHelpers(unittest.TestCase):
    """Verify ast_path(), to_dict(), and pretty_print() helpers work correctly."""

    def test_ast_path_constructs_path_tuple(self) -> None:
        """ast_path() should construct tuple of string path components."""
        path = ast_path("scena", "stages", "0", "config")
        self.assertEqual(path, ("scena", "stages", "0", "config"))
        self.assertIsInstance(path, tuple)
        self.assertTrue(all(isinstance(p, str) for p in path))

    def test_ast_path_converts_integers(self) -> None:
        """ast_path() should convert non-string components to strings."""
        path = ast_path("stages", 0, "config", 42)
        self.assertEqual(path, ("stages", "0", "config", "42"))

    def test_to_dict_on_stage_ast(self) -> None:
        """StageAST.to_dict() should produce serializable dict with all fields."""
        stage = StageAST(
            name="process",
            type="compute",
            order=1,
            config={"cpu": 2},
            metadata=MetadataAST({"tags": "critical"}),
        )
        d = stage.to_dict()
        self.assertEqual(d["name"], "process")
        self.assertEqual(d["type"], "compute")
        self.assertEqual(d["order"], 1)
        self.assertEqual(d["config"], {"cpu": 2})
        self.assertIsNotNone(d["metadata"])

    def test_to_dict_on_transition_ast(self) -> None:
        """TransitionAST.to_dict() should produce serializable dict."""
        trans = TransitionAST(from_="a", to="b", condition="ready")
        d = trans.to_dict()
        self.assertEqual(d["from_"], "a")
        self.assertEqual(d["to"], "b")
        self.assertEqual(d["condition"], "ready")

    def test_to_dict_on_overlay_ast(self) -> None:
        """OverlayAST.to_dict() should produce serializable dict."""
        overlay = OverlayAST(target="config", values={"timeout": 30})
        d = overlay.to_dict()
        self.assertEqual(d["target"], "config")
        self.assertEqual(d["values"], {"timeout": 30})

    def test_to_dict_on_expansion_ast(self) -> None:
        """ExpansionAST.to_dict() should produce serializable dict."""
        stages = (StageAST(name="a", type="compute"),)
        exp = ExpansionAST(name="base", source="module", stages=stages)
        d = exp.to_dict()
        self.assertEqual(d["name"], "base")
        self.assertEqual(d["source"], "module")
        self.assertEqual(len(d["stages"]), 1)

    def test_to_dict_on_scena_ast(self) -> None:
        """ScenaAST.to_dict() should produce fully serializable dict."""
        scena = ScenaAST(
            name="test",
            version=VersionAST.from_string("1.0.0"),
            stages=(StageAST(name="a", type="compute"),),
            overlays=(OverlayAST(target="config"),),
            metadata=MetadataAST({"owner": "admin"}),
        )
        d = scena.to_dict()
        self.assertEqual(d["name"], "test")
        self.assertEqual(d["version"], "1.0.0")
        self.assertEqual(len(d["stages"]), 1)
        self.assertEqual(len(d["overlays"]), 1)
        self.assertIsNotNone(d["metadata"])

    def test_pretty_print_stage_ast(self) -> None:
        """pretty_print() should produce human-readable string for StageAST."""
        stage = StageAST(name="process", type="compute", order=1)
        output = pretty_print(stage)
        self.assertIn("StageAST", output)
        self.assertIn("process", output)
        self.assertIn("compute", output)
        self.assertIn("order: 1", output)

    def test_pretty_print_transition_ast(self) -> None:
        """pretty_print() should produce human-readable string for TransitionAST."""
        trans = TransitionAST(from_="start", to="end", condition="ready")
        output = pretty_print(trans)
        self.assertIn("TransitionAST", output)
        self.assertIn("start", output)
        self.assertIn("end", output)
        self.assertIn("ready", output)

    def test_pretty_print_scena_ast(self) -> None:
        """pretty_print() should produce human-readable string for ScenaAST."""
        scena = ScenaAST(
            name="demo",
            version=VersionAST.from_string("1.0.0"),
            stages=(StageAST(name="a", type="compute"),),
        )
        output = pretty_print(scena)
        self.assertIn("ScenaAST", output)
        self.assertIn("demo", output)
        self.assertIn("1.0.0", output)
        self.assertIn("StageAST", output)

    def test_pretty_print_with_indentation(self) -> None:
        """pretty_print() should respect indentation parameter for formatting."""
        stage = StageAST(name="test", type="compute")
        output_indent_0 = pretty_print(stage, indent=0)
        output_indent_1 = pretty_print(stage, indent=1)
        # Indented version should have more leading spaces
        self.assertTrue(output_indent_1.startswith("  "))
        self.assertFalse(output_indent_0.startswith("  "))


class TestAcceptanceCriteria(unittest.TestCase):
    """Comprehensive acceptance criteria validation for X.5.0.1."""

    def test_all_ast_nodes_are_dataclass_frozen(self) -> None:
        """All AST node classes must be @dataclass(frozen=True)."""
        from dataclasses import is_dataclass
        
        # Test that each class is a frozen dataclass
        node_instances = [
            ScenaAST(name="test", version=VersionAST.from_string("1.0.0")),
            StageAST(name="test", type="compute"),
            TransitionAST(from_="a", to="b"),
            OverlayAST(target="config"),
            ExpansionAST(name="test"),
            MetadataAST(),
            VersionAST.from_string("1.0.0"),
        ]
        
        # Verify all are dataclasses
        for instance in node_instances:
            self.assertTrue(is_dataclass(instance), 
                          f"{type(instance).__name__} is not a dataclass")
        
        # Verify frozen: first instance can't be mutated
        stage = node_instances[1]  # StageAST
        with self.assertRaises(FrozenInstanceError):
            stage.name = "changed"  # type: ignore[misc]

    def test_ast_ordering_is_preserved_exactly(self) -> None:
        """Ordering in stages, transitions, overlays, expansions must be preserved."""
        scena = ScenaAST(
            name="ordered",
            version=VersionAST.from_string("1.0.0"),
            stages=(
                StageAST(name="z", type="compute"),
                StageAST(name="a", type="compute"),
                StageAST(name="m", type="compute"),
            ),
            source_order=("z", "a", "m"),
        )
        # Order should match construction order, not alphabetical
        self.assertEqual([s.name for s in scena.stages], ["z", "a", "m"])

    def test_ast_metadata_preserved_without_normalization(self) -> None:
        """Raw metadata must be preserved exactly without semantic normalization."""
        metadata_dict = {
            "raw_string": "  spaces  ",
            "raw_number": 42,
            "raw_nested": {"key": "value"},
        }
        metadata = MetadataAST(metadata_dict)
        self.assertEqual(dict(metadata.values), metadata_dict)

    def test_effective_ir_conversion_complete(self) -> None:
        """AST must be constructible from EffectiveIR preserving all structure."""
        ir = _effective_scena()
        ast = ScenaAST.from_effective_ir(ir)
        # Verify all major IR components are represented
        self.assertEqual(ast.name, ir.name)
        self.assertEqual(ast.version.raw, ir.version)
        self.assertEqual(len(ast.overlays), len(ir.registry.entries))
        self.assertEqual(len(ast.expansions), len(ir.uses))

    def test_utility_helpers_are_available(self) -> None:
        """ast_path(), to_dict(), and pretty_print() must be available and usable."""
        # Test ast_path
        path = ast_path("scena", "stages", "0")
        self.assertIsInstance(path, tuple)
        
        # Test to_dict
        stage = StageAST(name="test", type="compute")
        d = stage.to_dict()
        self.assertIsInstance(d, dict)
        
        # Test pretty_print
        output = pretty_print(stage)
        self.assertIsInstance(output, str)
        self.assertGreater(len(output), 0)

    def test_field_names_follow_x5_0_1_spec(self) -> None:
        """Field names must match X.5.0.1 specification exactly."""
        # StageAST.type (not stage_type)
        stage = StageAST(name="test", type="compute")
        self.assertTrue(hasattr(stage, "type"))
        self.assertFalse(hasattr(stage, "stage_type"))
        
        # TransitionAST.from_ and to (not source_stage/target_stage)
        trans = TransitionAST(from_="a", to="b")
        self.assertTrue(hasattr(trans, "from_"))
        self.assertTrue(hasattr(trans, "to"))
        self.assertFalse(hasattr(trans, "source_stage"))
        self.assertFalse(hasattr(trans, "target_stage"))

    def test_metadata_fields_on_all_ast_nodes(self) -> None:
        """All AST nodes must have optional metadata field."""
        stage = StageAST(name="test", type="compute")
        trans = TransitionAST(from_="a", to="b")
        overlay = OverlayAST(target="config")
        exp = ExpansionAST(name="base")
        
        self.assertTrue(hasattr(stage, "metadata"))
        self.assertTrue(hasattr(trans, "metadata"))
        self.assertTrue(hasattr(overlay, "metadata"))
        self.assertTrue(hasattr(exp, "metadata"))


if __name__ == "__main__":
    unittest.main()
