# Chorais Backend Observability & Performance Audit

**Date**: 2026-07-16  
**Scope**: Metrics, tracing, performance hooks, caching infrastructure  
**Status**: Systematic exploration complete

---

## 1. Observability Infrastructure

### 1.1 Observability Core Module
**Location**: [chorais/observability/](chorais/observability/)

#### Visualization & Inspection Tools
- **Trace Viewer** ([trace_viewer_v1.py](chorais/observability/trace_viewer_v1.py))
  - Multiple views: timeline, stream, inspect, filter
  - Validates trace envelope structure
  - Supports domain classification (scena, evaluator, runtime, distributed, error)
  - Event timestamp normalization

- **Profiler** ([profiler_v1.py](chorais/observability/profiler_v1.py))
  - Hotspot aggregation by (name, domain, kind)
  - Call graph construction
  - Step aggregation with cost/duration tracking
  - Supports multiple cost measurement types (duration, weight, samples)

- **Determinism Visualiser** ([determinism_visualiser_v1.py](chorais/observability/determinism_visualiser_v1.py))
  - Domain-level stability matrix
  - Drift detection across domains
  - Reference vs observed comparison
  - Status tracking (stable, drift)

- **Lineage Debugger** ([lineage_debugger_v1.py](chorais/observability/lineage_debugger_v1.py))
  - Graph-based lineage tracking (nodes + edges)
  - Lineage diff reconstruction
  - Domain and operation classification

- **Replay Inspector** ([replay_inspector_v1.py](chorais/observability/replay_inspector_v1.py))
  - Replay scenario comparison
  - Execution trace correlation

#### Core Infrastructure
- **_core.py** ([_core.py](chorais/observability/_core.py))
  - TRACE_DOMAIN_ORDER: (scena, evaluator, runtime, distributed, error)
  - PROFILE_DOMAIN_ORDER: same domains
  - DETERMINISM_DOMAIN_ORDER: includes replay and metadata
  - Canonical JSON rendering with deterministic ordering
  - Normalization utilities for trace events

### 1.2 Runtime Observability
**Location**: [chorais/runtime/observability.py](chorais/runtime/observability.py)

#### Determinism Reporting
```python
@dataclass(frozen=True)
class DeterminismConfidenceReport:
    run_id: str
    confidence_score: float  # 0.0-1.0
    partition_count: int
    consistent_partitions: int
    divergent_partitions: int
    drift_detected: bool
    drift_severity: str  # "none", "minor", "moderate", "severe"
    drift_percentage: float  # 0.0-100.0
    decision_ordering_hash: str  # SHA256
    governance_chain_hash: str  # SHA256
    replay_equivalence_confidence: float
    determinism_gates_passed: bool
    gate_failures: list[str]
    timestamp_utc: str
```

**Key Metrics**:
- Confidence scoring (0.0-1.0 range)
- Per-partition consistency tracking
- Governance decision chain hashing
- Replay equivalence validation

#### Replay Equivalence Reporting
```python
@dataclass(frozen=True)
class ReplayEquivalenceReport:
    run_id: str
    partition_id: int
    original_execution_hash: str  # SHA256
    replay_execution_hash: str  # SHA256
    hashes_match: bool
    equivalence_confidence: float  # 0.0-1.0
    identity_chain_match: bool
    governance_chain_match: bool
    operational_chain_match: bool
    restart_chain_match: bool
    lowering_chain_match: bool
```

### 1.3 Runtime Loop Observability
**Location**: [chorais/runtime/runtime_loop_observability.py](chorais/runtime/runtime_loop_observability.py)

#### RuntimeObservabilityReport
```python
@dataclass(frozen=True)
class RuntimeObservabilityReport:
    total_stages_executed: int
    total_tool_invocations: int
    total_memory_operations: int
    policy_violations: int
    routing_decisions: int
    termination_reason: str | None
    logical_time_end: int
    diagnostics: dict[str, Any]  # stage metrics, status counts
```

#### DefaultRuntimeLoopObserver
**Tracking Points**:
- `on_loop_start()` - Initializes stage/tool/memory counters
- `on_stage_start()` - Increments stage counter
- `on_stage_end()` - Tracks per-stage metrics:
  - Tool invocations delta
  - Memory operations count
  - Policy violations
  - Stage status tracking
- `on_routing_decision()` - Counts routing decisions
- `on_loop_termination()` - Records termination reason

