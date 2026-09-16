# CIET-2.10.3 Technical Blueprint
## Local Execution Test Suite

**Document Version:** 1.0.0  
**Generated:** 2026-08-25  
**Tranche:** CIET-2.10.3 — Local Execution Test Suite  
**Status:** Technical Blueprint (Phase: Implementation Planning)

---

## 1. Local Execution Architecture Overview

### 1.1 Role in CIET-2.10.x Release Plan

CIET-2.10.3 represents the **first runtime-level execution** of Chorais as a functional system. Prior tranches (CIET-2.7.1 through CIET-2.9.x) validated individual layers through contract audits and contract compliance testing. CIET-2.10.3 integrates these audited layers into a deterministic end-to-end execution pipeline.

**Position in Release Plan:**
- **CIET-2.10.1–2.10.2:** Framework validation and cross-engine audit
- **CIET-2.10.3:** ← First local execution (THIS TICKET)
- **CIET-2.10.4:** Single-instance Sutarti wrapper (distributed engine)
- **CIET-2.10.5:** Multi-instance Sutarti scaling
- **CIET-2.10.6:** Distributed registry activation
- **CIET-2.10.7:** Presence & observability surface

### 1.2 Component Relationships

The local execution layer orchestrates four core subsystems:

```
[Chord Loader]
    ↓
[Scena Parser]
    ↓
[Persona Executor] ← [Cluster Executor] ← [Assembly Executor]
    ↓
[Provider Router]
    ↓
[Output Validator]
```

**Component Contracts:**

| Component | Input | Output | Contract |
|-----------|-------|--------|----------|
| **Chord Loader** | Chord file/spec | Normalized chord IR | Deterministic ingestion, metadata extraction |
| **Scena Parser** | Scena spec | Canonical scena structure | Deterministic grammar, parse tree, normalization |
| **Persona Executor** | PersonaIR + input | PersonaResult (output + metadata) | Deterministic execution, provider routing, memory binding |
| **Cluster Executor** | ClusterIR + input | ClusterResult (selected output + arbitration) | Deterministic persona routing, first-success arbitration |
| **Assembly Executor** | AssemblyIR + input | AssemblyResult (final outputs + graph metadata) | Deterministic DAG topological sort, node execution order |
| **Provider Router** | Provider name + request | ProviderResponse | Deterministic provider selection, X.9 enforcement, retry/fallback |
| **Output Validator** | Multiple outputs | Drift report + consensus | Bit-identical comparison, hash-based validation |

### 1.3 Deterministic End-to-End Execution Semantics

CIET-2.10.3 execution follows a **canonical determinism model**:

1. **Input Identity:** Same input → Identical chord load
2. **Parse Identity:** Same chord → Identical scena structure
3. **Execution Identity:** Same scena + persona → Identical execution trace
4. **Routing Identity:** Same execution trace → Identical provider invocation
5. **Output Identity:** Same provider invocation → Identical output

**Key Invariants:**
- All random-like operations (UUID generation, sorting) are seeded from input hash
- All dictionary iteration follows sorted key order
- All timestamps are deterministic (frozen for CIET-2.10.3)
- All provider invocations are recorded with full call signature
- All memory operations are ordered and sequenced

### 1.4 Deterministic Execution Lifecycle

```
LOAD → PARSE → EXECUTE → ROUTE → VALIDATE → OUTPUT
  ↓       ↓        ↓        ↓        ↓         ↓
 Hash   Hash    Trace    Signal  Compare   Result
  ↓       ↓        ↓        ↓        ↓         ↓
Norm    Norm    Snapshot Record  Validate  Report
```

---

## 2. Deterministic Chord Loading

### 2.1 Deterministic Chord Ingestion Rules

Chord ingestion normalizes external representations into canonical AssemblyIR:

**Input Normalization:**
- All input encodings (UTF-8, JSON, YAML, binary) → Canonical byte sequence
- Character normalization (NFC form, whitespace collapsing)
- Structural canonicalization (key sorting, duplicate removal)

**Deterministic Ingestion Contract:**
```python
# Input chord spec
chord_spec = {
    "name": "test-chord",
    "version": "1.0.0",
    "nodes": {
        "node_b": {...},
        "node_a": {...},  # Order should not matter
    }
}

# Canonical ingestion
chord_ir = load_chord_deterministic(chord_spec)

# INVARIANT: Hash(chord_ir) is identical across all 3+ runs
# INVARIANT: Key order is always sorted (node_a, node_b)
# INVARIANT: All metadata is attached deterministically
```

**Metadata Extraction:**
- Assembly ID, version, profile
- Node count, edge count, depth
- Provider references, memory bindings, tool references
- Structural hash (SHA256 of canonical form)

### 2.2 Deterministic Chord Normalization Rules

Normalization ensures idempotency across multiple loads:

**Structural Canonicalization:**
1. Sort all dict keys lexicographically
2. Remove duplicate edges (keep first occurrence)
3. Validate node references (all edges point to existing nodes)
4. Normalize string values (strip whitespace, coerce types)
5. Freeze node/edge ordering via sorted iteration

**Type Canonicalization:**
- All numeric values → float or int (consistent type)
- All boolean values → true/false (JSON)
- All null values → None (Python representation)
- All nested structures → Recursively canonicalize

