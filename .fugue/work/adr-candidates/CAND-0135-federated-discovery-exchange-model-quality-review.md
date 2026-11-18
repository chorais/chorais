# ADR Quality Review — CAND-0135 Federated Discovery Exchange Model

**Candidate reviewed:** CAND-0135 — Federated Discovery Exchange Model
(`.fugue/work/adr-candidates/CAND-0135-federated-discovery-exchange-model.md`)
**Review date:** 2026-11-11
**Reviewer role:** ADR Quality Review (ECOS-F method)

## Inputs Consumed

```text
Candidate ADR          .fugue/work/adr-candidates/
                       CAND-0135-federated-discovery-exchange-model.md
                       (read in full)

Architecture Analysis  the reviewed ECOS-F extraction package
Package                fulfils the analysis-package role for this
                       commission (established programme precedent):
                       - .fugue/work/adr-extraction/
                         ECOS-F-01-adr-candidate-register.md
                         (CAND-0135 entry — Group DF, titled "Node
                         and Mesh Membership Model", sourced from
                         distributed-fabric-model.md §7, §15; the
                         Wave 8 re-titling divergence; F10-OQ
                         attachments)
                       - ECOS-F-02-adr-clustering.md
                         (§2.15 node/mesh membership MERGE → the old
                         Group DF CAND-0135 entry)
                       - ECOS-F-03-adr-dependency-graph.md
                         (DF cluster ordering 0134 → 0135 → 0136 →
                         0137; exchange positioning)
                       - ECOS-F-04-adr-authoring-backlog.md
                         (Wave 8 membership listing predating the
                         re-titling)
                       - ECOS-F-05-architectural-understanding-review.md

Primary sources        .fugue/history/ECOS-ecosystem-expansion/
                       ECOS-F/shared-understanding/discovery-model.md
                       (F:9 — F9-FC3 record verified verbatim at the
                       Future Concerns Register: single logical
                       Lattice assumption; Multiple Lattices,
                       Federated Discovery, Cross-Lattice Traversal;
                       Deferred)

                       .fugue/history/ECOS-ecosystem-expansion/
                       ECOS-F/shared-understanding/knowledge-exchange-model.md
                       (F:11 — load-bearing passages verified during
                       review: F:11.1 boundary models, F:11.6
                       discovery-across-boundaries requirements,
                       F:11.10 re-evaluation/never-bypasses-validation,
                       F:11.12 alignment levels incl. Level 0 No Trust
                       (no exchange, no federation, no discovery, no
                       subscription), F:11.15/F:11.29 five-level trust
                       scale, F:11.14 provenance floor and
                       minimisation, F:11.27/F:11.28
                       preserve/extend/minimise, F:11.30–32 agreement
                       revocation and termination. Verified locator
                       defect in the source: F:11.13 is the
                       subscription-semantics finding, not federation
                       doctrine; F:11.14 appears twice (§13 and §17))

Ratified corpus        docs/adr/ADR-0115 … ADR-0128 (consumed by
                       reference). Boundary verification performed
                       against the Status boundary paragraphs of
                       ADR-0124, ADR-0125, ADR-0126, ADR-0127 and
                       ADR-0128: the canonical pipeline with
                       monotonic narrowing and fail-closed denial;
                       the multi-collection semantics (scope
                       intersects, visibility unions, denial fails
                       closed); the five provenance classes; the
                       nine ranking input surfaces with the
                       no-tenth-surface rule; the four snapshot
                       Visibility Classes with Mesh reserved and the
                       explicit-amendment requirement; Ranking
                       Position = Ordering Fact and the V-1…V-4
                       delivery-time discipline; governance authority
                       and the Visibility instrument; Collection
                       identity with Membership ≠ Ownership and
                       Collection ≠ Authority; ADR-0127 Determinations
                       5/6 and ADR-0126 Determinations 2/3 disposition
                       numbering. F9-FC3 deferred wording verified in
                       ADR-0126 Determination 10 (with named venue
                       "exchange foundations (Wave 9)") and ADR-0128
                       F-6 (deferral without a named venue)
```

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement is precise and bounded: six numbered concerns,
each traceable to the fenced F9-FC3 seam, a ratified consumption
boundary or a commission outcome. Importance is demonstrated
concretely — the single-lattice assumption has no successor path,
cross-lattice behaviour would otherwise emerge unratified at the
execution boundary, and F9-FC3's exchange portion sits open inside an
otherwise closed discovery family. The three-element decomposition of
F9-FC3 (Multiple Lattices, Federated Discovery, Cross-Lattice
Traversal) is carried from the source faithfully.

