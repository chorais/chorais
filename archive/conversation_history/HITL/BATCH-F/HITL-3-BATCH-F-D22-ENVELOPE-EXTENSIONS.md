# D-22: Required NatosEnvelope Extensions

**HITL-3 Batch F Phase 3 — Architectural Analysis**  
**Status:** Extension Requirements (No Implementation)  
**Date:** 2026-09-08

---

## Executive Summary

To achieve full CLI NatosEnvelope compliance, the existing NatosEnvelope system requires:

- **9 new envelope types** (all within `output` kind)
- **8 new fragment definitions**
- **3 class tree extensions**
- **5 new envelope converter methods**
- **0 breaking changes** to existing types

This document details each extension with proposed structure, fields, and constraints.

---

## Part A: New Envelope Types (All within `output` Kind)

### Overview

All 9 new envelope types belong to the `output` envelope kind. This consolidates diverse output types under a unified family, following the pattern of existing `output.json`, `output.text`.

**Pattern:**
```python
NatosEnvelopeType.OUTPUT_{NAME} = "output.{name}"
```

---

### 1. `output.profiling`

**Purpose:** Wrap performance profiling data from `chorais profile`

**Envelope Structure:**
```python
@dataclass
class ProfilingOutput:
    """Performance profiling results."""
    total_time: float
    iterations: int
    timing_breakdown: Dict[str, float]  # {phase: time_ms}
    memory_peak: int  # bytes
    memory_avg: int  # bytes
    callstack_hotspots: List[Dict]  # Abyss refs if large
    optimization_suggestions: List[str]
```

**Envelope Fields:**
```json
{
  "envelope_kind": "output",
  "envelope_type": "output.profiling",
  "payload": {
    "total_time_ms": 1234.5,
    "iterations": 10,
    "timing_breakdown": {
      "parse": 10,
      "compile": 50,
      "optimize": 100,
      "execute": 1074.5
    },
    "memory_peak_bytes": 104857600,
    "memory_avg_bytes": 52428800,
    "callstack_ref": "abyss://exec-001/callstacks.json",
    "optimization_suggestions": [...]
  },
  "fragments": {
    "profiling_metadata": {...}
  }
}
```

**Fragments Required:**
- `profiling_metadata`: (profile_tool, environment, constraints)

**Determinism Constraints:**
- Timing values recorded at capture time
- Callstack hashes deterministic
- Sorted keys in timing_breakdown

**Abyss Usage:**
- Large callstacks (>1MB) → stored in Abyss

---

### 2. `output.governance`

**Purpose:** Wrap governance/policy inspection from `chorais governance`

**Envelope Structure:**
```python
@dataclass
class GovernanceOutput:
    """Governance policy information."""
    policies: List[Dict]  # {name, version, rules, enforcement}
    enforcement_mode: str  # "strict", "permissive", "audit"
    audit_log: List[Dict]  # {timestamp, action, enforced}
    compliance_score: float  # 0.0-1.0
```

**Envelope Fields:**
```json
{
  "envelope_kind": "output",
  "envelope_type": "output.governance",
  "payload": {
    "policies": [
      {
        "name": "execution_timeout",
        "version": "1.0",
        "rules": {...},
        "enforcement": "strict"
      }
    ],
    "enforcement_mode": "strict",
    "audit_log_ref": "abyss://exec-001/governance-audit.json",
    "compliance_score": 0.98
  },
  "fragments": {
    "governance_metadata": {...}
  }
}
```

**Fragments Required:**
- `governance_metadata`: (policy_version, last_updated, auditor)

**Determinism Constraints:**
- Policy versions deterministic
- Audit log sorted by timestamp
- Compliance score computed from policy checks

**Abyss Usage:**
- Large audit logs (>100KB) → stored in Abyss

---

### 3. `output.presence`

**Purpose:** Wrap distributed presence info from `chorais presence`

