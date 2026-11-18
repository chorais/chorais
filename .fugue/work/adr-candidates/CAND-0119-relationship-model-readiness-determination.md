# CAND-0119 Readiness Determination — Relationship Model

**Candidate:** CAND-0119 — Relationship Model
**Determination Date:** 2026-11-11
**Determination Role:** ADR-DETERMINE (Layer 6 — advisory; authority remains external)
**Path Used:** Path A (Quality only)
**DECOR Status:** No DECOR Assessment Present.

## Inputs Consumed

| Input | Reference |
|---|---|
| Candidate ADR | `.fugue/work/adr-candidates/CAND-0119-relationship-model.md` |
| Quality Assessment | `.fugue/work/adr-candidates/CAND-0119-relationship-model-quality-review.md` |
| Ratified Baseline | `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md`, `docs/adr/ADR-0116-knowledge-assertion-model.md`, `docs/adr/ADR-0117-fact-status-and-behaviour-profiles.md`; CAND-0118 readiness determination Output 6 (successor guidance) |
| Extraction Package | `.fugue/work/adr-extraction/ECOS-F-01` … `ECOS-F-05` (by reference) |
| Authoritative Sources | `synaptic-model.md` (F:3; F3-D1–D10; Addendum A; Addendum B), `knowledge-foundations.md` (F:2.7, F:2.8/F:2.11), `knowledge-ontology.md` (§10–§11; F:1.7–F:1.10), `engram-model.md` (F:5.8), `distributed-fabric-model.md` (§F:10.7), `operational-model.md` (F:12 Tier-1) |

## Quality Result (consolidated)

**49 / 50 — PASS (Strong ADR).** DR-01 PASS (decision reproducible from the
ADR and its cited evidence). No Critical findings, no Major findings, no
required remediation remaining. One Minor finding (F-1, relationship
behaviour-class ownership) — **remediated during authoring** before review
close. Two Observations (O-1 Determination 8 density; O-2 authored
middle-rung grade) — successor-facing, non-blocking. No anti-patterns
detected (AP-01…AP-10 checked and clear).

## Determination Questions

## D-01 Relationship Sufficiency — SATISFIED

CAND-0119 establishes all five required elements: Definition and identity
(D1 — independent, first-class, independently addressable fabric artefact,
not an Assertion, not Knowledge, not a derived view); Ownership (D1, D8 —
Synaptic stewardship per F3-D2 and ADR-0115 Determination 4); Lifecycle (D3,
D7, D8 — full stage model with all eight evolution operations ratified);
Participation (D2 — polymorphic participants F3-D6, referenced never
embedded, Engrams first-class per F:5.8). **Relationships are architecturally
complete at the model level**: the ADR deliberately defers only vocabulary
values (CAND-0120), storage representation (CAND-0121) and formal governance
policy (CAND-0126/GOV set), each with a named owner — deferral with named
ownership is completeness, not gap.

## D-02 ADR Alignment — SATISFIED

The candidate refines and does not redefine:

- **ADR-0115** — gives effect to Determination 4's Synaptic allocation and
  F:1 §12's fabric composition; no ADR-0115 term is redefined (D1 states this
  explicitly).
- **ADR-0116** — consumes Determination 3's field routings (Derived From,
  Supersedes, Contradictions), Determination 5's evidence-as-relationship
  boundary, and Determination 4's self-containment (participants referenced,
  never embedded); assertions remain canonical and untouched by relationship
  evolution (D3).
- **ADR-0117** — the confidence boundary table (D4) reproduces Determinations
  7 and 10's classes without alteration; the challenge discipline (D6)
  operationalises Determination 4's ruling; Fact Status scope (D8) preserves
  global/singular/canonical Assertion semantics.

Consistency verified against all ratified concepts: Knowledge, Assertion
(not redefined — D1), Fact Status (preserved — D8), Confidence (boundary
held — D4), Challenge (two surfaces kept distinct — D6), Evidence (nested,
not competing — D10), Engram (participant only; internals untouched — D2),
Understanding (no understanding semantics claimed — Non-Goals).

## D-03 Stewardship Integrity — SATISFIED

