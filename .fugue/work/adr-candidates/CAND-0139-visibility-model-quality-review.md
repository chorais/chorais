# ADR Quality Review — CAND-0139
## Visibility Model

**Review artefact:** `.fugue/work/adr-candidates/CAND-0139-visibility-model-quality-review.md`
**Candidate reviewed:** `.fugue/work/adr-candidates/CAND-0139-visibility-model.md`
**Candidate number reviewed:** CAND-0139
**Review date:** 2026-11-12
**Review type:** ADR Quality Review (ECOS-F Method — AS-T1-D3)
**Review stage:** Post-Authoring / Pre-Readiness
**Target ADR identifier:** ADR-0133
**Commissioning act:** ECOS-F ADR Quality Review Commission — CAND-0139 (ECOS-F Architecture Authority, 2026-11-12)

---

## Inputs Consumed

```text
Candidate ADR                    CAND-0139-visibility-model.md
                                 (read in full — 1,426 lines; all twelve
                                  determinations, options OC-1…OC-7,
                                  drivers D-1…D-12, alternatives
                                  AR-1…AR-7, consequences, risks,
                                  follow-ons; fence parity verified even)
Architecture Analysis Package    ECOS-F reviewed extraction package, consumed by
                                 reference per established ECOS-F programme practice:
                                 .fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md
                                 (CAND-0139 entry — foundational cross-cutting
                                 concern; corpus-wide routing of the visibility
                                 policy-mechanics role)
                                 .fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md
                                 .fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md
                                 .fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md
                                 .fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md
Ratified corpus                  ADR-0115 … ADR-0132 (docs/adr/), consumed in full;
                                 determination-level citations verified against
                                 source during this review:
                                 ADR-0126 D4 (canonical pipeline) and D6
                                 (multi-collection visibility semantics);
                                 ADR-0127 D6 (snapshot Visibility Classes,
                                 F9-OQ5); ADR-0128 D7 (notification
                                 participation, V-1…V-4); ADR-0129 D5
                                 (requester-relative enforcement) and R-2
                                 (enforcement divergence); ADR-0130 D7
                                 (recovery — unavailability distinct from
                                 denial) and D10 (open-question ownership,
                                 F11-OQ1…OQ8); ADR-0131 D8 (V-A…V-D) and D9
                                 (governed-artefact record discipline);
                                 ADR-0132 D7 (visibility compliance). All
                                 citations in the candidate match the ratified
                                 text; no determination-number drift found.
Register act                     Register Reconciliation Act 2026-01
Source material (by reference)   F:7 §F:7.1, F:7.3, F:7.10 (governance-model.md)
                                 F:8 §F:8.6 (collection-model.md)
                                 F:9 §F:9.1 (discovery-model.md)
                                 F:11 §F:11.14, F:11.17, F:11.19–F:11.20,
                                 F:11.27–F:11.28 (knowledge-exchange-model.md)
                                 — all verified as labelled unratified corpus,
                                 consumed by reference, never ratified or
                                 redefined by the candidate
Commission                       ECOS-F Wave 9 Phase 1 Commission — CAND-0139
                                 (review objectives RQ-01…RQ-12 addressed herein)
```

---

## Review Objectives Traceability

