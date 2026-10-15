# CIET-2.10.4 — Sutarti Single-Instance Wrapper
## Technical Blueprint

**Tranche:** Alpha Foundations Cooldown  
**Architect Persona:** Zed  
**Date:** 2026-08-25  
**Version:** 1.0

---

## 1. Sutarti Single-Instance Architecture Overview

### Role in CIET-2.10.x

CIET-2.10.4 marks the **HTTP integration boundary** of the Chorais deterministic runtime. The activation sequence is:

```
CIET-2.10.3 (Local Execution)
    ↓ (Chorais runtime validated as deterministic)
CIET-2.10.4 (Sutarti Single-Instance Wrapper)
    ↓ (HTTP wrapper & registry loading validated)
CIET-2.10.5 (Multi-Instance Sutarti)
    ↓ (Concurrent execution & load balancing)
CIET-2.10.6 (Distributed Registry Activation)
    ↓ (Distributed state & consensus)
CIET-2.10.7 (Presence & Observability Surface)
    ↓ (Observability without non-determinism)
```

CIET-2.10.4 **bridges** CIET-2.10.3's deterministic execution engine with the HTTP layer needed for distribution (CIET-2.10.5+).

### Sutarti Wrapper Architecture

Sutarti is a **FastAPI application** that wraps Chorais deterministically:

```
HTTP Request (JSON)
    ↓
Sutarti Request Handler
    ├─ Parse JSON
    ├─ Normalize to canonical form (sorted keys, NFC unicode)
    └─ Compute request hash
        ↓
Chorais ExecutionEngine
    ├─ Load Chord
    ├─ Parse Scena
    ├─ Select & Execute Persona
    ├─ Route Through Provider
    └─ Return normalized output (deterministic)
        ↓
Sutarti Response Handler
    ├─ Serialize response to canonical JSON
    ├─ Compute response hash
    └─ Return HTTP response (200/400/500)
        ↓
HTTP Response (JSON)
```

### App Factory Lifecycle

**Deterministic App Factory:**

```python
class SutartiAppFactory:
    def __init__(self, config: SutartiConfig):
        """Deterministic initialization - no timestamps, UUIDs, or random state."""
        self.config = config  # Frozen config
        self._app = None
    
    def create_app(self) -> FastAPI:
        """Create FastAPI app deterministically."""
        app = FastAPI(
            title="Sutarti",
            version="1.0.0",  # Hardcoded, deterministic
            # NO: description=f"Created at {datetime.now()}"  ← NON-DETERMINISTIC
        )
        
        # Load registries (deterministically)
        self.persona_registry = PersonaRegistry()
        self.persona_registry.load_from_disk()  # Must be deterministic
        
        self.scena_registry = ScenaRegistry()
        self.scena_registry.load_from_disk()  # Must be deterministic
        
        self.provider_registry = ProviderRegistry()
        self.provider_registry.load_from_disk()  # Must be deterministic
        
        # Add routes
        app.add_api_route("/health", self.health_handler, methods=["GET"])
        app.add_api_route("/execute", self.execute_handler, methods=["POST"])
        
        # Store registries in app state
        app.state.persona_registry = self.persona_registry
        app.state.scena_registry = self.scena_registry
        app.state.provider_registry = self.provider_registry
        
        self._app = app
        return app
    
    def compute_app_hash(self) -> str:
        """Compute deterministic hash of app configuration."""
        config_dict = {
            "version": "1.0.0",
            "persona_count": len(self.persona_registry.personas),
            "persona_hash": self.persona_registry.compute_hash(),
            "scena_count": len(self.scena_registry.scenas),
            "scena_hash": self.scena_registry.compute_hash(),
            "provider_count": len(self.provider_registry.providers),
            "provider_hash": self.provider_registry.compute_hash(),
        }
        return sha256_deterministic(config_dict)
```

### Registry Loading

Registries are loaded from disk in deterministic order:

1. **Load files from disk** (filesystem scan produces files in deterministic order via sorted glob)
2. **Parse each file** (canonical JSON parsing, key sorting)
3. **Normalize entries** (deduplicate, sort by ID)
4. **Compute registry hash** (deterministic serialization of sorted entries)

### Deterministic HTTP Endpoint Semantics

**Health Endpoint (`GET /health`):**
- Response: deterministic JSON with no timestamps
- Fields: status (OK/DEGRADED), version, registry_counts
- Hash: identical across identical requests

**Execution Endpoint (`POST /execute`):**
- Request: JSON payload with persona ID, scena spec, input data
- Normalization: canonical JSON (sorted keys)
- Routing: pass normalized request to Chorais
- Response: normalized JSON output from Chorais
- Hash: identical across identical requests

### Sutarti → Chorais → Sutarti Round-Trip Lifecycle

**Determinism Contract:**

```
Input (HTTP JSON) 
    → Normalize (sorted keys, NFC unicode)
    → Hash (SHA256)
    → Pass to Chorais.ExecutionEngine
    → Chorais executes deterministically (CIET-2.10.3)
    → Output from Chorais
    → Normalize (sorted keys, NFC unicode)
    → Hash (SHA256)
    → Return as HTTP response
Output (HTTP JSON)

Determinism Assertion:
  For identical inputs X and X', 
  hash(normalize(Chorais(X))) == hash(normalize(Chorais(X')))
```

---

## 2. Deterministic App Factory Initialization

### Deterministic FastAPI App Creation

**Requirements:**

1. **No Runtime Timestamps** — App metadata must not include creation time
2. **No Random State** — No UUID generation, random IDs, or random ordering
3. **Deterministic Config** — App configuration is frozen and identical across runs
4. **Deterministic Dependency Injection** — All dependencies are deterministic functions

