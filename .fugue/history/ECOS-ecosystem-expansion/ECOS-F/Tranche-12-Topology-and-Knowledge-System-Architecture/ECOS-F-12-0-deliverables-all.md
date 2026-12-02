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
# ECOS-F-12-0-d3 — Authority Boundary Analysis
## Architectural Reconciliation Commission · ECOS-F:12:0

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-3 of 7

Record class: **Commission analysis record — classification and analysis only.** No authority is determined, assigned, delegated or amended. Findings are analysis-grade input for AUTHORITY-ECOS-F-12-0-REVIEW-01 and for the authority-carrying work units (:12:1, :12:3, :12:4, :12:5, :12:6, :12:7).

---

## 1. Why This Analysis Exists

AD-12-C-4 adopts Authority as a first-class review axis: **no topology determination shall be considered complete unless its authority implications are simultaneously determined.** This deliverable maps the authority estate that constraint operates on: where authority is recorded as living, where it is recorded as *not* living, where it is undetermined, and where the estate's authority records are weakest.

---

## 2. The Authority-Locus Contradiction (C-3) in Depth

The estate's single primary authority conflict (D-1 §3, C-3):

- **IA-01 §1.1:** "Lattice is Record Authoritative."
- **IA-09 §1.4:** "Authority belongs to the Fabric… The Mesh remains authoritative."

**What the corpus contributes.**

*Negative doctrine (strong, ratified, consistent):*

- RM-5 — "registry posture never grants authority."
- ADR-0141 AF-04 — "Records carry state. Records never confer authority."
- Nested-lattice analysis C-3 — "topology PRESENTS the nesting; it must not INVENT authority by nesting."
- ADR-0155 — "Authority boundaries are the only architectural topology; hub, mesh, bridge and proxy are implementation-class shapes"; Not-Federation Clarification — federation is determined by authority-boundary crossing, not topology, transport, runtime shape or storage arrangement.
- ADR-0151 D-2 — "Ownership never enters identity."

*Positive attribution (weak, scattered, partially unresolved):*

- IA-01 asserts record-authoritativeness for the single-lattice posture.
- IA-09 asserts fabric/mesh authoritativeness for the distributed posture — and is the only record making so strong a positive claim for the mesh plane.
- The foundations interview supplies a runtime-plane attribution with explicit revision discipline: **"Host decides; Boundary translates/validates; Engine performs"** (CHF-R004 revising CHF-R003; authority ownership "is not delegated" — B09/B10 lineage). This is candidate interview evidence, not doctrine, but it is the only recorded *positive* authority-attribution model in the recently-added estates.
- The authority interview (auth-01) records that accountable ownership by asset/scope, review responsibility, general approval responsibility and dispute routing are **Partially Answered or Unresolved** across AUTH-01..AUTH-05, under an active managed hold (AUTH-HOLD-01). For AUTH-01/AUTH-05 a historical contract-register ownership assertion has been located, but "verifying its authority basis remains open."

**Analysis.** The estate has an unusually strong **apophatic** authority doctrine — an extensive, ratified, mutually consistent body of "X never confers authority" records — and a comparatively weak **cataphatic** record: few positive statements of where authority *does* live, and the ones that exist conflict at the distributed-plane boundary (C-3) or are candidate-grade (interview corpus). The negative doctrine constrains any :12:7 determination (no mesh shape, registry posture, federation mechanism or topology construct may be granted authority by construction), but it does not adjudicate between IA-01 and IA-09. That adjudication is genuine determination work, correctly routed to :12:7, with :12:1 supplying the topology frame under AD-12-C-4.

---

## 3. Authority Fences Already on the Record

Fences that bound F:12's own authority and any determination it produces:

| Fence | Content | Source lineage |
|---|---|---|
| ED-29/ED-30 | PSU-estate edge fences: federation, mesh, cross-family identity and trust are outside PSU decisions' settled scope | PSU estate; charter Annex B-4 |
| F10-OQ1/FC8, F11-FC12 | Registry-family and fabric-trust deferral lineages | F:10/F:11 routed concerns (D-2 estate) |
| RM-12 | No Register mutation without Authority act | Registry Mode doctrine |
| AD-12-OPEN-4 | Opening F:12 approved nothing: no federation, topology, sub-lattice, mesh, registry families or registry federation | F:12 opening act |
| Commission §7 | :12:0 may not determine topology, federation, mesh, sub-lattices, approve architecture, close contradictions or amend the charter | AUTHORITY-ECOS-F-12-0-COMMISSION-01 |
| Programme standing pauses | Thirteen pauses UNLIFTED throughout | Programme governance state |

**Analysis finding:** the fences are coherent and mutually reinforcing; no fence conflict was found. The PSU estate is uniformly settled *inside* its self-declared single-instance boundary and uniformly silent *at* the edges F:12 exists to determine — the fences are the shape of that silence, not defects in it.

---

## 4. Trust Models as Authority-Adjacent Records

Two trust vocabularies exist (C-10; D-1 §3):

- **ADR-0134** — Trust Posture Records; object: fabric-level capability confidence (mesh-participation adjacent → :12:7 under the ratified split).
- **ADR-0157** — local evaluation of authority claims / capability exercise; object: registry-trust (federation adjacent → :12:6).

