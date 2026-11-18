# ADR Quality Review — CAND-0136 Discovery Analytics Model

**Candidate reviewed:** CAND-0136 — Discovery Analytics Model
(`.fugue/work/adr-candidates/CAND-0136-discovery-analytics-model.md`)
**Review date:** 2026-11-11
**Reviewer role:** ADR Quality Review (ECOS-F method)

## Inputs Consumed

```text
Candidate ADR          .fugue/work/adr-candidates/
                       CAND-0136-discovery-analytics-model.md
                       (read in full)

Architecture Analysis  the reviewed ECOS-F extraction package
Package                fulfils the analysis-package role for this
                       commission (established programme precedent):
                       - .fugue/work/adr-extraction/
                         ECOS-F-01-adr-candidate-register.md
                         (Group DF CAND-0136 entry — "Placement Policy
                         Framework (Hydration, Caching, Replication,
                         Placement)", sourced from
                         distributed-fabric-model.md §F:10.5, §9, §13,
                         §14, §16, with recorded dependencies from
                         CAND-0135 and CAND-0137; the CAND-0145 entry —
                         Operational Governance and Knowledge Health,
                         sourced from operational-model.md §13–14,
                         F:12.12–12.13)
                       - ECOS-F-02-adr-clustering.md
                       - ECOS-F-03-adr-dependency-graph.md
                       - ECOS-F-04-adr-authoring-backlog.md
                       - ECOS-F-05-architectural-understanding-review.md

Primary sources         .fugue/history/ECOS-ecosystem-expansion/
                        ECOS-F/shared-understanding/discovery-model.md
                        (F:9 — the F9-FC5 Future Concerns record read
                        verbatim and verified: "Future support for:
                        Discovery Telemetry / Activation Analysis /
                        Traversal Analytics / Knowledge Heatmaps
                        remains undefined. Deferred."; §17/F:9.5
                        traversal, §18/F:9.6 collections, §19/F:9.10
                        provenance, §20 storage, §21/F:9.7
                        Understanding; Findings F:9.11 Activation
                        Windows, F:9.12 Logical Pruning, F:9.13
                        Physical Pruning — all load-bearing passages
                        verified during review)
                       .fugue/history/ECOS-ecosystem-expansion/
                        ECOS-F/shared-understanding/operational-model.md
                        (F:12.12 Knowledge Health metrics and F:12.13
                        policy-driven AI-assisted lifecycle management
                        verified verbatim — the CAND-0145 boundary
                        material)

Ratified corpus        docs/adr/ADR-0126-discovery-model.md,
                       ADR-0127-discovery-context-model.md,
                       ADR-0128-discovery-ranking-strategy-model.md,
                       ADR-0124-governance-stewardship-model.md,
                       ADR-0116-knowledge-assertion-model.md
                       (consumed by reference; Status boundary
                       paragraphs verified against the candidate's
                       consumption claims — the F9-FC5 unowned status
                       recorded at ADR-0126/0127/0128, the canonical
                       pipeline and five provenance classes, the
                       nine read-only input surfaces with the
                       no-tenth-surface rule and the F-4 amendment
                       path, the ADR-0127 weighting boundary, snapshot
                       Visibility Classes and Full/Partial/Unavailable
                       lineage classes, the four-state subscription
                       lifecycle and notification contract with
                       content-free denial records, the O-3 flag
                       carried to CAND-0144, the Authority Fabric
                       instrument set, and assertion canonicality.
                       The register divergence note in ECOS-F-01 —
                       CAND-0136 under the Group DF placement title
                       with CAND-0135/CAND-0137 dependencies — matches
                       the candidate's reconciliation record)
```

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement is precise and bounded: nine numbered concerns,
each traceable to a commission outcome, a ratified surface or a source
record. Importance is demonstrated concretely — F9-FC5 is an unowned
label any successor could fill with a governance instrument, a
knowledge artefact or a ranking input, and the raw observation
substrate already exists in fragmentary ratified form while the
capability that would observe it does not. The problem is stated as a
gap in the ratified corpus, not as a solution looking for a home.

### Q-02 Context Sufficiency — 5 / 5

The Context section restates the ratified baseline (ADR-0115…0128)
with the exact invariants this ADR consumes: the canonical pipeline,
the five provenance classes, the six-class context family, the
weighting boundary, the nine surfaces with the no-tenth-surface rule,
the subscription lifecycle and the notification contract. Every term
is either defined here or carries its owning ADR. The register
divergence is explained, not merely cited, and the CAND-0145
knowledge-health boundary is stated with its F:12.12–12.13 source
material. A future maintainer needs no oral knowledge.

