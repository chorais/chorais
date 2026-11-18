# CAND-0132 Readiness Determination — Discovery Ranking Strategy Model

**Candidate:** CAND-0132 — Discovery Ranking Strategy Model
(`.fugue/work/adr-candidates/CAND-0132-discovery-ranking-strategy-model.md`)
**Determination date:** 2026-11-11
**Determining role:** ADR Readiness Determination (ECOS-F method)
**Path used:** Path A — quality only. **No DECOR Assessment Present.**

## Inputs Consumed

```text
Candidate             .fugue/work/adr-candidates/
                      CAND-0132-discovery-ranking-strategy-model.md
                      (read in full; 10 determinations, 11-section
                      canonical structure, provenance block carrying
                      the ADR-0127 authority reconciliation)

Quality Review        .fugue/work/adr-candidates/
                      CAND-0132-discovery-ranking-strategy-model-
                      quality-review.md
                      (49/50 PASS; DR-01 PASS; no Critical findings;
                      no Major findings; one Minor finding F-1,
                      remediated during authoring before review close;
                      no outstanding remediation; Observations O-1…O-3
                      recorded; recommendation READY)

Ratified baseline     docs/adr/ADR-0115 … ADR-0127 (consumed by
                      reference; boundary claims spot-verified against
                      ADR-0126 Determinations 2, 3, 7, 9, 10 and
                      ADR-0127 Determinations 5, 6, 9 during authoring
                      and review)

Supporting inputs     ECOS-F-01 (CAND-0132 entry incl. the 2026-11-11
                      authority reconciliation), ECOS-F-02, ECOS-F-03,
                      ECOS-F-04, ECOS-F-05
```

## Output 1 — Determination Summary

### Determination Category

**Category C — Ready For Ratification.**

### Overall Assessment

CAND-0132 establishes the authoritative Discovery Ranking Strategy
Model at architectural grade. The reconciled dual mandate is
discharged coherently: ranking strategy structures (F9-OQ2 resolved,
F9-FC2 completed) and the subscription delivery and notification
contracts are authored as architecturally independent co-equal
outcomes, exactly as the ADR-0127 authority disposition directed.
Every determination question D-01…D-12 is satisfied; no blocking
findings exist.

### Supporting Rationale

Quality review returned 49/50 PASS with DR-01 PASS, no Critical or
Major findings, and one Minor finding remediated during authoring
before review close. The candidate consumes all thirteen ratified
ADRs and redefines none; the six negations of Ranking, the
closed-candidate-set discipline and the three composition modes are
derived from ratified doctrine rather than asserted. The subscription
model expresses interest strictly through discovery semantics and the
notification contract is delivery-time, fail-closed and lineage-
complete. All inherited open questions and future concerns carry
explicit dispositions consistent with the ADR-0126/0127 records. No
dependency blocker exists: the four named successors hold explicit
consumption contracts.

## Determination Findings

### D-01 Ranking Identity Sufficiency — SATISFIED

`Ranking = Ordering Discipline Over Candidate Sets` is established at
architectural grade: `Ranking Strategy = Referenced Ordering
Configuration`, registry-stewarded, referenced per request, no
hard-coding. The pipeline position is precise — after candidate
construction under the governance and collection filters, before the
Understanding Input handoff; ranking orders, never filters, never
narrows. The six negations (not Discovery, Governance, Understanding,
Context Weighting, Acceptance, Artefact Property) are each anchored
to their owning ADR. Strategy *definitions* carry registry
stewardship (ADR-0119/0123 pattern); strategy *use* is requester
configuration within governance-bounded admissibility. Ownership,
scope and responsibilities are unambiguous.

### D-02 ADR Alignment — SATISFIED

The candidate consumes ADR-0115 through ADR-0127 and redefines none.
Verified consistency: knowledge canonicality (references only,
ADR-0116); Fact Status discipline (confidence read-only, ADR-0117);
relationship independence (Synaptic strength as read-only surface,
ADR-0118); registry ownership (strategy and goal definitions follow
the registry pattern, ADR-0119); interpretation and understanding
boundaries (ranking never interprets, never becomes an Understanding
Event, ADR-0121/0123); governance authority (admissibility consumed,
never acquired, ADR-0124); collection identity (affinity is
organisational metadata; a subscription is never a membership,
ADR-0125); discovery identity (ranking orders outputs, never performs
discovery, ADR-0126); discovery-context identity (weighting boundary
preserved, ADR-0127).

