# Output 2 — ECOS-F ADR Clustering

Analysis of where multiple ECOS-F findings represent a single architectural concern, with **Merge / Split / Keep Independent** recommendations for each candidate group. This document makes explicit the clustering decisions that produced the register's numbering (the gaps between candidate numbers are the merge boundaries).

---

## 1. Clustering Method

Findings were tested against three criteria drawn only from the source documents:

1. **Single decision boundary** — the findings share one architectural question ("what is X and what does it mean to be X?"). If yes → candidate for merge into one ADR family.
2. **Single stewardship owner and lifecycle** — the findings are stewarded by the same service, under the same governance treatment and supersession trail. If yes → merge is safe.
3. **Independent decision drivers** — findings that can change for different reasons (different open questions, different owners, different change cadence) are kept independent or split, even when adjacent.

Supersession was applied as a boundary-drawing rule: where a later document explicitly supersedes an earlier position, the superseded finding does **not** become a separate candidate; it is absorbed into the surviving cluster (e.g. "Merged From" → "Evolved From", F:4.13; provenance preservation-and-minimisation, F:11.27 superseding F:11.8; F:12 lifecycle/archive positions superseding earlier explorations).

---

## 2. Clusters Explicitly Tested

### 2.1 Hydration / Caching / Replication / Placement — MERGE

- **Findings:** F:10.5, F:10.11–10.12, F:10.15–10.21, F:10.28–10.32.
- **Recommendation: MERGE → DF-C (Placement Policy Framework — displaced concern, Register Reconciliation Act 2026-01).** Formerly CAND-0136; that candidate number now identifies the Discovery-layer Discovery Analytics Model. The merge recommendation travels with the recommissioned Distributed Fabric track candidate.
- **Rationale:** F:10.16 and F:10.19 establish the four as *independent but cooperating concerns*, each serving a distinct purpose (usefulness / performance / survivability / optimisation), each independent of knowledge authority, and all governed by one policy-driven, evidence-informed decision model (Governance → Policies → Evidence → Operational Decision). The binding architectural decision is the framework — independence of the mechanisms, policy-driven placement, and the neutrality invariant. Authoring them as four separate ADRs would force each to restate the framework; one ADR can author the framework and the four mechanisms as sub-decisions within it.
- **Boundary note:** the *failure-state* side of placement (recovery, backup, tiering) belongs to Operations (CAND-0144), not here — placement governs acquisition and location, not preservation consequence.

### 2.2 Assertions / Relationships / Engrams — boundary resolution, NOT a merge

- **Findings:** F:2.4–2.5 (Assertions), F:3 all (Relationships), F:5 all (Engrams), F:4.5 (tripartite distinction), F:3.12 (polymorphic participants).
- **Recommendation: KEEP INDEPENDENT — three ADRs (CAND-0117, CAND-0119, CAND-0123) with one shared boundary statement.**
- **Rationale:** The overlap the commission flagged (Assertions/Relationships/Engrams) is real but already resolved *as a distinction* by the corpus: the tripartite rule (Perspective = why, Lens = how, Engram = what — F:4.5) plus the stewardship split (Lattice owns facts, Synaptic owns meaning between facts — F3-D1/D2) plus polymorphic participation (F:3.12, F3-D6) means each artefact class has its own decision boundary, owner, lifecycle and open questions. What *is* shared is the pattern of "first-class fabric artefact with assertion-grade metadata" (Addendum B working models) — that pattern is carried by CAND-0115 (ontology) and the individual ADRs reference it, rather than a merged "artefact model" ADR being invented. No merged candidate exists in the corpus and none is created here.
- **Dependency note:** CAND-0123 (Engram) *consumes* Assertions and Relationships as inputs and is authored after both; this is a dependency, not a merge candidate.

### 2.3 Engram findings — MERGE (within the Engram ADR)

- **Findings:** F:5 all, F:4.13 (evolution vocabulary), F:4.18 (single-perspective ownership), F:6 §10 (engram outputs), F:1.9.
- **Recommendation: MERGE → CAND-0123.**
- **Rationale:** All engram decisions share one boundary — "what is an understanding trace and how does it behave" — one producer (Synthesis), one authority regime (governable independent of source assertions), and one supersession trail ("Evolved From" replaces "Merged From"; evolution is an Understanding Event, not a structural merge). F:4.13's evolution vocabulary and F:4.18's ownership rule are absorbed rather than separated.

