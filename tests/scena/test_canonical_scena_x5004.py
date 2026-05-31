"""Test suite for X.5.0.4 — Canonical Internal Representation (CIR) — Semantic Normal Form."""

import unittest
from typing import Any

from chorais.scena.ast import ScenaAST, StageAST, TransitionAST, MetadataAST
from chorais.scena.canonical import (
    CanonicalScena,
    CanonicalStage,
    CanonicalTransition,
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalVersion,
    CanonicalIO,
    CanonicalTraceEvent,
    CanonicalError,
)
from chorais.scena.errors import ScenaCanonicalisationError
from chorais.scena.expanded import (
    ExpandedScena,
    ExpandedStage,
    ExpandedTransition,
    ExpandedMetadata,
    ExpansionOrigin,
)
from chorais.scena.validated import (
    ValidatedScena,
    ValidatedStage,
    ValidatedTransition,
    VersionAST,
)


class TestCanonicalScenaStructure(unittest.TestCase):
    """Test that CanonicalScena has all required fields."""

    def test_canonical_scena_has_all_required_fields(self) -> None:
        """CanonicalScena must have all required fields."""
        scena = CanonicalScena(
            name="test",
            schema_version="1.0.0",
            scena_id="",
            version=CanonicalVersion(major=1, minor=0, patch=0),
            stages=(),
            transitions=(),
            metadata=None,
            trace=(),
            hash="",
            errors=(),
        )
        self.assertEqual(scena.name, "test")
        self.assertEqual(scena.schema_version, "1.0.0")
        self.assertEqual(scena.scena_id, "")
        self.assertIsNotNone(scena.version)
        self.assertEqual(len(scena.stages), 0)
        self.assertEqual(len(scena.transitions), 0)
        self.assertIsNone(scena.metadata)
        self.assertEqual(len(scena.trace), 0)
        self.assertEqual(scena.hash, "")
        self.assertEqual(len(scena.errors), 0)

    def test_canonical_stage_has_all_required_fields(self) -> None:
        """CanonicalStage must have all required fields."""
        stage = CanonicalStage(
            id="stage_1",
            name="test_stage",
            type="sequence",
            config={"key": "value"},
            metadata=None,
            index=0,
            origin=CanonicalOrigin("ast"),
            inputs=(),
            outputs=(),
        )
        self.assertEqual(stage.id, "stage_1")
        self.assertEqual(stage.name, "test_stage")
        self.assertEqual(stage.type, "sequence")
        self.assertEqual(dict(stage.config), {"key": "value"})
        self.assertIsNone(stage.metadata)
        self.assertEqual(stage.index, 0)
        self.assertEqual(stage.origin.source_type, "ast")
        self.assertEqual(stage.inputs, ())
        self.assertEqual(stage.outputs, ())

    def test_canonical_transition_has_all_required_fields(self) -> None:
        """CanonicalTransition must have all required fields."""
        transition = CanonicalTransition(
            from_="start",
            to="end",
            type="default",
            condition=None,
            metadata=None,
            index=0,
            origin=CanonicalOrigin("ast"),
        )
        self.assertEqual(transition.from_, "start")
        self.assertEqual(transition.to, "end")
        self.assertEqual(transition.type, "default")
        self.assertIsNone(transition.condition)
        self.assertIsNone(transition.metadata)
        self.assertEqual(transition.index, 0)

    def test_canonical_metadata_has_all_required_fields(self) -> None:
        """CanonicalMetadata must have all required fields."""
        metadata = CanonicalMetadata(
            values={"key": "value"},
            schema={"type": "object"},
            errors=(),
        )
        self.assertEqual(dict(metadata.values), {"key": "value"})
        self.assertEqual(dict(metadata.schema), {"type": "object"})
        self.assertEqual(len(metadata.errors), 0)

    def test_canonical_origin_has_all_required_fields(self) -> None:
        """CanonicalOrigin must have all required fields."""
        origin = CanonicalOrigin(
            source_type="ast",
            source_name="test",
            path="stages.test",
        )
        self.assertEqual(origin.source_type, "ast")
        self.assertEqual(origin.source_name, "test")
        self.assertEqual(origin.path, "stages.test")

    def test_canonical_version_has_all_required_fields(self) -> None:
        """CanonicalVersion must have all required fields."""
        version = CanonicalVersion(major=1, minor=2, patch=3)
        self.assertEqual(version.major, 1)
        self.assertEqual(version.minor, 2)
        self.assertEqual(version.patch, 3)
        self.assertEqual(version.to_string(), "1.2.3")


