# WSG-SYNP1 — Synaptic Definition Report

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 (Synaptic)
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05-DISPOSITION-01)
Classification: Stewardship Service Design Review — Definition

## 1. Purpose

Delivers commission §5: the definition of Relationship Stewardship and the explicit answer to why Synaptic exists. Boundary doctrine of record: "A stewardship boundary represents ownership of a conceptual concern rather than an implementation technology" (service-nomenclature-and-stewardship-model §1 — hereafter NOM §1). Every substantive claim is cited to accepted doctrine or programme records.

## 2. Definition of Relationship Stewardship

**Definition (determined):** Relationship Stewardship is the ownership of *meaning between knowledge* — the discovery, classification, correlation, confidence, strength, decay, contradiction and lifecycle of the structures that connect knowledge artefacts — as a distinct stewardship concern from the knowledge itself, from discovery of knowledge, and from formation of understanding.

**Definition of Synaptic (Fact, cited):** "Synaptic owns meaning between knowledge. / Synaptic does not own knowledge." (NOM §4). The stewardship map assigns:

```text
Synaptic
    ↓
Relationship Stewardship
```

(NOM §2). Synaptic's owned concern set (NOM §4, verbatim):

```text
Relationship Formation

Relationship Discovery

Relationship Classification

Relationship Confidence

Relationship Strength

Relationship Decay

Relationship Contradiction

Relationship Lifecycle
```

The Synaptic model states the split from the Lattice side with equal force: "Lattice owns facts. / Synaptic owns meaning between facts." (synaptic-model §2). Its provisional position of record: Synaptic is a "fabric-wide relationship stewardship engine responsible for modelling, maintaining and evolving meaning between knowledge structures over time" (synaptic-model, Provisional Position).

## 3. What Synaptic Is — And What It Is Not

**Is (Fact, synaptic-model §3):**

```text
A Relationship Stewardship Engine

and

an Understanding Correlation Engine
```

— "responsible for discovering, maintaining and evolving relationships throughout the Knowledge Fabric."

**Is not (Fact, synaptic-model §3):**

```text
A Graph Database

A Knowledge Store

An Assertion Store
```

This negative definition is load-bearing: it establishes that Synaptic is defined by *stewardship of meaning*, not by storage technology or by the artefacts it operates upon.

## 4. Why Synaptic Exists

Four doctrinal grounds, none of which could be satisfied by any other accepted stewardship service:

**G-1 — Knowledge and its connections are distinct concerns (Fact).** "Relationships are distinct from Assertions" (knowledge-ontology §10). The ontology makes the dependency asymmetric and directional: "Knowledge / is not dependent upon Relationships. / However: / Knowledge Fabric / is." (knowledge-ontology §12). A fabric without a relationship steward has no owner for the very property that makes it a fabric rather than a pile of records.

**G-2 — Meaning between facts arises from three distinct origins that need one steward (Fact, synaptic-model §4).** Relationships are Content-Derived (content ingestion may produce Knowledge Assertions *and* Relationship Assertions simultaneously), Understanding-Derived (perspective-relevant relationships, which "may only be relevant within particular perspectives" and "become part of Engrams"), and Synaptic-Derived (correlation across Assertions, Relationship Assertions, Engrams and Collections "not visible within individual content items"). No single-origin owner can steward all three; the cross-cutting origin is precisely why stewardship must be fabric-wide (synaptic-model §13: "Cross-collection correlation is considered a core capability").

**G-3 — Relationship state is independent, dynamic and not itself knowledge (Fact).** "Relationships possess independent lifecycle. / They are not immutable" (synaptic-model §6) — they may strengthen, weaken, decay, contradict, merge, split, be superseded or be archived "without requiring mutation of the underlying Assertions" (synaptic-model §6), with confidence evolving (0.4 → 0.7 → 0.95) as evidence accumulates. And critically: "Relationship confidence is not itself Knowledge. / Relationship confidence is: / Relationship State / maintained by Synaptic" (synaptic-model §7). Something must own that state; the doctrine names Synaptic.

**G-4 — Perspective-dependence and lifecycle independence require a dedicated seam (Fact).** "Relationships are perspective-dependent. Assertions are not" (knowledge-foundations F:2.8); "Assertion lifecycle and relationship lifecycle are independent concerns" (knowledge-foundations F:2.11). The perspective-dependence of relationships is exactly what makes them *meaning* rather than *fact*: the same assertion supports different relationship structures under different perspectives while "The shared assertion remains unchanged" (F:2.8).

**Closing principle of record (Fact, synaptic-model closing):** Assertions are knowledge; Relationships are meaning between knowledge; Engrams are understanding of knowledge — Synaptic maintains meaning, Lattice maintains knowledge.

## 5. What Synaptic Owns — And What It Does Not Own

**Owns (Fact, NOM §4 + synaptic-model §2):** the eight-concern set of §2 above, exercised over all fabric relationship classes — Assertion↔Assertion, Assertion↔Engram, Engram↔Engram (synaptic-model §14/§15; knowledge-ontology §10) — across Content, Assertions, Engrams, Understanding Structures, Collections, Knowledge Domains and Mesh Nodes, "subject to governance constraints" (synaptic-model §13).

**Does not own (Fact, cited in each case):**

- Knowledge itself, assertions, or authority over them — "Lattice owns facts" (synaptic-model §2); "Lattice owns knowledge. / Lattice does not own meaning between knowledge." (NOM §3).
- Persistence and storage of knowledge records — Lattice owns Persistence (NOM §3). The relationship-persistence *strategy* is doctrine-open (synaptic-model Addendum A.6); what is not open is that relationships are Tier 1 artefacts that "Must Persist" (operational-model §4, Tier 1) and that stewardship and storage representation are independent concerns (synaptic-model F:3.14).
- Understanding formation — "Understanding represents: Reasoning Applied To Knowledge" (understanding-model §2); Synaptic contributes substrate and correlation, never formation (analysis in WSG-SYNP2 §4).
- Discovery of knowledge — "Pathfinder finds knowledge. / Pathfinder does not create knowledge." (NOM §5). Synaptic's Relationship Discovery is discovery *of connections between known knowledge*, a distinct concern (synaptic-model §10; analysis in WSG-SYNP2 §3).
- Governance outcomes — "Understanding, Lattice and Synaptic may propose. / Governance decides." (ADR-0124 Determination 3). Synaptic proposes; it never decides (analysis in WSG-SYNP2 §5).
- Preservation through time — Iceberg owns Preservation Stewardship (NOM §7); Synaptic maintains lifecycle state, Iceberg owns temporal retention (analysis in WSG-SYNP2 §6).

## 6. The Emergence Seam — Derived Assertions

One consequence of the definition deserves its own statement because it is where Synaptic's stewardship touches knowledge without owning it: "Synaptic may cause new Assertions to emerge" (synaptic-model §8). When relationship evidence justifies a derived assertion, "The relationship evidence remains Synaptic concern. / The newly created Assertion becomes a Lattice concern" (synaptic-model §8), under the principle "Synaptic evolves confidence. / Lattice stores resulting knowledge" (synaptic-model §8). The seam is one-directional and proposal-shaped: Synaptic proposes, the certified admission pipeline (under governance) admits. This is the relationship-side instance of the programme-wide acceptance model (ADR-0124 Determination 3).

