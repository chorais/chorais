# CIET-2.10.1 Technical Blueprint — Core Engine Lock

## 1. Engine Initialization Order

### Deterministic Initialization Sequence

```
1. ProviderBundleLoader.load()
   ├─ discover_metadata_files()  [sorted by path]
   ├─ for each provider.json:
   │  ├─ parse JSON
   │  ├─ ProviderMetadata.from_dict()  [validation inline]
   │  └─ construct ProviderBundleRecord
   └─ sort(records) by provider_id
     └─ _provider_ids = tuple(sorted_records.keys())

2. PersonaBundleLoader.load()
   ├─ discover_metadata_files()  [sorted by path]
   ├─ for each persona.json:
   │  ├─ parse JSON
   │  ├─ PersonaMetadata.from_dict()  [validation inline]
   │  └─ construct PersonaBundleRecord
   └─ sort(records) by persona_id
     └─ _persona_ids = tuple(sorted_records.keys())

3. ScenaLibraryLoader.load()
   ├─ discover_metadata_files()  [sorted by path]
   ├─ for each library.json:
   │  ├─ parse JSON
   │  ├─ ScenaLibraryMetadata.from_dict()
   │  ├─ index templates and macros
   │  └─ check for duplicates (raises error)
   └─ sort all dictionaries by key
     ├─ _libraries_by_id = dict(sorted(...))
     ├─ _templates_by_id = dict(sorted(...))
     ├─ _macros_by_id = dict(sorted(...))
     └─ _library_ids = tuple(_libraries_by_id.keys())

4. PersonaExecutor.__init__(registry_hub)
   ├─ coerce_runtime_registry_hub(registry_hub)
   ├─ capture safety_hook, memory_hook
   ├─ initialize compatibility_diagnostics = []
   └─ ready for execute() calls

5. DeterministicRuntime / RuntimeLoop initialization (if used)
   ├─ requires RuntimeRegistryHub (populated with engines 1-3)
   ├─ configures stage executor, transition router
   └─ ready for stage graph execution
```

### Why This Order Is Required

**Provider First**: Providers are lowest-level; Persona/Scena engines may reference provider capabilities. Providers must be validated before personas can declare provider compatibility.

**Persona Second**: Personas declare provider compatibility; they can be validated after providers are loaded.

**Scena Third**: Scena templates/macros may reference personas and tools. However, current implementation does not enforce this dependency; it could be validated in a future ticket.

**PersonaExecutor Last**: PersonaExecutor consumes registry_hub (populated by loaders 1-3). It does not initialize until all loaders are ready.

**No Circular Dependencies**: Each loader is independent; no loader calls another. All dependencies flow through registry_hub, which is immutable after all loaders complete.

---

## 2. Determinism Guarantees

### Sorted Discovery Mechanisms

**File-System Globbing**:
```python
# All loaders use:
for root in self._bundle_roots:
    for candidate in root.glob("*/metadata_file.json"):
        discovered.append(candidate)
return sorted(discovered, key=lambda item: item.as_posix())
```
- Glob results are unsorted (filesystem-dependent).
- Explicit `sorted()` with stable key function (path string).
- Result is a list of Path objects in lexicographic order.

**Dictionary Construction**:
```python
records = {...}  # unordered dict
self._records_by_id = dict(sorted(records.items(), key=lambda item: item[0]))
self._ids = tuple(self._records_by_id.keys())
```
- Intermediate `records` dict is unordered.
- `sorted(records.items())` produces a list of tuples, sorted by key (e.g., persona_id).
- Reconstruction via `dict(sorted(...))` ensures insertion order matches sorted order.
- Tuple of keys is deterministic: same input → same tuple.

### Immutable Tuple Returns

All loaders return immutable tuples for queryable IDs:
```python
list_persona_ids() -> tuple[str, ...]  # immutable, hashable
list_provider_ids() -> tuple[str, ...]
list_template_ids() -> tuple[str, ...]
list_macro_ids() -> tuple[str, ...]
```

Tuples are:
- **Immutable**: Cannot be modified after construction.
- **Hashable**: Can be used as dict keys or cached.
- **Ordered**: Insertion order is deterministic (from sorted dict).
- **Comparable**: `tuple == tuple` is deterministic.

### Hash-Based Determinism in Runtime

PersonaExecutor does NOT compute hashes; however, preparation exists:

**In OrchestrationSurfaceCompatibility**: Semantic bundles (ChorusCanonical, etc.) compute deterministic hashes:
```python
def __post_init__(self) -> None:
    payload = {
        "field1": self.field1,
        "field2": _to_jsonable(self.field2),
        # ... all fields in canonical order
    }
    object.__setattr__(self, "hash", _stable_hash(payload))
```