**Envelope Structure:**
```python
@dataclass
class PresenceOutput:
    """Distributed mesh presence information."""
    nodes: List[Dict]  # {node_id, status, last_heartbeat}
    mesh_topology: Dict  # {edges, connectivity_matrix}
    status: str  # "healthy", "degraded", "unavailable"
```

**Envelope Fields:**
```json
{
  "envelope_kind": "output",
  "envelope_type": "output.presence",
  "payload": {
    "nodes": [
      {
        "node_id": "node-001",
        "status": "healthy",
        "last_heartbeat": "2026-09-08T14:00:00Z",
        "uptime_ms": 3600000
      }
    ],
    "mesh_topology": {
      "edges": [...],
      "connectivity_matrix": [[1, 0, 1], ...]
    },
    "mesh_status": "healthy"
  },
  "fragments": {
    "presence_metadata": {...}
  }
}
```

**Fragments Required:**
- `presence_metadata`: (mesh_id, snapshot_time, node_count)

**Determinism Constraints:**
- Node list sorted by node_id
- Topology matrix deterministic (same ordering)
- Heartbeat times converted to UTC

**Abyss Usage:**
- Large mesh topologies (>1MB) → stored in Abyss

---

### 4. `output.workspace`

**Purpose:** Wrap workspace manifest info from `chorais workspace-*`

**Envelope Structure:**
```python
@dataclass
class WorkspaceOutput:
    """Workspace asset and manifest information."""
    workspace_root: str
    assets: List[Dict]  # {path, type, hash}
    manifests: Dict  # {manifest_type: content}
    overlays: List[Dict]  # {name, patches}
```

**Envelope Fields:**
```json
{
  "envelope_kind": "output",
  "envelope_type": "output.workspace",
  "payload": {
    "workspace_root": "/home/user/project",
    "assets": [
      {
        "path": "src/program.chord",
        "type": "chord",
        "hash": "abc123def456"
      }
    ],
    "manifests": {
      "chord.manifest": {...},
      "registry.manifest": {...}
    },
    "overlays": [
      {
        "name": "debug",
        "patches": [...]
      }
    ]
  },
  "fragments": {
    "workspace_metadata": {...}
  }
}
```

**Fragments Required:**
- `workspace_metadata`: (workspace_version, asset_count, modified_time)

**Determinism Constraints:**
- Asset list sorted by path
- Hashes computed deterministically
- Manifest content normalized

**Abyss Usage:**
- Large asset lists (>100KB) → stored in Abyss

---

### 5. `output.cluster`

**Purpose:** Wrap cluster topology info from `sutarti cluster`

**Envelope Structure:**
```python
@dataclass
class ClusterOutput:
    """Sutarti cluster topology and status."""
    cluster_id: str
    nodes: List[Dict]  # {node_id, role, status, metrics}
    mesh_state: Dict  # {edges, ring_hash, view_version}
    load_distribution: Dict  # {node_id: load_percent}
```

**Envelope Fields:**
```json
{
  "envelope_kind": "output",
  "envelope_type": "output.cluster",
  "payload": {
    "cluster_id": "prod-cluster-1",
    "nodes": [
      {
        "node_id": "node-001",
        "role": "leader",
        "status": "healthy",
        "cpu_percent": 45.2,
        "memory_percent": 62.1
      }
    ],
    "mesh_state": {
      "edges": [...],
      "ring_hash": "xyz789abc123",
      "view_version": 42
    },
    "load_distribution": {
      "node-001": 45.2,
      "node-002": 33.1,
      "node-003": 21.7
    }
  },
  "fragments": {
    "cluster_metadata": {...}
  }
}
```

**Fragments Required:**
- `cluster_metadata`: (cluster_id, snapshot_time, node_count)

**Determinism Constraints:**
- Node list sorted by node_id
- Ring hash deterministic
- Metrics normalized

**Abyss Usage:**
- Large cluster state (>1MB) → stored in Abyss

---

### 6. `output.determinism_check`

**Purpose:** Wrap determinism verification from `chorais determinism`

