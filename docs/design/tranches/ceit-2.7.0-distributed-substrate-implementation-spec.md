# CEIT-2.7.0 — Distributed Substrate Implementation Specification

**Status**: Detailed technical specification for implementation  
**Date**: 2026-07-14  
**Version**: 1.0 (Implementation-ready)

---

## 1. Extension Specifications (Modify 9 Existing Files)

### 1.1 `chorais/runtime/sealing_v2.py` — Distributed Envelope Sealing

**Purpose**: Extend envelope sealing to support distributed multi-node execution.

**Additions** (maintain all existing code):

```python
# After imports, add:
from typing import Sequence, Protocol

# Add new dataclass after SealedRuntimeArtifactsV2:
@dataclass(frozen=True, slots=True)
class DistributedEnvelopeChain:
    """Represents parent/child envelope relationships in distributed execution."""
    envelope_id: str
    node_id: str
    partition_id: int
    parent_envelope_id: str | None = None  # None for root
    child_envelope_ids: frozenset[str] = field(default_factory=frozenset)
    sealed_at: str = field(default_factory=_canonical_timestamp)

# Add to SealingEngineV2 class:

def create_distributed_envelope(
    self,
    *,
    run_id: str,
    node_id: str,
    partition_id: int,
    parent_envelope_id: str | None,
    local_envelope: Mapping[str, Any],
) -> Mapping[str, Any]:
    """
    Create distributed envelope with chain metadata.
    
    Extends local envelope with distributed context while maintaining
    deterministic hashing and canonical form.
    """
    distributed = dict(local_envelope)
    distributed["distributed_context"] = {
        "node_id": node_id,
        "partition_id": partition_id,
        "parent_envelope_id": parent_envelope_id or "root",
        "distribution_timestamp": _canonical_timestamp(),
        "run_id": run_id,
    }
    return distributed

def merge_distributed_envelopes(
    self,
    *,
    envelopes: Sequence[Mapping[str, Any]],
    merge_strategy: str = "canonical",
    reconciled_state_hash: str | None = None,
) -> Mapping[str, Any]:
    """
    Merge envelopes from multiple partitions deterministically.
    
    Strategies:
    - canonical: Use deterministic ordering (highest partition_id + newest timestamp)
    - union: Merge all outputs (for debugging)
    - intersection: Common outputs only
    """
    if not envelopes:
        return {}
    
    if merge_strategy == "canonical":
        # Sort by partition_id (desc), then by timestamp
        sorted_envelopes = sorted(
            envelopes,
            key=lambda e: (
                -(int(e.get("distributed_context", {}).get("partition_id", 0))),
                e.get("distributed_context", {}).get("distribution_timestamp", ""),
            ),
        )
        merged = dict(sorted_envelopes[0])
        merged["merge_evidence"] = {
            "source_count": len(envelopes),
            "merge_strategy": "canonical",
            "selected_partition_id": sorted_envelopes[0]
                .get("distributed_context", {})
                .get("partition_id"),
        }
        if reconciled_state_hash:
            merged["reconciled_state_hash"] = reconciled_state_hash
        return merged
    
    # Union strategy: collect all outputs
    if merge_strategy == "union":
        merged_outputs = {}
        for env in envelopes:
            merged_outputs.update(env.get("outputs", {}))
        merged = envelopes[0] if envelopes else {}
        merged = dict(merged)
        merged["outputs"] = merged_outputs
        merged["merge_strategy"] = "union"
        return merged
    
    return {}

def distributed_envelope_hash(
    self,
    *,
    envelopes: Sequence[Mapping[str, Any]],
) -> str:
    """
    Compute deterministic hash across distributed envelopes.
    
    Uses canonical ordering to ensure same hash regardless of arrival order.
    """
    canonical_envelopes = sorted(
        envelopes,
        key=lambda e: (
            str(e.get("distributed_context", {}).get("node_id", "")),
            int(e.get("distributed_context", {}).get("partition_id", 0)),
        ),
    )
    combined = {
        "envelope_count": len(canonical_envelopes),
        "envelopes": [
            {
                "node_id": e.get("distributed_context", {}).get("node_id"),
                "partition_id": e.get("distributed_context", {}).get("partition_id"),
                "envelope_hash": _digest(e),
            }
            for e in canonical_envelopes
        ],
    }
    return _digest(combined)
```

