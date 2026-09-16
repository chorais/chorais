"""
Unit tests for distributed routing models (CEIT-2.7.1)

Tests:
- RouteNode properties and scoring
- RouteEdge constraints
- RouteGraph integrity and lookups
- RoutePlan serialization and expiry
- Deterministic ordering
"""

import pytest
from datetime import datetime, timedelta
from chorais.runtime.distributed_routing import (
    RouteNode, RouteEdge, RouteGraph, RoutePlan, RoutePlanStep,
    NodeType, EdgeType, RouteDecisionReason, RoutingStatus,
    sort_nodes, sort_edges, sort_roles,
)


class TestRouteNode:
    """Test RouteNode model"""

    def test_route_node_creation(self):
        """Test RouteNode initialization"""
        node = RouteNode(
            node_id="node_1",
            node_type=NodeType.EXECUTOR,
            hostname="localhost",
            port=9000,
            region="us-east-1",
            zone="us-east-1a",
            latency_ms=10.5,
            reliability_score=0.95,
            trust_rank=0.88,
            posture_score=0.92,
            capability_match_score=0.85,
            governance_compliance_score=0.90,
        )

        assert node.node_id == "node_1"
        assert node.latency_ms == 10.5
        assert node.reliability_score == 0.95

    def test_route_node_frozen(self):
        """Test RouteNode is immutable"""
        node = RouteNode(
            node_id="node_1",
            node_type=NodeType.COORDINATOR,
            hostname="localhost",
            port=9000,
            region="us-east-1",
            zone="us-east-1a",
            latency_ms=10.0,
            reliability_score=1.0,
            trust_rank=1.0,
            posture_score=1.0,
            capability_match_score=1.0,
            governance_compliance_score=1.0,
        )

        with pytest.raises(AttributeError):
            node.latency_ms = 20.0

    def test_route_node_composite_score(self):
        """Test composite routing score calculation"""
        node = RouteNode(
            node_id="node_1",
            node_type=NodeType.EXECUTOR,
            hostname="localhost",
            port=9000,
            region="us-east-1",
            zone="us-east-1a",
            latency_ms=10.0,
            reliability_score=1.0,
            trust_rank=1.0,
            posture_score=1.0,
            capability_match_score=1.0,
            governance_compliance_score=1.0,
        )

        # Perfect scores should give perfect composite
        assert node.composite_score == 1.0

    def test_route_node_composite_score_weighted(self):
        """Test composite score weights (capability 30%, trust 25%, governance 20%, posture 15%, reliability 10%)"""
        node = RouteNode(
            node_id="node_1",
            node_type=NodeType.EXECUTOR,
            hostname="localhost",
            port=9000,
            region="us-east-1",
            zone="us-east-1a",
            latency_ms=10.0,
            reliability_score=0.0,  # 10% weight
            trust_rank=0.0,  # 25% weight
            posture_score=0.0,  # 15% weight
            capability_match_score=1.0,  # 30% weight
            governance_compliance_score=0.0,  # 20% weight
        )

        # Should be 0.3 (30% capability match at 100%)
        assert node.composite_score == pytest.approx(0.3)

    def test_route_node_score_validation(self):
        """Test score validation (0-1.0 range)"""
        with pytest.raises(ValueError):
            RouteNode(
                node_id="node_1",
                node_type=NodeType.EXECUTOR,
                hostname="localhost",
                port=9000,
                region="us-east-1",
                zone="us-east-1a",
                latency_ms=10.0,
                reliability_score=1.5,  # Invalid: > 1.0
                trust_rank=0.5,
                posture_score=0.5,
                capability_match_score=0.5,
                governance_compliance_score=0.5,
            )

    def test_route_node_json_serialization(self):
        """Test JSON serialization"""
        node = RouteNode(
            node_id="node_1",
            node_type=NodeType.EXECUTOR,
            hostname="localhost",
            port=9000,
            region="us-east-1",
            zone="us-east-1a",
            latency_ms=10.0,
            reliability_score=0.95,
            trust_rank=0.88,
            posture_score=0.92,
            capability_match_score=0.85,
            governance_compliance_score=0.90,
        )

        json_str = node.to_json()
        assert isinstance(json_str, str)
        assert "node_1" in json_str

    def test_route_node_integrity_hash(self):
        """Test SHA-256 integrity hash"""
        node = RouteNode(
            node_id="node_1",
            node_type=NodeType.EXECUTOR,
            hostname="localhost",
            port=9000,
            region="us-east-1",
            zone="us-east-1a",
            latency_ms=10.0,
            reliability_score=0.95,
            trust_rank=0.88,
            posture_score=0.92,
            capability_match_score=0.85,
            governance_compliance_score=0.90,
        )

        hash_val = node.get_integrity_hash()
        assert len(hash_val) == 64  # SHA-256 is 64 hex chars
        assert all(c in '0123456789abcdef' for c in hash_val)

    def test_route_node_deterministic_hash(self):
        """Test that same nodes produce same hash"""
        node1 = RouteNode(
            node_id="node_1",
            node_type=NodeType.EXECUTOR,
            hostname="localhost",
            port=9000,
            region="us-east-1",
            zone="us-east-1a",
            latency_ms=10.0,
            reliability_score=0.95,
            trust_rank=0.88,
            posture_score=0.92,
            capability_match_score=0.85,
            governance_compliance_score=0.90,
        )

        node2 = RouteNode(
            node_id="node_1",
            node_type=NodeType.EXECUTOR,
            hostname="localhost",
            port=9000,
            region="us-east-1",
            zone="us-east-1a",
            latency_ms=10.0,
            reliability_score=0.95,
            trust_rank=0.88,
            posture_score=0.92,
            capability_match_score=0.85,
            governance_compliance_score=0.90,
        )

        assert node1.get_integrity_hash() == node2.get_integrity_hash()


