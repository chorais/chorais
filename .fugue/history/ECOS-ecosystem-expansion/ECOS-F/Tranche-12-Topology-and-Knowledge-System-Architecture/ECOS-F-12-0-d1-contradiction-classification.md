# ECOS-F-12-0-d1 — Contradiction Classification
## Architectural Reconciliation Commission · ECOS-F:12:0

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture (charter ratified: AUTHORITY-ECOS-F-12-CHARTER-01)

Commission: AUTHORITY-ECOS-F-12-0-COMMISSION-01

Deliverable: D-1 of 7

Record class: **Commission analysis record — classification and analysis only.** This deliverable does not close, resolve or retire any contradiction. Every disposition below is **recommendation-grade**, for disposition by AUTHORITY-ECOS-F-12-0-REVIEW-01. Per AD-12-C-7, contradictions may be resolved, reclassified, deferred or accepted as tensions, but never silently removed; nothing here removes any entry.

---

## 1. Purpose and Method

The commission requires every contradiction in Annex C of the ratified charter (C-1 .. C-13) to be classified against the commission taxonomy:

| Class | Meaning |
|---|---|
| T-1 | True Contradiction |
| T-2 | Terminology Collision |
| T-3 | Authority-Layer Difference |
| T-4 | Lifecycle Difference |
| T-5 | Perspective Difference |
| T-6 | Architectural Tension |
| T-7 | Scope Difference |
| T-8 | Insufficient Evidence |

or another justified category.

**Method.** For each C-entry: (a) restate the contradiction as recorded in Annex C of ECOS-F-12-CHARTER-DRAFT-02 (the governing charter baseline per AD-12-C-1); (b) inspect both sides' sources at their actual record classes (ratified ADR / PSU platform decision / pre-concern analysis / implementation-architecture contract / interview candidate); (c) classify with a **primary** class and, where genuine, **secondary** classes — composite classification is expected, because several registered items are collisions at one layer and genuine determination subjects at another; (d) state the evidence relied on; (e) record a recommended disposition **route only**, never a resolution.

**Evidence discipline.** ADR conclusions are evaluated, never assumed authoritative (charter §1 instruction carried into this analysis). Record classes are respected: a ratified ADR outranks a pre-concern analysis at the same layer; a pre-concern analysis is candidate thinking, not doctrine; interview material is attributed candidate evidence with authority role Unresolved.

**Renumbering note.** All work-unit references use the ratified eight-unit shape (AD-12-C-5): :12:6 = Federation Determination, :12:7 = Mesh Determination, :12:8 = Lattice 1.0 Completeness and Terminal-State Determination. The old→new mapping (OQ-6→:12:7; C-3→:12:7; C-10→:12:6+:12:7; C-12→:12:8) is recorded once here and used throughout D-1..D-6.

---

## 2. Classification Summary

| ID | Subject (abbreviated) | Primary | Secondary | False-contradiction? | Route (recommendation) |
|---|---|---|---|---|---|
| C-1 | Sub-lattice: no ratified construct vs addressing-scope-only adoption | **T-2** | T-6 | Partly — the structural question is genuine | :12:2 |
| C-2 | Collections: independently governed bodies vs governance-aware views | **T-1** | T-4 | No | :12:2 |
| C-3 | Authority locus: record-authoritative vs mesh-authoritative | **T-1** | T-3 | No — the sharpest true conflict in the estate | :12:7 |
| C-4 | Taxonomy ownership: all four classes in Lattice vs Perspectives/Lenses owned by Chorais | **T-3** | T-7, T-1 residual | Partly | :12:4 + :12:5 |
| C-5 | Contract Registry ownership: Core-owned vs family-owned | **T-3** | T-1 residual | Partly | :12:4 |
| C-6 | Identity posture: opaque location-independent vs ownership-in-address | **T-3** | T-6 | Partly | :12:3 |
| C-7 | Identity issuance: reserved vs required | **T-4** | T-1 | No (pending chronology check) | :12:3 |
| C-8 | Weak references to candidate sets vs one-canonical-entry-per-meaning | **T-6** | T-5 | No | :12:3 |
| C-9 | Flattened-mirror assumption vs fenced RegistryHub posture | **T-7** | T-2 | **Yes** | :12:4 (formal retirement recommended) |
| C-10 | Two trust vocabularies | **T-2** | T-5 | **Yes** | :12:6 + :12:7 (joint mapping) |
| C-11 | Two topological vocabularies | **T-3** | T-2 | Partly — vocabulary collision, layer-distinct subjects | :12:1 |
| C-12 | Lossy stimulus delivery vs evidence-derived maturity transitions | **T-4** | T-6 | Partly | :12:8 |
| C-13 | "F:12" numbering collision; discovery/topology/membership/family homonyms | **T-2** | — | **Yes** | Annex D; :12:1 first deliverable |

