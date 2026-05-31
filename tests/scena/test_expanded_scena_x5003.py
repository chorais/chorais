"""Test suite for X.5.0.3 — Expanded Scena Model (Macro Expansion Layer)."""

import unittest
from typing import Any

from chorais.scena.ast import ScenaAST, StageAST, TransitionAST, MetadataAST
from chorais.scena.expanded import (
    ExpandedScena,
    ExpandedStage,
    ExpandedTransition,
    ExpandedMetadata,
    ExpansionOrigin,
    ExpansionTraceEntry,
)
from chorais.scena.errors import ScenaExpansionError
from chorais.scena.validated import (
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
    ValidatedMetadata,
    VersionAST,
)


class TestExpandedScenaStructure(unittest.TestCase):
    """Test that ExpandedScena has the required structure and fields."""

    def test_expanded_scena_has_all_required_fields(self) -> None:
        """ExpandedScena must have name, version, stages, transitions, metadata, expansion_trace, errors."""
        expanded = ExpandedScena(
            name="test_scena",
            version=VersionAST(raw="1.0.0", major=1, minor=0, patch=0),
            stages=(),
            transitions=(),
            metadata=None,
            expansion_trace=(),
            errors=(),
        )
        self.assertEqual(expanded.name, "test_scena")
        self.assertIsNotNone(expanded.version)
        self.assertEqual(len(expanded.stages), 0)
        self.assertEqual(len(expanded.transitions), 0)
        self.assertIsNone(expanded.metadata)
        self.assertEqual(len(expanded.expansion_trace), 0)
        self.assertEqual(len(expanded.errors), 0)

    def test_expanded_stage_has_required_fields(self) -> None:
        """ExpandedStage must have name, type, config, metadata, origin."""
        stage = ExpandedStage(
            name="test_stage",
            type="sequence",
            config={"key": "value"},
            metadata=None,
            origin=ExpansionOrigin("ast"),
        )
        self.assertEqual(stage.name, "test_stage")
        self.assertEqual(stage.type, "sequence")
        self.assertEqual(dict(stage.config), {"key": "value"})
        self.assertIsNone(stage.metadata)
        self.assertEqual(stage.origin.source_type, "ast")

    def test_expanded_transition_has_required_fields(self) -> None:
        """ExpandedTransition must have from_, to, condition, metadata, origin, is_valid, error."""
        transition = ExpandedTransition(
            from_="start",
            to="end",
            condition=None,
            metadata=None,
            origin=ExpansionOrigin("ast"),
            is_valid=True,
            error=None,
        )
        self.assertEqual(transition.from_, "start")
        self.assertEqual(transition.to, "end")
        self.assertIsNone(transition.condition)
        self.assertIsNone(transition.metadata)
        self.assertTrue(transition.is_valid)
        self.assertIsNone(transition.error)

    def test_expansion_metadata_has_required_fields(self) -> None:
        """ExpandedMetadata must have values, schema, errors."""
        metadata = ExpandedMetadata(
            values={"key": "value"},
            schema={"type": "object"},
            errors=(),
        )
        self.assertEqual(dict(metadata.values), {"key": "value"})
        self.assertEqual(dict(metadata.schema), {"type": "object"})
        self.assertEqual(len(metadata.errors), 0)

    def test_expansion_origin_has_required_fields(self) -> None:
        """ExpansionOrigin must have source_type, source_name, path."""
        origin = ExpansionOrigin(
            source_type="ast",
            source_name="test",
            path="stages.test",
        )
        self.assertEqual(origin.source_type, "ast")
        self.assertEqual(origin.source_name, "test")
        self.assertEqual(origin.path, "stages.test")


