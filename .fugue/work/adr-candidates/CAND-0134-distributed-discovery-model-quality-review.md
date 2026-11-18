# ADR Quality Review — CAND-0134 Distributed Discovery Model

**Candidate reviewed:** CAND-0134 — Distributed Discovery Model
(`.fugue/work/adr-candidates/CAND-0134-distributed-discovery-model.md`)
**Review date:** 2026-11-11
**Reviewer role:** ADR Quality Review (ECOS-F method)

## Inputs Consumed

```text
Candidate ADR          .fugue/work/adr-candidates/
                       CAND-0134-distributed-discovery-model.md
                       (read in full)

Architecture Analysis  the reviewed ECOS-F extraction package
Package                fulfils the analysis-package role for this
                       commission (established programme precedent):
                       - .fugue/work/adr-extraction/
                         ECOS-F-01-adr-candidate-register.md
                         (CAND-0134 entry — Group DF, titled
                         "Distributed Fabric Foundations", source
                         distributed-fabric-model.md §1–6, §8, §10–12;
                         the register still carries the pre-recommission
                         title, Group DF chain 0134→0135→0136→0137, and
                         the sibling CAND-0135 entry "Node and Mesh
                         Membership Model")
                       - ECOS-F-02-adr-clustering.md (§2.9 discovery
                         model/context/ranking KEEP INDEPENDENT; §2.15
                         node/mesh membership MERGE → CAND-0135;
                         placement framework MERGE → CAND-0136)
                       - ECOS-F-03-adr-dependency-graph.md
                         (pre-recommissioning graph: CAND-0134 blocked
                         by 0117/0126; CAND-0135 blocked by 0134)
                       - ECOS-F-04-adr-authoring-backlog.md
                         (Wave 8 — Distributed Fabric:
                         CAND-0134/0135/0136/0137, pre-recommissioning
                         titles and dependencies)
                       - ECOS-F-05-architectural-understanding-review.md

Primary sources        .fugue/history/ECOS-ecosystem-expansion/
                       ECOS-F/shared-understanding/discovery-model.md
                       (F:9 — F9-FC4 verified verbatim ("Distributed
                       Discovery Execution … remains outside current
                       scope. Deferred to Distributed Fabric
                       discussions."); §17 Traversal Behaviour
                       (new Assertions/Relationships/Engrams/Collections
                       per traversal operation) and F:9.5 verified;
                       §18/F:9.6, §19, §20 (storage hierarchy, user
                       namespace, materialised-discovery principle),
                       §21/F:9.7 verified)

                       .fugue/history/ECOS-ecosystem-expansion/
                       ECOS-F/shared-understanding/distributed-fabric-model.md
                       (F:10 — §5 five Minimum Capability Definitions
                       with Discovery's five provisions verified;
                       F:10.2, F:10.3 (nodes author, do not exclusively
                       own), F:10.10 (topology-agnosticism, semantic
                       invariance), F:10.12 (global addressability,
                       cache list incl. Discovery Sessions, Activation
                       Chains, Snapshots), F:10.13 (partial failure,
                       Chorais suspend/restart, replay preference),
                       F:10.14 (Discovery placement, multiple
                       instances, deployment independence), F:10.20
                       (placement neutrality, semantic partitions) —
                       all locator citations verified against the
                       source text. Verified status: F:10 is NOT
                       ratified corpus; the candidate consumes it as
                       source material only)

Ratified corpus        docs/adr/ADR-0115 … ADR-0128 (consumed by
                       reference; boundary paragraphs verified against
                       the candidate's consumption claims: ADR-0126
                       Status successor boundary — Discovery identity,
                       canonical pipeline, monotonic narrowing,
                       fail-closed denial, five provenance classes,
                       nine surfaces, multi-collection semantics;
                       ADR-0127 Status — context identity, six-class
                       family, immutable states, weighting boundary,
                       four snapshot Visibility Classes, lineage
                       classes; ADR-0128 Status — ranking identity,
                       six negations, post-candidate position, no-
                       tenth-surface rule, three composition modes,
                       subscription stewardship and lifecycle,
                       notification contract; ADR-0124 Status —
                       Authority Fabric, four instruments, CAND-0134
                       named as governance successor; ADR-0125 Status
                       — Collection identity, Membership ≠ Ownership;
                       ADR-0126 Determination 9 — CAND-0139 = Visibility
                       Model contract; ADR-0126 Determination 10 —
                       F9-FC3/F9-FC4 dispositions with named venues)
```

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement is precise and bounded: six numbered concerns, each
mapping to a commission outcome, and each traceable to a ratified gap —
ADR-0126's explicit single-logical-Lattice assumption, the F9-FC4 deferral
(quoted verbatim with source locator), and the absence of any ratified
answer for how ratified discovery semantics execute across nodes without
semantic change. Importance is demonstrated concretely: nodes cannot know
what discovery work is theirs, candidate sets could silently fragment or
widen, ranking could become placement-dependent, and four named successors
would have no foundation to author against.

