# CIET-2.10.7 — Presence & Observability Surface
## Technical Blueprint

**Architect:** Zed  
**Date:** 2026-08-25  
**Version:** 1.0  
**Session Reference:** CIET-2.10.7-session-log.md

---

## 1. Presence & Observability Architecture Overview

### 1.1 Role in CIET-2.10.x Activation Sequence

CIET-2.10.7 extends CIET-2.10.6's distributed registry layer to the **observability domain**. While CIET-2.10.6 validated that registry **state** can be propagated and merged deterministically, CIET-2.10.7 validates that observability **metrics and telemetry** can be collected, aggregated, and reported with deterministic guarantees across 3+ nodes.

**Critical transition:**
- CIET-2.10.6: Distributed registry state → identical registry hash across nodes
- CIET-2.10.7: Distributed observability state (presence, heartbeats, health, telemetry) → identical observability hash across nodes

### 1.2 Distributed Presence Tracking

Presence layer tracks which nodes are online and responding:

```
Node A (Primary)
  └─ Presence Registry
     ├─ Node A: online (self-reported)
     ├─ Node B: online (heartbeat received)
     └─ Node C: online (heartbeat received)

RuntimePresenceHub
  ├─ Node A online? YES (heartbeat)
  ├─ Node B online? YES (heartbeat)
  └─ Node C online? YES (heartbeat)

Presence Snapshot (canonical JSON)
  {
    "nodes_online": ["A", "B", "C"],
    "nodes_offline": [],
    "presence_hash": "sha256:..."
  }
```

**Determinism Rules:**
- Node list sorted alphabetically
- No timestamp-dependent presence changes
- Presence determined by heartbeat arrival (sequence-based, not time-based)
- Snapshot regenerated at fixed logical time points (not wall-clock)

### 1.3 Heartbeat Emission and Aggregation

Each node emits heartbeats at deterministic intervals:

```
Node A: Heartbeat 1
  {
    "node_id": "A",
    "sequence": 1,
    "status": "alive",
    "hash": "sha256:abc123..."
  }

Node B: Heartbeat 1
  {
    "node_id": "B",
    "sequence": 1,
    "status": "alive",
    "hash": "sha256:def456..."
  }

Primary Aggregates Heartbeats (sorted by node_id)
  [
    {"node_id": "A", "sequence": 1, ...},
    {"node_id": "B", "sequence": 1, ...},
    {"node_id": "C", "sequence": 1, ...}
  ]

Aggregated Heartbeat Hash: sha256:xyz789...
```

**Determinism Rules:**
- Heartbeat sequence numbers (0, 1, 2, ...) instead of timestamps
- Heartbeats aggregated in sorted node_id order
- No wall-clock timestamps in heartbeat content
- Aggregation order deterministic regardless of arrival order

### 1.4 Distributed Health Aggregation

Each node computes health state; primary aggregates:

```
Node A Health: 100 (all systems operational)
Node B Health: 100 (all systems operational)
Node C Health: 100 (all systems operational)

Aggregation Rules:
  - Each node's health is authoritative
  - Consensus health = MIN(all health scores)
  - Health scores are integers (0-100, no floating-point)

Aggregated Health: 100 (consensus)
Aggregated Health Hash: sha256:ghi789...
```

**Determinism Rules:**
- Integer-based health scoring (no floating-point)
- Consensus computed deterministically (MIN, MAX, or AVERAGE with explicit rules)
- Health aggregation order deterministic (sorted by node_id)
- No time-dependent health decay

### 1.5 Distributed Execution Telemetry

Telemetry collected deterministically across all nodes:

```
Node A Telemetry:
  {
    "execution_count": 100,
    "success_count": 98,
    "error_count": 2,
    "latency_samples": [10, 15, 20, 25, 30, ...],
    "latency_mean_ms": 45,
    "latency_p50_ms": 40,
    "latency_p99_ms": 120
  }

Primary Aggregates Telemetry from All Nodes
  - Execution count: SUM(all nodes)
  - Success count: SUM(all nodes)
  - Error count: SUM(all nodes)
  - Latency samples: CONCAT(all nodes, sorted)
  - Latency statistics: computed from aggregated samples

Aggregated Telemetry Hash: sha256:jkl012...
```

**Determinism Rules:**
- Telemetry arrays sorted before aggregation
- Statistics computed deterministically (mean, percentile with explicit rounding)
- No per-event timestamps
- Telemetry samples are immutable (no updates)

### 1.6 Observability Snapshot Generation

Observability state captured in canonical snapshots:

```json
{
  "snapshot_id": "obs-snap-A-001",
  "logical_timestamp": 1,
  "observability_version": "1.0.0",
  
  "presence": {
    "nodes_online": ["A", "B", "C"],
    "nodes_offline": [],
    "presence_hash": "sha256:abc123..."
  },
  
  "heartbeats": {
    "heartbeat_count": 3,
    "aggregated_heartbeats": [...],
    "heartbeat_aggregation_hash": "sha256:def456..."
  },
  
  "health": {
    "node_health_scores": {"A": 100, "B": 100, "C": 100},
    "consensus_health": 100,
    "health_aggregation_hash": "sha256:ghi789..."
  },
  
  "telemetry": {
    "execution_count": 100,
    "aggregated_telemetry": {...},
    "telemetry_aggregation_hash": "sha256:jkl012..."
  },
  
  "snapshot_hash": "sha256:xyz789..."
}
```

