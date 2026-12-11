# WSG-D4 — Developer Surface Inventory

> Commission: AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01 (§4, §5; AC-WSG-4)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G execution-package record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DELIVERED

## 0. Realised Developer Surfaces Of Record

Direct repository observation, `lattice/`:

- **Module of record:** `github.com/chorais/lattice` (Go, `go.mod`).
  Core capability packages live under `internal/` (assertion, discovery,
  exchange, fabric, invocation, query, registry, understanding, confidence,
  lens, perspective, journal, provenance, store, topology, absence,
  evolution, reeval, harness, …). Go `internal/` visibility means these
  packages are importable **within the module only**; the external
  developer surface today is therefore the **command instruments**, the
  **contract classes**, and the **documentation corpus** — not a stable
  importable SDK. A public SDK package is a WSG-D5 plan item, not a
  realised surface (stated as observation, not defect).
- **Command instruments** (developer-facing): `lattice` (INV-1), 
  `lattice-exchange`, `lifecycle`, `understanding`, `certify`,
  `conformance`, `reeval`, `registergen`, `absencecheck`, `restartcheck`,
  `fidelitycheck`, `behaviourgen`, `semantic-matrix` (`lattice/cmd/`).
- **Contract layer:** `internal/contract/gen` consumed by demonstration
  CLIs; contract classes carry the `-contract.md` suffix convention
  (Governance Core §9). Ecosystem-side contract suite of record:
  `ecosystem/runtime-contract-suite/` (chorais repo).
- **Store provider SDK:** `internal/store` provider contract
  (`store.go`, IA-01 §14.1 capability model) with realised fs, sqlite,
  postgres providers and provider documentation pattern
  (`docs/providers/postgres.md` — schema, identity, ET-1 duplicate rule,
  silent-adaptation prohibition).
- **Build & developer docs:** `docs/developer-build-guide.md`,
  `docs/providers/`, handoff notes (`docs/WP-05-HANDOFF.md`,
  `docs/WP-06-HANDOFF.md`) — direct observation.
- **Chorais platform-side developer assets (adjacent estate):**
  `chorais/sdk/` and `chorais/cli/` (Python platform CLI with debug,
  governance, registry-inspection and unified-executor surfaces — direct
  observation of `chorais/cli/` inventory). These are platform surfaces,
  not Lattice runtime surfaces; recorded for completeness of the developer
  estate, not claimed as WS-G deliverables.

## 1. Inventory — Developer Surfaces By Stewardship Domain

Status: **REALISED** · **PARTIAL** · **PROPOSED** (same discipline as WSG-D3;
CF-WSG-4 naming discipline applies).

| Domain | Developer surface | Status | Evidence / notes |
|---|---|---|---|
| Lattice (WSG-S1) | Provider extension path (new store class against `store` contract) | **REALISED** | `internal/store` + `docs/providers/postgres.md` pattern |
| Lattice (WSG-S1) | Import/export/query against contract classes | **REALISED** | `cmd/lattice`; contract/gen layer |
| Lattice (WSG-S1) | Public developer SDK package | **PROPOSED** | `internal/` is module-private; SDK extraction is WSG-D5 P2 work |
| Synaptic (WSG-S2) | Relationship-model development surface | **PARTIAL** | relationship packages exist (`internal/topology`, ADR-0118/0119/0139 of record); no developer walkthrough |
| Pathfinder (WSG-S3) | Discovery provider surface (B-8) | **REALISED** | `internal/discovery` + `lattice discovery` |
| Synthesis (WSG-S4) | Perspective/lens authoring & invocation | **PARTIAL** | perspective/lens registry model of record (ADR-0121); invocation guidance binding (CF-WSG-5); authoring walkthrough absent |
| Iceberg (WSG-S5) | Preservation-package tooling | **PROPOSED** | F:12 §6–§9 models of record; no developer tooling |
| RegistryHub (WSG-S6) | Registry generation/inspection | **REALISED** | `cmd/registergen`, `lattice registry`; registry seam (`internal/registryseam`) |
| Governance (WSG-S7) | Evidence-package authoring/reading | **REALISED** | demonstration CLIs emit reproducible evidence packages (EV corpora; `lifecycle`/`understanding` CLIs); zero-grant path discipline (REQ-9-05) |

## 2. Canonical Example Programme (CF-WSG-1..3 — mandatory review items)

The DECOR recognises the canonical-example programme as the
developer-experience backbone and the recognised route to Proof Of
Usability (DECOR-ECOS.F-17 Opportunities; CF-WSG register). Dispositions:

| Item | Definition of record | Disposition in this package |
|---|---|---|
| **CF-WSG-1 EX-CONF** — Confidence Family Canonical Example | Make confidence families understandable to users, operators, developers (ADDENDUM-01 §4 GAP-1; sources CE-D2/CE-D3) | **ADOPTED — SCHEDULED.** Confidence machinery is realised (`internal/confidence`; confidence families are an inherited foundation, R-17-1). Canonical walkthrough to be authored as developer documentation + executable example over realised surfaces; sequenced WSG-D5 P2. Not yet delivered — recorded honestly as open work, never claimed present. |
| **CF-WSG-2 EX-EXCH** — Exchange Canonical Example | Provide the canonical knowledge-exchange walkthrough (ADDENDUM-01 §4 GAP-2) | **ADOPTED — BASIS REALISED, CANONICAL WALKTHROUGH TO BE AUTHORED.** `cmd/lattice-exchange` provides the Model-1 exchange walkthrough behaviour of record (WSF-D7-OD1 P2 realisation, LRV2); the canonical developer walkthrough document + reproducible example is sequenced WSG-D5 P2. |
| **CF-WSG-3 EX-LENS-101** | Canonical explanation of lens behaviour (ADDENDUM-01 §4, proposed; CE-D3) | **ADOPTED — SCHEDULED.** Lens machinery realised (`internal/lens`, `lattice lens`); EX-LENS-101 to be authored with CF-WSG-5 invocation guidance embedded; sequenced WSG-D5 P2. |

No canonical example is claimed delivered. Their delivery is future WS-G
work under serial commissioning (R-17-4).

## 3. Binding Documentation Guidance (CF-WSG-4, CF-WSG-5)

- **CF-WSG-4 Stewardship Naming Guidance (R7):** Iceberg, Synaptic,
  Pathfinder, RegistryHub, Synthesis shall not be presented as runtime
  services unless later realised; correct presentation is Stewardship
  Domains / Lens Families / Knowledge Fabric Concepts
  (ADDENDUM-01 §4; DECOR R-17-6). This disposition restates the rule as
  **binding on every WS-G surface and document produced in this tranche**,
  including WSG-D1/D3 already delivered.
- **CF-WSG-5 Invocation Guidance (GAP-7; source LV-02):** documentation
  must explicitly state that **Lens Conditioning requires the
  multi-perspective execution path**. This disposition makes that a
  **binding requirement on WS-G invocation surfaces and developer
  documentation**; it will be embedded in EX-LENS-101 and any
  perspective/lens surface documentation.

## 4. Developer Workflows (AC-WSG-4)

Workflows a developer can execute today without validation-harness
knowledge (commission §1):

1. **Build the runtime:** per `docs/developer-build-guide.md`; instruments
   via `go run ./cmd/<instrument>` (documented in each main.go header).
2. **Extend storage:** implement the `store` provider contract; follow the
   postgres provider documentation pattern (schema, identity, ET-1, no
   silent adaptation — `docs/providers/postgres.md` §143, §161).
3. **Author and query knowledge:** contract-class documents →
   `lattice import` → `lattice query` (B-9 form or object fast path) →
   `lattice explain` for traceability.
4. **Build an exchange walkthrough:** `lattice-exchange` export/import
   across two participants with steward/agreement references (Model-1).
5. **Read evidence packages:** deterministic, reproducible evidence YAML
   from the demonstration CLIs (`-evidence-out`).

## 5. Runtime Distinction (R-17-5, binding)

Developer documentation produced in this tranche shall present:

```text
Reference Runtime (lrv — clean-room, protected)
    ↓
Operational Runtime (lattice / lattice-exchange instruments)
    ↓
Application Runtime (future user-facing applications — none realised)
```

No Application-Runtime surface is claimed; none exists of record.

## 6. Classification Discipline

- **Facts:** repository inventory citations (`lattice/cmd/`,
  `internal/`, `docs/`); CF definitions (ADDENDUM-01 §4; SUCCESSOR_INPUTS
  register).
- **Inferences:** PARTIAL/PROPOSED status judgements (reasoning stated per
  row); the "SDK not importable externally" observation follows from Go
  `internal/` semantics applied to the observed layout.
- **Assumptions:** none beyond inherited foundations (R-17-1).

**Confidence Score: 85 · Level: HIGH** — every cell cites a locator;
canonical-example statuses are explicitly open, avoiding any
unsatisfied→satisfied upgrade (Governance Core anti-hallucination rule 7).
