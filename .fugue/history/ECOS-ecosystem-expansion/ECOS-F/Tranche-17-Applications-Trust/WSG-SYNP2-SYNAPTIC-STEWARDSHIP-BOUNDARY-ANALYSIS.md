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
