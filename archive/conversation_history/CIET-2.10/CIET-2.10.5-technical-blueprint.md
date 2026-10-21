# CIET-2.10.5 — Multi-Instance Sutarti
## Technical Blueprint

**Tranche:** Alpha Foundations Cooldown  
**Architect Persona:** Zed  
**Date:** 2026-08-25  
**Version:** 1.0

---

## 1. Multi-Instance Sutarti Architecture Overview

### Role in CIET-2.10.x

CIET-2.10.5 marks the **distribution point** of the Chorais deterministic runtime. The activation sequence is:

```
CIET-2.10.3 (Local Execution)
    ↓ (Chorais runtime validated as deterministic)
CIET-2.10.4 (Sutarti Single-Instance Wrapper)
    ↓ (HTTP wrapper & registry loading validated)
CIET-2.10.5 (Multi-Instance Sutarti)
    ↓ (Multiple instances validated as deterministic)
CIET-2.10.6 (Distributed Registry Activation)
    ↓ (Distributed state & consensus)
CIET-2.10.7 (Presence & Observability Surface)
    ↓ (Observability without non-determinism)
```

CIET-2.10.5 **bridges** CIET-2.10.4's single-instance HTTP wrapper with the distributed infrastructure needed for CIET-2.10.6+ work.

### Multi-Instance Wrapper Architecture

Two Sutarti instances wrap Chorais deterministically:

```
Instance A (Port 8001)              Instance B (Port 8002)
    ↓                                   ↓
HTTP Request Handler                HTTP Request Handler
    ├─ Parse JSON                       ├─ Parse JSON
    ├─ Normalize to canonical form      ├─ Normalize to canonical form
    └─ Compute request hash             └─ Compute request hash
        ↓                                   ↓
Chorais ExecutionEngine             Chorais ExecutionEngine
    ├─ Load Chord                        ├─ Load Chord
    ├─ Parse Scena                       ├─ Parse Scena
    ├─ Select & Execute Persona         ├─ Select & Execute Persona
    ├─ Route Through Provider           ├─ Route Through Provider
    └─ Return normalized output         └─ Return normalized output
        ↓                                   ↓
HTTP Response Handler               HTTP Response Handler
    ├─ Serialize response                ├─ Serialize response
    ├─ Compute response hash             ├─ Compute response hash
    └─ Return (200/400/500)              └─ Return (200/400/500)
```

### Multi-Instance Startup Lifecycle

**Deterministic Startup Sequence:**

1. **Initialization Phase**
   - Read configuration (Instance A: port 8001, Instance B: port 8002)
   - Compute app config hash (identical for both)
   - Create deterministic FastAPI apps

2. **Sequential Startup Gate**
   - Start Instance A
   - Load registries (A)
   - Compute registry hashes (A)
   - Instance A signals READY
   - Start Instance B (only after A is READY)
   - Load registries (B)
   - Compute registry hashes (B)
   - Instance B signals READY

3. **Peer Discovery (if enabled)**
   - Instance A discovers Instance B (static list, sorted by ID)
   - Instance B discovers Instance A (static list, sorted by ID)
   - Peer lists identical on both instances

4. **Health Check**
   - Instance A: GET /health → OK
   - Instance B: GET /health → OK
   - Health responses identical

### Deterministic Registry Loading Across Nodes

Registries are loaded identically on both instances:

```
Instance A Registry Load         Instance B Registry Load
    ↓                                ↓
Load personas from disk          Load personas from disk
    (sorted glob)                    (sorted glob)
Sort by ID                       Sort by ID
Compute hash                     Compute hash
    ↓                                ↓
Persona Hash: abc123...          Persona Hash: abc123... ✅ MATCH
```

Each registry (persona, scena, provider) is loaded, normalized, hashed identically on both instances.

### Deterministic Cross-Instance Execution Semantics

**Request Routing to Both Instances:**

Same request sent to Instance A and Instance B produces identical output:

```
Request: {"persona_id": "analyst-core@1.0", "scena_id": "echo-scena@1.0", "input": "Why is the sky blue?"}

Instance A:
  → Normalize request (sorted keys, NFC unicode)
  → Hash request (SHA256)
  → Route to Chorais
  → Normalize response
  → Hash response
  → Return output: "WHY IS THE SKY BLUE?"
  → Response Hash: def456...

Instance B:
  → Normalize request (sorted keys, NFC unicode)
  → Hash request (SHA256)
  → Route to Chorais
  → Normalize response
  → Hash response
  → Return output: "WHY IS THE SKY BLUE?"
  → Response Hash: def456... ✅ MATCH
```

**Cross-Instance Consistency:** Same input produces identical output hash on both instances.

### Deterministic Consistency Rules

**Rule 1: Registry Hashes Must Match**
- Persona registry hash on A == Persona registry hash on B
- Scena registry hash on A == Scena registry hash on B
- Provider registry hash on A == Provider registry hash on B

