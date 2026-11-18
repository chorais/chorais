**Review Number:** QR-CAND-0118
**Reviewed Candidate:** CAND-0118 — Fact Status and Behaviour Profiles
**Review Date:** 2026-11-11
**Inputs Consumed:**
  - `.fugue/work/adr-candidates/CAND-0118-fact-status-and-behaviour-profiles.md` (candidate under review)
  - Analysis-package role: the reviewed ECOS-F extraction package (ECOS-F-01…05) per the authoring commission, together with the authoritative Shared Understanding sources (`knowledge-ontology.md` §9/F1-OQ3/F1-D5; `knowledge-foundations.md` F:2.3/F:2.5/F:2.6/F:2.7/F:2.13A; `governance-model.md` F:7.2/§8/§9/§10)
  - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified)
  - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified; quality-review carry-forward F-2)

# CAND-0118 ADR Quality Assessment — Fact Status and Behaviour Profiles

## Scoring Note

The commission defines criteria Q-01…Q-09, an additional integrity check
**Q-09A (Challenge and Demotion Integrity)**, and **Q-10 (Facthood
Constitutional Test)**. The ten scored slots are Q-01…Q-09 plus Q-10;
Q-09A is recorded as a distinct integrity check with its own verdict and
findings. The adr-quality framework's 0–5 scale, DR-01, AP register and
determination bands are applied unchanged.

## Criterion Scores

### Q-01 Problem Clarity — 5

The Problem Statement enumerates four bounded, open questions (facthood
semantics; status authority; scope and mutability; confidence and behaviour
semantics) and names the concrete failure modes of leaving them open
(Synthesis becoming an authoritative fact source contra ADR-0115 D4;
governance bottleneck with no recorded boundary; downstream ADRs unable to
draw confidence boundaries). The problem demonstrably exists: F1-OQ3 is
recorded as open in ADR-0115's Non-Goals and F-2 as a carry-forward in
ADR-0116's quality review.

### Q-02 Context Sufficiency — 5

The Context section restates every load-bearing anchor inline: the F1-D5
definition, the ladder values, F:2.3's behaviour dimensions, F:2.6/F:2.13A
canonicality, F:2.7 ownership split, and the F:7 governance concepts
(admissibility/acceptance, proposal rights, challenge, thresholds) with
their grades of confidence. A future architect can read this ADR and
ADR-0115/0116 alone — no interview corpus required.

### Q-03 Alternatives Assessment — 5

Four genuine option sets (status scope, mutability, behaviour modelling,
confidence placement), each with three credible options and the selected
option stated; Alternatives Rejected then records eleven rejected
alternatives with architectural reasons (Facts as separate artefacts, binary
facthood, per-collection/per-perspective status, immutability,
challenge-reactive demotion, unified confidence, governance-owned
confidence, behaviour-as-ownership, collection-only behaviour, Synthesis
assignment). No strawmen detected.

### Q-04 Decision Justification — 5

Every determination traces to ratified or reviewed material: D1 to F1-D5 and
ADR-0116 D3; D2's ladder to F1-D5's ratified values with semantics authored
under the commission's explicit direction; D3 to F1-OQ3, F:7 §8's
proposal/decision split and ADR-0115 D4; D4 to F:7.3/§9/§10; D5 to F:2.6 and
the Canonical Knowledge Principle; D6 to F:7.2 and ADR-0115 D4; D7 to
F:2.5/F:2.13A and the F-2 carry-forward; D8/D9 to F:2.3 and ADR-0116 D3.
Authored extensions (rung definitions, profile semantics) are flagged as
commission-directed and responsibility-grade rather than presented as
source-derived.

### Q-05 Consequence Awareness — 5

Consequences cover benefits, costs (permanent history obligation, workflow
overhead, profile-maintenance pressure), and trade-offs (canonical integrity
vs contextual flexibility; evolution vs immutability; property vs collection
uniformity). Risks each carry an explicit mitigation. No benefit-only
analysis.

### Q-06 Architectural Soundness — 4

The model is coherent: facthood as a property (D1), an ordered ladder of
acceptance positions (D2), graduated assignment authority (D3), evolution
discipline (D4), singular global scope with scoped rules and derived
evaluations (D5), and a clean governance/Lattice split (D6) form a consistent
whole. The confidence taxonomy (D7) and behaviour semantics (D8–D9) are
internally consistent with it.

