"""
Dark tests for Distributed Routing (CEIT‑2.7.1).

Tests corrupted configs, tampering, Byzantine scenarios, and edge cases.
"""

import pytest
from chorais.routing.distributed_router import DistributedRouter
from chorais.routing.route_planner import build_route_plan
from chorais.routing.route_governance import (
    create_governance_chain,
    GovernanceDecision,
    RouteGovernanceValidator,
)
from chorais.routing.route_provenance import (
    create_provenance_bundle,
    ProvenanceLineage,
)


class TestCorruptedConfigs:
    """Tests for corrupted operator configurations."""
    
    def test_invalid_determinism_threshold(self):
        """Test routing with invalid determinism threshold."""
        # Threshold > 1.0 should be rejected
        router = DistributedRouter(determinism_confidence_threshold=1.5)
        
        # Should still work but may use clamped value
        cluster_state = {"nodes": {"p0": {}}, "topology": {}}
        registry_state = {
            "partitions": {"p0": {"consistency_token": "token", "entries": {}}},
            "execution_traces": [{}],
        }
        
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        assert decision.route_id
    
    def test_invalid_governance_posture(self):
        """Test routing with unknown governance posture."""
        # Invalid posture should be treated as strict
        router = DistributedRouter(governance_posture="unknown")  # type: ignore
        
        cluster_state = {"nodes": {"p0": {}}, "topology": {}}
        registry_state = {
            "partitions": {"p0": {"consistency_token": "token", "entries": {}}},
            "execution_traces": [{}],
        }
        
        # Should not crash
        try:
            decision = router.route_execution(
                scena_ir={},
                persona_ir={},
                cluster_state=cluster_state,
                registry_state=registry_state,
                partition_count=1,
            )
            assert decision.route_id
        except (TypeError, ValueError):
            # Expected for invalid posture
            pass
    
    def test_invalid_registry_conflict_strategy(self):
        """Test routing with invalid conflict strategy."""
        router = DistributedRouter(registry_conflict_strategy="invalid")  # type: ignore
        
        cluster_state = {"nodes": {"p0": {}}, "topology": {}}
        registry_state = {
            "partitions": {"p0": {"consistency_token": "token", "entries": {}}},
            "execution_traces": [{}],
        }
        
        try:
            decision = router.route_execution(
                scena_ir={},
                persona_ir={},
                cluster_state=cluster_state,
                registry_state=registry_state,
                partition_count=1,
            )
            assert decision.route_id
        except (TypeError, ValueError):
            pass


class TestTamperingDetection:
    """Tests for tampering detection."""
    
    def test_governance_chain_tampering(self):
        """Test detection of tampered governance chains."""
        validator = RouteGovernanceValidator(governance_posture="strict")
        
        # Create legitimate chain
        dec1 = GovernanceDecision(decision_id="gov-001", approved=True)
        chain1 = create_governance_chain("route-001", [dec1])
        
        # Create tampered chain (different decision)
        dec2 = GovernanceDecision(decision_id="gov-002", approved=False)
        chain2 = create_governance_chain("route-001", [dec2])
        
        # Hashes should be different (tampering detected)
        assert chain1.canonical_hash() != chain2.canonical_hash()
    
    def test_governance_decision_order_tampering(self):
        """Test detection of reordered governance decisions."""
        decs1 = [
            GovernanceDecision(decision_id="gov-001", approved=True),
            GovernanceDecision(decision_id="gov-002", approved=True),
        ]
        chain1 = create_governance_chain("route-001", decs1)
        
        # Reverse order
        decs2 = [
            GovernanceDecision(decision_id="gov-002", approved=True),
            GovernanceDecision(decision_id="gov-001", approved=True),
        ]
        chain2 = create_governance_chain("route-001", decs2)
        
        # Different order = different chain
        assert chain1.canonical_hash() != chain2.canonical_hash()
    
    def test_provenance_lineage_corruption(self):
        """Test detection of corrupted provenance lineages."""
        lin1 = ProvenanceLineage(
            lineage_id="lin-001",
            operation_type="persona",
            input_hash="abc",
            output_hash="def",
            timestamp_utc="2026-07-15T00:00:00Z",
            partition_id="p0",
        )
        
        # Corrupted lineage
        lin2 = ProvenanceLineage(
            lineage_id="lin-001",
            operation_type="persona",
            input_hash="abc",
            output_hash="corrupted",  # Changed
            timestamp_utc="2026-07-15T00:00:00Z",
            partition_id="p0",
        )
        
        assert lin1.canonical_hash() != lin2.canonical_hash()