**Hash Generation:**
```python
# Canonical form includes:
{
    "assembly_id": str,
    "version": str,
    "profile": str,
    "nodes": { sorted keys },
    "edges": [ sorted list ],
    "metadata": { sorted keys },
}

# SHA256 hash of JSON.dumps(canonical_form, sort_keys=True)
chord_hash = sha256(json.dumps(canonical_form, sort_keys=True).encode()).hexdigest()
```

### 2.3 Deterministic Chord Metadata Extraction

Metadata is extracted from chord structure in deterministic order:

**Provider Binding Extraction:**
1. Scan all nodes for provider references (deterministic iteration order)
2. Extract provider name, version, capability
3. Normalize provider identity (namespace/name@version)
4. Build provider registry map (sorted by provider ID)

**Tool/Memory Binding Extraction:**
1. Scan all nodes for tool references
2. Scan all nodes for memory scope references
3. Normalize binding identities
4. Build sorted reference lists for deterministic iteration

**Execution Envelope Metadata:**
- Execution mode (local, distributed, replayed)
- Determinism level (strict, relaxed, replay)
- Tracing flags (record_provider_calls, record_memory, record_safety)

### 2.4 Drift Detection Rules for Chord Loading

Drift detection compares three runs to identify non-deterministic behavior:

**Structural Drift:**
- Hash mismatch between runs
- Node count, edge count, depth mismatch
- Key ordering mismatch (should not occur)
- Reference resolution failures

**Metadata Drift:**
- Provider binding changes across runs
- Tool/memory binding changes
- Metadata field value changes

**Detection Procedure:**
```python
run_1_hash = load_and_hash_chord(spec, run_id="run_1")
run_2_hash = load_and_hash_chord(spec, run_id="run_2")
run_3_hash = load_and_hash_chord(spec, run_id="run_3")

assert run_1_hash == run_2_hash, f"Drift between run_1 and run_2"
assert run_2_hash == run_3_hash, f"Drift between run_2 and run_3"
```

### 2.5 Validation Across 3+ Runs

**CIET-2.10.3 Chord Loading Validation:**
1. Load chord spec 3 times (fresh runtime each time)
2. Compute SHA256 hash of each canonical form
3. Compare: run_1_hash == run_2_hash == run_3_hash
4. Record timestamps (frozen for CIET-2.10.3)
5. Generate drift report (0 drift = pass)

**Acceptance Criterion:** Chord loading succeeds 100% across 3+ runs with zero drift.

---

## 3. Deterministic Scena Parsing

### 3.1 Deterministic Scena Grammar Loading

Scena parsing applies a deterministic grammar to chord structure:

**Grammar Loading Contract:**
- Load grammar from canonical location (frozen version)
- Normalize grammar rules (remove comments, sort alternatives)
- Compute grammar hash (deterministic grammar identity)
- Validate grammar version compatibility

**Grammar Rules (Canonical Subset):**
```
scena := assembly_id parameters provider_config cluster_config

assembly_id := "assembly" ":" identifier

parameters := "parameters" ":" "{" param_list "}"
param_list := param ("," param)*
param := identifier "=" value

provider_config := "provider" ":" identifier ("@" version)?

cluster_config := "cluster" ":" "{" persona_list "}"
persona_list := persona_ref ("," persona_ref)*
persona_ref := identifier "@" version
```

**Grammar Normalization:**
1. Remove whitespace/comments
2. Sort alternatives deterministically
3. Freeze rule ordering
4. Compute rule precedence hash

### 3.2 Deterministic Scena Parse Tree Construction

Parse tree construction follows a **shift-reduce** deterministic parser:

**Parse State Machine:**
1. **Initialize:** Empty stack, input tokens, rule index 0
2. **Shift:** Push next token onto stack
3. **Reduce:** Apply grammar rules in sorted order (deterministic precedence)
4. **Accept:** Reduce to single scena node on stack
5. **Reject:** Report parse error (structured, reproducible)

**Deterministic Reduction:**
```python
# Input scena spec
scena_spec = {
    "assembly_id": "my-assembly",
    "parameters": {"input": "hello", "config": "default"},
    "provider": "openai@v1",
    "cluster": ["persona_a@1.0", "persona_b@1.0"],  # Order matters
}

# Canonical parse: Apply grammar rules in sorted order
parse_tree = {
    "type": "scena",
    "children": [
        {"type": "assembly_id", "value": "my-assembly"},
        {"type": "parameters", "children": [
            {"type": "param", "name": "config", "value": "default"},
            {"type": "param", "name": "input", "value": "hello"},
        ]},
        {"type": "provider", "value": "openai@v1"},
        {"type": "cluster", "children": [
            {"type": "persona_ref", "value": "persona_a@1.0"},
            {"type": "persona_ref", "value": "persona_b@1.0"},
        ]},
    ],
}

# Parse tree is normalized: sorted parameters, sorted persona list
parse_tree_hash = sha256(json.dumps(parse_tree, sort_keys=True).encode()).hexdigest()
```

### 3.3 Deterministic Scena Normalization Rules

Scena normalization ensures idempotent parsing:

**Parameter Normalization:**
1. Sort parameters by key name
2. Type-coerce values (string → str, number → float/int)
3. Normalize nested parameter structures
4. Validate parameter presence/absence against schema

**Persona Reference Normalization:**
1. Sort persona references by (name, version)
2. Validate persona references exist in registry
3. Normalize version strings (e.g., "1" → "1.0.0")

