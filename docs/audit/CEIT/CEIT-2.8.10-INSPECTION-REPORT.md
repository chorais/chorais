# CEIT-2.8.10 Deep Codebase Inspection Report
**Date**: 2026-07-16  
**Status**: Comprehensive inspection complete  
**Focus**: Performance UI routes, components, distributed routing, integration points

---

## Executive Summary

The CEIT-2.8.10 inspection reveals a **partially connected performance monitoring infrastructure**:

1. **Performance UI Routes & Components**: Fully scaffolded (routes, adapters, TypeScript interfaces)
2. **Distributed Routing System**: Core infrastructure (planner, scheduler, scoring, governance) implemented but **performance metrics not integrated into routing decisions**
3. **Performance Metrics Backend**: Infrastructure exists (models, endpoints, in-memory store) but **disconnected from collection/distribution**
4. **Missing Integration**: No feedback loops between performance observations and routing/governance/fastlane decisions

---

## 1. Presence UI Performance Routes

### Route Structure

```
presence/src/routes/
├── performance/
│   ├── +page.svelte              # Main dashboard (grid layout)
│   └── [node]/+page.svelte       # Node-level detail
├── chaos/
│   ├── +page.svelte              # Overview
│   ├── node/, routing/, provenance/, certification/, fastlane/
├── mesh/
│   ├── +page.svelte              # Topology overview
│   ├── live/+page.svelte         # Live visualization
│   └── [node]/                   # Node detail
├── providers/, plugins/, runtime/, settings/, etc.
```

### Performance Dashboard Implementation