**Envelope Structure:**
```python
@dataclass
class DeterminismCheckOutput:
    """Determinism verification results."""
    check_status: str  # "passed", "failed", "partial"
    original_trace_hash: str
    replay_trace_hash: str
    trace_hashes_match: bool
    differences: List[Dict]  # If differences found
    iterations_checked: int
```

**Envelope Fields:**
```json
{
  "envelope_kind": "output",
  "envelope_type": "output.determinism_check",
  "payload": {
    "check_status": "passed",
    "original_trace_hash": "abc123def456abc123def456abc123de",
    "replay_trace_hash": "abc123def456abc123def456abc123de",
    "trace_hashes_match": true,
    "differences_ref": null,
    "iterations_checked": 5,
    "determinism_verified": true
  },
  "fragments": {
    "determinism_metadata": {...}
  }
}
```

**Fragments Required:**
- `determinism_metadata`: (check_time, iterations, execution_id)

**Determinism Constraints:**
- Hashes match exactly (SHA256)
- Difference list uses unified diff format
- Sorted by event timestamp

**Abyss Usage:**
- Large diff outputs (>1MB) → stored in Abyss

---

### 7. `output.lineage`

**Purpose:** Wrap execution lineage from `chorais lineage`

**Envelope Structure:**
```python
@dataclass
class LineageOutput:
    """Execution lineage and dependency graph."""
    execution_id: str
    lineage_graph: Dict  # {nodes, edges, metadata}
    depth: int
    critical_path: List[str]  # Execution IDs in critical path
    dependencies: Dict  # {exec_id: List[depended_on_by]}
```

**Envelope Fields:**
```json
{
  "envelope_kind": "output",
  "envelope_type": "output.lineage",
  "payload": {
    "execution_id": "exec-abc-123",
    "lineage_graph_ref": "abyss://exec-001/lineage-graph.json",
    "depth": 12,
    "critical_path": ["exec-1", "exec-5", "exec-9", "exec-12"],
    "dependency_stats": {
      "total_nodes": 47,
      "total_edges": 89,
      "max_fanout": 8
    }
  },
  "fragments": {
    "lineage_metadata": {...}
  }
}
```

**Fragments Required:**
- `lineage_metadata`: (depth, edge_count, critical_path_length)

**Determinism Constraints:**
- Graph nodes sorted by execution_id
- Critical path deterministic (same dependency resolution)
- Edge ordering consistent

**Abyss Usage:**
- Large lineage graphs (>10MB) → stored in Abyss

---

### 8. `output.test_results`

**Purpose:** Wrap test report from `chord test`

**Envelope Structure:**
```python
@dataclass
class TestResultsOutput:
    """Test execution results."""
    test_suite: str
    total: int
    passed: int
    failed: int
    skipped: int
    errors: List[Dict]  # {test_name, error_type, message}
    coverage: Optional[Dict]  # {line_coverage, branch_coverage}
```

**Envelope Fields:**
```json
{
  "envelope_kind": "output",
  "envelope_type": "output.test_results",
  "payload": {
    "test_suite": "program.chord",
    "total": 42,
    "passed": 40,
    "failed": 2,
    "skipped": 0,
    "errors_ref": "abyss://exec-001/test-failures.json",
    "coverage": {
      "line_coverage_percent": 87.5,
      "branch_coverage_percent": 72.3
    }
  },
  "fragments": {
    "test_metadata": {...}
  }
}
```

**Fragments Required:**
- `test_metadata`: (test_suite_version, run_time, timestamp)

**Determinism Constraints:**
- Error list sorted by test_name
- Coverage metrics deterministic
- Test order consistent

**Abyss Usage:**
- Detailed failures (>100KB) → stored in Abyss

---

### 9. `output.diagram`

**Purpose:** Wrap visual diagrams from `chord visualise`

**Envelope Structure:**
```python
@dataclass
class DiagramOutput:
    """Visual diagram (Mermaid, SVG, etc.)."""
    diagram_type: str  # "scena", "ir", "runtime", "mesh"
    format: str  # "mermaid", "svg", "json"
    content: str  # Small diagrams inline, large via Abyss
    metadata: Dict  # {node_count, edge_count, dimensions}
```

