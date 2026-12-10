# WSF-D1 — Service Inventory

**Programme:** ECOS-F:16 Operationalisation, Applications & Successor Validation
**Workstream:** T16-W1 WS-F (Service Fabric, Stewardship & Operational Understanding Foundation)
**Phase:** WSF-P1 — Service Inventory & Stewardship Foundation
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §6 WSF-P1
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Nature:** design inventory derived from Tier-1 shared-understanding inputs; no code or estate mutation; no commits (G-12).

## 1. Purpose & Authority

This inventory answers the commission's WSF-P1 core question — *Why does each service exist?* — and establishes service identity, ownership, stewardship and governance for operational Lattice components before any technical implementation concerns (commission §4, §6; ruling R-16-5 §5).

Governing ruling R-16-5 (commission §5, verbatim):

> Service Boundaries must be justified by governance or knowledge-flow requirements, not merely by technical preference. … Service creation must answer: What knowledge does it steward? What governance responsibility does it carry? What understanding responsibility does it carry? — before technical implementation concerns.

Every service in this inventory carries an R-16-5 justification block. Per AC-WSF-14, no service is admitted on technical decomposition alone.

## 2. Inputs

| ID | Artefact | Locator basis |
|---|---|---|
| NOM | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/service-nomenclature-and-stewardship-model.md` | §§2–14 |
| DFM | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/distributed-fabric-model.md` (F:10) | §3 System Boundaries; §4 Capability Model; §5 Minimum Capability Definitions; §6 Authoritative Knowledge Model |
| KEM | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-exchange-model.md` (F:11) | §3 Boundary Models; §4 Governance First Exchange |
| OPM | `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/operational-model.md` (F:12) | §14 Operational Governance |
| ADD | `AUTHORITY-ECOS-F-16-WS-F-ADDENDUM-01.md` (filed at `ECOS-F/`) | §4 Service Stewardship Model; §10 Non-Goals |
| F:15 acceptance | `AUTHORITY-ECOS-F-15-LRV-S13-DISPOSITION-01.md` (filed at `ECOS-F/`) | LATTICE REALISED WITH CARRIED ITEMS; CAN-1..12 canonical corpus of record |

## 3. Two-Level Decomposition (KNOWN)

WS-F operates at two distinct stewardship levels. These are reconciled here because the Tier-1 inputs name services at both levels and the distinction is load-bearing for everything downstream.

**Level E — Ecosystem fabrics** (peer services of the ecosystem; DFM §3 F:10.1):

| Fabric | Responsibility | Answers |
|---|---|---|
| Lattice | Knowledge Fabric | What is known? What is believed? What is understood? How is knowledge connected? (DFM §3 Lattice) |
| Chorais | Execution Fabric | What should be executed? (DFM §3 Chorais) |
| Abyss | Content Fabric | What content exists? (DFM §3 Abyss) |
| Governance Framework | Authority Fabric | What is permitted? (DFM §3 Governance Framework) |
| RegistryHub | Registry Fabric | What definitions exist? (DFM §3 RegistryHub) |
| Surarti | Mesh Fabric | How do distributed fabrics cooperate? (DFM §3 Surarti) |

Finding of record: "Lattice is a peer fabric within the Chorais ecosystem. Lattice is not a subsystem of Chorais" (DFM §3 F:10.1 Finding).

**Level K — Knowledge-Fabric internal services** (stewardship boundaries within the Knowledge Fabric; NOM §2 Knowledge Fabric Stewardship Map; DFM §4 F:10.2 Fabric Services):

| Service | Stewardship Responsibility | DFM capability class |
|---|---|---|
| Lattice (Knowledge Stewardship) | Knowledge Stewardship — assertions, collections, lifecycle, persistence, authority, provenance, fact status, classification (NOM §3) | Knowledge Stewardship (DFM §5) |
| Synaptic | Relationship Stewardship (NOM §4) | Synaptic (DFM §5) |
| Pathfinder | Discovery Stewardship (NOM §5) | Discovery (DFM §5) |
| Synthesis | Understanding Stewardship (NOM §6) | Understanding (DFM §5) |
| Iceberg | Preservation Stewardship (NOM §7) | — (operational; OPM §§6–9) |
| RegistryHub | Registry Stewardship (NOM §8) | — (ecosystem fabric per DFM §3) |
| Governance Framework | Governance Stewardship (NOM §9) | — (ecosystem fabric per DFM §3) |
| Mesh Re-Evaluation | Knowledge reconciliation, confidence reassessment, relationship re-evaluation, governance escalation, engram review suggestion (DFM §5 Mesh Re-Evaluation) | Mesh Re-Evaluation (DFM §5) |

**Terminology reconciliation (KNOWN, stated to prevent downstream ambiguity):** NOM names Synaptic, Pathfinder, Synthesis as peer stewardship services of the Knowledge Fabric; DFM §4 lists Synaptic, Discovery, Understanding as *fabric services operating upon managed artefacts inside Lattice* (F:10.2). These are the same conceptual boundaries described at different abstraction levels: NOM establishes *responsibility ownership*; DFM establishes *node capability advertisement* ("Lattice Nodes advertise capabilities rather than roles" — F:10.2 Finding). NOM §14 (Finding N:3) confirms service names "do not prescribe deployment, implementation or scaling models". This inventory therefore records stewardship ownership (NOM) and capability advertisement (DFM) as two views of one decomposition, and does not treat the difference as contradiction.

## 4. Service Inventory — R-16-5 Justification

Each entry answers the three R-16-5 questions before any technical concern.

### 4.1 Lattice — Knowledge Stewardship (Level K)

- **Exists because (knowledge-flow):** authoritative knowledge requires a single stewardship point that owns assertions, relationships, engrams and collections as managed artefacts (DFM §4 Managed Artefacts; NOM §3 Owns). Without it, knowledge has no owner, no lifecycle and no provenance of record.
- **What knowledge it stewards:** assertions, relationships, engrams, collections; knowledge lifecycle; provenance; fact status; knowledge classification (NOM §3; DFM §5 Knowledge Stewardship).
- **Governance responsibility it carries:** maintains governance metadata on authoritative artefacts (OPM §4 Tier 1 lists Governance Metadata, Provenance, Trust Metadata as must-persist Tier-1); enforces its authority boundary — Lattice owns knowledge, not meaning between knowledge (NOM §3 Principle).
- **Understanding responsibility it carries:** stores and persists Engrams as Tier-2 materialised understanding (OPM §4 Tier 2); Lattice does not generate understanding (that is Synthesis).
- **Not technical decomposition because:** the boundary is a semantic one — "Lattice owns knowledge. Lattice does not own meaning between knowledge" (NOM §3) — separating knowledge stewardship from interpretation, not splitting a codebase.

### 4.2 Synaptic — Relationship Stewardship (Level K)

- **Exists because (knowledge-flow):** meaning between knowledge (relationships, their confidence, decay and contradiction) requires its own stewardship so that relationship formation and evaluation can evolve independently of knowledge content (NOM §4; NOM §10 Knowledge Fabric pair Lattice ↔ Synaptic).
- **What knowledge it stewards:** relationship formation, discovery, classification, confidence, strength, decay, contradiction, lifecycle (NOM §4 Owns); relationship creation/maintenance/traversal/evaluation capabilities (DFM §5 Synaptic).
- **Governance responsibility it carries:** relationship contradiction is surfaced rather than silently corrected (DFM §6 Contradiction Relationship Model — candidate relationship types Contradicts/Challenges/Supports/Corroborates/Supersedes/Refines); relationship confidence feeds mesh re-evaluation.
- **Understanding responsibility it carries:** supplies the relational substrate understanding consumes; owns no understanding itself (NOM §4 Principle: "Synaptic owns meaning between knowledge. Synaptic does not own knowledge").

### 4.3 Pathfinder — Discovery Stewardship (Level K)

- **Exists because (knowledge-flow):** traversal, navigation and candidate identification require a steward that finds knowledge without creating it — preserving the evidence chain from discovery context to understanding (NOM §5; DFM §5 Discovery: discovery requests, sessions, activation chains, discovery trees, materialised discovery).
- **What knowledge it stewards:** discovery sessions, knowledge traversal/navigation/exploration, candidate identification, collection navigation, discovery context (NOM §5). Discovery results and candidate sets are Tier-3 operational knowledge, optional persistence (OPM §4 Tier 3).
- **Governance responsibility it carries:** cross-boundary discovery is "a governance-controlled capability rather than a networking capability" (KEM §8 F:11.6 Finding) — Pathfinder enforces the authorisation/trust/visibility/federation-agreement gate on every traversal that crosses a boundary.
- **Understanding responsibility it carries:** provides the candidate substrate Synthesis consumes; creates no knowledge (NOM §5 Principle).

### 4.4 Synthesis — Understanding Stewardship (Level K)

- **Exists because (governance):** understanding formation is the programme's core capability and must remain distinct from knowledge authority — "Synthesis transforms knowledge into understanding. Synthesis does not create authoritative facts" (NOM §6). This separation is the architectural guarantee that understanding never masquerades as knowledge (F:15 accepted foundation: Understanding distinct from authority).
- **What knowledge it stewards:** understanding artefacts, perspective evaluation, lens evaluation, reasoning, engram generation/refresh, understanding provenance (NOM §6).
- **Governance responsibility it carries:** understanding provenance of record; requires access to AI providers (DFM §5 Understanding) and therefore carries the provider-governance boundary (closed model set per ADDENDUM-05 governance of record, F:15).
- **Understanding responsibility it carries:** the entire understanding pipeline of record — perspective conditioning, lens application, reasoning goal execution, engram creation (DFM §5 Understanding; F:15 accepted foundations: Perspective Conditioning, Knowledge Evolution).

### 4.5 Iceberg — Preservation Stewardship (Level K)

- **Exists because (governance + knowledge-flow):** preservation through time (snapshots, archives, backups, recovery, retention, dark tier) is a governed operational discipline distinct from knowledge semantics — "Iceberg preserves knowledge through time. Iceberg does not own knowledge semantics" (NOM §7). OPM §2 foundational principles (Prefer Archive Over Deletion; Prefer Recovery Over Recreation) can only be honoured by a dedicated steward.
- **What knowledge it stewards:** snapshots, archives, backups, recovery, rehydration, retention, dark tier, preservation catalogues (NOM §7); backup composition per OPM §8.
- **Governance responsibility it carries:** destructive operations (delete assertion, delete engram, delete archive, purge snapshot) are governed operations, not knowledge operations (OPM §14 Destructive Operations); AI-controlled delete is "Not Recommended" without explicit governance approval (OPM §14); dark tier preserves proof of deletion, not deleted knowledge (OPM §11).
- **Understanding responsibility it carries:** preserves engrams, derivation instructions and understanding snapshots (OPM §4 Tier 2; OPM §6 Engram Snapshot) so understanding survives operational interruption.
- **X-6 linkage:** preservation-estate custody (DECOR X-6, adopted from SUCCESSOR_INPUTS.md §3) is owned by this stewardship boundary.

### 4.6 RegistryHub — Registry Stewardship (Level E + K consumer)

- **Exists because (knowledge-flow):** perspectives, lenses, goals, strategies, capabilities and registrations are canonical definitions consumed by all Knowledge Fabric services — a single registry prevents divergent per-service vocabularies (NOM §8; DFM §3 RegistryHub).
- **What knowledge it stewards:** perspectives, lenses, goals, strategies, capabilities, registrations, definitions (NOM §8); providers and governance objects per DFM §3.
- **Governance responsibility it carries:** canonical-definition authority; registration is the governance ingress for new perspectives/lenses/strategies (NOM §9 Principle: "Governance determines what may occur. Services determine how it occurs").
- **Understanding responsibility it carries:** supplies the perspective/lens/strategy vocabulary Synthesis consumes (NOM §10 Understanding Fabric: Synthesis ↔ RegistryHub).
- **F:15 linkage:** RegistryHub clarification recorded at ECOS-F part1-final-02-registryhub-clarification.md (programme record).

### 4.7 Governance Framework — Governance Stewardship (Level E)

- **Exists because (governance):** trust, authority, visibility, permissions, policies, promotion and challenge must exist *outside* the services they govern — the separation of governance from understanding is a Tranche-15 accepted foundation and the reason governance survives operationalisation (NOM §9; DFM §3 Governance Framework).
- **What knowledge it stewards:** governance decisions, policies, trust metadata (NOM §9; KEM §4 Governance First Exchange).
- **Governance responsibility it carries:** total by design — "Governance determines what may occur. Services determine how it occurs" (NOM §9).
- **Understanding responsibility it carries:** none directly; it constrains understanding exchange (KEM §4: governance alignment is a prerequisite for federation, subscription and exchange).

### 4.8 Mesh Re-Evaluation (Level K capability)

- **Exists because (knowledge-flow + governance):** knowledge arriving across boundaries (or evolving inside one) must be reconciled against local understanding — accepted / enriched / contradictory / governance-review / understanding-review outcomes (DFM §6 Mesh Re-Evaluation Pipeline; KEM §12 Exchange Re-Evaluation). Without a steward, cross-lattice drift would silently fragment understanding.
- **What knowledge it stewards:** re-evaluation outcomes and contradiction relationships; it proposes, it does not decide (DFM §6 Governance Escalation; "Understanding Re-Evaluation" suggests engram review).
- **Governance responsibility it carries:** governance escalation is its explicit capability (DFM §5 Mesh Re-Evaluation) — contradictions and conflicts route to governance rather than being auto-resolved.
- **Understanding responsibility it carries:** engram review suggestion and confidence re-evaluation (DFM §5).
- **Inventory note (INFERRED, disclosed):** NOM §2 does not name Mesh Re-Evaluation in the stewardship map; DFM §5 defines it as a distinct capability class and DFM §6 defines a "Candidate Service Model" for it. Recorded as a capability with a candidate service model, not yet a named stewardship service — elevation to a named service is an open decision (§6).

## 5. Capability Ownership Matrix

| Capability | Owning service | Source |
|---|---|---|
| Assertion stewardship | Lattice (Knowledge Stewardship) | DFM §5 Knowledge Stewardship; NOM §3 |
| Relationship creation/maintenance/traversal/evaluation | Synaptic | DFM §5 Synaptic |
| Relationship confidence/decay/contradiction | Synaptic | NOM §4 |
| Discovery requests/sessions/trees/materialised discovery | Pathfinder | DFM §5 Discovery; NOM §5 |
| Cross-boundary discovery authorisation | Pathfinder + Governance Framework | KEM §8 F:11.6 |
| Perspective interpretation, lens application, reasoning goals, engram creation | Synthesis | DFM §5 Understanding; NOM §6 |
| Engram refresh | Synthesis | NOM §6 |
| Engram persistence (Tier 2) | Lattice + Iceberg | OPM §4 Tier 2; OPM §6 |
| Snapshots / archives / backups / restore / rehydrate | Iceberg | OPM §§6–9; NOM §7 |
| Dark tier | Iceberg | OPM §11 |
| Canonical definitions (perspectives, lenses, strategies, capabilities) | RegistryHub | NOM §8; DFM §3 |
| Trust, RBAC, classification, retention/exchange/federation policies | Governance Framework | NOM §9 |
| Knowledge reconciliation, confidence reassessment, governance escalation, engram review suggestion | Mesh Re-Evaluation | DFM §5 |
| Mesh node discovery, capability discovery, fabric connectivity | Surarti | DFM §3 |
| Execution (assemblies, stages, personas, provider orchestration) | Chorais | DFM §3 |
| Content identity/storage/addressability | Abyss | DFM §3 |

## 6. Governance Ownership Matrix

| Governance responsibility | Owner | Enforced by | Source |
|---|---|---|---|
| What is permitted (authority) | Governance Framework | all services | NOM §9; DFM §3 |
| Exchange eligibility (governance alignment) | Governance Framework | Lattice exchange surface | KEM §4 F:11.2 |
| Trust levels & provenance preservation | Governance Framework | exchange path | KEM §10 F:11.8; §18 F:11.15 |
| Subscription authorisation (pull never bypasses authorisation) | Governance Framework | subscription lifecycle | KEM §16 F:11.13 |
| Destructive operations approval | Governance Framework | Iceberg | OPM §14 |
| AI-controlled archive/delete authority | Governance Framework (policy-driven) | Iceberg / Synthesis | OPM §14 |
| Knowledge-classification & visibility | Governance Framework | Lattice | DFM §3; KEM §6 F:11.4 |
| Retention policy | Governance Framework | Iceberg | NOM §9; OPM §11 |
| Understanding ≠ authority boundary | Governance Framework (guarantor) | Synthesis | F:15 accepted foundation; NOM §6 |
| Governance escalation on contradiction | Governance Framework (receiver) | Mesh Re-Evaluation | DFM §5, §6 |

## 7. Implementation Status (implementation honesty — Execution Standards §7)

| Service | Status | Basis |
|---|---|---|
| Lattice (Knowledge Stewardship, Synaptic, Pathfinder, Synthesis capabilities) | REALISED (clean-room, single runtime) | F:15 acceptance: 37/37 capabilities, LATTICE REALISED WITH CARRIED ITEMS (`AUTHORITY-ECOS-F-15-LRV-S13-DISPOSITION-01.md`); realised in `lattice/` repo (Makefile; `cmd/lrv`; `tests/`) |
| Iceberg (preservation stewardship as independent service) | ACCEPTED CONCEPTUAL BOUNDARY — preservation operations realised inside the runtime (OPM-based), not yet an independent service | NOM §7; OPM §§6–9 |
| RegistryHub | ACCEPTED CONCEPTUAL BOUNDARY — registry seam validated in runtime (`tests/registry_*`), not yet an independent service | lattice repo `tests/registry_integration_test.go`, `tests/registry_seam_validation_test.go` |
| Governance Framework (independent service) | ACCEPTED CONCEPTUAL BOUNDARY — governance realised as runtime machinery (WS-E governance decision machinery, F:15), not yet an independent service | F:15 S13 ledger §A7+ |
| Mesh Re-Evaluation (independent service) | ACCEPTED CANDIDATE MODEL (DFM §6 "Candidate Service Model") | DFM §6 |
| Surarti / Abyss / Chorais (as independent fabrics) | ACCEPTED CONCEPTUAL BOUNDARIES — outside WS-F realisation scope; referenced for interaction contracts | DFM §3 |

This status column is the honest baseline WS-F builds from: the fabric begins as a *realised single runtime with accepted conceptual service boundaries*, and WSF-P3..P5 define how those boundaries become operational services without reopening Tranche-15 questions (ADDENDUM §8).

## 8. Open Decisions

| ID | Decision | Options | Decision authority |
|---|---|---|---|
| WSF-D1-OD1 | Elevate Mesh Re-Evaluation to a named stewardship service in the NOM map (amending NOM is an authority act — accepted artefact) | (a) elevate at acceptance of this pack; (b) retain as capability + candidate service model; (c) defer to WSF-P3 topology outcome | ECOS Authority |
| WSF-D1-OD2 | Whether Iceberg/RegistryHub/Governance-Framework independence enters WSF-P5 reference fabric as separate deployables or remains in-runtime stewardship with advertised boundaries | (a) in-runtime stewardship, advertised boundaries (minimal fabric); (b) separate deployables (full fabric) | ECOS Authority (consumed at WSF-P5/D7 disposition) |

## 9. AC Traceability (contributions)

- AC-WSF-1 (named service boundaries defined) — §3, §4.
- AC-WSF-11/12/13/14 (steward, governance model, justified existence, no tech-decomposition) — §4 R-16-5 blocks, §6.
- AC-WSF-2/3 groundwork — Capability (§5) and Governance (§6) ownership matrices; full matrices in WSF-D2.
# WSF-D2 — Stewardship Matrix

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P1 (second output)
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §6 WSF-P1 · **Addendum:** AUTHORITY-ECOS-F-16-WS-F-ADDENDUM-01 §4
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Inputs:** WSF-D1 (same directory); NOM §§2–14; DFM §3, §4; KEM §3, §4; ADD §4 — locators as in WSF-D1 §2.

## 1. Purpose

The ADDENDUM (§4) requires the service model to answer, without ambiguity, four questions per capability:

```
Who owns a capability?
Who governs a capability?
Who may evolve a capability?
Who consumes a capability?
```

This matrix answers all four for every stewardship boundary of record (WSF-D1 §3), separates stewardship boundaries from governance boundaries (NOM §1: "A stewardship boundary represents ownership of a conceptual concern rather than an implementation technology"), and records the stewardship relationship pairs (NOM §10).

## 2. Stewardship Matrix

Columns: **Owner** (stewardship boundary), **Governs** (what constrains it), **Evolves** (who may change its model), **Consumers** (who legitimately depends on it), **Owns / Does-NOT-own** (NOM ownership principles).

| Service | Owner of | Governed by | Evolved by | Consumers | Owns | Does NOT own |
|---|---|---|---|---|---|---|
| Lattice (Knowledge Stewardship) | Assertions · Relationships (storage) · Engrams (storage) · Collections · Knowledge lifecycle · Provenance · Fact status · Knowledge classification | Governance Framework (authority, visibility, classification) | Tranche-15 accepted foundations + recorded authority acts (mutation discipline) | Synaptic · Pathfinder · Synthesis · Iceberg · Chorais · exchange partners (governed) | Knowledge; persistence; authority metadata | Meaning between knowledge; understanding generation; preservation operations |
| Synaptic | Relationship formation · discovery · classification · confidence · strength · decay · contradiction · lifecycle | Governance Framework; Lattice lifecycle constraints | Tranche-15 foundations (Knowledge Evolution, Contradiction Preservation) + recorded authority | Pathfinder · Synthesis · Iceberg · Mesh Re-Evaluation | Meaning between knowledge; relationship confidence/decay | Knowledge content; understanding; authoritative facts |
| Pathfinder | Discovery sessions · traversal · navigation · exploration · candidate identification · discovery context | Governance Framework (cross-boundary discovery gate) | Tranche-15 foundations (Discovery model) + recorded authority | Synthesis · Chorais · exchange partners (governed cross-lattice) | Discovery context and candidate sets (Tier 3) | Knowledge creation; understanding; relationship truth |
| Synthesis | Understanding · perspective evaluation · lens evaluation · reasoning · engram generation/refresh · understanding provenance | Governance Framework (understanding ≠ authority) | Tranche-15 foundations (Perspective Conditioning, Confidence Families, Interpretation) + recorded authority | Chorais · applications · users · exchange (engram export) | Understanding artefacts and their provenance | Authoritative facts; knowledge content; decision authority |
| Iceberg | Snapshots · archives · backups · recovery · rehydration · retention · dark tier · preservation catalogues | Governance Framework (destructive operations, retention policy) | OPM operational model + recorded authority | Lattice · Synaptic · Synthesis (restoration consumers) · operators | Preservation state through time | Knowledge semantics; knowledge governance decisions |
| RegistryHub | Perspectives · lenses · goals · strategies · capabilities · registrations · definitions | Governance Framework (registration ingress) | Recorded authority acts (registration is governed) | Synthesis · Pathfinder · all services (canonical definitions) | Canonical definitions | Knowledge; understanding; runtime behaviour |
| Governance Framework | Trust · RBAC · classification · retention policies · exchange policies · federation policies · governance decisions | ECOS Authority (programme governance) | Authority acts only | All services and fabrics | What may occur | How it occurs (service implementation) |
| Mesh Re-Evaluation | Re-evaluation outcomes · contradiction relationships · confidence reassessment · escalation routing | Governance Framework (escalation receiver) | DFM §6 candidate model + recorded authority | Lattice · Synaptic · Synthesis (review suggestions) | Re-evaluation process and outcomes | Resolution authority (proposes, never decides) |

## 3. Ownership vs Governance vs Understanding responsibility (R-16-5 axis)

Summarised from WSF-D1 §4; recorded here as the standing justification matrix so acceptance of this pack ratifies the R-16-5 answers of record:

| Service | Knowledge stewarded | Governance responsibility | Understanding responsibility |
|---|---|---|---|
| Lattice | Authoritative artefacts (Tier 1) + engrams (Tier 2) | Governance metadata persistence; classification enforcement | Stores understanding; never generates it |
| Synaptic | Relationships + their epistemic state | Contradiction surfacing (never silent correction) | Supplies relational substrate |
| Pathfinder | Discovery context + candidates (Tier 3) | Governed gatekeeper for cross-boundary traversal | Feeds candidate substrate to understanding |
| Synthesis | Understanding artefacts (Tier 2) | Understanding provenance; provider-governance boundary | Generates and refreshes understanding |
| Iceberg | Preservation estate (snapshots/archives/backups) | Destructive-operation gate; dark-tier proof of deletion | Preserves understanding across interruption |
| RegistryHub | Canonical definitions | Registration ingress authority | Supplies interpretation vocabulary |
| Governance Framework | Governance decisions and policies | Total (what may occur) | None (constrains understanding exchange) |
| Mesh Re-Evaluation | Re-evaluation outcomes | Escalation routing (governance review) | Suggests engram review; reassesses confidence |

## 4. Stewardship Relationship Pairs (NOM §10)

| Fabric | Pair | Nature |
|---|---|---|
| Knowledge Fabric | Lattice ↔ Synaptic | Knowledge and meaning (NOM §10) |
| Discovery Fabric | Pathfinder ↔ Lattice · Pathfinder ↔ Synaptic · Pathfinder ↔ Synthesis | Knowledge discovery and navigation |
| Understanding Fabric | Synthesis ↔ Lattice · Synthesis ↔ Synaptic · Synthesis ↔ RegistryHub | Knowledge interpretation and engram creation |
| Preservation Fabric | Iceberg ↔ Lattice · Iceberg ↔ Synaptic · Iceberg ↔ Synthesis | Knowledge preservation and recovery |

Ecosystem-level peers (DFM §3 F:10.1): Lattice ↔ Chorais (consumable through agreed fabric contracts), Lattice ↔ Abyss (content), Lattice ↔ Surarti (mesh cooperation), all fabrics ↑ Governance Framework and ↑ RegistryHub.

## 5. Stewardship Boundary Rules

1. **Conceptual, not technological** — a stewardship boundary is "ownership of a conceptual concern rather than an implementation technology" (NOM §1). Boundaries survive re-deployment; they do not imply separate processes (NOM §14 Finding N:3).
2. **Every artefact has exactly one stewardship owner** — the Lattice/Synaptic split means content and meaning never share an owner; identity and addressability of artefacts remain Lattice's (KEM §5 F:11.3: artefacts remain independently addressable; exchange preserves identity).
3. **Governance is always external to stewardship** — no service governs itself; "Governance determines what may occur. Services determine how it occurs" (NOM §9). This rule is the operational form of the Tranche-15 foundation *understanding distinct from authority*.
4. **Consumption is governed** — connectivity never implies rights (KEM §4 Exchange Rule); every consumer relationship in §2 is subject to governance alignment before exchange (KEM §15 alignment levels).
5. **Evolution follows mutation discipline** — a steward evolves its model only under recorded authority (Fugue work-model §8; commission acts supersede charters). No steward mutates accepted Tranche-15 foundations (R-16-1).

## 6. Boundary Non-Goals (ADDENDUM §10 honouring)

- No service boundary is introduced for infrastructure optimisation, performance tuning or deployment convenience.
- Distribution and microservice decomposition are **non-goals in themselves** (ADDENDUM §10; commission §10); boundaries exist only where stewardship (§2) or knowledge-flow (§4 pairs) requires them — the operative test for AC-WSF-14.

## 7. AC Traceability (contributions)

- AC-WSF-2 (stewardship responsibilities defined) — §2 Owns/Does-NOT-own columns.
- AC-WSF-3 (governance responsibilities defined) — §2 Governed-by column; §3.
- AC-WSF-11 (every service has a named steward) — §2, every row.
- AC-WSF-12 (every service has a named governance model) — §2 Governed-by; WSF-D1 §6.
- AC-WSF-13/14 (justified existence; no tech-decomposition-only) — §3 R-16-5 axis; §6.
- AC-WSF-9 groundwork (understanding survives boundaries) — Synthesis/Iceberg/Lattice understanding columns.
# WSF-D3 — Distributed Fabric Model

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P3 — Distributed Fabric Model
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §6 WSF-P3 · **Addendum:** AUTHORITY-ECOS-F-16-WS-F-ADDENDUM-01 §5
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Inputs:** DFM (F:10) §3–§15; KEM (F:11) §3, §9, §10; WSF-D1/D2/D4 (same directory). Locators as in WSF-D1 §2.

## 1. Purpose

Answers the WSF-P3 core question — *How can understanding cross boundaries without losing lineage?* — by defining fabric topology, the fabric interaction matrix, and the cross-service lineage model. The Authority's long-term direction of record: not one runtime / one host / one process, but "Multiple Services, Multiple Contexts, Multiple Knowledge Sources, Federated Operation, Distributed Understanding" (ADDENDUM §5); WS-F is authorised to begin validating these assumptions (ADDENDUM §5).

## 2. Fabric Topology

### 2.1 Ecosystem topology (accepted of record)

```
Governance Framework   (Authority Fabric — what is permitted)
          ↑