**Lattice owns knowledge; Synaptic owns meaning between knowledge** remains
intact and is strengthened: Relationship ownership (D1), relationship state
(D10 — F3-D5 restated), Relationship Confidence (D4), Relationship
Contradiction (D6 — "Synaptic models contradiction"), and Relationship Decay
(D7) are unambiguously Synaptic concerns. The single stewardship-boundary
crossing in the entire model is the promotion pipeline (D9), which crosses
exactly once, through one field, with the resulting artefact becoming
ordinary Lattice-owned Knowledge. No ownership ambiguity was found.

## D-04 Relationship Independence — SATISFIED

The independence principle (D3) is explicitly ratified: all eight operations
— Strengthen, Weaken, Decay, Contradict, Merge, Split, Supersede, Archive —
operate on the Relationship only and never require mutation of Assertions or
Engrams (F3-D4, F:2.11). The lifecycle is declared independent of Assertion,
Engram and Collection lifecycles. ADR-0116 canonicality is protected by
construction: an Assertion mutated by relationship evolution could not serve
as the stable canonical unit under One-Assertion-Many-Interpretations — the
Alternatives Rejected section (Option B) makes this protection explicit.

## D-05 Confidence Boundary Integrity — SATISFIED

Relationship Confidence is sufficiently established (D4 — Synaptic-owned
epistemic state of the connection) and the boundary table separates it from
Canonical (Lattice/ADR-0117), Perspective (CAND-0122), Understanding
(CAND-0123/0124) and Governance (CAND-0126) confidence classes exactly as
ADR-0117 Determinations 7 and 10 enumerate them. The immovable rule is
restated with its precise mechanics: Relationship Confidence never alters
Fact Status directly; it may contribute evidence toward a review outcome
(ADR-0117 D4) and challenge thresholds may weigh it (F:7 §10), but the two
scales remain separate. Fully aligned with ADR-0117.

## D-06 Contradiction Model Readiness — SATISFIED

The model is complete: **Contradiction ≠ Uncertainty** is ratified with the
source's distinction (uncertainty — coexisting candidates; contradiction —
two Accepted Assertions that cannot simultaneously be true in the same
context, F:3 §11; F:1.9 bounds the Engram-level analogue). The flow is
explicitly **Contradiction → Evidence → Review, never → Demotion**, anchored
to ADR-0117 Determination 4's immovable ruling. Synaptic models contradiction
without necessarily resolving it; contradiction is first-class relationship
state (D6); vocabulary values are reserved to CAND-0120 (mechanism ratified,
type list deferred); the two challenge surfaces (against relationships vs
against Assertions) are kept distinct per the CAND-0118 successor guidance.
ADR-0117 challenge discipline is preserved intact.

## D-07 Acceptance-State Resolution — SATISFIED

Determination 8 resolves the Addendum B "Fact Status" owner conflict using
the source's own annotation ("Relationship acceptance state"): the field is
ratified as **Relationship Acceptance State**, a distinct ladder (Proposed →
Supposed → Accepted → Evidenced → Authorised → Incontrovertible) with a
distinct subject (the connection's standing, not an Assertion's statement), a
distinct owner (Synaptic under governance rules, not Lattice), and a distinct
ladder identity. No conflict with ADR-0117 Fact Status is created — the
boundary table contrasts the two on five properties. Ownership, scope
(single canonical state per relationship; domain-scoped rules; derived
contextual evaluations, mirroring the ratified ADR-0117 D5 pattern) and
lifecycle (candidate → accepted → evolving → decay → retirement) are all
established. The authored grade of the middle rungs is honestly declared and
owned by CAND-0126 refinement.

## D-08 Derived From / Supersedes Readiness — SATISFIED

All four elements are sufficiently defined (D9): Derived From (both the
Assertion field's semantics — promotion entry — and the relationship's own
lineage field); Supersedes (semantics ratified, vocabulary values reserved to
CAND-0120, status-evolution alignment mandated); the Promotion Pipeline
("Synaptic evolves confidence; Lattice stores resulting knowledge" with
admission at Supposed regardless of producing confidence — confidence does
not pre-assign status); and Status Split lineage (split concerns express
lineage through the supersession/refinement relationship family). Both
handoffs are fully satisfied: ADR-0116 Determination 3's three field routings
and Determination 7's promotion-pipeline reservation, and ADR-0117's Output 6
guidance items (Derived From entry, Supersedes event alignment, Status Split
routing, Challenge Interaction Rules) are each consumed and closed.

## D-09 Boundary Integrity — SATISFIED