### D-03 Ranking Inputs Readiness — SATISFIED

Determination 2 correctly defines input consumption at the
input-consumption layer: the nine ADR-0126 surfaces (Confidence,
Recency, Authority, Relationship Strength, Collection Affinity,
Engram Priority, Novelty, Popularity, Hybrid) consumed read-only with
owners named. The classification is sound — no universally mandatory
inputs, mandatory provenance discipline instead, and an explicit
prohibited-input list (visibility-as-score, acceptance signals,
downstream understanding outputs, context weighting parameters,
artefact content). **No tenth input surface** is created: context-
derived signals participate only through the existing provenance and
result-metadata disciplines, with the ADR-0126 amendment path
recorded (F-4). Hybrid is correctly treated as a composition class,
not a readable surface (see O-2).

### D-04 Ranking Composition Readiness — SATISFIED

F9-OQ2 is fully resolved. Determination 3 ratifies Weighted, Hybrid
and Composed modes at responsibility grade with composition rules
R-1…R-5: declared composition model, mandatory tie-breaking, declared
precedence, no silent aggregation, provenance-complete composition,
reference-only strategy composition. Conflict handling is by declared
precedence within strategy definitions; override boundaries are
explicit for requester (declared overridable parameters only),
governance (admissibility, never weights) and strategy (no mutation,
no candidate-set expansion, no pipeline reorder). Composition is
architecturally complete and implementation-neutral.

### D-05 Recommendation and Suggestion Readiness — SATISFIED

F9-FC2 is completed. Determination 4 fixes recommendation as
discovery behaviour under the `Recommend` goal producing suggestion
results with full provenance; popularity and novelty are discovery-
observed behavioural signals; relevance is an ordering signal. The
boundary is enforced both ways — what ranking may influence
(ordering, suggestion composition, subscription evaluation) and what
it must never influence (acceptance, promotion, challenge,
delegation, Fact Status, Engram Acceptance State, visibility,
collection governance, interpretation, candidate-set population).
`Ranking Position = Ordering Fact, Not Artefact Property` is preserved
verbatim. Recommendation semantics hold no independence violations:
acceptance and authority remain ADR-0124's, trust remains
understanding- and governance-owned.

### D-06 Context Consumption Readiness — SATISFIED

Determination 5 consumes ADR-0127 correctly and read-only: the
Activation State Ranking Strategy field as configuration (not input
weight); chain-derived signals only as recorded provenance; snapshots
as configuration sources whose binding inherits the four Visibility
Classes and fail-closed resumption; window state as recorded lineage
with no retroactive ranking alteration; lineage as the audit surface,
never mutated. `Context Weighting ≠ Ranking Weighting` is preserved
and enforced at three determination points (D-2 prohibited inputs,
D-3 rules, D-5 restatement) with the two weightings distinguished by
owner, pipeline position, parameter home and provenance surface.

### D-07 Subscription and Notification Readiness — SATISFIED

Determination 6 ratifies `Subscription = Registered Discovery
Interest` with registration (subscriber identity, Discovery Request
template, optional context binding, delivery expectations), scope
mapping onto ratified request semantics, the four-state lifecycle
(Registered/Active/Suspended/Retired) with lineage-recorded
transitions, and **subscription stewardship explicitly ratified** —
the F-1 remediation is sufficient and complete: subscriber-owned,
transitions as subscriber or requester-class delegate acts under
ADR-0124 identity-based attribution, oversight bounded by
requester-class governance, registry stewardship reserved for
strategies and goals. Determination 7 ratifies Notification
Participation without technology: the subscription-matched discovery
event as the sole trigger class, references-only delivery scope,
delivery-time visibility evaluation (V-1…V-4), fail-closed content-
free denial records, lineage to subscription/result/provenance/
visibility chain, and audit records that are discovery-layer records
participating in subscriber visibility.

### D-08 Structure Readiness — SATISFIED

