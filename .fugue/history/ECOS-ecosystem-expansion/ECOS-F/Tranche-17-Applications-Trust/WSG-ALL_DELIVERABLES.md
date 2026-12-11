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
# WSG-D2 — Storage & Dissemination Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01 (§9–§12)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G execution-package record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DELIVERED

## 0. Inputs Of Record

- **Service Nomenclature & Stewardship Model** (`ECOS-F/shared-understanding/service-nomenclature-and-stewardship-model.md`) — §14 N:3: names do not prescribe deployment or scaling.
- **Distributed Fabric Model** (`.../distributed-fabric-model.md`) — F:10.5 replication model; §10 replication sets; fabric locality (F:10.12); hydration vs replication vs caching; §12 service placement; mesh authority principle (F:10.3).
- **Operational Model** (`.../operational-model.md`) — F:12.3 persistence tiers (1–4); F:12.4 local operational storage; §11 storage tiers (hot/warm/cold/archive/dark); F:12.11 optimisation limits.
- **Knowledge Exchange Model** (`.../knowledge-exchange-model.md`) — F:11.11 exchange modes (Import · Shared Reference · Subscription · Mirror · Federation); F:11.2 governance-first exchange; §15 governance alignment levels.
- **Realised runtime** (direct observation, `lattice/`): store provider contract `internal/store/store.go` (IA-01 §14.1 capability model) with **fs**, **sqlite** (modernc.org/sqlite v1.62.0, `go.mod`), and **postgres** backends (`internal/store/{fs,sqlite,postgres}`; provider documentation `docs/providers/postgres.md`). Reference instrument `lrv` (Protected Programme Asset; single-user, single-runtime, clean-room — ADDENDUM-01 §3).

## 1. Store Classes Against The Stewardship Fabric (commission §9)

| Store class | Nature | Natural fit | Single-owner vs multi-connection |
|---|---|---|---|
| **Filesystem (fs)** | Append-friendly, package-natural, no query engine | Iceberg snapshots/archives/backups (recoverable preservation packages — F:12 §8); local operational storage (F:12.4); exchange payloads; dark-tier records | **Single-owner tolerant** — file-per-artefact with manifest; fits preservation packaging and dissemination payloads |
| **SQLite** | Embedded, transactional, single-writer, zero-op | `lrv` clean-room execution (single-user, single-runtime by definition — ADDENDUM-01 §3); single-node Lattice persistence; local caches; developer surfaces | **Single-owner natural** — exactly one writer per database; wrong shape only where concurrent operational writers exist |
| **Postgres** | Networked, multi-connection, concurrent readers/writers, mature ops | Multi-user operational deployments of Lattice/Synaptic/Synthesis write planes; RegistryHub canonical-definition store; governance decision records at operator scale | **Multi-connection natural** — concurrent governed writers behind one authoritative boundary; already realised as a store provider (`internal/store/postgres`, `docs/providers/postgres.md`) |
| **Future store classes** | Object/blob tiering; mesh-local KV; event streams | Cold/archive tier migration (F:12 §11); subscription event delivery (F:11 §16); wide-area mirrors (F:11 §14 Mirror mode) | Mixed; assessed as candidates only — no assumption adopted (commission §10) |

