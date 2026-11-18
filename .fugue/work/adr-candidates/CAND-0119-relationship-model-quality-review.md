# CAND-0119 — ADR Quality Assessment

**Candidate Reviewed:** CAND-0119 — Relationship Model
**Review Date:** 2026-11-11
**Reviewer Role:** ADR-QUALITY (Layer 4)
**Candidate Status at Review:** Candidate — Draft, Ready For Quality Review

## Inputs Consumed

| Input | Reference |
|---|---|
| Candidate ADR | `.fugue/work/adr-candidates/CAND-0119-relationship-model.md` |
| Architecture Analysis Package (per commission direction) | The reviewed ECOS-F extraction package: `ECOS-F-01-adr-candidate-register.md` (CAND-0119 entry), `ECOS-F-02-adr-clustering.md`, `ECOS-F-03-adr-dependency-graph.md`, `ECOS-F-04-adr-authoring-backlog.md`, `ECOS-F-05-architectural-understanding-review.md` |
| Context Sources (authoritative) | `synaptic-model.md` (F:3; F3-D1–D10; Addendum A A.1–A.9; Addendum B Working Model), `knowledge-foundations.md` (F:2.7, F:2.8/F:2.11), `knowledge-ontology.md` (§10, §11; F:1.7–F:1.10), `engram-model.md` (F:5.8), `distributed-fabric-model.md` (§F:10.7), `operational-model.md` (F:12 Tier-1) |
| Ratified Baseline | `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md`, `docs/adr/ADR-0116-knowledge-assertion-model.md`, `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md`; CAND-0118 readiness determination Output 6 (successor guidance) |

Both mandatory inputs were read in full; the candidate was evaluated against
the extraction package, not in isolation.

## Criterion Scores

### Q-01 Problem Clarity — 5

The Problem Statement is precise and bounded: five numbered deficiencies,
each anchored to a ratified record or source position (the unratified half of
F:1 §12's fabric; the ADR-0116 D5 evidence home; the Derived From / Supersedes
handoffs; the unrepresented contradiction; the Addendum B "Fact Status" owner
conflict). The final sub-problem is the strongest demonstration of importance:
an unresolved owner conflict against a ratified ADR blocks successor authoring.

### Q-02 Context Sufficiency — 5

A future maintainer can reconstruct the decision without the ECOS-F
interview corpus: the Context section states the ratified Knowledge Core, the
settled F:3 positions with their decision identifiers, the open-area routing,
and the provisional-position calibrations (F:3 §3 engine framing; F3-D10
grade). Boundary tables (confidence classes, acceptance-state contrast,
metadata responsibilities) are self-explanatory.

### Q-03 Alternatives Assessment — 5

Five genuine architectural options (independent artefact, embedded
properties, derived views, standalone graph store, Assertion-only
participants) plus three acceptance-policy sub-options, each rejected with
architectural rationale rather than strawman dismissal. Alternatives Rejected
is distinct from Options Considered and deepens the reasoning (e.g. Option C's
impossibility of first-class contradiction state without persistence).

### Q-04 Decision Justification — 5

Every determination follows an explicit reasoning chain anchored to accepted
decisions (F3-D1–D10), ratified rulings (ADR-0115 D4; ADR-0116 D3/D5/D7;
ADR-0117 D4/D5/D7/D10), and recorded successor guidance (CAND-0118 readiness
Output 6). Where the ADR authors rather than transcribes (rung semantics,
acceptance policy mechanics), the authored grade is declared and the
refinement path named.

### Q-05 Consequence Awareness — 5

Benefits, four genuine costs/trade-offs (permanent service indirection; the
two-ladder terminology burden; reasoning over candidate-state relationships;
deliberate retention of unresolved conflict), five risks each with a
mitigation, plus residual architectural risks. The trade-off analysis in
Options Considered complements the Consequences section.

### Q-06 Architectural Soundness — 5

The model coherently interlocks: independence (D1/D3) preserves ADR-0116
canonicality; confidence/strength separation (D4/D5) preserves ADR-0117's
confidence boundary; the contradiction model (D6) feeds review without
demotion, exactly as ADR-0117 requires; the acceptance state (D8) resolves the
owner conflict by subject/owner/ladder separation; the promotion pipeline
(D9) crosses the stewardship boundary exactly once, through Derived From, with
admission at Supposed. An experienced architect would agree the decision
solves the stated problem within the ratified constraints.

### Q-07 Evidence Quality — 5

Every significant claim carries a source citation; evidence classes are
explicit (accepted / provisionally accepted / Working Model / authored at
declared grade). The Addendum B "Fact Status" annotation
("Relationship acceptance state") is quoted and used faithfully — the ADR
resolves the conflict using the source's own wording rather than inventing.

### Q-08 Future Maintainability — 4

Strong overall: Follow-On Considerations assign every deferred concern to a
named successor; refinement-vs-amendment boundaries are explicit; the
authored-semantics grades tell future engineers what may be refined without
reopening the ADR.

*Reduction (−1):* the Behaviour row of the Determination 8 metadata table
ratified relationship lifecycle disciplines (Static / Governed / Adaptive /
Experiential, Addendum B) without stating which successor owns reconciling
those classes with ADR-0117's ratified Assertion behaviour profiles
(Deterministic / Governed / Experiential / Adaptive). A future maintainer
encountering both families would have to guess whether alignment is planned,
and by whom.

**Remediation:** applied during authoring before review close — a Follow-On
Considerations bullet now records the two families as distinct and routes
alignment ownership to CAND-0126. Post-remediation the criterion would score
5; the recorded score of 4 reflects the text as first reviewed.

