# Cognitive Semantic Contract (CEIT‑2.1)

This contract documents the *semantic* layer that sits atop the CEIT‑1 structural pipeline. It specifies what each CEIT‑1 stage represents, which semantic fields must be preserved or mutated, and how these layers are expected to behave in a purely semantic sense. The contract does **not** prescribe implementation details, safety lattice logic, tool invocation behavior, or execution rules – those are addressed in subsequent CEIT‑2.x stages.

## 1. Semantic Representation of CEIT‑1 Layers

| Layer | Semantics (what it represents) | Semantic Guarantees | Preserved Fields | Mutated Fields |
|-------|---------------------------------|---------------------|------------------|----------------|
| **Cognitive Input Contract** (CEC‑1.0) | Canonical representation of a user query, persona context, and provider metadata before execution. | Deterministic, traceable, provider‑agnostic data structure. | `persona.id`, `persona.revision`, `behaviour_state`, `context`, `query` | None – all fields are immutable after canonicalisation.
| **Cognitive Execution Contract** (CEC‑1.0) | The sequence of operations that transforms input into a Provider request, capturing execution metadata. | Deterministic trace generation, time‑stamped and hashed for replayability. | All fields produced in earlier layers; `trace_hash`, `timestamp`. | None – the contract is read‑only once constructed.
| **Cognitive Response Contract** (CRC‑1.0) | Parsed response from a provider, ready for downstream consumption. | Validated against schema, deterministic extraction of content and tokens. | Provider output fields that are validated; `output_text`, `metadata`. | None – the contract is an immutable view of the provider response.
| **Cognitive Memory Contract** (CMC‑1.0) | Structured memory items extracted from the CRC for future use. | Deterministic, persona‑aware extraction rules. | Extracted memory tuples (`subject`, `predicate`, `object`). | None – the contract is a read‑only snapshot of extracted memories.
| **Cognitive Persona Contract** (CPN‑1.0) | Canonical representation of persona identity and behaviour state across runs. | Deterministic mapping from persona metadata to operational context. | `persona.id`, `persona.revision`, `behaviour_state`. | None – persona data is immutable within a run.
| **Cognitive Safety Contract** (CSC‑1.0) | Metadata required for safety filtering and compliance checks. | Immutable safety flags derived from the query and persona. | Safety labels, confidence thresholds. | None – safety data is read‑only after construction.
| **Cognitive Tooluse Contract** (CTU‑1.0) | Specification of which tools are invoked and with what arguments. | Deterministic invocation plan; no side effects on semantic fields. | `tool_calls` list. | None – the contract lists intended calls without executing them.
| **Execution Envelope Contract** (EEC‑1.0) | Wrapper that ties together all CEIT‑1 contracts into a single, traceable execution context. | Deterministic packaging of all sub‑contracts; consistent hashing across envelopes. | All constituent contracts. | None – the envelope is immutable after creation.

## 2. Semantic Invariants

The contract declares the *semantic invariants* that must hold throughout the lifecycle of a CEIT‑1 execution. These invariants are grouped by domain:

### Persona Invariants
- **Identity Stability**: `persona.id` and `persona.revision` remain constant for the duration of an execution.
- **Behaviour State Consistency**: `behaviour_state` reflects only the persona’s intended behaviour and does not change post‑canonicalisation.

### Safety Invariants
- **Safety Lattice Integrity**: The safety flags extracted from a query must be preserved and cannot be altered until explicit policy override occurs (handled in CEIT‑2.3).
- **Compliance Flag Preservation**: Any compliance metadata attached to the input remains unchanged until validated by the safety contract.

### Memory Invariants
- **Deterministic Extraction**: The set of memory items produced by CMC must be a deterministic function of CRC and persona context.
- **Memory Scope Consistency**: Only memories that fall within the defined scope of the current run are included; out‑of‑scope data is excluded.

### Tool Invocation Invariants
- **Invocation Plan Fidelity**: The `tool_calls` list in CTU must match the canonicalised intent derived from the input; no additional or omitted calls are permitted until CEIT‑2.4 overrides.
- **Argument Integrity**: Arguments for each tool call remain as specified; transformations occur only in subsequent stages.

### Execution Invariants
- **Deterministic Hashing**: `trace_hash` must be reproducible across identical inputs and execution environments.
- **Timestamp Uniqueness**: Each envelope receives a monotonically increasing timestamp relative to the execution wall‑clock.
- **Provider Agnosticism**: The semantic contract does not embed provider‑specific state; it only records generic metadata.

## 3. Semantic Failure Modes

The following failure modes represent violations of the invariants or improper semantic handling:
- **Semantic Drift**: The actual meaning of a field diverges from its defined semantics (e.g., `query` interpreted as intent instead of raw text).
- **Persona Misalignment**: Persona metadata does not match the intended persona for the run.
- **Safety Lattice Violation**: Safety flags are altered or ignored, compromising compliance.
- **Memory Boundary Violation**: Extracted memories exceed defined scope or contain unintended data.
- **Tool Invocation Semantic Mismatch**: The declared `tool_calls` list does not align with the canonicalised intent.
- **Execution Semantic Mismatch**: Invariants such as deterministic hashing or timestamping are broken.

## 4. Golden/Dark Test Plan (Scaffolding Only)

| Scenario | Expectation | Test Type |
|----------|-------------|-----------|
| **Golden – invariants hold** | All semantic invariants pass; `trace_hash` matches expected value; envelope is fully traceable. | Unit test per invariant + integration pipeline replay. |
| **Dark – invariant violated** | Deliberately inject an invariant breach (e.g., mutate persona.id) and confirm failure detection or diagnostic emission. | Fault‑injection tests, negative unit tests. |

The test plan is a scaffolding; concrete test code and data should be added in CEIT‑2.x modules.

### 5. Ledger update entry (CEIT‑2.1)

```json
{
  "tranche": "CEIT-2.1",
  "result": "success",
  "timestamp": "2026-07-13T00:00:00Z",
  "notes": "CEIT‑2.1 semantic layer verified. Ready for CEIT‑2.2."
}