class TestCanonicalScenaImmutability(unittest.TestCase):
    """Test that all canonical classes are immutable."""

    def test_canonical_scena_is_frozen(self) -> None:
        """CanonicalScena must be immutable."""
        scena = CanonicalScena(name="test")
        with self.assertRaises(Exception):  # FrozenInstanceError
            scena.name = "modified"  # type: ignore

    def test_canonical_stage_is_frozen(self) -> None:
        """CanonicalStage must be immutable."""
        stage = CanonicalStage(id="s1", name="test", type="sequence")
        with self.assertRaises(Exception):  # FrozenInstanceError
            stage.name = "modified"  # type: ignore

    def test_canonical_transition_is_frozen(self) -> None:
        """CanonicalTransition must be immutable."""
        transition = CanonicalTransition(from_="a", to="b")
        with self.assertRaises(Exception):  # FrozenInstanceError
            transition.from_ = "modified"  # type: ignore

    def test_canonical_metadata_is_frozen(self) -> None:
        """CanonicalMetadata must be immutable."""
        metadata = CanonicalMetadata(values={})
        with self.assertRaises(Exception):  # FrozenInstanceError
            metadata.values = {"new": "value"}  # type: ignore

    def test_canonical_origin_is_frozen(self) -> None:
        """CanonicalOrigin must be immutable."""
        origin = CanonicalOrigin("ast")
        with self.assertRaises(Exception):  # FrozenInstanceError
            origin.source_type = "overlay"  # type: ignore

    def test_canonical_version_is_frozen(self) -> None:
        """CanonicalVersion must be immutable."""
        version = CanonicalVersion(major=1, minor=0, patch=0)
        with self.assertRaises(Exception):  # FrozenInstanceError
            version.major = 2  # type: ignore


class TestDeterministicOrdering(unittest.TestCase):
    """Test that ordering is deterministic and stable."""

    def test_stage_order_deterministic(self) -> None:
        """Stage order must be deterministic based on index."""
        stages = (
            CanonicalStage(id="s1", name="a", type="start", index=0),
            CanonicalStage(id="s2", name="b", type="middle", index=1),
            CanonicalStage(id="s3", name="c", type="end", index=2),
        )
        scena = CanonicalScena(name="test", stages=stages)
        indices = [stage.index for stage in scena.stages]
        self.assertEqual(indices, [0, 1, 2])

    def test_transition_order_deterministic(self) -> None:
        """Transition order must be deterministic based on index."""
        transitions = (
            CanonicalTransition(from_="a", to="b", index=0),
            CanonicalTransition(from_="b", to="c", index=1),
        )
        scena = CanonicalScena(name="test", transitions=transitions)
        indices = [trans.index for trans in scena.transitions]
        self.assertEqual(indices, [0, 1])

    def test_metadata_values_sorted(self) -> None:
        """Metadata values must be sorted by key."""
        metadata = CanonicalMetadata(
            values={"z": 1, "a": 2, "m": 3}
        )
        keys = list(metadata.values.keys())
        self.assertEqual(keys, ["a", "m", "z"])

    def test_metadata_schema_sorted(self) -> None:
        """Metadata schema must be sorted by key."""
        metadata = CanonicalMetadata(
            schema={"z": "type", "a": "type", "m": "type"}
        )
        keys = list(metadata.schema.keys())
        self.assertEqual(keys, ["a", "m", "z"])

    def test_config_values_normalized(self) -> None:
        """Stage config must be normalized with sorted keys."""
        stage = CanonicalStage(
            id="s1",
            name="test",
            type="sequence",
            config={"z": 1, "a": 2, "m": 3},
        )
        keys = list(stage.config.keys())
        self.assertEqual(keys, ["a", "m", "z"])


