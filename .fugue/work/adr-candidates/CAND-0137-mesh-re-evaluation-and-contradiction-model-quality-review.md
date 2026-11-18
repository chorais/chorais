# ADR Quality Review — CAND-0137
## Mesh Re-Evaluation and Contradiction Model

**Review artefact:** `.fugue/work/adr-candidates/CAND-0137-mesh-re-evaluation-and-contradiction-model-quality-review.md`
**Candidate reviewed:** `.fugue/work/adr-candidates/CAND-0137-mesh-re-evaluation-and-contradiction-model.md`
**Candidate number reviewed:** CAND-0137
**Review date:** 2026-11-12
**Review type:** ADR Quality Review (ECOS-F Method — AS-T1-D3)
**Review stage:** Post-Authoring / Pre-Readiness
**Target ADR identifier:** ADR-0132
**Commissioning act:** ECOS-F ADR Quality Review Commission — CAND-0137 (ECOS-F Architecture Authority, 2026-11-12)

---

## Inputs Consumed

```text
Candidate ADR                    CAND-0137-mesh-re-evaluation-and-contradiction-model.md
                                 (read in full, including the post-remediation text;
                                  the remediated text is the text of record)
Architecture Analysis Package    ECOS-F reviewed extraction package, consumed by
                                 reference per established ECOS-F programme practice:
                                 .fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md
                                 (CAND-0137 entry — settled decision summary,
                                 confidence notes)
                                 .fugue/work/adr-extraction/ECOS-F-02-adr-clustering.md
                                 .fugue/work/adr-extraction/ECOS-F-03-adr-dependency-graph.md
                                 .fugue/work/adr-extraction/ECOS-F-04-adr-authoring-backlog.md
                                 .fugue/work/adr-extraction/ECOS-F-05-architectural-understanding-review.md
Ratified corpus                  ADR-0115 … ADR-0131 (docs/adr/), consumed in full
Register act                     Register Reconciliation Act 2026-01
Source material (by reference)   F:10 §F:10.6–F:10.8 (distributed-fabric-model.md)
                                 F:11 §F:11.10 (knowledge-exchange-model.md)
                                 F:5 §F:5.9 (engram-model.md)
                                 F:7 (governance-model.md)
                                 F:3 §11 (knowledge-foundations.md)
                                 — all verified as labelled unratified corpus,
                                 consumed by reference, never ratified or
                                 redefined by the candidate
Commission                       ECOS-F Wave 8 Phase 2 Commission — CAND-0137
                                 (review objectives RQ-01…RQ-12 addressed herein)
```

---

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement is precise, bounded and demonstrably important. It
names the five classes of question the corpus cannot answer, traces each
to the specific ratified ADR that deferred it (ADR-0118, ADR-0119,
ADR-0123, ADR-0126, ADR-0129, ADR-0130 each quoted with its routing
record), and identifies the concrete successor harm (five named
successors would author against unratified concepts). No solution
looking for a problem; the problem is the gap the corpus itself
recorded.

### Q-02 Context Sufficiency — 5 / 5

Future maintainers receive: the full ratified baseline with per-ADR
descriptors; the specific routing record of each predecessor; the
register confidence posture (Settled model/taxonomy, Provisional type
list, Open deployment model); source-material standing stated per
document (unratified, by reference); and the register reconciliation
provenance for F10-OQ3. A maintainer in five years without oral
knowledge can reconstruct why this decision exists and what it may not
touch.

### Q-03 Alternatives Assessment — 5 / 5

Six genuine alternatives are examined and rejected with architectural
reasons, each anchored to ratified doctrine or source material rather
than preference: conflict-resolution semantics (OC-1), query-time
computation (OC-2), re-evaluation as a discovery concern (OC-3),
re-evaluation as governance authority (OC-4), immediate global
re-evaluation (OC-5), and the deferred-only posture (OC-6). None is a
strawman: OC-1 and OC-2 are the two most intuitive industrial
postures; OC-5 is the natural performance posture; OC-6 is the
genuine process alternative. The selected option (OC-7) is distinct
from all six.

### Q-04 Decision Justification — 5 / 5

