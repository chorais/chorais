"""Test suite for X.5.0.5 — Execution Plan Model — Final Runtime Artifact."""

import unittest
from typing import Any

from chorais.scena.canonical import (
    CanonicalScena,
    CanonicalStage,
    CanonicalTransition,
    CanonicalMetadata,
    CanonicalOrigin,
    CanonicalVersion,
)
from chorais.scena.compiled import (
    ExecutionPlan,
    ExecutionStage,
    ExecutionTransition,
    ExecutionMetadata,
    ExecutionMetadataContract,
    ExecutionOrigin,
    ExecutionVersion,
    HaltingRule,
)
from chorais.scena.errors import ScenaCompilationError


class TestExecutionPlanStructure(unittest.TestCase):
    """Test that ExecutionPlan has all required fields."""

    def test_execution_plan_has_all_required_fields(self) -> None:
        """ExecutionPlan must have all required fields."""
        plan = ExecutionPlan(
            name="test",
            version=ExecutionVersion(major=1, minor=0, patch=0),
            stages=(),
            transitions=(),
            metadata_contract=None,
            halting_rules=(),
            runtime_fingerprint="",
            errors=(),
        )
        self.assertEqual(plan.name, "test")
        self.assertIsNotNone(plan.version)
        self.assertEqual(len(plan.stages), 0)
        self.assertEqual(len(plan.transitions), 0)
        self.assertIsNone(plan.metadata_contract)
        self.assertEqual(len(plan.halting_rules), 0)
        self.assertEqual(plan.runtime_fingerprint, "")
        self.assertEqual(len(plan.errors), 0)

    def test_execution_stage_has_all_required_fields(self) -> None:
        """ExecutionStage must have all required fields."""
        stage = ExecutionStage(
            id="stage_1",
            name="test_stage",
            type="sequence",
            provider="http",
            memory_scope="local",
            persona="executor",
            cluster="default",
            config={"key": "value"},
            metadata=None,
            index=0,
            origin=ExecutionOrigin("ast"),
        )
        self.assertEqual(stage.id, "stage_1")
        self.assertEqual(stage.name, "test_stage")
        self.assertEqual(stage.type, "sequence")
        self.assertEqual(stage.provider, "http")
        self.assertEqual(stage.memory_scope, "local")
        self.assertEqual(stage.persona, "executor")
        self.assertEqual(stage.cluster, "default")
        self.assertEqual(dict(stage.config), {"key": "value"})
        self.assertIsNone(stage.metadata)
        self.assertEqual(stage.index, 0)
        self.assertEqual(stage.origin.source_type, "ast")

    def test_execution_transition_has_all_required_fields(self) -> None:
        """ExecutionTransition must have all required fields."""
        transition = ExecutionTransition(
            from_="start",
            to="end",
            condition="x > 5",
            metadata=None,
            index=0,
            origin=ExecutionOrigin("ast"),
        )
        self.assertEqual(transition.from_, "start")
        self.assertEqual(transition.to, "end")
        self.assertEqual(transition.condition, "x > 5")
        self.assertIsNone(transition.metadata)
        self.assertEqual(transition.index, 0)

    def test_execution_metadata_has_all_required_fields(self) -> None:
        """ExecutionMetadata must have all required fields."""
        metadata = ExecutionMetadata(
            values={"key": "value"},
            schema={"type": "object"},
            errors=(),
        )
        self.assertEqual(dict(metadata.values), {"key": "value"})
        self.assertEqual(dict(metadata.schema), {"type": "object"})
        self.assertEqual(len(metadata.errors), 0)

    def test_execution_metadata_contract_has_all_required_fields(self) -> None:
        """ExecutionMetadataContract must have all required fields."""
        contract = ExecutionMetadataContract(
            input_schema={"type": "object"},
            output_schema={"type": "object"},
            stage_schemas={"s1": {"type": "object"}},
        )
        self.assertEqual(dict(contract.input_schema), {"type": "object"})
        self.assertEqual(dict(contract.output_schema), {"type": "object"})
        self.assertEqual(dict(contract.stage_schemas), {"s1": {"type": "object"}})

    def test_execution_origin_has_all_required_fields(self) -> None:
        """ExecutionOrigin must have all required fields."""
        origin = ExecutionOrigin(
            source_type="canonical",
            source_name="test",
            path="stages.test",
        )
        self.assertEqual(origin.source_type, "canonical")
        self.assertEqual(origin.source_name, "test")
        self.assertEqual(origin.path, "stages.test")

    def test_execution_version_has_all_required_fields(self) -> None:
        """ExecutionVersion must have all required fields."""
        version = ExecutionVersion(major=1, minor=2, patch=3)
        self.assertEqual(version.major, 1)
        self.assertEqual(version.minor, 2)
        self.assertEqual(version.patch, 3)
        self.assertEqual(version.to_string(), "1.2.3")

    def test_halting_rule_has_all_required_fields(self) -> None:
        """HaltingRule must have all required fields."""
        rule = HaltingRule(
            stage_id="s1",
            condition="timeout < 60",
            priority=1,
        )
        self.assertEqual(rule.stage_id, "s1")
        self.assertEqual(rule.condition, "timeout < 60")
        self.assertEqual(rule.priority, 1)