**Integration notes**:
- All existing code remains unchanged
- New methods are additions only
- Backward compatible: single-node use `create_distributed_envelope` with `parent_envelope_id=None`

---

### 1.2 `chorais/runtime/provenance_chain.py` — Distributed Provenance Merging

**Purpose**: Extend provenance chains to support multi-node merging.

**Additions** (maintain all existing code):

```python
# Add function after compare_provenance_bundles:

def merge_distributed_provenance_bundles(
    bundles: dict[str, ProvenanceBundle],
    *,
    merge_strategy: str = "canonical",
) -> ProvenanceBundle:
    """
    Merge provenance bundles from multiple partitions deterministically.
    
    Args:
        bundles: Dict mapping partition_id -> ProvenanceBundle
        merge_strategy: "canonical" (highest id wins) or "consensus"
    
    Returns:
        Merged ProvenanceBundle with consolidated chains
    """
    if not bundles:
        return ProvenanceBundle(
            identity_chain=IdentityChain(initiator_identity=IdentityRef(id="merged", type="system")),
            governance_chain=GovernanceDecisionChain(),
            operational_chain=OperationalEventChain(),
            restart_chain=RestartEventChain(),
            lowering_chain=LoweringEventChain(),
            provider_chain=ProviderSelectionChain(),
            final_outcome=ScenaOutcome.SUCCESS,
        )
    
    # Canonical merge: select by highest partition_id
    if merge_strategy == "canonical":
        sorted_keys = sorted(bundles.keys(), key=lambda k: int(k), reverse=True)
        canonical_bundle = bundles[sorted_keys[0]]
        
        # Merge all governance decisions from all partitions
        all_governance_decisions: list[GovernanceDecision] = []
        for bundle in bundles.values():
            all_governance_decisions.extend(bundle.governance_chain.decisions)
        
        # Sort deterministically
        sorted_decisions = sorted(
            all_governance_decisions,
            key=lambda d: (d.at.iso8601_utc, d.stage, d.decision),
        )
        
        # Merge operational events
        all_operational_events: list[OperationalEvent] = []
        for bundle in bundles.values():
            all_operational_events.extend(bundle.operational_chain.events)
        sorted_operational = sorted(
            all_operational_events,
            key=lambda e: e.at.iso8601_utc,
        )
        
        return ProvenanceBundle(
            identity_chain=canonical_bundle.identity_chain,
            governance_chain=GovernanceDecisionChain(decisions=sorted_decisions),
            operational_chain=OperationalEventChain(events=sorted_operational),
            restart_chain=canonical_bundle.restart_chain,
            lowering_chain=canonical_bundle.lowering_chain,
            provider_chain=canonical_bundle.provider_chain,
            final_outcome=canonical_bundle.final_outcome,
        )
    
    # Consensus merge: all decisions from all partitions
    if merge_strategy == "consensus":
        all_governance: list[GovernanceDecision] = []
        all_operational: list[OperationalEvent] = []
        
        for bundle in bundles.values():
            all_governance.extend(bundle.governance_chain.decisions)
            all_operational.extend(bundle.operational_chain.events)
        
        sorted_governance = sorted(
            all_governance,
            key=lambda d: (d.at.iso8601_utc, d.stage),
        )
        sorted_operational = sorted(
            all_operational,
            key=lambda e: e.at.iso8601_utc,
        )
        
        first_bundle = next(iter(bundles.values()))
        return ProvenanceBundle(
            identity_chain=first_bundle.identity_chain,
            governance_chain=GovernanceDecisionChain(decisions=sorted_governance),
            operational_chain=OperationalEventChain(events=sorted_operational),
            restart_chain=first_bundle.restart_chain,
            lowering_chain=first_bundle.lowering_chain,
            provider_chain=first_bundle.provider_chain,
            final_outcome=first_bundle.final_outcome,
        )
    
    return next(iter(bundles.values()))

def distributed_provenance_hash(
    bundles: dict[str, ProvenanceBundle],
) -> str:
    """
    Compute deterministic hash across distributed provenance bundles.
    """
    canonical_order = sorted(bundles.items(), key=lambda item: item[0])
    combined_hashes = [
        {
            "partition_id": partition_id,
            "bundle_hash": canonical_hash(bundle),
        }
        for partition_id, bundle in canonical_order
    ]
    return canonical_hash(combined_hashes)
```

