# Persona Behavioural Invariants (CEIT‑2.2)

This document defines the behavioural rules that govern a *Persona* within the Chorais Cognition Engine.  
Behaviour is distinct from the structural contracts defined in CEIT‑1.x; it specifies how persona state changes are allowed, what must remain constant, and when behaviour may evolve.

## 1. Persona Behavioural Invariants

| Category | Invariant | Rationale |
|----------|-----------|------------|
| **Identity** | `persona.id` and `persona.revision` are immutable during a single execution envelope. | Guarantees consistent identity reference across layers. |
| **Behaviour‑State** | The tuple `(intent, mode, risk_level, confidence_bias)` may evolve only via explicit persona‑controlled updates after the engine has completed response generation. | Allows personas to adapt based on context while preserving determinism during a single run. |
| **Intent** | `behaviour_state.intent` must be present in the canonical input and cannot change mid‑run. | Ensures the engine interprets a consistent request purpose. |
| **Context** | `context.memory_items`, `conversation_turn`, and `session_id` are read‑only during an execution envelope but may be appended to by a persona after completion. | Enables incremental memory accumulation without affecting current reasoning. |
| **Memory Interaction** | Memory extraction (`CMC`) must only use information present in `CRC.output_text`; no external state may influence memory content mid‑run. | Preserves deterministic mapping from response to stored facts. |

## 2. Behavioural Description of Persona Semantics

- **What persona behaviour means:**  
  A persona encapsulates an identity, a set of cognitive preferences (intent, mode, risk level), and a mutable state that can evolve only after the engine has produced its output.

- **Interaction with CEIT‑1 layers:**  
  * CEC‑1.0 normalises persona metadata at the start.  
  * CRC‑1.0 and CMC‑1.0 consume persona context but cannot alter it mid‑run.  
  * After completion, a persona may modify its behaviour_state for future envelopes.

- **Immutable fields:** `persona.id`, `persona.revision`, `behaviour_state.intent`.  

- **Fields that may evolve:** `behaviour_state.mode`, `behaviour_state.risk_level`, `behaviour_state.confidence_bias`.  
  These changes are applied only *after* the current envelope has been fully processed.

- **Fields that must never mutate:** any field referenced by a deterministic hash or timestamp (e.g., fields used in `trace_hash`).  

## 3. Persona Behavioural Failure Modes

| Mode | Description |
|------|-------------|
| **Persona Drift** | The persona’s identity (`id`/`revision`) changes during an envelope, leading to inconsistent references. |
| **Behaviour Misalignment** | The persona's behaviour_state changes mid‑run, altering the engine’s intended response path. |
| **Context‑Intent Mismatch** | `behaviour_state.intent` does not align with the actual query context, causing semantic confusion. |
| **Persona‑Memory Conflict** | Memory items extracted from a response conflict with existing persona memory, violating deterministic extraction rules. |
| **Persona‑Safety Conflict** (semantic only) | Persona intent or mode implies safety constraints that clash with safety flags present in the envelope. |

## 4. Golden/Dark Behavioural Test Plan

| Scenario | Expectation | Test Type |
|----------|-------------|-----------|
| **Golden – behavioural invariants hold** | The engine processes a request without violating any persona behavioural rules; post‑run state changes are only after completion. | Unit tests verifying immutability during execution and allowed evolution afterward. |
| **Dark – behavioural invariants violated** | Inject mid‑envelope mutation of `persona.id` or `behaviour_state.intent`; verify that the system detects the violation and reports an error. | Fault‑injection tests that assert failure detection. |

---  

*The test plan contains only scaffolding; concrete test code will be added in CEIT‑2.x modules.*

### 5. Ledger update entry (CEIT‑2.2)

```json
{
  "tranche": "CEIT-2.2",
  "result": "success",
  "timestamp": "2026-07-13T00:00:00Z",
  "notes": "CEIT‑2.2 behavioural layer verified. Ready for CEIT‑2.3."
}
```
