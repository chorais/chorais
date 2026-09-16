"""Phase 8B Envelope Versioning Integration Tests.

Comprehensive test suite for envelope versioning across all layers.
Tests cover:
- Version tracking and enforcement
- Version negotiation (deterministic)
- Backward compatibility (v1)
- Version consistency validation
- Migration between versions
- Integration with NatosEnvelope
"""

import pytest
from datetime import datetime, timezone
from chorais.natos.natos_envelope import NatosEnvelope, NatosEnvelopeKind, NatosEnvelopeType
from chorais.natos.versioning_enforcement import (
    VersionEnforcer,
    VersionEnforcementMode,
    VersionConstraint,
    VersionedEnvelopeHelper,
    get_version_enforcer,
    validate_envelope_version,
    enforce_envelope_version,
    negotiate_envelope_version,
)


class TestVersionTracking:
    """Test version tracking in NatosEnvelope."""

    def test_envelope_default_version_is_1(self):
        """Envelope version defaults to 1."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
        )
        assert env.get_version() == 1

    def test_envelope_version_can_be_set(self):
        """Envelope version can be set."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
        )
        env.set_version(2)
        assert env.get_version() == 2

    def test_envelope_version_in_dict(self):
        """Envelope version included in to_dict()."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
        )
        env.set_version(2)
        
        env_dict = env.to_dict()
        assert env_dict["envelope_version"] == 2

    def test_fragment_version_tracking(self):
        """Fragment versions are tracked separately."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
        )
        env.set_version(2)
        env.set_fragment_version("governance", 1)
        env.set_fragment_version("profiling_data", 2)
        
        assert env.get_fragment_version("governance") == 1
        assert env.get_fragment_version("profiling_data") == 2
        assert env.get_fragment_version("unknown") == 1  # Default


class TestVersionEnforcement:
    """Test version enforcement."""

    def test_validate_envelope_version_valid(self):
        """Valid version passes validation."""
        is_valid, reason = validate_envelope_version("output.profiling", 1)
        assert is_valid is True
        assert "Valid" in reason

    def test_validate_envelope_version_also_v2(self):
        """Version 2 is also valid."""
        is_valid, reason = validate_envelope_version("output.profiling", 2)
        assert is_valid is True

    def test_enforce_envelope_version_valid(self):
        """Valid version is enforced correctly."""
        version = enforce_envelope_version("output.profiling", 1)
        assert version == 1

    def test_enforce_envelope_version_invalid_falls_back(self):
        """Invalid version falls back to preferred."""
        version = enforce_envelope_version("output.profiling", 99)
        assert version == 1  # Falls back to preferred

    def test_version_constraint_is_valid(self):
        """Version constraint validates versions."""
        constraint = VersionConstraint(
            envelope_type="output.profiling",
            min_version=1,
            max_version=2,
        )
        
        assert constraint.is_valid_version(1) is True
        assert constraint.is_valid_version(2) is True
        assert constraint.is_valid_version(3) is False
        assert constraint.is_valid_version(0) is False


class TestVersionNegotiation:
    """Test version negotiation (deterministic)."""

    def test_negotiate_version_single_producer(self):
        """Single producer version is used."""
        version = negotiate_envelope_version(
            "output.profiling",
            producer_version=2,
            consumer_version=None,
        )
        assert version == 2

    def test_negotiate_version_single_consumer(self):
        """Single consumer version is used."""
        version = negotiate_envelope_version(
            "output.profiling",
            producer_version=None,
            consumer_version=2,
        )
        assert version == 2

    def test_negotiate_version_both_specified(self):
        """Min of producer/consumer chosen (maximum compatibility)."""
        version = negotiate_envelope_version(
            "output.profiling",
            producer_version=2,
            consumer_version=1,
        )
        # Should choose v1 for maximum compatibility
        assert version == 1

    def test_negotiate_version_both_v2(self):
        """Both v2 results in v2."""
        version = negotiate_envelope_version(
            "output.profiling",
            producer_version=2,
            consumer_version=2,
        )
        assert version == 2

    def test_negotiate_version_deterministic(self):
        """Version negotiation is deterministic."""
        v1 = negotiate_envelope_version(
            "output.profiling",
            producer_version=2,
            consumer_version=1,
        )
        v2 = negotiate_envelope_version(
            "output.profiling",
            producer_version=2,
            consumer_version=1,
        )
        assert v1 == v2  # Deterministic