```text
RQ-01  Visibility identity            Determination 1 — reviewed; seven
                                      negations evaluated for completeness
RQ-02  Taxonomy correctness           Determination 2 — reviewed; three-layer
                                      separation verified; static/inherited/
                                      composed confirmed as behavioural forms,
                                      not new classes
RQ-03  Identity and boundary          Determinations 2 and 12 — ADR-0124
       preservation                   authority ownership verified intact
RQ-04  Evaluation model               Determination 3 — PRIMARY REVIEW FOCUS;
                                      stress-tested (see Findings F-1, O-3)
RQ-05  Propagation and composition    Determination 4 — HIGHEST-RISK REVIEW
                                      AREA; stress-tested (see Finding F-2)
RQ-06  Derived artefact visibility    Determination 5 — reviewed against all
                                      six derived classes
RQ-07  Cross-mesh visibility          Determination 6 — XB-1…XB-6 consumed
                                      unchanged verified; Mesh class confirmed
                                      inactive; no wording activates it
RQ-08  Governance participation       Determinations 8 and 10 — SECONDARY
                                      REVIEW FOCUS; mechanics/authority split
                                      tested for creep, leakage, drift
RQ-09  Failure behaviour              Determination 9 — fail-closed posture
                                      verified; Unavailable ≠ Denied tested
                                      (see Finding F-3)
RQ-10  Open-question discipline       Determination 11 — all named items
                                      verified owned, standing, not discharged
RQ-11  Successor sufficiency          Determination 12 — successor contracts
                                      reviewed for explicitness and
                                      non-overlap
RQ-12  Boundary preservation record   Determination 12 record — all nine
                                      owning ADRs tested for hidden
                                      redefinition, terminology drift and
                                      constraint weakening; none found
```

---

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement is precise, bounded and demonstrably important. It
names six classes of question the corpus cannot answer without this
record, traces each to the specific ratified doctrine that exposes the
gap (five separately-ratified visibility disciplines enumerated in the
Context with per-ADR descriptors; the six-way routing record quoted
per predecessor), and identifies the concrete successor harm (CAND-0140,
CAND-0143, CAND-0144, CAND-0145 and the DF cluster would author against
unratified concepts). The problem is the gap the corpus itself routed;
no solution looking for a problem.

### Q-02 Context Sufficiency — 5 / 5

Future maintainers receive: the full ratified baseline with per-ADR
descriptors; the five ratified visibility disciplines set out
side-by-side with their instance rules; the six-way routing record; the
explicit commission posture (what may and may not be reopened); the
source-material standing stated per document (unratified, by
reference, never ratified here); and the two open-item postures
(F11-OQ2 joint ownership; F11-OQ3/OQ4/OQ5/OQ7 standing-and-flagged)
stated up front in the Status with reasons. A maintainer in five years
without oral knowledge can reconstruct why this decision exists, what
it unified, and what it may not touch.

### Q-03 Alternatives Assessment — 5 / 5

Six genuine alternatives are examined and rejected with architectural
reasons, each anchored to ratified doctrine rather than preference:
status quo (OC-1), centralised policy artefact class (OC-2),
evaluation-time-only visibility (OC-3), static classification-only
visibility (OC-4), federated visibility authority (OC-5), and
fail-open/context-dependent posture (OC-6), plus the per-subsystem
implicit variant (AR-7). None is a strawman: OC-3 and OC-4 are the two
natural poles of the recorded/evaluated distinction and the candidate
takes genuine care to reject each against the *other* half of the
ratified doctrine; OC-5 is the natural integration posture and is
rejected against XB-2/XB-6 and the ADR-0129 OC-5 precedent by name;
OC-6 is the genuine usability posture and its rejection preserves the
requester-relative invariance argument. The selected option (OC-7) is
distinct from all six and its novelty is stated.

### Q-04 Decision Justification — 5 / 5

The reasoning chain is followable end to end: drivers D-1…D-12 each
carry their corpus anchor; the composition principle of Determination 4
is justified by showing it as the common structure of three ratified
instances quoted verbatim rather than asserted; the evaluation model of
Determination 3 is justified by generalising three ratified
evaluation-time disciplines (V-1, V-D, ADR-0126 request-time) plus the
ADR-0129 current-state requirement; the exhaustive access list is
justified by naming its five ratified members and declaring the
generalisation load-bearing. No appeal to authority; where the
commission's authority position is invoked, it is invoked as a
constraint, not as a reason.

### Q-05 Consequence Awareness — 5 / 5