### Q-03 Alternatives Assessment — 4 / 5

Six options; five rejected with specific reasons tied to ratified
doctrine (OC-1 to the ADR-0124 instrument set, OC-2 to ADR-0116
canonicality, OC-3 to the no-tenth-surface rule, OC-4 to the canonical
pipeline, OC-5 to fail-closed visibility). The rejected options are
genuine architectural competitors, not strawmen — OC-1 and OC-3 are
exactly the temptation an analytics capability creates, and their
rejections are argued, not asserted. One reduction: the
capability-granularity question — four separate analytics capabilities
(telemetry, activation, traversal, heatmaps) versus one unified
capability — is a credible structural competitor that is not examined
as an option; Determination 1 asserts the single capability with
inheritance reasoning (all four disciplines inherit the identity,
source, visibility and governance disciplines) but no option-level
comparison exists (F-2 below).

### Q-04 Decision Justification — 5 / 5

The reasoning chain is complete and auditable: Decision Drivers
D-1…D-10 map to determinations; each determination opens from its
ratified source obligation and closes with its boundary. The
observational-only discipline is derived, not declared — it follows
from the observer/observed separation, the record class defined by
negation against every neighbouring construct, and the Determination 5
feedback prohibition derived from the no-tenth-surface rule plus the
governance instrument set. The V-A…V-D aggregation rules are derived
from the fail-closed visibility doctrine rather than invented. The
routed remainder (DA-FC1) keeps the prohibition honest instead of
pretending it is permanent.

### Q-05 Consequence Awareness — 5 / 5

Four trade-offs, three costs and six risks, all substantive. T-1
(observations only as rich as the corpus already records) and T-3
(deliberately lossier aggregates under divergent visibility) are
genuine surrenders, not disguised benefits. C-3 honestly records the
register reconciliation debt — including the CAND-0135/CAND-0137
dependency re-pointing obligation — rather than treating the re-title
as free. R-1 (tenth-surface pressure), R-2 (re-identification) and R-6
(authority drift via recommendation) are named failure modes with
their containment and their residual exposure.

### Q-06 Architectural Soundness — 5 / 5

The decision directly solves the stated problem at responsibility
grade without redefining any ratified construct. Analytics occupies no
pipeline position and attaches only to ratified observation points;
the record class is defined by negation against every adjacent
artefact class, making silent conversion structurally difficult; the
source boundary (ratified provenance and record surfaces only, with a
provenance-anchoring rule) makes the observational discipline
enforceable by construction; V-C (re-identification through
aggregation is a visibility violation) is the correct architectural
treatment of the characteristic aggregate failure. All boundary
claims verified against the ratified corpus (see Evidence Assessment).

### Q-07 Evidence Quality — 5 / 5

Every load-bearing claim cites its source by locator, and the review
verified the citations against the sources: the F9-FC5 record verbatim
(discovery-model.md Future Concerns register), F:9.5/F:9.10/F:9.11/
F:9.12/F:9.13, F:12.12 and F:12.13 verbatim (operational-model.md),
the ADR-0126/0127/0128/0124/0116 Status boundary paragraphs, the
ECOS-F-01 register entries for CAND-0136 (Group DF title,
CAND-0135/CAND-0137 dependencies) and CAND-0145 (operational-model.md
§13–14), and the ADR-0128 O-3 flag. The load-bearing historical claim
— that F9-FC5 was deferred without an owner at ADR-0126 and
re-confirmed at ADR-0127 and ADR-0128 — is verified in all three
Status paragraphs. No speculation presented as fact; no unattributed
architectural claims found.

### Q-08 Future Maintainability — 4 / 5

Strong overall: every determination is structured, every boundary is
restated where it is consumed, revisit conditions are explicit (the
F-4 amendment path, DA-FC1's claiming requirement, the register
reconciliation triggers in C-3/F-5), and successor inheritance rules
are stated. One reduction: the recurring shorthand "V-A…V-4"
(Determination 8 closing paragraph, Determination 9, the
Determination 10 CAND-0144 contract) conflates the locally ratified
V-A…V-D aggregate rules with ADR-0128's V-1…V-4 delivery-time
visibility evaluation rules; "V-4" is never defined in this candidate
and the span is never declared, so a maintainer must guess whether
the notation covers one rule family or both (F-1 below).

### Q-09 Traceability — 5 / 5