### 2.4 Understanding process findings — MERGE (within the Understanding ADR)

- **Findings:** F:6 all — process boundary, goals, strategies, providers, flows, promotion, determinism, replay, human participation.
- **Recommendation: MERGE → CAND-0124.**
- **Rationale:** These are all facets of one question: "how does Understanding occur and what may it affect". The Goal/Strategy/Provider triad, the candidate-promotion principle ("Understanding may propose; owning systems decide"), and the flow taxonomy (Direct/Serial/Parallel/Federated/Engram Rehydration/Hybrid — sourced from F4-OQ2, closed) are only meaningful together. Splitting goals or providers out now would pre-empt open questions (F6-OQ1/OQ2) that the corpus assigns to the single model.

### 2.5 Perspective / Lens — MERGE (within one ADR)

- **Findings:** F:4 all; F4-OQ2/OQ5 closed.
- **Recommendation: MERGE → CAND-0122 (Perspective and Lens Registry Model).**
- **Rationale:** Perspective and Lens are distinct concepts but one registry artefact family with one lifecycle model (Draft → Review → Approved → Active → Superseded → Archived), one governance treatment, and one composition mechanism (Lens Chains, F:4.19). Splitting them would separate "why" from "how" at the exact seam the corpus deliberately joins. Authoring note: Lens and Perspective changes must remain versioned and governed as separate artefact classes within the merged ADR (F:4.15/F:4.20).

### 2.6 Assertion / Fact / Behaviour findings — MERGE in two layers

- **Findings:** F:2.4–2.5, §2.11–2.13 (Assertion structure); F1-D5 (Facts = Assertions + Fact Status); F:2.3/§2.5 (Behaviour profiles).
- **Recommendation: MERGE into two ADRs → CAND-0117 (Assertion Model: structure, self-containment, evidence, provenance) and CAND-0118 (Fact Status and Behaviour Profiles: facthood ladder, knowledge behaviour).**
- **Rationale:** Structure and semantics share the assertion boundary but have different change drivers: the structural model is settled at data-model level (Provisional Addendum B), while fact-status assignment governance (F1-OQ3) and behaviour-profile governance are open governance questions likely to move independently. Two ADRs keep the structural decision stable while the governance ladder evolves.

### 2.7 Relationship findings — MERGE in three layers

- **Findings:** F:3 all, §9 (vocabulary), Addendum B (aggregates, F:3.13/3.14, F3-OQ10).
- **Recommendation: MERGE into three ADRs → CAND-0119 (Relationship Model: stewardship split, lifecycle, participants, state), CAND-0120 (Layered Vocabulary: core/extended/emergent tiers), CAND-0121 (Storage Representation and Aggregates: operational layer).**
- **Rationale:** The conceptual model (CAND-0119) is the settled core. Vocabulary has its own change cadence and governance path (candidate acceptance, F:3 §9 / A.3). Aggregates are explicitly *operational optimisation, not conceptual model* (F:3.14) with a materialisation decision deliberately deferred to ADR extraction (F3-OQ10) — that deferral is a different decision from the model itself, so it earns its own (small, optional) ADR.

### 2.8 Discovery context findings — MERGE

- **Findings:** F:9.8, F:9.11–9.14 — sessions, activation states, trees, snapshots, windows, logical/physical pruning, decay modes.
- **Recommendation: MERGE → CAND-0131 (Discovery Context Model).**
- **Rationale:** All five mechanisms are expressions of one decision: "discovery is stateful, history-preserving and reversible" (Preserve History, Prune Activation, Retain Lineage, Avoid Deletion). Sessions, states, trees, snapshots and pruning share the same immutability semantics and the same lineage model; splitting would fragment a single state-machine decision.

### 2.9 Discovery model vs context vs ranking — KEEP INDEPENDENT

