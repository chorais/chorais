# ADR Quality Review — CAND-0132 Discovery Ranking Strategy Model

**Candidate reviewed:** CAND-0132 — Discovery Ranking Strategy Model
(`.fugue/work/adr-candidates/CAND-0132-discovery-ranking-strategy-model.md`)
**Review date:** 2026-11-11
**Reviewer role:** ADR Quality Review (ECOS-F method)

## Inputs Consumed

```text
Candidate ADR          .fugue/work/adr-candidates/
                       CAND-0132-discovery-ranking-strategy-model.md
                       (read in full)

Architecture Analysis  the reviewed ECOS-F extraction package
Package                fulfils the analysis-package role for this
                       commission (established programme precedent):
                       - .fugue/work/adr-extraction/
                         ECOS-F-01-adr-candidate-register.md
                         (CAND-0132 entry — source discovery-model.md
                         §7; ranking types; F9-OQ2 open; the 2026-11-11
                         authority reconciliation recording the
                         confirmed title and the co-equal subscription
                         delivery/notification mandate)
                       - ECOS-F-02-adr-clustering.md
                       - ECOS-F-03-adr-dependency-graph.md
                       - ECOS-F-04-adr-authoring-backlog.md
                         (Wave 7 split — ranking strategies split from
                         CAND-0130 to CAND-0132)
                       - ECOS-F-05-architectural-understanding-review.md

Primary source         .fugue/history/ECOS-ecosystem-expansion/
                       ECOS-F/shared-understanding/discovery-model.md
                       (F:9 — §7 Ranking Strategies, §8 Results, §9
                       Materialisation, §17 Traversal, §18 Collections,
                       §19 Provenance, §20 Storage, §21 Understanding;
                       F:9.3, F:9.5–F:9.7, F:9.10; Open Questions
                       F9-OQ1–OQ5; Future Concerns F9-FC1–FC8;
                       load-bearing passages verified during review,
                       including the F:9.3 strategy-driven principle,
                       the candidate strategy structure, the nine
                       candidate ranking types, the F9-OQ2 wording and
                       the F9-FC2 recommendation sources. Verified
                       absence: no subscription or notification
                       material exists in the source — the subscription
                       contracts originate in the ratified corpus, and
                       the candidate cites them accordingly)

Ratified corpus        docs/adr/ADR-0115 … ADR-0127 (consumed by
                       reference; ADR-0126 Determinations 2, 3, 4, 7,
                       9 and 10 and ADR-0127 Determinations 5, 6 and 9
                       verified against the candidate's consumption
                       claims, including the eight goal types, the
                       nine ranking input surfaces, the five
                       provenance classes, the Activation State
                       Ranking Strategy field, the context/ranking
                       weighting boundary and both subscription
                       consumption contracts. The ADR-0127 authority
                       disposition's O-3 reconciliation — register
                       title confirmed authoritative, dual mandate
                       co-equal — is reflected in the candidate's
                       Status block and provenance)
```

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement is precise and bounded: five numbered concerns,
each traceable to a commission outcome, a ratified routing (F9-OQ2,
F9-FC2 remainder, the ADR-0127 ranking-consumption and subscription
contracts) or a source finding. Importance is demonstrated concretely
— ranking strategies cannot be authored or composed, recommendation
is an unbounded label, and the subscription contracts ratified by
ADR-0126/0127 have no implementation surface. The dual mandate is
stated as a problem, not assumed away.

### Q-02 Context Sufficiency — 5 / 5

The Context section restates the ratified baseline (ADR-0115…0127)
with the exact invariants this ADR consumes: the canonical pipeline,
Ranking Position = Ordering Fact, the eight goal types, the nine
input surfaces, the context-weighting boundary and both subscription
contracts. A future maintainer needs no oral knowledge: every term is
either defined here or carries its owning ADR. The authority
reconciliation (title, dual mandate) is explained, not merely cited.

### Q-03 Alternatives Assessment — 5 / 5

Six options; five rejected with specific reasons tied to ratified
doctrine (OC-1 to F:9.3, OC-2 to the ADR-0127 bounding-the-space
distinction, OC-3 to the ordering-fact doctrine, OC-4 to ADR-0124's
instrument set, OC-5 to Membership ≠ Ownership). The rejected options
are genuine architectural competitors, not strawmen — OC-5 in
particular is a plausible design a competent architect might reach
for, and its rejection is argued from the Collection model rather
than asserted.

### Q-04 Decision Justification — 5 / 5

The reasoning chain is complete and auditable: Decision Drivers D-1…D-9
map to determinations; each determination opens from its source
obligation and closes with its boundary. The F9-OQ2 resolution is
derived, not declared — the three composition modes follow from the
strategy-driven principle plus the closed-candidate-set discipline,
with composition rules R-1…R-5 and override boundaries stated
explicitly. The context-consumption treatment is derived from the
ADR-0127 contract rather than invented.