**Commission §9 question — multi-connection vs single-owner:** some
responsibilities naturally require multi-connection storage (concurrent
operator-facing write planes of Lattice/Synaptic/Synthesis/Governance, and
RegistryHub's definition fan-in); others naturally tolerate single-owner
storage (`lrv`'s clean-room; single-node deployments; Iceberg packages;
local operational storage). This is a *responsibility-property*, not a
store-property: the same provider contract (`store.go`) serves both, and
the realised fs/sqlite/postgres trio already spans the spectrum.

**Where dissemination occurs:** at the exchange/locality boundary, not in
the authoritative store. Disseminated material takes the form of
replication-set copies (F:10 §10), hydrated collections/perspectives
(F:10 §13), local knowledge caches (F:10.5, F:10.12), exchange-mode
deliveries (F:11 §14), and relationship aggregates (F:12 §10) — each
carrying provenance and participating in mesh re-evaluation (F:10 §6).
The authoritative Tier-1 store never *becomes* dissemination.

## 2. Dissemination Vocabulary — Independently Analysed (commission §11)

| Mechanism | Definition of record | Governing model | Integrity consequence |
|---|---|---|---|
| **Replication** | Purposeful copies of exchangeable artefacts (assertions, relationships, engrams, collections) to replica targets, with failure handling | F:10.5; §10 replication sets | Copies remain subordinate; mesh re-evaluation reconciles (F:10 §6) |
| **Caching** | Local operational storage for speed; "does not participate in authoritative knowledge governance" | F:12.4; F:10 §13 cache promotion | Promotion moves a cache into governed participation via placement policy — never silently |
| **Mirroring** | Exchange mode producing full copies of a knowledge estate | F:11 §14 Mirror mode | Mirror is a bounded estate copy; trust/provenance travel with it (F:11 §10) |
| **Dissemination** | The general act of making knowledge/understanding available beyond its authoritative boundary (via any of the above, plus subscriptions) | F:10 §13; F:11 §14–§16 | Every dissemination path is governance-first (F:11.2) |
| **Knowledge transfer** | Governance-approved movement across boundaries (import; shared reference; federation agreements) | F:11 §3 boundary models; F:11.2; §15 alignment levels | Requires governance alignment level ≥ the artefact's policy; bridge-lattice pattern for misaligned estates (F:11 §15) |

**Particular focus answered:** read-heavy services scale independently
via replication + caches + subscription delivery (all read-plane),
**while write-heavy stewardship remains governed** because every write
plane (1) crosses governance first (F:11.2), (2) respects single
authoritative ownership per boundary (F:10.3 mesh authority principle),
and (3) is constrained by F:12.11 — optimisation may never remove
provenance, contradictions, relationships or governance history.

## 3. Storage Questions (commission §12)

**WSG-Q1 — Which services require shared persistence?**
Lattice (Tier-1 authoritative knowledge: assertions, relationships,
collections, governance metadata, provenance, trust metadata — F:12 §4
Tier 1); Governance Framework (decisions/policies); RegistryHub (canonical
definitions consumed fabric-wide — naming model §8). *Inference from
model:* shared means authoritative-and-fan-in — a single authoritative
boundary with many readers, not a shared mutable store.

**WSG-Q2 — Which services can operate from disseminated copies?**
Pathfinder (discovery results Tier-3, regenerable — F:12 §4); discovery
caches and hydrated collections/perspectives (F:10 §13); Synaptic read
plane via relationship aggregates (F:12 §10); engram consumers operating
on subscription-delivered copies (F:11 §7 engram exchange; §16 delivery
levels). Copies must carry provenance/trust and re-enter re-evaluation.

**WSG-Q3 — Which services require strong governance coupling?**
All Tier-1 write planes (Lattice, Governance), destructive operations
(delete/purge — F:12 §13), exchange across boundaries (governance-first —
F:11.2), understanding materialisation where governance policy governs
review outcomes (F:12 §3). Governance coupling is an accepted integrity
mechanism, not overhead to be engineered away.

**WSG-Q4 — Which services naturally scale horizontally?**
Pathfinder (capability-placed, stateless-friendly); Iceberg (lattice-scoped
preservation; meshes coordinate, lattices remain authoritative — F:12 §8);
exchange delivery plane (subscription/federation read-heavy modes); RegistryHub
read plane (definitions are stable and cacheable). Scale-by-mesh applies to
Lattice/Synthesis: more lattices, not bigger stateless replicas (F:10 §3–§5).

**WSG-Q5 — Which services should never be treated as stateless?**
Governance Framework (decision state), Lattice authoritative plane
(Tier-1), Synthesis (Tier-2 materialised understanding + understanding
provenance; regenerated engrams are *not guaranteed identical* — F:12 §4),
Iceberg (preservation catalogues/dark tier). Runtime Tier-4 state (sessions,
traversal, queues — F:12 §4) is the only explicitly transient class.

## 4. Explicit Non-Goal Compliance (commission §10)

- **Postgres everywhere — rejected.** fs and sqlite are of-record realised
  providers with distinct natural fits (§1); `lrv`'s clean-room posture
  depends on single-owner storage (ADDENDUM-01 §3).
- **One storage model — rejected.** The provider contract exists precisely
  to admit per-responsibility storage choice (`store.go`; three realised
  providers).
- **One runtime topology — rejected.** F:10 §8 topology flexibility;
  standalone vs specialised nodes (F:10.2); placement neutrality (F:10 §14).
- **One scaling pattern — rejected.** Scale-by-mesh (authoritative),
  scale-by-dissemination (read plane), scale-by-partitioning
  (lattice-scoped preservation) are three distinct, accepted patterns.

## 5. Classification Discipline

- **Facts:** provider inventory (`lattice/internal/store/{fs,sqlite,postgres}`,
  `docs/providers/postgres.md`, `go.mod` modernc sqlite); model content
  (four models of record, locators cited inline).
- **Inferences:** natural-fit columns of §1; Q1–Q5 groupings; the
  authoritative-store-vs-dissemination boundary claim (§1). Reasoned from
  F:12.3/F:12.4/F:12.11, F:10.5/§13/§14, F:11.2/§14 — no measured workload
  evidence exists; nothing here is a benchmark claim.
- **Assumptions:** none beyond inherited foundations (R-17-1).

**Confidence Score: 85 · Level: HIGH** — explicit multi-source evidence
(models of record agree; realised providers corroborate); no
contradictions surfaced; residual uncertainty limited to
architecture-vs-measurement character of traffic classifications, framed
by the commission as assessment (§8–§12).
# WSG-D3 — Operator Surface Inventory

> Commission: AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01 (§4, §5; AC-WSG-2, AC-WSG-3)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G execution-package record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DELIVERED

## 0. Realised-Surface Evidence Base

Operator surfaces of record (direct repository observation, `lattice/cmd/`):

- **`cmd/lattice`** — the INV-1 entry point of the Scoped Runtime Invocation
  Surface (ECOS-F:6). Subcommands of record: `discovery, assess, propose,
  determine, foundation, query, enumerate, registry, topology, address, node,
  persist, provider, understand, assertion, perspective, lens, engram,
  discover, lookup, trace, verify, inspect, explain, validate, audit,
  diagnostics, doctor, status, export, import, fabric, capabilities`
  (`cmd/lattice/main.go` L46–96). Fail-closed contract: unrealised
  behaviours print `NOT REALISED`; unknown usage exits 2 (L41–44).
- **`cmd/lattice-exchange`** — Model-1 knowledge-exchange fabric CLI
  (LRV2 P2 realisation of WSF-D7-OD1): participant export through the
  Layer-A authority-trust gate into a write-once exchange point; participant
  import with receiver-side gate evaluation, provenance extension and
  governance recording (`cmd/lattice-exchange/main.go` L1–31).
- **`cmd/lifecycle`** — ECOS-F:9:5 governed-lifecycle demonstration CLI
  (trigger → schedule → stimulus → review → projection → progression audit →
  replay; zero-grant paths, REQ-9-05) (`cmd/lifecycle/main.go` L1–17).
- **`cmd/understanding`** — ECOS-F:8:9 Understanding-Artefact lifecycle
  demonstration CLI (create → persist/admit → inspect → resolve →
  trust-consume → replay → use) (`cmd/understanding/main.go` L1–15).
- **`lrv`** — Reference Runtime (Protected Programme Asset, R-17-3). It is
  *not* an operator surface; per R-17-5 documentation distinguishes
  Reference → Operational → Application runtimes.

## 1. Inventory — WSG-S1..S7 Minimum Surfaces

Status vocabulary: **REALISED** (command of record executes the surface) ·
**PARTIAL** (adjacent realised capability; dedicated operator surface
incomplete) · **PROPOSED** (no operator surface of record; plan item in
WSG-D5). A stewardship domain is presented as a domain, never as a runtime
service (CF-WSG-4).

### WSG-S1 Lattice Stewardship (Knowledge Artefacts: assertions / relationships / engrams at base storage level — commission §4)

| Minimum surface | Status | Surface of record |
|---|---|---|
| Knowledge Artefact Import | **REALISED** | `lattice import`; exchange-side import via `lattice-exchange -mode import` |
| Knowledge Artefact Export | **REALISED** | `lattice export`; `lattice-exchange -mode export` (governed, write-once exchange point) |
| Knowledge Artefact Inspection | **REALISED** | `lattice inspect / trace / explain / verify`; `lattice enumerate`; `lattice capabilities` |
| Knowledge Artefact Query | **REALISED** | `lattice query` (B-9 executor + object-query fast path, AC-CLI-14) |
| Knowledge Artefact Lifecycle | **PARTIAL** | `lattice assertion / perspective / lens / engram` lifecycle subcommands; `lifecycle` demonstration CLI (F:9 corpus); full operator lifecycle workflow surfaces remain WSG-D5 work |

### WSG-S2 Synaptic Stewardship

| Minimum surface | Status | Surface of record |
|---|---|---|
| Relationship Inspection | **PARTIAL** | relationship content reachable via `lattice query / inspect / enumerate` at base-storage level; no relationship-dedicated inspection surface |
| Relationship Traversal | **PROPOSED** | internal traversal machinery of record; no operator traversal surface |
| Contradiction Exploration | **PROPOSED** | re-evaluation machinery (`internal/reeval`, F:10 §6 contradiction relationship model); no operator exploration surface |
| Relationship Stewardship | **PROPOSED** | formation/decay/confidence ownership defined (naming model §4); operator surface not realised |

### WSG-S3 Pathfinder Stewardship

| Minimum surface | Status | Surface of record |
|---|---|---|
| Discovery | **REALISED** | `lattice discovery` (B-8 executor); `lattice discover` |
| Navigation | **PARTIAL** | `lattice lookup` + addressable object-query fast path; navigation-as-workflow not yet a surface |
| Path Analysis | **PROPOSED** | F:10/F:12 placement and locality models exist; no operator path-analysis surface |
| Collection Traversal | **PROPOSED** | collection model of record (F:5 `collection-model.md`); no operator traversal surface |

### WSG-S4 Synthesis Stewardship

| Minimum surface | Status | Surface of record |
|---|---|---|
| Understanding Generation | **REALISED** | `lattice understand`; `understanding` demonstration CLI (full Understanding-Artefact lifecycle) |
| Perspective Execution | **PARTIAL** | `lattice perspective` lifecycle subcommand; multi-perspective execution path is invocation-guidance-bound (CF-WSG-5) |
| Lens Execution | **PARTIAL** | `lattice lens` lifecycle subcommand; lens-conditioning invocation guidance must be documented (CF-WSG-5, source LV-02) |
| Composition Review | **PROPOSED** | no operator composition-review surface |

### WSG-S5 Iceberg Stewardship

| Minimum surface | Status | Surface of record |
|---|---|---|
| Snapshot | **PROPOSED** | F:12 §6 snapshot model of record (layered snapshots + manifest); no operator snapshot surface |
| Archive | **PROPOSED** | F:12 §7 archive model of record; no operator archive surface |
| Recovery | **PROPOSED** | F:12 §9 ordered-restoration model of record; `restartcheck` exists as restart verification instrument, not operator recovery |
| Rehydration | **PROPOSED** | F:10 §13 / F:12 §7 rehydration model of record; no operator surface |

### WSG-S6 RegistryHub Stewardship

| Minimum surface | Status | Surface of record |
|---|---|---|
| Family Review | **PARTIAL** | registry family model of record (ADR-0158/ADR-0159 lineage); `registergen` instrument; no family-review operator surface |
| Registry Inspection | **REALISED** | `lattice registry` |
| Registry Administration | **PARTIAL** | registry lifecycle machinery realised; administration surface incomplete |
| Registry Change History | **PROPOSED** | change-history model present in registry records; no operator surface |

### WSG-S7 Governance Framework

| Minimum surface | Status | Surface of record |
|---|---|---|
| Review | **PARTIAL** | governance records route as descriptive data through the certified governance path (REQ-9-05 zero grant paths); operator review surface incomplete |
| Challenge | **PROPOSED** | contradiction/challenge model of record (F:10 §6; F:12 §13); no operator challenge surface |
| Approval | **PROPOSED** | governance decision model of record; no operator approval surface |
| Decision | **PARTIAL** | `internal/determination` machinery of record (`cmd/lattice` imports); operator decision surface incomplete |
| Audit | **REALISED** | `lattice audit`; `lattice validate`; evidence-package outputs across demonstration CLIs |

## 2. Operator Workflows (AC-WSG-3)

Workflows a real operator can execute today, without knowledge of RTM/CEM
or validation harnesses (commission §1):

1. **Knowledge intake:** `lattice import` → `lattice inspect` →
   `lattice query` → `lattice explain` (traceability without tooling knowledge).
2. **Governed exchange:** participant A `lattice-exchange -mode export` →
   participant B `-mode import` (authority-trust gate, provenance extension,
   governance recording) → `lattice inspect` of imported artefacts.
3. **Operational posture:** `lattice status / doctor / diagnostics / audit /
   validate` (health and integrity posture).
4. **Understanding:** `lattice understand` → `understanding` lifecycle
   demonstration → replay (Understand → Replay posture of record).
5. **Runtime selection:** `lattice provider / capabilities / persist` across
   the fs/sqlite/postgres store classes (WSG-D2 §1).

Proposed workflows (Iceberg recovery, Synaptic contradiction exploration,
governance review/approval) are sequenced in WSG-D5 §2 — none is claimed
as usable today.

## 3. Surface Classes Applied (commission §5)

Realised classes: **CLI** (`lattice`, `lattice-exchange`, demonstration
instruments) and **Operator Surface** (status/doctor/diagnostics/audit
family). API / Service Interface / Developer SDK / Administrative Surface
are addressed in WSG-D4–D5; no class is realised merely because it *can* be
created — every realised surface corresponds to an accepted stewardship
responsibility (commission §3).

## 4. Naming And Runtime Discipline (binding)

- All surfaces above are **Operational Runtime instruments**; `lrv` remains
  the Reference Runtime (R-17-2/R-17-5). Future operator documentation must
  carry the three-runtime distinction (ADDENDUM-01 §12).
- Stewardship domains are never described as deployed services (CF-WSG-4);
  "REALISED" above means *an operator command exists*, nothing more
  (Presence ≠ Influence, DISPOSITION-02 §11).

## 5. Classification Discipline

- **Facts:** command inventory and behaviour contracts cited from
  `lattice/cmd/*/main.go` locators; model locators for proposed-surface
  baselines.
- **Inferences:** PARTIAL classifications (adjacent-capability reasoning);
  workflow "usable today" claims rest on documented command contracts, not
  user trials — a usage assessment remains WSG-D6/D5 work.
- **Assumptions:** none beyond inherited foundations (R-17-1).

**Confidence Score: 86 · Level: HIGH** — every status cell is anchored to a
cited command or model locator; no contradictions surfaced; residual
uncertainty is the PARTIAL/PROPOSED boundary judgement, which is stated
with its reasoning per row.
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
# WSG-D5 — Stewardship Service Realisation Plan

> Commission: AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01 (§14 WSG-D5)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G execution-package record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DELIVERED

## 0. Governing Boundaries

- **Stewardship first** (commission §3/§15): a surface is built only where a
  stewardship responsibility of record demands it — never because a
  technical decomposition suggests it (AC-WSG-6).
- **`lrv` protection** (R-17-2/R-17-3; ADDENDUM-01): no plan item below
  alters `lrv` behaviour. Any item that would require behavioural change in
  the reference instrument (LC-1..LC-9) is flagged **AUTHORITY-GATE** and
  stops at the escalation triggers (AT-1..AT-5).
- **Serial commissioning** (R-17-4): each phase below becomes work only
  under its own recorded WS-G commission. This plan sequences; it does not
  pre-authorise.
- **Naming discipline** (CF-WSG-4) and **invocation guidance** (CF-WSG-5)
  bind every artefact produced under this plan.
- **Runtime distinction** (R-17-5): everything built here is Operational
  Runtime; `lrv` remains Reference Runtime; Application Runtime is not
  entered by this plan.

## 1. Phase Structure

### P1 — Assessment & Groundwork (this commission — COMPLETE)

WSG-D1..D7 delivered: independence matrix, storage/dissemination analysis,
operator + developer inventories, this plan, usage assessment, determination.

### P2 — Developer-Experience Backbone (canonical examples & guidance)

The recognised route to Proof Of Usability (DECOR-ECOS.F-17 Opportunities).

| # | Item | Inputs of record | Output |
|---|---|---|---|
| P2-1 | **EX-CONF** — Confidence Family Canonical Example (CF-WSG-1) | `internal/confidence`; confidence families (R-17-1 foundation) | Developer walkthrough doc + executable example over `lattice` surfaces |
| P2-2 | **EX-EXCH** — Exchange Canonical Walkthrough (CF-WSG-2) | `cmd/lattice-exchange` Model-1 behaviour (WSF-D7-OD1 realisation) | Canonical walkthrough: two participants, export → gate → write-once point → import → provenance extension → governance record |
| P2-3 | **EX-LENS-101** — Lens Behaviour Canonical Explanation (CF-WSG-3) | `internal/lens`; `lattice lens`; ADR-0121 | EX-LENS-101 doc, embedding CF-WSG-5 invocation guidance verbatim |
| P2-4 | **Invocation Guidance enforcement** (CF-WSG-5) | LV-02 finding of record | Binding doc rule: Lens Conditioning requires the multi-perspective execution path — embedded in P2-3 and all lens/perspective docs |
| P2-5 | **Public SDK proposal** | `internal/` module-visibility observation (WSG-D4 §0) | ADR-candidate for an exported stable API package — **requires ADR approval gate** (`docs/adr/` protected) |

### P3 — Operator Surface Completion (synaptic · pathfinder · synthesis · registry · governance)

| # | Domain | Items (from WSG-D3 gaps) | Notes |
|---|---|---|---|
| P3-1 | Synaptic | relationship inspection/traversal surfaces; contradiction exploration (read-plane first, per WSG-D1 row 2) | Relationship aggregates (F:12 §10) as the read-scale mechanism |
| P3-2 | Pathfinder | navigation & collection traversal workflows; path analysis (Tier-3 state only) | Independently scalable — safe parallel track (WSG-D1 row 3) |
| P3-3 | Synthesis | composition review surface; multi-perspective execution workflow docs | CF-WSG-5 guidance embedded in every surface |
| P3-4 | RegistryHub | family review; administration; change-history surfaces | Registry family model of record (ADR-0158/0159 lineage) |
| P3-5 | Governance | review / challenge / approval / decision operator surfaces | Zero-grant discipline (REQ-9-05) maintained; decision surfaces route as descriptive data through the certified governance path |

### P4 — Preservation Surfaces (Iceberg)

Snapshot, archive, recovery, rehydration operator surfaces over the F:12
§6–§9 models of record. Order within phase follows the recovery sequence
(F:12 §9). **Governance-coupled by design:** destructive operations remain
policy-driven; AI-controlled delete stays "Not Recommended" absent explicit
governance approval (F:12 §13). Iceberg is lattice-scoped — surfaces must
preserve that boundary (WSG-D2 Q4/Q5).

### P5 — Service Interfaces & APIs (justified deferral until here)

Service Interface / API / Administrative Surface classes (commission §5)
are **deferred with justification** (commission §4 permits "unless
explicitly justified otherwise"): the realised runtime exposes
stewardship capability through the library + instrument layer; stable
multi-tenant service interfaces presuppose WS-S trust fabric decisions
(CF-WSS-1..2 — WS-S territory) and the storage-posture decisions this
package records (WSG-D2). Deferral is a sequencing judgement, not a gap.

## 2. Sequencing Rationale

- **Read-plane before write-plane:** P3 leads with read-heavy, independent
  domains (Synaptic reads, Pathfinder) where independent scaling is safe
  (WSG-D1 §2), before governance-coupled write surfaces (P3-5, P4).
- **Developer experience before operator breadth:** P2 canonical examples
  make existing realised surfaces usable without harness knowledge — the
  cheapest measurable usability gain (commission §1).
- **Preservation last:** Iceberg surfaces depend on the maturity of the
  artefact surfaces they preserve, and are the most governance-coupled.

## 3. Authority Gates Register

| Gate | Trigger | Consequence |
|---|---|---|
| AG-1 | Any P2–P5 item requires `lrv` behavioural change | Stop; Authority act required (LC-1..LC-9; ADDENDUM-01 §6) |
| AG-2 | P2-5 SDK extraction | ADR approval gate (`docs/adr/` protected; Governance Core §9) |
| AG-3 | Any item would alter replayability / traceability / evidence lineage / governance | AT-5 escalation (ADDENDUM-01 §8) |
| AG-4 | Service-interface realisation (P5) | Requires WS-S trust-fabric posture (CF-WSS-1..2) + fresh WS-G commission |
| AG-5 | Absence-preservation operationalisation or any OPENING-01 §9 candidate surfaces in P4 | Candidates, not pre-approved — Authority act required (ADDENDUM-01 §9) |

## 4. Acceptance Hooks

Each phase inherits commission §13 acceptance criteria; phase closure under
R-17-4 will require measurable demonstration (DECOR Exit expectations):
surface inventories re-statused (WSG-D3/D4 pattern), workflows executed
without RTM/CEM/harness knowledge (commission §1), and CF-WSG register
items re-dispositioned — no item silently disappears.

## 5. Classification Discipline

- **Facts:** P1 complete (this package); realised-surface inventory
  (WSG-D3/D4); model baselines for all P3/P4 items.
- **Inferences:** phase ordering and the P5 deferral justification —
  reasoned from WSG-D1 independence findings, WSG-D2 storage posture and
  CF-WSS routing of record; not authority decisions.
- **Assumptions:** none beyond inherited foundations (R-17-1).

**Confidence Score: 83 · Level: HIGH** — grounded in delivered
assessments and accepted models; sequencing and deferral judgements are
labelled inferences; nothing pre-authorised (R-17-4 preserved).
# WSG-D6 — Usage & Workflow Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01 (§14 WSG-D6; §1 primary question)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G execution-package record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DELIVERED

## 0. The Question Assessed

> Can users, operators, developers and applications use the realised system
> **without requiring knowledge of RTM, CEM, Verification Packs or
> Validation Harnesses** to achieve useful outcomes? (commission §1)

Charter core principle of record (AUTHORITY-ECOS-F-16-WS-G-CHARTER-01):
a user should be able to **Import · Query · Replay · Recover · Inspect ·
Govern** knowledge without direct interaction with validation tooling.

## 1. Persona Assessments

### Operator (honest posture: USABLE CORE / EDGES OPEN)

- **Usable today (evidence: WSG-D3 §2):** intake workflow
  (`import → inspect → query → explain`), governed exchange between two
  participants (`lattice-exchange` export/import), operational posture
  (`status / doctor / diagnostics / audit / validate`), understanding
  generation and replay, runtime/store selection across fs/sqlite/postgres.
- **Not yet usable:** preservation workflows (snapshot/archive/recovery/
  rehydration — proposed), contradiction exploration, lifecycle-as-workflow
  beyond lifecycle subcommands. None claimed usable (WSG-D3 statuses).
- **Harness independence:** the operator workflows above are command-level;
  no RTM/CEM/verification-pack knowledge appears in any command contract
  (WSG-D3 §0–§2 evidence). **Fact-supported for the usable core.**

### Developer (honest posture: USABLE CORE / SDK GAP)

- **Usable today (evidence: WSG-D4 §4):** build, provider extension
  (documented pattern), knowledge authoring → import → query → explain,
  exchange walkthrough, evidence-package reading.
- **Gaps:** no public SDK package (`internal/` module visibility — WSG-D4
  §0); canonical examples (EX-CONF, EX-EXCH walkthrough doc, EX-LENS-101)
  not yet authored — the developer-experience backbone is scheduled
  (WSG-D5 P2), not delivered.

### User / applications (honest posture: NOT YET)

- No user-facing application or application-runtime surface exists of
  record (WSG-D4 §5 — Application Runtime: none realised). This is the
  honest edge of Proof Of Usability: users reach the fabric only through
  operator/developer instruments today.

## 2. Charter Workflow Coverage

| Charter verb | Coverage | Evidence |
|---|---|---|
| Import | **Covered** | `lattice import`; `lattice-exchange -mode import` |
| Query | **Covered** | `lattice query` (B-9 + object fast path) |
| Replay | **Covered (instruments)** | replay across demonstration CLIs and evidence packages; `lrv` remains the Reference replay instrument (R-17-2) |
| Inspect | **Covered** | `inspect / trace / explain / verify / enumerate / capabilities` |
| Govern | **Partial** | governance routes as descriptive data (REQ-9-05); review/challenge/approval surfaces proposed (WSG-D3 WSG-S7) |
| Recover | **Not yet** | F:12 §9 model of record; operator recovery surface proposed (WSG-D5 P4) |

## 3. Usability Friction Register

| # | Friction | Severity | Addressed by |
|---|---|---|---|
| F-1 | Canonical examples absent — new developers must read instrument headers | Medium | WSG-D5 P2 (EX-CONF/EX-EXCH/EX-LENS-101) |
| F-2 | No public SDK — integrators must shell out to CLIs | Medium | WSG-D5 P2-5 (ADR-gated) |
| F-3 | Preservation workflows unsurfaced — recovery is model-only | High (for operational adoption) | WSG-D5 P4 |
| F-4 | Governance surfaces read-only-adjacent (challenge/approval absent) | Medium | WSG-D5 P3-5 |
| F-5 | Three-runtime distinction must be taught (Reference/Operational/Application) | Low (documentation task, accepted discipline) | R-17-5 doc structure; P2 examples embed it |

## 4. Determination Against The Primary Question

**Inference (stated as such):** for the operator and developer personas,
the answer to the commission's primary question is **yes for the realised
core** — import, query, inspect, exchange, understanding, replay and
posture are achievable through documented commands without validation-
tooling knowledge. It is **no, honestly, for**: preservation/recovery as
operator workflow, governance interaction surfaces, and any user-facing
application. This is the Presence ≠ Influence discipline applied to
usability: the usable surface is exactly what exists, no more
(DISPOSITION-02 §11).

**No usability claim is made here as "proven"** — Proof Of Usability for
the tranche requires measurable demonstration under serial commissioning
(R-17-4; DECOR Exit expectations). This assessment establishes the
baseline posture and the friction register that the demonstration will
need to close.

## 5. Classification Discipline

- **Facts:** command contracts (WSG-D3/D4 citations); charter verb list;
  CF-WSG statuses.
- **Inferences:** persona postures and the §4 determination — reasoned
  strictly from realised-surface evidence; no user trials were conducted
  (none exist of record); the word "usable" is bounded to
  documented-command achievability.
- **Assumptions:** none beyond inherited foundations (R-17-1).

**Confidence Score: 82 · Level: HIGH** — every usability claim is anchored
to a cited command of record or explicitly marked not-realised; the
assessment avoids both overclaiming and false modesty by tying each
posture to the WSG-D3/D4 status discipline.
# WSG-D7 — WS-G Determination Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01 (§14 WSG-D7)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G execution-package record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DELIVERED
> Commission receipt: act filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01.md`

## 1. Deliverable Index (commission §14)

| ID | Deliverable | Record |
|---|---|---|
| WSG-D1 | Service Independence Matrix | `WSG-D1-SERVICE-INDEPENDENCE-MATRIX.md` (this directory) |
| WSG-D2 | Storage & Dissemination Analysis | `WSG-D2-STORAGE-AND-DISSEMINATION-ANALYSIS.md` |
| WSG-D3 | Operator Surface Inventory | `WSG-D3-OPERATOR-SURFACE-INVENTORY.md` |
| WSG-D4 | Developer Surface Inventory | `WSG-D4-DEVELOPER-SURFACE-INVENTORY.md` |
| WSG-D5 | Stewardship Service Realisation Plan | `WSG-D5-STEWARDSHIP-SERVICE-REALISATION-PLAN.md` |
| WSG-D6 | Usage & Workflow Assessment | `WSG-D6-USAGE-AND-WORKFLOW-ASSESSMENT.md` |
| WSG-D7 | WS-G Determination Report | this record |

## 2. Acceptance Criteria (commission §13)

| AC | Requirement | Verdict | Basis |
|---|---|---|---|
| AC-WSG-1 | Every stewardship service mapped | **MET** | WSG-D1 §1 — all seven domains of record mapped with evidence |
| AC-WSG-2 | Every stewardship service owns at least one operational surface | **MET (with honest status)** | WSG-D3 §1 — each domain holds ≥1 REALISED or PARTIAL surface with a named command/adjacent capability of record; PROPOSED gaps declared, none silently claimed |
| AC-WSG-3 | Operator workflows defined | **MET** | WSG-D3 §2 (five executable workflows) + WSG-D6 §1 operator posture |
| AC-WSG-4 | Developer workflows defined | **MET** | WSG-D4 §4 (five executable workflows) |
| AC-WSG-5 | Service boundaries justified | **MET** | WSG-D1 §1 rows cite naming-model responsibility principles; boundaries = ownership, not deployment (naming model §14) |
| AC-WSG-6 | No service exists solely because of technical decomposition | **MET** | Every realised surface maps to a stewardship responsibility of record (WSG-D3 §3); P5 deferral justified rather than built (WSG-D5 §1 P5) |
| AC-WSG-7 | Storage responsibilities identified | **MET** | WSG-D2 §1 store-class fits; §3 WSG-Q1/Q5 |
| AC-WSG-8 | Dissemination responsibilities identified | **MET** | WSG-D2 §2 five-mechanism distinction; §3 WSG-Q2 |
| AC-WSG-9 | Independent scaling characteristics documented | **MET** | WSG-D1 §1 column + §2 answer; WSG-D2 WSG-Q4 |
| AC-WSG-10 | Independent reviewer can explain why each stewardship service exists | **MET** | WSG-D1 rows 1–7 each carry the domain's principle of record (naming model §3–§9); WSG-D5 §0 bars non-stewardship surfaces |

## 3. Initial Architectural Assessment (commission §8) — Summary

IA-1..IA-7 assessed in WSG-D1 §3 (Discovery, Knowledge, Exchange,
Governance, Recovery, Registry, Understanding). Headline: discovery and
preservation scale independently; exchange scales as a governed
read/delivery plane; knowledge/understanding/governance are authoritative
and never stateless. Storage posture: fs/sqlite/postgres span the
single-owner ↔ multi-connection spectrum; dissemination occurs at the
exchange/locality boundary, never in the authoritative store (WSG-D2 §1).
Non-goals respected: no postgres-everywhere / one-model / one-topology /
one-scaling assumption adopted (WSG-D2 §4).

## 4. Mandatory Carry-Forward Review (R-17-6; OPENING-01 §12)

### 4.1 CF-WSG register (this workstream — full disposition)

| Item | Disposition | Where bound |
|---|---|---|
| CF-WSG-1 EX-CONF | **ADOPTED — SCHEDULED** (P2-1); not claimed delivered | WSG-D4 §2; WSG-D5 §1 |
| CF-WSG-2 EX-EXCH | **ADOPTED — BASIS REALISED** (lattice-exchange Model-1), canonical walkthrough scheduled (P2-2) | WSG-D4 §2; WSG-D5 §1 |
| CF-WSG-3 EX-LENS-101 | **ADOPTED — SCHEDULED** (P2-3) | WSG-D4 §2; WSG-D5 §1 |
| CF-WSG-4 Stewardship Naming Guidance | **ADOPTED — BINDING NOW** on every WS-G surface and document in this tranche | WSG-D1 §0; WSG-D3 §1/§4; WSG-D4 §3; WSG-D5 §0 |
| CF-WSG-5 Invocation Guidance | **ADOPTED — BINDING NOW**; lens conditioning ↔ multi-perspective execution path stated as doc requirement | WSG-D4 §3; WSG-D5 P2-4 |

### 4.2 Non-disappearance of the remaining register (no item silently disappears)

| Item(s) | Disposition |
|---|---|
| CF-LRV2-1..3 (Discovery Influence Differential · Relationship Influence Differential · Future Lens Expansion) | **Re-affirmed routed to future LRV2 scope** — not WS-G work (DECOR-ECOS.F-17 Routed DECOR Items); no action taken here |
| CF-WSS-1 Trust Fabric · CF-WSS-2 Identity/Keys/Secrets | **Routed to T17-W2 WS-S** of record; this package consumes them only as WS-S dependency inputs (WSG-D5 AG-4); no WS-S work performed |
| DP-1..DP-6 documentation-preservation obligations (Lens Behaviour · Perspective Conditioning · Knowledge Evolution · Governed Knowledge Transfer · Operational Recovery · Governed Runtime Behaviour) | **ADOPTED — BINDING on WS-G documentation work**: every P2–P5 documentation artefact must preserve these behaviours explicitly; Lens Behaviour/Conditioning additionally carry CF-WSG-5 |

## 5. Determination

The WS-G execution package under AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01
is **COMPLETE against its stated scope** (§§7–14): the commission asked
for assessment, analysis, inventory and plan — all delivered, acceptance
criteria §13 all MET. The commission did not authorise surface
construction beyond this package; execution proceeds per WSG-D5 phases
under serial commissioning (R-17-4).

**Stewardship-answer posture (commission §15):** every realised and
planned surface is derived from a named stewardship responsibility —
knowledge, meaning-between-knowledge, discovery, understanding,
preservation, registry, governance — and none from technical convenience.

**Confidence Score: 85 · Level: HIGH** — verdicts are citation-anchored
across the seven deliverables; known open edges (SDK, preservation
surfaces, governance interaction surfaces, canonical examples) are
recorded as open work, never upgraded to satisfied (Governance Core
anti-hallucination rule 7).

## 6. Risks & Next Authority Decision Points

1. **Authority friction risk** (DECOR Risks): P4 preservation surfaces and
   any `lrv`-adjacent need stop at AG-1/AG-3 gates — Authority acts, not
   workarounds.
2. **Naming/trust risk** (DECOR Risks): CF-WSG-4 is now binding on all
   produced surfaces; drift would create a false trust posture — flagged
   for every future WS-G commission.
3. **Next commissions (Authority's to issue, R-17-4):** P2 canonical-
   example package; P3 operator-surface package(s); P4 preservation
   package; P5 only after WS-S trust-fabric posture (AG-4).
4. **WS-S dependency:** CF-WSS-1..2 remain unstarted — recorded, not
   absorbed.
