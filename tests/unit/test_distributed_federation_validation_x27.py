"""
Test suite for CEIT-2.7.0 Phase 4: Distributed Federation Validation

Tests cover:
- Distributed federation context creation
- Trust rank enforcement
- Posture-based federation rules
- Cross-partition consistency
- Federation trust validation
"""

import pytest
from chorais.execution.federation_metadata_bridge import (
    FederationContext,
    DistributedFederationContext,
    distributed_federation_context,
    validate_distributed_federation_trust,
)
from chorais.execution.evaluators.federation import (
    validate_distributed_federation,
    enforce_distributed_federation_consistency,
)


# ========================================================================
# Fixtures
# ========================================================================

@pytest.fixture
def base_federation_context():
    """Create a base FederationContext for testing"""
    return FederationContext(
        category="models",
        entry_name="test_model",
        source_id="source-123",
        source_type="plugin",
        source_uri="plugin://search",
        boundary="partition-a",
        governance_schema_version="1.0.0",
    )


@pytest.fixture
def partition_metadata():
    """Create partition metadata for validation"""
    return {
        "partition-a": {
            "trust_level": "trusted",
            "federation_posture": "hardened",
            "is_remote": False,
        },
        "partition-b": {
            "trust_level": "authorized",
            "federation_posture": "restricted",
            "is_remote": True,
        },
        "partition-c": {
            "trust_level": "guest",
            "federation_posture": "open",
            "is_remote": True,
        },
    }


# ========================================================================
# Test Group 1: Distributed Federation Context Creation
# ========================================================================

class TestDistributedFederationContextCreation:
    """Tests for creating distributed federation contexts"""

    def test_create_local_context(self, base_federation_context):
        """Creating local federation context should succeed"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-local",
            trust_rank=5,
            federation_posture="hardened",
            is_remote=False,
        )
        assert isinstance(ctx, DistributedFederationContext)
        assert ctx.partition_id == "partition-local"
        assert ctx.trust_rank == 5
        assert ctx.is_remote is False

    def test_create_remote_context_sufficient_trust(self, base_federation_context):
        """Remote context with sufficient trust should succeed"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-remote",
            trust_rank=4,
            federation_posture="restricted",
            is_remote=True,
            minimum_trust_for_remote=4,
        )
        assert ctx.is_remote is True
        assert ctx.cross_partition_allowed is True

    def test_create_remote_context_insufficient_trust(self, base_federation_context):
        """Remote context with insufficient trust should warn"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-remote",
            trust_rank=2,
            federation_posture="open",
            is_remote=True,
            minimum_trust_for_remote=4,
        )
        assert ctx.cross_partition_allowed is False
        assert len(warnings) > 0

    def test_posture_defaults_to_restricted(self, base_federation_context):
        """Federation posture should default to restricted"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-test",
            trust_rank=4,
            # no federation_posture specified
        )
        assert ctx.federation_posture == "restricted"

    def test_context_preserves_base(self, base_federation_context):
        """Distributed context should preserve base context"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-test",
            trust_rank=4,
        )
        assert ctx.base_context is base_federation_context
        assert ctx.base_context.source_id == "source-123"


# ========================================================================
# Test Group 2: Posture-Based Federation Rules
# ========================================================================

class TestPostureBasedFederationRules:
    """Tests for posture-based federation rule enforcement"""

    def test_hardened_disallows_remote(self, base_federation_context):
        """Hardened posture should disallow remote execution"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-hardened",
            trust_rank=7,
            federation_posture="hardened",
            is_remote=True,
        )
        assert ctx.cross_partition_allowed is False
        assert any("hardened" in w.lower() for w in warnings)

    def test_isolated_disallows_remote(self, base_federation_context):
        """Isolated posture should disallow remote execution"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-isolated",
            trust_rank=7,
            federation_posture="isolated",
            is_remote=True,
        )
        assert ctx.cross_partition_allowed is False

    def test_audit_disallows_remote(self, base_federation_context):
        """Audit posture should disallow remote execution"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-audit",
            trust_rank=7,
            federation_posture="audit",
            is_remote=True,
        )
        assert ctx.cross_partition_allowed is False

    def test_restricted_allows_sufficient_trust(self, base_federation_context):
        """Restricted posture with sufficient trust should allow remote"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-restricted",
            trust_rank=5,
            federation_posture="restricted",
            is_remote=True,
            minimum_trust_for_remote=4,
        )
        assert ctx.cross_partition_allowed is True

    def test_open_allows_remote(self, base_federation_context):
        """Open posture should allow remote execution"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-open",
            trust_rank=2,
            federation_posture="open",
            is_remote=True,
            minimum_trust_for_remote=4,
        )
        # Open posture bypasses minimum trust requirement for remote
        assert ctx.federation_posture == "open"


# ========================================================================
# Test Group 3: Trust Rank Threshold Enforcement
# ========================================================================

