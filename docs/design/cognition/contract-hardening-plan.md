# Contract Hardening Plan for CEIT-2.x
**Tranche:** CEIT-2.4.3 (Contract Hardening & Drift Correction)  
**Generated:** 2026-07-13T00:00:00Z  
**Status:** DESIGN-ONLY (Implementation in CEIT-2.5+)

---

## Executive Summary

This document consolidates all contract-hardening work identified in CEIT-2.4.2 Semantic Audit & Quiz Gate. It provides actionable prompts, target contracts, implementation assignments, and governance impact analysis.

**Scope:** 13 gaps across missing contracts (7), missing test suites (3), missing cross-references (2), and semantic drifts (3).

**Timeline:** Design documented here; implementation begins CEIT-2.5.0.

---

## SECTION 1: MISSING CONTRACTS (G1–G7)

### G1: Cognitive Tool Result Contract (CTC-R 1.0)

#### Hardening Prompt

```
Design the Cognitive Tool Result Contract (CTC-R 1.0), which specifies:
1. Tool result envelope schema (status, output, error_code, metadata)
2. Error classification taxonomy (temporary | permanent | safety_violation)
3. Safety escalation rules triggered by tool errors (e.g., safety_violation escalates to High)
4. Memory extraction rules for tool results (tagged with tool_id, execution_time, error_status)
5. Interaction with CEIT-2.3 safety lattice (error outcomes may trigger escalation)
6. Interaction with CEIT-2.4 tool invocation (result status determines envelope success/failure)
7. Replay semantics for tool results (deterministic result structure, non-deterministic latency)
8. Failure modes: tool result schema mismatch, error classification ambiguity, safety escalation conflict

Target contracts: CTC 1.0 (extend), CEC 1.0 (extend with result processing step)
Target CEIT tranche: CEIT-2.5.1 (Tool Result Handling Layer)
```

#### Scaffold

```markdown
# Cognitive Tool Result Contract (CTC-R 1.0)

## 1. Tool Result Envelope Schema

{
  "tool_call_id": "uuid",
  "intent_name": "string",
  "status": "success | transient_error | permanent_error | safety_violation",
  "output": "string or object",
  "error_code": "string (if status != success)",
  "error_message": "string (if status != success)",
  "execution_time_ms": number,
  "metadata": {
    "provider": "string",
    "version": "string",
    "timestamp": "ISO-8601"
  }
}

## 2. Error Classification Taxonomy

- temporary: Retryable error (network timeout, rate limit)
- permanent: Non-retryable error (invalid argument, not found)
- safety_violation: Tool execution violated safety constraint

## 3. Safety Escalation Rules

- safety_violation status → escalate envelope safety level to High
- Escalation requires override token per CEIT-2.3

## 4. Memory Extraction from Tool Results

Tool results may generate memory items tagged with:
- tool_result_source: true
- tool_id: "tool_call_id"
- execution_time_ms: from result metadata
- safety_level: inherited from envelope escalation (if occurred)
```

---

### G2: Provider Error Handling Contract (PEC 1.0)

#### Hardening Prompt

```
Design the Provider Error Handling Contract (PEC 1.0), which specifies:
1. Canonical error envelope (error_code, message, provider_name, error_category)
2. Error categories: transient (network, rate limit, timeout) vs permanent (auth, invalid_request, not_found)
3. Deterministic error classification system
4. Retry policies that preserve determinism (fixed backoff, seeded randomness, provider-specific schedules)
5. Mapping from provider-specific errors to canonical codes
6. Non-deterministic provider latency handling (for replay determinism boundaries)
7. Provider authentication error handling (safety escalation, session termination)
8. Token usage normalization when unavailable (default to 0, flag as "estimated")
9. Failure modes: transient/permanent classification ambiguity, mapping conflicts, retry exhaustion

Target contracts: CEC 1.0 (extend with error handling step 6b), CRC 1.0 (extend metadata.error_info)
Target CEIT tranche: CEIT-2.5.2 (Provider Error Handling Layer)
```

#### Scaffold