class TestExecutionPlanImmutability(unittest.TestCase):
    """Test that all execution classes are immutable."""

    def test_execution_plan_is_frozen(self) -> None:
        """ExecutionPlan must be immutable."""
        plan = ExecutionPlan(name="test")
        with self.assertRaises(Exception):  # FrozenInstanceError
            plan.name = "modified"  # type: ignore

    def test_execution_stage_is_frozen(self) -> None:
        """ExecutionStage must be immutable."""
        stage = ExecutionStage(id="s1", name="test", type="sequence")
        with self.assertRaises(Exception):  # FrozenInstanceError
            stage.name = "modified"  # type: ignore

    def test_execution_transition_is_frozen(self) -> None:
        """ExecutionTransition must be immutable."""
        transition = ExecutionTransition(from_="a", to="b")
        with self.assertRaises(Exception):  # FrozenInstanceError
            transition.from_ = "modified"  # type: ignore

    def test_execution_metadata_is_frozen(self) -> None:
        """ExecutionMetadata must be immutable."""
        metadata = ExecutionMetadata(values={})
        with self.assertRaises(Exception):  # FrozenInstanceError
            metadata.values = {"new": "value"}  # type: ignore

    def test_execution_metadata_contract_is_frozen(self) -> None:
        """ExecutionMetadataContract must be immutable."""
        contract = ExecutionMetadataContract(
            input_schema={},
            output_schema={},
            stage_schemas={},
        )
        with self.assertRaises(Exception):  # FrozenInstanceError
            contract.input_schema = {"new": "value"}  # type: ignore

    def test_execution_origin_is_frozen(self) -> None:
        """ExecutionOrigin must be immutable."""
        origin = ExecutionOrigin("canonical")
        with self.assertRaises(Exception):  # FrozenInstanceError
            origin.source_type = "overlay"  # type: ignore

    def test_execution_version_is_frozen(self) -> None:
        """ExecutionVersion must be immutable."""
        version = ExecutionVersion(major=1, minor=0, patch=0)
        with self.assertRaises(Exception):  # FrozenInstanceError
            version.major = 2  # type: ignore

    def test_halting_rule_is_frozen(self) -> None:
        """HaltingRule must be immutable."""
        rule = HaltingRule(stage_id="s1", condition="x > 0", priority=1)
        with self.assertRaises(Exception):  # FrozenInstanceError
            rule.stage_id = "s2"  # type: ignore