**Headline findings.**

- **True contradictions (T-1 primary): 2** — C-2 and C-3.
- **Genuine determination subjects carried inside otherwise-classified entries (T-1 residual): 3** — C-4, C-5, C-7.
- **False contradictions (classification alone dissolves the conflict; no architectural choice is forced): 4** — C-9, C-10, C-11 (partly), C-13.
- **Authority conflicts identified: 1 primary (C-3) plus authority-layer components in C-4, C-5, C-6, C-7 and C-11.** Per AD-12-C-4, none of the routed units may treat these as resolvable by vocabulary alone.

---

## 3. Per-Contradiction Classification

### C-1 — Sub-lattice has no ratified first-class structural construct

**As registered.** The only adopted model of "sub-lattice" in the estate is an addressing scope (ADR-0152 D-F), while ADR-0159 D-2 records that "a Family forms NEITHER a lattice NOR a sub-lattice", ADR-0135/0136 carry negations, and the tranche mandate nonetheless uses sub-lattice language. Registered route: :12:2.

**Analysis.** The estate contains at least three distinct candidate readings of "sub-lattice" — runtime boundary, ownership domain, locality partition (nested-lattice analysis) — and the records refuse different readings for different reasons. ADR-0159's refusal is scoped to **families** ("a Family forms neither a lattice nor a sub-lattice"); it does not by itself refuse every reading. ADR-0135/0136 negations refuse specific constructions, not the word. ADR-0152 D-F adopts a scoped addressing model without asserting a structural construct. The apparent contradiction therefore largely dissolves once the term's senses are separated — but what remains is a genuine, undetermined architectural question: **whether Lattice 1.0 needs a first-class sub-lattice construct at all, and if so under which reading.** That residual question is real and is exactly what :12:2 exists to determine.

**Classification.** Primary **T-2** (terminology collision across three readings). Secondary **T-6** (the residual structural question is a live architectural tension, not resolved by vocabulary work alone).

**Recommended disposition route.** :12:2 unchanged. Execution note (recommendation-grade): :12:2's first step should be term disambiguation (Annex D v2) before the in/out determination, so the determination names its reading explicitly. Charter modification required: **none.**

### C-2 — Collections: independently governed bodies vs governance-aware views

**As registered.** Source F:2.2 records "a collection is an independently governed body of knowledge"; source F:8.5 records collections as "governance-aware views over the Knowledge Fabric". Registered route: :12:2.

**Analysis.** Two recorded positions assign **different governance status to the same named construct**. Unlike C-1, this is not primarily a homonym problem: both sources speak of collections as knowledge-organisation constructs, and the asserted properties (independent governance vs derived view over a fabric) are architecturally incompatible at the determination level — a construct cannot be simultaneously a sovereign governed body and a derived view. A lifecycle reading (F:8.5 as the later refinement superseding F:2.2) is plausible and would reduce the conflict, but no supersession act between the two positions has been identified in this analysis. Until such a record is produced, the estate holds two live positions of equal recorded grade. This is a true contradiction in the commission's sense: resolution requires an architectural determination, not vocabulary work.

**Classification.** Primary **T-1** (true contradiction). Secondary **T-4** (lifecycle difference is the leading alternative explanation; unresolved — if :12:2 locates a supersession record, the classification should be revised to T-4 and the contradiction resolved by reference).

**Recommended disposition route.** :12:2 unchanged. The classification sharpens :12:2's obligation: it must either locate a supersession record (converting the entry to T-4) or make the governance-status determination itself.

### C-3 — Authority locus: record-authoritative vs mesh-authoritative

**As registered.** IA-01 §1.1 records "Lattice is Record Authoritative"; IA-09 §1.4 records "Authority belongs to the Fabric… The Mesh remains authoritative". Registered route under the ratified shape: **:12:7 (Mesh Determination)** — the pivot of OQ-6 (→ :12:7 under AD-12-C-5).

**Analysis.** This is the sharpest conflict in the estate and the one the charter's authority axis (AD-12-C-4) is built around. The two contracts assert different answers to the same question: **where does authority live in a distributed posture?** The corpus elsewhere supplies strong *negative* doctrine — RM-5 "registry posture never grants authority"; ADR-0141 AF-04 "Records carry state. Records never confer authority"; nested-lattice C-3 "topology must not INVENT authority by nesting"; ADR-0155 "hub, mesh, bridge and proxy are implementation-class shapes" — but negative doctrine does not adjudicate between two positive claims. The conflict is genuine: both sides are implementation-architecture contracts of the same record class, neither is fenced as deferred, and the constitution constrains the answer without supplying it. Note that the mesh-authoritative side also carries a **consummation dependency**: it is the object of the AD-12-OPEN-3 hypothesis ("mesh semantics should first be explainable within a single Lattice before they are projected across a mesh"), which :12:1 answers and :12:7 consumes.

