# CIET-2.10.CLEAN — Simulation Removal & Retest
## Technical Blueprint

**Architect:** Zed  
**Date:** 2026-08-26  
**Version:** 1.0  
**Session Reference:** CIET-2.10.CLEAN-session-log.md

---

## 1. CIET-2.10.CLEAN Architecture Overview

### 1.1 Role in CIET-2.10.x

CIET-2.10.CLEAN is a **corrective cleanup tranche** that bridges the gap between proof-of-concept validation (CIET-2.10.3 through CIET-2.10.7) and production readiness.

**Critical Distinction:**
- CIET-2.10.3 through CIET-2.10.7: Deterministic simulation patterns validated logic and determinism guarantees
- CIET-2.10.CLEAN: Real process execution validates that patterns work in production environment
- CIET-2.10.ALIGN: Audit verifies implementation completeness and DECOR alignment

### 1.2 Why Simulation Removal is Required

**Limitation of Simulations:**
- Simulated processes cannot capture real process scheduling variance
- Simulated registry propagation cannot validate real HTTP serialization
- Simulated heartbeats cannot reproduce real network latency
- Simulated orchestration cannot test real signal handling and cleanup
- Simulated behavior cannot prove production readiness

**Production Reality Gaps:**
- Real Sutarti processes have startup/shutdown overhead
- Real HTTP communication has serialization/deserialization costs
- Real process lifecycle has signal handling complexity
- Real distributed systems have failure modes (timeouts, network errors)
- Real determinism must account for all variance sources

### 1.3 How Real Execution Replaces Simulated Behaviour

**Simulation → Real Execution Mapping:**

```
CIET-2.10.3 (Local Execution Test Suite)
├─ Simulated: In-memory Chorais execution harness
└─ Real: subprocess.Popen spawning real Sutarti + Chorais
   └─ Validates real execution stack

CIET-2.10.4 (Sutarti Single-Instance Wrapper)
├─ Simulated: Mock HTTP endpoints (/health, /execute)
└─ Real: Real HTTP calls to spawned Sutarti instance
   └─ Validates real HTTP layer

CIET-2.10.5 (Multi-Instance Sutarti)
├─ Simulated: In-memory multi-instance orchestration
└─ Real: subprocess.Popen spawning 3 real instances (A, B, C)
   └─ Validates real distributed orchestration

CIET-2.10.6 (Distributed Registry Activation)
├─ Simulated: In-memory registry snapshots + mock propagation
└─ Real: Real registry snapshot HTTP propagation + merge
   └─ Validates real registry state synchronization

CIET-2.10.7 (Presence & Observability Surface)
├─ Simulated: Synthetic heartbeat/health/telemetry
└─ Real: Real heartbeat emission + health computation + telemetry collection
   └─ Validates real observability layer
```

### 1.4 How Corrected Execution Prepares for CIET-2.10.ALIGN

**CIET-2.10.ALIGN Requirements:**
- Accurate DECOR vs Implementation comparison requires real execution data
- Simulation-based execution cannot be compared to DECOR's real-world assumptions
- Real execution generates genuine artefacts for audit

**Preparation Artifacts:**
- Session logs appended with real execution results
- Artefacts regenerated from real execution
- ZERO_DRIFT validation based on real behavior
- Acceptance criteria verified with real data

---

## 2. Simulation Identification Rules

### 2.1 How to Detect Simulated Tests

**Pattern 1: Synthetic Data Generation**
```python
# SIMULATED (WRONG)
def generate_test_results():
    return {"execution_count": 100, "success_rate": 0.98}

# REAL (CORRECT)
def run_real_execution():
    result = subprocess.run(["sutari", "execute", ...])
    return parse_execution_result(result)
```

**Pattern 2: In-Memory Mocking**
```python
# SIMULATED (WRONG)
class MockSutariInstance:
    def health(self): return {"status": "healthy"}

# REAL (CORRECT)
response = requests.get("http://localhost:8001/health")
health = response.json()
```

**Pattern 3: Deterministic Without Real Variance**
```python
# SIMULATED (WRONG)
heartbeats = [
    {"node": "A", "timestamp": fixed_time},
    {"node": "B", "timestamp": fixed_time}
]

# REAL (CORRECT)
heartbeats = collect_real_heartbeats_from_running_nodes()
# arrival times naturally vary
```

### 2.2 How to Detect Mocks, Stubs, Fake Responses

**Detection Indicators:**
1. Function names containing "mock", "fake", "stub", "synthetic"
2. Data hardcoded in test files (not collected at runtime)
3. No subprocess.Popen calls (no real process spawning)
4. No requests.post/get calls (no real HTTP)
5. No socket binding (no real port usage)
6. No signal handling (no real process signals)
7. Test data described as "simulated", "deterministic fixture", "synthetic"

**Grep Patterns to Find Simulations:**
```bash
grep -r "Mock\|Fake\|Stub\|synthetic\|hardcoded\|in-memory" \
  test_ciet_2_10_*.py | grep -v "# Real"
```

### 2.3 How to Detect Simulated Distributed Behaviour