**Provider Configuration Normalization:**
1. Normalize provider name (lowercase, remove whitespace)
2. Normalize version (semantic versioning)
3. Validate provider exists in registry
4. Extract provider capabilities (for later routing)

### 3.4 Drift Detection Rules for Scena Parsing

**Parse Tree Drift:**
- AST structure mismatch (different node types, child counts)
- Terminal value changes (token text mismatch)
- Annotation mismatch (line/column info can vary; ignore)

**Semantic Drift:**
- Parameter value changes across runs
- Persona reference list changes
- Provider configuration changes

**Detection Procedure:**
```python
run_1_tree = parse_scena_deterministic(spec, run_id="run_1")
run_2_tree = parse_scena_deterministic(spec, run_id="run_2")
run_3_tree = parse_scena_deterministic(spec, run_id="run_3")

run_1_hash = hash_parse_tree(run_1_tree)
run_2_hash = hash_parse_tree(run_2_tree)
run_3_hash = hash_parse_tree(run_3_tree)

assert run_1_hash == run_2_hash == run_3_hash
```

### 3.5 Validation Across 3+ Runs

**CIET-2.10.3 Scena Parsing Validation:**
1. Parse scena spec 3 times (fresh parser instance each time)
2. Compute hash of each parse tree
3. Compare: run_1_hash == run_2_hash == run_3_hash
4. Validate no parsing errors across any run
5. Generate parsing drift report (0 drift = pass)

**Acceptance Criterion:** Scena parsing succeeds 100% across 3+ runs with zero drift.

---

## 4. Deterministic Persona Execution

### 4.1 Deterministic Persona Selection Rules

Persona selection maps cluster/assembly nodes to concrete PersonaIR instances:

**Selection Algorithm:**
1. Resolve persona reference (name@version) from node definition
2. Lookup persona in registry by (name, version)
3. Validate persona exists and is enabled
4. Extract provider binding from persona config
5. Return PersonaIR with canonical fields

**Deterministic Persona Resolution:**
```python
# Node definition references persona
node = {
    "using": "chat_bot@1.0",
    "provider_override": "openai",
    "model_override": "gpt-4",
    "args": {"temperature": 0.7},
}

# Deterministic resolution
persona_canonical = resolve_persona_deterministic(
    node.using,  # "chat_bot@1.0"
    registry=global_persona_registry,
)

# Extract from canonical form
persona_ir = PersonaIR(
    name=persona_canonical.name,
    version=persona_canonical.version,
    provider_ref=persona_canonical.provider_ref,
    tool_refs=tuple(sorted(persona_canonical.tool_refs)),
    memory_refs=tuple(sorted(persona_canonical.memory_refs)),
    fields=freeze_mapping(persona_canonical.fields),
    canonical_hash=persona_canonical.canonical_hash,
)
```

**Key Invariants:**
- Persona selection is deterministic (no randomness)
- Provider binding is resolved before execution
- All persona metadata is attached canonically
- Persona identity is frozen (canonical_hash)

### 4.2 Deterministic Persona Execution Semantics

Persona execution follows a deterministic state machine:

**Execution Stages:**
1. **Initialize Context:** Build execution context with canonical metadata
2. **Pre-Safety Check:** Validate input against safety policies (deterministic ordering)
3. **Memory Retrieve:** Fetch memory entries in sorted order
4. **Normalize Request:** Build provider request with deterministic field ordering
5. **Invoke Provider:** Call provider backend (recorded for drift detection)
6. **Post-Safety Check:** Validate output against safety policies
7. **Memory Writeback:** Store execution results in memory (deterministic ordering)
8. **Return Result:** PersonaResult with output, metadata, and logs

**Deterministic Execution Trace:**
```python
@dataclass(slots=True)
class PersonaExecutionTrace:
    execution_id: str
    persona_id: str
    input_hash: str  # SHA256 of input
    
    # Execution stages with timestamps (frozen)
    context_init_time: float
    pre_safety_violations: list[str]  # Sorted
    memory_entries_retrieved: list[str]  # Sorted by ID
    provider_name: str
    provider_request: dict  # Sorted keys
    provider_response: dict  # Sorted keys
    post_safety_violations: list[str]  # Sorted
    memory_entries_written: list[str]  # Sorted by ID
    
    output: str
    execution_hash: str  # SHA256 of (input_hash, execution trace)
```

**Determinism Guarantees:**
- Same PersonaIR + same input → Same execution_hash
- Same execution_hash → Bit-identical provider invocation
- Same provider invocation → Identical output (modulo provider nondeterminism)

### 4.3 Deterministic Persona Output Normalization

Output normalization ensures consistent representation:

**Output Type Normalization:**
- String output → UTF-8 normalized (NFC form)
- Numeric output → Canonical float/int representation
- Structured output (dict/list) → JSON with sorted keys
- Null output → Empty string or None (consistent)

**Output Metadata Normalization:**
- Provider metadata → Sorted keys
- Token usage → Integer values
- Latency → Milliseconds (rounded)
- Timestamps → ISO 8601 format (frozen for CIET-2.10.3)

**Deterministic Output Hash:**
```python
output_payload = {
    "text": normalized_output_text,
    "provider": provider_name,
    "model": model_name,
    "metadata": sorted_provider_metadata,
    "tokens": {"input": tokens_in, "output": tokens_out},
}
output_hash = sha256(json.dumps(output_payload, sort_keys=True).encode()).hexdigest()
```