Both are records about *evaluating* claims, not about *holding* authority. Classified as a terminology collision over different trust objects (D-1); mapped jointly across :12:6/:12:7 with the route recorded in both (charter §5.4). The charter risk F12-CR-8 (trust-model conflation into one pseudo-doctrine) remains the operative guard.

**Analysis finding:** trust is the thinnest raw material in the PSU estate — "the entire PSU estate defers it" (charter Annex B-4). The two ADR vocabularies are the estate's only mature trust records; everything else is fenced. This is recorded as tension TR-6 (D-5).

---

## 5. Family, Delegation and Identity Authority Questions

- **Families:** ADR-0159 D-2 — "a Family forms NEITHER a lattice NOR a sub-lattice." Families are governance constructs, not topology constructs; family membership is the third membership model (with ADR-0143 node membership and ADR-0155 authority-domain membership) and the three must not be conflated (D-4 §3).
- **Delegation:** delegation *models* are recorded (PSU-005 governance/core boundary lineage; governance framework ADR-0141), but **actual applicable assignments and routing values remain unestablished** (auth-01 unresolved register). No delegation act binds the F:12 estate.
- **Identity authority:** ADR-0151 D-2 — ownership never enters identity; ADR-0159 lineage — registry identity confers nothing (foundations B06). The open posture questions are C-6 (identity posture) and C-7 (identity issuance reserved vs required), both routed :12:3; the issuance question is classified T-4-primary/T-1-secondary (D-1 §3) — the later ADR reserves what the earlier PSU decision requires, pending chronology confirmation.

---

## 6. Programme-Authority Layer (governance layer, distinct from platform authority)

The authority axis operates at two layers that must not be conflated (Annex D discipline):

1. **Platform authority** — where authority lives inside Lattice's architecture (the C-3 subject; :12:7's determination).
2. **Programme governance authority** — who holds determination authority over the programme record estate (Programme Authority acts; this tranche's review chain; AD-12-C-4's constraint itself is an act of this layer).

**Analysis finding:** the strongest authority-attribution records in the entire estate are at layer 2 (the authority chain itself — every F:11 milestone was achieved through explicit authority acts, and the charter, commission and this analysis are all layer-2 records). At layer 1, positive attribution is weak (§2). A consequence for later work units: determinations that need *new* positive authority attribution (e.g. who issues identities, who owns taxonomy across the estate boundary, whether any surface holds mesh authority) may require **authority acts at layer 2** — i.e. the work units can determine the architecture, but binding attribution of platform authority to specific actors/constructs may itself need Programme Authority action. This is recorded as tension TR-10 (D-5) and as an OQ candidate in D-6 §4.

---

## 7. Findings Register

| ID | Finding | Grade |
|---|---|---|
| AF-1 | The estate's authority doctrine is strong apophatically ("confers nothing" lineage) and weak cataphatically (positive attribution) | Analysis |
| AF-2 | C-3 is the only genuine authority-plane conflict; adjudication belongs to :12:7 with the :12:1 topology frame | Analysis |
| AF-3 | The runtime-plane positive attribution (Host/Boundary/Engine) is candidate interview evidence with recorded revision discipline; usable as input, not doctrine | Analysis |
| AF-4 | All PSU-estate authority fences are coherent; the PSU silence at F:12's edges is deliberate and fenced, not contradictory | Analysis |
| AF-5 | Trust is the thinnest raw material; two parallel non-interchangeable vocabularies must be mapped jointly across :12:6/:12:7 | Analysis |
| AF-6 | Delegation and ownership-assignment records exist as models; no applicable assignments are established (auth-01 hold) | Analysis |
| AF-7 | Positive authority attribution may require layer-2 (Programme Authority) acts beyond work-unit determinations | Analysis (flag for Authority) |

No authority has been determined, assigned or amended by this record.

---

## 8. Website-Surface Addendum (2026-12-01)

At Programme Authority direction the `website` repository's Lattice surface was inspected (`website/lattice/`; website HEAD `e0da87e`, clean). One corroboration finding is recorded; the findings register above is unchanged.

- **WA-D3-1.** The deployed Lattice documentation subsite (`website/lattice/generated/`, generator `docs-v1.1`, generated 2026-11-30, controlled by `website/lattice/publication-policy.json`) **implements** the apophatic authority posture this analysis identified as design posture: every page carries `owner` / `steward` / `review_owner` / `approval_authority` as distinct **nullable** fields with unestablished assignments remaining null (acceptance test AT-09), `authority_status: Unknown`, and the policy rule *"publication never promotes source authority."* The same surface publishes an authority-evidence finding consistent with AF-6: ADR-0141 resolves authority representation at implementation-form grade, while actual appointments, permission bindings, delegation grants and operational routing values remain unestablished.

**Bearing.** AF-1 (apophatic-strong / cataphatic-weak) and AF-6 (models recorded, assignments unestablished) are corroborated at published-surface grade. No finding is regraded; no authority is determined, assigned or amended by this addendum. Full inspection context: D-1 §7 (WA-1..WA-8). Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED.
# ECOS-F-12-0-d4 — Terminology Reconciliation
## Architectural Reconciliation Commission · ECOS-F:12:0

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-4 of 7