Where `_stable_hash()` is:
```python
def _stable_hash(value: Any) -> str:
    canonical = json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()
```

This ensures: **Same payload → Same hash** (deterministic, reproducible).

### Deterministic IR Building in Scena

**Chord Parsing** (`chord/parser/ast.py`):
```python
def parse_chord_text(text: str, *, filename: str | None = None) -> Dict[str, Any]:
    listener = StructuredChordErrorListener(normalized_text)
    parser.chordFile()  # ANTLR parser
    return ASTBuilder().visit(tree)  # Deterministic AST walk
```

- Lexer/parser are stateless (no randomness).
- AST walk is deterministic (visitor pattern with ordered field access).
- Same source → Same AST (every time).

**Template Rendering** (`ensemble/scena_library/loader.py`):
```python
def render_template(self, template_id: str, parameters: Mapping[str, Any]) -> str:
    template = self.get_template(template_id)
    values = self._resolved_template_parameters(template, parameters)
    ensure_deterministic_parameters(values)  # Checks for non-deterministic fields
    return _render_source(template.scena_source, values)
```

Where `_render_source()` is:
```python
def _render_source(template: str, values: Mapping[str, Any]) -> str:
    rendered = str(template)
    for key in sorted(values.keys()):  # Deterministic order
        rendered = rendered.replace("${" + key + "}", str(values[key]))
    if "${" in rendered:
        raise ScenaLibraryValidationError("unresolved placeholders")
    return rendered
```

- Parameters are sorted by key before substitution.
- Unresolved placeholders raise an error (no silent fallback).

### Deterministic Provider Selection Logic

Provider selection uses sorted candidate tie-breaking:
```python
def select_provider(self, *, required_model: str | None = None, ...) -> str:
    candidates: list[str] = []
    for provider_id in self._provider_ids:  # Already sorted
        # ... compatibility checks ...
        candidates.append(provider_id)
    
    if not candidates:
        raise ProviderBundleValidationError("no provider satisfies constraints")
    return sorted(candidates)[0]  # Deterministic tie-breaking
```

- Provider IDs are iterated in sorted order (`self._provider_ids` is a sorted tuple).
- Candidates are collected in iteration order.
- `sorted(candidates)[0]` breaks ties alphabetically (deterministic).
- Result: Same constraints → Same provider.

---

## 3. Loader Validation Paths

### Persona Loader

**Discovery Path**:
```
ensemble/personas/bundles/*/persona.json
  ├─ analyst-core/persona.json
  └─ operator-guard/persona.json
```

**Validation Path**:
```
PersonaBundleLoader.load()
  ├─ for each persona.json:
  │  ├─ json.loads(path.read_text())
  │  ├─ PersonaMetadata.from_dict(payload)
  │  │  ├─ schema_version == "x10.persona.v1" [raises if mismatch]
  │  │  ├─ persona_id is non-empty string [raises if empty]
  │  │  ├─ capabilities parsed as tuples [raises if empty]
  │  │  ├─ governance_compatibility parsed [raises if empty]
  │  │  └─ provider_compatibility parsed [raises if empty]
  │  └─ check duplicate persona_id [raises if duplicate]
  └─ sort records by persona_id
```

**Error Modes**:
- `PersonaBundleValidationError`: schema_version mismatch, missing fields, empty strings, duplicate IDs, missing adapter entrypoint, adapter instantiation failure.
- All errors are human-readable and include field name/value context.

**Governance Compatibility Checks** (static):
```python
def validate_governance_compatibility(self, persona_id: str, envelope_id: str) -> bool:
    record = self.get_persona(persona_id)
    return envelope_id in record.metadata.governance_compatibility.supported_envelopes
```
- Returns boolean; no runtime decision.
- Used by runtime to validate compatibility (shadow mode, no enforcement).

### Scena Loader

**Discovery Path**:
```
ensemble/scena_library/bundles/*/library.json
  ├─ core-patterns/library.json
  │  ├─ templates: [single_stage_bootstrap, two_stage_handoff, ...]
  │  └─ macros: [quickstart_bootstrap, strict_guard_check, ...]
```

**Validation Path**:
```
ScenaLibraryLoader.load()
  ├─ for each library.json:
  │  ├─ json.loads(path.read_text())
  │  ├─ ScenaLibraryMetadata.from_dict(payload)
  │  ├─ for each template:
  │  │  ├─ template_id must be unique [raises if duplicate]
  │  │  ├─ scena_source is non-empty [raises if empty]
  │  │  └─ parameter_schema validated
  │  ├─ for each macro:
  │  │  ├─ macro_id must be unique [raises if duplicate]
  │  │  └─ template_id must exist [checked at runtime]
  │  └─ check duplicate library_id [raises if duplicate]
  └─ sort all by ID
```