Determination 8 provides four responsibility-grade structures —
Ranking Strategy (with Registry Governance and Stewardship),
Ranking Context (with Effective Composition and Provenance Record),
Subscription (with Template, State, Stewardship, Delivery
Expectations), Notification Contract (with Trigger Event, Visibility
Evaluation, Lineage). The identity, scope, inputs, constraints,
lineage and metadata responsibilities are represented across all
four, with the eight ratified representation responsibilities mapped
explicitly. Storage-neutral throughout; stewardship is explicit where
required (post-F-1 asymmetry resolved).

### D-09 Successor Contract Readiness — SATISFIED

Determination 9 establishes contracts for all four successors:
CAND-0137 (re-evaluation events are never popularity/novelty events;
verdicts never ranking inputs; subscription observation through
ratified semantics only); CAND-0139 (authors the policy mechanics the
V-1…V-4 delivery-time evaluation consumes; subscription and
notification never define visibility rules); CAND-0143 (Determination
8 structures as the persistence contract surface; notification state
is lineage-derived — O-1 correctly flagged for its attention);
CAND-0144 (delivery mechanics behind the contract; fail-closed
visibility discipline bounds every operational posture). Visibility
consumption, persistence consumption, operational durability and
re-evaluation boundaries are all covered.

### D-10 Open Question Disposition — SATISFIED

The Determination 10 table dispositions every item: F9-OQ2 Resolved
(Determination 3); F9-FC2 Resolved (Determination 4, with algorithm
internals correctly excluded as implementation); F9-OQ1/OQ3/OQ4/OQ5
Resolved-inherited with owner determinations cited; F9-FC1/FC3/FC4/
FC6/FC7/FC8 Deferred with venues or conditions unchanged; **F9-FC5
correctly Deferred without an owner**, with the honest note that
ranking contexts and notification audit records are telemetry-
adjacent surfaces but no analytics semantics are ratified. No silent
resolution; no boundary leakage; no unowned question created. The
table reconciles item-for-item with the ADR-0126 Determination 10
record.

### D-11 Dependency Readiness — SATISFIED

CAND-0137, CAND-0139, CAND-0143 and CAND-0144 may each author against
CAND-0132 without reopening ranking, recommendation, subscription or
notification semantics: each holds a named contract surface
(Determination 9) and each obligation it would otherwise improvise
(visibility policy mechanics, persistence structure, delivery
guarantees, re-evaluation boundaries) is already ratified or
explicitly theirs. No programme-level blockers remain: the CAND-0132
title divergence is settled by the ADR-0127 authority disposition and
recorded in ECOS-F-01; Wave 7's remaining obligations are discharged
by this candidate.

### D-12 Architectural Completeness — SATISFIED

A future architect can answer all nine commission questions from this
ADR and the ratified baseline alone: what ranking is (D-1); how
results are ordered (D-1/D-3); how strategies compose (D-4); how
recommendations are produced (D-5); how ranking consumes context
(D-6); what a subscription is (D-7); how notifications behave and
what visibility rules govern delivery (D-7); how ranking differs from
discovery and context (six negations plus the weighting boundary).
DR-01 PASS remains valid under readiness review: the reasoning chain
is self-sufficient, and the one external input (the authority
reconciliation) is recorded in the candidate's own Status block and
provenance.

## Output 2 — Findings Review

```text
Critical      none
Major         none
Minor         one — F-1 (subscription stewardship ownership
              undefined), remediated during authoring before review
              close; verified sufficient and complete under D-07.
              Not readiness-impacting.
Observations  O-1 (notification state lineage-derived — persistence
              guidance for CAND-0143), O-2 (Hybrid is a composition
              class, not a readable surface), O-3 (subscription
              volume governance deferred to CAND-0144). All three
              are correctly bounded observations; none is
              readiness-impacting. Authority-relevant implications
              recorded under Output 6.
```

## Output 3 — Dependency Assessment

**CAND-0132 may now serve as the authoritative Discovery Ranking
Strategy Model record.** Rationale: the model is architecturally
complete at responsibility grade (identity, inputs, composition,
recommendation boundaries, context consumption, subscription,
notification, structures, contracts, dispositions); it redefines no
ratified construct; its four successors hold explicit contracts; and
the reconciled dual mandate is discharged with the two contracts
demonstrably independent. The subscription and notification semantics
are authored from the ratified corpus contracts rather than improvised
— a provenance-clean closure of the gap left by the raw source.

## Output 4 — Disposition Recommendation

