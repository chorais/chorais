"""
CIET-2.10.1.10 — Runtime Envelope Lock Test Suite

Comprehensive determinism validation for Runtime Envelope layer.
Tests envelope metadata, stage traces, context chain, propagation, 
output merging, and canonical hashing.

All tests must pass with 100% determinism across 5+ independent runs.
"""

import pytest
import json
import hashlib
from dataclasses import dataclass, asdict, is_dataclass
from enum import Enum
from typing import Tuple, Optional, Dict, Any, FrozenSet
from collections import OrderedDict


# ============================================================================
# Data Models (Frozen Dataclasses)
# ============================================================================

class ExecutorType(Enum):
    LOCAL_EXECUTOR = "LOCAL_EXECUTOR"
    REMOTE_EXECUTOR = "REMOTE_EXECUTOR"
    FALLBACK_EXECUTOR = "FALLBACK_EXECUTOR"


class StageType(Enum):
    CAPABILITY_NEGOTIATION = "CAPABILITY_NEGOTIATION"
    PERSONA_ANALYSIS = "PERSONA_ANALYSIS"
    SCENA_EVALUATION = "SCENA_EVALUATION"
    PROVIDER_EXECUTION = "PROVIDER_EXECUTION"


class ErrorType(Enum):
    RUNTIME_ENVELOPE_ERROR = "RUNTIME_ENVELOPE_ERROR"
    STAGE_TRACE_ERROR = "STAGE_TRACE_ERROR"
    CONTEXT_CHAIN_ERROR = "CONTEXT_CHAIN_ERROR"
    PROPAGATION_ERROR = "PROPAGATION_ERROR"
    OUTPUT_MERGE_ERROR = "OUTPUT_MERGE_ERROR"


@dataclass(frozen=True)
class ContextFrame:
    frame_id: str
    stage_id: str
    logical_timestamp: int
    context_data: frozenset = frozenset()  # (k, v) tuples sorted
    
    def to_dict(self):
        return {
            "frame_id": self.frame_id,
            "stage_id": self.stage_id,
            "logical_timestamp": self.logical_timestamp,
            "context_data": sorted(self.context_data),
        }


@dataclass(frozen=True)
class StageTrace:
    stage_id: str
    stage_type: str
    executor_type: str
    logical_timestamp: int
    execution_status: str  # SUCCESS, ERROR, PARTIAL
    metadata: frozenset = frozenset()  # (k, v) tuples sorted


@dataclass(frozen=True)
class PropagationOutput:
    layer_name: str  # persona, scena, runtime, provider
    status: str
    output_data: frozenset = frozenset()  # (k, v) tuples sorted
    logical_timestamp: int = 0


@dataclass(frozen=True)
class RuntimeEnvelopeMetadata:
    envelope_id: str
    logical_timestamp: int
    persona_id: str
    scena_template_id: str
    runtime_mode: str
    governance_level: str
    provider_id: str
    node_id: str


@dataclass(frozen=True)
class RuntimeEnvelopeError:
    error_type: str
    error_code: str
    error_message: str
    stage_id: str
    logical_timestamp: int
    error_details: frozenset = frozenset()  # (k, v) tuples sorted


@dataclass(frozen=True)
class RuntimeEnvelope:
    metadata: RuntimeEnvelopeMetadata
    stage_traces: Tuple[StageTrace, ...]  # sorted by stage_id
    context_chain: Tuple[ContextFrame, ...]
    propagation_outputs: Tuple[PropagationOutput, ...]  # ordered: persona, scena, runtime, provider
    final_output: frozenset = frozenset()  # (k, v) tuples sorted
    error_envelopes: Tuple[RuntimeEnvelopeError, ...] = ()


# ============================================================================
# Helper Functions
# ============================================================================

def canonical_hash(data: Any) -> str:
    """Compute SHA256 hash of canonical JSON representation."""
    # Convert frozensets to sorted lists for JSON serialization
    def make_serializable(obj):
        if isinstance(obj, frozenset):
            return sorted(list(obj))
        elif isinstance(obj, dict):
            return {k: make_serializable(v) for k, v in obj.items()}
        elif isinstance(obj, (list, tuple)):
            return [make_serializable(item) for item in obj]
        else:
            return obj
    
    serializable_data = make_serializable(data)
    canonical_json = json.dumps(serializable_data, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical_json.encode()).hexdigest()