Fully traceable in both directions. The Determination 10 disposition
table accounts for all five source open questions (inherited
resolutions verified against ADR-0126/0127), all eight future concerns
plus the new DA-FC1, each with an explicit class and owner — and
F9-FC5's ownership claim is explicit: "Claimed, Owned and Resolved…
the unowned status recorded at ADR-0126, ADR-0127 and ADR-0128 is
removed by this record." The boundary preservation record covers all
fourteen ratified ADRs with the specific invariant each contributes,
verified against the Status paragraphs. The O-3 and CAND-0145
successor contracts trace to their recorded obligations.

### Q-10 Governance Independence — 5 / 5

The argument stands on the architecture alone. The observer/observed
separation, the negation-defined record class, the source-anchoring
rule and the visibility-intersection discipline for aggregates are
architectural content, not process constructs. Removing the
provenance and commission material would leave a complete,
self-sufficient ADR: the F9-FC5 gap, the observational discipline and
the aggregate safety rules are all justified from ratified semantics.
Register and commission references are provenance metadata, never
reasoning.

## Total Score

```text
Q-01  5   Q-06  5
Q-02  5   Q-07  5
Q-03  4   Q-08  4
Q-04  5   Q-09  5
Q-05  5   Q-10  5

Total: 48 / 50 — PASS (Strong ADR)
```

## Strength Assessment

```text
S-1  The observational-only discipline is enforceable by
     construction: a record class defined by negation, a closed
     may/may-not source table anchored to ratified provenance
     classes (Determination 2), and the provenance-anchoring rule
     ("an observation with no ratified source surface is not
     recorded") close every path by which observation could quietly
     become collection, interpretation or behaviour.

S-2  The V-A…V-D aggregate visibility rules are a genuine
     architectural contribution: composition itself is treated as a
     visibility event, re-identification through aggregation is
     prohibited explicitly (V-C), and aggregate visibility is
     bounded by the intersection of source visibilities evaluated
     at consumption time (V-D) — the correct application of the
     independent visibility axis to derived records.

S-3  The feedback prohibition (Determination 5) is derived rather
     than declared, and its routed remainder DA-FC1 keeps the
     prohibition honest: the F-4 amendment path and the claiming
     requirement are recorded, and the prohibition "stands without
     exception until then".

S-4  Successor contracts are explicit and verified: the CAND-0144
     volume-analytics handoff acknowledges O-3 as consumed-by-
     reference, the CAND-0145 knowledge-health boundary is recorded
     from both sides (analytics never produces vitality scores;
     CAND-0145's definitions are consumed, not redefined), and
     future analytics consumers inherit fixed disciplines.

S-5  The register divergence is handled honestly: the Group DF
     re-title is recorded as an authority reconciliation point in
     the Status block, the displaced placement concern is
     explicitly returned to the register for fresh commissioning
     (F-5) rather than silently orphaned or renumbered, and the
     CAND-0135/CAND-0137 dependency re-pointing obligation is
     recorded in C-3 — all verified against the ECOS-F-01 register
     entries.
```

## Evidence Assessment

Evidence is comprehensive and correctly classified by citation. All
spot-checked citations verified: the F9-FC5 record verbatim; F:9.5,
F:9.10, F:9.11 (Activation Windows), F:9.12 (Logical Pruning) and
F:9.13 (Physical Pruning as an operational concern, governance-gated
per ADR-0127's ratification); F:12.12 (Knowledge Health metrics
including vitality score, decay candidates, relationship density,
connectivity) and F:12.13 (AI-assisted archival recommendation where
explicitly authorised) verbatim; the five ratified Status boundary
paragraphs confirm every consumption claim, including the three-record
F9-FC5 unowned status, the nine surfaces with the F-4 amendment path,
the weighting boundary, the notification contract with content-free
denial records, the O-3 flag, and assertion canonicality. The register
entries for CAND-0136 (Group DF placement title, dependencies from
CAND-0135 and CAND-0137) and CAND-0145 match the candidate's
reconciliation and boundary records. No unattributed architectural
claims found.

## Risk Assessment

The ADR's risk register is honest and well-contained. Items deserving
readiness-stage attention rather than remediation:

```text
R-1 (tenth-surface pressure) — heat and activation density are
     exactly the shapes ranking strategies want; the architectural
     defences (Determination 5, F-4 path, DA-FC1) are sound; the
     residual risk is successor behaviour. Readiness review should
     confirm successor commissioning directions carry the
     claiming requirement.

R-2 (re-identification) — V-C and the fail-closed narrowing are the
     structural defences; consumer education is correctly routed
     to operational obligation.

R-5 (observational load) — the ADR correctly refuses to weaken the
     fail-closed disciplines for cost and routes sizing to
     CAND-0144; readiness review should confirm CAND-0144's
     commissioning acknowledges both the O-3 flag and the
     observational load contract.
```

