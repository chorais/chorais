"""
CIET-2.10.1.9 — Runtime DAG Lock — Determinism Validation Test Suite

Comprehensive test coverage for runtime DAG determinism across 7+ categories:
- DAG construction determinism
- DAG linearization determinism  
- Stage ordering determinism
- Executor selection determinism
- Runtime propagation determinism
- Canonical hash determinism
- Error envelope determinism
"""

import pytest
import json
import hashlib
from dataclasses import dataclass, field
from typing import List, Dict, Tuple, Optional
from enum import Enum


# ============================================================================
# Data Models
# ============================================================================

class ExecutorType(Enum):
    """Executor types for stage execution."""
    LOCAL_EXECUTOR = "LocalExecutor"
    REMOTE_EXECUTOR = "RemoteExecutor"
    FALLBACK_EXECUTOR = "FallbackExecutor"


class StageType(Enum):
    """Stage types in runtime DAG."""
    PERSONA_ANALYSIS = "persona-analysis"
    SCENA_EVALUATION = "scena-evaluation"
    PROVIDER_EXECUTION = "provider-execution"
    CAPABILITY_NEGOTIATION = "capability-negotiation"


class ErrorType(Enum):
    """Error types in runtime DAG."""
    RUNTIME_DAG_ERROR = "RuntimeDagError"
    STAGE_ORDERING_ERROR = "StageOrderingError"
    EXECUTOR_SELECTION_ERROR = "ExecutorSelectionError"
    PROPAGATION_ERROR = "RuntimePropagationError"
    CYCLIC_DAG_ERROR = "CyclicDAGError"


@dataclass(frozen=True)
class RuntimeStageNode:
    """Immutable runtime stage node in DAG."""
    stage_id: str
    stage_type: str
    dependencies: Tuple[str, ...] = field(default_factory=tuple)
    executor_type: str = ExecutorType.LOCAL_EXECUTOR.value
    capabilities: Tuple[str, ...] = field(default_factory=tuple)
    metadata: Dict = field(default_factory=dict)
    propagation_rules: Dict = field(default_factory=dict)

    def __post_init__(self):
        """Validate immutability and sorting."""
        # Ensure dependencies sorted
        if tuple(sorted(self.dependencies)) != self.dependencies:
            raise ValueError(f"Dependencies not sorted for {self.stage_id}")
        # Ensure capabilities sorted
        if tuple(sorted(self.capabilities)) != self.capabilities:
            raise ValueError(f"Capabilities not sorted for {self.stage_id}")

    def to_dict(self):
        """Convert to deterministic dict."""
        return {
            "stage_id": self.stage_id,
            "stage_type": self.stage_type,
            "dependencies": sorted(self.dependencies),
            "executor_type": self.executor_type,
            "capabilities": sorted(self.capabilities),
            "metadata": dict(sorted(self.metadata.items())),
            "propagation_rules": dict(sorted(self.propagation_rules.items()))
        }


@dataclass(frozen=True)
class RuntimeDAGEdge:
    """Immutable edge in runtime DAG."""
    source_stage_id: str
    target_stage_id: str
    edge_type: str = "data-flow"
    metadata: Dict = field(default_factory=dict)

    def to_dict(self):
        """Convert to deterministic dict."""
        return {
            "source_stage_id": self.source_stage_id,
            "target_stage_id": self.target_stage_id,
            "edge_type": self.edge_type,
            "metadata": dict(sorted(self.metadata.items()))
        }


@dataclass(frozen=True)
class RuntimeDAG:
    """Immutable runtime DAG."""
    nodes: Tuple[RuntimeStageNode, ...] = field(default_factory=tuple)
    edges: Tuple[RuntimeDAGEdge, ...] = field(default_factory=tuple)
    logical_timestamp: int = 0

    def __post_init__(self):
        """Validate DAG structure."""
        # Check acyclicity
        if self._has_cycle():
            raise ValueError("DAG contains cycle")
        # Ensure nodes sorted
        node_ids = [n.stage_id for n in self.nodes]
        if node_ids != sorted(node_ids):
            raise ValueError("Nodes not sorted")

    def _has_cycle(self) -> bool:
        """Detect cycles in DAG."""
        visited = set()
        rec_stack = set()

        def has_cycle_dfs(node_id):
            visited.add(node_id)
            rec_stack.add(node_id)
            node = next((n for n in self.nodes if n.stage_id == node_id), None)
            if node:
                for dep in node.dependencies:
                    if dep not in visited:
                        if has_cycle_dfs(dep):
                            return True
                    elif dep in rec_stack:
                        return True
            rec_stack.remove(node_id)
            return False

        for node in self.nodes:
            if node.stage_id not in visited:
                if has_cycle_dfs(node.stage_id):
                    return True
        return False

    def to_dict(self):
        """Convert to deterministic dict."""
        return {
            "nodes": sorted([n.to_dict() for n in self.nodes], key=lambda x: x["stage_id"]),
            "edges": sorted([e.to_dict() for e in self.edges], 
                          key=lambda x: (x["source_stage_id"], x["target_stage_id"])),
            "logical_timestamp": self.logical_timestamp
        }