Benefits (B-1…B-6), costs (C-1…C-3) and trade-offs (T-1…T-6) are each
architecturally substantive, not token. The strongest entries are honest
about burden: T-1 concedes a permanent performance cost for invariance
and forbids optimising it away; T-4 concedes that the ratified
union/intersection asymmetry must be held as two regimes in one model
and explicitly declines to smooth it; T-5 records the operational
completeness obligation that denying unclassified artefacts imposes.
Risks R-1…R-7 each carry a mitigation anchored to a ratified mechanism
(Filter Trail, closed class sets, the audit taxonomy, Determination 4's
principle), not to intent.

### Q-06 Architectural Soundness — 4 / 5

The decision directly solves the stated problem. The three-layer
taxonomy separates exactly the concerns the corpus conflated
(authority / classification / evaluation); the composition principle
reconciles the ratified asymmetry without redefining any instance; the
derived-artefact table unifies six classes under one discipline with no
exemption surviving; the successor contracts are consumable at
architectural grade. The score is reduced from 5 on two completeness
grounds found during the designated stress tests:

- **F-1** — Determination 3's never-cached rule does not distinguish
  evaluation *inputs* (which Determination 2 and OC-3 require to
  persist) from evaluation *outcomes* (which ADR-0129 R-2 forbids
  persisting); as written the rule is susceptible to both an
  over-broad reading (no persistence at all, contradicting recorded
  classification) and an under-broad reading (outcome reuse between
  identical requests, breaking invariance). See Findings Register.
- **F-2** — Determination 4 states the intersection rule for direct
  derivation but does not explicitly state its transitive application
  to nested or chained derivation (aggregate of aggregates, snapshot of
  materialised discovery, a derived artefact consumed as the source of
  a further derivation); an implementer could treat a derived artefact
  as a fresh source and re-union at the next hop. See Findings
  Register.

Both are completeness gaps in load-bearing determinations, not
architectural errors; the surrounding structure is sound and the
remediations are additive.

### Q-07 Evidence Quality — 5 / 5

Every load-bearing claim is anchored to a ratified ADR at
determination-level precision, and the review verified the anchors
against source: the V-1…V-4, V-A…V-D, XB-1…XB-6, snapshot-class,
requester-relative, multi-collection, unavailability/distinct-from-
denial and open-question ownership citations all match the ratified
text. Source material is consistently labelled unratified and consumed
by reference, including the F:11.14 collection-visibility rule (cited
twice — provenance and Determination 5 — with consistent locators, the
drift risk recorded for CAND-0135 not repeated here). The two
open-item postures are quoted with their owning determinations. No
unsupported assumption was found; no speculation is presented as fact.

### Q-08 Future Maintainability — 4 / 5

The record is strongly maintainable: each determination opens with a
bold thesis, carries per-instance citations, and closes by naming what
would require an owning-ADR amendment; Non-Goals, Risks and Follow-Ons
give future engineers the revisit conditions (F-5 flags the
F11-OQ3/OQ4/OQ5/OQ7 ownership question to the authority; F-6 records
the two explicit amendment paths; F-8 records the register matters).
The score is reduced from 5 on one term-clarity ground:

- **F-3** — Determination 9 uses "the most restrictive resolution
  applies" for contradictory visibility signals without defining the
  term; the corpus ratifies heterogeneous class sets (snapshot
  classes, governance visibility, collection-derived visibility) with
  no cross-discipline restrictiveness ordering, so the term is
  undefined as written and two implementers could resolve the same
  conflict differently. See Findings Register.

### Q-09 Traceability — 5 / 5

The decision is fully traceable in every direction the method requires:
backward to the commission (each determination is labelled with the
commission question CQ-01…CQ-10 it answers); backward to the corpus
(every claim carries its ADR and determination anchor); backward to the
register (ECOS-F-01…05 cited; the serial-commissioning posture
recorded); forward to successors (Determination 12 contracts); and
laterally to the options (drivers D-1…D-12 map to OC rejections and
AR records). The open-question dispositions of Determination 11
trace each item to its owning record (ADR-0130 Determination 10,
CAND-0135-NQ1/NQ2, DA-FC1) with posture stated.

