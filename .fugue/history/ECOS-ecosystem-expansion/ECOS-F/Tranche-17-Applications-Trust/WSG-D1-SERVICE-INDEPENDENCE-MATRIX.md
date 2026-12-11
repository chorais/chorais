# WSG-D1 — Service Independence Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01 (§7)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G execution-package record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DELIVERED

## 0. Scope Statement And Naming Discipline

This matrix evaluates the seven stewardship domains of record — Lattice,
Synaptic, Pathfinder, Synthesis, Iceberg, RegistryHub, Governance
Framework — as defined by the authoritative naming convention
(`ECOS-F/shared-understanding/service-nomenclature-and-stewardship-model.md`
§2–§9). Per CF-WSG-4 (ADDENDUM-01 to COVERAGE-ENRICHMENT-02-DISPOSITION-01,
§4 R7; DECOR R-17-6), these are presented as **stewardship domains**, not
runtime services. The realised runtime of record is the Go `lattice`
repository (reference instrument `lrv`, Protected Programme Asset,
R-17-2/R-17-3) plus its command instruments (`cmd/lattice`, `cmd/lattice-exchange`,
`cmd/certify`, `cmd/conformance`, `cmd/reeval`, `cmd/lifecycle`,
`cmd/understanding`, `cmd/registergen`, `cmd/absencecheck`,
`cmd/restartcheck`, `cmd/fidelitycheck`, `cmd/behaviourgen`,
`cmd/semantic-matrix` — direct repository observation, `lattice/cmd/`).
No stewardship domain name is claimed here as a deployed runtime service
(Presence ≠ Influence; DISPOSITION-02 §11).

Per the naming model §14 (Finding N:3): "Service names establish
responsibility boundaries but do not prescribe deployment, implementation
or scaling models." This matrix therefore assesses scaling characteristics
of the **responsibilities**, with the realised store-provider layer
(`lattice/internal/store/{fs,sqlite,postgres}` — direct observation) as
the deployment-grounding evidence.

## 1. Independence Matrix

Legend: RH = read-heavy · WH = write-heavy · S = stateful.
Independently Scalable (Ind. Scale): Yes / Constrained / No.
Evidence locators cite the shared-understanding models and repository facts.

| # | Service (stewardship domain) | RH | WH | S | Ind. Scale | Dependency Risk |
|---|---|---|---|---|---|---|
| 1 | **Lattice** — Knowledge Stewardship | Moderate | **High** (assertion/relationship/engram/collection lifecycle writes) | **Yes** (Tier-1 authoritative knowledge must persist; F:12 §4) | **Constrained** — horizontally via lattices/mesh, never as stateless replicas; authoritative boundary per lattice | **Low** — others depend on it; it depends on none (naming model §10: Lattice ↔ Synaptic only for knowledge/meaning pairing) |
| 2 | **Synaptic** — Relationship Stewardship | **High** (traversal, inspection, contradiction exploration) | Moderate (formation, decay, confidence updates) | **Yes** (relationships are Tier-1 persisted; F:12 §4 Tier 1 "Relationships") | **Constrained** — read paths scale via dissemination; write paths stay coupled to Lattice knowledge ownership | **Medium** — bidirectional coupling with Lattice (knowledge ↔ meaning); aggregates may offload reads (F:12 §10 relationship aggregates) |
| 3 | **Pathfinder** — Discovery Stewardship | **Very high** (sessions, traversal, navigation) | Low (session/candidate writes; discovery results are Tier-3 optional persistence, F:12 §4 Tier 3) | Partial (Tier-3 discovery state; runtime Tier-4 sessions need not survive restart) | **Yes** — discovery placement is node-capability driven (F:10 §12 "Discovery Placement"; discovery results regenerable) | **Low** — depends on Lattice/Synaptic/Synthesis reads; nothing depends on Pathfinder for integrity (naming model §5: "Pathfinder finds knowledge... does not create knowledge") |
| 4 | **Synthesis** — Understanding Stewardship | Moderate (perspective/lens evaluation reads registries + knowledge) | **High** (engram generation/refresh; understanding provenance Tier-2) | **Yes** (engrams Tier-2 should persist; regeneration non-identical, F:12 §4 Tier 2) | **Constrained** — understanding placement is locality-sensitive (F:10 §12 "Understanding Placement"; F10-OQ6 open); write-heavy work is governance-coupled | **Medium** — depends on Lattice, Synaptic, RegistryHub (naming model §10 Understanding Fabric) |
| 5 | **Iceberg** — Preservation Stewardship | Moderate (recovery/rehydration reads) | Moderate (snapshot/archive/backup writes) | **Yes** (snapshots, archives, backups, dark tier) | **Yes** — lattice-scoped preservation boundary (F:12 §8 "Backups are lattice-scoped"); meshes coordinate but lattices remain authoritative | **Low** — consumes preservation content; no fabric integrity dependency on its availability at read time |
| 6 | **RegistryHub** — Registry Stewardship | **High** (canonical definitions consumed by all services; naming model §8) | Low (definition/registration writes; change history append) | **Yes** (perspectives, lenses, goals, strategies, capabilities, registrations) | **Yes (read side)** — canonical definitions are stable, cacheable, disseminable; write side is low-volume and governance-gated | **Medium** — definition-consumption fan-in: unavailability degrades understanding/discovery capability resolution, not knowledge integrity |
| 7 | **Governance Framework** — Governance Stewardship | Moderate (review/audit reads) | Low-moderate (decisions, policy states) | **Yes** (governance decisions, policies, trust, RBAC — Tier-1 metadata; F:12 §4) | **No (as a stateless scale-out)** — "Governance determines what may occur" (naming model §9); governance-first exchange requires authoritative decision state (F:11 §4) | **High (by design)** — every governed write path is governance-coupled; this coupling is the programme's accepted integrity mechanism, not a defect |