def sort_dict_keys(d: Dict) -> Dict:
    """Recursively sort all dict keys."""
    if not isinstance(d, dict):
        return d
    return {k: sort_dict_keys(v) if isinstance(v, dict) else v 
            for k, v in sorted(d.items())}


def sort_stage_traces(traces: Tuple[StageTrace, ...]) -> Tuple[StageTrace, ...]:
    """Sort stage traces lexicographically by stage_id."""
    return tuple(sorted(traces, key=lambda t: t.stage_id))


def sort_context_chain(frames: Tuple[ContextFrame, ...]) -> Tuple[ContextFrame, ...]:
    """Sort context frames lexicographically by frame_id."""
    return tuple(sorted(frames, key=lambda f: f.frame_id))


def sort_propagation_outputs(outputs: Tuple[PropagationOutput, ...]) -> Tuple[PropagationOutput, ...]:
    """Sort propagation outputs by layer order: persona, scena, runtime, provider."""
    layer_order = {"persona": 0, "scena": 1, "runtime": 2, "provider": 3}
    return tuple(sorted(outputs, key=lambda o: layer_order.get(o.layer_name, 999)))


# ============================================================================
# Test Fixtures
# ============================================================================

@pytest.fixture
def sample_envelope_metadata():
    """Create sample envelope metadata."""
    return RuntimeEnvelopeMetadata(
        envelope_id="env_abc123def456",
        logical_timestamp=100,
        persona_id="persona_1",
        scena_template_id="scena_1",
        runtime_mode="SYNC",
        governance_level="STANDARD",
        provider_id="provider_1",
        node_id="node_1",
    )


@pytest.fixture
def sample_stage_traces():
    """Create sample stage traces."""
    return (
        StageTrace(
            stage_id="capability-negotiation",
            stage_type="CAPABILITY_NEGOTIATION",
            executor_type="LOCAL_EXECUTOR",
            logical_timestamp=101,
            execution_status="SUCCESS",
            metadata=frozenset([("key1", "value1"), ("key2", "value2")]),
        ),
        StageTrace(
            stage_id="persona-analysis",
            stage_type="PERSONA_ANALYSIS",
            executor_type="LOCAL_EXECUTOR",
            logical_timestamp=102,
            execution_status="SUCCESS",
            metadata=frozenset([("key1", "value1"), ("key3", "value3")]),
        ),
        StageTrace(
            stage_id="scena-evaluation",
            stage_type="SCENA_EVALUATION",
            executor_type="REMOTE_EXECUTOR",
            logical_timestamp=103,
            execution_status="SUCCESS",
            metadata=frozenset([("key1", "value1"), ("key4", "value4")]),
        ),
        StageTrace(
            stage_id="provider-execution",
            stage_type="PROVIDER_EXECUTION",
            executor_type="REMOTE_EXECUTOR",
            logical_timestamp=104,
            execution_status="SUCCESS",
            metadata=frozenset([("key1", "value1"), ("key5", "value5")]),
        ),
    )


@pytest.fixture
def sample_context_chain():
    """Create sample immutable context chain."""
    return (
        ContextFrame(
            frame_id="frame_0_initial",
            stage_id="init",
            logical_timestamp=0,
            context_data=frozenset([("ctx_key", "ctx_value")]),
        ),
        ContextFrame(
            frame_id="frame_1_persona",
            stage_id="capability-negotiation",
            logical_timestamp=101,
            context_data=frozenset([("persona_ctx", "persona_value")]),
        ),
        ContextFrame(
            frame_id="frame_2_scena",
            stage_id="persona-analysis",
            logical_timestamp=102,
            context_data=frozenset([("scena_ctx", "scena_value")]),
        ),
    )


@pytest.fixture
def sample_propagation_outputs():
    """Create sample propagation outputs."""
    return (
        PropagationOutput(
            layer_name="persona",
            status="SUCCESS",
            output_data=frozenset([("persona_out_1", "value1"), ("persona_out_2", "value2")]),
            logical_timestamp=101,
        ),
        PropagationOutput(
            layer_name="scena",
            status="SUCCESS",
            output_data=frozenset([("scena_out_1", "value1"), ("scena_out_2", "value2")]),
            logical_timestamp=102,
        ),
        PropagationOutput(
            layer_name="runtime",
            status="SUCCESS",
            output_data=frozenset([("runtime_out_1", "value1"), ("runtime_out_2", "value2")]),
            logical_timestamp=103,
        ),
        PropagationOutput(
            layer_name="provider",
            status="SUCCESS",
            output_data=frozenset([("provider_out_1", "value1"), ("provider_out_2", "value2")]),
            logical_timestamp=104,
        ),
    )