class TestRouteEdge:
    """Test RouteEdge model"""

    def test_route_edge_creation(self):
        """Test RouteEdge initialization"""
        edge = RouteEdge(
            source_id="node_1",
            destination_id="node_2",
            edge_type=EdgeType.PRIMARY,
            latency_ms=5.0,
            throughput_mbps=1000.0,
            reliability_score=0.98,
            decision_reason=RouteDecisionReason.CAPABILITY_MATCH,
            decision_score=0.92,
        )

        assert edge.source_id == "node_1"
        assert edge.destination_id == "node_2"

    def test_route_edge_frozen(self):
        """Test RouteEdge is immutable"""
        edge = RouteEdge(
            source_id="node_1",
            destination_id="node_2",
            edge_type=EdgeType.PRIMARY,
            latency_ms=5.0,
            throughput_mbps=1000.0,
            reliability_score=0.98,
            decision_reason=RouteDecisionReason.CAPABILITY_MATCH,
            decision_score=0.92,
        )

        with pytest.raises(AttributeError):
            edge.latency_ms = 10.0

    def test_route_edge_fallback(self):
        """Test fallback edge"""
        edge = RouteEdge(
            source_id="node_1",
            destination_id="node_3",
            edge_type=EdgeType.FALLBACK,
            latency_ms=50.0,
            throughput_mbps=100.0,
            reliability_score=0.50,
            decision_reason=RouteDecisionReason.FALLBACK_REQUIRED,
            decision_score=0.50,
            is_fallback=True,
            fallback_reason="Primary path failed",
        )

        assert edge.is_fallback == True
        assert edge.fallback_reason == "Primary path failed"

    def test_route_edge_integrity_hash(self):
        """Test SHA-256 hash"""
        edge = RouteEdge(
            source_id="node_1",
            destination_id="node_2",
            edge_type=EdgeType.PRIMARY,
            latency_ms=5.0,
            throughput_mbps=1000.0,
            reliability_score=0.98,
            decision_reason=RouteDecisionReason.CAPABILITY_MATCH,
            decision_score=0.92,
        )

        hash_val = edge.get_integrity_hash()
        assert len(hash_val) == 64