**Implementation:**

```python
class SutartiConfig:
    """Frozen, deterministic configuration."""
    version: str = "1.0.0"
    registry_dir: Path = Path("./registries")
    
    def to_canonical_dict(self) -> dict:
        """Convert config to canonical form for hashing."""
        return {
            "version": self.version,
            "registry_dir": str(self.registry_dir),
        }

def create_sutarti_app(config: SutartiConfig) -> tuple[FastAPI, str]:
    """
    Create FastAPI app deterministically.
    
    Returns:
        (app, app_config_hash)
    """
    # Create app with deterministic metadata
    app = FastAPI(
        title="Sutarti",
        version=config.version,
        docs_url=None,  # Disable Swagger UI (dynamic)
        openapi_url=None,  # Disable OpenAPI schema (dynamic)
    )
    
    # Load registries deterministically
    persona_registry = PersonaRegistry()
    persona_registry.load_from_disk(config.registry_dir / "personas")
    
    scena_registry = ScenaRegistry()
    scena_registry.load_from_disk(config.registry_dir / "scenas")
    
    provider_registry = ProviderRegistry()
    provider_registry.load_from_disk(config.registry_dir / "providers")
    
    # Store in app state
    app.state.persona_registry = persona_registry
    app.state.scena_registry = scena_registry
    app.state.provider_registry = provider_registry
    
    # Compute app hash
    app_config = {
        "version": config.version,
        "persona_count": len(persona_registry.personas),
        "persona_hash": persona_registry.compute_hash(),
        "scena_count": len(scena_registry.scenas),
        "scena_hash": scena_registry.compute_hash(),
        "provider_count": len(provider_registry.providers),
        "provider_hash": provider_registry.compute_hash(),
    }
    app_hash = sha256_deterministic(app_config)
    
    return app, app_hash
```

### Deterministic Dependency Injection

**Requirements:**

1. **No Mutable State** — Dependencies must not capture mutable objects
2. **Deterministic Functions** — All dependencies must be pure functions
3. **Deterministic Lazy Loading** — Registry access must not trigger side effects

**Implementation:**

```python
async def get_persona_registry(request: Request) -> PersonaRegistry:
    """Deterministic dependency injection for persona registry."""
    return request.app.state.persona_registry

async def get_scena_registry(request: Request) -> ScenaRegistry:
    """Deterministic dependency injection for scena registry."""
    return request.app.state.scena_registry

async def get_provider_registry(request: Request) -> ProviderRegistry:
    """Deterministic dependency injection for provider registry."""
    return request.app.state.provider_registry

@app.post("/execute")
async def execute_handler(
    request_payload: ExecutionRequest,
    persona_registry: PersonaRegistry = Depends(get_persona_registry),
    scena_registry: ScenaRegistry = Depends(get_scena_registry),
    provider_registry: ProviderRegistry = Depends(get_provider_registry),
) -> ExecutionResponse:
    """Handle execution request deterministically."""
    # Implementation in Section 5
```

### Deterministic Registry Loading

**Requirements:**

1. **Sorted File Loading** — Load files in deterministic order (alphabetically sorted glob)
2. **Canonical Parsing** — Parse JSON with sorted keys
3. **Deterministic Ordering** — Sort entries after parsing
4. **Deterministic Hashing** — Compute hash from sorted entries

**Implementation:**

```python
class PersonaRegistry:
    def load_from_disk(self, registry_dir: Path) -> None:
        """Load personas from disk deterministically."""
        personas = {}
        
        # Sort glob results for deterministic ordering
        files = sorted(registry_dir.glob("*.json"))
        
        for filepath in files:
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
            
            # Parse JSON deterministically (sorted keys)
            persona_dict = json.loads(content, object_hook=OrderedDict)
            persona_dict = sort_dict_keys(persona_dict)
            
            # Extract ID
            persona_id = persona_dict["id"]
            personas[persona_id] = persona_dict
        
        # Sort by ID for deterministic ordering
        self.personas = dict(sorted(personas.items()))
    
    def compute_hash(self) -> str:
        """Compute deterministic hash of registry."""
        registry_dict = {
            "personas": self.personas,
            "count": len(self.personas),
        }
        return sha256_deterministic(registry_dict)
```

### Deterministic Startup Event Ordering

**Requirements:**

1. **No Async Startup Variance** — Startup events must execute in deterministic order
2. **Synchronous Initialization** — Registry loading must be synchronous
3. **No Concurrent Tasks** — No background tasks or async startup events

**Implementation:**

```python
@app.on_event("startup")
async def startup_event():
    """Deterministic startup - all initialization happens here."""
    # NOTE: No async concurrency; all operations are sequential
    
    # 1. Load personas (deterministic)
    app.state.persona_registry.load_from_disk()
    
    # 2. Load scenas (deterministic)
    app.state.scena_registry.load_from_disk()
    
    # 3. Load providers (deterministic)
    app.state.provider_registry.load_from_disk()
    
    # 4. Compute app hash (deterministic)
    app.state.app_hash = compute_app_config_hash(app)
    
    # NO CONCURRENT TASKS; all operations sequential
```

### Drift Detection Rules for App Initialization

**Drift Detection Rule 1: App Config Hash**
- Compute hash of app configuration (version, registry counts, registry hashes)
- Compare across 3+ app instantiations
- Acceptance: all hashes identical (ZERO_DRIFT)