The reasoning chain is evidence-backed at every step: the identity
negations cite their prohibiting ADRs; the contradiction condition is
restated from ADR-0118 Determination 6 with its F:3 §11 root; the
participation set cites ADR-0119 per-type semantics (including the
corroboration-during-mesh-re-evaluation row); the trigger set cites
the ADR-0130 binding points, F:10.6 and ADR-0117's challenger list;
the outcome taxonomy cites the register-settled summary and F:10.6–10.8;
the lifecycle paths cite ADR-0117 Determination 4 and ADR-0118
Determination 9. No appeal to authority substitutes for reasoning;
ratified doctrine is consumed as constraint, and the candidate states
what it adds beyond it.

### Q-05 Consequence Awareness — 5 / 5

Benefits, trade-offs, costs and risks are all present and specific.
The trade-offs are honest and architectural (coexistence over
resolution; deliberate friction of no autonomous demotion; the
floor-plus-deferral reading forced by F10-OQ3). Costs are concrete
(lineage-recording obligation, relationship volume, human-in-the-loop
review load, three-surface conflation hazard, successor amendment
cost). Seven risks are recorded, each with mechanism and mitigation —
not boilerplate.

### Q-06 Architectural Soundness — 4 / 4 possible after finding — scored 4 / 5

The decision strongly fits the problem: a first-class event-driven
capability with explicit coexistence is the only posture consistent
with the ratified contradiction, challenge, governance and exchange
doctrine, and the candidate proves it by construction (negations,
boundary record, successor contracts). One point deducted for the
Determination 4 outcome-taxonomy specification ambiguity found under
stress testing (F-1 below): the load-bearing claim "exactly one
recorded outcome per reassessed unit" collided with the co-occurrence
reality the taxonomy itself implies, and the pass-versus-outcome
distinction was unstated — answerable only by inference.
**Remediated during authoring** (Outcome Discipline paragraph added:
terminal-outcome exclusivity, at-least-one guarantee, epistemic/
process outcome split, passes ≠ outcomes, side-effect co-occurrence
rule). The remediated text is architecturally complete; the deduction
records the as-reviewed state.

### Q-07 Evidence Quality — 5 / 5

Evidence is comprehensively classified: every doctrine claim cites its
ratified ADR and determination; every source-material claim is marked
"consumed by reference"; the register's confidence posture is quoted
rather than paraphrased; F10-OQ3's Unassigned status is cited to the
Reconciliation Act determination that produced it. No speculation is
presented as fact; the three deferred concerns are labelled as new
concerns with owner classes, not as facts.

### Q-08 Future Maintainability — 4 / 5

Strong: the amendment discipline (F-9) states exactly which changes
require which amendment path; the deferred concerns carry revisit
conditions; the deployment floor is explicitly separated from the
deferred deployment decision. Two points' worth of ambiguity was
found and one point deducted: pre-remediation, the Understanding
Review pass could be read as re-evaluation performing interpretation
(F-2), and the ordinary-ingestion boundary was implicit (F-3) — both
would have required oral knowledge to resolve confidently.
**Remediated during authoring** (non-interpretation clause added to
the pass row; ordinary-ingestion negative trigger row added). 

### Q-09 Traceability — 5 / 5

Fully traceable in both directions: from every determination to its
cited evidence (ratified determinations, register entries, source
sections, commission questions), and from the commission's CQ-01…CQ-08
and RQ surface to the determinations that answer them (identity D1,
contradiction D2, representation D3, discovery participation D6, mesh
behaviour D8, lifecycle D4/D5, visibility D7, ownership D1/D10/D12).
The boundary-preservation record maps all seventeen consumed ADR
invariants. The provenance block cites locators, not copies.

### Q-10 Governance Independence — 5 / 5

The argument stands entirely on architecture: stewardship seams,
conflict semantics, review discipline, exchange boundaries. Fugue and
commission references appear only in the provenance block and Status,
never as reasoning. Removing every Fugue artefact would leave the
decision, its justification and its boundaries intact. The candidate
correctly treats commission questions as requirements to answer, not
as justification.

## Total Score

```text
Q-01  5   Q-06  4
Q-02  5   Q-07  5
Q-03  5   Q-08  4
Q-04  5   Q-09  5
Q-05  5   Q-10  5

Total: 48 / 50
Band:  PASS — Strong ADR
```

---

## Strength Assessment