**Distributed Simulation Indicators:**
- No inter-process communication (IPC)
- No network calls between "nodes"
- "Nodes" sharing in-memory data structures
- No port binding validation
- No PID tracking across processes
- No process cleanup between runs
- Startup/shutdown happens instantly (no real timing)

### 2.4 How to Detect Simulated Registry Behaviour

**Registry Simulation Indicators:**
- Registry snapshots generated without real filesystem I/O
- No HTTP transmission of snapshots
- Merge operations on in-memory dictionaries
- No actual JSON serialization/deserialization round-trip
- No hash computation after real network transmission

### 2.5 How to Detect Simulated Observability Behaviour

**Observability Simulation Indicators:**
- Heartbeats generated without real process lifecycle
- Health scores hardcoded (not computed from actual state)
- Telemetry invented (not collected from execution)
- No real network communication of observability snapshots
- Aggregation done on synthetic data

---

## 3. Simulation Removal Rules

### 3.1 Safe Removal Procedure

**Step 1: Identify Simulation Scope**
```python
# Review file for all simulations before removal
# Example: test_ciet_2_10_3_execution.py
#
# Simulations found:
#   - ChorisAusExecutionHarness (in-memory)
#   - SyntheticExecutionResults (synthetic data)
#   - MockRegistryLoader (no filesystem)
```

**Step 2: Preserve Test Structure**
- Keep test class names and methods
- Preserve test docstrings and intent
- Maintain test organization
- Keep acceptance criteria markers

**Step 3: Remove Only Simulated Logic**
```python
# BEFORE (simulated)
class LocalExecutionTest(unittest.TestCase):
    def test_deterministic_execution(self):
        harness = ChorisAusExecutionHarness()  # REMOVE THIS
        result = harness.execute()  # REMOVE THIS
        self.assertEqual(result["status"], "pass")

# AFTER (real)
class LocalExecutionTest(unittest.TestCase):
    def test_deterministic_execution(self):
        process = subprocess.Popen([...])  # ADD REAL PROCESS
        result = self.collect_real_execution_result(process)  # ADD REAL COLLECTION
        self.assertEqual(result["status"], "pass")
        process.terminate()  # ADD CLEANUP
```

### 3.2 How to Remove Simulated Fixtures

**Fixture Removal Pattern:**
```python
# BEFORE (mock fixture)
@fixtures.synthetic_execution_results()
def test_execution(self):
    # uses mock results
    pass

# AFTER (real fixture)
def test_execution(self):
    # spawn real process
    process = self.spawn_sutari_instance()
    # collect real results
    results = self.run_real_execution(process)
    # cleanup
    self.kill_process(process)
```

### 3.3 How to Remove Simulated Responses

**Response Removal Pattern:**
```python
# BEFORE (fake response)
def get_health_status():
    return {
        "status": "healthy",  # fake
        "timestamp": FIXED_TIME  # fake
    }

# AFTER (real response)
def get_health_status(node_port):
    response = requests.get(f"http://localhost:{node_port}/health")
    return response.json()  # real HTTP response
```

### 3.4 How to Remove Simulated Distributed Behaviour

**Distributed Behaviour Removal:**
```python
# BEFORE (simulated multi-node)
class MultiInstanceTest(unittest.TestCase):
    def test_multi_node(self):
        nodes = {
            "A": MockNode("A"),
            "B": MockNode("B"),
            "C": MockNode("C")
        }
        # nodes share memory

# AFTER (real multi-node)
class MultiInstanceTest(unittest.TestCase):
    def test_multi_node(self):
        node_a = subprocess.Popen([...port 8001...])
        node_b = subprocess.Popen([...port 8002...])
        node_c = subprocess.Popen([...port 8003...])
        # nodes communicate via HTTP
        self.cleanup_processes([node_a, node_b, node_c])
```

### 3.5 How to Remove Simulated Registry Behaviour

**Registry Behaviour Removal:**
```python
# BEFORE (simulated snapshot propagation)
def propagate_snapshot():
    self.remote_registry = self.local_registry.copy()

# AFTER (real snapshot propagation)
def propagate_snapshot():
    snapshot_json = json.dumps(self.local_registry, sort_keys=True)
    response = requests.post(
        "http://localhost:8002/registry/apply",
        data=snapshot_json
    )
    remote_hash = response.json()["registry_hash"]
    local_hash = compute_registry_hash(self.local_registry)
    assert remote_hash == local_hash
```

### 3.6 How to Remove Simulated Observability Behaviour

**Observability Behaviour Removal:**
```python
# BEFORE (synthetic heartbeats)
def emit_heartbeat():
    return {
        "node": "A",
        "sequence": synthetic_sequence,
        "status": "alive"
    }

# AFTER (real heartbeats from running process)
def emit_heartbeat(node_process):
    response = requests.get(f"http://localhost:{node_process.port}/heartbeat/latest")
    return response.json()
```

---

## 4. Real Execution Replacement Rules

### 4.1 How to Replace Simulations with Real Sutarti Processes