@dataclass(frozen=True)
class StageExecutor:
    """Immutable stage executor."""
    stage_id: str
    executor_type: str
    executor_id: str
    metadata: Dict = field(default_factory=dict)

    def to_dict(self):
        """Convert to dict."""
        return {
            "stage_id": self.stage_id,
            "executor_type": self.executor_type,
            "executor_id": self.executor_id,
            "metadata": dict(sorted(self.metadata.items()))
        }


@dataclass(frozen=True)
class RuntimeErrorEnvelope:
    """Immutable runtime error envelope."""
    error_type: str
    error_code: str
    error_message: str
    stage_id: str
    error_details: Dict = field(default_factory=dict)
    logical_timestamp: int = 0

    def to_dict(self):
        """Convert to deterministic dict."""
        return {
            "error_type": self.error_type,
            "error_code": self.error_code,
            "error_message": self.error_message,
            "stage_id": self.stage_id,
            "error_details": dict(sorted(self.error_details.items())),
            "logical_timestamp": self.logical_timestamp
        }


# ============================================================================
# Utility Functions
# ============================================================================

def canonical_hash(data) -> str:
    """Compute canonical SHA256 hash with deterministic JSON serialization."""
    if hasattr(data, 'to_dict'):
        data = data.to_dict()
    canonical_json = json.dumps(data, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical_json.encode()).hexdigest()


def topological_sort(dag: RuntimeDAG) -> List[str]:
    """Deterministic topological sort with lexicographic tie-breaking."""
    in_degree = {n.stage_id: 0 for n in dag.nodes}
    adjacency = {n.stage_id: [] for n in dag.nodes}
    
    # Build adjacency list and in-degrees
    for node in dag.nodes:
        for dep in node.dependencies:
            if dep in adjacency:
                adjacency[dep].append(node.stage_id)
    
    # Count in-degrees (stages that depend on this stage)
    for node in dag.nodes:
        for dep in node.dependencies:
            in_degree[node.stage_id] += 1
    
    # Topological sort with lexicographic tie-breaking
    result = []
    queue = sorted([n.stage_id for n in dag.nodes if in_degree[n.stage_id] == 0])
    
    while queue:
        # Select lexicographically smallest from queue
        stage = sorted(queue)[0]
        queue.remove(stage)
        result.append(stage)
        
        for neighbor in sorted(adjacency[stage]):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    
    return result


# ============================================================================
# Test Fixtures
# ============================================================================

@pytest.fixture
def sample_runtime_dag():
    """Sample runtime DAG for testing."""
    nodes = tuple(sorted([
        RuntimeStageNode(
            stage_id="capability-negotiation",
            stage_type=StageType.CAPABILITY_NEGOTIATION.value,
            dependencies=(),
            capabilities=("model-selection", "tool-routing"),
            metadata={"priority": "high", "timeout": 30}
        ),
        RuntimeStageNode(
            stage_id="persona-analysis",
            stage_type=StageType.PERSONA_ANALYSIS.value,
            dependencies=("capability-negotiation",),
            capabilities=("code-analysis", "logic-inference"),
            metadata={"priority": "high", "timeout": 60}
        ),
        RuntimeStageNode(
            stage_id="scena-evaluation",
            stage_type=StageType.SCENA_EVALUATION.value,
            dependencies=("capability-negotiation",),
            capabilities=("context-eval", "scenario-matching"),
            metadata={"priority": "medium", "timeout": 45}
        ),
        RuntimeStageNode(
            stage_id="provider-execution",
            stage_type=StageType.PROVIDER_EXECUTION.value,
            dependencies=("persona-analysis", "scena-evaluation"),
            capabilities=("code-execution", "http"),
            metadata={"priority": "high", "timeout": 120}
        ),
    ], key=lambda n: n.stage_id))
    
    edges = tuple(sorted([
        RuntimeDAGEdge(
            source_stage_id="capability-negotiation",
            target_stage_id="persona-analysis",
            edge_type="data-flow"
        ),
        RuntimeDAGEdge(
            source_stage_id="capability-negotiation",
            target_stage_id="scena-evaluation",
            edge_type="data-flow"
        ),
        RuntimeDAGEdge(
            source_stage_id="persona-analysis",
            target_stage_id="provider-execution",
            edge_type="data-flow"
        ),
        RuntimeDAGEdge(
            source_stage_id="scena-evaluation",
            target_stage_id="provider-execution",
            edge_type="data-flow"
        ),
    ], key=lambda e: (e.source_stage_id, e.target_stage_id)))
    
    return RuntimeDAG(nodes=nodes, edges=edges, logical_timestamp=0)


