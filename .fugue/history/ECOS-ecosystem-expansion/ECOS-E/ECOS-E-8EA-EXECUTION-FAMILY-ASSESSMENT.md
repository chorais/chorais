# ECOS-E:8EA — Execution Family Assessment

Work Unit: ECOS-E:8EA
Status: Executed — awaiting authority disposition

## Question

Does Execution Memory improperly own any responsibility assigned to the
Memory Boundary, and does it remain private per AP-4 / ADR-0108?

## Findings

### E1 — Execution Memory is structurally separate (CONFIRMED)

Family A lives in `chorais/runtime/` (+ `run_chord.py` wiring, `execution/`):
`runtime/memory_adapter.py` (`DefaultMemoryAdapter`, `InMemoryBackend`,
four-scope store: short_term/long_term/persona/session), `stage_executor.py`,
`memory_governance.py`, `context.py`, `runtime_classes.py`. This is the code
location disposition recorded under FC-005 and holds.

### E2 — Execution improperly owns persistence orchestration (CONFIRMED, refined)

Seven crossing paths (Responsibility Mapping Report §2); four bypass the
canonical pipelines entirely. Ownership is incidental and uncoordinated —
no execution component presents itself as a boundary; each path rolls its own
translation and error handling.

### E3 — Execution does not own promotion, restoration, replay, identity carriage, or lifecycle (CONFIRMED ABSENT)

These are not improperly owned — they do not exist. Absence is not leakage,
but it is also not conformance: the Boundary's responsibilities are unrealised.

### E4 — Execution privacy posture (CONFIRMED, one nuance)

- `InMemoryBackend` scopes are run-local; no cross-execution mounting observed.
- Governance-first ordering holds: `DefaultMemoryGovernanceEnforcer.validate_request`
  gates adapter ops (`stage_executor.py:829-869, 781-803`).
- **Nuance (INV-8EA-4):** `correlation_id` lives on `PersonaRuntimeContext`
  (`runtime/runtime_classes.py:200-215`), not `ExecutionContext`
  (`runtime/context.py:463-477` — `request_id/timestamp/persona_id/cluster_id/assembly_id`).
  The ADR-0111 dual-identity carriage design must source both identities from
  the correct carriers; the E:8E identity-carriage report's reserved
  `chorais.request_id`/`chorais.correlation_id` keys are unaffected, but the
  sourcing note is now evidence-backed.

### E5 — New defect: second protocol violation in the legacy hook family (INV-8EA-1)

`memory/runtime.py:109` — `backend.retrieve(_memory_query(context), context)`
violates the keyword-only protocol signature `retrieve(query, *, top_k, filters)`
(`memory/backend.py:96-102`). The declaration-config branch (L98-107) has a
`TypeError` fallback; this branch does not — retrieval via persona legacy hooks
fails against any conforming backend without declaration config. Same defect
family as F-8A-1; routes to roadmap Phase 1.

## Verdict

Execution family: **structurally separate and private; improperly owns
persistence orchestration incidentally; owns no Boundary responsibility
coherently; two defects of record in the legacy-hook family.** No redesign
required — all findings route to the ratified roadmap.