No leakage found. The Non-Goals section explicitly excludes and routes: Fact
Status governance (ADR-0117), relationship vocabulary (CAND-0120), perspective
models (CAND-0122), understanding/engram models (CAND-0123/0124), governance
policy (CAND-0126/GOV set), collection governance (CAND-0128), discovery
mechanics (CAND-0130), mesh resolution (CAND-0137), storage design
(CAND-0121) and implementation detail. The ADR's own content respects these
lines: vocabulary values are named but never defined; acceptance policy
mechanics stop at the concept grade; the metadata table ratifies
responsibility, not representation.

## D-10 Dependency Readiness — SATISFIED

All seven downstream candidates may author against CAND-0119 without
reopening relationship semantics:

- **CAND-0120 (Vocabulary)** — owns type values (core/extended/emergent), the
  epistemic set, vocabulary governance (A.3) and supersession vocabulary
  values, aligned with ADR-0117 status-evolution event classes per D9. Clean
  seam: this ADR ratified mechanism only.
- **CAND-0121 (Storage)** — owns materialisation (F3-OQ10, F12-OQ2) within
  the ratified F:12 Tier-1 persist requirement and the metadata table's
  responsibility-grade structure.
- **CAND-0123 (Engram Model)** — authors Engram internals against the
  participant model (D2) and the confidence boundary (D4); relationship
  behaviour needs no reinterpretation.
- **CAND-0126 (Governance)** — consumes Relationship Acceptance State and the
  proposal/acceptance split by reference; owns rung-semantics refinement and
  per-relationship governance policy; also owns behaviour-class alignment per
  the remediated F-1 follow-on.
- **CAND-0128 (Collections)** — owns collection-level acceptance rules and
  visibility over the single canonical acceptance state (D8).
- **CAND-0130 (Discovery)** — consumes the discovery/classification
  separation (F3-D9) and the promotion pipeline's discovery-facing inputs.
- **CAND-0137 (Mesh Re-Evaluation)** — authors mesh contradiction resolution
  against D6's model and the two challenge surfaces.

Each dependency is satisfied by an explicit determination with a named
citation target; none requires clarification beyond the ratified text.

## D-11 Architectural Completeness — SATISFIED

A future architect can answer all six questions using this ADR and the
ratified baseline alone: What is a Relationship? (D1); Who owns it? (D1, D8 —
Synaptic, with the single promotion-pipeline crossing); How does it evolve?
(D3, D7, D8); How does contradiction work? (D6); How does confidence work?
(D4, D5); How does lineage work? (D9). DR-01 PASS independently corroborates
this: the decision is reconstructable from the ADR and its cited evidence
without oral knowledge.

## Output 1 — Determination Summary

- **Determination Category: C — Ready For Ratification.**
- **Overall Assessment:** CAND-0119 is architecturally sound, fully aligned
  with the ratified Knowledge Core (ADR-0115/0116/0117), boundary-clean
  against every excluded concern, and dependency-complete for all seven
  downstream candidates. The Addendum B "Fact Status" owner conflict — the
  candidate's principal risk — is resolved with source-faithful wording and
  an explicit boundary table. Open areas A.1–A.9 are each resolved, bounded
  or explicitly routed with named owners.
- **Supporting Rationale:** Quality 49/50 PASS with DR-01 PASS and no
  critical or major findings; all eleven determination questions SATISFIED;
  no readiness-impacting finding remains. Per the recommendation mapping,
  Quality PASS + DR-01 PASS + no severe anti-patterns → **READY**. The more
  conservative outcome (Category B) is not warranted: no mandatory amendment,
  blocking correction or re-authoring remains.

## Output 2 — Findings Review

- **Critical:** None.
- **Major:** None.
- **Minor:** F-1 (relationship behaviour-class ownership gap) — remediated
  during authoring before review close; verified present in the candidate's
  Follow-On Considerations. Not readiness-impacting.
- **Observations:** O-1 (Determination 8 carries four concerns — dense but
  coherent; successors cite sub-headings by reference). O-2 (relationship
  ladder middle rungs authored at declared grade; refinement owned by
  CAND-0126 — expected refinement, recorded in the candidate's Risks
  section). Neither is readiness-impacting; both are disposition-authority
  notes.

## Output 3 — Dependency Assessment

