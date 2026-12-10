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