**Determinism Rules:**
- Snapshot ID includes logical timestamp (not wall-clock)
- All nested hashes included and verified
- Snapshot ordering: presence → heartbeats → health → telemetry (alphabetical by component)
- Snapshot hash computed over deterministic JSON (sorted keys, NFC unicode)

### 1.7 Observability Propagation Pattern

Observability snapshots propagate like registry snapshots (CIET-2.10.6 pattern):

```
Step 1: Primary generates observability snapshot
  └─ Snapshot ID: obs-snap-A-001
  └─ Snapshot Hash: sha256:xyz789...

Step 2: Transmit snapshot to secondary nodes
  └─ A → B (HTTP POST /observability/apply)
  └─ A → C (HTTP POST /observability/apply)

Step 3: Apply snapshot on secondary nodes
  └─ Node B applies snapshot
  └─ Node B computes observability hash
  └─ Node B hash matches A hash

  └─ Node C applies snapshot
  └─ Node C computes observability hash
  └─ Node C hash matches A hash
```

**Determinism Rules:**
- Sequential propagation (A→B, then A→C; no concurrency)
- Propagation uses canonical JSON serialization
- Applied observability hash computed identically on all nodes
- No ordering variance in propagation

### 1.8 Observability Merge Semantics

When secondary nodes receive observability updates:

```
Node B Before Merge:
  {
    "presence": ["A"],
    "health": {"A": 100},
    "telemetry": {...}
  }

Snapshot from Primary A:
  {
    "presence": ["A", "B", "C"],
    "health": {"A": 100, "B": 100, "C": 100},
    "telemetry": {aggregated}
  }

Node B Merge Operation:
  1. Detect conflicts (presence mismatch, health mismatch)
  2. Apply deterministic resolution (snapshot is authoritative)
  3. Merge presence: ["A"] + ["A", "B", "C"] → ["A", "B", "C"]
  4. Merge health: {"A": 100} + {"A": 100, "B": 100, "C": 100} → {"A": 100, "B": 100, "C": 100}
  5. Merge telemetry: aggregate + aggregate → merged aggregate
  6. Compute merged observability hash

Node B After Merge:
  {
    "presence": ["A", "B", "C"],
    "health": {"A": 100, "B": 100, "C": 100},
    "telemetry": {...},
    "merged_hash": "sha256:xyz789..." (matches A and C)
  }
```

**Determinism Rules:**
- Snapshot version is authoritative (primary has most up-to-date data)
- Merge order deterministic (presence → health → telemetry)
- Conflict resolution explicit (no implicit behavior)
- Merged hash identical across all secondary nodes

### 1.9 Real Multi-Process Orchestration

Observability validation uses real distributed behavior:

```
Real Process Tree:
├─ Node A Process (port 8001)
│  ├─ Heartbeat emitter thread
│  ├─ Health calculator thread
│  ├─ Telemetry collector thread
│  └─ Observability snapshot generator
│
├─ Node B Process (port 8002)
│  ├─ Heartbeat emitter thread
│  ├─ Health calculator thread
│  ├─ Telemetry collector thread
│  └─ Observability merger
│
└─ Node C Process (port 8003)
   ├─ Heartbeat emitter thread
   ├─ Health calculator thread
   ├─ Telemetry collector thread
   └─ Observability merger
```

All threads run in real processes with real IPC and HTTP communication.

---

## 2. Deterministic Heartbeat Emission

### 2.1 Heartbeat Format

Each node emits heartbeats in deterministic format:

```python
def emit_heartbeat(node_id: str, sequence: int) -> dict:
    """Emit deterministic heartbeat."""
    heartbeat = {
        "node_id": node_id,
        "sequence": sequence,
        "status": "alive",
        "health_score": 100,
        "hash": sha256_deterministic({
            "node_id": node_id,
            "sequence": sequence,
            "status": "alive"
        })
    }
    return heartbeat
```

**Determinism Rules:**
- Sequence number used instead of timestamp
- Heartbeat format consistent across all nodes
- Hash computed over normalized content (no timestamps)
- Status field deterministic (always "alive" for live node)

### 2.2 Heartbeat Emission Timing

Heartbeats emitted at logical time intervals:

```python
def run_heartbeat_emitter(node_id: str):
    """Emit heartbeats at deterministic intervals."""
    sequence = 0
    while node_running:
        heartbeat = emit_heartbeat(node_id, sequence)
        broadcast_heartbeat(heartbeat)
        sequence += 1
        # Wait for deterministic interval (not wall-clock dependent)
        # In test: immediate; in production: configurable interval
        sleep(HEARTBEAT_INTERVAL)
```

**Determinism Rules:**
- Heartbeats emitted at fixed sequence numbers (0, 1, 2, ...)
- No wall-clock timing (use logical time or test-controlled timing)
- Sequence number increments deterministically
- All nodes emit same sequence pattern

### 2.3 Heartbeat Metadata Normalization

