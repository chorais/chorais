# ECOS-E-FC-006 — Execution Persistence Report

**Work Unit:** ECOS-E-FC-006 — Execution Memory and Persistence Boundary Architecture
**Assessment Area:** F6-4 Execution Persistence
**Tranche:** ECOS-E
**Classification:** Architecture Assessment — recommendations only; ADR disposition reserved to authority
**Authority:** figurativelycthulhu

Consumes (normative): APS-MEM-001 (AP-9, AP-10; constraints C-1, C-6) ·
FC-005 Findings Report (INV-005-1), Bridge Report (BR-3/BR-4), Ownership
Report · E:8B Topology Recommendations (R-5) · E:8A persistence validation
evidence · direct code evidence cited below.

---

## F6-4 Question

Should **PersistentExecutionMemory**, Execution Snapshots, Execution
Recovery, and Execution Hibernation become first-class concepts? What
survives restart, replay, and hibernation — and how are identities
carried?

## What Exists Today (verified)

| Facility | Status | Evidence |
|---|---|---|
| PersistentExecutionMemory | **Does not exist.** The only persistent-mode execution memory mechanism is the stubbed persistent queue | `memory_writeback` persistent path: `memory_state["persistent_queue"].append(entry)` — **never drained**; log `memory.writeback.persistent.stubbed` (`chorais/memory/runtime.py` L141–147) |
| Execution snapshots | **Do not exist** for memory. `memory_state` is deep-copied with the execution context (context.py L547) — an in-process copy, not a durable snapshot | FC-005 Execution Memory Report |
| Execution recovery | **Does not exist** for memory. The estate's Persistence/Recovery lifecycle stages involve frozen scena registry artefacts, not execution memory | ADR-0098 lifecycle table (Persistence/Recovery rows: frozen artefacts only) |
| Execution hibernation | **Does not exist.** No facility anywhere in the estate | Absence of evidence across FC-005/E:8B sweeps |
| Provider persistence | **Exists and is validated** — SQLite/Redis/Qdrant records durable across executions, connections, processes (within substrate semantics) | E:8A EXE-1…EXE-5 |

## Should These Become First-Class Concepts?

**Yes as an architectural direction — already authority-adopted; the
definitions belong to ECOS-E:8D.**

1. **AP-10 (adopted)** explicitly recognises PersistentExecutionMemory,
   Execution Snapshot Stores, Execution Recovery Stores, and Execution
   Hibernation Stores as *possible* facilities that "remain Execution
   Memory facilities." APS-MEM-001's successor inheritance states:
   "ECOS-E:8D inherits: Persistent Execution Memory is a valid
   architectural direction; execution persistence remains distinct from
   provider ownership."
2. **The need is evidence-demonstrated.** The family that most needs
   persistence (governed execution memory) is the family with none: the
   stage-executor scope store is process-global and dies with the process
   (Bridge Report: "governed execution memory has no bridge at all; its
   data dies with the process"); the persona/scena buffer dies with the
   execution; the only persistent-mode mechanism is a stub. The Ownership
   Report's discontinuity and the Boundary Report's gradient both identify
   the missing promotion path as the architectural gap.
3. **FC-006's role is the frame, not the policy.** The commission assigns
   retention/lifecycle/hibernation *policy* to E:8D. FC-006 establishes
   the architectural frame within which E:8D defines behaviour:

**The Execution Persistence frame (advisory — ADR-006D/E content):**

| Frame rule | Basis |
|---|---|
| Persistent execution memory facilities are **Execution Memory facilities** — runtime-owned, governance-governed | AP-10, AP-9 |
| They are **not** registry participants and are not declaration-selected | AP-9; Registry Boundary Report |
| They may **persist through Provider Memory substrates** via the Memory Boundary | C-6; Registry Boundary Report nuance |
| Providers see only context-free calls (`MemoryEntry` + configuration) — the boundary absorbs execution context | AP-6 (inviolable) |
| Persisted execution memory is **attributed** — producer identity travels with the record | AP-7; INV-005-1; ADR-006E |
| Replay determinism is an identity concern, not a storage concern | R-5 below |

## What Survives — Evidence Table

| Concern | Survives restart? | Survives replay? | Survives hibernation? | Basis |
|---|---|---|---|---|
| `ExecutionContext.memory_state` buffer (persona/scena) | ❌ Dies with process (unless promoted via the — currently broken — bridge) | ❌ Not reconstructible (no identity, no durable copy) | ❌ | context.py L547; Bridge Report BR-3 |
| Persistent-mode queue contents | ❌ Never drained, never persisted | ❌ | ❌ | runtime.py L141–147 |
| Stage-executor scope store | ❌ Process-global, dies with process | ❌ | ❌ | A1; Bridge Report |
| Provider memory records | ✅ (substrate semantics; Redis restart durability configuration-dependent — E:8D consumer) | ✅ as records — but **unattributed**: identical-input reruns collide on keys by design | ✅ as records | E:8A; E:8B P-B2, R-5 |
| Execution identity | `request_id` — ❌ new per run (uuid4) | `correlation_id` — ✅ deterministically identical (uuid5; identical runs collide by design) | Neither is durable by itself — carriage is the missing mechanism | INV-005-1 |

## How Are Identities Carried?

**The carrier exists; the mechanism does not** (INV-005-1, verbatim
finding): execution identity is already available for persistence —
`request_id` is execution-unique, `correlation_id` is replay-deterministic,
and the provider entry surface (`MemoryEntry.metadata`) is structurally
ready to carry it — but no identity currently reaches provider memory
through any path. The carriage mechanism is missing, not the identity.

Consequences recorded for ADR-006E:

1. **`MemoryEntry.metadata` is the carrier** — open dict, round-tripped by
   every E:8A-validated provider, no protocol change required (E:8B R-4).
2. **Dual-identity model:** `request_id` distinguishes executions;
   `correlation_id` reconstructs replay-equivalent memory. A
   replay-scoped facility must use `correlation_id` (plus build-stable
   inputs) and accept designed collisions; an execution-distinct facility
   must use `request_id` or a new execution-unique surface (E:8B R-5).
3. **Attribution converts accidental duplication into controlled
   duplication** (AP-8): a persisted record attributed to its producing
   execution is exactly the "persisted record + attributed producer
   identity" pair the Duplication Report identified as the
   replay-enabling combination.
4. **Persona/scena identity fields** (`persona` label, `scena_context`)
   exist as labels/identity candidates but are not ownership today
   (Ownership Report); any scena-level attribution is a declared-surface
   decision for E:8C.

## Determination (advisory)

PersistentExecutionMemory, Execution Snapshots, Execution Recovery, and
Execution Hibernation **should become first-class Execution Memory
concepts** (authority-adopted direction, AP-10), built on the frame:
runtime-owned, never registry-selected, persisting through provider
substrates only via the Memory Boundary, with identity carriage via
`MemoryEntry.metadata` under a dual-identity model (`request_id` /
`correlation_id`). Their behavioural definitions — retention, hibernation
semantics, recovery triggers, replay interaction — are **ECOS-E:8D
deliverables** and are deliberately not defined here.

## Acceptance Matrix Coverage

| ID | Requirement | Status |
|---|---|---|
| ARC-5 | Persistence architecture assessed | ✅ This report |

**Contract state unchanged:** no implementation authority exercised; no
facilities created; policy definition remains with ECOS-E:8D; ADR
disposition remains an authority act.