**Diagnostics Payload**:
```python
{
    "entry_stage_id": str,
    "initial_logical_time": int,
    "stage_status_counts": {"status_name": int, ...},
    "stage_metrics": {
        "stage_id": {
            "status": str,
            "tool_invocations": int,
            "memory_operations": int,
            "policy_violations": int
        },
        ...
    }
}
```

---

## 2. Runtime Performance Metrics

### 2.1 Latency & Execution Time Tracking
**Primary Measurement Points**:

1. **Provider Invocation** ([scena_invocation.py](chorais/runtime/scena_invocation.py) lines 504-508)
   ```python
   latency_ms = 0
   if finished and started:
       latency_ms = max(0, int((finished - started).total_seconds() * 1000))
   ```
   - Tracked per provider call
   - Included in provider provenance metadata
   - Integrated with retry/fallback chains

2. **Distributed Endpoint Timing** ([chorais/distributed/endpoints/](chorais/distributed/endpoints/))
   - All endpoints track `execution_time_ms`
   - Calculation: `int((time.time() - start_time) * 1000)`
   - Endpoints with timing:
     - execution.py
     - governance.py
     - provenance.py
     - registry.py
     - routing.py
     - safety.py

3. **Stage Execution** ([runtime_loop.py](chorais/runtime/runtime_loop.py))
   - `state.stage_counter` incremented per stage
   - Tool invocation counter tracked at stage boundaries

### 2.2 Counter Infrastructure
**Existing Counters**:
- `RuntimeState.stage_counter` - Total stages executed
- `RuntimeState.tool_invocation_counter` - Total tool calls
- `DefaultRuntimeLoopObserver._last_tool_counter` - Delta tracking per stage
- `DeterminismContract` - Initial state counter validation
- `PartitionRecoveryMetrics.nodes_recovered`, `edges_recovered`
- `DenialRecoveryMetrics.operations_restored`, `permissions_reinstated`

### 2.3 Provider-Level Metrics
**Location**: [chorais/runtime/provider_adapter.py](chorais/runtime/provider_adapter.py)

```python
@dataclass
class ProviderResponseMetadata:
    provider_latency_ms: int | None = None
```

**Tracked in ProviderInvocationResult**:
- Retry attempts
- Retry metadata (backoff strategy, retry events)
- Fallbacks used
- Fallback chain
- Provider metadata
- Diagnostics

---

## 3. Chaos Simulator Observability

### 3.1 Chaos Engine Telemetry
**Location**: [chorais/runtime/chaos/engine.py](chorais/runtime/chaos/engine.py)

#### ChaosScenarioMetrics
```python
@dataclass(frozen=True)
class ChaosScenarioMetrics:
    scenario_id: str
    scenario_type: str  # "partition", "denial", "node_failure", etc.
    start_time: str  # ISO 8601 UTC
    end_time: Optional[str] = None
    status: str = "running"  # "running", "completed", "failed"
    
    nodes_affected: int = 0
    edges_affected: int = 0
    operations_denied: int = 0
    latency_spike_ms: int = 0
    cascading_failures_count: int = 0
    
    recovery_time_seconds: int = 0
    recovery_success: bool = False
```

**Serialization**: Deterministic JSON with sorted keys

#### ChaosEngineSnapshot
```python
@dataclass(frozen=True)
class ChaosEngineSnapshot:
    timestamp: str  # ISO 8601 UTC
    phase: ChaosEnginePhase
    active_scenarios: int
    total_scenarios_executed: int
    nodes_in_failure: int
    edges_in_failure: int
    denials_active: int
    chaos_color_mode: str = "dark"  # "light", "dark"
```

### 3.2 Chaos Telemetry WebSocket Broadcaster
**Location**: [chorais/runtime/chaos/telemetry.py](chorais/runtime/chaos/telemetry.py)

#### ChaosEventMetadata
```python
@dataclass(frozen=True)
class ChaosEventMetadata:
    event_id: str
    event_type: str  # "partition_active", "denial_activated", etc.
    scenario_type: str
    severity: ChaosEventSeverity  # INFO, WARN, CRITICAL
    timestamp: str  # ISO 8601 UTC
    description: str
    
    affected_nodes: tuple = ()
    affected_edges: int = 0
    affected_operations: tuple = ()
    latency_spike_ms: int = 0
```