```markdown
# Provider Error Handling Contract (PEC 1.0)

## 1. Canonical Error Envelope

{
  "error_code": "PEC_TRANSIENT_001 | PEC_PERMANENT_001 | etc.",
  "error_category": "transient | permanent | safety_violation",
  "message": "string",
  "provider_name": "string",
  "provider_error_code": "string (original)",
  "provider_error_message": "string (original)",
  "timestamp": "ISO-8601",
  "is_retryable": boolean,
  "retry_count": number,
  "retry_backoff_ms": number
}

## 2. Error Categories

- transient: Network timeout, rate limit, temporary service unavailable
- permanent: Authentication failure, invalid request, not found, permission denied
- safety_violation: Provider returned flagged content, attempted unauthorized tool invocation

## 3. Error Code Mapping

| Provider | Error Type | Canonical Code |
|----------|-----------|-----------------|
| OpenAI   | 429 Too Many Requests | PEC_TRANSIENT_002 |
| OpenAI   | 401 Unauthorized | PEC_PERMANENT_003 |
| Ollama   | connection refused | PEC_TRANSIENT_001 |

## 4. Retry Policy

- Maximum retries: 3
- Initial backoff: 100ms
- Backoff multiplier: 2.0 (exponential)
- Maximum backoff: 10000ms
- Jitter: seeded random ±10% (seed from trace_hash for determinism)

## 5. Token Usage Normalization

If unavailable:
- input_tokens: 0 (flagged as "estimated")
- output_tokens: 0 (flagged as "estimated")
- total_tokens: 0 (flagged as "estimated")
```

---

### G3: Memory Extraction Safety Scoping Contract (MESC 1.0)

#### Hardening Prompt

```
Design the Memory Extraction Safety Scoping Contract (MESC 1.0), which clarifies:
1. How CEIT-2.3 safety levels restrict memory extraction (e.g., "Critical" safety only extracts flagged items)
2. How CEIT-2.2 persona memory constraints ("memory" sub-field in persona config) gate extraction
3. Interaction: safety escalation during execution does NOT retroactively alter extracted memory
4. Memory item tagging at extraction time: (persona_id, safety_level, compliance_flags)
5. Query-time memory retrieval respects current (query-time) safety level, not extraction-time level
6. Memory visibility levels: public (accessible to all) | persona_private (persona only) | critical_only (Critical level only)
7. Memory scope enforcement: only memories within defined session_id / conversation_turn scope are extracted
8. Failure modes: scope violation, visibility mismatch, escalation-retroactivity confusion

Target contracts: CMC 1.0 (extend with safety scoping), CEIT-2.3 (extend with memory interaction section)
Target CEIT tranche: CEIT-2.5.3 (Memory Safety Scoping Layer)
```

#### Scaffold

```markdown
# Memory Extraction Safety Scoping Contract (MESC 1.0)

## 1. Memory Item Schema (Extended)

{
  "id": "uuid",
  "source_trace": "trace_hash",
  "persona": "persona_id",
  "timestamp": "ISO-8601",
  "type": "fact | preference | constraint | observation",
  "content": "string",
  "confidence": 0.0-1.0,
  "extraction_safety_level": "Low | Medium | High | Critical",
  "extraction_compliance_flags": ["GDPR", "CCPA", ...],
  "visibility": "public | persona_private | critical_only"
}

## 2. Safety-Scoped Extraction Rules

- Low safety: extract visibility: public only
- Medium safety: extract visibility: public | persona_private
- High safety: extract visibility: public | persona_private | critical_only
- Critical safety: extract all visibility levels

## 3. Persona Memory Constraints

Persona config may specify:
{
  "memory": {
    "max_items": 100,
    "allowed_types": ["fact", "preference"],
    "retention_days": 30,
    "read_permission": "self | peers | all"
  }
}

Extraction respects these constraints.

## 4. Retroactivity Safeguard

Memory extracted at safety level X is tagged with extraction_safety_level: X.
If envelope escalates to level Y > X during execution, the memory item is NOT retroactively re-classified.
Memory's visibility is fixed at extraction time.

## 5. Query-Time Retrieval

When a later query retrieves memory at safety level Q:
- If Q >= extraction_safety_level: memory is accessible (visibility rules still apply)
- If Q < extraction_safety_level: memory is hidden
```