**Envelope Fields:**
```json
{
  "envelope_kind": "output",
  "envelope_type": "output.diagram",
  "payload": {
    "diagram_type": "ir",
    "format": "mermaid",
    "content": "graph TD\n  A[...]\n  B[...]",
    "content_ref": null,
    "node_count": 12,
    "edge_count": 15,
    "size_bytes": 2048
  },
  "fragments": {
    "diagram_metadata": {...}
  },
  "abyss_ref": "abyss://exec-001/diagram.mmd"
}
```

**Fragments Required:**
- `diagram_metadata`: (diagram_tool, format_version, rendered_time)

**Determinism Constraints:**
- Mermaid output deterministic (same node ordering)
- Dimensions consistent
- Node/edge counts fixed

**Abyss Usage:**
- Large diagrams (>1MB, SVG/binary) → stored in Abyss

---

### 10. `output.runtime_status` (Sutarti)

**Purpose:** Wrap runtime status from `sutarti status`

**Envelope Structure:**
```python
@dataclass
class RuntimeStatusOutput:
    """Sutarti runtime status snapshot."""
    status: str  # "running", "stopped", "degraded"
    uptime_seconds: int
    connections: int
    memory_used_bytes: int
    memory_max_bytes: int
    cpu_percent: float
```

**Envelope Fields:**
```json
{
  "envelope_kind": "output",
  "envelope_type": "output.runtime_status",
  "payload": {
    "status": "running",
    "uptime_seconds": 86400,
    "active_connections": 42,
    "memory_used_bytes": 536870912,
    "memory_max_bytes": 1073741824,
    "cpu_percent": 22.5,
    "request_count": 10000
  },
  "fragments": {
    "runtime_status_metadata": {...}
  }
}
```

**Fragments Required:**
- `runtime_status_metadata`: (snapshot_time, interval)

**Determinism Constraints:**
- Uptime deterministic (from start time)
- Memory and CPU sampled at consistent intervals
- Snapshot time recorded with microsecond precision

**Abyss Usage:**
- None (status output is small)

---

## Part B: New Fragment Definitions

### Fragment Template

```python
@dataclass
class NatosFragment:
    fragment_kind: str
    data: Dict[str, Any]
    created_at: datetime
    schema_version: str = "1.0"
```

### 1. `profiling_metadata`

```python
{
    "fragment_kind": "profiling_metadata",
    "data": {
        "profile_tool": "cProfile",  # or "py-spy", "memory_profiler"
        "environment": {
            "python_version": "3.12",
            "os": "linux",
            "cpu_count": 8
        },
        "constraints": {
            "memory_limit_mb": 2048,
            "time_limit_seconds": 300
        }
    }
}
```

### 2. `governance_metadata`

```python
{
    "fragment_kind": "governance_metadata",
    "data": {
        "policy_version": "1.0.0",
        "last_updated": "2026-09-08T12:00:00Z",
        "auditor": "system",
        "audit_frequency": "on_execution"
    }
}
```

### 3. `presence_metadata`

```python
{
    "fragment_kind": "presence_metadata",
    "data": {
        "mesh_id": "mesh-prod-1",
        "snapshot_time": "2026-09-08T14:00:00Z",
        "node_count": 8,
        "mesh_generation": 42
    }
}
```

### 4. `workspace_metadata`

```python
{
    "fragment_kind": "workspace_metadata",
    "data": {
        "workspace_version": "1.0",
        "asset_count": 42,
        "total_size_bytes": 10485760,
        "last_modified": "2026-09-08T13:45:00Z"
    }
}
```

### 5. `cluster_metadata`

```python
{
    "fragment_kind": "cluster_metadata",
    "data": {
        "cluster_id": "prod-cluster-1",
        "snapshot_time": "2026-09-08T14:00:00Z",
        "node_count": 3,
        "leader_node": "node-001"
    }
}
```

### 6. `determinism_metadata`