**Classification.** Primary **T-1** (true contradiction). Secondary **T-3** (the two claims occupy different authority layers — record plane vs fabric plane — which is *why* they can coexist unread but is not itself the resolution).

**Recommended disposition route.** :12:7 unchanged. The determination must be made under the constitution's negative doctrine as constraints, and its authority implications must be determined simultaneously with the topology answer (AD-12-C-4).

### C-4 — Registry taxonomy ownership

**As registered.** PSU-006 places all four taxonomy classes in Lattice; RA-02 records Perspectives/Lenses owned by Chorais. Registered route: :12:4 + :12:5.

**Analysis.** The two records are of **different classes**: PSU-006 is a ratified platform decision; RA-02 is a pre-concern analysis (candidate thinking). Part of the apparent conflict dissolves on record-class grounds — a pre-concern analysis does not override a ratified decision. But the dissolution is only partial, for two reasons. First, PSU-006's authority is self-declared **inside its single-instance boundary** (the PSU estate is uniformly settled inside "single Core, single instance" and uniformly fenced at the edges — ED-29/ED-30); cross-estate taxonomy ownership sits exactly at a fenced edge, so PSU-006 does not speak with full force there. Second, the underlying subject — **who owns taxonomy classes across a Lattice↔Chorais boundary** — is genuinely undetermined and is a live authority question (per AD-12-C-4 it cannot be left to vocabulary). A further evidence weakness is on record: the family-ownership inventory has the weakest trail in the estate (an unrecorded act statement — flag, not adopt).

**Classification.** Primary **T-3** (authority-layer difference: ratified decision inside its boundary vs candidate analysis at a fenced edge). Secondary **T-7** (the two records speak at different scopes); **T-1 residual** (the underlying cross-estate ownership subject remains genuinely undetermined).

**Recommended disposition route.** :12:4 + :12:5 unchanged. :12:4 should treat RA-02 as candidate input, not a counter-doctrine; the cross-estate determination belongs to :12:5 (Collaboration Boundary).

### C-5 — Contract Registry ownership: Core-owned vs family-owned

**As registered.** PSU-001 records the Contract Registry as Core/platform-owned; RA-02 and nested-lattice W-6 record family-owned registries. Registered route: :12:4.

**Analysis.** Same shape as C-4: ratified platform decision vs pre-concern analysis. PSU-001's Core-ownership claim is made inside the single-instance boundary that the PSU estate itself fences at federation edges (F10-OQ1/FC8, F11-FC12 lineages); W-6's family-owned position is candidate analysis of the *multi-family* posture that F:12 exists to determine. The two positions are not contradictory inside their own scopes; they are **two layers of the same ownership question that has never been determined across the boundary**. The residual determination — whether contract-registry ownership follows the Core, the family, or a layered model — is genuine.

**Classification.** Primary **T-3**. Secondary **T-7**; **T-1 residual**.

**Recommended disposition route.** :12:4 unchanged. Same record-class discipline as C-4.

### C-6 — Identity posture: opaque vs ownership-in-address

**As registered.** PSU-002/PSU-007.10 record opaque, location-independent identity; RIA-05 records ownership-in-address. Registered route: :12:3.

