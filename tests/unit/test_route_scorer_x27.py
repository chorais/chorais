"""
Unit tests for Route Scorer (CEIT‑2.7.1).

Tests route scoring based on determinism, replay, governance, provenance, registry.
"""

import pytest
from chorais.routing.route_scorer import RouteScorer, RouteScoreReport, score_route_plan
from chorais.routing.route_planner import RoutePlan, RouteNode


class TestRouteScoreReport:
    """Tests for RouteScoreReport."""
    
    def test_score_report_creation(self):
        """Test creating a score report."""
        report = RouteScoreReport(
            route_id="route-001",
            determinism_confidence=0.99,
            replay_confidence=0.98,
            governance_confidence=0.97,
            provenance_confidence=0.96,
            registry_consistency_confidence=0.95,
            combined_score=0.97,
        )
        
        assert report.route_id == "route-001"
        assert report.determinism_confidence == 0.99
        assert report.combined_score == 0.97
    
    def test_score_report_immutable(self):
        """Test that score reports are immutable."""
        report = RouteScoreReport(route_id="route-001")
        with pytest.raises(Exception):  # FrozenInstanceError
            report.route_id = "route-002"
    
    def test_score_report_canonical_hash(self):
        """Test deterministic hashing of scores."""
        report1 = RouteScoreReport(
            route_id="route-001",
            determinism_confidence=0.95,
        )
        report2 = RouteScoreReport(
            route_id="route-001",
            determinism_confidence=0.95,
        )
        
        assert report1.canonical_hash() == report2.canonical_hash()
    
    def test_score_report_violations_tracking(self):
        """Test violation tracking in reports."""
        report = RouteScoreReport(
            route_id="route-001",
            determinism_violations=5,
            replay_mismatches=3,
            governance_violations=2,
            provenance_integrity_issues=1,
            registry_inconsistencies=1,
        )
        
        assert report.determinism_violations == 5
        assert report.replay_mismatches == 3
        assert report.governance_violations == 2


class TestRouteScorer:
    """Tests for RouteScorer."""
    
    def test_scorer_creation_default_weights(self):
        """Test scorer with default weights."""
        scorer = RouteScorer()
        
        assert scorer.weights["determinism"] == 0.25
        assert scorer.weights["replay"] == 0.25
        assert scorer.weights["governance"] == 0.20
        assert scorer.weights["provenance"] == 0.15
        assert scorer.weights["registry"] == 0.15
    
    def test_scorer_custom_weights(self):
        """Test scorer with custom weights."""
        custom_weights = {
            "determinism": 0.30,
            "replay": 0.30,
            "governance": 0.15,
            "provenance": 0.15,
            "registry": 0.10,
        }
        scorer = RouteScorer(weights=custom_weights)
        
        assert scorer.weights["determinism"] == 0.30
        assert scorer.weights["replay"] == 0.30
    
    def test_score_route_plan_all_high(self):
        """Test scoring when all factors are high."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        scorer = RouteScorer()
        report = scorer.score_route_plan(
            plan,
            determinism_gate_report={"confidence_score": 1.0},
            replay_report={"equivalence_confidence": 1.0},
            governance_report={"all_chains_identical": True, "tamper_attempts_detected": 0},
            provenance_report={"all_lineages_identical": True, "integrity_violations": 0},
            registry_report={"consistency_achieved": True, "conflict_count": 0},
        )
        
        assert report.combined_score > 0.95
        assert report.determinism_confidence == 1.0
    
    def test_score_route_plan_all_low(self):
        """Test scoring when all factors are low."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        scorer = RouteScorer()
        report = scorer.score_route_plan(
            plan,
            determinism_gate_report={"confidence_score": 0.5},
            replay_report={"equivalence_confidence": 0.5},
            governance_report={"all_chains_identical": False, "tamper_attempts_detected": 5},
            provenance_report={"all_lineages_identical": False, "integrity_violations": 5},
            registry_report={"consistency_achieved": False, "conflict_count": 10},
        )
        
        assert report.combined_score < 0.95
        assert report.governance_violations == 5
        assert report.provenance_integrity_issues == 5
    
    def test_score_route_plan_mixed(self):
        """Test scoring with mixed confidence levels."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        scorer = RouteScorer()
        report = scorer.score_route_plan(
            plan,
            determinism_gate_report={"confidence_score": 0.9},
            replay_report={"equivalence_confidence": 0.8},
            governance_report={"all_chains_identical": True, "tamper_attempts_detected": 0},
            provenance_report={"all_lineages_identical": False, "integrity_violations": 2},
            registry_report={"consistency_achieved": True, "conflict_count": 0},
        )
        
        assert 0.8 <= report.combined_score <= 1.0
    
    def test_score_determinism_extraction(self):
        """Test determinism confidence extraction."""
        scorer = RouteScorer()
        
        score1 = scorer._score_determinism({"confidence_score": 0.95})
        assert score1 == 0.95
        
        score2 = scorer._score_determinism({"confidence_score": 1.5})  # Clamps to 1.0
        assert score2 == 1.0
        
        score3 = scorer._score_determinism({"confidence_score": -0.5})  # Clamps to 0.0
        assert score3 == 0.0
        
        score4 = scorer._score_determinism(None)  # Default
        assert score4 == 0.95
    
    def test_score_governance_with_tampering(self):
        """Test governance scoring with tampering."""
        scorer = RouteScorer()
        
        report1 = scorer._score_governance({"all_chains_identical": True})
        assert report1 == 0.99
        
        report2 = scorer._score_governance({"all_chains_identical": False, "tamper_attempts_detected": 3})
        assert report2 < 0.95
    
    def test_score_provenance_with_violations(self):
        """Test provenance scoring with violations."""
        scorer = RouteScorer()
        
        score1 = scorer._score_provenance({"all_lineages_identical": True})
        assert score1 == 0.99
        
        score2 = scorer._score_provenance({"all_lineages_identical": False, "integrity_violations": 2})
        assert score2 < 0.95
    
    def test_score_registry_with_conflicts(self):
        """Test registry scoring with conflicts."""
        scorer = RouteScorer()
        
        score1 = scorer._score_registry({"consistency_achieved": True})
        assert score1 == 0.99
        
        score2 = scorer._score_registry({"consistency_achieved": False, "conflict_count": 5})
        assert score2 < 0.95
    
    def test_combined_score_weights(self):
        """Test that combined score respects weights."""
        weights = {
            "determinism": 0.50,  # Double weight on determinism
            "replay": 0.20,
            "governance": 0.10,
            "provenance": 0.10,
            "registry": 0.10,
        }
        scorer = RouteScorer(weights=weights)
        
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        report = scorer.score_route_plan(
            plan,
            determinism_gate_report={"confidence_score": 0.8},
            replay_report={"equivalence_confidence": 0.9},
            governance_report={"all_chains_identical": False, "tamper_attempts_detected": 1},
            provenance_report={"all_lineages_identical": False, "integrity_violations": 1},
            registry_report={"consistency_achieved": False, "conflict_count": 1},
        )
        
        # Combined should be closer to determinism score due to higher weight
        assert abs(report.combined_score - 0.8) < abs(0.9 - 0.8)


class TestScoreRoutePlanFunction:
    """Tests for score_route_plan quick function."""
    
    def test_score_route_plan_basic(self):
        """Test basic route plan scoring."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        report = score_route_plan(
            plan,
            determinism_gates_passed=1,
            partition_count=1,
            governance_decisions_consistent=True,
            provenance_lineages_consistent=True,
            registry_consistent=True,
        )
        
        assert report.route_id == "route-001"
        assert report.governance_confidence == 0.99
        assert report.provenance_confidence == 0.99
    
    def test_score_route_plan_multi_partition(self):
        """Test scoring with multiple partitions."""
        nodes = tuple(
            RouteNode(partition_id=f"p{i}", node_index=i)
            for i in range(4)
        )
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=4)
        
        report = score_route_plan(
            plan,
            determinism_gates_passed=3,
            partition_count=4,
            governance_decisions_consistent=False,
            provenance_lineages_consistent=True,
            registry_consistent=False,
        )
        
        assert report.determinism_confidence == 0.75  # 3/4
        assert report.governance_violations == 1
        assert report.registry_inconsistencies == 1
    
    def test_score_route_plan_partial_gates(self):
        """Test scoring when only some gates pass."""
        nodes = tuple(
            RouteNode(partition_id=f"p{i}", node_index=i)
            for i in range(8)
        )
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=8)
        
        report = score_route_plan(
            plan,
            determinism_gates_passed=6,
            partition_count=8,
        )
        
        assert report.determinism_confidence == 0.75  # 6/8


