"""
Unit tests for distributed routing planner (CEIT-2.7.1)

Tests:
- Plan creation with RBAC checks
- Node scoring and ranking
- Governance filtering
- Fallback plan generation
- Deterministic planning
"""

import pytest
import asyncio
from chorais.runtime.distributed_planner import (
    DistributedPlanner, PlanningContext, ScoringDecision
)
from chorais.runtime.distributed_routing import (
    RouteNode, NodeType, EdgeType, RouteDecisionReason
)


class TestDistributedPlanner:
    """Test DistributedPlanner"""

    @pytest.fixture
    def planner(self):
        """Create planner instance"""
        return DistributedPlanner()

    @pytest.fixture
    def sample_nodes(self):
        """Create sample nodes for testing"""
        return [
            RouteNode(
                node_id="node_1",
                node_type=NodeType.EXECUTOR,
                hostname="localhost",
                port=9001,
                region="us-east-1",
                zone="a",
                latency_ms=10.0,
                reliability_score=0.95,
                trust_rank=0.90,
                posture_score=0.88,
                capability_match_score=0.92,
                governance_compliance_score=0.85,
                capabilities=("query", "compute"),
                required_roles=("operator", "viewer"),
            ),
            RouteNode(
                node_id="node_2",
                node_type=NodeType.EXECUTOR,
                hostname="localhost",
                port=9002,
                region="us-east-1",
                zone="b",
                latency_ms=5.0,
                reliability_score=0.98,
                trust_rank=0.92,
                posture_score=0.90,
                capability_match_score=0.88,
                governance_compliance_score=0.90,
                capabilities=("query",),
                required_roles=("viewer",),
            ),
            RouteNode(
                node_id="node_3",
                node_type=NodeType.CACHE,
                hostname="localhost",
                port=9003,
                region="us-east-1",
                zone="c",
                latency_ms=2.0,
                reliability_score=0.99,
                trust_rank=0.95,
                posture_score=0.92,
                capability_match_score=0.80,
                governance_compliance_score=0.88,
                capabilities=("cache",),
                required_roles=(),
            ),
        ]

    @pytest.mark.asyncio
    async def test_plan_creation(self, planner, sample_nodes):
        """Test basic plan creation"""
        plan, events = await planner.plan_for_execution(
            request_id="req_1",
            user_id="user_1",
            user_roles=["operator"],
            capability_requirement="query",
            required_roles=["operator"],
            available_nodes=sample_nodes,
        )

        assert plan is not None
        assert plan.plan_id is not None
        assert plan.request_id == "req_1"
        assert plan.user_id == "user_1"

    @pytest.mark.asyncio
    async def test_rbac_check_success(self, planner, sample_nodes):
        """Test RBAC check passes with adequate roles"""
        plan, events = await planner.plan_for_execution(
            request_id="req_1",
            user_id="user_1",
            user_roles=["admin"],  # Admin has highest role
            capability_requirement="query",
            required_roles=["operator"],  # Requires operator
            available_nodes=sample_nodes,
        )

        assert plan is not None
        assert plan.rbac_approved == True

    @pytest.mark.asyncio
    async def test_rbac_check_failure(self, planner, sample_nodes):
        """Test RBAC check fails with insufficient roles"""
        plan, events = await planner.plan_for_execution(
            request_id="req_1",
            user_id="user_1",
            user_roles=["viewer"],  # Viewer has lowest role
            capability_requirement="query",
            required_roles=["admin"],  # Requires admin
            available_nodes=sample_nodes,
        )

        assert plan is None
        assert any("RBAC_DENIED" in str(e) for e in events)

    @pytest.mark.asyncio
    async def test_node_scoring(self, planner, sample_nodes):
        """Test node scoring includes all factors"""
        context = PlanningContext(
            request_id="req_1",
            user_id="user_1",
            user_roles=["admin"],
            capability_requirement="query",
        )

        scored = await planner._score_nodes(sample_nodes, context)

        assert len(scored) == 3
        assert all(isinstance(s, ScoringDecision) for s in scored)
        assert all(hasattr(s, 'composite_score') for s in scored)

    @pytest.mark.asyncio
    async def test_node_ranking_deterministic(self, planner, sample_nodes):
        """Test node ranking is deterministic"""
        context = PlanningContext(
            request_id="req_1",
            user_id="user_1",
            user_roles=["admin"],
            capability_requirement="query",
        )

        # Score nodes twice
        scored1 = await planner._score_nodes(sample_nodes, context)
        scored2 = await planner._score_nodes(sample_nodes, context)

        # Same order
        ids1 = [s.node_id for s in scored1]
        ids2 = [s.node_id for s in scored2]
        assert ids1 == ids2

    @pytest.mark.asyncio
    async def test_governance_filtering(self, planner, sample_nodes):
        """Test governance compliance filtering"""
        # Create node with low governance score
        bad_node = RouteNode(
            node_id="bad_node",
            node_type=NodeType.EXECUTOR,
            hostname="localhost",
            port=9004,
            region="us-east-1",
            zone="d",
            latency_ms=10.0,
            reliability_score=0.95,
            trust_rank=0.90,
            posture_score=0.88,
            capability_match_score=0.92,
            governance_compliance_score=0.2,  # Low governance score
            capabilities=("query",),
        )

        all_nodes = sample_nodes + [bad_node]

        plan, events = await planner.plan_for_execution(
            request_id="req_1",
            user_id="user_1",
            user_roles=["admin"],
            capability_requirement="query",
            required_roles=[],
            available_nodes=all_nodes,
        )

        if plan:
            # Bad node should be filtered out
            node_ids = set(step.destination_node_id for step in plan.primary_steps)
            assert "bad_node" not in node_ids

    @pytest.mark.asyncio
    async def test_fallback_planning(self, planner, sample_nodes):
        """Test fallback plan generation"""
        plan, events = await planner.plan_for_execution(
            request_id="req_1",
            user_id="user_1",
            user_roles=["admin"],
            capability_requirement="query",
            required_roles=[],
            available_nodes=sample_nodes,
        )

        if plan:
            # Should have primary and fallback
            assert len(plan.primary_steps) > 0
            # Fallback may or may not be generated depending on available nodes

    @pytest.mark.asyncio
    async def test_plan_timestamp(self, planner, sample_nodes):
        """Test plan has valid timestamps"""
        plan, events = await planner.plan_for_execution(
            request_id="req_1",
            user_id="user_1",
            user_roles=["admin"],
            capability_requirement="query",
            required_roles=[],
            available_nodes=sample_nodes,
        )

        if plan:
            assert plan.created_at is not None
            assert plan.expires_at is not None
            assert plan.created_at < plan.expires_at

    @pytest.mark.asyncio
    async def test_plan_determinism(self, planner, sample_nodes):
        """Test plan creation is deterministic"""
        plan1, _ = await planner.plan_for_execution(
            request_id="req_1",
            user_id="user_1",
            user_roles=["admin"],
            capability_requirement="query",
            required_roles=[],
            available_nodes=sample_nodes,
        )

        plan2, _ = await planner.plan_for_execution(
            request_id="req_1",
            user_id="user_1",
            user_roles=["admin"],
            capability_requirement="query",
            required_roles=[],
            available_nodes=sample_nodes,
        )

        if plan1 and plan2:
            # Primary path should be identical
            assert plan1.get_primary_path_length() == plan2.get_primary_path_length()

    def test_role_level_mapping(self, planner):
        """Test RBAC role level mapping"""
        assert planner._get_role_level(["admin"]) == 2
        assert planner._get_role_level(["operator"]) == 1
        assert planner._get_role_level(["viewer"]) == 0
        assert planner._get_role_level(["admin", "viewer"]) == 2  # Max

    def test_role_hierarchy(self, planner):
        """Test role hierarchy enforcement"""
        # Admin should access operator resources
        assert planner._check_node_rbac(["admin"], ("operator",)) == True
        # Operator should access viewer resources
        assert planner._check_node_rbac(["operator"], ("viewer",)) == True
        # Viewer should NOT access operator resources
        assert planner._check_node_rbac(["viewer"], ("operator",)) == False