### 4.4 Drift Detection Rules for Persona Execution

**Execution Drift:**
- execution_hash mismatch between runs
- provider_request field value changes
- provider_response field value changes
- Memory entry list changes (count or ordering)

**Safety Drift:**
- pre_safety_violations differ between runs
- post_safety_violations differ between runs
- Safety gate applied/not applied inconsistently

**Provider Drift:**
- Provider name changes
- Model name changes
- Provider invocation fails inconsistently
- Response structure changes

**Detection Procedure:**
```python
trace_1 = execute_persona_with_trace(persona_ir, input_data, run_id="run_1")
trace_2 = execute_persona_with_trace(persona_ir, input_data, run_id="run_2")
trace_3 = execute_persona_with_trace(persona_ir, input_data, run_id="run_3")

assert trace_1.execution_hash == trace_2.execution_hash == trace_3.execution_hash
assert trace_1.provider_request == trace_2.provider_request == trace_3.provider_request
assert trace_1.output == trace_2.output == trace_3.output
```

### 4.5 Validation Across 3+ Runs

**CIET-2.10.3 Persona Execution Validation:**
1. Execute persona 3 times with identical input
2. Capture full execution trace for each run
3. Compare execution hashes (must be identical)
4. Compare provider requests (must be identical)
5. Compare outputs (must be identical)
6. Generate execution drift report

**Acceptance Criterion:** Persona execution succeeds 100% across 3+ runs with zero drift in execution and output.

---

## 5. Deterministic Provider Routing

### 5.1 Deterministic Provider Selection Rules

Provider selection maps persona provider bindings to concrete provider adapters:

**Selection Algorithm:**
1. Extract provider name from persona config (explicit or from registry)
2. Extract model name from persona config (or use default)
3. Validate provider exists in registry and is enabled
4. Check X.9 enforcement gate (deterministic access control)
5. Resolve provider capabilities (for feature support validation)
6. Return selected provider identity (name@version@capability)

**Deterministic Provider Resolution:**
```python
# Persona has provider binding
persona_config = {
    "provider": "openai",
    "model": "gpt-4",
    "temperature": 0.7,
    "max_tokens": 512,
}

# Deterministic selection
provider_id = select_provider_deterministic(
    provider_name=persona_config["provider"],
    model_name=persona_config["model"],
    registry=global_provider_registry,
    x9_context=execution_context,  # For enforcement gate
)

# X.9 enforcement gate (deterministic access control)
x9_result = run_x9_gate_deterministic(
    call_site="persona_executor",
    category="providers",
    entry_name=provider_id,
    metadata=build_x9_metadata(execution_context),
)

if not x9_result.allowed:
    raise ProviderExecutionError(f"X.9 enforcement blocked provider: {x9_result.reason}")
```

**Key Invariants:**
- Provider selection is deterministic (sorted candidates, first in order)
- X.9 enforcement is always applied (deterministic access control)
- Provider capabilities are cached (deterministic validation)
- Provider identity is immutable during execution

### 5.2 Deterministic Provider Routing Semantics

Provider routing constructs a deterministic request and executes the provider:

**Routing Pipeline:**
1. **Signal Construction:** Build ProviderSignal from persona output + memory
2. **Request Construction:** Build ProviderRequest with deterministic field ordering
3. **Provider Selection:** Choose provider adapter (already deterministic)
4. **Retry Policy:** Apply deterministic retry logic (linear backoff, sorted fallback list)
5. **Provider Invocation:** Call provider backend (mocked or real)
6. **Response Normalization:** Normalize response structure
7. **Error Handling:** Deterministic error classification and retry

**Deterministic Request Construction:**
```python
request = ProviderRequest(
    provider_name=persona_config["provider"],
    model_name=persona_config["model"],
    signal=ProviderSignal(
        text=normalized_prompt,
        source="user",  # Deterministic source
        timestamp=frozen_timestamp,  # Frozen for CIET-2.10.3
        metadata={
            "request_id": request_id,
            "persona_id": persona_id,
            # All metadata sorted
        },
    ),
    parameters={
        "temperature": float(persona_config.get("temperature", 0.0)),
        "max_tokens": int(persona_config.get("max_tokens", 512)),
        # All parameters sorted
    },
    metadata={
        "scena_name": scena_name,
        "request_id": request_id,
        # All metadata sorted
    },
)

# Request hash is deterministic
request_hash = sha256(json.dumps(request.to_dict(), sort_keys=True).encode()).hexdigest()
```

**Retry and Fallback (Deterministic):**
- Retry policy: exponential backoff (deterministic intervals)
- Fallback list: sorted provider names
- Max retries: fixed (e.g., 3 retries)
- Fallback trigger: deterministic error classification

### 5.3 Deterministic Provider Output Normalization

Output normalization ensures consistent response structure:

**Response Normalization:**
1. Extract output text (look for "output", "text", "result" fields in order)
2. Validate output is non-empty string
3. Extract provider metadata (sorted keys)
4. Extract token usage (input_tokens, output_tokens)
5. Extract latency (milliseconds, rounded)

