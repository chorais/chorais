"""
Unit tests for Distributed Router (CEIT‑2.7.1).

Tests the master router orchestration logic.
"""

import pytest
from chorais.routing.distributed_router import DistributedRouter, RoutingDecision
from chorais.routing.route_planner import RoutePlan, RouteNode


class TestDistributedRouter:
    """Tests for DistributedRouter."""
    
    def test_router_creation_strict(self):
        """Test creating a strict router."""
        router = DistributedRouter(governance_posture="strict")
        assert router.governance_posture == "strict"
    
    def test_router_creation_permissive(self):
        """Test creating a permissive router."""
        router = DistributedRouter(governance_posture="permissive")
        assert router.governance_posture == "permissive"
    
    def test_router_creation_custom_thresholds(self):
        """Test creating router with custom thresholds."""
        router = DistributedRouter(
            governance_posture="strict",
            registry_conflict_strategy="first-write-wins",
            provenance_strictness="moderate",
            determinism_confidence_threshold=0.90,
        )
        
        assert router.registry_conflict_strategy == "first-write-wins"
        assert router.provenance_strictness == "moderate"
        assert router.determinism_confidence_threshold == 0.90
    
    def test_route_execution_basic(self):
        """Test basic routing execution."""
        router = DistributedRouter()
        
        cluster_state = {
            "nodes": {
                "p0": {"capabilities": ["read", "write"]},
            },
            "topology": {"type": "flat"},
        }
        
        registry_state = {
            "partitions": {
                "p0": {"consistency_token": "token-123", "entries": {}},
            },
            "execution_traces": [{"operations": []}],
        }
        
        decision = router.route_execution(
            scena_ir={"type": "linear"},
            persona_ir={"type": "default"},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        assert decision.route_id
        assert isinstance(decision.route_score, float)
    
    def test_route_execution_multi_partition(self):
        """Test routing with multiple partitions."""
        router = DistributedRouter()
        
        cluster_state = {
            "nodes": {
                "p0": {"capabilities": []},
                "p1": {"capabilities": []},
                "p2": {"capabilities": []},
            },
            "topology": {"type": "flat"},
        }
        
        registry_state = {
            "partitions": {
                "p0": {"consistency_token": "token-123", "entries": {}},
                "p1": {"consistency_token": "token-123", "entries": {}},
                "p2": {"consistency_token": "token-123", "entries": {}},
            },
            "execution_traces": [{}, {}, {}],
        }
        
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=3,
        )
        
        assert decision.execution_plan.partition_count == 3
    
    def test_routing_decision_properties(self):
        """Test routing decision properties."""
        router = DistributedRouter()
        
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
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
        
        # Decision should have required fields
        assert decision.route_id
        assert hasattr(decision, "execution_plan")
        assert hasattr(decision, "route_score")
        assert hasattr(decision, "governance_approval")
        assert hasattr(decision, "registry_consistent")
        assert hasattr(decision, "provenance_sealed")
        assert hasattr(decision, "envelope_hash")
    
    def test_routing_with_governance_constraints(self):
        """Test routing with governance constraints."""
        router = DistributedRouter(governance_posture="strict")
        
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        registry_state = {
            "governance_constraints": ["require_all_approved"],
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
    
    def test_routing_with_registry_constraints(self):
        """Test routing with registry constraints."""
        router = DistributedRouter()
        
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        registry_state = {
            "consistency_constraints": ["consistency_level:strong"],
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
        
        assert isinstance(decision.registry_consistent, bool)
    
    def test_routing_envelope_generation(self):
        """Test that routing generates envelope hash."""
        router = DistributedRouter()
        
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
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
        
        # Should have envelope hash
        assert decision.envelope_hash
        # Hash should be deterministic (hex string)
        assert len(decision.envelope_hash) == 64  # SHA256 hex


class TestRoutingDecision:
    """Tests for RoutingDecision."""
    
    def test_decision_creation(self):
        """Test creating a routing decision."""
        decision = RoutingDecision(
            route_id="route-001",
            route_score=0.95,
            governance_approval=True,
        )
        
        assert decision.route_id == "route-001"
        assert decision.route_score == 0.95
        assert decision.governance_approval is True
    
    def test_decision_immutable(self):
        """Test that decisions are immutable."""
        decision = RoutingDecision(route_id="route-001")
        with pytest.raises(Exception):
            decision.route_id = "route-002"
    
    def test_decision_canonical_hash(self):
        """Test deterministic hashing of decisions."""
        dec1 = RoutingDecision(
            route_id="route-001",
            route_score=0.95,
            governance_approval=True,
        )
        dec2 = RoutingDecision(
            route_id="route-001",
            route_score=0.95,
            governance_approval=True,
        )
        
        assert dec1.canonical_hash() == dec2.canonical_hash()


class TestRoutingEdgeCases:
    """Tests for edge cases in routing."""
    
    def test_routing_with_empty_cluster(self):
        """Test routing with no nodes in cluster."""
        router = DistributedRouter()
        
        cluster_state = {
            "nodes": {},
            "topology": {},
        }
        registry_state = {
            "partitions": {},
            "execution_traces": [],
        }
        
        # Should not crash
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        # May fail validation but shouldn't crash
        assert decision.route_id
    
    def test_routing_with_many_partitions(self):
        """Test routing with many partitions."""
        router = DistributedRouter()
        
        # Create 32 partitions
        nodes = {f"p{i}": {} for i in range(32)}
        cluster_state = {
            "nodes": nodes,
            "topology": {},
        }
        
        partitions = {
            f"p{i}": {"consistency_token": "token", "entries": {}}
            for i in range(32)
        }
        traces = [{} for _ in range(32)]
        
        registry_state = {
            "partitions": partitions,
            "execution_traces": traces,
        }
        
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=32,
        )
        
        assert decision.execution_plan.partition_count == 32
    
    def test_routing_strict_posture_enforcement(self):
        """Test strict posture enforcement."""
        router = DistributedRouter(governance_posture="strict")
        
        # Invalid registry state (diverged tokens)
        cluster_state = {
            "nodes": {
                "p0": {},
                "p1": {},
            },
            "topology": {},
        }
        
        registry_state = {
            "partitions": {
                "p0": {"consistency_token": "token-1", "entries": {}},
                "p1": {"consistency_token": "token-2", "entries": {}},  # Diverged
            },
            "execution_traces": [{}, {}],
        }
        
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=2,
        )
        
        # Strict mode may reject diverged state
        assert isinstance(decision.registry_consistent, bool)
    
    def test_routing_permissive_posture_enforcement(self):
        """Test permissive posture enforcement."""
        router = DistributedRouter(governance_posture="permissive")
        
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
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
        
        # Permissive should allow more
        assert decision.route_id


class TestRoutingDeterminism:
    """Tests for deterministic routing."""
    
    def test_same_input_same_decision(self):
        """Test that same inputs produce same decisions."""
        router = DistributedRouter()
        
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        registry_state = {
            "partitions": {"p0": {"consistency_token": "token", "entries": {}}},
            "execution_traces": [{}],
        }
        
        decision1 = router.route_execution(
            scena_ir={"type": "linear"},
            persona_ir={"type": "default"},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        decision2 = router.route_execution(
            scena_ir={"type": "linear"},
            persona_ir={"type": "default"},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        # Same decisions should produce same envelope hashes
        assert decision1.envelope_hash == decision2.envelope_hash
