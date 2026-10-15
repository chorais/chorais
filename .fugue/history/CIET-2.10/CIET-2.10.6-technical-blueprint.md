# CIET-2.10.6 — Distributed Registry Activation
## Technical Blueprint

**Architect:** Zed  
**Date:** 2026-08-25  
**Version:** 1.0  
**Session Reference:** CIET-2.10.6-session-log.md

---

## 1. Distributed Registry Architecture Overview

### 1.1 Role in CIET-2.10.x Activation Sequence

CIET-2.10.6 extends CIET-2.10.5's multi-instance determinism to the **distributed registry layer**. While CIET-2.10.5 validated that multiple independent Sutarti instances produce identical execution outputs, CIET-2.10.6 validates that registry **state** can be propagated, merged, and validated across instances with deterministic guarantees.

**Critical transition:**
- CIET-2.10.5: Multiple instances, independent registries → identical execution output
- CIET-2.10.6: Multiple instances, shared registry state → identical registry hash

### 1.2 Registry Propagation Across Sutarti Nodes

Three-node architecture (Nodes A, B, C):

```
Node A (Primary)
  └─ Registry State (immutable, read at startup)
  └─ RuntimeRegistryHubBuilder (manages distribution)
     ├─ Generate Snapshot (canonical JSON)
     ├─ Serialize Snapshot
     └─ Transmit to B, C

Node B (Secondary)
  └─ Registry State (empty at startup)
  └─ Receive Snapshot (via HTTP)
  └─ Deserialize Snapshot (canonical JSON)
  └─ Apply Snapshot (deterministic merge)
  └─ Registry State (now matches A)

Node C (Secondary)
  └─ Registry State (empty at startup)
  └─ Receive Snapshot (via HTTP)
  └─ Deserialize Snapshot (canonical JSON)
  └─ Apply Snapshot (deterministic merge)
  └─ Registry State (now matches A)
```

### 1.3 Deterministic Registry Snapshot Semantics

A registry snapshot is a **canonical JSON representation** of all registry entries at a point in time:

```json
{
  "snapshot_id": "snap-2026-08-25-0001",
  "timestamp_iso": "2026-08-25T00:00:00Z",
  "registry_version": "1.0.0",
  "total_entries": 42,
  "entries": [
    {
      "id": "persona/canonical_01",
      "type": "persona",
      "version": "1.0.0",
      "hash": "sha256:abc123..."
    },
    {
      "id": "scena/bootstrap_01",
      "type": "scena",
      "version": "1.0.0",
      "hash": "sha256:def456..."
    }
  ],
  "snapshot_hash": "sha256:xyz789..."
}
```

**Determinism Rules:**
- Entries sorted by `id` (alphabetical)
- No filesystem-dependent ordering
- No runtime-dependent metadata
- Canonical JSON: `json.dumps(sort_keys=True, separators=(",", ":"), ensure_ascii=False)`
- Unicode normalized to NFC
- Timestamp included but not used for sorting/comparison
- Snapshot hash computed over deterministic entry order

### 1.4 Deterministic Registry Merge Semantics

When Node B receives snapshot from Node A:

**Case 1: Node B registry empty**
- Action: Apply all entries from snapshot
- Result: Node B registry == Node A registry
- Hash: Node B hash == Node A hash

**Case 2: Node B registry has local entries**
- Action: Merge Node B local entries with snapshot entries
- Rule: If entry IDs conflict, use snapshot version (A is source of truth)
- Result: Node B registry = merged state
- Hash: Verify merged hash deterministic

**Case 3: Conflict detected (same ID, different version)**
- Detection: Entry ID exists in both snapshot and local, versions differ
- Action: Use snapshot version (primary is authoritative)
- Resolution: Replace local entry with snapshot entry
- Result: Node B registry matches snapshot
- Hash: Verify deterministic

### 1.5 Deterministic Conflict Resolution Semantics

When merging conflicts are detected:

**Resolution Rules (applied identically on all nodes):**

1. **Same ID, different version:** Use snapshot version (primary authority)
2. **Same ID, same version, different metadata:** Sort by metadata field name, use first alphabetically
3. **Orphaned local entry (ID not in snapshot):** Keep local entry (no authority to remove)
4. **New snapshot entry (ID not in local):** Add to local registry

**Conflict Log (canonical order):**
```json
{
  "conflicts": [
    {
      "id": "persona/conflict_01",
      "type": "version_mismatch",
      "local_version": "1.0.0",
      "snapshot_version": "1.0.1",
      "resolution": "snapshot_version_applied"
    }
  ],
  "total_conflicts": 1,
  "resolution_status": "all_deterministic"
}
```

### 1.6 Real Multi-Process Orchestration Requirements

CIET-2.10.6 uses **real multi-process orchestration** across all registry operations:

- **Real Sutarti Processes:** Each node (A, B, C) runs real Sutarti instances on distinct ports (8001, 8002, 8003)
- **Real HTTP Calls:** Snapshot propagation via actual HTTP requests (/health, /registry/snapshot, /registry/apply)
- **Real Registry Loading:** Each instance loads real registry from disk at startup
- **Real Registry State:** No in-memory fakes or mock registries
- **Real Distributed Behavior:** All propagation, merging, and conflict resolution executed in real processes with inter-process communication