**Normalized Response:**
```python
normalized_response = ProviderResponse(
    provider_name=request.provider_name,
    model_name=request.model_name,
    output_text=extracted_output,
    raw_output=dict(raw_response),  # Sorted keys
    metadata={
        "tokens_in": int(usage.get("prompt_tokens", 0)),
        "tokens_out": int(usage.get("completion_tokens", 0)),
        "latency_ms": int(latency_ms),
        # All metadata sorted
    },
)

# Response hash is deterministic
response_hash = sha256(json.dumps(normalized_response.to_dict(), sort_keys=True).encode()).hexdigest()
```

### 5.4 Drift Detection Rules for Provider Routing

**Routing Drift:**
- Provider selection changes across runs
- Model name changes across runs
- Request structure changes (field values, ordering)

**Response Drift:**
- response_hash mismatch between runs
- Output text changes
- Metadata changes (tokens, latency)
- Error behavior changes (success/failure inconsistency)

**Fallback Drift:**
- Fallback is triggered inconsistently
- Fallback provider changes
- Fallback succeeds/fails inconsistently

**Detection Procedure:**
```python
route_1 = route_to_provider_deterministic(persona_ir, input_data, run_id="run_1")
route_2 = route_to_provider_deterministic(persona_ir, input_data, run_id="run_2")
route_3 = route_to_provider_deterministic(persona_ir, input_data, run_id="run_3")

assert route_1.request_hash == route_2.request_hash == route_3.request_hash
assert route_1.provider_name == route_2.provider_name == route_3.provider_name
assert route_1.model_name == route_2.model_name == route_3.model_name
assert route_1.response_hash == route_2.response_hash == route_3.response_hash
```

### 5.5 Validation Across 3+ Runs

**CIET-2.10.3 Provider Routing Validation:**
1. Route to provider 3 times with identical persona + input
2. Capture routing trace for each run (request, provider, response)
3. Compare request hashes (must be identical)
4. Compare provider selections (must be identical)
5. Compare response hashes (must be identical)
6. Generate routing drift report

**Acceptance Criterion:** Provider routing succeeds 100% across 3+ runs with zero drift in routing and response.

---

## 6. Deterministic Output Validation

### 6.1 Deterministic Output Comparison Rules

Output validation compares outputs from 3+ runs to detect nondeterminism:

**Comparison Strategy:**
1. Collect outputs from 3+ runs
2. Compute hash of each output
3. Compare hashes (must all be identical)
4. Perform byte-level diff if hashes differ
5. Classify diff as drift vs. acceptable variation

**Output Comparison:**
```python
outputs = [
    execute_and_get_output(run_id="run_1"),
    execute_and_get_output(run_id="run_2"),
    execute_and_get_output(run_id="run_3"),
]

output_hashes = [sha256(o.encode()).hexdigest() for o in outputs]

# INVARIANT: All hashes must be identical
assert len(set(output_hashes)) == 1, f"Output drift detected: {output_hashes}"

# INVARIANT: All outputs must be bit-identical
assert outputs[0] == outputs[1] == outputs[2], "Output bytes differ"
```

### 6.2 Deterministic Output Hashing Rules

Output hashing uses SHA256 for deterministic identification:

**Hashing Strategy:**
- Input: Normalized output (UTF-8, NFC form, sorted fields for structured data)
- Algorithm: SHA256 (deterministic, collision-resistant)
- Output: 64-character hex digest

**Multi-level Hashing:**
1. **Component Hash:** Hash each execution component (chord load, parse, execute, route)
2. **Aggregate Hash:** Hash concatenation of all component hashes
3. **End-to-End Hash:** Final hash of entire execution trace

**Hash Chain:**
```python
chord_hash = sha256(canonical_chord.encode()).hexdigest()
parse_hash = sha256(canonical_parse_tree.encode()).hexdigest()
execute_hash = sha256((chord_hash + parse_hash + execution_trace).encode()).hexdigest()
route_hash = sha256((execute_hash + provider_request + provider_response).encode()).hexdigest()
output_hash = sha256((route_hash + output_text).encode()).hexdigest()

# INVARIANT: output_hash is identical across 3+ runs
```

### 6.3 Drift Detection Rules for Output Validation

**Drift Classification:**

| Drift Type | Cause | Severity | Action |
|-----------|-------|----------|--------|
| **Bit Drift** | Output text differs byte-by-byte | CRITICAL | Fail acceptance |
| **Hash Drift** | Hash mismatch between runs | CRITICAL | Fail acceptance |
| **Whitespace Drift** | Leading/trailing whitespace differs | MEDIUM | Normalize, retry |
| **Encoding Drift** | UTF-8 vs. ASCII encoding | MEDIUM | Normalize, retry |
| **Numeric Drift** | Floating-point precision (e.g., 0.7 vs. 0.70) | LOW | Accept if ±1e-6 |

**Drift Detection Procedure:**
```python
def detect_output_drift(outputs):
    hashes = [sha256(o.encode()).hexdigest() for o in outputs]
    
    if len(set(hashes)) > 1:
        return DriftReport(
            drift_detected=True,
            drift_type="bit_drift",
            hashes=hashes,
            diff=compute_byte_diff(outputs),
        )
    
    # Check for normalized equivalence
    normalized = [o.strip() for o in outputs]
    if len(set(normalized)) > 1:
        return DriftReport(
            drift_detected=False,
            warnings=["Whitespace normalization required"],
        )
    
    return DriftReport(drift_detected=False)
```