**Error Modes**:
- `ScenaLibraryValidationError`: duplicate IDs, missing schema_version, empty scena_source, invalid parameter schema, template rendering errors, unresolved placeholders.

**Governance Compatibility Checks**:
Currently not implemented; templates do not declare governance compatibility. This is deferred to CIET-2.10.x or future tickets.

### Provider Loader

**Discovery Path**:
```
ensemble/providers/bundles/*/provider.json
  ├─ echo-basic/provider.json
  └─ upper-ops/provider.json
```

**Validation Path**:
```
ProviderBundleLoader.load()
  ├─ for each provider.json:
  │  ├─ json.loads(path.read_text())
  │  ├─ ProviderMetadata.from_dict(payload)
  │  │  ├─ schema_version == "x10.provider.v1" [raises if mismatch]
  │  │  ├─ provider_id is non-empty string [raises if empty]
  │  │  ├─ capabilities parsed (supports_streaming, etc.) [raises if invalid]
  │  │  ├─ persona_compatibility.allowed_personas is non-empty [raises if empty]
  │  │  └─ governance_compatibility.supported_envelopes is non-empty [raises if empty]
  │  └─ check duplicate provider_id [raises if duplicate]
  │  └─ adapter.entrypoint format validated (module:attribute) [raises if invalid]
  └─ sort records by provider_id
```

**Error Modes**:
- `ProviderBundleValidationError`: schema_version mismatch, duplicate IDs, missing fields, adapter instantiation failure (at load_adapter time).

**Governance Compatibility Checks** (static):
```python
def validate_governance_compatibility(self, provider_id: str, envelope_id: str) -> bool:
    record = self.get_provider(provider_id)
    return envelope_id in record.metadata.governance_compatibility.supported_envelopes
```
- Returns boolean; used by runtime validation.

---

## 4. Error Envelope Integration

### PersonaExecutor and ECE Integration

**ECE Invocation Point** (in PersonaExecutor._invoke_provider):
```python
x9_result = run_x9_gate_with_session_log(
    call_site="persona",
    category="providers",
    entry_name=provider_name,
    metadata=self._build_x9_persona_provider_metadata(context),
    extra_context={...},
)
if not x9_result.allowed:
    self.compatibility_diagnostics.extend(list(x9_result.diagnostics))
    raise PersonaProviderError(
        provider_name, model_name,
        f"X.9 enforcement blocked provider invocation: {x9_result.reason}",
        context_snapshot=context_snapshot_from_context(context),
    )
```

**Deterministic Error Propagation**:
- ECE gate is invoked with deterministic metadata (provider_name, persona_id, governance_schema_version).
- Result is either `allowed=True` or `allowed=False` (no randomness).
- If denied, PersonaProviderError is raised with context snapshot.
- Diagnostics list is appended to compatibility_diagnostics (ordered).

**Envelope Logs Serialization**:
```python
def context_snapshot_from_context(context: Any) -> dict[str, Any]:
    snapshot = {
        "persona_id": str(getattr(context, "persona_id", "") or ""),
        "execution_id": str(getattr(context, "execution_id", "") or ""),
        "governance_metadata": dict(getattr(context, "governanceMetadata", {})),
        "metadata": dict(getattr(context, "metadata", {})),
    }
    return snapshot
```

- Snapshots are deterministic dicts (no timestamps, no UUIDs).
- All fields are converted to strings or dicts (JSON-serializable).

**Envelope State Transitions**:
```python
# Pre-safety
safety_pre_check(input_data, persona_ir, context)  # may raise SafetyViolationError
# → PersonaSafetyError with stage="pre_execution"

# Memory retrieval
memory_retrieve(persona_ir, context)  # may raise MemoryRetrievalError
# → PersonaMemoryError with operation="retrieve"

# Provider invocation
run_x9_gate_with_session_log(...)  # may return denied result
# → PersonaProviderError with X.9 reason

# Post-safety
safety_post_check(output_text, persona_ir, context)  # may raise SafetyViolationError
# → PersonaSafetyError with stage="post_execution"
```

Each state transition is explicit; errors are typed and include phase information.

---

## 5. Expected Artefacts for CIET-2.10.1

### 5.1 Persona Engine Lock Manifest
**File**: `conversation_history/CIET-2.10/manifests/persona-engine-lock-manifest.md`

