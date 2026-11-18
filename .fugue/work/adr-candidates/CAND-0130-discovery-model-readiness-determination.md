# CAND-0130 Readiness Determination — Discovery Model

**Candidate under determination:** CAND-0130 — Discovery Model
(`.fugue/work/adr-candidates/CAND-0130-discovery-model.md`)

**Quality review consumed:** `.fugue/work/adr-candidates/CAND-0130-discovery-model-quality-review.md`
(49/50 PASS; DR-01 PASS; no Critical or Major findings; two Minor findings F-1 and F-2, both remediated during authoring and verified present; no outstanding remediation; Recommendation READY)

**Ratified baseline consumed:** ADR-0115, ADR-0116, ADR-0117, ADR-0118, ADR-0119, ADR-0120, ADR-0121, ADR-0122, ADR-0123, ADR-0124, ADR-0125

**Supporting inputs consumed:** ECOS-F-01 (candidate register, CAND-0130 entry), ECOS-F-02 (clustering), ECOS-F-03 (dependency graph), ECOS-F-04 (authoring backlog, Wave 7), ECOS-F-05 (understanding review)

**DECOR status:** No DECOR Assessment Present. Path A (quality-only) applies.

**Determination date:** 2026-11-11
**Determination discipline:** readiness assessment only — no re-authoring, no new discovery semantics, no deferred-question resolution, no technology selection, no quality re-review.

---

## Output 1 — Determination Summary

### Determination Category

```text
Category C — READY FOR RATIFICATION
```

### Overall Assessment

CAND-0130 is architecturally sound, boundary-clean against the full ratified baseline, quality-passed and dependency-ready. All determination questions D-01…D-12 are SATISFIED. The candidate may proceed to external disposition without conditions.

### Supporting Rationale

The candidate establishes Discovery as a ratified first-class architectural capability — Candidate Knowledge Construction — with a complete request/result model, a normative canonical pipeline, resolved multi-collection visibility semantics, bounded strategy-driven ranking and reference-based results, while consuming every ratified invariant it touches without redefining one. All ten commission outcomes are discharged one-to-one by Determinations 1–10; every received route (F8-OQ2, F8-FC2, the Governance Filter → Collection Filter → Discovery ordering obligation, multi-collection visibility semantics) is discharged; and every source open question and future concern (F9-OQ1…OQ5, F9-FC1…FC8) carries an explicit class and owner.

---

## Output 2 — Determination Findings

### D-01 Discovery Identity Sufficiency — SATISFIED

Determination 1 establishes Discovery identity, purpose, scope, ownership position and responsibilities at responsibility grade. The ratified formulation is **Discovery = Candidate Knowledge Construction** (F:9.1) — progressive construction of contextual candidate knowledge states through query, traversal, activation and context accumulation. Note: the commission shorthand "Artefact Discovery Capability" is subsumed by this formulation, which is deliberately broader than artefact location — traversal, activation, context accumulation and Understanding-input preparation are all inside the capability. Discovery is ratified as a **first-class architectural capability**, exercised through Discovery operations and producing first-class artefacts (requests, results, and — by CAND-0131 — context structures). The negation set is complete: not Search, not Understanding, not Storage, not Explanation, not Interpretation. Discovery is conclusively excluded from Knowledge (ADR-0116), Governance (ADR-0124 — it consumes constraints, never owns authority), Interpretation (ADR-0121 — perspective preferences are filters, not interpretation), Understanding (ADR-0122/ADR-0123 — it prepares inputs, never creates Engrams or Understanding Events) and Execution (no Understanding Event execution semantics). Stewardship (Discovery layer, Pathfinder), lifecycle position (between organisation and understanding) and the stewardship non-ownership table are all explicit. Suitable for downstream consumption.

### D-02 ADR Alignment — SATISFIED

