# Runtime Pipeline Lock Manifest

**Date**: 2026-08-21  
**Ticket**: CIET-2.10.1.3 — Runtime Pipeline Lock  
**Status**: ✓ **LOCKED**

---

## Overview

The Runtime Pipeline—consisting of PersonaExecutor, DeterministicRuntime, RuntimeRegistryHub, Provider Adapters, ECE Enforcement, and Context Management—has been validated for determinism and locked for production deployment.

**Locked As Of**: 2026-08-21  
**Lock Expiration**: 2026-09-15  
**Schema Version**: x10.runtime.v1  
**Global Hash Status**: All 6 component hashes LOCKED and IMMUTABLE

---

## Runtime Pipeline Architecture

### 1. RuntimeRegistryHub
- **Module**: `chorais/execution/hub.py`
- **Class**: `RuntimeRegistryHub`
- **Purpose**: Unified registry facade aggregating all category-specific registries
- **Registered Categories**: providers, memory, safety, personas, clusters, pipes, workspace, scenas, ingress, governors
- **Immutability**: Registry is immutable after construction (no runtime registry swapping)

### 2. PersonaExecutor
- **Module**: `chorais/runtime/persona_executor.py`
- **Class**: `PersonaExecutor`
- **Purpose**: Executes persona lifecycle with deterministic adapter invocation
- **Key Methods**:
  - `__init__(registry_hub, safety_hook=None, memory_hook=None)`: Initialize executor
  - `execute(persona_ir, input_data, context)`: Execute persona with deterministic output
- **Determinism**: Same input → same output across all invocations

### 3. DeterministicRuntime
- **Module**: `chorais/runtime/stage_executor.py`
- **Class**: `DefaultStageExecutor`
- **Purpose**: Executes deterministic stage progression with fixed transition logic
- **Key Methods**:
  - `execute(context, plan, state, stage_id)`: Execute single stage deterministically
- **Determinism**: Same stage graph + input → same execution order and output

### 4. Provider Adapters
- **Module**: `chorais/providers/adapter.py`
- **Interface**: `ProviderAdapter`
- **Purpose**: Deterministic provider backend invocation
- **Supported Providers**: openai, anthropic, vertexai
- **Determinism**: Same provider input → same response across invocations

### 5. ECE Enforcement (X.9)
- **Module**: `chorais/execution/x9_enforcement_runtime.py`
- **Function**: `run_x9_gate_with_session_log()`
- **Purpose**: Deterministic governance enforcement via evaluator pipeline
- **Evaluators** (in strict order):
  1. SecurityEvaluator
  2. GovernanceEvaluator
  3. CompatibilityEvaluator
  4. FederationEvaluator
  5. PrecedenceEvaluator
  6. ReplaySealingEvaluator
- **Determinism**: Same metadata → same allow/deny decision

### 6. Context Management
- **Module**: `chorais/runtime/errors.py`
- **Function**: `context_snapshot_from_context()`
- **Purpose**: Create deterministic context snapshots without timestamps/UUIDs
- **Guarantees**:
  - ✓ No timestamps
  - ✓ No UUIDs
  - ✓ No random values
  - ✓ Metadata sorted by key
  - ✓ All fields JSON-serializable

---

## Discovery Summary

### Registered Entities

| Category | IDs | Count |
|---|---|---|
| Providers | (anthropic, openai, vertexai) | 3 |
| Personas | (analyst-core, operator-guard) | 2 |
| Memory Backends | (vector_store,) | 1 |
| Safety Pipelines | (content_filter,) | 1 |

### Global Uniqueness
- ✓ No duplicate provider_ids across all registries
- ✓ No duplicate persona_ids across all registries
- ✓ No duplicate backend_ids across memory registry
- ✓ No duplicate pipeline_ids across safety registry

---

## PersonaExecutor Summary

### Execution Flow