---

### G4: Cross-Envelope Persona State Contract (CEPS 1.0)

#### Hardening Prompt

```
Design the Cross-Envelope Persona State Contract (CEPS 1.0), which specifies:
1. How behaviour_state (mode, risk_level, confidence_bias) persists and evolves across envelopes
2. Storage and versioning of evolving persona state
3. Conflict resolution for concurrent envelopes attempting simultaneous state mutations
4. Atomic state mutations per envelope (all-or-nothing semantics)
5. Envelope sequence_number for ordering concurrent submissions
6. Rollback semantics if an envelope fails after persona state mutation
7. State transition audit trail (recorded in persistent ledger)
8. Interaction with CEIT-2.2 persona behavioural invariants (mutation timing rules)
9. Failure modes: concurrent modification conflict, partial state application, rollback failure

Target contracts: CEIT-2.2 (extend with cross-envelope section), EE-1.0 (extend metadata with state_mutation_log)
Target CEIT tranche: CEIT-2.5.4 (Cross-Envelope Persona State Management)
```

#### Scaffold

```markdown
# Cross-Envelope Persona State Contract (CEPS 1.0)

## 1. Persona State Versioning

{
  "persona_id": "string",
  "persona_version": "semantic version (MAJOR.MINOR.PATCH)",
  "state_snapshot": {
    "behaviour_state": {
      "intent": "string",
      "mode": "string",
      "risk_level": "string",
      "confidence_bias": "string"
    }
  },
  "state_timestamp": "ISO-8601",
  "mutation_source_envelope_id": "uuid (if mutated)"
}

## 2. Concurrent Envelope Ordering

Envelopes are sequenced by:
1. session_id (conversation session)
2. sequence_number (monotonically increasing per session)

Earlier sequence_number envelopes' mutations take precedence.

## 3. State Mutation Semantics

- Mutation proposed at end of envelope execution
- Mutation applied atomically (all-or-nothing)
- If envelope fails post-proposal: rollback state mutations
- State change audit trail recorded in persistent ledger with envelope_id, timestamp, before/after snapshots

## 4. Concurrent Conflict Resolution

If envelope E1 and E2 both modify persona P at overlapping times:
- Resolution by sequence_number ordering
- Lower sequence_number wins; higher sequence_number's mutation is rejected
- Higher sequence_number envelope receives error: "state_mutation_conflict"

## 5. Rollback Semantics

If envelope fails AFTER state mutation proposal:
1. Proposed mutation is NOT applied
2. State remains at pre-envelope snapshot
3. Envelope failure is recorded with mutation_status: "rolled_back"
```

---

### G5: Query Normalization Contract (QNC 1.0)

#### Hardening Prompt

```
Design the Query Normalization Contract (QNC 1.0), which specifies:
1. Query encoding standardisation (UTF-8, unicode normalization NFC)
2. Query length limits per provider (OpenAI: 4K chars, Ollama: 8K chars, etc.)
3. Query intent inference deferred entirely to model (persona intent is hint, not override)
4. Query parameter normalization (max_tokens, timeout, temperature defaults)
5. Query special character handling (newlines, tabs, escaping rules)
6. Query preamble stripping (remove leading/trailing whitespace deterministically)
7. Query validation: reject queries with invalid encoding, excessive length, null bytes
8. Replay semantics: query must be byte-identical to original for determinism verification
9. Interaction with CIC 1.0 (query is immutable after canonicalisation)
10. Failure modes: encoding mismatch, truncation ambiguity, normalization non-determinism

Target contracts: CIC 1.0 (extend query validation section), CEC 1.0 (extend input normalisation step 1)
Target CEIT tranche: CEIT-2.5.5 (Query Normalization & Validation Layer)
```

#### Scaffold