**Real Process Spawning Pattern:**
```python
def spawn_sutari_instance(node_id: str, port: int) -> subprocess.Popen:
    """Spawn real Sutarti process."""
    process = subprocess.Popen(
        [
            sys.executable,
            "-m", "sutari.launcher",
            f"--port={port}",
            f"--node-id={node_id}"
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        preexec_fn=os.setsid  # Process group for cleanup
    )
    
    # Wait for startup
    self._wait_for_startup(port, timeout=10)
    
    return process

def _wait_for_startup(self, port: int, timeout: int):
    """Wait for Sutarti to become healthy."""
    start_time = time.time()
    while time.time() - start_time < timeout:
        try:
            response = requests.get(f"http://localhost:{port}/health")
            if response.status_code == 200:
                return
        except:
            pass
        time.sleep(0.1)
    raise TimeoutError(f"Sutarti startup timeout on port {port}")
```

### 4.2 How to Replace Simulations with Real Chorais Execution Paths

**Real Chorais Execution Pattern:**
```python
def run_real_chorais_execution(process: subprocess.Popen) -> dict:
    """Execute real Chorais workflow on Sutarti instance."""
    port = extract_port_from_process(process)
    
    # POST execution request to real Sutarti
    response = requests.post(
        f"http://localhost:{port}/execute",
        json={
            "workflow": "test_workflow",
            "version": "1.0.0"
        }
    )
    
    if response.status_code != 200:
        raise RuntimeError(f"Execution failed: {response.text}")
    
    return response.json()
```

### 4.3 How to Replace Simulations with Real Ports

**Real Port Binding Validation:**
```python
def validate_port_available(port: int) -> bool:
    """Check if port is available for binding."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(("127.0.0.1", port))
    sock.close()
    return result != 0  # 0 = connected (in use), != 0 = available

def release_port(port: int, timeout: int = 5):
    """Force release of stuck port."""
    # Kill any process using port
    os.system(f"lsof -i :{port} | grep LISTEN | awk '{{print $2}}' | xargs kill -9")
    time.sleep(timeout)
```

### 4.4 How to Replace Simulations with Real Distributed Registry Behaviour

**Real Registry Propagation Pattern:**
```python
def propagate_registry_snapshot(source_port: int, target_port: int):
    """Real registry snapshot propagation via HTTP."""
    
    # 1. Generate snapshot on source
    source_response = requests.get(f"http://localhost:{source_port}/registry/snapshot")
    snapshot = source_response.json()
    
    # 2. Serialize to canonical JSON
    snapshot_json = json.dumps(snapshot, sort_keys=True, separators=(",", ":"))
    snapshot_normalized = unicodedata.normalize("NFC", snapshot_json)
    
    # 3. Transmit to target
    target_response = requests.post(
        f"http://localhost:{target_port}/registry/apply",
        data=snapshot_normalized,
        headers={"Content-Type": "application/json"}
    )
    
    # 4. Verify hash on target
    target_hash = target_response.json()["registry_hash"]
    source_hash = sha256_deterministic(snapshot)
    
    assert target_hash == source_hash, f"Snapshot mismatch: {source_hash} != {target_hash}"
```

### 4.5 How to Replace Simulations with Real Heartbeat Emission

**Real Heartbeat Collection Pattern:**
```python
def collect_heartbeats(node_ports: Dict[str, int]) -> dict:
    """Collect real heartbeats from running nodes."""
    heartbeats = {}
    
    for node_id, port in node_ports.items():
        response = requests.get(
            f"http://localhost:{port}/observability/heartbeat/latest",
            timeout=10
        )
        if response.status_code == 200:
            heartbeats[node_id] = response.json()
        else:
            raise RuntimeError(f"Failed to collect heartbeat from {node_id}")
    
    return heartbeats
```

### 4.6 How to Replace Simulations with Real Telemetry

**Real Telemetry Collection Pattern:**
```python
def collect_telemetry(node_ports: Dict[str, int]) -> dict:
    """Collect real execution telemetry from running nodes."""
    telemetry = {}
    
    for node_id, port in node_ports.items():
        response = requests.get(
            f"http://localhost:{port}/telemetry/execution",
            timeout=10
        )
        if response.status_code == 200:
            telemetry[node_id] = response.json()
        else:
            raise RuntimeError(f"Failed to collect telemetry from {node_id}")
    
    return telemetry
```

### 4.7 How to Replace Simulations with Real Observability Propagation

**Real Observability Propagation Pattern:**
```python
def propagate_observability_snapshot(source_port: int, target_port: int):
    """Real observability snapshot propagation via HTTP."""
    
    # 1. Generate snapshot on source
    response = requests.get(f"http://localhost:{source_port}/observability/snapshot")
    snapshot = response.json()
    
    # 2. Serialize to canonical JSON
    snapshot_json = json.dumps(snapshot, sort_keys=True, separators=(",", ":"))
    
    # 3. Transmit to target
    target_response = requests.post(
        f"http://localhost:{target_port}/observability/apply",
        data=snapshot_json,
        headers={"Content-Type": "application/json"}
    )
    
    # 4. Verify on target
    assert target_response.status_code == 200
```