- **Recommendation: CAND-0130 (model and boundary), CAND-0131 (context), CAND-0132 (ranking) remain three ADRs.**
- **Rationale:** 0130 fixes the *boundary* (governance filter → collection filter → discovery → candidate set → understanding; the Understanding Input contract, F:9.7) — a stewardship seam decision. 0131 fixes *state*. 0132 fixes *strategy selection over identical candidate sets* and is explicitly open-ended (F9-OQ2) with pluggable mechanisms. Different owners of change; separate ADRs.

### 2.10 Exchange modes / agreements / subscription / provenance — MERGE

- **Findings:** F:11 §1–12, §14, §16, §17, §19 — five modes, agreement artefacts, subscription semantics, provenance position.
- **Recommendation: MERGE → CAND-0139 (Knowledge Exchange Modes and Agreements).**
- **Rationale:** The five modes (Import / Shared Reference / Subscription / Mirror / Federation) are one taxonomy decision; agreements are the mechanism through which *all* modes are granted; provenance handling (preserved, extended, minimised — F:11.27 final) is a property of exchange itself. One decision boundary: "how does knowledge move between independent fabrics".

### 2.11 Trust / alignment vs exchange mechanics — KEEP INDEPENDENT

- **Recommendation: CAND-0140 (Federation Trust and Governance Alignment) separate from CAND-0139.**
- **Rationale:** Trust levels and governance alignment (0–3) determine *which* modes are permitted — a governance-decision layer over exchange, with its own open mechanism questions (F11-OQ1/OQ8). It is consumed by exchange and by Bridge Lattices, but changes for different reasons (governance evolution) than exchange semantics.

### 2.12 Bridge Lattices — KEEP INDEPENDENT

- **Recommendation: CAND-0141 separate.**
- **Rationale:** A deployment/exchange *pattern* (preferred for cross-organisational exchange, F:11.22) with its own open ownership model (F11-OQ6). It builds on 0139 + 0140 but is not part of either decision boundary.

### 2.13 Governance scope / acceptance / challenge — MERGE

- **Findings:** F:7 all — scope, separations (authority/attribution, ownership/stewardship/visibility), admissibility vs acceptance, candidate flow, challenge, provenance tiers, automation.
- **Recommendation: MERGE → CAND-0126 (Governance Stewardship Model).**
- **Rationale:** One cross-cutting framework with per-artefact-type rules — the corpus explicitly positions it as "one common framework" with F:7-D1 (shared ecosystem capability, tentatively accepted). Splitting acceptance from challenge from scope would break the single framework decision.

### 2.14 Formal governance mechanisms — SPLIT OUT to future ADRs

- **Findings:** F7-OQ1–OQ5, FC3, FC7 — policy representation, governance registry artefacts, RBAC, challenge workflow, automation conditions, audit profiles.
- **Recommendation: SPLIT (defer) — future GOV-programme ADR set.**
- **Rationale:** The corpus explicitly defers these to the GOV programme. They change for governance-programme reasons, not stewardship-model reasons. Recorded as un-numbered Future-Concern candidates; not authored now.

### 2.15 Node / mesh membership — MERGE

- **Findings:** F:10.9, F:10.22–10.25 — leases, eight-state lifecycle, bootstrap validation, drain/transfer, sleep states.
- **Recommendation: MERGE → DF-B (Node and Mesh Membership Model — displaced concern, Register Reconciliation Act 2026-01).** Formerly CAND-0135; that candidate number now identifies the Discovery-layer Federated Discovery Exchange Model. The merge recommendation travels with the recommissioned Distributed Fabric track candidate.
- **Rationale:** One decision: how nodes participate in the mesh over time. Lease mechanics, lifecycle states and responsibility transfer are aspects of the same state machine. (Sleep semantics are Provisional within the same ADR — F10-OQ7.)

### 2.16 Lifecycle / storage tiers — MERGE (archive model lands in CAND-0144)

- **Findings:** F:12.1–12.2, F:12.9–12.11 (FINAL positions).
- **Recommendation: MERGE → CAND-0143 (Knowledge Lifecycle and Storage Tiering).**
- **Rationale:** The lifecycle state machine (Active → Ageing → Decaying → Review → Archive → Rehydrate/Delete), the review model and the storage tiers (Hot/Warm/Cold/Archive/Dark) are one decision: how knowledge ages and where it lives. The Dark Tier is the lifecycle's deletion terminal — a storage tier holding deletion metadata (proof of deletion), not a separate storage decision; the archive *model* (active-exclusion and rehydration, F:12.6) is absorbed into CAND-0144 alongside snapshots and recovery.

