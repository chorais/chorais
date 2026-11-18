# ADR Quality Review — CAND-0130 Discovery Model

**Candidate reviewed:** CAND-0130 — Discovery Model
(`.fugue/work/adr-candidates/CAND-0130-discovery-model.md`)
**Review date:** 2026-11-11
**Reviewer role:** ADR Quality Review (ECOS-F method)

## Inputs Consumed

```text
Candidate ADR          .fugue/work/adr-candidates/
                       CAND-0130-discovery-model.md
                       (read in full, including remediations)

Architecture Analysis  the reviewed ECOS-F extraction package
Package                fulfils the analysis-package role for this
                       commission (established programme precedent):
                       - .fugue/work/adr-extraction/
                         ECOS-F-01-adr-candidate-register.md
                         (CAND-0130 entry, CAND-0131/0132 entries)
                       - ECOS-F-02-adr-clustering.md
                       - ECOS-F-03-adr-dependency-graph.md
                       - ECOS-F-04-adr-authoring-backlog.md
                         (Wave 7 positioning)
                       - ECOS-F-05-architectural-understanding-review.md

Primary source         .fugue/history/ECOS-ecosystem-expansion/
                       ECOS-F/shared-understanding/discovery-model.md
                       (F:9, read in full — §1–22, Findings
                       F:9.1–F:9.14, Open Questions F9-OQ1–OQ5,
                       Future Concerns F9-FC1–FC8)

Ratified corpus        docs/adr/ADR-0115 … ADR-0125 (consumed by
                       reference; ADR-0124 Visibility instrument and
                       ADR-0125 Determinations 5 and 9 verified
                       against the candidate's consumption claims)
```

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement is precise and bounded: seven numbered
requirements, each traceable to a commission outcome, a ratified
routing or a source finding. Importance is demonstrated concretely —
understanding has no ratified input source, ADR-0125's routed
visibility and ordering obligations remain undischarged, and the
discovery-family ADRs have no foundation. No solution-looking-for-
problem pattern.

### Q-02 Context Sufficiency — 4 / 5

Context lists the ratified baseline with per-ADR annotations, the
corpus references that anticipate discovery, and a faithful summary
of the F:9 source. One point withheld: the candidate's consumption
claims rely on ratified corpus vocabulary — Visibility instrument
(ADR-0124), Understanding Input contract (ADR-0123), Registry
Artefact class pattern (ADR-0119/0123), Collection Governance
Profile (ADR-0125) — whose full semantics require cross-reference to
at least four ratified ADRs. Each is summarised inline at point of
use, but a maintainer resolving a boundary dispute must read the
upstream records. This is inherent to a layered-architecture ADR and
consistent with the ratified corpus style; it is not a blocker.

### Q-03 Alternatives Assessment — 5 / 5

Six genuine options spanning identity (search endpoint, stateless
service, understanding subsystem), boundaries (collection-mediated,
ungoverned) and the selected capability model. Each rejected option
is disposed in Alternatives Rejected with a distinct, non-strawman
architectural reason traceable to source findings or ratified
invariants.

### Q-04 Decision Justification — 5 / 5

The reasoning chain is complete: Decision Drivers map to source
findings and ratified invariants; each determination carries its
citations; the pipeline, visibility semantics and ranking boundaries
each derive from identified obligations (routed decisions, F:9
findings, ADR-0124/0125 invariants) rather than preference.

### Q-05 Consequence Awareness — 5 / 5

Benefits, trade-offs (normative pipeline cost; union-visibility
surprise; incompleteness until CAND-0131/0132 author) and costs
(provenance overhead, registry obligations) are explicit, plus five
risks with mitigations. No benefits-only pattern.

### Q-06 Architectural Soundness — 5 / 5

The decision directly solves the stated problem. Discovery identity,
the canonical pipeline, fail-closed union visibility, bounded
strategy-driven ranking and reference-based results cohere as a
layer that consumes every ratified invariant it touches without
redefining one. The boundary preservation record verifies ten
invariants unchanged.

### Q-07 Evidence Quality — 5 / 5

Every load-bearing claim cites F:9 findings/sections, F:8/F:7
sources, or ratified ADR determinations. Provisional candidate
schemas from the register are not presented as settled; structures
are explicitly at responsibility grade with field-level
materialisation deferred. No speculation presented as fact.

### Q-08 Future Maintainability — 5 / 5

Terms are defined at point of use; the scope-intersects /
visibility-unions / denial-fails-closed summary gives a durable
mnemonic; revisit guidance is explicit (deferred questions with
owners, Follow-On F-1…F-8, risk mitigations). Unexplained-term and
opaque-decision indicators absent.

### Q-09 Traceability — 5 / 5

Mandatory provenance block with by-reference source refs; per-determination
citations; a routed-decision disposition table accounting for every
received route (F8-OQ2, F8-FC2, multi-collection visibility,
ordering obligation) and every source question (F9-OQ1…OQ5) and
future concern (F9-FC1…FC8) with class and owner.

### Q-10 Governance Independence — 5 / 5

The argument is architectural end to end: capability identity,
pipeline precedence, visibility enforcement semantics, ranking
prohibitions. Fugue/ECOS-F references appear only as provenance and
status metadata; removing them would not weaken any determination.

## Total Score

**49 / 50 — PASS** (Strong ADR band, 40–50)

## Strength Assessment

- Discovery identity is crisp and exhaustively differentiated
  (Candidate Knowledge Construction; five explicit negations).
- The canonical pipeline converts a routed obligation into a
  normative, enforceable architecture with monotonic-narrowing
  propagation and fail-closed failure behaviour.
- The multi-collection visibility resolution (scope intersects,
  visibility unions, denial fails closed) reconciles F:8.6's
  collection-boundary stance with F:9.6's direct-fabric requirement
  without redefining either.