---

## 5. Deterministic Multi-Process Orchestration

### 5.1 How to Spawn Real Processes

**Process Spawning Rules:**
```python
def spawn_node_cluster(node_ids: List[str], base_port: int) -> Dict[str, subprocess.Popen]:
    """Spawn real node cluster with sequential gates."""
    processes = {}
    
    # Sequential startup (deterministic ordering)
    for i, node_id in enumerate(sorted(node_ids)):
        port = base_port + i
        
        # Wait for previous node to be healthy (gate)
        if processes:
            prev_process = list(processes.values())[-1]
            prev_port = base_port + i - 1
            self._wait_for_health(prev_port, timeout=10)
        
        # Spawn this node
        process = subprocess.Popen(
            [
                sys.executable,
                "-m", "sutari.launcher",
                f"--port={port}",
                f"--node-id={node_id}"
            ],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            preexec_fn=os.setsid
        )
        
        processes[node_id] = process
        self._wait_for_health(port, timeout=10)
    
    return processes
```

### 5.2 How to Track PIDs

**PID Tracking Pattern:**
```python
class ProcessTracker:
    def __init__(self):
        self.process_map = {}  # node_id -> (Process, port, pid)
    
    def track_process(self, node_id: str, process: subprocess.Popen, port: int):
        """Track process for lifecycle management."""
        self.process_map[node_id] = {
            "process": process,
            "port": port,
            "pid": process.pid,
            "started_at": time.time()
        }
    
    def get_pid(self, node_id: str) -> int:
        """Get PID for a node."""
        return self.process_map[node_id]["pid"]
    
    def verify_running(self, node_id: str) -> bool:
        """Verify process is still running."""
        pid = self.get_pid(node_id)
        return os.path.exists(f"/proc/{pid}")
```

### 5.3 How to Ensure Deterministic Startup Ordering

**Deterministic Startup Pattern:**
```python
def startup_nodes_deterministically(node_ids: List[str], base_port: int):
    """Startup nodes in deterministic order with gates."""
    
    # Sort node IDs (ensures same order every run)
    sorted_nodes = sorted(node_ids)
    
    for i, node_id in enumerate(sorted_nodes):
        port = base_port + i
        
        # Gate: previous node must be healthy
        if i > 0:
            prev_port = base_port + i - 1
            self._enforce_health_gate(prev_port, timeout=10)
        
        # Spawn this node
        self._spawn_node(node_id, port)
        
        # Verify startup
        self._wait_for_health(port, timeout=10)
        
        # Deterministic delay (ensures consistent startup spacing)
        time.sleep(STARTUP_DELAY)
```

### 5.4 How to Kill Processes Deterministically

**Deterministic Process Termination Pattern:**
```python
def terminate_processes_deterministically(processes: Dict[str, subprocess.Popen]):
    """Terminate processes in reverse order."""
    
    # Reverse order: C, B, A (opposite of startup A, B, C)
    for node_id in reversed(sorted(processes.keys())):
        process = processes[node_id]
        
        # Graceful termination
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            # Force kill if graceful fails
            process.kill()
            process.wait()
        
        # Verify terminated
        assert process.returncode is not None
    
    # Verify all processes gone
    time.sleep(CLEANUP_DELAY)
    for node_id in processes.keys():
        assert not self._is_process_running(processes[node_id])
```

### 5.5 How to Ensure Deterministic Shutdown Ordering

**Deterministic Shutdown Pattern:**
```python
def shutdown_cluster_deterministically(processes: Dict[str, subprocess.Popen]):
    """Shutdown nodes in reverse startup order."""
    
    shutdown_order = reversed(sorted(processes.keys()))
    
    for node_id in shutdown_order:
        # Send SIGTERM
        os.killpg(os.getpgid(processes[node_id].pid), signal.SIGTERM)
        
        # Wait for graceful shutdown
        try:
            processes[node_id].wait(timeout=5)
        except subprocess.TimeoutExpired:
            # Fallback to SIGKILL
            os.killpg(os.getpgid(processes[node_id].pid), signal.SIGKILL)
```

---

## 6. Deterministic Re-Run Rules

### 6.1 How to Re-Run Corrected CIET-2.10.3 → CIET-2.10.7 Tranches

**Re-Run Pattern:**
```python
def rerun_corrected_tranches() -> Dict[str, dict]:
    """Re-run all corrected tranches deterministically."""
    
    results = {}
    
    # Re-run each tranche (in order)
    for tranche_num in [3, 4, 5, 6, 7]:
        tranche_name = f"CIET-2.10.{tranche_num}"
        
        print(f"Re-running {tranche_name}...")
        
        # Clear state
        self._cleanup_previous_state()
        
        # Run tranche
        result = self._run_tranche(tranche_num)
        
        # Validate ZERO_DRIFT
        if not result["zero_drift"]:
            raise RuntimeError(f"{tranche_name} failed ZERO_DRIFT validation")
        
        results[tranche_name] = result
    
    return results
```