```markdown
# Query Normalization Contract (QNC 1.0)

## 1. Query Encoding Standardisation

- Input: any byte sequence
- Step 1: Decode to Unicode (assume UTF-8; if fails, reject with error QNC_ENCODING_001)
- Step 2: Apply Unicode NFC normalization (compose characters)
- Step 3: Validate no null bytes, invalid codepoints, or control sequences
- Output: normalized UTF-8 string

## 2. Query Length Limits

| Provider | Max Chars | Max Bytes |
|----------|-----------|-----------|
| OpenAI   | 4000      | 12000     |
| Claude   | 5000      | 15000     |
| Ollama   | 8000      | 24000     |
| Default  | 10000     | 30000     |

Queries exceeding limits are rejected with error QNC_LENGTH_001.

## 3. Query Parameter Normalization

Optional query parameters:
- max_tokens: default 2048; must be > 0 and <= provider max
- timeout: default 30000ms; must be >= 1000ms
- temperature: default 0.0 (deterministic); ignored if temperature not supported by provider

## 4. Whitespace Normalization

- Leading/trailing whitespace: stripped deterministically (TRIM_ALL)
- Internal whitespace: preserved (newlines, tabs remain as-is)
- Multiple consecutive spaces: collapsed to single space

## 5. Query Determinism Verification

After normalization, compute query_hash = SHA-256(normalized_query_bytes).
For replay, query_hash must match original for determinism verification.
```

---

### G6: Replay Determinism Boundaries Contract (RDBC 1.0)

#### Hardening Prompt

```
Design the Replay Determinism Boundaries Contract (RDBC 1.0), which clarifies:
1. What constitutes a "deterministic provider" (temperature=0.0, top_p=1.0, or seeded randomness)
2. How non-deterministic providers are replayed (success = valid CRC schema, not byte-equality)
3. Timestamp handling in replay (CRC.timestamp is original; EE-1.0.replay_timestamp is new envelope time)
4. Token usage reconstruction when unavailable (normalise to 0, flag as "estimated")
5. Latency variance handling (non-deterministic latency acceptable; trace_hash not affected)
6. Provider-specific non-determinism sources (e.g., OpenAI may vary token counts)
7. Replay success criteria: deterministic providers require CRC byte-equality; non-deterministic providers require schema validity
8. Replay failure modes: determinism violation (byte-mismatch on deterministic provider), schema invalidation (any provider), trace hash mismatch
9. Interaction with CEDC 1.0 (determinism charter extends with replay boundaries)

Target contracts: CEDC 1.0 (extend Section 9: Deterministic Replay with boundaries), EE-1.0 (extend with replay_determinism_class field)
Target CEIT tranche: CEIT-2.5.6 (Replay Determinism Boundary Enforcement Layer)
```

#### Scaffold

```markdown
# Replay Determinism Boundaries Contract (RDBC 1.0)

## 1. Provider Determinism Classification

### Deterministic Providers
- Temperature: 0.0 (required)
- Top-P: 1.0 (required)
- Seeding: fixed seed from trace_hash (required if randomness unavoidable)
- Replay expectation: byte-for-byte identical CRC output
- Examples: models with temperature=0.0 explicitly configured

### Non-Deterministic Providers
- Temperature: > 0.0 OR seeding not fixed
- Replay expectation: valid CRC schema, not byte-equality
- Examples: default OpenAI (temperature=1.0), sampling models

## 2. Timestamp Semantics in Replay

- CRC.metadata.timestamp: ORIGINAL execution timestamp (immutable, NEVER changed)
- EE-1.0.replay_timestamp: NEW envelope creation time (changes on each replay)
- Determinism hash: computed from CIC BEFORE execution, includes original timestamp

## 3. Token Usage Reconstruction

If provider does not report token counts:
- input_tokens: 0 (flagged: "estimated")
- output_tokens: 0 (flagged: "estimated")
- total_tokens: 0 (flagged: "estimated")
- Replay success is NOT affected by estimated token counts

## 4. Latency Variance Handling

- Latency_ms values are NEVER included in determinism hashing
- Latency variance is expected and acceptable
- Latency_ms is recorded in CRC.metadata.latency_ms (informational only)

## 5. Replay Success Criteria

Deterministic provider:
- CRC output must be byte-for-byte identical to original
- trace_hash must match original
- Failure: byte-mismatch OR trace-hash-mismatch

Non-deterministic provider:
- CRC output must be schema-valid (passes CRC 1.0 validation)
- trace_hash must match original (determinism of input/trace, not output)
- Failure: schema-invalid CRC OR trace-hash-mismatch

## 6. Replay Failure Modes

- RDBC_DETERMINISM_VIOLATION: Deterministic provider replay produced non-matching CRC
- RDBC_SCHEMA_VIOLATION: Replay output failed CRC 1.0 schema validation
- RDBC_TRACE_HASH_MISMATCH: Replay envelope's trace_hash differs from original
```