#### ChaosTelemetryBroadcaster
**Features**:
- WebSocket client registration/unregistration
- Event history buffer (last 1000 events)
- Scenario subscription tracking
- Real-time event broadcasting
- Client queue per connection
- Automatic event replay for new clients (last 50 events)

**Broadcasting**:
```python
async def broadcast_chaos_event(self, event_metadata: ChaosEventMetadata) -> None:
    # Serialize to deterministic JSON
    # Maintain history (1000 event cap)
    # Queue to all connected clients
```

### 3.3 Partition & Denial Recovery Metrics

#### PartitionRecoveryMetrics ([partition.py](chorais/runtime/chaos/partition.py))
```python
@dataclass
class PartitionRecoveryMetrics:
    partition_id: str
    recovery_start_time: str
    recovery_end_time: Optional[str]
    nodes_recovered: int
    edges_recovered: int
    total_recovery_time_ms: Optional[int]
    cascading_failures: int
    recovery_success: bool
    recovery_obstacles: List[str]
```

#### DenialRecoveryMetrics ([governance_denial.py](chorais/runtime/chaos/governance_denial.py))
```python
@dataclass
class DenialRecoveryMetrics:
    denial_id: str
    recovery_start_time: str
    recovery_end_time: Optional[str]
    operations_restored: int
    permissions_reinstated: int
    trust_rank_restored: bool
    posture_restored: bool
    total_recovery_time_ms: Optional[int]
    cascading_denials_triggered: int
    recovery_success: bool
    recovery_obstacles: List[str]
```

### 3.4 Partition & Denial Events

**PartitionEvent** (latency_spike_ms tracking):
- Affects nodes and edges
- Severity levels (info, warn, critical)
- Deterministic JSON serialization

**GovernanceViolation** (denial tracking):
- violation_type, operation, node_id
- Severity levels
- Timestamp tracking

**DenialEvent**:
- total_denials_issued counter
- affected_operations list
- affected_nodes list

---

## 4. Fastlane Caches Infrastructure

### 4.1 Cache Architecture Overview
**Location**: [chorais/runtime/fastlane/](chorais/runtime/fastlane/)

All fastlane caches implement:
- **TTL (Time-To-Live) invalidation** - Default TTLs vary by cache type
- **Modification time (mtime) tracking** - For invalidation on external changes
- **Hit/miss tracking** - Cache efficiency metrics
- **Deterministic serialization** - JSON with sorted keys

#### Common Cache Entry Pattern
```python
@dataclass
class Fastlane*CacheEntry:
    entry_key: str
    cached_at: float  # time.time()
    hits: int = 0
    last_hit: Optional[float] = None
    
    def is_expired(self, ttl_seconds: int) -> bool:
        return (time.time() - self.cached_at) > ttl_seconds
    
    def record_hit(self) -> None:
        self.hits += 1
        self.last_hit = time.time()
```

### 4.2 Certification Cache
**File**: [fastlane/certification.py](chorais/runtime/fastlane/certification.py)

```python
class FastlaneCertificationCache:
    def __init__(self, default_ttl_seconds: int = 300):  # 5-minute TTL
        self.validation_cache: Dict[str, FastlaneCertificationCacheEntry] = {}
        self.chain_cache: Dict[str, CertificateChainSnapshot] = {}
        self.issuer_chain_index: Dict[str, List[str]] = {}
```

**Cached Data**:
- Certificate validation results
- Certificate chain snapshots
- Issuer-to-chain indexing

**Invalidation**: TTL + mtime checking

**Key Methods**:
- `put_validation_result()` - Cache validation with custom TTL
- `get_validation_result()` - Retrieve with expiry check
- `put_chain_snapshot()` - Cache chain with full chain hash
- `get_chain_snapshot()` - Retrieve with TTL + mtime

**Metrics Exposure**:
```python
class CertificateValidationResult:
    certificate_id: str
    is_valid: bool
    error_message: Optional[str] = None
    validation_timestamp: str  # ISO format
    scopes_valid: Optional[list] = None
```

### 4.3 Schema Cache
**File**: [fastlane/schema.py](chorais/runtime/fastlane/schema.py)

```python
class FastlaneSchemaCache:
    def __init__(self, default_ttl_seconds: int = 3600):  # 1-hour TTL
        self.schema_cache: Dict[str, FastlaneSchemaCacheEntry] = {}
        self.schema_mtime_tracker: Dict[str, Optional[float]] = {}
```

