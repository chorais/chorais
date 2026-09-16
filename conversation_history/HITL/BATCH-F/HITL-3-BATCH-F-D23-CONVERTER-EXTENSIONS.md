# D-23: Required Converter Extensions

**HITL-3 Batch F Phase 3 — Architectural Analysis**  
**Status:** Converter Requirements (No Implementation)  
**Date:** 2026-09-08

---

## Executive Summary

The `EnvelopeConverters` class requires 11 new static methods to support the 10 new envelope types plus streaming events. This document specifies the signature, purpose, and implementation constraints for each converter.

---

## Overview

**Current Converters (Phase 1):**
- `runtime_success()`
- `runtime_error()`
- `language_explain()`
- `output_json()`
- `output_text()`

**New Converters Required (Phase 3):**
- `output_profiling()`
- `output_governance()`
- `output_presence()`
- `output_workspace()`
- `output_cluster()`
- `output_determinism_check()`
- `output_lineage()`
- `output_test_results()`
- `output_diagram()`
- `output_runtime_status()`
- `message_event()`

---

## Converter Specifications

### 1. `output_profiling()` Converter

**Purpose:** Convert profiling data to `output.profiling` envelope

**Signature:**
```python
@staticmethod
def output_profiling(
    execution_id: str,
    total_time_ms: float,
    iterations: int,
    timing_breakdown: Dict[str, float],
    memory_peak_bytes: int,
    memory_avg_bytes: int,
    callstack_hotspots: Optional[List[Dict]] = None,
    optimization_suggestions: Optional[List[str]] = None,
    abyss: Optional[Abyss] = None,
    fragments: Optional[Dict[str, NatosFragment]] = None,
) -> NatosEnvelope
```

**Parameters:**
- `execution_id` (required) — Profiling execution ID
- `total_time_ms` (required) — Total execution time
- `iterations` (required) — Number of iterations profiled
- `timing_breakdown` (required) — Dict mapping phase names to time in ms
- `memory_peak_bytes` (required) — Peak memory usage
- `memory_avg_bytes` (required) — Average memory usage
- `callstack_hotspots` (optional) — List of hotspot callstacks
- `optimization_suggestions` (optional) — Optimization recommendations
- `abyss` (optional) — Abyss instance for storing large callstacks
- `fragments` (optional) — Custom fragments (merged with profiling_metadata)

**Return:** NatosEnvelope with envelope_type = `output.profiling`

**Processing:**
1. Validate `total_time_ms > 0`
2. Validate `iterations >= 1`
3. Validate `timing_breakdown` keys are non-empty strings
4. Sort `timing_breakdown` keys alphabetically
5. If callstacks >1MB, store in Abyss with kind=LARGE_PAYLOAD
6. Create profiling_metadata fragment with tool, environment, constraints
7. Compute trace_hash from canonical JSON
8. Set created_at to envelope timestamp

**Determinism Guarantees:**
- ✅ Keys sorted alphabetically
- ✅ Numeric values precise to millisecond
- ✅ Memory values precise to byte
- ✅ Abyss refs deterministic from content hash
- ✅ Trace hash stable

---

### 2. `output_governance()` Converter

**Purpose:** Convert governance data to `output.governance` envelope

**Signature:**
```python
@staticmethod
def output_governance(
    execution_id: str,
    policies: List[Dict[str, Any]],
    enforcement_mode: str,  # "strict", "permissive", "audit"
    audit_log: Optional[List[Dict[str, Any]]] = None,
    compliance_score: Optional[float] = None,
    abyss: Optional[Abyss] = None,
    fragments: Optional[Dict[str, NatosFragment]] = None,
) -> NatosEnvelope
```

**Parameters:**
- `execution_id` (required) — Governance check execution ID
- `policies` (required) — List of policy dicts (must have 'name', 'version', 'rules', 'enforcement')
- `enforcement_mode` (required) — One of 'strict', 'permissive', 'audit'
- `audit_log` (optional) — List of audit events
- `compliance_score` (optional) — Float 0.0-1.0
- `abyss` (optional) — For storing large audit logs
- `fragments` (optional) — Custom fragments

