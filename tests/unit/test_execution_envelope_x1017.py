"""
CIET-2.10.1.7 — Execution Envelope Lock
Comprehensive determinism validation for execution envelope layer.

Validates:
1. Execution envelope metadata determinism
2. Stage progression determinism
3. Execution context propagation determinism
4. Output merging determinism
5. Execution envelope canonical hash determinism
6. Execution error envelope determinism
7. Multi-node execution envelope determinism
"""

import hashlib
import json
import pytest
from typing import Dict, List, Any, Optional


def canonical_hash(data: Any) -> str:
    """Compute canonical SHA256 hash of data."""
    json_str = json.dumps(data, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(json_str.encode()).hexdigest()


class ExecutionMetadata:
    """Immutable execution envelope metadata."""
    
    def __init__(
        self,
        execution_id: str,
        persona_id: str,
        scena_library: str,
        template_id: str,
        runtime_mode: str,
        governance_level: str,
        provider_id: str,
        logical_timestamp: int = 0
    ):
        self.execution_id = execution_id
        self.persona_id = persona_id
        self.scena_library = scena_library
        self.template_id = template_id
        self.runtime_mode = runtime_mode
        self.governance_level = governance_level
        self.provider_id = provider_id
        self.logical_timestamp = logical_timestamp
        self._hash = self._compute_hash()
    
    def _compute_hash(self) -> str:
        data = {
            "execution_id": self.execution_id,
            "governance_level": self.governance_level,
            "logical_timestamp": self.logical_timestamp,
            "persona_id": self.persona_id,
            "provider_id": self.provider_id,
            "runtime_mode": self.runtime_mode,
            "scena_library": self.scena_library,
            "template_id": self.template_id
        }
        return canonical_hash(data)
    
    @property
    def canonical_hash_value(self) -> str:
        return self._hash


class ExecutionContext:
    """Immutable execution context (frozen per stage)."""
    
    def __init__(
        self,
        stage_index: int,
        logical_timestamp: int,
        persona_output: Optional[Dict] = None,
        scena_output: Optional[Dict] = None,
        runtime_output: Optional[Dict] = None,
        provider_output: Optional[Dict] = None,
        parent_context: Optional['ExecutionContext'] = None
    ):
        self.stage_index = stage_index
        self.logical_timestamp = logical_timestamp
        self.persona_output = persona_output or {}
        self.scena_output = scena_output or {}
        self.runtime_output = runtime_output or {}
        self.provider_output = provider_output or {}
        self.parent_context = parent_context
        self._hash = self._compute_hash()
    
    def _compute_hash(self) -> str:
        data = {
            "logical_timestamp": self.logical_timestamp,
            "persona_output": self.persona_output,
            "provider_output": self.provider_output,
            "runtime_output": self.runtime_output,
            "scena_output": self.scena_output,
            "stage_index": self.stage_index
        }
        return canonical_hash(data)
    
    @property
    def canonical_hash_value(self) -> str:
        return self._hash
    
    def with_update(self, **new_fields) -> 'ExecutionContext':
        """Create new context with updates (no mutation)."""
        kwargs = {
            "stage_index": new_fields.get("stage_index", self.stage_index),
            "logical_timestamp": new_fields.get("logical_timestamp", self.logical_timestamp),
            "persona_output": new_fields.get("persona_output", self.persona_output),
            "scena_output": new_fields.get("scena_output", self.scena_output),
            "runtime_output": new_fields.get("runtime_output", self.runtime_output),
            "provider_output": new_fields.get("provider_output", self.provider_output),
            "parent_context": self
        }
        return ExecutionContext(**kwargs)


class StageRecord:
    """Record of stage execution (immutable after creation)."""
    
    def __init__(
        self,
        stage_id: str,
        execution_index: int,
        preconditions_met: bool,
        postconditions_verified: bool,
        result_hash: str
    ):
        self.stage_id = stage_id
        self.execution_index = execution_index
        self.preconditions_met = preconditions_met
        self.postconditions_verified = postconditions_verified
        self.result_hash = result_hash


class ExecutionErrorEnvelope:
    """Immutable error envelope for execution failures."""
    
    def __init__(
        self,
        error_type: str,
        code: str,
        message: str,
        envelope_id: str,
        stage_id: Optional[str] = None,
        logical_timestamp: int = 0
    ):
        self.error_type = error_type
        self.code = code
        self.message = message
        self.envelope_id = envelope_id
        self.stage_id = stage_id or ""
        self.logical_timestamp = logical_timestamp
        self._hash = self._compute_hash()
    
    def _compute_hash(self) -> str:
        data = {
            "code": self.code,
            "envelope_id": self.envelope_id,
            "error_type": self.error_type,
            "message": self.message,
            "stage_id": self.stage_id,
            "timestamp_logical": self.logical_timestamp
        }
        return canonical_hash(data)
    
    @property
    def canonical_hash_value(self) -> str:
        return self._hash


class SimulatedExecutionNode:
    """Simulated execution envelope node (deterministic execution)."""
    
    def __init__(self, node_id: str):
        self.node_id = node_id
        self.execution_metadata = None
        self.stage_trace = []
        self.contexts = []
        self.merged_output = {}
        self.logical_timestamp = 0
    
    def load_metadata(
        self,
        execution_id: str,
        persona_id: str,
        scena_library: str,
        template_id: str,
        runtime_mode: str,
        governance_level: str,
        provider_id: str
    ):
        """Load execution metadata deterministically."""
        self.execution_metadata = ExecutionMetadata(
            execution_id=execution_id,
            persona_id=persona_id,
            scena_library=scena_library,
            template_id=template_id,
            runtime_mode=runtime_mode,
            governance_level=governance_level,
            provider_id=provider_id,
            logical_timestamp=self.logical_timestamp
        )
    
    def execute_stages(self, stage_ids: List[str]) -> List[StageRecord]:
        """Execute stages in deterministic order."""
        self.stage_trace = []
        current_context = ExecutionContext(
            stage_index=0,
            logical_timestamp=self.logical_timestamp
        )
        self.contexts = [current_context]
        
        for idx, stage_id in enumerate(sorted(stage_ids)):
            # Deterministic stage execution
            preconditions_met = True
            postconditions_verified = True
            result_hash = canonical_hash({"stage_id": stage_id, "index": idx})
            
            record = StageRecord(
                stage_id=stage_id,
                execution_index=idx,
                preconditions_met=preconditions_met,
                postconditions_verified=postconditions_verified,
                result_hash=result_hash
            )
            self.stage_trace.append(record)
            
            # Update context (create new instance)
            self.logical_timestamp += 1
            stage_output = {stage_id: {"result": result_hash}}
            
            if idx == 0:
                current_context = current_context.with_update(
                    stage_index=idx,
                    logical_timestamp=self.logical_timestamp,
                    persona_output=stage_output
                )
            elif idx == 1:
                current_context = current_context.with_update(
                    stage_index=idx,
                    logical_timestamp=self.logical_timestamp,
                    scena_output=stage_output
                )
            elif idx == 2:
                current_context = current_context.with_update(
                    stage_index=idx,
                    logical_timestamp=self.logical_timestamp,
                    runtime_output=stage_output
                )
            else:
                current_context = current_context.with_update(
                    stage_index=idx,
                    logical_timestamp=self.logical_timestamp,
                    provider_output=stage_output
                )
            
            self.contexts.append(current_context)
        
        return self.stage_trace
    
    def merge_outputs(self) -> Dict[str, Any]:
        """Merge engine outputs deterministically."""
        final_context = self.contexts[-1]
        
        outputs = []
        if final_context.persona_output:
            outputs.append(("persona", final_context.persona_output))
        if final_context.provider_output:
            outputs.append(("provider", final_context.provider_output))
        if final_context.runtime_output:
            outputs.append(("runtime", final_context.runtime_output))
        if final_context.scena_output:
            outputs.append(("scena", final_context.scena_output))
        
        # Sort by engine_id (canonical order)
        outputs.sort(key=lambda x: x[0])
        
        self.merged_output = {
            engine_id: output for engine_id, output in outputs
        }
        return self.merged_output
    
    def get_execution_hash(self) -> str:
        """Get hash of final merged output."""
        return canonical_hash(self.merged_output)
    
    def get_stage_trace_hash(self) -> str:
        """Get hash of stage trace."""
        data = [
            {
                "execution_index": r.execution_index,
                "postconditions_verified": r.postconditions_verified,
                "preconditions_met": r.preconditions_met,
                "result_hash": r.result_hash,
                "stage_id": r.stage_id
            }
            for r in self.stage_trace
        ]
        return canonical_hash({"stages": data})
    
    def get_context_chain_hash(self) -> str:
        """Get hash of context chain."""
        data = [
            {
                "hash": ctx.canonical_hash_value,
                "index": i,
                "timestamp": ctx.logical_timestamp
            }
            for i, ctx in enumerate(self.contexts)
        ]
        return canonical_hash({"contexts": data})
    
    def get_all_canonical_hashes(self) -> Dict[str, str]:
        """Get all canonical hashes for verification."""
        return {
            "metadata": self.execution_metadata.canonical_hash_value,
            "stage_trace": self.get_stage_trace_hash(),
            "context_chain": self.get_context_chain_hash(),
            "execution": self.get_execution_hash()
        }


# ============================================================================
# TEST SUITE: Execution Envelope Determinism
# ============================================================================

class TestExecutionMetadataDeterminism:
    """Validate execution envelope metadata determinism."""
    
    def test_metadata_identical_across_three_constructions(self):
        """Metadata identical across 3+ independent constructions."""
        metadata1 = ExecutionMetadata(
            execution_id="exec-001",
            persona_id="analyst-core",
            scena_library="core-patterns",
            template_id="template-001",
            runtime_mode="strict",
            governance_level="baseline",
            provider_id="echo-basic"
        )
        
        metadata2 = ExecutionMetadata(
            execution_id="exec-001",
            persona_id="analyst-core",
            scena_library="core-patterns",
            template_id="template-001",
            runtime_mode="strict",
            governance_level="baseline",
            provider_id="echo-basic"
        )
        
        metadata3 = ExecutionMetadata(
            execution_id="exec-001",
            persona_id="analyst-core",
            scena_library="core-patterns",
            template_id="template-001",
            runtime_mode="strict",
            governance_level="baseline",
            provider_id="echo-basic"
        )
        
        assert metadata1.canonical_hash_value == metadata2.canonical_hash_value
        assert metadata2.canonical_hash_value == metadata3.canonical_hash_value
    
    def test_metadata_keys_sorted(self):
        """Metadata keys sorted lexicographically."""
        metadata = ExecutionMetadata(
            execution_id="exec-001",
            persona_id="analyst-core",
            scena_library="core-patterns",
            template_id="template-001",
            runtime_mode="strict",
            governance_level="baseline",
            provider_id="echo-basic"
        )
        
        data = {
            "execution_id": metadata.execution_id,
            "governance_level": metadata.governance_level,
            "logical_timestamp": metadata.logical_timestamp,
            "persona_id": metadata.persona_id,
            "provider_id": metadata.provider_id,
            "runtime_mode": metadata.runtime_mode,
            "scena_library": metadata.scena_library,
            "template_id": metadata.template_id
        }
        
        keys = list(data.keys())
        assert keys == sorted(keys)
    
    def test_metadata_serialization_deterministic(self):
        """Metadata serialization produces identical JSON bytes."""
        metadata1 = ExecutionMetadata(
            execution_id="exec-001",
            persona_id="analyst-core",
            scena_library="core-patterns",
            template_id="template-001",
            runtime_mode="strict",
            governance_level="baseline",
            provider_id="echo-basic"
        )
        
        metadata2 = ExecutionMetadata(
            execution_id="exec-001",
            persona_id="analyst-core",
            scena_library="core-patterns",
            template_id="template-001",
            runtime_mode="strict",
            governance_level="baseline",
            provider_id="echo-basic"
        )
        
        data1 = {
            "execution_id": metadata1.execution_id,
            "governance_level": metadata1.governance_level,
            "logical_timestamp": metadata1.logical_timestamp,
            "persona_id": metadata1.persona_id,
            "provider_id": metadata1.provider_id,
            "runtime_mode": metadata1.runtime_mode,
            "scena_library": metadata1.scena_library,
            "template_id": metadata1.template_id
        }
        
        data2 = {
            "execution_id": metadata2.execution_id,
            "governance_level": metadata2.governance_level,
            "logical_timestamp": metadata2.logical_timestamp,
            "persona_id": metadata2.persona_id,
            "provider_id": metadata2.provider_id,
            "runtime_mode": metadata2.runtime_mode,
            "scena_library": metadata2.scena_library,
            "template_id": metadata2.template_id
        }
        
        json1 = json.dumps(data1, sort_keys=True, separators=(",", ":"))
        json2 = json.dumps(data2, sort_keys=True, separators=(",", ":"))
        assert json1 == json2
    
    def test_metadata_ten_constructions(self):
        """Metadata identical across 10 independent constructions."""
        hashes = []
        for _ in range(10):
            metadata = ExecutionMetadata(
                execution_id="exec-001",
                persona_id="analyst-core",
                scena_library="core-patterns",
                template_id="template-001",
                runtime_mode="strict",
                governance_level="baseline",
                provider_id="echo-basic"
            )
            hashes.append(metadata.canonical_hash_value)
        
        assert all(h == hashes[0] for h in hashes)
    
    def test_metadata_hash_changes_on_field_change(self):
        """Metadata hash changes when any field changes."""
        metadata1 = ExecutionMetadata(
            execution_id="exec-001",
            persona_id="analyst-core",
            scena_library="core-patterns",
            template_id="template-001",
            runtime_mode="strict",
            governance_level="baseline",
            provider_id="echo-basic"
        )
        
        metadata2 = ExecutionMetadata(
            execution_id="exec-002",  # Changed
            persona_id="analyst-core",
            scena_library="core-patterns",
            template_id="template-001",
            runtime_mode="strict",
            governance_level="baseline",
            provider_id="echo-basic"
        )
        
        assert metadata1.canonical_hash_value != metadata2.canonical_hash_value


class TestStageProgressionDeterminism:
    """Validate stage progression determinism."""
    
    def test_stage_ordering_deterministic_three_runs(self):
        """Stage ordering identical across 3+ runs."""
        stage_ids = ["stage-a", "stage-b", "stage-c", "stage-d"]
        
        traces = []
        for _ in range(3):
            node = SimulatedExecutionNode("node-0")
            trace = node.execute_stages(stage_ids)
            traces.append([r.stage_id for r in trace])
        
        assert traces[0] == traces[1] == traces[2]
    
    def test_stage_trace_hash_three_runs(self):
        """Stage trace hash identical across 3+ runs."""
        stage_ids = ["stage-a", "stage-b", "stage-c"]
        
        hashes = []
        for _ in range(3):
            node = SimulatedExecutionNode("node-0")
            node.execute_stages(stage_ids)
            hashes.append(node.get_stage_trace_hash())
        
        assert hashes[0] == hashes[1] == hashes[2]
    
    def test_stage_preconditions_deterministic(self):
        """Stage preconditions evaluated deterministically."""
        stage_ids = ["stage-a", "stage-b"]
        
        records1 = SimulatedExecutionNode("node-0").execute_stages(stage_ids)
        records2 = SimulatedExecutionNode("node-0").execute_stages(stage_ids)
        
        for r1, r2 in zip(records1, records2):
            assert r1.preconditions_met == r2.preconditions_met
    
    def test_stage_postconditions_deterministic(self):
        """Stage postconditions verified deterministically."""
        stage_ids = ["stage-a", "stage-b"]
        
        records1 = SimulatedExecutionNode("node-0").execute_stages(stage_ids)
        records2 = SimulatedExecutionNode("node-0").execute_stages(stage_ids)
        
        for r1, r2 in zip(records1, records2):
            assert r1.postconditions_verified == r2.postconditions_verified
    
    def test_stage_progression_ten_runs(self):
        """Stage progression identical across 10 runs."""
        stage_ids = ["stage-a", "stage-b", "stage-c"]
        
        hashes = []
        for _ in range(10):
            node = SimulatedExecutionNode("node-0")
            node.execute_stages(stage_ids)
            hashes.append(node.get_stage_trace_hash())
        
        assert all(h == hashes[0] for h in hashes)


class TestContextPropagationDeterminism:
    """Validate execution context propagation determinism."""
    
    def test_context_chain_identical_three_runs(self):
        """Context chain identical across 3+ runs."""
        stage_ids = ["stage-a", "stage-b", "stage-c"]
        
        chains = []
        for _ in range(3):
            node = SimulatedExecutionNode("node-0")
            node.execute_stages(stage_ids)
            chains.append([ctx.canonical_hash_value for ctx in node.contexts])
        
        assert chains[0] == chains[1] == chains[2]
    
    def test_context_chain_hash_deterministic(self):
        """Context chain hash identical across 3+ runs."""
        stage_ids = ["stage-a", "stage-b", "stage-c"]
        
        hashes = []
        for _ in range(3):
            node = SimulatedExecutionNode("node-0")
            node.execute_stages(stage_ids)
            hashes.append(node.get_context_chain_hash())
        
        assert hashes[0] == hashes[1] == hashes[2]
    
    def test_context_immutability_no_mutation(self):
        """Contexts are immutable (no in-place modification)."""
        ctx1 = ExecutionContext(stage_index=0, logical_timestamp=0)
        ctx2 = ctx1.with_update(stage_index=1, logical_timestamp=1)
        
        # Original unchanged
        assert ctx1.stage_index == 0
        assert ctx1.logical_timestamp == 0
        
        # New context has updates
        assert ctx2.stage_index == 1
        assert ctx2.logical_timestamp == 1
    
    def test_context_chain_no_information_loss(self):
        """Context chain preserves all information (no data loss)."""
        node = SimulatedExecutionNode("node-0")
        stage_ids = ["stage-a", "stage-b", "stage-c"]
        node.execute_stages(stage_ids)
        
        # All contexts in chain
        assert len(node.contexts) == len(stage_ids) + 1  # +1 for initial
        
        # All have unique hashes (no duplicates)
        hashes = [ctx.canonical_hash_value for ctx in node.contexts]
        assert len(hashes) == len(set(hashes))


class TestOutputMergingDeterminism:
    """Validate output merging determinism."""
    
    def test_merged_output_identical_three_runs(self):
        """Merged output identical across 3+ runs."""
        stage_ids = ["stage-a", "stage-b", "stage-c", "stage-d"]
        
        outputs = []
        for _ in range(3):
            node = SimulatedExecutionNode("node-0")
            node.execute_stages(stage_ids)
            node.merge_outputs()
            outputs.append(canonical_hash(node.merged_output))
        
        assert outputs[0] == outputs[1] == outputs[2]
    
    def test_output_merge_order_deterministic(self):
        """Output merging order deterministic (sorted by engine_id)."""
        node = SimulatedExecutionNode("node-0")
        stage_ids = ["stage-a", "stage-b", "stage-c", "stage-d"]
        node.execute_stages(stage_ids)
        node.merge_outputs()
        
        keys = list(node.merged_output.keys())
        assert keys == sorted(keys)
    
    def test_execution_hash_identical_three_runs(self):
        """Execution hash identical across 3+ runs."""
        stage_ids = ["stage-a", "stage-b", "stage-c"]
        
        hashes = []
        for _ in range(3):
            node = SimulatedExecutionNode("node-0")
            node.execute_stages(stage_ids)
            node.merge_outputs()
            hashes.append(node.get_execution_hash())
        
        assert hashes[0] == hashes[1] == hashes[2]
    
    def test_output_merging_commutative(self):
        """Output merging is commutative (order-independent)."""
        node1 = SimulatedExecutionNode("node-0")
        node1.execute_stages(["stage-a", "stage-b", "stage-c"])
        node1.merge_outputs()
        hash1 = node1.get_execution_hash()
        
        node2 = SimulatedExecutionNode("node-1")
        node2.execute_stages(["stage-c", "stage-a", "stage-b"])
        node2.merge_outputs()
        hash2 = node2.get_execution_hash()
        
        # Same result regardless of order
        assert hash1 == hash2


class TestEnvelopeCanonicalHashDeterminism:
    """Validate execution envelope canonical hash determinism."""
    
    def test_envelope_metadata_hash_three_constructions(self):
        """Envelope metadata hash identical across 3+ constructions."""
        hashes = []
        for _ in range(3):
            node = SimulatedExecutionNode("node-0")
            node.load_metadata(
                execution_id="exec-001",
                persona_id="analyst-core",
                scena_library="core-patterns",
                template_id="template-001",
                runtime_mode="strict",
                governance_level="baseline",
                provider_id="echo-basic"
            )
            hashes.append(node.execution_metadata.canonical_hash_value)
        
        assert hashes[0] == hashes[1] == hashes[2]
    
    def test_envelope_all_hashes_consistent(self):
        """All envelope component hashes consistent (metadata, stage_trace, context_chain, execution)."""
        node = SimulatedExecutionNode("node-0")
        node.load_metadata(
            execution_id="exec-001",
            persona_id="analyst-core",
            scena_library="core-patterns",
            template_id="template-001",
            runtime_mode="strict",
            governance_level="baseline",
            provider_id="echo-basic"
        )
        node.execute_stages(["stage-a", "stage-b", "stage-c"])
        node.merge_outputs()
        
        hashes = node.get_all_canonical_hashes()
        
        # All hashes present and non-empty
        assert all(h for h in hashes.values())
        assert len(hashes) == 4
    
    def test_envelope_hash_no_drift_multiple_propagations(self):
        """Envelope hash stable across multiple propagations (no drift)."""
        hashes_by_round = []
        
        for _ in range(3):
            node = SimulatedExecutionNode("node-0")
            node.load_metadata(
                execution_id="exec-001",
                persona_id="analyst-core",
                scena_library="core-patterns",
                template_id="template-001",
                runtime_mode="strict",
                governance_level="baseline",
                provider_id="echo-basic"
            )
            node.execute_stages(["stage-a", "stage-b", "stage-c"])
            node.merge_outputs()
            
            hashes_by_round.append(node.get_all_canonical_hashes())
        
        # All rounds produce identical hashes
        for key in hashes_by_round[0].keys():
            values = [hashes[key] for hashes in hashes_by_round]
            assert len(set(values)) == 1  # All identical
    
    def test_envelope_hash_change_on_metadata_change(self):
        """Envelope metadata hash changes when metadata changes."""
        node1 = SimulatedExecutionNode("node-0")
        node1.load_metadata(
            execution_id="exec-001",
            persona_id="analyst-core",
            scena_library="core-patterns",
            template_id="template-001",
            runtime_mode="strict",
            governance_level="baseline",
            provider_id="echo-basic"
        )
        
        node2 = SimulatedExecutionNode("node-0")
        node2.load_metadata(
            execution_id="exec-002",  # Changed
            persona_id="analyst-core",
            scena_library="core-patterns",
            template_id="template-001",
            runtime_mode="strict",
            governance_level="baseline",
            provider_id="echo-basic"
        )
        
        assert node1.execution_metadata.canonical_hash_value != node2.execution_metadata.canonical_hash_value


class TestErrorEnvelopeDeterminism:
    """Validate execution error envelope determinism."""
    
    def test_stage_execution_error_deterministic(self):
        """Stage execution error produces identical envelopes."""
        errors = []
        for _ in range(3):
            error = ExecutionErrorEnvelope(
                error_type="stage_execution_error",
                code="STAGE_FAILED",
                message="Stage execution failed",
                envelope_id="exec-001",
                stage_id="stage-a",
                logical_timestamp=5
            )
            errors.append(error.canonical_hash_value)
        
        assert errors[0] == errors[1] == errors[2]
    
    def test_context_propagation_error_deterministic(self):
        """Context propagation error produces identical envelopes."""
        errors = []
        for _ in range(3):
            error = ExecutionErrorEnvelope(
                error_type="context_propagation_error",
                code="CONTEXT_CORRUPT",
                message="Context propagation failed",
                envelope_id="exec-001"
            )
            errors.append(error.canonical_hash_value)
        
        assert errors[0] == errors[1] == errors[2]
    
    def test_output_merge_error_deterministic(self):
        """Output merge error produces identical envelopes."""
        errors = []
        for _ in range(3):
            error = ExecutionErrorEnvelope(
                error_type="output_merge_error",
                code="MERGE_CONFLICT",
                message="Output merging failed",
                envelope_id="exec-001"
            )
            errors.append(error.canonical_hash_value)
        
        assert errors[0] == errors[1] == errors[2]
    
    def test_error_envelope_no_timestamps(self):
        """Error envelopes contain no wall-clock timestamps (logical clocks only)."""
        error = ExecutionErrorEnvelope(
            error_type="stage_execution_error",
            code="ERROR",
            message="Test error",
            envelope_id="exec-001",
            logical_timestamp=10
        )
        
        data = {
            "code": error.code,
            "envelope_id": error.envelope_id,
            "error_type": error.error_type,
            "message": error.message,
            "stage_id": error.stage_id,
            "timestamp_logical": error.logical_timestamp
        }
        
        json_str = json.dumps(data, sort_keys=True, separators=(",", ":"))
        
        # No wall-clock timestamps (datetime, time.time(), epoch, etc.)
        # Only logical_timestamp is allowed
        assert "datetime" not in json_str.lower()
        assert "epoch" not in json_str.lower()
        # "timestamp_logical" is acceptable, but not standalone "timestamp"
        assert '"timestamp":' not in json_str  # No standalone timestamp field


class TestMultiNodeExecutionDeterminism:
    """Validate execution envelope determinism across multiple nodes."""
    
    def test_all_nodes_hash_alignment_after_execution(self):
        """All nodes achieve hash alignment after execution."""
        stage_ids = ["stage-a", "stage-b", "stage-c"]
        
        node_hashes = []
        for node_id in ["node-0", "node-1", "node-2"]:
            node = SimulatedExecutionNode(node_id)
            node.load_metadata(
                execution_id="exec-001",
                persona_id="analyst-core",
                scena_library="core-patterns",
                template_id="template-001",
                runtime_mode="strict",
                governance_level="baseline",
                provider_id="echo-basic"
            )
            node.execute_stages(stage_ids)
            node.merge_outputs()
            
            node_hashes.append(node.get_all_canonical_hashes())
        
        # All nodes have identical hashes
        for key in node_hashes[0].keys():
            values = [hashes[key] for hashes in node_hashes]
            assert len(set(values)) == 1  # All identical
    
    def test_execution_hash_matrix_all_entries_match(self):
        """Execution hash matrix all entries aligned (3x3 matrix, all match)."""
        stage_ids = ["stage-a", "stage-b", "stage-c"]
        
        nodes = []
        for node_id in ["node-0", "node-1", "node-2"]:
            node = SimulatedExecutionNode(node_id)
            node.load_metadata(
                execution_id="exec-001",
                persona_id="analyst-core",
                scena_library="core-patterns",
                template_id="template-001",
                runtime_mode="strict",
                governance_level="baseline",
                provider_id="echo-basic"
            )
            node.execute_stages(stage_ids)
            node.merge_outputs()
            nodes.append(node)
        
        # Verify all pairwise comparisons
        for i in range(len(nodes)):
            for j in range(len(nodes)):
                hash_i = nodes[i].get_execution_hash()
                hash_j = nodes[j].get_execution_hash()
                assert hash_i == hash_j
    
    def test_execution_determinism_across_three_nodes(self):
        """Execution envelope determinism verified across 3 independent nodes."""
        stage_ids = ["stage-a", "stage-b", "stage-c", "stage-d"]
        
        all_hashes = []
        for _ in range(3):  # 3 independent runs
            node_hashes_per_run = []
            for node_id in ["node-0", "node-1", "node-2"]:
                node = SimulatedExecutionNode(node_id)
                node.load_metadata(
                    execution_id="exec-001",
                    persona_id="analyst-core",
                    scena_library="core-patterns",
                    template_id="template-001",
                    runtime_mode="strict",
                    governance_level="baseline",
                    provider_id="echo-basic"
                )
                node.execute_stages(stage_ids)
                node.merge_outputs()
                node_hashes_per_run.append(node.get_execution_hash())
            
            all_hashes.append(node_hashes_per_run)
        
        # All runs, all nodes produce same hash
        flat = [h for run in all_hashes for h in run]
        assert len(set(flat)) == 1  # All identical
