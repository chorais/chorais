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