```text
S-1  The identity negations (Determination 1) are unusually strong:
     seven explicit negations, each anchored to the prohibiting
     ratified doctrine, converting six separate boundary
     commissions' intent into one operable definition.
S-2  The three-layer conflict model (Assertion conflict / Relationship
     Contradiction / Engram Conflict State) is stated as doctrine with
     explicit non-conflation, closing the most likely implementation
     defect before it exists.
S-3  The never-triggers set is as load-bearing as the trigger set:
     observation, analytics, ranking position and elapsed time are
     each excluded with their prohibiting doctrine cited — the
     boundary is enforced by negation, not silence.
S-4  The cross-mesh determination operationalises the ADR-0130 binding
     points rather than restating them: what crosses (knowledge) and
     what stays local (verdicts, acceptance, trust, governance acts)
     is tabulated, making the knowledge-crossing/verdict-crossing
     distinction mechanically checkable.
S-5  Deferred concerns are honestly owned: F10-OQ3 carried as
     Deferred/Unassigned with an explicit architectural floor;
     MC-FC1/FC2/FC3 carry owner classes and revisit conditions; the
     DF cluster is explicitly declared not a hidden prerequisite.
S-6  The successor contracts are contract-grade and non-overlapping:
     each of CAND-0139/0140/0143/0144/0145 and DF-A/B/C receives
     specific consumed surfaces and specific prohibitions.
```

## Evidence Assessment

```text
classification coverage   every doctrine claim carries a ratified-ADR
                          citation; every source-material claim is
                          marked consumed-by-reference; the register
                          posture (Settled / Provisional / Open) is
                          quoted and dispositioned rather than silently
                          adopted
unsupported claims found  none. The only candidates for the label —
                          the outcome-uniqueness claim (F-1) and the
                          pass semantics (F-2) — were under-specified
                          rather than unsupported, and were remediated
                          into explicit, evidenced discipline
source standing           F:10, F:11, F:5, F:7 and F:3 are correctly
                          labelled unratified corpus consumed by
                          reference in the provenance block and at each
                          point of use; no ratification-by-source
                          language appears anywhere in the candidate
```

## Risk Assessment

```text
under-weighted risks      R-1 (contradiction inflation) is mitigated
                          by the accepted-position creation condition
                          and governance acceptance of the
                          relationship; the residual operational
                          volume risk is correctly routed to policy
                          (MC-FC2, CAND-0145) rather than architecture
                          — appropriate
identified but open       R-6 (deployment ambiguity until F10-OQ3 is
                          recommissioned) is structural and honestly
                          carried as a trade-off (T-5) as well as a
                          risk; the floor-plus-deferral reading is the
                          correct mitigation available at this stage
missed risks              none material. The review probed for
                          governance leakage, understanding leakage,
                          analytics leakage, discovery mutation and
                          authority proliferation across all twelve
                          review objectives; each probe was answered by
                          an existing determination or negation
```

## Missing Alternatives Assessment

```text
candidates examined       the six OC options cover the realistic
                          posture space: represent-and-resolve,
                          represent-not-at-all, relocate-to-discovery,
                          relocate-to-governance, eager-global, and
                          defer-everything
options that could have   two were considered and judged non-genuine
been considered           or subsumed:
                          - contradiction as a derived Perspective
                            evaluation (ADR-0121 layer) rather than
                            relationship state — subsumed by OC-2
                            (no recorded state) and excluded by
                            Determination 2's interpretive-divergence
                            non-contradiction, which cites ADR-0121
                            directly
                          - contradiction relationships maintained in a
                            dedicated side-register outside the
                            relationship fabric — excluded by ADR-0118
                            Determination 6 (contradiction is
                            relationship state in the fabric) before
                            the option could be live
verdict                   no genuinely live alternative is missing;
                          Q-03 stands at 5
```

## Reproducibility Assessment (DR-01)

```text
result     PASS
reasoning  a competent architect using only the candidate and its
           cited evidence could reconstruct the decision: the problem
           is stated with the deferring ADRs' own routing records; the
           selected posture follows from the ratified contradiction
           condition, the no-direct-demotion ruling, the event-driven
           contract and the exchange binding points, each cited at the
           point of use; the rejected alternatives are rejected on
           cited doctrine; the outcome taxonomy is anchored to the
           register-settled summary and F:10.6; the deferrals are
           anchored to the Reconciliation Act. No step depends on oral
           knowledge, unrecorded analysis or Fugue process
```

## Anti-Pattern Register