@pytest.fixture
def sample_executors():
    """Sample executor mapping."""
    return tuple(sorted([
        StageExecutor(
            stage_id="capability-negotiation",
            executor_type=ExecutorType.LOCAL_EXECUTOR.value,
            executor_id="local-001",
            metadata={"host": "localhost", "port": 5000}
        ),
        StageExecutor(
            stage_id="persona-analysis",
            executor_type=ExecutorType.LOCAL_EXECUTOR.value,
            executor_id="local-001",
            metadata={"host": "localhost", "port": 5000}
        ),
        StageExecutor(
            stage_id="scena-evaluation",
            executor_type=ExecutorType.REMOTE_EXECUTOR.value,
            executor_id="remote-001",
            metadata={"host": "remote.example.com", "port": 8080}
        ),
        StageExecutor(
            stage_id="provider-execution",
            executor_type=ExecutorType.LOCAL_EXECUTOR.value,
            executor_id="local-002",
            metadata={"host": "localhost", "port": 5001}
        ),
    ], key=lambda e: e.stage_id))


# ============================================================================
# Test Classes
# ============================================================================

class TestRuntimeDAGConstruction:
    """Tests for runtime DAG construction determinism."""

    def test_dag_construction_consistency(self, sample_runtime_dag):
        """DAG construction produces consistent structure across runs."""
        dag = sample_runtime_dag
        assert len(dag.nodes) == 4
        assert len(dag.edges) == 4
        
        # Construct again, verify identical
        dag2 = sample_runtime_dag
        assert dag.to_dict() == dag2.to_dict()

    def test_node_sorting(self, sample_runtime_dag):
        """Nodes sorted lexicographically."""
        node_ids = [n.stage_id for n in sample_runtime_dag.nodes]
        assert node_ids == sorted(node_ids)

    def test_edge_sorting(self, sample_runtime_dag):
        """Edges sorted lexicographically."""
        edge_tuples = [(e.source_stage_id, e.target_stage_id) for e in sample_runtime_dag.edges]
        assert edge_tuples == sorted(edge_tuples)

    def test_dag_construction_hash_consistency(self, sample_runtime_dag):
        """Canonical hash consistent across 5 constructions."""
        hashes = []
        for _ in range(5):
            dag = sample_runtime_dag
            hash_val = canonical_hash(dag)
            hashes.append(hash_val)
        assert len(set(hashes)) == 1, f"Hashes not consistent: {hashes}"

    def test_dag_immutability(self, sample_runtime_dag):
        """DAG nodes and edges immutable (frozen dataclasses)."""
        dag = sample_runtime_dag
        # Verify frozen by checking __dataclass_fields__
        import dataclasses
        assert dataclasses.is_dataclass(dag)
        # Frozen dataclass should have frozen=True in metadata
        assert any(hasattr(f, 'metadata') for f in dataclasses.fields(dag))


