# Gap-to-Prompt Mapping Table & Governance Impact Assessment
**Tranche:** CEIT-2.4.3 (Contract Hardening & Drift Correction)  
**Generated:** 2026-07-13T00:00:00Z

---

## PART 1: GAP-TO-PROMPT MAPPING TABLE

| Gap ID | Gap Description | Required Hardening | Prompt Type | Target Contract(s) | Target Tranche | Est. Effort | Priority |
|--------|-----------------|-------------------|-------------|-------------------|----------------|------------|----------|
| **G1** | Tool Result Handling Contract | Design CTC-R 1.0 with result envelope schema, error classification, safety escalation rules, memory extraction for tool results | New Contract | CTC 1.0 (extend), CEC 1.0 (extend with result processing step 6b) | CEIT-2.5.1 | 1 week | Medium |
| **G2** | Provider Error Handling Contract | Design PEC 1.0 with canonical error envelope, transient/permanent classification, retry policies, provider-specific error mapping, token usage normalization | New Contract | CEC 1.0 (extend with error handling step 6b), CRC 1.0 (extend metadata.error_info) | CEIT-2.5.2 | 1 week | Medium |
| **G3** | Memory Extraction Safety Scoping | Design MESC 1.0 clarifying how safety levels restrict extraction, persona memory constraints gate extraction, no retroactive escalation, visibility levels (public | persona_private | critical_only) | New Contract + Clarification | CMC 1.0 (extend), CEIT-2.3 (extend memory interaction section) | CEIT-2.5.3 | 1 week | Medium |
| **G4** | Cross-Envelope Persona State | Design CEPS 1.0 specifying state persistence, versioning, concurrent modification conflict resolution, atomic mutations, rollback semantics, audit trail recording | New Contract | CEIT-2.2 (extend with cross-envelope section), EE-1.0 (extend metadata with state_mutation_log) | CEIT-2.5.4 | 2 weeks | Low |
| **G5** | Query Normalization Contract | Design QNC 1.0 with UTF-8 encoding, unicode NFC normalization, length limits per provider, parameter normalization, whitespace handling, determinism verification | New Contract | CIC 1.0 (extend query validation), CEC 1.0 (extend input normalisation step 1) | CEIT-2.5.5 | 1 week | Low |
| **G6** | Replay Determinism Boundaries | Design RDBC 1.0 clarifying deterministic vs non-deterministic providers, timestamp semantics (CRC.timestamp immutable; EE.replay_timestamp mutable), token usage reconstruction, latency variance, replay success criteria | New Contract + Clarification | CEDC 1.0 (extend Section 9), EE-1.0 (extend with replay_determinism_class field) | CEIT-2.5.6 | 1 week | Medium |
| **G7** | Multi-Modal Input/Output | Placeholder for CEIT-3.0; design deferred. Note scope boundary: CEIT-2.x is text/JSON only | Deferred | CIC 1.0, CRC 1.0 (future) | CEIT-3.0 | N/A | Low |
| **T1** | CEIT-1.14 Contract Compliance Tests | Implement automated schema validation, cross-contract invariant consistency, determinism regression, edge cases, integration, dark/fault-injection tests | Test Suite Implementation | All CEIT-1.x contracts | CEIT-2.5.0 | 2 weeks | High |
| **T2** | CEIT-2.1 Semantic Invariant Tests | Implement golden/dark tests for Identity Stability, Behaviour State Consistency, Deterministic Extraction, Memory Scope, Invocation Plan Fidelity. Parameterized across personas, safety levels, contexts. | Test Suite Implementation | CEIT-2.1 (Cognitive Semantic Contract) | CEIT-2.5.7 | 2 weeks | High |
| **T3** | CEIT-2.3 Safety Lattice Tests | Implement golden/dark tests for Consistent Level Assignment, Escalation Monotonicity, Override Enforcement, Compliance Boundaries, Legacy Metadata Preservation. Include tool-safety and memory-safety interaction tests. | Test Suite Implementation | CEIT-2.3 (Safety Lattice Enforcement) | CEIT-2.5.8 | 2 weeks | High |
| **C1** | Ledger-to-Contract Cross-References | Extend canonical ledger JSON with optional fields: contract_url, test_url, contract_line_range, implementation_line_range. Auto-generate via maintenance script. | Ledger Enhancement | CIET1.x-2.4-ledger.json | CEIT-2.5.9 | 1 week | Low |
| **C2** | Failure Mode Registry | Create master index of all failure modes from CEIT-1.x and CEIT-2.x contracts with: ID, name, description, affected contracts, detection, error code, recovery, test case. Entries: >= 20. | New Document | All CEIT contracts (reference) | CEIT-2.5.10 | 1 week | Low |
| **SD1** | Persona Revision Semantics | Clarify format (semantic version MAJOR.MINOR.PATCH OR SHA-256 content hash), immutability during execution, evolution between envelopes, replay verification | Clarification | CPC 1.0 (Cognitive Persona Contract, Section 3.2) | CEIT-2.5.11 | 3 days | Medium |
| **SD2** | Override Token Semantics | Specify format (JWT-style with scope, clearance_level, expires_at, signature), generation (authorized roles only), validation (signature, expiration, scope, clearance), audit trail in EE-1.0 | Specification | CEIT-2.3 (Safety Lattice, Section 1), CEIT-2.4 (Tool Invocation, Section 1) | CEIT-2.5.12 | 1 week | High |
| **SD3** | Memory Item Schema | Clarify schema fields (id, source_trace, persona, timestamp, type, content, confidence, extraction_safety_level, extraction_compliance_flags, visibility, ttl_seconds). Visibility levels: public | persona_private | critical_only. Compliance flags: GDPR, CCPA, HIPAA, PII | Clarification | CMC 1.0 (Cognitive Memory Contract, Section 2) | CEIT-2.5.13 | 3 days | Medium |

