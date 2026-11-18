# ADR Quality Review — CAND-0131 Discovery Context Model

**Candidate reviewed:** CAND-0131 — Discovery Context Model
(`.fugue/work/adr-candidates/CAND-0131-discovery-context-model.md`)
**Review date:** 2026-11-11
**Reviewer role:** ADR Quality Review (ECOS-F method)

## Inputs Consumed

```text
Candidate ADR          .fugue/work/adr-candidates/
                       CAND-0131-discovery-context-model.md
                       (read in full)

Architecture Analysis  the reviewed ECOS-F extraction package
Package                fulfils the analysis-package role for this
                       commission (established programme precedent):
                       - .fugue/work/adr-extraction/
                         ECOS-F-01-adr-candidate-register.md
                         (CAND-0131 entry — sources discovery-model.md
                         §10–16 and Addendum A; confidence gradings)
                       - ECOS-F-02-adr-clustering.md
                       - ECOS-F-03-adr-dependency-graph.md
                       - ECOS-F-04-adr-authoring-backlog.md
                         (Wave 7 split — context to CAND-0131,
                         ranking to CAND-0132)
                       - ECOS-F-05-architectural-understanding-review.md

Primary source         .fugue/history/ECOS-ecosystem-expansion/
                       ECOS-F/shared-understanding/discovery-model.md
                       (F:9 — §10–16, Addendum A, Findings
                       F:9.1–F:9.14, Open Questions F9-OQ1–OQ5,
                       Future Concerns F9-FC1–FC8; load-bearing
                       passages verified during review, including
                       F9-OQ3 wording, F9-OQ5 wording, both decay
                       taxonomies, Addendum A merge rules,
                       materialisation targets and the physical-
                       pruning reconstruction list)

Ratified corpus        docs/adr/ADR-0115 … ADR-0126 (consumed by
                       reference; ADR-0126 Determination 8 deferral,
                       Determination 9 CAND-0131 contract and the
                       Determination 10 disposition table verified
                       against the candidate's consumption claims,
                       including its F9-OQ1 → Determination 2 and
                       F9-OQ4 → Determination 3 citations)
```

## Criterion Scores

### Q-01 Problem Clarity — 5 / 5

The Problem Statement is precise and bounded: seven numbered
requirements, each traceable to a commission outcome, a ratified
routing or a source finding. Importance is demonstrated concretely —
the ADR-0126 context-structure deferral is undischarged, F9-OQ3 and
F9-OQ5 are open, the two decay taxonomies conflict, and five successor
candidates cannot author against unratified context semantics. The
closing statement (the discovery layer's central behavioural claim
rests on an unratified notion of context) is a correct and verifiable
consequence claim.

### Q-02 Context Sufficiency — 4 / 5

Context lists the ratified baseline with per-ADR annotations, a
faithful and unusually detailed summary of the F:9 context material
(§10–16, Addendum A, findings, questions and future concerns), and
the ADR-0126 deferral and routing that motivate the ADR. One point
withheld: the candidate's boundary claims rely on ratified corpus
vocabulary — the Understanding Input contract (ADR-0123), the
Visibility instrument (ADR-0124), the Collection Governance Profile
(ADR-0125), the ADR-0126 pipeline and provenance classes — whose full
semantics require cross-reference to the upstream records. Each is
summarised inline at point of use, but a maintainer resolving a
boundary dispute must read the upstream ADRs. This is inherent to a
layered-architecture ADR and consistent with the ratified corpus
style; it is not a blocker.

### Q-03 Alternatives Assessment — 5 / 5

Six genuine options spanning statefulness (stateless request bundles),
structure (monolith, result cache), and boundary (understanding
construct, governance artefact), against the selected composite
family. Each rejected option is disposed in Alternatives Rejected with
a distinct, non-strawman architectural reason — AR-2's immutability/
window contradiction argument and AR-3's traversal-inversion and
provenance-direction arguments are genuinely architectural, not
preference statements.

### Q-04 Decision Justification — 5 / 5

The reasoning chain is complete: Decision Drivers map to source
findings, Addendum A semantics and ratified invariants; each
determination carries its citations; the F9-OQ3 weighting resolution
derives from the open question's enumerated classes plus the
ADR-0124/0126 boundaries rather than preference; the decay
reconciliation is argued from both source taxonomies with an explicit
absorption claim (Maximum Chain Length is a Windowed Context
specialisation) rather than silent renaming.

### Q-05 Consequence Awareness — 5 / 5