---

### G7: Multi-Modal Input/Output Support (DEFERRED TO CEIT-3.x)

#### Hardening Prompt

```
DEFERRED: Multi-modal input/output support is explicitly out-of-scope for CEIT-2.x.

Placeholder for CEIT-3.0 design work:

Design the Cognitive Multi-Modal Contract (CMM 1.0), which will specify:
1. Image, audio, video input handling (encoding, compression, embedding)
2. Multi-modal persona configuration (preferred modalities, domain-specific reasoning)
3. Multi-modal CRC output (structured output with images, code blocks, tables)
4. Multi-modal memory extraction (embeddings, visual memory items)
5. Cross-modal reasoning semantics (how to reason across modalities deterministically)

Target contracts: CIC 1.0 (extend for multi-modal input), CRC 1.0 (extend for multi-modal output)
Target CEIT tranche: CEIT-3.0 (Multi-Modal Support, post-CEIT-2.x)

Note: Until CEIT-3.0, assume all inputs are text/JSON and all outputs are text/JSON.
```

---

## SECTION 2: MISSING TEST SUITES (T1–T3)

### T1: CEIT-1.14 Contract Compliance Test Suite

#### Hardening Prompt

```
Implement CEIT-1.14: Contract Compliance Test Suite (Currently not implemented; design exists).

Specification:
1. Automated tests verifying all CEIT-1 implementations conform to CIC, CEC, CRC, CMC, CPC, CSC, CTC, EE-1.0 schemas
2. Cross-contract invariant consistency tests (CIC.trace.trace_hash == CRC.metadata.trace_hash, etc.)
3. Determinism regression tests (identical inputs produce identical outputs)
4. Schema validation tests (required fields present, types correct, optional fields properly omitted)
5. Edge case tests (empty arrays, null values, max-length strings)
6. Integration tests (full pipeline CIC → render → execute → validate → extract memory)
7. Dark/fault-injection tests (corrupt fields, inject invalid data, verify error detection)
8. Test coverage: >= 90% line coverage; all CEIT-1 contracts covered

Test file: tests/cognition/test_contract_compliance_x11x.py
Acceptance criteria: All tests pass; coverage >= 90%; no regressions from CEIT-1.1–1.10

Target CEIT tranche: CEIT-2.5.0 (Test Suite Implementation, first tranche of CEIT-2.5+)
```

---

### T2: CEIT-2.1 Semantic Invariant Golden/Dark Test Suite

#### Hardening Prompt

```
Implement CEIT-2.1 Golden/Dark Tests for Semantic Invariants (Currently scaffolding only).

Specification:
1. Golden tests: verify semantic invariants hold under normal conditions
   - Identity Stability: persona.id and persona.revision remain constant
   - Behaviour State Consistency: behaviour_state reflects only intended behaviour
   - Deterministic Extraction: identical CRC + context produce identical memory sets
   - Memory Scope Consistency: extracted memories within defined scope
   - Invocation Plan Fidelity: tool_calls match canonicalised intent
   
2. Dark/fault-injection tests: deliberately violate invariants and verify error detection
   - Mutate persona.id mid-envelope; verify violation detected
   - Alter behaviour_state; verify consistency check fails
   - Truncate CRC fields; verify schema validation fails
   - Extract out-of-scope memory; verify scope check fails

3. Parameterized tests: run each scenario across multiple persona types, safety levels, contexts

Test file: tests/cognition/test_semantic_invariants_x21x.py
Acceptance criteria: All tests pass; all invariants covered; >= 95% coverage of semantic contract

Target CEIT tranche: CEIT-2.5.7 (CEIT-2.1 Verification Layer)
```