### Q-02 Context Sufficiency — 5 / 5

The Context section restates the ratified baseline (ADR-0115…0128) with
the exact invariants this ADR consumes, explains ADR-0126's
single-logical-Lattice assumption and its provenance, states F:10's
unratified status and its consumption posture in plain terms, and explains
the register divergence rather than merely citing it. A future maintainer
needs no oral knowledge: every term is either defined here or carries its
owning ADR.

### Q-03 Alternatives Assessment — 5 / 5

Six options; five rejected with specific reasons tied to ratified doctrine
(OC-1 to the F:10.14 deployment posture and the availability model; OC-2
to placement neutrality and the ownership prohibition; OC-3 to the
pipeline and post-candidate ranking position; OC-4 to implementation
neutrality and the fail-closed per-request discipline; OC-5 to ADR-0124's
delegation prohibition). The rejected options are genuine architectural
competitors a competent architect might reach for — OC-3 and OC-4 in
particular are the natural distributed-systems reflexes — and their
rejections are argued, not asserted.

### Q-04 Decision Justification — 5 / 5

The reasoning chain is complete and auditable: Decision Drivers DD-1…DD-10
map to determinations; each determination opens from its source obligation
and closes with a negation list and a consumed-not-redefined restatement.
The F9-FC4 resolution is derived, not declared: execution-scope
partitioning follows from capability participation plus semantic
invariance, one-logical-candidate-set follows from the union discipline
over requester-visible contributions under global monotonic narrowing, and
placement-independent ordering facts follow from Ranking Position =
Ordering Fact taken seriously under distribution.

### Q-05 Consequence Awareness — 5 / 5

Benefits, five trade-offs, three costs and six risks, all substantive.
T-1 (a class of ranking optimisation deliberately made architecturally
unavailable), T-3 (subset completion silently omits
available-elsewhere knowledge; consumers must read provenance) and T-4
(availability traded for correctness at the visibility boundary) are
genuine surrenders, not disguised benefits. T-5 and R-6 honestly expose
the dependency on an unratified foundation with the re-examination trigger
named. C-3 records the register-reconciliation cost of the candidate's
own commissioning — rare honesty.

### Q-06 Architectural Soundness — 5 / 5