---

## PART 2: GOVERNANCE IMPACT ASSESSMENT

### Overview

Hardening work affects:
- **Runtime Behaviours:** 5 new runtime subsystems (tool result handling, provider error handling, memory safety scoping, persona state persistence, query normalization)
- **Contract Extensions:** 8 existing contracts will be extended or clarified
- **Test Coverage:** 3 major test suite implementations (compliance, semantic invariants, safety lattice)
- **Ledger/Governance:** 2 new governance artifacts (ledger cross-references, failure mode registry)

---

### Runtime Behaviour Impact

#### RB1: Tool Result Handling (G1 → CEIT-2.5.1)

**Affected Subsystems:**
- Cognition engine execution loop (adds result processing step after tool invocation)
- Memory extraction (tools may generate memory items from results)
- Safety lattice (errors may trigger escalation)

**Changes:**
- CEC 1.0 gains new step: "Tool Result Processing"
  - Parse tool result envelope
  - Classify error type (temporary | permanent | safety_violation)
  - Apply safety escalation rules if error is safety_violation
  - Record result in EE-1.0 for audit trail

**Behavioural Changes:**
- Tool failures now generate canonical error envelopes (not raw exceptions)
- Safety escalation is triggered by tool errors
- Memory extraction can read tool result metadata

**Backwards Compatibility:** FULLY COMPATIBLE (tool results previously not standardised; new contract adds structure without breaking existing code)

---

#### RB2: Provider Error Handling (G2 → CEIT-2.5.2)

**Affected Subsystems:**
- Provider invoker layer (handles errors, implements retries)
- Execution semantics (determines when to retry vs fail)
- Determinism charter (retry seeding from trace_hash)

**Changes:**
- PEC 1.0 defines canonical error envelope
- Transient errors trigger automatic retry with exponential backoff
- Permanent errors fail fast (no retry)
- All errors are deterministically classified and logged