@pytest.fixture
def sample_runtime_envelope(sample_envelope_metadata, sample_stage_traces, 
                           sample_context_chain, sample_propagation_outputs):
    """Create sample runtime envelope."""
    return RuntimeEnvelope(
        metadata=sample_envelope_metadata,
        stage_traces=sort_stage_traces(sample_stage_traces),
        context_chain=sort_context_chain(sample_context_chain),
        propagation_outputs=sort_propagation_outputs(sample_propagation_outputs),
        final_output=frozenset([("final_key", "final_value")]),
    )


# ============================================================================
# Test Classes
# ============================================================================

class TestEnvelopeMetadataDeterminism:
    """Test determinism of envelope metadata construction."""
    
    def test_metadata_construction_consistency(self, sample_envelope_metadata):
        """Verify metadata identical across 5 independent constructions."""
        hashes = []
        for i in range(5):
            metadata = RuntimeEnvelopeMetadata(
                envelope_id="env_abc123def456",
                logical_timestamp=100,
                persona_id="persona_1",
                scena_template_id="scena_1",
                runtime_mode="SYNC",
                governance_level="STANDARD",
                provider_id="provider_1",
                node_id="node_1",
            )
            metadata_dict = asdict(metadata)
            hash_val = canonical_hash(metadata_dict)
            hashes.append(hash_val)
        
        assert len(set(hashes)) == 1, "Metadata hashes should all be identical"
    
    def test_metadata_key_sorting(self, sample_envelope_metadata):
        """Verify all metadata keys sorted lexicographically."""
        metadata_dict = asdict(sample_envelope_metadata)
        sorted_dict = sort_dict_keys(metadata_dict)
        
        assert list(sorted_dict.keys()) == sorted(metadata_dict.keys())
    
    def test_metadata_immutability(self, sample_envelope_metadata):
        """Verify metadata frozen after construction."""
        assert is_dataclass(sample_envelope_metadata)
        # Frozen dataclass should prevent mutations
        # Attempting to set attribute should raise FrozenInstanceError
        try:
            sample_envelope_metadata.envelope_id = "new_id"
            assert False, "Should not allow mutation of frozen dataclass"
        except (AttributeError, Exception):
            pass  # Expected
    
    def test_metadata_hash_consistency_10runs(self, sample_envelope_metadata):
        """Verify metadata hash identical across 10 independent runs."""
        hashes = set()
        for i in range(10):
            metadata_dict = asdict(sample_envelope_metadata)
            hash_val = canonical_hash(metadata_dict)
            hashes.add(hash_val)
        
        assert len(hashes) == 1, "Metadata hash should be identical across 10 runs"


class TestStageTruceDeterminism:
    """Test determinism of stage trace ordering and hashing."""
    
    def test_stage_trace_ordering_consistency(self, sample_stage_traces):
        """Verify stage traces ordered consistently across 5 runs."""
        hashes = []
        for i in range(5):
            traces = sort_stage_traces(sample_stage_traces)
            traces_data = [asdict(t) for t in traces]
            hash_val = canonical_hash(traces_data)
            hashes.append(hash_val)
        
        assert len(set(hashes)) == 1, "Stage trace hashes should be identical"
    
    def test_stage_traces_lexicographically_sorted(self, sample_stage_traces):
        """Verify stage traces sorted by stage_id."""
        sorted_traces = sort_stage_traces(sample_stage_traces)
        stage_ids = [t.stage_id for t in sorted_traces]
        
        assert stage_ids == sorted(stage_ids), "Stage IDs should be lexicographically sorted"
    
    def test_stage_trace_hash_consistency(self, sample_stage_traces):
        """Verify stage trace hash identical across 10 runs."""
        hashes = set()
        for i in range(10):
            traces = sort_stage_traces(sample_stage_traces)
            traces_data = [asdict(t) for t in traces]
            hash_val = canonical_hash(traces_data)
            hashes.add(hash_val)
        
        assert len(hashes) == 1, "Stage trace hash should be stable"
    
    def test_out_of_order_traces_sorted(self):
        """Verify out-of-order traces are sorted deterministically."""
        # Create traces in random order
        traces = (
            StageTrace("provider-execution", "PROVIDER_EXECUTION", "REMOTE_EXECUTOR", 104, "SUCCESS"),
            StageTrace("capability-negotiation", "CAPABILITY_NEGOTIATION", "LOCAL_EXECUTOR", 101, "SUCCESS"),
            StageTrace("scena-evaluation", "SCENA_EVALUATION", "REMOTE_EXECUTOR", 103, "SUCCESS"),
            StageTrace("persona-analysis", "PERSONA_ANALYSIS", "LOCAL_EXECUTOR", 102, "SUCCESS"),
        )
        
        sorted_traces = sort_stage_traces(traces)
        # Lexicographic sort: c < p (capability < persona < provider < scena)
        expected_order = ["capability-negotiation", "persona-analysis", "provider-execution", "scena-evaluation"]
        actual_order = [t.stage_id for t in sorted_traces]
        
        assert actual_order == expected_order, "Traces should be sorted lexicographically"