Benefits, trade-offs (immutability growth cost, the coexistence of two
weighting notions, window-semantics complexity, the honest
degradation ladder) and costs (lineage overhead, provenance
discipline, governance gating of pruning) are explicit, plus six
risks with specific mitigations. No benefits-only pattern.

### Q-06 Architectural Soundness — 5 / 5

The decision directly solves the stated problem. The composite
family (six classes, one identity), immutable states, additive
accumulation, the four-mode decay taxonomy, window control, snapshot
visibility classes and lineage-complete provenance cohere as a layer
that consumes every ratified invariant it touches without redefining
one. The eleven-entry boundary preservation record verifies the
invariants, and the context-participation mapping respects the
non-reorderable ADR-0126 pipeline (participation wholly inside stage
3, faces at request/result/visibility/collection boundaries).

### Q-07 Evidence Quality — 5 / 5

Every load-bearing claim cites F:9 sections, findings, Addendum A
rules or ratified ADR determinations. Reviewer verification confirmed
the accuracy of the key citations: F9-OQ3 and F9-OQ5 wordings, the
two decay taxonomies, Addendum A merge rules (Source Branches, Merge
Timestamp, Merge Origin), the four materialisation targets, the
reconstruction list, and the ADR-0126 determination citations
(F9-OQ1 → D2, F9-OQ4 → D3, the D8 deferral and D9 contract).
Structures remain explicitly at responsibility grade; field-level
weighting mechanics are deferred per F9-FC6 rather than invented. No
speculation presented as fact.

### Q-08 Future Maintainability — 5 / 5