**Contents**:
```
## Persona Engine Lock Manifest

### Metadata
- Engine: PersonaBundleLoader (ensemble/personas/loader.py)
- Schema Version: x10.persona.v1
- Lock Timestamp: [UTC ISO timestamp]
- Lock Hash: [SHA256 of canonical state]

### Canonical Output
- persona_ids: ["analyst-core", "operator-guard"]
- Total Personas: 2
- Metadata Path Summary:
  - analyst-core: ensemble/personas/bundles/analyst-core/persona.json
  - operator-guard: ensemble/personas/bundles/operator-guard/persona.json

### Capability Matrix
| Persona ID | Decision Styles | Tool Affinities | Interaction Modes | Governance Envelopes | Providers |
|---|---|---|---|---|---|
| analyst-core | comparative, deliberative | registry | concise | baseline | echo-basic |
| operator-guard | risk-aware | policy | formal | strict | upper-ops |

### Cold-Start Determinism Test
- Load 1: persona_ids = ("analyst-core", "operator-guard")
- Load 2: persona_ids = ("analyst-core", "operator-guard")
- Load 3: persona_ids = ("analyst-core", "operator-guard")
- Result: PASS (all loads identical)

### Error Envelope Validation
- All errors are instances of PersonaBundleValidationError
- Sample errors tested:
  - Duplicate persona_id → PersonaBundleValidationError (duplicate persona_id discovered: ...)
  - Missing schema_version → PersonaBundleValidationError (schema_version must be ...)
  - Empty capabilities → PersonaBundleValidationError (capabilities.{field} must be non-empty list)
- Result: PASS (all errors are typed and human-readable)

### Adapter Invocation Test
- analyst-core adapter: AnalystPersonaAdapter (ensemble.personas.adapters:AnalystPersonaAdapter)
- Invocation: "inspect registry drift"
- Response: {"persona_id": "analyst-core", "response": "ANALYZE::inspect registry drift"}
- Result: PASS (deterministic invocation)

### Lock Status
- Persona Engine LOCKED ✓
- No changes permitted until CIET-2.10.x close
```

### 5.2 Scena Engine Lock Manifest
**File**: `conversation_history/CIET-2.10/manifests/scena-engine-lock-manifest.md`

**Contents**:
```
## Scena Engine Lock Manifest

### Metadata
- Engine: ScenaLibraryLoader (ensemble/scena_library/loader.py)
- Schema Version: x10.scena.v1
- Lock Timestamp: [UTC ISO timestamp]
- Lock Hash: [SHA256 of canonical state]

### Canonical Output
- library_ids: ["core-patterns"]
- Total Libraries: 1
- template_ids: ["policy_guarded_stage", "single_stage_bootstrap", "two_stage_handoff"]
- Total Templates: 3
- macro_ids: ["quickstart_bootstrap", "strict_guard_check"]
- Total Macros: 2

### Template Registry
| Template ID | Parameter Schema | Scena Compatibility |
|---|---|---|
| single_stage_bootstrap | scena_name, tool_mode | xm3-frozen |
| two_stage_handoff | scena_name, source_mode | xm3-frozen |
| policy_guarded_stage | stage_count, policy_mode | xm3-frozen |

### Macro Registry
| Macro ID | Template | Parameters | Expansion Size |
|---|---|---|---|
| quickstart_bootstrap | single_stage_bootstrap | scena_name | ~500 chars |
| strict_guard_check | policy_guarded_stage | scena_name | ~800 chars |

### Cold-Start Determinism Test
- Load 1: templates = ("policy_guarded_stage", "single_stage_bootstrap", "two_stage_handoff")
- Load 2: templates = ("policy_guarded_stage", "single_stage_bootstrap", "two_stage_handoff")
- Result: PASS (deterministic sorting)

### Template Rendering Test
- Template: "single_stage_bootstrap"
- Parameters: {"scena_name": "TestScena", "tool_mode": "safe"}
- Render 1: [hash of rendered output]
- Render 2: [hash of rendered output]
- Render 1 == Render 2: PASS (deterministic rendering)

### Error Envelope Validation
- All errors are instances of ScenaLibraryValidationError
- Sample errors:
  - Duplicate template_id → raises
  - Unresolved placeholders → raises
  - Missing required parameters → raises
- Result: PASS

### Lock Status
- Scena Engine LOCKED ✓
```

### 5.3 Runtime Pipeline Lock Manifest
**File**: `conversation_history/CIET-2.10/manifests/runtime-pipeline-lock-manifest.md`