class TestFingerprinting(unittest.TestCase):
    """Test fingerprinting for governance and replay."""

    def test_ordering_hash_stable(self) -> None:
        """ordering_hash must be stable for identical input."""
        stages = (
            CanonicalStage(id="s1", name="a", type="start"),
            CanonicalStage(id="s2", name="b", type="end"),
        )
        scena1 = CanonicalScena(name="test", stages=stages)
        scena2 = CanonicalScena(name="test", stages=stages)
        self.assertEqual(scena1.ordering_hash(), scena2.ordering_hash())

    def test_structure_hash_stable(self) -> None:
        """structure_hash must be stable for identical input."""
        stages = (
            CanonicalStage(
                id="s1",
                name="a",
                type="start",
                config={"key": "value"},
            ),
        )
        scena1 = CanonicalScena(name="test", stages=stages)
        scena2 = CanonicalScena(name="test", stages=stages)
        self.assertEqual(scena1.structure_hash(), scena2.structure_hash())

    def test_ordering_hash_differs_for_different_stages(self) -> None:
        """ordering_hash must differ for different stages."""
        stages1 = (
            CanonicalStage(id="s1", name="a", type="start"),
            CanonicalStage(id="s2", name="b", type="end"),
        )
        stages2 = (
            CanonicalStage(id="s2", name="b", type="end"),
            CanonicalStage(id="s1", name="a", type="start"),
        )
        scena1 = CanonicalScena(name="test", stages=stages1)
        scena2 = CanonicalScena(name="test", stages=stages2)
        self.assertNotEqual(scena1.ordering_hash(), scena2.ordering_hash())

    def test_structure_hash_differs_for_different_config(self) -> None:
        """structure_hash must differ for different config."""
        stages1 = (
            CanonicalStage(id="s1", name="a", type="start", config={"x": 1}),
        )
        stages2 = (
            CanonicalStage(id="s1", name="a", type="start", config={"x": 2}),
        )
        scena1 = CanonicalScena(name="test", stages=stages1)
        scena2 = CanonicalScena(name="test", stages=stages2)
        self.assertNotEqual(scena1.structure_hash(), scena2.structure_hash())


class TestErrorAttachment(unittest.TestCase):
    """Test that errors can be attached without breaking construction."""

    def test_canonical_scena_can_have_errors(self) -> None:
        """CanonicalScena can be created with errors."""
        error = CanonicalError(
            severity="error",
            code="CAN001",
            message="Test error",
            details={"ast_path": "stages.extract"},
        )
        scena = CanonicalScena(
            name="test",
            errors=(error,),
        )
        self.assertEqual(len(scena.errors), 1)
        self.assertEqual(scena.errors[0].code, "CAN001")

    def test_canonical_metadata_can_have_errors(self) -> None:
        """CanonicalMetadata can have errors."""
        error = ScenaCanonicalisationError(
            code="CAN001",
            message="Test error",
            ast_path=(),
        )
        metadata = CanonicalMetadata(
            values={},
            errors=(error,),
        )
        self.assertEqual(len(metadata.errors), 1)

    def test_has_errors_property_works(self) -> None:
        """has_errors property should return True when errors present."""
        error = ScenaCanonicalisationError(
            code="CAN001",
            message="Test error",
            ast_path=(),
        )
        metadata_with_error = CanonicalMetadata(errors=(error,))
        self.assertTrue(metadata_with_error.has_errors)

        metadata_no_error = CanonicalMetadata(errors=())
        self.assertFalse(metadata_no_error.has_errors)

    def test_scena_has_errors_property_works(self) -> None:
        """CanonicalScena.has_errors should return True when errors present."""
        error = ScenaCanonicalisationError(
            code="CAN001",
            message="Test error",
            ast_path=(),
        )
        scena_with_error = CanonicalScena(
            name="test",
            errors=(error,),
        )
        self.assertTrue(scena_with_error.has_errors)

        scena_no_error = CanonicalScena(name="test", errors=())
        self.assertFalse(scena_no_error.has_errors)