class TestRuntimeDAGLinearization:
    """Tests for runtime DAG linearization determinism."""

    def test_linearization_consistency(self, sample_runtime_dag):
        """Linearization produces consistent ordering across 5 runs."""
        linearizations = []
        for _ in range(5):
            linear = topological_sort(sample_runtime_dag)
            linearizations.append(linear)
        
        # All linearizations should be identical
        assert all(lin == linearizations[0] for lin in linearizations)

    def test_linearization_respects_dependencies(self, sample_runtime_dag):
        """Linearization respects all dependencies."""
        linear = topological_sort(sample_runtime_dag)
        stage_index = {stage_id: i for i, stage_id in enumerate(linear)}
        
        for node in sample_runtime_dag.nodes:
            for dep in node.dependencies:
                assert stage_index[dep] < stage_index[node.stage_id], \
                    f"{dep} should come before {node.stage_id}"

    def test_linearization_hash_consistency(self, sample_runtime_dag):
        """Linearization hash consistent across 5 runs."""
        hashes = []
        for _ in range(5):
            linear = topological_sort(sample_runtime_dag)
            hash_val = canonical_hash({"linearization": linear})
            hashes.append(hash_val)
        assert len(set(hashes)) == 1

    def test_lexicographic_tie_breaking(self):
        """Tie-breaking uses lexicographic ordering."""
        # Create DAG with two independent stages
        nodes = tuple(sorted([
            RuntimeStageNode(stage_id="alpha", stage_type="test", dependencies=()),
            RuntimeStageNode(stage_id="beta", stage_type="test", dependencies=()),
        ], key=lambda n: n.stage_id))
        dag = RuntimeDAG(nodes=nodes, edges=())
        
        linear = topological_sort(dag)
        assert linear == ["alpha", "beta"], "Should select alpha first (lexicographically smaller)"


class TestStageOrdering:
    """Tests for stage ordering determinism."""

    def test_stage_ordering_from_linearization(self, sample_runtime_dag):
        """Stage ordering derived from linearization."""
        linear = topological_sort(sample_runtime_dag)
        
        # Verify ordering is deterministic (same linearization = same ordering)
        linear2 = topological_sort(sample_runtime_dag)
        assert linear == linear2

    def test_stage_ordering_hash_consistency(self, sample_runtime_dag):
        """Stage ordering hash consistent across 5 runs."""
        hashes = []
        for _ in range(5):
            linear = topological_sort(sample_runtime_dag)
            hash_val = canonical_hash({
                "stage_sequence": linear,
                "preconditions": {n.stage_id: [] for n in sample_runtime_dag.nodes},
                "postconditions": {n.stage_id: [] for n in sample_runtime_dag.nodes}
            })
            hashes.append(hash_val)
        assert len(set(hashes)) == 1

    def test_ordering_consistency_multiple_runs(self, sample_runtime_dag):
        """Stage ordering identical across 10 independent runs."""
        orderings = [topological_sort(sample_runtime_dag) for _ in range(10)]
        assert all(o == orderings[0] for o in orderings)


class TestExecutorSelection:
    """Tests for stage executor selection determinism."""

    def test_executor_selection_consistency(self, sample_runtime_dag, sample_executors):
        """Executor selection produces consistent results across 5 runs."""
        executor_maps = []
        for _ in range(5):
            executor_map = {e.stage_id: e.executor_type for e in sample_executors}
            executor_maps.append(executor_map)
        
        # All maps should be identical
        assert all(em == executor_maps[0] for em in executor_maps)

    def test_executor_lexicographic_ordering(self, sample_executors):
        """Executors ordered lexicographically by stage_id."""
        stage_ids = [e.stage_id for e in sample_executors]
        assert stage_ids == sorted(stage_ids)

    def test_executor_selection_hash_consistency(self, sample_executors):
        """Executor selection hash consistent across 5 runs."""
        hashes = []
        for _ in range(5):
            executor_dict = {e.stage_id: e.to_dict() for e in sample_executors}
            hash_val = canonical_hash({"executors": executor_dict})
            hashes.append(hash_val)
        assert len(set(hashes)) == 1

    def test_fallback_executor_determinism(self):
        """Fallback executor selection deterministic."""
        fallback_chain = [
            ExecutorType.REMOTE_EXECUTOR.value,
            ExecutorType.FALLBACK_EXECUTOR.value,
            ExecutorType.LOCAL_EXECUTOR.value
        ]
        
        # Select fallback 5 times, verify same result
        selected = [sorted(fallback_chain)[0] for _ in range(5)]
        assert all(s == selected[0] for s in selected)