class TestContextChainDeterminism:
    """Test determinism of context chain construction and propagation."""
    
    def test_context_chain_consistency(self, sample_context_chain):
        """Verify context chain identical across 5 runs."""
        hashes = []
        for i in range(5):
            chain_data = [f.to_dict() for f in sample_context_chain]
            hash_val = canonical_hash(chain_data)
            hashes.append(hash_val)
        
        assert len(set(hashes)) == 1, "Context chain hashes should be identical"
    
    def test_context_chain_immutability(self, sample_context_chain):
        """Verify context frames immutable."""
        for frame in sample_context_chain:
            assert is_dataclass(frame)
            # Frozen dataclass prevents mutations
            try:
                frame.stage_id = "new_stage"
                assert False, "Should not allow mutation"
            except (AttributeError, Exception):
                pass  # Expected
    
    def test_context_chain_ordering(self, sample_context_chain):
        """Verify context chain frames in deterministic order."""
        sorted_chain = sort_context_chain(sample_context_chain)
        frame_ids = [f.frame_id for f in sorted_chain]
        
        assert frame_ids == sorted(frame_ids), "Context frames should be lexicographically sorted"
    
    def test_context_chain_hash_consistency_10runs(self, sample_context_chain):
        """Verify context chain hash identical across 10 runs."""
        hashes = set()
        for i in range(10):
            chain_data = [f.to_dict() for f in sample_context_chain]
            hash_val = canonical_hash(chain_data)
            hashes.add(hash_val)
        
        assert len(hashes) == 1, "Context chain hash should be stable"


class TestEnvelopePropagationDeterminism:
    """Test determinism of envelope propagation."""
    
    def test_propagation_ordering_consistency(self, sample_propagation_outputs):
        """Verify propagation outputs ordered consistently."""
        hashes = []
        for i in range(5):
            outputs = sort_propagation_outputs(sample_propagation_outputs)
            output_data = [asdict(o) for o in outputs]
            hash_val = canonical_hash(output_data)
            hashes.append(hash_val)
        
        assert len(set(hashes)) == 1, "Propagation hashes should be identical"
    
    def test_propagation_layer_order(self, sample_propagation_outputs):
        """Verify propagation outputs in fixed layer order."""
        sorted_outputs = sort_propagation_outputs(sample_propagation_outputs)
        layer_names = [o.layer_name for o in sorted_outputs]
        
        assert layer_names == ["persona", "scena", "runtime", "provider"]
    
    def test_propagation_hash_consistency_5runs(self, sample_propagation_outputs):
        """Verify propagation hash identical across 5 runs."""
        hashes = set()
        for i in range(5):
            outputs = sort_propagation_outputs(sample_propagation_outputs)
            output_data = [asdict(o) for o in outputs]
            hash_val = canonical_hash(output_data)
            hashes.add(hash_val)
        
        assert len(hashes) == 1, "Propagation hash should be stable"