```python
{
    "fragment_kind": "determinism_metadata",
    "data": {
        "check_time": "2026-09-08T14:00:00Z",
        "iterations": 5,
        "execution_id": "exec-abc-123",
        "check_type": "full_replay"
    }
}
```

### 7. `lineage_metadata`

```python
{
    "fragment_kind": "lineage_metadata",
    "data": {
        "depth": 12,
        "edge_count": 89,
        "critical_path_length": 8,
        "root_execution_id": "exec-1"
    }
}
```

### 8. `test_metadata`

```python
{
    "fragment_kind": "test_metadata",
    "data": {
        "test_suite_version": "1.0",
        "run_time_ms": 5420,
        "timestamp": "2026-09-08T14:00:00Z",
        "test_framework": "pytest"
    }
}
```

### 9. `diagram_metadata`

```python
{
    "fragment_kind": "diagram_metadata",
    "data": {
        "diagram_tool": "chord-ir-visualizer",
        "format_version": "mermaid-10.1",
        "rendered_time_ms": 142,
        "timestamp": "2026-09-08T14:00:00Z"
    }
}
```

### 10. `runtime_status_metadata`

```python
{
    "fragment_kind": "runtime_status_metadata",
    "data": {
        "snapshot_time": "2026-09-08T14:00:00Z",
        "sampling_interval_ms": 100,
        "snapshot_source": "sutarti"
    }
}
```

---

## Part C: Class Tree Extensions

### Extension 1: Message Streaming Support

**Current:**
```python
class NatosEnvelopeKind(Enum):
    MESSAGE = "message"
```

**Requires:**
1. New envelope type: `message.event`
2. For individual events in streaming
3. New fragment: `streaming_metadata`

**Proposed Structure:**
```python
# In envelope_converters.py
@staticmethod
def message_event(
    execution_id: str,
    event_type: str,  # "execution_start", "execution_step", etc.
    event_data: Dict[str, Any],
    timestamp: datetime = None,
    sequence_number: int = None,
) -> NatosEnvelope:
    """Create individual event envelope for streaming output."""
    return NatosEnvelope(
        envelope_kind=NatosEnvelopeKind.MESSAGE,
        envelope_type=NatosEnvelopeType.MESSAGE_EVENT,
        payload={
            "event_type": event_type,
            "event_data": event_data,
            "sequence_number": sequence_number
        }
    )
```

**Usage Pattern (JSON-Lines):**
```
{"envelope_kind": "message", "envelope_type": "message.event", ...}
{"envelope_kind": "message", "envelope_type": "message.event", ...}
{"envelope_kind": "message", "envelope_type": "message.event", ...}
```

---

### Extension 2: Binary Diagram Storage via Abyss

**Current:**
- Abyss stores binary objects
- AbyssObjectKind has IMAGE, VIDEO, etc.

**Requires:**
1. New AbyssObjectKind: DIAGRAM
2. Integration pattern for `output.diagram`
3. Reference handling in CHORAIS_OUTPUT_FORMAT

**Proposed Pattern:**
```python
# In abyss.py
class AbyssObjectKind(Enum):
    BINARY = "binary"
    TEXT = "text"
    JSON = "json"
    EMBEDDING = "embedding"
    AUDIO = "audio"
    IMAGE = "image"
    VIDEO = "video"
    TRACE = "trace"
    EXECUTION_LOG = "execution_log"
    MEMORY_SNAPSHOT = "memory_snapshot"
    LARGE_PAYLOAD = "large_payload"
    DIAGRAM = "diagram"  # NEW
```