The single-lattice assumption is correctly fenced (F9-FC4 routing,
F-6).

## Missing Alternatives Assessment

One structural alternative was not examined at option grade:

```text
M-1  Four separate analytics capabilities (one per F9-FC5
     discipline) versus the single unified capability selected.
     Determination 1 asserts the unified capability with
     inheritance reasoning, and the unified form is defensible —
     a single record class and shared source boundary prevent
     fourfold sprawl — but the alternative shapes the record
     surface, the stewardship posture and successor inheritance
     and deserved option-level treatment (F-2).
```

No other material gaps. The dangerous competitors (governance
instrument, knowledge artefact, ranking surface, inline coupling,
unbounded observation) are all examined and rejected on ratified
doctrine; "analytics as Understanding" is foreclosed by ADR-0123's
execution semantics and correctly recorded in the negation tables.

## Reproducibility Assessment (DR-01)

**PASS.** A competent architect working from this ADR and its cited
evidence would reconstruct the same decision: the nine concerns are
derived from the F9-FC5 record and the ratified observation surfaces;
the selected option follows from the observer/observed separation,
fail-closed visibility, assertion canonicality and the
no-tenth-surface rule; each rejection follows from ratified doctrine
with locators; the aggregation rules follow from the independent
visibility axis. The two inputs beyond the ADR's body — the Wave 8
Commissioning Plan authority act and the Group DF re-title — are both
recorded in the candidate's own Status block and provenance, so the
reconstruction does not depend on oral knowledge. DA-FC1's venue is
undetermined at authoring time, but that is a deferred concern's
forward routing, not information needed to reconstruct the decision.

## Anti-Pattern Register

```text
AP-01  Solution Looking For Problem   not found — the decision
                                      traces to nine bounded,
                                      sourced concerns
AP-02  Single Option ADR              not found — six options, five
                                      genuine rejections (the
                                      capability-granularity gap is
                                      recorded as F-2, not an
                                      AP-02 instance)
AP-03  No Trade-Off Analysis          not found — trade-offs stated
                                      per option and per decision
AP-04  Benefits Only                  not found — costs, risks and
                                      surrenders are explicit
AP-05  Appeal To Authority            not found — justification is
                                      architectural, with locator
                                      citations
AP-06  Architectural Vagueness        not found — every construct
                                      carries a responsibility-grade
                                      structure; the V-A…V-4
                                      shorthand is a notation defect
                                      (F-1), not decision vagueness
AP-07  No Consequence Analysis        not found — Benefits,
                                      Trade-offs, Costs, Risks
AP-08  Missing Evidence               not found — all claims cited
                                      and verified against sources
AP-09  No Revisit Guidance            not found — F-4 amendment path,
                                      DA-FC1 claiming requirement,
                                      register reconciliation
                                      triggers, single-lattice fence
AP-10  Governance As Justification    not found — Fugue/process
                                      references are provenance
                                      metadata, never reasoning
```

## Findings Register

### Minor Findings (2)

```text
F-1  Undefined "V-A…V-4" shorthand conflates two rule families
     Location:   Determination 8 closing paragraph ("The V-A…V-4
                 discipline treats that composition itself as a
                 visibility event"); Determination 9 ("an aggregate
                 is never more visible than its sources (V-A…V-4)");
                 Determination 10 CAND-0144 contract ("the fail-
                 closed visibility discipline (V-A…V-4,
                 Determination 9)")
     Reason:     the aggregate rules ratified herein are V-A…V-D
                 (Determination 8); the V-1…V-4 rules are
                 ADR-0128's delivery-time visibility evaluation and
                 are never defined in this candidate. The span
                 notation is never declared, so a maintainer cannot
                 determine whether "V-A…V-4" means the local rules,
                 the ADR-0128 rules, or the union of both (Q-08
                 reduction).
     Improvement: either replace each occurrence with the explicit
                 form "V-A…V-D (herein) and V-1…V-4 (ADR-0128)" or
                 add one defining sentence at the close of
                 Determination 8 declaring the shorthand and its
                 span. Editorial; no architectural change.

F-2  Capability-granularity alternative not examined at option grade
     Location:   Determination 1 ("No discipline is a separate
                 capability; all four inherit the identity, source,
                 visibility and governance disciplines ratified
                 herein"); Options Considered (OC-1…OC-6)
     Reason:     the single-unified-capability decision is
                 architecturally load-bearing — it fixes one record
                 class, one source boundary, one stewardship posture
                 and the successor inheritance rule — but the
                 credible structural competitor (four separate
                 analytics capabilities, one per F9-FC5 discipline)
                 is neither listed as an option nor rejected with
                 recorded reasoning; the inheritance sentence
                 asserts the reason without weighing the
                 alternative (Q-03 reduction).
     Improvement: either add OC-7 "Four Disciplines As Separate
                 Capabilities" with an explicit rejection (shared
                 identity/source/visibility disciplines, a single
                 record class prevents fourfold record-class sprawl,
                 four capabilities would re-invite the OC-1/OC-3
                 leaks per discipline), or expand the Determination 1
                 capability-identity paragraph to record the
                 alternative and the architectural reason for the
                 unified form.
```