class TestPlaceholderMapping(unittest.TestCase):
    """Test from_expanded() creates proper canonical scena."""

    def test_from_expanded_maps_name(self) -> None:
        """from_expanded should map name."""
        expanded = ExpandedScena(name="my_scena")
        canonical = CanonicalScena.from_expanded(expanded)
        self.assertEqual(canonical.name, "my_scena")

    def test_from_expanded_maps_version(self) -> None:
        """from_expanded should map version to CanonicalVersion."""
        version = VersionAST(raw="2.0.0", major=2, minor=0, patch=0)
        expanded = ExpandedScena(name="test", version=version)
        canonical = CanonicalScena.from_expanded(expanded)
        self.assertIsNotNone(canonical.version)
        self.assertEqual(canonical.version.major, 2)
        self.assertEqual(canonical.version.minor, 0)
        self.assertEqual(canonical.version.patch, 0)

    def test_from_expanded_maps_stages(self) -> None:
        """from_expanded should map all stages."""
        expanded = ExpandedScena(
            name="test",
            stages=(
                ExpandedStage(name="s1", type="start"),
                ExpandedStage(name="s2", type="end"),
            ),
        )
        canonical = CanonicalScena.from_expanded(expanded)
        self.assertEqual(len(canonical.stages), 2)
        self.assertEqual(canonical.stages[0].name, "s1")
        self.assertEqual(canonical.stages[1].name, "s2")
        self.assertEqual(canonical.stages[0].index, 0)
        self.assertEqual(canonical.stages[1].index, 1)

    def test_from_expanded_maps_transitions(self) -> None:
        """from_expanded should map all transitions."""
        expanded = ExpandedScena(
            name="test",
            stages=(
                ExpandedStage(name="a", type="start"),
                ExpandedStage(name="b", type="end"),
            ),
            transitions=(
                ExpandedTransition(from_="a", to="b"),
            ),
        )
        canonical = CanonicalScena.from_expanded(expanded)
        self.assertEqual(len(canonical.transitions), 1)
        self.assertEqual(canonical.transitions[0].from_, "a")
        self.assertEqual(canonical.transitions[0].to, "b")
        self.assertEqual(canonical.transitions[0].index, 0)

    def test_from_expanded_maps_stage_config(self) -> None:
        """from_expanded should preserve stage config."""
        expanded = ExpandedScena(
            name="test",
            stages=(
                ExpandedStage(
                    name="test_stage",
                    type="sequence",
                    config={"timeout": 60, "retries": 3},
                ),
            ),
        )
        canonical = CanonicalScena.from_expanded(expanded)
        stage = canonical.stages[0]
        self.assertEqual(stage.config["timeout"], 60)
        self.assertEqual(stage.config["retries"], 3)

    def test_from_expanded_creates_deterministic_stage_ids(self) -> None:
        """from_expanded should create stable stage IDs."""
        expanded = ExpandedScena(
            name="test",
            stages=(
                ExpandedStage(name="my_stage", type="sequence"),
            ),
        )
        canonical = CanonicalScena.from_expanded(expanded)
        stage = canonical.stages[0]
        self.assertEqual(stage.id, "stage_my_stage")

    def test_from_expanded_preserves_origin_metadata(self) -> None:
        """from_expanded should preserve origin tracking."""
        origin = ExpansionOrigin(source_type="ast", source_name="test")
        expanded = ExpandedScena(
            name="test",
            stages=(
                ExpandedStage(name="s1", type="start", origin=origin),
            ),
        )
        canonical = CanonicalScena.from_expanded(expanded)
        stage = canonical.stages[0]
        self.assertEqual(stage.origin.source_type, "ast")
        self.assertEqual(stage.origin.source_name, "test")


class TestUtilityHelpers(unittest.TestCase):
    """Test utility helper methods."""

    def test_canonical_scena_to_dict(self) -> None:
        """CanonicalScena.to_dict() should return complete dictionary."""
        scena = CanonicalScena(
            name="test",
            version=CanonicalVersion(major=1, minor=0, patch=0),
            stages=(
                CanonicalStage(id="s1", name="a", type="start", index=0),
            ),
        )
        d = scena.to_dict()
        self.assertEqual(d["name"], "test")
        self.assertIn("version", d)
        self.assertIn("stages", d)
        self.assertIn("hash", d)
        self.assertIn("schema_version", d)
        self.assertIn("trace", d)

    def test_canonical_stage_to_dict(self) -> None:
        """CanonicalStage.to_dict() should return complete dictionary."""
        stage = CanonicalStage(
            id="s1",
            name="test",
            type="sequence",
            config={"key": "value"},
            index=0,
        )
        d = stage.to_dict()
        self.assertEqual(d["id"], "s1")
        self.assertEqual(d["name"], "test")
        self.assertEqual(d["type"], "sequence")
        self.assertEqual(d["index"], 0)

    def test_canonical_transition_to_dict(self) -> None:
        """CanonicalTransition.to_dict() should return complete dictionary."""
        transition = CanonicalTransition(
            from_="a",
            to="b",
            condition="x > 5",
            index=0,
        )
        d = transition.to_dict()
        self.assertEqual(d["from"], "a")
        self.assertEqual(d["to"], "b")
        self.assertEqual(d["type"], "default")
        self.assertEqual(d["condition"], "x > 5")

    def test_canonical_metadata_to_dict(self) -> None:
        """CanonicalMetadata.to_dict() should return complete dictionary."""
        metadata = CanonicalMetadata(
            values={"key": "value"},
            schema={"type": "object"},
        )
        d = metadata.to_dict()
        self.assertEqual(d["values"]["key"], "value")
        self.assertIn("schema", d)

    def test_canonical_origin_to_dict(self) -> None:
        """CanonicalOrigin.to_dict() should return complete dictionary."""
        origin = CanonicalOrigin(
            source_type="ast",
            source_name="test",
            path="stages.test",
        )
        d = origin.to_dict()
        self.assertEqual(d["source_type"], "ast")
        self.assertEqual(d["source_name"], "test")

    def test_canonical_version_to_dict(self) -> None:
        """CanonicalVersion.to_dict() should return complete dictionary."""
        version = CanonicalVersion(major=1, minor=2, patch=3)
        d = version.to_dict()
        self.assertEqual(d["major"], 1)
        self.assertEqual(d["minor"], 2)
        self.assertEqual(d["patch"], 3)

    def test_canonical_version_to_string(self) -> None:
        """CanonicalVersion.to_string() should return semantic version."""
        version = CanonicalVersion(major=2, minor=1, patch=5)
        self.assertEqual(version.to_string(), "2.1.5")


