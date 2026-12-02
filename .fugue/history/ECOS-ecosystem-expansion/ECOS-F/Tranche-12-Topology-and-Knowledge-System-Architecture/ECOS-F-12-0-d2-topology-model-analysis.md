# ECOS-F-12-0-d2 — Topology Model Analysis
## Architectural Reconciliation Commission · ECOS-F:12:0

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-2 of 7

Record class: **Commission analysis record — classification and analysis only.** No topology is determined, no vocabulary is adopted, no ADR conclusion is assumed authoritative. All findings are analysis-grade input for AUTHORITY-ECOS-F-12-0-REVIEW-01 and for :12:1 execution.

---

## 1. Question Posed by the Commission

> How many topology models currently exist in the estate?
>
> Which are compatible?
>
> Which conflict?
>
> Which merely describe different layers of the architecture?

Special attention: ADR-0142, ADR-0143, ADR-0155, RegistryHub analyses, nested-lattice analyses, topology interview corpus.

---

## 2. Model Census

Nine distinguishable topology models or model-fragments were identified across the estate. They are enumerated with their record classes and their self-declared scopes.

### TM-1 — ADR-0142 fabric-instance model

- Record class: ratified ADR (distributed fabric foundations).
- Vocabulary: Fabric Id / Node Id / Mesh / location grades.
- Self-declared scope: explicitly infrastructure-only. The ADR "authors no membership doctrine, no placement policy and no topology selection"; its operative principle is **"Fabric routes. Fabric does not decide."**
- Layer: **routing/infrastructure plane.**

### TM-2 — ADR-0155 authority-boundary model

- Record class: ratified ADR (federation architecture model), with Not-Federation Clarification.
- Vocabulary: authority boundaries as topology; hub / mesh / bridge / proxy as **implementation-class shapes**; federation determined by authority-boundary crossing, not topology, transport, runtime shape or storage arrangement.
- Layer: **authority plane.**

### TM-3 — ADR-0129 single-node degenerate case / discovery model

- Record class: ratified ADR (distributed discovery model).
- Contribution: mesh membership as an advertisement ∧ availability conjunction (paired-read with ADR-0143); single-lattice posture as the degenerate case of the distributed model.
- Layer: **discovery/membership mechanics plane.**

### TM-4 — ADR-0143 node-and-mesh-membership model

- Record class: ratified ADR.
- Contribution: a four-concept membership model at the node/mesh level (presence, membership, participation, acceptance as distinct predicates). **This is the first of three "membership" models in the estate** (see TM-7, TM-9).
- Layer: **membership-mechanics plane.**

### TM-5 — ADR-0144 placement-policy framework

- Record class: ratified ADR.
- Contribution: placement mechanics. Charter-classified as mechanics appropriate to F:13 execution rather than F:12 determination.
- Layer: **placement-mechanics plane.**

### TM-6 — Nested-lattice analysis model

- Record class: pre-concern analysis (November estate).
- Contribution: three readings of nesting — runtime boundary / ownership domain / locality partition; the discipline **"topology PRESENTS the nesting; it must not INVENT authority by nesting"**; sub-lattice conditions C-1/C-2/C-3.
- Layer: **structural-organisation plane**, explicitly authority-constrained.

### TM-7 — RegistryHub / RA model

- Record class: pre-concern analyses (RA-01..RA-06 and related).
- Contribution: topology nodes are ownership domains, runtime boundaries and registry categories; locality and implementation invisible in topology; **"what is federated is exactly 'where', what is local is exactly 'meaning and authority'" (RA-06)**; RegistryHub fails the node test ("would still exist after any reasonable change of implementation") and is fenced rather than flattened (C-9).
- Layer: **ownership/registry-category plane.**

### TM-8 — IA-09 fabric/mesh authority model

- Record class: implementation-architecture contract.
- Contribution: "Authority belongs to the Fabric… The Mesh remains authoritative" — the mesh-authoritative side of contradiction C-3.
- Layer: **authority plane** — and here it **conflicts with the constitution-anchored negative doctrine** (RM-5; ADR-0141 AF-04; nested-C-3) as analysed in D-1 §3 (C-3) and D-3 §2.

### TM-9 — Protected-concept Topology (knowledge-semantics)

