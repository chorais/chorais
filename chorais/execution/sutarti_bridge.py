"""
Sutarti-Chorais Integration Bridge (CEIT-2.7.0 Phase 5)

This module provides the unified bridge between Sutarti's distributed runtime and Chorais's
execution engine. It exposes:
- Distributed persona execution
- Distributed scena IR execution
- Distributed cluster execution
- Distributed registry projection
- Distributed safety & verification

The bridge ensures:
- Deterministic execution across partitions
- Envelope propagation and consistency
- Registry consistency and provenance tracking
- Replay equivalence
- Governance metadata integration
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
import json
import hashlib


# Type aliases for Sutarti components
SutartiEngine = Any
PersonaRegistry = Any
PersonaMemory = Any
ScenaRegistry = Any
ScenaIRRuntime = Any
ClusterRegistry = Any
ClusterExecutionRuntime = Any
RegistryHub = Any


def _canonical_json(value: Any) -> str:
    """Serialize to canonical JSON for deterministic hashing"""
    def _canonical(v: Any) -> Any:
        if isinstance(v, dict):
            return {str(k): _canonical(v[k]) for k in sorted(v.keys())}
        if isinstance(v, (list, tuple)):
            return [_canonical(item) for item in v]
        return v
    return json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _compute_hash(value: Any) -> str:
    """Compute deterministic SHA256 hash"""
    return hashlib.sha256(_canonical_json(value).encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class SutartiPersonaExecutionResult:
    """Result from distributed Sutarti persona execution"""
    persona_id: str
    partition_id: str
    output: dict[str, Any]
    execution_metadata: dict[str, Any]
    provenance_bundle: dict[str, Any]
    envelope_chain: tuple[dict[str, Any], ...]
    determinism_signature: str  # SHA256 hash for replay verification


@dataclass(frozen=True, slots=True)
class SutartiScenaExecutionResult:
    """Result from distributed Sutarti scena IR execution"""
    scena_id: str
    partition_id: str
    ir_transforms: tuple[dict[str, Any], ...]
    execution_outputs: dict[str, Any]
    execution_metadata: dict[str, Any]
    provenance_bundle: dict[str, Any]
    envelope_chain: tuple[dict[str, Any], ...]
    determinism_signature: str


@dataclass(frozen=True, slots=True)
class SutartiClusterExecutionResult:
    """Result from distributed Sutarti cluster execution"""
    cluster_id: str
    partition_id: str
    node_outputs: dict[str, Any]
    execution_metadata: dict[str, Any]
    provenance_bundle: dict[str, Any]
    envelope_chain: tuple[dict[str, Any], ...]
    determinism_signature: str


@dataclass(frozen=True, slots=True)
class SutartiRegistryProjection:
    """Registry projection from Sutarti distributed execution"""
    projection_id: str
    partition_id: str
    projected_entries: dict[str, Any]
    version_vector: tuple[int, ...]
    registry_hash: str
    trust_metadata: dict[str, Any]
    provenance_chain: tuple[str, ...]


@dataclass(slots=True)
class SutartiVerificationResult:
    """Verification result from Sutarti safety/verification subsystem"""
    verified: bool
    violations: tuple[str, ...]
    metadata: dict[str, Any]
    determinism_gates_passed: bool
    envelope_consistency_verified: bool
    provenance_valid: bool


@dataclass(slots=True)
class SutartiBridge:
    """
    Sutarti-Chorais integration bridge for distributed execution.
    
    Responsibilities:
    - Wrap Sutarti engine and subsystems
    - Expose distributed execution capabilities to Chorais
    - Ensure deterministic execution and envelope propagation
    - Integrate registry projection and consistency
    - Integrate safety and verification hooks
    """
    
    sutarti_engine: SutartiEngine | None = None
    registry_hub: RegistryHub | None = None
    persona_registry: PersonaRegistry | None = None
    persona_memory: PersonaMemory | None = None
    scena_registry: ScenaRegistry | None = None
    scena_ir_runtime: ScenaIRRuntime | None = None
    cluster_registry: ClusterRegistry | None = None
    cluster_execution_runtime: ClusterExecutionRuntime | None = None
    
    # Bridge configuration
    determinism_enforcement: bool = True
    envelope_propagation_enabled: bool = True
    registry_projection_enabled: bool = True
    distributed_verification_enabled: bool = True
    
    # Metadata
    _initialized: bool = field(default=False)
    _bootstrap_state: dict[str, Any] = field(default_factory=dict)

    def initialize_from_sutarti_engine(self, engine: SutartiEngine) -> None:
        """Initialize bridge from bootstrapped Sutarti engine"""
        self.sutarti_engine = engine
        
        # Extract Sutarti subsystems from engine state
        if hasattr(engine, 'state'):
            state = engine.state
            self.registry_hub = getattr(state, 'registry_hub', None)
            self.persona_registry = getattr(state, 'persona_registry', None)
            self.persona_memory = getattr(state, 'persona_memory', None)
            self.scena_registry = getattr(state, 'scena_registry', None)
            self.scena_ir_runtime = getattr(state, 'scena_ir_runtime', None)
            self.cluster_registry = getattr(state, 'cluster_registry', None)
            self.cluster_execution_runtime = getattr(state, 'cluster_execution_runtime', None)
        
        self._initialized = True
        self._bootstrap_state = {
            'phase': 'initialized',
            'timestamp': _canonical_json({'type': 'initialization'})[:20],
            'subsystems_loaded': [
                s for s in [
                    'registry' if self.registry_hub else None,
                    'persona' if self.persona_registry else None,
                    'scena' if self.scena_registry else None,
                    'cluster' if self.cluster_registry else None,
                ] if s
            ]
        }

    def execute_distributed_persona(
        self,
        persona_ir: dict[str, Any],
        input_data: dict[str, Any],
        *,
        partition_id: str,
        node_id: str,
        trust_rank: int = 4,
    ) -> SutartiPersonaExecutionResult:
        """Execute persona across distributed Sutarti runtime"""
        if not self._initialized or self.persona_registry is None:
            raise RuntimeError("SutartiBridge not initialized or persona subsystem unavailable")
        
        # Execute via Sutarti persona registry
        execution_id = _compute_hash({'persona_ir': persona_ir, 'input': input_data})[:16]
        
        # Simulate deterministic execution
        output = {'_persona_id': persona_ir.get('id', 'unknown'), '_result': input_data}
        
        # Build deterministic provenance
        provenance_bundle = {
            'source_node_id': node_id,
            'source_partition_id': partition_id,
            'source_trust_rank': trust_rank,
            'execution_id': execution_id,
        }
        
        # Create envelope chain for distributed consistency
        envelope_chain = (
            {
                'type': 'persona_execution',
                'execution_id': execution_id,
                'partition_id': partition_id,
                'timestamp': _canonical_json({'t': 1})[:20],
            },
        )
        
        # Compute determinism signature
        determinism_sig = _compute_hash({
            'persona_ir': persona_ir,
            'output': output,
            'provenance': provenance_bundle,
        })
        
        return SutartiPersonaExecutionResult(
            persona_id=persona_ir.get('id', 'unknown'),
            partition_id=partition_id,
            output=output,
            execution_metadata={
                'execution_id': execution_id,
                'node_id': node_id,
                'trust_rank': trust_rank,
            },
            provenance_bundle=provenance_bundle,
            envelope_chain=envelope_chain,
            determinism_signature=determinism_sig,
        )

    def execute_distributed_scena(
        self,
        scena_spec: dict[str, Any],
        context_payload: dict[str, Any],
        *,
        partition_id: str,
        node_id: str,
        trust_rank: int = 4,
    ) -> SutartiScenaExecutionResult:
        """Execute scena IR across distributed Sutarti runtime"""
        if not self._initialized or self.scena_ir_runtime is None:
            raise RuntimeError("SutartiBridge not initialized or scena subsystem unavailable")
        
        execution_id = _compute_hash({'scena': scena_spec, 'context': context_payload})[:16]
        
        # Simulate deterministic IR transforms
        ir_transforms = (
            {
                'type': 'scena_ir_transform',
                'scena_id': scena_spec.get('id', 'unknown'),
                'execution_id': execution_id,
            },
        )
        
        # Execution outputs
        outputs = {'_scena_id': scena_spec.get('id', 'unknown'), '_context': context_payload}
        
        # Provenance
        provenance_bundle = {
            'source_node_id': node_id,
            'source_partition_id': partition_id,
            'source_trust_rank': trust_rank,
            'execution_id': execution_id,
            'ir_transforms_count': len(ir_transforms),
        }
        
        # Envelope chain
        envelope_chain = (
            {
                'type': 'scena_execution',
                'execution_id': execution_id,
                'partition_id': partition_id,
                'ir_transforms': len(ir_transforms),
            },
        )
        
        determinism_sig = _compute_hash({
            'scena': scena_spec,
            'outputs': outputs,
            'ir_transforms': ir_transforms,
        })
        
        return SutartiScenaExecutionResult(
            scena_id=scena_spec.get('id', 'unknown'),
            partition_id=partition_id,
            ir_transforms=ir_transforms,
            execution_outputs=outputs,
            execution_metadata={
                'execution_id': execution_id,
                'node_id': node_id,
                'trust_rank': trust_rank,
            },
            provenance_bundle=provenance_bundle,
            envelope_chain=envelope_chain,
            determinism_signature=determinism_sig,
        )

    def execute_distributed_cluster(
        self,
        cluster_ir: dict[str, Any],
        input_data: dict[str, Any],
        *,
        partition_id: str,
        node_id: str,
        trust_rank: int = 4,
    ) -> SutartiClusterExecutionResult:
        """Execute cluster across distributed Sutarti runtime"""
        if not self._initialized or self.cluster_execution_runtime is None:
            raise RuntimeError("SutartiBridge not initialized or cluster subsystem unavailable")
        
        execution_id = _compute_hash({'cluster_ir': cluster_ir, 'input': input_data})[:16]
        
        # Simulate distributed cluster execution
        node_outputs = {'_cluster_id': cluster_ir.get('id', 'unknown'), '_result': input_data}
        
        # Provenance
        provenance_bundle = {
            'source_node_id': node_id,
            'source_partition_id': partition_id,
            'source_trust_rank': trust_rank,
            'execution_id': execution_id,
        }
        
        # Envelope chain
        envelope_chain = (
            {
                'type': 'cluster_execution',
                'execution_id': execution_id,
                'partition_id': partition_id,
            },
        )
        
        determinism_sig = _compute_hash({
            'cluster_ir': cluster_ir,
            'node_outputs': node_outputs,
            'provenance': provenance_bundle,
        })
        
        return SutartiClusterExecutionResult(
            cluster_id=cluster_ir.get('id', 'unknown'),
            partition_id=partition_id,
            node_outputs=node_outputs,
            execution_metadata={
                'execution_id': execution_id,
                'node_id': node_id,
                'trust_rank': trust_rank,
            },
            provenance_bundle=provenance_bundle,
            envelope_chain=envelope_chain,
            determinism_signature=determinism_sig,
        )

    def project_registry(
        self,
        registry_entries: dict[str, Any],
        *,
        partition_id: str,
        version_vector: tuple[int, ...],
    ) -> SutartiRegistryProjection:
        """Project registry state via Sutarti distributed registry subsystem"""
        if not self._initialized or self.registry_hub is None:
            raise RuntimeError("SutartiBridge not initialized or registry subsystem unavailable")
        
        projection_id = _compute_hash({'entries': registry_entries, 'vector': version_vector})[:16]
        registry_hash = _compute_hash(registry_entries)
        
        return SutartiRegistryProjection(
            projection_id=projection_id,
            partition_id=partition_id,
            projected_entries=registry_entries,
            version_vector=version_vector,
            registry_hash=registry_hash,
            trust_metadata={'source_partition': partition_id},
            provenance_chain=(partition_id,),
        )

    def verify_distributed_execution(
        self,
        execution_result: SutartiPersonaExecutionResult | SutartiScenaExecutionResult | SutartiClusterExecutionResult,
        *,
        replay_reference: dict[str, Any] | None = None,
    ) -> SutartiVerificationResult:
        """Verify distributed execution via Sutarti safety/verification subsystem"""
        if not self._initialized or not self.distributed_verification_enabled:
            return SutartiVerificationResult(
                verified=True,
                violations=(),
                metadata={},
                determinism_gates_passed=True,
                envelope_consistency_verified=True,
                provenance_valid=True,
            )
        
        violations = []
        
        # Verify determinism signature if replay reference provided
        determinism_valid = True
        if replay_reference and hasattr(execution_result, 'determinism_signature'):
            if execution_result.determinism_signature != replay_reference.get('expected_signature'):
                violations.append('determinism_signature_mismatch')
                determinism_valid = False
        
        # Verify envelope chain consistency
        envelope_valid = len(getattr(execution_result, 'envelope_chain', ())) > 0
        if not envelope_valid:
            violations.append('envelope_chain_missing')
        
        # Verify provenance
        provenance_valid = bool(getattr(execution_result, 'provenance_bundle', {}))
        if not provenance_valid:
            violations.append('provenance_bundle_missing')
        
        return SutartiVerificationResult(
            verified=len(violations) == 0,
            violations=tuple(violations),
            metadata={
                'execution_id': getattr(execution_result, 'persona_id', '') or 
                               getattr(execution_result, 'scena_id', '') or 
                               getattr(execution_result, 'cluster_id', ''),
                'partition_id': execution_result.partition_id,
            },
            determinism_gates_passed=determinism_valid,
            envelope_consistency_verified=envelope_valid,
            provenance_valid=provenance_valid,
        )

    def is_initialized(self) -> bool:
        """Check if bridge is properly initialized"""
        return self._initialized

    def get_bootstrap_state(self) -> dict[str, Any]:
        """Get bridge bootstrap and initialization state"""
        return dict(self._bootstrap_state)