Heartbeat metadata normalized before hashing:

```python
def normalize_heartbeat(heartbeat: dict) -> dict:
    """Normalize heartbeat for deterministic hashing."""
    normalized = {
        "node_id": heartbeat["node_id"],
        "sequence": heartbeat["sequence"],
        "status": heartbeat["status"],
        "health_score": int(heartbeat["health_score"])
    }
    return normalized
```

**Normalization Rules:**
- Sort fields alphabetically
- Convert health_score to integer
- No timestamp or other time-dependent fields
- Consistent field naming across all nodes

### 2.4 Drift Detection Rules for Heartbeat Emission

Drift detected if:
- Heartbeat format differs across nodes
- Sequence numbers non-deterministic
- Heartbeat hash differs for identical sequence
- Health score non-deterministic
- Status field differs

**Validation:** Compare heartbeat hashes for same sequence across all nodes.

---

## 3. Deterministic Heartbeat Aggregation

### 3.1 Aggregation Algorithm

Primary node aggregates heartbeats from all nodes:

```python
def aggregate_heartbeats(heartbeat_map: Dict[str, dict]) -> dict:
    """Aggregate heartbeats deterministically."""
    
    # Sort heartbeats by node_id
    sorted_heartbeats = [
        heartbeat_map[node_id]
        for node_id in sorted(heartbeat_map.keys())
    ]
    
    # Create aggregated structure
    aggregated = {
        "heartbeat_count": len(sorted_heartbeats),
        "heartbeats": sorted_heartbeats,
        "aggregation_hash": sha256_deterministic({
            "heartbeat_count": len(sorted_heartbeats),
            "heartbeats": sorted_heartbeats
        })
    }
    
    return aggregated
```

**Determinism Rules:**
- Heartbeats sorted by node_id (alphabetical)
- Aggregation order deterministic regardless of arrival order
- Aggregation hash computed over sorted list
- No timestamp-dependent aggregation order

### 3.2 Deterministic Aggregation Ordering

Heartbeats always aggregated in same order:

```
Order: A, B, C (sorted alphabetically)

Run 1 (arrivals: A, B, C):
  Aggregated: [A, B, C]

Run 2 (arrivals: C, B, A):
  Aggregated: [A, B, C] (sorted, not arrival order)

Run 3 (arrivals: B, A, C):
  Aggregated: [A, B, C] (sorted, not arrival order)

All aggregations identical despite different arrival orders.
```

### 3.3 Deterministic Aggregation Metadata Normalization

Aggregation metadata normalized:

```python
def normalize_aggregation(agg: dict) -> dict:
    """Normalize aggregation metadata."""
    return {
        "heartbeat_count": len(agg["heartbeats"]),
        "heartbeats": agg["heartbeats"],
        "aggregation_hash": agg["aggregation_hash"]
    }
```

### 3.4 Drift Detection Rules for Aggregation

Drift detected if:
- Aggregation order differs
- Aggregation hash differs for same heartbeats
- Heartbeat count differs
- Aggregated heartbeat content differs

**Validation:** Compare aggregation hashes across runs for identical input.

---

## 4. Deterministic Distributed Health Aggregation

### 4.1 Health Computation Algorithm

Each node computes health deterministically:

```python
def compute_health(node_id: str, registry_loaded: bool, 
                  heartbeats_received: int, errors: int) -> int:
    """Compute node health score (0-100)."""
    
    health = 100
    
    # Registry not loaded → health drops
    if not registry_loaded:
        health = 50
    
    # No heartbeats received → health drops
    if heartbeats_received == 0:
        health = 30
    
    # Errors occurred → health degrades proportionally
    if errors > 0:
        error_penalty = min(errors * 5, 50)  # Max 50 point penalty
        health = max(0, health - error_penalty)
    
    return health
```

**Determinism Rules:**
- Health computed from deterministic inputs (registry state, heartbeat count, error count)
- Integer-based scoring (no floating-point)
- Consistent scoring rules across all nodes
- No time-dependent health decay

### 4.2 Health Aggregation Algorithm

Primary aggregates health from all nodes:

```python
def aggregate_health(health_map: Dict[str, int]) -> dict:
    """Aggregate health deterministically."""
    
    # Sort by node_id
    sorted_nodes = sorted(health_map.keys())
    node_health_scores = {node_id: health_map[node_id] for node_id in sorted_nodes}
    
    # Consensus health = minimum (one unhealthy node → system unhealthy)
    consensus_health = min(health_map.values()) if health_map else 0
    
    # Consensus status
    if consensus_health >= 80:
        consensus_status = "healthy"
    elif consensus_health >= 50:
        consensus_status = "degraded"
    else:
        consensus_status = "unhealthy"
    
    aggregated = {
        "node_health_scores": node_health_scores,
        "consensus_health": consensus_health,
        "consensus_status": consensus_status,
        "aggregation_hash": sha256_deterministic({
            "node_health_scores": node_health_scores,
            "consensus_health": consensus_health,
            "consensus_status": consensus_status
        })
    }
    
    return aggregated
```

**Determinism Rules:**
- Health aggregation order deterministic (sorted by node_id)
- Consensus computed deterministically (MIN)
- Status mapping deterministic (thresholds)
- No time-dependent aggregation