### 6.2 How to Validate Deterministic Behaviour

**Determinism Validation Pattern:**
```python
def validate_determinism(run_results: List[dict]) -> dict:
    """Validate ZERO_DRIFT across runs."""
    
    run_hashes = [r["run_hash"] for r in run_results]
    
    # All hashes must be identical
    if len(set(run_hashes)) != 1:
        return {
            "deterministic": False,
            "drift_detected": True,
            "hashes": run_hashes
        }
    
    return {
        "deterministic": True,
        "drift_detected": False,
        "hashes": run_hashes
    }
```

### 6.3 How to Validate ZERO_DRIFT Across Corrected Runs

**ZERO_DRIFT Validation Pattern:**
```python
def validate_zero_drift(tranche_num: int) -> bool:
    """Validate ZERO_DRIFT for corrected tranche."""
    
    # Run 3 times
    runs = []
    for i in range(3):
        result = self._run_corrected_tranche(tranche_num)
        runs.append(result)
    
    # Compute hashes
    run_hashes = [r["run_hash"] for r in runs]
    
    # All must match
    if len(set(run_hashes)) != 1:
        return False
    
    return True
```

### 6.4 How to Regenerate Artefacts Deterministically

**Artefact Regeneration Pattern:**
```python
def regenerate_artefacts(tranche_num: int, run_results: dict):
    """Regenerate artefacts from corrected execution."""
    
    # Use canonical JSON format
    report_data = {
        "tranche": f"CIET-2.10.{tranche_num}",
        "execution_date": "2026-08-26",
        "runs": run_results,
        "zero_drift": self._validate_zero_drift(run_results)
    }
    
    # Generate with deterministic ordering
    report_json = json.dumps(report_data, sort_keys=True, separators=(",", ":"))
    report_json_normalized = unicodedata.normalize("NFC", report_json)
    
    # Compute hash
    report_hash = hashlib.sha256(report_json_normalized.encode()).hexdigest()
    
    # Write artefacts
    self._write_report(report_data)
    self._write_manifest(run_results)
    self._write_drift_report(run_results)
```

---

## 7. Artefact Regeneration Rules

### 7.1 How to Regenerate Corrected Artefacts

**Artefact Regeneration Process:**
```python
def regenerate_all_artefacts(tranche_num: int, real_execution_results: dict):
    """Regenerate 3 artefacts from real execution."""
    
    # Artefact 1: Report
    report = self._generate_report(tranche_num, real_execution_results)
    report_path = f"conversation_history/CIET-2.10/ciet-2-10-{tranche_num}-report.md"
    Path(report_path).write_text(report)
    
    # Artefact 2: Manifest
    manifest = self._generate_manifest(tranche_num, real_execution_results)
    manifest_path = f"conversation_history/CIET-2.10/ciet-2-10-{tranche_num}-manifest.md"
    Path(manifest_path).write_text(manifest)
    
    # Artefact 3: Drift Report
    drift = self._generate_drift_report(tranche_num, real_execution_results)
    drift_path = f"conversation_history/CIET-2.10/ciet-2-10-{tranche_num}-drift-report.md"
    Path(drift_path).write_text(drift)
```

### 7.2 How to Validate Corrected Artefacts

**Artefact Validation Pattern:**
```python
def validate_artefacts(tranche_num: int) -> bool:
    """Validate regenerated artefacts."""
    
    # Check existence
    report_exists = Path(f"conversation_history/CIET-2.10/ciet-2-10-{tranche_num}-report.md").exists()
    manifest_exists = Path(f"conversation_history/CIET-2.10/ciet-2-10-{tranche_num}-manifest.md").exists()
    drift_exists = Path(f"conversation_history/CIET-2.10/ciet-2-10-{tranche_num}-drift-report.md").exists()
    
    if not (report_exists and manifest_exists and drift_exists):
        return False
    
    # Check content
    report = Path(f"conversation_history/CIET-2.10/ciet-2-10-{tranche_num}-report.md").read_text()
    if "ZERO_DRIFT" not in report:
        return False
    
    return True
```

### 7.3 How to Ensure Deterministic Artefact Hashing

**Deterministic Hashing Pattern:**
```python
def compute_artefact_hash(artefact_path: str) -> str:
    """Compute deterministic artefact hash."""
    
    content = Path(artefact_path).read_text()
    
    # Normalize content
    normalized = unicodedata.normalize("NFC", content)
    
    # Compute hash
    hash_value = hashlib.sha256(normalized.encode()).hexdigest()
    
    return hash_value
```

### 7.4 How to Ensure Corrected Artefacts Replace Simulated Ones

**Artefact Replacement Pattern:**
```python
def replace_simulated_artefacts(tranche_num: int):
    """Replace simulated artefacts with real ones."""
    
    for artefact_type in ["report", "manifest", "drift-report"]:
        # Remove old artefact
        old_path = f"conversation_history/CIET-2.10/simulated-ciet-2-10-{tranche_num}-{artefact_type}.md"
        if Path(old_path).exists():
            os.remove(old_path)
        
        # New artefact already written by regenerate_all_artefacts()
        # No further action needed
```