### 6.4 Validation Across 3+ Runs

**CIET-2.10.3 Output Validation:**
1. Collect outputs from 3+ runs
2. Compute SHA256 hash for each output
3. Compare: hash_1 == hash_2 == hash_3
4. Perform byte-level validation (outputs are identical)
5. Generate output validation report

**Acceptance Criterion:** Outputs are identical across 3+ runs (bit-for-bit comparison).

---

## 7. Expected Artefacts

CIET-2.10.3 MUST produce the following artefacts:

### 7.1 local-execution-test-suite.md

**Purpose:** Document of test cases derived from CIET-2.10.3 execution runs

**Contents:**
- Test case name, description, input, expected output
- Execution trace for each test case
- Provider routing decisions
- Memory operations (retrieve, writeback)
- Safety checks (pre, post)
- Pass/fail status and reasoning

**Format:** Markdown table with embedded JSON traces

**Example:**
```markdown
## Test Case: chat_bot_simple_greeting

**Description:** Execute persona `chat_bot@1.0` with simple greeting input

**Input:**
```json
{"prompt": "Hello, how are you?"}
```

**Provider Routing:** openai@v1 → gpt-4

**Expected Output:** Deterministic greeting response (hash: abc123...)

**Execution Trace:**
- Memory retrieve: [memory_id_1, memory_id_2] (sorted)
- Provider request hash: def456...
- Provider response hash: ghi789...
- Output hash: jkl012...

**Status:** ✅ PASS (deterministic across 3 runs)
```

### 7.2 local-execution-manifest.md

**Purpose:** Manifest of all execution artifacts and metadata

**Contents:**
- Execution session ID, date, duration
- Chord metadata (name, version, hash)
- Scena metadata (parsing results)
- Persona metadata (list of personas executed)
- Provider metadata (list of providers invoked)
- Execution statistics (total runs, failures, drift detections)
- Artefact inventory

**Format:** YAML/JSON with nested sections

**Example:**
```markdown
# Local Execution Manifest

**Session ID:** 410d6b5a-9f8d-4e2f-a1c3-7a9b2d5f8e1a

**Chord Metadata:**
- Assembly ID: demo-assembly
- Version: 1.0.0
- Hash: abc123def456...
- Node Count: 5
- Edge Count: 4

**Scena Results:**
- Parse Success: Yes
- Parse Hash: abc123def456...
- Parameter Count: 3

**Persona Executions:**
- Persona 1: chat_bot@1.0 (Provider: openai, Model: gpt-4)
  - Runs: 3
  - Drift: 0
  - Output Hash: jkl012mno345...

**Provider Invocations:**
- openai@v1 (3 invocations)
  - Model: gpt-4
  - Requests: 3
  - Responses: 3
  - Drift: 0

**Execution Statistics:**
- Total Runs: 3
- Success Rate: 100%
- Drift Detections: 0
- Average Latency: 1234ms
```

### 7.3 local-execution-drift-report.md

**Purpose:** Detailed drift analysis from 3+ execution runs

**Contents:**
- Drift summary (detected vs. zero drift)
- Component drift breakdown (chord load, parse, execute, route)
- Per-run execution traces
- Drift classification and severity
- Recommendations for drift remediation

**Format:** Markdown with embedded diffs and analysis

**Example:**
```markdown
# Local Execution Drift Report

**Report Date:** 2026-08-25
**Tranche:** CIET-2.10.3

## Drift Summary

- **Overall Status:** ✅ ZERO DRIFT
- **Component Assessments:**
  - Chord Loading: ✅ 0 drift
  - Scena Parsing: ✅ 0 drift
  - Persona Execution: ✅ 0 drift
  - Provider Routing: ✅ 0 drift
  - Output Validation: ✅ 0 drift

## Per-Run Analysis

**Run 1 (2026-08-25 10:00:00 UTC)**
- Chord Hash: abc123def456...
- Parse Hash: abc123def456...
- Execution Hash: ghi789jkl012...
- Output Hash: mno345pqr678...
- Status: ✅ PASS

**Run 2 (2026-08-25 10:01:00 UTC)**
- Chord Hash: abc123def456... (match run 1 ✅)
- Parse Hash: abc123def456... (match run 1 ✅)
- Execution Hash: ghi789jkl012... (match run 1 ✅)
- Output Hash: mno345pqr678... (match run 1 ✅)
- Status: ✅ PASS

**Run 3 (2026-08-25 10:02:00 UTC)**
- Chord Hash: abc123def456... (match runs 1-2 ✅)
- Parse Hash: abc123def456... (match runs 1-2 ✅)
- Execution Hash: ghi789jkl012... (match runs 1-2 ✅)
- Output Hash: mno345pqr678... (match runs 1-2 ✅)
- Status: ✅ PASS

## Conclusion

**CIET-2.10.3 determinism validation: PASSED**

All execution components demonstrate zero drift across 3 runs. Output is bit-identical.
```

---

## 8. Edge Cases

CIET-2.10.3 must handle the following edge cases:

### 8.1 Scena Parse Edge Cases

- **Missing Assembly ID:** Scena without required assembly_id field
  - *Handling:* Parse error, structured error message
  - *Drift Risk:* Error message consistency

- **Missing Parameters:** Empty or omitted parameters section
  - *Handling:* Treat as empty dict, no parameters
  - *Drift Risk:* None (empty structure is deterministic)