Terms are defined at point of use; the candidate carries two durable
mnemonics ("Discovery finds, Context remembers, Understanding
interprets" and "a snapshot shares the journey, not the knowledge")
that encode boundary doctrine in repeatable form; the immutable-state/
no-revision lifecycle is explicitly distinguished from artefact
revision; revisit guidance is explicit (deferred questions with named
venues, Follow-On F-1…F-6, risk mitigations).

### Q-09 Traceability — 5 / 5

Mandatory provenance block with by-reference source refs and the
commission recorded; per-determination citations; a disposition table
accounting for every routed concern (F9-OQ3, F9-OQ5, the ADR-0126
deferral, Addendum A), every inherited source question and future
concern (F9-OQ1/OQ2/OQ4, F9-FC1–FC8, F8-OQ2, F8-FC2) with class and
owner, plus a recorded reconciliation entry for the commission's
absent named source. Nothing silently resolved.

### Q-10 Governance Independence — 5 / 5

The argument is architectural end to end: context identity, immutable
states, accumulation and composition rules, weighting ownership,
snapshot visibility semantics and lineage obligations stand on
architecture and cited evidence. Fugue/ECOS-F references appear only
as provenance and status metadata; removing them would not weaken any
determination.

## Total Score

**49 / 50 — PASS** (Strong ADR band, 40–50)

## Strength Assessment

- Context identity is crisp: Accumulated Discovery State as a
  Composite Construct with six exhaustive negations, cleanly
  differentiating context from capability, governance,
  understanding, interpretation, storage and result types.
- The weighted-decay reconciliation is an honest merger of two source
  taxonomies with an explicit absorption claim — no mode discarded,
  none silently renamed — discharging ADR-0126's Addendum A
  reconciliation obligation exactly as routed.
- The F9-OQ3 resolution separates participation mechanics (D2) from
  the weighting model (D5) and fences weighting against governance
  policy, ranking and acceptance — resolving the commission's label
  divergence by resolving both readings.
- Snapshot visibility ("shares the journey, not the knowledge")
  resolves F9-OQ5 with a principled, enforceable rule: resumption
  always evaluates under the resumer's own visibility context,
  fail-closed — the Mesh class correctly reserved with mechanics
  deferred to F9-FC3.
- The reconstructability ladder (Full / Partial / Unavailable)
  consumes the ratified ADR-0122 pattern without redefining it and
  makes context loss explicit rather than silent.

## Evidence Assessment

Classification coverage is complete: settled principles cited per
claim; structures explicitly at responsibility grade with field-level
functions deferred per F9-FC6, matching the register's confidence
gradings (structures Provisional; provider architecture Future). The
reviewer independently verified the candidate's key source citations
and found no drift. No unsupported claims found.

## Risk Assessment

The candidate under-weights nothing material. Residual risks are
self-declared (R-1…R-6) with specific mitigations. The two standing
conflation risks (context weighting vs ranking weighting, R-1;
snapshot sharing as a visibility-leak vector, R-2) are fenced both by
determination boundaries and by successor contracts. Register-level
matters are recorded rather than silently absorbed (see Observations).

## Missing Alternatives Assessment

No credible missing option identified. A "context as governance-
stewarded artefact" alternative is genuinely examined (OC-5/AR-5) and
rejected on authority grounds; a "distributed context" alternative
would be premature — cross-lattice semantics are deferred to the
exchange foundations (F9-FC3), and authoring them now would resolve a
question the programme has routed elsewhere.

## Reproducibility Assessment (DR-01)

**PASS.** A competent architect working only from the ADR and its
cited evidence reconstructs: the context identity (from F:9 §10–14,
F:9.1 and the negation set), the six-class family (from the ADR-0126
Determination 8 deferral), the composition and merge rules (from F:9
§14 and Addendum A), the decay taxonomy (from the two source
taxonomies and the explicit reconciliation), the weighting ownership
(from F9-OQ3's enumerated classes plus the ADR-0124/0126 boundaries),
the snapshot visibility classes (from F9-OQ5 plus the ADR-0124
instrument), and the lineage and reconstructability obligations (from
Addendum A and the F:9 §15 continuation). No oral knowledge or
missing analysis is required.

## Anti-Pattern Register

```text
AP-01 Solution Looking For Problem   not found — problem bounded
                                     and demonstrated (Problem
                                     Statement P-1…P-7; DD-1…DD-8)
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
AP-06 Architectural Vagueness        not found — all six structures
                                     carry responsibility lists;
                                     semantics are stated as
                                     enforceable rules (immutable
                                     states, monotonic narrowing,
                                     fail-closed resumption)
AP-07 No Consequence Analysis        not found — Benefits/Trade-offs/
                                     Costs plus Risks R-1…R-6
AP-08 Missing Evidence               not found — every load-bearing
                                     claim cited and reviewer-
                                     verified
AP-09 No Revisit Guidance            not found — deferred questions
                                     with named venues; F-1…F-6;
                                     risk mitigations state revisit
                                     conditions
AP-10 Governance As Justification    not found — governance is a
                                     consumed boundary, never the
                                     reason
```

## Findings Register

No Critical findings. No Major findings. No Minor findings.
No outstanding remediation.

### Observations (4) — recorded, non-blocking

```text
O-1  Commission label divergence, reconciled: the commission labels
     F9-OQ3 "Context Participation" and F9-OQ5 "Context Lineage";
     the source and ADR-0126 define them as Activation Weighting and
     Snapshot Visibility. The candidate reconciles both readings
     explicitly — participation mechanics (Determination 2) and
     lineage obligations (Determination 6) are ratified, and the
     source-defined questions are resolved as defined (Determination
     5, Determination 6). No semantic conflict remains; the
     reconciliation is recorded in the Status section and the D10
     disposition table.

O-2  Absent named source: the commission names
     `discovery-context-model.md` as a primary source; no such file
     exists in the extraction corpus — the context material is fully
     contained in `discovery-model.md` §10–16 and Addendum A per
     ECOS-F-01. The candidate records this in the provenance block
     and as a D10 register-reconciliation entry. Register-level
     matter for the readiness determination; no architectural impact.

O-3  CAND-0132 title divergence, inherited: per ADR-0126 (Observation
     O-1 of its quality review; authority disposition evidence
     basis), ECOS-F-01 titles CAND-0132 the Discovery Ranking
     Strategy Model while the ADR-0126 successor guidance directs a
     subscription contract against it. CAND-0131 carries both
     contracts for CAND-0132 (Determination 9; Follow-On F-1) and
     correctly leaves reconciliation to the authority act preceding
     CAND-0132 commissioning.

O-4  F9-FC5 (discovery analytics) remains Deferred without an owner
     until explicitly claimed — a pre-existing register state the
     candidate correctly preserves rather than silently claims
     (D10; Follow-On F-5). No silent resolution.
```

## Improvement Recommendations

None outstanding. For future waves: the Q-02 corpus-vocabulary
reliance is a standing property of the layered corpus style and is
adequately mitigated by inline summaries; no action required. The
register-level matters in O-2 and O-3 are for the readiness
determination and any authority act, not for this review.

## Readiness Recommendation

**READY** — the candidate is structurally complete against
AC-01…AC-10 of the authoring commission (identity D1; F9-OQ3 resolved
D2/D5; sources D3; composition D4; chain semantics and the weighted-
decay reconciliation D5; F9-OQ5 resolved D6; structures D7; lifecycle
D8; successor contracts D9; dispositions and boundary record D10),
scores 49/50 (PASS band), carries DR-01 PASS, no Critical, Major or
Minor findings, and no outstanding remediation. Suitable for readiness
determination by the established method.