**Return:** NatosEnvelope with envelope_type = `output.governance`

**Processing:**
1. Validate enforcement_mode in ('strict', 'permissive', 'audit')
2. Sort policies by name
3. Sort audit_log by timestamp if provided
4. Validate compliance_score in [0.0, 1.0]
5. If audit_log >100KB, store in Abyss
6. Create governance_metadata fragment with version and auditor info
7. Compute trace_hash

**Determinism Guarantees:**
- ✅ Policies sorted by name
- ✅ Audit log sorted by timestamp
- ✅ Compliance score rounded to 4 decimal places
- ✅ Timestamps in UTC

---

### 3. `output_presence()` Converter

**Purpose:** Convert mesh presence data to `output.presence` envelope

**Signature:**
```python
@staticmethod
def output_presence(
    execution_id: str,
    nodes: List[Dict[str, Any]],  # {node_id, status, last_heartbeat, ...}
    mesh_topology: Dict[str, Any],  # {edges, connectivity_matrix}
    mesh_status: str,  # "healthy", "degraded", "unavailable"
    abyss: Optional[Abyss] = None,
    fragments: Optional[Dict[str, NatosFragment]] = None,
) -> NatosEnvelope
```

**Parameters:**
- `execution_id` (required) — Presence check execution ID
- `nodes` (required) — List of node dicts (must have 'node_id', 'status')
- `mesh_topology` (required) — Dict with edges and connectivity matrix
- `mesh_status` (required) — Mesh health status
- `abyss` (optional) — For storing large topologies
- `fragments` (optional) — Custom fragments

**Return:** NatosEnvelope with envelope_type = `output.presence`

**Processing:**
1. Sort nodes by node_id
2. Sort mesh topology edges by (source, target)
3. Validate mesh_topology has 'edges' and 'connectivity_matrix'
4. Convert timestamps to UTC ISO8601
5. If topology >1MB, store in Abyss
6. Create presence_metadata fragment with mesh_id and node_count
7. Compute trace_hash

**Determinism Guarantees:**
- ✅ Nodes sorted by node_id
- ✅ Edges sorted lexicographically
- ✅ Connectivity matrix row-major ordered
- ✅ Heartbeat times in UTC

---

### 4. `output_workspace()` Converter

**Purpose:** Convert workspace manifest to `output.workspace` envelope

**Signature:**
```python
@staticmethod
def output_workspace(
    execution_id: str,
    workspace_root: str,
    assets: List[Dict[str, Any]],  # {path, type, hash, ...}
    manifests: Dict[str, Any],
    overlays: Optional[List[Dict[str, Any]]] = None,
    abyss: Optional[Abyss] = None,
    fragments: Optional[Dict[str, NatosFragment]] = None,
) -> NatosEnvelope
```

**Parameters:**
- `execution_id` (required) — Workspace inspection execution ID
- `workspace_root` (required) — Root path
- `assets` (required) — List of asset dicts (must have 'path', 'type', 'hash')
- `manifests` (required) — Manifest content dict
- `overlays` (optional) — List of overlay dicts
- `abyss` (optional) — For storing large asset lists
- `fragments` (optional) — Custom fragments

**Return:** NatosEnvelope with envelope_type = `output.workspace`

**Processing:**
1. Normalize workspace_root to absolute path
2. Sort assets by path
3. Sort overlays by name if provided
4. Validate all assets have hash
5. If assets >100KB, store in Abyss
6. Create workspace_metadata fragment with version and modified_time
7. Compute trace_hash

**Determinism Guarantees:**
- ✅ Assets sorted by path
- ✅ Overlays sorted by name
- ✅ Hashes match canonical format
- ✅ Manifest keys sorted

---

### 5. `output_cluster()` Converter

**Purpose:** Convert cluster topology to `output.cluster` envelope

