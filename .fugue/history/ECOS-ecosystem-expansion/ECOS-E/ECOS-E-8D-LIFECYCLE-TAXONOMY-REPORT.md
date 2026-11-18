# ECOS-E:8D — Lifecycle Taxonomy Report

**Work Unit:** ECOS-E:8D — Memory Lifecycle, Persistence & Recovery Model
**Deliverable:** Lifecycle Taxonomy Report (D-1; LIF-1, LIF-2)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: ADR-0107 (layer separation), ADR-0108 (Execution Memory
contract), ADR-0109 (Provider Memory contract), ADR-0110 (boundary owns
Promotion/Persistence/Restoration), ADR-0111 (dual identity carriage),
E:8C topology (S-1…S-5 spaces, Provider-Memory-side only; Execution
Memory holds scopes, not spaces), code evidence: zero TTL/expiry/
eviction/retention machinery in `chorais/memory/**` (repo-wide regex
negative); `MemoryBackend` protocol carries exactly `embed/retrieve/
score/write/capabilities` (`memory/backend.py` L57–183); Family A
`InMemoryBackend` scopes have no expiry (`runtime/memory_adapter.py`
L68–113); `memory_state` buffer dies with execution (`runtime/context.py`
L475, `memory/runtime.py` L122–161).

---

## Assessment of candidate states (D-1)

The commission proposes seven candidate lifecycle states: Ephemeral,
Transient, Persistent, Archived, Hibernated, Recovered, Deleted.
Assessed against evidence and the ratified architecture:

| Candidate | Determination | Rationale |
|---|---|---|
| **Ephemeral** | **ADOPTED** — required | Exists as reality: `memory_state` buffer (execution-lifetime), Family A scope stores (run-lifetime), Family B `in_memory`/`faiss` backends (process-lifetime, no disk). No code distinguishes shorter kinds. |
| **Transient** | **REJECTED** — alias of Ephemeral | No code, declaration, or substrate distinguishes Transient from Ephemeral. Adopting both would create an unenforceable distinction. Ephemeral is the single volatile state. |
| **Persistent** | **ADOPTED** — required | Provider-backed records on durable substrates (SQLite file, Redis server, Qdrant collection). The only records that survive anything today. |
| **Archived** | **ADOPTED** — reserved | Valid lifecycle state: a Persistent record detached from active retrieval surfaces, recoverable only through explicit archival restore. Does not exist in code; reserved for the retention/expiration model (D-7) and routed to implementation. |
| **Hibernated** | **ADOPTED** — Execution Memory facility state only | Per AP-10 and ADR-0108, hibernation is an Execution Memory facility concern, not a provider record state. A hibernated execution's memory persists in an execution-private persistence facility (D-3); provider records themselves are never "hibernated". |
| **Recovered** | **REJECTED as a state — adopted as a transition** | Recovery is an event (restoration from a durable source), not a storage state. A recovered record is Persistent (or Ephemeral-in-execution) after the transition. Modelling it as a state would double-count. |
| **Deleted** | **ADOPTED** — required, with implementation gap recorded | Deletion exists partially: `delete_json` on sqlite/in_memory/faiss concrete classes only; Redis and Qdrant have no deletion at all; the canonical `MemoryBackend` protocol has no delete (`memory/backend.py` L57–183). The state is required; the machinery is an E:8E implementation concern. |

## Canonical lifecycle taxonomy (LIF-2)

**Record lifecycle states (Provider Memory side):**

```
Ephemeral ──(promotion)──▶ Persistent ──(expiration/archival)──▶ Archived
                                │                                    │
                                └──(deletion)──▶ Deleted ◀──(reclamation)──┘
```

- **Ephemeral:** record exists only within a live execution or process.
  Transition to Persistent occurs only through Memory Boundary promotion
  (ADR-0110) — never by provider initiative (providers are context-free
  and execution-blind, ADR-0109).
- **Persistent:** record resides on a durable substrate within a named
  space (L-2, E:8C) and is retrievable through its declared surface.
- **Archived:** reserved — a Persistent record detached from active
  retrieval, addressable only by explicit archival restore.
- **Deleted:** record removed from its surface. Deletion semantics,
  attribution survival, and the revocation distinction are determined
  in the Revocation & Deletion Report.

**Execution Memory lifecycle (Family A side):**

- Family A scopes (`short_term`, `long_term`, `persona`, `session`) are
  all **execution-lifetime volatile regardless of name** — an honest
  finding: the scope names over-claim; code gives all four identical
  storage with no expiry (`runtime/memory_adapter.py` L68–113), and the
  backend is constructed per `run_chord_source` call
  (`chord/bootstrap/run_chord.py` L666), not process-global.
- **Hibernated** is admissible only as the state of an execution whose
  memory has been persisted into an execution-private facility (D-3);
  it is a property of the execution, never of a provider record.
- Execution Memory states never participate in provider lifecycle
  policy (C-5: Execution Memory may persist through Provider Memory; it
  does not become Provider Memory).

**Transitions (not states):** promotion (boundary-owned, ADR-0110),
recovery/restoration (boundary-owned, ADR-0110), archival restore
(boundary-owned), reclamation (substrate/boundary-orchestrated).

## Disposition

| Acceptance | Outcome |
|---|---|
| LIF-1 Lifecycle states identified | Four record states adopted (Ephemeral, Persistent, Archived-reserved, Deleted); Hibernated adopted as Execution-Memory-facility state; Transient/Recovered rejected |
| LIF-2 Lifecycle taxonomy documented | Above, with transition map and layer allocation |
