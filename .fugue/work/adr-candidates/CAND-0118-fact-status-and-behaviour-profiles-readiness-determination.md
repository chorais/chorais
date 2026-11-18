**Determination Number:** RD-CAND-0118
**Candidate:** CAND-0118 — Fact Status and Behaviour Profiles
**Determination Date:** 2026-11-11
**Path Used:** A (Quality only)
**DECOR Status:** No DECOR Assessment Present.
**Inputs Consumed:**
  - `.fugue/work/adr-candidates/CAND-0118-fact-status-and-behaviour-profiles.md` (candidate under determination)
  - `.fugue/work/adr-candidates/CAND-0118-fact-status-and-behaviour-profiles-quality-review.md` (quality assessment — 49/50 PASS, DR-01 PASS, Q-09A PASS, AP-01…AP-10 not found)
  - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified baseline)
  - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified baseline; F-2 carry-forward)
  - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md`, `ECOS-F-04-adr-authoring-backlog.md`, `ECOS-F-05-architectural-understanding-review.md` (supporting material)

# CAND-0118 Readiness Determination — Fact Status and Behaviour Profiles

## Quality Result (consolidated)

**49 / 50 — PASS (Strong ADR).** DR-01 PASS (decision reproducible from the
ADR and its cited evidence). Q-09A Challenge-and-Demotion Integrity: PASS.
Q-10 Facthood Constitutional Test: 5/5. No Critical or Major findings; one
Minor finding (F-1, editorial) — **remediated during authoring** — and two
Observations (O-1 authored-semantics grade; O-2 outcome-semantics pointers —
O-2 also remediated via Follow-On Considerations). No anti-patterns detected.

## D-01 Facthood Sufficiency — SATISFIED

The candidate establishes all five required elements: Fact Definition
(D1 — Fact = Assertion + Fact Status; facthood a property, not an artefact);
the Fact Status Ladder (D2 — five rungs with definitions, authority and
evidence expectations, promotion criteria); Scope (D5 — global, singular,
canonical; domain-scoped rules; context-scoped derived evaluations);
Authority (D3 — graduated assignment); Evolution (D4 — governed
challenge/review/promotion/demotion with recorded history). **F1-OQ3 is
resolved architecturally**: who assigns (graduated by rung), can it change
(yes, governed evolution only), can Perspectives override (no — derived
evaluation only), can Collections assign divergent values (no — one
canonical status). The resolution is a positive architectural ruling, not a
deferral.

## D-02 ADR Alignment — SATISFIED

The candidate refines both ratified ADRs and redefines neither. ADR-0115:
the F1-D5 definition is refined with semantics ADR-0115 explicitly deferred
(its Non-Goals named F1-OQ3 as open); the governance/Lattice split in D6
restates ADR-0115 Determination 4's principle rather than altering it.
ADR-0116: D1–D7 refine exactly the four fields ADR-0116 Determination 3
attributed to CAND-0118 (Fact Status, Canonical Confidence, Evidence
per-behaviour requirements, Behaviour) without altering the Assertion's
structure, canonicality or self-containment. Terminology (Assertion, Fact,
Knowledge, Evidence, Confidence, Governance, Perspective) remains consistent
with the ratified definitions throughout; the ADR actively *enforces*
consistency via its D10 boundary table.

## D-03 Fact Status Assignment Readiness — SATISFIED

The assignment model is complete and coherent on all four questions: who
assigns (D3's graduated authority with admission defaults), who changes
(D4's promotion/demotion discipline), who challenges (D4's deliberately broad
challenger set), who authorises change (D6's governance acceptance rules).
The ratified triple **Synthesis proposes · Governance accepts · Lattice
records** is intact and mutually reinforced by three anchors: ADR-0115 D4
("Synthesis does not create authoritative facts"), F:7 §8 (proposal/decision
split), and F:7.2 (admissibility/acceptance). No additional foundational ADR
is required.

## D-04 Challenge and Demotion Integrity — SATISFIED

Challenge, review, promotion, demotion and invalidation remain distinct
concerns (D4). Challenge ≠ demotion is explicit (challenge creates Review
Required; status unchanged until a review outcome) and challenge ≠
invalidation is anchored to F:7.3. Demotion is evidence-driven with an
explicit forbidden-reasons list. Incontrovertible remains challengeable at a
higher threshold — no status is exempt from review. The governance/Lattice
boundary holds: governance conducts review; Lattice records the outcome.

## D-05 Confidence Model Readiness — SATISFIED

Canonical Confidence is defined as strength-of-belief, assertion semantics,
Lattice-owned, and independent of Fact Status (D7), with all four derived
confidence classes separated and routed: Relationship Confidence → Synaptic
(CAND-0119); Perspective Confidence → derived evaluation (CAND-0122,
including the F12-OQ1 note); Understanding Confidence → CAND-0123/0124;
Governance Confidence → CAND-0126. **F-2 is closed**: the confidence-semantics
attribution to CAND-0118 is confirmed, recorded in D7 and in Follow-On
Considerations. No reinterpretation risk identified for the four consumers.

## D-06 Behaviour Profile Readiness — SATISFIED

The four profiles are defined across the full dimension set (mutability,
authority discipline, evidence discipline, reconstruction, lifecycle,
mutation expectations, governance expectations) at responsibility grade
(D8), with behaviour explicitly separated from ownership (D9, per F:2.3),
governance (D6), Fact Status (D7's independence extended to lifecycle),
Perspective (D9), and Collection membership (D9 — adoption mechanism reserved
to CAND-0128). Profiles act as architectural behaviour classes; their
implementation representation is correctly excluded.

## D-07 Boundary Integrity — SATISFIED

No leakage into relationship models/confidence/governance (CAND-0119/0120),
perspective models (CAND-0122), understanding or engram models
(CAND-0123/0124), governance mechanisms (CAND-0126 — concepts consumed at
concept grade exactly as ECOS-F-04 sequencing note 1 prescribes), collection
governance (CAND-0128), or implementation design (history record structure,
storage and serialisation are Non-Goals). The F:7 consumption grade is the
correct one for Wave 2. Q-09 scored 5/5; no boundary findings.

## D-08 Dependency Readiness — SATISFIED

CAND-0119, CAND-0122, CAND-0123, CAND-0124, CAND-0126 and CAND-0128 may all
author against CAND-0118 without reopening Fact Status semantics:

- **CAND-0119** receives the confidence boundary table, the promotion/
  demotion provenance linkage, and the "Status Split" routing.
- **CAND-0122** receives the derived-evaluation pattern and F12-OQ1 routing.
- **CAND-0123/0124** receive the understanding-confidence separation and
  Engram lifecycle independence.
- **CAND-0126** receives the ratified seam (D6) it must fill with mechanisms;
  the review-consumers-before-closure rule is already recorded.
- **CAND-0128** receives the membership/behaviour-adoption split (D9).

The one sequencing dependency runs the other way: CAND-0126 ratifies the
mechanisms behind concepts this ADR assumes — an accepted, recorded pattern
(sequencing note 1), not a blocker.

## D-09 Architectural Completeness — SATISFIED

A future architect can answer all five questions from ADR-0118 plus the
ratified pair alone: What makes a thing a Fact? (D1/D2). Who says so? (D3).
Can that answer change? (D4). Under what authority? (D3/D6). Why is the
answer trusted? (D2's evidence/authority expectations per rung, D4's
provenance-recorded transitions, D5's traceability anchor, and the status
history requirement).

## Output 1 — Determination Summary

**Category C — Ready For Ratification.**

The candidate resolves the corpus's principal remaining open question
(F1-OQ3) with a graduated, source-anchored authority model; closes the F-2
carry-forward cleanly; ratifies behaviour profiles at the correct grade; and
maintains every stewardship boundary it inherited. Quality is PASS at 49/50
with DR-01 and Q-09A passing, no Critical or Major findings, and the sole
Minor finding already remediated. Dependencies on future ADRs are
concept-grade consumption under a recorded sequencing rule, not blockers.

## Output 2 — Findings Review

- **Critical:** none.
- **Major:** none.
- **Minor:** F-1 (self-referential "Accepted" rung wording) — **remediated
  during authoring**; no longer readiness-impacting.
- **Observations:** O-1 (rung definitions and profile semantics are the ADR's
  principal authored content, made under commission direction) — not a
  defect; noted for the disposition authority, whose ratification converts
  authored semantics to accepted semantics. O-2 ("Status Split"/"Status
  Archived" outcome semantics) — **remediated** via the Follow-On
  Considerations routing to CAND-0119's supersession alignment and the
  preservation boundary; successor-facing, not readiness-impacting.

## Output 3 — Dependency Assessment

**CAND-0118 may now serve as the authoritative Fact Status record** for all
Wave 3–6 successors. Rationale: the five facthood elements are established at
ruling grade; F1-OQ3 is closed with no reserved sub-questions beyond those
explicitly routed to successor ADRs; the confidence taxonomy unblocks four
successors simultaneously; and the behaviour vocabulary gives the lifecycle
discipline every subsequent model consumes. Downstream authors cite
CAND-0118 for Fact Status, confidence semantics separation and behaviour
profiles, and ADR-0115/ADR-0116 for ontology and assertion structure.

## Output 4 — Disposition Recommendation

**Recommend Ratification** — without conditions. Justification: architecture
sound (D-01…D-09 satisfied); quality PASS with no Critical/Major findings and
the Minor finding already applied; DR-01 PASS; boundaries clean; dependencies
satisfied within the recorded sequencing pattern. The disposition authority
should note O-1 when ratifying: the rung definitions (D2) and behaviour
profile semantics (D8) are authored content directed by the authoring
commission, and ratification is the act that accepts them into the
architectural record.

## Output 5 — Promotion Readiness

**Suitable for promotion**, subject to external authority, as:

```text
ADR-0117 — Fact Status and Behaviour Profiles
```

Corpus numbering confirmation: highest ratified ADR is ADR-0116; under the
Option A numbering policy recorded in ADR-0116's Numbering Note (corpus
numbers follow ratification order; candidate numbers are working
reservations), CAND-0118 promotes as **ADR-0117** and the candidate/corpus
offset continues. If optional-track CAND-0116 is later ratified it takes
corpus ADR-0118.

**Promotion-time editorial applications:** none outstanding. F-1 and O-2 were
applied at draft stage; the disposition-authority and header/provenance
rewrites follow the established corpus pattern at promotion (candidate file →
Dispositioned status; ratified header per the ADR-0115/0116 pattern). No
re-review is required for these mechanical transformations.

## Output 6 — Successor Guidance — CAND-0119 (Relationship Model)

- **Relationship Confidence Boundary.** Relationship confidence and strength
  are Synaptic properties of connections, never assertion properties (D7,
  D10 table). Confidence is independent of Fact Status in both directions;
  CAND-0119 should not model relationship confidence as an input that
  *determines* Fact Status — it may contribute evidence toward review
  outcomes (D4), and challenge thresholds may weigh it (F:7 §10), but the
  two scales remain separate.
- **Derived From.** The promotion pipeline (Synaptic evolving confidence →
  Lattice storing resulting knowledge, per ADR-0116 Determination 7) enters
  through Derived From; promoted derived knowledge admits at Supposed (D3's
  default) regardless of the confidence that produced it — confidence does
  not pre-assign status.
- **Supersedes.** Determination 4's promotion-provenance requirement (reasons
  recorded, no rung skipping) applies to supersession chains: supersession
  events affecting status are status-evolution events and inherit D4's
  recording discipline. CAND-0119 owns the supersession vocabulary; keep it
  aligned with the status-evolution event classes (promotion, demotion,
  challenge, review outcome).
- **Status Split Alignment.** The "Status Split" review outcome (D4) routes
  to CAND-0119's supersession alignment — when review splits one Assertion's
  concern into multiple Assertions, the supersession/vocabulary model must
  express the split lineage. CAND-0119 authors it; CAND-0118 does not.
- **Challenge Interaction Rules.** F:7 §9's challenge reasons include
  Relationship Conflict and Perspective Conflict: relationship-side conflicts
  may constitute **evidence input** to a Fact Status review (D4), but forming,
  classifying or resolving relationship contradiction is Synaptic's concern
  and never directly demotes an Assertion. Challenges *against*
  relationships follow governance challenge rules (F:7.3); challenges
  *against Assertions* route through D4. CAND-0119 should keep the two
  challenge surfaces distinct.

## Determination Outcome

```text
Readiness:      READY (Category C — Ready For Ratification)
Path:           A — no DECOR Assessment Present
Quality:        49/50 PASS · DR-01 PASS · Q-09A PASS
Dependencies:   Satisfied (concept-grade consumption per sequencing note 1)
Recommendation: Recommend Ratification as ADR-0117
                Promotion authorised subject to external authority
```

This determination is advisory. Ratification, promotion and disposition are
external authority acts.