**Integration notes**:
- All existing code remains unchanged
- New functions added at module level
- Backward compatible: single-bundle case works with `bundles={partition_id: bundle}`

---

### 1.3 `chorais/runtime/determinism_contract.py` — Distributed Determinism Validation

**Purpose**: Extend determinism validation to support multi-partition execution.

**Additions**:

```python
# Add after DeterminismContractReport:

@dataclass(frozen=True, slots=True)
class DistributedDeterminismViolation(DeterminismViolation):
    """Determinism violation across distributed partitions."""
    partition_id: int
    node_id: str

@dataclass(frozen=True, slots=True)
class DistributedDeterminismContractReport:
    valid: bool
    violations: list[DistributedDeterminismViolation]
    partition_count: int
    determinism_confidence: float  # 0.0-1.0

# Add to DefaultDeterminismContractValidator class:

def validate_distributed(
    self,
    *,
    traces_by_partition: dict[str, list[RuntimeTraceEvent]],
    results_by_partition: dict[str, RuntimeResult],
    contexts_by_partition: dict[str, PersonaRuntimeContext],
    plans_by_partition: dict[str, ExecutablePlan],
    initial_states_by_partition: dict[str, RuntimeState],
) -> DistributedDeterminismContractReport:
    """
    Validate determinism across distributed partitions.
    
    Checks:
    1. Each partition is internally deterministic
    2. Execution order is deterministic across partitions
    3. Trace digests match across partitions (if rerun)
    """
    violations: list[DistributedDeterminismViolation] = []
    
    # Validate each partition independently
    for partition_id, trace in traces_by_partition.items():
        result = results_by_partition.get(partition_id)
        context = contexts_by_partition.get(partition_id)
        plan = plans_by_partition.get(partition_id)
        state = initial_states_by_partition.get(partition_id)
        
        if result and context and plan and state:
            single_report = self.validate(
                trace=trace,
                result=result,
                context=context,
                plan=plan,
                initial_state=state,
            )
            
            # Convert single-node violations to distributed
            for violation in single_report.violations:
                violations.append(
                    DistributedDeterminismViolation(
                        code=violation.code,
                        message=violation.message,
                        metadata=violation.metadata,
                        partition_id=int(partition_id),
                        node_id=str(partition_id),  # Placeholder
                    )
                )
    
    # Validate determinism across partitions
    trace_digests = {
        partition_id: canonical_hash(trace)
        for partition_id, trace in traces_by_partition.items()
    }
    
    unique_digests = set(trace_digests.values())
    cross_partition_determinism = (
        1.0 if len(unique_digests) == 1 else
        len(unique_digests) / max(len(trace_digests), 1)
    )
    
    # Compute overall confidence
    confidence = (
        1.0 - (len(violations) / max(len(traces_by_partition), 1)) * 0.5
    ) * cross_partition_determinism
    
    return DistributedDeterminismContractReport(
        valid=len(violations) == 0,
        violations=violations,
        partition_count=len(traces_by_partition),
        determinism_confidence=max(0.0, min(1.0, confidence)),
    )
```

**Integration notes**:
- Existing `validate()` method unchanged
- New `validate_distributed()` method added
- Uses existing single-node validator internally

---

### 1.4 `chorais/runtime/replay_contract.py` — Distributed Replay Equivalence