**Recommend Ratification.** Justification: quality PASS at 49/50 with
DR-01 PASS and no outstanding remediation; all determination
questions satisfied; boundaries clean across all thirteen ratified
ADRs; dependencies satisfied with named contract surfaces; no
blocking findings exist. No conditions are required.

## Output 5 — Promotion Readiness

**Suitable for promotion as ADR-0128 — Discovery Ranking Strategy
Model**, subject to external authority and the established
corpus-numbering policy.

```text
ADR-0127   already assigned  (docs/adr/ADR-0127-discovery-context-model.md — verified)
ADR-0128   next free identifier  (docs/adr/ contains no ADR-0128 — verified)
```

The candidate records its reserved corpus target ADR-0128 in its
Status section; no numbering conflict exists. The offset chain
extends: …CAND-0130 as ADR-0126, CAND-0131 as ADR-0127, CAND-0132 as
ADR-0128.

**Promotion-time editorial applications required** (editorial only —
no semantic change):

```text
1.  Create docs/adr/ADR-0128-discovery-ranking-strategy-model.md
    from the candidate under the established promotion pattern:
    Ratified Corpus Header (title block: Status, Date, Category
    "Knowledge Fabric Architecture — Discovery and Retrieval Model",
    Depends On ADR-0115…ADR-0127, Blocks — authorises CAND-0137,
    CAND-0139, CAND-0143, CAND-0144 and future discovery-layer ADRs,
    Source Candidate, Ratification, Numbering)
2.  Evidence Basis Section — by-reference list of consumed
    commissions, sources and ratified ADRs (including the quality
    review, this readiness determination, ADR-0115…ADR-0127 with
    per-ADR annotations, ECOS-F-01…05 including the authority
    reconciliation, and discovery-model.md F:9 with §7–9, §17–21,
    F:9.3, F:9.5–9.7, F:9.10 and the F9-OQ2/F9-FC2 annotations),
    closing with the established evidence-basis sentence
3.  Numbering Note — record the candidate-number → corpus-number
    offset per the accepted offset policy, extending the chain
    (…CAND-0128 as ADR-0125, CAND-0130 as ADR-0126, CAND-0131 as
    ADR-0127, CAND-0132 as ADR-0128), consistent with the ADR-0124
    through ADR-0127 promotion notes
4.  Ratified Status Section — Ratified status plus the established
    boundary paragraphs (successors must not redefine Ranking =
    Ordering Discipline Over Candidate Sets, the six negations, the
    pipeline position, the nine read-only input surfaces or the
    no-tenth-surface rule, the three composition modes with
    mandatory tie-breaking, the recommendation boundary, the
    weighting boundary, the subscription model, or the delivery-time
    fail-closed visibility discipline without an explicit amendment)
5.  Update the candidate to Status: Dispositioned with the
    disposition recording (authority act, date, promotion target)
6.  Update docs/adr/README.md — index entry for ADR-0128 and the
    numbering-note extension
```

The three observations carry forward as authoring history; no
re-authoring is required at promotion.

## Output 6 — Successor Guidance

### For CAND-0139 (Visibility Model)

```text
Policy-mechanics mandate   author the visibility policy mechanics
                           that the delivery-time evaluation
                           (Determination 7 V-1…V-4) consumes:
                           sharing authorisation, approval tiers,
                           audit tiers, subscription-relevant
                           policy surfaces. Do not redefine the
                           evaluation semantics, the four snapshot
                           Visibility Classes (ADR-0127), or the
                           fail-closed discipline — they are
                           enforcement-side and ratified.
Subscription audit tiers   the Determination 7 audit expectations
                           (delivery attempts, denials, failures
                           participating in subscriber visibility)
                           are the consumption surface for
                           CAND-0139's audit-tier policy mechanics.
Mesh class                 remains reserved (F9-FC3); any Mesh
                           activation flows through CAND-0139 and
                           the exchange foundations, never through
                           subscription or notification semantics.
Authority preservation     subscription and notification never
                           define visibility rules; CAND-0139 never
                           defines ranking, subscription or
                           notification semantics.
```

### For CAND-0143 (Persistence and Recovery)