**Behavioural Changes:**
- Retry policy is now deterministic (seeded from trace_hash)
- Provider-specific error codes mapped to canonical codes
- Token usage normalised (0 if unavailable)

**Backwards Compatibility:** MOSTLY COMPATIBLE (changes retry semantics; may affect execution timing for deterministic replay, but not byte-equality of outputs)

---

#### RB3: Memory Extraction Safety Scoping (G3 → CEIT-2.5.3)

**Affected Subsystems:**
- Memory extraction layer (CMC 1.0 implementation)
- Memory retrieval at query-time (visibility checks)
- Safety lattice interaction (safety level determines accessible memory)

**Changes:**
- Memory items tagged with extraction_safety_level and visibility at extraction time
- Query-time retrieval respects both extraction-time safety level AND query-time safety level
- Visibility levels: public, persona_private, critical_only
- Persona memory constraints enforced at extraction time

**Behavioural Changes:**
- Memory extraction is now safety-scoped
- Personas can see only memories they're permitted to access
- Safety escalation during execution does NOT retroactively expose lower-safety memories

**Backwards Compatibility:** FULLY COMPATIBLE (memory items previously not visibility-tagged; new tags are metadata only; existing code reads tags and behaves correctly)

---

#### RB4: Cross-Envelope Persona State (G4 → CEIT-2.5.4)

**Affected Subsystems:**
- Persona manager (tracks persona state across envelopes)
- Orchestrator (applies state mutations atomically)
- Ledger (records state transitions)

**Changes:**
- Persona state mutations proposed at end of envelope execution
- Mutations applied atomically (all-or-nothing)
- Concurrent envelope conflict resolution by sequence_number
- Audit trail recorded in persistent ledger

**Behavioural Changes:**
- Persona behaviour_state (mode, risk_level, confidence_bias) persists and evolves across multiple envelopes
- Concurrent modifications are sequenced deterministically
- Rollback semantics ensure consistency

**Backwards Compatibility:** BREAKING (requires new persona state persistence layer; existing code that treats persona as immutable must be refactored)

---

#### RB5: Query Normalization (G5 → CEIT-2.5.5)

**Affected Subsystems:**
- Input canonicalisation (CEC 1.0 step 1)
- CIC 1.0 construction
- Determinism charter verification

**Changes:**
- All queries undergo UTF-8 encoding, unicode NFC normalization, length validation
- Query parameters (max_tokens, timeout, temperature) are normalised per provider
- Query hash computed for replay verification

**Behavioural Changes:**
- Queries are now deterministically normalised before execution
- Invalid queries are rejected early with canonical error codes
- Query variance is eliminated

**Backwards Compatibility:** MOSTLY COMPATIBLE (normalization is deterministic; existing queries that are already normalised pass through unchanged; invalid queries now rejected where previously allowed)

---

### Contract Extension Impact

#### CE1: CIC 1.0 (Query Normalization Extension)

**Added Section:** Query Validation & Normalization  
**New Invariants:**
- Query must be valid UTF-8 (NFC normalized)
- Query length must be within provider limits
- Query must not contain null bytes or invalid control sequences

**Affected Downstream:**
- CEC 1.0 (input normalisation step depends on valid CIC query)
- CEDC 1.0 (determinism charter references query canonicalisation)

**Implementation Effort:** LOW (new validation functions; no breaking changes to existing CIC processing)

---

#### CE2: CEC 1.0 (Multiple Extensions)

**Added Steps:**
1. Query normalisation (G5 → QNC 1.0)
2. Error handling (G2 → PEC 1.0)
3. Tool result processing (G1 → CTC-R 1.0)

**New Invariants:**
- Errors are classified deterministically
- Tool results are processed before memory extraction
- Provider-specific errors mapped to canonical codes

**Affected Downstream:**
- CRC 1.0 (error metadata added)
- CMC 1.0 (tool results may generate memory)
- EE-1.0 (error audit trail recorded)