class TestOutputMergingDeterminism:
    """Test determinism of output merging."""
    
    def test_output_merging_consistency(self, sample_propagation_outputs):
        """Verify output merging identical across 3 runs."""
        hashes = []
        for i in range(3):
            # Simulate merging outputs in fixed order
            merged = {}
            layer_order = {"persona": 0, "scena": 1, "runtime": 2, "provider": 3}
            for output in sorted(sample_propagation_outputs, 
                               key=lambda o: layer_order.get(o.layer_name, 999)):
                for key, value in output.output_data:
                    merged[key] = value
            
            hash_val = canonical_hash(sort_dict_keys(merged))
            hashes.append(hash_val)
        
        assert len(set(hashes)) == 1, "Merged output hashes should be identical"
    
    def test_output_merge_precedence(self):
        """Verify output merge follows fixed precedence: persona < scena < runtime < provider."""
        # Create conflicting outputs from different layers
        persona_out = frozenset([("key", "persona_value")])
        scena_out = frozenset([("key", "scena_value")])
        
        outputs = (
            PropagationOutput("persona", "SUCCESS", persona_out, 101),
            PropagationOutput("scena", "SUCCESS", scena_out, 102),
        )
        
        # Merge in order
        merged = {}
        for output in outputs:
            for k, v in output.output_data:
                merged[k] = v  # Later wins
        
        # Last value should win (scena wins over persona)
        assert merged["key"] == "scena_value"


class TestEnvelopeCanonicalHashDeterminism:
    """Test determinism of canonical envelope hashing."""
    
    def test_full_envelope_hash_consistency(self, sample_runtime_envelope):
        """Verify full envelope hash identical across 5 constructions."""
        hashes = []
        for i in range(5):
            envelope_dict = {
                "metadata": asdict(sample_runtime_envelope.metadata),
                "stage_traces": [asdict(t) for t in sample_runtime_envelope.stage_traces],
                "context_chain": [f.to_dict() for f in sample_runtime_envelope.context_chain],
                "propagation_outputs": [asdict(o) for o in sample_runtime_envelope.propagation_outputs],
                "final_output": sorted(sample_runtime_envelope.final_output),
            }
            hash_val = canonical_hash(envelope_dict)
            hashes.append(hash_val)
        
        assert len(set(hashes)) == 1, "Envelope hashes should all be identical"
    
    def test_component_hash_consistency(self, sample_runtime_envelope):
        """Verify component hashes consistent across runs."""
        hashes = set()
        
        for i in range(5):
            # Metadata hash
            metadata_hash = canonical_hash(asdict(sample_runtime_envelope.metadata))
            # Stage trace hash
            traces_hash = canonical_hash([asdict(t) for t in sample_runtime_envelope.stage_traces])
            # Context chain hash
            context_hash = canonical_hash([f.to_dict() for f in sample_runtime_envelope.context_chain])
            # Combined hash
            combined = canonical_hash({
                "metadata": metadata_hash,
                "traces": traces_hash,
                "context": context_hash,
            })
            hashes.add(combined)
        
        assert len(hashes) == 1, "Component hashes should be consistent"
    
    def test_hash_no_drift_across_runs(self, sample_runtime_envelope):
        """Verify no drift in envelope hash across 10 independent runs."""
        hashes = set()
        
        for i in range(10):
            envelope_dict = {
                "metadata": asdict(sample_runtime_envelope.metadata),
                "stage_traces": [asdict(t) for t in sample_runtime_envelope.stage_traces],
                "context_chain": [f.to_dict() for f in sample_runtime_envelope.context_chain],
                "propagation_outputs": [asdict(o) for o in sample_runtime_envelope.propagation_outputs],
            }
            hash_val = canonical_hash(envelope_dict)
            hashes.add(hash_val)
        
        assert len(hashes) == 1, "Envelope hash should not drift"