**Signature:**
```python
@staticmethod
def output_cluster(
    execution_id: str,
    cluster_id: str,
    nodes: List[Dict[str, Any]],  # {node_id, role, status, metrics, ...}
    mesh_state: Dict[str, Any],  # {edges, ring_hash, view_version}
    load_distribution: Dict[str, float],  # {node_id: percent}
    abyss: Optional[Abyss] = None,
    fragments: Optional[Dict[str, NatosFragment]] = None,
) -> NatosEnvelope
```

**Parameters:**
- `execution_id` (required) — Cluster inspection execution ID
- `cluster_id` (required) — Cluster identifier
- `nodes` (required) — List of node info dicts
- `mesh_state` (required) — Dict with edges, ring_hash, view_version
- `load_distribution` (required) — Dict mapping node_ids to load percentages
- `abyss` (optional) — For storing large cluster state
- `fragments` (optional) — Custom fragments

**Return:** NatosEnvelope with envelope_type = `output.cluster`

**Processing:**
1. Sort nodes by node_id
2. Sort load_distribution by node_id
3. Sort mesh edges lexicographically
4. Validate ring_hash format (hex string)
5. If cluster state >1MB, store in Abyss
6. Create cluster_metadata fragment with leader_node
7. Compute trace_hash

**Determinism Guarantees:**
- ✅ Nodes sorted by node_id
- ✅ Load percentages rounded to 1 decimal
- ✅ Edges sorted (source, target)
- ✅ Ring hash deterministic

---

### 6. `output_determinism_check()` Converter

**Purpose:** Convert determinism check results to `output.determinism_check` envelope

**Signature:**
```python
@staticmethod
def output_determinism_check(
    execution_id: str,
    check_status: str,  # "passed", "failed", "partial"
    original_trace_hash: str,
    replay_trace_hash: str,
    trace_hashes_match: bool,
    differences: Optional[List[Dict[str, Any]]] = None,
    iterations_checked: int = 1,
    abyss: Optional[Abyss] = None,
    fragments: Optional[Dict[str, NatosFragment]] = None,
) -> NatosEnvelope
```

**Parameters:**
- `execution_id` (required) — Execution being checked
- `check_status` (required) — One of 'passed', 'failed', 'partial'
- `original_trace_hash` (required) — SHA256 hash of original trace
- `replay_trace_hash` (required) — SHA256 hash of replay trace
- `trace_hashes_match` (required) — Boolean result
- `differences` (optional) — List of diff entries if not matching
- `iterations_checked` (optional) — Number of replay iterations
- `abyss` (optional) — For storing large diffs
- `fragments` (optional) — Custom fragments

**Return:** NatosEnvelope with envelope_type = `output.determinism_check`

**Processing:**
1. Validate check_status in ('passed', 'failed', 'partial')
2. Validate hashes are 64-character hex strings
3. Verify logical consistency: if hashes match, trace_hashes_match should be True
4. If differences list, sort by event sequence number
5. If differences >1MB, store in Abyss as unified diff
6. Create determinism_metadata fragment with check_time
7. Compute trace_hash

**Determinism Guarantees:**
- ✅ Hashes in canonical format
- ✅ Differences sorted by sequence
- ✅ Logical consistency verified
- ✅ Iterations parameter fixed

---

### 7. `output_lineage()` Converter

**Purpose:** Convert execution lineage to `output.lineage` envelope

**Signature:**
```python
@staticmethod
def output_lineage(
    execution_id: str,
    lineage_graph: Dict[str, Any],  # {nodes, edges, metadata}
    depth: int,
    critical_path: List[str],  # Execution IDs in path
    abyss: Optional[Abyss] = None,
    fragments: Optional[Dict[str, NatosFragment]] = None,
) -> NatosEnvelope
```

**Parameters:**
- `execution_id` (required) — Root execution ID
- `lineage_graph` (required) — Dict with nodes and edges
- `depth` (required) — Maximum graph depth
- `critical_path` (required) — List of execution IDs in critical path
- `abyss` (optional) — For storing large graphs
- `fragments` (optional) — Custom fragments