**Cached Validations**:
- STRUCTURAL validation
- SEMANTIC validation
- VERSION checking
- COMPATIBILITY matrix

**SchemaSnapshot**:
```python
@dataclass
class SchemaSnapshot:
    schema_id: str
    schema_hash: str  # Deterministic hash
    schema_version: str
    validation_results: List[SchemaValidationResult]
    is_fully_valid: bool
    captured_at: str  # ISO format
    ttl_seconds: int = 3600
    mtime: Optional[float] = None
```

### 4.4 Routing Cache
**File**: [fastlane/routing.py](chorais/runtime/fastlane/routing.py)

**Cached Artifacts**:
- Route plans with full provenance
- Route graphs with node/edge metrics

**Metrics in Cached Routes**:
- Latency estimates
- Reliability scores
- Trust ranks
- Capability matches

### 4.5 Provenance Cache
**File**: [fastlane/provenance.py](chorais/runtime/fastlane/provenance.py)

**Cached**:
- Complete provenance chains
- Entry-to-chain relationships
- Chain integrity metadata

### 4.6 Envelope Cache
**File**: [fastlane/envelope.py](chorais/runtime/fastlane/envelope.py)

**Cached**:
- Request envelopes
- Response envelopes
- Envelope metadata

### 4.7 Plugin Metadata Cache
**File**: [fastlane/plugin_metadata.py](chorais/runtime/fastlane/plugin_metadata.py)

**Cached**:
- Plugin manifests
- Plugin metadata snapshots

### 4.8 Cache Access API
**Global Accessors** (per cache type):
```python
def get_fastlane_certification_cache() -> FastlaneCertificationCache
def get_fastlane_schema_cache() -> FastlaneSchemaCache
def get_fastlane_routing_cache() -> FastlaneRoutingCache
def get_fastlane_provenance_cache() -> FastlaneProvenanceCache
def get_fastlane_envelope_cache() -> FastlaneEnvelopeCache
def get_fastlane_plugin_metadata_cache() -> FastlanePluginMetadataCache
```

**Reset Functions** (for test isolation):
```python
def reset_fastlane_*_cache() -> None  # Available for all cache types
```

---

## 5. Routing System Metrics

### 5.1 Distributed Routing Primitives
**Location**: [chorais/runtime/distributed_routing.py](chorais/runtime/distributed_routing.py)

#### RouteNode Scoring
```python
@dataclass(frozen=True)
class RouteNode:
    node_id: str
    node_type: NodeType  # COORDINATOR, EXECUTOR, GATEWAY, CACHE, WITNESS, BOOTSTRAP
    
    # Scoring inputs (all 0.0-1.0 range)
    latency_ms: float
    reliability_score: float
    trust_rank: float
    posture_score: float
    capability_match_score: float
    governance_compliance_score: float
    
    # Metadata
    capabilities: Tuple[str, ...]
    required_roles: Tuple[str, ...]
    discovered_at: str  # ISO timestamp
    heartbeat_at: str  # ISO timestamp
    
    @property
    def composite_score(self) -> float:
        """Weighted composite score (0.0-1.0)"""
        # Capability: 30%, Trust: 25%, Governance: 20%
        # Posture: 15%, Reliability: 10%
```

#### RouteEdge Metrics
```python
@dataclass(frozen=True)
class RouteEdge:
    edge_id: str
    source_partition: str
    target_partition: str
    latency_ms: float = 0.0
    reliability_score: float = 1.0
    bandwidth_mbps: float = 1000.0
    trust_rank: float = 0.5
    capability_match: float = 1.0
    governance_approved: bool = True
    
    def weighted_cost(self, weights: Optional[dict] = None) -> float:
        """Lower cost = better edge"""
        # Default weights: latency 30%, reliability 30%, bandwidth 10%,
        #                 trust 20%, capability 10%
```

#### RouteDecisionReason
```python
class RouteDecisionReason(str, Enum):
    CAPABILITY_MATCH = "capability_match"
    LATENCY_OPTIMAL = "latency_optimal"
    TRUST_RANK = "trust_rank"
    POSTURE_COMPLIANT = "posture_compliant"
    GOVERNANCE_APPROVED = "governance_approved"
    RBAC_PERMITTED = "rbac_permitted"
    REGISTRY_AVAILABLE = "registry_available"
    FALLBACK_REQUIRED = "fallback_required"
    PARTITION_RECOVERY = "partition_recovery"
```