**Contents**:
```
## Runtime Pipeline Lock Manifest

### Metadata
- Engine: PersonaExecutor + DeterministicRuntime
- Schema Version: x5.4.10.B (Runtime Context Builder)
- Lock Timestamp: [UTC ISO timestamp]
- Lock Hash: [SHA256 of canonical state]

### Component Overview
- PersonaExecutor: Persona execution contract implementation
- RuntimeRegistryHub: Unified registry for personas, providers, scena
- DeterministicRuntime: Runtime loop with deterministic stage progression
- ECE Integration: X.9 enforcement gates

### Cold-Start Determinism Test
- Execution 1: persona "analyst-core", input "test query"
- Execution 2: same persona, same input
- Output 1 == Output 2: PASS (deterministic execution)
- Execution trace (stage_ids, tool invocations): PASS (deterministic ordering)

### Pipeline Stages
1. **Pre-Safety Check**: safety_pre_check() [optional]
2. **Memory Retrieval**: memory_retrieve() [optional]
3. **Provider Invocation**: ECE gate → invoke_provider_backend()
4. **Post-Safety Check**: safety_post_check() [optional]
5. **Memory Writeback**: memory_writeback() [optional]

### Error Envelope Validation
- PersonaSafetyError: stage=pre_execution or post_execution
- PersonaMemoryError: operation=retrieve or writeback
- PersonaProviderError: provider_name, model_name, reason
- All errors include context_snapshot (deterministic)
- Result: PASS (all errors are typed)

### ECE Integration Points
- call_site="persona"
- category="providers"
- entry_name=[provider_name]
- metadata={governance_schema_version, ...}
- Result enforcement: allowed boolean, diagnostics list

### Context Determinism
- persona_id, execution_id, governance_metadata, metadata
- No timestamps, no UUIDs in canonical context
- Result: PASS (deterministic context)

### Lock Status
- Runtime Pipeline LOCKED ✓
```

### 5.4 Provider Layer Lock Manifest
**File**: `conversation_history/CIET-2.10/manifests/provider-layer-lock-manifest.md`

**Contents**:
```
## Provider Layer Lock Manifest

### Metadata
- Engine: ProviderBundleLoader (ensemble/providers/loader.py)
- Schema Version: x10.provider.v1
- Lock Timestamp: [UTC ISO timestamp]
- Lock Hash: [SHA256 of canonical state]

### Canonical Output
- provider_ids: ["echo-basic", "upper-ops"]
- Total Providers: 2
- Metadata Paths:
  - echo-basic: ensemble/providers/bundles/echo-basic/provider.json
  - upper-ops: ensemble/providers/bundles/upper-ops/provider.json

### Capability Matrix
| Provider ID | Supported Models | Streaming | Batch | Tools | Vision | Personas | Governance Envelopes |
|---|---|---|---|---|---|---|---|
| echo-basic | echo-v1 | False | True | True | False | analyst-core, analyst-core | baseline |
| upper-ops | upper-v1, upper-v2 | True | True | True | False | operator-guard | strict |

### Selection Determinism Test
- Constraint: required_model="upper-v1", require_streaming=True
- Select 1: "upper-ops"
- Select 2: "upper-ops"
- Result: PASS (deterministic selection)

- Constraint: persona_id="analyst-core"
- Select 1: "echo-basic" (first alphabetically among candidates)
- Select 2: "echo-basic"
- Result: PASS (deterministic tie-breaking)

### Adapter Invocation Test
- echo-basic adapter: "ensemble.providers.adapters:EchoProviderAdapter"
- Request: ProviderRequest(text="hello world", parameters={temperature: 0.0})
- Response: ProviderResponse(output_text="echo:hello world", provider_name="echo-basic")
- Result: PASS (deterministic invocation)

### Error Envelope Validation
- All errors are instances of ProviderBundleValidationError
- Sample errors:
  - Duplicate provider_id → raises
  - Missing capabilities → raises
  - Invalid adapter entrypoint → raises (at load_adapter time)
- Result: PASS

### Governance Compatibility Checks
- echo-basic validates_governance_compatibility("echo-basic", "baseline"): True
- upper-ops validates_governance_compatibility("upper-ops", "baseline"): False
- Result: PASS (static compatibility checks)

### Lock Status
- Provider Layer LOCKED ✓
```

---

## 6. Edge Cases

### 6.1 Loader Conflicts

**Duplicate IDs Across Bundles**:
- If two bundles define the same persona_id, PersonaBundleLoader.load() raises PersonaBundleValidationError.
- Mitigation: Bundle root precedence is **not** defined; error is raised before any preference is established. Ensure bundles are disjoint.

**Name Collisions in Template/Macro**:
- If two libraries define the same template_id, ScenaLibraryLoader.load() raises ScenaLibraryValidationError.
- Mitigation: Library organization must ensure uniqueness across all bundle roots.

### 6.2 Missing Metadata

**Missing persona.json**:
- Bundle exists (e.g., `ensemble/personas/bundles/unknown/`) but no persona.json.
- Loader skips it (glob does not match). Result: persona is not discovered.
- Mitigation: Require explicit validation that all bundle directories contain metadata files.

**Missing Adapter Entrypoint**:
- Persona metadata declares adapter but module/attribute does not exist.
- Error: PersonaBundleValidationError raised at load_adapter() time (lazy).
- Mitigation: Cold-start test must invoke load_adapter() for each persona to catch this at lock time.

### 6.3 Invalid Scena Grammar