Record class: **Commission analysis record.** Per AD-12-C-8, Annex D of the ratified charter is the governing terminology-disambiguation baseline for the tranche. This deliverable **extends** that baseline with the homonyms and collisions surfaced by the newly inspected estates, and proposes binding usage rules as **recommendation-grade** material for AUTHORITY-ECOS-F-12-0-REVIEW-01. It does not redefine any protected concept and does not amend Annex D unilaterally.

---

## 1. Annex D Baseline (carried forward, unchanged)

The ratified Annex D governs the following, and its rules remain in force:

- **"F:12"** = the ECOS-F:12 tranche; never the operational-model corpus document designation.
- **"topology"** = three senses distinguished (protected concept / infrastructure / authority-boundary), with full-form usage required on first appearance in tranche records.
- **"discovery"** = two mechanisms distinguished (source F:9 candidate-set discovery vs space/node discovery).
- **"family"** = governance sense (ADR-0159) vs taxonomy sense, never conflated.
- **"membership"** = three models distinguished (ADR-0143 node/mesh; ADR-0155 authority-domain; ADR-0158 family).
- Homonym discipline: full formal titles on first use; scope qualifiers where senses meet.

C-13 is dispositioned through this deliverable at classification grade (D-1 §3): a pure T-2 terminology collision.

---

## 2. New Collisions Surfaced by the Newly Inspected Estates

### 2.1 "topology" — sense count raised from three to five

The topology interview corpus independently certifies more senses than the charter baseline recorded. TOP-08 (topology-candidate.md, boundary 5) records: "Evidence investigations identified **deployment, documentation, pattern and understanding uses** of topology that must not be automatically conflated." The topology evidence report reaches the same separation from the corpus side. Extended sense list (analysis-grade; for Authority adoption into Annex D v2):

| Sense | Domain | Controlling posture |
|---|---|---|
| T-sense-1 | **Protected concept (knowledge-semantics):** observable structure of understanding within Lattice; descriptive not predictive | Candidate owner wording only (TOP-01); no canonical definition; lexicon authority and promotion workflow explicitly deferred (TOP-02-C02, TOP-03-C01). **Outside F:12's authority to define.** |
| T-sense-2 | **Deployment/infrastructure topology:** machine/routing arrangement (Fabric Id / Node Id / Mesh / location grades) | ADR-0142 (routing plane; "Fabric routes. Fabric does not decide") |
| T-sense-3 | **Authority-boundary topology:** the architectural sense | ADR-0155 ("Authority boundaries are the only architectural topology"; shapes are implementation class) |
| T-sense-4 | **Documentation/visualisation topology:** graph-layout sense (knowledge topology, clusters, hubs, bridges, topology distortion) | Documentation design concerns; scope-limited to documentation |
| T-sense-5 | **Programme/operational sense:** topology-agnosticism posture | F:10.10 lineage |

**Usage rule (proposed):** tranche records referring to :12:1's subject must write "topology (authority-boundary sense)" or "topology (infrastructure sense)"; the bare word may not carry the architectural meaning in any determination record.

### 2.2 "tension" — three senses

| Sense | Domain |
|---|---|
| Protected concept `concept:tension` | Knowledge-semantics; Level 2 derived-semantic-construct working position; Level 3 deferred; interview closed with recorded unresolved outcomes (INTERVIEW-CLOSURE-TEN-01); future runtime capability explicitly *not* requested (tension-future-capability-observation) |
| Architectural tension | Commission classification class T-6 (D-1 §1) |
| Programme tension | The :12:0 tension register (D-5) — programme-review artefacts, not knowledge artefacts |

**Usage rule (proposed):** in tranche records, "tension" unqualified means the programme sense (D-5 register); the protected concept is always written `concept:tension`.

### 2.3 "signal"

`concept:signal` (protected; sig-01 interview open, closure readiness not established, ten responses pending) vs review-signal usage in design-concerns material (signal families in documentation discovery). The signal concept is **outside F:12 scope**; recorded here only to prevent accidental absorption (see TR-9, D-5).

### 2.4 "authority" — four senses

| Sense | Domain |
|---|---|
| Platform authority | Where authority lives inside Lattice's architecture (C-3 subject; :12:7) |
| Programme governance authority | Determination authority over the programme record estate (Programme Authority acts; this review chain) |
| Record-class authority | Ratified vs Candidate vs Draft status of records (discovery estate status-separation discipline) |
| Interview authority | The confirming role of interview subjects — Unresolved throughout the topology/tension/auth/sig corpora; never inferred |

**Usage rule (proposed):** these four never substitute for one another; a ratified record's authority is record-class authority, not an attribution of platform authority.

### 2.5 Established distinctions reaffirmed by the interview corpus

The foundations boundary register (chorais-foundations-01) independently records, at interview grade, the distinctions the ratified corpus already carries. Reaffirmed with their source anchors:

- Registry ≠ RegistryHub (B03; F17; RA-01/RA-03 fencing; node-test failure).
- Discovery ≠ Selection ≠ Resolution (B04/B05; F07/F08/F09).
- Registry identity confers no authority (B06; ADR-0151 D-2).
- Federation ≠ multiple machines / deployment topology (B11; ADR-0155 Not-Federation Clarification).
- Freeze ≠ Replay ≠ Restart (B07/B08; source-scoped operations, not one universal replay definition).
- Host decides; Boundary translates/validates; Engine performs; authority ownership is not delegated (B09/B10; CHF-R004 revising R003).
- Runtime ≠ architectural ≠ programme governance (B13); Fugue ≠ runtime governance (B14).

These are conflation *hazards* (teaching-surface items), not estate contradictions (D-1 §4 OBS-1). They are recorded here so :12:1..:12:8 records can cite them when the same conflations threaten architectural language.

### 2.6 "Level 2 / Level 3"

The tension investigation's level labels are **comparison alternatives adopted for one interview task**, explicitly "not a newly adopted Lattice classification system" (tension-level-2-level-3-analysis §0). They may be cited only with that qualification; they must not enter Annex D as Lattice vocabulary.

---

## 3. Proposed Annex D v2 Additions (recommendation-grade, for Authority adoption)

| ID | Term | Rule |
|---|---|---|
| TD-1 | topology | Five senses (§2.1); sense-1 quarantine: no F:12 record may define or redefine the protected concept; :12:1 operates on senses 2 and 3 only |
| TD-2 | tension | Three senses (§2.2); bare word = programme sense in tranche records |
| TD-3 | signal | `concept:signal` outside F:12 scope (§2.3) |
| TD-4 | authority | Four senses (§2.4); no substitution across senses |
| TD-5 | level 2/level 3 | Interview-task labels only; never Lattice vocabulary (§2.6) |
| TD-6 | conflation-hazard citations | B-register items citable as named hazards with their F-anchors (§2.5) |

---

## 4. Findings Register

| ID | Finding | Grade |
|---|---|---|
| TMR-1 | Annex D baseline is sufficient for C-13; the new estates raise the "topology" sense count from three to five and add tension/signal/authority/level-label disciplines | Analysis |
| TMR-2 | The protected concept Topology cannot be resolved by F:12 without exercising lexicon authority the tranche does not hold; its promotion workflow is itself an open authority question (TOP-03-C01) | Analysis |
| TMR-3 | The interview corpora's recorded distinctions align with ratified doctrine everywhere they overlap; no interview finding contradicts a ratified ADR position | Analysis |
| TMR-4 | Annex D v2 additions are proposed in §3 for Authority adoption; not self-effectuating | Recommendation |

No protected concept has been redefined. Annex D is not amended by this record.

---

## 5. Website-Surface Addendum (2026-12-01)

At Programme Authority direction the `website` repository's Lattice surface was inspected (`website/lattice/`; website HEAD `e0da87e`, clean). Two vocabulary observations are recorded; the findings register above is unchanged.

- **WA-D4-1.** The deployed subsite (`website/lattice/generated/`, generator `docs-v1.1`, controlled by `website/lattice/publication-policy.json`) carries a publication-grade status vocabulary — `Ratified / WorkingPosition / Draft / Held / MissingEvidence / Unknown` — deliberately separate from both the programme determination vocabulary and the interview lifecycle vocabulary ("publication status and interview lifecycle are separate"), with conservative mapping and no escalation through rendering (AT-15). This is a further instance of the layered-vocabulary pattern already mapped in §2; no substitution hazard arises while vocabularies remain named and separated.
- **WA-D4-2.** The published concept registry comprises 38 concept pages. `concept:topology` is published as Draft / authority Unknown with `lexicon_entry_state: Missing` and meaning = TOP-01 candidate testimony only — confirming at published grade §2.1's sense-1 quarantine and TD-1. Its recorded candidate navigation associations (`cluster`, `knowledge-fabric`) are explicitly "navigation associations, not confirmed semantic edges" and carry no Annex D standing.

**Bearing.** If F:12 determinations later touch the published surface (e.g. under :12:5 Collaboration Boundary), a future Annex D entry naming the publication-status vocabulary and its non-substitution rule may be proposed — recommendation-grade note only, not adopted here. No protected concept has been redefined; Annex D is not amended by this addendum. Full inspection context: D-1 §7 (WA-1..WA-8). Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED.
# ECOS-F-12-0-d5 — Tension Register
## Architectural Reconciliation Commission · ECOS-F:12:0

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-5 of 7

Record class: **Commission analysis record.** This register is distinct from the Annex C contradiction register (AD-12-C-7). Contradictions are pairs of recorded positions that cannot both be canonical; **tensions** are open design pressures, evidence gaps, unproven hypotheses and governance exposures that do not take the contradiction form but materially shape determination work. Entries here are **analysis-grade**; routing is recommendation-grade for AUTHORITY-ECOS-F-12-0-REVIEW-01. Nothing here is closed, resolved or approved.

("Tension" is used in the programme sense throughout — see D-4 §2.2.)

---

## 2. Register

### TR-1 — Mesh-reduction hypothesis unproven

