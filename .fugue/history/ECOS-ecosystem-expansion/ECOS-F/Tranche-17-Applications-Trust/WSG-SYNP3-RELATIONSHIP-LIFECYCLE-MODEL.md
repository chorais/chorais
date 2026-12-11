# WSG-SYNP3 — Relationship Lifecycle Model (SYN-R1)

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 (Synaptic)
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05-DISPOSITION-01)
Classification: Stewardship Service Design Review — Relationship Lifecycle Model

## 1. Purpose

Delivers commission §7: SYN-R1, the Relationship Lifecycle Model — the minimum chain Knowledge → Relationship Formation → Relationship Classification → Relationship Use → Relationship Evolution → Relationship Preservation, with the stewardship owner of every stage grounded in accepted doctrine. This is the relationship-side counterpart to the ratified understanding lifecycle (WSG-SYN3, L-1..L-11).

## 2. Lifecycle Model Of Record (SYN-R1)

```text
Knowledge
    ↓
Relationship Formation
    ↓
Relationship Classification
    ↓
Relationship Use
    ↓
Relationship Evolution
    ↓
Relationship Preservation
```

| Stage | Concern | Stewardship Owner | Doctrine Ground | Notes |
|---|---|---|---|---|
| R-0 | **Knowledge** — the artefacts between which meaning exists | Lattice | NOM §3; knowledge-ontology §12 ("Knowledge / is not dependent upon Relationships"); F:2.8 | Relationships connect knowledge structures (knowledge-ontology §10) but knowledge exists independently; the lifecycle begins downstream of knowledge existence, never at knowledge creation. |
| R-1 | **Relationship Formation** — correlation that a connection may exist | Synaptic | synaptic-model §4 (three origins); §5 ("Correlation exists. / Meaning may still be uncertain."); NOM §4 (Relationship Formation) | Candidates arise from three origins: Content-Derived (ingestion may produce Knowledge Assertions *and* Relationship Assertions simultaneously), Understanding-Derived (perspective-relevant, Engram-participating; "Understanding events may originate relationships; Synaptic stewards them"), Synaptic-Derived (fabric-wide correlation "not visible within individual content items"). User-Created is a further provenance class (Addendum B). Formation output is a *candidate*, never an accepted relationship. |
| R-2 | **Relationship Classification** — determining *how* the connection exists | Synaptic proposes; Governance decides; human escalation where required | synaptic-model §10 (Discovery vs Classification — "These responsibilities are separate."); §9 (Core/Extended/Emergent vocabulary; Emergent types "enter as candidates requiring classification and acceptance"); ADR-0124 Det 3 ("Synaptic … may propose. / Governance decides."); Addendum B (Classification: Automatic/Human Reviewed/Governed/Ratified) | Discovery ("Determining that a connection exists") and Classification ("Determining How") are separate responsibilities (§10). Classification assigns type against the vocabulary of record, confidence, and classification state. Final acceptance policy is doctrine-open (A.2, F3-FC1) and routed to Implementation-05. |
| R-3 | **Relationship Use** — consumption as context by fabric services | Consuming service executes (Synthesis at formation, Pathfinder at traversal); Synaptic stewards the substrate | WSG-SYN3 L-3 (Relationship Context stage); PF-DIFF-002 (one-hop expansion over admissible FA-RELATIONSHIP records); D04-D2 KF-2 (corpus-scoped relationship projection: Type/Direction/AcceptanceState/Confidence/Strength); distributed-fabric-model F:10.4 ("discovered through Fabric Services") | Use is declared-context consumption, corpus-scoped, never widening. Relationship state gates use inside consumers (acceptance ranking B-3, vocabulary PF-RIV-1, visibility B-7) but the gates are scope/governance-derived. Relationship Influence is DEMONSTRATED at this stage (see WSG-SYNP6 §3). |
| R-4 | **Relationship Evolution** — how the connection changes over time | Synaptic | synaptic-model §6 (strengthen/weaken/decay/contradict/merge/split/superseded/archived — "without requiring mutation of the underlying Assertions"; confidence 0.4→0.7→0.95); §7 ("Relationship confidence is not itself Knowledge. / Relationship confidence is: / Relationship State / maintained by Synaptic"); §8 ("Synaptic evolves confidence. / Lattice stores resulting knowledge.") | Evolution operates on relationship state, never on the underlying assertions. When confidence evolution justifies a new assertion, the derived-assertion seam applies: "The relationship evidence remains Synaptic concern. / The newly created Assertion becomes a Lattice concern" (§8). Lifecycle states of record (Addendum B): Proposed/Active/Superseded/Archived/Expired. |
| R-5 | **Relationship Preservation** — survival of relationship structures and history through time | Iceberg (temporal mechanisms); Lattice (persistence of Tier 1 records) | operational-model §4 Tier 1 (Relationships "Must Persist", failure impact "Knowledge Loss"); §9 (recovery sequence restores Relationships; Relationship Snapshot layer stores Relationships + Relationship Metadata); §3 ("Decay indicates a need for review. / Decay does not imply deletion."); NOM §7; WSF-D1 §7 (Iceberg conceptual boundary) | The decay principle fixes the division: review driven by decay is Synaptic stewardship; retention, snapshots, archives, rehydration and recovery are preservation/persistence concerns. Physical storage placement of relationship records is doctrine-open (A.6) — routed to Implementation-05; stewardship ownership is not open. |

