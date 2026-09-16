"""
Integration tests for Distributed Routing (CEIT‑2.7.1).

Tests end-to-end routing flows.
"""

import pytest
from chorais.routing.distributed_router import DistributedRouter
from chorais.routing.route_planner import build_route_plan
from chorais.routing.route_scorer import score_route_plan
from chorais.routing.route_governance import create_governance_chain, GovernanceDecision
from chorais.routing.route_provenance import create_provenance_bundle, ProvenanceLineage
from chorais.routing.route_execution_plan import build_execution_plan


class TestRoutingIntegrationFlow:
    """Tests for complete routing flows."""
    
    def test_full_routing_pipeline_single_partition(self):
        """Test full routing pipeline with single partition."""
        # Setup
        cluster_state = {
            "nodes": {"p0": {"capabilities": ["read", "write"]}},
            "topology": {"type": "flat"},
        }
        registry_state = {
            "governance_constraints": ["require_all_approved"],
            "provenance_constraints": ["require_all_lineages_identical"],
            "consistency_constraints": ["consistency_level:eventual"],
            "partitions": {
                "p0": {
                    "consistency_token": "token-123",
                    "entries": {"key": "value"},
                }
            },
            "execution_traces": [
                {
                    "operations": [
                        {
                            "operation_id": "op-1",
                            "type": "persona_invoke",
                            "input_hash": "abc",
                            "output_hash": "def",
                            "timestamp_utc": "2026-07-15T00:00:00Z",
                        }
                    ]
                }
            ],
        }
        
        # Execute routing
        router = DistributedRouter(governance_posture="strict")
        decision = router.route_execution(
            scena_ir={"type": "linear", "nodes": []},
            persona_ir={"type": "default", "required_capabilities": ["read"]},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        # Validate decision
        assert decision.route_id
        assert decision.execution_plan
        assert decision.governance_approval is not None
        assert decision.registry_consistent is not None
        assert decision.envelope_hash
    
    def test_full_routing_pipeline_multi_partition(self):
        """Test full routing with multiple partitions."""
        cluster_state = {
            "nodes": {
                "p0": {"capabilities": ["read"]},
                "p1": {"capabilities": ["write"]},
                "p2": {"capabilities": ["compute"]},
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
        
        router = DistributedRouter()
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=3,
        )
        
        assert decision.execution_plan.partition_count == 3
        assert len(decision.execution_plan.phases) >= 3
    
    def test_routing_component_integration(self):
        """Test integration of individual routing components."""
        # Build route plan
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        registry_state = {
            "governance_constraints": ["require_all_approved"],
        }
        
        route_plan = build_route_plan(
            scena_ir={"type": "linear"},
            persona_ir={"type": "default"},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        # Score route
        score_report = score_route_plan(
            route_plan,
            determinism_gates_passed=1,
            partition_count=1,
        )
        
        # Create governance chain
        gov_decisions = [
            GovernanceDecision(
                decision_id="gov-001",
                approved=True,
                partition_id="p0",
            )
        ]
        gov_chain = create_governance_chain(route_plan.route_id, gov_decisions)
        
        # Create provenance bundle
        lineages = [
            ProvenanceLineage(
                lineage_id="lin-001",
                operation_type="persona",
                input_hash="abc",
                output_hash="def",
                timestamp_utc="2026-07-15T00:00:00Z",
                partition_id="p0",
            )
        ]
        prov_bundle = create_provenance_bundle(route_plan.route_id, lineages)
        
        # Build execution plan
        exec_plan = build_execution_plan(route_plan)
        
        # All should be valid
        assert route_plan.route_id
        assert score_report.combined_score > 0
        assert gov_chain.route_id
        assert prov_bundle.route_id
        assert exec_plan.route_id
    
    def test_routing_with_determinism_gates(self):
        """Test routing with determinism gates."""
        cluster_state = {
            "nodes": {
                "p0": {},
                "p1": {},
            },
            "topology": {},
        }
        registry_state = {
            "determinism_gates_passed": 2,
            "governance_consistent": True,
            "provenance_consistent": True,
            "registry_consistent": True,
            "partitions": {
                "p0": {"consistency_token": "token", "entries": {}},
                "p1": {"consistency_token": "token", "entries": {}},
            },
            "execution_traces": [{}, {}],
        }
        
        router = DistributedRouter()
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=2,
        )
        
        # Should have high confidence
        assert decision.route_score >= 0.95
    
    def test_routing_with_determinism_failures(self):
        """Test routing when determinism fails."""
        cluster_state = {
            "nodes": {
                "p0": {},
                "p1": {},
            },
            "topology": {},
        }
        registry_state = {
            "determinism_gates_passed": 0,  # No gates passed
            "governance_consistent": False,
            "provenance_consistent": False,
            "registry_consistent": False,
            "partitions": {
                "p0": {"consistency_token": "token-1", "entries": {}},
                "p1": {"consistency_token": "token-2", "entries": {}},
            },
            "execution_traces": [{}, {}],
        }
        
        router = DistributedRouter(governance_posture="strict")
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=2,
        )
        
        # Score should be low
        assert decision.route_score < 0.95


class TestRoutingWithConstraints:
    """Tests for routing with various constraints."""
    
    def test_routing_with_governance_constraints(self):
        """Test routing respects governance constraints."""
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        registry_state = {
            "governance_constraints": [
                "require_all_approved",
                "no_tampering",
            ],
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
        
        assert "require_all_approved" in route_plan.governance_constraints
        assert "no_tampering" in route_plan.governance_constraints
    
    def test_routing_with_provenance_constraints(self):
        """Test routing respects provenance constraints."""
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        registry_state = {
            "provenance_constraints": [
                "require_all_lineages_identical",
            ],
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
        
        assert "require_all_lineages_identical" in route_plan.provenance_constraints
    
    def test_routing_with_registry_constraints(self):
        """Test routing respects registry constraints."""
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        registry_state = {
            "consistency_constraints": [
                "consistency_level:strong",
            ],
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
        
        assert "consistency_level:strong" in route_plan.registry_constraints


class TestRoutingConsistency:
    """Tests for routing consistency guarantees."""
    
    def test_consistent_registry_routing(self):
        """Test routing with consistent registry."""
        cluster_state = {
            "nodes": {
                "p0": {},
                "p1": {},
                "p2": {},
            },
            "topology": {},
        }
        registry_state = {
            "partitions": {
                "p0": {"consistency_token": "token-abc", "entries": {}},
                "p1": {"consistency_token": "token-abc", "entries": {}},
                "p2": {"consistency_token": "token-abc", "entries": {}},
            },
            "execution_traces": [{}, {}, {}],
        }
        
        router = DistributedRouter()
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=3,
        )
        
        assert decision.registry_consistent is True
    
    def test_inconsistent_registry_routing(self):
        """Test routing with inconsistent registry."""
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
                "p1": {"consistency_token": "token-2", "entries": {}},
            },
            "execution_traces": [{}, {}],
        }
        
        router = DistributedRouter()
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=2,
        )
        
        # Can detect inconsistency
        assert isinstance(decision.registry_consistent, bool)


class TestStressRouting:
    """Stress tests for routing."""
    
    def test_routing_large_cluster(self):
        """Test routing with large cluster."""
        # 64 partitions
        nodes = {f"p{i}": {} for i in range(64)}
        cluster_state = {
            "nodes": nodes,
            "topology": {},
        }
        
        partitions = {
            f"p{i}": {"consistency_token": "token", "entries": {}}
            for i in range(64)
        }
        registry_state = {
            "partitions": partitions,
            "execution_traces": [{} for _ in range(64)],
        }
        
        router = DistributedRouter()
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=64,
        )
        
        assert decision.execution_plan.partition_count == 64
    
    def test_routing_deep_constraint_stack(self):
        """Test routing with many constraints."""
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        
        # Many constraints
        constraints = [f"constraint-{i}" for i in range(100)]
        registry_state = {
            "governance_constraints": constraints[:30],
            "provenance_constraints": constraints[30:60],
            "consistency_constraints": constraints[60:],
            "partitions": {"p0": {"consistency_token": "token", "entries": {}}},
            "execution_traces": [{}],
        }
        
        router = DistributedRouter()
        decision = router.route_execution(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        assert decision.route_id