### 5.2 Distributed Planner
**Location**: [chorais/runtime/distributed_planner.py](chorais/runtime/distributed_planner.py)

**Node Scoring Criteria**:
- Capability match
- Latency (with optimization at < 50ms threshold)
- Trust scores
- Posture compliance
- Governance alignment
- RBAC permissions

### 5.3 Distributed Scheduler
**Location**: [chorais/runtime/distributed_scheduler.py](chorais/runtime/distributed_scheduler.py)

**Tracked Metrics**:
```python
@dataclass
class ScheduledTask:
    execution_time_ms: float = 0.0
```

**Simulated Network Latency**: 10ms baseline

---

## 6. Certification & Provenance Metrics

### 6.1 Certification Provenance Chain
**Location**: [chorais/runtime/provenance_certification.py](chorais/runtime/provenance_certification.py)

#### CertificationProvenanceEntry
```python
@dataclass(frozen=True)
class CertificationProvenanceEntry:
    entry_id: str
    operation_id: str
    timestamp: str  # ISO format UTC
    operator_id: str
    operation_type: str
    
    # Certificate binding
    certificate_id: Optional[str] = None
    certificate_issuer: Optional[str] = None
    certificate_signature: Optional[str] = None
    
    # Integrity metadata
    entry_hash: Optional[str] = None  # SHA-256
    previous_entry_hash: Optional[str] = None  # Chain link
    
    # Governance metadata
    governance_decision: Optional[str] = None
    governance_certified: bool = False
    
    def compute_hash(self) -> str:
        """SHA-256 of entry (deterministic JSON)"""
    
    def with_hash(self) -> CertificationProvenanceEntry:
        """Return copy with computed hash"""
```

#### CertificationProvenanceChain
```python
@dataclass(frozen=True)
class CertificationProvenanceChain:
    chain_id: str
    subsystem: str  # backend, presence, distributed
    entries: List[CertificationProvenanceEntry]
    chain_hash: Optional[str] = None  # SHA-256 of entire chain
    created_at: Optional[str] = None
    
    # Chain certification
    chain_certificate_id: Optional[str] = None
    chain_signature: Optional[str] = None
    
    entry_count: int = 0
    
    def compute_chain_hash(self) -> str:
        """Deterministic chain hash"""
    
    def verify_chain_integrity(self) -> bool:
        """Verify sequential hash links"""
```

### 6.2 Timing Measurements in Certification
**Latency Injection Tracking** ([chaos/cascade_validation.py](chorais/chaos/cascade_validation.py)):
```python
@dataclass
class CertificationChaosImpact:
    latency_ms: float = 0.0  # Injected latency
    total_latency_added_ms: float = 0.0  # Cumulative
```

---

## 7. Trace Auditing Infrastructure

### 7.1 Trace Auditor
**Location**: [chorais/runtime/trace_auditor.py](chorais/runtime/trace_auditor.py)

#### AuditReport
```python
@dataclass
class AuditReport:
    policy_violations: list[PolicyViolationSummary]
    tool_usage: list[ToolUsageSummary]
    memory_usage: list[MemoryUsageSummary]
    routing_path: list[str]
    termination_reason: str | None
    anomalies: list[AuditAnomaly]
    diagnostics: dict[str, Any]
```

**Diagnostics Metadata**:
```python
{
    "total_events_scanned": int,
    "stages_in_path": int,
    "tool_kinds": int,
    "memory_scopes": int,
}
```

#### PolicyViolationSummary
- code, origin, stage_id, tool_id, provider_id, scope, severity

#### ToolUsageSummary
- tool_id, provider_id, invocations, stages

#### MemoryUsageSummary
- scope, reads, writes, searches, deletes, stages

### 7.2 Replay Observability Enrichment
**Location**: [chorais/runtime/replay_observability.py](chorais/runtime/replay_observability.py)

#### ReplayCorrelationMetadata
```python
@dataclass(frozen=True)
class ReplayCorrelationMetadata:
    replay_id: str  # Canonical hash of provenance bundle
    provenance_hash: str  # Same as replay_id
    schema_version: str
```

**Trace Event Enrichment**:
- Injects replay correlation metadata into event metadata dict
- Enables "replay this incident" workflow
- Deterministic replay_id for identical inputs