---

## 2. Deterministic Multi-Process Startup

### 2.1 Startup Ordering Rules

Nodes must start in deterministic sequence to ensure reproducible registry state:

**Sequential Startup Gate:**

```
T0: Start Node A
    └─ Startup complete, health check passes
    └─ Registry loaded from disk
    └─ READY state reached

T1: Wait for Node A READY (gate)
    └─ Poll Node A /health endpoint
    └─ Verify: { "status": "ready" }
    └─ Proceed when confirmed

T2: Start Node B
    └─ Startup complete, health check passes
    └─ Registry empty at startup
    └─ WAITING_FOR_SNAPSHOT state

T3: Wait for Node B WAITING_FOR_SNAPSHOT
    └─ Poll Node B /health endpoint
    └─ Verify: { "status": "waiting" }
    └─ Proceed when confirmed

T4: Start Node C
    └─ Startup complete, health check passes
    └─ Registry empty at startup
    └─ WAITING_FOR_SNAPSHOT state

T5: Wait for Node C WAITING_FOR_SNAPSHOT
    └─ Poll Node C /health endpoint
    └─ Verify: { "status": "waiting" }
    └─ Proceed when confirmed

T6: All nodes ready, begin propagation
```

### 2.2 PID Tracking and Process Management

Each process tracked by real PID:

```python
class NodeProcess:
    def __init__(self, node_id: str, port: int):
        self.node_id = node_id
        self.port = port
        self.pid = None
        self.process = None
    
    def start(self):
        self.process = subprocess.Popen(
            ["python", "-m", "sutari", "--port", str(self.port)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            preexec_fn=os.setsid  # Create process group
        )
        self.pid = self.process.pid
        self._wait_for_health()
    
    def _wait_for_health(self):
        # Poll /health endpoint until READY or timeout
        for attempt in range(30):
            try:
                resp = requests.get(f"http://localhost:{self.port}/health", timeout=1)
                if resp.json().get("status") == "ready":
                    return
            except:
                pass
            time.sleep(0.1)
        raise TimeoutError(f"Node {self.node_id} did not reach READY")
    
    def terminate(self):
        # Kill process group to ensure clean shutdown
        os.killpg(os.getpgid(self.pid), signal.SIGTERM)
        self.process.wait(timeout=5)
        self.pid = None
        self.process = None
```

### 2.3 Deterministic Process Cleanup

After each test run, processes cleaned up deterministically:

```python
def cleanup_all_nodes(nodes: dict):
    """Kill all nodes in reverse start order."""
    for node_id in ["C", "B", "A"]:  # Reverse order
        if node_id in nodes and nodes[node_id].pid:
            nodes[node_id].terminate()
            print(f"Node {node_id} (PID {nodes[node_id].pid}) terminated")
    
    # Verify all processes cleaned up
    for node_id in ["C", "B", "A"]:
        if node_id in nodes:
            try:
                os.waitpid(nodes[node_id].pid, os.WNOHANG)
            except:
                pass  # Already terminated
```

### 2.4 Drift Detection Rules for Multi-Process Startup

Drift occurs if:
- Node startup order varies across runs
- Node health check results differ
- Node state transitions non-deterministic
- Process PIDs vary (expected, not a drift indicator)
- Startup timing varies significantly

**Validation:** Compare startup logs (state transitions only, not PIDs/timestamps) across runs.

---

## 3. Deterministic Registry Snapshot Generation

### 3.1 Snapshot Generation Algorithm

On Node A, after startup and registry load:

```python
def generate_registry_snapshot() -> dict:
    """Generate deterministic registry snapshot."""
    
    # 1. Collect all registry entries
    entries = []
    for registry_type in ["persona", "scena", "provider"]:
        for entry in registry.get_all(registry_type):
            entries.append({
                "id": entry.id,
                "type": entry.type,
                "version": entry.version,
                "hash": entry.compute_hash()
            })
    
    # 2. Sort entries by ID (deterministic order)
    entries_sorted = sorted(entries, key=lambda e: e["id"])
    
    # 3. Construct snapshot with canonical structure
    snapshot = {
        "snapshot_id": f"snap-{datetime.utcnow().isoformat()}",
        "timestamp_iso": datetime.utcnow().isoformat() + "Z",
        "registry_version": "1.0.0",
        "total_entries": len(entries_sorted),
        "entries": entries_sorted,
        "snapshot_hash": None  # Computed after serialization
    }
    
    # 4. Serialize to canonical JSON
    snapshot_json = json.dumps(
        snapshot,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False
    )
    
    # 5. Normalize unicode to NFC
    snapshot_json_normalized = unicodedata.normalize("NFC", snapshot_json)
    
    # 6. Compute deterministic hash
    snapshot_hash = hashlib.sha256(
        snapshot_json_normalized.encode("utf-8")
    ).hexdigest()
    
    # 7. Add hash to snapshot and re-serialize
    snapshot["snapshot_hash"] = snapshot_hash
    final_snapshot_json = json.dumps(
        snapshot,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False
    )
    
    return {
        "snapshot": json.loads(final_snapshot_json),
        "snapshot_json": final_snapshot_json,
        "snapshot_hash": snapshot_hash
    }
```

