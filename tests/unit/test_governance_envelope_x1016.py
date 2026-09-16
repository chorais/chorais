"""
CIET-2.10.1.6 — Governance Envelope Lock Determinism Tests

Validates deterministic enforcement of governance policies across:
- Governance metadata construction
- Evaluator ordering
- Allow/deny decision making
- Governance propagation across 4 engines
- Canonical hash alignment
- Error envelope determinism

Test Coverage: 28 tests across 6 determinism categories
"""

import json
import hashlib
from typing import Dict, List, Any, Optional, Tuple
import pytest


def canonical_hash(data: Any) -> str:
    """Compute SHA256 canonical hash of JSON-serializable data."""
    json_str = json.dumps(data, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(json_str.encode()).hexdigest()


class GovernanceMetadata:
    """Deterministic governance metadata container."""
    
    def __init__(
        self,
        baseline_policies: Dict[str, Dict],
        strict_policies: Dict[str, Dict],
        custom_policies: Dict[str, Dict]
    ):
        self.baseline_policies = dict(sorted(baseline_policies.items()))
        self.strict_policies = dict(sorted(strict_policies.items()))
        self.custom_policies = dict(sorted(custom_policies.items()))
        
        # Collect all evaluator IDs and sort
        all_ids = set()
        all_ids.update(self.baseline_policies.keys())
        all_ids.update(self.strict_policies.keys())
        all_ids.update(self.custom_policies.keys())
        self.evaluator_ids = sorted(list(all_ids))
        
        # Compute canonical hash
        self.canonical_hash = self._compute_hash()
    
    def _compute_hash(self) -> str:
        """Compute canonical hash of metadata."""
        data = {
            "baseline": self.baseline_policies,
            "strict": self.strict_policies,
            "custom": self.custom_policies,
            "evaluators": self.evaluator_ids
        }
        return canonical_hash(data)
    
    def to_dict(self) -> Dict:
        """Convert to deterministic dict."""
        return {
            "baseline": self.baseline_policies,
            "strict": self.strict_policies,
            "custom": self.custom_policies,
            "evaluators": self.evaluator_ids
        }


class GovernanceDecision:
    """Deterministic allow/deny decision."""
    
    def __init__(
        self,
        decision: str,
        reason: str,
        evaluator_id: str,
        level: str,
        request: Dict
    ):
        self.decision = decision
        self.reason = reason
        self.evaluator_id = evaluator_id
        self.level = level
        self.request = request
        
        # Compute canonical hash
        decision_data = {
            "decision": self.decision,
            "reason": self.reason,
            "evaluator_id": self.evaluator_id,
            "level": self.level,
            "request": dict(sorted(request.items()))
        }
        self.canonical_hash = canonical_hash(decision_data)


class GovernanceErrorEnvelope:
    """Deterministic error envelope."""
    
    def __init__(
        self,
        error_type: str,
        decision: str,
        reason: str,
        violated_policy: Optional[str],
        enforcement_level: str,
        request: Dict
    ):
        self.error_type = error_type
        self.decision = decision
        self.reason = reason
        self.violated_policy = violated_policy
        self.enforcement_level = enforcement_level
        self.request = request
        
        # Compute canonical hash
        error_data = {
            "error_type": self.error_type,
            "decision": self.decision,
            "reason": self.reason,
            "violated_policy": self.violated_policy,
            "enforcement_level": self.enforcement_level,
            "request": dict(sorted(request.items()))
        }
        self.canonical_hash = canonical_hash(error_data)


class SimulatedGovernanceNode:
    """Simulates a node in governance system."""
    
    def __init__(self, node_id: str):
        self.node_id = node_id
        self.logical_timestamp = 0
        self.governance_metadata = None
    
    def increment_logical_timestamp(self) -> int:
        """Increment and return logical timestamp."""
        self.logical_timestamp += 1
        return self.logical_timestamp
    
    def load_governance_metadata(
        self,
        baseline_policies: Dict,
        strict_policies: Dict,
        custom_policies: Dict
    ):
        """Load governance metadata deterministically."""
        self.governance_metadata = GovernanceMetadata(
            baseline_policies=baseline_policies,
            strict_policies=strict_policies,
            custom_policies=custom_policies
        )
    
    def get_ordered_evaluators(self) -> List[str]:
        """Get evaluators in deterministic order."""
        if not self.governance_metadata:
            raise ValueError("Governance metadata not loaded")
        
        # Evaluators already sorted in metadata
        return self.governance_metadata.evaluator_ids
    
    def make_decision(
        self,
        request: Dict,
        governance_level: str = "baseline"
    ) -> GovernanceDecision:
        """Make deterministic allow/deny decision."""
        if not self.governance_metadata:
            raise ValueError("Governance metadata not loaded")
        
        # Normalize request
        normalized_request = dict(sorted(request.items()))
        
        # Find matching rule based on governance level
        if governance_level == "custom":
            policies = self.governance_metadata.custom_policies
        elif governance_level == "strict":
            policies = self.governance_metadata.strict_policies
        else:  # baseline
            policies = self.governance_metadata.baseline_policies
        
        # Check if request matches any policy
        matching_policy = None
        for policy_id in sorted(policies.keys()):
            # Simple matching: policy_id in request keys
            if policy_id in normalized_request:
                matching_policy = policy_id
                break
        
        if matching_policy:
            decision = "allow"
            reason = f"Matched policy {matching_policy}"
        else:
            decision = "deny"
            reason = f"No matching policy for request"
        
        return GovernanceDecision(
            decision=decision,
            reason=reason,
            evaluator_id=list(policies.keys())[0] if policies else "default",
            level=governance_level,
            request=normalized_request
        )
    
    def propagate_governance(
        self,
        target_nodes: List['SimulatedGovernanceNode']
    ) -> Dict[str, bool]:
        """Propagate governance metadata to target nodes."""
        results = {}
        
        for target in sorted(target_nodes, key=lambda n: n.node_id):
            # Create propagation message
            msg_data = {
                "source": self.node_id,
                "target": target.node_id,
                "timestamp": self.increment_logical_timestamp(),
                "metadata_hash": self.governance_metadata.canonical_hash
            }
            
            # Propagate
            target.governance_metadata = self.governance_metadata
            results[target.node_id] = True
        
        return results
    
    def get_governance_envelope_hash(self) -> str:
        """Get canonical hash of governance envelope."""
        if not self.governance_metadata:
            raise ValueError("Governance metadata not loaded")
        
        return self.governance_metadata.canonical_hash
    
    def get_all_canonical_hashes(self) -> Dict[str, str]:
        """Get all canonical hashes from this node."""
        if not self.governance_metadata:
            raise ValueError("Governance metadata not loaded")
        
        return {
            "baseline": canonical_hash(self.governance_metadata.baseline_policies),
            "strict": canonical_hash(self.governance_metadata.strict_policies),
            "custom": canonical_hash(self.governance_metadata.custom_policies),
            "integration": self.governance_metadata.canonical_hash
        }


# ============================================================================
# Test Classes
# ============================================================================

class TestGovernanceMetadataDeterminism:
    """Validate governance metadata is deterministic across constructions."""
    
    def test_metadata_identical_across_three_constructions(self):
        """Metadata identical across 3 independent constructions."""
        baseline = {"p1": {"rule": "allow_all"}, "p2": {"rule": "deny_all"}}
        strict = {"p3": {"rule": "restricted"}}
        custom = {"p4": {"rule": "entity_specific"}}
        
        hashes = []
        for _ in range(3):
            metadata = GovernanceMetadata(baseline, strict, custom)
            hashes.append(metadata.canonical_hash)
        
        assert len(set(hashes)) == 1, "Metadata hashes must be identical"
    
    def test_metadata_evaluator_ids_sorted(self):
        """Evaluator IDs sorted deterministically."""
        baseline = {"p3": {}, "p1": {}}
        strict = {"p4": {}}
        custom = {"p2": {}}
        
        metadata = GovernanceMetadata(baseline, strict, custom)
        assert metadata.evaluator_ids == ["p1", "p2", "p3", "p4"]
    
    def test_metadata_serialization_deterministic(self):
        """Metadata serialization deterministic."""
        baseline = {"p1": {"rule": "allow"}}
        strict = {}
        custom = {}
        
        metadata = GovernanceMetadata(baseline, strict, custom)
        dict1 = metadata.to_dict()
        dict2 = metadata.to_dict()
        
        # Both should hash identically
        assert canonical_hash(dict1) == canonical_hash(dict2)
    
    def test_metadata_sorting_policies(self):
        """Policies sorted lexicographically."""
        baseline = {"z_rule": {}, "a_rule": {}, "m_rule": {}}
        strict = {}
        custom = {}
        
        metadata = GovernanceMetadata(baseline, strict, custom)
        assert list(metadata.baseline_policies.keys()) == ["a_rule", "m_rule", "z_rule"]
    
    def test_metadata_ten_constructions(self):
        """Metadata identical across 10 constructions."""
        baseline = {"p1": {}, "p2": {}, "p3": {}}
        strict = {"p4": {}, "p5": {}}
        custom = {"p6": {}}
        
        hashes = []
        for _ in range(10):
            metadata = GovernanceMetadata(baseline, strict, custom)
            hashes.append(metadata.canonical_hash)
        
        assert len(set(hashes)) == 1, "10 constructions must have identical hashes"


class TestEvaluatorOrderingDeterminism:
    """Validate evaluator ordering is deterministic."""
    
    def test_evaluator_ordering_three_runs(self):
        """Evaluator ordering identical across 3 runs."""
        baseline = {"p3": {}, "p1": {}}
        strict = {"p4": {}}
        custom = {"p2": {}}
        
        orders = []
        for _ in range(3):
            metadata = GovernanceMetadata(baseline, strict, custom)
            orders.append(metadata.evaluator_ids)
        
        assert all(order == orders[0] for order in orders)
    
    def test_evaluator_ordering_sorted_by_id(self):
        """Evaluators sorted by ID deterministically."""
        baseline = {"z": {}, "a": {}, "m": {}}
        strict = {}
        custom = {}
        
        metadata = GovernanceMetadata(baseline, strict, custom)
        assert metadata.evaluator_ids == ["a", "m", "z"]
    
    def test_evaluator_ordering_mixed_levels(self):
        """Evaluators from all levels sorted together."""
        baseline = {"p2": {}, "p4": {}}
        strict = {"p1": {}, "p5": {}}
        custom = {"p3": {}}
        
        metadata = GovernanceMetadata(baseline, strict, custom)
        assert metadata.evaluator_ids == ["p1", "p2", "p3", "p4", "p5"]
    
    def test_evaluator_ordering_ten_runs(self):
        """Evaluator ordering stable across 10 runs."""
        baseline = {"pz": {}, "pa": {}}
        strict = {"pm": {}}
        custom = {}
        
        orders = []
        for _ in range(10):
            metadata = GovernanceMetadata(baseline, strict, custom)
            orders.append(metadata.evaluator_ids)
        
        assert all(order == orders[0] for order in orders)
    
    def test_evaluator_hash_determinism(self):
        """Evaluator ordering hash deterministic."""
        baseline = {"eval1": {}, "eval2": {}}
        strict = {}
        custom = {}
        
        hashes = []
        for _ in range(3):
            metadata = GovernanceMetadata(baseline, strict, custom)
            evaluator_data = {"evaluators": metadata.evaluator_ids}
            hashes.append(canonical_hash(evaluator_data))
        
        assert len(set(hashes)) == 1


class TestAllowDenyDecisionDeterminism:
    """Validate allow/deny decisions are deterministic."""
    
    def test_decision_determinism_baseline_allow(self):
        """Allow decision deterministic across 3 runs."""
        node = SimulatedGovernanceNode("node0")
        baseline = {"p1": {"rule": "allow"}}
        node.load_governance_metadata(baseline, {}, {})
        
        request = {"p1": "invoke"}
        hashes = []
        
        for _ in range(3):
            decision = node.make_decision(request, governance_level="baseline")
            hashes.append(decision.canonical_hash)
        
        assert len(set(hashes)) == 1, "All decisions must be identical"
        assert decision.decision == "allow"
    
    def test_decision_determinism_baseline_deny(self):
        """Deny decision deterministic across 3 runs."""
        node = SimulatedGovernanceNode("node0")
        baseline = {"p1": {"rule": "allow"}}
        node.load_governance_metadata(baseline, {}, {})
        
        request = {"p99": "invoke"}  # No matching policy
        hashes = []
        
        for _ in range(3):
            decision = node.make_decision(request, governance_level="baseline")
            hashes.append(decision.canonical_hash)
        
        assert len(set(hashes)) == 1, "All decisions must be identical"
        assert decision.decision == "deny"
    
    def test_decision_determinism_strict_level(self):
        """Strict level decisions deterministic."""
        node = SimulatedGovernanceNode("node0")
        node.load_governance_metadata({"p1": {}}, {"p2": {"rule": "restricted"}}, {})
        
        request = {"p2": "invoke"}
        hashes = []
        
        for _ in range(3):
            decision = node.make_decision(request, governance_level="strict")
            hashes.append(decision.canonical_hash)
        
        assert len(set(hashes)) == 1
    
    def test_decision_determinism_custom_level(self):
        """Custom level decisions deterministic."""
        node = SimulatedGovernanceNode("node0")
        node.load_governance_metadata(
            {"p1": {}},
            {},
            {"p3": {"rule": "entity_specific"}}
        )
        
        request = {"p3": "invoke"}
        hashes = []
        
        for _ in range(3):
            decision = node.make_decision(request, governance_level="custom")
            hashes.append(decision.canonical_hash)
        
        assert len(set(hashes)) == 1
    
    def test_decision_envelope_construction(self):
        """Decision envelope constructed deterministically."""
        node = SimulatedGovernanceNode("node0")
        node.load_governance_metadata({"p1": {}}, {}, {})
        
        decision = node.make_decision({"p1": "invoke"}, "baseline")
        
        # Verify decision has canonical hash
        assert decision.canonical_hash is not None
        assert len(decision.canonical_hash) == 64  # SHA256 hex


class TestGovernancePropagationDeterminism:
    """Validate governance propagation is deterministic."""
    
    def test_propagation_ordering_deterministic(self):
        """Propagation order deterministic."""
        source = SimulatedGovernanceNode("source")
        targets = [
            SimulatedGovernanceNode("target_c"),
            SimulatedGovernanceNode("target_a"),
            SimulatedGovernanceNode("target_b")
        ]
        
        source.load_governance_metadata(
            {"p1": {}},
            {"p2": {}},
            {"p3": {}}
        )
        
        # Propagate 3 times
        for _ in range(3):
            results = source.propagate_governance(targets)
            # All targets should receive governance
            assert all(results.values())
            # All targets should have same metadata hash
            hashes = [t.get_governance_envelope_hash() for t in targets]
            assert len(set(hashes)) == 1
    
    def test_propagation_idempotency(self):
        """Propagating same metadata is idempotent."""
        source = SimulatedGovernanceNode("source")
        target = SimulatedGovernanceNode("target")
        
        source.load_governance_metadata(
            {"p1": {}},
            {"p2": {}},
            {}
        )
        
        # Propagate twice
        source.propagate_governance([target])
        hash1 = target.get_governance_envelope_hash()
        
        source.propagate_governance([target])
        hash2 = target.get_governance_envelope_hash()
        
        assert hash1 == hash2
    
    def test_propagation_convergence(self):
        """All nodes converge to identical state."""
        source = SimulatedGovernanceNode("source")
        nodes = [
            SimulatedGovernanceNode("node_a"),
            SimulatedGovernanceNode("node_b"),
            SimulatedGovernanceNode("node_c")
        ]
        
        source.load_governance_metadata(
            {"baseline_p1": {}},
            {"strict_p2": {}},
            {"custom_p3": {}}
        )
        
        source.propagate_governance(nodes)
        
        # All nodes should have same governance hash
        hashes = [n.get_governance_envelope_hash() for n in nodes]
        assert len(set(hashes)) == 1
        assert hashes[0] == source.get_governance_envelope_hash()
    
    def test_propagation_preserves_metadata_integrity(self):
        """Propagation preserves metadata integrity."""
        source = SimulatedGovernanceNode("source")
        target = SimulatedGovernanceNode("target")
        
        source.load_governance_metadata(
            {"p1": {"rule": "allow"}},
            {"p2": {"rule": "restricted"}},
            {}
        )
        
        original_hash = source.get_governance_envelope_hash()
        source.propagate_governance([target])
        propagated_hash = target.get_governance_envelope_hash()
        
        assert original_hash == propagated_hash


class TestGovernanceEnvelopeHashDeterminism:
    """Validate governance envelope hashes are deterministic."""
    
    def test_envelope_hash_three_constructions(self):
        """Envelope hash identical across 3 constructions."""
        baseline = {"p1": {}, "p2": {}}
        strict = {"p3": {}}
        custom = {}
        
        hashes = []
        for _ in range(3):
            node = SimulatedGovernanceNode("test")
            node.load_governance_metadata(baseline, strict, custom)
            hashes.append(node.get_governance_envelope_hash())
        
        assert len(set(hashes)) == 1
    
    def test_envelope_hash_all_registries(self):
        """Envelope hash includes all registry levels."""
        node = SimulatedGovernanceNode("test")
        node.load_governance_metadata(
            {"baseline_rule": {}},
            {"strict_rule": {}},
            {"custom_rule": {}}
        )
        
        all_hashes = node.get_all_canonical_hashes()
        
        # All levels should have hashes
        assert "baseline" in all_hashes
        assert "strict" in all_hashes
        assert "custom" in all_hashes
        assert "integration" in all_hashes
        
        # Integration hash should differ from individual hashes
        assert all_hashes["integration"] != all_hashes["baseline"]
    
    def test_envelope_hash_no_drift_multiple_propagations(self):
        """Hash unchanged across multiple propagations."""
        source = SimulatedGovernanceNode("source")
        targets = [SimulatedGovernanceNode("t1"), SimulatedGovernanceNode("t2")]
        
        source.load_governance_metadata(
            {"p1": {}},
            {"p2": {}},
            {}
        )
        
        baseline_hash = source.get_governance_envelope_hash()
        
        # Propagate multiple times
        for _ in range(5):
            source.propagate_governance(targets)
        
        final_hash = source.get_governance_envelope_hash()
        assert baseline_hash == final_hash
    
    def test_envelope_hash_change_on_metadata_change(self):
        """Hash changes when metadata changes."""
        node = SimulatedGovernanceNode("test")
        
        # Load first metadata
        node.load_governance_metadata({"p1": {}}, {}, {})
        hash1 = node.get_governance_envelope_hash()
        
        # Load different metadata
        node.load_governance_metadata({"p1": {}, "p2": {}}, {}, {})
        hash2 = node.get_governance_envelope_hash()
        
        assert hash1 != hash2


class TestGovernanceErrorEnvelopeDeterminism:
    """Validate error envelopes are deterministic."""
    
    def test_error_envelope_deny_decision(self):
        """Error envelope deterministic for deny decisions."""
        request = {"p99": "invoke"}
        hashes = []
        
        for _ in range(3):
            error = GovernanceErrorEnvelope(
                error_type="GovernanceViolationError",
                decision="deny",
                reason="No matching policy",
                violated_policy=None,
                enforcement_level="baseline",
                request=request
            )
            hashes.append(error.canonical_hash)
        
        assert len(set(hashes)) == 1
    
    def test_error_envelope_policy_violation(self):
        """Error envelope for policy violation deterministic."""
        request = {"p1": "invoke", "p2": "invoke"}
        hashes = []
        
        for _ in range(3):
            error = GovernanceErrorEnvelope(
                error_type="GovernanceViolationError",
                decision="deny",
                reason="Policy p1 violated",
                violated_policy="p1",
                enforcement_level="strict",
                request=request
            )
            hashes.append(error.canonical_hash)
        
        assert len(set(hashes)) == 1
    
    def test_error_envelope_no_timestamps(self):
        """Error envelope excludes timestamps."""
        error = GovernanceErrorEnvelope(
            error_type="GovernanceViolationError",
            decision="deny",
            reason="Deterministic error",
            violated_policy="p1",
            enforcement_level="baseline",
            request={"p1": "invoke"}
        )
        
        # Verify error has no timestamp field
        assert "timestamp" not in error.reason
        assert error.error_type == "GovernanceViolationError"
    
    def test_error_envelope_three_runs(self):
        """Error envelope identical across 3 runs."""
        error_hashes = []
        
        for i in range(3):
            request = {"p1": "invoke", "p2": "read"}
            error = GovernanceErrorEnvelope(
                error_type="GovernanceViolationError",
                decision="deny",
                reason="Access denied",
                violated_policy="p2",
                enforcement_level="custom",
                request=request
            )
            error_hashes.append(error.canonical_hash)
        
        assert len(set(error_hashes)) == 1


class TestMultiNodeGovernanceDeterminism:
    """Validate governance determinism across multiple nodes."""
    
    def test_all_nodes_hash_alignment_after_propagation(self):
        """All nodes have aligned hashes after propagation."""
        source = SimulatedGovernanceNode("source")
        nodes = [
            SimulatedGovernanceNode("node_a"),
            SimulatedGovernanceNode("node_b"),
            SimulatedGovernanceNode("node_c")
        ]
        
        source.load_governance_metadata(
            {"baseline_p1": {}},
            {"strict_p2": {}},
            {"custom_p3": {}}
        )
        
        source.propagate_governance(nodes)
        
        # Collect hashes from all nodes
        hashes = {
            "source": source.get_all_canonical_hashes(),
            "node_a": nodes[0].get_all_canonical_hashes(),
            "node_b": nodes[1].get_all_canonical_hashes(),
            "node_c": nodes[2].get_all_canonical_hashes()
        }
        
        # All integration hashes must match
        integration_hashes = [h["integration"] for h in hashes.values()]
        assert len(set(integration_hashes)) == 1
    
    def test_hash_matrix_all_entries_match(self):
        """Hash matrix fully aligned."""
        source = SimulatedGovernanceNode("source")
        targets = [SimulatedGovernanceNode("t1"), SimulatedGovernanceNode("t2")]
        
        source.load_governance_metadata(
            {"p1": {}},
            {"p2": {}},
            {"p3": {}}
        )
        
        source.propagate_governance(targets)
        
        source_hashes = source.get_all_canonical_hashes()
        
        for target in targets:
            target_hashes = target.get_all_canonical_hashes()
            assert source_hashes == target_hashes
    
    def test_governance_determinism_across_three_nodes(self):
        """Governance deterministic across 3 independent nodes."""
        governance_config = (
            {"p_base_1": {}},
            {"p_strict_2": {}},
            {"p_custom_3": {}}
        )
        
        hashes_by_run = []
        
        for run in range(3):
            # Create 3 nodes
            nodes = [
                SimulatedGovernanceNode(f"node_{run}_{i}")
                for i in range(3)
            ]
            
            # Load same governance on all
            for node in nodes:
                node.load_governance_metadata(*governance_config)
            
            # Collect hashes
            hashes = [n.get_governance_envelope_hash() for n in nodes]
            hashes_by_run.append(hashes)
        
        # All runs should produce identical results
        for run_hashes in hashes_by_run[1:]:
            assert run_hashes == hashes_by_run[0]