---

### T3: CEIT-2.3 Safety Lattice Golden/Dark Test Suite

#### Hardening Prompt

```
Implement CEIT-2.3 Golden/Dark Tests for Safety Lattice Invariants (Currently scaffolding only).

Specification:
1. Golden tests: verify safety lattice invariants hold under normal conditions
   - Consistent Level Assignment: safety level ∈ {Low, Medium, High, Critical}
   - Escalation Monotonicity: escalation follows Low → Medium → High → Critical path
   - Override Enforcement: invalid/expired/scoped tokens rejected; valid tokens accepted
   - Compliance Boundaries Respect: compliance flags respect level hierarchy
   - Legacy Metadata Preservation: safety metadata immutable except via override at envelope boundary

2. Dark/fault-injection tests: deliberately violate lattice invariants and verify error detection
   - Inject invalid safety level; verify rejection
   - Escalate Low → High (skip Medium); verify monotonicity check fails
   - Provide expired override token; verify rejection
   - Enable lower-level compliance flags only; verify boundaries check fails
   - Attempt mid-envelope safety field mutation; verify immutability check fails

3. Tool-safety conflict tests: verify tool invocation respects lattice
   - Tool requires High; envelope level Medium; no override; invocation blocked
   - Tool requires High; envelope level Medium; valid override provided; invocation allowed
   - Tool requires Low; envelope level High; invocation allowed

4. Memory-safety interaction tests: verify memory extraction respects lattice
   - Extract at Medium; retrieve at Low; memory hidden
   - Extract at Critical; retrieve at High; memory hidden
   - Extract at Low; retrieve at Critical; memory visible (if visibility permits)

Test file: tests/cognition/test_safety_lattice_x23x.py
Acceptance criteria: All tests pass; all invariants and failure modes covered; >= 95% coverage

Target CEIT tranche: CEIT-2.5.8 (CEIT-2.3 Verification Layer)
```

---

## SECTION 3: MISSING CROSS-REFERENCES (C1–C2)

### C1: Ledger-to-Contract Cross-References

#### Hardening Prompt

```
Extend canonical ledger (CIET1.x-2.4-ledger.json) with contract cross-references.

Additions:
1. Add optional field "contract_url": URL/path to contract file
   Example: "contract_url": "docs/design/cognition/cognitive-response-contract.md"

2. Add optional field "test_url": URL/path to test file
   Example: "test_url": "tests/cognition/test_crc_validator.py"

3. Add optional field "contract_line_range": line numbers in contract file where invariants are defined
   Example: "contract_line_range": "42-85"

4. Add optional field "implementation_line_range": line numbers in implementation file
   Example: "implementation_line_range": "103-250"

Ledger entry example:
{
  "tranche": "CEIT-1.3",
  "title": "CRC Schema Validator",
  "result": "success",
  "contract_url": "docs/design/cognition/cognitive-response-contract.md",
  "contract_line_range": "1-150",
  "implementation_url": "cognition/validator/crc_validator.py",
  "test_url": "tests/cognition/test_crc_validator.py",
  "test_count": 10
}

Update tool: canonical ledger maintenance script (auto-generate URLs)
Target CEIT tranche: CEIT-2.5.9 (Ledger Cross-Reference Enhancement)
```

---

### C2: Failure Mode Registry

#### Hardening Prompt

```
Create "Cognition Engine Failure Mode Registry" document.

Contents:
1. Master index of ALL failure modes across CEIT-1.x and CEIT-2.x contracts
2. Failure mode ID (CEFT-001, CEFT-002, etc.)
3. Failure mode name (e.g., "Semantic Drift")
4. Description
5. Affected contract(s)
6. Detection mechanism
7. Diagnostic error code
8. Recovery/remediation strategy
9. Test case reference

Example entry:
---
ID: CEFT-001
Name: Semantic Drift
Contracts: CEIT-2.1 (Cognitive Semantic Contract)
Description: The actual meaning of a field diverges from its defined semantics (e.g., query interpreted as intent instead of raw text).
Detection: trace_hash differs between runs with identical CIC; semantic validation check fails
Error Code: CEDT-001
Recovery: Halt execution; report diagnostic including CIC hash, CRC hash, trace hash mismatch; do NOT retry
Test Case: test_semantic_invariants_x21x.py::test_semantic_drift_mutation

---

File: docs/governance/cognition-engine-failure-mode-registry.md
Entries: >= 20 failure modes from all CEIT contracts

Target CEIT tranche: CEIT-2.5.10 (Failure Mode Registry Creation)
```