class TestDeterministicOrdering(unittest.TestCase):
    """Test that ordering is deterministic and stable."""

    def test_stage_order_deterministic(self) -> None:
        """Stage order must be deterministic based on index."""
        stages = (
            ExecutionStage(id="s1", name="a", type="start", index=0),
            ExecutionStage(id="s2", name="b", type="middle", index=1),
            ExecutionStage(id="s3", name="c", type="end", index=2),
        )
        plan = ExecutionPlan(name="test", stages=stages)
        indices = [stage.index for stage in plan.stages]
        self.assertEqual(indices, [0, 1, 2])

    def test_transition_order_deterministic(self) -> None:
        """Transition order must be deterministic based on index."""
        transitions = (
            ExecutionTransition(from_="a", to="b", index=0),
            ExecutionTransition(from_="b", to="c", index=1),
        )
        plan = ExecutionPlan(name="test", transitions=transitions)
        indices = [trans.index for trans in plan.transitions]
        self.assertEqual(indices, [0, 1])

    def test_metadata_values_sorted(self) -> None:
        """Metadata values must be sorted by key."""
        metadata = ExecutionMetadata(values={"z": 1, "a": 2, "m": 3})
        keys = list(metadata.values.keys())
        self.assertEqual(keys, ["a", "m", "z"])

    def test_metadata_schema_sorted(self) -> None:
        """Metadata schema must be sorted by key."""
        metadata = ExecutionMetadata(
            schema={"z": "type", "a": "type", "m": "type"}
        )
        keys = list(metadata.schema.keys())
        self.assertEqual(keys, ["a", "m", "z"])

    def test_contract_input_schema_sorted(self) -> None:
        """ExecutionMetadataContract input_schema must be sorted."""
        contract = ExecutionMetadataContract(
            input_schema={"z": "type", "a": "type", "m": "type"},
            output_schema={},
            stage_schemas={},
        )
        keys = list(contract.input_schema.keys())
        self.assertEqual(keys, ["a", "m", "z"])

    def test_stage_config_normalized(self) -> None:
        """Stage config must be normalized with sorted keys."""
        stage = ExecutionStage(
            id="s1",
            name="test",
            type="sequence",
            config={"z": 1, "a": 2, "m": 3},
        )
        keys = list(stage.config.keys())
        self.assertEqual(keys, ["a", "m", "z"])

    def test_halting_rules_maintain_order(self) -> None:
        """Halting rules must maintain execution order."""
        rules = (
            HaltingRule(stage_id="s1", condition="x > 0", priority=1),
            HaltingRule(stage_id="s2", condition="y > 0", priority=2),
        )
        plan = ExecutionPlan(name="test", halting_rules=rules)
        priorities = [rule.priority for rule in plan.halting_rules]
        self.assertEqual(priorities, [1, 2])


class TestFingerprinting(unittest.TestCase):
    """Test fingerprinting for reproducibility."""

    def test_runtime_hash_stable(self) -> None:
        """runtime_hash must be stable for identical input."""
        stages = (
            ExecutionStage(id="s1", name="a", type="start"),
            ExecutionStage(id="s2", name="b", type="end"),
        )
        plan1 = ExecutionPlan(name="test", stages=stages)
        plan2 = ExecutionPlan(name="test", stages=stages)
        self.assertEqual(plan1.runtime_hash(), plan2.runtime_hash())

    def test_runtime_hash_differs_for_different_stages(self) -> None:
        """runtime_hash must differ for different stages."""
        stages1 = (
            ExecutionStage(id="s1", name="a", type="start"),
            ExecutionStage(id="s2", name="b", type="end"),
        )
        stages2 = (
            ExecutionStage(id="s2", name="b", type="end"),
            ExecutionStage(id="s1", name="a", type="start"),
        )
        plan1 = ExecutionPlan(name="test", stages=stages1)
        plan2 = ExecutionPlan(name="test", stages=stages2)
        self.assertNotEqual(plan1.runtime_hash(), plan2.runtime_hash())

    def test_runtime_hash_differs_for_different_config(self) -> None:
        """runtime_hash must differ for different config."""
        stages1 = (
            ExecutionStage(
                id="s1",
                name="a",
                type="start",
                config={"x": 1},
            ),
        )
        stages2 = (
            ExecutionStage(
                id="s1",
                name="a",
                type="start",
                config={"x": 2},
            ),
        )
        plan1 = ExecutionPlan(name="test", stages=stages1)
        plan2 = ExecutionPlan(name="test", stages=stages2)
        self.assertNotEqual(plan1.runtime_hash(), plan2.runtime_hash())

    def test_runtime_hash_is_valid_sha256(self) -> None:
        """runtime_hash must be valid SHA256 hex."""
        plan = ExecutionPlan(
            name="test",
            stages=(
                ExecutionStage(id="s1", name="a", type="start"),
            ),
        )
        hash_val = plan.runtime_hash()
        # SHA256 produces 64 hex characters
        self.assertEqual(len(hash_val), 64)
        self.assertTrue(all(c in "0123456789abcdef" for c in hash_val))