- **Subject:** working assumption A-6 — "mesh concerns may be reducible to sub-lattice concerns lifted across trust boundaries."
- **Evidence:** no topology model in the estate asserts or supports the reduction (D-2 §5.4); the mesh determination unit :12:7 exists partly because the A-3 evaluation found evidence that **intra-fabric mesh may exist without federation**, which cuts against a reduction-to-federation reading as well.
- **Status:** OPEN. Consequence if it stays unresolved: :12:7 must determine mesh independently, not as a derived view of sub-lattices.
- **Route:** :12:1 (hypothesis consummation) + :12:7 (independent determination).

### TR-2 — Intra-fabric mesh without federation

- **Subject:** the possibility that mesh semantics exist *inside* a single fabric, distinct from cross-boundary federation (the basis of the ratified A-3 split of :12:6/:12:7).
- **Evidence:** ADR-0129/0143 advertisement ∧ availability membership mechanics operate below any authority-boundary crossing; ADR-0155's federation test is authority-boundary crossing, not mesh shape.
- **Status:** OPEN — the two-posture split is ratified as structure, but the *content* boundary (what mesh is when no boundary is crossed) is undetermined.
- **Route:** :12:7.

### TR-3 — Registry architecture: alignment, not derivation

- **Subject:** assumption A-7 — "registry architecture is downstream of topology" is retained only as **alignment** (registry posture must align with the topology determination), not as derivation (registry design does not follow from topology alone).
- **Evidence:** RM-5 ("registry posture never grants authority"); RA-06 ("what is federated is exactly 'where', what is local is exactly 'meaning and authority'") — the registry carries meaning and authority locally, which topology does not determine.
- **Status:** OPEN as a standing discipline for :12:4.
- **Route:** :12:4.

### TR-4 — Discovery sequencing vs visibility-first posture

- **Subject:** assumption A-3 retained (discovery derives from addressing) while ADR-0156 records a **visibility model** that shapes what discovery can even see before addressing is exercised.
- **Evidence:** ADR-0133 visibility model; ADR-0156; the advertisement ∧ availability conjunction requires visibility state as an input to discovery mechanics.
- **Status:** OPEN — the :12:3 determination must place visibility explicitly in the addressing/discovery chain, or record why it is subordinate.
- **Route:** :12:3.

### TR-5 — Family-ownership evidence weakness

- **Subject:** the family-ownership inventory has **the weakest evidence trail in the estate** — an unrecorded act statement (charter Annex B-4: "flag, don't adopt silently").
- **Evidence:** registry-families pre-concern analysis lineage; auth-01 AUTH-01 finding that a historical contract-register ownership assertion exists but "verifying its authority basis remains open."
- **Status:** OPEN. Consequence: :12:4's ownership determinations (C-4, C-5) sit on the estate's thinnest evidence; the unit should attempt evidence recovery before determination, or record the gap explicitly.
- **Route:** :12:4 (+ :12:5 for cross-estate ownership).

### TR-6 — Trust is the thinnest raw material

- **Subject:** the entire PSU estate defers trust; the only mature trust records are the two ADR vocabularies (ADR-0134 fabric-trust; ADR-0157 registry-trust), which are parallel and non-interchangeable (C-10; F12-CR-8).
- **Status:** OPEN — :12:6/:12:7 must build their trust posture from two vocabularies over different objects, with no unified doctrine available or wanted.
- **Route:** :12:6 + :12:7 (joint mapping; route recorded in both).

### TR-7 — Protected concept Topology: no canonical definition, deferred authority workflow

- **Subject:** `concept:topology` has candidate owner wording only (TOP-01); no standalone canonical record; formal lexicon authority, topology stewardship, ownership act and promotion workflow **explicitly deferred** (TOP-02-C02, TOP-03-C01); all nine protected-concept semantic pairs Unresolved (topology-relationship-evidence-report).
- **Status:** OPEN — and **outside F:12's authority to resolve** (D-2 §4 quarantine; D-4 TD-1). The promotion workflow question is itself an open authority question.
- **Route:** none within F:12 — Annex D quarantine (TD-1) + flag for separate authority review (candidate OQ, D-6 §4).

### TR-8 — `concept:tension` Level-2 posture and preserved future-capability observation

- **Subject:** Level 2 (derived semantic construct) retained as working position; Level 3 not justified on present evidence; the future-capability observation (runtime identification/derivation of tension) is preserved but **no request is opened or approved**; interview closed with recorded unresolved outcomes; execution gate closed.
- **Status:** DORMANT-BY-RECORD — no F:12 action. Candidate F:13 backlog input only if a future capability request is separately commissioned.
- **Route:** F:13 backlog candidate (recommendation-grade).

### TR-9 — `concept:signal` unresolved and out of scope

- **Subject:** sig-01 interview open with ten responses pending; closure readiness not established; meaning, authority, contributing factors and recognition questions unanswered.
- **Status:** OPEN OUTSIDE F:12 — recorded to prevent absorption into :12:8's completeness determination. Signals relate to IA-06/IA-08 (C-12 adjacency) but the concept's semantic estate is not F:12 material.
- **Route:** none within F:12; separate documentation-discovery track.

### TR-10 — Positive authority-attribution gap