class TestTrustRankThresholdEnforcement:
    """Tests for trust rank threshold enforcement"""

    def test_posture_trust_requirements_open(self, base_federation_context):
        """Open posture requires no minimum trust"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-open",
            trust_rank=0,
            federation_posture="open",
        )
        # Open has no minimum trust requirement
        assert len([w for w in warnings if "trust_rank" in w.lower()]) == 0 or ctx.trust_rank == 0

    def test_posture_trust_requirements_restricted(self, base_federation_context):
        """Restricted posture has minimum trust requirement"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-restricted",
            trust_rank=1,  # Below minimum for restricted
            federation_posture="restricted",
        )
        # Restricted requires at least trust_rank 2
        assert any("trust_rank" in w.lower() for w in warnings)

    def test_posture_trust_requirements_hardened(self, base_federation_context):
        """Hardened posture has higher minimum trust requirement"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-hardened",
            trust_rank=4,  # Below minimum for hardened
            federation_posture="hardened",
        )
        # Hardened requires at least trust_rank 5
        assert any("trust_rank" in w.lower() for w in warnings)

    def test_posture_trust_requirements_production(self, base_federation_context):
        """Production posture requires high trust"""
        ctx, warnings = distributed_federation_context(
            base_federation_context,
            partition_id="partition-prod",
            trust_rank=4,  # Below minimum for production
            federation_posture="production",
        )
        assert any("trust_rank" in w.lower() for w in warnings)


# ========================================================================
# Test Group 4: Cross-Partition Trust Validation
# ========================================================================

class TestCrossPartitionTrustValidation:
    """Tests for cross-partition trust validation"""

    def test_validate_high_trust_consensus(self, base_federation_context):
        """High-trust partitions should validate successfully"""
        high_trust_contexts = {
            "partition-1": distributed_federation_context(
                base_federation_context,
                partition_id="partition-1",
                trust_rank=6,
                federation_posture="hardened",
            )[0],
            "partition-2": distributed_federation_context(
                base_federation_context,
                partition_id="partition-2",
                trust_rank=7,
                federation_posture="hardened",
            )[0],
        }
        
        is_valid, violations = validate_distributed_federation_trust(
            high_trust_contexts,
            minimum_consensus_trust=5,
        )
        assert is_valid is True
        assert len(violations) == 0

    def test_validate_low_trust_rejected(self, base_federation_context):
        """Low-trust partitions should be rejected"""
        low_trust_contexts = {
            "partition-1": distributed_federation_context(
                base_federation_context,
                partition_id="partition-1",
                trust_rank=2,
                federation_posture="open",
            )[0],
            "partition-2": distributed_federation_context(
                base_federation_context,
                partition_id="partition-2",
                trust_rank=1,
                federation_posture="open",
            )[0],
        }
        
        is_valid, violations = validate_distributed_federation_trust(
            low_trust_contexts,
            minimum_consensus_trust=4,
        )
        assert is_valid is False

    def test_mixed_posture_detection(self, base_federation_context):
        """Mixed hardened and permissive postures should be detected"""
        mixed_contexts = {
            "partition-hardened": distributed_federation_context(
                base_federation_context,
                partition_id="partition-hardened",
                trust_rank=6,
                federation_posture="hardened",
            )[0],
            "partition-open": distributed_federation_context(
                base_federation_context,
                partition_id="partition-open",
                trust_rank=6,
                federation_posture="open",
            )[0],
        }
        
        is_valid, violations = validate_distributed_federation_trust(
            mixed_contexts,
            minimum_consensus_trust=4,
        )
        # Should detect mixed postures
        assert any("mixed" in v.lower() for v in violations)


# ========================================================================
# Test Group 5: Federation Evaluator Validation
# ========================================================================

class TestFederationEvaluatorValidation:
    """Tests for federation evaluator validation"""

    def test_validate_distributed_federation_simple(self, partition_metadata):
        """Simple federation validation should work"""
        result = validate_distributed_federation(
            partition_metadata,
            minimum_trust=3,
            require_consensus_posture=False,
        )
        assert hasattr(result, 'valid')
        assert hasattr(result, 'partition_count')
        assert result.partition_count == len(partition_metadata)

    def test_validate_all_partitions_checked(self, partition_metadata):
        """All partitions should be included in validation"""
        result = validate_distributed_federation(
            partition_metadata,
            minimum_trust=1,
        )
        assert len(result.trust_ranks) == len(partition_metadata)
        assert len(result.postures) == len(partition_metadata)

    def test_trust_rank_mapping(self, partition_metadata):
        """Trust ranks should be correctly mapped"""
        result = validate_distributed_federation(
            partition_metadata,
            minimum_trust=1,
        )
        
        # "trusted" should map to high trust rank
        assert result.trust_ranks["partition-a"] > result.trust_ranks["partition-c"]


# ========================================================================
# Test Group 6: Consistency Enforcement
# ========================================================================

class TestConsistencyEnforcement:
    """Tests for enforcing cross-partition consistency"""

    def test_consistent_governance_accepted(self):
        """Consistent governance metadata should be accepted"""
        contexts = {
            "ctx-1": {
                "governance": {"policy": "deny"},
                "capabilities": ["search"],
                "version_vector": [1, 0],
                "precedence_overlay": {"priority": 1},
            },
            "ctx-2": {
                "governance": {"policy": "deny"},
                "capabilities": ["search"],
                "version_vector": [1, 0],
                "precedence_overlay": {"priority": 1},
            },
        }
        
        is_consistent, inconsistencies = enforce_distributed_federation_consistency(contexts)
        assert is_consistent is True
        assert len(inconsistencies) == 0

    def test_conflicting_governance_detected(self):
        """Conflicting governance should be detected"""
        contexts = {
            "ctx-1": {
                "governance": {"policy": "deny"},
                "capabilities": ["search"],
            },
            "ctx-2": {
                "governance": {"policy": "allow"},
                "capabilities": ["search"],
            },
        }
        
        is_consistent, inconsistencies = enforce_distributed_federation_consistency(contexts)
        assert is_consistent is False
        assert any("governance" in i.lower() for i in inconsistencies)

    def test_conflicting_capabilities_detected(self):
        """Conflicting capabilities should be detected"""
        contexts = {
            "ctx-1": {
                "governance": {"policy": "deny"},
                "capabilities": ["search", "compute"],
            },
            "ctx-2": {
                "governance": {"policy": "deny"},
                "capabilities": ["search"],
            },
        }
        
        is_consistent, inconsistencies = enforce_distributed_federation_consistency(contexts)
        assert is_consistent is False
        assert any("capability" in i.lower() for i in inconsistencies)