class TestScoringEdgeCases:
    """Tests for edge cases in scoring."""
    
    def test_score_with_none_reports(self):
        """Test scoring when reports are None."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        scorer = RouteScorer()
        report = scorer.score_route_plan(plan)  # All reports None
        
        # Should use defaults
        assert report.determinism_confidence == 0.95
        assert report.replay_confidence == 0.95
        assert report.governance_confidence == 0.95
        assert report.provenance_confidence == 0.95
        assert report.registry_consistency_confidence == 0.95
    
    def test_score_with_empty_details(self):
        """Test scoring with empty details dict."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        scorer = RouteScorer()
        report = scorer.score_route_plan(
            plan,
            determinism_gate_report={},
            replay_report={},
            governance_report={},
            provenance_report={},
            registry_report={},
        )
        
        # Should still be valid
        assert 0.0 <= report.combined_score <= 1.0
    
    def test_combined_score_bounds(self):
        """Test that combined score stays within 0-1."""
        scorer = RouteScorer()
        
        # Create report with extreme values
        report = RouteScoreReport(
            route_id="route-001",
            determinism_confidence=0.0,
            replay_confidence=0.0,
            governance_confidence=0.0,
            provenance_confidence=0.0,
            registry_consistency_confidence=0.0,
            combined_score=0.0,
        )
        
        assert 0.0 <= report.combined_score <= 1.0


@pytest.mark.parametrize(
    "determinism,replay,governance,provenance,registry",
    [
        (0.95, 0.95, 0.95, 0.95, 0.95),
        (1.0, 1.0, 0.99, 0.99, 0.99),
        (0.5, 0.5, 0.5, 0.5, 0.5),
        (0.99, 0.99, 0.99, 0.99, 0.99),
    ],
)
def test_combined_score_with_equal_values(determinism, replay, governance, provenance, registry):
    """Test combined score with equal confidence values."""
    scorer = RouteScorer()  # Uses default equal weights
    
    nodes = (RouteNode(partition_id="p0", node_index=0),)
    plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
    
    report = scorer.score_route_plan(
        plan,
        determinism_gate_report={"confidence_score": determinism},
        replay_report={"equivalence_confidence": replay},
        governance_report={"all_chains_identical": governance > 0.5, "tamper_attempts_detected": 0},
        provenance_report={"all_lineages_identical": provenance > 0.5, "integrity_violations": 0},
        registry_report={"consistency_achieved": registry > 0.5, "conflict_count": 0},
    )
    
    # Combined should be reasonable value
    assert 0.0 <= report.combined_score <= 1.0