**Return:** NatosEnvelope with envelope_type = `output.lineage`

**Processing:**
1. Sort graph nodes by execution_id
2. Sort graph edges by (source, target)
3. Validate critical_path is non-empty
4. Validate depth is positive integer
5. If graph >10MB, store in Abyss
6. Extract dependency stats from graph
7. Create lineage_metadata fragment with depth and edge_count
8. Compute trace_hash

**Determinism Guarantees:**
- ✅ Nodes sorted by ID
- ✅ Edges sorted lexicographically
- ✅ Critical path consistent with graph
- ✅ Depth matches actual graph depth

---

### 8. `output_test_results()` Converter

**Purpose:** Convert test results to `output.test_results` envelope

**Signature:**
```python
@staticmethod
def output_test_results(
    execution_id: str,
    test_suite: str,
    total: int,
    passed: int,
    failed: int,
    skipped: int,
    errors: Optional[List[Dict[str, Any]]] = None,
    coverage: Optional[Dict[str, float]] = None,
    abyss: Optional[Abyss] = None,
    fragments: Optional[Dict[str, NatosFragment]] = None,
) -> NatosEnvelope
```

**Parameters:**
- `execution_id` (required) — Test run execution ID
- `test_suite` (required) — Test suite name/path
- `total` (required) — Total test count
- `passed` (required) — Passed test count
- `failed` (required) — Failed test count
- `skipped` (required) — Skipped test count
- `errors` (optional) — List of error dicts (must have 'test_name', 'error_type', 'message')
- `coverage` (optional) — Dict with line_coverage_percent, branch_coverage_percent
- `abyss` (optional) — For storing detailed failures
- `fragments` (optional) — Custom fragments

**Return:** NatosEnvelope with envelope_type = `output.test_results`

**Processing:**
1. Validate total = passed + failed + skipped
2. Sort errors by test_name
3. Validate coverage percentages in [0.0, 100.0]
4. If errors >100KB, store in Abyss
5. Create test_metadata fragment with test_framework and run_time
6. Compute trace_hash

**Determinism Guarantees:**
- ✅ Counts sum correctly
- ✅ Errors sorted by test_name
- ✅ Coverage rounded to 1 decimal
- ✅ Test order consistent

---

### 9. `output_diagram()` Converter

**Purpose:** Convert diagram to `output.diagram` envelope

**Signature:**
```python
@staticmethod
def output_diagram(
    execution_id: str,
    diagram_type: str,  # "scena", "ir", "runtime", "mesh"
    format: str,  # "mermaid", "svg", "json", "dot"
    content: str,
    metadata: Optional[Dict[str, Any]] = None,
    abyss: Optional[Abyss] = None,
    fragments: Optional[Dict[str, NatosFragment]] = None,
) -> NatosEnvelope
```

**Parameters:**
- `execution_id` (required) — Diagram generation execution ID
- `diagram_type` (required) — Type of diagram
- `format` (required) — Output format
- `content` (required) — Diagram content (text or binary encoded)
- `metadata` (optional) — Dict with node_count, edge_count, dimensions
- `abyss` (optional) — For storing large diagrams
- `fragments` (optional) — Custom fragments

**Return:** NatosEnvelope with envelope_type = `output.diagram`

**Processing:**
1. Validate diagram_type in supported types
2. Validate format in ('mermaid', 'svg', 'json', 'dot')
3. If content is binary, base64 encode for JSON storage
4. If content >1MB, store in Abyss with kind=DIAGRAM
5. Extract metadata from content (node/edge count if available)
6. Create diagram_metadata fragment with diagram_tool and rendered_time
7. Compute trace_hash

**Determinism Guarantees:**
- ✅ Format fixed (encoding consistent)
- ✅ Mermaid node order deterministic
- ✅ Dimensions consistent
- ✅ Base64 encoding deterministic

---

### 10. `output_runtime_status()` Converter

**Purpose:** Convert runtime status to `output.runtime_status` envelope