RegistryHub            (Registry Fabric — what definitions exist)
          ↑
Abyss  ←→  Lattice  ←→  Chorais
          ↑
        Surarti         (Mesh Fabric — how distributed fabrics cooperate)
```
(DFM §3 F:10.1 Ecosystem Model.) Lattice is a peer fabric, deployable standalone while remaining consumable by Chorais through agreed fabric contracts (DFM §3 F:10.1 Finding).

### 2.2 Lattice-internal topology (capability-based, not role-based)

Nodes advertise one or more fabric capabilities; "Lattice Nodes advertise capabilities rather than roles" (DFM §4 F:10.2 Finding). Capability availability is discoverable throughout the mesh (DFM §4).

- **Standalone node** — typically hosts Knowledge Stewardship + Synaptic + Discovery + Understanding, "allowing complete local operation" (DFM §4 Standalone Node). This is the Tranche-15 realised configuration and remains valid.
- **Specialised nodes** — Stewardship Node, Discovery Node, Understanding Node, Re-Evaluation Node (DFM §4 Specialised Node). "Nodes are not required to expose every fabric capability. Mesh composition determines the complete behaviour of the lattice" (DFM §4 Capability Independence).

### 2.3 Lattice/lattice topology (boundary models — KEM §3 F:11.1)

| Model | Composition | Separates | Source |
|---|---|---|---|
| Model 1 — Intra-Mesh Multi-Lattice | One mesh, shared RegistryHub/Governance, multiple lattices with separate knowledge strata | Knowledge strata (security/operational/research/regulatory separation) | KEM §3 Model 1 |
| Model 2 — Multi-Surface Multi-Lattice | Multiple lattices with independent APIs/endpoints on shared infrastructure | Client access surfaces | KEM §3 Model 2 |
| Model 3 — Inter-Mesh Federation | Independent ecosystem deployments; separate meshes, governance, identities | Everything; "the strongest form of lattice separation" | KEM §3 Model 3; F:11.1 Principle |

Finding of record: "Lattice boundaries, mesh boundaries and governance boundaries are independent concerns" (KEM §3 F:11.1 Finding).

### 2.4 Mesh topology properties (DFM §8 F:10.10)

Topology is flexible and fabric-capability-driven (DFM §8 Flexibility Principle, Fabric Capability Principle); mesh membership and node lifecycle are defined of record (DFM §7 F:10.9: membership model, capability advertisement, lease model; §15 F:10.17 node lifecycle: Bootstrap → Join → Capability Advertisement → Operate → Suspend → Disconnect → Reconnect).

## 3. Fabric Interaction Matrix

Which capabilities interact, over what pathway, under which governance. Built from WSF-D1 §5 ownership and WSF-D4 §3 exchange.

| From ↓ / To → | Lattice (Stewardship) | Synaptic | Pathfinder | Synthesis | Iceberg | RegistryHub | Governance | Surarti | Chorais | Abyss | Peer Lattice |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Lattice | — | artefact + relationship lifecycle | discovery substrate | knowledge → understanding input | snapshot/restore substrate | definition consumption | classification/visibility enforcement | mesh membership | agreed fabric contracts | content addressability | governed exchange (WSF-D4 §3) |
| Synaptic | relationship CRUD on artefacts | — | traversal substrate | relational substrate for understanding | relationship snapshots | — | contradiction escalation | — | — | — | relationship exchange |
| Pathfinder | sessions/trees over artefacts | traversal over relationships | — | candidate delivery | — | collection navigation | cross-boundary discovery gate | cross-node discovery | — | content discovery | governed cross-lattice discovery (KEM §8) |
| Synthesis | engram write/persist | relationship consumption | candidate consumption | — | engram snapshots | perspective/lens/strategy consumption | understanding ≠ authority | — | execution of understanding strategies | — | engram export (governed) |
| Iceberg | snapshot/backup/restore/rehydrate | relationship snapshot component | — | engram snapshot component | — | — | destructive-operation gate | — | — | — | mirror (survivability, KEM §14) |
| RegistryHub | — | — | — | definition provision | — | — | registration ingress | — | — | — | shared definitions (Model 1/2) |
| Governance | policy application to all | — | — | — | retention/destructive policy | registration governance | — | federation policy | — | — | alignment levels (WSF-D4 §4.1) |
| Surarti | node/capability discovery | — | — | — | — | — | — | — | connectivity | — | inter-mesh discovery (Model 3) |
| Chorais | knowledge consumption via contracts | — | — | understanding execution | — | — | — | — | — | content sourcing | — |

Reading rule: every cell interaction is permitted only inside the governance alignment of the participating boundaries (KEM §4). The matrix is an interaction *map*, not a permission grant — "Knowledge exchange rights are determined by governance alignment rather than topology" (KEM §15 F:11.23 Finding).

## 4. Cross-Service Lineage Model

### 4.1 Lineage invariants (the answer to the core question)

Understanding crosses a boundary without losing lineage when every crossing preserves these invariants:

1. **Identity invariance** — artefact identity is preserved wherever practical on exchange (KEM §5 F:11.3); received artefacts remain independently addressable.
2. **Provenance extension** — imported artefacts extend provenance (originating lattice/mesh/author, confidence, evidence, governance metadata, lineage — KEM §10); provenance is never replaced (KEM §10 Exchange Rule) and is minimised/restricted only per explicit policy (KEM §17 F:11.14).
3. **Local governance re-admission** — every imported artefact re-enters through receiving-lattice trust/governance/review/re-evaluation (KEM §7; KEM §12); lineage therefore records both origin chain and local admission decisions.
4. **No remote runtime dependencies** — understanding is built on Known-As-At-Creation knowledge (KEM §9); lineage links to *imported copies and their provenance*, never to live remote references — keeping lineage durable when remotes fail (resilience benefit of record, KEM §9).
5. **Contradiction preservation across boundaries** — cross-boundary conflicts become contradiction relationships and governance escalations (DFM §6; KEM §12), never silent resolution — lineage preserves disagreement.
6. **Replay compatibility** — an exchanged estate remains replayable under the F:15 replay doctrine (validates captured estates rather than regenerating them — `LRV-S13-FRA-D6-final-realisation-report.md` FRA-1); snapshots/manifests carry dependency ordering so cross-service replay reconstructs lineage (OPM §6 Snapshot Manifest: dependency ordering, archive references).

### 4.2 Lineage record composition (per crossing)

```
Exchange Record =
  artefact identity