---

## SECTION 4: SEMANTIC DRIFT CLARIFICATIONS (SD1–SD3)

### SD1: Persona Revision Semantics Clarification

#### Hardening Prompt

```
Clarify "persona.revision" semantics in Cognitive Persona Contract (CPC 1.0).

Specification:
1. Format: EITHER semantic version (MAJOR.MINOR.PATCH) OR content hash (SHA-256)
2. Semantic version format: 1.0.0, 1.1.0, 2.0.0, etc.
   - MAJOR: breaking change to persona cognition signature
   - MINOR: backward-compatible enhancement (new memory field, refined weights)
   - PATCH: bug fix, no behavioural change
3. Content hash format: SHA-256(persona JSON canonical) for immutable verification
4. Immutability: persona.revision cannot change during envelope execution
5. Evolution: persona.revision can change between envelopes if persona definition evolves
6. Replay: CRC.persona_revision must match original execution for determinism verification
7. Validation: both format options are valid; no migration required between formats

Update location: docs/design/cognition/cognitive-persona-contract.md (Section 3.2)
Target CEIT tranche: CEIT-2.5.11 (CPC 1.0 Clarification & Validation)
```

---

### SD2: Override Token Semantics Clarification

#### Hardening Prompt

```
Specify "override token" format and validation in CEIT-2.3 and CEIT-2.4.

Specification (applies to both CEIT-2.3 safety escalation and CEIT-2.4 tool invocation):

1. Token format: JWT-style claim object
   Header: {alg: "HS256", type: "OVERRIDE"}
   Claims: {
     "scope": "persona | tool | global",
     "clearance_level": "Low | Medium | High | Critical",
     "target_id": "persona_id or tool_id or null (for global)",
     "expires_at": "ISO-8601 timestamp",
     "issued_at": "ISO-8601 timestamp",
     "issuer": "authorized_role_id"
   }

2. Generation: authorized personas or governance roles only (defined by X.8+ governance)
   - Not user-generated; requires system authentication

3. Validation checklist:
   - JWT signature valid (HMAC-SHA256 with system key)
   - expires_at > now() (not expired)
   - scope matches use case (tool override requires scope: tool, etc.)
   - clearance_level > required_level
   - target_id matches (if scope: persona or tool)

4. Audit: record all override usage in EE-1.0.execution_context.override_audit_trail:
   [{
     "token_id": "uuid",
     "scope": "string",
     "clearance_level": "string",
     "applied_at": "ISO-8601",
     "applied_to": "escalation | tool_invocation"
   }]

5. Revocation: tokens can be revoked by governance system; revocation checked on each use

Update locations:
- docs/design/cognition/safety-lattice-contract.md (Section 1: Override Rules)
- docs/design/cognition/tool-invocation-behavioural-contract.md (Section 1: Persona-Tool Interaction)

Target CEIT tranche: CEIT-2.5.12 (Override Token Specification & Implementation)
```

---

### SD3: Memory Item Schema Clarification

#### Hardening Prompt

