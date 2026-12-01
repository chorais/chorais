# Ticket Map: Cognition Engine Implementation (CEIT-1)

## Renderer

### CEIT-1.1: JSON Mode Renderer
- **Title**: Implement Canonical JSON Rendering Logic
- **Scope**: Transform CIC 1.0 into a structured JSON envelope suitable for providers supporting `supports_json_input`.
- **Acceptance Criteria**: 
    - Produces valid JSON matching CRC 1.0 schema.
    - Omit optional fields if empty.
    - Matches provided prompt template.
- **Dependencies**: None
- **Contract References**: `cognitive-input-contract.md`, `cognitive-response-contract.md`
- **Determinism Invariants**: Pure function: $f(\text{CIC}) \rightarrow \text{JSON\_CRC}$. No non-deterministic whitespace or timestamps in prompt.
- **Persona Routing**: Engineer

### CEIT-1.2: Text Mode Renderer
- **Title**: Implement Canonical Text Rendering Logic
- **Scope**: Transform CIC 1.0 into a System/User/Assistant text block for providers supporting `supports_text_input`.
- **Acceptance Criteria**: 
    - Produces byte-for-byte identical text for identical CIC inputs.
    - Correctly injects Persona JSON into the system prompt.
    - Follows the standard template structure.
- **Dependencies**: None
- **Contract References**: `cognitive-input-contract.md`, `cognitive-response-contract/md`
- **Determinism Invariants**: Pure function: $f(\text{CIC}) \rightarrow \text{Text\_Prompt}$. No randomisation or non-deterministic whitespace.
- **Persona Routing**: Engineer

## Validator

### CEIT-1.3: CRC 1.0 Schema Validator
- **Title**: Implement CRC Structure and Type Validation
- **Scope**: Parse provider output and verify required fields (`version`, `persona`, `query`, `answer`, etc.) and data types.
- **Acceptance Criteria**: 
    - Rejects malformed JSON or missing required fields.
    - Validates numeric ranges for `risk` and `confidence`.
- **Dependencies**: CEIT-1.1, CEIT-1.2
- **Contract References**: `cognitive-response-contract.md`, `cognition-engine-determinism-charter.md` (Section 4)
- **Determinism Invariants**: Validation must be a pure function: $v(\text{CRC}) \rightarrow \{\text{valid, error}\}$.
- **Persona Routing**: Validator

### CEIT-1.4: Deterministic Output Normalizer
- **Title**: Implement Post-Validation Field Canonicalization
- **Scope**: Strip unknown top-level fields and normalize whitespace/structure in string fields (`answer`, `reasonring`).
- **Acceptance Criteria**: 
    - All outputs passed through this are stripped of non-contractual noise.
    - Ensures no "free-text contamination" enters the engine core.
- **Dependencies**: CEIT-1.3
- **Contract References**: `cognitive-response-contract.md`, `cognition-engine-determinism-charter.md`
- **Determinism Invariants**: Canonicalized output must be consistent regardless of provider quirks.
- **Persona Routing**: Engineer

## Provider Capability Routing

### CEIT-1.5: Provider Registry & Metadata Resolver
- **Title**: Implement Provider Capabilities Lookup
- **Scope**: Create a registry to map `provider_id` to its capabilities (`supports_json_input`, etc.).
- **Acceptance Criteria**: 
    - Successfully retrieves metadata for configured providers (e.g., OpenAI, Ollama).
    - Defaults to safe/text mode if provider is unknown.
- **Dependencies**: None
- **Contract References**: `cognitive-input-contract.md` (Section 5)
- **Determinism Invariants**: Registry lookup must be deterministic based on the input string.
- **Persona Routing**: Architect

### CEIT-1.6: Mode Selection Logic
- **Title**: Implement Deterministic Mode Selection Algorithm
- **Scope**: Logic to choose between JSON or Text rendering based on `provider_capabilities`.
- **Acceptance Criteria**: 
    - Follows the logic: `if supports_json and preferred == json then JSON else Text`.
- **Dependencies**: CEIT-1.5, CEIT-1.1, CEIT-1.2
- **Contract References**: `cognitive-input-contract.md` (Section 6)
- **Determinism Invariants**: Decision is based solely on the input CIC object.
- **Persona Routing**: Engineer

## Deterministic Hashing

### CEIT-1.7: Trace Hash Generator
- **Title**: Implement Core Trace Hash Construction
- **Scope**: Create a deterministic hash (e.g., SHA-256) over persona, behaviour_state, context, query, and provider metadata.
- **Acceptance Criteria**: 
    - Identical inputs produce identical `trace_hash`.
    - All keys are lexicographically sorted before hashing.
