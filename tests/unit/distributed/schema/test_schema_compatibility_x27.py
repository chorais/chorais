"""Tests for schema compatibility checking.

Covers:
- CompatibilityMatrix creation and rules
- CompatibilityChecker operations
- Pairwise schema compatibility
- Multi-schema compatibility
- Deterministic compatibility decisions
- Provenance tracking
"""

import pytest
from datetime import datetime

from chorais.distributed.schema.compatibility import (
    CompatibilityMatrix,
    CompatibilityChecker,
    CompatibilityLevel,
    CompatibilityDecision,
    get_compatibility_checker,
    reset_compatibility_checker,
)
from chorais.distributed.schema.base import SchemaVersion


class TestCompatibilityLevel:
    """Test CompatibilityLevel enum."""

    def test_compatibility_level_values(self):
        """Test CompatibilityLevel enum values."""
        assert CompatibilityLevel.FULL.value == "full"
        assert CompatibilityLevel.PARTIAL.value == "partial"
        assert CompatibilityLevel.NONE.value == "none"
        assert CompatibilityLevel.UNKNOWN.value == "unknown"


class TestCompatibilityMatrix:
    """Test CompatibilityMatrix."""

    def test_matrix_creation_with_defaults(self):
        """Test CompatibilityMatrix with default rules."""
        matrix = CompatibilityMatrix()

        # Check some default rules
        assert matrix.get_compatibility("scena", "persona") == CompatibilityLevel.FULL
        assert matrix.get_compatibility("registry", "governance") == CompatibilityLevel.FULL

    def test_matrix_creation_with_custom_rules(self):
        """Test CompatibilityMatrix with custom rules."""
        custom_rules = {
            ("test_a", "test_b"): CompatibilityLevel.PARTIAL,
        }
        matrix = CompatibilityMatrix(rules=custom_rules)

        assert matrix.get_compatibility("test_a", "test_b") == CompatibilityLevel.PARTIAL

    def test_matrix_set_compatibility(self):
        """Test setting compatibility rule."""
        matrix = CompatibilityMatrix()
        matrix.set_compatibility("schema_a", "schema_b", CompatibilityLevel.PARTIAL)

        assert matrix.get_compatibility("schema_a", "schema_b") == CompatibilityLevel.PARTIAL

    def test_matrix_is_compatible(self):
        """Test is_compatible() check."""
        matrix = CompatibilityMatrix()

        # FULL is compatible
        assert matrix.is_compatible("scena", "persona") is True
        # PARTIAL is compatible
        matrix.set_compatibility("a", "b", CompatibilityLevel.PARTIAL)
        assert matrix.is_compatible("a", "b") is True
        # NONE is not compatible
        matrix.set_compatibility("c", "d", CompatibilityLevel.NONE)
        assert matrix.is_compatible("c", "d") is False

    def test_matrix_get_all_rules(self):
        """Test getting all compatibility rules."""
        matrix = CompatibilityMatrix()
        rules = matrix.get_all_rules()

        assert len(rules) > 0
        assert all(isinstance(k, tuple) for k in rules.keys())