## 7. Determination

**Determination (Confidence: High):** Synaptic is the Knowledge Fabric's steward of Relationship Stewardship — the modelling, maintaining and evolving of meaning between knowledge structures over time — existing because knowledge, its connections, and understanding are three distinct concerns requiring three distinct owners, and because relationship state is independent, dynamic, perspective-dependent and not itself knowledge. Synthesis is Understanding Stewardship; RegistryHub is Meaning-*Definition* Stewardship (Registry Stewardship); Synaptic is Meaning-*Between-Knowledge* Stewardship. The three are adjacent but non-overlapping; the full boundary analysis is WSG-SYNP2.

**Evidence discipline:** all claims marked (Fact) are verbatim-cited to accepted doctrine or accepted records; no Inference or Assumption is load-bearing in this report. One doctrine-open item is carried honestly: the relationship persistence strategy (A.6) is unresolved and is routed to Implementation-05 in WSG-SYNP6 §7.

## 8. Threshold Contribution

- TD-WSG-SYNP-3 (0 ownership ambiguities): Synaptic's owned set is stated verbatim from NOM §4 and synaptic-model §2; the non-owned set is stated with a cited owner for each exclusion — no unattributed responsibility remains.
- TD-WSG-SYNP-1 (100% of stewardship boundaries analysed): boundary execution is WSG-SYNP2; this report establishes the positive definition the boundaries are analysed against.

## 9. Source Register

- service-nomenclature-and-stewardship-model §1, §2, §3, §4, §5 (shared-understanding/NOM)
- synaptic-model.md §2, §3, §4, §5, §6, §7, §8, §13, §14, §15, Provisional Position, closing principle, F:3.14, Addendum A.6 (shared-understanding/F:3)
- knowledge-ontology.md §10, §12 (F:1)
- knowledge-foundations.md F:2.7–F:2.11 (F:2)
- understanding-model.md §2 (F:6)
- operational-model.md §4 Tier 1 (F:12)
- docs/adr/ADR-0124-governance-stewardship-model.md Determination 3
- WSG-SYNP2 (boundary analysis), WSG-SYNP3 (lifecycle), WSG-SYNP6 (determination)
# WSG-SYNP2 — Synaptic Stewardship Boundary Analysis

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 (Synaptic)
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05-DISPOSITION-01)
Classification: Stewardship Service Design Review — Boundary Analysis

## 1. Purpose

Delivers commission §6: the six mandatory boundary reviews (RegistryHub, Pathfinder, Synthesis, Governance, Iceberg, Lattice), each answering the mandated question with cited doctrine, plus the Stewardship Boundary Matrix. Boundary doctrine of record: "A stewardship boundary represents ownership of a conceptual concern rather than an implementation technology" (NOM §1).

## 2. RegistryHub — Why Relationship Stewardship Is Not Registry Stewardship

**Responsibility of record:** Registry Stewardship — Registry Meaning, Registry Resolution; RegistryHub owns "Perspectives / Lenses / Goals / Strategies / Capabilities / Registrations / Definitions" (NOM §8) and provides canonical definitions consumed by Knowledge Fabric services.

**Answer:** RegistryHub stewards *declared meaning* — definitions, vocabularies and resolution of what terms and conditioning artefacts *are*. Synaptic stewards *discovered meaning* — what connections *exist and how strong they are* between knowledge artefacts. The two meet exactly once, at relationship vocabulary, and the direction of flow is fixed: Extended relationship vocabulary is supplied by "Collections / Perspectives / Governance / Plugins" (synaptic-model §9) — declared artefacts of the registry side — while Synaptic *applies* that vocabulary to classify discovered connections and routes Emergent relationship types back *into* the vocabulary governance as "candidates requiring classification and acceptance" (synaptic-model §9). If RegistryHub stewarded relationships, the definer of vocabulary would also be the discoverer of what the vocabulary describes, collapsing the declaration/discovery seam that keeps classification auditable. RegistryHub's accepted Phase-1 surface is a read-plane (discovery, inspection, query, resolution, validation — AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01); relationship formation and evolution are write-shaped stewardship and lie outside it.

## 3. Pathfinder — Why Relationship Stewardship Is Not Discovery Stewardship

**Responsibility of record:** Discovery Stewardship — "Pathfinder finds knowledge. / Pathfinder does not create knowledge." (NOM §5).

**Answer:** The boundary is subtle because both services carry the word "discovery", and the doctrine resolves it explicitly: "Discovery / Determining that a connection exists" versus "Classification / Determining How the connection exists — These responsibilities are separate." (synaptic-model §10). Pathfinder performs *knowledge discovery* (finding knowledge artefacts); Synaptic performs *relationship discovery* (determining that connections exist between already-known artefacts). NOM assigns "Relationship Discovery" to Synaptic (§4) and Knowledge Traversal/Navigation to Pathfinder (§5) — the object of discovery differs, so the steward differs.

**The influence evidence makes this seam load-bearing (Fact, cited):** the Pathfinder Realisation differential instrument only works because the two concerns are separable arms. PF-DIFF-002 held declared inputs identical across arms and varied only relationship awareness: the blind arm enumerated 5 candidates (digest `61f3e70e…`), the relationship-aware arm widened to 6 via exactly one admissible hop over FA-RELATIONSHIP record `fa-relationship-107` (type Supports, Accepted, lifecycle Proposed) to `FA-ENGRAM/engram-witness-001`, producing candidate digest `1d59e5f8…` and a *different understanding digest* (`11eb8b42…` vs `17e326cb…`) — with every rejected expansion reported with a stated reason (B-7 mesh denial; B-3 Proposed-below-Accepted ranking; PF-RIV-1 out-of-vocabulary type), never silently traversed (WSG-PFR3 §2, §5). Result of record: **RELATIONSHIP influence: DEMONSTRATED VIA UNDERSTANDING QUALITY** (WSG-PFR3 §5), accepted as Operationally Proven (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01 §5). Conversely, DISCOVERY influence is honestly classified NOT ESTABLISHED on this estate (estate-scoped caveat, CF-PFR-2 — WSG-PFR3 §5). Two different influence verdicts on the two sides of one seam is only measurable because knowledge discovery and relationship stewardship are different services.

**Honest posture (Inference, stated):** Synaptic's relationship substrate enters Pathfinder and Synthesis as *consumed context*; relationship state (acceptance ranking, vocabulary membership, visibility) gates expansion decisions inside the consumers, but the gating rules are governance- and scope-derived, not invented by the consumer. This is consistent with D04-D2's corpus-scoped relationship projection rules (Type/Direction/AcceptanceState/Confidence/Strength only, no widening beyond declared corpus).

## 4. Synthesis — Why Relationship Stewardship Is Not Understanding Stewardship (Meaning vs Understanding)

**Responsibility of record:** Understanding Stewardship (NOM §6). The identity split of record: "Lattice owns Knowledge, / Synaptic owns Meaning, / Understanding owns Understanding, / RegistryHub owns Definitions — / Governance owns Trust" (ADR-0124 Determination 1).