- **Dependencies**: None (requires canonicalization of all input parts first)
- **Contract References**: `cognition-engine-determinism-charter.md` (Section 1, 3), `cognitive-execution-contract.md` (Step 2)
- **Determinism Invariants**: No non-deterministic fields (like system time) are included in the hash calculation.
- **Persona Routing**: Engineer

## Timestamp Normalisation

### CEIT-1.8: ISO-8601 Timestamp Standardizer
- **Title**: Implement Unified Timestamping Logic
- **Scope**: Ensure all timestamps in `trace` and `metadata` follow a strict, standardized format.
- **Acceptance Criteria**: 
    - All timestamps are valid ISO-8601 strings.
    - Precision is consistent across the pipeline.
- **Dependencies**: CEIT-1.7
- **Contract References**: `cognitive-execution-contract.md` (Step 3)
- **Determinism Invariants**: Timestamps are captured *after* execution to ensure accuracy, but handled deterministically for the trace.
- **Persona Routing**: Engineer

## Provider Metadata Normalisation

### CEIT-1.9: Provider Metadata Canonicalizer
- **Title**: Implement Provider Metadata Normalization
- **Scope**: Standardize `model`, `latency_ms`, and `token_usage` (e.g., setting 0 if unavailable).
- **Acceptance Criteria**: 
    - Numeric types are normalized.
    - Missing token data defaults to 0.
- **Dependencies**: CEIT-1.3
- **Contract References**: `cognition-engine-determinism-charter.md` (Section 3)
- **Determinism Invariants**: Normalization must be a pure function.
- **Persona Routing**: Engineer

## Memory Extraction

### CEIT-1.10: CMC 1.0 Memory Extractor
- **Title**: Implement Deterministic Memory Extraction Logic
- **Scope**: Extract structured memory items from `answer`, `reason/reasoning`, and `context` based on confidence thresholds.
- **Acceptance Criteria**: 
    - Only extracts if `confidence >= threshold`.
    - Follows rules: no dissent, no hallucinated citations, no ambiguity.
    - Produces `memory_item` structure as per CMC 1.0.
- **Dependencies**: CEIT-1.3, CEIT-1.4
- **Contract References**: `cognitive-memory-contract.md`, `cognition-engine-determinism-charter.md` (Section 5)
- **Determinism Invariants**: Extraction is a pure function of the CRC.
- **Persona Routing**: Engineer

## Safety Field Integration

### CEIT-1.11: CSC 1.0 Safety Enforcer
- **Title**: Implement Safety Field Validation and Grounding
- **Scope**: Ensure `risk`, `confidence`, and `dissent` fields are present and logically grounded in the reasoning.
- **Acceptance Criteria**: 
    - Validates that safety scores are within [0, 1].
    - Ensures risk is linked to the response content.
- **Dependencies**: CEIT-1.3
- **Contract References**: `cognitive-safety-contract.md`, `cognition-engine-determinism-charter.md` (Section 7)
- **Determinism Invariants**: Safety heuristics must not introduce randomness.
- **Persona Routing**: Validator

## Replay Harness

### CEIT-1.12: Replay Controller Implementation
- **Title**: Implement Core Execution Replay Loop
- **Scope**: Orchestrate the flow from CIC $\rightarrow$ Render $\rightarrow$ Execute $\rightarrow$ Validate $\rightarrow$ Extract Memory using a stored trace hash to verify identity.
- **Acceptance Criteria**: 
    - Can recreate an exact execution trace given the initial CIC and provider metadata.
    - Verifies that the new `trace_hash` matches the original.
- **Dependencies**: CEIT-1.1, CEIT-1.3, CEIT-1.7, CEIT-1.10
- **Contract References**: `cognitive-replay-contract.md`, `cognition-engine-determinism-charter.md` (Section 9)
- **Determinism Invariants**: Replay must be bit-for-bit identical for deterministic providers.
- **Persona Routing**: Architect

## Test Suite

### CEIT-1.13: Determinism Regression Test Suite
- **Title**: Implement Bit-for-Bit Equality Testing
- **Scope**: Automated tests that run the engine multiple times with the same CIC and assert identity.
- **Acceptance Criteria**: 
    - Detects any deviation in output structure or content across runs.
- **Dependencies**: CEIT-1.7, CEIT-1.12
- **Contract References**: `cognition-engine-determinism-charter.md`
- **Determinism Invariants**: The test itself is the validator of all invariants.
- **Persona Routing**: Validator

### CEIT-1.14: Contract Compliance Test Suite
- **Title**: Implement Contract Invariant Testing
- **Scope**: Unit and integration tests ensuring every module respects its respective contract (CIC, CRC, CMC, etc.).
- **Acceptance Criteria**: 
    - Tests cover all required fields and constraints of the nine core contracts.
- **Dependencies**: All CEIT-1.x tickets
- **Contract References**: All design documents in `docs/design/cognition/`
- **Determinism Invariants**: N/A
- **Persona Routing**: Validator