### Q-02 Context Sufficiency — 5 / 5

The Context section restates the ratified baseline (ADR-0115…0128)
with the exact invariants this ADR consumes, quotes the fenced seam,
explains the F:10/F:11 division of labour, and states the F:10
unratified standing and the recorded dependency on the forthcoming
Distributed Fabric Foundations ADR. The register divergence is
explained in the Status block, not merely cited. A future maintainer
needs no oral knowledge: every construct carries its owning ADR or
its deferred owner.

### Q-03 Alternatives Assessment — 5 / 5

Six options; five rejected with specific reasons tied to ratified
doctrine or F:11 source principles (OC-1 to the closed goal registry,
OC-2 to the F:11 knowledge/discovery division, OC-3 to the never-
federated-authority rule, OC-4 to pipeline canonicity, OC-5 to
per-fabric trust). The rejected options are genuine architectural
competitors — OC-3 (merged visibility) and OC-5 (trust credentials)
are designs a competent architect would plausibly reach for, and both
rejections are argued, not asserted.

### Q-04 Decision Justification — 4 / 5

The reasoning chain is otherwise complete and auditable: D-1…D-9 map
to determinations; each determination opens from its obligation and
closes with its boundary; the three participation gates and the
XB-1…XB-6 composition rules are derived, not declared. One reduction:
XB-2 grounds the load-bearing intersection-admission rule by
"mirroring the ratified multi-collection semantics (scope intersects,
visibility unions, denial fails closed) at the lattice boundary" —
but the visibility-union component of that ratified semantics cannot
carry across a governance boundary (a union of the two fabrics'
visibility grants would defeat the Determination 4 guarantee that a
requesting fabric gains no visibility its own governance does not
grant). The two fabrics are separate governance domains, not
collections within one. The rule itself is correct and correctly
grounded in XB-4's double filter-stage narrowing; the cited analogy
is partially inapt and invites a misreading (F-1).

### Q-05 Consequence Awareness — 5 / 5

Eight benefits, six trade-offs, four costs and six risks, all
substantive. T-1 (double-boundary conservatism), T-3 (asymmetric
provenance minimisation) and T-5 (three consumer outcomes — absent,
denied, unavailable) are genuine surrenders, not disguised benefits.
R-1 (Mesh-class activation pressure), R-2 (provenance drift) and R-5
(silent pipeline coupling) name the specific failure modes with their
containment and their residual exposure.

### Q-06 Architectural Soundness — 5 / 5

The decision directly solves the stated problem at responsibility
grade without redefining any ratified construct. Exchange composes at
the Discovery Execution boundary with the pipeline unchanged;
monotonic narrowing is preserved across the boundary (XB-4); the
intersection rule yields the two-inabilities guarantee; trust is
per-fabric with the F:11.10 invariant bound at three explicit points
(observation, import, authority); degradation fails closed with
unavailability recorded distinctly from denial. The
distribution/federation split (Determination 8) is clean: the two
axes compose at the lattice boundary without subsuming each other.

### Q-07 Evidence Quality — 4 / 5

Every load-bearing claim carries a locator, and the review verified
the load-bearing set against the sources: F:11.6 requirements,
F:11.10 wording, F:11.12 Level 0 denial, F:11.27/28
preserve/extend/minimise, F:11.29 five-level trust scale, F:11.30–32
revocation, the five provenance classes, the nine surfaces, the four
snapshot classes, and the ADR-0126/0127 determination numbering for
the inherited dispositions. One reduction: four citation
mis-attributions were found (F-4) — F:11.13 cited for federation
doctrine it does not contain; ADR-0124 cited for a "never acquired,
delegated or federated away" formulation absent from its text;
ADR-0128's closing note cited as the authority routing the delivery
portion to CAND-0144 when it defers without naming a venue; and the
F:9 F9-FC3 wording presented in Context under an ADR-0126
attribution. Additionally, the F:11 standing is signalled as
"ratified-by-source" (Context, Determination 5) while F:10 and F:12
are explicitly labelled unratified source material — F:11 is not
ratified ADR corpus either (CAND-0139/0140 own that ratification),
and the asymmetry is unexplained (F-2).