### Q-10 Governance Independence — 5 / 5

The argument stands on the architecture alone. Fugue artefacts are
referenced for provenance and process posture, never as reasons: the
case for the layered model rests on the ratified corpus's own
disciplines, the invariance argument, and the fail-closed record — all
of which would hold with the process scaffolding removed. The
mechanics/authority split of Determination 8 is itself an
architectural separation argument, not a process one. No governance
reference is load-bearing in any reasoning chain.

---

## Total Score

```text
Q-01   5    Q-06   4
Q-02   5    Q-07   5
Q-03   5    Q-08   4
Q-04   5    Q-09   5
Q-05   5    Q-10   5

Total: 48 / 50
Determination band (AS-T1-D3 §18): PASS — Strong ADR
DR-01: PASS (see Reproducibility Assessment)
```

---

## Strength Assessment

```text
S-1  The composition principle (Determination 4) is the candidate's
     principal architectural achievement: it states the common
     structure of the ADR-0126 local union, the ADR-0130 XB-2 boundary
     intersection and the ADR-0131 V-A…V-D source intersection as one
     principle — union within one governance authority's admission
     decision, intersection across authorities and sources — while
     consuming each instance verbatim and explicitly refusing a fourth
     composition regime. The ADR-0126 R-2 conflation risk acquires a
     ratified textual defence.

S-2  The evaluation model (Determination 3) generalises three ratified
     evaluation-time disciplines into one rule with an exhaustive
     access list, and closes the "unratified sixth path" gap
     structurally: any future access mechanism evaluates visibility
     under this model or does not exist architecturally.

S-3  Boundary discipline is exemplary. The candidate repeatedly names
     the exact ratified artefacts it may not touch (XB-1…XB-6, V-1…V-4,
     V-A…V-D, the snapshot class sets, the Mesh class reservation,
     NQ1/NQ2 amendment paths) and demonstrates rather than asserts
     non-redefinition — the boundary preservation record of
     Determination 12 is per-ADR and specific.

S-4  Open-question discipline is the strongest in the corpus to date:
     F11-OQ3/OQ4/OQ5/OQ7 are recorded as owned-but-not-discharged with
     an explicit rationale for why a visibility commission must not
     absorb them (Determination 11 closing paragraph; Follow-On F-5
     escalates the ownership question to the authority rather than
     resolving it).

S-5  Successor contracts (Determination 12) are consumable at
     authoring grade — each successor receives what it consumes, what
     it may not do, and where its own boundary begins; the DF cluster
     contract extends placement neutrality and node non-definition to
     visibility explicitly.

S-6  The negative space is complete: the seven identity negations
     (Determination 1), the negative-space non-goals register, the
     closed-class-set rule with named amendment paths, and the
     no-exemption enumeration across all six derived artefact classes
     leave no silent growth surface.
```

---

## Evidence Assessment

```text
Classification coverage:
  Ratified doctrine       every load-bearing claim anchored to a
                          ratified ADR at determination level; anchors
                          verified against source during this review
                          with no drift found
  Unratified source       F:7/F:8/F:9/F:11 consistently labelled
                          unratified, consumed by reference, never
                          ratified — including at each point of use,
                          not only in the provenance block
  Register state          ECOS-F-01…05 consumed with the candidate's
                          own posture toward them stated (F-8 records
                          the register matters it does not settle)
  Open items              every open item touching visibility carries
                          its owner and posture; nothing silently
                          closed or reassigned

Unsupported claims found: none. The only two places the candidate
asserts without a corpus anchor are its own load-bearing
generalisations (the exhaustive access list; fail-closed as the single
failure semantics), and both are flagged in the text as
generalisations of ratified instances with the instances named — the
correct evidence posture for a unifying record.
```

