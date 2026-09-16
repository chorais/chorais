"""Phase 8B.3 Runtime Versioning Tests.

Comprehensive test suite for runtime layer versioning integration covering:
- Version-aware ExecutionContext
- Version-aware scena/IR/EffectiveIR lowering
- Version-aware Abyss reference handling
- Version-aware replay determinism
- Backward compatibility with v1
"""

import pytest
from uuid import uuid4

from chorais.execution.versioning import (
    VersionedExecutionContext,
    lower_scena_to_ir,
    lower_ir_to_effective_ir,
    resolve_abyss_ref_version,
    rewrite_abyss_refs_in_context,
    create_versioned_execution_context,
    negotiate_execution_version,
    _lower_scena_v1,
    _lower_scena_v2,
    _lower_ir_to_effective_v1,
    _lower_ir_to_effective_v2,
)
from chorais.execution.types import ExecutionContext


# ============================================================================
# TEST: VERSIONED EXECUTION CONTEXT
# ============================================================================

class TestVersionedExecutionContext:
    """Test VersionedExecutionContext creation and operations."""

    def test_create_with_defaults(self):
        """Create context with default version."""
        base = ExecutionContext()
        ctx = VersionedExecutionContext(base_context=base)
        
        assert ctx.envelope_version == 1
        assert ctx.namespace.startswith("exec/")

    def test_create_with_custom_version(self):
        """Create context with custom version."""
        base = ExecutionContext()
        ctx = VersionedExecutionContext(base_context=base, envelope_version=2)
        
        assert ctx.envelope_version == 2

    def test_create_with_custom_namespace(self):
        """Create context with custom namespace."""
        base = ExecutionContext()
        ctx = VersionedExecutionContext(
            base_context=base,
            namespace="user/alice"
        )
        
        assert ctx.namespace == "user/alice"

    def test_get_version(self):
        """Get envelope version."""
        base = ExecutionContext()
        ctx = VersionedExecutionContext(base_context=base, envelope_version=2)
        
        assert ctx.get_version() == 2

    def test_set_version(self):
        """Set envelope version."""
        base = ExecutionContext()
        ctx = VersionedExecutionContext(base_context=base)
        
        ctx.set_version(2)
        assert ctx.get_version() == 2

    def test_set_invalid_version(self):
        """Setting invalid version raises error."""
        base = ExecutionContext()
        ctx = VersionedExecutionContext(base_context=base)
        
        with pytest.raises(ValueError):
            ctx.set_version(0)

    def test_get_namespace(self):
        """Get namespace."""
        base = ExecutionContext()
        ctx = VersionedExecutionContext(
            base_context=base,
            namespace="team-ml"
        )
        
        assert ctx.get_namespace() == "team-ml"

    def test_to_dict(self):
        """Convert to dict includes versioning info."""
        base = ExecutionContext(execution_id="exec_123", trace_id="trace_456")
        ctx = VersionedExecutionContext(
            base_context=base,
            envelope_version=2,
            namespace="system"
        )
        
        result = ctx.to_dict()
        
        assert result["execution_id"] == "exec_123"
        assert result["envelope_version"] == 2
        assert result["namespace"] == "system"


# ============================================================================
# TEST: VERSION-AWARE SCENA → IR LOWERING
# ============================================================================

class TestScenaToIRLowering:
    """Test version-aware Scena → IR lowering."""

    def test_lower_scena_to_ir_v1(self):
        """Lower Scena to IR using v1."""
        scena = {"type": "scena", "nodes": []}
        
        ir = lower_scena_to_ir(scena, version=1)
        
        assert ir["version"] == 1
        assert ir["type"] == "ir"

    def test_lower_scena_to_ir_v2(self):
        """Lower Scena to IR using v2."""
        scena = {"type": "scena", "nodes": []}
        
        ir = lower_scena_to_ir(scena, version=2)
        
        assert ir["version"] == 2
        assert ir["type"] == "ir"
        assert "optimizations" in ir

    def test_lower_scena_to_ir_invalid_version(self):
        """Invalid version falls back to v1."""
        scena = {"type": "scena"}
        
        ir = lower_scena_to_ir(scena, version=99)
        
        assert ir["version"] == 1  # Fallback

    def test_lower_scena_v1_directly(self):
        """Call v1 lowering directly."""
        scena = {"type": "scena"}
        
        ir = _lower_scena_v1(scena)
        
        assert ir["version"] == 1

    def test_lower_scena_v2_directly(self):
        """Call v2 lowering directly."""
        scena = {"type": "scena"}
        
        ir = _lower_scena_v2(scena)
        
        assert ir["version"] == 2
        assert ir["optimizations"] == ["version_aware_caching", "incremental_replay"]