**Signature:**
```python
@staticmethod
def output_runtime_status(
    execution_id: str,
    status: str,  # "running", "stopped", "degraded"
    uptime_seconds: int,
    connections: int,
    memory_used_bytes: int,
    memory_max_bytes: int,
    cpu_percent: float,
    request_count: Optional[int] = None,
    fragments: Optional[Dict[str, NatosFragment]] = None,
) -> NatosEnvelope
```

**Parameters:**
- `execution_id` (required) — Status check execution ID
- `status` (required) — Runtime status
- `uptime_seconds` (required) — Seconds since start
- `connections` (required) — Active connection count
- `memory_used_bytes` (required) — Used memory in bytes
- `memory_max_bytes` (required) — Max available memory
- `cpu_percent` (required) — CPU usage percentage
- `request_count` (optional) — Total requests processed
- `fragments` (optional) — Custom fragments

**Return:** NatosEnvelope with envelope_type = `output.runtime_status`

**Processing:**
1. Validate status in ('running', 'stopped', 'degraded')
2. Validate uptime_seconds >= 0
3. Validate memory_used_bytes <= memory_max_bytes
4. Validate cpu_percent in [0.0, 100.0]
5. Create runtime_status_metadata fragment with snapshot_time
6. Compute trace_hash

**Determinism Guarantees:**
- ✅ Uptime computed from fixed start time
- ✅ Memory values in bytes (no rounding)
- ✅ CPU percent rounded to 1 decimal
- ✅ Request count fixed at snapshot time

---

### 11. `message_event()` Converter

**Purpose:** Convert individual streaming event to `message.event` envelope

**Signature:**
```python
@staticmethod
def message_event(
    execution_id: str,
    event_type: str,  # "execution_start", "execution_step", etc.
    event_data: Dict[str, Any],
    sequence_number: Optional[int] = None,
    timestamp: Optional[datetime] = None,
    fragments: Optional[Dict[str, NatosFragment]] = None,
) -> NatosEnvelope
```

**Parameters:**
- `execution_id` (required) — Execution this event belongs to
- `event_type` (required) — Type of event
- `event_data` (required) — Event payload dict
- `sequence_number` (optional) — Position in event stream
- `timestamp` (optional) — Event timestamp
- `fragments` (optional) — Custom fragments

**Return:** NatosEnvelope with envelope_type = `message.event`

**Processing:**
1. Validate event_type is non-empty string
2. If sequence_number provided, validate >= 0
3. Convert timestamp to UTC ISO8601
4. Create streaming_metadata fragment with sequence_number if available
5. Compute trace_hash from event data

**Determinism Guarantees:**
- ✅ Timestamp in UTC with microsecond precision
- ✅ Sequence numbers sequential
- ✅ Event data normalized (sorted keys)

**Usage Pattern (JSON-Lines streaming):**
```
{envelope-1-json}\n
{envelope-2-json}\n
{envelope-3-json}\n
```

---

## Converter Implementation Patterns

### Pattern 1: Standard Envelope Creation

```python
@staticmethod
def output_example(...) -> NatosEnvelope:
    # Validate inputs
    if not input_field:
        raise ValueError("input_field required")
    
    # Normalize and sort
    data_sorted = {k: v for k, v in sorted(data.items())}
    
    # Store large content in Abyss if needed
    abyss_ref = None
    content_ref = None
    if len(json.dumps(data)) > THRESHOLD:
        abyss_ref_obj = abyss.put(
            object_id=f"type-{hash}",
            content=json.dumps(data).encode(),
            kind=AbyssObjectKind.LARGE_PAYLOAD,
            execution_id=execution_id
        )
        abyss_ref = str(abyss_ref_obj)
        content_ref = abyss_ref
    
    # Create fragments
    default_fragment = NatosFragment(
        fragment_kind="example_metadata",
        data={"key": "value"}
    )
    merged_fragments = {
        "example_metadata": default_fragment,
        **(fragments or {})
    }
    
    # Create and return envelope
    return NatosEnvelope(
        envelope_kind=NatosEnvelopeKind.OUTPUT,
        envelope_type=NatosEnvelopeType.OUTPUT_EXAMPLE,
        payload={
            "field1": data_sorted["field1"],
            "field2": data_sorted["field2"],
            "content_ref": content_ref
        },
        execution_id=execution_id,
        fragments=merged_fragments,
        abyss_ref=abyss_ref
    )
```