**Drift Detection Rule 2: Registry Hash**
- Compute hash of each registry (persona, scena, provider)
- Compare across 3+ loads
- Acceptance: all hashes identical (ZERO_DRIFT)

**Drift Detection Rule 3: Startup Event Ordering**
- Log startup events in order: [persona load, scena load, provider load, app hash compute]
- Compare event sequences across 3+ startups
- Acceptance: all sequences identical (ZERO_DRIFT)

---

## 3. Deterministic Registry Loading

### Persona Registry Loading

**Schema:**
```json
{
  "id": "analyst-core@1.0",
  "name": "Analyst Core",
  "version": "1.0.0",
  "provider": "echo-basic",
  "model": "default",
  "parameters": {
    "param1": "value1",
    "param2": "value2"
  }
}
```

**Loading Algorithm:**

1. Scan `registry_dir/personas/` (sorted glob)
2. For each file:
   - Parse JSON with sorted keys
   - Validate schema (id, name, version, provider, model, parameters)
   - Add to `personas` dict
3. Sort personas by ID
4. Compute registry hash

**Determinism Points:**
- File listing order (sorted glob)
- JSON parsing (sorted keys)
- Dictionary ordering (sorted by ID)
- Hash computation (deterministic serialization)

### Scena Registry Loading

**Schema:**
```json
{
  "id": "echo-scena@1.0",
  "name": "Echo Scena",
  "version": "1.0.0",
  "spec": {
    "nodes": [...],
    "edges": [...]
  },
  "parameters": [...]
}
```

**Loading Algorithm:**

1. Scan `registry_dir/scenas/` (sorted glob)
2. For each file:
   - Parse JSON with sorted keys
   - Validate schema (id, name, version, spec, parameters)
   - Add to `scenas` dict
3. Sort scenas by ID
4. Compute registry hash

### Provider Registry Loading

**Schema:**
```json
{
  "id": "echo-basic@1.0",
  "name": "Echo Basic",
  "version": "1.0.0",
  "type": "echo",
  "endpoint": "http://localhost:8000/echo",
  "timeout_ms": 5000,
  "retry_count": 3
}
```

**Loading Algorithm:**

1. Scan `registry_dir/providers/` (sorted glob)
2. For each file:
   - Parse JSON with sorted keys
   - Validate schema (id, name, version, type, endpoint, timeout_ms, retry_count)
   - Add to `providers` dict
3. Sort providers by ID
4. Compute registry hash

### Deterministic Ordering Rules

**Global Ordering Rule:**
All entries are sorted by ID (lexicographic) after loading.

```python
# Sort personas by ID
personas_sorted = dict(sorted(personas.items()))

# Sort scenas by ID
scenas_sorted = dict(sorted(scenas.items()))

# Sort providers by ID
providers_sorted = dict(sorted(providers.items()))
```

### Drift Detection Rules for Registry Loading

**Drift Detection Rule 1: Registry File Count**
- Count files in each registry directory
- Compare across 3+ loads
- Acceptance: all counts identical

**Drift Detection Rule 2: Registry Hash**
- Compute hash of sorted registry entries
- Compare across 3+ loads
- Acceptance: all hashes identical (ZERO_DRIFT)

**Drift Detection Rule 3: Entry ID List**
- Extract list of entry IDs from registry
- Sort alphabetically
- Compare across 3+ loads
- Acceptance: all ID lists identical

---

## 4. Deterministic Health Endpoint Behaviour

### Health Endpoint Structure

**Endpoint:** `GET /health`

**Response Schema:**
```json
{
  "status": "OK",
  "version": "1.0.0",
  "registries": {
    "personas": {
      "count": 5,
      "hash": "abc123..."
    },
    "scenas": {
      "count": 3,
      "hash": "def456..."
    },
    "providers": {
      "count": 2,
      "hash": "ghi789..."
    }
  },
  "app_hash": "jkl012..."
}
```

### Deterministic Response Fields

**Field 1: status**
- Value: "OK" (hardcoded, deterministic)
- No timestamps, uptime, or dynamic fields
- Same value across all calls

**Field 2: version**
- Value: "1.0.0" (from app config, frozen)
- Same value across all calls

**Field 3: registries**
- Subdictionary with persona/scena/provider counts and hashes
- Counts computed from registry size (deterministic)
- Hashes computed from registry content (deterministic)
- Same values across all calls (assuming no registry changes)

**Field 4: app_hash**
- Hash of app configuration (computed at startup)
- Same value across all calls within same app instance

### Deterministic Metadata Normalization

**Requirements:**

1. **No Timestamps** — Response must not include `timestamp`, `created_at`, `uptime`, etc.
2. **No Counters** — Response must not include request count, call count, etc.
3. **Sorted Keys** — JSON keys must be alphabetically sorted
4. **Consistent Precision** — Numbers must be formatted consistently

**Implementation:**

```python
def health_handler(request: Request) -> dict:
    """Health check endpoint - deterministic response."""
    persona_registry = request.app.state.persona_registry
    scena_registry = request.app.state.scena_registry
    provider_registry = request.app.state.provider_registry
    
    response = {
        "app_hash": request.app.state.app_hash,
        "registries": {
            "personas": {
                "count": len(persona_registry.personas),
                "hash": persona_registry.compute_hash(),
            },
            "providers": {
                "count": len(provider_registry.providers),
                "hash": provider_registry.compute_hash(),
            },
            "scenas": {
                "count": len(scena_registry.scenas),
                "hash": scena_registry.compute_hash(),
            },
        },
        "status": "OK",
        "version": "1.0.0",
    }
    
    # Ensure deterministic JSON serialization (sorted keys)
    return serialize_deterministic(response)
```