---

## 8. Session Log Correction Rules

### 8.1 How to Append Corrections to Tranche Logs

**Session Log Append Pattern:**
```python
def append_correction_to_session_log(tranche_num: int, correction_summary: str):
    """Append correction summary to tranche session log."""
    
    log_path = f"conversation_history/CIET-2.10/CIET-2.10.{tranche_num}-session-log.md"
    
    # Read current log
    content = Path(log_path).read_text()
    
    # Append correction section
    correction_section = f"""

---

## CIET-2.10.{tranche_num} — Simulation Correction Summary (CIET-2.10.CLEAN)

**Date:** 2026-08-26  
**Status:** ✅ CORRECTED (Real Execution Validated)

{correction_summary}

### Simulations Removed
- [List of removed simulations]

### Real Execution Implementations Added
- [List of real execution implementations]

### Determinism Validation
- Run 1: ✅ PASS
- Run 2: ✅ PASS
- Run 3: ✅ PASS
- **Overall:** ✅ ZERO_DRIFT

### Artefacts Regenerated
- ✅ Report artefact updated
- ✅ Manifest artefact updated
- ✅ Drift-report artefact updated

### Final Status
- **CIET-2.10.{tranche_num} CORRECTED:** ✅ YES
- **Ready for CIET-2.10.ALIGN:** ✅ YES
"""
    
    # Write back
    Path(log_path).write_text(content + correction_section)
```

### 8.2 How to Preserve Original Execution History

**History Preservation Pattern:**
- Keep "CIET-2.10.X — Execution Results" section intact
- Add new "CIET-2.10.X — Simulation Correction Summary" section at end
- Document what was simulated vs what is now real
- Keep all original timestamps and session data

### 8.3 How to Add Corrected Execution Summaries

**Corrected Summary Pattern:**
```markdown
### Simulations Identified
- In-memory registry snapshots (was: LocalRegistrySnapshotHarness)
- Mock HTTP responses (was: MockHttpEndpoint)
- Synthetic propagation (was: SyntheticPropagation)

### Real Execution Implemented
- subprocess.Popen spawning Sutarti on ports 8001-8003
- Real HTTP calls via requests.post/get
- Real registry snapshot transmission
- Real state synchronization on receiving nodes

### Determinism Results
- Run 1: snapshot_hash = abc123..., registry_hash = def456...
- Run 2: snapshot_hash = abc123..., registry_hash = def456...
- Run 3: snapshot_hash = abc123..., registry_hash = def456...
- **Status: ✅ ZERO_DRIFT (all runs identical)**
```

### 8.4 How to Add Corrected Artefact Summaries

**Artefact Summary Pattern:**
```markdown
### Regenerated Artefacts (Real Execution)
- **Report:** ciet-2-10-6-report.md (2.4 KB)
  - Executive summary reflecting real execution
  - Node configuration with real ports and processes
  - Run results from real HTTP propagation
  - Determinism validation based on real behavior
  
- **Manifest:** ciet-2-10-6-manifest.md (1.9 KB)
  - Real registry snapshots (not simulated)
  - Real propagation logs
  - Real merge results
  
- **Drift Report:** ciet-2-10-6-drift-report.md (2.1 KB)
  - Real execution drift analysis
  - Multi-run comparison of actual behavior
  - ZERO_DRIFT validation
```

### 8.5 How to Add Corrected Drift Summaries

**Drift Summary Pattern:**
```markdown
### Corrected Drift Analysis
- **Component: Registry Propagation**
  - Simulated behavior: in-memory copy
  - Real behavior: HTTP POST with JSON serialization
  - Determinism impact: Real HTTP adds network variance, controlled via canonical JSON
  - Drift status: ✅ ZERO_DRIFT (serialization deterministic despite network variance)

- **Component: Health Aggregation**
  - Simulated behavior: hardcoded scores
  - Real behavior: computed from actual node state
  - Determinism impact: Real computation adds state variance, controlled via integer scoring
  - Drift status: ✅ ZERO_DRIFT (integer aggregation deterministic)
```

---

## 9. Preparation for CIET-2.10.ALIGN

### 9.1 How CIET-2.10.CLEAN Prepares Logs for DECOR Reconciliation

**DECOR Reconciliation Preparation:**
- Session logs now contain accurate execution data (not simulated)
- DECOR vs Implementation comparison will be valid
- Initial DECOR intent can be compared to actual real behavior
- Gaps between DECOR and implementation will be genuine gaps (not simulation artifacts)

### 9.2 How Corrected Execution Ensures Accurate DECOR Alignment

**DECOR Alignment Assurance:**
- DECOR analysis assumed real execution (distributed processes, network communication)
- CIET-2.10.CLEAN validates DECOR against real execution
- If DECOR assumptions fail in real execution, CIET-2.10.ALIGN will detect it
- If DECOR assumptions hold in real execution, CIET-2.10.ALIGN confirms accuracy

### 9.3 How Corrected Artefacts Ensure Accurate Implementation Sufficiency Analysis