### Q-05 Consequence Awareness — 5 / 5

Benefits, five trade-offs, three costs and six risks, all
substantive. T-4 (no tenth input surface for context signals) and
T-5 (subscriptions weaker than collections for interest aggregation)
are genuine surrenders, not disguised benefits. R-2 (popularity
drift) and R-3 (subscription sprawl) are operational failure modes
the ADR names with their containment and their remaining exposure —
including the honest admission that volume governance is deferred to
CAND-0144.

### Q-06 Architectural Soundness — 5 / 5

The decision directly solves the stated problem at responsibility
grade without redefining any ratified construct. The pipeline
position of ranking (after candidate construction, before the
Understanding Input handoff; ordering never filtering) is stated
precisely and is consistent with the ADR-0126 monotonic-narrowing
doctrine. The subscription model expresses interest through
discovery semantics exactly as the ratified contracts require, and
the notification contract is visibility-evaluated and fail-closed at
delivery time — the correct consumption of ADR-0124's independent
visibility axis.

### Q-07 Evidence Quality — 5 / 5

Every load-bearing claim cites its source by locator, and the review
verified the citations against the sources: the eight goal types
(Find, Explore, Traverse, Recommend, Recall, Subscribe, Investigate,
Expand), the nine input surfaces, the five provenance classes, the
Activation State Ranking Strategy field, the F:9.3 wording and both
subscription contracts. The review also verified the load-bearing
absence the candidate relies on: the raw source contains no
subscription or notification material, so all subscription semantics
correctly originate from the ratified corpus rather than being
improvised from thin air.

### Q-08 Future Maintainability — 4 / 5

Strong overall: every determination is structured, every boundary is
restated where it is consumed, and revisit conditions are explicit
(F-4 amendment path, R-1 failure mode, F9-FC2 closure terms). One
reduction: the draft originally left subscription stewardship
ownership undefined — Determination 6 referenced a "stewardship act"
without defining who stewards a subscription, and the Determination 8
Subscription structure carried no stewardship responsibility while
the Ranking Strategy structure carried registry governance
(F-1 below). Remediated during authoring before review close.

### Q-09 Traceability — 5 / 5

Fully traceable in both directions. Every determination cites its
routing obligation and owning ADR; the Determination 10 disposition
table accounts for all five source open questions and all eight
future concerns plus the two ADR-0125-routed items, matching the
ADR-0126 Determination 10 record item for item. The boundary
preservation record covers all twelve ratified ADRs with the specific
invariant each contributes.

### Q-10 Governance Independence — 5 / 5

The argument stands on the architecture alone. The registry
disciplines, visibility doctrine and pipeline constraints are
explained in terms of their architectural content, not their process
origin. Removing the provenance block would leave a complete,
self-sufficient ADR. The dual mandate is justified architecturally
(the two contracts are independent), not by authority fiat.

## Total Score

```text
Q-01  5   Q-06  5
Q-02  5   Q-07  5
Q-03  5   Q-08  4
Q-04  5   Q-09  5
Q-05  5   Q-10  5

Total: 49 / 50 — PASS (Strong ADR)
```

## Strength Assessment

```text
S-1  The composition resolution (Determination 3) is the
     centrepiece: three declared modes with mandatory tie-
     breaking, declared precedence, closed-candidate-set
     discipline and provenance-complete composition — F9-OQ2
     resolved without a single new execution semantic.
S-2  The weighting boundary is enforced at three separate
     determination points (D-2 inputs, D-3 rules, D-5
     restatement), making silent collapse of the ADR-0127
     distinction structurally difficult.
S-3  The subscription model is expressed strictly through
     discovery semantics and the notification contract is
     delivery-time, fail-closed and content-free on denial —
     the correct consumption of the independent visibility
     axis.
S-4  The candidate honestly reports what the source does not
     contain (no subscription material) and authors those
     contracts from the ratified corpus instead, keeping
     provenance clean.
S-5  The Determination 10 disposition table reconciles every
     inherited item with the ADR-0126/0127 records and adds
     no unowned questions.
```

## Evidence Assessment

Evidence is comprehensive and correctly classified by citation. All
spot-checked citations verified (goal types, input surfaces,
provenance classes, activation-state structure, weighting boundary
wording, both subscription contracts, F:9.3, F9-OQ2 and F9-FC2
wording). No speculation presented as fact; no unattributed
architectural claims found. The one load-bearing negative claim —
the absence of subscription material in the source — was verified
during review.

## Risk Assessment

The ADR's risk register is honest and well-contained. Two items
deserve readiness-stage attention rather than remediation:

```text
R-2 (popularity drift) — the architectural defences are
     sound; the residual risk is consumer behaviour, which
     the ADR correctly routes to operational obligation.
R-5 (delivery-time visibility evaluation cost) — the
     architecture requires V-1 unconditionally; the ADR
     correctly refuses to weaken it and routes optimisation
     to CAND-0144. Readiness review should confirm CAND-0144's
     contract is sufficient to carry this obligation.
```