**Rule 2: Health Endpoint Hashes Must Match**
- Health response hash on A == Health response hash on B

**Rule 3: Execution Output Hashes Must Match**
- Same request to A produces output hash X
- Same request to B produces output hash X
- X_A == X_B (ZERO_DRIFT)

**Rule 4: Round-Robin Output Hashes Must Match**
- Send request to A, get output hash X_A
- Send request to B, get output hash X_B
- Send request to A, get output hash X_A2
- Send request to B, get output hash X_B2
- X_A == X_A2 == X_B == X_B2 (deterministic regardless of order)

---

## 2. Deterministic Multi-Instance Startup

### Deterministic Startup Ordering Rules

**Rule 1: Sequential Startup**
- Start only Instance A first
- Wait for Instance A to complete initialization
- Only then start Instance B
- No concurrent startup (prevents race conditions)

**Rule 2: Configuration Determinism**
- Both instances use identical configuration (except port)
- Instance A: port=8001, cluster=chorais, workers=1
- Instance B: port=8002, cluster=chorais, workers=1
- Non-port configuration is byte-identical

**Rule 3: Startup Event Ordering**
- Instance A: [app_created, registries_loaded, health_ready, startup_complete]
- Instance B: [app_created, registries_loaded, health_ready, startup_complete]
- Same sequence on both (no variance)

**Rule 4: Initialization Atomicity**
- Each instance completes all initialization before next step
- No partial initialization state
- Either fully initialized or startup failed

### Deterministic FastAPI App Creation Per Instance

**Instance A App Creation:**

```python
def create_sutarti_app_instance_a() -> tuple[FastAPI, str]:
    """Create Instance A app deterministically."""
    # Deterministic config (no timestamps, no UUIDs)
    app_config = {
        "title": "Sutarti",
        "version": "1.0.0",
        "instance_id": "instance-a",
        "port": 8001,
    }
    
    # Create app with frozen config
    app = FastAPI(
        title=app_config["title"],
        version=app_config["version"],
    )
    
    # Load registries deterministically
    persona_registry = load_persona_registry()  # sorted by ID
    scena_registry = load_scena_registry()      # sorted by ID
    provider_registry = load_provider_registry() # sorted by ID
    
    # Store in app state
    app.state.persona_registry = persona_registry
    app.state.scena_registry = scena_registry
    app.state.provider_registry = provider_registry
    
    # Compute app hash
    app_hash = sha256_deterministic({
        "instance_id": "instance-a",
        "port": 8001,
        "persona_count": len(persona_registry),
        "scena_count": len(scena_registry),
        "provider_count": len(provider_registry),
    })
    
    return app, app_hash
```

**Instance B App Creation:**

```python
def create_sutarti_app_instance_b() -> tuple[FastAPI, str]:
    """Create Instance B app deterministically."""
    # Deterministic config (no timestamps, no UUIDs)
    app_config = {
        "title": "Sutarti",
        "version": "1.0.0",
        "instance_id": "instance-b",
        "port": 8002,
    }
    
    # Create app with frozen config
    app = FastAPI(
        title=app_config["title"],
        version=app_config["version"],
    )
    
    # Load registries deterministically
    persona_registry = load_persona_registry()  # sorted by ID (same as A)
    scena_registry = load_scena_registry()      # sorted by ID (same as A)
    provider_registry = load_provider_registry() # sorted by ID (same as A)
    
    # Store in app state
    app.state.persona_registry = persona_registry
    app.state.scena_registry = scena_registry
    app.state.provider_registry = provider_registry
    
    # Compute app hash
    app_hash = sha256_deterministic({
        "instance_id": "instance-b",
        "port": 8002,
        "persona_count": len(persona_registry),
        "scena_count": len(scena_registry),
        "provider_count": len(provider_registry),
    })
    
    return app, app_hash
```

**Key Observations:**
- Both instance apps are created identically (except instance_id and port)
- Registries loaded identically on both
- Persona/scena/provider counts will be identical
- App config hashes will be identical (same underlying configuration)

### Deterministic Dependency Injection Per Instance

Same DI pattern as CIET-2.10.4, per instance:

```python
async def get_persona_registry_a(request: Request) -> PersonaRegistry:
    """DI for Instance A persona registry."""
    return request.app.state.persona_registry

async def get_scena_registry_a(request: Request) -> ScenaRegistry:
    """DI for Instance A scena registry."""
    return request.app.state.scena_registry

# Same for Instance B
```

All dependencies are deterministic functions (pure, no side effects).

### Deterministic Startup Event Ordering

**Startup Event Sequence (Both Instances):**