### Q-09 Traceability — 5

The provenance block cites every input by reference with the specific
determinations consumed; each Determination, option, alternative and
non-goal carries its source locator (F3-D identifiers, ADR determination
numbers, readiness Output 6 entries). The commission's ten outcomes map
cleanly onto Determinations 1–10; the open areas A.1–A.9 are each either
resolved (with the resolving determination named), bounded, or explicitly
routed (A.3 → CAND-0120; A.1 remainder → GOV set).

### Q-10 Governance Independence — 5

The argument stands without Fugue: no process language justifies any
determination; Fugue artefacts appear only as by-reference provenance
metadata. Removing the provenance block would leave the decision, its
rationale and its boundary tables fully intact.

## Total Score

```text
49 / 50 — PASS (Strong ADR)
```

Band applied per AS-T1-D3 §18: 40–50 PASS.

## Strength Assessment

- The Addendum B "Fact Status" conflict is resolved with the source's own
  annotation ("Relationship acceptance state") rather than authorial
  substitution — the strongest fidelity move in the ADR.
- The promotion pipeline crosses the Lattice/Synaptic stewardship boundary
  exactly once, through a single field, with an explicit admission rule
  (confidence does not pre-assign status) inherited from the ratified
  baseline.
- The two-challenge-surfaces ruling (Determination 6) operationalises the
  CAND-0118 successor guidance precisely.
- Boundary tables (confidence classes; acceptance-state contrast; metadata
  responsibilities) give successors unambiguous citation targets.
- Open-area closure is explicit: A.2, A.4, A.5 (bounded), A.6 (bounded),
  A.7, A.9 (bounded) resolved; A.3 and A.1's remainder routed.

## Evidence Assessment

Classification coverage is complete. Every determination is graded: accepted
(F3-D1–D9), provisionally accepted (F3-D10), Working Model ratified at
responsibility grade (metadata structure), or authored-semantics (relationship
ladder rungs, acceptance policy mechanics) with declared refinement paths. No
unsupported claims were found; no speculation is presented as fact. The one
deliberate authorial content area (relationship ladder rung semantics) is
flagged in Risks as expected-refinement, not defect.

## Risk Assessment

The ADR does not under-weight material risks. The most significant residual
exposures are correctly identified: ladder conflation between Fact Status and
Relationship Acceptance State, and confidence leakage into status. One
risk-class item is recorded as an observation below (O-2): the relationship
ladder's middle rungs (Supposed, Evidenced) carry authored semantics at
reduced source depth — acceptable at this grade because the ADR declares the
grade and the refinement owner.

## Missing Alternatives Assessment

No material missing alternatives. Two further sub-options were considered by
the reviewer and judged unnecessary at this scope: (a) decay-as-derived-
computation vs decay-as-state — resolved implicitly by the first-class
artefact ruling and persistence requirement; (b) promotion-pipeline variants
beyond Derived From entry — foreclosed by ADR-0116 Determination 3's routing.

## Reproducibility Assessment

**DR-01: PASS.** A competent architect using only the candidate and its cited
evidence can reconstruct the decision: each determination's chain runs from a
cited accepted decision or ratified ruling through an explicit boundary
ruling to a conclusion, and every authored element declares its grade and
refinement owner. No oral knowledge or unrecorded constraint is required.

## Anti-Pattern Register

| # | Anti-Pattern | Result |
|---|---|---|
| AP-01 | Solution Looking For Problem | Not found — problem bounded before any decision text |
| AP-02 | Single Option ADR | Not found — 5 options + 3 sub-options |
| AP-03 | No Trade-Off Analysis | Not found — gains/surrenders explicit per option family |
| AP-04 | Benefits Only | Not found — 4 costs/trade-offs, 5 risks |
| AP-05 | Appeal To Authority | Not found — citations are evidence, not authority appeals |
| AP-06 | Architectural Vagueness | Not found — all ratified terms defined or table-bound |
| AP-07 | No Consequence Analysis | Not found |
| AP-08 | Missing Evidence | Not found — all claims carry source locators |
| AP-09 | No Revisit Guidance | Not found — refinement grades, named owners, F3-D10 revision condition |
| AP-10 | Governance As Justification | Not found — architecture, not process, justifies |

## Improvement Recommendations

| # | Severity | Location | Issue | Recommendation | Disposition |
|---|---|---|---|---|---|
| F-1 | Minor | Follow-On Considerations / Determination 8 Behaviour row | Relationship behaviour classes not explicitly separated from ADR-0117's Assertion behaviour profiles, and no owner named for reconciliation | Record the two families as distinct and route alignment to CAND-0126 | **Remediated during authoring** (editorial bullet added before review close) |
| O-1 | Observation | Determination 8 | Single determination carries four concerns (lifecycle stages, acceptance policy, acceptance state, metadata structure) — dense but coherent | None required; successors cite sub-headings by reference | Recorded |
| O-2 | Observation | Determination 8 (ladder) | Middle rung semantics (Supposed, Evidenced) authored at reduced source depth | Expected refinement by CAND-0126; already declared in Risks and the determination's grade note | Recorded |

No Critical findings. No Major findings. No required remediation remains.

## Readiness Recommendation

**Ready For Determination.** The candidate is structurally complete against
the 11-section canonical structure, scores 49/50 (PASS band), passes DR-01,
and carries no critical or major findings. The single Minor finding was
remediated during authoring; the two observations are successor-facing and
non-blocking. Per commission scope, no readiness determination is performed
as part of this review; ADR-Determine awaits the next commission.