- F9-OQ1 is resolved with architectural economy: distinct goal
  classes, Registry Artefact status for the Discovery Goal, explicit
  non-convergence deferral.
- The ranking prohibition list (what discovery must not do) is as
  developed as the permission list — a strong anti-leakage posture.

## Evidence Assessment

Classification coverage is complete: settled principles (F:9.1–9.14)
cited per claim; provisional schemas labelled as responsibility
grade; register-graded confidence (structures Provisional, goal
relationship Open, provenance detail Open, provider Future)
respected by the dispositions. No unsupported claims found. The
Pathfinder stewardship attribution is cited to ECOS-F-01 nomenclature.

## Risk Assessment

The candidate under-weights nothing material. Residual risks are
self-declared (R-1…R-5) with mitigations. The single-lattice
assumption is correctly fenced (R-4, F-5) rather than silently
extended. One register-level risk is recorded rather than resolved:
the CAND-0132 title divergence (see Observations).

## Missing Alternatives Assessment

No credible missing option identified. A "federated discovery"
alternative would be premature — cross-lattice discovery is
explicitly deferred to the exchange foundations (F9-FC3), and
authoring it now would resolve a question the programme has routed
elsewhere.

## Reproducibility Assessment (DR-01)

**PASS.** A competent architect working only from the ADR and its
cited evidence reconstructs: the capability identity (from F:9.1 and
the negation set), the pipeline (from the routed obligation and
F:9 §3/§22), the visibility semantics (from F:8.6 + F:9.6 + ADR-0124
instrument independence), the ranking boundaries (from F:9.3 and the
ADR-0124/0116/0122 invariants), and the goal-class resolution (from
F9-OQ1 plus the ADR-0123 registry-artefact pattern). No oral
knowledge or missing analysis is required.

## Anti-Pattern Register

```text
AP-01 Solution Looking For Problem   not found — problem bounded
                                     and demonstrated (Problem
                                     Statement; DD-1…DD-8)
AP-02 Single Option ADR              not found — six genuine options;
                                     AR-1…AR-5 dispose five with
                                     distinct reasons
AP-03 No Trade-Off Analysis          not found — Trade-offs and Costs
                                     explicit in Consequences
AP-04 Benefits Only                  not found — costs and risks
                                     recorded
AP-05 Appeal To Authority            not found — justification cites
                                     findings and invariants, never
                                     authority acts
AP-06 Architectural Vagueness        not found — all structures carry
                                     responsibility lists; semantics
                                     summarised (scope intersects,
                                     visibility unions, denial fails
                                     closed)
AP-07 No Consequence Analysis        not found — Benefits/Trade-offs/
                                     Costs plus Risks R-1…R-5
AP-08 Missing Evidence               not found — every load-bearing
                                     claim cited
AP-09 No Revisit Guidance            not found — deferred questions
                                     with owners; F-1…F-8; risk
                                     mitigations state revisit
                                     conditions
AP-10 Governance As Justification    not found — governance is a
                                     consumed boundary, never the
                                     reason
```

## Findings Register

### Minor Findings (2) — both remediated during authoring, before review close

```text
F-1  Location:    Determination 8, Discovery Request / Result
                  structure blocks.
     Reason:      the compact column layout rendered "Lineage" and
                  "Context" as wrapping fragments, making compound
                  labels ("Lineage Context", "Context Context")
                  ambiguous against the nine ratified
                  responsibilities named in prose.
     Remediation: blocks rewritten as explicit vertical
                  enumerations of the nine responsibilities
                  (Identity, Purpose, Scope, Constraints,
                  Collection Context, Visibility Context,
                  Governance Context, Lineage, Metadata).
     Status:      Remediated During Authoring — verified present.

F-2  Location:    Determination 2, Discovery Scope table.
     Reason:      the Understanding → Engrams scope mapping was
                  presented without inline rationale, leaving the
                  collapse of two source scope labels (F:9 §5 lists
                  Engrams and Understanding separately) apparently
                  silent.
     Remediation: rationale added after the table — understanding
                  artefacts are Engrams (ADR-0122); no separate
                  understanding-artefact class exists to scope;
                  compound scopes add no classes beyond their
                  ratified expansions.
     Status:      Remediated During Authoring — verified present.
```

No Critical findings. No Major findings. No outstanding remediation.

### Observations (2) — recorded, non-blocking

```text
O-1  CAND-0132 title divergence: ECOS-F-01 titles CAND-0132 as the
     Discovery Ranking Strategy Model; the authoring commission
     additionally directs a subscription consumption contract
     against CAND-0132. The candidate records both contracts and
     flags the divergence for authority reconciliation
     (Determination 9; Follow-On F-2). No semantic conflict: the
     two contracts are independent. Register-level matter for the
     readiness determination and any authority act.

O-2  Single-lattice assumption: the candidate assumes one logical
     Lattice per the source (F:9-FC3) and fences the assumption
     (R-4, F-5). Cross-lattice semantics must be authored in the
     Wave 8/9 distributed-fabric and exchange ADRs; this ADR's
     deferral is the correct disposition, not a gap.
```

## Improvement Recommendations

None outstanding — both minor findings were remediated during
authoring and are verified present in the reviewed text. For future
waves: the Q-02 corpus-vocabulary reliance is a standing property of
the layered corpus style and is adequately mitigated by inline
summaries; no action required.

## Readiness Recommendation

**READY** — the candidate is structurally complete against
AC-01…AC-10 of the authoring commission, scores 49/50 (PASS band),
carries DR-01 PASS, no Critical or Major findings, two Minor findings
both remediated during authoring, and no outstanding remediation.
Suitable for readiness determination by the established method.