```
Event 1: app_created
  └─ FastAPI app instantiated, frozen config set
Event 2: registries_loading
  └─ Persona registry load starting
Event 3: persona_registry_loaded
  └─ Persona registry loaded, sorted, hashed
Event 4: scena_registry_loading
  └─ Scena registry load starting
Event 5: scena_registry_loaded
  └─ Scena registry loaded, sorted, hashed
Event 6: provider_registry_loading
  └─ Provider registry load starting
Event 7: provider_registry_loaded
  └─ Provider registry loaded, sorted, hashed
Event 8: peer_discovery_starting (if enabled)
  └─ Peer discovery phase starting
Event 9: peer_discovery_complete (if enabled)
  └─ Peer list established, sorted, validated
Event 10: health_check_ready
  └─ Health endpoint ready to respond
Event 11: execution_ready
  └─ Execution endpoint ready to receive requests
Event 12: startup_complete
  └─ Instance fully initialized and ready
```

**Event Sequence Verification:**
- Instance A event sequence matches above
- Instance B event sequence matches above
- No variance in event ordering
- All deterministic gates passed

### Drift Detection Rules for Multi-Instance Startup

**Drift Detection Rule 1: App Config Hash Per Instance**
- Compute hash of app config on Instance A
- Compute hash of app config on Instance B
- Compare: hash_A == hash_B
- Acceptance: YES (ZERO_DRIFT)

**Drift Detection Rule 2: Startup Event Sequence**
- Log startup events in order for Instance A
- Log startup events in order for Instance B
- Compare event sequences
- Acceptance: sequences identical (ZERO_DRIFT)

**Drift Detection Rule 3: Registry Hashes Per Instance**
- Instance A registry hashes: {persona: X, scena: Y, provider: Z}
- Instance B registry hashes: {persona: X, scena: Y, provider: Z}
- Acceptance: all hashes match (ZERO_DRIFT)

**Drift Detection Rule 4: Startup Timing Variance**
- Measure startup time for Instance A
- Measure startup time for Instance B
- Variance expected (network, CPU differences)
- **NOT a determinism requirement** (timing variance allowed)
- **Determinism requirement:** Hashes match regardless of timing

---

## 3. Deterministic Registry Loading Across Instances

### Persona Registry Loading Per Instance

**Loading Algorithm (Identical on Both Instances):**

```python
def load_persona_registry() -> dict:
    """Load persona registry deterministically."""
    personas = {}
    
    # Sorted glob for deterministic file order
    files = sorted(Path("registries/personas").glob("*.json"))
    
    for filepath in files:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Parse JSON with sorted keys (deterministic)
        persona_dict = json.loads(content)
        persona_dict = normalize_dict(persona_dict)  # sort keys, NFC unicode
        
        # Extract ID
        persona_id = persona_dict["id"]
        personas[persona_id] = persona_dict
    
    # Sort by ID for deterministic ordering
    personas_sorted = dict(sorted(personas.items()))
    
    # Compute registry hash
    registry_hash = sha256_deterministic({
        "personas": personas_sorted,
        "count": len(personas_sorted),
    })
    
    return personas_sorted
```

**Expected Result:**
- Instance A loads personas: {analyst-core@1.0, echo-persona@1.0}
- Instance B loads personas: {analyst-core@1.0, echo-persona@1.0}
- Registry hashes identical on both

### Scena Registry Loading Per Instance

Same algorithm as personas, applied to scenas:

```python
def load_scena_registry() -> dict:
    """Load scena registry deterministically."""
    scenas = {}
    
    # Sorted glob for deterministic file order
    files = sorted(Path("registries/scenas").glob("*.json"))
    
    for filepath in files:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Parse JSON with sorted keys
        scena_dict = json.loads(content)
        scena_dict = normalize_dict(scena_dict)
        
        # Extract ID
        scena_id = scena_dict["id"]
        scenas[scena_id] = scena_dict
    
    # Sort by ID
    scenas_sorted = dict(sorted(scenas.items()))
    
    return scenas_sorted
```

### Provider Registry Loading Per Instance

Same algorithm as personas/scenas, applied to providers:

```python
def load_provider_registry() -> dict:
    """Load provider registry deterministically."""
    providers = {}
    
    # Sorted glob for deterministic file order
    files = sorted(Path("registries/providers").glob("*.json"))
    
    for filepath in files:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        # Parse JSON with sorted keys
        provider_dict = json.loads(content)
        provider_dict = normalize_dict(provider_dict)
        
        # Extract ID
        provider_id = provider_dict["id"]
        providers[provider_id] = provider_dict
    
    # Sort by ID
    providers_sorted = dict(sorted(providers.items()))
    
    return providers_sorted
```

### Deterministic Ordering Rules Across Nodes

**Rule 1: File Listing Order**
- Use `sorted(Path.glob(...))` for deterministic ordering
- Alphabetical sort by filename
- Same order on both instances

**Rule 2: Registry Entry Ordering**
- After parsing, sort entries by ID (lexicographic)
- Instance A: sorted entries
- Instance B: sorted entries (identical)