## 2. Commission §6 Question — Answer

**Which services may scale independently without affecting understanding
integrity?**

- **Cleanest independent scaling:** Pathfinder (read-heavy, Tier-3/Tier-4
  state, regenerable results) and Iceberg (lattice-scoped, authoritative
  backup boundary preserved under scale-out).
- **Independent at the read plane, governed at the write plane:**
  RegistryHub (disseminate canonical definitions; gate definition writes)
  and Synaptic (relationship aggregates for direct retrieval — F:12 §10 —
  while formation/decay stay owned).
- **Never independently scalable as stateless services:** Lattice
  (Tier-1 authoritative knowledge — scale is achieved by *more lattices*
  in a mesh, F:10 §3–§5, not by replicating one lattice's authority),
  Synthesis (Tier-2 materialised understanding; regeneration is not
  identity-preserving, F:12 §4), Governance Framework (governance-first
  exchange, F:11 §4).

**Understanding-integrity effect analysis** (inference, grounded):
understanding integrity is preserved under independent scaling when
(1) Tier-1 artefacts remain single-authoritative per lattice (F:12 §4;
F:10 §6 mesh authority principle), (2) disseminated copies carry
provenance/trust and participate in mesh re-evaluation (F:10 §6; F:11 §10),
and (3) governance decision state is not fanned out as independent
authority. Rows 1, 4, 7 are constrained exactly by these conditions.

## 3. Initial Architectural Assessment Areas (commission §8)

| Area | Stewardship mapping | Independence finding |
|---|---|---|
| IA-1 Discovery Services | Pathfinder | Independently scalable read plane; Tier-3 state; placement by capability (F:10 §12) |
| IA-2 Knowledge Services | Lattice (+Synaptic storage edge) | Authoritative, stateful; scale via mesh topology, not replica fan-out (F:10 §3–§5) |
| IA-3 Exchange Services | F:11 boundary models; realised `cmd/lattice-exchange` | Exchange is governance-first (F:11 §4); dissemination-heavy, low-authority; scales as read/delivery plane |
| IA-4 Governance Services | Governance Framework | Strongest coupling by design; never stateless; decision state authoritative |
| IA-5 Recovery Services | Iceberg (+ F:12 §9 recovery sequence) | Lattice-scoped; ordered restoration (assertions → relationships → collections → engrams → governance → exchange → operational); scales per-lattice |
| IA-6 Registry Services | RegistryHub | Canonical-definition dissemination with governed writes; read-side cacheable |
| IA-7 Understanding Services | Synthesis | Tier-2 materialisation; regeneration permitted, never silently identical; locality-sensitive (F10-OQ6 open question of record) |

## 4. Classification Discipline

- **Facts** — model content (four models of record) and repository
  observations (`lattice/cmd/`, `lattice/internal/store/`, `lrv` roles).
- **Inferences** — every RH/WH/Ind.-Scale cell; reasoned from persistence
  tiers (F:12 §4), exchange modes (F:11 §14), placement model (F:10 §12)
  and the naming model's responsibility principles. No load measurements
  exist; cells are architectural classifications, not benchmarks.
- **Assumptions** — none required beyond the inherited foundations
  (R-17-1); load-profile classification is stated as architecture, not
  measured behaviour.

**Confidence Score: 84 · Level: HIGH** — direct evidence: four models of
record + realised runtime inventory; no contradictions surfaced; residual
uncertainty is the inference-from-architecture nature of traffic
classifications, which the commission itself frames as architectural
assessment (§8 "assessment areas"), not measurement.