Deduction — one self-referential definition weakens D2 (see Finding F-1):
the **Accepted** rung is defined as "adopted into an accepted position" and
its meaning as "adopted… into an accepted body of knowledge", circling on the
rung's own name. The true differentiator (judgement-based adoption without
formal recorded evidence, versus Supposed's unevaluated recording) is present
but obscured. Fix is a one-sentence restatement; nothing structural.

### Q-07 Evidence Quality — 5

Claims are consistently anchored: quoted principles carry their source
locators (F1-D5, F:2.3, F:2.6, F:2.13A, F:7.2, F:7 §8/§9/§10, ADR-0115 D4,
ADR-0116 D3/D5); F:7 is consumed at the grade the backlog's sequencing note 1
prescribes; authored content is labelled as commission-directed or
responsibility-grade. No speculation presented as source-derived.

### Q-08 Future Maintainability — 5

Explicit handoffs per successor (CAND-0119, 0122, 0123/0124, 0126, 0128) with
the exact determinations they refine; F1-OQ3 and F-2 closures recorded so the
carry-forward ledger is current; revisit discipline present via the
review-against-CAND-0126 rule; follow-on flags for status-history
representation and review-outcome semantics.

### Q-09 Boundary Discipline — 5

No leakage. Relationship confidence/strength/vocabulary remain CAND-0119's;
perspective confidence CAND-0122's; understanding confidence CAND-0123/24's;
collection membership/visibility/behaviour-adoption CAND-0128's; governance
mechanisms CAND-0126's — with F:7 consumed at concept grade only, exactly as
the backlog prescribes. Implementation representation (history records,
storage, serialisation) is excluded. The boundary table in D10 strengthens
rather than blurs these lines.

### Q-09A Challenge and Demotion Integrity — PASS

- Challenge, review, promotion and demotion are distinct concerns (D4);
  challenge creates Review Required and does not alter status.
- Demotion is evidence-driven with an explicit forbidden-reasons list
  (challenge alone, disagreement, alternative interpretation).
- Promotion and demotion reasons are recorded; status history is a ratified
  requirement (D4).
- Governance/Lattice boundary intact (D6); no automatic demotion; challenge
  ≠ rejection; confidence ≠ status (D7); governance acceptance state ≠ Fact
  Status — with the "Accepted" vocabulary collision explicitly ruled on
  (D10). No anti-pattern instances found.

### Q-10 Facthood Constitutional Test — 5

The ADR answers the four constitutional questions self-sufficiently:

- *What makes a thing a Fact?* — D1/D2: an Assertion positioned on the
  ratified five-rung acceptance ladder.
- *Who says so?* — D3: graduated assignment authority; default Supposed at
  admission; humans/sanctioned processes to Accepted; mechanically verified
  evidence to Evidenced; governance acts only to Authorised/Incontrovertible;
  Synthesis proposes, never assigns.
- *Can that answer change?* — D4: yes, through governed evolution only.
- *Under what authority?* — D3/D6: governance determines whether status may
  change; Lattice records that it did.

A new architect could operate the model from this ADR plus the ratified pair
alone.

## Total Score

**49 / 50 — PASS (Strong ADR)**

| Q-01 | Q-02 | Q-03 | Q-04 | Q-05 | Q-06 | Q-07 | Q-08 | Q-09 | Q-10 | Total |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 5 | 5 | 5 | 5 | 4 | 5 | 5 | 5 | 5 | 49 |

## Strength Assessment

- The four open questions are resolved with one coherent model rather than
  four loosely coupled rulings; scope, authority, evolution and confidence
  all derive from the same canonicality principle.
- The graduated assignment-authority model is the strongest architectural
  contribution: it resolves F1-OQ3 while preserving both "Synthesis does not
  create authoritative facts" and F:7 §8's proposal/decision split.
- The D10 boundary table pre-empts the conflation risks successor authors
  are most likely to hit, including the "Accepted" vocabulary collision.
- F-2 is resolved decisively and recorded as a closure, keeping the
  carry-forward ledger honest.

## Evidence Assessment

Classification coverage is complete: every ratified element carries its
decision/finding locator; every authored element is labelled
(commission-directed, responsibility-grade); F:7's consumption grade matches
ECOS-F-04 sequencing note 1. Unsupported claims found: none.

## Risk Assessment

The ADR's risk section is complete. One residual risk is inherent to the
sequencing rather than the text: until CAND-0126 ratifies, the acceptance
rules D6 assumes are concepts, not policy — correctly mitigated by the
review-consumers-before-closure rule, which should be honoured at Wave 5.