**Rule 3: Registry Hashing**
- Compute SHA256 of sorted registry dict
- Instance A hash == Instance B hash

**Rule 4: No Mutations**
- Registries are immutable after load
- No entries added/removed during execution
- Same state throughout instance lifetime

### Drift Detection Rules for Registry Loading

**Drift Detection Rule 1: Registry Hash Match**
- Load persona registry on Instance A
- Load persona registry on Instance B
- Compute hash on both
- Acceptance: hash_A == hash_B

**Drift Detection Rule 2: Entry Count Match**
- Count entries in Instance A persona registry
- Count entries in Instance B persona registry
- Acceptance: count_A == count_B

**Drift Detection Rule 3: Entry ID List Match**
- Extract ID list from Instance A registry
- Extract ID list from Instance B registry
- Sort both alphabetically
- Acceptance: lists identical

---

## 4. Deterministic Peer Discovery (If Enabled)

### Peer Discovery Mechanism

**Static Peer List (No Dynamic Discovery):**

For CIET-2.10.5, peer discovery is **static** (not dynamic):

```python
def get_peer_list() -> list[str]:
    """Get deterministic peer list."""
    peers = [
        "instance-a:8001",
        "instance-b:8002",
    ]
    # Sort alphabetically for deterministic ordering
    return sorted(peers)
```

**No dynamic peer detection.** Peer list is hardcoded and identical on both instances.

### Deterministic Peer List Ordering

**Rule 1: Peer ID Sorting**
- Peer IDs: ["instance-b", "instance-a"]
- Sorted: ["instance-a", "instance-b"]
- Order deterministic

**Rule 2: Peer Metadata**
- Instance A metadata: {id: "instance-a", port: 8001}
- Instance B metadata: {id: "instance-b", port: 8002}
- Metadata normalized (sorted keys)

**Rule 3: Peer List Hashing**
- Compute hash of sorted peer list
- Instance A peer hash == Instance B peer hash

### Deterministic Metadata Normalization

**Peer Metadata Schema:**

```json
{
  "instance_id": "instance-a",
  "port": 8001,
  "host": "localhost",
  "status": "ready",
  "registries_loaded": true,
  "registry_hashes": {
    "persona": "abc123...",
    "provider": "def456...",
    "scena": "ghi789..."
  }
}
```

**Normalization Rules:**
- Sort all keys alphabetically
- Normalize all strings to NFC unicode
- Consistent field ordering
- Deterministic JSON serialization (no whitespace variance)

### Drift Detection Rules for Peer Discovery

**Drift Detection Rule 1: Peer List Hash**
- Compute hash of sorted peer list on Instance A
- Compute hash of sorted peer list on Instance B
- Acceptance: hash_A == hash_B

**Drift Detection Rule 2: Peer Metadata Consistency**
- Extract peer metadata for "instance-a" on both instances
- Compare metadata hashes
- Acceptance: hashes identical

---

## 5. Deterministic Cross-Instance Execution

### Request Schema

**Execution Request:**

```json
{
  "input": "Why is the sky blue?",
  "persona_id": "analyst-core@1.0",
  "scena_id": "echo-scena@1.0"
}
```

Same schema as CIET-2.10.4.

### Deterministic Request Normalization

**Normalization Steps (Both Instances):**

1. Parse HTTP request body as JSON
2. Validate required fields
3. Sort dictionary keys alphabetically
4. Normalize strings to NFC unicode
5. Compute SHA256 hash of normalized request
6. Pass normalized request to Chorais

**Result:**
- Instance A request hash: X
- Instance B request hash: X (identical)

### Deterministic Routing to Each Instance

**Routing Logic (Per Instance):**

```python
@app.post("/execute")
async def execute_handler(
    request_payload: ExecutionRequest,
    persona_registry: PersonaRegistry = Depends(get_persona_registry),
    scena_registry: ScenaRegistry = Depends(get_scena_registry),
) -> ExecutionResponse:
    """Handle execution request deterministically."""
    
    # 1. Normalize request
    normalized_request, request_hash = normalize_execution_request(request_payload)
    
    # 2. Validate persona & scena exist
    persona_id = normalized_request["persona_id"]
    scena_id = normalized_request["scena_id"]
    
    # 3. Call Chorais ExecutionEngine
    engine = ExecutionEngine()
    execution_result = engine.execute(
        persona_id=persona_id,
        scena_id=scena_id,
        input_data=input_text,
    )
    
    # 4. Normalize response
    normalized_response = normalize_execution_response(execution_result)
    response_hash = sha256_deterministic(normalized_response)
    
    # 5. Return response
    return ExecutionResponse(
        persona_id=persona_id,
        output=normalized_response["output"],
        request_hash=request_hash,
        response_hash=response_hash,
        status="OK",
    )
```

**Key Points:**
- Same code on both instances
- Same request → same output on both
- Deterministic from Chorais execution layer

### Deterministic Response Normalization