### 4.3 Health Aggregation Ordering

Health always aggregated in same order:

```
Aggregation Order: A, B, C (sorted alphabetically)

Node Health Scores (all runs):
  A: 100
  B: 100
  C: 100

Consensus Health: MIN(100, 100, 100) = 100
Consensus Status: "healthy"

All aggregations identical across runs.
```

### 4.4 Drift Detection Rules for Health Aggregation

Drift detected if:
- Health scores differ for same inputs
- Consensus health differs
- Consensus status differs
- Aggregation hash differs

**Validation:** Compare health aggregation hashes across runs.

---

## 5. Deterministic Distributed Execution Telemetry

### 5.1 Telemetry Collection Algorithm

Nodes collect execution metrics deterministically:

```python
def collect_telemetry(execution_results: List[dict]) -> dict:
    """Collect execution telemetry deterministically."""
    
    execution_count = len(execution_results)
    success_count = sum(1 for r in execution_results if r.get("success"))
    error_count = execution_count - success_count
    
    # Collect latency samples (in milliseconds)
    latency_samples = sorted([
        r.get("latency_ms", 0)
        for r in execution_results
        if "latency_ms" in r
    ])
    
    # Compute statistics
    if latency_samples:
        latency_mean_ms = sum(latency_samples) // len(latency_samples)
        latency_p50_ms = latency_samples[len(latency_samples) // 2]
        latency_p99_ms = latency_samples[int(len(latency_samples) * 0.99)]
    else:
        latency_mean_ms = 0
        latency_p50_ms = 0
        latency_p99_ms = 0
    
    telemetry = {
        "execution_count": execution_count,
        "success_count": success_count,
        "error_count": error_count,
        "success_rate": (success_count * 100) // execution_count if execution_count > 0 else 0,
        "latency_samples": latency_samples,
        "latency_mean_ms": latency_mean_ms,
        "latency_p50_ms": latency_p50_ms,
        "latency_p99_ms": latency_p99_ms
    }
    
    return telemetry
```

**Determinism Rules:**
- Latency samples sorted before statistics computation
- Statistics computed with integer arithmetic (no floating-point)
- Same collection logic on all nodes
- No per-event timestamps

### 5.2 Telemetry Aggregation Algorithm

Primary aggregates telemetry from all nodes:

```python
def aggregate_telemetry(telemetry_map: Dict[str, dict]) -> dict:
    """Aggregate telemetry deterministically."""
    
    # Sum execution counts
    total_execution_count = sum(t["execution_count"] for t in telemetry_map.values())
    total_success_count = sum(t["success_count"] for t in telemetry_map.values())
    total_error_count = sum(t["error_count"] for t in telemetry_map.values())
    
    # Aggregate latency samples (sort all samples)
    all_latency_samples = sorted([
        sample
        for telemetry in telemetry_map.values()
        for sample in telemetry.get("latency_samples", [])
    ])
    
    # Compute aggregated statistics
    if all_latency_samples:
        latency_mean_ms = sum(all_latency_samples) // len(all_latency_samples)
        latency_p50_ms = all_latency_samples[len(all_latency_samples) // 2]
        latency_p99_ms = all_latency_samples[int(len(all_latency_samples) * 0.99)]
    else:
        latency_mean_ms = 0
        latency_p50_ms = 0
        latency_p99_ms = 0
    
    aggregated = {
        "execution_count": total_execution_count,
        "success_count": total_success_count,
        "error_count": total_error_count,
        "success_rate": (total_success_count * 100) // total_execution_count if total_execution_count > 0 else 0,
        "latency_mean_ms": latency_mean_ms,
        "latency_p50_ms": latency_p50_ms,
        "latency_p99_ms": latency_p99_ms,
        "aggregation_hash": sha256_deterministic({
            "execution_count": total_execution_count,
            "success_count": total_success_count,
            "error_count": total_error_count,
            "success_rate": (total_success_count * 100) // total_execution_count if total_execution_count > 0 else 0,
            "latency_mean_ms": latency_mean_ms,
            "latency_p50_ms": latency_p50_ms,
            "latency_p99_ms": latency_p99_ms
        })
    }
    
    return aggregated
```

**Determinism Rules:**
- Latency samples sorted before aggregation
- Statistics computed with integer arithmetic
- Same aggregation logic on all nodes
- No time-dependent aggregation

### 5.3 Drift Detection Rules for Telemetry

Drift detected if:
- Execution counts differ
- Success/error rates differ
- Latency statistics differ
- Aggregation hash differs

**Validation:** Compare telemetry aggregation hashes for identical input data.

---

## 6. Deterministic Observability Snapshot Generation

### 6.1 Snapshot Generation Algorithm

All nodes generate observability snapshots deterministically:

```python
def generate_observability_snapshot(
    node_id: str,
    logical_timestamp: int,
    presence: dict,
    heartbeats: dict,
    health: dict,
    telemetry: dict
) -> dict:
    """Generate deterministic observability snapshot."""
    
    snapshot = {
        "snapshot_id": f"obs-snap-{node_id}-{logical_timestamp:04d}",
        "logical_timestamp": logical_timestamp,
        "observability_version": "1.0.0",
        
        "presence": {
            "nodes_online": sorted(presence.get("nodes_online", [])),
            "nodes_offline": sorted(presence.get("nodes_offline", [])),
            "presence_hash": presence.get("presence_hash", "")
        },
        
        "heartbeats": {
            "heartbeat_count": heartbeats.get("heartbeat_count", 0),
            "heartbeats": heartbeats.get("heartbeats", []),
            "heartbeat_aggregation_hash": heartbeats.get("aggregation_hash", "")
        },
        
        "health": {
            "node_health_scores": health.get("node_health_scores", {}),
            "consensus_health": health.get("consensus_health", 0),
            "consensus_status": health.get("consensus_status", "unknown"),
            "health_aggregation_hash": health.get("aggregation_hash", "")
        },
        
        "telemetry": {
            "execution_count": telemetry.get("execution_count", 0),
            "success_count": telemetry.get("success_count", 0),
            "error_count": telemetry.get("error_count", 0),
            "success_rate": telemetry.get("success_rate", 0),
            "latency_mean_ms": telemetry.get("latency_mean_ms", 0),
            "latency_p50_ms": telemetry.get("latency_p50_ms", 0),
            "latency_p99_ms": telemetry.get("latency_p99_ms", 0),
            "telemetry_aggregation_hash": telemetry.get("aggregation_hash", "")
        }
    }
    
    # Compute snapshot hash
    snapshot_hash = sha256_deterministic(snapshot)
    snapshot["snapshot_hash"] = snapshot_hash
    
    return snapshot
```

**Determinism Rules:**
- Snapshot ID includes logical timestamp (not wall-clock)
- All nested hashes preserved in snapshot
- Presence and health scores sorted alphabetically
- Snapshot hash computed over deterministic JSON

### 6.2 Snapshot Ordering

Snapshot fields ordered deterministically:

```
Snapshot Field Order:
1. snapshot_id (consistent ID)
2. logical_timestamp (sequence number, not time)
3. observability_version (version string)
4. presence (node discovery)
5. heartbeats (liveness signals)
6. health (node health)
7. telemetry (execution metrics)
8. snapshot_hash (computed hash)
```

**Determinism Rules:**
- Fields sorted alphabetically within each section
- Logical timestamp used (not wall-clock)
- All content deterministic (no runtime variance)

### 6.3 Snapshot Metadata Normalization

Snapshot metadata normalized before hashing:

```python
def normalize_observability_snapshot(snapshot: dict) -> dict:
    """Normalize snapshot for comparison."""
    normalized = {
        "snapshot_id": snapshot["snapshot_id"],
        "logical_timestamp": snapshot["logical_timestamp"],
        "observability_version": snapshot["observability_version"],
        "presence": {
            "nodes_online": sorted(snapshot["presence"]["nodes_online"]),
            "nodes_offline": sorted(snapshot["presence"]["nodes_offline"])
        },
        "health": {
            "node_health_scores": snapshot["health"]["node_health_scores"],
            "consensus_health": snapshot["health"]["consensus_health"],
            "consensus_status": snapshot["health"]["consensus_status"]
        },
        "telemetry": {
            "execution_count": snapshot["telemetry"]["execution_count"],
            "success_count": snapshot["telemetry"]["success_count"],
            "latency_mean_ms": snapshot["telemetry"]["latency_mean_ms"]
        }
    }
    return normalized
```

### 6.4 Drift Detection Rules for Snapshot Generation

Drift detected if:
- Snapshot format differs
- Snapshot hash differs for identical content
- Logical timestamp non-deterministic
- Component hashes differ

**Validation:** Compare snapshot hashes across independent generations.

---

## 7. Deterministic Observability Propagation

### 7.1 Propagation Algorithm

Snapshots propagate like registry snapshots (CIET-2.10.6 pattern):

```python
def propagate_observability_snapshot(
    source_node: str,
    target_node: str,
    snapshot: dict
) -> dict:
    """Propagate observability snapshot from source to target."""
    
    # Serialize snapshot to canonical JSON
    snapshot_json = json.dumps(
        snapshot,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False
    )
    
    # Normalize unicode
    snapshot_json_normalized = unicodedata.normalize("NFC", snapshot_json)
    
    # Transmit via HTTP POST
    response = requests.post(
        f"http://localhost:{target_port}/observability/apply",
        data=snapshot_json_normalized,
        headers={"Content-Type": "application/json"},
        timeout=10
    )
    
    # Parse response
    result = response.json()
    
    return {
        "source_node": source_node,
        "target_node": target_node,
        "snapshot_id": snapshot["snapshot_id"],
        "snapshot_hash": snapshot["snapshot_hash"],
        "propagation_status": "success",
        "applied_observability_hash": result.get("observability_hash")
    }
```

**Determinism Rules:**
- Propagation uses canonical JSON (sorted keys, NFC unicode)
- Sequential propagation (A→B, then A→C)
- Applied observability hash computed identically on target
- No concurrency in propagation

### 7.2 Deterministic Propagation Ordering

Propagation always sequential:

```
Propagation Order: A → B, then A → C (no concurrency)

Run 1: A→B (success), A→C (success)
  B hash after apply: matches A
  C hash after apply: matches A

Run 2: A→B (success), A→C (success)
  B hash after apply: matches A (identical to Run 1)
  C hash after apply: matches A (identical to Run 1)

All propagations deterministic.
```

### 7.3 Drift Detection Rules for Propagation

Drift detected if:
- Propagation response differs
- Applied observability hash differs on target
- Propagation status inconsistent
- Request/response serialization varies

**Validation:** Compare propagation logs and applied hashes across runs.

---

## 8. Deterministic Observability Merge Semantics

### 8.1 Merge Algorithm

Nodes merge observability state deterministically:

```python
def merge_observability_snapshot(
    local_observability: dict,
    snapshot: dict
) -> dict:
    """Merge snapshot with local observability deterministically."""
    
    # Detect conflicts
    conflicts = []
    
    # Presence merge: snapshot presence is authoritative
    merged_presence = snapshot.get("presence", {})
    if merged_presence != local_observability.get("presence", {}):
        conflicts.append({
            "component": "presence",
            "type": "state_mismatch",
            "resolution": "snapshot_applied"
        })
    
    # Health merge: snapshot health is authoritative (more up-to-date)
    merged_health = snapshot.get("health", {})
    if merged_health.get("consensus_health") != local_observability.get("health", {}).get("consensus_health"):
        conflicts.append({
            "component": "health",
            "type": "score_mismatch",
            "local_score": local_observability.get("health", {}).get("consensus_health"),
            "snapshot_score": merged_health.get("consensus_health"),
            "resolution": "snapshot_applied"
        })
    
    # Telemetry merge: aggregate both (accumulate metrics)
    local_telemetry = local_observability.get("telemetry", {})
    snapshot_telemetry = snapshot.get("telemetry", {})
    
    merged_telemetry = {
        "execution_count": local_telemetry.get("execution_count", 0) + snapshot_telemetry.get("execution_count", 0),
        "success_count": local_telemetry.get("success_count", 0) + snapshot_telemetry.get("success_count", 0),
        "error_count": local_telemetry.get("error_count", 0) + snapshot_telemetry.get("error_count", 0),
        # Recompute statistics
        "latency_mean_ms": (local_telemetry.get("latency_mean_ms", 0) + snapshot_telemetry.get("latency_mean_ms", 0)) // 2
    }
    
    # Construct merged observability
    merged = {
        "presence": merged_presence,
        "heartbeats": snapshot.get("heartbeats", {}),
        "health": merged_health,
        "telemetry": merged_telemetry,
        "conflicts": conflicts,
        "merge_status": "complete"
    }
    
    # Compute merged hash
    merged["merged_hash"] = sha256_deterministic({
        "presence": merged["presence"],
        "health": merged["health"],
        "telemetry": merged["telemetry"]
    })
    
    return merged
```

**Determinism Rules:**
- Snapshot state is authoritative
- Conflict resolution deterministic (snapshot wins)
- Telemetry aggregated deterministically
- Merged hash computed identically on all nodes

### 8.2 Conflict Resolution Determinism

Conflicts resolved with deterministic rules:

```
Conflict Resolution Rules:
1. Presence mismatch → Use snapshot presence (primary has latest node list)
2. Health mismatch → Use snapshot health score (primary is authoritative)
3. Telemetry mismatch → Aggregate both (accumulate execution metrics)
4. No timestamp-based resolution (deterministic rules only)
```

### 8.3 Drift Detection Rules for Merge

Drift detected if:
- Merge produces different results on different nodes
- Conflict detection differs
- Resolved hash differs
- Merge order changes

**Validation:** Compare merged observability hashes on all secondary nodes.

---

## 9. Real Multi-Process Execution Requirements

### 9.1 Why Mocks/Stubs/Simulations Are Forbidden

CIET-2.10.7 must execute with **real processes** collecting **real metrics**, because:

**Reason 1: Determinism Validation Requires Real Behavior**
- Mock metrics cannot reproduce real distribution patterns
- Simulated aggregation cannot capture real sorting/ordering issues
- Mocked propagation cannot reproduce real network behavior
- If we validate determinism against simulations, we're not validating the real system

**Reason 2: Observability Requires Real Collection**
- Real heartbeats have variable inter-arrival times
- Real health scores depend on real system state
- Real telemetry depends on real execution
- Mocks hide this complexity and reduce confidence

**Reason 3: Aggregation Rules Need Real Validation**
- Real aggregation must handle out-of-order arrivals
- Real sorting must be verifiable
- Real hash computation must be platform-independent
- Mocks cannot surface aggregation issues

### 9.2 Real HTTP Call Requirements

All observability propagation via actual HTTP:

```python
def propagate_via_real_http(
    snapshot_json: str,
    target_port: int
) -> dict:
    """Make REAL HTTP call to target node."""
    
    # No mocking, no stubbing
    response = requests.post(
        f"http://localhost:{target_port}/observability/apply",
        data=snapshot_json,
        headers={"Content-Type": "application/json"},
        timeout=10
    )
    
    # Validate response
    response.raise_for_status()
    
    # Return real response
    return response.json()
```