### 3.2 Deterministic Snapshot Ordering Rules

**Entry Ordering:**
- All entries sorted by `id` field (string comparison, alphabetical)
- Type ordering (persona < provider < scena) for secondary sort
- Version ignored for ordering (all versions included in entry)

**Metadata Ordering:**
- Each entry's fields sorted alphabetically
- No runtime-dependent metadata (PIDs, timestamps, random IDs)
- Consistent field names across all runs

### 3.3 Deterministic Metadata Normalization

Snapshot metadata normalized for determinism:

```python
def normalize_snapshot_metadata(snapshot: dict) -> dict:
    """Normalize snapshot for deterministic comparison."""
    
    normalized = {
        "snapshot_id": snapshot["snapshot_id"],  # Keep for traceability
        "timestamp_iso": snapshot["timestamp_iso"],  # Keep for traceability
        "registry_version": snapshot["registry_version"],
        "total_entries": len(snapshot["entries"]),
        "entries": [],
        "snapshot_hash": snapshot.get("snapshot_hash")
    }
    
    # Normalize each entry
    for entry in snapshot["entries"]:
        normalized_entry = {
            "id": entry["id"],
            "type": entry["type"],
            "version": entry["version"],
            "hash": entry["hash"]
        }
        normalized["entries"].append(normalized_entry)
    
    return normalized
```

### 3.4 Drift Detection Rules for Snapshot Generation

Drift detected if:
- Snapshot hash differs across nodes running same snapshot generation
- Entry ordering varies
- Entry content differs (bytes mismatch)
- Metadata inconsistent
- Entry count differs

**Validation:** Run snapshot generation on all nodes independently, compare hashes.

---

## 4. Deterministic Registry Propagation

### 4.1 Propagation Algorithm

After snapshot generated on Node A:

```python
def propagate_snapshot_to_secondary(
    snapshot: dict,
    source_node: str,
    target_node: str,
    target_port: int
) -> dict:
    """Propagate snapshot from source to target node."""
    
    # 1. Serialize snapshot to canonical JSON
    snapshot_json = json.dumps(
        snapshot,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False
    )
    
    # 2. Normalize unicode
    snapshot_json_normalized = unicodedata.normalize("NFC", snapshot_json)
    
    # 3. Transmit via HTTP POST
    headers = {"Content-Type": "application/json"}
    response = requests.post(
        f"http://localhost:{target_port}/registry/apply",
        data=snapshot_json_normalized,
        headers=headers,
        timeout=10
    )
    
    # 4. Verify response
    if response.status_code != 200:
        raise RuntimeError(
            f"Failed to propagate to {target_node}: {response.text}"
        )
    
    # 5. Parse response (registry hash after application)
    result = response.json()
    
    return {
        "source_node": source_node,
        "target_node": target_node,
        "propagation_status": "success",
        "snapshot_hash": snapshot["snapshot_hash"],
        "applied_registry_hash": result.get("registry_hash")
    }
```

### 4.2 Deterministic Propagation Ordering

Snapshots propagated in sequential, deterministic order:

```
Step 1: Propagate A → B
  └─ Transmit snapshot
  └─ B applies snapshot
  └─ Verify B registry hash matches A

Step 2: Propagate A → C
  └─ Transmit snapshot
  └─ C applies snapshot
  └─ Verify C registry hash matches A
```

No concurrent propagation. Sequential ordering ensures determinism.

### 4.3 Deterministic Propagation Metadata Normalization

Propagation request/response normalized:

```python
def normalize_propagation_metadata(prop_result: dict) -> dict:
    """Normalize propagation metadata for comparison."""
    
    return {
        "source_node": prop_result["source_node"],
        "target_node": prop_result["target_node"],
        "propagation_status": prop_result["propagation_status"],
        "snapshot_hash_match": (
            prop_result["snapshot_hash"] == 
            prop_result.get("applied_registry_hash")
        )
    }
```

### 4.4 Drift Detection Rules for Propagation

Drift detected if:
- Propagation response differs across runs
- Applied registry hash differs on target node
- Propagation status inconsistent
- Request/response serialization varies

**Validation:** Compare propagation logs and registry hashes across runs.

---

## 5. Deterministic Registry Merge Semantics

### 5.1 Merge Algorithm

When Node B receives snapshot from Node A:

```python
def merge_registry_snapshot(
    local_registry: dict,
    snapshot: dict
) -> dict:
    """Merge snapshot with local registry deterministically."""
    
    # 1. Detect conflicts (same ID, different version)
    conflicts = []
    merged_entries = {}
    
    # Add all local entries first
    for entry in local_registry.get("entries", []):
        merged_entries[entry["id"]] = entry
    
    # 2. Merge snapshot entries
    for snapshot_entry in snapshot["entries"]:
        entry_id = snapshot_entry["id"]
        
        if entry_id in merged_entries:
            local_entry = merged_entries[entry_id]
            
            # Conflict: same ID, different version
            if local_entry["version"] != snapshot_entry["version"]:
                conflicts.append({
                    "id": entry_id,
                    "type": "version_mismatch",
                    "local_version": local_entry["version"],
                    "snapshot_version": snapshot_entry["version"],
                    "resolution": "snapshot_version_applied"
                })
                # Use snapshot version (primary authority)
                merged_entries[entry_id] = snapshot_entry
            # No conflict: same ID, same version
            else:
                # Already present, no action
                pass
        else:
            # New entry from snapshot
            merged_entries[entry_id] = snapshot_entry
    
    # 3. Sort merged entries by ID (deterministic order)
    entries_sorted = sorted(
        merged_entries.values(),
        key=lambda e: e["id"]
    )
    
    # 4. Construct merged registry
    merged_registry = {
        "registry_version": snapshot["registry_version"],
        "total_entries": len(entries_sorted),
        "entries": entries_sorted,
        "conflicts": conflicts,
        "merge_status": "complete"
    }
    
    return merged_registry
```