---

## Risk Assessment

```text
What the ADR under-weights or leaves exposed:

R-A  Evaluation load at scale (R-7, T-1, C-1) is acknowledged and
     routed to CAND-0144, but the candidate does not record what the
     architecture says about *legitimate* evaluation-input
     distribution (as distinct from outcome caching) beyond F-1's
     remediated distinction; CAND-0144's commissioning direction
     (Follow-On F-4) should carry the input/outcome distinction
     explicitly.

R-B  The "most restrictive resolution" ambiguity (F-3, remediated)
     would have been the most likely implementer-divergence point in
     the whole record; the remediation removes it.

R-C  F11-OQ3/OQ4/OQ5/OQ7 ownership drift (R-6) is real and correctly
     escalated rather than absorbed; the residual risk is authority
     inaction between now and the next register reconciliation. The
     candidate has done what a candidate can do (Follow-On F-5).

R-D  Class proliferation pressure (R-4) is fenced by the closed-set
     rule, but the candidate does not record which authority receives
     a class-amendment proposal for artefact-level governance
     visibility (the ADR-0124 class set has no named amendment venue
     the way NQ1/NQ2 do). Recorded as a monitoring observation for the
     authority; not a candidate defect — the venue question is
     governance doctrine (F7-OQ3) and outside this commission.
```

---

## Missing Alternatives Assessment

```text
Options a reasonable reviewer might expect and their status:

M-1  Visibility as pure governance-metadata tags with no evaluation
     layer — subsumed by OC-4 (static classification-only) and
     rejected against the ratified evaluation-time disciplines.
     Adequately covered.

M-2  Attribute-based access control as a distinct evaluation paradigm
     (policy-as-data versus policy-as-code) — not examined by name,
     but OC-2 (centralised policy artefact class) covers the policy-
     artefact family and Determination 8's policy-expression entry
     covers the expression/evaluation structure while explicitly
     deferring RBAC and permission matrices (F7-OQ3). The omission is
     defensible: the corpus has already fixed the authority-side
     mechanics posture, and re-litigating evaluation paradigms would
     reopen F7-OQ3. Adequately covered.

M-3  Hybrid evaluation (evaluate-at-creation with access-time
     invalidation events) — a genuine middle position between OC-4
     and OC-7 that is not examined by name. However, the never-cached-
     past-the-event rule (Determination 3) and ADR-0129's current-
     state requirement jointly exclude it, and the exclusion is
     derivable from AR-4's reasoning (recorded classification is the
     input to evaluation, never its substitute). Not a material gap;
     recorded as an observation, not a finding.

M-4  Delegated evaluation with signed visibility attestations —
     excluded by the ADR-0129 requester-relative invariance argument
     and OC-5's reasoning; a signed attestation is a cached outcome by
     another name. Covered by AR-4/AR-5 taken together.
```

---

## Reproducibility Assessment (DR-01)

```text
Question: could a competent architect, using only the candidate and
its referenced evidence, reconstruct the same decision?

Result: PASS

Reasoning: the decision follows from the ADR alone plus its cited
evidence. The three-layer taxonomy is forced by the corpus's own
separation of authority (ADR-0124), recorded classification (ADR-0127,
ADR-0131 V-A) and evaluation (V-1, V-D, ADR-0126, ADR-0129); the
composition principle is forced by the three ratified instances it
quotes; the evaluation model is forced by the four ratified
evaluation-time disciplines; the failure posture is forced by the five
ratified fail-closed points. The options assessment independently
eliminates the plausible alternatives with corpus-anchored reasons. No
step in the chain requires oral knowledge, register confidence
posture, or unrecorded constraints.
```

---

## Anti-Pattern Register

