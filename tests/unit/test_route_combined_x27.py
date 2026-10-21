"""
Unit tests for Route Provenance, Route Registry Bridge, and Route Execution Plan (CEIT‑2.7.1).

Combined test file to efficiently cover remaining routing components.
"""

import pytest
from chorais.routing.route_provenance import (
    ProvenanceLineage,
    ProvenanceBundle,
    RouteProvenanceSealer,
    create_provenance_bundle,
)
from chorais.routing.route_registry_bridge import (
    RegistryProjection,
    RegistryConsistencyReport,
    RouteRegistryBridge,
    create_registry_consistency_report,
)
from chorais.routing.route_execution_plan import (
    ExecutionPhase,
    RouteExecutionPlan,
    RouteExecutionPlanBuilder,
    build_execution_plan,
)
from chorais.routing.route_planner import RoutePlan, RouteNode


class TestProvenanceLineage:
    """Tests for ProvenanceLineage."""
    
    def test_lineage_creation(self):
        """Test creating a lineage entry."""
        lineage = ProvenanceLineage(
            lineage_id="lin-001",
            operation_type="persona_invoke",
            input_hash="abc123",
            output_hash="def456",
            timestamp_utc="2026-07-15T00:00:00Z",
            partition_id="p0",
        )
        
        assert lineage.lineage_id == "lin-001"
        assert lineage.operation_type == "persona_invoke"
        assert lineage.input_hash == "abc123"
    
    def test_lineage_deterministic_hash(self):
        """Test deterministic hashing."""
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


class TestProvenanceBundle:
    """Tests for ProvenanceBundle."""
    
    def test_bundle_creation(self):
        """Test creating a provenance bundle."""
        lin = ProvenanceLineage(
            lineage_id="lin-001",
            operation_type="persona",
            input_hash="abc",
            output_hash="def",
            timestamp_utc="2026-07-15T00:00:00Z",
            partition_id="p0",
        )
        
        bundle = ProvenanceBundle(
            route_id="route-001",
            lineages=(lin,),
            all_lineages_consistent=True,
        )
        
        assert bundle.route_id == "route-001"
        assert len(bundle.lineages) == 1
    
    def test_bundle_integrity_check(self):
        """Test bundle integrity validation."""
        lin = ProvenanceLineage(
            lineage_id="lin-001",
            operation_type="persona",
            input_hash="abc",
            output_hash="def",
            timestamp_utc="2026-07-15T00:00:00Z",
            partition_id="p0",
        )
        
        bundle = ProvenanceBundle(
            route_id="route-001",
            lineages=(lin,),
        )
        
        expected_hash = bundle.canonical_hash()
        assert bundle.validate_integrity(expected_hash)


class TestRouteProvenanceSealer:
    """Tests for RouteProvenanceSealer."""
    
    def test_sealer_creation(self):
        """Test creating a provenance sealer."""
        sealer = RouteProvenanceSealer(provenance_strictness="strict")
        assert sealer.provenance_strictness == "strict"
    
    def test_seal_provenance_empty_traces(self):
        """Test sealing with empty execution traces."""
        sealer = RouteProvenanceSealer()
        
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        bundle = sealer.seal_provenance(plan, [])
        assert bundle.route_id == "route-001"
        assert len(bundle.lineages) == 0
    
    def test_seal_provenance_with_operations(self):
        """Test sealing with operation traces."""
        sealer = RouteProvenanceSealer()
        
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        execution_traces = [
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
        ]
        
        bundle = sealer.seal_provenance(plan, execution_traces)
        assert len(bundle.lineages) == 1
    
    def test_detect_provenance_drift(self):
        """Test provenance drift detection."""
        sealer = RouteProvenanceSealer()
        
        lin = ProvenanceLineage(
            lineage_id="lin-001",
            operation_type="persona",
            input_hash="abc",
            output_hash="def",
            timestamp_utc="2026-07-15T00:00:00Z",
            partition_id="p0",
        )
        
        bundle1 = create_provenance_bundle("route-001", [lin])
        bundle2 = create_provenance_bundle("route-001", [lin])
        
        no_drift, drift_count = sealer.detect_provenance_drift([bundle1, bundle2])
        assert no_drift
        assert drift_count == 0