### Q-08 Future Maintainability — 4 / 5

Strong overall: every determination is structured, every consumption
boundary is restated where used, and revisit conditions are explicit
(NQ1/NQ2 amendment paths, R-1…R-6 failure modes, F-7/F-8 follow-ons).
One reduction: two internal cross-reference defects — the Directive
inputs table cites "(D-4)" for context binding where the context
driver is D-3, and B-8 cites drivers "(D-9, D-10)" where the Decision
Drivers list ends at D-9 (F-5). A maintainer following either
reference lands on the wrong obligation.

### Q-09 Traceability — 4 / 5

The Determination 10 disposition table is the strongest element of
the candidate: it reconciles all five F9-OQ items (determination
numbers verified against ADR-0126 Determinations 2/3 and ADR-0127
Determinations 5/6), all eight F9-FC items, the orphaned F10-OQ
assignments, the F11-OQ set with owners, and five newly created
concerns with explicit owners. The boundary preservation record covers
all fourteen ratified ADRs with the specific invariant each
contributes. One reduction: ADR-0126 Determination 10 named a venue
for the deferred F9-FC3 ("federated discovery to the exchange
foundations (Wave 9)"), and the ADR-0127 record points cross-lattice
the same way; the Wave 8 commission supersedes that venue for the
exchange portion, but the candidate never records the superseded
venue — a reconciler tracing F9-FC3 through the ratified corpus finds
a named venue this ADR neither acknowledges nor supersedes (F-3).

### Q-10 Governance Independence — 5 / 5

The argument stands on the architecture alone. The intersection rule,
per-fabric trust and provenance discipline are justified from the
never-federated-authority principle, the F:11.10 invariant and the
pipeline canonicity — not from who commissioned or decided. The Wave
8 Commissioning Plan and the register divergence appear as provenance
and scope-setting metadata, never as justification for the
architecture itself. Removing the provenance block would leave a
complete, self-sufficient ADR.

## Total Score

```text
Q-01  5   Q-06  5
Q-02  5   Q-07  4
Q-03  5   Q-08  4
Q-04  4   Q-09  4
Q-05  5   Q-10  5

Total: 45 / 50 — PASS (Strong ADR)
```

## Strength Assessment

```text
S-1  The Determination 10 disposition table is exhaustive and
     corpus-accurate: every inherited item verified against the
     ADR-0126/0127/0128 records item for item, including the
     determination-number attributions, and nothing resolved
     silently.
S-2  The double-boundary intersection rule with the two-inabilities
     guarantee is the security centrepiece: neither fabric can gain
     visibility it does not otherwise hold, derived from per-fabric
     enforcement rather than asserted.
S-3  The sixth-provenance-class treatment is exactly right: a
     subclass discipline within the five ratified classes, the
     sixth-class question routed as NQ1 with a named owner and a
     no-successor-assumption rule, and the pressure valve named in
     R-2.
S-4  The reserved Mesh snapshot Visibility Class is NOT activated,
     with the amendment framing stated explicitly (an activation
     would be an ADR-0127 amendment; NQ2 routed).
S-5  The register divergence is handled without renumbering or
     redefining the prior Group DF entry: recorded in provenance and
     Status, the orphaned F10-OQ assignments surfaced, CAND-0135-RC1
     created with an owner, and the CAND-0134 title divergence given
     the same treatment.
S-6  F:10 is consumed as source material by reference only, with the
     explicit dependency on the forthcoming Distributed Fabric
     Foundations ADR recorded at four separate points (Context, D-9,
     Determinations 8 and 9, F-6) — no F:10 doctrine is ratified or
     prejudged.
S-7  The trade-off and risk registers are honest: T-1/T-3/T-5 are
     real surrenders, and R-2/R-5 name the exact failure modes
     (silent class growth, silent pipeline coupling) with their
     invariants.
```

## Evidence Assessment

Evidence is comprehensive and correctly classified by locator, and
the review verified the load-bearing citations against the sources
(F:11.6, F:11.10, F:11.12, F:11.14, F:11.15, F:11.27, F:11.28,
F:11.29, F:11.30–32; the five provenance classes; the nine surfaces;
the four snapshot classes; the multi-collection semantics; the
ADR-0126/0127 disposition numbering). Four mis-attributions were
found and are recorded as F-4; none changes the architectural
conclusion, and in each case the correct support exists nearby in the
same source. The one standing asymmetry — F:11 signalled as
"ratified-by-source" while F:10/F:12 are explicitly unratified source
material — is recorded as F-2. No speculation presented as fact; no
unattributed architectural claims found.

## Risk Assessment

The ADR's risk register is honest and well-contained. Items desiring
readiness-stage attention rather than remediation:

```text
R-2 (provenance drift) — the subclass discipline depends on
     authoring restraint; the routed NQ1 question is the correct
     pressure valve, but the disposition review should confirm the
     subclass fields are enumerable within the five ratified classes.
R-3 (trust laundering) — architectural defences are sound; the
     residual risk is consumer behaviour, correctly routed to
     operational obligation.
R-5 (silent pipeline coupling) — the XB-1…XB-6 invariants and the
     V-discipline extension should be explicit review targets in
     CAND-0137/0144 commissioning.
R-6 (register confusion) — live until CAND-0135-RC1 executes; the
     candidate correctly directs consumers to the commission and this
     candidate as scope-authoritative in the interim.
```

## Missing Alternatives Assessment

No material gaps at the decision axis. Six options cover the identity
space (new type, knowledge-exchange reuse, visibility extension,
pipeline stage, trust federation, boundary-composed exchange), and
the neighbouring options were considered and correctly folded:

```text
M-1  Mesh-level or node-level exchange participation (exchange
     relationships targeting nodes) is handled inside Determination 8
     (M-1: lattice-level capability, nodes advertise capabilities not
     roles) rather than as a standalone option; the treatment is
     boundary-consistent.
M-2  Published-index / crawler-style federation (the source fabric
     publishes a searchable index of its visible estate instead of
     answering queries) is not separately considered. Its rejection
     follows from the OC-2/OC-3 reasoning — a published index freezes
     visibility at publication time and leaks metadata past the
     boundary — but naming it as an explicit rejected option would
     have strengthened the OC-6 identity argument. Recorded as an
     observation, not a defect: it is a mechanism variant under the
     options already rejected, not an identity-level competitor.
```

## Reproducibility Assessment (DR-01)

**PASS.** A competent architect working from this ADR and its cited
evidence would reconstruct the same decision: the six concerns derive
from the fenced F9-FC3 seam and the ratified consumption boundaries;
the selected option follows from the never-federated-authority
principle, the pipeline canonicity, the per-fabric trust doctrine and
the F:11 governance-first source material, each with locators; the
intersection rule follows from the double-boundary evaluation; the
rejections follow from ratified doctrine. The one input beyond the
ADR — the Wave 8 Commissioning Plan's claim of the F9-FC3 exchange
portion and the register re-titling — is recorded in the candidate's
own Status block and provenance with its scope consequences, so the
reconstruction does not depend on oral knowledge. The citation drift
findings (F-4) do not alter the reconstruction: in each case the
correct support exists in the cited neighbourhood.

## Anti-Pattern Register

```text
AP-01  Solution Looking For Problem   not found — the decision
                                      traces to six bounded concerns
                                      derived from the fenced seam
AP-02  Single Option ADR              not found — six options, five
                                      genuine rejections
AP-03  No Trade-Off Analysis          not found — trade-offs stated
                                      per option (OC-1…OC-5) and per
                                      decision (T-1…T-6)
AP-04  Benefits Only                  not found — costs, risks and
                                      surrenders are explicit
AP-05  Appeal To Authority            not found — justification is
                                      architectural; the commission is
                                      scope provenance, not reasoning
AP-06  Architectural Vagueness        not found — every construct
                                      carries a responsibility-grade
                                      structure; mechanics correctly
                                      deferred with named owners
AP-07  No Consequence Analysis        not found — Benefits,
                                      Trade-offs, Costs, Risks
AP-08  Missing Evidence               not found — all claims carry
                                      sources and the load-bearing set
                                      was verified; the four
                                      mis-pointed citations are
                                      recorded as F-4 under Q-07, not
                                      as missing evidence
AP-09  No Revisit Guidance            not found — NQ1/NQ2 amendment
                                      paths, R-1…R-6 failure modes,
                                      F-7/F-8 follow-ons
AP-10  Governance As Justification    not found — Fugue/process
                                      references are provenance
                                      metadata, never reasoning
```

## Findings Register

### Critical Findings (0)

```text
None.
```

### Major Findings (0)

```text
None.
```

### Minor Findings (5) — remediable at authoring; none architectural

```text
F-1  XB-2 grounding analogy partially inapt (Q-04)
     Location:   Determination 2, boundary composition rule XB-2
     Reason:     cross-lattice admission is grounded by "mirroring
                 the ratified multi-collection semantics (scope
                 intersects, visibility unions, denial fails closed)
                 at the lattice boundary" — but the visibility-union
                 component of that semantics cannot carry across a
                 governance boundary; a union of the two fabrics'
                 grants would defeat the Determination 4 guarantee
                 that neither fabric gains visibility it does not
                 hold. The fabrics are separate governance domains,
                 not collections within one domain. The rule itself
                 is correct and correctly grounded in XB-4's
                 double filter-stage narrowing; the citation invites
                 a misreading that could propagate into successor
                 implementations.
     Improvement: re-ground XB-2 in the monotonic-narrowing
                 discipline (each fabric's evaluation is an
                 additional governance/filter stage, per XB-1/XB-4)
                 and cite the multi-collection semantics only for
                 the fail-closed, content-free denial discipline —
                 or add an explicit sentence that visibility does
                 NOT union across the boundary and why.

F-2  F:11 standing ambiguity ("ratified-by-source") (Q-07)
     Location:   Context ("F:11 supplies the ratified-by-source
                 material"); Determination 5 ("The F:11 principle is
                 ratified-by-source")
     Reason:     F:10 and F:12 are explicitly labelled unratified
                 source material, but F:11 — equally not ratified
                 ADR corpus (exchange doctrine ratification rests
                 with CAND-0139/0140) — is instead signalled as
                 "ratified-by-source", a term the ADR does not
                 define. A future maintainer cannot determine
                 F:11's standing from the ADR alone and may treat
                 F:11 exchange doctrine as corpus-ratified.
     Improvement: state F:11's standing explicitly parallel to the
                 F:10 treatment ("not yet ratified corpus; consumed
                 by reference; exchange and trust doctrine
                 ratification rests with CAND-0139/0140"), and
                 either define "ratified-by-source" or replace it
                 with the unratified-source formulation.

F-3  Superseded F9-FC3 venue not recorded (Q-09)
     Location:   Determination 10, claimed-concern block (F9-FC3
                 disposition); provenance (ADR-0126 entry)
     Reason:     ADR-0126 Determination 10 named the deferred venue
                 for F9-FC3 ("federated discovery to the exchange
                 foundations (Wave 9)"), and the ADR-0127 record
                 points cross-lattice the same way. The Wave 8
                 commission supersedes that venue for the exchange
                 portion, but the candidate records only the
                 commission claim — a reconciler tracing F9-FC3
                 through the ratified corpus finds a named venue
                 this ADR neither acknowledges nor supersedes,
                 which weakens the disposition trail the candidate
                 otherwise maintains meticulously.
     Improvement: extend the F9-FC3 disposition in Determination 10
                 (and/or the provenance ADR-0126 entry) to record
                 the supersession: ADR-0126 named the Wave 9
                 exchange foundations as the deferred venue; the
                 Wave 8 commission supersedes it for the exchange
                 portion claimed herein; the delivery remainder
                 remains outside this claim.

F-4  Citation drift cluster (Q-07)
     Location and reason, four items:
     (a) Determination 1 ("not Federation ... F:11.13/F:11.19";
         "not a Transport ... F:11.6/F:11.13"): F:11.13 is the
         subscription-semantics finding ("Subscriptions provide
         continuing awareness of change"), not federation doctrine.
         The governed-cooperation / never-automatic-visibility
         principle is §14's Federation principle (F:11.19/F:11.20
         neighbourhood).
     (b) D-5, OC-3, Determinations 1/4/6 and the boundary
         preservation record: ADR-0124 is cited for "governance
         authority is never acquired, delegated or federated away"
         — the formulation does not appear in ADR-0124's text; it
         is derivable from the Authority Fabric doctrine but
         originates in the commission's constraint paraphrase.
     (c) Provenance and Determination 10 routed-remainder block:
         the delivery portion is described as "routed to CAND-0144
         per ADR-0128's closing note", but ADR-0128's F-6 defers
         cross-lattice subscription and federated delivery without
         naming a venue; the CAND-0144 routing derives from the
         commission and CAND-0144's register mandate.
     (d) Context quote block: the F9-FC3 wording quoted under an
         ADR-0126 attribution is the F:9 source's Future Concerns
         text; ADR-0126 records F9-FC3 Deferred in its own
         Determination 10 wording ("single logical Lattice assumed;
         federated discovery to the exchange foundations (Wave 9)").
     Improvement: correct each locator/attribution — (a) cite
                 F:11.19/F:11.20 (or the §14 Federation principle)
                 for federation doctrine; (b) attribute the
                 formulation to the commission constraint with
                 ADR-0124 as the doctrinal basis, or rephrase to
                 ADR-0124's actual content; (c) attribute the
                 CAND-0144 routing to the commission with ADR-0128's
                 F-6 as the deferral record; (d) attribute the quote
                 to F:9 and cite ADR-0126 Determination 10 for the
                 ratified deferral record.

F-5  Internal cross-reference defects (Q-08)
     Location:   (a) Determination 2, Directive inputs — "Context
                 Binding optional snapshot continuation under
                 ADR-0127 (D-4)"; (b) Benefits B-8 — "(D-9, D-10)"
     Reason:     (a) the context driver is D-3, not D-4; (b) the
                 Decision Drivers list ends at D-9 — no D-10 exists,
                 so B-8's reference dangles. A maintainer following
                 either reference lands on the wrong obligation (in
                 (a), on the ranking driver).
     Improvement: fix (a) to (D-3); for (b), either add a D-10
                 driver covering successor contracts and disposition
                 completeness (matching the commission's ten
                 outcomes) or re-point B-8 to Determinations 9 and
                 10.
```

### Observations (4) — recorded, non-blocking

```text
O-1  Boundary verification result (positive): the five ratified
     Status boundary paragraphs were checked and every consumption
     claim verified — the canonical pipeline with monotonic
     narrowing and fail-closed denial is consumed unchanged
     (Determination 2, XB-4); the four snapshot Visibility Classes
     are consumed with Mesh reserved and NOT activated (Determination
     4, NQ2); ranking doctrine holds with no tenth surface over
     merged sets (XB-5); governance/visibility authority is consumed,
     never delegated (Determinations 4 and 6); collection identity
     holds with F:11.14 consumed (Determination 4); the F:11.10
     exchange-never-bypasses-validation invariant is inherited and
     bound at three explicit points (Determination 6).

O-2  The F:11 source carries two distinct F:11.14 locators (§13
     collection-visibility core principle; §17 provenance-extension)
     and the candidate cites F:11.14 for both meanings. The
     ambiguity originates in the source, not the candidate;
     successor authors (CAND-0139 in particular) should use
     section-qualified citations or the source should disambiguate
     the numbering at its next revision.

O-3  Determinations 4 and 7 extend the ADR-0128 delivery-time
     visibility discipline (V-1…V-4) to the exchange boundary
     ("applies at every delivery boundary, including the exchange
     boundary"). This is a coherent consumption of the discipline's
     delivery-event logic and is bounded by V-4's never-define rule,
     but it is a new application scope for a ratified discipline —
     CAND-0144's commissioning direction should acknowledge the
     extended scope explicitly, alongside the ADR-0128 O-3
     volume-governance flag the candidate already carries (F-3 of
     its Determination 7 contract).

O-4  Sibling consistency verified: CAND-0134 (Distributed Discovery
     Model, drafted under the same commission) records the reciprocal
     dependency ("cross-lattice semantics routed to CAND-0135 /
     F9-FC3") and handles its own register divergence (the
     CAND-0134 title) with the same reconciliation treatment this
     candidate records for it. The two candidates' claims (F9-FC4 /
     F9-FC3 exchange portion) do not overlap. The corpus-number
     target "ADR-0130" is a projection contingent on ratification
     order; the recorded caveat (final identifier assigned at
     ratification) is correct.
```

## Improvement Recommendations

```text
I-1  (F-1) Re-ground XB-2's intersection rule in the
     double filter-stage narrowing discipline and delimit the
     multi-collection citation to the fail-closed denial discipline;
     state explicitly that visibility does not union across the
     boundary.
I-2  (F-2) State F:11's standing explicitly parallel to F:10
     (unratified corpus, consumed by reference, ratification with
     CAND-0139/0140) and define or replace "ratified-by-source".
I-3  (F-3) Record the superseded ADR-0126 venue (Wave 9 exchange
     foundations) in the F9-FC3 disposition, with the commission as
     the superseding authority and the delivery remainder outside
     the claim.
I-4  (F-4) Correct the four citation mis-attributions itemised in
     the finding.
I-5  (F-5) Fix the (D-4)→(D-3) reference and resolve B-8's dangling
     D-10 (add the driver or re-point to Determinations 9/10).

All five findings are wording/precision remediations at authoring;
none requires architectural change. On remediation, the candidate is
ready for readiness determination.
```

## Readiness Recommendation

```text
Total Score:      45 / 50 — PASS (Strong ADR)
DR-01:            PASS
Anti-Patterns:    none (AP-01…AP-10 checked, none found)
Critical:         none
Major:            none
Minor:            five (F-1…F-5), all remediable at authoring;
                  none architectural
Recommendation:   READY WITH CONDITIONS

Conditions: remediate F-1…F-5 during authoring before disposition
(grounding precision on XB-2, F:11 standing, venue supersession
record, citation corrections, cross-reference fixes). The
architectural decision — boundary-composed exchange with
source-enforced visibility, intersection admission, provenance
subclass discipline within the five ratified classes, per-fabric
trust and fail-closed degradation — is sound, corpus-consistent and
disposition-complete, and is ready for readiness determination once
the conditions are discharged.

Quality review is complete. Readiness determination is excluded from
this commission and remains the next stage's responsibility.
```

---

## Remediation Record (2026-11-11 — author side)

Recorded by the author following review completion; the reviewer's
findings and verdict above are unchanged. All five minor findings are
remediated in the candidate under the established ECOS-F remediation
discipline.

```text
F-1    Minor   XB-2 attributed cross-boundary behaviour to the ratified
               multi-collection semantics (scope intersects, visibility
               unions, denial fails closed), which the reviewer read as
               implying visibility unions at the lattice boundary.
               Remediated: XB-2 now expresses cross-lattice admission as
               the intersection of the two admissibility decisions under
               the double filter-stage narrowing discipline of XB-4, with
               visibility evaluated per fabric and never unioned across
               the boundary; the ADR-0126 multi-collection semantics are
               cited only for the fail-closed denial discipline they
               share.

F-2    Minor   Two locators described F:11 as "ratified-by-source".
               Remediated at both sites: the Context narrative now
               records F:11 as unratified source material consumed by
               reference like F:10, with its ratification owned by
               CAND-0139 and the forthcoming federation-trust successor;
               Determination 5 now reads "source doctrine (unratified
               corpus, consumed by reference)".

F-3    Minor   Determination 10 did not record that ADR-0126
               provisionally named the Wave 9 exchange foundations as
               the F9-FC3 venue. Remediated: a venue-supersession note
               was inserted in Determination 10 recording that the Wave 8
               Commissioning Plan (2026-11-11) supersedes the provisional
               Wave 9 routing and commissions the exchange portion into
               this candidate — recorded explicitly, not silently, with
               the delivery-portion routing (CAND-0144) untouched.

F-4    Minor   Source mis-attributions. Remediated at all five sites:
               (a) the not-Federation negation cites F:11.19/F:11.20
               (not F:11.13/F:11.19); (b) the not-a-Transport negation
               cites F:11.6 only; (c) "never acquired, delegated or
               federated away" is re-attributed as this ADR's own
               consumption discipline under the Authority Fabric at
               Determination 5 (D-5), Option OC-3 and the ADR-0124
               provenance annotation — the phrase is not ADR-0124 text;
               (d) the F9-FC3 delivery-portion routing is attributed to
               the Wave 8 Commissioning Plan, with ADR-0128 recorded as
               deferring the delivery portion without naming a venue
               (Determination 10 and both provenance annotations);
               (e) the F9-FC3 fenced quotation is marked as the F:9
               source wording carried by ADR-0126's disposition record,
               not ADR-0126's own wording.

F-5    Minor   Two citation errors. Remediated: the request-composition
               Context Binding row now cites (D-3) for snapshot
               continuation semantics; the Consequences B-8 entry now
               cites "(D-9; Determinations 9 and 10)".
```

```text
Effective recommendation   READY
Conditions                 F-1 … F-5 discharged
Outstanding remediation    none
Blocking findings          none
```

Quality review is complete with all minor findings remediated. The
candidate is ready for readiness determination.