**Purpose**: Extend replay verification to multi-partition scenarios.

**Additions**:

```python
# Add after compare_provenance_bundles:

def compare_distributed_provenance_bundles(
    original_bundles: dict[str, ProvenanceBundle],
    replay_bundles: dict[str, ProvenanceBundle],
    *,
    prior_report: ReplayEquivalenceReport | None = None,
) -> ReplayEquivalenceReport:
    """
    Compare provenance bundles across distributed partitions.
    
    Validates that replay bundles match original across all partitions.
    """
    from chorais.runtime.provenance_chain import (
        merge_distributed_provenance_bundles,
        distributed_provenance_hash,
    )
    
    mismatches: list[ReplayMismatch] = []
    if prior_report:
        mismatches.extend(prior_report.mismatches)
    
    # Merge bundles from all partitions
    original_merged = merge_distributed_provenance_bundles(original_bundles)
    replay_merged = merge_distributed_provenance_bundles(replay_bundles)
    
    # Compare merged bundles
    if canonical_hash(original_merged) != canonical_hash(replay_merged):
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.GOVERNANCE_DECISION,
                description="Distributed provenance bundles mismatch",
                original_value=asdict(original_merged),
                replay_value=asdict(replay_merged),
            )
        )
    
    # Compare hashes across all partitions
    original_hash = distributed_provenance_hash(original_bundles)
    replay_hash = distributed_provenance_hash(replay_bundles)
    
    if original_hash != replay_hash:
        mismatches.append(
            ReplayMismatch(
                domain=ReplayMismatchDomain.OPERATIONAL_SEQUENCE,
                description="Distributed provenance hash mismatch",
                original_value={"hash": original_hash},
                replay_value={"hash": replay_hash},
            )
        )
    
    return ReplayEquivalenceReport(
        equivalent=len(mismatches) == 0,
        mismatches=mismatches,
        confidence_score=1.0 - (len(mismatches) / 10.0),  # Heuristic
    )

def distributed_replay_confidence_score(
    *,
    partition_count: int,
    determinism_confidence: float,
    equivalence_report: ReplayEquivalenceReport,
) -> dict[str, Any]:
    """
    Score replay confidence across distributed partitions.
    
    Combines:
    - Determinism confidence (multi-node determinism)
    - Equivalence confidence (replay match)
    - Partition count (more partitions = lower confidence)
    """
    partition_penalty = max(0.0, 1.0 - (partition_count * 0.05))
    combined_confidence = (
        determinism_confidence * 0.5 +
        equivalence_report.confidence_score * 0.35 +
        partition_penalty * 0.15
    )
    
    return {
        "determinism_confidence": determinism_confidence,
        "equivalence_confidence": equivalence_report.confidence_score,
        "partition_penalty": partition_penalty,
        "combined_confidence": combined_confidence,
        "partition_count": partition_count,
        "mismatch_count": len(equivalence_report.mismatches),
    }
```

**Integration notes**:
- Existing `compare_provenance_bundles()` unchanged
- New functions added
- Uses distributed merge functions

---

### 1.5 `chorais/runtime/distributed_hooks_v2.py` — Determinism Scoring

**Purpose**: Extend distributed hooks with determinism scoring and drift detection.

**Additions**:

```python
# Add after distributed_failure_envelope method:

def determinism_scoring(
    self,
    *,
    partition_traces: dict[str, list[RuntimeTraceEvent]],
    reconciled_commit: Mapping[str, Any],
) -> dict[str, Any]:
    """
    Score determinism confidence across partitions.
    
    Computes how consistently traces match across partitions:
    - All match: confidence = 1.0
    - Some match: confidence = matches / total
    - None match: confidence = 0.0
    """
    from chorais.runtime.runtime_classes import to_canonical_json
    
    trace_hashes: dict[str, str] = {}
    for partition_id, events in partition_traces.items():
        trace_json = to_canonical_json([
            {
                "kind": e.kind,
                "source": e.source,
                "timestamp": e.timestamp.isoformat() if hasattr(e, 'timestamp') else str(e),
            }
            for e in events
        ])
        trace_hashes[partition_id] = _digest(trace_json)
    
    unique_hashes = len(set(trace_hashes.values()))
    total_partitions = len(trace_hashes)
    
    confidence = (
        1.0 if unique_hashes == 1
        else (total_partitions - unique_hashes) / max(total_partitions, 1)
    )
    
    return {
        "partition_count": total_partitions,
        "unique_trace_hashes": unique_hashes,
        "determinism_confidence": max(0.0, min(1.0, confidence)),
        "reconciled_commit_id": str(reconciled_commit.get("commit_id", "")),
        "hash_distribution": {
            partition_id: trace_hashes[partition_id][:8]  # Abbreviated
            for partition_id in sorted(trace_hashes.keys(), key=lambda x: int(x) if x.isdigit() else 0)
        },
    }

def determinism_drift_detector(
    self,
    *,
    partition_hashes: dict[str, str],
    expected_hash: str | None = None,
    threshold: float = 0.01,
) -> dict[str, Any]:
    """
    Detect determinism drift across partitions.
    
    Returns:
    - drift_detected: bool
    - drift_score: float (0.0 = no drift, 1.0 = complete drift)
    - divergent_partitions: list of partition_ids with unexpected hashes
    """
    if not partition_hashes or not expected_hash:
        return {
            "drift_detected": False,
            "drift_score": 0.0,
            "divergent_partitions": [],
        }
    
    divergent = [
        partition_id
        for partition_id, hash_val in partition_hashes.items()
        if hash_val != expected_hash
    ]
    
    drift_score = len(divergent) / max(len(partition_hashes), 1)
    drift_detected = drift_score >= threshold
    
    return {
        "drift_detected": drift_detected,
        "drift_score": drift_score,
        "divergent_partitions": sorted(divergent),
        "expected_hash": expected_hash[:8] if expected_hash else None,
        "partition_count": len(partition_hashes),
    }

def determinism_gate(
    self,
    *,
    determinism_confidence: float,
    drift_detected: bool,
    threshold: float = 0.95,
) -> dict[str, Any]:
    """
    Fail-closed determinism gate.
    
    Enforces: if determinism_confidence < threshold OR drift_detected,
    execution must fail.
    """
    gate_passes = (
        determinism_confidence >= threshold and
        not drift_detected
    )
    
    return {
        "gate_passes": gate_passes,
        "determinism_confidence": determinism_confidence,
        "drift_detected": drift_detected,
        "threshold": threshold,
        "reason": (
            "OK" if gate_passes
            else (
                "drift_detected" if drift_detected
                else f"confidence {determinism_confidence} < threshold {threshold}"
            )
        ),
    }
```

**Integration notes**:
- Existing `distributed_replay_collector()` and `distributed_failure_envelope()` unchanged
- New methods added for scoring and drift detection
- Maintains deterministic ordering throughout

---

### 1.6-1.9 Other Files (Brief Specifications)

**1.6 `chorais/execution/federation_metadata_bridge.py`** — Add:
```python
def distributed_federation_context(
    local_context: FederationContext,
    node_id: str,
    partition_id: int,
) -> FederationContext:
    """Add distributed context to federation metadata."""
    # Returns new FederationContext with distributed info embedded
    pass
```

**1.7 `chorais/execution/evaluators/federation.py`** — Add:
```python
def validate_distributed_federation(
    self,
    subject: EvaluatorSubject,
    metadata_by_partition: dict[str, Mapping[str, Any]],
) -> EvaluatorResult:
    """Validate federation across partitions."""
    # Validate each partition + cross-partition consistency
    pass
```

**1.8 `chorais/execution/sync_engine.py`** — Add:
```python
def execute_distributed(
    self,
    effective_ir: EffectiveAssemblyIR,
    partition_id: int,
    parent_partition_id: int | None = None,
) -> ExecutionResult:
    """Execute with distributed context awareness."""
    # Route to appropriate execution strategy
    pass
```