class TestRegistryProjection:
    """Tests for RegistryProjection."""
    
    def test_projection_creation(self):
        """Test creating a registry projection."""
        projection = RegistryProjection(
            partition_id="p0",
            registry_entries={"key": "value"},
            consistency_token="token-abc",
        )
        
        assert projection.partition_id == "p0"
        assert projection.registry_entries["key"] == "value"


class TestRouteRegistryBridge:
    """Tests for RouteRegistryBridge."""
    
    def test_bridge_creation(self):
        """Test creating a registry bridge."""
        bridge = RouteRegistryBridge(conflict_strategy="consensus-required")
        assert bridge.conflict_strategy == "consensus-required"
    
    def test_check_consistency_all_same(self):
        """Test consistency check when all same."""
        bridge = RouteRegistryBridge()
        
        nodes = (
            RouteNode(partition_id="p0", node_index=0),
            RouteNode(partition_id="p1", node_index=1),
        )
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=2)
        
        registry_state = {
            "partitions": {
                "p0": {"consistency_token": "token-123", "entries": {}},
                "p1": {"consistency_token": "token-123", "entries": {}},
            }
        }
        
        report = bridge.check_registry_consistency(plan, registry_state)
        assert report.consistency_achieved is True
        assert report.conflict_count == 0
    
    def test_check_consistency_diverged(self):
        """Test consistency check when diverged."""
        bridge = RouteRegistryBridge()
        
        nodes = (
            RouteNode(partition_id="p0", node_index=0),
            RouteNode(partition_id="p1", node_index=1),
        )
        plan = RoutePlan(route_id="route-001", nodes=nodes, partition_count=2)
        
        registry_state = {
            "partitions": {
                "p0": {"consistency_token": "token-123", "entries": {}},
                "p1": {"consistency_token": "token-456", "entries": {}},
            }
        }
        
        report = bridge.check_registry_consistency(plan, registry_state)
        assert report.consistency_achieved is False
        assert report.conflict_count > 0
    
    def test_detect_divergence(self):
        """Test registry divergence detection."""
        bridge = RouteRegistryBridge()
        
        proj1 = RegistryProjection(partition_id="p0", consistency_token="token-123")
        proj2 = RegistryProjection(partition_id="p1", consistency_token="token-123")
        
        no_div, div_count = bridge.detect_registry_divergence([proj1, proj2])
        assert no_div
        assert div_count == 0


class TestExecutionPhase:
    """Tests for ExecutionPhase."""
    
    def test_phase_creation(self):
        """Test creating an execution phase."""
        phase = ExecutionPhase(
            phase_name="PERSONA",
            phase_index=0,
            partition_id="p0",
        )
        
        assert phase.phase_name == "PERSONA"
        assert phase.phase_index == 0
        assert phase.partition_id == "p0"
    
    def test_phase_deterministic_hash(self):
        """Test deterministic hashing of phases."""
        phase1 = ExecutionPhase(
            phase_name="PERSONA",
            phase_index=0,
            partition_id="p0",
        )
        phase2 = ExecutionPhase(
            phase_name="PERSONA",
            phase_index=0,
            partition_id="p0",
        )
        
        assert phase1.canonical_hash() == phase2.canonical_hash()


class TestExecutionPlan:
    """Tests for ExecutionPlan."""
    
    def test_plan_creation(self):
        """Test creating an execution plan."""
        phase = ExecutionPhase(phase_name="DISPATCH", phase_index=0)
        plan = RouteExecutionPlan(
            plan_id="plan-001",
            route_id="route-001",
            phases=(phase,),
            partition_count=1,
        )
        
        assert plan.plan_id == "plan-001"
        assert plan.route_id == "route-001"
        assert len(plan.phases) == 1
    
    def test_plan_validation_valid(self):
        """Test validation of valid plan."""
        phase = ExecutionPhase(phase_name="DISPATCH", phase_index=0)
        plan = RouteExecutionPlan(
            plan_id="plan-001",
            route_id="route-001",
            phases=(phase,),
            partition_count=1,
        )
        
        is_valid, errors = plan.validate()
        assert is_valid
    
    def test_plan_validation_empty_id(self):
        """Test validation fails with empty plan_id."""
        plan = RouteExecutionPlan(plan_id="", route_id="route-001")
        is_valid, errors = plan.validate()
        assert not is_valid
    
    def test_plan_validation_sequential_indices(self):
        """Test plan validation for sequential phase indices."""
        phases = (
            ExecutionPhase(phase_name="DISPATCH", phase_index=0),
            ExecutionPhase(phase_name="PERSONA", phase_index=1),
            ExecutionPhase(phase_name="SCENA", phase_index=2),
        )
        plan = RouteExecutionPlan(
            plan_id="plan-001",
            route_id="route-001",
            phases=phases,
            partition_count=1,
        )
        
        is_valid, errors = plan.validate()
        assert is_valid