## Missing Alternatives Assessment

None material. A two-rung (draft/final) ladder was not enumerated as an
option but is subsumed under the rejected binary-facthood alternative. A
"time-decaying status" option was not considered — it belongs to Synaptic's
relationship decay domain (CAND-0119), not Fact Status, and its absence is
consistent with the source corpus, which assigns decay to relationships only.

## Reproducibility Assessment (DR-01)

**PASS.** The reasoning chain is self-sufficient: the option sets state the
alternatives, the Decision Drivers state the constraints, and each
determination shows its work from driver to ruling. A competent architect
with the ADR and its cited evidence would reconstruct the same decisions —
including the F-2 confirmation and the global-scope ruling, both of which
follow from the canonicality principle plus the cited source positions.

## Anti-Pattern Register

| # | Anti-Pattern | Verdict |
|---|---|---|
| AP-01 | Solution Looking For Problem | Not found — problem is bounded and evidenced as open (F1-OQ3, F-2) |
| AP-02 | Single Option ADR | Not found — four option sets, eleven rejected alternatives |
| AP-03 | No Trade-Off Analysis | Not found — per-option-set trade-offs in Consequences |
| AP-04 | Benefits Only | Not found — costs, trade-offs and risks present |
| AP-05 | Appeal To Authority | Not found — source decisions cited with their reasons, not their rank |
| AP-06 | Architectural Vagueness | Not found — all rungs, profiles and boundaries defined (one wording weakness recorded as F-1) |
| AP-07 | No Consequence Analysis | Not found |
| AP-08 | Missing Evidence | Not found — authored content is labelled as such |
| AP-09 | No Revisit Guidance | Not found — CAND-0126 review-before-closure; successor handoffs; follow-on flags |
| AP-10 | Governance As Justification | Not found — governance appears as a ratified architectural boundary, not as the reason for the decision |

## Findings Register

### Critical
None.

### Major
None.

### Minor

- **F-1 — Self-referential definition of the "Accepted" rung.**
  *Location:* Determination 2, Accepted rung (meaning and definition lines).
  *Reason:* "Adopted into an accepted position" and "adopted… into an
  accepted body of knowledge" circle on the rung's own name; the substantive
  differentiator from Supposed — adoption by curatorial judgement or informal
  review without requiring formal recorded evidence — is present but
  obscured, slightly weakening the ladder's definitional precision (the sole
  Q-06 deduction).
  *Improvement path:* restate the meaning as "a human actor or
  governance-sanctioned process has adopted the statement as part of a
  working knowledge position through curatorial judgement or informal review,
  without requiring formal recorded evidence". One sentence; no structural
  change.

### Observations

- **O-1 — Authored semantics beyond the dimension names.** The rung
  definitions (D2) and profile semantics (D8) extend F1-D5's and F:2.3's
  ratified names/dimensions under the commission's explicit direction. This
  is correctly flagged as commission-directed and responsibility-grade in the
  text and provenance; no action needed, but disposition reviewers should
  note this is the ADR's principal authoring content.
- **O-2 — "Status Split" and "Status Archived" review outcomes are named but
  not elaborated.** *Location:* Determination 4, review outcomes. *Reason:*
  the two outcomes touch supersession (CAND-0119) and preservation/archival
  (Iceberg) boundaries that this ADR correctly does not claim, but successor
  authors may look for their semantics here. *Improvement path:* the existing
  Follow-On Considerations could name these two outcomes under CAND-0119's
  supersession-alignment note; alternatively they can be authored there.
  Optional.

## Remediation Actions

**Required Actions:** None.

**Recommended Actions:**
- Apply F-1's one-sentence restatement of the "Accepted" rung meaning before
  (or during) readiness determination. Editorial; no re-review of surrounding
  content warranted.

**Optional Improvements:**
- O-2: add a pointer in Follow-On Considerations routing the "Status Split"
  and "Status Archived" outcome semantics to CAND-0119 (supersession) and the
  preservation boundary respectively.

## Readiness Recommendation

**Ready For Determination.**

Rationale: 49/50 PASS; DR-01 PASS; Q-09A PASS; no Critical or Major findings;
no required remediation. The single Minor finding (F-1) is editorial with a
provided fix and does not block determination. The ADR is ready for a formal
readiness determination under the standard commission pattern.