```
Clarify memory item structure and visibility classification in Cognitive Memory Contract (CMC 1.0).

Specification:

1. Memory Item Schema (canonical):
{
  "id": "uuid",
  "source_trace": "trace_hash (from original CIC execution)",
  "persona": "persona_id",
  "timestamp": "ISO-8601 (extraction time)",
  "type": "fact | preference | constraint | observation",
  "content": "string",
  "confidence": 0.0-1.0 (confidence in accuracy/relevance)",
  "extraction_safety_level": "Low | Medium | High | Critical",
  "extraction_compliance_flags": ["GDPR", "CCPA", "HIPAA", ...],
  "visibility": "public | persona_private | critical_only",
  "ttl_seconds": number (optional; time-to-live before expiration)
}

2. Type definitions:
   - fact: Objective statement (e.g., "sky appears blue due to Rayleigh scattering")
   - preference: Persona/user preference (e.g., "prefers detailed explanations")
   - constraint: Operating constraint (e.g., "must avoid proprietary data")
   - observation: Contextual observation (e.g., "user asked 3 times about wavelength")

3. Visibility levels:
   - public: Accessible to any persona/query; no safety restriction
   - persona_private: Only accessible by originating persona; other personas cannot read
   - critical_only: Only accessible at Critical safety level; lower levels cannot read

4. Safety-Visibility Interaction:
   - Memory extracted at safety level High with visibility: critical_only
   - At retrieval time, Low/Medium/High level queries cannot access
   - At Critical level query, can access (if other constraints permit)

5. Compliance flags:
   - GDPR: Memory contains GDPR-regulated personal data
   - CCPA: Memory contains CCPA-regulated personal data
   - HIPAA: Memory contains health information
   - PII: Personal identifying information
   - Tags can be combined: ["GDPR", "PII"]

Update location: docs/design/cognition/cognitive-memory-contract.md (Section 2: Memory Item Schema)
Target CEIT tranche: CEIT-2.5.13 (CMC 1.0 Schema Clarification & Validation)
```

---

## SECTION 5: IMPLEMENTATION ROADMAP (CEIT-2.5+)

| Priority | Tranche | Gap(s) | Title | Est. Effort |
|----------|---------|--------|-------|-------------|
| 1 | CEIT-2.5.0 | T1 | Contract Compliance Test Suite | 2 weeks |
| 2 | CEIT-2.5.1 | G1 | Tool Result Handling Contract | 1 week |
| 3 | CEIT-2.5.2 | G2 | Provider Error Handling Contract | 1 week |
| 4 | CEIT-2.5.3 | G3 | Memory Extraction Safety Scoping | 1 week |
| 5 | CEIT-2.5.4 | G4 | Cross-Envelope Persona State | 2 weeks |
| 6 | CEIT-2.5.5 | G5 | Query Normalization Contract | 1 week |
| 7 | CEIT-2.5.6 | G6 | Replay Determinism Boundaries | 1 week |
| 8 | CEIT-2.5.7 | T2 | CEIT-2.1 Semantic Invariant Tests | 2 weeks |
| 9 | CEIT-2.5.8 | T3 | CEIT-2.3 Safety Lattice Tests | 2 weeks |
| 10 | CEIT-2.5.9 | C1 | Ledger Cross-Reference Enhancement | 1 week |
| 11 | CEIT-2.5.10 | C2 | Failure Mode Registry | 1 week |
| 12 | CEIT-2.5.11 | SD1 | Persona Revision Semantics | 3 days |
| 13 | CEIT-2.5.12 | SD2 | Override Token Specification | 1 week |
| 14 | CEIT-2.5.13 | SD3 | Memory Item Schema Clarification | 3 days |

**Total estimate:** ~18 weeks (4.5 months)

---

## SECTION 6: SUCCESS CRITERIA

All hardening work is complete when:

1. ✅ All 7 missing contracts (G1–G7) have been drafted, reviewed, and integrated into canonical contract set
2. ✅ All 3 missing test suites (T1–T3) have been implemented and pass with >= 95% coverage
3. ✅ All 2 cross-references (C1–C2) have been created and validated
4. ✅ All 3 semantic drifts (SD1–SD3) have been clarified with updated contract text
5. ✅ All canonical ledger entries updated with cross-references
6. ✅ Failure Mode Registry created and indexed
7. ✅ No regressions in existing CEIT-1.x or CEIT-2.x test suites
8. ✅ Full regression suite passes: CEIT-1 (68 tests) + CEIT-2 (new tests)
9. ✅ Documentation updated to reflect all clarifications
10. ✅ Governance integration with X.8+ tranches verified

---

**Contract Hardening Plan Status: DESIGN-ONLY (READY FOR CEIT-2.5+ IMPLEMENTATION)**