**Unresolved Placeholders in Template**:
- Template source contains `${undefined_param}`.
- Template has no parameter_schema entry for "undefined_param".
- Error: ScenaLibraryValidationError ("template rendering left unresolved placeholders").
- Mitigation: Template rendering test must supply all required parameters.

**Invalid Macro Expansion**:
- Macro references a template_id that does not exist.
- Error: ScenaLibraryValidationError raised at render_macro() time (lazy).
- Mitigation: Macro validation test must render all macros.

### 6.4 Provider Capability Mismatches

**Persona Requires Provider Not in Registry**:
- Persona metadata declares provider_compatibility.supported_providers = ["unknown-provider"].
- Provider is not loaded.
- Error: PersonaProviderError raised at runtime when PersonaExecutor tries to resolve provider.
- Mitigation: Cold-start test must validate persona provider compatibility against loaded providers.

**Provider Declares Capability Not in Tool Registry**:
- Provider metadata declares capabilities.supported_tools = ["unknown-tool"].
- Tool is not defined in any scena or persona.
- Error: No immediate error; runtime will fail when tool is invoked.
- Mitigation: Provider validation test must cross-reference supported tools.

### 6.5 Runtime Nondeterminism Risks

**Memory Hook Non-Determinism**:
- PersonaExecutor allows custom memory_hook (protocol).
- Hook may introduce non-determinism (e.g., timestamp, random ID).
- Risk: Execution trace becomes non-deterministic.
- Mitigation: Memory hook contract must be documented; test suite must verify determinism with hook.

**Safety Hook Non-Determinism**:
- PersonaExecutor allows custom safety_hook (protocol).
- Hook may introduce non-determinism.
- Risk: Safety violations become non-deterministic.
- Mitigation: Safety hook contract must be documented; determinism testing must include hook invocations.

**Provider Adapter Non-Determinism**:
- ProviderBundleLoader.load_adapter() loads custom adapter class.
- Adapter implementation may be non-deterministic.
- Risk: Provider invocation becomes non-deterministic.
- Mitigation: Provider adapter contract must enforce determinism; test suite must verify determinism with actual adapters.

**Context Metadata Contamination**:
- PersonaRuntimeContext includes metadata dict; caller may add non-deterministic fields (timestamps, random IDs).
- Risk: Persona IR execution becomes non-deterministic based on context input.
- Mitigation: DeterministicRuntime contract must validate context at intake; non-deterministic fields must be rejected or sanitized.

---

## 7. Risk Analysis

### 7.1 Technical Risks

**Risk**: Loader Precedence Undefined
- **Impact**: If multiple bundle roots contain the same persona_id, behavior is undefined.
- **Severity**: High (determinism violation)
- **Mitigation**: Document bundle root precedence (currently: error is raised; no precedence is used).
- **Action**: CIET-2.10.1 MUST define and document bundle root precedence (first-match, last-match, merge, or error).

**Risk**: Adapter Instantiation Deferred
- **Impact**: load_adapter() is lazy; adapter bugs are discovered at runtime, not at load time.
- **Severity**: Medium (late error detection)
- **Mitigation**: Cold-start determinism test must eagerly invoke load_adapter() for all personas/providers.
- **Action**: CIET-2.10.1 manifests MUST include adapter invocation tests.

**Risk**: Metadata Validation Incomplete
- **Impact**: Persona/provider metadata may declare unsupported envelopes/providers; validation is static.
- **Severity**: Medium (deferred error detection)
- **Mitigation**: Cross-validation test must check persona provider compatibility against loaded providers.
- **Action**: CIET-2.10.1 MUST produce a provider/persona compatibility matrix.

### 7.2 Determinism Risks

**Risk**: Floating-Point Arithmetic in Runtime
- **Impact**: Provider parameters (temperature, max_tokens) may involve float arithmetic; IEEE 754 is deterministic but order-dependent.
- **Severity**: Low (determinism is preserved if order is consistent)
- **Mitigation**: Persona executor normalizes floats to fixed precision (e.g., temperature to 1 decimal place).
- **Action**: CIET-2.10.1 MUST document float normalization for runtime parameters.

**Risk**: JSON Serialization Precision
- **Impact**: json.dumps(..., sort_keys=True) may lose precision or reorder keys in edge cases.
- **Severity**: Low (Python dicts are ordered since 3.7; sort_keys is explicit)
- **Mitigation**: Use json.dumps(..., sort_keys=True, separators=(",", ":")) for canonical serialization.
- **Action**: CIET-2.10.1 MUST enforce canonical JSON serialization in all manifests.

**Risk**: Datetime/Timezone Variation
- **Impact**: Manifests include "Lock Timestamp"; this is non-deterministic by design (intentional).
- **Severity**: Low (timestamp is metadata, not part of engine state)
- **Mitigation**: Use UTC ISO format; exclude timestamp from canonical hash.
- **Action**: CIET-2.10.1 manifests MUST separate timestamp (non-deterministic) from canonical state hash.