**Implementation Effort:** MEDIUM (3 new steps; existing steps remain unchanged; backward compatible)

---

#### CE3: CRC 1.0 (Error Metadata Extension)

**New Fields:**
- `metadata.error_info`: {status, error_code, error_message, provider_error_code}

**Invariants:**
- error_info present only if execution failed
- error_code is canonical PEC 1.0 code

**Affected Downstream:**
- EE-1.0 (error metadata copied to replay_metadata)

**Implementation Effort:** LOW (optional metadata; no breaking changes)

---

#### CE4: CMC 1.0 (Safety Scoping & Tool Results Extensions)

**New Sections:**
- Memory safety scoping (G3 → MESC 1.0)
- Tool result memory extraction (G1 → CTC-R 1.0)

**Extended Schema:**
- Memory items tagged with extraction_safety_level, visibility, compliance_flags

**Affected Downstream:**
- Memory storage and retrieval code
- Query-time memory visibility checks

**Implementation Effort:** MEDIUM (new schema; query-time visibility checks; backward compatible)

---

#### CE5: CPC 1.0 (Persona Revision Clarification)

**Clarification:** Revision format (semantic version OR SHA-256 hash)  
**Invariants:** Revision immutable during execution; can evolve between envelopes

**Affected Downstream:**
- CEPS 1.0 (cross-envelope state extension depends on clear versioning)
- EE-1.0 (persona_revision recorded for replay)

**Implementation Effort:** LOW (clarification only; no new code required)

---

#### CE6: CEIT-2.3 (Safety Lattice Extensions)

**New Sections:**
- Override token specification (SD2 → override token semantics)
- Memory-safety interaction (G3 → MESC 1.0)
- Tool-safety conflict rules (G1 → CTC-R 1.0)

**Extended Invariants:**
- Override tokens validated (signature, expiration, scope, clearance)
- Memory extraction respects safety levels
- Tool invocation blocked if safety level insufficient

**Affected Downstream:**
- CEIT-2.4 (tool invocation enforces safety lattice)
- All memory operations (respect visibility levels)

**Implementation Effort:** MEDIUM (new validation logic; existing lattice rules remain)

---

#### CE7: CEDC 1.0 (Determinism Charter Extensions)

**New Sections:**
- Query canonicalisation (G5 → QNC 1.0)
- Replay determinism boundaries (G6 → RDBC 1.0)

**Extended Invariants:**
- Query must be deterministically normalised
- Deterministic providers: byte-equality on replay
- Non-deterministic providers: schema-validity on replay

**Affected Downstream:**
- All CEIT-1.x implementations (query normalisation upstream)
- Replay verification logic (determinism classification)

**Implementation Effort:** LOW (clarifications; no new constraints on existing code)

---

#### CE8: EE-1.0 (Audit Trail Extensions)

**New Fields:**
- `execution_context.override_audit_trail`: [{token_id, scope, clearance_level, applied_at, applied_to}]
- `execution_context.error_context`: {error_code, provider_error_code, retry_count}
- `execution_context.replay_determinism_class`: "deterministic | non_deterministic"

**Invariants:**
- All safety overrides logged in audit trail
- All errors recorded in error_context
- Replay determinism class determines replay success criteria

**Affected Downstream:**
- Audit and compliance systems (read override audit trail)
- Replay verification (read determinism class)

**Implementation Effort:** LOW (new metadata fields; no breaking changes)

---

### Test Suite Implementation Impact

#### TS1: CEIT-1.14 Contract Compliance Test Suite (T1 → CEIT-2.5.0)

**Impact:** Tests all CEIT-1.x implementations against their contracts  
**Expected Outcome:** Establishes baseline compliance; may uncover existing deviations  
**Regression Risk:** LOW (tests are verification only; no runtime code changes)  
**Effort:** 2 weeks

---