**Analysis.** PSU-002 and PSU-007 are ratified decisions ("identity never encodes location"; location transparency); RIA-05 is a pre-concern analysis position (candidate). The record-class difference again removes the flat contradiction — but unlike C-4/C-5, the residual here is not primarily an ownership question; it is a **design-space tension**: the addressing posture selection (:12:3's core determination, with the identifier/locator/discovery-expression trichotomy, RIA-07 wildcards, RIA-08 layered resolution) must choose how much ownership semantics, if any, may be carried in addresses without violating the ratified opacity doctrine. ADR-0151 D-2 ("Ownership never enters identity") reinforces the ratified side as a strong constraint. The genuine work is reconciliation of a candidate addressing model **under** ratified constraints, not adjudication between equal doctrines.

**Classification.** Primary **T-3** (decision vs analysis). Secondary **T-6** (live design-space tension within ratified constraints).

**Recommended disposition route.** :12:3 unchanged.

### C-7 — Identity issuance: reserved vs required

**As registered.** ADR-0142 D-4 reserves issuance (authors no membership doctrine, records location grades without issuance commitments); PSU-004 requires Lattice Identifier existence. Registered route: :12:3.

**Analysis.** PSU-004 (earlier, platform-decision class) requires identifiers to exist and be attributable; ADR-0142 (later, F:10-era distributed-fabric foundations) explicitly authors no membership doctrine and defers issuance mechanics. On the evidence available, this reads as a **lifecycle difference**: the later, more specific record reserves a question the earlier record assumed answered, rather than the two records contradicting at the same layer. However, the analysis did not locate an explicit reconciliation or supersession annotation between the two positions, and a reserved-not-required posture does have live consequences (who or what issues identifiers when identity must exist — a genuine determination for :12:3 in combination with C-6). Chronology and any reconciliation annotation should be confirmed during :12:3 execution; the classification below is provisional on that check.

**Classification.** Primary **T-4** (lifecycle difference — provisional, subject to chronology/supersession confirmation). Secondary **T-1** (if no supersession record exists, the issuance posture is a genuine undetermined conflict).

**Recommended disposition route.** :12:3 unchanged. :12:3 should first attempt the lifecycle resolution (locate or record the reconciliation), then determine issuance posture.

### C-8 — Weak references vs one-canonical-entry-per-meaning

**As registered.** PSU-007.2 permits weak references to candidate sets; the Registry-Owns-Meaning lineage requires one canonical entry per meaning. Registered route: :12:3.

**Analysis.** The two positions operate at different planes: PSU-007.2 describes **reference mechanics** (a reference may be weak, unverified, pointing at a candidate set); Registry-Owns-Meaning describes **meaning authority** (the registry is the arbiter of canonical meaning). The positions are reconcilable without either yielding: a weak reference can be *resolvable through* the registry to the canonical entry, with the weakness living in the reference's verification state rather than in the meaning model. Whether that reconciliation is the intended design is precisely the open question — the resolution semantics that connect weak references to canonical entries are not recorded anywhere in the estate. This is a design pressure requiring an explicit determination, not a flat contradiction.

**Classification.** Primary **T-6** (architectural tension). Secondary **T-5** (perspective difference: reference-plane vs meaning-plane).

**Recommended disposition route.** :12:3 unchanged. The determination must state the resolution semantics explicitly; silence would leave the tension live.

### C-9 — Flattened-mirror assumption vs fenced RegistryHub posture

**As registered.** Prior planning material assumes a flattened mirror; RA-01/RA-03 record the fenced RegistryHub posture. Registered route: :12:4 (formally retire).

**Analysis.** RA-01/RA-03 already reject the flattened-mirror position on the record, with the node test ("would still exist after any reasonable change of implementation" — RegistryHub fails it) as the instrument. The "contradiction" is between an abandoned provisional planning assumption and the current analysis doctrine. No live architectural choice remains: the estate has already answered. What remains is **bookkeeping** — the stale assumption has never been formally retired, so it can resurface. Per AD-12-C-7 it may not be silently removed; formal retirement is the correct disposition.

**Classification.** Primary **T-7** (status/scope difference: provisional planning material vs current doctrine). Secondary **T-2**.

**Classification outcome: FALSE contradiction.** No determination is forced; formal retirement recommended at :12:4.

### C-10 — Two trust vocabularies

**As registered.** ADR-0134 (Trust Posture Records; capability confidence) vs ADR-0157 (local evaluation of authority claims / capability exercise). Registered route under the ratified shape: **:12:6 + :12:7, mapped jointly by trust object**, per AD-12-C-5 and charter §7 F12-CR-8.

**Analysis.** Both records govern "trust", but over **different trust objects, record classes and evaluation points**: ADR-0134's object is fabric-level capability confidence (mesh-participation adjacent); ADR-0157's object is registry-trust in the exercise of authority claims (federation adjacent). The charter's own risk register (F12-CR-8) names the real danger: merging them into one pseudo-doctrine. The two vocabularies are **parallel and non-interchangeable**; each is internally coherent. The apparent contradiction exists only because both use the word "trust" — dissolving it requires vocabulary separation, not architecture.

**Classification.** Primary **T-2** (terminology collision). Secondary **T-5** (perspective difference over different objects).

**Classification outcome: FALSE contradiction.** The joint :12:6/:12:7 mapping obligation stands unchanged (and is the guard against F12-CR-8).

### C-11 — Two topological vocabularies

**As registered.** ADR-0142 (fabric-instance vocabulary: Fabric Id / Node Id / Mesh / location grades) vs ADR-0155 (authority-boundary vocabulary: "Authority boundaries are the only architectural topology"; hub/mesh/bridge/proxy are implementation-class shapes). Registered route: :12:1.

**Analysis.** The two vocabularies describe **different layers**: ADR-0142 is deliberately infrastructure-scoped — it "authors no membership doctrine, no placement policy and no topology selection", and its operative principle is "Fabric routes. Fabric does not decide". ADR-0155 is deliberately authority-scoped — topology *means* authority boundaries, and shapes are implementation classes. Read at their own scopes, the two are compatible: one describes the routing/infrastructure plane, the other the authority plane, and ADR-0155's claim is precisely that the authority plane is the *architectural* one while ADR-0142's fabric is a *mechanism*. The collision is that both use "topology" as the carrying word, inviting conflation (see D-4 §3). What remains genuine is the **selection determination**: which vocabulary is canonical for F:12's architectural usage, and how the other is subordinated or renamed. That is a determination (architecture-adjacent) but a small one, and it belongs with :12:1 as the charter already routes.

**Classification.** Primary **T-3** (authority-layer difference: infrastructure plane vs authority plane). Secondary **T-2** (shared carrying word).

**Classification outcome: Partly false.** Vocabulary separation dissolves the collision; the canonical-vocabulary selection remains a genuine (bounded) :12:1 determination.

### C-12 — Lossy stimulus delivery vs evidence-derived maturity transitions

**As registered.** IA-06 §9 records lossy stimulus delivery; IA-08 records evidence-derived maturity transitions. Registered route under the ratified shape: **:12:8**.

**Analysis.** The two contracts govern different lifecycle stages: IA-06 governs **stimulus delivery** (inputs into the system, which may be lossy), IA-08 governs **maturity transitions** (evidence-derived state changes of knowledge artefacts). The apparent conflict — can lossy inputs support evidence-derived transitions? — is a genuine design pressure about the **evidence chain between the two planes**: what fidelity guarantees the maturity model requires from the stimulus plane, and what happens when delivery loss crosses that line. Neither record asserts the other's plane; the tension is real but inter-plane. This makes it a lifecycle-adjacent tension rather than a flat contradiction — though the determination of the evidence-chain contract is genuine and consequential for 1.0 completeness.

**Classification.** Primary **T-4** (lifecycle difference between planes). Secondary **T-6** (the inter-plane evidence-chain contract is genuinely undetermined).

**Recommended disposition route.** :12:8 unchanged (1.0-completeness adjacency: the evidence-chain contract is a completeness subject).

### C-13 — "F:12" numbering collision and corpus homonyms

**As registered.** The tranche designation "F:12" collides with an operational-model corpus document designation; "discovery", "topology", "membership" and "family" each carry multiple senses across the estate. Registered route: Annex D; :12:1 first deliverable.

**Analysis.** Pure terminology collision. No architectural position is at stake; the work is disambiguation discipline (D-4 extends the baseline and is delivered with this commission). One addition from the new estate: the topology interview corpus (TOP-08 boundary 5) independently confirms that "topology" carries deployment, documentation, pattern and understanding uses that must not be conflated — see D-4 §3.

**Classification.** Primary **T-2**.

**Classification outcome: FALSE contradiction.** Dispositioned through Annex D v2 (delivered as D-4); no unit route change.

---

## 4. Estate Observations (not contradictions)

Material inspected during classification that does **not** constitute additional contradictions, recorded to prevent later re-registration:

- **OBS-1.** Foundations boundary register (chorais-foundations-01, B01–B14) records *audience-misunderstanding risks* (e.g. B11 "Federation = multiple machines", B06 "Registry identity confers authority") — these are documented conflation hazards already governed by ratified doctrine (ADR-0155 Not-Federation Clarification; ADR-0151 D-2). They are teaching-surface items, not estate contradictions.
- **OBS-2.** The topology interview corpus records that the protected concept **Topology** (knowledge-semantics sense) has candidate owner wording (TOP-01), no standalone canonical definition, and explicitly deferred authority/stewardship provenance (TOP-02-C02, TOP-03-C01). This is an **open provenance situation**, routed as tension TR-7 in D-5 — not a contradiction between two recorded positions.
- **OBS-3.** The authority interview (auth-01) records that accountable ownership, review responsibility and delegation routing remain Unresolved or Partially Identified across AUTH-01..AUTH-05 under an active hold (AUTH-HOLD-01). This is an **evidence gap**, not a contradiction; routed as TR-10 in D-5.
- **OBS-4.** The signal interview (sig-01) is closed-not-ready with ten responses pending. Outside F:12 scope; noted in D-5 TR-9 only to prevent misrouting.

---

## 5. Summary for Review

For AUTHORITY-ECOS-F-12-0-REVIEW-01, the classification estate establishes:

1. **Two true contradictions** (C-2, C-3) requiring genuine architectural determination — both already routed (:12:2, :12:7).
2. **Three entries carrying genuine residual determinations** inside otherwise-classifiable differences (C-4, C-5, C-7) — all already routed (:12:4/:12:5, :12:4, :12:3).
3. **Four false contradictions** (C-9, C-10, C-11-partly, C-13) — resolvable by formal retirement (C-9), joint vocabulary mapping (C-10), vocabulary selection (C-11) and disambiguation discipline (C-13); no scope change implied.
4. **No entry requires a new work unit, a merged unit, or a deleted unit.** All recommended routes match the ratified eight-unit shape.
5. **Charter amendment requirement: none identified at classification grade.** The tension and authority estates (D-3, D-5) carry the remaining observations that could motivate amendment; the review act holds the decision.

No contradiction has been closed. All thirteen remain on the Annex C register with classification annotations now available.

---

## 6. Interview-Corpus Addendum (2026-12-01)

**Scope.** After the initial classification pass, the design-concerns interview corpus was re-inspected at full-read depth (`lattice/design-concerns/candidates/interview-sessions/`: topology-session.md complete — TOP-01..13 plus all seven clarifications; tension-session.md complete; INTERVIEW-CLOSURE-TEN-01; TEN-R001/R002 complete with R003..R006 substance consumed through the session's reconciliation records; tension-future-capability-observation; tension-level-2-level-3-analysis complete). This addendum records interview-derived context bearing on the contradiction and tension analysis. **It changes no classification, closes no contradiction, and amends neither the charter nor the deliverable's earlier sections.**

### 6.1 Topology interview corpus (2026-11-29)

- **IA-1.** TOP-01 candidate owner wording (Candidate testimony, canonical meaning Unresolved): *"Topology is the observable structure of understanding within Lattice… descriptive rather than predictive. Different perspectives and lenses may interpret the same topology differently, while signals and emergence describe observations and changes occurring within that topology rather than being part of its definition."* The descriptive-not-normative boundary and the signals/emergence exclusion independently corroborate the C-11 layer-separation analysis (infrastructure vs authority planes) and D-2's five-sense quarantine.
- **IA-2.** TOP-02: no standalone authoritative lexicon entry, ADR or authority act defining Topology was identified; the subject characterises the concept as a synthesis across seven source families (Perspective Model F:4.17, Knowledge Ontology, ADR-0118, ADR-0122, ADR-0121, ADR-0140, documentation-graph specifications; plus ADR-0115/0116/0120/0123/0125/0139/0142 inspected). Recorded revisions: Lattice `55c9759…`, Chorais `e96ef5b…`. The confirming source-owner role is recorded **only as a working assumption** ("Project owner / semantic architecture authority"), explicitly not established — consistent with TR-7 and TR-10.
- **IA-3.** TOP-03: the subject states a four-step route before candidate wording may be treated as canonical — source-owner review; protected-concept review; lexicon inclusion or equivalent recorded authority act; discovery validation — with all remaining workflow details (approval authority, promotion mechanism, reviewer set, quorum) explicitly deferred. This is the **concrete form** of TR-7's deferred promotion workflow and intersects candidate OQ-2 (lexicon-promotion workflow routing).
- **IA-4.** TOP-04: eight protected concepts (Assertion, Evidence, Confidence, Perspective, Lens, Relationship, Engram, Understanding) are intended to remain unchanged; the Topology/Understanding boundary is flagged for continued review; canonical Understanding wording was excluded from the interview's scope (TOP-04-C01: the distinguishing phrase is explanatory, not authoritative).
- **IA-5.** TOP-05: Knowledge Fabric association is owner-confirmed **as testimony, not a semantic edge**; Cluster remains Candidate/Unresolved with no canonical Cluster model identified in Lattice's knowledge-representation semantics.
- **IA-6.** TOP-06 (controlled by topology-relationship-evidence-report.md, 2026-11-29, SHA-256 recorded in the session): **all nine protected-concept endpoint pairs remain Unresolved** — meanings, directions and scope. No semantic edge is promoted from interview interpretation.
- **IA-7.** TOP-08: five candidate conflations with boundaries — Topology ≠ graph; ≠ Knowledge Fabric; ≠ Understanding; does not determine meaning (descriptive, not normative); corpus uses of "topology" (deployment, documentation, pattern, understanding) must not be conflated with the protected concept. This reinforces the C-13 homonym discipline and D-4 §3's five-sense work.
- **IA-8.** TOP-09-C01: the earlier "appear to be approved" wording was **withdrawn** by the subject — illustration existence and documentation use are Supported; canonical illustration approval remains Unresolved. Guard: no D-2/TM illustration material may be read as approved canonical imagery.
- **IA-9.** TOP-10/11/12/13: human example **Missing**; organisational example **Missing** (organisational application Unknown); audience evidence **Deferred/Missing** (mappings retained as Candidate hypotheses only); canonical diagram **Missing**.

**Bearing on classification.** None of IA-1..IA-9 creates a new contradiction between recorded positions. They enrich OBS-2/TR-7 (open provenance situation, outside F:12 authority), corroborate the C-11/C-13 vocabulary analysis, and impose the IA-8 approval-withdrawal guard on downstream units. No classification annotation in §2/§3 changes.

### 6.2 Tension interview corpus (2026-11-30)

- **IB-1.** TEN-01 provisional account (Draft throughout): Tension describes a condition arising when competing factors exert opposing influence upon relationships, understandings or connected knowledge structures; it is not equivalent to Conflict, Contradiction, Dissonance, Uncertainty or Disagreement, which may contribute to it.
- **IB-2.** Criteria status: **A–D are candidate necessary conditions only**; criterion **E remains unresolved** (P1 separate consequential-relevance condition vs P2 absorbed into active/relevant pulls — TEN-C07 closed Unresolved, no discriminating evidence); A-D/A-E joint sufficiency is not established; no derivation rule is claimed.
- **IB-3.** TEN-02/TEN-03 (closure record): **no Tension-specific semantic authority has been identified**; the lexicon-first review route is provisional and subject to authority confirmation; TEN-03 is transferred to a "governance workstream" **with no recorded recipient**. This is the **second concrete instance** of the cataphatic positive-attribution gap (TR-10; auth-01 was the first) and a live unowned obligation. **Flagged for AUTHORITY-ECOS-F-12-0-REVIEW-01 (recommendation-grade): a candidate fourth OQ — routing of the TEN-03 governance transfer** — alongside D-6's three candidate OQs.
- **IB-4.** Boundary distinctions recorded as Draft (TEN-R004/R005, TEN-C04..C06): available vs achieved resolution; management (constraining effects while pulls remain) vs resolution (demonstrating different applicability contexts so shared relevance ceases); absence of Tension vs existing Tension that is not increasing; contextual persistence as survival beyond the revealing observation, not an elapsed-time test.
- **IB-5.** Evidence posture: **all four provenance-backed contributor-present/Tension-absent counterexamples remain Missing**; no evidenced contribution mechanism exists; candidate associations (Conflict, Understanding confirmed-adjacent; Contradiction, Dissonance, Confidence divergence, Perspective potential) are interview-derived only. The validation-logic asymmetry (contributor-present/Tension-absent tests sufficiency; Tension-present/criterion-absent tests necessity; all-criteria-present/Tension-absent tests joint sufficiency) is assistant analysis, not subject amendment.
- **IB-6.** Level posture: **Level 2 (derived semantic construct) is the accepted working position; Level 3 is deferred** with recorded reconsideration triggers (independently addressable durable assessment; governed shared interpretation across consumers; demonstrated cross-subject operation; Tension-specific lifecycle with accountable authority). Derivability from existing model elements is **Unresolved** (partial substrate confirmed; no complete derivation rule); the reuse-vs-rename discipline applies — renaming Dissonance records as Tension would change their subject/meaning boundaries, not avoid an architecture decision.
- **IB-7.** Closure (INTERVIEW-CLOSURE-TEN-01): execution gate **closed**; reopening requires materially new evidence; logical dependency register D-01..D-05 recorded; workstream separation (governance follow-up vs evidence-triggered semantic review) creates **no recipient, commission or authority**. All thirteen questions closed with Unknown/Missing/Deferred dispositions; all semantic responses remain Draft.
- **IB-8.** The future-capability observation (runtime identification, calculation, persistence, visualisation or operational use of Tension) is **preserved, not commissioned** — TR-8's DORMANT-BY-RECORD status is confirmed unchanged.

**Bearing on classification.** IB-1..IB-8 do not alter any C-1..C-13 classification. TR-8 remains dormant-by-record; **TR-10 gains a second concrete instance** (IB-3); one recommendation-grade routing observation is flagged for the review act. No contradiction, tension or classification entry is closed or resolved by this addendum.

### 6.3 Discipline notes

Interview material remains attributed candidate evidence with authority roles Unresolved (protection discipline). Withdrawn wording (TOP-09-C01) and superseded phrasing are retained as transcript history, not current assertions. No promotion, ratification, semantic-register update or lexicon entry results from this addendum. Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED.

---

## 7. Website-Surface Addendum (2026-12-01)

**Scope.** At Programme Authority direction, the `website` repository's Lattice surface was inspected (`website/lattice/`; website HEAD `e0da87e`, clean — "Documentation pre-alpha run for Chorais"). The inspection found a **deployed, generated Lattice documentation subsite** and its controlling publication policy. This addendum records the finding as published-surface evidence bearing on the contradiction, authority and terminology analysis. **It changes no classification, closes no contradiction, and amends neither the charter nor the deliverable's earlier sections.**

- **WA-1.** A generated Lattice documentation subsite exists at `website/lattice/generated/` (GitHub Pages-deployable at the `lattice/generated/` path within the existing Chorais site deployment), produced 2026-11-30 by generator `docs-v1.1` under specification `DOCS-V1-GENERATION-01`, from a source estate comprising the discovery/candidate records, Lattice implementation documentation, the ADR corpus and the ECOS-F Markdown history, controlled by `website/lattice/publication-policy.json` (source revision `ac3a8039…`, graph revision `db1c4b49…`, reproducible-build discipline with byte-identical regeneration, AT-01..AT-15 acceptance tests). The published-surface question recorded in TR-11 is therefore **no longer hypothetical**: a concrete Lattice publication surface exists alongside the Chorais site.
- **WA-2.** The surface's authority model is **implemented apophatic**: every page carries `owner`, `steward`, `review_owner` and `approval_authority` as **distinct nullable fields with unestablished assignments remaining null** (acceptance test AT-09), `authority_status: Unknown`, and the standing banner *"Generated evidence projection, not an authority act. Publication status and interview lifecycle are separate."* The publication policy states the rule directly: *"publication never promotes source authority."* This is the apophatic-strong posture identified in D-3 §2 (AF-1) rendered as **working publication behaviour**, not merely design posture.
- **WA-3.** The surface defines a publication-grade status vocabulary — `Ratified / WorkingPosition / Draft / Held / MissingEvidence / Unknown` — with conservative mapping (sources "Accepted but not explicitly Ratified" are published as Draft; "no status escalation through rendering", AT-15). This is a **further status vocabulary alongside** the programme determination vocabulary and the interview lifecycle vocabulary — supporting the T-3/T-4-style layer separations already applied in §2/§3 rather than creating a contradiction. Its joint-mapping discipline is noted for D-4 (§5 addendum there).
- **WA-4.** The surface implements a concrete Lattice↔Chorais publication separation: *"The existing Chorais site and custom content are untouched. The deployable Lattice site is isolated under `lattice/generated/`."* This is material recorded context for TR-11 (D-5 §5 addendum) and for :12:5 Collaboration Boundary Determination — the published estate already operates a separation mechanism whose boundary semantics F:12 has yet to determine.
- **WA-5.** The surface publishes controlling interview lifecycles as **TOP Complete, TEN Closed, AUTH Held, SIG Active** — consistent with the interview corpus consumed in §6; no divergence identified.
- **WA-6.** The published concept registry comprises **38 concept pages**. `concept:topology` is published as Draft / lifecycle Complete / authority Unknown, with meaning = TOP-01 candidate testimony only, `definition_status: Unknown`, `lexicon_entry_state: Missing`, and candidate navigation associations limited to `cluster` and `knowledge-fabric` (explicitly "navigation associations, not confirmed semantic edges"). This confirms at published-surface grade the D-4 §2.1 findings and TR-7's quarantine: **no canonical definition or lexicon entry exists**, and the concept's nearest published neighbours are recorded for :12:1/:12:4 attention.
- **WA-7.** The surface's Authority & Governance area publishes the **ratified ADR-0115 stewardship table**: seven stewardship services (Lattice, Synaptic, Pathfinder, Synthesis, Iceberg, RegistryHub, Governance Framework), with the Lattice/Synaptic separation (*"Lattice owns knowledge… Lattice does not own meaning between knowledge"*) and RegistryHub as canonical-definitions steward (*"provides canonical definitions consumed by Knowledge Fabric services"*). Published-surface ratification of a service-stewardship decomposition **in which Lattice is one stewardship service within a broader Knowledge Fabric ecosystem** — recorded context for :12:1 (topology frame), :12:4 (registry architecture; a `concept:canonical-contract-register` page also exists) and :12:5 (collaboration boundaries). Not a determination; the ADR-0115 wording is cited with its recorded caveat ("Not appointments or deployment topology").
- **WA-8.** The same governance area publishes the **ECOS-F authority-act corpus** (F:2..F:8 authority acts and governance records) as Draft source views with authority fields null. Programme governance records therefore appear on the public Lattice surface as evidence, not as authority — a concrete public rendering of the authority-layer separation analysed in D-3 §6 (platform authority vs programme governance authority), consistent with the surface's governing line *"Documentation reflects source state. It does not determine it."*

### 7.1 Bearing on classification

None of WA-1..WA-8 creates a new contradiction between recorded positions; no C-1..C-13 classification changes. TR-11 gains concrete published-surface context (recorded in D-5 §5); the publication-status vocabulary and the 38-concept published registry are noted for D-4 (§5 addendum); the implemented authority-nullability is recorded in D-3 (§8 addendum). No contradiction, tension entry or register status is closed or resolved by this addendum.

### 7.2 Discipline notes

The website surface is inspected as evidence only; nothing published there is promoted to programme standing, and no publication-surface determination is made by :12:0. The subsite's Draft warnings, null authority fields and status separations are recorded as observed behaviour. Zero code change; Lattice `56e0536`; website `e0da87e` clean; Register Revision 14; thirteen standing pauses UNLIFTED.