- **Subject:** the estate's authority doctrine is strong apophatically and weak cataphatically (D-3 §2/§7 AF-1): few positive records of *where authority lives*; auth-01 records ownership/review/approval/dispute-routing as Partially Answered or Unresolved under an active hold (AUTH-HOLD-01); delegation models exist but no applicable assignments are established.
- **Status:** OPEN. Consequence: determinations in :12:1/:12:3/:12:4/:12:5/:12:7 that require positive attribution may need layer-2 (Programme Authority) acts beyond the units' own determinations (D-3 §6/AF-7).
- **Route:** :12:5 (collaboration boundary) + :12:3 (issuance) + candidate OQ for Authority (D-6 §4).

### TR-11 — Lattice↔Chorais publication/authority boundary unknown

- **Subject:** the chorais documentation-discovery estate treats Lattice as a sibling corpus whose location "does not imply a shared deployment or implementation" (topology-evidence-report §Purpose); the chorais estate's own policy inputs are missing (G01, P0); publication readiness is staged at draft grade across the publication-review/staging estates; no authority boundary between the two estates' *published* surfaces is recorded anywhere.
- **Status:** OPEN — directly relevant to :12:5 (Collaboration Boundary Determination) and to the F12-RFC-REG-01 Lattice↔Chorais interoperability concern.
- **Route:** :12:5.

### TR-12 — O(n) read-path posture

- **Subject:** repository-state evaluation performs O(n) graph construction/traversal (AD-11-3-R6 lineage: accepted, SI-1-consistent, no optimisation required; future optimisation permitted through separately authorised derived-artifact work).
- **Status:** ACCEPTED-CARRIED — recorded so :12:8's completeness determination does not mistake the accepted posture for an unresolved gap.
- **Route:** :12:8 (posture acknowledgment) + F:13 if optimisation is ever commissioned.

### TR-13 — Digest-depth limitation carried into addressing work

- **Subject:** FL-C-1 (digest-depth limitation) binds any :12:3 addressing determination to carry the digest-depth statement obligation (charter §5.2).
- **Status:** CARRIED OBLIGATION — not new; listed so the register is the single open-item surface for :12:0's successor review.
- **Route:** :12:3.

---

## 3. Register Summary

| ID | Subject | Status | Route |
|---|---|---|---|
| TR-1 | Mesh-reduction unproven | OPEN | :12:1 + :12:7 |
| TR-2 | Intra-fabric mesh without federation | OPEN | :12:7 |
| TR-3 | Registry aligns with topology, not derived from it | OPEN (discipline) | :12:4 |
| TR-4 | Visibility-first vs addressing-derived discovery | OPEN | :12:3 |
| TR-5 | Family-ownership weakest evidence trail | OPEN | :12:4 (+ :12:5) |
| TR-6 | Trust thinnest raw material; two parallel vocabularies | OPEN | :12:6 + :12:7 |
| TR-7 | Protected concept Topology: definition and authority workflow deferred | OPEN — outside F:12 authority | Annex D quarantine; candidate OQ |
| TR-8 | `concept:tension` Level-2; future capability preserved, not requested | DORMANT-BY-RECORD | F:13 backlog candidate |
| TR-9 | `concept:signal` unresolved | OPEN OUTSIDE F:12 | none |
| TR-10 | Positive authority-attribution gap | OPEN | :12:5 + :12:3; candidate OQ |
| TR-11 | Lattice↔Chorais publication/authority boundary unknown | OPEN | :12:5 |
| TR-12 | O(n) read-path accepted posture | ACCEPTED-CARRIED | :12:8 acknowledgment |
| TR-13 | Digest-depth obligation | CARRIED OBLIGATION | :12:3 |

**Counts:** OPEN 8 · OUTSIDE-SCOPE/DORMANT 3 · CARRIED/ACCEPTED 2. No entry blocks the eight-unit shape (D-6).

---

## 4. Addendum (2026-12-01) — Interview-Corpus Deep Read

Following a full-depth re-inspection of the design-concerns interview corpus (topology session complete; tension session, closure record, TEN-R001/R002 and the level-2/3 analysis complete), three register entries gain recorded context. **No entry's status, route or substance changes.** Full context and citations: D-1 §6 (IA-1..IA-9, IB-1..IB-8).

- **TR-7 (context gain).** The topology interview records the concrete canonicalisation route the subject states is required before candidate wording may be treated as canonical — source-owner review; protected-concept review; lexicon inclusion or equivalent recorded authority act; discovery validation — with all remaining workflow details explicitly deferred (TOP-03/TOP-03-C01). The deferred workflow is now specified in outline but **unowned**, reinforcing the entry's outside-F:12-authority status and its intersection with candidate OQ-2.
- **TR-8 (context gain).** The tension closure record confirms: criteria A–D candidate necessary only; criterion E unresolved (P1 vs P2, no discriminating evidence); joint sufficiency unestablished; all four provenance-backed counterexamples Missing; no evidenced contribution mechanism; boundary distinctions (available vs achieved resolution; management vs resolution of shared applicability; absence vs non-increase) recorded as Draft; Level 3 deferred with recorded reconsideration triggers; execution gate closed with reopening only on materially new evidence. Status remains DORMANT-BY-RECORD; F:13 backlog candidacy unchanged.
- **TR-10 (second instance).** The tension closure record defers TEN-03 (review route) to a "governance workstream" **with no recorded recipient**, and TEN-02 records that no Tension-specific semantic authority has been identified. This is the second concrete instance of the positive-attribution gap (auth-01 was the first). A **candidate fourth OQ** — routing of the TEN-03 governance transfer — is flagged recommendation-grade for AUTHORITY-ECOS-F-12-0-REVIEW-01 (D-1 §6 IB-3); D-6's OQ set is unchanged pending the review act's decision.