### 5.2 Deterministic Merge Ordering

Merge operations executed in deterministic sequence:

```
Step 1: Node B merges local + snapshot from A
  └─ Detect conflicts
  └─ Apply deterministic resolution rules
  └─ Result: Node B registry == A registry (or contains conflicts)

Step 2: Node C merges local + snapshot from A
  └─ Same merge logic as Node B
  └─ Result: Node C registry == A registry (or contains conflicts)
```

Both nodes apply identical merge logic independently, producing identical results.

### 5.3 Deterministic Conflict Resolution

When conflicts detected:

```python
def resolve_conflicts(
    conflicts: list,
    local_registry: dict,
    snapshot: dict
) -> dict:
    """Resolve conflicts deterministically."""
    
    resolved_registry = local_registry.copy()
    
    for conflict in conflicts:
        entry_id = conflict["id"]
        
        # Rule 1: Same ID, different version → use snapshot
        if conflict["type"] == "version_mismatch":
            snapshot_entry = next(
                e for e in snapshot["entries"]
                if e["id"] == entry_id
            )
            resolved_registry[entry_id] = snapshot_entry
        
        # Rule 2: Same ID, same version, different metadata
        # → use first field alphabetically
        elif conflict["type"] == "metadata_mismatch":
            # Compare field-by-field
            local_entry = resolved_registry[entry_id]
            snapshot_entry = next(
                e for e in snapshot["entries"]
                if e["id"] == entry_id
            )
            
            for field in sorted(local_entry.keys()):
                if field in snapshot_entry:
                    if local_entry[field] != snapshot_entry[field]:
                        # Use snapshot value
                        resolved_registry[entry_id][field] = snapshot_entry[field]
    
    return resolved_registry
```

**Key Principle:** Snapshot version is authoritative. Local entries overridden in favor of snapshot unless explicitly orphaned.

---

## 6. Real Multi-Process Execution Requirements

### 6.1 Why Mocks/Stubs/Simulations Are Forbidden

CIET-2.10.6 must execute with **real Sutarti processes** running **real Chorais registries**, because:

**Reason 1: Determinism Validation Requires Real Behavior**
- Mock HTTP responses cannot reproduce real network behavior (latency, buffering, ordering)
- Simulated registries cannot reproduce real registry mutation patterns
- Mocked process startup cannot capture real startup variance
- If we validate determinism against mocks, we're not validating the real system

**Reason 2: Distributed System Complexity**
- Real processes have independent memory spaces (no shared state issues)
- Real HTTP calls have network serialization overhead (must be included in timing/hash)
- Real process startup has subprocess overhead (must be captured in test)
- Mocks hide this complexity, reducing confidence in real deployments

**Reason 3: Drift Detection Requires Real Behavior**
- Real processes can exhibit non-deterministic startup ordering (race conditions)
- Real network can exhibit out-of-order delivery (must be handled)
- Real registry loading can have filesystem ordering issues (must be found)
- Mocks cannot surface these real issues

**Reason 4: Registry Propagation Has Real Constraints**
- Real HTTP serialization adds bytes (affects hash if not canonical)
- Real subprocess communication has latency and buffering
- Real process cleanup requires signal handling
- Mocks cannot validate these constraints

### 6.2 Real HTTP Call Requirements

All registry propagation via actual HTTP:

```python
def propagate_via_http(
    snapshot_json: str,
    target_port: int,
    timeout: int = 10
) -> dict:
    """Make REAL HTTP call to target node."""
    
    # No mocking, no stubbing
    response = requests.post(
        f"http://localhost:{target_port}/registry/apply",
        data=snapshot_json,
        headers={"Content-Type": "application/json"},
        timeout=timeout
    )
    
    # Validate response
    response.raise_for_status()
    
    # Return real response
    return response.json()
```

**Requirements:**
- HTTP calls go to real Sutarti processes
- Timeouts enforced (no infinite waits)
- Response status codes checked
- Response parsing done on real JSON

### 6.3 Real Process Orchestration

All process management via `subprocess.Popen`:

```python
def spawn_real_sutarti_process(
    node_id: str,
    port: int
) -> subprocess.Popen:
    """Spawn REAL Sutarti process on specified port."""
    
    # No mocking, no in-memory server
    process = subprocess.Popen(
        [
            sys.executable,
            "-m", "sutari.launcher",
            "--port", str(port),
            "--registry", f"registries/{node_id}.json"
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        preexec_fn=os.setsid  # Process group
    )
    
    # Wait for real startup
    _wait_for_health(port, timeout=10)
    
    return process
```

