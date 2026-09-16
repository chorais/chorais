# Chorais Codebase Inventory & Phase 7 Extension Points

**Last Updated:** 2026-07-15
**Scope:** Complete scan of existing modules across chorais/*, sutarti/*, cognition/* directories

---

## Executive Summary

### Overall Statistics
- **chorais/runtime/** → **88 files, ~70K LOC** (core execution engine)
- **chorais/execution/** → **47 files, ~1.3M LOC** (registry, discovery, contracts, bridges)
- **sutarti/engine/** → **~35 files, ~13K LOC** (distributed runtime substrate)
- **Total Key Modules:** 250+ Python files across 15+ directories

### What Exists (Mature/Production-Ready)
✅ Runtime Loop v2 (deterministic execution pipeline) ✅ Invocation Executor v2 (micro-batch determinism)
✅ Distributed Hooks v2 (partition/lease/commit semantics)
✅ Sealing Engine v2 (result/replay/debug envelope generation)
✅ Provenance Chain (audit trail & replay equivalence detection)
✅ Persona Gate v2 (identity enforcement, recovery policies)
✅ Routing v2 (capability-to-provider mapping)
✅ Recovery Engine v2 (compensating action recovery)
✅ State Transition Engine (state accumulation & determinism)
✅ Registry Hub (discovery, federation, conflict resolution)
✅ Execution Engine (top-level orchestrator)

### What Needs Creation/Extension (Phase 7 Candidates)
🔄 **Distributed Substrate Layer** → Cluster substrate contracts
🔄 **Observability Bridge** → Real-time determinism scoring visualization
🔄 **Governance Metadata Propagation** → Distributed governance decision flows
🔄 **Provenance Lineage Optimization** → Event compression, selective capture
🔄 **MCP Tool Wrapper Expansion** → Additional provider bindings
🔄 **Cluster Fault Tolerance** → Failover/canary deployment strategies

---

## 1. RUNTIME PIPELINE (chorais/runtime/)

### 1.1 Core Execution Engine (`execution_engine.py`)
**Status:** MATURE | **LOC:** ~350 | **Type:** Unified dispatcher

**Implemented:**
```python
class ExecutionEngine:
  - execute_persona(PersonaIR, input_data) → PersonaResult
  - execute_cluster(ClusterIR, input_data) → ClusterResult
  - execute_assembly(AssemblyIR, input_data) → AssemblyResult
  - execute_scena(run_id/spec, context) → ScenaExecutionResult
  - execute_sutarti_persona() [Phase 5 bridge]
  - execute_sutarti_scena() [Phase 5 bridge]
  - execute_sutarti_cluster() [Phase 5 bridge]
  + Context building, log attachment, error wrapping, metadata tracking
```

**Data Classes:**
- `ExecutionEngine` (dataclass with post_init initialization)
- 5 executor types injected (PersonaExecutor, ClusterExecutor, AssemblyExecutor, ScenaExecutor, SutartiBridge)

**Extension Points:**
- New executor types via `ExecutionContextBuilder.build_context()`
- Additional metadata attachment hooks
- Sutarti bridge expansion for distributed scenarios

---

### 1.2 Runtime Loop v2 (`runtime_loop_v2.py`)
**Status:** MATURE | **LOC:** ~450 | **Type:** Deterministic state machine

**Implemented:**
```python
class RuntimeLoopV2:
  Phase States:
    1. PREPARED → normalize request, bind run_id
    2. PERSONA_GATED → evaluate persona allowance
    3. ROUTED → resolve capability→provider mappings
    4. PLANNED → build invocation plan
    5. EXECUTING → invoke providers via ProviderInvokerV2
    6. ACCUMULATING → apply state transitions
    7. SEALED → seal result/replay/debug envelopes
    8. FAILED [error path]

  Key Methods:
    - run(RuntimeLoopV2Request, provider_invoker) → RuntimeLoopV2Result
    - _normalize_request() [canonical JSON ordering]
    - _validate_intake_contract() [schema validation]
    - _apply_persona_recovery_policy() [recovery filter]
    - _enforce_budget() [invocation limit enforcement]
```

**Data Classes:**
- `RuntimeLoopV2Request` (frozen) → execution_intent, effective_ir, runtime_context, determinism_profile, persona_context, route_candidates, invocation_budget, replay_mode
- `RuntimeLoopV2Result` (frozen) → state, run_id, phase_timeline, errors, result_envelope, replay_envelope, debug_envelope
- `RuntimeLoopV2Error` (frozen) → code, message, phase, metadata

**Extension Points:**
- Additional phase states (e.g., DISTRIBUTED_COORDINATION, GOVERNANCE_AUDIT)
- Distributed state machine coordination
- Real-time determinism drift detection between phases

---

### 1.3 Invocation Executor v2 (`invocation_executor_v2.py`)
**Status:** MATURE | **LOC:** ~200 | **Type:** Micro-batch deterministic executor

**Implemented:**
```python
class InvocationExecutorV2:
  - execute(plan: InvocationPlanV2, provider_invoker) → InvocationExecutionReportV2
    * Batches entries by batch_id
    * Sorts within batch (sequence_index, invocation_id)
    * Per-entry: build envelope, invoke provider, handle errors
    * Recovery mechanism via RecoveryEngineV2
    * Canonical output merging with stable sort order
    * Debug event generation (recovery_applied, invocation_result)
  - _build_envelope() [provider invocation envelope]
  - _try_recovery() [compensating action recovery]
```

**Data Classes:**
- `InvocationExecutionRecordV2` (frozen) → invocation_id, sequence_index, batch_id, route_key, output, attestation
- `InvocationExecutionReportV2` (frozen) → records[], merged_outputs, debug_events[]
- `InvocationExecutionErrorV2` (frozen) → code, message, metadata

**Extension Points:**
- Parallel execution within batch (determinism-safe sub-batching)
- Distributed batch execution across cluster nodes
- Provider timeout/retry policies per batch

---

### 1.4 Distributed Hooks v2 (`distributed_hooks_v2.py`)
**Status:** MATURE | **LOC:** ~300 | **Type:** Deterministic partition/lease/commit semantics

**Implemented:**
```python
class DistributedRuntimeHooksV2:
  Partition Semantics:
    - partition_hook(run_id, persona_id, route_signature) → partition_id, partition_key
      * Deterministic: hash(run_id|persona_id|route_signature) % partitions
      * Stable across replays
  
  Lease Semantics:
    - lease_hook(partition, run_id) → lease_id, lease_mode, renewal_policy
      * lease_id = hash(partition_key|run_id)[:16]
      * mode: "deterministic", renewal: "explicit"
  
  Commit Semantics:
    - commit_hook(partition, sequence_watermark, state_hash) → commit_id, sequence_watermark, state_hash
      * commit_id = hash(partition_key|watermark|state_hash)[:16]
  
  Reconciliation:
    - reconcile_hook(commits[]) → reconciled, selected_commit_id, selected_state_hash
      * Selects highest sequence_watermark (deterministic tie-break)
    - reconcile_distributed_errors(failure_envelopes[]) → ordered_error_codes, final_error
  
  Replay/Determinism:
    - distributed_replay_collector(invocation_events[], error_chain[]) → event_count, invocation_order[]
    - distributed_replay_error_equivalence(expected[], actual[]) → equivalent, codes
    - determinism_scoring(partition_traces, expected_trace_hash) [PARTIAL]
    - determinism_drift_detector() [PARTIAL]
    - determinism_gate() [PARTIAL]
    - governance_drift_detection() [PARTIAL]
```

**Data Classes:**
- `DistributedHooksResultV2` → partition, lease, commit, reconcile, replay_collector

**Extension Points:**
- Distributed partition rebalancing (add/remove partitions during execution)
- Lease renewal negotiation with distributed lease manager
- Conflict resolution for partition reassignment
- Real-time trace hash comparison with tolerance thresholds
- Governance flow propagation through partition boundaries

---

### 1.5 Provenance Chain (`provenance_chain.py`)
**Status:** MATURE | **LOC:** ~400 | **Type:** Audit trail & replay equivalence detection

**Implemented:**
```python
Functions:
  - build_provenance_bundle_from_audit(audit_record, diagnostics, final_outcome)
    * Constructs 6-chain bundle from runtime audit events
  
  - compare_provenance_bundles(original, replay, prior_report) → ReplayEquivalenceReport
    * Identity chain mismatches
    * Governance decision chain hashing
    * Operational sequence hashing
    * Restart chain mismatches (event-by-event)
    * Lowering chain mismatches (event-by-event)
    * Provider selection chain hashing
    * Final outcome equivalence
    * Provenance bundle hash equality
    
  Helper Chain Builders:
    - _build_identity_chain() [canonical execution identity]
    - _build_governance_chain() [persona decisions, policies]
    - _build_operational_chain() [execution events, timing]
    - _build_restart_chain() [recovery actions, restart counts]
    - _build_lowering_chain() [IR transformations, normalizations]
    - _build_provider_chain() [provider selection, routing]
```

**Data Classes** (from replay_contract):
- `ProvenanceBundle` → identity_chain, governance_chain, operational_chain, restart_chain, lowering_chain, provider_chain, final_outcome
- `ReplayEquivalenceReport` → equivalent[], mismatches[], original_hash, replay_hash, hash_equal

**Extension Points:**
- Selective chain capture (e.g., skip provider chain for offline audits)
- Incremental replay comparison (stream-based chain processing)
- Distributed provenance merging across cluster partitions
- Causality-aware chain compression (prune redundant events)
- Governance metadata embedding into provenance bundle

---

### 1.6 Sealing Engine v2 (`sealing_v2.py`)
**Status:** MATURE | **LOC:** ~250 | **Type:** Envelope generation & finalization

**Implemented:**
```python
class SealingEngineV2:
  Primary Sealing:
    - seal(run_id, normalized_input, phase_timeline, route_plan, execution_report, transition_snapshot, distributed_events)
      * Computes final_state_hash via canonical JSON + SHA256
      * Generates 3 envelopes:
        1. result_envelope (outputs, state_hash, determinism_evidence)
        2. replay_envelope (input_hash, route_plan_digest, transition_digest_chain)
        3. debug_envelope (phase_timeline, route_decisions, invocation_events, distributed_events)
    
    - seal_failure(run_id, normalized_input, phase_timeline, error_chain, distributed_events)
      * Failed variant: error_chain_digest instead of output_digest
  
  Distributed Sealing:
    - create_distributed_envelope() [stub]
    - merge_distributed_envelopes() [stub]
    - distributed_envelope_hash() [stub]
  
  Governance/Provenance:
    - embed_governance_metadata_into_envelope() [stub]
    - embed_provenance_lineage_into_envelope() [stub]
    - seal_governance_provenance_envelope() [stub]
```

**Data Classes:**
- `SealedRuntimeArtifactsV2` (frozen) → result_envelope, replay_envelope, debug_envelope, final_state_hash

**Extension Points:**
- Distributed envelope merging strategies
- Governance metadata propagation into sealed envelopes
- Provenance lineage embedding (causality chains)
- Selective field inclusion (privacy/security filters)
- Envelope compression/deduplication for storage

---

## 2. EXECUTION & REGISTRY LAYER (chorais/execution/)

### 2.1 Hub (`hub.py`)
**Status:** MATURE | **LOC:** ~125K | **Type:** Central registry discovery & federation

**Scope:**
- Provider discovery and metadata management
- Runtime registry projection
- Conflict resolution for duplicate/shadowed entries
- Federation metadata bridges
- Governance metadata tracking
- Security gates and enforcement
- Contract validation matrix

**Key Modules:**
- `RuntimeRegistryHub` (central coordination point)
- Discovery engine (provider catalog)
- Federation readiness checks
- Governance metadata propagation

**Extension Points:**
- Distributed provider discovery (multi-region)
- Dynamic provider addition/removal during execution
- Registry replication across cluster nodes

---

### 2.2 Execution Engine (chorais/execution/engine.py)
**Status:** INTERFACE | **LOC:** 70 | **Type:** Abstract base class

```python
class ExecutionEngine(ABC):
  @abstractmethod
  def run(effective_ir: EffectiveAssemblyIR) → ExecutionResult:
    """Execute assembly and return result"""
```

**Current Implementations:**
- `MockEngine` (in mock_engine.py)
- Concrete engines registered via factory pattern

**Extension Points:**
- New execution strategies (e.g., distributed, heterogeneous)
- Custom result accumulation patterns

---

### 2.3 Contracts & Validation
**Status:** MATURE | **LOC:** ~400K across 10+ contract files | **Type:** Runtime verification

**Key Contracts:**
| File | LOC | Purpose |
|------|-----|---------|
| canonical_registry_contract.py | 27K | Registry schema validation |
| registry_contract_matrix_runner.py | 70K | Matrix test execution |
| registry_federation_readiness_contract.py | 12K | Federation consistency |
| registry_governance_metadata_contract.py | 10K | Governance policy validation |
| registry_precedence_overlay_contract.py | 12K | Provider precedence rules |
| registry_provenance_contract.py | 10K | Audit trail validation |
| registry_security_gate_contract.py | 18K | Security policy enforcement |
| x9_enforcement_contract.py | 7.7K | X.9 enforcement rules |

**Extension Points:**
- New contract types (e.g., latency SLA, cost optimization)
- Distributed contract evaluation (partition-aware validation)
- Real-time contract monitoring

---

### 2.4 Bridges & Adapters
**Status:** MATURE | **LOC:** ~150K total | **Type:** Cross-layer integration

| Module | LOC | Purpose |
|--------|-----|---------|
| sutarti_bridge.py | 16K | Sutarti distributed integration |
| federation_metadata_bridge.py | 21K | Federation metadata flow |
| governance_metadata_bridge.py | 21K | Governance metadata propagation |
| registry_entry_boundary_adapter.py | 21K | Registry entry adaptation |
| shim_lifecycle_bridge.py | 15K | Legacy compatibility bridge |

**Extension Points:**
- Distributed governance bridge (cross-partition)
- Observability bridge (metrics/traces export)
- Cluster failover bridges

---

## 3. PERSONA & IDENTITY LAYER (chorais/persona/)

### 3.1 Persona Registry (`registry.py`)
**Status:** ACTIVE | **LOC:** ~10K | **Type:** Identity management

**Provided:**
- Persona identity resolution
- Capability mapping
- Identity lifecycle

**Extension Points:**
- Distributed identity resolution (multi-region personas)
- Cross-cluster persona migration
- Identity versioning & evolution

---

### 3.2 Semantic Enforcement (`semantic_enforcement.py`)
**Status:** ACTIVE | **LOC:** ~38K | **Type:** Policy enforcement

**Provided:**
- Semantic validation of persona operations
- Capability constraints
- Policy application

**Extension Points:**
- Distributed policy coordination
- Real-time policy updates
- Governance decision propagation

---

### 3.3 Capability Resolution (`capability_resolution.py`)
**Status:** ACTIVE | **LOC:** ~20K | **Type:** Provider matching

**Provided:**
- Capability-to-provider mapping
- Route candidate generation
- Provider scoring

**Extension Points:**
- Multi-criteria optimization (cost, latency, security)
- Canary deployment routing
- A/B test routing

---

## 4. GOVERNANCE & OBSERVABILITY LAYER

### 4.1 Governance Metadata (`chorais/runtime/governance_*.py`)
**Status:** ACTIVE | **LOC:** ~150K total | **Type:** Policy & metadata

| File | Purpose |
|------|---------|
| governance_matrices.py | Policy matrix definitions |
| governance_profile_resolver.py | Dynamic policy resolution |
| governance_profile_introspector.py | Policy reflection/inspection |
| governance_defaults.py | Default policies |
| governance_provider_pipe_contract.py | Provider pipe contracts |

**Extension Points:**
- Distributed governance coordination
- Real-time policy updates
- Governance audit trail

---

### 4.2 Observability (`chorais/observability/`)
**Status:** ACTIVE | **LOC:** ~55K total | **Type:** Debugging & visualization

| Module | LOC | Purpose |
|--------|-----|---------|
| _core.py | 11K | Core observability framework |
| trace_viewer_v1.py | 12K | Execution trace visualization |
| determinism_visualiser_v1.py | 4.2K | Determinism scoring display |
| distributed_visualiser_v1.py | 7.5K | Distributed execution graph |
| lineage_debugger_v1.py | 6.4K | Causality chain debugging |
| profiler_v1.py | 5.8K | Performance profiling |
| replay_inspector_v1.py | 6.2K | Replay mismatch analysis |

**Extension Points:**
- Real-time distributed determinism scoring
- Live trace streaming
- Replay divergence point identification
- Governance decision flow visualization

---

## 5. SUTARTI DISTRIBUTED SUBSTRATE (sutarti/engine/)

### 5.1 Distributed Runtime (`sutarti/engine/runtime/engine.py`)
**Status:** ACTIVE | **LOC:** 1854 | **Type:** Distributed coordination engine

**Implemented:**
```python
class SutartiEngine:
  Lifecycle Phases:
    1. bootstrap() → Initialize engine state
    2. init_engine() → Setup runtime (lifecycle="init")
    3. load_registry() → Load provider registry
    4. load_substrate() → Initialize cluster substrate
    5. load_execution() → Setup execution paths
    6. load_sync() → Configure distributed sync
    7. load_communication() → Setup inter-node communication
    8. verify_engine() → Runtime verification
    9. ready() → Mark engine as ready
    10. start() → Begin accepting work
    11. stop() → Graceful shutdown

  Key Methods:
    - route(effective_ir, route_candidates) → route_plan
      * Provider selection via capability matching
      * Deterministic ordering of candidates
      * Distributed route caching
    
    - route_cross_instance(route_key, node_id) → instance_assignment
      * Multi-region routing decisions
      * Affinity/anti-affinity rules
    
    - schedule_distributed_execution(plan, target_nodes) → execution_envelope
      * Batch scheduling across nodes
      * Partition-aware assignment
```

**Data Classes:**
- `SutartiEngine` (dataclass) → config, state, telemetry
- `EngineConfig` → substrate_config, registry_config, execution_config
- `EngineState` → lifecycle, metadata, node_mapping, distributed_state

**Extension Points:**
- Heterogeneous cluster support (GPU/TPU/CPU)
- Fault tolerance & automatic recovery
- Load balancing strategies
- Cross-region failover

---

### 5.2 Cluster Components

| Component | LOC | Purpose |
|-----------|-----|---------|
| sutarti/cluster/adapter.py | ~900 | Cluster protocol adapter |
| sutarti/cluster/dispatch.py | ~700 | Work dispatch engine |
| sutarti/cluster/routing.py | ~650 | Cluster routing logic |
| sutarti/cluster/topology.py | ~500 | Node topology tracking |
| sutarti/cluster/load_balancing.py | ~450 | Load distribution |
| sutarti/cluster/retry.py | ~400 | Retry semantics |
| sutarti/cluster/failover.py | ~380 | Failover strategies |
| sutarti/cluster/scheduling.py | ~350 | Task scheduling |

**Extension Points:**
- Canary deployment coordination
- Multi-region affinity rules
- Resource constraint optimization
- Cost-aware scheduling

---

### 5.3 Distributed Service (`sutarti/engine/distributed_service/service.py`)
**Status:** ACTIVE | **LOC:** 604 | **Type:** Inter-node communication

**Provided:**
- Distributed service mesh coordination
- Request routing between nodes
- Load balancing

**Extension Points:**
- gRPC/async transport optimization
- Service discovery for new nodes
- Circuit breaker patterns

---

### 5.4 Sync Engine (`sutarti/engine/sync/`)
**Status:** ACTIVE | **LOC:** ~1,100 | **Type:** Distributed state sync

| Module | LOC | Purpose |
|--------|-----|---------|
| sync_engine.py | 425 | Sync orchestration |
| sync_messages.py | 286 | Message definitions |
| sync_protocol.py | 246 | Sync protocol implementation |

**Provided:**
- Consistent state replication
- Vector clock tracking
- Conflict resolution

**Extension Points:**
- Partial state sync (incremental updates)
- State compression
- Selective replication policies

---

### 5.5 Registry Projection (`sutarti/engine/registry/registry_projection.py`)
**Status:** ACTIVE | **LOC:** 437 | **Type:** Distributed registry view

**Provided:**
- Local registry cache on each node
- Cross-node cache consistency
- Registry contract enforcement

**Extension Points:**
- Cache invalidation strategies
- Multi-level caching (local/distributed)
- Registry version tracking

---

### 5.6 Execution Distributed (`sutarti/engine/execution/executor.py`)
**Status:** ACTIVE | **LOC:** 427 | **Type:** Remote execution coordination

**Provided:**
- Remote invocation scheduling
- Result collection
- Error propagation

**Extension Points:**
- Partial result streaming
- Speculative execution
- Execution cancellation

---

### 5.7 Telemetry & Monitoring (`sutarti/engine/telemetry/`)
**Status:** ACTIVE | **LOC:** ~1,100 | **Type:** Distributed observability

| Module | LOC | Purpose |
|--------|-----|---------|
| runtime.py | 492 | Runtime metrics collection |
| dashboards/governance.py | 339 | Governance dashboards |

**Provided:**
- Distributed metrics aggregation
- Governance decision tracking
- Performance dashboards

**Extension Points:**
- Real-time distributed determinism scoring
- Governance flow visualization
- Cluster health dashboards

---

## 6. COGNITION LAYER (cognition/*)

**Status:** SCAFFOLDING | **Scope:** Large directory structure with ~50 subdirectories

**Known Modules:**
- `analysis/` - Analysis pipelines
- `engine/` - Inference engine
- `provider/` - Provider integration
- `query/` - Query processing
- `router/` - Routing logic
- `verification/` - Verification checks
- `validator/` - Validation pipelines
- `trace/` - Execution tracing

**Status:** Phase 7 integration point (not fully scanned in this pass)

---

## 7. CHORD IR & PIPELINE (chord/*)

**Status:** REFERENCE | **Scope:** Grammar, IR, parser, validation

**Known Modules:**
- `ir/` - Intermediate representation types
- `parser/` - Chord language parser
- `grammar/` - EBNF grammar definitions
- `validation/` - IR validation
- `pipeline_v2/` - Transformation pipeline
- `stdlib/` - Standard library

**Used By:** All execution layers for IR processing

---

## EXTENSION MATRIX: WHAT NEEDS TO BE CREATED

### Phase 7 New Modules (Candidates for Creation)

| Category | Need | Current Status | Extension Approach |
|----------|------|----------------|--------------------|
| **Observability** | Real-time distributed determinism scoring | Partial in distributed_hooks_v2 | Create `distributed_determinism_monitor.py` |
| **Observability** | Determinism drift detection UI | Stub in distributed_visualiser_v1 | Create `determinism_drift_inspector.py` |
| **Governance** | Distributed governance decision propagation | Metadata flows exist but not coordinated | Create `distributed_governance_coordinator.py` |
| **Governance** | Governance audit trail aggregation | Per-partition exists | Create `distributed_governance_auditor.py` |
| **Provenance** | Event stream compression | Manual hooks in provenance_chain | Create `provenance_event_compressor.py` |
| **Provenance** | Distributed provenance merge | Stubs in sealing_v2 | Create `distributed_provenance_merger.py` |
| **Cluster** | Canary deployment orchestration | Basic routing exists | Create `cluster_canary_coordinator.py` |
| **Cluster** | Fault tolerance & failover | Failover.py exists but minimal | Extend `sutarti/cluster/failover.py` |
| **Cluster** | Cost optimization | Scheduling exists | Create `cost_aware_scheduler.py` |
| **MCP** | Provider wrapper expansion | Basic wrappers exist | Create `mcp_provider_ecosystem_wrappers.py` |
| **Substrate** | Cluster substrate contracts | Stubs exist | Create `cluster_substrate_contracts.py` |
| **Substrate** | Distributed state consensus | Sync engine exists | Extend `sutarti/engine/sync/sync_engine.py` |

---

## FILE-BY-FILE EXTENSION POINTS SUMMARY

### Files Ready for Extension (Existing Stubs)

```python
# sealing_v2.py (lines ~250+)
def create_distributed_envelope() → [IMPLEMENT]
def merge_distributed_envelopes() → [IMPLEMENT]
def distributed_envelope_hash() → [IMPLEMENT]
def embed_governance_metadata_into_envelope() → [IMPLEMENT]
def embed_provenance_lineage_into_envelope() → [IMPLEMENT]
def seal_governance_provenance_envelope() → [IMPLEMENT]

# distributed_hooks_v2.py (lines ~300+)
def determinism_scoring() → [EXTEND: add percentile scoring]
def determinism_drift_detector() → [IMPLEMENT]
def determinism_gate() → [IMPLEMENT]
def governance_drift_detection() → [IMPLEMENT]

# invocation_executor_v2.py (lines ~200)
def _try_recovery() → [EXTEND: add compensation strategies]
def execute() → [EXTEND: support distributed batching]

# sutarti/engine/runtime/engine.py (lines ~1854)
def route_cross_instance() → [EXTEND: multi-region logic]
def schedule_distributed_execution() → [EXTEND: canary/rolling]
```

### Files Ready for New Wrapping/Bridging

```python
# execution_engine.py → [ADD distributed observability bridge]
# runtime_loop_v2.py → [ADD distributed state coordination]
# distributed_hooks_v2.py → [ADD governance flow tracking]
# sealing_v2.py → [ADD envelope merging logic]
```

---

## DEPENDENCY GRAPH (Simplified)

```
ExecutionEngine
├── PersonaExecutor
│   └── PersonaGateV2
├── ClusterExecutor
│   └── RuntimeLoopV2
│       ├── PersonaGateV2
│       ├── RoutingV2
│       ├── InvocationPlannerV2
│       ├── InvocationExecutorV2
│       │   └── RecoveryEngineV2
│       ├── StateTransitionEngineV2
│       ├── SealingEngineV2
│       ├── DistributedRuntimeHooksV2
│       └── DistributedEnvelopePropagation
├── AssemblyExecutor
└── ScenaExecutor

SutartiEngine
├── RegistryProjection
├── SyncEngine
├── DistributedService
├── ExecutionDistributed
└── TelemetryRuntime
    └── DashboardsGovernance

ProvenanceChain
├── IdentityChain (audit)
├── GovernanceChain (decisions)
├── OperationalChain (events)
├── RestartChain (recovery)
├── LoweringChain (IR transforms)
└── ProviderChain (routing)
```

---

## IMPLEMENTATION PRIORITY FOR PHASE 7

### Tier 1 (Critical Foundation)
1. Implement distributed envelope merging (sealing_v2.py stubs)
2. Implement determinism drift detection (distributed_hooks_v2.py)
3. Create distributed governance coordinator (NEW)
4. Extend sealing_v2.py with provenance embedding

### Tier 2 (High Value)
5. Implement determinism monitoring UI (observability)
6. Create distributed provenance merger (NEW)
7. Extend cluster failover strategies
8. Create cost-aware scheduler

### Tier 3 (Enhancements)
9. Create canary deployment coordinator
10. Expand MCP provider wrappers
11. Implement governance audit trail aggregation
12. Create event stream compressor

---

## QUICK REFERENCE: Where to Find Things

| Feature | Primary File | Secondary Files |
|---------|-------------|-----------------|
| Deterministic execution | runtime_loop_v2.py | invocation_executor_v2.py |
| Distributed coordination | distributed_hooks_v2.py | sutarti/engine/sync/ |
| Envelope generation | sealing_v2.py | distributed_envelope_propagation.py |
| Audit & replay | provenance_chain.py | replay_contract.py |
| Provider selection | routing_v2.py | persona/capability_resolution.py |
| Governance | governance_*.py | sutarti/engine/telemetry/ |
| Recovery | recovery_v2.py | policy_violation_handler.py |
| Persona management | persona/ | persona_gate_v2.py |
| Registry | execution/hub.py | execution/registry_*.py |
| Distributed runtime | sutarti/engine/runtime/ | sutarti/cluster/ |

---

**End of Inventory Report**