### 2.17 Snapshots / backups / recovery / persistence tiers — MERGE

- **Findings:** F:12.3–12.8 (FINAL positions).
- **Recommendation: MERGE → CAND-0144 (Preservation, Snapshot, Backup and Recovery Model).**
- **Rationale:** One decision: what must survive, in what form, and how it is restored. The four persistence tiers, layered snapshot manifest, archive model and recovery ordering are a single preservation architecture. (Mirrors the 0143 split: lifecycle governs *when* knowledge changes state; preservation governs *what persists*.)

### 2.18 Re-evaluation / contradiction / engram review / import re-evaluation — MERGE

- **Findings:** F:10.6–10.8, F:11.10, F:5.9.
- **Recommendation: MERGE → CAND-0137 (Mesh Re-Evaluation and Contradiction Model).**
- **Rationale:** One principle — "databases reconcile state; Lattice reconciles understanding" — expressed through one pipeline (confidence → relationship → governance → understanding review) and one outcome taxonomy (Accepted/Enriched/Contradictory/Governance Review/Understanding Review). Contradiction-as-relationship, engram stale-marking and import re-evaluation are the same mechanism applied at different entry points.

### 2.19 Declaration / storage / execution independence — KEEP INDEPENDENT (with optional successor)

- **Recommendation: CAND-0116 stands alone; Chord Knowledge Representation is an un-numbered optional successor.**
- **Rationale:** The independence principle (F:2.8–2.9) is settled and small. Which artefact classes become Chord constructs is deliberately open (F4-FC4, F5-FC8) and would be a separate, per-artefact-family decision.

### 2.20 Collection Model — MERGE (single ADR; eventing deferred)

- **Findings:** F:8 all (Decisions F8-D1–D10; Addendum A).
- **Recommendation: MERGE → CAND-0128 (single ADR).** Collection subscription/eventing is deferred to the optional Collection Subscription and Eventing ADR (F8-OQ3, paired with the exchange event taxonomy F11-OQ5).
- **Rationale:** Membership, visibility, lifecycle, defaults, split/merge and subscription-as-interest share one boundary — "what is a Collection and how does it bound the Fabric" — under one steward (Lattice). The eventing model is the one element with a genuinely separate change driver and undefined semantics, so it is deferred.

---

## 3. Disposition Summary

| Cluster area | Findings / examples | Disposition | Lands in |
|---|---|---|---|
| Hydration, caching, replication, placement | F:10.5, F:10.11–10.12, F:10.15–10.21, F:10.28–10.32 | **Merge** | DF-C (displaced concern, Register Reconciliation Act 2026-01; formerly CAND-0136) |
| Assertions, relationships, engrams (overlap) | F:2.4–2.5, F:3, F:5, F:4.5 | **Keep independent** (boundary resolved by tripartite rule + stewardship split) | CAND-0117 / 0119 / 0123 |
| Engram lifecycle, evolution, ownership, outputs | F:5, F:4.13, F:4.18, F:6 §10 | **Merge** | CAND-0123 |
| Understanding process, goals, strategies, providers, flows | F:6 all | **Merge** | CAND-0124 |
| Perspective + Lens + Lens Chains | F:4 all | **Merge** | CAND-0122 |
| Assertion structure vs fact status/behaviour | F:2.4–2.5, F1-D5, F:2.3 | **Merge in two layers** | CAND-0117 / 0118 |
| Relationship model / vocabulary / aggregates | F:3, §9, Addendum B | **Merge in three layers** (aggregates kept independent of the model ADR) | CAND-0119 / 0120 / 0121 |
| Discovery sessions, states, trees, snapshots, pruning | F:9.8, F:9.11–9.14 | **Merge** | CAND-0131 |
| Discovery model / context / ranking | F:9.1–9.10 vs 9.11–9.14 vs 9.3 | **Keep independent** | CAND-0130 / 0131 / 0132 |
| Exchange modes + agreements + subscription + provenance | F:11 §1–12, §14, §16–19 | **Merge** | CAND-0139 |
| Trust and governance alignment | F:11 §15, §18 | **Keep independent** | CAND-0140 |
| Bridge Lattices | F:11.22 | **Keep independent** | CAND-0141 |
| Governance scope + acceptance + challenge | F:7 all | **Merge** | CAND-0126 |
| Formal governance mechanisms (RBAC, policy, workflows, audit) | F7-OQ1–OQ5, FC3, FC7 | **Split (defer to GOV programme)** | Un-numbered future |
| Node/mesh membership, leases, lifecycle | F:10.9, F:10.22–10.25 | **Merge** | DF-B (displaced concern, Register Reconciliation Act 2026-01; formerly CAND-0135) |
| Lifecycle + archive + storage tiers | F:12.1–12.2, 12.9–12.11 | **Merge** | CAND-0143 |
| Snapshots + backups + recovery + persistence tiers | F:12.3–12.8 | **Merge** | CAND-0144 |
| Re-evaluation + contradiction + engram review + import re-eval | F:10.6–10.8, F:11.10, F:5.9 | **Merge** | CAND-0137 |
| Chord declaration independence | F:2.8–2.9 | **Keep independent** (+ optional successor ADR) | CAND-0116 |
| Collection model (membership, visibility, subscription-as-interest) | F:8 all | **Merge (single ADR); eventing deferred** | CAND-0128 (+ optional eventing ADR) |
| Ranking strategies | F:9.3 | **Keep independent** | CAND-0132 |
| Relationship aggregates (operational layer, independent of the model ADR) | F:3.13–3.14, F3-OQ10 | **Keep independent (optional)** | CAND-0121 |