**Answer — the Meaning/Understanding distinction:** doctrine fixes the ontological difference verbatim: "Relationships represent: / Meaning" while "Understanding represents: / Reasoning Applied To Knowledge" (understanding-model §2). Meaning is a *property held between knowledge artefacts*; understanding is a *reasoning process performed over knowledge and its meaning*. Three separations follow:

1. **Formation ≠ correlation.** Synthesis forms understanding (RS-3..RS-15 chain, WSG-SYN3); Synaptic is "an Understanding Correlation Engine" (synaptic-model §3) — it correlates understanding outputs back into the relationship fabric. Correlating what understanding produced is stewardship of relationships *about* understanding, not the forming of understanding. "Understanding events may originate relationships; Synaptic stewards them" (synaptic-model §4, Understanding-Derived origin): the event originates, Synaptic stewards.
2. **Confidence ownership is split by design.** Relationship-side confidence is "Relationship State / maintained by Synaptic" (synaptic-model §7); understanding-side confidence is carried on the Understanding Event under the Synthesis confidence taxonomy (WSG-SYN3 L-7). The WSG-SYN2 contribution model holds: Synaptic contributes Substrate + Correlation + Confidence evolution to Synthesis without transferring ownership (WSG-SYN2 §4).
3. **Uncertainty is stewarded, not resolved.** Synaptic "models contradiction. / Synaptic does not necessarily resolve contradiction" (synaptic-model §11); understanding formation consumes that model as context. Formation decisions about meaning (admissibility, acceptance) belong to Governance, not to either service (§5 below).

**Grounding in the accepted formation model:** relationship context enters formation at stage L-3 (Relationship Context) of the ratified lifecycle (WSG-SYN3) as declared substrate — and its influence is operationally proven (PF-DIFF-002; also FX-C relationship-mutation divergence demonstrated under content-aware formation, WSG-SYN-EC3). Substrate influence does not equal ownership: the formation chain that *uses* relationship meaning is Synthesis; the concern that *stewards* it is Synaptic.

## 5. Governance Framework — Why Synaptic Can Expose Relationship Meaning Without Making Governance Decisions

**Responsibility of record:** Governance Stewardship — Trust, RBAC, Classification, policies, governance decisions (NOM §9). "Governance determines what may occur. / Services determine how it occurs."

**Answer:** The acceptance model of record is "Understanding, Lattice and Synaptic may propose. / Governance decides." (ADR-0124 Determination 3, verbatim). Synaptic is named as a proposing engine, which both authorises its candidate surfaces and forbids its decision authority:

1. **Relationship candidates are proposals.** "Correlation exists. / Meaning may still be uncertain." (synaptic-model §5) — correlation produces candidates, not accepted relationships. Human classification escalation exists for candidates (synaptic-model §10), and classification states (Automatic/Human Reviewed/Governed/Ratified, synaptic-model Addendum B) are governance-shaped.
2. **Contradiction is modelled, never adjudicated.** "Synaptic models contradiction. / Synaptic does not necessarily resolve contradiction" (synaptic-model §11). "Accepted Assertion A and Accepted Assertion B cannot simultaneously be true within the same context" (synaptic-model §11) is a governance-visible state, not a Synaptic decision. Fabric doctrine agrees: "Contradictions are relationships. / Contradictions are not deletion events." (distributed-fabric-model, Contradiction Relationship Model).
3. **Vocabulary emergence is governance-gated.** Emergent relationship types "enter as candidates requiring classification and acceptance" (synaptic-model §9); vocabulary governance itself is doctrine-open (Addendum A.3, F3-FC1) and is routed to Implementation-05 — but in every candidate model the deciding authority is Governance, never Synaptic.
4. **Evolution stops at proposal.** When relationship confidence evolution "may eventually justify creation of new Assertions" (synaptic-model §7), Synaptic's act is to surface the derived-assertion seam (§6 of WSG-SYNP1); admission is Lattice's certified pipeline under governance.

**Doctrine-open disclosure (Fact):** the final relationship governance model (fact-status/authorisation interactions, promotion policy, acceptance policy) is explicitly deferred in the Synaptic model: "has intentionally deferred final decisions concerning governance, promotion and acceptance" (synaptic-model Addendum A, Current Position; items A.1, A.2, F3-FC1). This commission classifies that deferral as doctrine-open and routes it; it does not resolve it.

## 6. Iceberg — Why Synaptic Can Use Relationship History Without Becoming a Preservation Service

**Responsibility of record:** Preservation Stewardship — Snapshots, Archives, Backups, Recovery, Rehydration, Retention (NOM §7); "Iceberg preserves knowledge through time. / Iceberg does not own knowledge semantics."

**Answer:** Synaptic's relationship lifecycle includes archived/superseded/expired states (synaptic-model §6; Addendum B lifecycle: Proposed/Active/Superseded/Archived/Expired), and relationship *history* (confidence evolution, evidence accumulation) is exactly the state Synaptic evolves. But history-*use* and history-*preservation* are different concerns: Synaptic maintains lifecycle state as living stewardship; Iceberg owns the temporal mechanisms (snapshots, archives, retention, rehydration) by which any artefact — including relationship records — survives through time. Doctrine already fixes the recovery-side interaction: the operational recovery sequence restores "Assertions ↓ Relationships ↓ Collections ↓ Engrams ↓ Governance…" (operational-model §9), and a Relationship Snapshot layer stores Relationships and Relationship Metadata (operational-model §9) — preservation-shaped, not stewardship-shaped. The decay principle draws the line precisely: "Decay indicates a need for review. / Decay does not imply deletion." (operational-model §3) — decay-driven review is Synaptic stewardship; deletion/retention decisions are preservation and persistence concerns outside it. Iceberg remains an accepted conceptual boundary (WSF-D1 §7); this does not alter the ownership analysis.

## 7. Lattice — Why Relationships Are Not Simply Knowledge Records

**Responsibility of record:** Knowledge Stewardship (NOM §3); "Lattice owns knowledge. / Lattice does not own meaning between knowledge."

**Answer:** Five doctrinal grounds, each independently sufficient:

1. **Ontological distinctness.** "Relationships are distinct from Assertions." (knowledge-ontology §10); "Knowledge / is not dependent upon Relationships. / However: / Knowledge Fabric / is." (knowledge-ontology §12). Relationships are what make the fabric a fabric; they cannot be merely more records inside it without leaving that property unowned.
2. **Perspective asymmetry.** "Relationships are perspective-dependent. Assertions are not." (F:2.8). A record class whose very structure varies by perspective is not the same class of thing as the perspective-invariant assertion, and is stewarded accordingly.
3. **Lifecycle independence.** "Assertion lifecycle and relationship lifecycle are independent concerns." (F:2.11); relationships evolve "without requiring mutation of the underlying Assertions" (synaptic-model §6). One owner running two independent lifecycles as one concern is precisely the collapse Synaptic exists to prevent.
4. **State is not knowledge.** "Relationship confidence is not itself Knowledge." (synaptic-model §7). Relationship confidence, strength, evidence counts and contradiction pressure are Relationship State — dynamic, correlation-derived, not assertion-grade fact.
5. **Structural non-reference.** "Assertions should not maintain direct references to: / Relationships / Engrams / Collections. / These are discovered through Fabric Services." (distributed-fabric-model F:10.4). Knowledge artefacts deliberately do not point at relationship structures; the connection lives in the Synaptic stewardship plane, discovered through fabric services.

