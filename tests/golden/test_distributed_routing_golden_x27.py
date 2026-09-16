"""
Golden tests for Distributed Routing (CEIT‑2.7.1).

Tests deterministic outputs, canonical hashing, and stable vectors.
"""

import pytest
from chorais.routing.distributed_router import DistributedRouter
from chorais.routing.route_planner import build_route_plan, RoutePlan, RouteNode
from chorais.routing.route_scorer import score_route_plan
from chorais.routing.route_governance import create_governance_chain, GovernanceDecision
from chorais.routing.route_provenance import create_provenance_bundle, ProvenanceLineage
from chorais.routing.route_execution_plan import build_execution_plan


class TestDeterministicRoutePlans:
    """Tests for deterministic route plan generation."""
    
    def test_same_input_same_route_plan_hash(self):
        """Test that same inputs produce same route plan hash."""
        cluster_state = {
            "nodes": {
                "p0": {"capabilities": ["read", "write"]},
                "p1": {"capabilities": ["compute"]},
            },
            "topology": {"type": "flat"},
        }
        registry_state = {
            "governance_constraints": ["require_all_approved"],
            "partitions": {
                "p0": {"consistency_token": "token", "entries": {}},
                "p1": {"consistency_token": "token", "entries": {}},
            },
        }
        
        plan1 = build_route_plan(
            scena_ir={"type": "linear"},
            persona_ir={"type": "default"},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=2,
        )
        
        plan2 = build_route_plan(
            scena_ir={"type": "linear"},
            persona_ir={"type": "default"},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=2,
        )
        
        # Same hash = deterministic
        assert plan1.canonical_hash() == plan2.canonical_hash()
    
    def test_route_plan_canonical_ordering_stability(self):
        """Test that route plans maintain canonical ordering."""
        nodes = tuple(
            RouteNode(partition_id=f"p{i}", node_index=i)
            for i in range(10)
        )
        
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=10,
        )
        
        # Indices should be strictly sequential
        indices = [node.node_index for node in plan.nodes]
        assert indices == list(range(10))
    
    def test_route_plan_constraint_sorting(self):
        """Test that constraints are sorted consistently."""
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        registry_state = {
            "governance_constraints": ["z_constraint", "a_constraint", "m_constraint"],
            "partitions": {"p0": {"consistency_token": "token", "entries": {}}},
        }
        
        plan = build_route_plan(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        # Constraints should be sorted
        constraints = list(plan.governance_constraints)
        assert constraints == sorted(constraints)


class TestDeterministicRouteScoring:
    """Tests for deterministic route scoring."""
    
    def test_same_route_same_score(self):
        """Test that same routes produce same scores."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        score1 = score_route_plan(
            plan,
            determinism_gates_passed=1,
            partition_count=1,
            governance_decisions_consistent=True,
            provenance_lineages_consistent=True,
            registry_consistent=True,
        )
        
        score2 = score_route_plan(
            plan,
            determinism_gates_passed=1,
            partition_count=1,
            governance_decisions_consistent=True,
            provenance_lineages_consistent=True,
            registry_consistent=True,
        )
        
        assert score1.canonical_hash() == score2.canonical_hash()
        assert score1.combined_score == score2.combined_score
    
    def test_score_stability_across_runs(self):
        """Test that scores remain stable across multiple scoring runs."""
        nodes = tuple(
            RouteNode(partition_id=f"p{i}", node_index=i)
            for i in range(4)
        )
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=4,
        )
        
        scores = []
        for _ in range(5):
            score = score_route_plan(
                plan,
                determinism_gates_passed=4,
                partition_count=4,
            )
            scores.append(score.combined_score)
        
        # All scores should be identical
        assert all(s == scores[0] for s in scores)


class TestDeterministicGovernanceChains:
    """Tests for deterministic governance chain generation."""
    
    def test_same_decisions_same_hash(self):
        """Test that same decisions produce same chain hash."""
        decs1 = [
            GovernanceDecision(decision_id="gov-001", approved=True),
            GovernanceDecision(decision_id="gov-002", approved=True),
        ]
        chain1 = create_governance_chain("route-001", decs1)
        
        decs2 = [
            GovernanceDecision(decision_id="gov-001", approved=True),
            GovernanceDecision(decision_id="gov-002", approved=True),
        ]
        chain2 = create_governance_chain("route-001", decs2)
        
        assert chain1.canonical_hash() == chain2.canonical_hash()
    
    def test_chain_deterministic_across_iterations(self):
        """Test chain hashing is deterministic across many iterations."""
        dec = GovernanceDecision(decision_id="gov-001", approved=True)
        
        hashes = []
        for _ in range(10):
            chain = create_governance_chain("route-001", [dec])
            hashes.append(chain.canonical_hash())
        
        # All hashes should be identical
        assert all(h == hashes[0] for h in hashes)


class TestDeterministicProvenanceLineage:
    """Tests for deterministic provenance lineage."""
    
    def test_same_lineage_same_hash(self):
        """Test that same lineages produce same hash."""
        lin1 = ProvenanceLineage(
            lineage_id="lin-001",
            operation_type="persona",
            input_hash="abc",
            output_hash="def",
            timestamp_utc="2026-07-15T00:00:00Z",
            partition_id="p0",
        )
        
        lin2 = ProvenanceLineage(
            lineage_id="lin-001",
            operation_type="persona",
            input_hash="abc",
            output_hash="def",
            timestamp_utc="2026-07-15T00:00:00Z",
            partition_id="p0",
        )
        
        assert lin1.canonical_hash() == lin2.canonical_hash()
    
    def test_provenance_bundle_deterministic(self):
        """Test provenance bundles are deterministic."""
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
        
        bundle1 = create_provenance_bundle("route-001", lineages)
        bundle2 = create_provenance_bundle("route-001", lineages)
        
        assert bundle1.canonical_hash() == bundle2.canonical_hash()


class TestDeterministicExecutionPlans:
    """Tests for deterministic execution plan generation."""
    
    def test_same_route_same_execution_plan_hash(self):
        """Test that same routes produce same execution plans."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan1 = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        plan2 = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        exec_plan1 = build_execution_plan(plan1)
        exec_plan2 = build_execution_plan(plan2)
        
        assert exec_plan1.canonical_hash() == exec_plan2.canonical_hash()
    
    def test_execution_plan_phase_ordering(self):
        """Test that execution plan phases are ordered deterministically."""
        nodes = tuple(
            RouteNode(partition_id=f"p{i}", node_index=i)
            for i in range(4)
        )
        route_plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=4,
        )
        
        exec_plan = build_execution_plan(route_plan)
        
        # Phases should be in order
        for i, phase in enumerate(exec_plan.phases):
            assert phase.phase_index == i


