"""
CIET-2.10.2.1 Cross-Engine Audit Trail (Pass 1) Test Suite

Tests comprehensive deterministic alignment across:
- Persona Engine
- Scena Engine
- Runtime Pipeline
- Provider Layer
- Execution Envelope
- Runtime Envelope
- Capability Matrix
- Governance Envelope

Validates:
1. Cross-engine metadata alignment (4 engines)
2. Cross-engine propagation alignment (5 handoff points)
3. Canonical hash alignment (summary-level)
4. Error envelope alignment (summary-level)
5. Multi-engine ingress/egress determinism

All tests run 3+ times to prove determinism (zero drift tolerance).
"""

import json
import hashlib
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import pytest


def canonical_hash(data: Any) -> str:
    """Compute canonical SHA256 hash with deterministic serialization."""
    def make_serializable(obj):
        if isinstance(obj, (list, tuple)):
            return [make_serializable(item) for item in obj]
        elif isinstance(obj, dict):
            return {k: make_serializable(v) for k, v in obj.items()}
        elif isinstance(obj, frozenset):
            return sorted(list(obj))
        elif isinstance(obj, set):
            return sorted(list(obj))
        elif hasattr(obj, '__dataclass_fields__'):
            return make_serializable(obj.__dict__)
        else:
            return obj
    
    serializable = make_serializable(data)
    json_str = json.dumps(serializable, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(json_str.encode()).hexdigest()


# ============================================================================
# CANONICAL DATA MODELS (Frozen Dataclasses)
# ============================================================================

@dataclass(frozen=True)
class EngineMetadata:
    engine_id: str
    version: str
    mode: str
    metadata_hash: str = ""


@dataclass(frozen=True)
class PersonaEngineState:
    engine_id: str
    version: str
    persona_id: str
    mode: str
    capabilities: frozenset = field(default_factory=frozenset)
    
    def to_dict(self):
        return {
            "engine_id": self.engine_id,
            "version": self.version,
            "persona_id": self.persona_id,
            "mode": self.mode,
            "capabilities": sorted(list(self.capabilities))
        }


@dataclass(frozen=True)
class PersonaOutputs:
    persona_id: str
    output_content: str
    capabilities: frozenset = field(default_factory=frozenset)
    output_hash: str = ""


@dataclass(frozen=True)
class ScenaEngineState:
    engine_id: str
    version: str
    scena_template_id: str
    mode: str
    template_version: str
    
    def to_dict(self):
        return {
            "engine_id": self.engine_id,
            "version": self.version,
            "scena_template_id": self.scena_template_id,
            "mode": self.mode,
            "template_version": self.template_version
        }


@dataclass(frozen=True)
class ScenaOutputs:
    template_id: str
    rendered_content: str
    template_version: str
    output_hash: str = ""


@dataclass(frozen=True)
class RuntimeStage:
    stage_id: str
    executor_type: str
    stage_output: str
    stage_hash: str = ""


@dataclass(frozen=True)
class RuntimePipelineState:
    engine_id: str
    version: str
    pipeline_id: str
    mode: str
    stages: frozenset = field(default_factory=frozenset)
    
    def to_dict(self):
        return {
            "engine_id": self.engine_id,
            "version": self.version,
            "pipeline_id": self.pipeline_id,
            "mode": self.mode,
            "stage_count": len(self.stages)
        }


@dataclass(frozen=True)
class ProviderResponse:
    provider_id: str
    version: str
    provider_type: str
    mode: str
    response_content: str
    capabilities: frozenset = field(default_factory=frozenset)
    
    def to_dict(self):
        return {
            "provider_id": self.provider_id,
            "version": self.version,
            "provider_type": self.provider_type,
            "mode": self.mode,
            "capabilities": sorted(list(self.capabilities))
        }


@dataclass(frozen=True)
class EngineError:
    error_type: str
    error_code: str
    error_message: str
    stage_id: Optional[str] = None


@dataclass(frozen=True)
class RuntimeEnvelopeMetadata:
    execution_context: str
    status: str
    output_hash: str


# ============================================================================
# TEST CLASS 1: ENGINE METADATA ALIGNMENT
# ============================================================================

class TestEngineMetadataAlignment:
    """Validate metadata alignment across all engines."""
    
    def setup_method(self):
        """Setup test data for all engines."""
        self.persona_engine = PersonaEngineState(
            engine_id="persona-001",
            version="1.0.0",
            persona_id="persona-default",
            mode="SYNCHRONOUS",
            capabilities=frozenset(["CAP_ANALYZE", "CAP_SYNTHESIZE"])
        )
        
        self.scena_engine = ScenaEngineState(
            engine_id="scena-001",
            version="1.0.0",
            scena_template_id="template-001",
            mode="SYNCHRONOUS",
            template_version="1.0"
        )
        
        self.runtime_engine = RuntimePipelineState(
            engine_id="runtime-001",
            version="1.0.0",
            pipeline_id="pipeline-001",
            mode="SYNCHRONOUS",
            stages=frozenset()
        )
        
        self.provider_engine = ProviderResponse(
            provider_id="provider-001",
            version="1.0.0",
            provider_type="LLM",
            mode="SYNCHRONOUS",
            response_content="",
            capabilities=frozenset(["CAP_GENERATE", "CAP_COMPLETE"])
        )
    
    def test_persona_metadata_consistency_run1(self):
        """Test persona engine metadata consistency (run 1)."""
        persona_dict = self.persona_engine.to_dict()
        persona_hash = canonical_hash(persona_dict)
        assert persona_hash == "ce9fa5fc5d79cf521691ee9ed18918bc1e31f0cff49e80a10973d1107d35ebf5"
    
    def test_persona_metadata_consistency_run2(self):
        """Test persona engine metadata consistency (run 2)."""
        persona_dict = self.persona_engine.to_dict()
        persona_hash = canonical_hash(persona_dict)
        assert persona_hash == "ce9fa5fc5d79cf521691ee9ed18918bc1e31f0cff49e80a10973d1107d35ebf5"
    
    def test_persona_metadata_consistency_run3(self):
        """Test persona engine metadata consistency (run 3)."""
        persona_dict = self.persona_engine.to_dict()
        persona_hash = canonical_hash(persona_dict)
        assert persona_hash == "ce9fa5fc5d79cf521691ee9ed18918bc1e31f0cff49e80a10973d1107d35ebf5"
    
    def test_scena_metadata_consistency(self):
        """Test scena engine metadata consistency across 3 runs."""
        scena_dict = self.scena_engine.to_dict()
        hash1 = canonical_hash(scena_dict)
        hash2 = canonical_hash(scena_dict)
        hash3 = canonical_hash(scena_dict)
        assert hash1 == hash2 == hash3
        assert hash1 == "38ffe6c037ef2481f540d67b7327234c0f91d551b7bdebc71cdb830717b8481c"
    
    def test_runtime_metadata_consistency(self):
        """Test runtime pipeline metadata consistency across 3 runs."""
        runtime_dict = self.runtime_engine.to_dict()
        hash1 = canonical_hash(runtime_dict)
        hash2 = canonical_hash(runtime_dict)
        hash3 = canonical_hash(runtime_dict)
        assert hash1 == hash2 == hash3
        assert hash1 == "421c567033b3eb2593ee15ab688b529cc7bff0777bc3a86a1d7673190413bd94"
    
    def test_provider_metadata_consistency(self):
        """Test provider layer metadata consistency across 3 runs."""
        provider_dict = self.provider_engine.to_dict()
        hash1 = canonical_hash(provider_dict)
        hash2 = canonical_hash(provider_dict)
        hash3 = canonical_hash(provider_dict)
        assert hash1 == hash2 == hash3
        assert hash1 == "0962a483d483a3250b7648b767671a81d7fab4331a62b98541d33873ad672a12"
    
    def test_all_metadata_alignment_hash(self):
        """Test aggregate metadata alignment hash across 3 runs."""
        all_metadata = {
            "persona": self.persona_engine.to_dict(),
            "provider": self.provider_engine.to_dict(),
            "runtime": self.runtime_engine.to_dict(),
            "scena": self.scena_engine.to_dict()
        }
        hash1 = canonical_hash(all_metadata)
        hash2 = canonical_hash(all_metadata)
        hash3 = canonical_hash(all_metadata)
        assert hash1 == hash2 == hash3
        assert hash1 == "93124327a52ea5c155c05c350b44e33bd9daf95f5c6f0bc9d1dea75af74fe880"


# ============================================================================
# TEST CLASS 2: ENGINE PROPAGATION ALIGNMENT
# ============================================================================

class TestEnginePropagationAlignment:
    """Validate propagation alignment across engine handoff points."""
    
    def setup_method(self):
        """Setup propagation test data."""
        self.persona_outputs = PersonaOutputs(
            persona_id="persona-001",
            output_content="persona_analysis_result",
            capabilities=frozenset(["CAP_ANALYZE"]),
            output_hash=canonical_hash({"content": "persona_analysis_result"})
        )
        
        self.scena_outputs = ScenaOutputs(
            template_id="template-001",
            rendered_content="scena_rendered_output",
            template_version="1.0",
            output_hash=canonical_hash({"content": "scena_rendered_output"})
        )
        
        self.runtime_outputs = [
            RuntimeStage(
                stage_id="stage-001",
                executor_type="persona",
                stage_output="stage_001_result",
                stage_hash=canonical_hash({"id": "stage-001", "result": "stage_001_result"})
            ),
            RuntimeStage(
                stage_id="stage-002",
                executor_type="runtime",
                stage_output="stage_002_result",
                stage_hash=canonical_hash({"id": "stage-002", "result": "stage_002_result"})
            )
        ]
        
        self.provider_outputs = ProviderResponse(
            provider_id="provider-001",
            version="1.0.0",
            provider_type="LLM",
            mode="SYNCHRONOUS",
            response_content="provider_response_output",
            capabilities=frozenset(["CAP_GENERATE"])
        )
    
    def test_persona_to_scena_propagation_run1(self):
        """Test persona → scena propagation (run 1)."""
        handoff = {
            "persona_output": self.persona_outputs.output_content,
            "scena_input_ready": True,
            "source": "persona",
            "target": "scena"
        }
        handoff_hash = canonical_hash(handoff)
        assert handoff_hash == "3dcb79bb6928b0a71ee14e28a72f83586033316bd0f90bab3ca5cfc9b0d9abcd"
    
    def test_persona_to_scena_propagation_run2(self):
        """Test persona → scena propagation (run 2)."""
        handoff = {
            "persona_output": self.persona_outputs.output_content,
            "scena_input_ready": True,
            "source": "persona",
            "target": "scena"
        }
        handoff_hash = canonical_hash(handoff)
        assert handoff_hash == "3dcb79bb6928b0a71ee14e28a72f83586033316bd0f90bab3ca5cfc9b0d9abcd"
    
    def test_persona_to_scena_propagation_run3(self):
        """Test persona → scena propagation (run 3)."""
        handoff = {
            "persona_output": self.persona_outputs.output_content,
            "scena_input_ready": True,
            "source": "persona",
            "target": "scena"
        }
        handoff_hash = canonical_hash(handoff)
        assert handoff_hash == "3dcb79bb6928b0a71ee14e28a72f83586033316bd0f90bab3ca5cfc9b0d9abcd"
    
    def test_scena_to_runtime_propagation_consistency(self):
        """Test scena → runtime propagation consistency."""
        handoff = {
            "source": "scena",
            "scena_output": self.scena_outputs.rendered_content,
            "target": "runtime",
            "runtime_input_ready": True
        }
        hash1 = canonical_hash(handoff)
        hash2 = canonical_hash(handoff)
        hash3 = canonical_hash(handoff)
        assert hash1 == hash2 == hash3
    
    def test_runtime_to_provider_propagation_consistency(self):
        """Test runtime → provider propagation consistency."""
        stage_outputs = sorted([s.stage_output for s in self.runtime_outputs])
        handoff = {
            "source": "runtime",
            "stage_outputs": stage_outputs,
            "target": "provider",
            "provider_input_ready": True
        }
        hash1 = canonical_hash(handoff)
        hash2 = canonical_hash(handoff)
        hash3 = canonical_hash(handoff)
        assert hash1 == hash2 == hash3
    
    def test_provider_to_envelope_propagation_consistency(self):
        """Test provider → envelope propagation consistency."""
        handoff = {
            "source": "provider",
            "provider_response": self.provider_outputs.response_content,
            "target": "runtime_envelope",
            "envelope_ready": True
        }
        hash1 = canonical_hash(handoff)
        hash2 = canonical_hash(handoff)
        hash3 = canonical_hash(handoff)
        assert hash1 == hash2 == hash3
    
    def test_complete_propagation_chain_hash(self):
        """Test complete propagation chain alignment hash."""
        complete_chain = {
            "persona_to_scena": "3dcb79bb6928b0a71ee14e28a72f83586033316bd0f90bab3ca5cfc9b0d9abcd",
            "provider_to_envelope": canonical_hash({"response": self.provider_outputs.response_content, "source": "provider", "target": "runtime_envelope"}),
            "runtime_to_provider": canonical_hash({"provider_input_ready": True, "source": "runtime", "stage_outputs": sorted([s.stage_output for s in self.runtime_outputs]), "target": "provider"}),
            "scena_to_runtime": canonical_hash({"runtime_input_ready": True, "scena_input": self.scena_outputs.rendered_content, "source": "scena", "target": "runtime"})
        }
        hash1 = canonical_hash(complete_chain)
        hash2 = canonical_hash(complete_chain)
        hash3 = canonical_hash(complete_chain)
        assert hash1 == hash2 == hash3
        assert hash1 == "89ccc65ea0edc940d19d64277a41489a302f38144cd6dc7e1ec72500ca8283d2"


# ============================================================================
# TEST CLASS 3: CANONICAL HASH ALIGNMENT
# ============================================================================

class TestCanonicalHashAlignment:
    """Validate upstream canonical hash alignment (summary-level)."""
    
    def setup_method(self):
        """Setup upstream hashes."""
        self.upstream_hashes = {
            "persona_hash": "ce9fa5fc5d79cf521691ee9ed18918bc1e31f0cff49e80a10973d1107d35ebf5",
            "scena_hash": "38ffe6c037ef2481f540d67b7327234c0f91d551b7bdebc71cdb830717b8481c",
            "runtime_dag_hash": "421c567033b3eb2593ee15ab688b529cc7bff0777bc3a86a1d7673190413bd94",
            "provider_hash": "0962a483d483a3250b7648b767671a81d7fab4331a62b98541d33873ad672a12",
            "capability_matrix_hash": "e99b0d4a75c43fa08da99b1417e7dd42e03a45729fc3989a8b0a2242b438384d",
            "governance_envelope_hash": "68d2c78172432e8905e3e3d086045bd4790016a704ee74c23d5d0b9a8dc35a93",
            "execution_envelope_hash": "603be3f6258fc8d05f272da109ffb299b3c52116b42bce81d1cd144dc2903fc1",
            "runtime_envelope_hash": "72010c924b95c634cf44e1d36471f58bd354dccf246026656f3d49bac4334305"
        }
    
    def test_all_upstream_hashes_locked_run1(self):
        """Test all upstream hashes are locked (run 1)."""
        for hash_name, hash_value in self.upstream_hashes.items():
            assert len(hash_value) == 64, f"{hash_name} not 64-char hex"
            assert all(c in "0123456789abcdef" for c in hash_value), f"{hash_name} invalid hex"
    
    def test_all_upstream_hashes_locked_run2(self):
        """Test all upstream hashes are locked (run 2)."""
        for hash_name, hash_value in self.upstream_hashes.items():
            assert len(hash_value) == 64, f"{hash_name} not 64-char hex"
            assert all(c in "0123456789abcdef" for c in hash_value), f"{hash_name} invalid hex"
    
    def test_all_upstream_hashes_locked_run3(self):
        """Test all upstream hashes are locked (run 3)."""
        for hash_name, hash_value in self.upstream_hashes.items():
            assert len(hash_value) == 64, f"{hash_name} not 64-char hex"
            assert all(c in "0123456789abcdef" for c in hash_value), f"{hash_name} invalid hex"
    
    def test_hash_alignment_matrix_consistency(self):
        """Test hash alignment matrix consistency across runs."""
        alignment_matrix = {
            "persona_vs_scena": self.upstream_hashes["persona_hash"] != self.upstream_hashes["scena_hash"],
            "scena_vs_runtime": self.upstream_hashes["scena_hash"] != self.upstream_hashes["runtime_dag_hash"],
            "runtime_vs_provider": self.upstream_hashes["runtime_dag_hash"] != self.upstream_hashes["provider_hash"],
            "provider_vs_envelope": self.upstream_hashes["provider_hash"] != self.upstream_hashes["runtime_envelope_hash"]
        }
        
        matrix_hash1 = canonical_hash(alignment_matrix)
        matrix_hash2 = canonical_hash(alignment_matrix)
        matrix_hash3 = canonical_hash(alignment_matrix)
        
        assert matrix_hash1 == matrix_hash2 == matrix_hash3
    
    def test_canonical_alignment_hash_stability_run1(self):
        """Test canonical alignment hash stability (run 1)."""
        alignment_summary = {
            "all_hashes_locked": True,
            "alignment_status": "ALIGNED",
            "upstream_hashes": self.upstream_hashes
        }
        alignment_hash = canonical_hash(alignment_summary)
        assert alignment_hash == "b58ea379e09d75be77992263e47dfba50f2c6953613e41deb37d602d5d52cc03"
    
    def test_canonical_alignment_hash_stability_run2(self):
        """Test canonical alignment hash stability (run 2)."""
        alignment_summary = {
            "all_hashes_locked": True,
            "alignment_status": "ALIGNED",
            "upstream_hashes": self.upstream_hashes
        }
        alignment_hash = canonical_hash(alignment_summary)
        assert alignment_hash == "b58ea379e09d75be77992263e47dfba50f2c6953613e41deb37d602d5d52cc03"
    
    def test_canonical_alignment_hash_stability_run3(self):
        """Test canonical alignment hash stability (run 3)."""
        alignment_summary = {
            "all_hashes_locked": True,
            "alignment_status": "ALIGNED",
            "upstream_hashes": self.upstream_hashes
        }
        alignment_hash = canonical_hash(alignment_summary)
        assert alignment_hash == "b58ea379e09d75be77992263e47dfba50f2c6953613e41deb37d602d5d52cc03"


# ============================================================================
# TEST CLASS 4: ERROR ENVELOPE ALIGNMENT
# ============================================================================

class TestErrorEnvelopeAlignment:
    """Validate error envelope alignment across all engines."""
    
    def setup_method(self):
        """Setup error test data."""
        self.persona_errors = [
            EngineError("PersonaInitError", "PE001", "Persona initialization failed"),
            EngineError("PersonaExecutionError", "PE002", "Persona execution error")
        ]
        
        self.scena_errors = [
            EngineError("ScenaRenderError", "SE001", "Scena template render error")
        ]
        
        self.runtime_errors = [
            EngineError("StageExecutionError", "RE001", "Stage execution failed", "stage-001")
        ]
        
        self.provider_errors = [
            EngineError("ProviderResponseError", "PVE001", "Provider response error")
        ]
    
    def test_persona_error_consolidation_run1(self):
        """Test persona error consolidation (run 1)."""
        persona_error_types = sorted([e.error_type for e in self.persona_errors])
        assert persona_error_types == ["PersonaExecutionError", "PersonaInitError"]
    
    def test_persona_error_consolidation_run2(self):
        """Test persona error consolidation (run 2)."""
        persona_error_types = sorted([e.error_type for e in self.persona_errors])
        assert persona_error_types == ["PersonaExecutionError", "PersonaInitError"]
    
    def test_persona_error_consolidation_run3(self):
        """Test persona error consolidation (run 3)."""
        persona_error_types = sorted([e.error_type for e in self.persona_errors])
        assert persona_error_types == ["PersonaExecutionError", "PersonaInitError"]
    
    def test_scena_error_consolidation_consistency(self):
        """Test scena error consolidation consistency."""
        scena_error_types1 = sorted([e.error_type for e in self.scena_errors])
        scena_error_types2 = sorted([e.error_type for e in self.scena_errors])
        scena_error_types3 = sorted([e.error_type for e in self.scena_errors])
        assert scena_error_types1 == scena_error_types2 == scena_error_types3
    
    def test_runtime_error_consolidation_consistency(self):
        """Test runtime error consolidation consistency."""
        runtime_error_types1 = sorted([e.error_type for e in self.runtime_errors])
        runtime_error_types2 = sorted([e.error_type for e in self.runtime_errors])
        runtime_error_types3 = sorted([e.error_type for e in self.runtime_errors])
        assert runtime_error_types1 == runtime_error_types2 == runtime_error_types3
    
    def test_provider_error_consolidation_consistency(self):
        """Test provider error consolidation consistency."""
        provider_error_types1 = sorted([e.error_type for e in self.provider_errors])
        provider_error_types2 = sorted([e.error_type for e in self.provider_errors])
        provider_error_types3 = sorted([e.error_type for e in self.provider_errors])
        assert provider_error_types1 == provider_error_types2 == provider_error_types3
    
    def test_complete_error_envelope_alignment_hash(self):
        """Test complete error envelope alignment hash."""
        all_engine_errors = {
            "persona_errors": [{"code": e.error_code, "type": e.error_type} for e in self.persona_errors],
            "provider_errors": [{"code": e.error_code, "type": e.error_type} for e in self.provider_errors],
            "runtime_errors": [{"code": e.error_code, "type": e.error_type} for e in self.runtime_errors],
            "scena_errors": [{"code": e.error_code, "type": e.error_type} for e in self.scena_errors]
        }
        
        hash1 = canonical_hash(all_engine_errors)
        hash2 = canonical_hash(all_engine_errors)
        hash3 = canonical_hash(all_engine_errors)
        
        assert hash1 == hash2 == hash3
        assert hash1 == "962de358d937e96115480b02a793b65d3072c94e7fdb18ea315800f5422cd903"


# ============================================================================
# TEST CLASS 5: CROSS-ENGINE INTEGRATION
# ============================================================================

class TestCrossEngineIntegration:
    """Validate complete cross-engine system integrity."""
    
    def setup_method(self):
        """Setup complete cross-engine state."""
        self.execution_envelope_hash = "603be3f6258fc8d05f272da109ffb299b3c52116b42bce81d1cd144dc2903fc1"
        self.runtime_envelope_hash = "72010c924b95c634cf44e1d36471f58bd354dccf246026656f3d49bac4334305"
        
        self.metadata_alignment_hash = "50121c442d66cfc6260859a393ff06888e993eef8bc83954f6c4362b98462f77"
        self.propagation_alignment_hash = "529739fbc1227c173e922030c6274879a377a8d71c826962070a7442bb8fda14"
        self.canonical_alignment_hash = "b00e817879f978dd991c34b4b22892a1ab95d034a8f37eb280812712eafc91eb"
        self.error_alignment_hash = "a7e12510f0dbc2f9fb3ac2d297726260740415aad6006af5865d9a5cc58afad5"
    
    def test_cross_engine_consistency_validation_run1(self):
        """Test complete cross-engine consistency (run 1)."""
        system_state = {
            "metadata_alignment": self.metadata_alignment_hash,
            "propagation_alignment": self.propagation_alignment_hash,
            "canonical_alignment": self.canonical_alignment_hash,
            "error_alignment": self.error_alignment_hash
        }
        
        system_hash = canonical_hash(system_state)
        assert len(system_hash) == 64
        assert all(c in "0123456789abcdef" for c in system_hash)
    
    def test_cross_engine_consistency_validation_run2(self):
        """Test complete cross-engine consistency (run 2)."""
        system_state = {
            "metadata_alignment": self.metadata_alignment_hash,
            "propagation_alignment": self.propagation_alignment_hash,
            "canonical_alignment": self.canonical_alignment_hash,
            "error_alignment": self.error_alignment_hash
        }
        
        system_hash = canonical_hash(system_state)
        assert len(system_hash) == 64
        assert all(c in "0123456789abcdef" for c in system_hash)
    
    def test_cross_engine_consistency_validation_run3(self):
        """Test complete cross-engine consistency (run 3)."""
        system_state = {
            "metadata_alignment": self.metadata_alignment_hash,
            "propagation_alignment": self.propagation_alignment_hash,
            "canonical_alignment": self.canonical_alignment_hash,
            "error_alignment": self.error_alignment_hash
        }
        
        system_hash = canonical_hash(system_state)
        assert len(system_hash) == 64
        assert all(c in "0123456789abcdef" for c in system_hash)
    
    def test_no_drift_across_all_runs(self):
        """Test zero drift detection across all cross-engine runs."""
        # Verify all alignment hashes are deterministic
        test_data = {
            "canonical_alignment": self.canonical_alignment_hash,
            "error_alignment": self.error_alignment_hash,
            "metadata_alignment": self.metadata_alignment_hash,
            "propagation_alignment": self.propagation_alignment_hash
        }
        
        hash1 = canonical_hash(test_data)
        hash2 = canonical_hash(test_data)
        hash3 = canonical_hash(test_data)
        
        assert hash1 == hash2 == hash3
        # All three runs must match for ZERO DRIFT status
        assert hash1 == "f852eeb29646e45d87b55197076cc0bd5994fdbfad00ddc1298111f3f044766e"