### Observations (3) — recorded, non-blocking

```text
O-1  DA-FC1's venue is undetermined at authoring time ("venue
     assigned at the next register reconciliation"). The owner is
     explicit (the ECOS-F Architecture Authority), the claiming
     requirement and the F-4 path are recorded, and the feedback
     prohibition stands until then — the disposition is honest, but
     the register reconciliation act should assign the venue
     promptly so the deferred concern does not linger without a
     concrete destination.

O-2  The register divergence handling is complete and verified: the
     ECOS-F-01 register genuinely carries CAND-0136 under the Group
     DF placement title with recorded dependencies from CAND-0135
     ("placement interplay") and CAND-0137 ("placement of
     re-evaluation"), so the C-3/F-5 re-pointing obligation is real
     and correctly carried. Readiness review should confirm the
     reconciliation act covers both dependencies and the return of
     the placement concern to the register.

O-3  The Determination 4 citation "governance-gated operational
     concern (F:9.13)" for physical pruning is accurate as
     ratified — F:9.13 records physical pruning as operational, and
     the governance gating was ratified at ADR-0127 (Determination
     8 lifecycle retirement; boundary record) — but the candidate
     cites only F:9.13; a maintainer tracing the "governance-gated"
     qualifier must find ADR-0127 independently. Consider citing
     both in any future revision.
```

## Improvement Recommendations

```text
I-1  (F-1) Declare the V-A…V-4 shorthand or replace it with the
     explicit dual form at its three occurrences. Editorial; no
     boundary change.
I-2  (F-2) Add the capability-granularity option (OC-7) with
     recorded rejection reasoning, or record the alternative and
     its architectural reason inside Determination 1's
     capability-identity paragraph. Structural addition; no
     boundary change.
I-3  (O-3) On any future revision of Determination 4, cite
     ADR-0127 alongside F:9.13 for the governance-gated qualifier
     on physical pruning.
```

No Critical or Major findings. No ratified boundary is redefined
anywhere in the candidate; both Minor findings are presentational or
completeness gaps, not architectural defects.

## Readiness Recommendation

```text
Total Score:      48 / 50 — PASS (Strong ADR)
DR-01:            PASS
Anti-Patterns:    none (AP-01…AP-10 checked, none found)
Critical:         none
Major:            none
Minor:            two (F-1 notation, F-2 missing option-grade
                  treatment of the capability-granularity
                  alternative) — neither is boundary-breaking;
                  remediation paths recorded
Recommendation:   READY

The F9-FC5 ownership claim is explicit and complete (Status,
Context, D-1, Determination 10), the register divergence is recorded
as an authority reconciliation point without silent renumbering, and
every ratified boundary consumption claim was verified against the
corpus. Quality review is complete; readiness determination is
excluded from this commission and remains the next stage's
responsibility.
```

---

## Remediation Record (2026-11-11 — author side)

Recorded by the author following review completion; the reviewer's
findings and verdict above are unchanged. Both minor findings are
remediated in the candidate under the established ECOS-F remediation
discipline.

```text
F-1    Minor   The shorthand "V-A…V-4" was used before any declaration.
               Remediated: declared at first use in the Determination 8
               re-identification discussion — the shorthand denotes,
               jointly, the four aggregate disciplines of this ADR
               (V-A…V-D, Determination 8) and the four delivery-time
               visibility rules V-1…V-4 ratified by ADR-0128, together
               forming the composite fail-closed visibility discipline.
               Later occurrences resolve against the declaration.

F-2    Minor   Determination 1 omitted a capability-granularity
               alternative. Remediated: an explicit alternative now
               considers decomposing analytics into four separate
               capabilities (one per F9-FC5 discipline) and rejects it —
               the four disciplines share one identity, source model,
               visibility posture and governance posture; splitting them
               adds registry, stewardship and successor-contract
               surfaces without architectural gain. A single analytics
               concern with four disciplines is ratified instead.
```

```text
Effective recommendation   READY
Conditions                 none required
Outstanding remediation    none
Blocking findings          none
```

Quality review is complete with both minor findings remediated. The
candidate is ready for readiness determination.