The decision directly solves the stated problem at responsibility grade
without redefining any ratified construct. The partitioning-as-execution-
scope model preserves the single-logical-fabric doctrine structurally
(partitions are nameable by nothing — not domain, ownership, visibility,
collection or stage). The degenerate single-node case reduces exactly to
ADR-0126. Subset completion is safe by a correct argument ("no absent node
was ever a source of visibility") rather than by optimism, and
unavailability is firewalled from both denial and grant. Placement-
independence of ordering facts is the right architectural answer to
distributed ranking, and it renders assembly locality semantically
irrelevant rather than pretending assembly does not happen.

### Q-07 Evidence Quality — 4 / 5

Every load-bearing claim cites a locator, and the review verified the
citations against the sources: the F9-FC4 verbatim wording, §17 traversal
behaviour, F:9.5, F:9.6, §19, §20 (hierarchy, user namespace,
materialised-discovery principle), the five Minimum Capability
Definitions with Discovery's five provisions, F:10.2, F:10.3, F:10.10,
F:10.12 (including the cache list), F:10.13 (including the Chorais
integration posture), F:10.14 and F:10.20. All ratified-corpus boundary
claims verified against ADR-0124/0125/0126/0127/0128 Status paragraphs.
One reduction: a defective locator in Determination 7 — "exchange
(CAND-0139, F9-FC3)" — contradicts the candidate's own Determination 10
routing of F9-FC3 to CAND-0135 and ADR-0126 Determination 9's contract
that CAND-0139 owns visibility policy mechanics (F-1 below).

### Q-08 Future Maintainability — 5 / 5

Every determination is structured (definition block, prose, negation
list, consumed-not-redefined close), every boundary is restated where it
is consumed, and revisit conditions are explicit: the F-3 divergence
re-examination trigger tied to named determinations, the F-6
sixth-provenance-class amendment path, the F9-FC4 reopening condition,
the R-1/R-2/R-4 watch items with named operational controls, and named
owners for both new deferred concerns. The F:10 boundary-preservation row
makes the source-material status permanently visible inside the record.

### Q-09 Traceability — 5 / 5

Fully traceable in both directions. The Determination 10 disposition
table accounts for all five inherited open questions and all eight
inherited future concerns — matching the ADR-0126/0127/0128 records item
for item — and adds two new concerns (F9-FC9, F9-FC10) with named owners.
The boundary preservation record covers all fourteen consumed records
(ADR-0115…0128 plus F:10) with the specific invariant each contributes.
The register divergence is recorded as an authority reconciliation point
without silently renumbering or redefining the prior Group DF entry.
(The F-1 locator defect is recorded under Q-07 and the findings register;
it is a citation error, not a missing trace.)

### Q-10 Governance Independence — 5 / 5

The argument stands on the architecture alone: capability-participation
partitioning, semantic invariance, requester-relative visibility
invariance, fail-closed denial propagation and placement-independent
ordering are all justified from the ratified architectural content, with
locators — never from who commissioned or ratified what. The commission
and register references are quarantined in the provenance block and
Status as provenance metadata; removing them leaves a complete,
self-sufficient ADR.

## Total Score

```text
Q-01  5   Q-06  5
Q-02  5   Q-07  4
Q-03  5   Q-08  5
Q-04  5   Q-09  5
Q-05  5   Q-10  5

Total: 49 / 50 — PASS (Strong ADR)
```

## Strength Assessment

```text
S-1  The partitioning model (Determination 1) is the centrepiece:
     execution scopes keyed to capability participation, with partition
     identity defined as (operation, participation) so that partitions
     have no independent existence to drift into ownership, visibility
     or semantic boundaries. The negation list makes the F:10.20
     failure mode structurally difficult, not merely prohibited.

S-2  Semantic invariance is enforced by reduction: the degenerate
     single-node case must equal ADR-0126 exactly, giving the whole
     distributed model a falsifiable anchor.

S-3  Subset completion is made safe by construction with a correct
     safety argument — absence cannot widen visibility, unavailability
     is never laundered into denial or grant, filters never run
     unfiltered, and degraded results are provenance-complete. This is
     the hardest part of distributed discovery and it is handled at
     architectural grade.

S-4  Placement-independent ordering facts resolve distributed ranking
     without fragmenting ADR-0128 doctrine — and deliberately forbid
     per-node partial-ranking merges, removing the entire class of
     placement-dependent ordering defects rather than regulating it.

S-5  The F:10 treatment is exemplary discipline: consumed by reference,
     never ratified or redefined, with the dependency on the forthcoming
     Distributed Fabric Foundations ADR recorded in three places
     (provenance, Determination 2, Determination 10) and a named
     re-examination trigger (Determinations 1, 2 and 8) if that
     ratification diverges.

S-6  The register divergence (Group DF "Distributed Fabric Foundations"
     re-title) is recorded as an authority reconciliation point in both
     provenance and Status — the prior entry is neither silently
     renumbered nor redefined, and the reconciliation work is carried
     as a cost (C-3) and follow-on (F-2).
```

## Evidence Assessment

Evidence is comprehensive and correctly classified by locator. All
spot-checked citations verified against the F:9 and F:10 sources and the
ratified corpus, including the F9-FC4 verbatim wording, the five Minimum
Capability Definitions, the F:10.12 cache list, the F:10.13 Chorais
integration posture and the F:10.20 semantic-partition prohibition. The
verified status of F:10 as unratified source material is consistently
maintained across the provenance block, Determinations 1, 2 and 8, the
boundary preservation record and Non-Goals. One defective locator found
(Determination 7, "exchange (CAND-0139, F9-FC3)" — see F-1); no
speculation presented as fact; no unattributed architectural claims.

## Risk Assessment

The risk register is honest and well-contained. Items deserving
readiness-stage attention rather than remediation:

```text
R-6 (foundation dependency) — the ADR consumes unratified F:10
     doctrine with an explicit dependency and named re-examination
     triggers. Readiness review should confirm the forthcoming
     Distributed Fabric Foundations ADR commissioning actually carries
     F9-FC9 (capability advertisement granularity), which this ADR
     assigns to it.

R-2 (enforcement divergence) — requester-relative invariance requires
     evaluation against current governance state at every contributing
     node; how policy currency is achieved across nodes is mechanics,
     correctly behind contracts and routed to CAND-0144 (without
     redefining it). Readiness review should confirm CAND-0144's
     commissioning acknowledges the enforcement-consistency obligation.

R-4 (suspension accumulation) — the failure mode is named with its
     owner (CAND-0144, O-5); the residual exposure is operational and
     correctly left there.
```

## Missing Alternatives Assessment

No material gaps. Three neighbouring options were considered and
correctly folded rather than omitted:

```text
M-1  Local-first discovery with escalation to the mesh (edge-and-core
     posture) is a topology/deployment choice, not a semantic model;
     the ADR correctly declares topology operational and
     semantics-invariant (DD-4, Determination 2), so the option is
     subsumed rather than strawmanned.

M-2  Event-driven discovery over materialised result streams is covered
     twice over: OC-4's precomputed-candidate-space rejection and the
     ADR-0128 subscription doctrine consumed unchanged in
     Determination 6.

M-3  Quorum/consistency models for cross-node visibility policy state
     are mechanics behind the Determination 5 contract ("evaluation
     against current governance state"); the ADR fixes the semantic
     requirement and routes consistency operationally (R-2 →
     CAND-0144) — the correct boundary for an implementation-neutral
     ADR.
```

## Reproducibility Assessment (DR-01)

**PASS.** A competent architect working from this ADR and its cited
evidence would reconstruct the same decision: the six concerns derive
from the F9-FC4 deferral (quoted verbatim), ADR-0126's recorded
single-logical-Lattice assumption and the commission outcomes; the
selected option follows from capability participation, semantic
invariance, the governance-authority prohibition, placement neutrality
and the fail-closed disciplines, each cited with a verified locator; the
rejection reasons follow from ratified doctrine. The two inputs beyond
the ADR text — the Wave 8 re-titling and the F:10 source material — are
recorded in the candidate's own provenance and Status with their
authority posture stated, so reconstruction does not depend on oral
knowledge. The unratified foundation is a recorded risk with an explicit
re-examination trigger (T-5, R-6, F-3), not missing analysis.

## Anti-Pattern Register

```text
AP-01  Solution Looking For Problem   not found — six bounded concerns
                                      traced to the F9-FC4 deferral and
                                      ratified gaps
AP-02  Single Option ADR              not found — six options, five
                                      genuine rejections
AP-03  No Trade-Off Analysis          not found — trade-offs per option
                                      and per decision (T-1…T-5)
AP-04  Benefits Only                  not found — costs, risks and
                                      surrenders explicit
AP-05  Appeal To Authority            not found — justification is
                                      architectural, with locator
                                      citations
AP-06  Architectural Vagueness        not found — every construct
                                      carries a responsibility-grade
                                      structure and negation list
AP-07  No Consequence Analysis        not found — Benefits, Trade-offs,
                                      Costs, Risks
AP-08  Missing Evidence               not found as a pattern — all
                                      claims cited; one defective
                                      locator recorded as F-1 rather
                                      than a missing-source pattern
AP-09  No Revisit Guidance            not found — F-3 divergence
                                      trigger, F-6 amendment path,
                                      F9-FC4 reopening condition, R-1/
                                      R-4 watch items, F9-FC9/FC10
                                      owners
AP-10  Governance As Justification    not found — commission and
                                      register references are
                                      provenance metadata, never
                                      reasoning
```

## Findings Register

### Minor Findings (1) — outstanding as of this review

```text
F-1  Determination 7 cites a stale/inconsistent exchange locator
     Location:   Determination 7, "Context is not a distribution
                 mechanism" paragraph: "those belong to placement (the
                 distributed fabric cluster) and exchange (CAND-0139,
                 F9-FC3), never to context"
     Reason:     the citation contradicts the candidate's own successor
                 map — Determination 10 routes F9-FC3 (cross-lattice
                 discovery, federated ranking, federated delivery) to
                 CAND-0135 (Federated Discovery Exchange), which
                 Determinations 3 and 6 and driver DD-2 also state —
                 while ADR-0126 Determination 9 contracts CAND-0139 as
                 the Visibility Model (visibility policy mechanics),
                 the role Determination 5 of this same candidate
                 correctly gives it. Two different concern owners are
                 conflated in one locator, and the F9-FC3 routing named
                 is not the routing this ADR itself ratifies. A
                 maintainer tracing the exchange boundary from
                 Determination 7 reaches a contradiction with
                 Determination 10 (Q-07 reduction).
     Improvement path: re-point the locator to the exchange owner of
                 record — "exchange (CAND-0135, F9-FC3)" — or, if the
                 Knowledge Exchange corpus was intended, cite it
                 without the F9-FC3 tag; either way align with
                 Determination 10's successor map. One-line edit.
```

### Observations (3) — recorded, non-blocking

```text
O-1  The candidate records the CAND-0134 register divergence (Group DF
     "Distributed Fabric Foundations" re-title) as an authority
     reconciliation point, but relies throughout on the sibling
     re-title CAND-0135 = "Federated Discovery Exchange" (DD-2;
     Determinations 3, 6, 10) without acknowledging that ECOS-F-01
     currently carries CAND-0135 as "Node and Mesh Membership Model".
     The parallel CAND-0135 draft records that divergence explicitly,
     including the orphaned F10-OQ assignments. Non-blocking — the
     recommissioning is commission-level authority — but readiness
     review should confirm the next register reconciliation covers
     both re-titles (and the re-read dependency statements) as one
     authority act, per F-2/C-3.

O-2  The Determination 10 successor contract for CAND-0137 (and the
     provenance claim that this ADR blocks CAND-0137/0143/0144)
     restates the recommissioned dependency graph, which ECOS-F-03/04
     still record under the pre-recommissioning chain (0134→0135→0136;
     CAND-0137 deps 0119/0123/0126/0136). The candidate declares this
     re-read honestly in provenance; the observation is only that the
     register artefacts have not yet caught up — the reconciliation
     F-2 must carry the dependency-graph restatement, not just the
     titles.

O-3  T-3's subset-completion posture places an operational obligation
     on consumers ("read provenance to distinguish incompleteness from
     absence"). The architectural floor for that obligation is
     CAND-0143's O-3 contribution-record recoverability; readiness
     review should confirm that contract is sufficient for consumers
     to actually make the distinction (which nodes participated, which
     were unavailable) without inventing additional semantics.
```

## Improvement Recommendations

```text
I-1  (F-1) Apply the one-line locator correction in Determination 7
     ("exchange (CAND-0135, F9-FC3)", or cite the Knowledge Exchange
     corpus without the F9-FC3 tag) so the citation agrees with
     Determination 10's successor map and ADR-0126 Determination 9's
     CAND-0139 contract. No architectural change is implied.
I-2  (O-1, O-2) No candidate-text action required; carry the paired
     re-titles and the re-read dependency statements into the F-2
     register reconciliation and confirm both at readiness review.
```

## Readiness Recommendation

```text
Total Score:      49 / 50 — PASS (Strong ADR)
DR-01:            PASS
Anti-Patterns:    none (AP-01…AP-10 checked, none found)
Critical:         none
Major:            none
Minor:            one (F-1 — Determination 7 stale exchange locator;
                  one-line edit, no architectural change)
Observations:     three (O-1 paired CAND-0135 re-title reliance,
                  O-2 recommissioned dependency graph vs register
                  artefacts, O-3 subset-completion consumer obligation
                  floor) — readiness-stage items, not remediation
Recommendation:   READY WITH CONDITIONS

Condition: apply the F-1 locator correction before readiness
determination. No other remediation is required; O-1…O-3 are
reconciliation and readiness-review items, not candidate defects.

Quality review is complete. Readiness determination is excluded from
this commission and remains the next stage's responsibility.
```

---

## Remediation Record (2026-11-11 — author side)

Recorded by the author following review completion; the reviewer's
findings and verdict above are unchanged. Remediation follows the
established ECOS-F discipline: findings are fixed in the candidate by
the author, and this record is appended to the sidecar.

```text
F-1    Minor   Cross-reference error in Determination 7: the routed
               F9-FC3 concern was cited as "(CAND-0139, F9-FC3)".
               Corrected to "(CAND-0135, F9-FC3)" — the exchange portion
               of F9-FC3 is claimed by CAND-0135 (Federated Discovery
               Exchange Model) under the Wave 8 Commissioning Plan, not
               by CAND-0139 (Knowledge Exchange). Applied to the
               candidate; reviewer text unchanged.
```

```text
Effective recommendation   READY
Conditions                 F-1 discharged
Outstanding remediation    none
Blocking findings          none
```

Quality review is complete with all minor findings remediated. The
candidate is ready for readiness determination.