**1.9 `chorais/execution/registry.py`** — Add:
```python
def get_distributed_registry_state(self) -> dict[str, Any]:
    """Get registry state for distributed sync."""
    pass

def apply_distributed_registry_update(self, updates: dict[str, Any]) -> None:
    """Apply registry updates from other partitions."""
    pass
```

---

## 2. New Files (5 Files, No Duplication)

### 2.1 `chorais/runtime/distributed_envelope_propagation.py`

```python
"""Distributed envelope propagation semantics for CEIT-2.7.0."""

from dataclasses import dataclass
from typing import Any, Mapping, Sequence, Callable

@dataclass(frozen=True, slots=True)
class EnvelopePropagationPolicy:
    cascade_parent_to_children: bool = True
    merge_strategy: str = "canonical"
    reconciliation_strategy: str = "deterministic"

def propagate_envelope(
    envelope: Mapping[str, Any],
    from_node: str,
    to_nodes: Sequence[str],
    policy: EnvelopePropagationPolicy,
) -> dict[str, Mapping[str, Any]]:
    """Propagate envelope from one node to many."""
    propagated = {}
    for to_node in sorted(to_nodes):
        propagated[to_node] = {
            **envelope,
            "propagation_metadata": {
                "from_node": from_node,
                "to_node": to_node,
                "cascade": policy.cascade_parent_to_children,
            },
        }
    return propagated

def collect_propagated_envelopes(
    envelopes_by_node: dict[str, Mapping[str, Any]],
) -> Mapping[str, Any]:
    """Collect envelopes from all nodes (canonical ordering)."""
    # Sort by node ID, merge deterministically
    pass
```

### 2.2 `chorais/execution/distributed_registry_consistency_contract.py`

```python
"""Distributed registry consistency contract for CEIT-2.7.0."""

from dataclasses import dataclass
from typing import Any, Callable, Mapping, Sequence

@dataclass(frozen=True, slots=True)
class RegistryConsistencyInvariant:
    name: str
    description: str
    validation_fn: Callable[[dict[str, Mapping[str, Any]]], bool]

def validate_distributed_registry_consistency(
    entries_by_node: dict[str, Mapping[str, Any]],
    invariants: Sequence[RegistryConsistencyInvariant],
) -> dict[str, Any]:
    """Validate registry consistency across nodes."""
    violations = []
    for invariant in invariants:
        if not invariant.validation_fn(entries_by_node):
            violations.append(invariant.name)
    
    return {
        "valid": len(violations) == 0,
        "violations": violations,
        "node_count": len(entries_by_node),
    }
```

### 2.3 `chorais/execution/distributed_registry_sync_engine.py`

```python
"""Distributed registry synchronization engine for CEIT-2.7.0."""

from dataclasses import dataclass
from typing import Any, Mapping, Sequence

@dataclass(frozen=True, slots=True)
class RegistrySyncProtocol:
    sync_interval_seconds: int = 5
    max_retries: int = 3
    gossip_fanout: int = 2

def sync_registry_state(
    local_state: Mapping[str, Any],
    remote_states: dict[str, Mapping[str, Any]],
    protocol: RegistrySyncProtocol,
) -> dict[str, Any]:
    """Synchronize registry state across nodes."""
    # Merge remote states into local, detect conflicts
    pass

def apply_registry_updates(
    current_state: Mapping[str, Any],
    updates: Sequence[Mapping[str, Any]],
) -> Mapping[str, Any]:
    """Apply registry updates with conflict detection."""
    pass
```

### 2.4 `chorais/execution/distributed_registry_conflict_resolver.py`