**Sufficiency Analysis Assurance:**
- Artefacts now reflect real execution (not simulated data)
- Implementation sufficiency can be accurately assessed
- Missing artefacts will be detected
- Incomplete acceptance criteria will be exposed
- Real execution results enable precise risk assessment

---

## 10. Expected Artefacts

CIET-2.10.CLEAN produces three reports:

### 10.1 ciet-2.10.clean-correction-report.md

**Purpose:** Summary of all simulations removed and real execution implementations added

**Content:**
- Executive summary of cleanup
- Simulation inventory (CIET-2.10.3 through CIET-2.10.7)
- Real execution implementations (CIET-2.10.3 through CIET-2.10.7)
- Determinism validation (ZERO_DRIFT for each tranche)
- Process lifecycle validation (startup/shutdown deterministic)
- HTTP communication validation (canonical JSON serialization)
- Corrected acceptance criteria (all PASS with real execution)
- Release readiness assessment

### 10.2 ciet-2.10.clean-manifest.md

**Purpose:** Technical manifest of cleanup operations

**Content:**
- Corrected test files (before/after comparison)
- Corrected process lifecycle (real spawn/terminate procedures)
- Corrected HTTP communication (real requests, not mocks)
- Corrected registry propagation (real snapshot transmission)
- Corrected observability (real heartbeats, health, telemetry)
- Artefact regeneration summary (all 3 artefacts per tranche)
- Session log corrections (12 tranches × 1 new section each)

### 10.3 ciet-2.10.clean-drift-report.md

**Purpose:** Drift analysis comparing simulated vs real execution

**Content:**
- Component-level drift analysis (registry, observability, processes)
- Simulation vs reality comparison (expected variances)
- Determinism preservation (how canonical JSON/sequence numbers maintain ZERO_DRIFT)
- Multi-run validation (real execution still produces identical results)
- Process lifecycle validation (deterministic startup/shutdown)
- Final ZERO_DRIFT verdict (confirmation that real execution is deterministic)

---

## 11. Edge Cases

### 11.1 Simulations Hidden Inside Fixtures

**Detection Pattern:**
```python
# Hidden simulation in test fixture
@pytest.fixture
def execution_harness():
    return ChorisAusExecutionHarness()  # HIDDEN SIMULATION

# Usage
def test_execution(execution_harness):
    result = execution_harness.execute()  # Using simulation
```

**Correction:**
- Replace fixture with real Sutarti spawning
- Yield real subprocess.Popen instead of mock object

### 11.2 Simulations Hidden Inside Mocks

**Detection Pattern:**
```python
# Mock that hides simulation
class MockSutariProcess:
    def __init__(self):
        self.registry = {}  # SIMULATED STATE
    
    def propagate(self):
        self.remote_registry = self.registry.copy()  # SIMULATED PROPAGATION
```

**Correction:**
- Replace mock with real subprocess.Popen
- Implement real HTTP communication

### 11.3 Simulations Hidden Inside Test Utilities

**Detection Pattern:**
```python
# Utility with hidden simulation
def get_execution_results(node_id):
    return SYNTHETIC_RESULTS[node_id]  # HARDCODED SIMULATION
```

**Correction:**
- Replace utility with real HTTP GET
- Collect actual results from running Sutarti

### 11.4 Simulations Hidden Inside Helper Scripts

**Detection Pattern:**
```bash
# Helper script simulating multi-node execution
#!/bin/bash
# Simulated nodes (all in same process)
python -c "
  nodes = {'A': {}, 'B': {}, 'C': {}}
  # shared memory simulation
"
```

**Correction:**
- Replace script with real Sutarti spawning
- Use subprocess for real processes

### 11.5 Simulations Hidden Inside CI Pipelines

**Detection Pattern:**
```yaml
# CI pipeline using simulated execution
test-ciet-2-10-6:
  script:
    - python test_ciet_2_10_6_execution.py  # Runs simulated harness
```

**Correction:**
- Ensure CI script spawns real Sutarti processes
- Validate HTTP communication in CI environment

### 11.6 Simulations Hidden Inside Artefact Generators

**Detection Pattern:**
```python
# Artefact generator using simulated data
def generate_report():
    # Uses SYNTHETIC_EXECUTION_DATA
    return report_with_fake_metrics()
```

**Correction:**
- Regenerate artefacts from real execution results
- Feed real execution data to generator

---

## 12. Risk Analysis

### 12.1 Technical Risks

**Risk 1: Process Spawning Failures (HIGH)**
- subprocess.Popen may fail to start Sutarti
- Port binding conflicts prevent startup
- Mitigation: Port availability check, timeout-based retry, cleanup on failure

**Risk 2: HTTP Communication Unreliability (HIGH)**
- Network errors, timeouts, serialization issues
- Real HTTP adds variance not present in simulations
- Mitigation: Canonical JSON ensures deterministic serialization, timeout handling

**Risk 3: Process Lifecycle Complexity (MEDIUM)**
- Signal handling, orphan processes, resource cleanup
- Real process management has many edge cases
- Mitigation: Strict lifecycle management, PID tracking, process group cleanup