**Requirements:**
- HTTP calls to real Sutarti processes
- Timeouts enforced
- Response status codes checked
- Real JSON parsing

### 9.3 Real Process Orchestration

All process management via `subprocess.Popen`:

```python
def spawn_real_node_process(
    node_id: str,
    port: int
) -> subprocess.Popen:
    """Spawn REAL node process."""
    
    process = subprocess.Popen(
        [
            sys.executable,
            "-m", "sutari.launcher",
            "--port", str(port),
            "--node-id", node_id
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        preexec_fn=os.setsid
    )
    
    # Wait for real startup
    _wait_for_health(port, timeout=10)
    
    return process
```

**Requirements:**
- Real processes (not in-memory)
- Real subprocess.Popen
- Real PID tracking
- Real signal handling

---

## 10. Expected Artefacts

CIET-2.10.7 MUST produce three artefact files:

### 10.1 presence-observability-surface-report.md

**Purpose:** Executive summary of presence & observability validation

**Content:**
- Session ID and date
- Node configuration (A, B, C metadata)
- Determinism results (presence, heartbeats, health, telemetry, snapshots)
- Test run patterns (presence detection, heartbeat aggregation, health aggregation, telemetry aggregation, snapshot propagation, merge)
- Statistics (nodes, heartbeats, health samples, telemetry events)
- Acceptance criteria verification
- Artefact generation summary
- Conclusion (status, drift, acceptance)

### 10.2 presence-observability-manifest.md

**Purpose:** Technical manifest of observability state across all nodes

**Content:**
- Presence snapshots (nodes online/offline)
- Heartbeat aggregations (per-node and aggregated)
- Health states (individual and consensus)
- Telemetry (execution counts, success rates, latency statistics)
- Hash verification matrix (presence, heartbeat, health, telemetry, snapshot)
- Propagation summary (A→B, A→C)
- Run-by-run consistency verification

### 10.3 presence-observability-drift-report.md

**Purpose:** Drift detection analysis across 3 runs

**Content:**
- Overall drift status (ZERO_DRIFT or DRIFT_DETECTED)
- Component-level drift analysis (presence, heartbeats, health, telemetry, snapshots)
- Run-by-run hash comparison
- Cross-run determinism verification
- Drift detection summary
- Validation methodology
- Conclusion

---

## 11. Edge Cases

### 11.1 Heartbeat Drift

**Scenario:** Heartbeat sequences differ across nodes (e.g., node A at seq 10, node B at seq 5).

**Root Cause:** Heartbeat emission timing variance.

**Test:** Emit heartbeats at same logical time on all nodes; verify sequences match.

**Expected:** Sequences identical on all nodes.

### 11.2 Heartbeat Aggregation Drift

**Scenario:** Heartbeats aggregated in different order on different runs.

**Root Cause:** No sorting of heartbeats before aggregation.

**Test:** Deliver heartbeats in different arrival orders; aggregate on each run.

**Expected:** Aggregation order identical (sorted by node_id).

### 11.3 Distributed Health Drift

**Scenario:** Health scores computed differently on different nodes.

**Root Cause:** Floating-point rounding, different aggregation logic.

**Test:** Compute health on all nodes independently; compare results.

**Expected:** Health scores identical on all nodes.

### 11.4 Telemetry Drift

**Scenario:** Telemetry statistics (mean, percentile) differ across nodes.

**Root Cause:** Different rounding, different sorting of samples.

**Test:** Aggregate identical telemetry data on all nodes.

**Expected:** Statistics identical on all nodes.

### 11.5 Snapshot Drift

**Scenario:** Snapshots generated at different times produce different hashes.

**Root Cause:** Timestamps included in snapshot hash.

**Test:** Generate snapshots at different wall-clock times; compare hashes.

**Expected:** Hashes identical (timestamps not included in hash).

### 11.6 Propagation Drift

**Scenario:** Snapshot applied differently on different secondary nodes.

**Root Cause:** Deserialization variance, merge logic inconsistency.

**Test:** Propagate same snapshot to B and C; compare applied hashes.

**Expected:** Applied hashes identical on B and C.

### 11.7 Merge Drift

**Scenario:** Same snapshot merged differently on different nodes.

**Root Cause:** Merge logic variance, conflict resolution inconsistency.

**Test:** Merge identical snapshot on B and C; compare results.

**Expected:** Merged observability identical on B and C.

### 11.8 Canonical Hash Drift

**Scenario:** Observability hash computed differently on different nodes.

**Root Cause:** Serialization variance, numeric precision.

**Test:** Hash identical observability independently on all nodes.

**Expected:** Hashes identical despite independent computation.

### 11.9 Multi-Process Startup Drift

**Scenario:** Process startup order varies across runs.

**Root Cause:** No sequential gating, concurrent startup.

**Test:** Run startup 3 times; capture startup logs.

**Expected:** Startup order identical (A→B→C every run).

---

## 12. Risk Analysis

### 12.1 Technical Risks

**Risk 1: Heartbeat Timing Instability**
- **Severity:** HIGH
- **Mitigation:** Use sequence numbers instead of timestamps; verify sequences match
- **Validation:** Heartbeat sequence identical on all nodes