**Location**: [presence/src/routes/performance/+page.svelte](presence/src/routes/performance/+page.svelte#L1)

**Architecture**:
- Imports `PerformanceDashboard` from `$lib/performance/adapter`
- Uses `PerformanceAdapter.getDashboard()` to fetch aggregated metrics
- Displays grid-based summary cards (responsive: 2 cols mobile → 6 cols desktop)
- Shows timestamp with last update + refresh button
- Error handling with retry mechanism

**Displayed Metrics**:
```
[Total Nodes] [Avg Routing Latency] [Cache Hit Rate]
[Schema Val Time] [Cert Val Time] [Provenance Time] [Error Rate]
```

**Features Implemented**:
- ✅ Loading state with spinner
- ✅ Error state with retry button
- ✅ Metric value formatting (latency: µs/ms/s conversion)
- ✅ Timestamp tracking
- ✅ Responsive grid layout

**Features Missing**:
- ❌ Real-time WebSocket updates
- ❌ Time-series charts or trends
- ❌ Drill-down to node-level metrics
- ❌ Distributed latency visualization
- ❌ Performance anomaly alerts

---

## 2. Presence Component Architecture

### Component Libraries

**Directory**: [presence/src/lib/](presence/src/lib/)

#### Performance Adapter
**File**: [performance/adapter.ts](presence/src/lib/performance/adapter.ts#L1)

**Exported Interfaces**:
```typescript
interface PerformanceMetric {
  metric_type: 'latency' | 'throughput' | 'validation_time' | 'cache_hit_rate' | 'error_rate'
  node_id: string
  subsystem: 'routing' | 'schema' | 'certification' | 'fastlane' | 'provenance'
  value: number
  unit: string
  timestamp_utc: string
  sample_count: number
  min_value?: number
  max_value?: number
}

interface NodePerformanceSummary {
  node_id: string
  node_name: string
  routing_latency_avg: number
  routing_throughput: number
  schema_validation_time: number
  certification_validation_time: number
  fastlane_hit_rate: number
  provenance_event_time: number
  error_rate: number
  last_updated: string
  sample_count: number
}

interface PerformanceDashboard {
  topology_id: string
  total_nodes: number
  avg_routing_latency: number
  avg_schema_validation_time: number
  avg_certification_validation_time: number
  avg_fastlane_hit_rate: number
  avg_provenance_event_time: number
  avg_error_rate: number
  node_summaries: NodePerformanceSummary[]
  metrics: PerformanceMetric[]
  timestamp_utc: string
}
```

**API Methods**:
- `getDashboard()`: GET `/api/mesh/performance/dashboard`
- `getNodePerformance(nodeId)`: GET `/api/mesh/performance/dashboard/node/{nodeId}`
- `getNodeMetrics(nodeId, options)`: GET `/api/mesh/performance/dashboard/node/{nodeId}/metrics` with filters
- `recordMetric(metric)`: POST `/api/mesh/performance/metrics`
- `listSubsystems()`: GET `/api/mesh/performance/subsystems`
- `clearMetrics()`: DELETE `/api/mesh/performance/metrics`

**Utility Methods**:
- `formatLatency(ms)`: Convert to µs/ms/s with appropriate precision
- `formatThroughput(opsPerSec)`: Convert to ops/s, K ops/s, M ops/s
- `formatPercentage(value)`: Format as percentage with 1 decimal place

#### Chaos Adapter
**File**: [presence/src/lib/chaos/adapter.ts](presence/src/lib/chaos/adapter.ts#L1)

**Enums** (23 total event types):
```typescript
enum ChaosEventType {
  // Node chaos (7 types)
  NODE_FAILURE, NODE_RESTART, NODE_PARTITION, NODE_ISOLATION, 
  NODE_FLAPPING, NODE_TRUST_COLLAPSE, NODE_POSTURE_DEGRADE,
  
  // Routing chaos (5 types)
  EDGE_REMOVAL, EDGE_CORRUPTION, ROUTING_PLAN_CORRUPTION,
  ROUTING_GRAPH_MUTATION, ROUTING_MISDIRECTION,
  
  // Provenance chaos (4 types)
  CHAIN_CORRUPTION, CHAIN_REPLAY_FAILURE, EVENT_STORM,
  PROVENANCE_POISONING,
  
  // Certification chaos (3 types)
  CERT_REVOCATION_STORM, CERT_EXPIRY_CASCADE, CERT_INVALID_SIGNATURE,
  
  // Fastlane chaos (4 types)
  CACHE_POISONING, CACHE_TTL_COLLAPSE, CACHE_MTIME_CORRUPTION,
  CACHE_INVALIDATION_STORM
}
```

**Key Interfaces**:
- `ChaosScenario`: scenario_id, name, description, chaos_type, status, severity, event_count, affected_nodes/subsystems
- `ChaosEvent`: event_id, event_type, severity, timestamp_utc, affected entities, description
- `ChaosTestResult`: duration_seconds, total/successful/failed events, nodes/edges/chains/certs affected, subsystem_failure_rates
- `ChaosOverview`: active_scenarios[], completed_scenarios[], latest_events[], stats

**API Methods**:
- `getOverview()`: Parallel fetches /api/mesh/chaos/scenarios, /api/mesh/chaos/events, /api/mesh/chaos/stats
- Scenario-specific queries by type, status, etc.

#### Mesh Adapter
**File**: [presence/src/lib/mesh/adapter.ts](presence/src/lib/mesh/adapter.ts#L1)

**Key Enums**:
```typescript
enum NodeHealth { HEALTHY, DEGRADED, UNHEALTHY, UNKNOWN }
enum NodePosture { PRODUCTION, STAGING, RESTRICTED, AUDIT, OPEN }
enum NodeTrustRank { UNTRUSTED, LOW, MEDIUM, HIGH }
enum FastlaneStatus { WARM, COLD, DEGRADED }
```

**Comprehensive MeshNode Interface**:
```typescript
interface MeshNode {
  node_id: string
  node_name: string
  node_health: NodeHealth
  node_posture: NodePosture
  node_trust_rank: NodeTrustRank
  node_capabilities: NodeCapability[]
  node_schema_version?: string
  node_certification?: CertificationMetadata
  node_fastlane?: FastlaneMetadata
  routing_edges_outbound: RoutingEdge[]
  routing_edges_inbound: RoutingEdge[]
  node_provenance?: ProvenanceSummary
  node_host: string
  node_port: number
  node_labels: Record<string, string>
  last_heartbeat: string
  created_at: string
  updated_at: string
  deterministic_hash: string
}
```

**API Methods**:
- `getTopology()`: Full mesh topology
- `getNode(nodeId)`: Single node details
- `getNodeRouting(nodeId)`: Routing graph for node
- `getNodeCertification(nodeId)`: Certificate chain
- `getNodeFastlane(nodeId)`: Cache status
- `getNodeProvenance(nodeId)`: Provenance summary

### Store Patterns Analysis

**Current State**:
- **File**: [presence/src/lib/stores/auth.ts](presence/src/lib/stores/auth.ts) - Only authentication store

**Gaps**:
- ❌ No Svelte store for performance metrics (reactive state)
- ❌ No caching layer for mesh topology
- ❌ No WebSocket subscription store
- ❌ No local aggregation/filtering

**Needed**:
- Performance metrics store with derived metrics
- Mesh topology cache with update timestamps
- Subscription manager for live updates
- Chaos scenario state tracker

---

## 3. Distributed System Routing

### Distributed Planner

**File**: [chorais/routing/distributed_planner.py](chorais/routing/distributed_planner.py#L1)

**Architecture**:
```python
class DistributedPlanner:
    def __init__(
        self,
        graph: Optional[RouteGraph] = None,
        governance: Optional[GovernanceValidator] = None,
        scorer: Optional[RouteScorer] = None,
        provenance: Optional[ProvenanceTracker] = None,
        registry: Optional[RegistryService] = None,
        rbac: Optional[RBACEnforcer] = None,
        schema_validator: Optional[SchemaValidator] = None,
    )
    
    async def plan_for_execution(request: PlanningRequest) -> PlanningResult
```

**PlanningRequest Fields**:
- `request_id`, `request_type` (execution|registry_op|governance_op|provenance_op)
- `source_partition`, `target_partition`
- `constraints` dict, `user_id`, `user_role`, `timestamp_utc`

**PlanningResult Fields**:
- `request_id`, `plan`, `fallback_plan`
- `success: bool`, `error: Optional[str]`
- `governance_approved: bool`, `governance_violations: int`
- `provenance_events: list[dict]`
- **`planning_duration_ms: float`** ← Performance metric tracked!

**Integration Points**:
- RouteGraph selection (topology)
- RouteScorer evaluation
- GovernanceValidator approval
- Provenance event generation
- RBAC enforcement

### Distributed Scheduler

**File**: [chorais/routing/distributed_scheduler.py](chorais/routing/distributed_scheduler.py#L1)

**Execution Model**:
```python
@dataclass(frozen=True, slots=True)
class ExecutionResult:
    partition_id: str
    node_index: int
    status: ExecutionStatus  # PENDING, IN_PROGRESS, SUCCESS, PARTIAL, FAILED, FALLBACK, DEGRADED, CANCELLED
    result: Optional[Any] = None
    error: Optional[str] = None
    latency_ms: float = 0.0              # ← Performance tracked!
    retries: int = 0
    timestamp_utc: str
```

**SchedulerConfig**:
```python
@dataclass
class SchedulerConfig:
    max_retries: int = 3
    retry_backoff_ms: int = 100
    node_timeout_ms: int = 5000
    max_concurrent_nodes: int = 5
    enable_fallback: bool = True
    degraded_mode_threshold: float = 0.5
    audit_enabled: bool = True
```

**Execution Flow**:
1. Validate plan schema
2. For each node (up to max_concurrent):
   - Execute with timeout
   - Track latency_ms and retries
   - If fails: retry with backoff
   - If retries exhausted: try fallback
   - If fallback succeeds: set status=FALLBACK
   - Track degraded mode if success_rate < threshold

**Performance Tracking**:
- ✅ Per-node execution latency recorded
- ✅ Retry count tracked
- ✅ Fallback activation recorded
- ✅ Execution history maintained
- ❌ But results not propagated to performance dashboard

### Route Graph & Node Model

**File**: [chorais/runtime/distributed_routing.py](chorais/runtime/distributed_routing.py#L1)

**RouteNode Performance Fields**:
```python
@dataclass(frozen=True)
class RouteNode:
    node_id: str
    node_type: NodeType  # COORDINATOR, EXECUTOR, GATEWAY, CACHE, WITNESS, BOOTSTRAP
    hostname: str
    port: int
    region: str
    zone: str
    
    # ← Performance inputs used in routing decisions
    latency_ms: float              # Network latency to this node
    reliability_score: float       # 0-1.0 historical reliability
    trust_rank: float              # 0-1.0 trust ranking
    posture_score: float           # 0-1.0 security posture compliance
    capability_match_score: float  # 0-1.0 capability match to request
    governance_compliance_score: float  # 0-1.0 policy compliance
    
    capabilities: Tuple[str, ...]
    required_roles: Tuple[str, ...]
    metadata: Dict[str, Any]
    discovered_at: str
    heartbeat_at: str
    
    @property
    def composite_score(self) -> float:
        """Weighted composite: capability 30%, trust 25%, governance 20%, posture 15%, reliability 10%"""
        return (0.30 * self.capability_match_score +
                0.25 * self.trust_rank +
                0.20 * self.governance_compliance_score +
                0.15 * self.posture_score +
                0.10 * self.reliability_score)
```

**RouteEdge Performance Fields**:
```python
@dataclass(frozen=True, slots=True)
class RouteEdge:
    edge_id: str
    source_partition: str
    source_node_index: int
    target_partition: str
    target_node_index: int
    
    latency_ms: float = 0.0           # ← Latency for this edge
    reliability_score: float = 1.0
    bandwidth_mbps: float = 1000.0
    trust_rank: float = 0.5
    capability_match: float = 1.0
    governance_approved: bool = True
    metadata: dict[str, Any] = {}
    
    def weighted_cost(self, weights: Optional[dict[str, float]] = None) -> float:
        """
        Weighted edge cost computation.
        
        Weights (default):
        - latency: 30%
        - reliability: 30%
        - bandwidth: 10%
        - trust: 20%
        - capability: 10%
        """
        # Normalize scores
        latency_cost = self.latency_ms / 1000.0
        reliability_cost = 1.0 - self.reliability_score
        bandwidth_cost = 1.0 / max(self.bandwidth_mbps, 1.0)
        trust_cost = 1.0 - self.trust_rank
        capability_cost = 1.0 - self.capability_match
        
        return (
            weights.get("latency", 0.3) * min(latency_cost, 1.0) +
            weights.get("reliability", 0.3) * reliability_cost +
            weights.get("bandwidth", 0.1) * min(bandwidth_cost, 1.0) +
            weights.get("trust", 0.2) * trust_cost +
            weights.get("capability", 0.1) * capability_cost
        )
```

**Key Finding**: 
- ✅ Latency IS considered in route decisions (weighted_cost includes 30% latency weight)
- ✅ Reliability IS considered (30% weight)
- ❌ BUT these are static estimates, not dynamic measurements
- ❌ Dynamic latency observations (from ExecutionResult) not fed back into route graph

### Route Scoring

**File**: [chorais/routing/route_scorer.py](chorais/routing/route_scorer.py#L1)

**RouteScoreReport Fields**:
```python
@dataclass(frozen=True, slots=True)
class RouteScoreReport:
    route_id: str
    determinism_confidence: float = 0.95
    replay_confidence: float = 0.95
    governance_confidence: float = 0.95
    provenance_confidence: float = 0.95
    registry_consistency_confidence: float = 0.95
    
    determinism_violations: int = 0
    replay_mismatches: int = 0
    governance_violations: int = 0
    provenance_integrity_issues: int = 0
    registry_inconsistencies: int = 0
    
    combined_score: float = 0.90
    scoring_details: dict[str, Any] = {}
```

**Scoring Weights** (default):
- Determinism: 25%
- Replay equivalence: 25%
- Governance: 20%
- Provenance: 15%
- Registry consistency: 15%

**Critical Gap**:
- ❌ NO performance metrics in scoring!
- ❌ Latency/throughput NOT considered when selecting between routes
- ❌ No dynamic performance feedback

### Route Governance

**File**: [chorais/routing/route_governance.py](chorais/routing/route_governance.py)

**GovernanceDecision Model**:
```python
@dataclass
class GovernanceDecision:
    decision_id: str
    decision_type: Literal["route_plan", "route_execution", "governance_sealing", "provenance_sealing"]
    posture: Literal["strict", "permissive", "audit-only"]
    approved: bool
    reason: str
```

**RouteGovernanceValidator**:
- Validates routes against governance constraints
- Enforces governance posture
- Tracks decision chains

**Critical Gap**:
- ❌ No performance thresholds in governance policies
- ❌ No "performance violation" governance rules
- ❌ No latency/throughput-based denials

---

## 4. Distributed Integration Points

### Performance Metrics Backend

**File**: [chorais/web/mesh/performance_models.py](chorais/web/mesh/performance_models.py#L1)

**Models**:
```python
class PerformanceMetricType(str, Enum):
    LATENCY = "latency"              # milliseconds
    THROUGHPUT = "throughput"        # operations per second
    VALIDATION_TIME = "validation_time"  # milliseconds
    CACHE_HIT_RATE = "cache_hit_rate"   # percentage 0-100
    ERROR_RATE = "error_rate"           # percentage 0-100

@dataclass(frozen=True)
class PerformanceMetric:
    metric_type: PerformanceMetricType
    node_id: str
    subsystem: str  # routing, schema, certification, fastlane, provenance
    value: float
    unit: str
    timestamp_utc: str
    sample_count: int = 1
    min_value: Optional[float] = None
    max_value: Optional[float] = None

@dataclass(frozen=True)
class NodePerformanceSummary:
    node_id: str
    node_name: str
    routing_latency_avg: float
    routing_throughput: float
    schema_validation_time: float
    certification_validation_time: float
    fastlane_hit_rate: float
    provenance_event_time: float
    error_rate: float
    last_updated: str
    sample_count: int

@dataclass(frozen=True)
class MeshPerformanceDashboard:
    topology_id: str
    total_nodes: int
    avg_routing_latency: float
    avg_schema_validation_time: float
    avg_certification_validation_time: float
    avg_fastlane_hit_rate: float
    avg_provenance_event_time: float
    avg_error_rate: float
    node_summaries: List[NodePerformanceSummary]
    metrics: List[PerformanceMetric]
    timestamp_utc: str
```

**Global Store** (In-Memory):
```python
_performance_metrics_store: Dict[str, List[PerformanceMetric]] = {}

def get_performance_metrics_store() -> Dict[str, List[PerformanceMetric]]:
    return _performance_metrics_store

def add_performance_metric(metric: PerformanceMetric) -> None:
    store = get_performance_metrics_store()
    key = f"{metric.node_id}:{metric.subsystem}"
    if key not in store:
        store[key] = []
    store[key].append(metric)

def get_node_performance_metrics(node_id: str) -> List[PerformanceMetric]:
    """Retrieve all metrics for a node"""

def compute_node_summary(node_id: str, node_name: str) -> NodePerformanceSummary:
    """Aggregate metrics into summary"""
```

**Critical Limitation**:
- ✅ Models defined
- ✅ Store functions implemented
- ❌ **No code that calls `add_performance_metric()`** - metrics collection not hooked up!
- ❌ **No distributed propagation** - each node stores locally only
- ❌ **No persistence** - metrics lost on restart

### Performance Endpoints

**File**: [chorais/web/mesh/performance_endpoints.py](chorais/web/mesh/performance_endpoints.py#L1)

**API Routes**:
```
GET  /api/mesh/performance/dashboard
     └─ Returns MeshPerformanceDashboard aggregated across all nodes

GET  /api/mesh/performance/dashboard/node/{node_id}
     └─ Returns NodePerformanceSummary for single node

GET  /api/mesh/performance/dashboard/node/{node_id}/metrics
     └─ Query params: subsystem, metric_type, limit (1-1000)
     └─ Returns: node_id, total_metrics, filtered_metrics, returned, metrics[]

POST /api/mesh/performance/metrics
     └─ Payload: metric_type, node_id, subsystem, value, unit
     └─ Records new PerformanceMetric

DELETE /api/mesh/performance/metrics
     └─ Clears all metrics
```

**Implementation Details**:
- RBAC enforcement with `enforce_permission(envelope, "read")`
- Fetches topology from `get_current_mesh_topology()`
- Computes dashboard by:
  1. Get all node IDs from topology
  2. For each node: `compute_node_summary(node_id, node_name)`
  3. Aggregate into MeshPerformanceDashboard

**Critical Gap**:
- ✅ Endpoints defined and callable
- ❌ **No code records metrics from routing/scheduler/chaos/certification/fastlane subsystems**

### Chaos Cascade Integration

**File**: [chorais/chaos/cascade_validation.py](chorais/chaos/cascade_validation.py)

**CascadeImpact Model**:
```python
@dataclass
class CascadeImpact:
    subsystem: str
    event_count: int
    affected_entities: list[str]
    latency_ms: float          # ← Performance tracked!
    error_rate_percent: float   # ← Performance tracked!
    timestamp_utc: str
```

**ChaosEventCascade Model**:
```python
@dataclass
class ChaosEventCascade:
    cascade_id: str
    scenario_id: str
    initial_event_type: ChaosEventType
    triggered_at: str
    phases: list[CascadePhase]
    total_events_generated: int
    entities_affected: list[str]
    validation_passed: bool
```

**Integration**:
- ✅ Chaos events generate cascades
- ✅ Cascades track latency_ms and error_rate_percent per phase/subsystem
- ❌ **Cascade impacts not recorded as PerformanceMetric objects**
- ❌ **No correlation between chaos impacts and performance dashboard**

---

## 5. Performance Dependencies Analysis

### Does Routing Depend on Performance?

**Yes, Partially**:
- ✅ RouteNode has latency_ms, reliability_score inputs
- ✅ RouteEdge.weighted_cost() includes latency (30% weight)
- ✅ Scheduler tracks execution latency_ms per node
- ❌ **BUT**: Latency values are static estimates, not dynamic measurements
- ❌ **BUT**: Execution latency not fed back to update route graph
- ❌ **BUT**: RouteScorer (used in planning) doesn't consider performance
- ❌ **Missing**: Performance-based rerouting when latency degrades

### Does Fastlane Depend on Performance?

**Minimally**:
- ✅ FastlaneMetadata has cache_hit_rate field
- ✅ FastlaneCertificationCache has TTL management
- ❌ **But**: TTL is fixed, not performance-driven
- ❌ **But**: No cache invalidation based on latency threshold
- ❌ **Missing**: Performance-based cache eviction policies
- ❌ **Missing**: Cache propagation across nodes doesn't consider performance

### Does Governance Depend on Performance?

**No**:
- GovernanceChain tracks routing/execution/sealing decisions
- No "performance violation" decision type found
- GovernanceValidator enforces constraints but doesn't check latency/throughput
- **Gap**: No governance policies based on performance thresholds

### Does Certification Depend on Performance?

**No**:
- CertificateChainSnapshot tracks certificate state and TTL
- No performance metrics in certification validation
- CertificationProvenanceEntry enriches chains but doesn't track validation latency
- **Gap**: No correlation between certification validation time and performance dashboard

### Does Stress/Chaos Depend on Performance?

**Partially**:
- CascadeImpact tracks latency_ms and error_rate_percent
- But these are impact predictions, not measurements
- **Gap**: No feedback from actual performance degradation

---

## 6. Current Performance UI Coverage Matrix

| Metric | Dashboard | Node Detail | Subsystem | Time Series | Distributed |
|--------|-----------|-------------|-----------|-------------|-------------|
| Routing Latency Avg | ✅ | ❌ | ❌ | ❌ | ❌ |
| Schema Validation Time | ✅ | ❌ | ❌ | ❌ | ❌ |
| Certification Val Time | ✅ | ❌ | ❌ | ❌ | ❌ |
| Fastlane Hit Rate | ✅ | ❌ | ❌ | ❌ | ❌ |
| Provenance Event Time | ✅ | ❌ | ❌ | ❌ | ❌ |
| Error Rate | ✅ | ❌ | ❌ | ❌ | ❌ |
| Per-Edge Latency | ❌ | ❌ | ❌ | ❌ | ❌ |
| Routing Plan Time | ❌ | ❌ | ❌ | ❌ | ❌ |
| Execution Latency/Node | ❌ | ❌ | ❌ | ❌ | ❌ |
| Cache Hit Rate/Node | ❌ | ❌ | ❌ | ❌ | ❌ |
| Cross-Partition Latency | ❌ | ❌ | ❌ | ❌ | ❌ |
| Fallback Activation | ❌ | ❌ | ❌ | ❌ | ❌ |
| Retry Count | ❌ | ❌ | ❌ | ❌ | ❌ |
| Anomalies/Alerts | ❌ | ❌ | ❌ | ❌ | ❌ |

---

## 7. Integration Pattern Analysis

### Current Integration Flow

```
Frontend                    Backend
─────────────────────────────────────────────────────────
/performance                GET /api/mesh/performance/dashboard
  │                           │
  └─ PerformanceAdapter ─────└─ get_current_mesh_topology()
     │                            + compute_node_summary() for each node
     │                            + aggregate into MeshPerformanceDashboard
     └─ Format & Display

/chaos                      GET /api/mesh/chaos/scenarios
  │                         GET /api/mesh/chaos/events
  └─ ChaosAdapter ─────────GET /api/mesh/chaos/stats

/mesh                       GET /api/mesh/topology
  │
  └─ MeshAdapter ──────────GET various mesh endpoints
```

### Missing Integration Points

**1. Routing → Performance**:
```
DistributedPlanner.plan_for_execution()
  ├─ Returns PlanningResult.planning_duration_ms  ← 🔴 NOT RECORDED
DistributedScheduler.schedule()
  ├─ ExecutionResult.latency_ms per node  ← 🔴 NOT PROPAGATED
  └─ Not stored as PerformanceMetric
```

**2. Scheduler → Performance**:
```
DistributedScheduler execution
  ├─ per-node latency_ms tracked  ← 🔴 NOT EXPORTED
  ├─ retry count tracked  ← 🔴 NOT EXPORTED
  └─ fallback activation tracked  ← 🔴 NOT EXPORTED
```

**3. Chaos → Performance**:
```
ChaosEventCascade
  ├─ CascadeImpact.latency_ms  ← 🔴 NOT CORRELATED
  └─ CascadeImpact.error_rate_percent  ← 🔴 NOT CORRELATED
  
With PerformanceMetric observations
  └─ Gap: No collection during chaos scenarios
```

**4. Performance → Routing Feedback**:
```
PerformanceMetric observations
  └─ 🔴 NEVER USED to update RouteEdge.latency_ms
  └─ 🔴 NEVER USED to trigger re-planning
  └─ 🔴 NEVER USED in RouteScorer decisions
```

**5. Performance → Governance**:
```
PerformanceMetric observations
  └─ 🔴 NEVER USED in governance policy enforcement
  └─ 🔴 NO "performance_violation" type
```

**6. Performance → Fastlane**:
```
PerformanceMetric observations
  └─ 🔴 NEVER USED to invalidate caches
  └─ 🔴 NEVER USED in TTL decisions
```

---

## 8. Distributed System Coordination Gaps

### Multi-Node Performance Aggregation
- **Current**: Each node maintains local in-memory store
- **Missing**: Cross-node metric propagation
- **Missing**: Global performance aggregation
- **Missing**: Per-edge latency measurements

### Cross-Partition Latency Tracking
- **Current**: RouteEdge.latency_ms is static estimate
- **Missing**: Actual measurement of inter-partition latency
- **Missing**: Correlation with network partition events
- **Missing**: Fallback latency comparison (plan A vs plan B)

### Distributed Fallback Coordination
- **Current**: Scheduler.enable_fallback = True
- **Current**: ExecutionStatus.FALLBACK recorded
- **Missing**: Fallback latency tracking
- **Missing**: Fallback propagation to other nodes
- **Missing**: Learning from fallback patterns

### Distributed Performance Propagation
- **Current**: Planning tracks duration_ms
- **Current**: Execution tracks latency_ms per node
- **Missing**: Export to PerformanceMetric
- **Missing**: Propagate across partitions
- **Missing**: Federate with other nodes

---

## 9. Store/State Management Gaps (Frontend)

### Missing Svelte Stores
```typescript
// Needed for performance metrics reactive state
export const performanceMetrics = writable<PerformanceDashboard>(...);
export const nodeMetrics = writable<NodePerformanceSummary[]>(...);
export const metrics = writable<PerformanceMetric[]>(...);

// Needed for live updates
export const performanceSubscriptions = writable<Set<string>>(...);
export const metricsRefreshInterval = writable<number>(5000);
```

### Missing Caching Strategies
- ❌ No cache for topology (refetched every time)
- ❌ No cache invalidation timing
- ❌ No stale-while-revalidate pattern
- ❌ No optimistic updates

### Missing WebSocket Integration
- ❌ No `/api/mesh/performance/live` subscription endpoint
- ❌ No automatic reconnection logic
- ❌ No debouncing/throttling of updates
- ❌ No offline fallback to polling

---

## 10. Key Findings & Architecture Insights

### Finding 1: Performance Infrastructure Exists but is Disconnected
- ✅ Models, endpoints, adapters all defined
- ✅ Schema supports subsystem breakdown (routing, schema, cert, fastlane, provenance)
- ❌ **But**: Nothing records metrics into the system
- ❌ **But**: Nothing reads metrics from scheduling/routing
- **Implication**: Foundation ready for CEIT-2.8.10 implementation

### Finding 2: Distributed Routing Tracks Cost but Not Observed Performance
- ✅ Edge costs weighted: latency 30%, reliability 30%, bandwidth 10%, trust 20%, capability 10%
- ✅ Routing decisions consider these inputs
- ✅ Scheduler measures actual execution latency
- ❌ **But**: ExecutionResult.latency_ms never propagated to RouteEdge
- ❌ **But**: No learning loop from observed to estimated latencies
- **Implication**: Need feedback mechanism from scheduler to planner

### Finding 3: Governance & Fastlane Don't Consider Performance
- ✅ Governance tracks decisions robustly
- ✅ Fastlane cache patterns defined
- ❌ **But**: No performance thresholds in governance
- ❌ **But**: No performance-driven cache invalidation
- **Implication**: Need performance triggers in governance, cache policies

### Finding 4: Chaos System Predicts Impacts but Doesn't Measure Actual Performance
- ✅ CascadeImpact models latency_ms and error_rate_percent
- ✅ Cascade validation propagates impacts across subsystems
- ❌ **But**: These are predictions, not measurements
- ❌ **But**: No correlation with actual PerformanceMetric observations
- **Implication**: Need to compare predicted vs actual cascade impacts

### Finding 5: Presence UI is Ready for Data but Sources are Missing
- ✅ Routes, adapters, interfaces all scaffolded
- ✅ TypeScript types comprehensive
- ✅ Endpoint contracts clear (/api/mesh/performance/*)
- ❌ **But**: No collectors feed data into endpoints
- ❌ **But**: No time-series, drill-down, or anomaly detection UI
- **Implication**: CEIT-2.8.10 needs both backend collection AND frontend visualization

---

## 11. Recommendations for CEIT-2.8.10 Implementation

### Phase 1: Hook Collection Points
1. Routing execution → record planning_duration_ms as PerformanceMetric
2. Scheduler execution → record latency_ms per node/subsystem
3. Chaos cascades → record actual cascade impacts vs predictions
4. Certificate validation → record validation_time per cert
5. Schema validation → record validation_time per schema check

### Phase 2: Implement Distributed Propagation
1. Create PerformanceMetricBroadcaster (like ChaosMetricsBroadcaster)
2. Aggregate metrics at coordinator node
3. Implement cross-partition metric shipping
4. Add performance metrics to telemetry pipeline

### Phase 3: Connect Feedback Loops
1. Performance observations → update RouteEdge estimates
2. Performance thresholds → governance policy enforcement
3. Performance degradation → trigger re-planning
4. Performance improvements → cache warm-up policies

### Phase 4: Enhance Frontend
1. Add Svelte stores for reactive performance state
2. Implement time-series charts (Recharts/Chart.js)
3. Add drill-down capability (topology → edges → metrics)
4. Implement WebSocket subscriptions for live updates
5. Add anomaly detection and alerting UI

---

## 12. Conclusion

The CEIT-2.8.10 codebase inspection reveals a **well-structured but incomplete performance monitoring system**:

| Component | Status | Readiness |
|-----------|--------|-----------|
| Performance models & schemas | ✅ Complete | Ready to use |
| Distributed routing infrastructure | ✅ Complete | Ready but needs perf feedback |
| Performance endpoints & adapters | ✅ Complete | Ready but unused |
| Chaos cascade tracking | ✅ Complete | Ready but not integrated |
| Presence UI routes & components | ✅ Complete | Ready for data |
| **Metric collection hooks** | ❌ **Missing** | **CRITICAL GAP** |
| **Distributed propagation** | ❌ **Missing** | **CRITICAL GAP** |
| **Performance → Routing feedback** | ❌ **Missing** | **CRITICAL GAP** |
| **Frontend time-series UI** | ❌ **Missing** | Nice-to-have |
| **Anomaly detection** | ❌ **Missing** | Nice-to-have |

**Next Steps**: CEIT-2.8.10 should focus on:
1. **Hook collection** in routing/scheduler/chaos subsystems
2. **Implement propagation** from node→coordinator→dashboard
3. **Build feedback loops** to influence routing decisions
4. **Enhance UI** with visualizations and interactivity