class TestRoutePlan:
    """Test RoutePlan model"""

    def test_route_plan_creation(self):
        """Test RoutePlan initialization"""
        plan = RoutePlan(
            plan_id="plan_1",
            request_id="req_1",
            user_id="user_1",
            user_roles=("operator",),
            capability_requirement="query_execution",
        )

        assert plan.plan_id == "plan_1"
        assert plan.user_id == "user_1"

    def test_route_plan_frozen(self):
        """Test RoutePlan is immutable"""
        plan = RoutePlan(
            plan_id="plan_1",
            request_id="req_1",
            user_id="user_1",
        )

        with pytest.raises(AttributeError):
            plan.user_id = "user_2"

    def test_route_plan_expiry(self):
        """Test plan expiration"""
        now = datetime.utcnow()
        plan_expired = RoutePlan(
            plan_id="plan_expired",
            expires_at=(now - timedelta(hours=1)).isoformat(),
        )
        
        plan_valid = RoutePlan(
            plan_id="plan_valid",
            expires_at=(now + timedelta(hours=1)).isoformat(),
        )

        assert plan_expired.is_expired() == True
        assert plan_valid.is_expired() == False

    def test_route_plan_path_length(self):
        """Test path length methods"""
        step1 = RoutePlanStep(step_id=0, source_node_id="node_1", destination_node_id="node_2", edge_type=EdgeType.PRIMARY, routing_reasons=(), decision_score=0.9)
        step2 = RoutePlanStep(step_id=1, source_node_id="node_2", destination_node_id="node_3", edge_type=EdgeType.PRIMARY, routing_reasons=(), decision_score=0.85)
        
        plan = RoutePlan(
            plan_id="plan_1",
            primary_steps=(step1, step2),
        )

        assert plan.get_primary_path_length() == 2

    def test_route_plan_fallback(self):
        """Test fallback plan"""
        primary_step = RoutePlanStep(step_id=0, source_node_id="node_1", destination_node_id="node_2", edge_type=EdgeType.PRIMARY, routing_reasons=(), decision_score=0.9)
        fallback_step = RoutePlanStep(step_id=1, source_node_id="node_1", destination_node_id="node_3", edge_type=EdgeType.FALLBACK, routing_reasons=(), decision_score=0.5)
        
        plan = RoutePlan(
            plan_id="plan_1",
            primary_steps=(primary_step,),
            fallback_steps=(fallback_step,),
        )

        assert plan.has_fallback() == True
        assert plan.get_fallback_path_length() == 1

    def test_route_plan_integrity_hash(self):
        """Test SHA-256 hash"""
        plan = RoutePlan(
            plan_id="plan_1",
            request_id="req_1",
            user_id="user_1",
        )

        hash_val = plan.get_integrity_hash()
        assert len(hash_val) == 64


class TestRoutingHelpers:
    """Test helper functions"""

    def test_sort_nodes_deterministic(self):
        """Test deterministic node sorting"""
        node_a = RouteNode(node_id="z_node", node_type=NodeType.EXECUTOR, hostname="localhost", port=9000, region="us-east-1", zone="a", latency_ms=10, reliability_score=0.9, trust_rank=0.8, posture_score=0.85, capability_match_score=0.9, governance_compliance_score=0.9)
        node_b = RouteNode(node_id="a_node", node_type=NodeType.EXECUTOR, hostname="localhost", port=9001, region="us-east-1", zone="b", latency_ms=10, reliability_score=0.9, trust_rank=0.8, posture_score=0.85, capability_match_score=0.9, governance_compliance_score=0.9)
        node_c = RouteNode(node_id="m_node", node_type=NodeType.EXECUTOR, hostname="localhost", port=9002, region="us-east-1", zone="c", latency_ms=10, reliability_score=0.9, trust_rank=0.8, posture_score=0.85, capability_match_score=0.9, governance_compliance_score=0.9)

        unsorted = [node_a, node_c, node_b]
        sorted_nodes = sort_nodes(unsorted)

        assert sorted_nodes[0].node_id == "a_node"
        assert sorted_nodes[1].node_id == "m_node"
        assert sorted_nodes[2].node_id == "z_node"

    def test_sort_roles_deterministic(self):
        """Test deterministic role sorting"""
        roles = ["viewer", "admin", "operator"]
        sorted_roles = sort_roles(roles)

        assert sorted_roles == ("admin", "operator", "viewer")