```python
"""Distributed registry conflict resolution for CEIT-2.7.0."""

from enum import Enum

class ConflictResolutionStrategy(str, Enum):
    LAST_WRITE_WINS = "last_write_wins"
    HIGHEST_VERSION = "highest_version"
    MAJORITY_VOTE = "majority_vote"
    CONSENSUS = "consensus"

def resolve_registry_conflict(
    entries: dict[str, Any],
    strategy: ConflictResolutionStrategy,
) -> Any:
    """Resolve conflicts in registry entries."""
    if strategy == ConflictResolutionStrategy.LAST_WRITE_WINS:
        # Use highest timestamp
        pass
    elif strategy == ConflictResolutionStrategy.HIGHEST_VERSION:
        # Use highest version
        pass
    # ... other strategies
    pass
```

### 2.5 `chorais/execution/distributed_determinism_scoring.py`

```python
"""Distributed determinism scoring for CEIT-2.7.0."""

from dataclasses import dataclass
from typing import Any

@dataclass(frozen=True, slots=True)
class DeterminismScore:
    confidence: float  # 0.0-1.0
    partition_count: int
    unique_traces: int
    drift_detected: bool

def compute_determinism_score(
    partition_traces: dict[str, list[Any]],
) -> DeterminismScore:
    """Compute determinism score across partitions."""
    pass

def aggregate_determinism_scores(
    scores: dict[str, DeterminismScore],
) -> float:
    """Aggregate scores from all partitions."""
    if not scores:
        return 1.0
    
    avg_confidence = sum(s.confidence for s in scores.values()) / len(scores)
    return avg_confidence
```

---

## 3. Integration Strategy with Sutarti

**DO NOT RECREATE**. Instead, create bridge module:

```python
# File: chorais/execution/sutarti_bridge.py
"""Bridge between CEIT-2.7.0 and Sutarti distributed runtime."""

from sutarti.engine.communication import CommunicationEngine
from sutarti.engine.execution import ExecutionEngine as SutartiExecutionEngine
from sutarti.registry.projection import RegistryProjection

class SutartiBridge:
    """Adapts Sutarti to CEIT-2.7.0 substrate."""
    
    def __init__(self):
        self.communication_engine = CommunicationEngine()
        self.execution_engine = SutartiExecutionEngine()
        self.registry_projection = RegistryProjection()
    
    def execute_distributed_persona(self, persona_ir, context):
        """Route to Sutarti persona execution."""
        return self.execution_engine.execute_persona(persona_ir, context)
    
    def sync_distributed_registry(self, local_state, remote_states):
        """Route to Sutarti registry sync."""
        return self.registry_projection.sync(local_state, remote_states)
```

---

## 4. Testing Specifications

### 4.1 Unit Tests

```python
# File: tests/unit/test_distributed_envelope_sealing_x27.py
def test_distributed_envelope_creation():
    """Test distributed envelope creation with metadata."""
    pass

def test_merge_distributed_envelopes_canonical():
    """Test canonical merge strategy."""
    pass

def test_distributed_envelope_hash():
    """Test deterministic hashing across envelopes."""
    pass

# ... 40+ tests total
```

### 4.2 Integration Tests

```python
# File: tests/integration/test_distributed_substrate_x27.py
def test_multi_partition_execution():
    """Test execution across multiple partitions."""
    pass

def test_distributed_registry_consistency():
    """Test registry stays consistent across nodes."""
    pass

def test_determinism_across_partitions():
    """Test determinism validation across partitions."""
    pass

# ... 20+ tests total
```

### 4.3 Regression Tests

```bash
# Run all existing tests with no changes to behavior
pytest tests/unit/test_sealing_v2.py -v
pytest tests/unit/test_determinism_contract.py -v
pytest tests/unit/test_replay_contract.py -v
pytest tests/unit/test_distributed_hooks_v2.py -v
```

---

## 5. Deployment Checklist

- [ ] All 9 files modified (extensions only)
- [ ] All 5 new files created (no duplication)
- [ ] Sutarti bridge created
- [ ] Unit tests added (175+)
- [ ] Integration tests pass
- [ ] Regression tests pass (100%)
- [ ] Documentation updated
- [ ] Code review completed
- [ ] Ready for Phase 2: Determinism Extension

---

*Specification completed 2026-07-14 by GitHub Copilot*  
*Ready for implementation — Phase 1: Envelope Propagation*