## Missing Alternatives Assessment

No material gaps. Two neighbouring options were considered and
correctly folded rather than omitted:

```text
M-1  Session-scoped strategy configuration (the Activation
     State Ranking Strategy field as a configuration channel)
     is treated inside Determination 5 rather than as a
     standalone option; its treatment there is adequate and
     boundary-consistent.
M-2  A tenth context-derived input surface was considered and
     explicitly declined (T-4, F-4) with the amendment path
     recorded — the correct disposition for a boundary change.
```

## Reproducibility Assessment (DR-01)

**PASS.** A competent architect working from this ADR and its cited
evidence would reconstruct the same decision: the problem's five
concerns are derived from named routed obligations; the selected
option follows from the strategy-driven principle, the ordering-fact
doctrine and the subscription contracts; the composition modes follow
from the closed-candidate-set discipline; the rejection reasons
follow from ratified doctrine with locators. The one input beyond
the ADR — the authority reconciliation confirming the dual mandate —
is recorded in the candidate's own Status block and provenance, so
the reconstruction does not depend on oral knowledge.

## Anti-Pattern Register

```text
AP-01  Solution Looking For Problem   not found — the decision
                                      traces to five bounded,
                                      routed concerns
AP-02  Single Option ADR              not found — six options, five
                                      genuine rejections
AP-03  No Trade-Off Analysis          not found — trade-offs stated
                                      per option and per decision
AP-04  Benefits Only                  not found — costs, risks and
                                      surrenders are explicit
AP-05  Appeal To Authority            not found — justification is
                                      architectural, with locator
                                      citations
AP-06  Architectural Vagueness        not found — every construct
                                      carries a responsibility-grade
                                      structure
AP-07  No Consequence Analysis        not found — Benefits,
                                      Trade-offs, Costs, Risks
AP-08  Missing Evidence               not found — all claims cited
                                      and spot-checked
AP-09  No Revisit Guidance            not found — F-4 amendment
                                      path, R-1 failure mode,
                                      F9-FC2 closure terms
AP-10  Governance As Justification    not found — Fugue/process
                                      references are provenance
                                      metadata, never reasoning
```

## Findings Register

### Minor Findings (1) — remediated during authoring

```text
F-1  Subscription stewardship ownership undefined
     Location:   Determination 6 (lifecycle transitions);
                 Determination 8 (Subscription structure)
     Reason:     the transitions paragraph referenced a
                 "stewardship act" without defining subscription
                 stewardship, and the Subscription structure
                 carried no stewardship responsibility while the
                 Ranking Strategy structure carried registry
                 governance — an asymmetry that left "who may
                 suspend a subscription and under what authority"
                 unanswerable from the ADR alone (Q-08 reduction).
     Remediation: Determination 6 now ratifies subscription
                 stewardship explicitly — the subscriber owns the
                 subscription; transitions are subscriber or
                 requester-class delegate acts under ADR-0124
                 identity-based attribution; oversight is bounded
                 by requester-class governance and never grants
                 authority over delivery content; registry
                 stewardship applies to strategies and goals, not
                 subscriptions. The Determination 8 Subscription
                 structure now carries the Stewardship
                 responsibility. Verified consistent with
                 ADR-0124 identity-based attribution and the
                 ADR-0119/0123 registry pattern.
```

### Observations (3) — recorded, non-blocking

```text
O-1  The Notification Contract carries no lifecycle states of its
     own; delivery attempts, denials and failures are handled as
     audit records per Determination 7. This is coherent —
     notifications are records, not processes — but persistence
     consumers (CAND-0143) should note that notification state is
     lineage-derived rather than enumerated.

O-2  The ninth input surface ("Hybrid") is a composition class
     rather than an input reading; the candidate resolves this
     correctly in Determination 3 (Hybrid is a Composition Model
     mode, not a surface a strategy reads). Reviewers of successor
     ADRs should not mistake the nine-surface list for nine
     independently readable inputs.

O-3  Subscription volume governance is acknowledged as deferred to
     CAND-0144 (R-3); the ADR provides lifecycle states and
     admissibility bounds but no rate or quota semantics. This is
     the correct boundary; readiness review should confirm
     CAND-0144's contract acknowledges the obligation.
```

## Improvement Recommendations

```text
I-1  (F-1 — applied) Subscription stewardship now explicitly
     ratified; no further action.
I-2  No outstanding recommendations. The ADR is ready for
     readiness determination as-is.
```

## Readiness Recommendation

```text
Total Score:      49 / 50 — PASS
DR-01:            PASS
Anti-Patterns:    none (AP-01…AP-10 checked, none found)
Critical:         none
Major:            none
Minor:            one (F-1), remediated during authoring before
                  review close; no outstanding remediation
Recommendation:   READY

Quality review is complete. Readiness determination is excluded from
this commission and remains the next stage's responsibility.
```