```text
AP-01  Solution Looking For Problem      NOT FOUND — the problem is the
                                         gap six ratified ADRs routed and
                                         nine consume (Problem Statement
                                         items 1–6; drivers D-1, D-2, D-12)
AP-02  Single Option ADR                 NOT FOUND — six genuine
                                         alternatives plus AR-7, none
                                         strawman (see Q-03)
AP-03  No Trade-Off Analysis             NOT FOUND — T-1…T-6 are
                                         substantive and include costs the
                                         candidate declines to smooth
AP-04  Benefits Only                     NOT FOUND — costs C-1…C-3 and
                                         risks R-1…R-7 with anchored
                                         mitigations
AP-05  Appeal To Authority               NOT FOUND — commission and
                                         corpus cited as constraints and
                                         evidence, never as reasons
AP-06  Architectural Vagueness           NOT FOUND after remediation —
                                         F-3's undefined term remediated;
                                         every determination is actionable
                                         at architectural grade
AP-07  No Consequence Analysis           NOT FOUND — Benefits/Costs/
                                         Trade-offs/Risks all present and
                                         specific
AP-08  Missing Evidence                  NOT FOUND — every claim carries
                                         its classification and anchor;
                                         verified against source
AP-09  No Revisit Guidance               NOT FOUND — amendment paths named
                                         per class set (NQ1/NQ2), F-5/F-6/F-8
                                         escalation and register records,
                                         and the "requires an explicit
                                         amendment to its owning ADR" rule
                                         stated per surface
AP-10  Governance As Justification       NOT FOUND — the mechanics/authority
                                         split is argued architecturally
                                         (Determination 8 closing
                                         paragraph), not procedurally
```

---

## Findings Register

Three Minor findings, all in load-bearing determinations, all
completeness gaps rather than architectural errors. No Critical
findings. No Major findings.

### F-1 — Minor — Evaluation input/outcome caching distinction absent (Determination 3, never-cached rule)

```text
Location             Determination 3, "Never Cached Past The
                     Evaluation Event" block entry and the surrounding
                     text
Reason               The rule prohibits caching a visibility outcome
                     past the event it governs, but does not state
                     whether recorded evaluation inputs —
                     classification state and referenced policy
                     expression — may persist between events. As
                     written the rule admits two contradictory
                     readings: an over-broad reading (no persistence
                     at all), which would contradict Determination 2's
                     recorded classification and the candidate's own
                     OC-3 rejection; and an under-broad reading
                     (outcome reuse between identical requests), which
                     would break the ADR-0129 requester-relative
                     invariance the rule exists to protect (ADR-0129
                     R-2 enforcement divergence).
Improvement path     Add an explicit input/outcome distinction to
                     Determination 3: recorded classification and
                     policy expression are evaluation inputs and may
                     persist as governance records, subject to
                     re-evaluation at every access under their current
                     content; an evaluation outcome binds to the
                     single access event that produced it and may
                     never be replayed for a later access.
```

### F-2 — Minor — Transitive derivation narrowing unstated (Determination 4, composition discipline)

```text
Location             Determination 4, composition discipline block
                     ("Derivation = Intersection" entry and the three
                     ratified-instance entries)
Reason               The intersection rule is stated for direct
                     derivation ("a derived artefact is never wider
                     than the intersection of its sources'
                     visibilities") and the three ratified instances
                     are each single-hop. The rule's transitive
                     application is not stated: an implementer could
                     treat a derived artefact (an aggregate, a
                     materialised discovery, a snapshot) as a fresh
                     source at the next composition event and re-union
                     what the earlier hop narrowed — exactly the
                     nested/mixed-source composition surface (aggregate
                     of aggregates, snapshot of materialised discovery)
                     the quality review commission designated for
                     stress testing. Monotonic narrowing implies
                     transitivity, but an implementer-divergence-proof
                     record states it.
Improvement path     State narrowing transitivity explicitly in
                     Determination 4: the composition rule applies at
                     every derivation and composition event; no hop in
                     a derivation chain may restore what an earlier
                     hop narrowed; nested and mixed-source
                     compositions accumulate the intersection across
                     the entire chain, so the narrowest applicable
                     source visibility survives to consumption (V-D).
```