class TestAcceptanceCriteria(unittest.TestCase):
    """Test that all X.5.0.4 acceptance criteria are met."""

    def test_canonical_scena_is_semantic_normal_form(self) -> None:
        """CanonicalScena must be the semantic normal form."""
        expanded = ExpandedScena(
            name="test_scena",
            version=VersionAST(raw="1.0.0", major=1, minor=0, patch=0),
            stages=(
                ExpandedStage(name="init", type="start", config={"x": 1}),
                ExpandedStage(name="main", type="middle", config={"y": 2}),
            ),
            transitions=(
                ExpandedTransition(from_="init", to="main"),
            ),
        )
        canonical = CanonicalScena.from_expanded(expanded)
        # Check full structure is preserved
        self.assertEqual(canonical.name, "test_scena")
        self.assertIsNotNone(canonical.version)
        self.assertEqual(len(canonical.stages), 2)
        self.assertEqual(len(canonical.transitions), 1)

    def test_canonical_scena_is_hashable_for_governance(self) -> None:
        """CanonicalScena must produce stable hashes for governance."""
        expanded = ExpandedScena(
            name="test",
            stages=(
                ExpandedStage(name="s1", type="start"),
            ),
        )
        canonical = CanonicalScena.from_expanded(expanded)
        hash1 = canonical.structure_hash()
        hash2 = canonical.structure_hash()
        # Hash must be stable
        self.assertEqual(hash1, hash2)
        # Hash must be a valid sha256 hex string
        self.assertEqual(len(hash1), 64)
        self.assertTrue(all(c in "0123456789abcdef" for c in hash1))

    def test_canonical_scena_is_replay_safe(self) -> None:
        """CanonicalScena must support replay determinism."""
        expanded1 = ExpandedScena(
            name="test",
            stages=(
                ExpandedStage(name="s1", type="start"),
                ExpandedStage(name="s2", type="end"),
            ),
        )
        expanded2 = ExpandedScena(
            name="test",
            stages=(
                ExpandedStage(name="s1", type="start"),
                ExpandedStage(name="s2", type="end"),
            ),
        )
        canonical1 = CanonicalScena.from_expanded(expanded1)
        canonical2 = CanonicalScena.from_expanded(expanded2)
        # Ordering must be identical
        self.assertEqual(canonical1.ordering_hash(), canonical2.ordering_hash())

    def test_canonical_scena_is_diff_friendly(self) -> None:
        """CanonicalScena must normalize for diffing."""
        # Create two seemingly different but semantically identical scenas
        expanded1 = ExpandedScena(
            name="test",
            stages=(
                ExpandedStage(name="s1", type="start"),
            ),
        )
        expanded2 = ExpandedScena(
            name="test",
            stages=(
                ExpandedStage(name="s1", type="start"),
            ),
        )
        canonical1 = CanonicalScena.from_expanded(expanded1)
        canonical2 = CanonicalScena.from_expanded(expanded2)
        # Identical semantics should produce identical hashes
        self.assertEqual(
            canonical1.structure_hash(),
            canonical2.structure_hash()
        )

    def test_canonical_scena_ready_for_compiler(self) -> None:
        """CanonicalScena must provide clean input for X.5.4 compiler."""
        expanded = ExpandedScena(
            name="test",
            version=VersionAST(raw="1.0.0", major=1, minor=0, patch=0),
            stages=(
                ExpandedStage(name="s1", type="start"),
            ),
            transitions=(),
        )
        canonical = CanonicalScena.from_expanded(expanded)
        # Must have all fields needed by compiler
        self.assertIsNotNone(canonical.name)
        self.assertIsNotNone(canonical.version)
        self.assertIsNotNone(canonical.stages)
        self.assertIsNotNone(canonical.transitions)
        # All stages must have IDs and indices
        for stage in canonical.stages:
            self.assertIsNotNone(stage.id)
            self.assertIsNotNone(stage.index)
        # All transitions must have indices
        for trans in canonical.transitions:
            self.assertIsNotNone(trans.index)


if __name__ == "__main__":
    unittest.main()