```text
AP-01  Solution Looking For Problem    not found — the problem is the
                                       corpus's own recorded gap, traced
                                       to five deferring ADRs
AP-02  Single Option ADR               not found — six genuine
                                       alternatives, all distinct from
                                       the selected option
AP-03  No Trade-Off Analysis           not found — OC rejections state
                                       what is surrendered; Consequences
                                       carries explicit Trade-offs
AP-04  Benefits Only                   not found — costs, trade-offs and
                                       seven risks present
AP-05  Appeal To Authority             not found — ratified doctrine is
                                       consumed as constraint and cited,
                                       never substituted for reasoning
AP-06  Architectural Vagueness         not found — every determination
                                       is operable; terms are defined or
                                       cited to their owning ADR
AP-07  No Consequence Analysis         not found
AP-08  Missing Evidence                not found — classification
                                       coverage verified per claim class
AP-09  No Revisit Guidance             not found — F-9 amendment
                                       discipline, F10-OQ3 revisit
                                       condition, MC-FC1/FC2/FC3 owner
                                       classes
AP-10  Governance As Justification     not found — governance and
                                       commission references are
                                       boundary citations, never reasons

All ten patterns checked; none found in the remediated text.
```

---

## Findings Register

Review performed against the as-authored text; all findings remediated
during authoring before review close. The remediated text is the text
of record for readiness.

### F-1 — Minor — Outcome-taxonomy uniqueness ambiguity (Determination 4, outcome taxonomy lead-in and block)

```text
location      Determination 4, "Outcome taxonomy (register-settled)"
              lead-in and the five-outcome block
reason        the load-bearing claim "exactly one recorded outcome per
              reassessed unit" collided with the co-occurrence reality
              the taxonomy implies: a Contradictory unit can also
              generate understanding consequences and escalation
              records, and the distinction between review passes
              (which run per execution) and outcome classes (terminal
              classification) was unstated. The commission's stress
              questions — can an execution reach multiple outcomes
              simultaneously; can it reach none — were answerable only
              by inference on a load-bearing decision
evidence      commission RQ-04 outcome-taxonomy stress test; the
              Understanding Review pass row vs the Understanding
              Review outcome row describe adjacent behaviours with no
              stated relationship
improvement   add an outcome-discipline paragraph stating terminal-
              outcome exclusivity, the at-least-one guarantee (an
              interrupted execution is incomplete, never outcome-less),
              the epistemic/process outcome split, the passes ≠
              outcomes rule, and the side-effect co-occurrence rule
disposition   REMEDIATED DURING AUTHORING — Outcome Discipline
              paragraph added to Determination 4 (remediation record
              below); Q-06 deduction retained to record the
              as-reviewed state
```

### F-2 — Minor — Understanding Review pass interpretation-leak ambiguity (Determination 4 review-pass table; AB-02 surface)

```text
location      Determination 4, Review passes block, Understanding
              Review row; read against Determination 9 and the
              commission's AB-02 boundary
reason        the pass is executed inside the re-evaluation pipeline
              and was described only as "marks affected engrams for
              review"; without an explicit non-interpretation clause,
              the pass could be read as re-evaluation performing
              understanding — exactly the AB-02 leakage the commission
              designates a scrutiny area
evidence      commission RQ-08; ADR-0123 contract (re-evaluation may
              trigger new Understanding Events, never mutates source
              knowledge); Determination 9's consumption/production
              table
improvement   state in the pass row that the pass identifies affected
              engrams and requests understanding review, and never
              performs interpretation — understanding performs
disposition   REMEDIATED DURING AUTHORING — pass row amended
              (remediation record below); contributes to the Q-08
              deduction
```

### F-3 — Minor — Missing negative trigger for ordinary ingestion (Determination 4, never-triggers block)

```text
location      Determination 4, "What never triggers re-evaluation"
              block
reason        the block excluded discovery observation, analytics
              observation, ranking position and elapsed time, but not
              ordinary locally-originated knowledge ingestion —
              leaving the boundary between the ratified knowledge-
              stewardship acceptance path (ADR-0116/0117) and Mesh
              Re-Evaluation implicit, and the trigger set open to an
              over-broad reading (commission RQ-04 over-broad trigger
              risk)
evidence      Determination 1's purpose clause ("assimilate
              reconnected, imported, submitted and challenged
              knowledge") already fixes the boundary; the negative row
              was absent
improvement   add the ordinary-ingestion negative row anchoring the
              boundary to Determination 1
disposition   REMEDIATED DURING AUTHORING — negative row added
              (remediation record below); contributes to the Q-08
              deduction
```

### Observations (non-scoring)