### F-3 — Minor — "Most restrictive resolution" undefined (Determination 9, Contradictory Signals)

```text
Location             Determination 9, "Contradictory Signals" block
                     entry
Reason               The entry resolves conflicting visibility signals
                     by "the most restrictive resolution", but no
                     cross-discipline restrictiveness ordering exists
                     in the corpus: the snapshot Visibility Classes
                     (ADR-0127), artefact-level governance visibility
                     (ADR-0124/0126) and collection-derived
                     visibility (ADR-0125/0126) are heterogeneous
                     class sets with no defined order among them. As
                     written, the term is undefined and two
                     implementers could resolve the same conflict
                     differently — a requester-relative invariance
                     hazard of the same family as ADR-0129 R-2.
Improvement path     Define the resolution operationally: each
                     conflicting signal is evaluated under its own
                     ratified discipline, and access is admitted only
                     if every applicable signal admits — the
                     contradiction resolves as an intersection across
                     sources (Determination 4), which is the
                     least-admitting consistent resolution. No
                     cross-discipline restrictiveness ordering exists
                     or is needed.
```

### Observations (non-scoring)

```text
O-1  ECOS-F-02 family assignment: the register does not yet record a
     family for this cross-cutting candidate; the candidate itself
     records this as a register matter (Follow-On F-8). Correctly
     routed; an authority item, not a candidate defect.

O-2  F:11.14 locator consistency: the candidate cites F:11.14 twice
     (provenance block; Determination 5 Collections row) with
     consistent meaning in both places — the duplicate-locator drift
     risk recorded against CAND-0135 (its O-2) is not present here.
     Verified, no action.

O-3  Access-surface completeness (RQ-04 designated stress test): the
     review attempted to construct a legitimate access path outside
     Determination 3's exhaustive list — relationship traversal as a
     distinct access mode, Understanding-input access, Engram access,
     subscription registration — and found each subsumed: traversal is
     constrained by Determination 4 and executed under discovery or
     direct access; Understanding inputs and Engrams are governed
     artefacts reached through discovery, consumption or direct access;
     subscription registration is not an access event (the access event
     is delivery, V-1). No omission found; the "no unratified sixth
     path" generalisation holds.

O-4  Amendment-venue question for the ADR-0124 artefact-level
     visibility class set (Risk Assessment R-D): NQ1 and NQ2 name
     their amendment venues explicitly; the artefact-level governance
     visibility class set does not name one. The venue question is
     governance doctrine (F7-OQ3, GOV programme) and outside this
     commission; recorded for authority attention.

O-5  Shorthand hygiene: "V-1…V-4" and "V-A…V-D" are ratified terms
     (ADR-0128 D7; ADR-0131 D8) and the candidate expands both at
     first substantive use (Context block; provenance descriptors) —
     the shorthand finding recorded against CAND-0136 (its F-1) is not
     repeated here. Verified, no action.
```

---

## Improvement Recommendations

```text
I-1  (F-1) Determination 3 — add the input/outcome caching
     distinction as a closing paragraph of the determination.
     Architectural benefit: removes the only ambiguity in the
     evaluation model and gives CAND-0144 an explicit line to consume
     at its operational layer.

I-2  (F-2) Determination 4 — state transitive narrowing explicitly
     after the composition discipline block. Architectural benefit:
     closes the nested/mixed-source divergence surface the commission
     designated highest-risk; the closed-form statement is the
     transitive closure of the ratified rule and introduces no new
     doctrine.

I-3  (F-3) Determination 9 — define "most restrictive resolution"
     operationally as all-signals-admit (intersection across sources,
     Determination 4). Architectural benefit: removes the undefined
     term and anchors conflict resolution to the already-ratified
     composition discipline rather than to a new ordering.

I-4  (O-1, O-4) Authority attention — record the ECOS-F-02 family
     assignment and the amendment-venue question for the ADR-0124
     artefact-level class set at the next register reconciliation,
     alongside the F11-OQ3/OQ4/OQ5/OQ7 ownership reconciliation already
     flagged in Follow-On F-5.
```

