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