## 3. Where The Relationship Lifecycle Meets The Understanding Lifecycle

The two ratified lifecycles interlock at exactly two declared seams, and both are proposal-shaped:

1. **R-3 → L-3 (Use):** relationship context enters understanding formation as declared substrate at stage L-3 (WSG-SYN3), corpus-scoped per D04-D2 KF-2. Influence flows forward; ownership does not.
2. **L-11 → R-1 (Origin):** understanding outputs originate Understanding-Derived relationship candidates (synaptic-model §4; understanding-model §10 — "Understanding may propose. / Owning systems decide." ADR-0124 Det 3 confirms Synaptic as the owning steward). Formation of understanding never evolves relationship state directly.

Everything else in the relationship lifecycle — formation candidacy, classification, evolution, preservation — is internal to the R-chain under Synaptic's stewardship with Governance deciding acceptance.

## 4. Lifecycle Contradiction Sub-Model

Contradiction participates in the lifecycle at three stages without ever being a lifecycle *transition of authority*: it is formed as a candidate relationship (R-1, Contradicts/Challenges per the fabric candidate types), used as context that shapes understanding (R-3), and evolved as contradiction pressure on relationship state (R-4). Fabric doctrine fixes its character: "Contradictions are relationships. / Contradictions are not deletion events." (distributed-fabric-model); Synaptic "models contradiction. / Synaptic does not necessarily resolve contradiction" (synaptic-model §11); engram-level conflict remains distinct from Relationship Contradiction (F:1.9). The contradiction *surfacing mechanism* is doctrine-open (A.4) and routed to Implementation-05.

## 5. Deferred Lifecycle Concerns (Recorded, Not Designed)

- **Relationship persistence strategy** (A.6): open — routed to Implementation-05.
- **Contradiction detection/surfacing mechanism** (A.4): open — routed to Implementation-05.
- **Governance/acceptance policy for relationships** (A.1, A.2, F3-FC1): open — routed to Implementation-05 (governance gating design).
- **Fabric-wide/mesh relationship governance** (A.5) and **relationship provenance model** (A.7): open — routed to Implementation-05 / future fabric commissions.
- **Aggregate materialisation** (F12-OQ2, F3-OQ10: Persisted/Rebuilt/Cached/Snapshot Included): open — routed to Implementation-05; note "Implementations may provide relationship aggregates" (operational-model §10) and aggregates "do not replace Relationships as first-class Synaptic artefacts" (synaptic-model F:3.13).

## 6. Threshold Contribution

- TD-WSG-SYNP-3 (0 ownership ambiguities): every lifecycle stage carries a named stewardship owner with cited doctrine; deferred items are open *policy/mechanism* questions with recorded destinations, not ownership questions.
- TD-WSG-SYNP-4 (0 unattributed relationship responsibilities): the R-0..R-5 attribution table is complete; the two cross-lifecycle seams (Use, Origin) are attributed explicitly.

## 7. Source Register

- synaptic-model.md §4, §5, §6, §7, §8, §9, §10, §11, F:3.13, Addendum A (A.1–A.7), Addendum B (shared-understanding/F:3)
- knowledge-ontology.md §10, §12, F:1.9 (F:1); knowledge-foundations.md F:2.8 (F:2); understanding-model.md §10 (F:6)
- operational-model.md §3, §4 Tier 1, §9, §10 (F:12); distributed-fabric-model.md F:10.4, Contradiction Relationship Model (F:10)
- NOM §3, §4, §7
- docs/adr/ADR-0124-governance-stewardship-model.md Determination 3
- WSG-SYN3 (L-3/L-11 interlock); WSG-PFR3 §2/§5 (PF-DIFF-002); WSG-D04-D2 Artefact Projection Matrix (KF-2); WSG-SYN-EC3 (FX-C); WSF-D1 §7