- **Missing Persona List:** Cluster section without personas
  - *Handling:* Parse error, require ≥1 persona
  - *Drift Risk:* Error handling consistency

- **Malformed Persona Reference:** Persona reference missing @version
  - *Handling:* Parse error or default to latest version (deterministic)
  - *Drift Risk:* Versioning logic must be consistent

### 8.2 Persona Execution Edge Cases

- **Provider Not Found:** Persona references provider not in registry
  - *Handling:* PersonaExecutionError (deterministic error)
  - *Drift Risk:* Error handling must be consistent

- **Model Not Found:** Model name not supported by provider
  - *Handling:* Fall back to default model (deterministic) or error
  - *Drift Risk:* Fallback logic must be deterministic

- **Empty Input:** Input data is None or empty string
  - *Handling:* Treat as valid empty input (deterministic)
  - *Drift Risk:* Empty input handling must be consistent

- **Memory Retrieval Failure:** Memory system unavailable
  - *Handling:* Continue without memory (deterministic mode) or fail
  - *Drift Risk:* Failure mode must be deterministic

### 8.3 Provider Routing Edge Cases

- **Provider Not Available:** Provider adapter not loaded
  - *Handling:* ProviderInvocationError (deterministic)
  - *Drift Risk:* Availability check must be deterministic

- **Provider Response Timeout:** Provider takes longer than timeout
  - *Handling:* Deterministic timeout error (no retry for CIET-2.10.3)
  - *Drift Risk:* Timeout handling must be consistent

- **Malformed Provider Response:** Provider returns unexpected structure
  - *Handling:* ProviderNormalizationError (deterministic)
  - *Drift Risk:* Response validation must be consistent

- **X.9 Enforcement Blocks:** Provider blocked by access control
  - *Handling:* ProviderExecutionError (deterministic)
  - *Drift Risk:* Enforcement evaluation must be deterministic

### 8.4 Output Normalization Edge Cases

- **Non-UTF8 Output:** Provider returns non-UTF8 encoded output
  - *Handling:* Convert to UTF-8, replace invalid sequences
  - *Drift Risk:* Normalization must be deterministic

- **Very Large Output:** Output exceeds size limit (e.g., 100MB)
  - *Handling:* Truncate to limit (deterministic size)
  - *Drift Risk:* Truncation point must be deterministic

- **Null/None Output:** Provider returns None or empty string
  - *Handling:* Normalize to empty string (deterministic)
  - *Drift Risk:* None handling must be consistent

---

## 9. Risk Analysis

### 9.1 Technical Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|-----------|
| **Non-deterministic UUID generation** | MEDIUM | HIGH | Seed all UUIDs from input hash |
| **Unordered dict iteration** | MEDIUM | HIGH | Sort all dict keys before iteration |
| **Floating-point precision** | LOW | MEDIUM | Use fixed precision (2 decimals for CIET-2.10.3) |
| **Timestamp variability** | LOW | MEDIUM | Freeze timestamps (use fixed value for CIET-2.10.3) |
| **Provider nondeterminism** | MEDIUM | CRITICAL | Capture provider responses, allow controlled replay |

### 9.2 Determinism Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|-----------|
| **Hidden RNG in chord load** | LOW | HIGH | Audit chord loading code for randomness |
| **Hidden RNG in scena parse** | LOW | HIGH | Audit parser code for randomness |
| **Hidden RNG in persona execution** | MEDIUM | CRITICAL | Audit persona executor for randomness |
| **Provider nondeterminism** | HIGH | CRITICAL | Use mock provider for CIET-2.10.3 testing |
| **Memory system drift** | MEDIUM | HIGH | Record all memory operations in traces |

### 9.3 Runtime System Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|-----------|
| **Registry inconsistency** | LOW | MEDIUM | Validate registry state before execution |
| **Provider adapter failure** | LOW | MEDIUM | Graceful error handling + deterministic errors |
| **Resource exhaustion** | LOW | MEDIUM | Monitor resource usage, set bounds |
| **Concurrent execution** | HIGH | CRITICAL | Run only single-threaded (CIET-2.10.3) |
| **State leakage between runs** | MEDIUM | HIGH | Isolate execution context per run |

### 9.4 Drift Amplification Risks

**Drift Amplification:** A small non-determinism in one component cascades to downstream components.

**Amplification Paths:**
1. **Chord Load Drift** → Scena parse treats different structures
2. **Parse Drift** → Persona executor receives different IR
3. **Execution Drift** → Provider receives different request
4. **Provider Drift** → Output becomes different (amplified)

**Mitigation:**
- Validate determinism at each component boundary
- Compare intermediate hashes (chord, parse, execute, route, output)
- Isolate drift to the component that introduced it
- Document drift amplification factors for each component

### 9.5 Mitigation Strategies

**Pre-Execution (Setup):**
1. Freeze all non-deterministic resources (timestamps, UUIDs, RNG)
2. Validate registry consistency
3. Prepare isolated execution environment (single-threaded, no GC)

**During Execution (Monitoring):**
1. Record execution trace at each component boundary
2. Compute hashes at each boundary
3. Capture all provider calls and responses
4. Monitor for unexpected state changes

**Post-Execution (Validation):**
1. Compare hashes from all 3+ runs
2. Identify which component introduced drift (if any)
3. Generate detailed drift report with byte-level diffs
4. Recommend remediation for drift source