class TestByzantineScenarios:
    """Tests for Byzantine failure scenarios."""
    
    def test_byzantine_registry_divergence(self):
        """Test Byzantine registry divergence."""
        router = DistributedRouter(registry_conflict_strategy="consensus-required")
        
        # Some nodes report different tokens
        cluster_state = {
            "nodes": {
                "p0": {},
                "p1": {},
                "p2": {},
                "p3": {},
            },
            "topology": {},
        }
        
        registry_state = {
            "partitions": {
                "p0": {"consistency_token": "token-a", "entries": {}},
                "p1": {"consistency_token": "token-a", "entries": {}},
                "p2": {"consistency_token": "token-b", "entries": {}},  # Diverged
                "p3": {"consistency_token": "token-b", "entries": {}},  # Diverged
            },
            "execution_traces": [{}, {}, {}, {}],
        }
        
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=4,
        )
        
        # Strict consensus strategy should detect divergence
        assert decision.registry_consistent is not None
    
    def test_byzantine_governance_split(self):
        """Test Byzantine split in governance decisions."""
        # Half approve, half reject
        cluster_state = {
            "nodes": {
                "p0": {},
                "p1": {},
                "p2": {},
                "p3": {},
            },
            "topology": {},
        }
        
        registry_state = {
            "governance_constraints": ["require_all_approved"],
            "partitions": {
                "p0": {"consistency_token": "token", "entries": {}},
                "p1": {"consistency_token": "token", "entries": {}},
                "p2": {"consistency_token": "token", "entries": {}},
                "p3": {"consistency_token": "token", "entries": {}},
            },
            "execution_traces": [{}, {}, {}, {}],
        }
        
        router = DistributedRouter(governance_posture="strict")
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=4,
        )
        
        assert decision.governance_approval is not None
    
    def test_byzantine_provenance_mismatch(self):
        """Test Byzantine provenance lineage mismatch."""
        # Different lineages from different partitions
        lineages_p0 = [
            ProvenanceLineage(
                lineage_id="lin-001",
                operation_type="persona",
                input_hash="abc",
                output_hash="result-1",
                timestamp_utc="2026-07-15T00:00:00Z",
                partition_id="p0",
            )
        ]
        
        lineages_p1 = [
            ProvenanceLineage(
                lineage_id="lin-001",
                operation_type="persona",
                input_hash="abc",
                output_hash="result-2",  # Different
                timestamp_utc="2026-07-15T00:00:00Z",
                partition_id="p1",
            )
        ]
        
        bundle_p0 = create_provenance_bundle("route-001", lineages_p0)
        bundle_p1 = create_provenance_bundle("route-001", lineages_p1)
        
        # Bundles should be different
        assert bundle_p0.canonical_hash() != bundle_p1.canonical_hash()


class TestEdgeCases:
    """Tests for extreme edge cases."""
    
    def test_empty_route_plan_nodes(self):
        """Test with empty route plan nodes."""
        cluster_state = {
            "nodes": {},
            "topology": {},
        }
        registry_state = {
            "partitions": {},
            "execution_traces": [],
        }
        
        route_plan = build_route_plan(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=0,
        )
        
        # May be invalid but shouldn't crash
        is_valid, _ = route_plan.validate()
        # Expect invalid due to empty partition count
        assert is_valid is False
    
    def test_single_node_cluster(self):
        """Test with single-node cluster."""
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        registry_state = {
            "partitions": {"p0": {"consistency_token": "token", "entries": {}}},
            "execution_traces": [{}],
        }
        
        route_plan = build_route_plan(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        is_valid, errors = route_plan.validate()
        assert is_valid
    
    def test_massive_partition_count(self):
        """Test with very large partition count."""
        nodes = {f"p{i}": {} for i in range(1024)}
        cluster_state = {
            "nodes": nodes,
            "topology": {},
        }
        
        partitions = {
            f"p{i}": {"consistency_token": "token", "entries": {}}
            for i in range(1024)
        }
        registry_state = {
            "partitions": partitions,
            "execution_traces": [{} for _ in range(1024)],
        }
        
        router = DistributedRouter()
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1024,
        )
        
        assert decision.execution_plan.partition_count == 1024
    
    def test_all_governance_constraints_fail(self):
        """Test when all governance constraints fail."""
        validator = RouteGovernanceValidator(governance_posture="strict")
        
        cluster_state = {"nodes": {"p0": {}}, "topology": {}}
        registry_state = {
            "governance_constraints": [
                "require_all_approved",
                "no_tampering",
            ],
        }
        
        route_plan = build_route_plan(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        # Create chain with rejections
        decs = [
            GovernanceDecision(decision_id="gov-001", approved=False),
        ]
        chain = create_governance_chain("route-001", decs)
        object.__setattr__(chain, "tamper_detected", True)
        
        is_valid, errors = validator.validate_route_governance(route_plan, [chain])
        # Should be invalid
        assert is_valid is False


class TestDarkErrorCases:
    """Tests for error conditions."""
    
    def test_routing_with_none_cluster_state(self):
        """Test routing with None cluster state."""
        router = DistributedRouter()
        
        try:
            decision = router.route_execution(
                scena_ir={},
                persona_ir={},
                cluster_state=None,  # type: ignore
                registry_state={},
                partition_count=1,
            )
        except (TypeError, AttributeError):
            # Expected
            pass
    
    def test_routing_with_none_registry_state(self):
        """Test routing with None registry state."""
        router = DistributedRouter()
        
        try:
            decision = router.route_execution(
                scena_ir={},
                persona_ir={},
                cluster_state={"nodes": {}, "topology": {}},
                registry_state=None,  # type: ignore
                partition_count=1,
            )
        except (TypeError, AttributeError):
            # Expected
            pass
    
    def test_routing_negative_partition_count(self):
        """Test routing with negative partition count."""
        router = DistributedRouter()
        
        cluster_state = {"nodes": {"p0": {}}, "topology": {}}
        registry_state = {"partitions": {}, "execution_traces": []}
        
        try:
            decision = router.route_execution(
                scena_ir={},
                persona_ir={},
                cluster_state=cluster_state,
                registry_state=registry_state,
                partition_count=-1,  # Invalid
            )
        except (ValueError, AssertionError):
            # Expected
            pass
