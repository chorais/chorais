# ECOS-E-FC-006 — Registry Boundary Report

**Work Unit:** ECOS-E-FC-006 — Execution Memory and Persistence Boundary Architecture
**Assessment Area:** F6-5 Registry Boundary
**Tranche:** ECOS-E
**Classification:** Architecture Assessment — recommendations only; ADR disposition reserved to authority
**Authority:** figurativelycthulhu

Consumes (normative): APS-MEM-001 (AP-9, AP-3; constraints C-2, C-5, C-6) ·
FC-005 Provider Memory Report (registry relationship, MEM-2) · E:8A
validation evidence · ADR-0097 (RegistryHub Architectural Role), ADR-0098
(Semantic Resolution Participation Model) · direct code evidence cited
below.

---

## F6-5 Questions

Which concerns participate in registry negotiation? Which concerns are
runtime-owned? Should execution persistence use registry selection?

## What Exists Today (verified)

**Provider Memory is the only memory layer visible to the registry.**

| Fact | Evidence |
|---|---|
| Memory providers register through the registry hub via `MemoryRegistry.register_durable_backend` / `register_vector_backend` | `chorais/memory/registry.py` L103/L124 |
| Registration validates `configuration_requirements` and records `configuration_admission` in metadata extensions | registry.py L316–361; FC-004B GI-3 alignment; E:8A REG-3/REG-5 |
| Capabilities are exposed per provider (`capabilities(name)` → `MemoryCapabilities`) | registry.py L179 |
| Declaration-driven resolution feeds the persona/scena path (`memory_declarations` → registry → admission → hydration → `memory_retrieve`/`memory_writeback` backend resolution) | FC-003B; E:8A-validated |
| Execution Memory never touches the registry: Family A is bootstrap-wired (`InMemoryBackend → DefaultMemoryAdapter → DefaultStageExecutor`, `run_chord.py` L666–674) with zero imports from `chorais.memory` and no registry interaction | Addendum A1 A1.1 |

The estate's resolution model is governed by ratified ADR-0097 (RegistryHub
architectural role) and ADR-0098 (participation model across seventeen
lifecycle stages). Nothing in those ADRs is disturbed by APS-MEM-001:
memory providers are ordinary registry participants; Execution Memory was
never a participant.

## Assessment Against APS-MEM-001

**Which concerns participate in registry negotiation?**

| Concern | Participates? | Basis |
|---|---|---|
| Provider registration, capabilities, requirements/admission metadata | **Yes** — unchanged | C-2; AP-3; E:8A-validated; ADR-0097/0098 baseline |
| Declaration-driven provider selection for the persona/scena memory path | **Yes** — unchanged | FC-003B; E:8A |
| Execution Memory (adapter, scope store, buffer, governance enforcer) | **No — prohibited** | C-5, AP-9 |
| Future PersistentExecutionMemory facilities | **No — prohibited as registry participants** | C-5, AP-9, AP-10 |
| Boundary layer (ADR-006D subject) | **No** — the boundary is not a provider and negotiates nothing | AP-7 |

**Which concerns are runtime-owned (never negotiated)?**

| Concern | Owner | Basis |
|---|---|---|
| Scope vocabulary and per-operation governance | Execution Memory / governance enforcer | AP-2; FC-003A ownership model |
| Bootstrap wiring of the execution memory stack | Runtime bootstrap | `run_chord.py` L666–674 |
| Recovery, hibernation, restoration, replay of execution state | Runtime + governance — "a governance and runtime concern… not an interchangeable provider concern" | AP-9 (verbatim) |
| The boundary (promotion/translation/attribution) | The Memory Boundary itself | AP-7 |

**Should execution persistence use registry selection?**

**No — with one precisely-bounded nuance.**

1. **The facility must not be registry-selected.** AP-9 (verbatim):
   Execution Memory shall not "Become a Memory Provider. Participate in
   Provider Negotiation. Depend on Registry Selection." A future
   PersistentExecutionMemory / snapshot / recovery / hibernation store is
   an Execution Memory facility (AP-10) and therefore a runtime-owned
   construct — its storage target is chosen by runtime/governance
   configuration, not by registry negotiation.
2. **The nuance — substrate reuse is permitted and is not participation.**
   C-6 (adopted): "Execution Memory may persist through Provider Memory."
   Where an execution-persistence facility writes through an
   already-registered provider (e.g. a SQLite or Redis backend), it uses
   the provider as a **substrate**, exactly as the persona/scena bridge
   does — it does not become a registry participant, does not appear in
   capability negotiation, and does not make the provider execution-aware
   (AP-6 holds: the boundary absorbs execution context; the provider sees
   only `MemoryEntry` + configuration). The distinction is:

   | | Registry participant (prohibited for execution memory) | Substrate use (permitted by C-6) |
   |---|---|---|
   | Appears in capability negotiation | Yes | No |
   | Selected by declaration/resolution | Yes | No — runtime/governance-configured |
   | Consumes execution context | — | No (boundary-mediated, AP-6) |
   | Ownership of lifecycle | Registry/declaration pathway | Runtime + boundary |

   This nuance is the ADR-006D/ADR-006E interface with E:8D: ECOS-E:8D
   inherits "persistent execution memory is a valid architectural
   direction; execution persistence remains distinct from provider
   ownership" (APS-MEM-001 successor inheritance) — this report supplies
   the registry-side meaning of that distinction.

**Existing ADR disposition:** ADR-0097 and ADR-0098 require **no revision**
— the participation model already treats memory providers as ordinary
participants and contains nothing that executes memory through the
registry. The FC-006 registry finding is a *clarification at the memory
boundary*, best recorded in the new ADRs (006D), not a change to the
resolution corpus.

## Determination (advisory)

The registry boundary is **already correct in code and requires
formalisation, not change**: Provider Memory participates in registry
negotiation (unchanged); Execution Memory, the boundary, and any future
execution-persistence facilities are runtime-owned and excluded from
negotiation (C-5/AP-9); execution persistence may use registry-selected
providers as substrates through the boundary (C-6) without itself ever
being a registry participant. This should be recorded in ADR-006D.

## Acceptance Matrix Coverage

| ID | Requirement | Status |
|---|---|---|
| ARC-4 | Registry relationship assessed | ✅ This report |

**Contract state unchanged:** no implementation authority exercised; no
ADR-0097/0098 modifications; ADR disposition remains an authority act.