**The seam where they meet (Fact):** relationships are nevertheless Tier 1 artefacts — "Assertions / Relationships / Collections / …" all "Must Persist" with failure impact "Knowledge Loss" (operational-model §4, Tier 1) — and Synaptic's derived-assertion seam feeds Lattice's admission pipeline ("Synaptic evolves confidence. / Lattice stores resulting knowledge." synaptic-model §8). The reconciliation is the storage/stewardship independence finding: stewardship ownership and storage representation "are independent" concerns (synaptic-model F:3.14). Where relationship records physically persist (Lattice-owned store vs Synaptic-owned store) is doctrine-open (Addendum A.6) and is routed to Implementation-05 in WSG-SYNP6 §7 — the openness is about *storage placement*, never about *stewardship ownership*, which NOM §4 settles.

## 8. Stewardship Boundary Matrix

Required columns: Stewardship Service | Inputs | Outputs | Boundaries.

| Stewardship Service | Inputs | Outputs | Boundaries |
|---|---|---|---|
| **Lattice** (Knowledge Stewardship) | Assertions, collections, lifecycle events, admitted candidates (incl. Synaptic-derived assertions post-governance), provenance | Knowledge records (Tier 1), Tier-2 storage, persisted derived assertions | Does not own meaning between knowledge; does not steward relationship state; certified admission pipeline is the only persistence door. |
| **Synaptic** (Relationship Stewardship) | Relationship candidates (Content-Derived, Understanding-Derived, Synaptic-Derived), relationship events, confidence/strength updates, declared vocabulary (RegistryHub), governance constraints | Relationship structures (supports/contradicts/corroborates/challenges/derives/supersedes/related_to), relationship confidence/strength/decay state, relationship lifecycle state, contradiction model, derived-assertion proposals, relationship candidates for governance | Does not own knowledge or assertions; does not form understanding; does not decide governance outcomes; does not preserve through time; relationship-persistence placement doctrine-open (A.6). |
| **Pathfinder** (Discovery Stewardship) | Goals, scopes, collections, filters, traversal constraints | Discovery sessions, candidate sets, traversal paths, explanations | Does not create knowledge; does not steward relationships — consumes admissible relationship records as one-hop expansion substrate under scope/visibility/acceptance/vocabulary gates (PF-DIFF-002). |
| **Synthesis** (Understanding Stewardship) | Knowledge substrate (Lattice), relationship context (Synaptic), candidate substrate (Pathfinder), definitions (RegistryHub), governance authorisation | Understanding Events, Results/Candidates/Signals, Engram Candidates, Governance Handoffs, Understanding-Derived relationship candidates (proposed into Synaptic) | Does not steward relationships — originates Understanding-Derived candidates ("Understanding events may originate relationships; Synaptic stewards them"); consumes relationship context at L-3; never owns relationship state. |
| **RegistryHub** (Registry Stewardship) | Registry revisions, definitions, families | Canonical definitions, vocabularies, resolution/validation outcomes | Does not discover or evolve relationship meaning; supplies the vocabulary Synaptic classifies against; read-plane per Phase-1. |
| **Governance Framework** (Governance Stewardship) | Candidates (assertion/relationship/metadata/classification), escalations, visibility requests | Governance decisions, accepted artefacts, trust postures, classifications | Decides, never proposes; never mutates Knowledge or Meaning; relationship governance/acceptance policy doctrine-open (A.1/A.2/F3-FC1) but deciding authority is not. |
| **Iceberg** (Preservation Stewardship) | Snapshot/archive requests over the persisted estate | Snapshots, archives, recovery points, rehydrated states (incl. Relationship Snapshot layer) | Does not own relationship semantics or state evolution; retains what Synaptic stewarded; conceptual boundary per WSF-D1 §7. |

## 9. Cross-Boundary Lineage Invariants

Wherever relationship structures or their outputs cross a stewardship boundary, the accepted WS-F lineage invariants apply (WSF-D3 §4.1): identity invariance; provenance extension; local governance re-admission; no remote runtime dependencies; contradiction preservation; replay compatibility. Contradiction preservation is doubly binding for Synaptic: fabric doctrine requires "Contradictions are relationships. / Contradictions are not deletion events." (distributed-fabric-model), and the operational model lists "Removing Contradictions" and "Removing Relationships" among Invalid Optimisations (operational-model §10).

## 10. Threshold Contribution

- TD-WSG-SYNP-1 (100% of stewardship boundaries analysed): all six neighbouring services plus Synaptic analysed in §2–§8 — satisfied.
- TD-WSG-SYNP-2 (100% of relationship capability classes classified): execution in WSG-SYNP4.
- TD-WSG-SYNP-3 (0 ownership ambiguities): every boundary carries a cited owner; two doctrine-open items (A.6 storage placement; A.1/A.2/F3-FC1 governance policy) are recorded as open with routed destinations rather than left ambiguous — openness of *policy* is not ambiguity of *ownership*.

## 11. Source Register

- NOM §1, §2, §3, §4, §5, §6, §7, §8, §9
- synaptic-model.md §3, §4, §5, §6, §7, §8, §9, §10, §11, §13, F:3.14, Provisional Position, Addendum A (A.1–A.6, Current Position), Addendum B (shared-understanding/F:3)
- knowledge-ontology.md §10, §12 (F:1); knowledge-foundations.md F:2.8, F:2.11 (F:2); understanding-model.md §2 (F:6)
- distributed-fabric-model.md F:10.4, Contradiction Relationship Model (F:10); operational-model.md §3 decay principle, §4 Tier 1, §9 recovery/Relationship Snapshot, §10 Invalid Optimisations (F:12)
- docs/adr/ADR-0124-governance-stewardship-model.md Determination 1, Determination 3
- WSG-PFR3-DIFFERENTIAL-EVIDENCE.md §2 (PF-DIFF-002 verbatim), §5 (determinations of record, scope caveat); AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01 (RegistryHub read-plane); AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01 §5 (Relationship Influence accepted)
- WSG-SYN2 §4/§8 (contribution model and matrix precedent); WSG-SYN3 L-3/L-7 (lifecycle placement, confidence split); WSG-SYN-EC3 (FX-C divergence); WSF-D1 §7, WSF-D3 §3/§4.1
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
# WSG-SYNP4 — Relationship Capability Inventory

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 (Synaptic)
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05-DISPOSITION-01)
Classification: Stewardship Service Design Review — Relationship Capability Inventory

## 1. Purpose

Delivers commission §8: ownership determination for the relationship capability classes — Supports, Contradicts, Corroborates, Challenges, Derives, Supersedes, Related-To and Future Relationship Classes — answering for each: who owns it, who interprets it, who governs it, who preserves it.

## 2. Vocabulary Of Record