#### ReplayIndexedObservabilityReport
```python
@dataclass(frozen=True)
class ReplayIndexedObservabilityReport:
    observability_diagnostics: dict[str, Any]
    total_stages_executed: int
    total_tool_invocations: int
    total_memory_operations: int
    policy_violations: int
    routing_decisions: int
```

---

## 8. Runtime Debugger Infrastructure
**Location**: [chorais/runtime/runtime_debugger_v1.py](chorais/runtime/runtime_debugger_v1.py)

**Breakpoint Types**:
- scena, ir, effective_ir, evaluator, runtime, distributed, conditional, metadata, error

**Step Commands**:
- step_in, step_out, step_over
- step_to_next_evaluator_call, step_to_next_runtime_transition
- step_to_next_distributed_event, step_to_error

**Mismatch Domains** (replay comparison):
- ordering, metadata, error_chain, distributed, replay_cursor

---

## 9. Performance Metrics Summary

### 9.1 Existing Metric Categories

| Category | Type | Scope | Source |
|----------|------|-------|--------|
| **Latency** | Time (ms) | Provider invocation, endpoint execution | scena_invocation.py, distributed/* |
| **Counters** | Integer | Stages, tools, memory ops, policy violations | runtime_loop_observability.py |
| **Scores** | Float (0.0-1.0) | Routing nodes, edges, determinism confidence | distributed_routing.py, observability.py |
| **Hashes** | SHA256 | Governance chains, provenance chains, schemas | observability.py, provenance_certification.py |
| **Cache Hits** | Count | Per cache entry | fastlane/*cache*.py |
| **Recovery Time** | Time (ms, seconds) | Partition/denial recovery | chaos/partition.py, chaos/governance_denial.py |
| **Cascading Failures** | Count | Cascade detection during chaos | chaos/engine.py |
| **Governance Drift** | Percentage | Partition divergence | observability.py |

### 9.2 Tracing Infrastructure

| Component | Purpose | Location |
|-----------|---------|----------|
| **Trace Events** | Canonical trace format | runtime_classes.py |
| **Event Domains** | (scena, evaluator, runtime, distributed, error) | observability/_core.py |
| **Trace Viewer** | Timeline/stream/inspect/filter views | observability/trace_viewer_v1.py |
| **Trace Auditor** | Policy/tool/memory/routing audit | runtime/trace_auditor.py |
| **Trace Compactor** | Event compression/summarization | runtime/trace_compactor.py |

### 9.3 Performance Hook Integration Points

| Hook | Measurement | Implementation |
|------|-------------|-----------------|
| **Provider Invocation** | latency_ms | datetime delta tracking |
| **Endpoint Execution** | execution_time_ms | time.time() delta |
| **Stage Execution** | stage_counter | atomic increment |
| **Tool Invocation** | tool_invocation_counter | atomic increment |
| **Cache Operations** | hits, last_hit, cached_at | entry-level tracking |
| **Chaos Injection** | latency_spike_ms | scenario metrics |
| **Partition Recovery** | total_recovery_time_ms | start→end timestamp |
| **Denial Recovery** | operations_restored, permissions_reinstated | operation counters |

---

## 10. Gaps & Missing Infrastructure

### 10.1 Critical Gaps

| Gap | Impact | Location | Severity |
|-----|--------|----------|----------|
| **No aggregate performance certification framework** | Cannot certify performance compliance end-to-end | observability/ | HIGH |
| **No baseline comparison infrastructure** | Cannot detect performance regressions | All metrics | HIGH |
| **No SLO/SLI tracking** | Missing service-level observability | N/A | HIGH |
| **No latency percentile tracking** | Missing p50/p95/p99 metrics | scena_invocation.py | MEDIUM |
| **No cache miss metrics** | Cannot optimize cache hit rates | fastlane/ | MEDIUM |
| **No cost attribution model** | Cannot track per-operation costs | distributed_routing.py | MEDIUM |

### 10.2 Partial Implementation Gaps

| Item | Gap | Status |
|------|-----|--------|
| **Fastlane cache stats** | No per-cache aggregate metrics collection | Counters exist but no aggregation |
| **Chaos impact assessment** | latency_spike_ms tracked but no rollup | Per-scenario only |
| **Governance performance** | No governance decision latency tracking | Governance flow not instrumented |
| **Memory operation timing** | Counts exist but no latency tracking | Counter-only |
| **Routing decision latency** | Routing decision counting exists | No latency per decision |

### 10.3 Proposed Performance Certification Extensions

Would need to add:

1. **Performance Baseline Registry**
   - Historical latency percentiles
   - Cache hit rate baselines
   - Node scoring baselines

2. **Performance Regression Detection**
   - Comparison vs baseline
   - Anomaly detection thresholds
   - Alert generation

3. **Per-Subsystem SLI Tracking**
   - Provider invocation SLI
   - Routing decision SLI
   - Cache hit rate SLI
   - Schema validation SLI
   - Certification validation SLI

4. **Distributed Performance Correlation**
   - Cross-partition latency tracking
   - Network partition impact quantification
   - Cascading failure performance penalty

5. **Cost Attribution**
   - Per-operation routing cost
   - Per-operation cache cost
   - Per-operation governance cost
   - Chaos injection cost

---

## 11. Current Certification & Validation Surface

### 11.1 Determinism Validation
**Confidence Score Calculation** (observability.py):
- Per-partition consistency tracking
- Drift detection (severity: none/minor/moderate/severe)
- Gate-based pass/fail decision

**Chain Integrity Validation** (provenance_certification.py):
- Sequential hash verification
- Certificate signature validation
- Governance decision tracking

### 11.2 Replay Validation
**Replay Equivalence Checking** (observability.py):
- Original vs replay execution hash comparison
- Chain-level matching (identity, governance, operational, restart, lowering)
- Equivalence confidence scoring

### 11.3 Schema Validation
**Cached Validation Types**:
- STRUCTURAL: Syntactic correctness
- SEMANTIC: Logic/semantics
- VERSION: Version compatibility
- COMPATIBILITY: Matrix validation

---

## 12. Integration Points with Performance Systems

### 12.1 Orchestration Identity Governance
**Location**: [chorais/runtime/orchestration/identity_governance.py](chorais/runtime/orchestration/identity_governance.py)

**KPI Profile** (field 411):
```python
class GovernanceKPIProfile:
    metrics: tuple[str, ...] = ()  # KPI metric names
    targets: dict[str, float] = {}  # metric_name → target value
    conditions: tuple[str, ...] = ()  # Gate conditions
```

**Governance Surfaces**:
- Identity profile
- Governance profile  
- Ethical profile with KPI tracking

### 12.2 Orchestration Surface Compatibility
**Location**: [chorais/runtime/orchestration_surface_compatibility.py](chorais/runtime/orchestration_surface_compatibility.py)

- Orchestration caching (traced at line 6227)
- Permissive pattern triggers for execution tracing

### 12.3 Distributed Endpoint Audit
**Location**: [chorais/distributed/endpoints/audit.py](chorais/distributed/endpoints/audit.py)

- `execution_time_ms` field in all endpoint responses
- Audit surface integration with distributed execution

---

## 13. Directory Structure & Key Files

```
chorais/
├── observability/
│   ├── _core.py                      # Core normalization & validation
│   ├── trace_viewer_v1.py           # Trace visualization
│   ├── profiler_v1.py               # Hotspot analysis
│   ├── determinism_visualiser_v1.py # Determinism matrix
│   ├── lineage_debugger_v1.py       # Lineage tracking
│   ├── replay_inspector_v1.py       # Replay analysis
│   └── __init__.py
│
├── runtime/
│   ├── observability.py              # DeterminismConfidenceReport, ReplayEquivalenceReport
│   ├── runtime_loop_observability.py # RuntimeObservabilityReport, DefaultRuntimeLoopObserver
│   ├── runtime_debugger_v1.py       # Debugger commands & breakpoints
│   ├── trace_auditor.py             # Audit report generation
│   ├── trace_compactor.py           # Trace compression
│   ├── replay_observability.py      # ReplayCorrelationMetadata
│   ├── provenance_certification.py  # CertificationProvenanceEntry/Chain
│   ├── scena_invocation.py          # Provider latency tracking (line 504)
│   ├── distributed_routing.py       # RouteNode/Edge metrics
│   ├── distributed_planner.py       # Node scoring
│   ├── distributed_scheduler.py     # Task execution time
│   ├── provider_adapter.py          # ProviderResponseMetadata
│   │
│   ├── fastlane/
│   │   ├── __init__.py              # Fastlane exports
│   │   ├── certification.py         # FastlaneCertificationCache (300s TTL)
│   │   ├── schema.py                # FastlaneSchemaCache (3600s TTL)
│   │   ├── routing.py               # FastlaneRoutingCache
│   │   ├── provenance.py            # FastlaneProvenanceCache
│   │   ├── envelope.py              # FastlaneEnvelopeCache
│   │   └── plugin_metadata.py       # FastlanePluginMetadataCache
│   │
│   ├── chaos/
│   │   ├── engine.py                # ChaosScenarioMetrics, ChaosEngineSnapshot
│   │   ├── telemetry.py             # ChaosTelemetryBroadcaster, ChaosEventMetadata
│   │   ├── partition.py             # PartitionRecoveryMetrics
│   │   ├── governance_denial.py     # DenialRecoveryMetrics
│   │   ├── partition_endpoints.py   # Partition REST API
│   │   ├── governance_endpoints.py  # Denial REST API
│   │   └── websocket_handlers.py    # WebSocket integration
│   │
│   └── orchestration/
│       └── identity_governance.py   # GovernanceKPIProfile (line 411)
│
├── distributed/
│   └── endpoints/
│       ├── audit.py                 # execution_time_ms in audit surface
│       ├── base.py                  # Base endpoint with timing
│       ├── execution.py             # Execution timing
│       ├── governance.py            # Governance timing
│       ├── provenance.py            # Provenance timing
│       ├── registry.py              # Registry timing
│       ├── routing.py               # Routing timing
│       └── safety.py                # Safety timing
│
└── routing/
    ├── route_graph.py               # RouteEdge with latency/reliability
    ├── cluster_routing.py           # Execution time estimation
    └── distributed_scheduler.py     # Task scheduling metrics
```

---

## 14. Recommendations for Performance Certification

### Phase 1: Establish Baselines (HIGH PRIORITY)
- [ ] Create performance baseline registry for all 6 fastlane caches
- [ ] Capture baseline latency distributions for provider invocations
- [ ] Establish baseline routing decision latencies
- [ ] Document certification validation baseline

### Phase 2: Regression Detection (HIGH PRIORITY)
- [ ] Implement latency percentile tracking (p50, p95, p99)
- [ ] Add cache hit rate aggregation per cache type
- [ ] Create regression detection rules vs baseline
- [ ] Alert on performance degradation

### Phase 3: Governance Performance (MEDIUM PRIORITY)
- [ ] Instrument governance decision path latency
- [ ] Track RBAC/posture check latencies
- [ ] Measure trust rank evaluation time
- [ ] Add governance chain validation timing

### Phase 4: Chaos Impact Quantification (MEDIUM PRIORITY)
- [ ] Aggregate latency_spike_ms across scenarios
- [ ] Correlate cascading_failures_count with recovery_time_ms
- [ ] Measure partition healing latency distribution
- [ ] Measure denial resolution latency distribution

### Phase 5: SLO/SLI Framework (MEDIUM PRIORITY)
- [ ] Define SLOs for critical paths
- [ ] Implement SLI collectors
- [ ] Create performance dashboards
- [ ] Configure alerting rules

---

## 15. Summary Statistics

| Metric | Count | Details |
|--------|-------|---------|
| **Observability Components** | 6 | Trace viewer, profiler, determinism visualiser, lineage debugger, replay inspector, trace auditor |
| **Fastlane Caches** | 6 | Certification (300s), Schema (3600s), Routing, Provenance, Envelope, Plugin Metadata |
| **Chaos Metrics** | 5+ | ChaosScenarioMetrics, PartitionRecoveryMetrics, DenialRecoveryMetrics, ChaosEventMetadata, ChaosEngineSnapshot |
| **Routing Metrics** | 6 | latency_ms, reliability_score, trust_rank, posture_score, capability_match, governance_compliance |
| **Performance Measurement Points** | 10+ | Provider invocation, distributed endpoints, stage execution, tool invocation, cache operations |
| **Certification Chains** | 1 | CertificationProvenanceChain with hash verification |
| **Recovery Tracking Metrics** | 8+ | nodes_recovered, edges_recovered, operations_restored, permissions_reinstated, cascading_failures, recovery_time_ms |
| **Distributed Endpoints with Timing** | 6 | execution, governance, provenance, registry, routing, safety |

---

**End of Observability Performance Audit**