**Usage (in envelope_converters.py):**
```python
@staticmethod
def output_diagram(
    execution_id: str,
    diagram_type: str,
    format: str,
    content: str,
    abyss: Optional[Abyss] = None,
) -> NatosEnvelope:
    """Create diagram envelope with Abyss storage for large content."""
    if len(content) > 1_000_000:  # >1MB
        # Store in Abyss
        abyss_ref = abyss.put(
            object_id=f"diagram-{digest}",
            content=content.encode(),
            kind=AbyssObjectKind.DIAGRAM,
            execution_id=execution_id
        )
        abyss_ref_str = str(abyss_ref)
    else:
        abyss_ref_str = None
    
    return NatosEnvelope(
        envelope_kind=NatosEnvelopeKind.OUTPUT,
        envelope_type=NatosEnvelopeType.OUTPUT_DIAGRAM,
        payload={
            "diagram_type": diagram_type,
            "format": format,
            "content": content if not abyss_ref_str else None,
            "content_ref": abyss_ref_str
        },
        abyss_ref=abyss_ref_str
    )
```

---

### Extension 3: Text Formatter Registry

**Purpose:** Support CHORAIS_OUTPUT_FORMAT with text pretty-printing

**Current:**
- CLIOutputWrapper has `_to_text()` generic method
- NatosEnvelope has no type-specific formatting

**Requires:**
1. New formatter registry in CLIOutputWrapper
2. Type-specific formatters per envelope type
3. Fragment-aware formatting

**Proposed Structure:**
```python
# In cli_output_wrapper.py
class TextFormatterRegistry:
    """Registry of text formatters for envelope types."""
    
    _formatters: Dict[str, Callable[[NatosEnvelope], str]] = {}
    
    @classmethod
    def register(cls, envelope_type: str, formatter: Callable):
        cls._formatters[envelope_type] = formatter
    
    @classmethod
    def format(cls, envelope: NatosEnvelope) -> str:
        formatter = cls._formatters.get(
            envelope.envelope_type.value,
            cls._default_formatter
        )
        return formatter(envelope)

# Usage:
@TextFormatterRegistry.register("output.profiling")
def format_profiling(envelope: NatosEnvelope) -> str:
    payload = envelope.payload
    lines = [
        f"Performance Profile: {envelope.id[:8]}",
        f"Total Time: {payload['total_time_ms']}ms",
        f"Iterations: {payload['iterations']}",
        "",
        "Timing Breakdown:",
    ]
    for phase, time in sorted(payload['timing_breakdown'].items()):
        lines.append(f"  {phase}: {time}ms")
    return "\n".join(lines)
```

**Text Formatters Required (18 total):**
- `output.profiling` → table format
- `output.governance` → rules listing
- `output.presence` → mesh diagram
- `output.workspace` → tree structure
- `output.cluster` → node status table
- `output.determinism_check` → pass/fail report
- `output.lineage` → DAG ASCII art
- `output.test_results` → test summary
- `output.diagram` → Mermaid/ASCII
- `output.runtime_status` → status dashboard
- `runtime.success` → result summary
- `runtime.error` → error traceback
- `language.trace` → timeline
- `language.explain` → formatted explanation
- `language.ir_dump` → indented IR
- `registry.inspection` → table
- `message.event` → event line
- Generic fallback → JSON pretty-print

---

## Part D: Summary of Extensions

### Envelope Type Additions

```python
# In natos_envelope.py
class NatosEnvelopeType(Enum):
    # Existing...
    
    # New output types
    OUTPUT_PROFILING = "output.profiling"
    OUTPUT_GOVERNANCE = "output.governance"
    OUTPUT_PRESENCE = "output.presence"
    OUTPUT_WORKSPACE = "output.workspace"
    OUTPUT_CLUSTER = "output.cluster"
    OUTPUT_DETERMINISM_CHECK = "output.determinism_check"
    OUTPUT_LINEAGE = "output.lineage"
    OUTPUT_TEST_RESULTS = "output.test_results"
    OUTPUT_DIAGRAM = "output.diagram"
    OUTPUT_RUNTIME_STATUS = "output.runtime_status"
    
    # New message type
    MESSAGE_EVENT = "message.event"
```

### Converter Method Additions