# ============================================================================
# TEST: VERSION-AWARE IR → EFFECTIVEIR LOWERING
# ============================================================================

class TestIRToEffectiveIRLowering:
    """Test version-aware IR → EffectiveIR lowering."""

    def test_lower_ir_to_effective_v1(self):
        """Lower IR to EffectiveIR using v1."""
        ir = {"type": "ir"}
        
        effective = lower_ir_to_effective_ir(ir, version=1)
        
        assert effective["version"] == 1
        assert effective["type"] == "effective_ir"

    def test_lower_ir_to_effective_v2(self):
        """Lower IR to EffectiveIR using v2."""
        ir = {"type": "ir"}
        
        effective = lower_ir_to_effective_ir(ir, version=2)
        
        assert effective["version"] == 2
        assert "version_info" in effective
        assert effective["version_info"]["envelope_version"] == 2

    def test_lower_ir_to_effective_invalid_version(self):
        """Invalid version falls back to v1."""
        ir = {"type": "ir"}
        
        effective = lower_ir_to_effective_ir(ir, version=-1)
        
        assert effective["version"] == 1  # Fallback

    def test_lower_ir_v1_directly(self):
        """Call v1 lowering directly."""
        ir = {"type": "ir"}
        
        effective = _lower_ir_to_effective_v1(ir)
        
        assert effective["version"] == 1

    def test_lower_ir_v2_directly(self):
        """Call v2 lowering directly."""
        ir = {"type": "ir"}
        
        effective = _lower_ir_to_effective_v2(ir)
        
        assert effective["version"] == 2
        assert effective["version_info"]["lowering_v2_features"] is True


# ============================================================================
# TEST: VERSION-AWARE ABYSS REFERENCE RESOLUTION
# ============================================================================

class TestAbyssRefResolution:
    """Test version-aware Abyss reference resolution."""

    def test_resolve_versioned_ref_explicit(self):
        """Resolve explicitly versioned reference."""
        ref = "abyss://user/datasets/dataset/data.csv@v2"
        
        resolved = resolve_abyss_ref_version(ref, "user", version=2)
        
        assert "@v2" in resolved
        assert "data.csv" in resolved

    def test_resolve_unversioned_ref_latest(self):
        """Resolve unversioned reference to latest."""
        ref = "abyss://user/datasets/dataset/data.csv"
        
        resolved = resolve_abyss_ref_version(ref, "user")
        
        # Should include version (defaults to v1 if not registered)
        assert "@v" in resolved

    def test_resolve_ref_with_namespace(self):
        """Resolve reference respects namespace."""
        ref = "abyss://user/data/dataset/file.csv@v1"
        
        resolved = resolve_abyss_ref_version(ref, "user", version=1)
        
        assert "user" in resolved


# ============================================================================
# TEST: ABYSS REFERENCE REWRITING IN CONTEXT
# ============================================================================

class TestAbyssRefRewriting:
    """Test Abyss reference rewriting in execution context."""

    def test_rewrite_refs_in_context(self):
        """Rewrite Abyss refs in context."""
        base = ExecutionContext()
        ctx = VersionedExecutionContext(base_context=base, envelope_version=2)
        
        rewrite_abyss_refs_in_context(ctx)
        
        assert ctx.base_context.metadata["abyss_refs_rewritten"] is True
        assert ctx.base_context.metadata["envelope_version"] == 2
        assert "rewritten_abyss_refs" in ctx.base_context.metadata

    def test_rewrite_refs_preserves_version(self):
        """Rewriting preserves version info."""
        base = ExecutionContext()
        ctx = VersionedExecutionContext(base_context=base, envelope_version=2)
        
        rewrite_abyss_refs_in_context(ctx)
        
        assert ctx.base_context.metadata["envelope_version"] == 2


# ============================================================================
# TEST: CREATE VERSIONED EXECUTION CONTEXT
# ============================================================================

class TestCreateVersionedContext:
    """Test factory function for versioned execution contexts."""

    def test_create_default_context(self):
        """Create context with defaults."""
        exec_id = str(uuid4())
        trace_id = str(uuid4())
        
        ctx = create_versioned_execution_context(exec_id, trace_id)
        
        assert ctx.base_context.execution_id == exec_id
        assert ctx.envelope_version == 1
        assert ctx.namespace.startswith("exec/")

    def test_create_custom_version(self):
        """Create context with custom version."""
        exec_id = str(uuid4())
        trace_id = str(uuid4())
        
        ctx = create_versioned_execution_context(
            exec_id, trace_id, envelope_version=2
        )
        
        assert ctx.envelope_version == 2

    def test_create_custom_namespace(self):
        """Create context with custom namespace."""
        exec_id = str(uuid4())
        trace_id = str(uuid4())
        
        ctx = create_versioned_execution_context(
            exec_id, trace_id, namespace="team-ml"
        )
        
        assert ctx.namespace == "team-ml"