The Synaptic core relationship vocabulary (Fact, synaptic-model §9): supports, contradicts, contains, references, governs, depends_on, supersedes, related_to. The fabric contradiction-model candidate set (Fact, distributed-fabric-model): Contradicts, Challenges, Supports, Corroborates, Supersedes, Refines, Derived From. Extended vocabulary is domain-supplied ("Collections / Perspectives / Governance / Plugins", synaptic-model §9); Emergent types are AI-discovered and "enter as candidates requiring classification and acceptance" (synaptic-model §9).

**Alignment note (Fact, recorded):** Challenges appears in the fabric candidate set (distributed-fabric-model) but not in the Synaptic §9 core list; Related-To appears in the core list while Corroborates appears in the candidate set but not the core list. Vocabulary harmonisation is doctrine-open (Addendum A.3) and routed to Implementation-05 — this inventory classifies each capability by its accepted doctrinal home without inventing a merged list.

## 3. Capability Ownership Matrix

Required answers per capability: Owner / Interpreter / Governor / Preserver.

| Capability | Owner (steward of the concern) | Interpreter (assigns meaning/weight in use) | Governor (decides acceptance/outcome) | Preserver (retains through time) | Doctrine Ground |
|---|---|---|---|---|---|
| **Supports** | Synaptic | Synaptic maintains confidence/strength; consumers (Synthesis, Pathfinder) interpret admissibility in declared context | Governance decides acceptance of supports candidates | Iceberg (temporal), Lattice (Tier 1 persistence) | F:3 §9 (core); F:10 candidate types; PF-DIFF-002 (the one admissible hop was type Supports) |
| **Contradicts** | Synaptic | Synaptic models; contradiction pressure is relationship state (§7) | Governance decides outcomes; Synaptic never resolves ("does not necessarily resolve contradiction", F:3 §11) | Iceberg/Lattice; contradiction preservation is a WS-F lineage invariant; "Contradictions are not deletion events" (F:10) | F:3 §11; F:10 Contradiction Relationship Model; F:1.9 (engram conflict ≠ assertion conflict) |
| **Corroborates** | Synaptic | Synaptic (correlation engine, F:3 §3) maintains evidence-count/strength state | Governance decides acceptance | Iceberg/Lattice | F:10 candidate set; F:3 §7 (Evidence Count, Supporting/Contradictory Relationships as state) |
| **Challenges** | Synaptic | Synaptic (relationship state); softer-than-contradiction pressure model | Governance decides acceptance | Iceberg/Lattice | F:10 candidate set; core-vocabulary alignment open (A.3) |
| **Derives** | Synaptic proposes the derived-assertion seam; Lattice owns the resulting assertion | Synaptic (relationship evidence); Lattice (assertion content once admitted) | Governance decides admission via certified pipeline | Lattice (assertion), Iceberg (both records) | F:3 §8 ("Synaptic may cause new Assertions to emerge… The newly created Assertion becomes a Lattice concern"); F:10 Derived From |
| **Supersedes** | Synaptic (relationship lifecycle) | Synaptic (lifecycle state: Superseded) | Governance decides supersession outcomes | Iceberg (history), Lattice (both records) | F:3 §6 (relationships "may … Be Superseded" without assertion mutation); F:3 §9 (core supersedes); F:10 |
| **Related-To** | Synaptic | Synaptic; weakest-typing class, correlation-grade meaning | Governance decides acceptance | Iceberg/Lattice | F:3 §9 (core related_to) |
| **Future classes (Extended)** | Synaptic applies; supplying sources (Collections/Perspectives/Governance/Plugins) declare vocabulary | Synaptic classifies against declared vocabulary | Governance governs vocabulary and acceptance | Iceberg/Lattice per class | F:3 §9 (Extended — "domain terms … supplied by Collections/Perspectives/Governance/Plugins") |
| **Future classes (Emergent)** | Synaptic discovers and proposes as candidates | Synaptic (AI-assisted discovery) | Governance classifies and accepts before vocabulary admission | n/a until accepted (candidates are not preserved artefacts) | F:3 §9 (Emergent — "AI-assisted discovery of previously unknown relationship types … enter as candidates requiring classification and acceptance"); A.3 open |

## 4. Cross-Cutting Interpretation Rules

1. **Ownership is uniform; vocabulary is not.** Every capability class is owned by Synaptic (NOM §4 owns Relationship Formation/Classification/Confidence/Strength/Decay/Contradiction/Lifecycle across all classes). What varies by class is the *mechanism* (state model, escalation path), never the owner.
2. **Interpretation is two-layered.** Synaptic interprets at the state layer (confidence, strength, evidence, contradiction pressure — F:3 §7); consuming services interpret at the use layer under declared scope and gates (R-3). Neither layer transfers ownership.
3. **Governance is uniform in authority, open in policy.** For every class, the deciding authority is Governance ("Understanding, Lattice and Synaptic may propose. / Governance decides." ADR-0124 Det 3). The per-class acceptance *policy* is doctrine-open (A.1/A.2/F3-FC1) — routed, not resolved.
4. **Preservation is uniform in ownership, split in mechanism.** Lattice persists Tier 1 relationship records (operational-model §4); Iceberg owns temporal preservation (NOM §7, WSF-D1 §7). Candidates are not preserved artefacts — "Correlation exists. / Meaning may still be uncertain." (F:3 §5).
5. **Engram-level relationships are a distinct plane.** F:1.10 engram-level relationships (agreement/contradiction/reinforcement/dissonance) are modelled between Engrams as fabric artefacts (F:3 §15, F:3.12 Engrams are first-class participants), but remain under the same ownership answer — Synaptic stewards them; engram conflict stays distinct from assertion conflict (F:1.9).

## 5. Threshold Contribution

- TD-WSG-SYNP-2 (100% of relationship capability classes classified): all seven mandated classes plus Extended and Emergent future classes are classified across owner/interpreter/governor/preserver — satisfied.
- TD-WSG-SYNP-3/TD-WSG-SYNP-4: every cell cites doctrine; the single recorded alignment gap (Challenges/Corroborates vocabulary placement, A.3) is an open classification *policy* item with a routed destination, not an ownership ambiguity.

## 6. Source Register

- synaptic-model.md §3, §5, §6, §7, §8, §9, §11, §15, F:3.12, F:3.13, Addendum A (A.1–A.3), Addendum B (shared-understanding/F:3)
- distributed-fabric-model.md Contradiction Relationship Model + candidate types (F:10)
- knowledge-ontology.md §10, F:1.9, F:1.10 (F:1); operational-model.md §4 Tier 1, §10 (F:12)
- NOM §4, §7; docs/adr/ADR-0124-governance-stewardship-model.md Determination 3
- WSG-PFR3 §2 (PF-DIFF-002 Supports-hop evidence); WSF-D3 §4.1 (contradiction preservation invariant); WSF-D1 §7
# WSG-SYNP5 — Synaptic Future Surface Candidates

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 (Synaptic)
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05-DISPOSITION-01)
Classification: Stewardship Service Design Review — Surface Classification (Design Only)

## 1. Purpose And Explicit Boundary

Delivers commission §10: classification of the authorised candidate surfaces — `relate`, `contradictions`, `supports`, `corroborates`, `relationship-explain`, `relationship-trace`, `relationship-impact` — for future implementation review.