```python
# In envelope_converters.py
class EnvelopeConverters:
    # Existing methods...
    
    # New methods
    @staticmethod
    def output_profiling(...) -> NatosEnvelope: ...
    
    @staticmethod
    def output_governance(...) -> NatosEnvelope: ...
    
    @staticmethod
    def output_presence(...) -> NatosEnvelope: ...
    
    @staticmethod
    def output_workspace(...) -> NatosEnvelope: ...
    
    @staticmethod
    def output_cluster(...) -> NatosEnvelope: ...
    
    @staticmethod
    def output_determinism_check(...) -> NatosEnvelope: ...
    
    @staticmethod
    def output_lineage(...) -> NatosEnvelope: ...
    
    @staticmethod
    def output_test_results(...) -> NatosEnvelope: ...
    
    @staticmethod
    def output_diagram(...) -> NatosEnvelope: ...
    
    @staticmethod
    def output_runtime_status(...) -> NatosEnvelope: ...
    
    @staticmethod
    def message_event(...) -> NatosEnvelope: ...
```

### Abyss Integration Points

| Envelope Type | Object Kind | Threshold | Use Case |
|---------------|-------------|-----------|----------|
| output.profiling | LARGE_PAYLOAD | 1MB | Callstacks |
| output.governance | LARGE_PAYLOAD | 100KB | Audit logs |
| output.presence | LARGE_PAYLOAD | 1MB | Mesh topology |
| output.workspace | LARGE_PAYLOAD | 100KB | Asset lists |
| output.cluster | LARGE_PAYLOAD | 1MB | Cluster state |
| output.determinism_check | LARGE_PAYLOAD | 1MB | Diff outputs |
| output.lineage | LARGE_PAYLOAD | 10MB | Lineage graphs |
| output.test_results | LARGE_PAYLOAD | 100KB | Test failures |
| output.diagram | DIAGRAM | 1MB | SVG/binary diagrams |
| language.trace | TRACE | 10MB | Execution traces |
| language.ir_dump | LARGE_PAYLOAD | 10MB | IR artifacts |

---

## Part E: Determinism Constraints

### All New Envelope Types Must Guarantee

1. **Sorted Keys** — All JSON objects with keys in alphabetical order
2. **Fixed Timestamps** — created_at from envelope, not current time
3. **Deterministic Hashing** — trace_hash computed from canonical JSON
4. **Stable References** — Abyss refs computed from content hash + execution_id
5. **Consistent Ordering** — Arrays sorted by deterministic key (ID, name, etc.)

### Example: output.profiling

```python
# GOOD (deterministic)
timing_breakdown = {
    "compile": 50,
    "execute": 1000,
    "optimize": 100,
    "parse": 10
}  # Sorted alphabetically when serialized

# BAD (non-deterministic)
timing_breakdown = {
    "execute": 1000,
    "parse": 10,
    "compile": 50,
    "optimize": 100
}  # Not sorted
```

---

## Part F: No Breaking Changes

### Existing Envelope Types Remain Unchanged

- ✅ NatosEnvelope core fields (envelope_kind, envelope_type, id, trace_hash, created_at)
- ✅ Existing envelope types (runtime.*, language.*, registry.*, message.websocket)
- ✅ Fragment system (add new types, don't modify existing)
- ✅ Abyss interface (add DIAGRAM kind, don't change core methods)
- ✅ ExecutionIdentity scheme (unchanged)
- ✅ Hydration system (unchanged)
- ✅ Determinism guarantees (maintained for all types)

### Additive Only

All extensions are purely additive:
- New enum values (NatosEnvelopeType)
- New fragment kinds
- New converter methods
- New Abyss object kinds
- New text formatters

**No existing code needs to be modified.**

---

## Summary

| Extension Type | Count | Status |
|----------------|-------|--------|
| New Envelope Types | 10 | Proposed |
| New Fragment Kinds | 10 | Proposed |
| New Converter Methods | 11 | Proposed |
| New Abyss Object Kinds | 1 | Proposed |
| Text Formatters | 18 | Proposed |
| Class Tree Extensions | 3 | Proposed |
| Breaking Changes | 0 | ✅ None |

**Total LOC Estimate:** 500-600 lines for Phase 4 implementation

---

**End of D-22: Required NatosEnvelope Extensions**