```text
Persistence surface        the four Determination 8 structures are
                           the persistence contract; persist them
                           under ADR-0120 neutrality without
                           redefining them.
Notification state         note O-1: notification state is
                           lineage-derived (trigger → result →
                           provenance → visibility chain), not
                           enumerated lifecycle states; recovery
                           must reconstruct state from lineage.
Ranking contexts           provenance-complete by construction;
                           recoverable with their results;
                           Ranking Selection provenance is the
                           audit-of-record.
Subscription lineage       lifecycle transitions are lineage
                           records; retirement is permanent
                           (renewal is a new subscription) —
                           preservation obligations follow the
                           fabric's history-preservation posture.
```

### For CAND-0144 (Operational Durability)

```text
Delivery mechanics         channels, transports, guarantees,
                           batching, fan-out, retry are yours;
                           the Determination 7 contract bounds all
                           of them.
Fail-closed obligation     V-1…V-4 are architectural: no
                           operational posture may deliver what
                           visibility denies, and no drop may occur
                           without the content-free denial record
                           (O-3: subscription volume governance —
                           rate, quota and load controls are your
                           obligation; the lifecycle states and
                           admissibility bounds are the
                           architectural side of that boundary).
Visibility evaluation cost R-5: delivery-time evaluation is
                           mandatory and may be optimised
                           operationally, never weakened or
                           cached past the delivery event.
Authority preservation     operational durability acquires no
                           governance authority; delivery records
                           are discovery-layer records.
```

### Future Ranking-Layer Guidance

```text
Permitted extensions       new strategy definitions within the
                           ratified composition modes; new
                           overridable parameter surfaces; new
                           admissibility configurations; new
                           subscription template profiles — all by
                           registry-stewarded definition, never by
                           semantic redefinition.

Required consumption       successors consume the nine input
rules                      surfaces read-only; composition only
                           through the three declared modes with
                           mandatory tie-breaking; context signals
                           only through provenance and result
                           metadata; visibility only through
                           delivery-time evaluation.

Boundary preservation      successors must not redefine Ranking =
                           Ordering Discipline Over Candidate
                           Sets; the six negations; the pipeline
                           position; Ranking Position = Ordering
                           Fact; the recommendation boundary
                           (ADR-0126 + Determination 4); the
                           weighting boundary (ADR-0127);
                           Subscription = Registered Discovery
                           Interest; the fail-closed delivery
                           discipline — without explicit
                           amendment to ADR-0126, ADR-0127 or this
                           record.

Amendment requirements     a tenth input surface requires an
                           explicit ADR-0126 amendment (F-4);
                           lifecycle-state changes to the
                           subscription model; any delivery-time
                           evaluation relaxation; any new trigger
                           class beyond the subscription-matched
                           discovery event — all require amendment
                           records, never silent extension.

Deferred question          F9-FC1/FC3/FC4/FC6/FC7/FC8 remain
handling                   deferred with their recorded venues;
                           F9-FC5 remains unowned until a
                           consuming ADR explicitly claims it —
                           no successor may assume resolution.
```

### Authority-Relevant Implications of O-1, O-2 and O-3

```text
O-1  Notification lifecycle observations — persistence-shaping
     guidance for CAND-0143, recorded in the readiness evidence.
     No authority action required; the lineage-derived design is
     ratified and internally consistent.

O-2  Hybrid surface interpretation — the ninth surface is a
     composition class, not a readable input; resolved within
     Determination 3. Recorded so successor reviewers do not
     misread the nine-surface list. No authority action required.

O-3  Subscription volume governance — deferred to CAND-0144 with
     the architectural side (lifecycle states, admissibility
     bounds, fail-closed discipline) ratified here. The CAND-0144
     commission should acknowledge the volume-governance
     obligation explicitly when issued. Authority-relevant: flag
     for inclusion in the CAND-0144 commissioning direction.
```

## Determination Record

```text
Candidate:            CAND-0132 — Discovery Ranking Strategy Model
Path:                 A (quality only; no DECOR Assessment Present)
Quality result:       49/50 PASS; DR-01 PASS; no Critical/Major;
                      one Minor (F-1) remediated during authoring;
                      Observations O-1…O-3
Determination:        Category C — Ready For Ratification
D-01…D-12:            all SATISFIED
Recommendation:       Recommend Ratification
Promotion target:     ADR-0128 (verified next free; ADR-0127 assigned)
Authority decision:   reserved to the ECOS-F Architecture Authority
```