class TestCompatibilityChecker:
    """Test CompatibilityChecker functionality."""

    def test_checker_creation(self):
        """Test CompatibilityChecker instantiation."""
        checker = CompatibilityChecker()
        assert checker is not None
        assert checker.matrix is not None

    def test_check_compatibility_full(self):
        """Test checking full compatibility."""
        checker = CompatibilityChecker()

        v1 = SchemaVersion(1, 0, 0)
        v2 = SchemaVersion(1, 1, 0)

        decision, is_compat = checker.check_compatibility(
            "scena", v1,
            "persona", v2,
        )

        assert is_compat is True
        assert decision.level in (CompatibilityLevel.FULL, CompatibilityLevel.PARTIAL)

    def test_check_compatibility_incompatible(self):
        """Test checking incompatible schemas."""
        checker = CompatibilityChecker()
        checker.matrix.set_compatibility("schema_a", "schema_b", CompatibilityLevel.NONE)

        v1 = SchemaVersion(1, 0, 0)
        v2 = SchemaVersion(1, 0, 0)

        decision, is_compat = checker.check_compatibility(
            "schema_a", v1,
            "schema_b", v2,
        )

        assert is_compat is False
        assert decision.level == CompatibilityLevel.NONE

    def test_compatibility_decision_creation(self):
        """Test CompatibilityDecision creation."""
        decision = CompatibilityDecision(
            schema_type_a="scena",
            version_a="1.0.0",
            schema_type_b="persona",
            version_b="1.1.0",
            level=CompatibilityLevel.FULL,
            restrictions=[],
            timestamp_utc="2026-01-01T00:00:00Z",
            reason="Full compatibility",
            decision_hash="abc123",
        )

        assert decision.schema_type_a == "scena"
        assert decision.level == CompatibilityLevel.FULL

    def test_compatibility_decision_to_dict(self):
        """Test CompatibilityDecision to_dict()."""
        decision = CompatibilityDecision(
            schema_type_a="scena",
            version_a="1.0.0",
            schema_type_b="persona",
            version_b="1.1.0",
            level=CompatibilityLevel.FULL,
            restrictions=["restriction1"],
            timestamp_utc="2026-01-01T00:00:00Z",
            reason="Full compatibility",
            decision_hash="abc123",
        )

        decision_dict = decision.to_dict()
        assert decision_dict["schema_type_a"] == "scena"
        assert "restrictions" in decision_dict

    def test_check_multi_schema_compatibility_all_compatible(self):
        """Test checking multiple schemas all compatible."""
        checker = CompatibilityChecker()

        schemas = {
            "scena": SchemaVersion(1, 0, 0),
            "persona": SchemaVersion(1, 0, 0),
            "registry": SchemaVersion(1, 0, 0),
        }

        decisions, all_compat = checker.check_multi_schema_compatibility(schemas)

        assert len(decisions) >= 3  # Multiple pairwise checks
        assert all_compat is True

    def test_check_multi_schema_compatibility_partial_incompatible(self):
        """Test multi-schema check with incompatibilities."""
        checker = CompatibilityChecker()
        # Matrix rules are directional: register both directions, matching
        # the DEFAULT_RULES convention of pairwise double-registration.
        checker.matrix.set_compatibility("scena", "custom", CompatibilityLevel.NONE)
        checker.matrix.set_compatibility("custom", "scena", CompatibilityLevel.NONE)

        schemas = {
            "scena": SchemaVersion(1, 0, 0),
            "custom": SchemaVersion(1, 0, 0),
        }

        decisions, all_compat = checker.check_multi_schema_compatibility(schemas)

        assert all_compat is False
        assert any(d.level == CompatibilityLevel.NONE for d in decisions)

    def test_decision_history(self):
        """Test decision history tracking."""
        checker = CompatibilityChecker()

        v1 = SchemaVersion(1, 0, 0)

        # Make multiple compatibility checks
        for i in range(3):
            checker.check_compatibility(
                "scena", v1,
                "persona", v1,
            )

        history = checker.get_decision_history()
        assert len(history) >= 3

    def test_decision_history_filtered(self):
        """Test filtered decision history."""
        checker = CompatibilityChecker()

        v1 = SchemaVersion(1, 0, 0)

        checker.check_compatibility("scena", v1, "persona", v1)
        checker.check_compatibility("registry", v1, "governance", v1)

        scena_history = checker.get_decision_history("scena")
        # Should include decisions involving scena
        assert any(d.schema_type_a == "scena" or d.schema_type_b == "scena" 
                   for d in scena_history)

    def test_checker_reset(self):
        """Test checker reset."""
        checker = CompatibilityChecker()

        v1 = SchemaVersion(1, 0, 0)
        checker.check_compatibility("scena", v1, "persona", v1)

        assert len(checker._decisions) > 0

        checker.reset()

        assert len(checker._decisions) == 0


class TestCompatibilityDeterminism:
    """Test deterministic compatibility checking."""

    def test_same_decision_produces_same_hash(self):
        """Test that same decision produces reproducible hash."""
        checker1 = CompatibilityChecker()
        checker2 = CompatibilityChecker()

        v1 = SchemaVersion(1, 0, 0)
        v2 = SchemaVersion(1, 1, 0)

        decision1, _ = checker1.check_compatibility("scena", v1, "persona", v2)
        decision2, _ = checker2.check_compatibility("scena", v1, "persona", v2)

        # Decision hashes should be identical for same inputs
        assert decision1.decision_hash == decision2.decision_hash

    def test_different_inputs_produce_different_hashes(self):
        """Test that different inputs produce different hashes."""
        checker = CompatibilityChecker()

        v1 = SchemaVersion(1, 0, 0)
        v2 = SchemaVersion(1, 1, 0)

        decision1, _ = checker.check_compatibility("scena", v1, "persona", v2)
        decision2, _ = checker.check_compatibility("scena", v2, "persona", v1)

        assert decision1.decision_hash != decision2.decision_hash


class TestGlobalCompatibilityChecker:
    """Test global compatibility checker singleton."""

    def teardown_method(self):
        """Reset checker after each test."""
        reset_compatibility_checker()

    def test_get_compatibility_checker_singleton(self):
        """Test get_compatibility_checker() returns singleton."""
        checker1 = get_compatibility_checker()
        checker2 = get_compatibility_checker()

        assert checker1 is checker2

    def test_reset_compatibility_checker(self):
        """Test reset_compatibility_checker()."""
        checker1 = get_compatibility_checker()
        v1 = SchemaVersion(1, 0, 0)
        checker1.check_compatibility("scena", v1, "persona", v1)

        assert len(checker1._decisions) > 0

        reset_compatibility_checker()

        checker2 = get_compatibility_checker()
        assert len(checker2._decisions) == 0


class TestDefaultCompatibilityRules:
    """Test default compatibility rules."""

    def test_scena_compatible_with_core_schemas(self):
        """Test Scena is compatible with core schemas."""
        matrix = CompatibilityMatrix()

        assert matrix.is_compatible("scena", "persona")
        assert matrix.is_compatible("scena", "registry")
        assert matrix.is_compatible("scena", "governance")
        assert matrix.is_compatible("scena", "provenance")

    def test_registry_compatible_with_extended_schemas(self):
        """Test Registry is compatible with extended schemas."""
        matrix = CompatibilityMatrix()

        assert matrix.is_compatible("registry", "capability")
        assert matrix.is_compatible("registry", "posture")
        assert matrix.is_compatible("registry", "trust")
        assert matrix.is_compatible("registry", "rbac")

    def test_governance_provenance_compatibility(self):
        """Test Governance and Provenance compatibility."""
        matrix = CompatibilityMatrix()

        assert matrix.is_compatible("governance", "provenance")
        assert matrix.is_compatible("provenance", "governance")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