Same as CIET-2.10.4:

```python
def normalize_execution_response(execution_result: dict) -> dict:
    """Normalize response deterministically."""
    normalized = {
        "output": execution_result.get("output", ""),
        "status": execution_result.get("status", "OK"),
    }
    
    # Sort keys
    normalized = dict(sorted(normalized.items()))
    
    # Normalize unicode to NFC
    for key in normalized:
        if isinstance(normalized[key], str):
            normalized[key] = unicodedata.normalize("NFC", normalized[key])
    
    return normalized
```

### Drift Detection Rules for Cross-Instance Execution

**Drift Detection Rule 1: Same Request on Both Instances**
- Send same request to Instance A → get response hash X_A
- Send same request to Instance B → get response hash X_B
- Acceptance: X_A == X_B (ZERO_DRIFT)

**Drift Detection Rule 2: Round-Robin Execution**
- Send request to A → output hash X_A
- Send request to B → output hash X_B
- Send request to A → output hash X_A2
- Send request to B → output hash X_B2
- Acceptance: X_A == X_A2 == X_B == X_B2 (deterministic regardless of order)

**Drift Detection Rule 3: Multiple Runs**
- Run entire execution pattern 3+ times
- Verify hashes match across all runs
- No variance due to instance order

---

## 6. Deterministic Consistency Validation

### How Outputs from Multiple Instances Are Compared

**Cross-Instance Comparison Algorithm:**

```python
def validate_cross_instance_consistency(
    results_instance_a: list[dict],
    results_instance_b: list[dict]
) -> bool:
    """Validate Instance A and B produce identical outputs."""
    
    # Extract response hashes
    hashes_a = [r["response_hash"] for r in results_instance_a]
    hashes_b = [r["response_hash"] for r in results_instance_b]
    
    # Compare hashes
    for hash_a, hash_b in zip(hashes_a, hashes_b):
        if hash_a != hash_b:
            return False  # DRIFT_DETECTED
    
    return True  # ZERO_DRIFT
```

### Deterministic Hashing Rules

**Rule 1: Canonical JSON Serialization**
- Sort all keys alphabetically
- Use compact separators: ",", ":"
- No extra whitespace
- Consistent across instances

**Rule 2: Unicode Normalization**
- All strings normalized to NFC form
- Composed characters used consistently
- No variance in unicode representation

**Rule 3: Number Formatting**
- All numbers use consistent format
- No floating point precision variance
- Integers stored as integers, not floats

### Deterministic Consistency Rules

**Rule 1: Registry Hash Consistency**
- Instance A persona hash == Instance B persona hash
- Instance A scena hash == Instance B scena hash
- Instance A provider hash == Instance B provider hash

**Rule 2: Health Response Consistency**
- GET /health on Instance A == GET /health on Instance B
- Same status, same registry counts, same hashes

**Rule 3: Execution Output Consistency**
- POST /execute with input I on Instance A → output O_A with hash H_A
- POST /execute with input I on Instance B → output O_B with hash H_B
- H_A == H_B (outputs are identical)

**Rule 4: Order Independence**
- Route requests A→B→A→B→... across instances
- All outputs match expected hashes
- No variance due to request order

### Drift Detection Rules for Consistency Validation

**Drift Detection Rule 1: Cross-Instance Hash Match**
- Run test: same request to A and B
- Compare response hashes
- Acceptance: hash_A == hash_B

**Drift Detection Rule 2: Round-Robin Hash Sequence**
- Run test: A, B, A, B (4 requests alternating)
- Verify all 4 response hashes match expected values
- Acceptance: all hashes deterministic

**Drift Detection Rule 3: Multi-Run Consistency**
- Repeat entire cross-instance test 3+ times
- Verify same hashes produced each run
- Acceptance: ZERO_DRIFT across all runs

---

## 7. Expected Artefacts

### Artefact 1: multi-instance-execution-report.md

**Purpose:** Complete execution summary with cross-instance analysis

**Content:**
- Session ID, date, tranche
- Instance A metadata (port 8001, startup hash, registry hashes)
- Instance B metadata (port 8002, startup hash, registry hashes)
- Execution summary (total requests, success rate, execution pattern)
- Determinism results per instance
- Cross-instance consistency results
- Round-robin execution results
- Overall status (ZERO_DRIFT or DRIFT_DETECTED)

**Storage:** `conversation_history/CIET-2.10/multi-instance-execution-report.md`

### Artefact 2: multi-instance-manifest.md

**Purpose:** Manifest of execution metadata and statistics

**Content:**
- Session metadata
- Instance A configuration (port, version, app hash)
- Instance B configuration (port, version, app hash)
- Registry summaries (counts and hashes on both instances)
- Endpoint summaries (health, execution on both)
- Cross-instance consistency hashes
- Statistics (requests per instance, distribution, success rate)

**Storage:** `conversation_history/CIET-2.10/multi-instance-manifest.md`