The boundary preservation record (Determination 10) makes ten invariants explicit, covering every ADR the commission names and more: ADR-0118 (traversal consumes Relationships as independent artefacts; linkage service-mediated, never embedded), ADR-0119 (predicate meaning Registry-owned; discovery never interprets meaning), ADR-0121 (perspective inputs are filters and provenance, never interpretation), ADR-0122 (Engram Priority is a ranking surface; discovery never creates Engrams; Engram = What Is Understood unchanged), ADR-0123 (Understanding Input contract consumed; a discovery operation is not an Understanding Event), ADR-0124 (Governance = Authority Fabric unchanged; governance filter precedes discovery; discovery never owns governance) and ADR-0125 (Collection = Scope And Purpose unchanged; Membership ≠ Ownership and Collection ≠ Authority preserved). ADR-0116 (results are references; canonicality preserved), ADR-0117 (Fact Status consumed as ranking input, never altered) and ADR-0120 (storage neutrality) are likewise preserved. Governance authority, collection identity, visibility participation and understanding semantics are consumed, never redefined. No redefinition exists anywhere in the candidate.

### D-03 Discovery Request Readiness — SATISFIED

Determination 2 completely establishes the Discovery Request: twelve responsibility-grade responsibilities; five requester classes; scope classes mapped onto ratified artefact classes with the Understanding → Engrams collapse carrying explicit inline rationale (remediation F-2, verified present); constraints, participation rules and result expectations first-class. **F9-OQ1 is resolved** with architectural economy: Discovery Goals and Understanding Goals are distinct Registry Artefact classes; the Discovery Goal is ratified at responsibility grade; framework convergence is explicitly deferred (F9-FC1), not silently dropped. Governance and collection participation are correctly represented as constraints, not ownership transfers: the pipeline's responsibility boundaries (Determination 4) state that the Governance Filter is enforced by the Authority Fabric through the Visibility instrument — discovery cannot self-authorise — and that the Collection Filter is applied *by discovery* consuming ADR-0125 structure, not performed by collections. Request semantics are sufficient for successor consumption.

### D-04 Discovery Result Readiness — SATISFIED

Determination 3 completely establishes the Discovery Result: reference discipline (results are references; discovery never copies or mutates knowledge — ADR-0116 canonicality preserved), identity and traceability, and a five-class provenance model ratified as the F9-OQ4 resolution (Match Basis, Scope Basis, Traversal Path, Filter Trail, Ranking Selection) at responsibility grade with field-level materialisation deferred to persistence consumers. Ranking participation is captured by the Ranking Selection provenance class and the ordering-fact principle (Determination 7). Membership context is carried by Scope Basis; visibility context by Filter Trail. Four materialisation classes (Transient / Session / Persisted / Collection) give downstream consumers — subscription, persistence (CAND-0143), durability (CAND-0144) — contract surfaces without reopening semantics.

### D-05 Discovery Ordering Readiness — SATISFIED

The routed obligation is fully discharged. Determination 4 ratifies the canonical pipeline (Governance Filter → Collection Filter → Discovery Execution → Candidate Set → Understanding Input) as canonical and non-optional for every discovery operation over the Fabric — no consumer may reorder it. Ordering, constraint propagation, responsibility boundaries and failure behaviour are all established: propagation is **monotonic narrowing** (each stage may only narrow; no stage may widen, rescue or bypass), with visibility constraints propagating through traversal; failure behaviour is fail-closed at every stage (governance denial final within the request; non-visible collection scope fails closed; discovery-stage failure produces empty/partial results with provenance and never relaxes upstream filters). Responsibility boundaries are explicit per stage. Post-discovery consumer-side filtering is correctly distinguished from discovery without prohibition. Discovery ordering is architecturally stable for successor consumption.

### D-06 Collection Participation Readiness — SATISFIED