### Pattern 2: Validation Helpers

```python
@staticmethod
def _validate_enum_value(value: str, allowed: List[str], field_name: str):
    """Validate that value is in allowed set."""
    if value not in allowed:
        raise ValueError(
            f"{field_name} must be one of {allowed}, got {value}"
        )

@staticmethod
def _sort_by_key(items: List[Dict], key_name: str) -> List[Dict]:
    """Sort list of dicts by specified key."""
    return sorted(items, key=lambda x: x.get(key_name, ""))
```

### Pattern 3: Large Content Handling

```python
THRESHOLDS = {
    "profiling": 1_000_000,  # 1MB
    "governance": 100_000,   # 100KB
    "workspace": 100_000,    # 100KB
    "lineage": 10_000_000,   # 10MB
    "test_results": 100_000, # 100KB
    "diagram": 1_000_000,    # 1MB
}

@staticmethod
def _store_large_content(
    content: str,
    object_type: str,
    execution_id: str,
    abyss: Abyss,
) -> Optional[str]:
    """Store content in Abyss if it exceeds threshold."""
    threshold = THRESHOLDS.get(object_type, 1_000_000)
    if len(content) > threshold:
        digest = hashlib.sha256(content.encode()).hexdigest()[:16]
        ref = abyss.put(
            object_id=f"{object_type}-{digest}",
            content=content.encode(),
            kind=AbyssObjectKind.LARGE_PAYLOAD,
            execution_id=execution_id
        )
        return str(ref)
    return None
```

---

## Testing Requirements

Each converter must have corresponding tests:

```python
# tests/unit/test_envelope_converters_phase3.py

class TestProfilingConverter:
    def test_output_profiling_basic(self): ...
    def test_output_profiling_large_callstacks(self): ...
    def test_output_profiling_deterministic(self): ...
    def test_output_profiling_invalid_time(self): ...

class TestGovernanceConverter:
    def test_output_governance_basic(self): ...
    def test_output_governance_large_audit_log(self): ...
    # ... etc

class TestMessageEventConverter:
    def test_message_event_basic(self): ...
    def test_message_event_sequence(self): ...
    def test_message_event_streaming_pattern(self): ...
```

**Estimated test count:** 40-50 tests (4-5 per converter)

---

## Summary

### Converter Methods to Implement

| Method | Envelope Type | LOC | Complexity |
|--------|---------------|----|-----------|
| output_profiling | output.profiling | 30 | Medium |
| output_governance | output.governance | 28 | Medium |
| output_presence | output.presence | 28 | Medium |
| output_workspace | output.workspace | 28 | Medium |
| output_cluster | output.cluster | 28 | Medium |
| output_determinism_check | output.determinism_check | 32 | High (validation) |
| output_lineage | output.lineage | 30 | High (graph) |
| output_test_results | output.test_results | 28 | Medium |
| output_diagram | output.diagram | 30 | High (binary) |
| output_runtime_status | output.runtime_status | 24 | Low |
| message_event | message.event | 22 | Low |

**Total Implementation:** 300-350 lines

### Supporting Functions

- `_validate_enum_value()` — 5 lines
- `_sort_by_key()` — 3 lines
- `_store_large_content()` — 15 lines
- Constants (THRESHOLDS dict) — 10 lines

**Total Supporting:** 40 lines

### Final Estimate

- Core methods: 320 lines
- Supporting utilities: 40 lines
- Tests: 500 lines
- Documentation: 100 lines

**Total: ~960 lines**

---

**End of D-23: Required Converter Extensions**