**CAND-0119 may now serve as the authoritative Relationship Model record.**
Rationale: the relationship concept is architecturally complete at the model
level (D-01), every deferred concern has a named owner and a clean seam
(D-10), and the ADR's boundary discipline ensures successors refine rather
than reinterpret (D-09). The extraction package's routing (ECOS-F-01: A.2/A.4/
A.5-partial/A.6/A.7/A.9 within CAND-0119; A.3 → CAND-0120; A.1 remainder →
GOV set) is fully honoured.

## Output 4 — Disposition Recommendation

**Recommend Ratification.**

Justification: the architecture is sound and internally consistent; the
quality review passed at 49/50 with DR-01 PASS and no anti-patterns; the
ratified baseline is refined and never redefined; the owner conflict with
ADR-0117 is resolved without amendment to that record; and no critical,
major or required-remediation finding remains. No condition attaches.

## Output 5 — Promotion Readiness

**Suitable for promotion as ADR-0118 — Relationship Model**, subject to
external authority and the established corpus numbering policy:

- **Numbering:** Option A reaffirmed — corpus numbers follow ratification
  order. CAND-0119 → **ADR-0118** is the next free corpus identifier
  (corpus currently ends at ADR-0117). The candidate/corpus offset is
  accepted and intentional; the optional-track CAND-0116, if ever ratified,
  takes the next free identifier at that time.
- **Promotion-time editorial applications:** None required. The single Minor
  finding (F-1) was remediated during authoring; no disposition-time or
  promotion-time correction is outstanding.
- **Bookkeeping at promotion:** candidate header Status → Dispositioned
  (recorded by the authority act); corpus copy per the ADR-0115/0116/0117
  pattern (plain-text title block, Status Ratified, evidence basis by
  reference, Numbering Note); `docs/adr/README.md` index entry for ADR-0118.

## Output 6 — Successor Guidance

### CAND-0120 — Relationship Vocabulary

- **Vocabulary Ownership.** CAND-0120 owns all relationship type values:
  the core built-in set, extended domain terms, and emergent AI-discovered
  types (F:3 §9), plus the epistemic set for re-evaluation contexts
  (Contradicts, Challenges, Supports, Corroborates, Supersedes, Refines,
  F:10.7). CAND-0119 ratified the representation mechanism only — no type
  list is fixed here, and none may be inferred as ratified.
- **Acceptance-State Semantics.** Vocabulary interacts with the Relationship
  Acceptance State (Determination 8) only through governance rules; type
  values do not carry acceptance semantics. Epistemic types (e.g.
  Contradicts/Supports) map onto the contradiction and evidence model of
  Determinations 6 and 10 — classify the connection, never the acceptance
  state.
- **Relationship Type Governance.** Vocabulary governance (open area A.3)
  resolves within CAND-0120, following the F:7 §8 / F:7.2 proposal/acceptance
  pattern already ratified in Determination 8; per-type governance *policy*
  remains CAND-0126's.
- **Supersession Vocabulary Alignment.** The supersession type values must
  stay aligned with ADR-0117's status-evolution event classes (promotion,
  demotion, challenge, review outcome) per Determination 9; the split/refine
  family must express Status Split lineage (ADR-0117 D4 outcome).

### CAND-0121 — Relationship Storage Representation and Aggregates

- **Persistence Boundaries.** Relationships must persist (F:12 Tier-1,
  ratified in Determination 10); CAND-0121 owns how — materialisation,
  representation, serialisation (F3-OQ10, F12-OQ2). The metadata table's
  fields are ratified at responsibility grade; storage may add operational
  fields but may not remove or reassign any ratified responsibility.
- **Aggregate Boundaries.** Relationship Aggregates (e.g. per-artefact
  participation indexes) remain operational optimisation structures that
  improve lookup, traversal, recovery and scale without altering the
  conceptual model (F:3.13/F:3.14); Relationships stay first-class. An
  aggregate is never the relationship's canonical record.
- **Confidence/Strength as State.** Relationship Confidence and Strength are
  Synaptic-maintained state, not Knowledge (F3-D5, D4/D5): persistence design
  should treat them as evolvable mutable state with history expectations, not
  as immutable facts.
- **Independence Constraint.** Storage representation must preserve
  service-mediated structure: participants are references (D2), and no
  storage optimisation may embed relationship state into Assertions or
  Engrams.

## Determination Discipline Compliance

This determination re-authored nothing, introduced no architecture, expanded
no scope, and re-ran no quality review. It is strictly a readiness assessment,
disposition recommendation and promotion-readiness evaluation over the
completed artefacts, suitable for submission to the ECOS-F Architecture
Authority.