**F8-OQ2 is resolved.** Determination 5 discharges the route as consumption of ADR-0125 structure within the canonical pipeline. Five participation forms are ratified: Collection Scoping, Collection Filtering (applied by discovery, not by collections), Membership Participation (reference-based; contributes Scope Basis provenance; never transfers ownership), Hierarchy Participation (organisational containment per F:8.10, within governance bounds; hierarchy is a containment reference, never a relationship) and Collection Acceleration (optimisation only — never alters visibility, authority or results' epistemic standing). Collection discovery as artefact discovery is routed through the Registry surface per F8-D9. The preservation rule holds throughout: **collections participate; they do not own discovery behaviour**; direct-fabric capability is preserved (visibility, not collection existence, defines reachability). The F8-FC5 governance-aware boundary correctly consumes ADR-0125 Determination 5 (configuration variation permitted, authority variation prohibited). Collection behaviour remains fully aligned with ADR-0125.

### D-07 Visibility Consumption Readiness — SATISFIED

Determination 6 correctly positions Discovery as an **enforcement consumer** of visibility: the ADR-0124 Visibility instrument defines who may see what; the Governance Filter evaluates the requester's visibility context before any discovery execution; discovery never defines, redefines, grants or widens visibility policy or authority. Multi-collection visibility semantics — the concern routed from ADR-0125 — are resolved with a durable, quotable rule: **scope intersects, visibility unions, denial fails closed.** Membership scope is a conjunction of stated constraints; an artefact held by several collections is discoverable through any single legitimately satisfying visibility context (alternative routes, not cumulative requirements); non-visible holdings neither deny legitimate paths nor leak through them; denial wins at the governance layer and is final. Conflict handling is closed by monotonic narrowing. The ownership split is clean and non-overlapping: **Visibility Authority → ADR-0124 / CAND-0139 (policy mechanics); Discovery Consumption → CAND-0130 (enforcement semantics)**. The traversal constraint (no transit through visibility boundaries, F:8.6) completes the boundary.

### D-08 Recommendation, Ranking and Suggestion Boundaries — SATISFIED

**F8-FC2 is resolved at boundary grade.** Determination 7 establishes ranking as strategy-driven (F:9.3) with nine ratified read-only input surfaces (Confidence, Recency, Authority, Relationship Strength, Collection Affinity, Engram Priority, Novelty, Popularity, Hybrid — each owned by its originating layer). Recommendation is bounded as a Discovery Goal type (`Recommend`) producing suggestion results that remain candidate reference sets with full provenance. The may/must-not lists are equally developed — the prohibition list (never mutate artefacts or inputs, never alter acceptance/Fact Status/authority/visibility, never treat popularity or novelty as acceptance or trust, never promote or influence review, never interpret, never create Engrams, never acquire authority through ranking position) is as strong as the permission list. The closing principle — *ranking position is an ordering fact about a result, not a property of the ranked artefacts* — closes every leakage path into governance, interpretation and understanding semantics. Strategy composition mechanics are explicitly routed to CAND-0132 (F9-OQ2); advanced engine architectures are deferred (F9-FC2 remainder) with the boundary fixed and the engines not.

### D-09 Discovery Structure Readiness — SATISFIED

Determination 8 provides complete responsibility-grade structures for Discovery Request, Discovery Result and Discovery Context, each enumerating the nine ratified responsibilities (Identity, Purpose, Scope, Constraints, Collection Context, Visibility Context, Governance Context, Lineage, Metadata) — remediation F-1 verified present as explicit vertical enumerations. Context structures are correctly deferred to CAND-0131 with the deferral and the provider-side Understanding Input obligation both recorded. ADR-0120 neutrality holds: structures are responsibility representations, explicitly not storage or implementation technology.

### D-10 Open Question Disposition — SATISFIED

Determination 10 accounts for every question with an explicit class and owner:

```text
F9-OQ1   Resolved            Determination 2 (distinct goal classes;
                             Discovery Goal ratified; convergence deferred F9-FC1)
F9-OQ2   Routed              CAND-0132 (ranking strategy composition)
F9-OQ3   Routed              CAND-0131 (activation weighting)
F9-OQ4   Resolved            Determination 3 (five provenance classes)
F9-OQ5   Routed              CAND-0131 (snapshot visibility, consuming
                             ADR-0124 + CAND-0139 mechanics)
F9-FC1   Deferred            goal-framework convergence; reopen condition
                             recorded; no successor may assume convergence
F9-FC2   Partially resolved  boundary fixed (Det. 7); engines deferred
                             (remainder to CAND-0132 and future demand)
F9-FC3   Deferred            cross-lattice discovery → Wave 9 exchange
                             foundations; single-lattice assumption fenced (R-4, F-5)
F9-FC4   Deferred            distributed execution → Wave 8
F9-FC5   Deferred unowned    discovery analytics — stays unowned until a
                             consuming ADR explicitly claims it (F8-FC6 precedent)
F9-FC6   Deferred            provider architecture → operations wave;
                             storage neutrality preserved
F9-FC7   Deferred            personas/scenas interaction — future exploration
F9-FC8   Deferred            persistent cognitive workspaces — future exploration
```

Inherited routes are all discharged: **F8-OQ2 resolved** (Determination 5), **F8-FC2 partially resolved** (Determination 7), **multi-collection visibility resolved** (Determination 6), **Governance Filter → Collection Filter → Discovery ordering resolved** (Determination 4). No Silent Resolution, No Unowned Question and No Boundary Leakage remain true — the ten-invariant boundary preservation record makes every consumed invariant explicit.

### D-11 Dependency Readiness — SATISFIED

Determination 9 provides complete successor contracts. Assessment per consumer:

```text
CAND-0132   SATISFIED — authors ranking strategy structures and
            composition (F9-OQ2) against the nine input surfaces
            ratified in Determination 7, read-only; ranking strategies
            referenced per request. The subscription consumption
            contract is ratified: interest registration expresses
            through discovery semantics; the full visibility pipeline
            applies; subscribers gain no authority and observe only
            visibility-constrained events. No discovery semantics need
            reopening.

CAND-0137   SATISFIED — may originate Discovery Requests through the
            ratified pipeline; discovery results are candidate
            knowledge states and never contradiction findings,
            re-evaluation verdicts or governance acts; contradiction
            semantics remain owned by CAND-0137.

CAND-0139   SATISFIED — clean mechanics/semantics division: CAND-0139
            authors visibility policy mechanics for the ADR-0124
            instrument; the scope-intersects / visibility-unions /
            denial-fails-closed semantics ratified here are
            enforcement semantics CAND-0139 consumes without
            redefining either side.

CAND-0143   SATISFIED — materialised discovery artefacts persist under
            ADR-0120 neutrality; the provenance classes and result
            structures are the persistence contract surface.

CAND-0144   SATISFIED — operational delivery and retention behind
            governance-gated physical pruning (F:9.13); the
            preserve-history / prune-activation / retain-lineage /
            avoid-deletion posture is recorded.

CAND-0131   SATISFIED — authors sessions, activation states, chains,
            trees, snapshots, windows and pruning against the ratified
            request/result/context responsibilities; receives F9-OQ3
            and F9-OQ5.
```

**CAND-0132 title divergence — recorded and non-impacting.** ECOS-F-01 titles CAND-0132 as the Discovery Ranking Strategy Model; the authoring commission additionally directs a subscription consumption contract against CAND-0132; the present readiness commission labels CAND-0132 "Subscription Model". The candidate records both contracts (Determination 9, Follow-On F-2) and the quality review records the divergence (Observation O-1). The two contracts are architecturally independent — ranking strategy authorship and subscription consumption touch disjoint semantics — so the divergence raises no dependency blocker. It is a **register-labelling matter requiring authority reconciliation** (numbering/title, or a separate subscription candidate) at or before the CAND-0132 authoring commission issues. Readiness is unaffected.

### D-12 Architectural Completeness — SATISFIED

A future architect can answer all eight questions from this ADR and the ratified baseline alone:

```text
What Is Discovery?                       Determination 1 — capability
                                         identity, negation set, stewardship
How Does A Discovery Request Work?       Determinations 2 and 8 — twelve
                                         responsibilities, requester classes,
                                         goal types, scope classes
How Are Results Produced?                Determinations 3 and 4 — pipeline
                                         execution, reference discipline,
                                         provenance classes, materialisation
How Do Governance Constraints Apply?     Determinations 4 and 6 — governance
                                         filter first, fail-closed, monotonic
                                         narrowing, self-authorisation impossible
How Do Collections Participate?          Determination 5 — five participation
                                         forms; participate, never own
How Does Visibility Affect Discovery?    Determination 6 — scope intersects,
                                         visibility unions, denial fails closed
How Do Recommendation And Ranking Behave Determination 7 — strategy-driven,
                                         input surfaces, may/must-not boundaries
How Does Discovery Differ From           Determination 1 — Discovery finds,
Understanding?                           Understanding interprets; discovery
                                         prepares inputs, never Understanding
```

DR-01 PASS remains valid under readiness review: the quality review's reconstruction argument (capability identity from F:9.1 and the negation set; pipeline from the routed obligation and F:9 §3/§22; visibility semantics from F:8.6 + F:9.6 + the ADR-0124 instrument; ranking boundaries from F:9.3 and ratified invariants; goal classes from F9-OQ1 and the ADR-0119/0123 registry-artefact pattern) requires no oral knowledge and no missing analysis.

---

## Output 2 — Findings Review

```text
Critical   none
Major      none
Minor      F-1 (structure-block column-wrap ambiguity) — Remediated
           During Authoring, verified present; not readiness-impacting
           F-2 (Understanding → Engrams scope-mapping rationale) —
           Remediated During Authoring, verified present;
           not readiness-impacting
```

**Observations:**

```text
O-1   CAND-0132 title divergence — recorded in the candidate
      (Determination 9, Follow-On F-2) and the quality review.
      Register-level matter for authority reconciliation; no semantic
      conflict; not readiness-impacting (see D-11).
O-2   Single-lattice assumption — correctly fenced (R-4, F-5,
      F9-FC3). Cross-lattice semantics belong to the Wave 8/9
      distributed-fabric and exchange ADRs; the deferral is the
      correct disposition, not a gap.
```

No finding remains readiness-impacting.

---

## Output 3 — Dependency Assessment

CAND-0130 may now serve as the authoritative Discovery Model record. The canonical pipeline, request/result models, provenance classes, collection participation forms, visibility enforcement semantics, ranking input surfaces and goal-class resolution are all ratified at responsibility grade with explicit successor contracts — and every successor dependency (CAND-0131, CAND-0132, CAND-0137, CAND-0139, CAND-0143, CAND-0144) can author against the candidate without reopening Discovery semantics. The only registered matter, the CAND-0132 title divergence, is labelling-level and non-blocking.

---

## Output 4 — Disposition Recommendation

```text
Recommend Ratification
```

Justification: architecture sound (ten invariants preserved, boundaries clean); quality passed (49/50 PASS, DR-01 PASS, no Critical or Major findings, both Minor findings remediated and verified); readiness passed (D-01…D-12 all SATISFIED); dependencies satisfied; no blocking findings exist. The candidate is suitable for immediate external disposition.

---

## Output 5 — Promotion Readiness

**Suitable for promotion as ADR-0126 — Discovery Model**, subject to external authority and the established corpus-numbering policy.

```text
ADR-0125   already assigned  (docs/adr/ADR-0125-collection-model.md — verified)
ADR-0126   next free identifier  (docs/adr/ contains no ADR-0126 — verified)
```

**Promotion-time editorial applications required** (editorial only — no semantic change):

```text
1.  Create docs/adr/ADR-0126-discovery-model.md from the candidate
    under the established promotion pattern:
    Ratified Corpus Header (title block: Status, Date, Category,
    Depends On ADR-0115…ADR-0125, Blocks, Source Candidate,
    Ratification, Numbering)
2.  Evidence Basis Section — by-reference list of consumed
    commissions, sources and ratified ADRs, closing with the
    established evidence-basis sentence
3.  Numbering Note — record the candidate-number → corpus-number
    offset per the accepted offset policy, consistent with the
    ADR-0124 and ADR-0125 promotion notes
4.  Ratified Status Section — Ratified status plus the established
    boundary paragraphs
5.  Update the candidate to Status: Dispositioned with the
    disposition recording (authority act, date, promotion target)
6.  Update docs/adr/README.md — index entry for ADR-0126 and the
    numbering-note extension
```

The remediated Minor findings and both observations carry forward as authoring history; no re-authoring is required at promotion.

---

## Output 6 — Successor Guidance

### For CAND-0132 (Subscription Model, per commission label)

```text
Discovery Request Consumption
    Interest registration expresses through ratified discovery
    semantics — Subscribe goal type, scope classes, visibility
    context — never through parallel subscription-side semantics.
    Subscription interest remains subject to the full pipeline:
    Governance Filter → Collection Filter → Discovery.

Discovery Result Consumption
    Subscription events observe discovery results as candidate
    reference sets with the five provenance classes intact. Results
    are never mutated into notification payloads that lose
    provenance; consumers materialise from references.

Collection Participation Rules
    Scoped subscription interest consumes Collection Scoping and
    hierarchy participation per Determination 5; collections
    accelerate, never own, the delivery path.

Visibility Consumption Rules
    Subscribers gain no authority and observe only
    visibility-constrained events (ADR-0125 Determination 9).
    Subscription delivery may never widen visibility; denial fails
    closed at delivery exactly as at discovery.

Governance Filter Consumption
    The governance filter precedes every evaluation, including
    scheduled/recurring subscription evaluations; no evaluation path
    bypasses the pipeline.

Recommendation Boundaries
    The Determination 7 must-not list is ratified doctrine: ranking
    strategy authorship (F9-OQ2) extends the mechanics, never the
    boundary. Popularity and novelty remain discovery-observed
    signals, never acceptance or trust.

Authority Preservation Constraints
    No acceptance mutation, no Fact Status change, no governance
    authority through ranking position, no redefinition of visibility
    ownership (ADR-0124 / CAND-0139) or collection semantics
    (ADR-0125).
```

**Authority reconciliation required before commissioning:** register title (Discovery Ranking Strategy Model), the authoring commission's subscription contract and the readiness commission's "Subscription Model" label must be reconciled — by numbering/title correction or a separate subscription candidate — before the CAND-0132 authoring commission issues.

### For CAND-0139 (Visibility Model)

```text
    CAND-0139 authors visibility policy mechanics for the ADR-0124
    Visibility instrument. The enforcement semantics ratified in
    CAND-0130 Determination 6 — scope intersects, visibility unions,
    denial fails closed — are the fixed consumption contract:
    CAND-0139's policy mechanics must compose with them and may
    neither redefine them nor grant discovery definitional authority.
    Snapshot visibility rules for CAND-0131 (F9-OQ5) route through
    CAND-0131 consuming ADR-0124 and CAND-0139 mechanics — CAND-0139
    owns mechanics, not the snapshot concern itself.
```

### Future Discovery-Layer ADRs

```text
Permitted Extensions
    Context structures (CAND-0131); ranking strategy structures and
    composition (CAND-0132); provider architectures per F9-FC6 at
    the operations wave; analytics only if a future ADR explicitly
    claims F9-FC5.

Required Consumption Rules
    The canonical pipeline is non-reorderable; every discovery
    operation conforms. Requests, results and context structures
    author against the ratified responsibilities. Provenance classes
    are mandatory on all results. Scope classes map onto ratified
    artefact classes only.

Boundary Preservation Constraints
    The ten-invariant record (ADR-0116…ADR-0125) is ratified
    doctrine. Discovery never owns knowledge, relationships, meaning,
    storage, interpretation, engrams, understanding, governance or
    collections. Discovery = Candidate Knowledge Construction; it is
    never an artefact class, authority or execution construct.

Amendment Requirements
    Reordering the pipeline, changing scope-intersects /
    visibility-unions semantics, altering the scope-class mapping,
    provenance classes or goal classes are foundation amendments
    requiring corpus-level authority — not successor-authorable
    variations.

Deferred Question Handling
    F9-FC1 (goal convergence), F9-FC3 (cross-lattice), F9-FC4
    (distributed execution), F9-FC6 (provider architecture),
    F9-FC7 (personas), F9-FC8 (workspaces) remain deferred with
    recorded conditions; no successor may assume goal convergence;
    cross-lattice discovery may be authored only in the Wave 9
    exchange foundations; F9-FC5 remains unowned until explicitly
    claimed.
```

---

## Determination Record

```text
CAND-0130 Readiness Determination
Category:      C — Ready For Ratification
Findings:      D-01…D-12 all SATISFIED
Quality:       49/50 PASS, DR-01 PASS, no outstanding remediation
Recommendation: Recommend Ratification
Promotion target: ADR-0126 Discovery Model
Date:          2026-11-11
Discipline:    readiness assessment only — authoring, quality review
               and authority disposition remain external
```