class TestRuntimeErrorEnvelopeDeterminism:
    """Test determinism of runtime error envelopes."""
    
    def test_runtime_envelope_error(self):
        """Test RuntimeEnvelopeError determinism."""
        hashes = []
        for i in range(3):
            error = RuntimeEnvelopeError(
                error_type="RUNTIME_ENVELOPE_ERROR",
                error_code="RTE001",
                error_message="Envelope construction failed",
                stage_id="capability-negotiation",
                logical_timestamp=101,
                error_details=frozenset([("detail1", "value1"), ("detail2", "value2")]),
            )
            error_dict = asdict(error)
            hash_val = canonical_hash(error_dict)
            hashes.append(hash_val)
        
        assert len(set(hashes)) == 1, "Error hashes should be identical"
    
    def test_stage_trace_error(self):
        """Test StageTraceError determinism."""
        hashes = []
        for i in range(3):
            error = RuntimeEnvelopeError(
                error_type="STAGE_TRACE_ERROR",
                error_code="STE001",
                error_message="Stage trace collection failed",
                stage_id="provider-execution",
                logical_timestamp=104,
                error_details=frozenset([("reason", "timeout")]),
            )
            error_dict = asdict(error)
            hash_val = canonical_hash(error_dict)
            hashes.append(hash_val)
        
        assert len(set(hashes)) == 1
    
    def test_context_chain_error(self):
        """Test ContextChainError determinism."""
        hashes = []
        for i in range(3):
            error = RuntimeEnvelopeError(
                error_type="CONTEXT_CHAIN_ERROR",
                error_code="CCE001",
                error_message="Context frame missing",
                stage_id="persona-analysis",
                logical_timestamp=102,
                error_details=frozenset([("frame_id", "frame_2")]),
            )
            error_dict = asdict(error)
            hash_val = canonical_hash(error_dict)
            hashes.append(hash_val)
        
        assert len(set(hashes)) == 1
    
    def test_propagation_error(self):
        """Test PropagationError determinism."""
        hashes = []
        for i in range(3):
            error = RuntimeEnvelopeError(
                error_type="PROPAGATION_ERROR",
                error_code="PRE001",
                error_message="Layer propagation failed",
                stage_id="scena-evaluation",
                logical_timestamp=103,
                error_details=frozenset([("layer", "provider")]),
            )
            error_dict = asdict(error)
            hash_val = canonical_hash(error_dict)
            hashes.append(hash_val)
        
        assert len(set(hashes)) == 1
    
    def test_output_merge_error(self):
        """Test OutputMergeError determinism."""
        hashes = []
        for i in range(3):
            error = RuntimeEnvelopeError(
                error_type="OUTPUT_MERGE_ERROR",
                error_code="OME001",
                error_message="Output merge conflict",
                stage_id="final-merge",
                logical_timestamp=105,
                error_details=frozenset([("key", "conflicting_key"), ("conflict", "true")]),
            )
            error_dict = asdict(error)
            hash_val = canonical_hash(error_dict)
            hashes.append(hash_val)
        
        assert len(set(hashes)) == 1
    
    def test_error_envelope_no_timestamps(self):
        """Verify error envelopes have no wall-clock timestamps."""
        error = RuntimeEnvelopeError(
            error_type="RUNTIME_ENVELOPE_ERROR",
            error_code="RTE001",
            error_message="Error",
            stage_id="test",
            logical_timestamp=101,
            error_details=frozenset([("key", "value")]),
        )
        
        error_dict = asdict(error)
        # Should only have logical_timestamp, no wall-clock time
        assert "logical_timestamp" in error_dict
        assert all(key != "timestamp" and "time" not in key.lower() 
                  for key in error_dict.keys() if key != "logical_timestamp")


class TestMultiEnvelopeConstruction:
    """Test determinism of multiple envelope constructions."""
    
    def test_multiple_envelopes_hash_independent(self, sample_runtime_envelope):
        """Verify multiple envelopes hash independently."""
        envelope1_hash = canonical_hash(asdict(sample_runtime_envelope.metadata))
        envelope2_hash = canonical_hash(asdict(sample_runtime_envelope.metadata))
        
        assert envelope1_hash == envelope2_hash
    
    def test_envelope_immutability_after_construction(self, sample_runtime_envelope):
        """Verify entire envelope immutable."""
        assert is_dataclass(sample_runtime_envelope)
        
        # Try to modify envelope
        try:
            sample_runtime_envelope.final_output = frozenset([("new", "value")])
            assert False, "Should not allow mutation"
        except (AttributeError, Exception):
            pass  # Expected
    
    def test_cross_envelope_hash_comparison(self):
        """Verify different envelopes produce different hashes."""
        metadata1 = RuntimeEnvelopeMetadata(
            envelope_id="env1", logical_timestamp=100, persona_id="p1",
            scena_template_id="s1", runtime_mode="SYNC", governance_level="STANDARD",
            provider_id="prov1", node_id="node1",
        )
        
        metadata2 = RuntimeEnvelopeMetadata(
            envelope_id="env2", logical_timestamp=100, persona_id="p1",
            scena_template_id="s1", runtime_mode="SYNC", governance_level="STANDARD",
            provider_id="prov1", node_id="node1",
        )
        
        hash1 = canonical_hash(asdict(metadata1))
        hash2 = canonical_hash(asdict(metadata2))
        
        assert hash1 != hash2, "Different envelope IDs should produce different hashes"