**Requirements:**
- Real process (not in-memory mock)
- Real subprocess.Popen (not fake process object)
- Real PID tracking
- Real signal handling for cleanup

### 6.4 Real Distributed Behavior Validation

Validate real distributed behavior:

```python
def validate_real_distributed_behavior(
    run_data: dict
) -> dict:
    """Validate real distributed behavior against test rules."""
    
    validations = {
        "startup_deterministic": True,
        "propagation_deterministic": True,
        "merge_deterministic": True,
        "hashing_deterministic": True,
        "process_cleanup_deterministic": True
    }
    
    # 1. Startup validation: all nodes started in correct order
    startup_order = run_data.get("startup_order", [])
    if startup_order != ["A", "B", "C"]:
        validations["startup_deterministic"] = False
    
    # 2. Propagation validation: all snapshots propagated successfully
    for prop in run_data.get("propagations", []):
        if prop["propagation_status"] != "success":
            validations["propagation_deterministic"] = False
    
    # 3. Merge validation: all registries merged identically
    hashes = run_data.get("registry_hashes", {})
    if len(set(hashes.values())) > 1:
        validations["merge_deterministic"] = False
    
    # 4. Hash validation: all hashes consistent
    if len(set(hashes.values())) > 1:
        validations["hashing_deterministic"] = False
    
    # 5. Cleanup validation: all processes terminated
    cleanup_status = run_data.get("cleanup_status", {})
    for node_id, status in cleanup_status.items():
        if status != "terminated":
            validations["process_cleanup_deterministic"] = False
    
    return validations
```

---

## 7. Expected Artefacts

CIET-2.10.6 MUST produce three artefact files:

### 7.1 distributed-registry-activation-report.md

**File:** `conversation_history/CIET-2.10/distributed-registry-activation-report.md`

**Purpose:** Executive summary of distributed registry validation

**Content:**
```markdown
# Distributed Registry Activation Report

## Session Metadata
- Session ID: CIET-2.10.6-2026-08-25
- Date: 2026-08-25
- Execution Duration: X seconds
- Runs Executed: 3

## Node Configuration
- Node A (Primary): port 8001
- Node B (Secondary): port 8002
- Node C (Secondary): port 8003

## Determinism Results

### Snapshot Generation Determinism
- Node A snapshots: 3
- All snapshot hashes identical: YES
- Hash: sha256:abc123...

### Snapshot Propagation Determinism
- A→B propagation successful: YES
- A→C propagation successful: YES
- Registry hash after B application: sha256:def456...
- Registry hash after C application: sha256:def456...
- Hashes match: YES

### Conflict Detection Determinism
- Conflict scenario: version_mismatch on "persona/conflict_01"
- Conflicts detected on Node B: 1
- Conflicts detected on Node C: 1
- Conflict lists identical: YES

### Conflict Resolution Determinism
- Conflict resolution applied on Node B: YES
- Conflict resolution applied on Node C: YES
- Resolved registry hash (Node B): sha256:ghi789...
- Resolved registry hash (Node C): sha256:ghi789...
- Hashes match: YES

### Canonical Hash Determinism
- Final registry hash (Node A): sha256:xyz789...
- Final registry hash (Node B): sha256:xyz789...
- Final registry hash (Node C): sha256:xyz789...
- All hashes match: YES

## Test Run Patterns

### Run 1: Snapshot Propagation
- Status: PASS
- Snapshot hash: sha256:abc123...
- Registry hash (A): sha256:xyz789...
- Registry hash (B): sha256:xyz789...
- Registry hash (C): sha256:xyz789...

### Run 2: Conflict Resolution
- Status: PASS
- Conflicts detected: 1
- Conflict resolution status: deterministic
- Resolved registry hash (A): sha256:xyz789...
- Resolved registry hash (B): sha256:xyz789...
- Resolved registry hash (C): sha256:xyz789...

### Run 3: Multi-Run Consistency
- Status: PASS
- Run 1 hash: sha256:xyz789...
- Run 2 hash: sha256:xyz789...
- Run 3 hash: sha256:xyz789...
- All match: YES

## Statistics
- Total registry entries: 42
- Total propagations: 2 (A→B, A→C)
- Total conflicts simulated: 1
- Conflict resolution success rate: 100%
- Overall determinism: ZERO_DRIFT

## Consistency Verification
- Snapshot hashes: MATCH
- Propagated registry hashes: MATCH
- Conflict detection consistency: DETERMINISTIC
- Resolved registry hashes: MATCH
- Canonical hashes: MATCH

## Final Verdict
**Status:** ACCEPTED
**Determinism:** ZERO_DRIFT
**Conclusion:** Distributed registry activation validated. Registry propagation and merging are fully deterministic across 3+ nodes.
```

### 7.2 distributed-registry-manifest.md

**File:** `conversation_history/CIET-2.10/distributed-registry-manifest.md`

**Purpose:** Technical manifest of registry state across all nodes

