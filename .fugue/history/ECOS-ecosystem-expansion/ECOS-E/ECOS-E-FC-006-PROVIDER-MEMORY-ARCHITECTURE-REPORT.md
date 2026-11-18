# ECOS-E-FC-006 — Provider Memory Architecture Report

**Work Unit:** ECOS-E-FC-006 — Execution Memory and Persistence Boundary Architecture
**Assessment Area:** F6-2 Provider Memory Architecture
**Tranche:** ECOS-E
**Classification:** Architecture Assessment — recommendations only; ADR disposition reserved to authority
**Authority:** figurativelycthulhu

Consumes (normative): APS-MEM-001 (AP-3, AP-6, AP-9; constraints C-2, C-4) ·
FC-005 Provider Memory / Bridge / Ownership reports · E:8A validation
reports · E:8B Namespace findings · direct code evidence cited below.

---

## F6-2 Question

Should Provider Memory formally become **ProviderMemoryAdapter** — and if
so, what is the canonical Provider contract, what is the provider surface
boundary, and which provider concerns are valid vs invalid?

## What Exists Today (verified)

Family B is the registry-visible, declaration-configured memory layer
(`chorais/memory/`, per FC-005 Addendum A1):

| Component | File / location | Role |
|---|---|---|
| `MemoryBackend` protocol | `chorais/memory/backend.py` | Uniform **context-free** surface: `retrieve(query, *, top_k, filters)` / `write(entry)` |
| `MemoryEntry` | `chorais/memory/models.py` | Storage record: `id, text, source, timestamp, embedding, metadata` |
| `SQLiteMemoryBackend` / `RedisMemoryBackend` / `QdrantMemoryBackend` | `chorais/memory/backends/` | E:8A-validated providers (durable / hot-shared / vector) |
| Registry participation | `chorais/memory/registry.py` — `register_durable_backend` (L103) / `register_vector_backend` (L124), `capabilities` (L179) | `configuration_requirements` validated at registration (L316–334); `configuration_admission` outcome recorded in metadata extensions (L361) |
| Declaration pathway | `chorais/memory/runtime.py` | `memory_declarations` → admission → hydration → runtime consumption (FC-003B, E:8A-validated) |
| Legacy adapter ABC | `chorais/memory/adapter.py` | Context-carrying `MemoryAdapter` ABC (`MemoryBackendNotFoundError` L33) — the F-8A-1 drift concentration |

## Assessment Against APS-MEM-001

**Should the model formally become ProviderMemoryAdapter? — Yes, with one
boundary correction the position already mandates.**

1. **AP-3 (adopted)** names the membership: SQLite, Redis, Qdrant,
   `MemoryBackend`, Memory Registry — and assigns Provider Memory the
   persistence concerns: persistence, retrieval, namespaces, sharing,
   durability, storage. The code reality matches.
2. **The context-free contract already exists and is the adopted
   standard.** `MemoryBackend.write(entry)` / `retrieve(query, *, top_k,
   filters)` is context-free by signature — exactly what AP-6 adopts
   ("Provider Memory shall remain Context-Free"; "no authority finding
   supports execution-aware providers"). E:8A validated all three
   reference providers through it.
3. **The one correction is the legacy context-carrying `MemoryAdapter`
   ABC** (`chorais/memory/adapter.py`) — a Family-A-shaped, context-
   carrying contract living inside the provider package. It has no
   consumer that ever consumed its context (INV-8B-1 verdict: Historical
   Drift), and it is the drift concentration identified by FC-005. Under
   AP-6 it is **not a valid Provider Memory concern**. Its retirement is
   a protocol change (E:8E scope); architecturally, the canonical Provider
   contract excludes it.
4. **The bridge functions are likewise misplaced** (A1 wrinkle 1):
   `memory_writeback` / `memory_retrieve` live in the provider package
   while receiving `ExecutionContext` — they are *boundary* concerns
   (AP-7), not provider concerns. Their eventual relocation belongs to
   the boundary architecture (ADR-006D), not to a provider-contract
   revision.

## Recommended Canonical Provider Contract (advisory — ADR-006C content)

**Name:** the family is **Provider Memory**; its adapter surface is
**ProviderMemoryAdapter** (the existing registry-resolved
`MemoryBackend` protocol is its contract; the formal name is a contract
label).

**Inside the contract (valid provider concerns):**

| Concern | Basis |
|---|---|
| Context-free write of `MemoryEntry` records | `MemoryBackend.write(entry)`; AP-6 |
| Context-free retrieval (`query`, `top_k`, `filters`) | `MemoryBackend.retrieve`; E:8A-validated |
| Namespace partitioning via declaration configuration | E:8B finding (Redis prefix / Qdrant collection / SQLite db-file); FC-003B hydrated config |
| Registry participation: registration, capabilities, `configuration_requirements`, `configuration_admission` | registry.py L103/L124/L179/L316/L361; FC-004 governance metadata |
| Provenance labelling on records (`source` field; `config_source` retrieval logs) | E:8A observation surfaces |
| Storage semantics owned by the substrate (upsert, durability, partitioning) | Ownership Report |

**Outside the contract (invalid provider concerns — prohibited by adopted
constraints):**

| Concern | Prohibition | Basis |
|---|---|---|
| Consuming `ExecutionContext` / `PersonaRuntimeContext` in any signature or behaviour | Provider Memory remains context-free | C-4, AP-6 |
| Execution lifecycle awareness (replay, hibernation, recovery) | Persistence concern ≠ execution concern | AP-3, AP-10 |
| Governance enforcement beyond admission | Admission owns validation; per-operation governance is Execution Memory's | FC-003A ownership model; AP-9 |
| Cross-execution sharing *policy* | Provider Memory is the sharing *surface*; policy is declared, consumer E:8C | C-2, AP-5; commission non-scope |
| Retention / eviction / TTL policy definition | Consumer: E:8D | Commission non-scope |

## Findings Requiring Architectural Attention (recorded, not repaired)

1. **Legacy context-carrying `MemoryAdapter` ABC** — invalid under the
   adopted position; retirement path runs through the E:8E protocol
   repairs (which must not make providers execution-aware, per APS-MEM-001
   successor inheritance). ADR-006C should record it as explicitly
   outside the canonical contract.
2. **Bridge functions in the provider package** — boundary concerns
   misplaced; routed to ADR-006D.
3. **`MemoryEntry.metadata` is the identity carrier** — structurally ready
   (open dict, round-tripped by every validated provider), populated by
   nothing today (INV-005-1). Identity carriage is ADR-006E content.
4. **Payload-shape divergence** — the writeback path supplies plain dicts,
   not `MemoryEntry`; the canonical provider contract accepts `MemoryEntry`
   only. This is the recorded E:8E repair scope (two-defect bridge hop),
   and ADR-006D's translation responsibility.

## Determination (advisory)

Provider Memory should **formally become ProviderMemoryAdapter**: a
context-free, registry-participating, declaration-configured family whose
canonical contract is the existing `MemoryBackend` protocol over
`MemoryEntry` records, with namespace = declaration configuration, and
with the legacy context-carrying adapter ABC and the embedded bridge
functions explicitly **outside** the contract. Formalisation requires
**no code movement** — it requires an ADR (ADR-006C) adopting the
contract, recording the invalid-concern list, and aligning the machine-
readable registry metadata (already populated) with the documented
surface.

## Acceptance Matrix Coverage

| ID | Requirement | Status |
|---|---|---|
| ARC-2 | Provider architecture assessed | ✅ This report |

**Contract state unchanged:** no implementation authority exercised; no
protocol, runtime-wiring, or code modifications; ADR disposition remains
an authority act.