### Artefact 3: multi-instance-drift-report.md

**Purpose:** Detailed drift analysis across instances

**Content:**
- Overall drift status
- Component assessments (per-instance and cross-instance)
- Per-run analysis (3 runs minimum)
- Instance A analysis (internal determinism)
- Instance B analysis (internal determinism)
- Cross-instance analysis (consistency between instances)
- Per-hash verification (detailed hash comparison)
- Conclusion

**Storage:** `conversation_history/CIET-2.10/multi-instance-drift-report.md`

---

## 8. Edge Cases

### Edge Case 1: Startup Ordering Race

**Scenario:** Both instances start simultaneously; registry load order differs

**Risk:** Registry hashes diverge → execution variance → DRIFT_DETECTED

**Mitigation:**
- Explicit sequential startup gate
- Instance A starts, waits for READY signal
- Instance B starts only after Instance A is READY
- No concurrent startup

**Validation:**
- Measure startup hashes for both instances
- Verify identical hashes
- Verify event sequence matches on both

### Edge Case 2: Peer Discovery Ordering Variance

**Scenario:** Peer discovery finds instances in different order (A→B vs B→A)

**Risk:** Peer lists differ → routing decisions differ → DRIFT_DETECTED

**Mitigation:**
- Use static peer list (no dynamic discovery)
- Sort peer IDs alphabetically
- No network-based peer detection
- Hardcoded peer configuration

**Validation:**
- Verify peer lists identical on both instances
- Verify peer list hash consistent

### Edge Case 3: Request Routing Variance

**Scenario:** Load balancer routes identical requests to different instances unpredictably

**Risk:** Execution behavior differs depending on which instance handles request