**Content:**
```markdown
# Distributed Registry Manifest

## Registry Snapshots

### Node A Snapshot (Primary)
- Snapshot ID: snap-2026-08-25-0001
- Registry Version: 1.0.0
- Total Entries: 42
- Entries (sorted by ID):
  - persona/canonical_01: hash=sha256:abc123...
  - scena/bootstrap_01: hash=sha256:def456...
  - ... (40 more entries)
- Snapshot Hash: sha256:abc123...

### Node B Registry (After Propagation)
- Total Entries: 42
- Registry Hash: sha256:xyz789...
- Merge Status: SUCCESS
- Conflicts Detected: 0
- Entries Identical to Node A: YES

### Node C Registry (After Propagation)
- Total Entries: 42
- Registry Hash: sha256:xyz789...
- Merge Status: SUCCESS
- Conflicts Detected: 0
- Entries Identical to Node A: YES

## Conflict Resolution Log

### Conflict 1
- ID: persona/conflict_01
- Type: version_mismatch
- Local Version: 1.0.0
- Snapshot Version: 1.0.1
- Resolution: snapshot_version_applied
- Status: RESOLVED

## Hash Verification

| Node | Snapshot Hash | Propagated Hash | Resolved Hash | Final Hash |
|------|---|---|---|---|
| A | sha256:abc123... | sha256:abc123... | sha256:xyz789... | sha256:xyz789... |
| B | N/A | sha256:abc123... | sha256:xyz789... | sha256:xyz789... |
| C | N/A | sha256:abc123... | sha256:xyz789... | sha256:xyz789... |

All hashes identical: YES
```

### 7.3 distributed-registry-drift-report.md

**File:** `conversation_history/CIET-2.10/distributed-registry-drift-report.md`

**Purpose:** Drift detection analysis across 3 runs

**Content:**
```markdown
# Distributed Registry Drift Report

## Drift Detection Summary
- Runs Executed: 3
- Drift Detected: NO
- Determinism Status: ZERO_DRIFT

## Run-by-Run Analysis

### Run 1: Snapshot Propagation
- Node A snapshot hash: sha256:abc123...
- Node B registry hash: sha256:xyz789...
- Node C registry hash: sha256:xyz789...
- All hashes match: YES
- Drift Score: 0

### Run 2: Conflict Resolution
- Node A snapshot hash: sha256:abc123...
- Node B registry hash: sha256:xyz789...
- Node C registry hash: sha256:xyz789...
- Conflicts detected (B): 1
- Conflicts detected (C): 1
- Conflict lists identical: YES
- Drift Score: 0

### Run 3: Multi-Run Consistency
- Node A snapshot hash: sha256:abc123...
- Node B registry hash: sha256:xyz789...
- Node C registry hash: sha256:xyz789...
- All hashes match: YES
- Drift Score: 0

## Cross-Run Hash Comparison

| Component | Run 1 | Run 2 | Run 3 | Match |
|-----------|-------|-------|-------|-------|
| Snapshot Hash | sha256:abc123... | sha256:abc123... | sha256:abc123... | YES |
| Node B Registry Hash | sha256:xyz789... | sha256:xyz789... | sha256:xyz789... | YES |
| Node C Registry Hash | sha256:xyz789... | sha256:xyz789... | sha256:xyz789... | YES |
| Conflict List (B) | [1 conflict] | [1 conflict] | [1 conflict] | YES |
| Conflict List (C) | [1 conflict] | [1 conflict] | [1 conflict] | YES |

## Drift Detection Methodology

All hashes computed using canonical JSON serialization:
- Keys sorted alphabetically
- Separators: (",", ":")
- Unicode normalized to NFC
- Timestamps included but not used for ordering

## Conclusion
No drift detected across any component or run. Distributed registry activation is fully deterministic.
```

---

## 8. Edge Cases

### 8.1 Snapshot Drift

**Scenario:** Registry snapshots generated at different times produce different hashes.

**Root Cause:** Non-deterministic entry ordering, non-canonical JSON, timestamp variance.

**Test:** Generate snapshot on all nodes independently, compare hashes.

**Expected:** Hashes identical despite independent generation.

**Validation Rule:** If hashes diverge, snapshot generation is non-deterministic.

### 8.2 Propagation Drift

**Scenario:** Snapshot propagated to Node B produces different registry hash than Node C.

**Root Cause:** Propagation ordering variance, deserialization differences, merge logic inconsistency.

**Test:** Propagate same snapshot to B and C, compare registry hashes.

**Expected:** Registry hashes identical on B and C.

**Validation Rule:** If hashes diverge, propagation is non-deterministic.

### 8.3 Merge Drift

**Scenario:** Merging same snapshot with different local registries produces different results.

**Root Cause:** Merge ordering variance, conflict resolution logic inconsistency.

**Test:** Introduce conflicts on B and C, merge snapshot identically on both.

**Expected:** Merged registries identical.

**Validation Rule:** If merged hashes diverge, merge logic is non-deterministic.

### 8.4 Conflict Resolution Drift

**Scenario:** Same conflict resolved differently on Node B vs Node C.

**Root Cause:** Resolution rules not applied consistently, alphabetical ordering not respected, version comparison inconsistent.

**Test:** Introduce same conflict on B and C, apply resolution rules.

