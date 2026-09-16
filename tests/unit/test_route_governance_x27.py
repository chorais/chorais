"""
Unit tests for Route Governance (CEIT‑2.7.1).

Tests governance decision chains and validation.
"""

import pytest
from datetime import datetime
from chorais.routing.route_governance import (
    GovernanceDecision,
    GovernanceChain,
    RouteGovernanceValidator,
    create_governance_chain,
)
from chorais.routing.route_planner import RoutePlan, RouteNode


class TestGovernanceDecision:
    """Tests for GovernanceDecision."""
    
    def test_decision_creation(self):
        """Test creating a governance decision."""
        decision = GovernanceDecision(
            decision_id="gov-001",
            approved=True,
            partition_id="p0",
        )
        
        assert decision.decision_id == "gov-001"
        assert decision.approved is True
        assert decision.partition_id == "p0"
    
    def test_decision_immutable(self):
        """Test decisions are immutable."""
        decision = GovernanceDecision(decision_id="gov-001")
        with pytest.raises(Exception):
            decision.approved = False
    
    def test_decision_canonical_hash(self):
        """Test deterministic hashing of decisions."""
        dec1 = GovernanceDecision(
            decision_id="gov-001",
            approved=True,
            partition_id="p0",
        )
        dec2 = GovernanceDecision(
            decision_id="gov-001",
            approved=True,
            partition_id="p0",
        )
        
        assert dec1.canonical_hash() == dec2.canonical_hash()


class TestGovernanceChain:
    """Tests for GovernanceChain."""
    
    def test_chain_creation(self):
        """Test creating a governance chain."""
        dec = GovernanceDecision(decision_id="gov-001", approved=True)
        chain = GovernanceChain(
            route_id="route-001",
            decisions=(dec,),
            all_approved=True,
        )
        
        assert chain.route_id == "route-001"
        assert len(chain.decisions) == 1
        assert chain.all_approved is True
    
    def test_chain_immutable(self):
        """Test chains are immutable."""
        chain = GovernanceChain(route_id="route-001")
        with pytest.raises(Exception):
            chain.all_approved = False
    
    def test_chain_all_approved_tracking(self):
        """Test all_approved flag."""
        dec1 = GovernanceDecision(decision_id="gov-001", approved=True)
        dec2 = GovernanceDecision(decision_id="gov-002", approved=False)
        
        chain = GovernanceChain(
            route_id="route-001",
            decisions=(dec1, dec2),
            all_approved=False,
        )
        
        assert chain.all_approved is False
    
    def test_chain_integrity_validation(self):
        """Test chain integrity validation."""
        dec = GovernanceDecision(decision_id="gov-001", approved=True)
        chain = GovernanceChain(
            route_id="route-001",
            decisions=(dec,),
            all_approved=True,
        )
        
        # Get canonical hash
        expected_hash = chain.canonical_hash()
        
        # Should validate against its own hash
        assert chain.validate_integrity(expected_hash)
    
    def test_chain_integrity_mismatch(self):
        """Test chain integrity fails with wrong hash."""
        dec = GovernanceDecision(decision_id="gov-001", approved=True)
        chain = GovernanceChain(
            route_id="route-001",
            decisions=(dec,),
            all_approved=True,
        )
        
        # Should not validate against different hash
        assert not chain.validate_integrity("wrong_hash_value")


class TestRouteGovernanceValidator:
    """Tests for RouteGovernanceValidator."""
    
    def test_validator_creation_strict(self):
        """Test creating validator with strict posture."""
        validator = RouteGovernanceValidator(governance_posture="strict")
        assert validator.governance_posture == "strict"
    
    def test_validator_creation_permissive(self):
        """Test creating validator with permissive posture."""
        validator = RouteGovernanceValidator(governance_posture="permissive")
        assert validator.governance_posture == "permissive"
    
    def test_validate_all_approved_strict(self):
        """Test validation with all approved (strict)."""
        validator = RouteGovernanceValidator(governance_posture="strict")
        
        dec = GovernanceDecision(decision_id="gov-001", approved=True)
        chain = GovernanceChain(
            route_id="route-001",
            decisions=(dec,),
            all_approved=True,
        )
        
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        is_valid, errors = validator.validate_route_governance(plan, [chain])
        assert is_valid
    
    def test_validate_not_all_approved_strict(self):
        """Test validation with not all approved (strict)."""
        validator = RouteGovernanceValidator(governance_posture="strict")
        
        dec = GovernanceDecision(decision_id="gov-001", approved=False)
        chain = GovernanceChain(
            route_id="route-001",
            decisions=(dec,),
            all_approved=False,
        )
        
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        is_valid, errors = validator.validate_route_governance(plan, [chain])
        assert not is_valid
        assert "not all decisions approved" in errors[0]
    
    def test_validate_governance_constraints(self):
        """Test governance constraint validation."""
        validator = RouteGovernanceValidator(governance_posture="strict")
        
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=1,
            governance_constraints=("require_all_approved",),
        )
        
        dec = GovernanceDecision(decision_id="gov-001", approved=True)
        chain = GovernanceChain(
            route_id="route-001",
            decisions=(dec,),
            all_approved=True,
        )
        
        is_valid, errors = validator.validate_route_governance(plan, [chain])
        assert is_valid
    
    def test_check_governance_drift_no_drift(self):
        """Test drift detection with no drift."""
        validator = RouteGovernanceValidator()
        
        dec1 = GovernanceDecision(decision_id="gov-001", approved=True)
        chain1 = create_governance_chain("route-001", [dec1])
        
        dec2 = GovernanceDecision(decision_id="gov-002", approved=True)
        chain2 = create_governance_chain("route-001", [dec2])
        
        # Note: Different decisions means different chains
        # For testing, use same decision
        dec = GovernanceDecision(decision_id="gov-001", approved=True)
        chain = create_governance_chain("route-001", [dec])
        
        no_drift, drift_count = validator.check_governance_drift([chain, chain])
        assert no_drift
        assert drift_count == 0
    
    def test_check_governance_drift_with_drift(self):
        """Test drift detection with drift."""
        validator = RouteGovernanceValidator()
        
        dec1 = GovernanceDecision(decision_id="gov-001", approved=True)
        chain1 = create_governance_chain("route-001", [dec1])
        
        dec2 = GovernanceDecision(decision_id="gov-001", approved=False)
        chain2 = create_governance_chain("route-001", [dec2])
        
        no_drift, drift_count = validator.check_governance_drift([chain1, chain2])
        assert not no_drift
        assert drift_count > 0
    
    def test_permissive_posture_allows_tampering(self):
        """Test permissive posture allows some violations."""
        validator = RouteGovernanceValidator(governance_posture="permissive")
        
        dec = GovernanceDecision(decision_id="gov-001", approved=False)
        chain = GovernanceChain(
            route_id="route-001",
            decisions=(dec,),
            all_approved=False,
            tamper_detected=True,
        )
        
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        is_valid, errors = validator.validate_route_governance(plan, [chain])
        # Permissive allows it
        assert is_valid or len(errors) == 0