class TestExpandedScenaImmutability(unittest.TestCase):
    """Test that ExpandedScena and related classes are immutable."""

    def test_expanded_scena_is_frozen(self) -> None:
        """ExpandedScena must be immutable."""
        expanded = ExpandedScena(name="test")
        with self.assertRaises(Exception):  # FrozenInstanceError
            expanded.name = "modified"  # type: ignore

    def test_expanded_stage_is_frozen(self) -> None:
        """ExpandedStage must be immutable."""
        stage = ExpandedStage(name="test", type="sequence")
        with self.assertRaises(Exception):  # FrozenInstanceError
            stage.name = "modified"  # type: ignore

    def test_expanded_transition_is_frozen(self) -> None:
        """ExpandedTransition must be immutable."""
        transition = ExpandedTransition(from_="a", to="b")
        with self.assertRaises(Exception):  # FrozenInstanceError
            transition.from_ = "modified"  # type: ignore

    def test_expanded_metadata_is_frozen(self) -> None:
        """ExpandedMetadata must be immutable."""
        metadata = ExpandedMetadata(values={})
        with self.assertRaises(Exception):  # FrozenInstanceError
            metadata.values = {"new": "value"}  # type: ignore

    def test_expansion_origin_is_frozen(self) -> None:
        """ExpansionOrigin must be immutable."""
        origin = ExpansionOrigin("ast")
        with self.assertRaises(Exception):  # FrozenInstanceError
            origin.source_type = "overlay"  # type: ignore

    def test_expansion_trace_entry_is_frozen(self) -> None:
        """ExpansionTraceEntry must be immutable."""
        entry = ExpansionTraceEntry(operation="overlay", target="t", source="s")
        with self.assertRaises(Exception):  # FrozenInstanceError
            entry.operation = "expansion"  # type: ignore