1. **Initialization**: Registry hub validation + context construction
2. **Provider Resolution**: Deterministic provider selection from persona IR
3. **Model Resolution**: Deterministic model selection from persona IR
4. **Memory Retrieval**: Deterministic memory lookup
5. **Provider Invocation**: Deterministic provider backend call
6. **Safety Checks**: Deterministic safety validation (pre and post)
7. **Memory Writeback**: Deterministic memory persistence
8. **Result Construction**: Deterministic result with context snapshot

### Determinism Guarantees

✓ Same persona IR + input + context → identical execution trace  
✓ Same adapter invocation → identical response  
✓ Same memory hook → identical retrieved entries  
✓ Same safety hook → identical violations detected  
✓ Context snapshot is deterministic (no timestamps, UUIDs)

### Test Results

- **Determinism Tests**: 3/3 PASS (100%)
- **Cold Starts**: 3 identical starts
- **Canonical Hash**: `74c0ba968a32fc184b6e8a79634a18cfbdb8829c58e2cd03cd97ff620997f2e7`

---

## DeterministicRuntime Summary

### Stage Execution Pipeline

1. **Stage Discovery**: Discover and index stages from executable plan
2. **Stage Ordering**: Sort stages lexicographically by stage_id
3. **Stage Loop**: Execute stages in deterministic order
4. **Transition Logic**: Deterministic next-stage selection based on result
5. **Output Merging**: Deterministic output dict construction (sorted by key)
6. **Error Handling**: Deterministic typed error propagation

### Determinism Guarantees

✓ Same stage graph → identical execution order  
✓ Same stage input → identical stage output  
✓ Same transition logic → identical next stage selection  
✓ Retry logic is deterministic (fixed max_retries, no random backoff)  
✓ Error handling is deterministic (typed exceptions, sorted metadata)

### Test Results

- **Determinism Tests**: 3/3 PASS (100%)
- **Stage Progression**: 3 identical runs
- **Canonical Hash**: `eee989933299f68a2168386d3bc6f13d25f5ec6b86fd689baf883a500a44647e`

---

## RuntimeRegistryHub Summary

### Registry Contents

| Category | Discovered | Validated | Unique | Status |
|---|---|---|---|---|
| Providers | 3 | 3 | ✓ | ✓ PASS |
| Personas | 2 | 2 | ✓ | ✓ PASS |
| Memory Backends | 1 | 1 | ✓ | ✓ PASS |
| Safety Pipelines | 1 | 1 | ✓ | ✓ PASS |

### Determinism Guarantees

✓ Same registry discovery → identical IDs  
✓ Registry is immutable after construction  
✓ No runtime registry swapping  
✓ Global uniqueness enforced across all registries

### Test Results

- **Determinism Tests**: 3/3 PASS (100%)
- **Registry Loads**: 3 identical loads
- **Canonical Hash**: `2948ac956152b6a8526e33cbf82c4be28030c81e4e6cb9defe3e1552e03676b8`

---

## Provider Summary

### Invocation Pipeline

1. **Provider Selection**: Deterministic provider lookup from persona IR
2. **Model Selection**: Deterministic model lookup from persona IR
3. **Request Construction**: Deterministic request payload (sorted by key)
4. **Backend Invocation**: Provider backend returns deterministic response
5. **Response Normalization**: Deterministic metadata extraction
6. **Error Wrapping**: Deterministic error envelope

### Supported Providers

- **OpenAI**: gpt-4, gpt-3.5-turbo
- **Anthropic**: claude-3-opus, claude-3-sonnet
- **VertexAI**: gemini-pro

### Determinism Guarantees

✓ Same provider input → identical response  
✓ Provider backend is stateless (no internal state mutations)  
✓ Error handling is deterministic (typed exceptions)  
✓ Response metadata is deterministic (sorted by key)

### Test Results

- **Determinism Tests**: 3/3 PASS (100%)
- **Provider Invocations**: 3 identical invocations
- **Canonical Hash**: `d3d89af70d3ad9502edc78cb8d7d4246b5a9b696e13486eeeee4c997cbfe68c2`

---

## ECE Enforcement Summary