### 7.3 Integration Risks

**Risk**: Runtime Loop Dependency Not Validated
- **Impact**: RuntimeLoop may assume PersonaExecutor, ScenaExecutor are initialized; assumption is not checked.
- **Severity**: Medium (initialization order bugs cascade)
- **Mitigation**: DeterministicRuntime MUST validate registry_hub is fully populated before execution.
- **Action**: CIET-2.10.1 MUST add registry_hub validation checks (all loaders complete).

**Risk**: ECE Integration Assumes Governance Metadata
- **Impact**: PersonaExecutor._invoke_provider() builds governance_metadata; if context is missing metadata dict, behavior is undefined.
- **Severity**: Medium (ECE gate may be bypassed)
- **Mitigation**: PersonaRuntimeContext builder MUST ensure metadata dict exists; PersonaExecutor MUST validate before ECE gate.
- **Action**: CIET-2.10.1 MUST add metadata dict validation in PersonaExecutor._invoke_provider().

**Risk**: Multi-Instance Registry Consistency (Phase 2)
- **Impact**: Multiple Sutarti instances load from same bundle roots; bundles may be modified between loads.
- **Severity**: High (distributed determinism violation)
- **Mitigation**: RuntimeRegistryHubBuilder MUST support immutable snapshots; distributed registry must enforce consistency.
- **Action**: CIET-2.10.5 (Distributed Registry Activation) MUST address this.

### 7.4 Mitigation Strategies

| Risk | Mitigation | Owner | Ticket |
|---|---|---|---|
| Loader precedence undefined | Document and enforce bundle root precedence | GC | CIET-2.10.1.1 |
| Adapter bugs deferred | Eagerly invoke load_adapter() in tests | GC | CIET-2.10.1.1 |
| Metadata validation incomplete | Add cross-validation test suite | GC | CIET-2.10.1.1 |
| JSON serialization precision | Enforce canonical serialization (sort_keys, separators) | GC | CIET-2.10.1 |
| Datetime variation | Separate timestamp from canonical hash | GC | CIET-2.10.1 |
| Runtime loop dependency | Add registry_hub validation checks | GC | CIET-2.10.1.3 |
| ECE integration assumes metadata | Validate metadata dict in PersonaExecutor | GC | CIET-2.10.1.3 |
| Multi-instance registry consistency | Implement immutable snapshots (deferred) | GC | CIET-2.10.5 |

---

## 8. Architectural Commentary

### What Is Strong

**1. Deterministic Sorting Architecture**
- All loaders consistently use sorted(items, key=...) pattern.
- Tuples are immutable and hashable, enabling safe caching and comparison.
- This pattern is simple, clear, and auditable.

**2. Modular Loader Design**
- Each loader (Persona, Scena, Provider) is independent; no circular dependencies.
- Loaders do not call each other; all dependencies flow through registry_hub.
- This enables easy unit testing and isolation.

**3. Type-Driven Error Handling**
- All errors are instances of specific error classes (PersonaBundleValidationError, etc.).
- Errors include context (field names, expected values).
- Callers can handle errors programmatically based on type.

**4. Immutable Metadata**
- PersonaMetadata, ProviderMetadata, ScenaLibraryMetadata are all frozen dataclasses.
- Frozen classes prevent accidental mutation and enable safe sharing.

### What Is Fragile

**1. Lazy Adapter Loading**
- Adapters are only instantiated at load_adapter() time, not at load() time.
- If an adapter module is missing or has a bug, the error is deferred until runtime.
- Mitigation: Cold-start test must eagerly invoke all adapters.

**2. Static Compatibility Checks Only**
- validate_governance_compatibility() returns a boolean; no decision logic.
- Actual governance enforcement happens in PersonaExecutor via X.9 gate.
- If X.9 gate is not invoked, governance is not enforced.
- Fragility: Runtime may invoke PersonaExecutor without ECE gate (e.g., in tests).

**3. No Bundle Root Precedence**
- If two bundles define the same persona_id, error is raised; no precedence is defined.
- Current behavior: error is acceptable, but it leaves precedence undefined for future scenarios.
- Fragility: If precedence is ever needed, current architecture has no escape hatch.

**4. Template Rendering is Naive String Substitution**
- Template rendering uses simple string replacement: `"${key}".replace("${key}", value)`.
- No escaping, no special characters, no nested placeholders.
- Fragility: Complex templates may have unintended side effects.

**5. No Registry Versioning**
- PersonaBundleLoader._persona_ids is a tuple that is returned and cached.
- If load() is called again (e.g., after bundles are updated), the old tuple is not invalidated.
- Fragility: Multi-instance scenarios may have stale registry caches.