**Explicit boundary (commission §2):** this is DESIGN, not IMPLEMENTATION. No service code is authorised, no command creation is authorised, no runtime modification is authorised. The purpose is classification, not delivery. Nothing in this report authorises a surface to exist; every classification below is an input to a future implementation commission (IMPLEMENTATION-05 or successor) subject to its own acceptance gates.

## 2. Classification Model

Surfaces are classified against three axes:

- **Stewardship fit:** does the surface execute, expose or propose within Synaptic's owned concern set (NOM §4)?
- **Governance shape:** is the surface read-only (exposure), proposal-shaped (candidate formation), or mutation-shaped (lifecycle state change)?
- **Precedent alignment:** does an accepted surface pattern of the same shape already exist in the realised services (RegistryHub read-plane; Pathfinder discovery/explanation surfaces; Synthesis understand/explain chain)?

## 3. Surface Classifications

| Candidate | Shape | Stewardship Fit | Classification | Grounding |
|---|---|---|---|---|
| `relate` | Mutation-shaped (relationship formation) | Core: Relationship Formation (NOM §4) | **Natural Synaptic Surface — governance-gated.** Creation of relationship candidates is Synaptic's first owned concern; but "Correlation exists. / Meaning may still be uncertain." (F:3 §5) — a user- or service-invoked `relate` must produce *candidates*, never accepted relationships, and must route through the acceptance model (ADR-0124 Det 3). Blocked on the relationship write-authorisation gap (WSG-SYNP6 §7, Inference) and acceptance policy (A.2). | F:3 §4/§5; NOM §4; ADR-0124 Det 3 |
| `contradictions` | Read/exposure | Core: Relationship Contradiction (NOM §4) | **Natural Synaptic Surface — exposure of the contradiction model.** Contradiction is modelled, never resolved (F:3 §11; F:10 "Contradictions are not deletion events"). The surface would expose contradiction relationships and pressure as stewardship state. Surfacing mechanism is doctrine-open (A.4) — classification stands, mechanism design routes to Implementation-05. | F:3 §11; F:10 Contradiction Relationship Model; A.4 |
| `supports` | Read/exposure (vocabulary-filtered) | Core vocabulary (F:3 §9) | **Natural Synaptic Surface — vocabulary-filtered relationship exposure.** Read-plane query of supports-class relationships with confidence/strength/lifecycle state. Aligns with the RegistryHub read-plane precedent. | F:3 §7/§9 |
| `corroborates` | Read/exposure (vocabulary-filtered) | Candidate vocabulary (F:10) | **Natural Synaptic Surface — vocabulary-filtered relationship exposure.** Same shape as `supports`; note the vocabulary-alignment openness (Corroborates is in the fabric candidate set but not the F:3 §9 core list; A.3) — the surface is classifiable now, its vocabulary grounding should be harmonised before implementation. | F:10 candidate set; F:3 §9; A.3 |
| `relationship-explain` | Read/explanation | Core: relationship classification/state | **Natural Synaptic Surface — explanation.** Mirrors the accepted explanation-versioning precedent (Pathfinder PF-EV explanation surface, WSG-PFR1/PF-DIFF arm reporting). Answers SG-1/SG-2-shaped questions: why this relationship exists, how it was classified, what its state is. | synaptic-model §10; WSG-PFR3 arm reporting precedent |
| `relationship-trace` | Read/lineage | Cross-cutting lineage | **Natural Synaptic Surface — lineage inspection.** Exposes relationship provenance (Content-Derived/Understanding-Derived/Synaptic-Derived/User Created — Addendum B provenance classes) and lifecycle history. Must respect the relationship provenance model openness (A.7). Aligns with WSF-D3 §4.1 provenance-extension invariant. | Addendum B; A.7; WSF-D3 §4.1 |
| `relationship-impact` | Read/analysis | Cross-service (Synaptic state → Synthesis formation) | **Conditional Synaptic Surface — influence analysis.** Grounded in the accepted Relationship Influence determination (DEMONSTRATED, PF-DIFF-002): the surface would expose how relationship context affects candidate sets and understanding outcomes. Cross-service by nature (relationship state consumed at L-3); classification is sound, but its measurement semantics should inherit the differential-instrument discipline rather than invent new semantics. | WSG-PFR3 §5; WSG-SYN3 L-3; SERVICE-REALISATION-02-DISPOSITION-01 §5 |

## 4. Cross-Cutting Observations

1. **No surface is governance-shaped.** None of the seven candidates decides anything; the mutation-shaped candidate (`relate`) is proposal-shaped at the acceptance model. This is consistent with the programme-wide rule that engines propose and Governance decides (ADR-0124 Det 3).
2. **Four of seven are pure read-plane.** `contradictions`, `supports`, `corroborates`, and the explanation/trace pair fit the read-plane precedent set by RegistryHub Phase-1 (AUTHORITY-…-01-DISPOSITION-01) and Pathfinder's explanation surfaces — the lowest-risk realisation class.
3. **Every surface depends on state that Synaptic owns but doctrine has not fully specified.** Contradiction surfacing (A.4), acceptance policy (A.2), vocabulary governance (A.3), provenance model (A.7) and persistence placement (A.6) are all routed to Implementation-05 in WSG-SYNP6 §7. Classification of the surfaces does not depend on resolving them; realisation does.

## 5. Threshold Contribution

- TD-WSG-SYNP-2 (100% of relationship capability classes classified): the seven mandated surfaces are classified, each mapped to its owned concern and doctrine ground — satisfied.
- TD-WSG-SYNP-4 (0 unattributed relationship responsibilities): every surface names its executing steward (Synaptic) and its governance shape — satisfied.

## 6. Source Register

- NOM §4, §7; synaptic-model.md §3, §4, §5, §7, §9, §10, §11, Addendum A (A.2–A.7), Addendum B (F:3)
- distributed-fabric-model.md Contradiction Relationship Model (F:10)
- docs/adr/ADR-0124-governance-stewardship-model.md Determination 3
- WSG-PFR3 §2/§5 (explanation-versioning and differential precedent); AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01 (read-plane precedent); WSF-D3 §4.1; WSG-SYN3 L-3
# WSG-SYNP6 — Synaptic Determination Report

Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-04 (Synaptic)
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-05-DISPOSITION-01)
Classification: Stewardship Service Design Review — Design Determination

## 1. Purpose

Delivers commission §9 (Relationship Influence review), §11 (SG-1..SG-5), §13 (acceptance-criteria traceability), §14 (threshold determination) and §15 (exit gate), and consolidates the design determination for Synaptic. This report is the authoritative consolidation consumed by a future realisation commission (IMPLEMENTATION-05 or successor).

## 2. Design Determination

**Determination (Confidence: High):** Synaptic is the Knowledge Fabric's Relationship Stewardship service — the steward of meaning between knowledge structures — defined by NOM §4 and the Synaptic model (F:3 §2/§3, Provisional Position), bounded against all six neighbouring stewardship domains (WSG-SYNP2), lifecycle-modelled as SYN-R1 (WSG-SYNP3), capability-classified (WSG-SYNP4) and surface-classified design-only (WSG-SYNP5). The determination rests on accepted doctrine only; no new invention was required and none was made.