# ============================================================================
# TEST: VERSION NEGOTIATION
# ============================================================================

class TestExecutionVersionNegotiation:
    """Test version negotiation for execution."""

    def test_negotiate_both_v1(self):
        """Negotiate when both support v1."""
        version = negotiate_execution_version(
            producer_version=1,
            consumer_version=1,
        )
        
        assert version == 1

    def test_negotiate_both_v2(self):
        """Negotiate when both support v2."""
        version = negotiate_execution_version(
            producer_version=2,
            consumer_version=2,
        )
        
        assert version == 2

    def test_negotiate_mixed_v2_v1(self):
        """Negotiate when producer v2, consumer v1."""
        version = negotiate_execution_version(
            producer_version=2,
            consumer_version=1,
        )
        
        # Should choose v1 for compatibility
        assert version == 1

    def test_negotiate_producer_only(self):
        """Negotiate with only producer version."""
        version = negotiate_execution_version(producer_version=2)
        
        assert version == 2

    def test_negotiate_consumer_only(self):
        """Negotiate with only consumer version."""
        version = negotiate_execution_version(consumer_version=2)
        
        assert version == 2

    def test_negotiate_deterministic(self):
        """Version negotiation is deterministic."""
        results = []
        for _ in range(5):
            v = negotiate_execution_version(
                producer_version=2,
                consumer_version=1,
            )
            results.append(v)
        
        # All results should be identical
        assert len(set(results)) == 1
        assert results[0] == 1


# ============================================================================
# TEST: BACKWARD COMPATIBILITY
# ============================================================================

class TestBackwardCompatibility:
    """Test backward compatibility with v1."""

    def test_v1_default_everywhere(self):
        """v1 is default everywhere."""
        base = ExecutionContext()
        ctx = VersionedExecutionContext(base_context=base)
        
        assert ctx.envelope_version == 1

    def test_v1_scena_lowering(self):
        """v1 Scena lowering unchanged."""
        scena = {"type": "scena"}
        ir = lower_scena_to_ir(scena, version=1)
        
        assert ir["version"] == 1

    def test_v1_ir_lowering(self):
        """v1 IR lowering unchanged."""
        ir = {"type": "ir"}
        effective = lower_ir_to_effective_ir(ir, version=1)
        
        assert effective["version"] == 1

    def test_unversioned_defaults_to_v1(self):
        """Unspecified version defaults to v1."""
        scena = {}
        ir = lower_scena_to_ir(scena)  # No version specified
        
        assert ir["version"] == 1


# ============================================================================
# TEST: INTEGRATION
# ============================================================================

class TestPhase8BRuntimeIntegration:
    """Integration tests for Phase 8B runtime versioning."""

    def test_full_workflow_v1(self):
        """Full workflow with v1."""
        # Create context
        ctx = create_versioned_execution_context("exec_123", "trace_456", envelope_version=1)
        assert ctx.envelope_version == 1
        
        # Lower Scena → IR → EffectiveIR
        scena = {"type": "scena", "nodes": []}
        ir = lower_scena_to_ir(scena, ctx.envelope_version)
        assert ir["version"] == 1
        
        effective = lower_ir_to_effective_ir(ir, ctx.envelope_version)
        assert effective["version"] == 1
        
        # Rewrite Abyss refs
        rewrite_abyss_refs_in_context(ctx)
        assert ctx.base_context.metadata["envelope_version"] == 1

    def test_full_workflow_v2(self):
        """Full workflow with v2."""
        # Create context
        ctx = create_versioned_execution_context("exec_123", "trace_456", envelope_version=2)
        assert ctx.envelope_version == 2
        
        # Lower Scena → IR → EffectiveIR
        scena = {"type": "scena", "nodes": []}
        ir = lower_scena_to_ir(scena, ctx.envelope_version)
        assert ir["version"] == 2
        assert "optimizations" in ir
        
        effective = lower_ir_to_effective_ir(ir, ctx.envelope_version)
        assert effective["version"] == 2
        
        # Rewrite Abyss refs
        rewrite_abyss_refs_in_context(ctx)
        assert ctx.base_context.metadata["envelope_version"] == 2

    def test_version_propagation(self):
        """Version propagates through lowering chain."""
        version = 2
        
        scena = {"type": "scena"}
        ir = lower_scena_to_ir(scena, version)
        effective = lower_ir_to_effective_ir(ir, version)
        
        assert ir["version"] == version
        assert effective["version"] == version


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