#### TS2: CEIT-2.1 Semantic Invariant Test Suite (T2 → CEIT-2.5.7)

**Impact:** Verifies semantic invariants hold during execution  
**Expected Outcome:** Catches semantic drift early; guides runtime implementation  
**Regression Risk:** MEDIUM (tests may reveal deviations in existing CEIT-2.1 implementations)  
**Effort:** 2 weeks

---

#### TS3: CEIT-2.3 Safety Lattice Test Suite (T3 → CEIT-2.5.8)

**Impact:** Verifies safety lattice invariants hold during execution  
**Expected Outcome:** Catches safety violations early; ensures lattice enforcement is correct  
**Regression Risk:** MEDIUM (tests may reveal safety gaps in existing implementations)  
**Effort:** 2 weeks

---

### Governance Integration Impact

#### GI1: Ledger Cross-References (C1 → CEIT-2.5.9)

**Impact:** Improves traceability from ledger entries to contract files  
**Governance:** Enables automated compliance verification (ledger vs code agreement)  
**Integration:** Links CEIT-2.x contracts to X.8+ governance metadata  
**Effort:** 1 week

---

#### GI2: Failure Mode Registry (C2 → CEIT-2.5.10)

**Impact:** Centralizes failure mode documentation and error codes  
**Governance:** Enables X.8+ evaluators to understand all possible cognition engine failures  
**Integration:** Maps CEIT failure modes to X.8+ error classification scheme  
**Effort:** 1 week

---

### Future Tranche Dependencies

**CEIT-2.5.0 (Compliance Tests):** Prerequisite for all subsequent tranches. Must complete BEFORE other CEIT-2.5 work begins.

**CEIT-2.5.1–6 (New Contracts):** Can proceed in parallel; no inter-dependencies.

**CEIT-2.5.7–8 (Semantic/Safety Tests):** Depend on CEIT-2.5.0 (test infrastructure); CEIT-2.5.1 (tool results), CEIT-2.5.2 (error handling) helpful but not blocking.

**CEIT-2.5.9–10 (Governance):** Depend on CEIT-2.5.0–8 (all contracts/tests complete).

**CEIT-2.5.11–13 (Drift Clarifications):** Can proceed in parallel with other tranches.

---

### Overall Risk Assessment

**Overall Risk:** LOW-MEDIUM

**Risk Factors:**
- New contracts (G1–G6) introduce new runtime subsystems (MEDIUM risk)
- Test suites (T1–T3) may reveal existing deviations (MEDIUM risk)
- Semantic drifts (SD1–SD3) are clarifications only (LOW risk)
- Cross-references (C1–C2) are governance enhancements (LOW risk)

**Mitigation:**
- Comprehensive test coverage (>= 95% per test suite)
- Staged rollout (prioritize compliance tests first, then contracts, then clarifications)
- Regression testing after each tranche (verify no breakage)
- Governance review gates between tranches

---

## Governance Impact Summary Table

| Impact Category | Before Hardening | After Hardening | Risk |
|-----------------|------------------|-----------------|------|
| Missing Contracts | 7 (G1–G7) | 0 | MEDIUM (new implementations required) |
| Test Coverage | Scaffolding only (T1–T3) | Full implementations with >= 95% coverage | MEDIUM (may reveal issues) |
| Cross-References | Missing (C1–C2) | Complete ledger + failure mode registry | LOW (governance only) |
| Semantic Drifts | 3 unresolved (SD1–SD3) | 0 (all clarified) | LOW (clarifications only) |
| Runtime Behaviour | 9 contracts (CEIT-1.x/2.x) | 16 contracts (9 extended/new) | MEDIUM (5 new subsystems) |
| Audit Trail Completeness | Limited (error logging only) | Full (error + override + state mutation logging) | LOW (audit enhancements) |

---

**Governance Impact Assessment Status: READY FOR CEIT-2.5+ IMPLEMENTATION**