---

## 5. Addendum (2026-12-01) — Website-Surface Inspection

At Programme Authority direction the `website` repository's Lattice surface was inspected (`website/lattice/`; website HEAD `e0da87e`, clean). One register entry gains recorded context. **No entry's status, route or substance changes.** Full inspection context: D-1 §7 (WA-1..WA-8).

- **TR-11 (context gain).** The published-surface question is no longer hypothetical: a generated Lattice documentation subsite exists at `website/lattice/generated/` (generator `docs-v1.1`, generated 2026-11-30, controlled by `website/lattice/publication-policy.json`), GitHub Pages-deployable at the `lattice/generated/` path within the existing Chorais site deployment, with an explicit separation record — *"The existing Chorais site and custom content are untouched. The deployable Lattice site is isolated under `lattice/generated/`."* The surface also implements publication-grade authority separation (owner/steward/review_owner/approval_authority as distinct nullable fields; "publication never promotes source authority"; AT-09/AT-15). TR-11 therefore now has an **implemented counterparty to review** under :12:5 rather than an abstract unknown: the boundary mechanism exists and operates, while the boundary's authority semantics remain undetermined — which is precisely the entry's open substance. Status remains OPEN; route :12:5 unchanged.
# ECOS-F-12-0-d6 — Work-Unit Impact Assessment
## Architectural Reconciliation Commission · ECOS-F:12:0

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-6 of 7

Record class: **Commission analysis record — recommendation-grade only.** The commission's success criterion is to "determine whether any charter work unit requires modification before execution begins." This deliverable answers that question. It does **not** amend the charter; AUTHORITY-ECOS-F-12-0-REVIEW-01 holds that decision, and only a subsequent Authority act can amend the ratified charter baseline (AD-12-C-1).

---

## 1. Question

Does any of :12:1 .. :12:8 require modification — splitting, merging, reordering, re-scoping, addition or deletion — before execution, given the contradiction classification (D-1), the topology-model census (D-2), the authority analysis (D-3), the terminology reconciliation (D-4) and the tension register (D-5)?

---

## 2. Answer

**No work unit requires structural modification.** The ratified eight-unit shape (AD-12-C-5) absorbs every classification outcome, tension route and new-estate finding recorded by this commission. All recommended routes in D-1..D-5 already match the ratified units. Detailed impact per unit follows.

### Renumbering confirmation

The old→new mapping applied throughout this commission (recorded once, per AD-12-C-5 consequences):