The ratified stewardship structure of record (Synthesis design disposition §11) now extends with its relationship domain made explicit:

```text
RegistryHub      = Meaning (Definition) Stewardship
Pathfinder       = Discovery Stewardship
Synthesis        = Understanding Stewardship
Synaptic         = Relationship Stewardship
Governance       = Governance Stewardship
Iceberg          = Preservation Stewardship
Lattice          = Knowledge Stewardship
```

## 3. Relationship Influence Review (Commission §9)

**The accepted finding of record:** RELATIONSHIP influence: DEMONSTRATED VIA UNDERSTANDING QUALITY (WSG-PFR3 §5), accepted as Operationally Proven (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01 §5).

**Why it was demonstrated (evidence-grounded):** PF-DIFF-002 held every declared input identical across arms and varied exactly one thing — relationship awareness. The blind arm enumerated 5 candidates (candidate digest `61f3e70e…`); the relationship-aware arm widened to 6 (digest `1d59e5f8…`) through exactly one admissible hop over FA-RELATIONSHIP record `fa-relationship-107` (type Supports, Accepted, lifecycle Proposed) to `FA-ENGRAM/engram-witness-001`, and the understanding digests diverged (`11eb8b42…` vs `17e326cb…`). Every refused expansion was reported with a stated reason — B-7 access denial (counted content-free), B-3 acceptance ranking (Proposed ranks below Accepted), PF-RIV-1 out-of-vocabulary type — "reported, never silently traversed" (WSG-PFR3 §2). The differential was therefore produced *by relationship state alone*: one record's type, acceptance state and visibility changed the candidate set, and the changed candidate set changed understanding quality. That is the operational definition of meaning-between-knowledge mattering.

**What it means for Synaptic stewardship (determined):**

1. **Relationship stewardship is first-class, not decorative.** The seam between relationship substrate and understanding formation is load-bearing: changing relationship state changes understanding. A service whose stewarded state demonstrably alters formation outcomes cannot be an optional concern.
2. **Stewardship quality is understanding quality.** Because relationship confidence, acceptance state and vocabulary membership gate admissibility (B-3, PF-RIV-1, B-7 gates of record), the discipline Synaptic applies to its state propagates directly into formation outcomes. Synaptic's thresholds are, in effect, upstream understanding-quality controls.
3. **The influence instrument is the stewardship audit instrument.** The PF-DIFF methodology (identical declared inputs, single varied arm, digest discipline, reason-reported refusals) is reusable as the relationship-stewardship conformance instrument for IMPLEMENTATION-05 — the same property that proved influence can prove boundary preservation.
4. **Contrast with Discovery Influence is structurally informative (Fact, stated honestly):** DISCOVERY influence remains NOT ESTABLISHED on this estate (estate-scoped caveat, CF-PFR-2 — WSG-PFR3 §5). Relationship influence is proven where discovery influence is not, on the same instrument, on the same estate. For Synaptic this confirms that its substrate reaches formation through declared, gated context — exactly the posture Design-04 ratified for content dereference (corpus-scoped relationship blocks, D04-D2 KF-2).

## 4. Relationship Graph Questions (Commission §11)

**SG-1 — When does a relationship matter?**
When it is *admissible in the declared context*: corpus-scoped, visible at access (B-7), acceptance-ranked (B-3 — Accepted ranks above Proposed), and typed within the participation vocabulary of record (PF-RIV-1). A relationship outside any of these gates is reported as refused, never silently traversed. Evidence: every expansion decision in PF-DIFF-002 is a gate decision.

**SG-2 — When does a relationship change understanding?**
When its admissibility or state materially changes the formation substrate: the single admissible hop changed both the candidate digest and the understanding digest in PF-DIFF-002; and under content-aware formation the FX-C relationship-mutation fixture produced divergent understanding with traceable explanation (WSG-SYN-EC3; Implementation-04 disposition §4/§8 — relationships participate through Type/Direction/Acceptance State/Confidence/Strength when corpus-scoped). A relationship whose presence, absence or state change leaves the candidate set and formation context unchanged does not change understanding — and the instrument exists to demonstrate either outcome.

**SG-3 — What relationship context must remain visible?**
The corpus-scoped projection of record (D04-D2 KF-2, Required fields): Type, Direction, Acceptance State, Confidence, Strength (with Revision Pin and Content Digest as metadata stamps, and Participants as metadata references). Beyond projection, lineage presence and conflict presence participate in formation per the Implementation-04 disposition (§8). This is the Minimum Useful Context for the relationship side of formation.

**SG-4 — What relationship context becomes noise?**
The D04-D2 KF-2 Forbidden set: Evidence detail, Provenance chains, Perspective Context, Lifecycle detail, Classification history, Derived From chains and Contradiction narratives — plus Aggregates (Not Included). Deep provenance chains, cross-corpus expansions, governance decision records and approval records never enter formation (no-widening rules, Implementation-04 ADDENDUM-02 §9). Noise-budget posture: relationship state (the five Required fields) helps; relationship biography (the Forbidden set) is noise inside the prompt, however valuable it is as stewardship-side audit state.

**SG-5 — What relationship information requires replay?**
The projected relationship blocks exactly as materialised: captured in the Dereference Manifest with revision pins and content digests (D04-I3/I4 of record). Under the ratified two-tier replay model, the replay object for non-deterministic providers is the Materialised Request + Dereference Manifest + Witnessed Response (Implementation-04 disposition §7) — relationship context is inside the replay object as materialised, not re-derivable from identifiers. Relationship *state* at replay time is stewardship context, not replay input: replay reconstructs what the provider saw, not what Synaptic now believes.

## 5. Acceptance Criteria Traceability (Commission §13)

| AC | Requirement | Status | Evidence |
|---|---|---|---|
| AC-WSG-SYNP-1 | Synaptic explicitly defined | SATISFIED | WSG-SYNP1 §2/§3/§7 (NOM §4; F:3 §2/§3/Provisional Position) |
| AC-WSG-SYNP-2 | Relationship stewardship explicitly bounded | SATISFIED | WSG-SYNP1 §5; WSG-SYNP2 §2–§8 (boundaries matrix) |
| AC-WSG-SYNP-3 | RegistryHub boundary clear | SATISFIED | WSG-SYNP2 §2 (declared vs discovered meaning; §9 vocabulary flow) |
| AC-WSG-SYNP-4 | Pathfinder boundary clear | SATISFIED | WSG-SYNP2 §3 (knowledge discovery vs relationship discovery; influence-instrument seam) |
| AC-WSG-SYNP-5 | Synthesis boundary clear | SATISFIED | WSG-SYNP2 §4 (Meaning vs Understanding; three separations); WSG-SYNP3 §3 (lifecycle interlocks) |
| AC-WSG-SYNP-6 | Governance boundary clear | SATISFIED | WSG-SYNP2 §5 (propose/decide; model-not-adjudicate; ADR-0124 Det 3) |
| AC-WSG-SYNP-7 | Iceberg boundary clear | SATISFIED | WSG-SYNP2 §6 (state use vs temporal preservation; decay principle) |
| AC-WSG-SYNP-8 | Relationship lifecycle defined | SATISFIED | WSG-SYNP3 (SYN-R1, R-0..R-5 with per-stage owners) |
| AC-WSG-SYNP-9 | Relationship influence integrated | SATISFIED | This report §3 (PF-DIFF-002 integrated; SG-1..SG-5 grounded in it); WSG-SYNP2 §3 |
| AC-WSG-SYNP-10 | Independent reviewer can explain why Synaptic exists | SATISFIED | WSG-SYNP1 §4 (four doctrinal grounds, each cited) + §2 exit-gate answer below |