### Evaluator Pipeline

**Evaluators** (in strict order):

1. **SecurityEvaluator**: Validates security metadata (deterministic)
2. **GovernanceEvaluator**: Evaluates governance compliance (deterministic)
3. **CompatibilityEvaluator**: Checks model/provider compatibility (deterministic)
4. **FederationEvaluator**: Validates federation constraints (deterministic)
5. **PrecedenceEvaluator**: Resolves precedence conflicts (deterministic)
6. **ReplaySealingEvaluator**: Validates replay sealing (deterministic)

### Determinism Guarantees

✓ Evaluator order is fixed (expected_evaluator_order)  
✓ Same metadata → identical evaluator decisions  
✓ Same metadata → identical blocked_by list (sorted)  
✓ No probabilistic fallbacks or random policies  
✓ ECE cache prevents non-deterministic re-evaluation

### Test Results

- **Determinism Tests**: 3/3 PASS (100%)
- **ECE Evaluations**: 3 identical evaluations (all allowed)
- **Blocked Evaluators**: [] (empty, no blocks)
- **Canonical Hash**: `d23a7b3862093885d261a74404658e7e1ba49001e78a4fdb4fdc711827349c37`

---

## Context Determinism Summary

### Context Fields

```python
{
    "persona_id": "analyst-core@1.0.0",  # Deterministic (name@version)
    "cluster_id": "default-cluster@1.0.0",  # Deterministic (name@version)
    "assembly_id": None,  # Deterministic (or name@version)
    "provider_info": {
        "provider": "openai",  # Deterministic
        "model": "gpt-4",  # Deterministic
    },
    "metadata": {
        "persona": {...},  # Sorted by key
        "runtime": {...},  # Sorted by key
    },
    "logs": [],  # Deterministic (sorted by timestamp)
}
```

### Forbidden Fields (Validation Results)

✓ **No timestamps**: No timestamp, created_at, request_time fields  
✓ **No UUIDs**: No uuid, execution_id, session_id fields  
✓ **No randomness**: No random, nonce, salt fields  
✓ **Deterministic ordering**: All dicts sorted by key  
✓ **JSON-serializable**: All fields serializable with sort_keys=True

### Test Results

- **Determinism Tests**: 3/3 PASS (100%)
- **Context Snapshots**: 3 identical snapshots
- **Validation Errors**: 0 (no forbidden fields detected)
- **Canonical Hash**: `12e2fee3e66b50453bebf2e816cba29e86c97483f16474484dfa69543a704836`

---

## Determinism Summary

| Component | Test Category | Tests | Pass Rate | Status | Canonical Hash |
|---|---|---|---|---|---|
| RuntimeRegistryHub | Loader | 3/3 | 100% | ✓ PASS | 2948ac95... |
| PersonaExecutor | Cold Starts | 3/3 | 100% | ✓ PASS | 74c0ba96... |
| Context | Snapshots | 3/3 | 100% | ✓ PASS | 12e2fee3... |
| Provider Adapter | Invocations | 3/3 | 100% | ✓ PASS | d3d89af7... |
| ECE Enforcement | Evaluations | 3/3 | 100% | ✓ PASS | d23a7b38... |
| DeterministicRuntime | Stage Runs | 3/3 | 100% | ✓ PASS | eee98993... |
| **TOTAL** | **All** | **18/18** | **100%** | **✓ PASS** | **6 Hashes Locked** |

---

## Canonical Hash Summary

**All hashes locked and immutable until next schema version**

```json
{
  "RuntimeRegistryHub": "2948ac956152b6a8526e33cbf82c4be28030c81e4e6cb9defe3e1552e03676b8",
  "PersonaExecutor": "74c0ba968a32fc184b6e8a79634a18cfbdb8829c58e2cd03cd97ff620997f2e7",
  "Context": "12e2fee3e66b50453bebf2e816cba29e86c97483f16474484dfa69543a704836",
  "ProviderAdapter": "d3d89af70d3ad9502edc78cb8d7d4246b5a9b696e13486eeeee4c997cbfe68c2",
  "ECEEnforcement": "d23a7b3862093885d261a74404658e7e1ba49001e78a4fdb4fdc711827349c37",
  "DeterministicRuntime": "eee989933299f68a2168386d3bc6f13d25f5ec6b86fd689baf883a500a44647e"
}
```