```text
O-1  `derived_from` is the weakest-evidenced member of the
     Determination 3 participation set: its contradiction-relevance is
     lineage adjacency (promotion-pipeline lineage, ADR-0118
     Determination 9) rather than contradiction semantics per se. The
     inclusion is architecturally justified — resolution and derivation
     lineage are part of how contradictions conclude — and correctly
     bounded by MC-FC1's Registry-routed extension discipline.
     Recorded for monitoring; no action required.

O-2  The Governance Initiation trigger (Determination 4) could
     exemplify provenance invalidation and authority withdrawal (the
     ADR-0117 demotion reasons) as canonical initiations. The trigger
     is correctly bounded — governance initiates under its own
     instruments, re-evaluation never decides — and the exemplars are
     policy detail, correctly left to governance policy. No action
     required.

O-3  The Node Reconnection trigger depends on membership and lease
     semantics owned by the distributed fabric cluster (DF-B),
     correctly consumed and never defined, and explicitly declared not
     a hidden prerequisite in Determination 12. Recorded as a
     monitoring item for the DF-B commission; no action required here.
```

---

## Improvement Recommendations

```text
IR-1  (discharged) Determination 4 — carry the Outcome Discipline
      paragraph forward unchanged through readiness and disposition;
      any future amendment to the outcome taxonomy must amend it in
      the same act (F-9 discipline).
IR-2  (discharged) Determination 4 — retain the Understanding Review
      pass non-interpretation clause verbatim; CAND-0139 and any
      understanding-adjacent successor should consume it.
IR-3  (discharged) Determination 4 — retain the ordinary-ingestion
      negative row; the readiness review should verify the trigger set
      plus negative set is read together as the closed trigger
      discipline.
IR-4  (for readiness) Verify at readiness that F10-OQ3 remains
      Deferred/Unassigned in the remediated text and that no successor
      contract implies a deployment decision (RD-level check; no
      candidate edit anticipated).
IR-5  (for disposition) Record O-1 (derived_from participation
      evidence) and O-3 (DF-B dependency) in the disposition record as
      monitoring items; neither affects ratification suitability.
```

---

## Readiness Recommendation

```text
Quality result        48 / 50 — PASS (Strong ADR)
DR-01                 PASS
Anti-patterns         none (AP-01…AP-10 checked, none found)
Critical findings     none
Major findings        none
Minor findings        3 (F-1, F-2, F-3) — all remediated during
                      authoring, remediation record below, no
                      outstanding remediation
Observations          O-1, O-2, O-3 — recorded, non-scoring

Recommendation        READY — proceed to Readiness Determination
```

---

## Remediation Record (appended per programme practice)

All three findings were remediated in the candidate during authoring,
immediately after review, before review close. Each remediation was
verified landed in the candidate text by re-reading the amended
section; fence parity re-verified after the edits.

```text
F-1  Determination 4 — the lead-in was amended to "records exactly one
     terminal outcome class per reassessed unit, drawn from:" and a
     new "Outcome discipline" paragraph was inserted between the
     taxonomy block and the no-deletion paragraph, stating: exactly
     one terminal outcome per unit with no execution reaching none
     (interrupted executions record as incomplete, Determination 8);
     the three epistemic outcomes (Accepted, Enriched, Contradictory)
     vs the two process outcomes (Governance Review, Understanding
     Review); passes ≠ outcomes with side-effects accompanying rather
     than multiplying outcomes; and the co-occurrence rule for a
     Contradictory outcome with understanding consequences.

F-2  Determination 4, Understanding Review pass row — amended to
     "identifies affected engrams and requests understanding review —
     it never performs interpretation; marks affected engrams for
     review and may trigger new Understanding Events (Determination
     9)".

F-3  Determination 4, never-triggers block — new "Ordinary ingestion"
     row added: knowledge entering through the ratified locally-
     originated stewardship path (ADR-0116/0117 acceptance
     discipline) does not enter mesh re-evaluation; mesh re-evaluation
     is the assimilation discipline for reconnected, imported,
     submitted and challenged knowledge (Determination 1) — not the
     acceptance path for locally created knowledge.

Status  the candidate's Status section was updated to record the
        review outcome (48/50 PASS, DR-01 PASS, F-1…F-3 remediated,
        O-1…O-3 recorded) and the candidate now reads
        "Draft. Ready For Readiness Determination."
```

No finding remains outstanding. The quality review is closed.