class TestErrorAttachment(unittest.TestCase):
    """Test that errors can be attached without breaking construction."""

    def test_execution_plan_can_have_errors(self) -> None:
        """ExecutionPlan can be created with errors."""
        error = ScenaCompilationError(
            code="EXE001",
            message="Test error",
            ast_path=(),
        )
        plan = ExecutionPlan(
            name="test",
            errors=(error,),
        )
        self.assertEqual(len(plan.errors), 1)
        self.assertEqual(plan.errors[0].code, "EXE001")

    def test_execution_metadata_can_have_errors(self) -> None:
        """ExecutionMetadata can have errors."""
        error = ScenaCompilationError(
            code="EXE001",
            message="Test error",
            ast_path=(),
        )
        metadata = ExecutionMetadata(
            values={},
            errors=(error,),
        )
        self.assertEqual(len(metadata.errors), 1)

    def test_has_errors_property_works_true(self) -> None:
        """has_errors property should return True when errors present."""
        error = ScenaCompilationError(
            code="EXE001",
            message="Test error",
            ast_path=(),
        )
        metadata_with_error = ExecutionMetadata(errors=(error,))
        self.assertTrue(metadata_with_error.has_errors)

    def test_has_errors_property_works_false(self) -> None:
        """has_errors property should return False when no errors."""
        metadata_no_error = ExecutionMetadata(errors=())
        self.assertFalse(metadata_no_error.has_errors)

    def test_plan_has_errors_property_works_true(self) -> None:
        """ExecutionPlan.has_errors should return True when errors present."""
        error = ScenaCompilationError(
            code="EXE001",
            message="Test error",
            ast_path=(),
        )
        plan_with_error = ExecutionPlan(
            name="test",
            errors=(error,),
        )
        self.assertTrue(plan_with_error.has_errors)

    def test_plan_has_errors_property_works_false(self) -> None:
        """ExecutionPlan.has_errors should return False when no errors."""
        plan_no_error = ExecutionPlan(name="test", errors=())
        self.assertFalse(plan_no_error.has_errors)


class TestPlaceholderMapping(unittest.TestCase):
    """Test from_canonical() creates proper execution plan."""

    def test_from_canonical_maps_name(self) -> None:
        """from_canonical should map name."""
        canonical = CanonicalScena(name="my_scena")
        plan = ExecutionPlan.from_canonical(canonical)
        self.assertEqual(plan.name, "my_scena")

    def test_from_canonical_maps_version(self) -> None:
        """from_canonical should map version to ExecutionVersion."""
        version = CanonicalVersion(major=2, minor=0, patch=0)
        canonical = CanonicalScena(name="test", version=version)
        plan = ExecutionPlan.from_canonical(canonical)
        self.assertIsNotNone(plan.version)
        self.assertEqual(plan.version.major, 2)
        self.assertEqual(plan.version.minor, 0)
        self.assertEqual(plan.version.patch, 0)

    def test_from_canonical_maps_stages(self) -> None:
        """from_canonical should map all stages."""
        canonical = CanonicalScena(
            name="test",
            stages=(
                CanonicalStage(id="s1", name="a", type="start", index=0),
                CanonicalStage(id="s2", name="b", type="end", index=1),
            ),
        )
        plan = ExecutionPlan.from_canonical(canonical)
        self.assertEqual(len(plan.stages), 2)
        self.assertEqual(plan.stages[0].name, "a")
        self.assertEqual(plan.stages[1].name, "b")
        self.assertEqual(plan.stages[0].index, 0)
        self.assertEqual(plan.stages[1].index, 1)

    def test_from_canonical_maps_transitions(self) -> None:
        """from_canonical should map all transitions."""
        canonical = CanonicalScena(
            name="test",
            stages=(
                CanonicalStage(id="s1", name="a", type="start", index=0),
                CanonicalStage(id="s2", name="b", type="end", index=1),
            ),
            transitions=(
                CanonicalTransition(
                    from_="a",
                    to="b",
                    index=0,
                ),
            ),
        )
        plan = ExecutionPlan.from_canonical(canonical)
        self.assertEqual(len(plan.transitions), 1)
        self.assertEqual(plan.transitions[0].from_, "a")
        self.assertEqual(plan.transitions[0].to, "b")
        self.assertEqual(plan.transitions[0].index, 0)

    def test_from_canonical_maps_stage_config(self) -> None:
        """from_canonical should preserve stage config."""
        canonical = CanonicalScena(
            name="test",
            stages=(
                CanonicalStage(
                    id="s1",
                    name="test_stage",
                    type="sequence",
                    config={"timeout": 60, "retries": 3},
                    index=0,
                ),
            ),
        )
        plan = ExecutionPlan.from_canonical(canonical)
        stage = plan.stages[0]
        self.assertEqual(stage.config["timeout"], 60)
        self.assertEqual(stage.config["retries"], 3)

    def test_from_canonical_preserves_origin_metadata(self) -> None:
        """from_canonical should preserve origin tracking."""
        origin = CanonicalOrigin(
            source_type="ast",
            source_name="test",
        )
        canonical = CanonicalScena(
            name="test",
            stages=(
                CanonicalStage(
                    id="s1",
                    name="a",
                    type="start",
                    index=0,
                    origin=origin,
                ),
            ),
        )
        plan = ExecutionPlan.from_canonical(canonical)
        stage = plan.stages[0]
        self.assertEqual(stage.origin.source_type, "ast")
        self.assertEqual(stage.origin.source_name, "test")