- OQ-6 → :12:7 · OQ-12 splits by trust object (registry-trust → :12:6; fabric-trust → :12:7) · OQ-8 secondary → :12:6 · OQ-13 secondary → :12:7
- C-3 → :12:7 · C-10 → :12:6 + :12:7 (joint) · C-12 → :12:8
- Sequencing spine: :12:1 → :12:2 → :12:3; :12:4/:12:5 after :12:2; :12:6 after :12:5; :12:7 after :12:1 and :12:5 (consuming :12:6's output); :12:8 closes.

All D-1..D-5 references use this shape; no residual old-numbering references were introduced.

---

## 3. Per-Unit Impact Assessment

### :12:1 — Topology Determination

- **Classification impact:** C-11 (T-3/T-2 — layer-distinct vocabularies) and C-13 (T-2) land here; both are bounded. The genuine determination content (canonical-vocabulary selection) is within the unit's existing scope.
- **New inputs:** topology interview corpus (candidate owner wording; provenance deferrals; TOP-08 boundaries), topology evidence/relationship reports, foundations conflation hazards. All are candidate-grade inputs; none is doctrine.
- **Execution notes (recommendation-grade):**
  1. First deliverable remains Annex D v2 — extended with the five-sense topology list and quarantine rule (D-4 §3 TD-1/TD-6).
  2. The quarantine is binding: :12:1 determines **authority-boundary and infrastructure topology**; it must not resolve the protected concept `concept:topology` (no lexicon authority; TR-7).
  3. The AD-12-OPEN-3 hypothesis consummation and the A-6 mesh-reduction posture (TR-1) are within the unit's existing determination ownership.
- **Modification required: none.**

### :12:2 — Sub-Lattice Determination

- **Classification impact:** C-1 (T-2 primary: three readings; T-6 residual) and C-2 (T-1 primary: the estate's other true contradiction). C-1's classification sharpens but does not enlarge the unit: disambiguate the three readings first (Annex D v2 discipline), then determine in/out. C-2 adds a *resolution path option*: locate a supersession record between source F:2.2 and F:8.5 before making the governance-status determination (T-4 conversion path, D-1 §3).
- **Modification required: none.**

### :12:3 — Addressing and Discovery Determination

- **Classification impact:** C-6 (T-3/T-6), C-7 (T-4 primary, provisional on chronology/supersession confirmation), C-8 (T-6/T-5) all land here; each refines the unit's existing determination list without adding a new one. C-7's provisional classification gives :12:3 a sequenced sub-step: attempt lifecycle resolution (locate/record the reconciliation) before determining issuance posture.
- **New inputs:** RIA analyses (already in charter estate); auth-01 identity-ownership gap (TR-10 partial).
- **Carried obligations:** TR-4 (visibility placement), TR-13 (digest-depth statement).
- **Modification required: none.**

### :12:4 — Registry Architecture Review

- **Classification impact:** C-4, C-5 (T-3 primary with T-1 residual) and C-9 (T-7 — **false contradiction; formal retirement recommended**) land here. The unit's existing scope ("individual disposition of each F12-RFC-REG-01 area; adoption posture for ADR-0151..0159; family-taxonomy ownership determination") already contains the genuine residual subjects. C-9's disposition is bookkeeping within existing scope.
- **New inputs:** TR-5 (family-ownership weakest evidence trail — evidence-recovery step recommended before determination), TR-3 (alignment-not-derivation discipline).
- **Modification required: none.**

### :12:5 — Collaboration Boundary Determination

- **Classification impact:** C-4's cross-estate component lands here (as already routed).
- **New inputs:** TR-10 (positive authority-attribution gap; auth-01 hold), TR-11 (Lattice↔Chorais publication/authority boundary unknown — chorais documentation-discovery estate, publication-review/staging estates at draft grade). TR-11 materially strengthens the case that :12:5 must address the **published-surface authority boundary**, not only the runtime collaboration boundary; this is an emphasis note, not a scope change (the unit's mandate already spans knowledge-system collaboration and Lattice↔Chorais alignment).
- **Modification required: none.**

### :12:6 — Federation Determination

- **Classification impact:** C-10 (T-2/T-5 — false contradiction) lands here as the registry-trust half of the joint mapping; F12-CR-8 guard unchanged.
- **New inputs:** TR-6 (trust thinnest raw material).
- **Modification required: none.**

### :12:7 — Mesh Determination

- **Classification impact:** C-3 (T-1 — the estate's sharpest true contradiction) lands here as the pivot, exactly as the ratified shape intends. The apophatic doctrine set (RM-5, AF-04, nested-C-3, ADR-0155) constrains the determination; the IA-01/IA-09 conflict is the adjudication object.
- **New inputs:** TR-1 (mesh-reduction unproven — determination must be independent), TR-2 (intra-fabric mesh without federation — the content boundary the unit exists to draw), TR-6 (fabric-trust half of the joint mapping).
- **Modification required: none.**

### :12:8 — Lattice 1.0 Completeness and Terminal-State Determination

- **Classification impact:** C-12 (T-4/T-6 — inter-plane evidence-chain contract) lands here as routed.
- **New inputs:** TR-12 (O(n) accepted posture — acknowledge, do not re-open), TR-8/TR-9 (dormant/out-of-scope concepts — must not be absorbed into completeness).
- **Modification required: none.**

---

## 4. Candidate Open Questions for Authority (recommendation-grade)

New OQ candidates surfaced by the commission, for AUTHORITY-ECOS-F-12-0-REVIEW-01 to accept, amend or decline. **Not added to the charter by this record.**

| Candidate | Subject | Proposed primary unit |
|---|---|---|
| OQ-cand-1 | Does positive platform-authority attribution (who/what holds authority at estate boundaries — issuance, taxonomy ownership, mesh posture) require explicit Programme Authority acts at determination time, beyond work-unit determination records? (TR-10; D-3 AF-7) | :12:5 (and cross-cutting) |
| OQ-cand-2 | Should the protected-concept lexicon authority/promotion workflow (currently deferred, TOP-03-C01; TR-7) be routed to a separate authority review outside F:12? | None (outside F:12) |
| OQ-cand-3 | Should the family-ownership evidence gap (TR-5) trigger a targeted evidence-recovery step before :12:4 begins, or be recorded as a known limitation entering determination? | :12:4 |

---

## 5. Commission Success Criteria Check

| Criterion (commission §6) | Outcome |
|---|---|
| Classify all contradictions | **Met** — C-1..C-13 all classified (D-1 §2/§3) |
| Identify false contradictions | **Met** — C-9, C-10, C-11 (partly), C-13 |
| Identify true contradictions | **Met** — C-2, C-3 (primary); C-4, C-5, C-7 (residual) |
| Identify authority conflicts | **Met** — C-3 primary; authority-layer components in C-4, C-5, C-6, C-7, C-11; apophatic/cataphatic posture mapped (D-3) |
| Identify topology-model conflicts | **Met** — one genuine model-level conflict (authority locus); seven models layer-compatible; homonym quarantine identified (D-2) |
| Recommended dispositions for C-1..C-13 | **Met** — routes recorded per entry (D-1 §3), all matching the ratified shape |
| Determine whether any work unit requires modification | **Answered — none** (this deliverable) |

Restrictions observed throughout: no topology, federation, mesh or sub-lattice determination; no architecture approval; no contradiction closed; no charter amendment. Classification and analysis only.