+ exchange mode (WSF-D4 §3)
+ governance alignment level + agreement reference (WSF-D4 §4)
+ provenance extension (origin chain + admission decision)
+ lifecycle position at crossing (WSF-D4 §5)
+ replay reference (snapshot/manifest locator)
```

### 4.3 Failure interaction (cross-service, of record)

Graceful degradation is the foundational principle: knowledge failure handling and Chorais integration failure behaviour are defined of record (DFM §11 F:10.13 Graceful Degradation Principle, Knowledge Failure Handling, Chorais Integration). Replication provides availability; snapshots preserve; archives retain; backups recover; governance preserves integrity (OPM §14 Core Principle). Failure paths are themselves auditable events (feeds WSF-D6).

## 5. Non-Goals Guard (commission §10; ADDENDUM §10)

No topology decision in this model is justified by performance, scale optimisation, infrastructure benchmarking or deployment automation. The topology exists to make governed knowledge flow possible across stewardship boundaries; R-16-5 remains the test for every boundary admitted in §2–§3.

## 6. Open Decisions

| ID | Decision | Options | Decision authority |
|---|---|---|---|
| WSF-D3-OD1 | Which boundary models (KEM §3 Models 1–3) the reference fabric (WSF-D7) exercises | (a) Model 1 only (minimal); (b) Model 1 + a Model 3 stub federation | ECOS Authority |
| WSF-D3-OD2 | Lease model parameters for mesh membership (DFM §7) — reference values only, not infrastructure tuning | (a) reference defaults; (b) defer to LRV2 operational validation | ECOS Authority |

## 7. AC Traceability (contributions)

- AC-WSF-5 (distributed-fabric interactions traceable) — §3 matrix + §4.2 exchange record.
- AC-WSF-6 (cross-service lineage preserved) — §4 lineage invariants and record composition.
- AC-WSF-9 groundwork (understanding survives boundaries) — §4.1.4–4.1.5.
- AC-WSF-F5/F6 (ADDENDUM set) — §3, §4.
# WSF-D4 — Knowledge Exchange Matrix

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P2 — Knowledge Exchange Model
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §6 WSF-P2
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Inputs:** KEM (F:11) §3–§19; OPM (F:12) §2, §3, §14; DFM (F:10) §6, §11; WSF-D1/D2 (same directory). Locators as in WSF-D1 §2.

## 1. Purpose

Answers the WSF-P2 core question — *What moves? Between whom? Under which governance?* — by defining how understanding, knowledge, evidence, governance signals and operational state move across service and lattice boundaries, as **traceable knowledge exchange** (ADDENDUM §6: "The objective is not merely communication. The objective is: Traceable Knowledge Exchange").

## 2. Foundational Exchange Doctrine (KNOWN)

1. **Governance first** — "Knowledge Exchange is controlled by governance. Topology alone never grants access" (KEM §4 F:11.2). The existence of connectivity does not imply visibility, subscription, discovery, exchange or federation rights (KEM §4 Exchange Rule).
2. **Artefacts are first-class and addressable** — assertions, relationships, engrams and collections are exchangeable artefacts; exchange preserves artefact identity wherever practical (KEM §5 F:11.3).
3. **Provenance is preserved and extended, never replaced** — "Imported artefacts extend provenance. Imported artefacts do not replace provenance" (KEM §10 F:11.8 Exchange Rule). Candidate provenance elements: originating lattice, originating mesh, originating author, confidence, evidence, governance metadata, lineage (KEM §10).
4. **Understanding consumes imported knowledge, not remote dependencies** — the Known-As-At-Creation principle: engrams must not maintain remote assertion/relationship/engram references as runtime dependencies (KEM §9 F:11.7 Rules). Benefits of record: resilience, offline operation, governance simplicity, GDPR compliance, reduced coupling.
5. **Imported understanding remains locally governed** — imported engrams remain subject to trust, governance, review and re-evaluation within the receiving lattice (KEM §7 F:11.5 Governance Principle).
6. **Collection visibility ≠ artefact visibility** — these are independent governance decisions (KEM §6 F:11.4 Finding).

## 3. Exchange Modes × Artefacts Matrix

Exchange modes of record (KEM §14 F:11.11): Import · Shared Reference · Subscription · Mirror · Federation. Per-mode relationship of record (F:11.20 Finding): "Subscription provides awareness. Import provides independence. Shared references provide governed visibility. Mirror provides survivability. Federation provides trusted service cooperation."

| Artefact ↓ / Mode → | Import | Shared Reference | Subscription | Mirror | Federation |
|---|---|---|---|---|---|
| Assertion | Full — independent lifecycle + local re-evaluation (KEM §14 Import) | Governed visibility; revocable; source-governed (KEM §14 Shared Reference) | Event / +metadata / +artefact by trust level (KEM §14 Trust-Sensitive Delivery) | Operational replication target (KEM §14 Mirror) | Governed via agreement (KEM §14 Federation) |
| Relationship | Importable with endpoints resolved locally (identity preserved, KEM §5) | Reference to source relationship | Change awareness (Created/Updated/Retired/Governance/Confidence events, KEM §16) | Aligned estates (KEM §14) | Agreement-scoped |
| Engram | Export/Import/Subscribe/Mirror/Review operations of record (KEM §7 Candidate Operations); remains subject to local trust/governance/review post-import | Governed visibility without duplication | Awareness of engram change; freshness is OQ (F11-OQ7, open) | Survivability replication | Agreement-scoped; bridge-lattice preferred cross-org (KEM §15 Bridge Lattice) |
| Collection | Exposed/subscribed/mirrored/federated independently of contents (KEM §6 Candidate Operations) | Collection visible, contents may stay restricted (KEM §6 Result) | Collection subscription with future activity visible per governance rules (KEM §16) | Aligned estates | Agreement-scoped |
| Governance signals | Retention/exchange/federation policies travel as governance metadata within artefact provenance (KEM §10) | Source governance continuously applies | Governance Changed event type (KEM §16) | Policy state mirrored (OPM §6 Exchange Snapshot) | Alignment levels §4 below |
| Operational state | Not exchanged (regenerable, OPM §4 Tier 3/4) | Not exchanged | Not exchanged | Exchange state mirrored (OPM §6) | Not exchanged |

**Delivery levels are trust-determined (KEM §14):** Low Trust → Event Only; Medium Trust → Event + Metadata; High Trust → Event + Artefact. Subscriptions never bypass authorisation — the pull path is Receive Event → Request Artefact → Governance Validation → Delivery (KEM §16 Pull Model Principle).

## 4. Exchange Governance Model

### 4.1 Governance Alignment Levels (KEM §15 F:11.12)

| Level | Name | Permits | Principle |
|---|---|---|---|
| 0 | No Trust | No exchange, no federation, no discovery, no subscription | Deny by default |
| 1 | Governance Equivalence | Full mode set under a shared posture | "Agreement Through Equivalence" |
| 2 | Governance Mapping | Exchange via explicit translation (e.g. Confidential ↔ Internal) | "Agreement Through Mapping" |
| 3 | Governance Negotiation | Capabilities negotiated to the intersection | "Agreement Through Intersection" |

### 4.2 Exchange Agreements (KEM §19 F:11.16)

Federation and exchange operate under recorded agreements (types and contents per KEM §19), with breach behaviour and termination defined in the agreement (KEM §19 Breach Behaviour, Agreement Termination). Trust levels and their influence on exchange are of record (KEM §18 F:11.15). Provenance exchange has minimisation and restriction candidates (KEM §17 F:11.14: imported provenance extends; restricted provenance candidate elements apply where governance demands).

### 4.3 Cross-Organisational Exchange (KEM §15 Bridge Lattice)

The Bridge Lattice is the preferred pattern for cross-organisational federation (KEM §15 F:11.22 Finding): primary lattices remain autonomous; knowledge intended for exchange is published into the bridge with an explicit exchange posture. Ownership of bridge lattices remains an open question of record (F11-OQ6).

### 4.4 WS-F Governance Obligations Carried Forward

Every exchange pathway in §3 must, at reference-fabric time (WSF-P5/WSF-D7), be exercisable with a governance gate in front of it (AC-WSF-4, AC-WSF-10). Non-goal guard: no exchange pathway is defined for performance or infrastructure reasons (commission §10).

## 5. Knowledge Lifecycle Model (exchange-integrated)

The knowledge lifecycle of record (OPM §3 F:12.2: Active → Ageing → Decaying → Review → Archive → Rehydrate or Delete) integrates with exchange as follows:

```
Source lattice lifecycle            Exchange event              Receiving lattice lifecycle
Active ────────────────→ export/import ────────────────→ Active (Known-As-At-Creation)
Ageing/Decaying ────────→ subscription awareness ─────→ local re-evaluation candidate
Review ─────────────────→ governance decision ─────────→ remain active / confidence change / archive
Archive ────────────────→ NOT exchanged (KEM §6 of OPM F:12.6: archived artefacts leave discovery/understanding/subscriptions/re-evaluation)
Rehydrate ──────────────→ re-enters active fabric ─────→ re-exchangeable per governance
Delete ─────────────────→ not exchanged ──────────────→ dark-tier proof only (OPM §11)
```

Rules of record:

1. **Archive removes exchange eligibility** — archived artefacts no longer participate in "Discovery, Understanding, Subscriptions, Re-Evaluation, Placement unless rehydrated" (OPM §7 F:12.6 Archive Principle). Exchange therefore tracks the lifecycle: no exchange path may resurrect an archived artefact except through governed rehydration.
2. **Exchange re-evaluation mirrors mesh re-evaluation** — candidate outcomes on receiving imported knowledge: Accepted · Enriched · Contradictory · Governance Review · Understanding Review (KEM §12 F:11.10; DFM §6 pipeline). Contradiction produces contradiction relationships (Contradicts/Challenges/Supports/Corroborates/Supersedes/Refines, DFM §6), never silent correction.
3. **Confidence evolves locally** — imported confidence is preserved in provenance but the receiving lattice owns its local confidence evolution (KEM §10; OPM §4 Tier 2 principle: a regenerated engram is not guaranteed identical — drift detection remains F12-OQ5, open).
4. **Exchange events are lifecycle signals** — event types Created/Updated/Retired/Governance Changed/Confidence Changed (KEM §16) map 1:1 onto lifecycle transitions, keeping exchange traceable to the lifecycle of record.

## 6. Open Decisions

| ID | Decision | Options | Decision authority |
|---|---|---|---|
| WSF-D4-OD1 | Trust-scoring model for delivery levels (F11-OQ8 open) | (a) binary trust classes for reference fabric; (b) graded scoring | ECOS Authority |
| WSF-D4-OD2 | Imported-engram freshness policy (F11-OQ7 open) | (a) freshness metadata only; (b) expiry-driven re-evaluation triggers | ECOS Authority |
| WSF-D4-OD3 | Exchange event taxonomy finalisation (F11-OQ5 open) | (a) adopt KEM §16 example set as canonical; (b) extend | ECOS Authority |

## 7. AC Traceability (contributions)

- AC-WSF-4 (knowledge-exchange pathways defined) — §3 matrix, §4 governance model.
- AC-WSF-5 groundwork (interactions traceable) — provenance extension doctrine §2.3; event-lifecycle mapping §5.4.
- AC-WSF-6 groundwork (cross-service lineage) — §2.3, §5.1; completed in WSF-D3.
- AC-WSF-10 groundwork (reviewer explainability) — mode/relationship definitions §3 + F:11.20 Finding quoted.
- AC-WSF-3 (governance responsibilities) — §4 model.
# WSF-D5 — Operational Governance Model

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P4 — Operational Model
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §6 WSF-P4
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Inputs:** OPM (F:12) §1–§14; DFM (F:10) §6, §11, §15; KEM (F:11) §4, §9; WSF-D1..D4 (same directory). Locators as in WSF-D1 §2.

## 1. Purpose

Answers the WSF-P4 core question — *How does the fabric behave when it runs continuously?* — across persistent state, operational governance, recovery and observability, under real conditions (ADDENDUM §7: "Persistent State, Operational Recovery, Long-Lived Runtime Behaviour, Provider Diversity, Service Interaction, Operational Governance … explicitly move beyond the All Other Things Being Equal assumption").

## 2. Persistent State Model (OPM §4–§5, §11)

### 2.1 Persistence tiers (accepted of record)

| Tier | Rule | Contents | Failure impact |
|---|---|---|---|
| Tier 1 — Authoritative Knowledge | Must persist | Assertions, relationships, collections, governance metadata, provenance, trust metadata (OPM §4 Tier 1) | Knowledge loss |
| Tier 2 — Materialised Understanding | Should persist | Engrams, engram derivation instructions, understanding provenance, understanding snapshots (OPM §4 Tier 2) | Understanding drift (not knowledge loss) |
| Tier 3 — Operational Knowledge | Optional persistence | Derived assertions, discovery results, candidate sets, activation windows, hydration state (OPM §4 Tier 3) | Regenerable loss |
| Tier 4 — Runtime State | Transient | Live sessions, temporary context, streaming operations, traversal state, work queues (OPM §4 Tier 4) | None — "runtime state need not survive restart" |

Principles of record: an engram may be regenerated, and a regenerated engram is not guaranteed identical to the original (OPM §4 Tier 2 Principle); deletion is exceptional — archive preferred over deletion, recovery preferred over recreation (OPM §2).

### 2.2 Local operational storage (OPM §5 F:12.4)

All nodes require operational storage for caching, hydration, streaming, temporary processing, snapshot and recovery operations. "Operational storage does not participate in authoritative knowledge governance" (OPM §5) — it never becomes a Tier-1 authority surface.

### 2.3 Storage tiers (OPM §11 F:12.10)

Hot → Warm → Cold → Archive → Dark. The Dark Tier holds deletion metadata, reason, authority and timestamp — proof of deletion, not deleted knowledge (OPM §11 Dark Tier; NOM §7).

### 2.4 WS-F binding rule

Persistence survives interruption (commission-adjacent acceptance AC-WSF-3 of OPENING-01; carried set AC-WSF-1..15 govern): Tier-1 must-persist state is the invariant the fabric guarantees across restarts, provider failures and node lifecycle transitions (DFM §15 node lifecycle: Suspend/Disconnect/Reconnect preserve persistent state; only Tier-4 is disposable).

## 3. Operational Governance Model (OPM §14 F:12.13)

"Operational activities are governed independently from knowledge activities" (OPM §14).

| Operation class | Operations | Governance posture |
|---|---|---|
| Knowledge operations | Create assertion / relationship / engram / collection | Governed as knowledge (F:15 governance machinery of record) |
| Preservation operations | Snapshot, backup, archive, restore, rehydrate | Governed as preservation (Iceberg stewardship; retention policy from Governance) |
| Fabric operations | Replication, placement, hydration, recovery, re-evaluation | Governed as fabric (mesh policy; placement policies of record DFM §14: resource, locality, capability, usage, resilience, governance, cost) |
| Destructive operations | Delete assertion / engram / archive, purge snapshot | Explicitly governed; exceptional (OPM §2); Iceberg executes, Governance approves |

AI-assistance posture of record: AI may recommend review/archive/rehydrate; AI may archive only where explicitly authorised by governance policy; AI-controlled delete is "Not Recommended" without explicit governance approval (OPM §14 AI Assistance / AI Controlled Archive / AI Controlled Delete). Snapshot-assisted review may nominate review candidates from vitality/decay/usage/relationships (OPM §14).

Placement is policy-driven with evidence-informed decisions, and is **placement-neutral**: no invalid placement assumptions (DFM §14 Placement Neutrality). Placement policies are governance objects, not infrastructure tuning (commission §10 non-goal honoured — the policies exist for governance and resilience, not performance).

## 4. Recovery Model (OPM §9 F:12.8; DFM §11)

### 4.1 Ordered restoration (accepted of record)

```
Assertions → Relationships → Collections → Engrams → Governance → Exchange State → Operational
```
(OPM §9 Restoration Sequence.) Recovery is hierarchical: "Lattice restoration should be performed through ordered knowledge-layer restoration rather than monolithic restore operations" (OPM §9 F:12.8 Finding). Tier-2 engram restoration follows Tier-1 knowledge (dependency ordering carried in the snapshot manifest, OPM §6).

### 4.2 Recovery inputs

Backups = snapshots + manifest + archive references + backup metadata + verification data + signatures + encryption metadata (OPM §8 Backup Contents); backups are lattice-scoped; meshes coordinate backup operations while "Lattices remain the authoritative backup boundary" (OPM §8 Multi-Lattice Environments).

### 4.3 Cross-service recovery posture (summary; full analysis in WSF-D6)

Node failure is a lifecycle state, not a catastrophe: planned suspension, disconnect detection, and reconnection are defined lifecycle stages (DFM §15). Graceful degradation governs failure behaviour (DFM §11 F:10.13). Every recovery step is an auditable governed operation (§3 Preservation/Fabric operation classes).

## 5. Observability Model (OPM §13 F:12.12)

"The fabric must expose operational and knowledge health metrics" (OPM §13). Knowledge health is distinct from infrastructure health (OPM §13 Principle).

| Metric family | Examples of record | Consumer |
|---|---|---|
| Infrastructure | CPU, memory, storage, network, queue lengths, cache health | Operators |
| Service | Discovery health, understanding health, re-evaluation health, stewardship health | Operators + stewards |
| Knowledge health | Vitality score, decay candidates, relationship density, connectivity, archive candidates, knowledge growth | Stewards + governance review |
| Understanding | Engram creation, engram refresh, repeated query patterns, collection utilisation, perspective quality | Synthesis stewardship |
| User quality | False result reports, perspective challenges, lens challenges, governance challenges | Governance |

Technology support is exemplary, not prescriptive (OPM §13: OpenTelemetry, Prometheus, Grafana as examples). For WS-F the model requires the *families*, not the tooling (non-goal guard: no infrastructure benchmarking).

## 6. AC Traceability (contributions)

- AC-WSF-3 (governance responsibilities defined) — §3 operational governance classes.
- AC-WSF-7/8 groundwork (replay possible; recovery auditable) — §4 + §3 preservation-operation governance; completed in WSF-D6.
- AC-WSF-F7/F8 (ADDENDUM set) — §4.
- AC-WSF-9 groundwork — §2.1 Tier-2 rules keep understanding recoverable across interruption.
- F:15 foundations preserved (AC-WSF-15 groundwork) — contradiction preservation and governance history are Tier-1/invalid-optimisation protected: "removing provenance, removing contradictions, removing relationships, removing governance history" are invalid optimisations (OPM §12).
# WSF-D6 — Cross-Service Replay & Recovery Analysis

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P4 (analysis output supporting P5)
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §7 WSF-D6
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Inputs:** OPM (F:12) §6–§9; DFM (F:10) §6, §11, §15; KEM (F:11) §7, §9, §12; F:15 replay doctrine of record; WSF-D3..D5 (same directory).

## 1. Purpose

Analyse whether the two doctrinal guarantees of Tranche-15 — **replay** and **recovery** — survive transition from a single runtime to a service fabric. Directly serves AC-WSF-7 (operational replay remains possible), AC-WSF-8 (cross-service recovery remains auditable) and AC-WSF-5/AC-WSF-F7/F8.

## 2. Replay Doctrine of Record (F:15 baseline)

The accepted doctrine: replay **validates captured estates rather than regenerating them** (`LRV-S13-FRA-D6-final-realisation-report.md` FRA-1: "replay doctrine that validates captured estates rather than regenerating them"). F:15 realised replay as evidence: replay 148 / VOCAB50 / S6A replay 144 executions cited in the S13 ledger §A1..A7 (`.fugue/work/tranche-candidates/ECOS-F-15/LRV/LRV-S13-FRA-D1-final-realisation-ledger.md`). Deterministic recovery without unattributable variance (quote-fidelity gate → declared salt → bounded recovery → accepted estate) is a headline proof of record (FRA-3).

## 3. Cross-Service Replay Analysis

### 3.1 What must remain replayable when understanding crosses services

| Replay surface | Single-runtime (F:15) | Fabric (WS-F) | Requirement carried |
|---|---|---|---|
| Canonical corpus estates (CAN-1..12) | Replayed inside the runtime via `lrv` build output, 13 commands of record | Replayed against a *reference fabric estate* — same captured estates, fabric deployment | Estates remain captured artefacts, not regenerated fabric state |
| Understanding (engrams) | Per-perspective journals; comparative replay | Engrams persist per OPM §4 Tier 2 with derivation instructions, so a fabric replay can re-derive *or* validate captured understanding — validation of captured estates remains primary | Known-As-At-Creation: imported engrams replay against local copies + provenance (KEM §9), never against live remotes |
| Exchange events | n/a | Subscription/exchange events are lifecycle signals (WSF-D4 §5.4) → replayable event stream with governance validation on any pull (KEM §16) | Governance decisions replay with the events |
| Governance decisions | WS-E decision machinery of record | Decisions are Tier-1 persisted (OPM §4) and re-evaluation escalations are recorded outcomes (DFM §6) | Governance replay = decision records, not re-decision |

### 3.2 Replay invariants across service boundaries

1. **Captured-estate primacy** — replay validates what was captured; regeneration (e.g. engram refresh) is explicitly *not identical* (OPM §4 Tier 2 Principle) and is therefore recorded as drift, never presented as replay.
2. **Dependency ordering travels with the estate** — snapshot manifests carry dependency ordering and archive references (OPM §6 Snapshot Manifest), so multi-layer restoration and replay reconstruct in the order of record (OPM §9 restoration sequence).
3. **Lineage survives crossing** — provenance extension (WSF-D3 §4.1.2) means a replayed cross-lattice understanding can always show its origin chain; no remote dependency means replay never requires the source lattice to be alive (KEM §9 Benefits: resilience, offline operation).
4. **Contradiction replay** — disagreements are captured as contradiction relationships and escalations (DFM §6); replay re-presents the disagreement without resolving it (F:15 foundation: Contradiction Preservation; "without silent correction" — FRA-3).

### 3.3 Replay failure modes considered (dark analysis)

| Failure | Doctrinal answer |
|---|---|
| Source lattice lost after import | Replay unaffected — no remote runtime dependencies (KEM §9) |
| Regenerated engram differs from captured | Disclosed as drift; drift comparison is an open question of record (F12-OQ5) — not silently absorbed |
| Partial mesh during replay | Replay scoped to captured estate; mesh availability is not a replay precondition (graceful degradation, DFM §11) |
| Governance policy changed since capture | Replay validates against captured governance decisions (Tier-1 persisted, OPM §4); policy change is itself a replayable governance event |

## 4. Cross-Service Recovery Analysis

### 4.1 Recovery is hierarchical and ordered (OPM §9)

The restoration sequence of record (Assertions → Relationships → Collections → Engrams → Governance → Exchange State → Operational) extends cross-service without modification:

- Each specialised node recovers its stewardship layer in sequence order (Stewardship Node first — it owns Tier-1; Understanding Node last — it depends on Tier-1 + Tier-2).
- The snapshot manifest's dependency ordering (OPM §6) is the cross-service recovery scheduler of record.

### 4.2 Auditability requirements (AC-WSF-8)

Every recovery step is a governed operation class (WSF-D5 §3: preservation operations and fabric operations are governed independently from knowledge activities — OPM §14). Therefore cross-service recovery is auditable when:

1. Each restored layer emits a recovery record citing: backup reference, manifest locator, layer restored, steward that performed it, governance authority under which it ran.
2. Rehydration from archive records provenance extension (archive → active fabric, OPM §7 Rehydration), so a recovered artefact's lineage shows it was recovered, and from where.
3. Failures fail loudly (Execution Standards §3): a failed layer restoration halts dependent layers rather than silently skipping (ordered restoration, OPM §9).
4. Node lifecycle events (suspend/disconnect/reconnect, DFM §15) are recorded; reconnection re-advertises capabilities (DFM §15 Reconnection Activities) so the mesh's recovery view is auditable.

### 4.3 Recovery boundaries of record

- Lattice is the authoritative backup boundary; meshes coordinate but do not own (OPM §8 Multi-Lattice Environments).
- Replication provides availability; snapshots provide preservation; archives provide retention; backups provide recovery (OPM §8 Principle) — these four roles must not be conflated in cross-service recovery design.

## 5. Findings

- **F-WSF-D6-1 (INFERRED, stated):** the F:15 replay doctrine extends to a service fabric *unchanged in principle* — because the doctrine's object is the captured estate, not the runtime topology. What changes is the number of persisted surfaces an estate spans; the manifest + dependency-ordering mechanism (OPM §6) already carries multi-layer structure.
- **F-WSF-D6-2 (KNOWN):** cross-service recovery auditability is achievable with the governance-operation classes of record (OPM §14) plus recovery records per restored layer; no new governance category is required.
- **F-WSF-D6-3 (UNKNOWN → open decision):** whether replay tooling of record (`lrv`, 13 commands) is extended to fabric-level replay in WSF-P5 realisation, or deferred to LRV2 operational validation (X-1..X-4 persisted-knowledge lifecycle validation is already routed to LRV2 — DECOR X-1..X-4). Decision authority: ECOS Authority.

## 6. AC Traceability

- AC-WSF-7 / AC-WSF-F7 — §3.
- AC-WSF-8 / AC-WSF-F8 — §4.
- AC-WSF-5 — §3.2.3 (exchange event replay).
- AC-WSF-9 — §3.2.3–4 (understanding and disagreement survive boundaries).
# WSF-D7 — Reference Service Fabric Assessment

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Phase:** WSF-P5 — Reference Service Fabric
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 §6 WSF-P5
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Implementation honesty (Execution Standards §1, §7, §9):** this assessment delivers the *validated reference fabric design* — composition, deployment, interactions, replay path — and assesses it against AC-WSF-15 and the fabric criteria. The **executable realisation is not performed in this session** and is recorded as an open decision (§7) with ECOS Authority as decision authority. No capability is claimed beyond this boundary (capability-boundary principle: a design is not a deployment).

## 1. Purpose

Answers the WSF-P5 core question — *Can the fabric operate while preserving understanding integrity?* — by defining the reference service fabric that WS-F leaves as the programme's operational foundation ("A Reference Fabric upon which LRV2, Applications, Services and Operational Platforms can be built" — commission §12).

## 2. Reference Fabric Composition

The minimal governed fabric that exercises every WSF-P1..P4 model of record without introducing any boundary R-16-5 does not justify:

| Element | Role in reference fabric | Justification source |
|---|---|---|
| Lattice runtime (Knowledge Stewardship + Synaptic + Pathfinder + Synthesis capabilities) | The realised Tranche-15 runtime, deployed as the fabric's knowledge node | DFM §4 Standalone Node; F:15 acceptance |
| Iceberg stewardship surface | Preservation operations (snapshot/backup/archive/restore) exposed as governed operations on the runtime | NOM §7; OPM §§6–9; WSF-D1 §4.5 |
| RegistryHub surface | Canonical definitions (perspectives/lenses/strategies) as consumed registry | NOM §8; WSF-D1 §4.6 |
| Governance Framework surface | Authority: classification, visibility, exchange alignment, destructive-operation approval | NOM §9; WSF-D1 §4.7 |
| Surarti mesh surface | Node/capability discovery and mesh connectivity for a second lattice participant | DFM §3; WSF-D3 §2 |
| Second Lattice participant (Model 1 intra-mesh) | Exercises cross-lattice exchange: import, subscription, shared reference at Level 1 governance equivalence | KEM §3 Model 1; WSF-D4 §3 |
| Canonical corpus estates CAN-1..12 | The captured estates of record — the replay substrate | `AUTHORITY-ECOS-F-15-LRV-S13-DISPOSITION-01.md` (CAN-1..12 canonical corpus of record) |

**Deliberately excluded** (R-16-5 / non-goal guard): Abyss and Chorais integration as active participants (interaction contracts recorded in WSF-D3 §3 but not exercised — no knowledge-flow requirement forces their presence at reference scale); microservice decomposition beyond the surfaces above; deployment automation and infrastructure tooling (commission §10).

## 3. Reference Deployment

- **Form:** two Lattice participants in one mesh sharing RegistryHub and Governance (KEM §3 Model 1), each advertising capabilities per DFM §4. Participant A hosts the full standalone capability set; Participant B may be specialised (e.g. Stewardship + Synaptic) to exercise capability independence (DFM §4 Capability Independence).
- **Deployment model of record:** service names establish responsibility boundaries but "do not prescribe deployment, implementation or scaling models" (NOM §14 Finding N:3) — the reference deployment therefore treats every stewardship surface in §2 as a *capability advertisement* on its hosting node, not a mandated separate process. Whether Iceberg/RegistryHub/Governance become separate deployables is open decision WSF-D1-OD2.
- **Persistence:** Tier-1/Tier-2 persistence per WSF-D5 §2; local operational storage per OPM §5 (never governance-authoritative).
- **Exchange:** governance-first on every pathway (KEM §4); Level 1 alignment between participants for the reference estate (WSF-D4 §4.1).

## 4. Reference Service Interactions

The exercised interaction set (subset of WSF-D3 §3 chosen to validate understanding integrity across boundaries):

1. **Knowledge → Understanding (intra-node):** Pathfinder discovery session over participant A's estate → Synthesis engram creation under perspective conditioning (F:15 machinery, unchanged).
2. **Export/Import (cross-node):** participant A exports a collection + engram; participant B imports under governance validation; provenance extends (KEM §10); imported engram is Known-As-At-Creation (KEM §9).
3. **Subscription (cross-node):** participant B subscribes to an A collection; event delivery level per trust (WSF-D4 §3); pull path re-validates governance (KEM §16).
4. **Mesh re-evaluation:** imported artefacts pass through re-evaluation outcomes Accepted/Enriched/Contradictory/Governance Review/Understanding Review (DFM §6); contradictions become contradiction relationships — never silent correction.
5. **Preservation:** Iceberg snapshot of participant A (manifest + layered snapshots, OPM §6); restore on a fresh node following the ordered sequence (OPM §9).
6. **Recovery audit:** each restored layer emits a recovery record (WSF-D6 §4.2).

## 5. Reference Replay Path

1. Estates of record CAN-1..12 remain the captured replay substrate (F:15 doctrine — validate captured estates, never regenerate; FRA-1).
2. The reference fabric replay validates: (a) intra-node understanding replay (F:15 machinery replayed unchanged); (b) the imported estate on participant B replays against its local copy + extended provenance, with no dependency on participant A availability (WSF-D6 §3.2.3); (c) the restored-from-snapshot node replays its captured estate (snapshot → ordered restore → replay); (d) governance decisions and contradiction records replay as captured (WSF-D6 §3.3).
3. Replay tooling: `lrv` build output and the 13 commands of record remain the executor (BUILD-REALISATION-01 accepted); fabric-level replay extension is open decision WSF-D6-OD3 — the reference path above is executable within current tooling where it operates on single-node estates.

## 6. Understanding-Integrity Assessment (core question answered)

| Integrity property | Fabric behaviour | Verdict |
|---|---|---|
| Understanding ≠ authority | Governance surface external to all stewardship (NOM §9) | Preserved |
| Perspective conditioning observable | Synthesis machinery unchanged; RegistryHub definitions consumed unchanged | Preserved |
| Contradiction preserved | Re-evaluation → contradiction relationships + escalation (DFM §6) | Preserved |
| Evidence lineage | Provenance extension + exchange records (WSF-D3 §4) | Preserved and *extended* across boundaries |
| Replay doctrine | Captured-estate validation with manifest ordering (WSF-D6 §3) | Preserved |
| Recovery | Ordered restoration + auditable records (WSF-D6 §4) | Preserved, auditable |

**Assessment (INFERRED, stated):** the fabric *can* operate while preserving understanding integrity, on the strength of the accepted models of record — every integrity property is already guaranteed by an accepted mechanism, none by new invention. This verdict is a design-level validation; it becomes demonstrated only through realisation and operational validation (AC-WSF-15 executor assessment below is correspondingly scoped).

## 7. Open Decisions

| ID | Decision | Options | Decision authority |
|---|---|---|---|
| WSF-D7-OD1 | Executable realisation of the reference fabric: (a) realise in `lattice/` as a dedicated work item with its own acceptance criteria; (b) fold realisation into LRV2's operational validation; (c) defer | ECOS Authority |
| WSF-D7-OD2 | Consumed at disposition: boundary-model scope (WSF-D3-OD1) and stewardship-deployment depth (WSF-D1-OD2) for the reference fabric | ECOS Authority |

## 8. AC-WSF-15 Assessment (executor, scoped)

**AC-WSF-15 — "Reference fabric preserves accepted Tranche‑15 foundations":** every mechanism the reference fabric uses is either (a) the realised F:15 runtime machinery unchanged (§2 row 1), or (b) an accepted shared-understanding model of record (NOM/DFM/KEM/OPM), or (c) a composition rule that adds governance/traceability without modifying any accepted foundation (R-16-1 honoured — foundations are inherited assumptions). No foundation is reopened. **Executor assessment: SATISFIED at design level** — subject to Authority disposition and, for demonstration-level proof, realisation per WSF-D7-OD1.

## 9. AC Traceability (contributions)

- AC-WSF-5/F5, AC-WSF-6/F6 — §3–§4 exercised interactions.
- AC-WSF-7/F7, AC-WSF-8/F8 — §5 replay path, §4.5–4.6 recovery.
- AC-WSF-9/F9 — §6 integrity table.
- AC-WSF-10 groundwork — §4 interaction walkthroughs are the reviewer's explanation path.
- AC-WSF-15 — §8.
# WSF-D8 — WS-F Final Validation Report

**Programme:** ECOS-F:16 · **Workstream:** T16-W1 WS-F · **Deliverable:** WSF-D8 (commission §7)
**Commission:** AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Inputs:** WSF-D1..D7 (same directory); AUTHORITY-ECOS-F-16-OPENING-01; AUTHORITY-ECOS-F-16-WS-F-ADDENDUM-01; NOM/DFM/KEM/OPM (`shared-understanding/`); F:15 accepted evidence (`ECOS-F-15/LRV/`).

## 1. Purpose

The commission (§7) requires a Final Validation Report as the closing deliverable of WS-F. This report dispositions the operative acceptance criteria AC-WSF-1..15 against WSF-D1..D7, reconciles the three acceptance-criteria sets that exist in the F:16 authority record, maps deliverables to phases, rolls up all open decisions and carried items, and states the executor's recommend-execution posture with a confidence score.

All eight packs (WSF-D1..D8) remain CANDIDATE. Nothing in this report constitutes acceptance; acceptance belongs to the ECOS Authority alone.

## 2. Acceptance-Criteria Set Reconciliation (explicit, of record)

Three AC sets bearing the "AC-WSF" prefix exist in the F:16 authority record. They are reconciled here explicitly rather than silently — where sets differ, **authority acts supersede in issuance order** (work-model mutation discipline; commission act latest of the three).

| Set | Issuing act | Content | Status of record |
|---|---|---|---|
| S-A — AC-WSF-1..7 | AUTHORITY-ECOS-F-16-OPENING-01 (§ WS-F Acceptance Criteria) | Operational-hardening criteria: recovery under real provider failures; transport failures auditable; persistent state survives interruption; operational failures governed; no loss of replay doctrine; no loss of evidence lineage; operator explainability | **Superseded as a distinct set** by the commission set; its concerns are subsumed (crosswalk §2.1) and remain binding as intent |
| S-B — AC-WSF-F1..F10 | AUTHORITY-ECOS-F-16-WS-F-ADDENDUM-01 (§9) | Service-fabric criteria F1..F10: named boundaries; stewardship; governance; exchange pathways; interactions traceable; lineage; replay; recovery; understanding survives boundaries; reviewer explainability | **Carried into the commission set**: commission AC-WSF-1..10 are the same ten criteria restated; F-numbering retired in favour of commission numbering |
| S-C — AC-WSF-1..15 | AUTHORITY-ECOS-F-16-WS-F-COMMISSION-01 (§8) | Fifteen criteria: S-B ten restated (1..10) plus five additions (11 named steward per service · 12 named governance model per service · 13 every service justifies existence · 14 no tech-decomposition-only service · 15 reference fabric preserves Tranche-15 foundations) | **Operative set of record** — the set dispositioned in §4 of this report |

### 2.1 Crosswalk — S-A (OPENING-01) concerns → S-C coverage

| S-A criterion (intent) | S-C coverage | Where addressed |
|---|---|---|
| AC-1 recovery works under real provider failures | AC-WSF-7, AC-WSF-8 | WSF-D5 §4; WSF-D6 §4; real-condition execution routed to realisation/LRV2 (WSF-D7-OD1; DECOR X-1..X-4) |
| AC-2 transport failures remain auditable | AC-WSF-8 | WSF-D6 §4.2 (failures fail loudly; recovery records per layer); DFM §11 graceful degradation |
| AC-3 persistent state survives interruption | AC-WSF-7, AC-WSF-8 | WSF-D5 §2.4 binding rule (Tier-1 must-persist invariant across restarts, provider failures, node lifecycle) |
| AC-4 operational failures remain governed | AC-WSF-3 | WSF-D5 §3 (operational governance classes; governed independently from knowledge activities) |
| AC-5 no loss of replay doctrine | AC-WSF-7 | WSF-D6 §2–§3 (captured-estate primacy extends unchanged in principle) |
| AC-6 no loss of evidence lineage | AC-WSF-6 | WSF-D3 §4 (lineage invariants; provenance extension) |
| AC-7 operator can explain what/why/how-recovered | AC-WSF-10 | WSF-D4 §3 + §4; WSF-D3 §3; WSF-D7 §4 (reviewer explanation paths) |

**Reconciliation finding:** no S-A intent is lost under S-C; S-A's real-condition emphasis (real providers, real failures) is carried forward as execution scope for WSF-D7-OD1 realisation and LRV2, not as a design-pack criterion. This is recorded here and in the session log — it is **not** a silent supersession.

## 3. Deliverable → Phase Map

| Phase (commission §6) | Core question | Deliverable(s) |
|---|---|---|
| WSF-P1 — Service Inventory & Stewardship Foundation | Why does each service exist? | **WSF-D1** Service Inventory · **WSF-D2** Stewardship Matrix |
| WSF-P2 — Knowledge Exchange Model | What moves? Between whom? Under which governance? | **WSF-D4** Knowledge Exchange Matrix |
| WSF-P3 — Distributed Fabric Model | How can understanding cross boundaries without losing lineage? | **WSF-D3** Distributed Fabric Model |
| WSF-P4 — Operational Model | How does the fabric behave when it runs continuously? | **WSF-D5** Operational Governance Model · **WSF-D6** Cross-Service Replay & Recovery Analysis |
| WSF-P5 — Reference Service Fabric | Can the fabric operate while preserving understanding integrity? | **WSF-D7** Reference Service Fabric Assessment |
| Cross-cutting | Does the whole satisfy the commission? | **WSF-D8** (this report) |

Phases were executed serially P1→P5 per commission §6. D4 (P2) precedes D3 (P3) in the numbering because D3 consumes D4's exchange definitions; the execution order was P1 (D1, D2) → P2 (D4) → P3 (D3) → P4 (D5, D6) → P5 (D7).

## 4. AC Disposition — AC-WSF-1..15 (operative set S-C)

Executor assessment. "SATISFIED (design)" means satisfied by the accepted-model-grounded design of record in the cited sections; it does **not** claim executable demonstration — that gate is WSF-D7-OD1 realisation and, beyond it, LRV2.

| AC | Criterion | Verdict | Evidence |
|---|---|---|---|
| AC-WSF-1 | Named service boundaries defined | **SATISFIED (design)** | WSF-D1 §3 (two-level decomposition: Level E ecosystem fabrics; Level K knowledge-fabric services), §4 (per-service inventory) |
| AC-WSF-2 | Stewardship responsibilities defined | **SATISFIED** | WSF-D2 §2 (owns / does-not-own per service; NOM principles cited); WSF-D1 §5 capability ownership matrix |
| AC-WSF-3 | Governance responsibilities defined | **SATISFIED** | WSF-D1 §6 governance ownership matrix; WSF-D2 §2 Governed-by + §3; WSF-D5 §3 operational governance classes |
| AC-WSF-4 | Knowledge-exchange pathways defined | **SATISFIED** | WSF-D4 §3 (five exchange modes × six artefact classes); §4 governance model (alignment levels 0–3, agreements, bridge lattice) |
| AC-WSF-5 | Distributed-fabric interactions traceable | **SATISFIED** | WSF-D3 §3 interaction matrix + §4.2 exchange-record composition; WSF-D4 §2.3 provenance extension, §5.4 event–lifecycle mapping |
| AC-WSF-6 | Cross-service lineage preserved | **SATISFIED** | WSF-D3 §4.1 six lineage invariants (identity, provenance extension, local re-admission, no remote dependencies, contradiction preservation, replay compatibility) + §4.2 lineage record |
| AC-WSF-7 | Operational replay remains possible | **SATISFIED (design, analysis)** | WSF-D6 §3 (replay surfaces, invariants, dark failure modes); doctrine of record extends unchanged in principle (F-WSF-D6-1) |
| AC-WSF-8 | Cross-service recovery remains auditable | **SATISFIED (design, analysis)** | WSF-D6 §4 (ordered restoration; four auditability requirements; recovery-record composition); WSF-D5 §4 recovery model |
| AC-WSF-9 | Understanding survives service boundaries | **SATISFIED (design)** | WSF-D3 §4.1.4–5 (no remote dependencies; contradiction preserved across boundaries); WSF-D7 §6 integrity table (six integrity properties preserved) |
| AC-WSF-10 | Independent reviewer can explain how knowledge, governance and understanding move across the fabric | **SATISFIED** | WSF-D4 §3 (mode/relationship definitions with quoted F:11.20 Finding of record); WSF-D3 §3 matrix with reading rule; WSF-D7 §4 six exercised interactions as the walkthrough path |
| AC-WSF-11 | Every service has a named steward | **SATISFIED** | WSF-D2 §2 — every row names its stewardship boundary; eight boundaries of record |
| AC-WSF-12 | Every service has a named governance model | **SATISFIED** | WSF-D2 §2 Governed-by column (external governance in every case); WSF-D1 §6 |
| AC-WSF-13 | Every service justifies its existence | **SATISFIED** | WSF-D1 §4 — each service answers the three R-16-5 questions (knowledge stewarded / governance responsibility / understanding responsibility) before any technical concern |
| AC-WSF-14 | No service exists solely because of technical decomposition | **SATISFIED** | WSF-D1 §4 (each justification is knowledge-flow or governance); WSF-D2 §6 non-goal guard; Abyss/Chorais deliberately excluded from the reference fabric where no knowledge-flow requirement forces them (WSF-D7 §2) |
| AC-WSF-15 | Reference fabric preserves accepted Tranche-15 foundations | **SATISFIED (design level)** | WSF-D7 §8 — every mechanism is realised F:15 machinery unchanged, an accepted model of record, or a composition rule that adds governance/traceability without modifying any foundation; R-16-1 honoured |

**Aggregate:** 15/15 executor-assessed SATISFIED. Scope qualifier: AC-WSF-7, AC-WSF-8 and AC-WSF-15 are satisfied at design/analysis level; their demonstration-level proof requires WSF-D7-OD1 realisation and operational validation (LRV2). This qualifier is a disclosure, not a deficiency verdict — the commission's §6 phases define WSF-P5 as a *reference* fabric and §10 excludes deployment automation and infrastructure engineering from scope.

## 5. Scope Disclosures (execution honesty)

1. **Design, not deployment.** No executable reference fabric was built in this session; no validation run was performed against real providers or persistent multi-service state. A design is not a deployment (Execution Standards §1, §7). WSF-D7-OD1 records the realisation decision.
2. **Mesh Re-Evaluation not elevated.** WSF-D1 records Mesh Re-Evaluation as a Level-K capability with the DFM §6 candidate service model, deliberately **not** elevated to a named stewardship service — amending the NOM stewardship map is an authority act on an accepted artefact. Recorded as WSF-D1-OD1.
3. **No accepted artefact modified.** NOM/DFM/KEM/OPM and all F:15 accepted evidence were consumed read-only; no protected area (`docs/architecture/`, `docs/design/`, `docs/adr/`) was touched; no commits (G-12).
4. **AC-numbering collision handled by reconciliation, not authority pre-clarification.** The S-A/S-B/S-C overlap (§2) was resolved by the acts-supersede rule of record; the Authority may restate or amend this reconciliation at disposition.

## 6. Open Decisions Roll-Up (all decision authority: ECOS Authority)

| ID | Decision | Options | Consumed at |
|---|---|---|---|
| WSF-D1-OD1 | Elevate Mesh Re-Evaluation to named stewardship service (amends NOM — accepted artefact) | (a) elevate at pack acceptance; (b) retain capability + candidate model; (c) defer to WSF-P3 topology outcome | D1 disposition |
| WSF-D1-OD2 | Iceberg / RegistryHub / Governance-Framework independence in the reference fabric | (a) in-runtime stewardship with advertised boundaries (minimal fabric); (b) separate deployables (full fabric) | D7 disposition / realisation |
| WSF-D3-OD1 | Boundary models (KEM §3) exercised by the reference fabric | (a) Model 1 only; (b) Model 1 + Model 3 stub federation | D7 disposition / realisation |
| WSF-D3-OD2 | Mesh lease-model parameters (DFM §7) — reference values, not infrastructure tuning | (a) reference defaults; (b) defer to LRV2 | D7 disposition |
| WSF-D4-OD1 | Trust-scoring model for delivery levels (F11-OQ8 open of record) | (a) binary trust classes for reference fabric; (b) graded scoring | D7 disposition |
| WSF-D4-OD2 | Imported-engram freshness policy (F11-OQ7 open of record) | (a) freshness metadata only; (b) expiry-driven re-evaluation triggers | D7 disposition |
| WSF-D4-OD3 | Exchange event taxonomy finalisation (F11-OQ5 open of record) | (a) adopt KEM §16 example set as canonical; (b) extend | D7 disposition |
| WSF-D6-OD3 | Replay tooling extension: fabric-level replay in `lrv` (13 commands of record) | (a) extend in WSF-P5 realisation; (b) defer to LRV2 operational validation | D7 disposition / LRV2 scoping |
| WSF-D7-OD1 | Executable realisation of the reference fabric | (a) realise in `lattice/` as dedicated work item with its own acceptance criteria; (b) fold realisation into LRV2; (c) defer | WS-F closure |
| WSF-D7-OD2 | (meta) Boundary-model scope and stewardship-deployment depth for the reference fabric | consumed from WSF-D3-OD1 and WSF-D1-OD2 at disposition | WS-F closure |

Ten open decisions; none blocks pack disposition — all are resolvable at or after acceptance of WSF-D1..D8.

## 7. Carried Items & Routings

| Item | Destination | Basis |
|---|---|---|
| Persisted-knowledge lifecycle validation X-1..X-4 | LRV2 | DECOR-ECOS.F-16 X-1..X-4 routing of record |
| Engram drift detection (F12-OQ5) | LRV2 | Open question of record; WSF-D4 §5.3, WSF-D6 §3.3 |
| Real-provider / real-failure execution of recovery and replay | WSF-D7-OD1 realisation, then LRV2 | S-A intent crosswalk §2.1; AC-WSF-7/8 scope qualifier |
| Fabric-level replay tooling (if deferred) | LRV2 | WSF-D6-OD3 option (b) |
| Multi-service observability families → concrete tooling | WS-S | WSF-D5 §5 (families required, tooling exemplary not prescriptive); AC-WSS-5 |
| Deployment model beyond reference form | WS-S | WSF-D7 §3; AC-WSS-6 |
| Open questions of record F11-OQ1..8, F12-OQ1..5 | unchanged; remain open of record | Shared-understanding documents are accepted artefacts; only authority acts close them |
| Thirteen standing pauses | carry forward UNLIFTED | Opening record §5; none lifted by WS-F execution |

## 8. Recommend-Execution Posture

The executor recommends that the ECOS Authority:

1. **Disposition WSF-D1..D8** as the WS-F design foundation of record, with AC-WSF-1..15 assessed SATISFIED (15/15; AC-WSF-7/8/15 at design level, disclosed).
2. **Rule on the ten open decisions** of §6 — in particular WSF-D7-OD1, which gates the transition from *designed* to *demonstrated* reference fabric, and WSF-D1-OD1, which is the only decision that would amend an accepted artefact (NOM).
3. **Record the §2 AC-set reconciliation** at disposition, or restate it, so the operative S-C set is unambiguous in the F:16 record.
4. **Treat WS-F as complete as a design foundation upon disposition** — per commission §9, WS-F defines the environment; LRV2 (Phase 2, R-16-4 serial commissioning) validates behaviour within it. LRV2 requires its own commissioning act; WS-S (Phase 3) inherits outcomes from both.

The executor does not self-accept, does not close the workstream, and does not commission LRV2 — these are authority acts.

## 9. Confidence

**Confidence: 78 (MEDIUM).** Reasoning:

- **+20** — all five phases executed serially with explicit Tier-1 grounding: every deliverable cites the accepted shared-understanding models (NOM/DFM/KEM/OPM) and F:15 accepted evidence by locator.
- **+15** — AC disposition is fully traceable: each of AC-WSF-1..15 maps to named pack sections; no criterion is dispositioned on assertion alone.
- **+15** — R-16-5 applied uniformly (per-service justification before technical concern; Abyss/Chorais excluded where unjustified) and implementation honesty enforced throughout (design/realisation boundary explicit in D1 §7 and D7 header/§6).
- **+15** — the three-set AC reconciliation (§2) is explicit and complete, with a crosswalk showing no OPENING-01 intent lost.
- **+13** — no accepted artefact modified; open decisions surfaced rather than buried; ten ODs destinationed with options and consumption points.

Disclosures (not score-reducing, stated for the record): all eight packs are CANDIDATE; no executable realisation or validation run was performed; the design-level verdicts for AC-WSF-7/8/15 rest on accepted models of record rather than demonstrated operation; the §2 reconciliation applies the acts-supersede rule and awaits Authority confirmation.