**Risk 4: Determinism Loss with Real Execution (MEDIUM)**
- Real processes introduce scheduling variance
- Real network adds latency variance
- Mitigation: Sequence numbers, logical timestamps, sorted ordering ensure determinism

### 12.2 Determinism Risks

**Risk 5: Floating-Point Precision (MEDIUM)**
- Real execution may use floating-point in computations
- Platform-dependent precision differences
- Mitigation: Ensure integer-based scoring and aggregation

**Risk 6: Timestamp-Based Non-Determinism (MEDIUM)**
- Wall-clock timestamps in real execution vary
- Must use sequence numbers instead
- Mitigation: Validate no wall-clock timestamps in artefacts

**Risk 7: Dictionary Ordering (MEDIUM)**
- Python dict iteration order may vary
- Must use sorted() before serialization
- Mitigation: Canonical JSON with sorted keys

### 12.3 Distributed-System Risks

**Risk 8: Network Partition (MEDIUM)**
- Real HTTP may have timeouts, failures
- Propagation may fail mid-way
- Mitigation: Timeout handling, retry logic, verification

**Risk 9: Process Crash During Test (MEDIUM)**
- Real process may crash mid-execution
- Cleanup may fail, leaving orphans
- Mitigation: Try/finally cleanup, process group termination

**Risk 10: Concurrent Process Interference (MEDIUM)**
- Multiple runs may interfere with each other
- Port conflicts between runs
- Mitigation: Port release between runs, process cleanup verification

### 12.4 Drift Amplification Risks

**Risk 11: Simulation→Real Divergence (HIGH)**
- DECOR assumptions may not hold with real execution
- Implementation may be incorrect but worked in simulation
- Mitigation: CIET-2.10.ALIGN audit will expose divergence

---

## 13. Architectural Commentary

### 13.1 What is Strong

**Strength 1: Incremental Validation**
- Starting with simulations (CIET-2.10.3 through CIET-2.10.7) was correct approach
- Patterns proven before spending effort on real execution
- CIET-2.10.CLEAN is efficient because patterns are already validated

**Strength 2: Clear Cleanup Scope**
- Exactly 5 tranches need cleanup (CIET-2.10.3 through CIET-2.10.7)
- Scope is bounded and manageable
- Each tranche's simulation can be independently identified and corrected

**Strength 3: Determinism-First Design**
- Using sequence numbers, logical timestamps, canonical JSON from start
- Transition from simulation to real execution preserves determinism
- ZERO_DRIFT achievable even with real processes and HTTP

### 13.2 What is Fragile

**Fragility 1: Process Lifecycle Management**
- Real processes have many failure modes
- Cleanup must be robust to crashes, timeouts, orphans
- Edge cases in signal handling could break determinism

**Fragility 2: Network Communication Variance**
- Real HTTP adds latency, timing variance
- Serialization must be perfectly canonical (one character out of place breaks hash)
- Network failures could cause incomplete propagation

**Fragility 3: Sequential Gates for Determinism**
- Startup/shutdown ordering depends on health checks succeeding
- Health check timeouts could break ordering
- Real Sutarti startup time unknown; gates must accommodate variance

### 13.3 What Should be Improved

**Improvement 1: Better Process Monitoring**
- Current approach: spawn, wait for health, proceed
- Better: continuous health monitoring, automatic restart on crash
- Target: CIET-3.0+ (process resilience)

**Improvement 2: HTTP Error Handling**
- Current approach: timeout on error, retry
- Better: exponential backoff, error categorization, selective retry
- Target: CIET-3.0+ (network resilience)

**Improvement 3: Observability of Cleanup**
- Current approach: silent process termination
- Better: log cleanup operations, track cleanup time, alert on orphans
- Target: CIET-3.0+ (observability of cleanup)

### 13.4 What Should be Deferred to CIET-2.10.ALIGN

**Deferred 1: DECOR Alignment Audit**
- CIET-2.10.CLEAN focuses on simulation removal
- CIET-2.10.ALIGN will audit completeness and alignment
- Combined, they provide comprehensive validation

**Deferred 2: Release Readiness Assessment**
- CIET-2.10.CLEAN produces corrected execution
- CIET-2.10.ALIGN produces release readiness verdict
- Final decision deferred to after alignment audit

**Deferred 3: Production Hardening**
- CIET-2.10.CLEAN and CIET-2.10.ALIGN focus on correctness
- Production hardening (logging, monitoring, error handling) deferred to CIET-3.0+

---

## Summary

CIET-2.10.CLEAN removes all simulation patterns from CIET-2.10.3 through CIET-2.10.7 and replaces them with real Sutarti process execution, real HTTP communication, and real observability collection. By following the rules in this blueprint, all simulations can be systematically identified, removed, and replaced. Corrected execution data ensures accurate DECOR alignment analysis in CIET-2.10.ALIGN.

---

**Blueprint Version:** 1.0  
**Date Completed:** 2026-08-26  
**Architect:** Zed  
**Validation Status:** Ready for Unified Cleanup Execution