---

## 10. Architectural Commentary

### 10.1 What is Strong

**Execution Architecture:**
- **Unified ExecutionEngine:** Clean abstraction for persona/cluster/assembly execution
- **Deterministic Persona Executor:** Well-structured execution stages with deterministic semantics
- **Provider Routing Layer:** Comprehensive provider selection + X.9 enforcement
- **Safety Integration:** Pre/post execution safety checks (deterministic ordering)
- **Memory Bindings:** Structured memory retrieve/writeback with sorted ordering

**Chord & Scena Layers:**
- **Canonical Representation:** Chord/scena structure can be deterministically normalized
- **Registry Integration:** Centralized registry for personas, providers, tools
- **Metadata Extraction:** Well-defined metadata attachment to execution trace
- **Error Handling:** Structured error types for deterministic error classification

### 10.2 What is Fragile

**Provider Integration:**
- **Provider Nondeterminism:** Providers (OpenAI, Anthropic, etc.) are inherently nondeterministic
  - *Risk:* Outputs vary even with identical input
  - *Mitigation:* Use mock providers for CIET-2.10.3; accept provider drift in production

- **Provider Response Normalization:** Response structure varies across providers
  - *Risk:* Normalization logic may not be exhaustive
  - *Mitigation:* Document expected response formats per provider; add test coverage

**Memory System:**
- **Memory Ordering:** No guarantee memory entries are returned in deterministic order
  - *Risk:* Memory retrieve could return entries in different order
  - *Mitigation:* Sort memory entries by ID before use

- **Memory State Leakage:** Memory persists across execution runs
  - *Risk:* Run 2 sees memory from run 1 (state leakage)
  - *Mitigation:* Clear memory state between runs for CIET-2.10.3

**Registry State:**
- **Registry Mutability:** Registry could be modified during execution
  - *Risk:* Provider lookup returns different result partway through execution
  - *Mitigation:* Snapshot registry state at execution start; validate consistency

### 10.3 What Should Be Improved

**For CIET-2.10.3 (Now):**
1. **Timestamp Freezing:** All timestamps should be deterministically seeded (not wallclock)
2. **UUID Seeding:** All UUIDs should be derived from input hash, not random
3. **Provider Mocking:** Use mock provider for testing; capture real provider calls separately
4. **Memory Isolation:** Clear memory state between runs to prevent state leakage
5. **Execution Context Cloning:** Ensure execution context is properly isolated per run

**For CIET-2.10.4 (Single-Instance Sutarti):**
1. **Distributed Determinism:** Extend determinism to distributed Sutarti runtime
2. **Network Ordering:** Deterministic ordering of network messages across instances
3. **Consensus Protocol:** Deterministic consensus for distributed decisions

**For CIET-2.10.5 (Multi-Instance Sutarti):**
1. **Partitioned Determinism:** Determinism guarantees across partition boundaries
2. **State Synchronization:** Deterministic state sync across instances
3. **Failure Recovery:** Deterministic behavior under instance failures

### 10.4 What Should Be Deferred to CIET-2.10.4

**Distributed Concerns:**
- Multi-instance persona execution
- Cross-instance communication protocols
- Partition leadership and consensus
- Distributed registry consistency

**Performance Concerns:**
- Caching strategies for determinism (trade-off: latency vs. determinism)
- Batch processing of executions
- Pipeline parallelism (within determinism bounds)

**Observability:**
- Distributed tracing across instances
- Metrics aggregation and correlation
- Performance profiling

---

## Implementation Guidance

### Pre-Implementation Checklist

**Before starting CIET-2.10.3 implementation:**
- [ ] All CIET-2.9.x acceptance criteria are met (engine is stable)
- [ ] Chord loader is deterministic (validated with 3 runs)
- [ ] Scena parser is deterministic (validated with 3 runs)
- [ ] Persona executor has deterministic semantics
- [ ] Provider routing layer is complete
- [ ] Output validation framework is in place
- [ ] Mock provider is available (for testing without network)
- [ ] Determinism testing harness is prepared

### Execution Phases

**Phase 1: Local Execution Bootstrap (Days 1-3)**
- Implement execution harness
- Load chord, parse scena, execute persona
- Route through local mock provider
- Capture execution trace

**Phase 2: Determinism Validation (Days 4-6)**
- Execute 3+ times with identical inputs
- Capture traces, compute hashes
- Detect and classify drift
- Generate drift report

**Phase 3: Test Suite Generation (Days 7-8)**
- Package execution traces as test cases
- Generate local-execution-test-suite.md
- Generate local-execution-manifest.md
- Create CIET-2.10.3 completion report

---

## Conclusion

CIET-2.10.3 technical blueprint establishes the foundation for runtime activation validation of Chorais. By enforcing deterministic execution semantics across load, parse, execute, route, and output stages, CIET-2.10.3 ensures that the system is reproducible and auditable before advancing to distributed execution in CIET-2.10.4.

**Key Success Factors:**
1. All 5 execution components achieve zero drift across 3+ runs
2. Comprehensive drift detection identifies any nondeterminism
3. Clear artefacts document execution and validate determinism
4. Identified risks are mitigation strategies are actionable

**Acceptance Gate:**
CIET-2.10.3 is accepted when local execution is demonstrated to be deterministic, reproducible, and fully traceable.