### Drift Detection Rules for Health Endpoint

**Drift Detection Rule 1: Health Response Hash**
- Call GET /health
- Serialize response to canonical JSON (sorted keys)
- Compute SHA256 hash
- Compare across 3+ calls
- Acceptance: all hashes identical (ZERO_DRIFT)

**Drift Detection Rule 2: Response Field Consistency**
- Compare each field value across 3+ calls
- Acceptance: all field values identical

---

## 5. Deterministic Execution Endpoint Behaviour

### Request Schema

**Endpoint:** `POST /execute`

**Request Body:**
```json
{
  "persona_id": "analyst-core@1.0",
  "scena_id": "echo-scena@1.0",
  "input": "Why is the sky blue?"
}
```

**Request Validation:**
- persona_id: must exist in persona registry
- scena_id: must exist in scena registry
- input: string, non-empty

### Deterministic Request Normalization

**Step 1: Parse JSON**
- Parse HTTP request body as JSON
- Use deterministic JSON parser (ordered keys)

**Step 2: Canonicalize JSON**
- Sort all dictionary keys alphabetically
- Normalize unicode to NFC form
- Normalize whitespace (remove extraneous spaces)

**Step 3: Validate Schema**
- Check required fields (persona_id, scena_id, input)
- Check field types (all strings)

**Step 4: Compute Request Hash**
- Serialize canonicalized JSON
- Compute SHA256 hash
- Store for drift detection

**Implementation:**

```python
def normalize_execution_request(request_payload: ExecutionRequest) -> tuple[dict, str]:
    """Normalize execution request deterministically."""
    # Convert to canonical dict
    request_dict = {
        "input": request_payload.input,
        "persona_id": request_payload.persona_id,
        "scena_id": request_payload.scena_id,
    }
    
    # Sort keys
    request_dict = dict(sorted(request_dict.items()))
    
    # Normalize unicode strings to NFC
    for key in request_dict:
        if isinstance(request_dict[key], str):
            request_dict[key] = unicodedata.normalize("NFC", request_dict[key])
    
    # Compute hash
    request_hash = sha256_deterministic(request_dict)
    
    return request_dict, request_hash
```

### Deterministic Routing to Chorais

**Routing Logic:**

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
    input_text = normalized_request["input"]
    
    if persona_id not in persona_registry.personas:
        raise HTTPException(status_code=400, detail=f"Persona not found: {persona_id}")
    
    if scena_id not in scena_registry.scenas:
        raise HTTPException(status_code=400, detail=f"Scena not found: {scena_id}")
    
    # 3. Call Chorais ExecutionEngine
    from chorais.execution.engine import ExecutionEngine
    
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
        scena_id=scena_id,
        input=input_text,
        output=normalized_response.get("output"),
        status="OK",
        request_hash=request_hash,
        response_hash=response_hash,
    )
```

### Deterministic Response Normalization

**Requirements:**

1. **Sorted Keys** — All dictionary keys must be alphabetically sorted
2. **Unicode Normalization** — All strings must be NFC normalized
3. **Number Formatting** — Numbers must use consistent precision
4. **No Metadata** — No timestamps, request IDs, or execution time

**Implementation:**

```python
def normalize_execution_response(execution_result: dict) -> dict:
    """Normalize execution response deterministically."""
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

