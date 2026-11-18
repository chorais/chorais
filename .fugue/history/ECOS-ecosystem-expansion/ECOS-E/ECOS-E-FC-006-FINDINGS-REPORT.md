# ECOS-E-FC-006 — Findings Report

**Work Unit:** ECOS-E-FC-006 — Execution Memory and Persistence Boundary Architecture
**Deliverable:** Final Determination + ADR Candidate Package disposition guidance
**Tranche:** ECOS-E
**Classification:** Architecture Assessment — final determination is advisory; ADR ratification is an authority act
**Authority:** figurativelycthulhu

Companion reports: Execution Memory Architecture (F6-1), Provider Memory
Architecture (F6-2), Boundary Architecture (F6-3), Execution Persistence
(F6-4), Registry Boundary (F6-5).

**Normative input consumed:** APS-MEM-001 (AP-1…AP-10; constraints
C-1…C-6) — treated as authority throughout; no position reopened.

---

## Final Determination (advisory)

**What architecture should implement the adopted Execution Memory /
Provider Memory separation model?**

A **three-surface architecture**: two family contracts plus an owned
boundary — none requiring code movement to formalise, all requiring ADR
ratification to become authoritative.

```
┌──────────────────────────────────────────────────────────────┐
│ EXECUTION MEMORY (runtime-owned; private; C-1, AP-2, AP-4)   │
│ ExecutionMemoryAdapter contract:                             │
│   scope-keyed ops · governance-first · context-VALIDATING    │
│   (never context-persisting) · bootstrap-wired               │
│   buffer + scope store + enforcer + stage-executor surface   │
│   NOT a registry participant (C-5, AP-9)                     │
└──────────────────────┬───────────────────────────────────────┘
                       │  promotion · persistence · restoration
                       │  replay · attribution · identity carriage
                       │  translation (dict ⇄ MemoryEntry)
┌──────────────────────▼───────────────────────────────────────┐
│ MEMORY BOUNDARY (first-class; owned by neither family;       │
│ AP-7) — execution-aware on the execution side, emits ONLY    │
│ context-free provider calls on the provider side             │
│ NOT a registry participant; owns no policy                   │
└──────────────────────┬───────────────────────────────────────┘
                       │  write(MemoryEntry) / retrieve(query)
┌──────────────────────▼───────────────────────────────────────┐
│ PROVIDER MEMORY (persistence-owned; shareable; C-2, AP-3)    │
│ ProviderMemoryAdapter contract:                              │
│   context-free (C-4, AP-6) · MemoryEntry records ·           │
│   namespace = declaration config · registry-participating    │
│   (configuration_requirements / configuration_admission)     │
└──────────────────────────────────────────────────────────────┘
```

**Key determinations:**

1. **Formalisation, not construction.** Both family contracts already
   exist in code and match the adopted authority position exactly
   (verified: protocols, wiring, location, import topology). What is
   missing is *authority*: no ADR names the contracts, and no component
   owns the boundary.
2. **The boundary is the only genuinely new surface.** It does not exist
   today (no owner, misplaced bridge code, blocked hops, stubbed
   persistent queue, transient-only restoration). AP-7 makes it
   first-class; this assessment determines its responsibilities, its
   direction-of-knowledge rule (execution-aware in, context-free out),
   its non-responsibilities, and its registry stance.
3. **The registry boundary is already correct.** Providers participate;
   execution memory, the boundary, and future execution-persistence
   facilities do not — with the precisely-bounded nuance that execution
   persistence may *use* registry-selected providers as substrates
   (C-6) without being a participant (AP-9). ADR-0097/0098 need no
   revision.
4. **Identity carriage is the keystone.** The carrier
   (`MemoryEntry.metadata`) and both identities (`request_id`
   execution-unique; `correlation_id` replay-deterministic) exist; the
   mechanism is missing. Attribution via the boundary converts accidental
   duplication into the adopted controlled duplication and is the
   enabling condition for replay-from-persistence.
5. **Execution persistence is a valid first-class direction** (AP-10),
   framed here (runtime-owned, substrate-through-boundary, attributed)
   with behavioural policy deliberately left to ECOS-E:8D.

## ADR Candidate Package — Disposition Guidance (advisory)

Five candidates produced in `.fugue/work/adr-candidates/` (corpus numbers
reserved per CM-1; highest existing corpus ADR = 0106; uniqueness against
existing candidates verified — directory was empty):