- Record class: interview candidate evidence only — **no ratified definition exists.**
- Candidate owner wording (TOP-01): "Topology is the observable structure of understanding within Lattice… descriptive rather than predictive."
- Provenance: seven supporting source families named (Perspective Model F:4.17 "Understanding Topology", Knowledge Ontology, Relationship Model ADR-0118, Engram Model ADR-0122, Perspective and Lens Registry ADR-0121, Canonical Object Schema ADR-0140, documentation design concerns); no standalone canonical record; formal lexicon authority, topology stewardship and promotion workflow **explicitly deferred** (TOP-02-C02, TOP-03-C01).
- Layer: **knowledge-semantics plane — a different subject entirely from TM-1..TM-8.**

**Census answer: nine models/fragments.** No count of "competing topology models" higher than two survives layer separation — but the count is only meaningful after the homonym quarantine in §4.

---

## 3. Compatibility, Conflict and Layer Matrix

| Pair | Relationship | Basis |
|---|---|---|
| TM-1 ↔ TM-2 | **Layer-distinct, compatible** — the vocabulary collision is C-11 | TM-1 speaks for the routing plane and disclaims authority; TM-2 claims the authority plane and demotes shapes to implementation class. No proposition of one contradicts the other at its own layer. |
| TM-1 ↔ TM-3/TM-4/TM-5 | **Compatible, layered** | Discovery, membership and placement mechanics all sit under "Fabric routes"; ADR-0142 explicitly authors no doctrine at those layers. |
| TM-2 ↔ TM-6/TM-7 | **Compatible, aligned** | Nested-lattice and RA models operationalise the authority-boundary principle ("presents, never invents authority"; ownership domains as nodes). These are the strongest candidate inputs for :12:1's determination. |
| TM-2/TM-8 pair | **Genuine conflict (C-3)** | IA-09's mesh-authoritative claim vs the constitution-anchored negative doctrine and the record-authoritative posture of IA-01. Two authority-plane propositions that cannot both be canonical. |
| TM-3 ↔ TM-4 ↔ TM-9(membership sense) | **Three membership models, layer-distinct but collision-prone** | Node/mesh membership (0143), authority-domain membership (0155), family membership (0158). Not contradictions — different membership objects — but a standing homonym hazard (D-4 §3). |
| TM-9 ↔ TM-1..TM-8 | **Different subjects; quarantine required** | The protected concept Topology (structure of understanding) is not a topology *model* of infrastructure/authority at all. The interview corpus itself demands non-conflation (TOP-08 boundary 5: deployment, documentation, pattern and understanding uses of topology "must not be automatically conflated"). |
| RegistryHub-as-topology | **Refused, on the record** | Fails the node test; fenced posture (RA-01/RA-03); formal retirement recommended at :12:4 (C-9, D-1 §3). |

**Matrix answer.**