### What Should Be Improved

**1. Eager Adapter Validation**
- **Recommendation**: Add eager validation of adapters at load() time.
- **Implementation**: For each persona/provider, eagerly call load_adapter() and invoke adapter_metadata() to catch bugs early.
- **Impact**: Determinism test suite becomes more robust; adapter bugs are caught at lock time.
- **Ticket**: CIET-2.10.1.1 (Persona Engine Lock) and CIET-2.10.1.4 (Provider Layer Lock).

**2. Bundle Root Precedence**
- **Recommendation**: Define and document bundle root precedence explicitly.
- **Options**:
  - **First-Match**: Use first bundle root that contains the persona/provider; no error if duplicate.
  - **Last-Match**: Use last bundle root (later roots override earlier roots).
  - **Error** (current): Raise error if duplicate; no precedence defined.
  - **Merge**: Combine multiple personas/providers from different roots (complex).
- **Decision**: CIET-2.10.1 should document the chosen precedence and enforce it.
- **Recommendation**: First-Match is simplest and matches plugin precedence patterns.
- **Ticket**: CIET-2.10.1.1 (Persona Engine Lock).

**3. Registry Versioning and Invalidation**
- **Recommendation**: Add versioning to registry snapshots; invalidate old snapshots when load() is called again.
- **Implementation**: Add _generation_counter; increment on load(); return generation with all results.
- **Impact**: Multi-instance scenarios can detect stale caches.
- **Ticket**: CIET-2.10.5 (Distributed Registry Activation).

**4. Cross-Loader Validation Suite**
- **Recommendation**: Add a validation suite that validates across loaders:
  - All personas declare providers that are in the provider registry.
  - All providers declare personas that are in the persona registry.
  - All scena templates reference valid tool/persona/provider IDs.
- **Implementation**: New class PersonaProviderScenaCrossValidator (or similar).
- **Impact**: Determinism test suite catches incompatibilities before runtime.
- **Ticket**: CIET-2.10.1 (meta-ticket, can be distributed across tickets).

**5. Canonical Registry Export**
- **Recommendation**: Add method to export canonical registry state as JSON (for manifests and debugging).
- **Implementation**: registry_hub.to_canonical_dict() returns JSON-serializable dict with all personas/providers/templates.
- **Impact**: Manifests are auto-generated from registry; easier to maintain.
- **Ticket**: CIET-2.10.1 (meta-ticket).

### What Should Be Deferred

**1. Governance Enforcement Logic**
- **Status**: Currently stubbed; decisions are made by X.9 gate, not by loaders.
- **Defer**: Full governance enforcement policy is deferred to GOV-1.0.0.
- **Reason**: Governance semantics are not yet finalized; enforcement is complex.
- **CIET-2.10.1 Scope**: Validate static compatibility; defer enforcement.

**2. Multi-Instance Registry Consistency**
- **Status**: Currently single-instance; distributed registry is a placeholder.
- **Defer**: Full distributed registry implementation deferred to CIET-2.10.5 and ECOS-1.0.0.
- **Reason**: Requires peer discovery, consensus, and conflict resolution algorithms.
- **CIET-2.10.1 Scope**: Single-instance only.

**3. Template Macro Nesting**
- **Status**: Macros can reference templates; nested macros are not supported.
- **Defer**: Nested macro expansion deferred to future ticket.
- **Reason**: Current rendering is naive; nesting requires careful escaping and recursion handling.
- **CIET-2.10.1 Scope**: Simple macros only.

**4. Dynamic Adapter Loading**
- **Status**: Adapters are loaded from entrypoint strings at instantiation time.
- **Defer**: Hot-reloading and dynamic adapter updates deferred to future ticket.
- **Reason**: Requires adapter lifecycle management and cache invalidation.
- **CIET-2.10.1 Scope**: Static adapter loading only.

**5. Error Recovery Policies**
- **Status**: Errors are raised; no recovery logic.
- **Defer**: Error recovery strategies (retry, fallback, compensation) deferred to GOV-1.0.0 and HITL-1.0.0.
- **Reason**: Recovery decisions require governance and HITL context.
- **CIET-2.10.1 Scope**: Errors are raised; no recovery.

---

## Summary

CIET-2.10.1 Core Engine Lock establishes a solid foundation for deterministic execution. The four engines (Persona, Scena, Runtime, Provider) are architecturally sound, with clear initialization order and immutable metadata. Cold-start determinism is guaranteed through explicit sorting and immutable tuple returns. The main fragility is lazy adapter loading and lack of cross-loader validation; these should be addressed in the determinism test suite.

The four engine lock manifests will serve as baseline snapshots for CIET-2.10.x; they will be reconciled at the end of the tranche via DECOR analysis.