class TestUtilityHelpers(unittest.TestCase):
    """Test utility helper methods."""

    def test_execution_plan_to_dict(self) -> None:
        """ExecutionPlan.to_dict() should return complete dictionary."""
        plan = ExecutionPlan(
            name="test",
            version=ExecutionVersion(major=1, minor=0, patch=0),
            stages=(
                ExecutionStage(id="s1", name="a", type="start", index=0),
            ),
        )
        d = plan.to_dict()
        self.assertEqual(d["name"], "test")
        self.assertIn("version", d)
        self.assertIn("stages", d)

    def test_execution_stage_to_dict(self) -> None:
        """ExecutionStage.to_dict() should return complete dictionary."""
        stage = ExecutionStage(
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

    def test_execution_transition_to_dict(self) -> None:
        """ExecutionTransition.to_dict() should return complete dictionary."""
        transition = ExecutionTransition(
            from_="a",
            to="b",
            condition="x > 5",
            index=0,
        )
        d = transition.to_dict()
        self.assertEqual(d["from"], "a")
        self.assertEqual(d["to"], "b")
        self.assertEqual(d["condition"], "x > 5")

    def test_execution_metadata_to_dict(self) -> None:
        """ExecutionMetadata.to_dict() should return complete dictionary."""
        metadata = ExecutionMetadata(
            values={"key": "value"},
            schema={"type": "object"},
        )
        d = metadata.to_dict()
        self.assertEqual(d["values"]["key"], "value")
        self.assertIn("schema", d)

    def test_execution_metadata_contract_to_dict(self) -> None:
        """ExecutionMetadataContract.to_dict() should return complete dictionary."""
        contract = ExecutionMetadataContract(
            input_schema={"type": "object"},
            output_schema={"type": "object"},
            stage_schemas={"s1": {"type": "object"}},
        )
        d = contract.to_dict()
        self.assertIn("input_schema", d)
        self.assertIn("output_schema", d)
        self.assertIn("stage_schemas", d)

    def test_execution_origin_to_dict(self) -> None:
        """ExecutionOrigin.to_dict() should return complete dictionary."""
        origin = ExecutionOrigin(
            source_type="canonical",
            source_name="test",
            path="stages.test",
        )
        d = origin.to_dict()
        self.assertEqual(d["source_type"], "canonical")
        self.assertEqual(d["source_name"], "test")

    def test_execution_version_to_dict(self) -> None:
        """ExecutionVersion.to_dict() should return complete dictionary."""
        version = ExecutionVersion(major=1, minor=2, patch=3)
        d = version.to_dict()
        self.assertEqual(d["major"], 1)
        self.assertEqual(d["minor"], 2)
        self.assertEqual(d["patch"], 3)

    def test_execution_version_to_string(self) -> None:
        """ExecutionVersion.to_string() should return semantic version."""
        version = ExecutionVersion(major=2, minor=1, patch=5)
        self.assertEqual(version.to_string(), "2.1.5")

    def test_halting_rule_to_dict(self) -> None:
        """HaltingRule.to_dict() should return complete dictionary."""
        rule = HaltingRule(
            stage_id="s1",
            condition="timeout < 60",
            priority=1,
        )
        d = rule.to_dict()
        self.assertEqual(d["stage_id"], "s1")
        self.assertEqual(d["condition"], "timeout < 60")
        self.assertEqual(d["priority"], 1)


class TestAcceptanceCriteria(unittest.TestCase):
    """Test that all X.5.0.5 acceptance criteria are met."""

    def test_execution_plan_is_final_runtime_artifact(self) -> None:
        """ExecutionPlan must be the final runtime artifact."""
        canonical = CanonicalScena(
            name="test_scena",
            version=CanonicalVersion(major=1, minor=0, patch=0),
            stages=(
                CanonicalStage(
                    id="s1",
                    name="init",
                    type="start",
                    config={"x": 1},
                    index=0,
                ),
                CanonicalStage(
                    id="s2",
                    name="main",
                    type="middle",
                    config={"y": 2},
                    index=1,
                ),
            ),
            transitions=(
                CanonicalTransition(from_="init", to="main", index=0),
            ),
        )
        plan = ExecutionPlan.from_canonical(canonical)
        # Check full structure is preserved
        self.assertEqual(plan.name, "test_scena")
        self.assertIsNotNone(plan.version)
        self.assertEqual(len(plan.stages), 2)
        self.assertEqual(len(plan.transitions), 1)

    def test_execution_plan_is_reproducible(self) -> None:
        """ExecutionPlan must produce stable fingerprint."""
        canonical = CanonicalScena(
            name="test",
            stages=(
                CanonicalStage(id="s1", name="a", type="start", index=0),
            ),
        )
        plan = ExecutionPlan.from_canonical(canonical)
        hash1 = plan.runtime_hash()
        hash2 = plan.runtime_hash()
        # Hash must be stable
        self.assertEqual(hash1, hash2)
        # Hash must be a valid sha256 hex string
        self.assertEqual(len(hash1), 64)
        self.assertTrue(all(c in "0123456789abcdef" for c in hash1))

    def test_execution_plan_supports_runtime_execution(self) -> None:
        """ExecutionPlan must provide all fields needed for runtime."""
        canonical = CanonicalScena(
            name="test",
            version=CanonicalVersion(major=1, minor=0, patch=0),
            stages=(
                CanonicalStage(
                    id="s1",
                    name="a",
                    type="start",
                    index=0,
                ),
            ),
            transitions=(),
        )
        plan = ExecutionPlan.from_canonical(canonical)
        # Check all runtime fields are present
        self.assertIsNotNone(plan.name)
        self.assertIsNotNone(plan.version)
        self.assertIsNotNone(plan.stages)
        self.assertIsNotNone(plan.transitions)
        self.assertIsNotNone(plan.runtime_fingerprint)
        # All stages must be ready for execution
        for stage in plan.stages:
            self.assertIsNotNone(stage.id)
            self.assertIsNotNone(stage.index)
            self.assertIsNotNone(stage.type)

    def test_execution_plan_respects_halting_rules(self) -> None:
        """ExecutionPlan must support halting rules."""
        rule = HaltingRule(
            stage_id="s1",
            condition="timeout < 60",
            priority=1,
        )
        plan = ExecutionPlan(
            name="test",
            halting_rules=(rule,),
        )
        self.assertEqual(len(plan.halting_rules), 1)
        self.assertEqual(plan.halting_rules[0].stage_id, "s1")

    def test_execution_plan_provides_runtime_contract(self) -> None:
        """ExecutionPlan must provide metadata contract for runtime."""
        contract = ExecutionMetadataContract(
            input_schema={"type": "object"},
            output_schema={"type": "object"},
            stage_schemas={"s1": {"type": "object"}},
        )
        plan = ExecutionPlan(
            name="test",
            metadata_contract=contract,
        )
        self.assertIsNotNone(plan.metadata_contract)
        self.assertEqual(
            plan.metadata_contract.input_schema["type"],
            "object"
        )


if __name__ == "__main__":
    unittest.main()