- **Compatible (layer-distinct):** TM-1, TM-2, TM-3, TM-4, TM-5, TM-6, TM-7 — seven of nine, mutually reconcilable as layers of one architecture, with TM-2 the strongest candidate for the architectural layer and TM-1 explicitly subordinate to it.
- **Conflicting:** exactly one pair — the authority-locus question (C-3; TM-8 vs the record-authoritative posture anchored in the constitution's negative doctrine). All other registered "conflicts" (C-9, C-10, C-11, C-13) dissolve on classification (D-1).
- **Layer-distinct only:** TM-6 and TM-7 relative to the ratified ADRs; TM-9 relative to everything.

---

## 4. The Homonym Quarantine (mandatory finding)

The single largest source of apparent topology conflict in the estate is that "topology" is a carrying word for at least five senses:

1. **Protected concept (knowledge-semantics):** observable structure of understanding (TM-9; candidate only, no canonical definition, authority workflow deferred).
2. **Deployment/infrastructure topology:** machine/routing arrangement (TM-1 sense; the foundations interview explicitly rejects "federation = deployment topology, meshes by themselves" — chf-r003; B11).
3. **Authority-boundary topology:** the architectural sense claimed by ADR-0155 (TM-2).
4. **Documentation/visualisation topology:** graph-layout sense in documentation design concerns (knowledge topology, clusters, hubs, bridges, topology distortion).
5. **Programme/operational sense:** topology-agnosticism posture of F:10.10.

The interview corpus independently certifies this multiplicity: TOP-08's fifth candidate misunderstanding is "every use of 'topology' in the corpus refers to the protected concept", with the boundary that deployment, documentation, pattern and understanding uses must not be conflated. The topology evidence report reaches the same separation from the corpus side.

**Analysis finding:** F:12's topology determination (:12:1) operates on senses 2 and 3. Sense 1 is a protected-concept lexicon subject with its own (deferred) authority workflow and **must not be resolved as a side-effect of :12:1** — doing so would exercise lexicon authority the tranche does not hold. Sense 4 and 5 need Annex D discipline only. This quarantine is recorded in D-4 (terminology) and D-6 (work-unit impact: an execution note for :12:1).

---

## 5. What the Census Means for :12:1 (analysis-grade, not determination)

1. **The estate does not need a new topology model invented.** It needs (a) the authority-plane selection confirmed or amended (TM-2 as the architectural vocabulary, or a determined alternative), (b) the routing-plane vocabulary explicitly subordinated (TM-1's own text invites this), (c) the IA-09 conflict adjudicated (C-3 → :12:7 consumes the :12:1 answer), and (d) the homonym quarantine adopted.
2. **The strongest candidate synthesis already on the record** combines: ADR-0155 authority boundaries as architectural topology; nested-lattice "presents, never invents" discipline; RA-06 ownership-domain nodes and the federate-where/local-meaning-and-authority boundary sentence; the node test; ADR-0142's routing plane as mechanism. :12:1 evaluates — adopts, amends or refuses — rather than re-derives. This matches the charter's reconciliation framing (AD-12-C-3).
3. **The AD-12-OPEN-3 hypothesis** ("mesh semantics should first be explainable within a single Lattice before they are projected across a mesh") is testable directly against this census: every distributed model in the estate (TM-3/TM-4) already carries its single-lattice degenerate case, which is **consistent with** the hypothesis but does not prove it; :12:1 owns the answer, :12:7 consumes it.
4. **No topology model in the estate asserts mesh-reduction** ("mesh concerns reducible to sub-lattice concerns lifted across trust boundaries") — assumption A-6 remains unproven on the census evidence (tension TR-1, D-5).

---

## 6. Estate Inputs Consumed

- ADR-0142, ADR-0143, ADR-0144, ADR-0155 (and ADR-0129 paired-read lineage) — evaluated, not assumed authoritative.
- Nested-lattice analysis; registry-hub and RA-series pre-concern analyses; IA-01/IA-09 contracts.
- Topology interview corpus (lattice/design-concerns): topology-interview.json (TOP-01..TOP-13), topology-candidate.md (owner wording, provenance deferrals, TOP-08 boundaries), topology-session.md (clarifications TOP-02-C01/C02, TOP-03-C01, TOP-06-C01 controlling relationship report), topology-evidence-report.md and topology-relationship-evidence-report.md (nine protected-concept pairs Unresolved).
- Foundations interview corpus (chorais/design-concerns, chorais-foundations-01): boundary register B-items bearing on topology/federation conflation.
- Charter Draft 02 Annex B-3/B-4 estate map (topology-agnosticism source; November analysis model summary).

---

## 7. Findings Register

| ID | Finding | Grade |
|---|---|---|
| TF-1 | Nine topology models/fragments exist; seven are mutually compatible as layers | Analysis |
| TF-2 | Exactly one genuine conflict exists between topology models: the authority-locus question (C-3) | Analysis |
| TF-3 | TM-2 (ADR-0155 authority-boundary) is the strongest candidate architectural vocabulary; TM-1 (ADR-0142) self-subordinates as mechanism | Analysis (candidate) |
| TF-4 | "Topology" carries five senses; the protected concept must be quarantined from :12:1's determination | Analysis |
| TF-5 | No estate model supports or refutes mesh-reduction; A-6 remains unproven | Analysis |
| TF-6 | The protected concept Topology has no canonical definition and a deferred authority workflow; resolving it is outside F:12's authority | Analysis |
| TF-7 | Formal retirement of the RegistryHub-as-topology (flattened-mirror) residue is recommended at :12:4 | Recommendation |

No topology has been determined by this record.