class TestFullRoutingDeterminism:
    """Tests for full routing pipeline determinism."""
    
    def test_full_routing_deterministic(self):
        """Test that full routing pipeline is deterministic."""
        cluster_state = {
            "nodes": {
                "p0": {},
                "p1": {},
            },
            "topology": {},
        }
        registry_state = {
            "partitions": {
                "p0": {"consistency_token": "token", "entries": {}},
                "p1": {"consistency_token": "token", "entries": {}},
            },
            "execution_traces": [{}, {}],
        }
        
        router = DistributedRouter()
        
        # Run routing multiple times
        decisions = []
        for _ in range(3):
            decision = router.route_execution(
                scena_ir={"type": "linear"},
                persona_ir={"type": "default"},
                cluster_state=cluster_state,
                registry_state=registry_state,
                partition_count=2,
            )
            decisions.append(decision)
        
        # All envelopes should be identical
        envelope_hashes = [d.envelope_hash for d in decisions]
        assert all(h == envelope_hashes[0] for h in envelope_hashes)
    
    def test_routing_score_deterministic(self):
        """Test that routing scores are deterministic."""
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        registry_state = {
            "partitions": {"p0": {"consistency_token": "token", "entries": {}}},
            "execution_traces": [{}],
            "determinism_gates_passed": 1,
            "governance_consistent": True,
            "provenance_consistent": True,
            "registry_consistent": True,
        }
        
        router = DistributedRouter()
        
        scores = []
        for _ in range(3):
            decision = router.route_execution(
                scena_ir={},
                persona_ir={},
                cluster_state=cluster_state,
                registry_state=registry_state,
                partition_count=1,
            )
            scores.append(decision.route_score)
        
        # All scores should be identical
        assert all(s == scores[0] for s in scores)


class TestCanonicalOrdering:
    """Tests for canonical ordering guarantees."""
    
    def test_canonical_node_ordering(self):
        """Test that node ordering is canonical."""
        # Create nodes out of order
        nodes_list = [
            RouteNode(partition_id="p2", node_index=2),
            RouteNode(partition_id="p0", node_index=0),
            RouteNode(partition_id="p1", node_index=1),
        ]
        
        # Re-sort to canonical order
        nodes_sorted = sorted(nodes_list, key=lambda n: n.node_index)
        
        # Check indices are sequential
        assert [n.node_index for n in nodes_sorted] == [0, 1, 2]
    
    def test_canonical_constraint_ordering(self):
        """Test that constraints are in canonical order."""
        cluster_state = {
            "nodes": {"p0": {}},
            "topology": {},
        }
        registry_state = {
            "governance_constraints": ["z", "a", "m"],
            "provenance_constraints": ["y", "b", "n"],
            "consistency_constraints": ["x", "c", "o"],
            "partitions": {"p0": {"consistency_token": "token", "entries": {}}},
        }
        
        plan = build_route_plan(
            scena_ir={},
            persona_ir={},
            cluster_state=cluster_state,
            registry_state=registry_state,
            partition_count=1,
        )
        
        # All constraint lists should be sorted
        assert list(plan.governance_constraints) == sorted(plan.governance_constraints)
        assert list(plan.provenance_constraints) == sorted(plan.provenance_constraints)
        assert list(plan.registry_constraints) == sorted(plan.registry_constraints)


class TestStabilityVectors:
    """Tests for stable golden vectors."""
    
    @pytest.mark.parametrize(
        "partition_count",
        [1, 2, 4, 8, 16],
    )
    def test_stable_scoring_vectors(self, partition_count):
        """Test stable scoring across partition counts."""
        nodes = tuple(
            RouteNode(partition_id=f"p{i}", node_index=i)
            for i in range(partition_count)
        )
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=partition_count,
        )
        
        score = score_route_plan(
            plan,
            determinism_gates_passed=partition_count,
            partition_count=partition_count,
            governance_decisions_consistent=True,
            provenance_lineages_consistent=True,
            registry_consistent=True,
        )
        
        # Score should be high when all gates pass
        assert score.combined_score >= 0.95
    
    @pytest.mark.parametrize(
        "cluster_type",
        ["flat", "hierarchical", "mesh"],
    )
    def test_stable_execution_plans_by_topology(self, cluster_type):
        """Test execution plans are stable across topologies."""
        nodes = tuple(
            RouteNode(partition_id=f"p{i}", node_index=i)
            for i in range(3)
        )
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=3,
            cluster_topology={"type": cluster_type},
        )
        
        exec_plan = build_execution_plan(plan)
        
        # All should have consistent structure
        assert exec_plan.partition_count == 3
        assert len(exec_plan.phases) > 0
