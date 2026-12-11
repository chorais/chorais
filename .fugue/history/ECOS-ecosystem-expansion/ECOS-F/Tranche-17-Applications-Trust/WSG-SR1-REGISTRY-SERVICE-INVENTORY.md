# WSG-SR1 — Registry Service Inventory

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§13 WSG-SR1; §5 RegistryHub clarification; §6 Phase-1 scope)
> Workstream: T17-W1 WS-G · Programme: ECOS-F:17 · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Companion deliverables: WSG-SR2 (command model) · WSG-SR3 (surface matrix) · WSG-SR4 (scaling) · WSG-SR5 (storage) · WSG-SR6 (authority boundary) · WSG-SR7 (determination).
> Evidence discipline: **Fact** = verified against realised code / accepted doctrine; **Inference** = derived; **Assumption** = declared posture. Confidence HIGH (~88%).

## 1. RegistryHub clarification honoured (commission §5)

**RegistryHub is a local steward of registry functionality, not the Registry.**
The Registry as a whole remains defined by the accepted registry-architecture
chain — ADR-0151 (Identity Model), ADR-0152 (Addressability), ADR-0153
(Resolution Model), ADR-0154 (Resolution Overlay Reconciliation), ADR-0155
(Federation Architecture), ADR-0156 (Discovery Model), ADR-0157 (Trust &
Provenance), ADR-0158 (Family Governance), ADR-0159 (Family Federation) — and
the associated accepted registry estates. RegistryHub is a **Runtime
Realisation** of Registry Capabilities, never a replacement for Registry
Architecture (commission §5; ADR-0153 is layered doctrine, not amended).

## 2. Realised registry capability inventory (Fact)

The registry capability plane already exists as a realised, accepted surface
(ECOS-F:14:1 WS-14-A; `internal/registry`):

| Capability | Realisation of record | Doctrine base |
|---|---|---|
| Governed meaning-plane admission | `registry.New(store)` constructs the registry over the certified repository layer in Registry Mode: RM-1 register-revision conformance (RegisterRevision = 18, sourced never invented), RM-2 declared class membership; a refused operation leaves the estate byte-identical (INV-11-5) | ADR-0147 REG-1; RM-1/RM-2/RM-3/RM-4/RM-5 |
| Enumerate (per class, with tombstone/retired posture) | `RegistryView.Enumerate` — CLI `registry enumerate` · SDK `Registry.Enumerate` | RM-11 posture disclosure |
| Search (class/pattern/state selectors) | `RegistryView.Search` — CLI `registry search` · SDK `Registry.Search` | F14-1-D5 |
| Query (one reference → state, tip, retired-by, tombstone-for, document) | `RegistryView.Query` — CLI `registry query` · SDK `Registry.Query` | ADR-0152 addressability |
| Validate (conditions-never-records; nothing admitted) | `RegistryView.Validate` — CLI `registry validate` · SDK `Registry.Validate` | RM-10 posture of record |
| Reconcile (read-only divergence report) | `RegistryView.Reconcile` — CLI `registry reconcile` · SDK `Registry.Reconcile` | ADR-0154 overlay reconciliation |
| Export (tombstones included; dissemination source) | `RegistryView.Export` — CLI `registry export` · SDK `Registry.Export` | F14-1-D5; F:11 §14 |
| Audit (posture disclosure RM-11) | `RegistryView.Audit` — CLI `registry audit` · SDK `Registry.Audit` | RM-11 |
| Families (five declared families AUTHORITY/IDENTITY/TOPOLOGY/CAPABILITY/ROUTING with mechanically sourced class scopes) | `registry.Families()` / `FamilyClasses` / `FamilyOf` / `Registry.Family(f)` — CLI `registry families [-family F]` · SDK `Families()` / `FamilyClasses()` / `Registry(family)` facade | ADR-0158/0159; REG-6/7/8 (families own nothing, grant nothing, transfer nothing) |
| Family-scoped views | `FamilyRegistry` — scoping constrains classes, never the operation set | REG-6/7 |
| Tip resolution at query | `Query` resolves a reference to its tip without materialising stale documents; read-time resolution against primary truth, registry holds no mutable state (SI-1 single-node posture) | ADR-0153 resolution doctrine |

**Fact:** every registry operation is fail-closed — refusals and non-conformant
reports exit non-zero with a `REGISTRY: FAIL` banner and never synthesise success
(`cmd/lattice/registry.go:3–7`).

## 3. Phase-1 minimum-scope mapping (commission §6)

| Commission scope item | Inventory realization | Status |
|---|---|---|
| Registry Discovery | search/enumerate over declared classes + ADR-0156 discovery doctrine (registry-estate discovery remains doctrine-side; not a Phase-1 write concern) | Realised (read plane) |
| Registry Inspection | query detail + audit posture + enumerate posture lines (ACTIVE/RETIRED/TOMBSTONE) | Realised (read plane) |
| Registry Query | `query` on CLI + SDK | Realised |
| Registry Family Discovery | `families` + family scopes (REG-17 mechanically sourced) | Realised |
| Registry Resolution | **Partially realised**: Query resolves to tip per ADR-0153; a distinct `registry resolve` semantic (single-classification, fail-closed, silent-fallback-eliminated per ADR-0153 RG-1..RG-5 regimes) is *defined* in WSG-SR2 and awaits Phase-1 implementation disposition | Defined, not yet commanded |
| Registry Validation | `validate` (conditions-never-records) | Realised |

## 4. Explicit Phase-1 exclusions (commission §6)

**Not in scope, not inventoried as service responsibilities:** Registry Authority,
Registry Governance, Registry Federation, Registry Trust, Registry Write APIs.
These remain doctrine-side concerns of the ADR-0151..0159 chain and future
gated work (OUTCOME-C service APIs behind AG-4/WS-S). **Fact:** the realised SDK
registry facade is read-only by construction (`TestSDKRegistryReadOnlyByConstruction`),
and registry writes exist only as CLI steward acts (`registry create/update/remove`
through Registry Mode admission).

## 5. Stewardship derivation (commission §2)

**Fact:** every inventoried capability derives from an accepted stewardship
responsibility — RegistryHub stewardship (WSG-D3/D5 of record): Family Review,
Registry Inspection, Registry Administration, Registry Change History (the last
being write/governance-side, hence future). No capability was invented because
technology made it possible; the inventory is a faithful disclosure of accepted
F14-1 capabilities, re-expressed as service duties.

**Inference:** RegistryHub's service boundary is therefore *serving and
stewarding* registry reads, family discovery, validation and resolution —
while the Registry (architecture + estates) remains the authority (AR-5
determination in WSG-SR6).
