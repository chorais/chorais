"""Phase 8B.4 SDK Versioning Tests.

Comprehensive test suite for SDK versioning integration covering:
- Version-aware envelope creation (v1/v2)
- Versioned hydration
- Version-aware determinism
- Version-aware formatting
- Envelope migration
"""

import pytest
from uuid import uuid4
from datetime import datetime

from chorais.sdk.versioning import (
    create_typed_envelope_v1,
    create_typed_envelope_v2,
    migrate_envelope,
    get_envelope_version,
    hydrate_with_version,
    negotiate_hydration_version,
    verify_determinism_for_version,
    format_with_version,
)
from chorais.natos.natos_envelope import NatosEnvelope, NatosEnvelopeType


# ============================================================================
# TEST: ENVELOPE CREATION V1
# ============================================================================

class TestEnvelopeCreationV1:
    """Test v1 envelope creation (backward compatibility)."""

    def test_create_v1_basic(self):
        """Create basic v1 envelope."""
        payload = {"data": "test"}
        
        env = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            payload
        )
        
        assert env.envelope_type == NatosEnvelopeType.OUTPUT_PROFILING
        assert env.payload == payload
        assert get_envelope_version(env) == 1

    def test_create_v1_with_metadata(self):
        """Create v1 envelope with metadata."""
        payload = {"data": "test"}
        metadata = {"source": "test"}
        
        env = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_GOVERNANCE,
            payload,
            metadata
        )
        
        assert env.metadata == metadata
        assert get_envelope_version(env) == 1

    def test_v1_default_version(self):
        """v1 defaults to version 1."""
        env = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {}
        )
        
        assert get_envelope_version(env) == 1


# ============================================================================
# TEST: ENVELOPE CREATION V2
# ============================================================================

class TestEnvelopeCreationV2:
    """Test v2 envelope creation with namespace."""

    def test_create_v2_basic(self):
        """Create basic v2 envelope."""
        payload = {"data": "test"}
        
        env = create_typed_envelope_v2(
            NatosEnvelopeType.OUTPUT_PROFILING,
            payload,
            namespace="user/alice"
        )
        
        assert get_envelope_version(env) == 2
        assert env.metadata.get("namespace") == "user/alice"

    def test_create_v2_with_default_namespace(self):
        """Create v2 with default namespace."""
        env = create_typed_envelope_v2(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {}
        )
        
        assert get_envelope_version(env) == 2
        assert env.metadata.get("namespace") == "system"

    def test_create_v2_with_metadata(self):
        """Create v2 with custom metadata."""
        payload = {"data": "test"}
        metadata = {"custom": "value"}
        
        env = create_typed_envelope_v2(
            NatosEnvelopeType.OUTPUT_PROFILING,
            payload,
            namespace="team-ml",
            metadata=metadata
        )
        
        assert get_envelope_version(env) == 2
        assert env.metadata.get("namespace") == "team-ml"
        assert env.metadata.get("custom") == "value"


# ============================================================================
# TEST: ENVELOPE MIGRATION
# ============================================================================

class TestEnvelopeMigration:
    """Test envelope migration v1 -> v2."""

    def test_migrate_v1_to_v2(self):
        """Migrate envelope from v1 to v2."""
        env_v1 = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"}
        )
        
        env_v2 = migrate_envelope(env_v1, target_version=2, namespace="user/alice")
        
        assert get_envelope_version(env_v2) == 2
        assert env_v2.metadata.get("namespace") == "user/alice"

    def test_migrate_v1_to_v2_keeps_payload(self):
        """Migration keeps payload."""
        payload = {"data": "test", "value": 42}
        env_v1 = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            payload
        )
        
        env_v2 = migrate_envelope(env_v1, target_version=2)
        
        assert env_v2.payload["data"] == "test"
        assert env_v2.payload["value"] == 42

    def test_migrate_v1_to_v1_noop(self):
        """Migrate v1 to v1 is no-op."""
        env_v1 = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"}
        )
        
        result = migrate_envelope(env_v1, target_version=1)
        
        # Should return same envelope
        assert result.id == env_v1.id

    def test_migrate_with_default_namespace(self):
        """Migration uses existing namespace if not specified."""
        env_v1 = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"},
            {"namespace": "existing"}
        )
        
        env_v2 = migrate_envelope(env_v1, target_version=2)
        
        assert env_v2.metadata.get("namespace") == "existing"


# ============================================================================
# TEST: HYDRATION WITH VERSION
# ============================================================================

class TestHydrationWithVersion:
    """Test version-aware envelope hydration."""

    def test_hydrate_v1_envelope(self):
        """Hydrate v1 envelope data."""
        env_data = {
            "envelope_version": 1,
            "envelope_type": "output.profiling",
            "payload": {"data": "test"},
            "metadata": {},
        }
        
        hydrated = hydrate_with_version(env_data, version=1)
        
        assert hydrated["envelope_version"] == 1

    def test_hydrate_v2_envelope(self):
        """Hydrate v2 envelope data."""
        env_data = {
            "envelope_version": 2,
            "envelope_type": "output.profiling",
            "payload": {"data": "test"},
            "metadata": {"namespace": "user/alice"},
        }
        
        hydrated = hydrate_with_version(env_data, version=2)
        
        assert hydrated["envelope_version"] == 2

    def test_hydrate_detects_version(self):
        """Hydration detects envelope version."""
        env_data = {
            "envelope_version": 2,
            "payload": {"data": "test"},
        }
        
        hydrated = hydrate_with_version(env_data)  # No version specified
        
        assert hydrated["envelope_version"] == 2