class TestVersionConsistency:
    """Test version consistency validation."""

    def test_validate_consistency_v1_valid(self):
        """v1 envelope with no fragments is valid."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
        )
        
        is_valid, reason = env.validate_version_consistency()
        assert is_valid is True

    def test_validate_consistency_v2_valid(self):
        """v2 envelope is valid."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
        )
        env.set_version(2)
        
        is_valid, reason = env.validate_version_consistency()
        assert is_valid is True

    def test_validate_consistency_invalid_version(self):
        """Invalid envelope version fails."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
        )
        env.envelope_version = 0  # Invalid
        
        is_valid, reason = env.validate_version_consistency()
        assert is_valid is False

    def test_validate_consistency_fragment_version_too_high(self):
        """Fragment version > envelope version fails."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
        )
        env.set_version(1)
        env.set_fragment_version("governance", 2)  # v2 fragment in v1 envelope
        
        is_valid, reason = env.validate_version_consistency()
        assert is_valid is False


class TestVersionedAbyss:
    """Test versioned Abyss references."""

    def test_get_versioned_abyss_ref_v1(self):
        """v1 Abyss ref is returned as-is."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
            abyss_ref="abyss://node_001/v1/diagram/d123",
        )
        env.set_version(1)
        
        versioned_ref = env.get_versioned_abyss_ref()
        assert versioned_ref == "abyss://node_001/v1/diagram/d123"

    def test_get_versioned_abyss_ref_v2(self):
        """Abyss ref is updated for v2."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
            abyss_ref="abyss://node_001/v1/diagram/d123",
        )
        env.set_version(2)
        
        versioned_ref = env.get_versioned_abyss_ref()
        assert versioned_ref == "abyss://node_001/v2/diagram/d123"

    def test_get_versioned_abyss_ref_none(self):
        """None abyss_ref returns None."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
        )
        
        versioned_ref = env.get_versioned_abyss_ref()
        assert versioned_ref is None


class TestVersionedEnvelopeHelper:
    """Test versioned envelope helper utilities."""

    def test_add_version_to_dict(self):
        """Version can be added to dict."""
        env_dict = {"data": "test"}
        result = VersionedEnvelopeHelper.add_version_to_dict(env_dict, 2)
        
        assert result["envelope_version"] == 2
        assert result["data"] == "test"

    def test_get_version_from_dict(self):
        """Version extracted from dict."""
        env_dict = {"envelope_version": 2}
        version = VersionedEnvelopeHelper.get_version_from_dict(env_dict)
        
        assert version == 2

    def test_get_version_from_dict_default(self):
        """Missing version defaults to 1."""
        env_dict = {"data": "test"}
        version = VersionedEnvelopeHelper.get_version_from_dict(env_dict)
        
        assert version == 1

    def test_validate_envelope_dict(self):
        """Dict validation works."""
        env_dict = {"envelope_version": 1}
        is_valid, reason = VersionedEnvelopeHelper.validate_envelope_dict(
            env_dict,
            "output.profiling"
        )
        
        assert is_valid is True

    def test_migrate_envelope_dict(self):
        """Migration updates version."""
        env_dict = {"envelope_version": 1, "data": "test"}
        migrated = VersionedEnvelopeHelper.migrate_envelope_dict(
            env_dict,
            from_version=1,
            to_version=2,
        )
        
        assert migrated["envelope_version"] == 2
        assert migrated["migrated_from_v1"] is True


class TestBackwardCompatibility:
    """Test backward compatibility with v1."""

    def test_v1_envelope_still_works(self):
        """Existing v1 code still works."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={"key": "value"},
            payload={"data": "test"},
        )
        
        # Should work without explicitly setting version
        json_str = env.to_json()
        assert "test_001" in json_str
        assert "1.0.0" in json_str

    def test_v1_dict_includes_version(self):
        """v1 dict includes version field."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={},
            payload={},
        )
        
        env_dict = env.to_dict()
        assert "envelope_version" in env_dict
        assert env_dict["envelope_version"] == 1

    def test_all_envelope_types_v1_valid(self):
        """All standard envelope types are valid at v1."""
        types = [
            NatosEnvelopeType.OUTPUT_PROFILING,
            NatosEnvelopeType.OUTPUT_GOVERNANCE,
            NatosEnvelopeType.RUNTIME_SUCCESS,
            NatosEnvelopeType.MESSAGE_EVENT,
        ]
        
        for env_type in types:
            is_valid, _ = validate_envelope_version(env_type.value, 1)
            assert is_valid is True


class TestVersionEnforcer:
    """Test VersionEnforcer class."""

    def test_enforcer_has_default_constraints(self):
        """Enforcer initializes with default constraints."""
        enforcer = VersionEnforcer()
        
        constraint = enforcer.get_constraint("output.profiling")
        assert constraint is not None
        assert constraint.envelope_type == "output.profiling"

    def test_enforcer_can_register_constraint(self):
        """Custom constraints can be registered."""
        enforcer = VersionEnforcer()
        constraint = VersionConstraint(
            envelope_type="custom.type",
            min_version=1,
            max_version=3,
        )
        enforcer.register_constraint(constraint)
        
        retrieved = enforcer.get_constraint("custom.type")
        assert retrieved.max_version == 3

    def test_enforcer_modes(self):
        """Different enforcement modes work."""
        relaxed = VersionEnforcer(VersionEnforcementMode.RELAXED)
        strict = VersionEnforcer(VersionEnforcementMode.STRICT)
        
        assert relaxed.mode == VersionEnforcementMode.RELAXED
        assert strict.mode == VersionEnforcementMode.STRICT

    def test_global_singleton(self):
        """Global singleton works."""
        enforcer1 = get_version_enforcer()
        enforcer2 = get_version_enforcer()
        
        assert enforcer1 is enforcer2


# ============================================================================
# PHASE 8B INTEGRATION TESTS
# ============================================================================

class TestPhase8BIntegration:
    """Integration tests for Phase 8B versioning."""

    def test_versioning_does_not_break_v1_workflow(self):
        """Existing v1 workflow is unaffected."""
        # Create v1 envelope as before
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_001",
            trace_hash="abc123",
            metadata={"version": "old"},
            payload={"result": "success"},
        )
        
        # Should work exactly as before
        assert env.envelope_kind == NatosEnvelopeKind.OUTPUT
        assert env.envelope_type == NatosEnvelopeType.OUTPUT_PROFILING
        assert env.id == "test_001"
        assert env.to_canonical_hash() is not None

    def test_v2_workflow_works(self):
        """New v2 workflow works."""
        env = NatosEnvelope.create(
            envelope_kind=NatosEnvelopeKind.OUTPUT,
            envelope_type=NatosEnvelopeType.OUTPUT_PROFILING,
            envelope_id="test_002",
            trace_hash="def456",
            metadata={"version": "new"},
            payload={"result": "success", "v2_field": "extra"},
        )
        
        # Set to v2
        env.set_version(2)
        
        # Should work with version tracking
        assert env.get_version() == 2
        env_dict = env.to_dict()
        assert env_dict["envelope_version"] == 2

    def test_version_negotiation_is_deterministic(self):
        """Version negotiation produces same result repeatedly."""
        results = []
        for _ in range(10):
            version = negotiate_envelope_version(
                "output.profiling",
                producer_version=2,
                consumer_version=1,
            )
            results.append(version)
        
        # All results should be identical
        assert len(set(results)) == 1
        assert results[0] == 1  # min for compatibility


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