**Expected:** Both nodes apply same resolution, produce identical registry state.

**Validation Rule:** If resolved registries differ, conflict resolution is non-deterministic.

### 8.5 Canonical Hash Drift

**Scenario:** Identical registry hashed to different values on different nodes.

**Root Cause:** JSON serialization variance, unicode normalization inconsistent, entry ordering differs.

**Test:** Compute hash independently on A, B, C for identical registry.

**Expected:** Hashes identical despite independent computation.

**Validation Rule:** If hashes diverge, canonical hashing is non-deterministic.

### 8.6 Multi-Process Startup Drift

**Scenario:** Process startup order varies across runs.

**Root Cause:** No sequential gating, concurrent process startup, race conditions.

**Test:** Run startup sequence 3 times, capture startup logs.

**Expected:** Startup order identical: A→B→C every run.

**Validation Rule:** If startup order diverges, startup logic is non-deterministic.

---

## 9. Risk Analysis

### 9.1 Technical Risks

**Risk 1: Registry Snapshot Format Instability**
- **Severity:** HIGH
- **Description:** Registry snapshot format may change between versions, breaking compatibility
- **Mitigation:** Lock registry version at 1.0.0 for CIET-2.10.6; defer versioning to future tranches
- **Validation:** Verify all nodes report identical registry version

**Risk 2: HTTP Serialization Variance**
- **Severity:** MEDIUM
- **Description:** HTTP request/response serialization may vary across platforms or Python versions
- **Mitigation:** Use canonical JSON (sorted keys, consistent separators); validate request/response bytes
- **Validation:** Compare raw HTTP request/response bytes across runs

**Risk 3: Process Cleanup Incomplete**
- **Severity:** MEDIUM
- **Description:** Processes not fully terminated, leaving zombie processes or resource leaks
- **Mitigation:** Use process groups with SIGTERM; verify PIDs terminated before next test
- **Validation:** Check process table after cleanup; verify all ports released

### 9.2 Determinism Risks

**Risk 4: Floating-Point Precision in Timestamps**
- **Severity:** MEDIUM
- **Description:** Timestamps may include microseconds, causing hash variance
- **Mitigation:** Use ISO 8601 format (seconds only); exclude from hash computation
- **Validation:** Verify timestamp format consistent across all runs

**Risk 5: Dictionary Iteration Order (Python <3.7)**
- **Severity:** LOW (Python 3.7+ has deterministic dict ordering)
- **Description:** Dictionary iteration order non-deterministic on older Python versions
- **Mitigation:** Explicitly sort all entries; use ordered JSON serialization
- **Validation:** Verify Python 3.7+ in use; confirm sorted_keys=True in json.dumps

**Risk 6: Unicode Normalization Variance**
- **Severity:** MEDIUM
- **Description:** Unicode normalization (NFC vs NFD) may produce different strings
- **Mitigation:** Enforce NFC normalization on all strings before hashing
- **Validation:** Verify unicodedata.normalize("NFC") called on all JSON strings

### 9.3 Distributed System Risks

**Risk 7: Network Partition**
- **Severity:** MEDIUM
- **Description:** Nodes become disconnected; propagation fails or times out
- **Mitigation:** Use timeout/retry; verify propagation status; fail test if propagation incomplete
- **Validation:** Monitor propagation logs; verify all nodes connected before/after test

**Risk 8: Node Startup Race Condition**
- **Severity:** HIGH
- **Description:** Nodes start concurrently; startup order non-deterministic
- **Mitigation:** Sequential startup gate (wait for Node A READY before starting B)
- **Validation:** Log startup order; verify order matches expected sequence

**Risk 9: Concurrent Merge Operations**
- **Severity:** HIGH
- **Description:** Multiple nodes merge concurrently; merge operations interfere
- **Mitigation:** Sequential merge (merge on B, then C); no concurrent operations
- **Validation:** Log merge order; verify no concurrent merges

### 9.4 Drift Amplification Risks

**Risk 10: Snapshot → Propagation → Merge Cascade**
- **Severity:** HIGH
- **Description:** Small snapshot drift amplified through propagation/merge, causing large registry divergence
- **Mitigation:** Validate each stage independently (snapshot, propagation, merge)
- **Validation:** Compare hashes after each stage; detect divergence early

**Risk 11: Conflict Resolution Cascades**
- **Severity:** HIGH
- **Description:** One conflict resolution error cascades to multiple nodes, amplifying drift
- **Mitigation:** Apply deterministic resolution rules consistently; validate resolution on each node
- **Validation:** Log resolution on each node; verify all nodes apply same rules

**Risk 12: Hash Mismatch Late Detection**
- **Severity:** MEDIUM
- **Description:** Hash mismatch not detected until final verification, hiding intermediate drift
- **Mitigation:** Validate hashes after each major operation (snapshot, propagation, merge)
- **Validation:** Generate hash validation report at each stage

---

## 10. Architectural Commentary

### 10.1 Strengths of the Design

**Strength 1: Immutable Registry Propagation**
- Registries don't mutate during propagation; this simplifies consistency
- Snapshot is frozen; mutations on primary don't affect propagated snapshots
- Strong guarantee: what's propagated is what's hashed