**Risk 2: Health Score Variance**
- **Severity:** HIGH
- **Mitigation:** Integer-based scoring; deterministic aggregation
- **Validation:** Health scores match on all nodes

**Risk 3: Telemetry Collection Variance**
- **Severity:** HIGH
- **Mitigation:** Deterministic collection rules; sort samples before statistics
- **Validation:** Statistics identical on all nodes

**Risk 4: Snapshot Generation Timing**
- **Severity:** MEDIUM
- **Mitigation:** Use logical timestamps; exclude wall-clock time
- **Validation:** Snapshot hash identical despite different generation times

### 12.2 Determinism Risks

**Risk 5: Floating-Point Precision**
- **Severity:** MEDIUM
- **Mitigation:** Integer-based arithmetic; deterministic rounding
- **Validation:** Results identical across platforms

**Risk 6: Dictionary Iteration Variance**
- **Severity:** MEDIUM
- **Mitigation:** Explicit sorting; canonical JSON
- **Validation:** Hashes match across runs

**Risk 7: Unicode Normalization**
- **Severity:** MEDIUM
- **Mitigation:** NFC normalization on all strings
- **Validation:** Hashes match across runs

### 12.3 Distributed System Risks

**Risk 8: Network Partition**
- **Severity:** MEDIUM
- **Mitigation:** Timeout/retry; verify propagation
- **Validation:** All nodes receive snapshot or propagation fails

**Risk 9: Node Startup Race**
- **Severity:** HIGH
- **Mitigation:** Sequential startup gate
- **Validation:** Startup order verified

**Risk 10: Concurrent Aggregation**
- **Severity:** HIGH
- **Mitigation:** Sequential aggregation; deterministic order
- **Validation:** Aggregation results match

---

## 13. Architectural Commentary

### 13.1 Strengths

**Strength 1: Sequence-Based Timing**
- Heartbeats use sequence numbers, eliminating timestamp variance
- Logical timing ensures determinism across runs
- Sequence-based model proven in distributed systems

**Strength 2: Integer-Based Health Scoring**
- No floating-point precision issues
- Deterministic aggregation (MIN, MAX, AVG)
- Platform-independent

**Strength 3: Immutable Snapshot Pattern**
- Observability snapshots follow registry pattern (CIET-2.10.6)
- Proven snapshot propagation and merge semantics
- Reusable pattern simplifies implementation

**Strength 4: Deterministic Aggregation**
- Sorting ensures consistent ordering
- Canonical JSON ensures reproducibility
- Hash validation proves consistency

### 13.2 Fragile Aspects

**Fragility 1: Health Score Simplification**
- Integer scoring (0-100) loses precision
- Binary health model (healthy/degraded/unhealthy) may be too coarse
- Cannot represent fine-grained health variations

**Fragility 2: No Per-Event Timestamps**
- Observability events lack temporal resolution
- Cannot determine exact event ordering
- Limits debugging and post-mortem analysis

**Fragility 3: Synchronous Aggregation**
- All nodes must aggregate at same logical time
- No asynchronous metric collection
- Tight coupling to primary node

**Fragility 4: Snapshot-Only Observability**
- No real-time streaming (only snapshots)
- Snapshot latency may miss fast events
- Not suitable for high-frequency monitoring

### 13.3 Improvements for Future Tranches

**Improvement 1: Event-Based Timestamps (Logical)**
- Assign logical timestamps to events (sequence numbers)
- Enable causal ordering without wall-clock dependency
- Target: CIET-2.10.8 or later

**Improvement 2: Asynchronous Aggregation**
- Allow aggregation to happen independently
- Implement convergent semantics (eventual consistency)
- Target: CIET-3.0+

**Improvement 3: Real-Time Observability Streaming**
- Replace snapshot-based model with streaming
- Implement deterministic buffering and aggregation
- Target: CIET-3.0+

**Improvement 4: Multi-Dimensional Health Scoring**
- Replace binary health with component-based health
- Model independent subsystem health
- Target: CIET-3.1+

### 13.4 Deferred to CIET-2.10.CLEAN

**Post-CIET-2.10.7 Cleanup Tranche:**

After CIET-2.10.7 completes, cleanup tranche must:
- Audit all CIET-2.10.x for simulations
- Replace simulations with real process spawning
- Replace simulated HTTP with real HTTP
- Re-run all tranches with real Sutarti instances
- Verify ZERO_DRIFT with real execution

**Rationale:** Simulation patterns work for initial validation, but production readiness requires real processes and real HTTP. CIET-2.10.CLEAN ensures all validation grounded in reality.

---

## Summary

CIET-2.10.7 activates the first full observability layer for Chorais + Sutarti. It proves that presence tracking, heartbeat aggregation, health aggregation, telemetry collection, observability snapshots, propagation, and merging can all be fully deterministic despite non-deterministic underlying metrics. Real multi-process orchestration grounds all validation in production reality. Three artefacts provide comprehensive proof of determinism across all observability components.

---

**Blueprint Version:** 1.0  
**Date Completed:** 2026-08-25  
**Architect:** Zed  
**Validation Status:** Ready for Unified Execution Implementation