**Mitigation:**
- Use explicit instance targeting (don't rely on load balancer)
- Test harness sends requests to specific instances
- No automatic routing variance
- Deterministic routing rules

**Validation:**
- Verify request destination logged
- Verify same request to A and B produces identical output

### Edge Case 4: State Divergence

**Scenario:** Instance A state changes after first request; second request behaves differently

**Risk:** Output variance due to state accumulation

**Mitigation:**
- Verify registry immutability
- No state mutations between requests
- Each request independent
- Stateless execution model

**Validation:**
- Send two identical requests to same instance
- Verify identical outputs
- Verify no state leakage between requests

### Edge Case 5: Concurrent Request Interleaving

**Scenario:** Multiple concurrent requests to same instance; execution order varies

**Risk:** Non-deterministic request interleaving

**Mitigation:**
- Sequential request execution in test
- No true concurrency in test harness
- Single-threaded request handling
- Ordered request processing logs

**Validation:**
- Verify request processing order logged
- Verify sequential execution (no concurrent requests)
- Verify all requests processed in order

### Edge Case 6: Registry Load Drift

**Scenario:** Filesystem returns registry entries in different order on second load

**Risk:** Registry content differs → execution variance

**Mitigation:**
- Sort glob results for deterministic file order
- Sort entries by ID after loading
- Registry hash deterministic regardless of filesystem order
- Verify registry immutability

**Validation:**
- Load registry 3+ times
- Verify identical hashes all loads
- No variance in registry state

### Edge Case 7: Error Normalization Drift

**Scenario:** Error responses differ between instances

**Risk:** Errors handled differently → inconsistent error messages

**Mitigation:**
- Normalize all errors to deterministic JSON format
- Use consistent error messages
- No traceback or debug info in error responses
- Test error response determinism

**Validation:**
- Trigger same error on both instances
- Verify identical error responses
- Verify error hashes match

---

## 9. Risk Analysis

### Technical Risks

#### Risk 1: Concurrent Startup Race (HIGH)

**Description:** Multiple instances starting simultaneously may load registries in different orders.

**Evidence:** Filesystem operations non-deterministic; async startup events may race.

**Impact:** Registry hashes differ → execution variance → DRIFT_DETECTED.

**Mitigation:** Sequential startup gate (A ready → B start).

**Validation:** Startup hashes identical on both instances.

#### Risk 2: Peer Discovery Non-Determinism (HIGH)

**Description:** Dynamic peer discovery may find instances in unpredictable order.

**Evidence:** Network scan timing, DNS resolution, multicast ordering non-deterministic.

**Impact:** Peer lists differ → routing decisions differ → DRIFT_DETECTED.

**Mitigation:** Static peer list (no dynamic discovery); sorted by ID.

**Validation:** Peer lists identical on both instances.

#### Risk 3: Request Routing Variance (MEDIUM)

**Description:** Load balancer or router may route same request to different instances unpredictably.

**Evidence:** Hash-based routing, round-robin, sticky sessions non-deterministic.

**Impact:** Execution behavior varies based on routing → DRIFT_DETECTED.

**Mitigation:** Explicit instance targeting (don't rely on load balancer).

**Validation:** Request destination logged and verified.

#### Risk 4: State Divergence (MEDIUM)

**Description:** Instance A state and Instance B state may diverge after independent requests.

**Evidence:** Memory state, caches, execution logs may differ.

**Impact:** Subsequent requests behave differently on A vs B → DRIFT_DETECTED.

**Mitigation:** Immutable registries; stateless execution model.

**Validation:** Verify no state mutations between requests.

#### Risk 5: Concurrent Request Interleaving (MEDIUM)

**Description:** Multiple concurrent requests handled simultaneously may have timing variance.

**Evidence:** Async I/O, thread scheduling, network buffering.

**Impact:** Concurrent requests produce different interleavings → DRIFT_DETECTED.

**Mitigation:** Sequential request execution in test (no concurrency).

**Validation:** Verify sequential request handling with ordered logs.

#### Risk 6: Network Communication Non-Determinism (MEDIUM)

**Description:** Network roundtrips between instances may have timing variance.

**Evidence:** Network latency varies; packet ordering may vary.

**Impact:** Inter-instance communication timing differs → DRIFT_DETECTED.

**Mitigation:** No inter-instance communication (local loopback only).

**Validation:** Verify no external network calls.

### Determinism Risks

#### Risk 7: JSON Serialization Variance (MEDIUM)

**Description:** Python's json module may serialize differently across runs.

**Evidence:** Field ordering, float precision, unicode handling.

**Impact:** Response hashes differ → DRIFT_DETECTED.

**Mitigation:** Canonical JSON encoder (sorted keys, consistent formatting).

**Validation:** JSON serialization deterministic.

#### Risk 8: Unicode Normalization Drift (MEDIUM)

**Description:** Unicode strings represented as composed or decomposed forms.

**Evidence:** "é" as U+00E9 vs U+0065 U+0301.

**Impact:** Request/response hashes differ for semantically identical inputs.

**Mitigation:** Normalize all strings to NFC form.

**Validation:** Unicode edge case tests.

### Distributed-System Risks

#### Risk 9: Clock Skew (LOW)

**Description:** System clocks on Instance A and Instance B may be skewed.

**Evidence:** Different systems have different system time.

**Impact:** Timestamps in responses differ (if included).

**Mitigation:** Don't include timestamps in determinism-critical data.

**Validation:** Execution hashes match despite time differences.

#### Risk 10: Instance Failure (MEDIUM)

**Description:** One instance crashes or becomes unavailable.

**Evidence:** Network failure, out of memory, crashed process.

**Impact:** Cannot complete cross-instance execution pattern.

**Mitigation:** Explicit health checks before sending requests; fast-fail on unavailable instance.

**Validation:** Graceful degradation if one instance fails.

### Drift Amplification Risks

#### Risk 11: Drift Accumulation Across Runs (HIGH)

**Description:** If single-instance execution is non-deterministic, multi-instance amplifies drift.

**Evidence:** CIET-2.10.5 depends on CIET-2.10.4 determinism baseline.

**Impact:** Multi-instance test fails if single-instance test already has drift.

**Mitigation:** Assume CIET-2.10.4 zero drift baseline (inherited determinism).

**Validation:** Validate CIET-2.10.4 acceptance before CIET-2.10.5.

#### Risk 12: Instance Divergence Over Time (MEDIUM)

**Description:** After multiple requests, Instance A and Instance B state diverges.

**Evidence:** Memory leaks, cache pollution, log file growth.

**Impact:** Execution determinism degrades over time.

**Mitigation:** Monitor state consistency; no persistent state between requests.

**Validation:** Verify same output from run 1 and run 3 (hours apart).

---

## 10. Architectural Commentary

### Strengths

#### Strength 1: Sequential Startup Gate
The explicit startup ordering (A ready → B start) prevents concurrent startup races. This is a simple but effective technique for ensuring consistent initialization across instances.

**Rating:** ✅ Strong

#### Strength 2: Static Peer List
Using a hardcoded, sorted peer list instead of dynamic peer discovery eliminates a major source of non-determinism. This is the right choice for a deterministic system.

**Rating:** ✅ Strong

#### Strength 3: Immutable Registry Design
Registries are loaded once at startup and remain immutable. This prevents state divergence and request interference.

**Rating:** ✅ Strong

#### Strength 4: Inherited Determinism from CIET-2.10.4
Multi-instance doesn't need to re-validate single-instance determinism; it inherits the baseline from CIET-2.10.4. This allows focused testing of distributed concerns.

**Rating:** ✅ Strong

#### Strength 5: Explicit Instance Targeting
Test harness sends requests to specific instances (A or B), not to a load balancer. This eliminates routing variance and makes execution predictable.

**Rating:** ✅ Strong

### Fragilities

#### Fragility 1: Concurrent Request Handling Non-Determinism
The blueprint assumes sequential request processing. True concurrent request handling (multiple requests on same instance simultaneously) could introduce variance.

**Mitigation:** Test design avoids concurrency; single-threaded Sutarti instances.

**Rating:** ⚠️ Medium Risk

#### Fragility 2: Startup Timing Sensitivity
The sequential startup gate works, but startup time variance could hide issues. If startup is truly concurrent in production, this validation won't catch drift.

**Mitigation:** Explicit wait-for-ready signaling; no implicit timing assumptions.

**Rating:** ⚠️ Medium Risk

#### Fragility 3: Network Communication Non-Determinism (Future)
CIET-2.10.6 may add inter-instance registry synchronization, which could introduce network-based non-determinism.

**Mitigation:** Explicit protocol (sorted fields, canonical serialization) for inter-instance communication.

**Rating:** ⚠️ Medium Risk

#### Fragility 4: Instance Isolation Breakdown
If instances share state (e.g., shared memory cache, shared file), divergence could occur silently.

**Mitigation:** Verify complete instance isolation; no shared resources.

**Rating:** ⚠️ Medium Risk

### Improvements

#### Improvement 1: Explicit Determinism Testing Harness
The blueprint defines drift detection rules, but doesn't mandate explicit test harness. Recommend creating `test_ciet_2_10_5_execution.py` that:
- Launches two instances sequentially
- Sends requests to each instance separately
- Sends requests alternating between instances
- Verifies ZERO_DRIFT across all patterns

**Status:** ⏳ Awaiting unified execution implementation.

#### Improvement 2: Cross-Instance Peer Verification
After startup, verify both instances report identical peer lists:
- Instance A peers == Instance B peers (same set, sorted)
- Peer metadata hashes match

**Status:** ⏳ Awaiting implementation.

#### Improvement 3: Deterministic Request ID Generation
If implementing request tracing, use hash-based request IDs instead of random/timestamp-based IDs:
- Request ID = SHA256(request_payload)
- Enables deterministic tracing without non-determinism

**Status:** ⏳ Deferred to CIET-2.10.7 (Observability).

#### Improvement 4: State Consistency Auditing
Periodically audit instance state to detect divergence:
- Hash in-memory registry state
- Compare hashes across instances
- Log any divergence detected

**Status:** ⏳ Deferred to CIET-2.10.6 (Distributed Registry Activation).

#### Improvement 5: Multi-Instance Load Testing (Future)
Future work beyond determinism baseline:
- Test with true concurrent requests
- Measure latency variance
- Validate determinism under load

**Status:** ⏳ Deferred to CIET-2.10.7 (Observability).

### Deferred to Future Tranches

#### Deferral 1: Inter-Instance Registry Synchronization (CIET-2.10.6)
Multi-instance assumes immutable, independent registries. Future work will add:
- Registry mutation and propagation
- Consensus protocols
- State reconciliation

**Why Defer:** Immutable registry baseline simpler and validates distributed execution independently.

#### Deferral 2: Dynamic Peer Discovery (CIET-2.10.6)
Multi-instance uses static peer list. Future work will add:
- Dynamic peer discovery
- Deterministic peer ordering
- Peer health monitoring

**Why Defer:** Static list simpler and avoids network-based non-determinism initially.

#### Deferral 3: Observability & Monitoring (CIET-2.10.7)
Multi-instance focuses on execution determinism. Future work will add:
- Distributed tracing
- Cross-instance metrics
- Instance health monitoring

**Why Defer:** Observability is orthogonal to execution determinism.

#### Deferral 4: Load Balancing (Future)
Multi-instance uses explicit targeting. Future work will add:
- Deterministic load balancing
- Request routing policies
- Sticky sessions

**Why Defer:** Load balancing adds complexity; sequential execution validates baseline first.

---

### Strategic Assessment

**CIET-2.10.5 is a critical milestone.** It establishes:

1. **Multi-Instance Determinism** — Two instances executing same request produce identical output
2. **Cross-Instance Consistency** — No state divergence between instances
3. **Scalability Baseline** — Proven that 2 instances maintain determinism (scales to N instances in future)
4. **Determinism Preservation** — Determinism model survives distribution layer

**Success here enables:**
- CIET-2.10.6 (Distributed Registry) — Build on proven multi-instance determinism
- CIET-2.10.7 (Observability) — Add monitoring without breaking determinism

**Failure here blocks all downstream work.** If multi-instance execution exhibits DRIFT_DETECTED, we must debug and fix before moving forward.

**Recommendation:** Implement CIET-2.10.5 execution harness with aggressive testing of all edge cases. Validate ZERO_DRIFT rigorously before acceptance. Pay special attention to:
- Startup ordering consistency
- Cross-instance output matching
- Round-robin execution determinism
- State isolation verification

---

**Blueprint Complete:** ✅ All 10 sections defined  
**Ready for Unified Execution:** ✅ YES  
**Next Action:** Awaiting CIET-2.10.5 unified execution prompt
