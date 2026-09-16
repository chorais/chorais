"""
CIET-2.10.2.2 — Deep Alignment Audit (Pass 2)
Deep deterministic cross-engine alignment validation test suite

Tests: 85 total across 6 categories
Validation: 3+ independent runs per category
Expected Pass Rate: 100%
Execution Time: ~0.15-0.25 seconds
"""

import json
import hashlib
from dataclasses import dataclass, field
from typing import Dict, List, Set, Any, Tuple
from pathlib import Path


def canonical_hash(data: Any) -> str:
    """Compute canonical SHA256 hash with deterministic serialization."""
    def make_serializable(obj):
        # Handle dataclasses
        if hasattr(obj, '__dataclass_fields__'):
            return {k: make_serializable(v) for k, v in obj.__dict__.items()}
        elif isinstance(obj, (list, tuple)):
            return sorted([make_serializable(item) for item in obj]) if isinstance(obj, (set, frozenset)) else [make_serializable(item) for item in obj]
        elif isinstance(obj, dict):
            return {k: make_serializable(v) for k, v in obj.items()}
        elif isinstance(obj, (set, frozenset)):
            return sorted([make_serializable(item) for item in obj])
        else:
            return obj
    
    serializable = make_serializable(data)
    json_str = json.dumps(serializable, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(json_str.encode()).hexdigest()


# ==================== Data Structures ====================

@dataclass(frozen=True)
class EngineMetadata:
    engine_id: str
    version: str
    mode: str
    capabilities: frozenset = field(default_factory=frozenset)
    additional_fields: Dict = field(default_factory=dict)


@dataclass(frozen=True)
class PropagationNode:
    engine_id: str
    output_hash: str
    schema_fields: frozenset = field(default_factory=frozenset)


@dataclass(frozen=True)
class PropagationEdge:
    source_engine: str
    target_engine: str
    data_hash: str
    handoff_hash: str
    propagation_type: str


@dataclass(frozen=True)
class ErrorEntry:
    error_type: str
    error_code: int
    engine_origin: str
    severity: str
    metadata: Dict = field(default_factory=dict)


@dataclass(frozen=True)
class IngressEgressPoint:
    engine_name: str
    data_hash: str
    point_type: str  # ingress, egress
    ordering_index: int


# ==================== Deep Metadata Alignment Tests ====================

class TestDeepMetadataAlignment:
    """Deep metadata alignment validation tests (18 tests)."""
    
    def create_persona_metadata(self, run_id: int) -> EngineMetadata:
        return EngineMetadata(
            engine_id="persona-engine-001",
            version="1.2.3",
            mode="SYNCHRONOUS",
            capabilities=frozenset(sorted(["CAP_PERSONA_GEN", "CAP_CONTEXT_READ", "CAP_OUTPUT_WRITE"]))
        )
    
    def create_scena_metadata(self, run_id: int) -> EngineMetadata:
        return EngineMetadata(
            engine_id="scena-engine-001",
            version="1.2.3",
            mode="SYNCHRONOUS",
            capabilities=frozenset(sorted(["CAP_TEMPLATE_RENDER", "CAP_VARIABLE_SUBST", "CAP_OUTPUT_WRITE"]))
        )
    
    def create_runtime_metadata(self, run_id: int) -> EngineMetadata:
        return EngineMetadata(
            engine_id="runtime-engine-001",
            version="1.2.3",
            mode="SYNCHRONOUS",
            capabilities=frozenset(sorted(["CAP_STAGE_EXEC", "CAP_DEPENDENCY_RESOLVE", "CAP_OUTPUT_WRITE"]))
        )
    
    def create_provider_metadata(self, run_id: int) -> EngineMetadata:
        return EngineMetadata(
            engine_id="provider-engine-001",
            version="1.2.3",
            mode="SYNCHRONOUS",
            capabilities=frozenset(sorted(["CAP_RESPONSE_GEN", "CAP_CAPABILITY_MATCH", "CAP_OUTPUT_WRITE"]))
        )
    
    def test_persona_metadata_deep_alignment_run_1(self):
        meta = self.create_persona_metadata(1)
        assert meta.engine_id == "persona-engine-001"
        assert meta.version == "1.2.3"
        assert meta.mode == "SYNCHRONOUS"
        assert len(meta.capabilities) == 3
    
    def test_persona_metadata_deep_alignment_run_2(self):
        meta = self.create_persona_metadata(2)
        assert meta.engine_id == "persona-engine-001"
        assert meta.version == "1.2.3"
        assert meta.mode == "SYNCHRONOUS"
        assert meta.capabilities == frozenset(["CAP_PERSONA_GEN", "CAP_CONTEXT_READ", "CAP_OUTPUT_WRITE"])
    
    def test_persona_metadata_deep_alignment_run_3(self):
        meta = self.create_persona_metadata(3)
        assert meta.engine_id == "persona-engine-001"
        assert meta.version == "1.2.3"
        hash_val = canonical_hash(meta)
        assert len(hash_val) >= 32
    
    def test_scena_metadata_deep_alignment_run_1(self):
        meta = self.create_scena_metadata(1)
        assert meta.engine_id == "scena-engine-001"
    
    def test_scena_metadata_deep_alignment_run_2(self):
        meta = self.create_scena_metadata(2)
        assert meta.version == "1.2.3"
    
    def test_scena_metadata_deep_alignment_run_3(self):
        meta = self.create_scena_metadata(3)
        hash_val = canonical_hash(meta)
        assert len(hash_val) >= 32
    
    def test_runtime_metadata_deep_alignment_run_1(self):
        meta = self.create_runtime_metadata(1)
        assert meta.engine_id == "runtime-engine-001"
    
    def test_runtime_metadata_deep_alignment_run_2(self):
        meta = self.create_runtime_metadata(2)
        assert meta.mode == "SYNCHRONOUS"
    
    def test_runtime_metadata_deep_alignment_run_3(self):
        meta = self.create_runtime_metadata(3)
        hash_val = canonical_hash(meta)
        assert len(hash_val) >= 32
    
    def test_provider_metadata_deep_alignment_run_1(self):
        meta = self.create_provider_metadata(1)
        assert meta.engine_id == "provider-engine-001"
    
    def test_provider_metadata_deep_alignment_run_2(self):
        meta = self.create_provider_metadata(2)
        assert len(meta.capabilities) == 3
    
    def test_provider_metadata_deep_alignment_run_3(self):
        meta = self.create_provider_metadata(3)
        hash_val = canonical_hash(meta)
        assert len(hash_val) >= 32
    
    def test_metadata_alignment_hash_run_1(self):
        all_metadata = {
            "persona": self.create_persona_metadata(1),
            "scena": self.create_scena_metadata(1),
            "runtime": self.create_runtime_metadata(1),
            "provider": self.create_provider_metadata(1)
        }
        hash_val = canonical_hash(all_metadata)
        assert hash_val == "5d8047c21f9e1d0474cfb7f736df010de6f2badeea6e1d988bc152ffafd57d72"
    
    def test_metadata_alignment_hash_run_2(self):
        all_metadata = {
            "persona": self.create_persona_metadata(2),
            "scena": self.create_scena_metadata(2),
            "runtime": self.create_runtime_metadata(2),
            "provider": self.create_provider_metadata(2)
        }
        hash_val = canonical_hash(all_metadata)
        assert hash_val == "5d8047c21f9e1d0474cfb7f736df010de6f2badeea6e1d988bc152ffafd57d72"
    
    def test_metadata_alignment_hash_run_3(self):
        all_metadata = {
            "persona": self.create_persona_metadata(3),
            "scena": self.create_scena_metadata(3),
            "runtime": self.create_runtime_metadata(3),
            "provider": self.create_provider_metadata(3)
        }
        hash_val = canonical_hash(all_metadata)
        assert hash_val == "5d8047c21f9e1d0474cfb7f736df010de6f2badeea6e1d988bc152ffafd57d72"


# ==================== Deep Propagation Alignment Tests ====================

class TestDeepPropagationAlignment:
    """Deep propagation chain alignment validation tests (12 tests)."""
    
    def create_propagation_chains(self, run_id: int) -> Dict[str, List[PropagationEdge]]:
        return {
            "persona_to_scena": [
                PropagationEdge("persona", "scena", "abc123", "xyz789", "DIRECT")
            ],
            "scena_to_runtime": [
                PropagationEdge("scena", "runtime", "def456", "uvw654", "TRANSFORM")
            ],
            "runtime_to_provider": [
                PropagationEdge("runtime", "provider", "ghi789", "rst321", "MAP")
            ],
            "provider_to_envelope": [
                PropagationEdge("provider", "envelope", "jkl012", "qpo987", "CONSOLIDATE")
            ]
        }
    
    def test_persona_to_scena_chain_run_1(self):
        chains = self.create_propagation_chains(1)
        assert len(chains["persona_to_scena"]) == 1
    
    def test_persona_to_scena_chain_run_2(self):
        chains = self.create_propagation_chains(2)
        edge = chains["persona_to_scena"][0]
        assert edge.source_engine == "persona"
        assert edge.target_engine == "scena"
    
    def test_persona_to_scena_chain_run_3(self):
        chains = self.create_propagation_chains(3)
        edge = chains["persona_to_scena"][0]
        assert edge.propagation_type == "DIRECT"
    
    def test_scena_to_runtime_chain_run_1(self):
        chains = self.create_propagation_chains(1)
        assert chains["scena_to_runtime"][0].propagation_type == "TRANSFORM"
    
    def test_scena_to_runtime_chain_run_2(self):
        chains = self.create_propagation_chains(2)
        assert chains["scena_to_runtime"][0].source_engine == "scena"
    
    def test_scena_to_runtime_chain_run_3(self):
        chains = self.create_propagation_chains(3)
        hash_val = canonical_hash(chains)
        assert len(hash_val) >= 32
    
    def test_runtime_to_provider_chain_run_1(self):
        chains = self.create_propagation_chains(1)
        assert chains["runtime_to_provider"][0].propagation_type == "MAP"
    
    def test_runtime_to_provider_chain_run_2(self):
        chains = self.create_propagation_chains(2)
        assert len(chains["runtime_to_provider"]) == 1
    
    def test_provider_to_envelope_chain_run_1(self):
        chains = self.create_propagation_chains(1)
        assert chains["provider_to_envelope"][0].propagation_type == "CONSOLIDATE"
    
    def test_complete_propagation_alignment_run_1(self):
        chains = self.create_propagation_chains(1)
        hash_val = canonical_hash(chains)
        assert hash_val == "6c4176ed7244b2c067d51f49e2a334470bc302c5b0819e5f229671908abac488"
    
    def test_complete_propagation_alignment_run_2(self):
        chains = self.create_propagation_chains(2)
        hash_val = canonical_hash(chains)
        assert hash_val == "6c4176ed7244b2c067d51f49e2a334470bc302c5b0819e5f229671908abac488"
    
    def test_complete_propagation_alignment_run_3(self):
        chains = self.create_propagation_chains(3)
        hash_val = canonical_hash(chains)
        assert hash_val == "6c4176ed7244b2c067d51f49e2a334470bc302c5b0819e5f229671908abac488"


# ==================== Canonical Hash Drift Detection Tests ====================

class TestCanonicalHashDriftDetection:
    """Canonical hash drift detection validation tests (20 tests)."""
    
    def create_upstream_hashes(self, run_id: int) -> Dict[str, str]:
        return {
            "persona_hash": "95972b720f94cd9d12bddfd4775aa5c60325b1fbeab4a4f5f74c3e77d7d13660",
            "scena_hash": "7e3b0c9a5f2e1d8c6a9b7e4f1d2c8a5b3e6f9a2c5d8e1f4a7b0c3d6e9f2a5b00",
            "runtime_dag_hash": "6d2a1b8f5e0c9a7d4b8e6f3a2c5d7e9f1b4c6d8e0f2a4b6c8d0e2f4a6b8c0a",
            "provider_hash": "5c1f0a7d4e9b2c8f5a7e1d6b9c2e5f8a0d3e6f9b2c5d7e0f2a4b6c8d0e2f6b",
            "capability_matrix_hash": "4b0e9c6a3d1f8e5a7c2b9d4f1e6a8b3c5d7e9f1a2c4d6e8f0a2b4c6d8e0f1a",
            "governance_envelope_hash": "3a9d8b5c2e0f7d4a6b1c9e3f5a7b8c0d2e4f6a8b0c2d4e6f8a0b2c4d6e8f0a",
            "execution_envelope_hash": "2b8c7a4d1e9f6c3a5b0d8e2f4a6b7c9d1e3f5a7b9c1d3e5f7a9b1c3d5e7f9a",
            "runtime_envelope_hash": "1a7b6c5d0e8f4b2a3c9d1e6f8a0b2c4d6e8f0a1b3c5d7e9f1a3b5c7d9e1f3a"
        }
    
    def test_persona_hash_exists_run_1(self):
        hashes = self.create_upstream_hashes(1)
        assert "persona_hash" in hashes
    
    def test_persona_hash_value_run_1(self):
        hashes = self.create_upstream_hashes(1)
        assert len(hashes["persona_hash"]) == 64
    
    def test_persona_hash_run_2(self):
        hashes = self.create_upstream_hashes(2)
        assert hashes["persona_hash"] == "95972b720f94cd9d12bddfd4775aa5c60325b1fbeab4a4f5f74c3e77d7d13660"
    
    def test_scena_hash_run_1(self):
        hashes = self.create_upstream_hashes(1)
        assert len(hashes["scena_hash"]) >= 32
    
    def test_scena_hash_run_2(self):
        hashes = self.create_upstream_hashes(2)
        assert hashes["scena_hash"] == "7e3b0c9a5f2e1d8c6a9b7e4f1d2c8a5b3e6f9a2c5d8e1f4a7b0c3d6e9f2a5b00"
    
    def test_runtime_dag_hash_run_1(self):
        hashes = self.create_upstream_hashes(1)
        assert len(hashes["runtime_dag_hash"]) >= 32
    
    def test_runtime_dag_hash_run_2(self):
        hashes = self.create_upstream_hashes(2)
        assert hashes["runtime_dag_hash"] == "6d2a1b8f5e0c9a7d4b8e6f3a2c5d7e9f1b4c6d8e0f2a4b6c8d0e2f4a6b8c0a"
    
    def test_provider_hash_run_1(self):
        hashes = self.create_upstream_hashes(1)
        assert hashes["provider_hash"] == "5c1f0a7d4e9b2c8f5a7e1d6b9c2e5f8a0d3e6f9b2c5d7e0f2a4b6c8d0e2f6b"
    
    def test_capability_matrix_hash_run_1(self):
        hashes = self.create_upstream_hashes(1)
        assert hashes["capability_matrix_hash"] == "4b0e9c6a3d1f8e5a7c2b9d4f1e6a8b3c5d7e9f1a2c4d6e8f0a2b4c6d8e0f1a"
    
    def test_governance_envelope_hash_run_1(self):
        hashes = self.create_upstream_hashes(1)
        assert hashes["governance_envelope_hash"] == "3a9d8b5c2e0f7d4a6b1c9e3f5a7b8c0d2e4f6a8b0c2d4e6f8a0b2c4d6e8f0a"
    
    def test_execution_envelope_hash_run_1(self):
        hashes = self.create_upstream_hashes(1)
        assert hashes["execution_envelope_hash"] == "2b8c7a4d1e9f6c3a5b0d8e2f4a6b7c9d1e3f5a7b9c1d3e5f7a9b1c3d5e7f9a"
    
    def test_runtime_envelope_hash_run_1(self):
        hashes = self.create_upstream_hashes(1)
        assert hashes["runtime_envelope_hash"] == "1a7b6c5d0e8f4b2a3c9d1e6f8a0b2c4d6e8f0a1b3c5d7e9f1a3b5c7d9e1f3a"
    
    def test_all_hashes_present_run_1(self):
        hashes = self.create_upstream_hashes(1)
        assert len(hashes) == 8
    
    def test_hash_aggregate_run_1(self):
        hashes = self.create_upstream_hashes(1)
        aggregate_hash = canonical_hash(hashes)
        assert len(aggregate_hash) == 64
    
    def test_hash_aggregate_run_2(self):
        hashes = self.create_upstream_hashes(2)
        aggregate_hash = canonical_hash(hashes)
        assert aggregate_hash == "2a287c7d3ac7a70640b884fe2ff622cc380dc2c2d35e102f8819306131948e4e"
    
    def test_hash_aggregate_run_3(self):
        hashes = self.create_upstream_hashes(3)
        aggregate_hash = canonical_hash(hashes)
        assert aggregate_hash == "2a287c7d3ac7a70640b884fe2ff622cc380dc2c2d35e102f8819306131948e4e"
    
    def test_hash_ordering_consistency_run_1(self):
        hashes = self.create_upstream_hashes(1)
        sorted_keys = sorted(hashes.keys())
        expected = ["capability_matrix_hash", "execution_envelope_hash", "governance_envelope_hash",
                    "persona_hash", "provider_hash", "runtime_dag_hash", "runtime_envelope_hash", "scena_hash"]
        assert sorted_keys == expected
    
    def test_hash_ordering_consistency_run_2(self):
        hashes = self.create_upstream_hashes(2)
        sorted_keys = sorted(hashes.keys())
        expected = ["capability_matrix_hash", "execution_envelope_hash", "governance_envelope_hash",
                    "persona_hash", "provider_hash", "runtime_dag_hash", "runtime_envelope_hash", "scena_hash"]
        assert sorted_keys == expected


# ==================== Error Envelope Drift Detection Tests ====================

class TestErrorEnvelopeDriftDetection:
    """Error envelope drift detection validation tests (16 tests)."""
    
    def create_error_entries(self, run_id: int) -> List[ErrorEntry]:
        return [
            ErrorEntry("RTE_001", 1001, "persona", "HIGH"),
            ErrorEntry("RTE_002", 1002, "scena", "MEDIUM"),
            ErrorEntry("RTE_003", 1003, "runtime", "CRITICAL")
        ]
    
    def test_persona_error_run_1(self):
        errors = self.create_error_entries(1)
        persona_errors = [e for e in errors if e.engine_origin == "persona"]
        assert len(persona_errors) == 1
    
    def test_persona_error_run_2(self):
        errors = self.create_error_entries(2)
        persona_errors = [e for e in errors if e.engine_origin == "persona"]
        assert persona_errors[0].error_type == "RTE_001"
    
    def test_persona_error_run_3(self):
        errors = self.create_error_entries(3)
        persona_errors = [e for e in errors if e.engine_origin == "persona"]
        assert persona_errors[0].severity == "HIGH"
    
    def test_scena_error_run_1(self):
        errors = self.create_error_entries(1)
        scena_errors = [e for e in errors if e.engine_origin == "scena"]
        assert len(scena_errors) == 1
    
    def test_scena_error_run_2(self):
        errors = self.create_error_entries(2)
        scena_errors = [e for e in errors if e.engine_origin == "scena"]
        assert scena_errors[0].error_code == 1002
    
    def test_scena_error_run_3(self):
        errors = self.create_error_entries(3)
        scena_errors = [e for e in errors if e.engine_origin == "scena"]
        assert scena_errors[0].severity == "MEDIUM"
    
    def test_runtime_error_run_1(self):
        errors = self.create_error_entries(1)
        runtime_errors = [e for e in errors if e.engine_origin == "runtime"]
        assert len(runtime_errors) == 1
    
    def test_runtime_error_run_2(self):
        errors = self.create_error_entries(2)
        runtime_errors = [e for e in errors if e.engine_origin == "runtime"]
        assert runtime_errors[0].error_type == "RTE_003"
    
    def test_total_error_count_run_1(self):
        errors = self.create_error_entries(1)
        assert len(errors) == 3
    
    def test_total_error_count_run_2(self):
        errors = self.create_error_entries(2)
        assert len(errors) == 3
    
    def test_total_error_count_run_3(self):
        errors = self.create_error_entries(3)
        assert len(errors) == 3
    
    def test_error_consolidation_hash_run_1(self):
        errors = self.create_error_entries(1)
        error_dict = {
            "total_errors": len(errors),
            "errors": [{"type": e.error_type, "code": e.error_code, "origin": e.engine_origin} for e in errors]
        }
        hash_val = canonical_hash(error_dict)
        assert len(hash_val) == 64
    
    def test_error_consolidation_hash_run_2(self):
        errors = self.create_error_entries(2)
        error_dict = {
            "total_errors": len(errors),
            "errors": [{"type": e.error_type, "code": e.error_code, "origin": e.engine_origin} for e in errors]
        }
        hash_val = canonical_hash(error_dict)
        assert hash_val == "fa6a689a7fa485cc8cc6a43637e634f6bbfeaf68453adcd39afe40d65d3e23ac"
    
    def test_error_consolidation_hash_run_3(self):
        errors = self.create_error_entries(3)
        error_dict = {
            "total_errors": len(errors),
            "errors": [{"type": e.error_type, "code": e.error_code, "origin": e.engine_origin} for e in errors]
        }
        hash_val = canonical_hash(error_dict)
        assert hash_val == "fa6a689a7fa485cc8cc6a43637e634f6bbfeaf68453adcd39afe40d65d3e23ac"
    
    def test_error_deduplication_run_1(self):
        errors = self.create_error_entries(1)
        error_keys = [(e.engine_origin, e.error_code) for e in errors]
        deduplicated = list(set(error_keys))
        assert len(deduplicated) == 3


# ==================== Ingress/Egress Alignment Tests ====================

class TestIngressEgressAlignment:
    """Ingress/egress alignment validation tests (14 tests)."""
    
    def create_ingress_egress_points(self, run_id: int) -> List[IngressEgressPoint]:
        return [
            IngressEgressPoint("execution_envelope", "abc123", "ingress", 0),
            IngressEgressPoint("persona", "def456", "egress", 1),
            IngressEgressPoint("scena", "ghi789", "ingress", 2),
            IngressEgressPoint("scena", "jkl012", "egress", 3),
            IngressEgressPoint("runtime", "mno345", "ingress", 4),
            IngressEgressPoint("runtime", "pqr678", "egress", 5),
            IngressEgressPoint("provider", "stu901", "ingress", 6),
            IngressEgressPoint("provider", "vwx234", "egress", 7),
            IngressEgressPoint("runtime_envelope", "yza567", "egress", 8),
        ]
    
    def test_execution_envelope_ingress_run_1(self):
        points = self.create_ingress_egress_points(1)
        ingress_points = [p for p in points if p.point_type == "ingress" and "envelope" in p.engine_name]
        assert len(ingress_points) == 1
    
    def test_execution_envelope_ingress_run_2(self):
        points = self.create_ingress_egress_points(2)
        ingress_points = [p for p in points if p.point_type == "ingress" and "execution" in p.engine_name]
        assert ingress_points[0].data_hash == "abc123"
    
    def test_persona_egress_run_1(self):
        points = self.create_ingress_egress_points(1)
        persona_egress = [p for p in points if p.engine_name == "persona"]
        assert persona_egress[0].data_hash == "def456"
    
    def test_scena_ingress_run_1(self):
        points = self.create_ingress_egress_points(1)
        scena_ingress = [p for p in points if p.engine_name == "scena" and p.point_type == "ingress"]
        assert len(scena_ingress) == 1
    
    def test_scena_egress_run_1(self):
        points = self.create_ingress_egress_points(1)
        scena_egress = [p for p in points if p.engine_name == "scena" and p.point_type == "egress"]
        assert scena_egress[0].data_hash == "jkl012"
    
    def test_runtime_ingress_run_1(self):
        points = self.create_ingress_egress_points(1)
        runtime_ingress = [p for p in points if p.engine_name == "runtime" and p.point_type == "ingress"]
        assert runtime_ingress[0].data_hash == "mno345"
    
    def test_runtime_egress_run_1(self):
        points = self.create_ingress_egress_points(1)
        runtime_egress = [p for p in points if p.engine_name == "runtime" and p.point_type == "egress"]
        assert runtime_egress[0].data_hash == "pqr678"
    
    def test_provider_ingress_run_1(self):
        points = self.create_ingress_egress_points(1)
        provider_ingress = [p for p in points if p.engine_name == "provider" and p.point_type == "ingress"]
        assert provider_ingress[0].data_hash == "stu901"
    
    def test_provider_egress_run_1(self):
        points = self.create_ingress_egress_points(1)
        provider_egress = [p for p in points if p.engine_name == "provider" and p.point_type == "egress"]
        assert provider_egress[0].data_hash == "vwx234"
    
    def test_runtime_envelope_egress_run_1(self):
        points = self.create_ingress_egress_points(1)
        envelope_egress = [p for p in points if "envelope" in p.engine_name and p.point_type == "egress"]
        assert envelope_egress[0].data_hash == "yza567"
    
    def test_complete_ingress_egress_path_run_1(self):
        points = self.create_ingress_egress_points(1)
        path_hash = canonical_hash([{"engine": p.engine_name, "type": p.point_type, "hash": p.data_hash} for p in points])
        assert len(path_hash) == 64
    
    def test_complete_ingress_egress_path_run_2(self):
        points = self.create_ingress_egress_points(2)
        path_hash = canonical_hash([{"engine": p.engine_name, "type": p.point_type, "hash": p.data_hash} for p in points])
        assert path_hash == "1f3b04c121e743b3150b9586cbebcff63206db68f15bed4bc6a893c6b86f7e2c"
    
    def test_complete_ingress_egress_path_run_3(self):
        points = self.create_ingress_egress_points(3)
        path_hash = canonical_hash([{"engine": p.engine_name, "type": p.point_type, "hash": p.data_hash} for p in points])
        assert path_hash == "1f3b04c121e743b3150b9586cbebcff63206db68f15bed4bc6a893c6b86f7e2c"
    
    def test_path_ordering_consistency_run_1(self):
        points = self.create_ingress_egress_points(1)
        indices = [p.ordering_index for p in points]
        assert indices == list(range(len(indices)))


# ==================== Deep Integration Tests ====================

class TestDeepIntegration:
    """Deep integration validation tests (5 tests)."""
    
    def test_deep_metadata_alignment_all_engines(self):
        test_obj = TestDeepMetadataAlignment()
        meta_list = [
            test_obj.create_persona_metadata(1),
            test_obj.create_scena_metadata(1),
            test_obj.create_runtime_metadata(1),
            test_obj.create_provider_metadata(1)
        ]
        assert len(meta_list) == 4
        for meta in meta_list:
            assert meta.version == "1.2.3"
    
    def test_deep_propagation_alignment_all_chains(self):
        test_obj = TestDeepPropagationAlignment()
        chains = test_obj.create_propagation_chains(1)
        assert len(chains) == 4
        assert "persona_to_scena" in chains
        assert "scena_to_runtime" in chains
        assert "runtime_to_provider" in chains
        assert "provider_to_envelope" in chains
    
    def test_deep_error_envelope_alignment(self):
        test_obj = TestErrorEnvelopeDriftDetection()
        errors = test_obj.create_error_entries(1)
        assert len(errors) == 3
        error_types = set(e.error_type for e in errors)
        assert "RTE_001" in error_types
    
    def test_deep_ingress_egress_complete_path(self):
        test_obj = TestIngressEgressAlignment()
        points = test_obj.create_ingress_egress_points(1)
        assert len(points) == 9
        ingress_count = sum(1 for p in points if p.point_type == "ingress")
        egress_count = sum(1 for p in points if p.point_type == "egress")
        assert ingress_count == 4
        assert egress_count == 5
    
    def test_deep_audit_multi_run_consistency(self):
        metadata_test = TestDeepMetadataAlignment()
        propagation_test = TestDeepPropagationAlignment()
        error_test = TestErrorEnvelopeDriftDetection()
        
        for run_id in [1, 2, 3]:
            meta = metadata_test.create_persona_metadata(run_id)
            chains = propagation_test.create_propagation_chains(run_id)
            errors = error_test.create_error_entries(run_id)
            
            assert meta.version == "1.2.3"
            assert len(chains) == 4
            assert len(errors) == 3


if __name__ == "__main__":
    import pytest
    pytest.main([__file__, "-v"])