| FC-006 ID | Candidate | Recommendation | One-line basis |
|---|---|---|---|
| ADR-006A Memory Layer Separation | `CAND-0107-memory-layer-separation.md` | **CREATE** | Formalises the adopted position as the architectural record; evidence-complete; no existing corpus ADR covers it |
| ADR-006B Execution Memory Contract | `CAND-0108-execution-memory-contract.md` | **CREATE** | Adopts the existing protocols as canonical; records exclusions and family-explicit naming (resolves the recorded name-collision defect root) |
| ADR-006C Provider Memory Contract | `CAND-0109-provider-memory-contract.md` | **CREATE** | Adopts the context-free protocol as canonical; records the legacy ABC and bridge functions as outside the contract |
| ADR-006D Memory Boundary Layer | `CAND-0110-memory-boundary-layer.md` | **CREATE** | Creates the only missing surface; defines repair destination and shape for the two recorded bridge defects without performing repairs |
| ADR-006E Identity Carriage Model | `CAND-0111-identity-carriage-model.md` | **CREATE** | Supplies the missing carriage mechanism design on the existing carrier; enables attribution, isolation, and replay |

**Pairing note:** CAND-0110 and CAND-0111 are deliberately co-dependent —
the boundary without carriage cannot attribute; carriage without the
boundary remains unrealised. They are recommended for ratification as a
pair. CAND-0107 is the umbrella under which 0108–0111 sit.

**Ratification sequence recommended (advisory):** 006A → (006B + 006C) →
(006D + 006E).

**Explicit non-authorisations honoured:** no F-8A-1 repair, no payload
repair, no boundary implementation, no protocol modification, no runtime
wiring change, no sharing/namespace/retention/lifecycle policy definition,
no ADR-0097/0098 modification, no docs/adr writes (candidates live in
`.fugue/work/adr-candidates/` per the ratified candidate baseline;
disposition is recorded only by external authority).

## Acceptance Matrix — Complete

| ID | Requirement | Status | Evidence |
|---|---|---|---|
| ARC-1 | Execution architecture assessed | ✅ | Execution Memory Architecture Report |
| ARC-2 | Provider architecture assessed | ✅ | Provider Memory Architecture Report |
| ARC-3 | Boundary architecture assessed | ✅ | Boundary Architecture Report |
| ARC-4 | Registry relationship assessed | ✅ | Registry Boundary Report |
| ARC-5 | Persistence architecture assessed | ✅ | Execution Persistence Report |
| ADR-1 | ADR-006A produced | ✅ | CAND-0107 |
| ADR-2 | ADR-006B produced | ✅ | CAND-0108 |
| ADR-3 | ADR-006C produced | ✅ | CAND-0109 |
| ADR-4 | ADR-006D produced | ✅ | CAND-0110 |
| ADR-5 | ADR-006E produced | ✅ | CAND-0111 |
| AUTH-1 | APS-MEM-001 consumed | ✅ | Every report consumes AP-x/C-x; cited throughout |
| AUTH-2 | Authority constraints honoured | ✅ | Non-authorisations listed above; no implementation acts |
| AUTH-3 | No authority position reopened | ✅ | All five decisions *implement* AP-1…AP-10; none reassess them |
| AUTH-4 | ADR recommendations produced | ✅ | Disposition guidance table (all CREATE) |
| AUTH-5 | ADR disposition guidance produced | ✅ | Pairing + ratification sequence above |

## Success Criteria Check

- Architecture implied by APS-MEM-001 fully understood → the three-surface
  model + five contract/boundary/identity determinations.
- Future relationship between Execution Memory, Provider Memory, and
  Boundary Persistence documented → five reports + five candidates.
- ADR decisions ready for authority ratification → ratification-ready
  package with pairing and sequence guidance.

## Successor Inheritance

- **ECOS-E:8C** (composition/sharing): inherits the three-surface model,
  the exclusions (sharing/namespace policy live here, not in contracts or
  boundary), the dual-identity model, and the declared-surface
  requirement for scena/persona attribution.
- **ECOS-E:8D** (lifecycle/persistence): inherits the execution-persistence
  frame (runtime-owned facilities; substrate-through-boundary; attributed
  records; what-survives table) as the behavioural-definition substrate.
- **ECOS-E:8E** (operational behaviour): inherits the repair destination —
  the two recorded bridge defects repair *as boundary translation*
  (CAND-0110), with identity carriage per CAND-0111 — and the prohibition
  that repairs must not make providers execution-aware.
- **ECOS-E:9 / E:10**: inherit the family-contract vocabulary for
  capability negotiation and substrate/versioning surfaces.

**Contract state unchanged:** no implementation authority exercised; no
protocol, runtime-wiring, or corpus-ADR modifications; ADR ratification
and concern closure remain authority acts awaiting the Authority.