**Strength 2: Canonical JSON Foundation**
- Deterministic serialization is proven method for distributed consistency
- All major databases/systems use canonical formats
- Sorted keys + unicode normalization + consistent separators = reproducible hashes

**Strength 3: Sequential Processing**
- No concurrent operations; no race conditions
- Startup gates ensure deterministic ordering
- Propagation sequential (A→B, A→C, never concurrent)
- Merge sequential (B first, then C)
- **Result:** Reproducible behavior; easy to debug

**Strength 4: Explicit Conflict Resolution**
- No implicit timestamp-based resolution (would be non-deterministic)
- Explicit rules (snapshot version authoritative) applied consistently
- Rules logged and auditable
- **Result:** Clear semantics; predictable outcomes

### 10.2 Fragile Aspects

**Fragility 1: Primary Node as Single Source of Truth**
- If Node A snapshot is corrupted, all secondary nodes inherit corruption
- No validation that snapshot is "correct" (only that it's deterministic)
- Risk: Deterministic bad state
- **Mitigation (CIET-2.10.7):** Add checksums; validate snapshot integrity

**Fragility 2: No Asynchronous Propagation**
- All propagations must complete synchronously
- If propagation to B takes 10s and C takes 1s, system waits for both
- No graceful degradation if secondary node unreachable
- **Mitigation (Future):** Implement eventual consistency with retries

**Fragility 3: Conflict Resolution Always Favors Primary**
- If primary snapshot has stale entries, secondaries inherit staleness
- No mechanism to dispute or override primary
- Assumes primary is always correct
- **Mitigation (CIET-2.10.7):** Add voting/quorum semantics

**Fragility 4: Registry Version Pinning**
- Registries must be exactly version 1.0.0
- No schema evolution during propagation
- Complicates future upgrades
- **Mitigation (Future):** Implement version-aware merge logic

### 10.3 Improvements for Future Tranches

**Improvement 1: Checksum Validation**
- Add checksum to each registry entry
- Validate checksum during propagation
- Detect corruption early
- **Target Tranche:** CIET-2.10.7 or CIET-3.1

**Improvement 2: Quorum-Based Conflict Resolution**
- Don't assume primary is always right
- Require 2/3 node agreement for conflict resolution
- Implement Byzantine fault tolerance
- **Target Tranche:** CIET-3.2 or later

**Improvement 3: Asynchronous Propagation with Retries**
- Allow propagation to fail gracefully
- Retry with exponential backoff
- Implement eventual consistency
- **Target Tranche:** CIET-2.10.7 or CIET-3.1

**Improvement 4: Dynamic Node Discovery**
- Don't hardcode node addresses
- Implement service discovery (DNS or registry)
- Allow nodes to join/leave dynamically
- **Target Tranche:** CIET-3.0+

### 10.4 Deferred to CIET-2.10.7 (Presence & Observability Surface)

**Observability Enhancements:**
- Distributed tracing for snapshot propagation
- Metrics: propagation latency, merge conflicts, hash divergence
- Alerts: propagation timeout, hash mismatch, conflict resolution failure
- Logging: detailed logs for each propagation/merge operation

**Presence Enhancements:**
- Node status reporting (/health endpoint extensions)
- Heartbeat mechanism for node liveness
- Node discovery and registry (which nodes are online)

### 10.5 Required for CIET-2.10.CLEAN (Simulation Removal & Retest)

**Post-CIET-2.10.6 Cleanup Tranche:**

After CIET-2.10.6 completes, a cleanup tranche `CIET-2.10.CLEAN` must be scheduled:

```
CIET-2.10.CLEAN — Simulation Removal & Retest

Purpose: Remove any simulated/mocked tests from CIET-2.10.3 → CIET-2.10.6

Actions:
1. Audit all CIET-2.10.x test files for simulations/mocks
2. Identify tests that fake HTTP responses, mock processes, or simulate registries
3. Replace simulations with real execution tests
4. Re-run all affected tranches with real Sutarti processes
5. Verify ZERO_DRIFT across all real execution runs
6. Generate cleanup report

Expected Outcome:
- 100% real execution across all CIET-2.10.x tranches
- No simulated tests remaining
- Full confidence in real-world deployment
```

**Rationale:** Real execution validation requires real processes and real HTTP calls. Simulated tests reduce confidence. CIET-2.10.CLEAN ensures all validation is grounded in reality.

---

## Summary

CIET-2.10.6 activates the distributed registry layer for Chorais + Sutarti. It validates that registry snapshots can be generated, propagated, merged, and resolved with **deterministic guarantees across 3+ nodes**. The architecture leverages immutable propagation, canonical JSON, sequential processing, and explicit conflict resolution to achieve determinism. Real Sutarti processes, real HTTP calls, and real distributed behavior validation ground the test in production reality. Three artefacts (Report, Manifest, Drift Report) provide comprehensive proof of determinism. Edge cases and risks are systematically addressed. The design is strong in simplicity and determinism, but fragile in fault tolerance and scalability; improvements are deferred to CIET-2.10.7 and future tranches.

---

**Blueprint Version:** 1.0  
**Date Completed:** 2026-08-25  
**Architect:** Zed  
**Validation Status:** Ready for Unified Execution Implementation