class TestCreateGovernanceChain:
    """Tests for create_governance_chain function."""
    
    def test_create_single_decision(self):
        """Test creating chain with single decision."""
        dec = GovernanceDecision(decision_id="gov-001", approved=True)
        chain = create_governance_chain("route-001", [dec])
        
        assert chain.route_id == "route-001"
        assert len(chain.decisions) == 1
        assert chain.all_approved is True
    
    def test_create_multiple_decisions(self):
        """Test creating chain with multiple decisions."""
        decs = [
            GovernanceDecision(decision_id="gov-001", approved=True),
            GovernanceDecision(decision_id="gov-002", approved=True),
            GovernanceDecision(decision_id="gov-003", approved=True),
        ]
        chain = create_governance_chain("route-001", decs)
        
        assert len(chain.decisions) == 3
        assert chain.all_approved is True
    
    def test_create_chain_with_one_rejection(self):
        """Test creating chain when one decision is rejected."""
        decs = [
            GovernanceDecision(decision_id="gov-001", approved=True),
            GovernanceDecision(decision_id="gov-002", approved=False),
            GovernanceDecision(decision_id="gov-003", approved=True),
        ]
        chain = create_governance_chain("route-001", decs)
        
        assert len(chain.decisions) == 3
        assert chain.all_approved is False
    
    def test_chain_hash_deterministic(self):
        """Test that chain hashes are deterministic."""
        decs1 = [GovernanceDecision(decision_id="gov-001", approved=True)]
        chain1 = create_governance_chain("route-001", decs1)
        
        decs2 = [GovernanceDecision(decision_id="gov-001", approved=True)]
        chain2 = create_governance_chain("route-001", decs2)
        
        assert chain1.canonical_hash() == chain2.canonical_hash()


class TestGovernanceEdgeCases:
    """Tests for edge cases in governance."""
    
    def test_empty_chain(self):
        """Test chain with no decisions."""
        chain = GovernanceChain(
            route_id="route-001",
            decisions=(),
            all_approved=True,
        )
        
        assert len(chain.decisions) == 0
        assert chain.canonical_hash()  # Should still work
    
    def test_many_decisions(self):
        """Test chain with many decisions."""
        decs = [
            GovernanceDecision(decision_id=f"gov-{i:04d}", approved=True)
            for i in range(1000)
        ]
        chain = create_governance_chain("route-001", decs)
        
        assert len(chain.decisions) == 1000
        assert chain.all_approved is True
    
    def test_governance_constraint_parsing(self):
        """Test governance constraint parsing."""
        validator = RouteGovernanceValidator()
        
        # Test various constraint formats
        constraints = [
            "require_all_approved",
            "no_tampering",
            "partition_count:4",
            "governance_posture:strict",
        ]
        
        nodes = (
            RouteNode(partition_id="p0", node_index=0),
            RouteNode(partition_id="p1", node_index=1),
            RouteNode(partition_id="p2", node_index=2),
            RouteNode(partition_id="p3", node_index=3),
        )
        plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=4,
            governance_constraints=tuple(constraints),
        )
        
        decs = [
            GovernanceDecision(
                decision_id=f"gov-{i}",
                approved=True,
                partition_id=f"p{i}",
            )
            for i in range(4)
        ]
        chain = create_governance_chain("route-001", decs)
        
        is_valid, errors = validator.validate_route_governance(plan, [chain])
        assert is_valid