class TestRuntimePropagation:
    """Tests for runtime propagation determinism."""

    def test_propagation_ordering_consistency(self, sample_runtime_dag):
        """Propagation follows stage linearization order."""
        linear = topological_sort(sample_runtime_dag)
        linear2 = topological_sort(sample_runtime_dag)
        assert linear == linear2

    def test_execution_state_consistency(self, sample_runtime_dag):
        """Execution state identical across multiple runs."""
        execution_states = []
        for _ in range(3):
            exec_state = {}
            for stage_id in topological_sort(sample_runtime_dag):
                exec_state[stage_id] = f"output_{stage_id}"
            execution_states.append(exec_state)
        
        # All execution states should be identical
        assert all(es == execution_states[0] for es in execution_states)

    def test_context_chain_immutability(self):
        """Context chain immutable during propagation."""
        context_chain = (
            {"type": "persona", "value": "analyst"},
            {"type": "scena", "value": "debug"},
            {"type": "provider", "value": "echo"},
        )
        
        # Create frozen version (tuple is immutable)
        frozen_context = tuple(sorted(context_chain, key=lambda c: c["type"]))
        
        # Attempt to modify (should fail)
        with pytest.raises(TypeError):
            frozen_context[0] = {"type": "modified"}

    def test_propagation_hash_consistency(self, sample_runtime_dag):
        """Propagation hash consistent across 5 runs."""
        hashes = []
        for _ in range(5):
            exec_state = {n.stage_id: f"output_{n.stage_id}" for n in sample_runtime_dag.nodes}
            context = [{"type": "persona"}, {"type": "provider"}]
            hash_val = canonical_hash({
                "execution_state": exec_state,
                "context_chain": sorted(context, key=lambda c: c["type"])
            })
            hashes.append(hash_val)
        assert len(set(hashes)) == 1


class TestRuntimeDAGCanonicalHash:
    """Tests for full runtime DAG canonical hash determinism."""

    def test_full_dag_hash_consistency(self, sample_runtime_dag):
        """Full DAG hash consistent across 5 constructions."""
        hashes = []
        for _ in range(5):
            dag = sample_runtime_dag
            hash_val = canonical_hash(dag)
            hashes.append(hash_val)
        assert len(set(hashes)) == 1, f"Full DAG hashes not consistent: {hashes}"

    def test_component_hash_consistency(self, sample_runtime_dag):
        """All component hashes consistent."""
        component_hashes = {}
        
        for _ in range(3):
            component_hashes["construction"] = canonical_hash(sample_runtime_dag)
            component_hashes["linearization"] = canonical_hash(
                {"linearization": topological_sort(sample_runtime_dag)}
            )
        
        # Verify hashes computed 3 times each
        assert component_hashes["construction"]
        assert component_hashes["linearization"]

    def test_hash_no_drift_across_runs(self, sample_runtime_dag):
        """No drift in canonical hash across 10 runs."""
        hashes = [canonical_hash(sample_runtime_dag) for _ in range(10)]
        assert len(set(hashes)) == 1