def serialize_deterministic(obj: dict) -> str:
    """Serialize object to deterministic JSON (sorted keys)."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
```

### Drift Detection Rules for Execution Endpoint

**Drift Detection Rule 1: Execution Response Hash**
- POST /execute with test request
- Serialize response to canonical JSON (sorted keys)
- Compute SHA256 hash of response
- Compare across 3+ identical requests
- Acceptance: all hashes identical (ZERO_DRIFT)

**Drift Detection Rule 2: Response Field Consistency**
- Compare each field value (output, status) across 3+ runs
- Acceptance: all field values identical

**Drift Detection Rule 3: Input/Output Hash Consistency**
- Verify request hash computed consistently
- Verify response hash computed consistently
- Compare hashes across 3+ runs
- Acceptance: all hashes identical

---

## 6. Deterministic Sutarti → Chorais Routing

### How Sutarti Calls Chorais

**Call Stack:**

```
Sutarti execute_handler()
    ↓
normalize_execution_request(request_payload)  [deterministic]
    ↓
ExecutionEngine.execute(persona_id, scena_id, input_data)  [deterministic from CIET-2.10.3]
    ↓
normalize_execution_response(result)  [deterministic]
    ↓
Sutarti ExecutionResponse
```

### Deterministic Routing Semantics

**Requirement 1: Request Path is Deterministic**
- Execution request always follows: request → normalize → validate → chorais → normalize → response
- No branching logic that could vary execution path
- All decision points (persona exists, scena exists) are deterministic

**Requirement 2: Provider Selection is Deterministic**
- Chorais selects provider based on persona definition (from registry, deterministic)
- Provider routing is deterministic (CIET-2.10.3)
- No load balancing, no random fallback

**Requirement 3: Response Routing is Deterministic**
- Chorais returns output
- Sutarti normalizes output deterministically
- No conditional response transformation

### Deterministic Error Handling

**Error Handling Paths:**

| Error Case | HTTP Status | Response | Determinism |
|------------|-------------|----------|-------------|
| Persona not found | 400 | `{"error": "Persona not found: ID"}` | ✅ Deterministic |
| Scena not found | 400 | `{"error": "Scena not found: ID"}` | ✅ Deterministic |
| Chorais execution error | 500 | `{"error": "Execution failed: ..."}` | ✅ Deterministic |
| Request validation error | 400 | `{"error": "Invalid request: ..."}` | ✅ Deterministic |

**Implementation:**

```python
def handle_error_deterministically(error: Exception) -> dict:
    """Convert error to deterministic JSON response."""
    error_dict = {
        "error": str(error),
        "status": "ERROR",
    }
    # Sort keys for deterministic serialization
    return dict(sorted(error_dict.items()))
```

### Deterministic Response Normalization

**Contract:** Given identical input X, Sutarti always produces identical response R.

**Proof:** 
- Request normalization is deterministic (canonical JSON)
- Chorais execution is deterministic (CIET-2.10.3)
- Response normalization is deterministic (canonical JSON)
- Therefore: hash(R) is identical across multiple X inputs

### Drift Detection Rules for Routing

**Drift Detection Rule 1: Request→Response Mapping**
- Map request_hash → response_hash for each execution
- Compare mappings across 3+ runs
- Acceptance: identical request_hash produces identical response_hash

**Drift Detection Rule 2: Provider Invocation Determinism**
- Log provider invocations (ID, model, input)
- Verify provider selection deterministic
- Verify provider output deterministic
- Acceptance: no variance in provider invocation or output

**Drift Detection Rule 3: Error Response Consistency**
- Verify error responses deterministic
- Verify error messages consistent
- Acceptance: identical error conditions produce identical error responses

---

## 7. Expected Artefacts

### Artefact 1: sutarti-single-instance-manifest.md

**Purpose:** Complete metadata and statistics for Sutarti single-instance execution

**Content:**
```markdown
# Sutarti Single-Instance Manifest

## Session Metadata
- Session ID: CIET-2.10.4-2026-08-25
- Tranche: Alpha Foundations Cooldown
- Execution Date: 2026-08-25
- Execution Duration: <seconds>

## App Configuration
- FastAPI Version: X.X.X
- Sutarti Version: 1.0.0
- App Config Hash: abc123...

## Registry Summary
- Persona Registry
  - Count: N personas
  - Hash: def456...
  - Entry IDs: [list of persona IDs]
  
- Scena Registry
  - Count: M scenas
  - Hash: ghi789...
  - Entry IDs: [list of scena IDs]
  
- Provider Registry
  - Count: P providers
  - Hash: jkl012...
  - Entry IDs: [list of provider IDs]

## Endpoint Summary
- Health Endpoint: /health
  - Status: OK
  - Response Hash: mno345...
  
- Execution Endpoint: /execute
  - Requests Processed: 3
  - Success Rate: 100%
  - Response Hashes: [list of hashes for each run]

## Determinism Results
- App Factory Determinism: ZERO_DRIFT
- Registry Loading Determinism: ZERO_DRIFT
- Health Endpoint Determinism: ZERO_DRIFT
- Execution Endpoint Determinism: ZERO_DRIFT
- Overall Routing Determinism: ZERO_DRIFT
- **Overall Status: ZERO_DRIFT DETECTED**

## Statistics
- Total HTTP Requests: 3
- Successful Requests: 3
- Failed Requests: 0
- Health Checks: 3
- Execution Requests: 3
```

**Storage:** `conversation_history/CIET-2.10/sutarti-single-instance-manifest.md`

### Artefact 2: sutarti-single-instance-test-suite.md

**Purpose:** Test case documentation derived from execution runs

**Content:**
```markdown
# Sutarti Single-Instance Test Suite

## Test Case 1: Health Endpoint Determinism (Run 1)
- Input: GET /health
- Expected: Deterministic JSON response
- Response Hash: mno345...
- Status: PASS

## Test Case 2: Health Endpoint Determinism (Run 2)
- Input: GET /health
- Expected: Deterministic JSON response (hash match to Run 1)
- Response Hash: mno345... ✅ MATCH
- Status: PASS

## Test Case 3: Health Endpoint Determinism (Run 3)
- Input: GET /health
- Expected: Deterministic JSON response (hash match to Runs 1-2)
- Response Hash: mno345... ✅ MATCH
- Status: PASS

## Test Case 4: Execution Endpoint Determinism (Run 1)
- Input: POST /execute {"persona_id": "analyst-core@1.0", "scena_id": "echo-scena@1.0", "input": "Why is the sky blue?"}
- Request Hash: pqr678...
- Response Hash: stu901...
- Output: "WHY IS THE SKY BLUE?"
- Status: PASS

## Test Case 5: Execution Endpoint Determinism (Run 2)
- Input: POST /execute (identical to Run 1)
- Request Hash: pqr678... ✅ MATCH
- Response Hash: stu901... ✅ MATCH
- Output: "WHY IS THE SKY BLUE?" ✅ MATCH
- Status: PASS

## Test Case 6: Execution Endpoint Determinism (Run 3)
- Input: POST /execute (identical to Runs 1-2)
- Request Hash: pqr678... ✅ MATCH
- Response Hash: stu901... ✅ MATCH
- Output: "WHY IS THE SKY BLUE?" ✅ MATCH
- Status: PASS
```

**Storage:** `conversation_history/CIET-2.10/sutarti-single-instance-test-suite.md`

### Artefact 3: sutarti-single-instance-drift-report.md

**Purpose:** Detailed drift analysis from 3+ execution runs

**Content:**
```markdown
# Sutarti Single-Instance Drift Report

## Overall Status

**ZERO_DRIFT**

## Component Assessments

- **app_factory:** ✅ ZERO DRIFT (identical config hash across all runs)
- **registry_loading:** ✅ ZERO DRIFT (identical registry hashes across all runs)
- **health_endpoint:** ✅ ZERO DRIFT (identical response hash across all runs)
- **execution_endpoint:** ✅ ZERO DRIFT (identical response hash across all runs)
- **sutarti_routing:** ✅ ZERO DRIFT (identical request/response mapping across all runs)

## Per-Run Analysis

### Run 1
- App Factory Hash: abc123...
- Persona Registry Hash: def456...
- Scena Registry Hash: ghi789...
- Provider Registry Hash: jkl012...
- Health Response Hash: mno345...
- Execution Request Hash: pqr678...
- Execution Response Hash: stu901...
- Status: **PASS**

### Run 2
- App Factory Hash: abc123... ✅ MATCH
- Persona Registry Hash: def456... ✅ MATCH
- Scena Registry Hash: ghi789... ✅ MATCH
- Provider Registry Hash: jkl012... ✅ MATCH
- Health Response Hash: mno345... ✅ MATCH
- Execution Request Hash: pqr678... ✅ MATCH
- Execution Response Hash: stu901... ✅ MATCH
- Status: **PASS**

### Run 3
- App Factory Hash: abc123... ✅ MATCH
- Persona Registry Hash: def456... ✅ MATCH
- Scena Registry Hash: ghi789... ✅ MATCH
- Provider Registry Hash: jkl012... ✅ MATCH
- Health Response Hash: mno345... ✅ MATCH
- Execution Request Hash: pqr678... ✅ MATCH
- Execution Response Hash: stu901... ✅ MATCH
- Status: **PASS**

## Conclusion

All components exhibit ZERO_DRIFT. Sutarti single-instance HTTP wrapper is fully deterministic.
```

**Storage:** `conversation_history/CIET-2.10/sutarti-single-instance-drift-report.md`

---

## 8. Edge Cases

### Edge Case 1: Registry Load Drift

**Scenario:** Registry files are loaded from disk; filesystem may return entries in different orders.

**Risk:** Registry hashes differ between runs.

**Mitigation:**
- Implement sorted glob() for file listing
- Implement sorted dictionary ordering after parsing
- Verify registry hash identical across 3+ loads

**Validation:**
```python
# Load registry 3 times
hashes = [PersonaRegistry().load_from_disk().compute_hash() for _ in range(3)]
assert len(set(hashes)) == 1  # All hashes identical
```

### Edge Case 2: Endpoint Response Drift

**Scenario:** Endpoint response includes timestamps, request IDs, or other dynamic fields.

**Risk:** Response hashes differ between runs.

**Mitigation:**
- Remove all dynamic fields from response
- Hardcode version, status
- Use registry hashes (deterministic) instead of dynamic counts
- Test response determinism explicitly

**Validation:**
```python
# Call health endpoint 3 times
responses = [requests.get("http://localhost:8000/health").json() for _ in range(3)]
hashes = [sha256(json.dumps(r, sort_keys=True).encode()) for r in responses]
assert len(set(hashes)) == 1  # All hashes identical
```

### Edge Case 3: Routing Drift

**Scenario:** Request routing to Chorais may vary based on persona selection, provider availability, etc.

**Risk:** Same request produces different output due to routing variance.

**Mitigation:**
- Persona selection is deterministic (from registry, hardcoded)
- Provider selection is deterministic (from persona definition)
- Provider invocation is deterministic (CIET-2.10.3)
- Validate request→response mapping across runs

**Validation:**
```python
# Execute same request 3 times
request = ExecutionRequest(persona_id="analyst-core@1.0", scena_id="echo-scena@1.0", input="test")
responses = [client.post("/execute", json=request.dict()) for _ in range(3)]
response_hashes = [sha256(json.dumps(r.json(), sort_keys=True).encode()) for r in responses]
assert len(set(response_hashes)) == 1  # All hashes identical
```

### Edge Case 4: Error Normalization Drift

**Scenario:** Error responses may vary based on exception type, message, or traceback.

**Risk:** Error responses differ between runs.

**Mitigation:**
- Normalize all errors to deterministic JSON format
- Use consistent error messages
- No tracebacks or debug info in error responses
- Test error response determinism explicitly

**Validation:**
```python
# Trigger same error 3 times (e.g., persona not found)
request = ExecutionRequest(persona_id="nonexistent", scena_id="echo-scena@1.0", input="test")
responses = [client.post("/execute", json=request.dict()) for _ in range(3)]
response_hashes = [sha256(json.dumps(r.json(), sort_keys=True).encode()) for r in responses]
assert len(set(response_hashes)) == 1  # All error responses identical
```

### Edge Case 5: Startup Event Ordering Drift

**Scenario:** Async startup events may execute in different orders.

**Risk:** Registry loading order varies; registry state differs.

**Mitigation:**
- Use synchronous startup (no async/concurrent events)
- Explicitly order startup steps: load personas → load scenas → load providers
- Verify startup order deterministic

**Validation:**
```python
# Instrument startup events
startup_log = []

@app.on_event("startup")
async def startup():
    startup_log.append("start")
    app.state.persona_registry.load_from_disk()
    startup_log.append("personas_loaded")
    # ... etc

# Restart app 3 times; verify startup_log identical
```

---

## 9. Risk Analysis

### Technical Risks

#### Risk 1: JSON Serialization Variance (MEDIUM)

**Description:** Python's `json` module may serialize objects differently across Python versions or invocations.

**Evidence:** Different field ordering in JSON output, different float precision, different unicode handling.

**Impact:** Response hashes differ between runs → DRIFT_DETECTED → acceptance fails.

**Mitigation:**
- Use deterministic JSON encoder with `sort_keys=True`
- Use consistent separators: `separators=(",", ":")`
- Implement custom float formatter for consistent precision
- Use `ensure_ascii=False` for unicode handling

**Validation:** Test JSON serialization with edge cases (unicode, numbers, nested objects).

#### Risk 2: Unicode Normalization Variance (MEDIUM)

**Description:** Unicode strings may be represented as composed or decomposed forms.

**Evidence:** Input "é" may be U+00E9 (composed) or U+0065 U+0301 (decomposed); JSON output differs.

**Impact:** Request/response hashes differ for semantically identical inputs → DRIFT_DETECTED.

**Mitigation:**
- Normalize all strings to NFC form before processing
- Apply normalization at request ingestion and response serialization
- Use `unicodedata.normalize("NFC", s)` consistently

**Validation:** Test with composed/decomposed unicode inputs.

#### Risk 3: FastAPI Async Non-Determinism (HIGH)

**Description:** FastAPI uses async I/O; async execution order may vary.

**Evidence:** Multiple concurrent requests may execute in different orders; observable effects (middleware, logging) may vary.

**Impact:** State leakage between requests → behavior variance → DRIFT_DETECTED.

**Mitigation:**
- Single-instance validation uses sequential requests (no concurrency)
- No shared mutable state between requests
- No background tasks or async events
- Dependencies are pure functions

**Validation:** Execute sequential requests; verify no concurrency effects.

#### Risk 4: Filesystem Variance (MEDIUM)

**Description:** Filesystem may return directory entries in different orders across runs or systems.

**Evidence:** `os.listdir()` provides no ordering guarantee; registry files loaded in different order.

**Impact:** Registry loading order varies → registry hash differs → DRIFT_DETECTED.

**Mitigation:**
- Use `sorted(Path.glob(...))` for deterministic file ordering
- Sort registry entries by ID after loading
- Verify registry hash deterministic

**Validation:** Load registry 3+ times; verify identical hashes.

#### Risk 5: Provider Timeout/Retry Variance (MEDIUM)

**Description:** Provider calls may timeout or retry differently under load.

**Evidence:** Network latency varies; provider availability may vary.

**Impact:** Execution result varies or fails → DRIFT_DETECTED.

**Mitigation:**
- Single-instance validation uses local provider (echo, no network)
- Chorais provider routing is deterministic (CIET-2.10.3)
- No actual timeout/retry variance expected
- Validate provider determinism inherited from CIET-2.10.3

**Validation:** Verify provider invocation deterministic.

### Determinism Risks

#### Risk 6: State Leakage Between Requests (HIGH)

**Description:** Mutable state captured in request handlers may persist across requests.

**Evidence:** Request count, registry modification, cache updates.

**Impact:** Same request produces different output depending on history → DRIFT_DETECTED.

**Mitigation:**
- All dependencies must be stateless (pure functions)
- Registry is read-only during requests
- No mutable caches or counters
- Explicitly test state isolation

**Validation:** Verify no state modification during request handling.

#### Risk 7: Dependency Injection Side Effects (MEDIUM)

**Description:** FastAPI dependency injection may capture mutable state (e.g., app instance).

**Evidence:** Dependencies accessed from `request.app` may have mutated state.

**Impact:** Different requests access different dependency state → DRIFT_DETECTED.

**Mitigation:**
- All dependencies are deterministic functions
- Registry objects are immutable after loading
- Verify dependencies do not have side effects

**Validation:** Explicitly test dependency isolation.

### Runtime-System Risks

#### Risk 8: Chorais Execution Non-Determinism (INHERITED)

**Description:** Chorais runtime may be non-deterministic (outside CIET-2.10.4 scope).

**Evidence:** CIET-2.10.3 must validate Chorais determinism first.

**Impact:** Chorais output varies → Sutarti output varies → DRIFT_DETECTED.

**Mitigation:**
- Assume Chorais is deterministic (CIET-2.10.3 responsibility)
- CIET-2.10.4 focuses on HTTP wrapper determinism
- If Chorais fails, CIET-2.10.3 must be revisited

**Validation:** Validate Chorais determinism via CIET-2.10.3 baseline.

### Drift Amplification Risks

#### Risk 9: Drift Accumulation in Multi-Instance (FUTURE)

**Description:** If single-instance is non-deterministic, multi-instance (CIET-2.10.5) will amplify drift.

**Evidence:** CIET-2.10.5 involves load balancing, routing variance, network delays.

**Impact:** Multiple instances diverge in state → eventual consistency required.

**Mitigation:**
- CIET-2.10.4 must achieve ZERO_DRIFT before CIET-2.10.5
- Single-instance baseline prevents drift amplification
- Multi-instance can assume single-instance determinism

**Validation:** Enforce CIET-2.10.4 acceptance gate before CIET-2.10.5.

#### Risk 10: Registry Inconsistency Across Instances (FUTURE)

**Description:** Registry may diverge across distributed instances (CIET-2.10.6 responsibility).

**Evidence:** Registry updates not synchronized; instances load different registry versions.

**Impact:** Different instances route requests differently → inconsistent behavior.

**Mitigation:**
- CIET-2.10.4 loads registry once at startup (immutable)
- CIET-2.10.6 will add distributed registry synchronization
- Single-instance baseline assumes no registry updates

**Validation:** Validate registry immutability during CIET-2.10.4.

---

## 10. Architectural Commentary

### Strengths

#### Strength 1: Deterministic Layering
The architecture clearly separates concerns:
- HTTP layer (Sutarti)
- Determinism layer (request/response normalization)
- Execution layer (Chorais, deterministic by CIET-2.10.3)

This separation makes it easy to identify drift sources. If CIET-2.10.4 fails, we know drift is in HTTP/normalization layer (not Chorais).

**Rating:** ✅ Strong

#### Strength 2: Immutable Registry Design
Registries are loaded once at startup and remain immutable during requests. This prevents state leakage and request interference.

**Rating:** ✅ Strong

#### Strength 3: Canonical JSON Encoding
Using sorted-key JSON serialization ensures identical JSON across runs. This is a simple but effective technique for determinism.

**Rating:** ✅ Strong

#### Strength 4: Inherited Determinism from CIET-2.10.3
Sutarti doesn't need to worry about Chorais execution determinism; it inherits the validation from CIET-2.10.3. This allows focused testing of HTTP layer determinism.

**Rating:** ✅ Strong

### Fragilities

#### Fragility 1: Python JSON Encoder Variance
The standard `json` module may vary across Python versions. If the codebase runs on different Python versions, JSON serialization could differ.

**Mitigation:** Pin Python version in deployment; test JSON serialization explicitly.

**Rating:** ⚠️ Medium Risk

#### Fragility 2: FastAPI Request Handling Non-Determinism
FastAPI uses async; if we're not careful with dependency injection or middleware, async execution order could introduce variance.

**Mitigation:** Sequential request execution in single-instance (no true concurrency); explicit testing of request isolation.

**Rating:** ⚠️ Medium Risk

#### Fragility 3: Unicode Handling Edge Cases
Unicode normalization is not handled everywhere. If unicode strings appear in unexpected places (e.g., persona IDs with combining characters), drift could occur.

**Mitigation:** Strict schema validation; normalize all user-provided strings.

**Rating:** ⚠️ Low Risk

#### Fragility 4: Floating Point Precision
Numbers in responses (e.g., registry count, hash values) could differ in formatting. If precision is inconsistent, JSON output differs.

**Mitigation:** Use consistent number formatting (e.g., always JSON integers); avoid floating point in API responses.

**Rating:** ⚠️ Low Risk

### Improvements

#### Improvement 1: Explicit Determinism Testing
The blueprint defines drift detection rules, but doesn't mandate explicit test harness. Recommend creating `test_ciet_2_10_4_execution.py` that:
- Instantiates app 3+ times
- Measures app config hash consistency
- Calls health endpoint 3+ times
- Calls execution endpoint 3+ times
- Verifies ZERO_DRIFT across all components

**Status:** ⏳ Awaiting unified execution implementation.

#### Improvement 2: Registry Schema Validation
The blueprint defines registry schemas, but doesn't specify validation rules. Recommend:
- JSON schema validation on load
- Strict type checking (persona_id must be string, not number)
- Explicit error messages if schema validation fails

**Status:** ⏳ Awaiting implementation.

#### Improvement 3: Deterministic Logging (Future)
CIET-2.10.7 (Presence & Observability Surface) should add logging/tracing without introducing non-determinism. Recommend:
- Structured logging with deterministic fields
- No timestamps or request IDs in logs (use hash-based identifiers)
- Observability data separated from execution path

**Status:** ⏳ Deferred to CIET-2.10.7.

#### Improvement 4: Load Testing (Future)
CIET-2.10.5 (Multi-Instance Sutarti) will introduce concurrency. Pre-emptively recommend:
- Load test to identify async execution order variance
- Measure latency variance across runs
- Validate request routing under load

**Status:** ⏳ Deferred to CIET-2.10.5.

### Deferred to Future Tranches

#### Deferral 1: Multi-Instance Load Balancing (CIET-2.10.5)
Single-instance is sequential. Multi-instance will need:
- Request distribution algorithm
- Load balancing determinism
- Concurrent request handling without drift

**Why Defer:** Single-instance baseline is simpler and validates HTTP layer independently.

#### Deferral 2: Distributed Registry Synchronization (CIET-2.10.6)
Single-instance loads registry once. Distributed will need:
- Registry consistency protocol
- Consensus mechanism
- Registry update propagation

**Why Defer:** Single-instance assumes immutable registry; synchronization adds complexity.

#### Deferral 3: Observability & Monitoring (CIET-2.10.7)
Single-instance focuses on determinism. Observability will need:
- Deterministic metrics collection
- Tracing without non-determinism
- Alerting based on determinism violations

**Why Defer:** Observability is orthogonal to execution determinism.

### Strategic Assessment

**CIET-2.10.4 is a critical milestone.** It establishes:

1. **HTTP Protocol Contract** — Sutarti ↔ Chorais is deterministic
2. **Single-Instance Baseline** — Sequential execution proves no async variance
3. **Registry Governance** — Registry loading is deterministic
4. **Integration Validation** — Chorais determinism survives HTTP stack

**Success here enables:**
- CIET-2.10.5 (Multi-Instance) — Build on proven HTTP determinism
- CIET-2.10.6 (Distributed Registry) — Assume single-instance determinism
- CIET-2.10.7 (Observability) — Add monitoring without breaking determinism

**Failure here blocks all downstream work.** If Sutarti single-instance exhibits DRIFT_DETECTED, we must debug and fix before moving forward.

**Recommendation:** Implement CIET-2.10.4 execution harness with aggressive testing of all edge cases identified in Section 8. Validate ZERO_DRIFT rigorously before acceptance.

---

**Blueprint Complete:** ✅ All 10 sections defined  
**Ready for Unified Execution:** ✅ YES  
**Next Action:** Awaiting CIET-2.10.4 unified execution prompt