---

## Readiness Recommendation

```text
Total score        48 / 50 — PASS (Strong ADR band)
DR-01              PASS
Anti-patterns      none found (AP-01…AP-10 all checked)
Critical findings  none
Major findings     none
Minor findings     three (F-1, F-2, F-3) — all remediated during
                   authoring per established ECOS-F programme practice;
                   remediations verified landed in the candidate text
                   of record (see Remediation Record)

Effective recommendation (AS-T1-D3): the band and the DR-01 result
support READY. Per established programme practice the readiness
recommendation is recorded as effective-READY, subject to the
readiness determination commission that follows. The three remediated
findings are closed; no outstanding remediation remains.
```

---

## Remediation Record (appended per programme practice)

Per established ECOS-F programme practice (CAND-0135, CAND-0136,
CAND-0137 precedent), the reviewer also executes remediation during
the authoring/review cycle: the findings were landed in the candidate
text before this review closed, and the remediated text is the text of
record. Each remediation is recorded below with its verification.

```text
F-1  Evaluation input/outcome caching distinction — REMEDIATED
     Landed: Determination 3, new closing paragraph after the
     evaluation-model block ("Inputs and outcomes are distinguished.")
     — recorded classification and policy expression are evaluation
     inputs and may persist as governance records subject to
     re-evaluation at every access; an evaluation outcome binds to the
     single access event that produced it and may never be replayed,
     anchored to ADR-0129 R-2 enforcement divergence.
     Verified: landed at candidate L579–586; fence parity re-checked
     even (58); no determination renumbered; no ratified doctrine
     weakened — the paragraph preserves the never-cached rule exactly
     and bounds it.

F-2  Transitive derivation narrowing — REMEDIATED
     Landed: Determination 4, new closing paragraph after the
     composition discipline block ("Narrowing is transitive.") — the
     composition rule applies at every derivation and composition
     event; no hop restores what an earlier hop narrowed; nested and
     mixed-source compositions accumulate the intersection across the
     entire chain, anchored to ADR-0131 V-D; a derived artefact is
     never treated as a fresh source.
     Verified: landed at candidate L692–700; fence parity even (58);
     the statement is the transitive closure of the ratified rule —
     no new composition regime created (the determination's "no fourth
     composition regime" rule is untouched).

F-3  "Most restrictive resolution" definition — REMEDIATED
     Landed: Determination 9, new defining paragraph after the failure
     block ("The most restrictive resolution is defined, not
     heuristic.") — each conflicting signal is evaluated under its own
     ratified discipline; access is admitted only if every applicable
     signal admits; the contradiction resolves as an intersection
     across sources (Determination 4), the least-admitting consistent
     resolution; no cross-discipline ordering exists, is needed, or
     may be invented.
     Verified: landed at candidate L956–964; fence parity even (58);
     the definition anchors to the already-ratified composition
     discipline rather than introducing an ordering — fail-closed
     posture preserved unchanged.

Post-remediation state:
     Candidate CAND-0139-visibility-model.md — 58 fences (even);
     all twelve determinations intact and unrenumbered; all remediated
     text verified landed by re-read of the edited ranges.
     No open remediation remains.
```

The findings register above stands as written; with the remediations
landed, all three findings are closed as Remediated / Verified Landed /
Closed. Observations O-1…O-5 are carried, not remediated: O-1 and O-4
route to the authority (with Follow-On F-5 and F-8); O-2, O-3 and O-5
are verification records requiring no action.