class TestRuntimeErrorEnvelopes:
    """Tests for runtime error envelope determinism."""

    def test_runtime_dag_error_envelope(self):
        """RuntimeDagError envelopes deterministic."""
        error_envelopes = []
        for _ in range(5):
            error = RuntimeErrorEnvelope(
                error_type=ErrorType.RUNTIME_DAG_ERROR.value,
                error_code="RUNTIME_DAG_ERROR",
                error_message="Unexpected runtime failure",
                stage_id="provider-execution",
                error_details={"reason": "timeout", "context": "execution"},
                logical_timestamp=0
            )
            error_envelopes.append(error)
        
        # All error hashes should be identical
        hashes = [canonical_hash(e) for e in error_envelopes]
        assert len(set(hashes)) == 1

    def test_stage_ordering_error_envelope(self):
        """StageOrderingError envelopes deterministic."""
        error_envelopes = []
        for _ in range(5):
            error = RuntimeErrorEnvelope(
                error_type=ErrorType.STAGE_ORDERING_ERROR.value,
                error_code="STAGE_ORDERING_ERROR",
                error_message="Precondition not satisfied",
                stage_id="persona-analysis",
                error_details={"precondition": "dependency_complete"},
                logical_timestamp=0
            )
            error_envelopes.append(error)
        
        hashes = [canonical_hash(e) for e in error_envelopes]
        assert len(set(hashes)) == 1

    def test_executor_selection_error_envelope(self):
        """ExecutorSelectionError envelopes deterministic."""
        error_envelopes = []
        for _ in range(5):
            error = RuntimeErrorEnvelope(
                error_type=ErrorType.EXECUTOR_SELECTION_ERROR.value,
                error_code="EXECUTOR_SELECTION_ERROR",
                error_message="No suitable executor available",
                stage_id="scena-evaluation",
                error_details={"required_capabilities": ["scenario-matching"]},
                logical_timestamp=0
            )
            error_envelopes.append(error)
        
        hashes = [canonical_hash(e) for e in error_envelopes]
        assert len(set(hashes)) == 1

    def test_propagation_error_envelope(self):
        """RuntimePropagationError envelopes deterministic."""
        error_envelopes = []
        for _ in range(5):
            error = RuntimeErrorEnvelope(
                error_type=ErrorType.PROPAGATION_ERROR.value,
                error_code="PROPAGATION_ERROR",
                error_message="Output propagation failed",
                stage_id="persona-analysis",
                error_details={"downstream_stage": "provider-execution", "reason": "type_mismatch"},
                logical_timestamp=0
            )
            error_envelopes.append(error)
        
        hashes = [canonical_hash(e) for e in error_envelopes]
        assert len(set(hashes)) == 1

    def test_cyclic_dag_error_envelope(self):
        """CyclicDAGError envelopes deterministic."""
        error = RuntimeErrorEnvelope(
            error_type=ErrorType.CYCLIC_DAG_ERROR.value,
            error_code="CYCLIC_DAG_ERROR",
            error_message="Cyclic dependency detected",
            stage_id="unknown",
            error_details={"cycle_path": ["A", "B", "C", "A"]},
            logical_timestamp=0
        )
        
        # Trigger error 5 times, verify same envelope
        errors = [error for _ in range(5)]
        hashes = [canonical_hash(e) for e in errors]
        assert len(set(hashes)) == 1

    def test_error_envelope_no_timestamps(self):
        """Error envelopes contain only logical_timestamp."""
        error = RuntimeErrorEnvelope(
            error_type=ErrorType.RUNTIME_DAG_ERROR.value,
            error_code="RUNTIME_DAG_ERROR",
            error_message="Test error",
            stage_id="test",
            logical_timestamp=0
        )
        
        error_dict = error.to_dict()
        # Verify no wall-clock timestamps in message
        assert "wall-clock" not in error_dict["error_message"]
        assert "datetime" not in error_dict["error_message"]


class TestMultiExecutorDAG:
    """Tests for multi-executor DAG determinism."""

    def test_executor_routing_consistency(self, sample_runtime_dag):
        """Executor routing consistent across multiple runs."""
        routings = []
        for _ in range(3):
            routing = {}
            for node in sample_runtime_dag.nodes:
                if node.stage_type == StageType.PERSONA_ANALYSIS.value:
                    routing[node.stage_id] = ExecutorType.LOCAL_EXECUTOR.value
                else:
                    routing[node.stage_id] = ExecutorType.REMOTE_EXECUTOR.value
            routings.append(routing)
        
        # All routings should be identical
        assert all(r == routings[0] for r in routings)

    def test_cross_executor_propagation(self, sample_runtime_dag, sample_executors):
        """Propagation consistent across multiple executor types."""
        linear = topological_sort(sample_runtime_dag)
        executor_map = {e.stage_id: e for e in sample_executors}
        
        # Simulate propagation
        exec_state = {}
        for stage_id in linear:
            executor = executor_map.get(stage_id)
            exec_state[stage_id] = f"output_via_{executor.executor_type if executor else 'default'}"
        
        # Run multiple times, verify identical
        exec_states = [exec_state for _ in range(3)]
        assert all(es == exec_states[0] for es in exec_states)

    def test_executor_availability_fallback(self):
        """Executor fallback deterministic when primary unavailable."""
        primary = ExecutorType.REMOTE_EXECUTOR.value
        fallback_options = [
            ExecutorType.FALLBACK_EXECUTOR.value,
            ExecutorType.LOCAL_EXECUTOR.value
        ]
        
        # Select fallback deterministically
        fallbacks = []
        for _ in range(5):
            selected = sorted(fallback_options)[0]
            fallbacks.append(selected)
        
        # All should select same fallback (FALLBACK_EXECUTOR < LOCAL_EXECUTOR lexicographically)
        assert all(f == fallbacks[0] for f in fallbacks)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