# ============================================================================
# TEST: VERSION NEGOTIATION
# ============================================================================

class TestVersionNegotiation:
    """Test version negotiation for hydration."""

    def test_negotiate_v1_v1(self):
        """Negotiate v1 vs v1."""
        version = negotiate_hydration_version(
            envelope_version=1,
            consumer_version=1
        )
        
        assert version == 1

    def test_negotiate_v2_v2(self):
        """Negotiate v2 vs v2."""
        version = negotiate_hydration_version(
            envelope_version=2,
            consumer_version=2
        )
        
        assert version == 2

    def test_negotiate_v2_v1(self):
        """Negotiate v2 producer vs v1 consumer."""
        version = negotiate_hydration_version(
            envelope_version=2,
            consumer_version=1
        )
        
        # Should negotiate to v1 for compatibility
        assert version == 1


# ============================================================================
# TEST: DETERMINISM VERIFICATION
# ============================================================================

class TestDeterminismVerification:
    """Test version-aware determinism verification."""

    def test_determinism_v1_envelope(self):
        """Verify determinism of v1 envelope."""
        env = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"}
        )
        
        is_det, error = verify_determinism_for_version(env, version=1)
        
        assert is_det is True
        assert error is None

    def test_determinism_v2_envelope(self):
        """Verify determinism of v2 envelope."""
        env = create_typed_envelope_v2(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"},
            namespace="user/alice"
        )
        
        is_det, error = verify_determinism_for_version(env, version=2)
        
        assert is_det is True
        assert error is None

    def test_determinism_detects_version(self):
        """Determinism check detects version from envelope."""
        env = create_typed_envelope_v2(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"}
        )
        
        # Don't specify version, should auto-detect
        is_det, error = verify_determinism_for_version(env)
        
        assert is_det is True


# ============================================================================
# TEST: FORMATTING WITH VERSION
# ============================================================================

class TestFormattingWithVersion:
    """Test version-aware envelope formatting."""

    def test_format_v1_json(self):
        """Format v1 envelope as JSON."""
        env = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"}
        )
        
        formatted = format_with_version(env, format_type="json", version=1)
        
        assert "envelope_version" in formatted
        assert '"1"' in formatted or '"envelope_version": 1' in formatted

    def test_format_v2_json(self):
        """Format v2 envelope as JSON."""
        env = create_typed_envelope_v2(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"},
            namespace="user/alice"
        )
        
        formatted = format_with_version(env, format_type="json", version=2)
        
        assert "envelope_version" in formatted
        assert "namespace" in formatted

    def test_format_v1_text(self):
        """Format v1 envelope as text."""
        env = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"}
        )
        
        formatted = format_with_version(env, format_type="text", version=1)
        
        assert "Envelope Version: 1" in formatted
        assert "Payload:" in formatted

    def test_format_v2_text(self):
        """Format v2 envelope as text."""
        env = create_typed_envelope_v2(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"},
            namespace="user/alice"
        )
        
        formatted = format_with_version(env, format_type="text", version=2)
        
        assert "Envelope Version: 2" in formatted
        assert "user/alice" in formatted


# ============================================================================
# TEST: INTEGRATION
# ============================================================================

class TestSDKVersioningIntegration:
    """Integration tests for SDK versioning."""

    def test_create_v1_format_json(self):
        """Create v1, format as JSON."""
        env = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"}
        )
        
        version = get_envelope_version(env)
        formatted = format_with_version(env, format_type="json", version=version)
        
        assert "envelope_version" in formatted
        assert version == 1

    def test_create_v2_migrate_format(self):
        """Create v1, migrate to v2, format."""
        env_v1 = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"}
        )
        
        env_v2 = migrate_envelope(env_v1, target_version=2, namespace="user/bob")
        
        version = get_envelope_version(env_v2)
        formatted = format_with_version(env_v2, format_type="text", version=version)
        
        assert version == 2
        assert "user/bob" in formatted

    def test_full_v2_workflow(self):
        """Full v2 workflow: create, hydrate, verify, format."""
        # Create v2 envelope
        env = create_typed_envelope_v2(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"},
            namespace="system"
        )
        
        version = get_envelope_version(env)
        assert version == 2
        
        # Verify determinism
        is_det, _ = verify_determinism_for_version(env, version=version)
        assert is_det is True
        
        # Format
        formatted = format_with_version(env, format_type="json", version=version)
        assert "envelope_version" in formatted

    def test_backward_compatibility(self):
        """Backward compatibility: v1 works unchanged."""
        env_v1 = create_typed_envelope_v1(
            NatosEnvelopeType.OUTPUT_PROFILING,
            {"data": "test"}
        )
        
        assert get_envelope_version(env_v1) == 1
        
        is_det, _ = verify_determinism_for_version(env_v1)
        assert is_det is True
        
        formatted = format_with_version(env_v1, format_type="text")
        assert "Envelope Version: 1" in formatted


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