class TestOrderingPreservation(unittest.TestCase):
    """Test that stage and transition ordering is preserved from validated."""

    def test_stages_order_preserved_in_expanded(self) -> None:
        """Stage order from ValidatedScena must be preserved in ExpandedScena."""
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(name="a", type="start", config={}),
                ValidatedStage(name="b", type="middle", config={}),
                ValidatedStage(name="c", type="end", config={}),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        names = [stage.name for stage in expanded.stages]
        self.assertEqual(names, ["a", "b", "c"])

    def test_transitions_order_preserved_in_expanded(self) -> None:
        """Transition order from ValidatedScena must be preserved in ExpandedScena."""
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(name="a", type="start", config={}),
                ValidatedStage(name="b", type="end", config={}),
            ),
            transitions=(
                ValidatedTransition(from_="a", to="b"),
                ValidatedTransition(from_="b", to="a"),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        pairs = [(t.from_, t.to) for t in expanded.transitions]
        self.assertEqual(pairs, [("a", "b"), ("b", "a")])


class TestErrorAttachment(unittest.TestCase):
    """Test that expansion errors can be attached without breaking construction."""

    def test_expanded_scena_can_have_errors(self) -> None:
        """ExpandedScena can be created with errors."""
        error = ScenaExpansionError(
            code="EXP001",
            message="Test error",
            ast_path=("stages", "test"),
        )
        expanded = ExpandedScena(
            name="test",
            errors=(error,),
        )
        self.assertEqual(len(expanded.errors), 1)
        self.assertEqual(expanded.errors[0].code, "EXP001")

    def test_expanded_stage_metadata_can_have_errors(self) -> None:
        """ExpandedStage metadata can have errors."""
        error = ScenaExpansionError(
            code="EXP001",
            message="Test error",
            ast_path=("stages", "test"),
        )
        metadata = ExpandedMetadata(
            values={},
            errors=(error,),
        )
        stage = ExpandedStage(
            name="test",
            type="sequence",
            metadata=metadata,
        )
        self.assertEqual(len(stage.metadata.errors), 1)

    def test_has_errors_property_works(self) -> None:
        """has_errors property should return True when errors present."""
        error = ScenaExpansionError(
            code="EXP001",
            message="Test error",
            ast_path=(),
        )
        metadata = ExpandedMetadata(errors=(error,))
        self.assertTrue(metadata.has_errors)

        metadata_no_error = ExpandedMetadata(errors=())
        self.assertFalse(metadata_no_error.has_errors)

    def test_scena_has_errors_property_works(self) -> None:
        """ExpandedScena.has_errors should return True when errors present."""
        error = ScenaExpansionError(
            code="EXP001",
            message="Test error",
            ast_path=(),
        )
        expanded_with_error = ExpandedScena(
            name="test",
            errors=(error,),
        )
        self.assertTrue(expanded_with_error.has_errors)

        expanded_no_error = ExpandedScena(name="test", errors=())
        self.assertFalse(expanded_no_error.has_errors)


class TestExpansionTraceStructure(unittest.TestCase):
    """Test that expansion trace entries are well-structured."""

    def test_expansion_trace_entry_has_valid_operation(self) -> None:
        """ExpansionTraceEntry operation must be one of the allowed literals."""
        operations = ["overlay", "expansion", "inheritance"]
        for op in operations:
            entry = ExpansionTraceEntry(operation=op, target="t", source="s")  # type: ignore
            self.assertEqual(entry.operation, op)

    def test_expansion_trace_entry_to_dict(self) -> None:
        """ExpansionTraceEntry.to_dict() should return complete dictionary."""
        entry = ExpansionTraceEntry(
            operation="overlay",
            target="stage1",
            source="overlay.json",
            details={"key": "value"},
        )
        d = entry.to_dict()
        self.assertEqual(d["operation"], "overlay")
        self.assertEqual(d["target"], "stage1")
        self.assertEqual(d["source"], "overlay.json")
        self.assertEqual(d["details"]["key"], "value")

    def test_expanded_scena_has_expansion_trace(self) -> None:
        """ExpandedScena should have expansion trace with at least one entry."""
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(name="a", type="start", config={}),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        self.assertGreater(len(expanded.expansion_trace), 0)
        self.assertEqual(expanded.expansion_trace[0].operation, "inheritance")


class TestOriginTracking(unittest.TestCase):
    """Test that origin metadata is properly tracked."""

    def test_expansion_origin_tracks_source_type(self) -> None:
        """ExpansionOrigin must track where element came from."""
        origin = ExpansionOrigin(source_type="ast", source_name="test")
        self.assertEqual(origin.source_type, "ast")

    def test_expansion_origin_stores_path(self) -> None:
        """ExpansionOrigin must store path for debugging."""
        origin = ExpansionOrigin(
            source_type="ast",
            source_name="test",
            path="stages.test",
        )
        self.assertEqual(origin.path, "stages.test")

    def test_expanded_stage_origin_from_validated(self) -> None:
        """ExpandedStage origin should reflect that it came from validated AST."""
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(name="test_stage", type="sequence", config={}),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        stage = expanded.stages[0]
        self.assertEqual(stage.origin.source_type, "ast")
        self.assertEqual(stage.origin.source_name, "test_stage")

    def test_expanded_transition_origin_from_validated(self) -> None:
        """ExpandedTransition origin should reflect source."""
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(name="a", type="start", config={}),
                ValidatedStage(name="b", type="end", config={}),
            ),
            transitions=(
                ValidatedTransition(from_="a", to="b"),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        transition = expanded.transitions[0]
        self.assertEqual(transition.origin.source_type, "ast")


class TestValidatedToExpandedMapping(unittest.TestCase):
    """Test from_validated() creates proper expanded structure."""

    def test_from_validated_maps_name(self) -> None:
        """from_validated should map name."""
        validated = ValidatedScena(name="my_scena")
        expanded = ExpandedScena.from_validated(validated)
        self.assertEqual(expanded.name, "my_scena")

    def test_from_validated_maps_version(self) -> None:
        """from_validated should map version."""
        version = VersionAST(raw="2.0.0", major=2, minor=0, patch=0)
        validated = ValidatedScena(name="test", version=version)
        expanded = ExpandedScena.from_validated(validated)
        self.assertEqual(expanded.version, version)

    def test_from_validated_maps_stages(self) -> None:
        """from_validated should map all stages."""
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(name="s1", type="start", config={}),
                ValidatedStage(name="s2", type="end", config={}),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        self.assertEqual(len(expanded.stages), 2)
        self.assertEqual(expanded.stages[0].name, "s1")
        self.assertEqual(expanded.stages[1].name, "s2")

    def test_from_validated_maps_transitions(self) -> None:
        """from_validated should map all transitions."""
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(name="a", type="start", config={}),
                ValidatedStage(name="b", type="end", config={}),
            ),
            transitions=(
                ValidatedTransition(from_="a", to="b"),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        self.assertEqual(len(expanded.transitions), 1)
        self.assertEqual(expanded.transitions[0].from_, "a")
        self.assertEqual(expanded.transitions[0].to, "b")

    def test_from_validated_maps_stage_config(self) -> None:
        """from_validated should preserve stage config."""
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(
                    name="test_stage",
                    type="sequence",
                    config={"timeout": 30, "retries": 3},
                ),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        stage = expanded.stages[0]
        self.assertEqual(stage.config["timeout"], 30)
        self.assertEqual(stage.config["retries"], 3)

    def test_from_validated_preserves_transition_properties(self) -> None:
        """from_validated should preserve transition is_valid and error."""
        error = ScenaExpansionError(
            code="VAL001",
            message="Invalid",
            ast_path=(),
        )
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(name="a", type="start", config={}),
                ValidatedStage(name="b", type="end", config={}),
            ),
            transitions=(
                ValidatedTransition(
                    from_="a",
                    to="b",
                    is_valid=False,
                    error=error,
                ),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        transition = expanded.transitions[0]
        self.assertFalse(transition.is_valid)
        self.assertIsNotNone(transition.error)


class TestUtilityHelpers(unittest.TestCase):
    """Test utility helper methods."""

    def test_expanded_scena_to_dict(self) -> None:
        """ExpandedScena.to_dict() should return complete dictionary."""
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(name="a", type="start", config={}),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        d = expanded.to_dict()
        self.assertEqual(d["name"], "test")
        self.assertIn("stages", d)
        self.assertIn("transitions", d)
        self.assertIn("expansion_trace", d)

    def test_expanded_stage_to_dict(self) -> None:
        """ExpandedStage.to_dict() should return complete dictionary."""
        stage = ExpandedStage(
            name="test",
            type="sequence",
            config={"key": "value"},
        )
        d = stage.to_dict()
        self.assertEqual(d["name"], "test")
        self.assertEqual(d["type"], "sequence")
        self.assertEqual(d["config"]["key"], "value")

    def test_expanded_transition_to_dict(self) -> None:
        """ExpandedTransition.to_dict() should return complete dictionary."""
        transition = ExpandedTransition(
            from_="a",
            to="b",
            condition="x > 5",
        )
        d = transition.to_dict()
        self.assertEqual(d["from"], "a")
        self.assertEqual(d["to"], "b")
        self.assertEqual(d["condition"], "x > 5")

    def test_expansion_origin_to_dict(self) -> None:
        """ExpansionOrigin.to_dict() should return complete dictionary."""
        origin = ExpansionOrigin(
            source_type="ast",
            source_name="test",
            path="stages.test",
        )
        d = origin.to_dict()
        self.assertEqual(d["source_type"], "ast")
        self.assertEqual(d["source_name"], "test")

    def test_expanded_metadata_to_dict(self) -> None:
        """ExpandedMetadata.to_dict() should return complete dictionary."""
        error = ScenaExpansionError(
            code="EXP001",
            message="Test",
            ast_path=(),
        )
        metadata = ExpandedMetadata(
            values={"key": "value"},
            schema={"type": "object"},
            errors=(error,),
        )
        d = metadata.to_dict()
        self.assertEqual(d["values"]["key"], "value")
        self.assertIn("errors", d)

    def test_expansion_summary(self) -> None:
        """expansion_summary() should return counts and operation list."""
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(name="a", type="start", config={}),
                ValidatedStage(name="b", type="end", config={}),
            ),
            transitions=(
                ValidatedTransition(from_="a", to="b"),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        summary = expanded.expansion_summary()
        self.assertEqual(summary["total_stages"], 2)
        self.assertEqual(summary["total_transitions"], 1)
        self.assertGreater(summary["total_expansion_steps"], 0)
        self.assertFalse(summary["has_errors"])


class TestAcceptanceCriteria(unittest.TestCase):
    """Test that all X.5.0.3 acceptance criteria are met."""

    def test_expanded_scena_represents_post_expansion_state(self) -> None:
        """ExpandedScena must represent the scena after macro expansion."""
        validated = ValidatedScena(
            name="complex_scena",
            stages=(
                ValidatedStage(name="init", type="start", config={}),
                ValidatedStage(name="process", type="middle", config={}),
                ValidatedStage(name="cleanup", type="end", config={}),
            ),
            transitions=(
                ValidatedTransition(from_="init", to="process"),
                ValidatedTransition(from_="process", to="cleanup"),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        # Should have all stages and transitions
        self.assertEqual(len(expanded.stages), 3)
        self.assertEqual(len(expanded.transitions), 2)
        # Should have expansion trace showing origin
        self.assertGreater(len(expanded.expansion_trace), 0)

    def test_expanded_scena_preserves_semantic_information(self) -> None:
        """ExpandedScena must preserve all semantic information from validated."""
        validated = ValidatedScena(
            name="test",
            version=VersionAST(raw="1.0.0", major=1, minor=0, patch=0),
            stages=(
                ValidatedStage(
                    name="test_stage",
                    type="sequence",
                    config={"timeout": 60},
                    metadata=ValidatedMetadata(
                        values={"env": "prod"},
                        schema=None,
                    ),
                ),
            ),
            transitions=(
                ValidatedTransition(
                    from_="test_stage",
                    to="test_stage",
                    condition="retry_count > 0",
                ),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        stage = expanded.stages[0]
        transition = expanded.transitions[0]
        # Check stage semantic info
        self.assertEqual(stage.name, "test_stage")
        self.assertEqual(stage.type, "sequence")
        self.assertEqual(stage.config["timeout"], 60)
        self.assertIsNotNone(stage.metadata)
        # Check transition semantic info
        self.assertEqual(transition.from_, "test_stage")
        self.assertEqual(transition.to, "test_stage")
        self.assertEqual(transition.condition, "retry_count > 0")

    def test_expanded_scena_enables_expansion_engine_input(self) -> None:
        """ExpandedScena must provide clean input for expansion engine."""
        validated = ValidatedScena(
            name="source",
            stages=(
                ValidatedStage(name="s1", type="start", config={}),
            ),
        )
        expanded = ExpandedScena.from_validated(validated)
        # Must have all required fields for expansion engine
        self.assertIsNotNone(expanded.name)
        self.assertIsNotNone(expanded.stages)
        self.assertEqual(len(expanded.stages), 1)
        # Each stage must have origin tracking
        self.assertIsNotNone(expanded.stages[0].origin)

    def test_expanded_scena_maintains_determinism(self) -> None:
        """Creating ExpandedScena twice with same ValidatedScena should be identical."""
        validated = ValidatedScena(
            name="test",
            stages=(
                ValidatedStage(name="a", type="start", config={"x": 1}),
                ValidatedStage(name="b", type="end", config={"y": 2}),
            ),
            transitions=(
                ValidatedTransition(from_="a", to="b"),
            ),
        )
        expanded1 = ExpandedScena.from_validated(validated)
        expanded2 = ExpandedScena.from_validated(validated)
        # Converting to dicts and comparing content (not object identity)
        dict1 = expanded1.to_dict()
        dict2 = expanded2.to_dict()
        self.assertEqual(dict1["name"], dict2["name"])
        self.assertEqual(len(dict1["stages"]), len(dict2["stages"]))
        self.assertEqual(len(dict1["transitions"]), len(dict2["transitions"]))


if __name__ == "__main__":
    unittest.main()