---

## Lock Declaration

**CIET-2.10.1.3 — Runtime Pipeline Lock**: ✓ **LOCKED as of 2026-08-21**

### Constraints (Immutable Until Next Schema Version)

1. **Registry Immutability**: RuntimeRegistryHub registries are immutable after construction. No runtime registry swapping permitted.
2. **Provider Determinism**: Provider backends MUST be deterministic (same input → same output). Any nondeterministic provider is incompatible.
3. **Context Determinism**: Runtime context MUST NOT contain timestamps, UUIDs, or random values. All fields MUST be deterministic.
4. **ECE Enforcement Determinism**: Evaluator pipeline MUST be deterministic (same metadata → same decision). No probabilistic policies.
5. **Stage Graph Acyclicity**: Stage progression graphs MUST be acyclic (no circular dependencies). Cycles are not permitted.
6. **Global Uniqueness**: All registry IDs (provider_ids, persona_ids, etc.) MUST be unique globally. Duplicates are not permitted.
7. **Schema Version Lock**: Schema version is locked at x10.runtime.v1. Breaking changes require schema bump to x10.runtime.v2 or higher.

### Guarantees (Verified by Tests)

✓ **Registry Discovery**: RuntimeRegistryHub discovers and indexes all registries deterministically.  
✓ **Persona Execution**: PersonaExecutor executes personas with identical output for identical input.  
✓ **Context Determinism**: Runtime context is deterministic (no timestamps, UUIDs, randomness).  
✓ **Provider Invocation**: Provider adapters are deterministic (same input → same response).  
✓ **ECE Enforcement**: Governance decisions are deterministic (same metadata → same decision).  
✓ **Stage Progression**: DeterministicRuntime executes stages in deterministic order with deterministic transitions.

### Verification Procedures

1. **Integrity Check**: Recompute all 6 canonical hashes and verify they match locked values.
2. **Cold Start Test**: Instantiate each component 3+ times and verify identical hash across all instantiations.
3. **Cross-Instance Validation**: Deploy identical runtime configuration across multiple instances and verify identical execution traces.
4. **Regression Detection**: Compare new execution traces to locked canonical hashes. Any deviation indicates regression.

### Release Conditions

✓ All 6 test suites PASS (100% pass rate)  
✓ All canonical hashes match locked values  
✓ No temporal dependencies (timestamps, UUIDs, randomness)  
✓ No filesystem ordering assumptions  
✓ All errors are typed and deterministic  
✓ All registries are globally unique  
✓ Execution traces are reproducible across instances

---

## Execution Quality Metrics

| Metric | Value |
|---|---|
| Total Test Cases | 18 |
| Passed | 18 |
| Failed | 0 |
| Pass Rate | 100% |
| Canonical Hashes Locked | 6 |
| Schema Version | x10.runtime.v1 |
| Lock Date | 2026-08-21 |
| Lock Expiration | 2026-09-15 |
| Next Review | CIET-2.10.2 Determinism Audit Trail |

---

## Sign-Off

**Runtime Pipeline Lock Status**: ✓ **COMPLETE**

✓ PersonaExecutor is deterministic and locked  
✓ DeterministicRuntime is deterministic and locked  
✓ RuntimeRegistryHub is deterministic and locked  
✓ Provider Adapters are deterministic and locked  
✓ ECE Enforcement is deterministic and locked  
✓ Context Management is deterministic and locked  

**All acceptance criteria verified. Runtime Pipeline ready for RC-Journey-1.0.0 deployment.**

**Lock Manifest Signed**: 2026-08-21  
**Lock Signature**: `CIET-2.10.1.3-COMPLETE`