class TestExecutionPlanBuilder:
    """Tests for RouteExecutionPlanBuilder."""
    
    def test_builder_basic(self):
        """Test basic builder usage."""
        builder = RouteExecutionPlanBuilder()
        plan = (
            builder
            .with_plan_id("plan-001")
            .with_route_id("route-001")
            .with_partition_count(1)
            .add_phase("DISPATCH")
            .add_phase("PERSONA", partition_id="p0")
            .build()
        )
        
        assert plan.plan_id == "plan-001"
        assert len(plan.phases) == 2
    
    def test_builder_with_gates(self):
        """Test builder with various gates enabled."""
        builder = RouteExecutionPlanBuilder()
        plan = (
            builder
            .with_plan_id("plan-001")
            .with_route_id("route-001")
            .enable_determinism_gates(True)
            .enable_replay_equivalence(True)
            .enable_governance_sealing(True)
            .enable_provenance_sealing(True)
            .enable_envelope_sealing(True)
            .with_partition_count(1)
            .add_phase("DISPATCH")
            .build()
        )
        
        assert plan.determinism_gates_enabled is True
        assert plan.replay_equivalence_enabled is True
        assert plan.governance_sealing_enabled is True
        assert plan.provenance_sealing_enabled is True
        assert plan.envelope_sealing_enabled is True


class TestBuildExecutionPlan:
    """Tests for build_execution_plan function."""
    
    def test_build_basic_plan(self):
        """Test building a basic execution plan."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        route_plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=1,
            persona_ir={"type": "default"},
            scena_ir={"type": "linear"},
        )
        
        exec_plan = build_execution_plan(route_plan)
        
        assert exec_plan.route_id == "route-001"
        assert exec_plan.partition_count == 1
        assert len(exec_plan.phases) > 0
    
    def test_build_plan_multi_partition(self):
        """Test building plan for multiple partitions."""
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
        
        assert exec_plan.partition_count == 4
        # Should have phases for each node
        assert len(exec_plan.phases) >= 4
    
    def test_build_plan_with_gates_disabled(self):
        """Test building plan with gates disabled."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        route_plan = RoutePlan(
            route_id="route-001",
            nodes=nodes,
            partition_count=1,
        )
        
        exec_plan = build_execution_plan(
            route_plan,
            enable_determinism_gates=False,
            enable_replay_equivalence=False,
            enable_governance_sealing=False,
            enable_provenance_sealing=False,
        )
        
        assert exec_plan.determinism_gates_enabled is False
        assert exec_plan.replay_equivalence_enabled is False
        assert exec_plan.governance_sealing_enabled is False
        assert exec_plan.provenance_sealing_enabled is False


class TestExecutionPlanCanonical:
    """Tests for canonical properties of execution plans."""
    
    def test_plan_deterministic_hash(self):
        """Test deterministic hashing of plans."""
        nodes = (RouteNode(partition_id="p0", node_index=0),)
        route1 = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        route2 = RoutePlan(route_id="route-001", nodes=nodes, partition_count=1)
        
        plan1 = build_execution_plan(route1)
        plan2 = build_execution_plan(route2)
        
        assert plan1.canonical_hash() == plan2.canonical_hash()
    
    def test_phase_ordering_preserved(self):
        """Test that phase ordering is preserved."""
        phases = (
            ExecutionPhase(phase_name="DISPATCH", phase_index=0),
            ExecutionPhase(phase_name="PERSONA", phase_index=1),
            ExecutionPhase(phase_name="SCENA", phase_index=2),
        )
        
        plan = RouteExecutionPlan(
            plan_id="plan-001",
            route_id="route-001",
            phases=phases,
            partition_count=1,
        )
        
        # Phases should maintain order
        for i, phase in enumerate(plan.phases):
            assert phase.phase_index == i