---

## 4. Supersession Ledger (boundary-affecting)

| Later position | Supersedes | Effect on clustering |
|---|---|---|
| "Evolved From" lineage vocabulary (F:4.13) | "Merged From" | Absorbed into CAND-0123; no separate lineage-vocabulary ADR |
| Engram participants polymorphic (F:3.12) | Engrams-as-containers | Absorbed into CAND-0119 participant model and CAND-0123 |
| Provenance preserved **and** minimised (F:11.27) | Absolute preservation framing (F:11.8) | Absorbed into CAND-0139 as one provenance position |
| F:12 lifecycle and archive model (FINAL) | Earlier exploratory lifecycle/archive positions across F:2–F:11 | F:12 positions define CAND-0143/0144 outright |
| Exchange §16–§19 semantics (final) | Earlier §1–12 exploratory framing | §16–19 govern CAND-0139 mode/agreement semantics |
| F:4.5 tripartite distinction (settled) | Earlier exploratory perspective/engram boundary | Fixes the three-way split in §2.2 above |
| F:10.16/F:10.19 independence-with-cooperation | Any implicit single "data movement" concern | Justifies the single Placement Policy Framework ADR (CAND-0136) |
| Iceberg preservation stewardship (N:2; F:12 final positions) | F:2.7's provisional Lattice archival/persistence ownership | Preservation/tiering/snapshot/backup stewardship assigned to Iceberg in CAND-0123/0143/0144 |

---

## 5. Resulting Register Shape

The merge decisions explain the register's numbering gaps (0125, 0127, 0133, 0138, 0142 are unallocated because adjacent findings were merged into a single ADR each): 26 numbered ADR candidates across 10 concern areas, plus 4 optional and 15+ future-concern un-numbered candidates. No cluster merged across stewardship boundaries; no finding was split away from its parent decision against the corpus's own framing.

**Cluster Reconciliation (Register Reconciliation Act 2026-01, Determination 6).** CAND-0134, CAND-0135 and CAND-0136 were re-titled by the Wave 8 Commissioning Plan and are reassigned to the **Discovery family** (Discovery cluster now: ADR-0126, ADR-0127, ADR-0128, CAND-0134, CAND-0135, CAND-0136, CAND-0137). The former Group DF cluster is reconstituted as the **Distributed Fabric cluster** holding three displaced, uncommissioned concerns — DF-A (Distributed Fabric Foundations), DF-B (Node and Mesh Membership Model), DF-C (Placement Policy Framework) — pending permanent candidate-number assignment. The merge recommendations in §2.1 and §2.15 travel with DF-C and DF-B respectively. No cluster merges across stewardship boundaries under the reconciliation.