## 6. Threshold Determination (Commission §14)

| Threshold | Requirement | Status | Evidence |
|---|---|---|---|
| TD-WSG-SYNP-1 | 100% of stewardship boundaries analysed | SATISFIED | All seven services analysed (WSG-SYNP2 §2–§8) |
| TD-WSG-SYNP-2 | 100% of relationship capability classes classified | SATISFIED | Seven mandated classes + Extended + Emergent (WSG-SYNP4 §3) |
| TD-WSG-SYNP-3 | 0 ownership ambiguities | SATISFIED | Every concern carries a cited owner; doctrine-open policy items (A.1–A.7, F3-FC1, F12-OQ2/F3-OQ10) are recorded as open with routed destinations — open policy is not ownership ambiguity |
| TD-WSG-SYNP-4 | 0 unattributed relationship responsibilities | SATISFIED | Lifecycle R-0..R-5 attribution complete; surfaces attributed (WSG-SYNP3 §2; WSG-SYNP5 §3) |

## 7. Exit Gate (Commission §15)

**Why relationship influence was demonstrated:** because the differential instrument held all declared inputs fixed and varied only relationship awareness, and relationship state alone — one record's type, acceptance state, visibility — changed both the candidate set and the understanding digest, with every refusal reason-reported (PF-DIFF-002, WSG-PFR3 §2/§5). The influence is not asserted; it is digested, replayable evidence (replayed byte-identical over a pristine estate copy, WSG-PFR3 §4).

**Why relationship stewardship is distinct from understanding stewardship:** because doctrine separates the objects — "Relationships represent: / Meaning" versus "Understanding represents: / Reasoning Applied To Knowledge" (understanding-model §2) — and the accepted identity split assigns them to different owners: "Synaptic owns Meaning, / Understanding owns Understanding" (ADR-0124 Det 1). Formation consumes meaning as declared context (L-3) and originates Understanding-Derived relationship candidates as proposals; Synaptic stewards those candidates and the state that gates their use. Correlating understanding outputs into the fabric (Synaptic) is not performing understanding (Synthesis) — one maintains meaning, the other performs reasoning. The influence evidence sharpens rather than blurs this distinction: relationship state changes understanding outcomes *from outside* formation, as gated substrate.

**Exit-gate verdict:** the review recommends COMPLETE · ACCEPTED eligibility on the design question. No stewardship ambiguity remains: every boundary has a cited owner, every lifecycle stage has a steward, every capability class has an owner/interpreter/governor/preserver answer.

## 8. Named Open Questions Routed To IMPLEMENTATION-05

All are doctrine-open items recorded honestly and routed; none blocks this design determination:

1. **Relationship persistence strategy (A.6):** where relationship records physically persist (Lattice-owned store vs Synaptic-owned store). Stewardship ownership is settled (NOM §4); storage placement is not (F:3.14 independence).
2. **Contradiction surfacing mechanism (A.4):** detection, model and exposure of contradiction relationships ("Synaptic models contradiction" — the model exists; the surfacing mechanism does not).
3. **Relationship governance/acceptance policy (A.1, A.2, F3-FC1):** promotion, acceptance and the Relationship Governance Framework — "has intentionally deferred final decisions concerning governance, promotion and acceptance" (F:3 Addendum A, Current Position).
4. **Relationship vocabulary governance (A.3):** extended-vocabulary supply mechanics and emergent-type admission; includes the Challenges/Corroborates core-list alignment noted in WSG-SYNP4 §2.
5. **Aggregate materialisation (F12-OQ2, F3-OQ10):** persisted vs rebuilt vs cached vs snapshot-included aggregates; aggregates remain non-replacing ("do not replace Relationships as first-class Synaptic artefacts", F:3.13).
6. **Relationship write-authorisation rule (Inference, stated):** no accepted doctrine states who may write relationship records or under which authorisation class relationship mutations occur — the fabric model covers distribution and contradiction semantics but not relationship write authority. Flagged as an implementation-precondition gap for IMPLEMENTATION-05; this commission does not invent a rule.
7. **Undefined term "Relationship Assertions" (Gap, recorded):** the term is used in the Synaptic model (F:3 §4) without a doctrinal definition; terminology qualification should be settled alongside vocabulary governance (A.3). Historical documents are not to be rewritten (programme precedent: G-1-style interpretive clarification).
8. **Discovery Influence NOT ESTABLISHED (CF-PFR-2):** restated honestly as estate-scoped; remains routed to Future LRV2 / Operational Review. It does not affect Synaptic's design determination but bounds what the current estate can prove.

## 9. Determination For The Authority

The Synaptic design review is complete against every commission requirement: definition (WSG-SYNP1), boundaries (WSG-SYNP2), lifecycle (WSG-SYNP3), capabilities (WSG-SYNP4), surfaces (WSG-SYNP5), and this consolidated determination. The design is implementation-ready in the same sense the Synthesis design was: ownership, boundaries and lifecycle are settled; the routed open items are realisation-phase policy and mechanism questions, listed above with destinations. A future realisation commission (IMPLEMENTATION-05 or successor) should consume WSG-SYNP1..SYNP6 as binding inputs together with the ratified formation model (D04 dispositions) — and should treat the PF-DIFF differential instrument as its candidate conformance instrument.

**Confidence: High.** Every substantive claim is verbatim-cited to accepted doctrine or accepted programme records; the two Inference-labelled items (§7 write-authorisation gap; §3 posture note in WSG-SYNP2) are stated as such and are not load-bearing for the determination.

## 10. Source Register

- WSG-SYNP1, WSG-SYNP2, WSG-SYNP3, WSG-SYNP4, WSG-SYNP5 (this review)
- synaptic-model.md (F:3) §2–§15, F:3.12–F:3.14, Provisional Position, Addendum A/B; knowledge-ontology.md (F:1) §10/§12, F:1.9/F:1.10; knowledge-foundations.md (F:2) F:2.8/F:2.11; understanding-model.md (F:6) §2/§10; operational-model.md (F:12) §3/§4/§9/§10; distributed-fabric-model.md (F:10) F:10.4, Contradiction Relationship Model
- service-nomenclature-and-stewardship-model §1–§9
- docs/adr/ADR-0124-governance-stewardship-model.md Determination 1, Determination 3
- WSG-PFR3-DIFFERENTIAL-EVIDENCE.md §2, §4, §5; AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02-DISPOSITION-01 §5; AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-DESIGN-03-DISPOSITION-01 §11 (ratified structure); AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04-DISPOSITION-01 §4/§7/§8
- WSG-SYN2, WSG-SYN3, WSG-SYN-EC3, WSG-D04-D2; WSF-D1 §7, WSF-D3 §3/§4.1
