ADR-0117
Fact Status and Behaviour Profiles

Status: Ratified
 Date: 2026-11-11
 Category: Knowledge Fabric Architecture — Knowledge Model
 Depends On: ADR-0115 (Knowledge Ontology and Stewardship Foundations); ADR-0116 (Knowledge Assertion Model)
 Blocks: None (authorises CAND-0119, CAND-0122, CAND-0123, CAND-0124, CAND-0126, CAND-0128)
 Source Candidate: .fugue/work/adr-candidates/CAND-0118-fact-status-and-behaviour-profiles.md
 Ratification: ECOS-F Architecture Authority Disposition — ACCEPTED (2026-11-11)
 Numbering: Promoted as ADR-0117 under ratification-order corpus numbering; candidate/corpus offset accepted (see Numbering Note)

Evidence basis (by reference):
    - ECOS-F ADR-0117 Authority Disposition (ECOS-F Architecture Authority, 2026-11-11) — ratifying act; disposition ACCEPTED; RATIFIED; promotion authorised as ADR-0117; numbering policy reaffirmed (CAND-0118 → ADR-0117 accepted and intentional)
    - `.fugue/work/adr-candidates/CAND-0118-fact-status-and-behaviour-profiles-quality-review.md` (quality assessment: 49/50 PASS; DR-01 PASS; Q-09A PASS; no Critical/Major findings; Minor F-1 and Observation O-2 remediated during authoring)
    - `.fugue/work/adr-candidates/CAND-0118-fact-status-and-behaviour-profiles-readiness-determination.md` (readiness determination: READY; Path A; Category C)
    - `docs/adr/ADR-0115-knowledge-ontology-stewardship-foundations.md` (ratified root; refined, not redefined)
    - `docs/adr/ADR-0116-knowledge-assertion-model.md` (ratified; refined, not redefined; ADR-0116 quality-review carry-forward F-2 closed by Determination 7)
    - `.fugue/work/adr-extraction/ECOS-F-01-adr-candidate-register.md` … `ECOS-F-05-architectural-understanding-review.md` (reviewed extraction package; ECOS-F-04 sequencing note 1 governs the F:7 consumption grade)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-ontology.md` (F:1 — §9 Facts; Addendum B F1-D5; Addendum A F1-OQ3)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/knowledge-foundations.md` (F:2 — F:2.3, F:2.5, F:2.6, F:2.7, F:2.13A)
    - `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/shared-understanding/governance-model.md` (F:7 — F:7.2, §8 Candidate Promotion, §9 Challenge F:7.3, §10 Challenge Thresholds; consumed at stewardship-concept grade)
    - ECOS-F ADR Authoring Commission — CAND-0118 (architect direction, 2026-11-11) — authoring direction for the F1-OQ3 resolution, the challenge/review/demotion model (commission Addendum A), the F-2 confidence-semantics resolution and behaviour-profile ratification
The listed references constitute the evidence basis.

Numbering Note (authority-recorded): the numbering policy established at
ADR-0116 ratification is reaffirmed — corpus numbers follow ratification
order, not candidate-reservation order. CAND-0118 is promoted as ADR-0117,
accepting the continuing candidate/corpus offset. Any future ratification of
the optional-track candidate CAND-0116 (Declaration, Storage and Execution
Independence — not yet drafted) shall receive the next available corpus
identifier at the time of its ratification. Candidate numbers are working
reservations per the reviewed backlog numbering discipline (ECOS-F-04, note 5).

# ADR-0117 — Fact Status and Behaviour Profiles

## Status

**Ratified** — Accepted by the ECOS-F Architecture Authority on 2026-11-11
(Disposition Outcome: ACCEPTED; ADR Status: RATIFIED; Promotion Status:
AUTHORISED as ADR-0117; Effective Date: 2026-11-11). Promoted from
`.fugue/work/adr-candidates/CAND-0118-fact-status-and-behaviour-profiles.md`
per the promotion authorisation. The Minor quality-review finding (F-1) and
Observation O-2 were remediated during authoring; no promotion-time editorial
applications were outstanding.

This ADR refines ADR-0115 and ADR-0116 and must not redefine their accepted
ontology, terminology or stewardship boundaries without an explicit amendment
to those records. Successor ADRs (CAND-0119, CAND-0122, CAND-0123, CAND-0124,
CAND-0126, CAND-0128) refine this ADR's Fact Status, Canonical Confidence,
Challenge Semantics, Behaviour Profiles and Governance/Lattice separation and
must not redefine them without an explicit amendment to this record.

## Context

ADR-0115 (ratified 2026-11-11) fixed the Fact definition — Fact = Assertion +
Fact Status, with the ladder values Supposed, Accepted, Evidenced, Authorised,
Incontrovertible (F1-D5 Accepted) — and explicitly deferred status-assignment
governance to later ADRs (ADR-0115 Non-Goals; F1-OQ3). ADR-0116 (ratified
2026-11-11) ratified the Assertion information structure and attributed the
detailed semantics of four fields to this ADR: **Fact Status** (ladder values
and status-assignment governance, F1-OQ3), **Canonical Confidence** (confidence
semantics), **Evidence** (evidence requirements per behaviour), and
**Behaviour** (behaviour profiles).

The Shared Understanding corpus settles the anchors this ADR builds on:

- Facthood is not binary and is governed by confidence, authority, evidence
  and governance; a Fact is an Assertion whose status has been evaluated
  (F:1 §9).
- Assertions are canonical; Perspectives interpret without duplicating; the
  same Assertion may carry canonical confidence and perspective-specific
  evaluations (F:2.6, F:2.13A).
- Lattice owns facts — assertion lifecycle, authority, evidence, provenance,
  mutation; Synaptic owns meaning between facts — including relationship
  confidence (F:2.7; ADR-0115 Determination 4).
- Knowledge behaviour profiles — Deterministic, Governed, Experiential,
  Adaptive — define mutability, authority, evidence requirements,
  reconstruction and lifecycle; knowledge ownership and knowledge behaviour
  are distinct concerns; multiple collections may share the same behaviour
  profile (F:2.3).
- Governance concepts are available at stewardship-concept grade (ECOS-F-04
  sequencing note 1, ahead of CAND-0126's ratification): engines determine
  admissibility while Governance determines acceptance (F:7.2); Understanding,
  Lattice and Synaptic may propose and Governance decides whether proposals
  are accepted (F:7 §8); governed artefacts may be challenged, challenge
  initiates review, and challenge does not automatically invalidate an
  artefact (F:7.3); challenge thresholds scale with confidence, evidence
  volume, authority strength and acceptance status (F:7 §10).

Two carried items also demand resolution here: **F1-OQ3** (who assigns Fact
Status; can it change; can Perspectives override it; can different Collections
assign different values) and the ADR-0116 quality-review carry-forward **F-2**
(confirm or re-attribute the "confidence semantics" responsibility given to
CAND-0118).

## Problem Statement

Four questions remain architecturally open, and every downstream ADR depends
on their answers:

1. **Facthood semantics.** What exactly separates a Supposed statement from an
   Authorised one? Without rung definitions and promotion criteria, "Fact" is
   a name without a model, and ADR-0116's Fact Status field is uninterpretable.
2. **Status authority.** Who may assign Fact Status, and who may change it?
   F1-OQ3 was deliberately left open. If unanswered arbitrarily, either
   Synthesis quietly becomes an authoritative fact source (contradicting
   ADR-0115 Determination 4) or governance becomes a bottleneck with no
   recorded boundary.
3. **Status scope and mutability.** Is Fact Status global or per-Collection?
   Can Perspectives override it? Can it change after assignment — and if so,
   under what discipline? The canonical knowledge principle (F:2.6) forbids
   answers that fragment a single fact into many.
4. **Confidence and behaviour semantics.** What is Canonical Confidence, and
   how does it differ from perspective, relationship and understanding
   confidence (F-2)? What do the four behaviour profiles actually govern —
   and what must they never govern?

Without resolution, CAND-0119 cannot draw the relationship-confidence boundary,
CAND-0122 cannot author perspective confidence, CAND-0123/0124 cannot author
understanding confidence, and CAND-0126 cannot author governance mechanisms
against a defined acceptance target.

## Decision Drivers

```text
F1-D5 (Accepted)        Fact = Assertion + Fact Status; facthood not binary
F:2.6, F:2.13A          Assertions exist once; interpretations are derived
F:2.7 / ADR-0115 D4     Lattice owns facts; Synaptic owns meaning between
                        facts; Governance determines what may occur
F:7.2                   Engines determine admissibility; Governance
                        determines acceptance
F:7 §8                  Understanding, Lattice and Synaptic may propose;
                        Governance decides acceptance
F:7.3                   Challenge initiates review; never automatic
                        invalidation
F:7 §10                 Challenge thresholds scale with confidence,
                        evidence, authority, acceptance status
F:2.3                   Behaviour defines mutability, authority, evidence
                        requirements, reconstruction, lifecycle; behaviour
                        is distinct from ownership
ADR-0116 D5             Evidence must remain traceable from statement
                        to basis
```

## Options Considered

**Status scope** — how Fact Status attaches to the Assertion:

- *Option A — Global singular canonical status.* One status per Assertion,
  owned by Lattice, evaluated against governance rules that may vary by
  domain; contextual acceptance positions remain derived evaluations.
- *Option B — Per-Collection status values.* Each Collection assigns its own
  status to the same Assertion.
- *Option C — Per-Perspective status.* Status evaluated within each
  Perspective's interpretation.

**Status mutability:**

- *Option A — Immutable after assignment.* Status never changes; corrections
  require a new Assertion.
- *Option B — Governed evolution.* Status changes through challenge, review,
  evidence-driven promotion and demotion, with recorded history.
- *Option C — Challenge-reactive.* A challenge automatically demotes or flags
  the Assertion pending resolution.

**Behaviour modelling:**

- *Option A — Collection-only behaviour.* Behaviour is a property of
  Collections; Assertions inherit implicitly.
- *Option B — Per-Assertion behaviour property referencing shared profiles.*
  The Assertion carries its behaviour; profiles are shared, and Collections
  may adopt profiles.
- *Option C — Behaviour as ownership class.* Behaviour determines which
  service owns the Assertion.

**Confidence semantics placement:**

- *Option A — Confidence and status unified.* One scale expresses both.
- *Option B — Confidence as an independent Assertion property.* Canonical
  confidence records strength of belief; Fact Status records acceptance
  position; neither determines the other.
- *Option C — Governance-owned confidence.* Confidence is a governance
  evaluation recorded outside the Assertion.

## Decision

**Adopt Option A (global singular status), Option B (governed evolution),
Option B (per-assertion behaviour referencing shared profiles) and Option B
(confidence independent of status)** in each option set, as ten determinations.

### Determination 1 — Fact Definition

The ratified definition is refined, not restated:

```text
Fact = Assertion + Fact Status
```

- **Facts are not separate artefacts.** There is no Fact store alongside an
  Assertion store; "Fact" names a state of an Assertion, never a second
  object (F1-D5; ADR-0115 Determination 2).
- **Facts are Assertions.** Every Fact is a first-class Assertion with all
  Assertion rights: addressability, relationships, evidence, participation in
  Understanding (ADR-0116 Determinations 1, 4, 7).
- **Facthood is a property of an Assertion.** The Fact Status field carries
  the property (ADR-0116 Determination 3). An unevaluated Assertion is still
  Knowledge; it is simply not yet positioned on the ladder — its default
  position at admission is Supposed (Determination 3).

### Determination 2 — The Fact Status Ladder

The five ratified values (F1-D5) carry the following semantics. Each rung is
an **acceptance position**: it records the standing of the Assertion's
statement within the ecosystem's governance posture — not the strength of
belief in it (that is confidence, Determination 7).

**Supposed** — recorded, unevaluated.

- *Meaning:* the statement exists as Knowledge but no acceptance position has
  been established. The default rung at admission.
- *Authority expectation:* none beyond valid admission (admissibility per
  F:7.2).
- *Evidence expectation:* none; evidence may be present but unreviewed.
- *Promotion:* any establishment of an acceptance basis — curator adoption,
  recorded evidence, or a governance act (Determination 3).

**Accepted** — adopted into the working knowledge position.

- *Meaning:* a human actor or governance-sanctioned process has adopted the
  statement as part of a working knowledge position through curatorial
  judgement or informal review, without requiring formal recorded evidence.
- *Authority expectation:* a human actor or governance-sanctioned process
  (Determination 3).
- *Evidence expectation:* informal or partial; the adoption itself is
  recorded.
- *Promotion:* recorded evidence meeting governance-defined criteria
  (Determination 4 promotion rules).

**Evidenced** — supported by traceable recorded evidence.

- *Meaning:* the statement's support resolves to identified artefacts —
  Assertions, Content, External Systems — preserving the chain from statement
  to basis (ADR-0116 Determination 5).
- *Authority expectation:* evidence-bearing standing; assignment may be
  executed by system processes where the criteria are mechanically verifiable,
  under governance policy.
- *Evidence expectation:* recorded, traceable evidence meeting
  governance-defined criteria.
- *Promotion:* a governance acceptance act designating the statement
  authoritative (F:7 §8).

**Authorised** — designated authoritative by governance.

- *Meaning:* a governance act has accepted the statement as authoritative for
  its concern (F:7.2 acceptance; ADR-0115 Determination 4).
- *Authority expectation:* formal governance authority.
- *Evidence expectation:* completed governance review over an evidenced (or
  demonstrably evidence-equivalent) basis.
- *Promotion:* designation as incontrovertible — the highest threshold act.

**Incontrovertible** — the highest acceptance position.

- *Meaning:* governance has designated the statement as settled beyond
  routine dispute within the ecosystem's operating posture.
- *Authority expectation:* the highest governance authority.
- *Evidence expectation:* the strongest available; typically exhaustive review
  and corroboration.
- *Promotion:* none — this is the apex. The rung remains challengeable
  (Determination 4); it is not a claim of metaphysical certainty.

The ladder is ordered. Promotion and demotion move between adjacent rungs
under Determination 4; the semantics of each rung are ratified here, while
the mechanisms that execute transitions are governance and Lattice concerns
(Determinations 4 and 6).

### Determination 3 — Fact Status Assignment Authority

This resolves F1-OQ3 ("who assigns Fact Status"). Authority is **graduated by
rung**: the right to assign a status grows stricter as the status rises.

**Initial assignment.** Every Assertion admitted to Lattice carries an initial
Fact Status at admission. The default is **Supposed**; an admission channel
may record a higher initial rung only where the channel's basis meets that
rung's expectations under governance rules (e.g. a user-declared Assertion
with a governance authorisation may admit at Authorised where policy allows).

**Who may assign:**

- **Human actors** (users, knowledge curators) may assign Supposed and
  Accepted, and may execute evidence-based promotion to Evidenced where
  governance policy permits.
- **Governance** assigns Authorised and Incontrovertible, and governs all
  transition policy (Determination 6).
- **System processes** may assign Supposed at admission and may execute
  promotion to Evidenced where the evidence criteria are mechanically
  verifiable, subject to governance policy. System processes never assign
  Authorised or Incontrovertible.
- **Understanding outputs** — Synthesis and its Engrams — may **propose**
  candidates and supply evidence, recorded at Supposed. Synthesis never
  assigns Accepted, Evidenced, Authorised or Incontrovertible. This is the
  ratified consequence of "Synthesis does not create authoritative facts"
  (ADR-0115 Determination 4) and "Understanding, Lattice and Synaptic may
  propose. Governance decides whether those proposals should be accepted"
  (F:7 §8).

**Can status change?** Yes — through governed evolution only (Determination
4). The three channels are promotion, demotion and review; challenge is the
universal entry point into review.

**Can Perspectives override Fact Status?** No. Perspectives interpret
Assertions; they evaluate without duplicating or reassigning canonical
state (F:2.6, F:2.13A). A Perspective that disagrees with an Assertion's
status records a divergent evaluation — a perspective-specific acceptance
position — never a new canonical status. Contextual acceptance evaluation is
reserved to CAND-0122 (perspective confidence and interpretation) and
CAND-0128 (collection governance).

**Can different Collections assign different Fact Status values?** Not to the
canonical status. Fact Status is singular and global (Determination 5).
Different governance domains apply different acceptance *rules* to the one
canonical status; different Collections may hold different *derived*
acceptance evaluations, which are interpretations, not status.

### Determination 4 — Status Evolution: Challenge, Review, Promotion, Demotion

Fact Status is not immutable — but **Challenge ≠ Demotion ≠ Invalidation**.
These are independent concerns and must never collapse into one another
(F:7.3).

**Challenge.** Any Fact Status may be challenged. A challenge is a request
for review; it does not alter the current status, does not demote, and does
not invalidate. A challenge creates **Review Required** against the Assertion;
the current status remains authoritative until a review outcome is reached.

*Who may challenge:* human users, knowledge curators, collection owners,
governance processes, AI systems, understanding processes, imported knowledge
and mesh re-evaluation processes — subject to governance policy. The ability
to challenge is intentionally broader than the ability to assign or change
status.

*Challenge reasons and thresholds:* challenge reasons and outcomes follow the
governance model's registers (F:7 §9); challenge thresholds scale with
confidence, evidence volume, authority strength and acceptance status
(F:7 §10). Assertions marked Incontrovertible remain challengeable, at a
significantly higher threshold; a challenge against an Incontrovertible
Assertion does not imply probable success — the principle is that **no
Assertion is exempt from review**.

*Review outcomes:* Status Maintained; Status Promoted; Status Demoted; Status
Split; Status Archived; Further Investigation Required. Review is conducted
under governance policy (F:7.3); Lattice records the outcome (Determination 6).

**Promotion.** Promotion occurs when evidence increases, authority increases,
corroboration increases, or governance acceptance increases. Promotion must
be explainable through provenance: **the reason for promotion shall be
recorded** (ADR-0116 Determination 5 traceability). Promotion moves upward
through the ladder's rungs; no rung may be skipped where the skipped rung's
expectations are unmet.

**Demotion.** Demotion must be evidence-driven. It may occur because evidence
was disproven, authority was withdrawn, provenance became questionable,
contradictory evidence emerged, or governance determined the status was
assigned in error. Demotion must **not** occur solely because a challenge was
raised, a disagreement exists, or an alternative interpretation exists —
those are inputs to review, not outcomes of it.

**Historical preservation.** Status history shall be preserved: previous
status, current status, promotion events, demotion events, challenge events
and review outcomes, maintaining explainability of the current position. This
ADR establishes the requirement; its representation (record structure,
storage, serialisation) belongs to successor and implementation concerns.

### Determination 5 — Scope of Fact Status

**Fact Status is global, singular and canonical.**

- It is a field of the canonical Assertion (ADR-0116 Determination 3), and
  the Assertion exists once (F:2.6).
- Per-Collection or per-Perspective canonical status values would recreate
  the "many Assertions for one Fact" model that the Canonical Knowledge
  Principle exists to prevent — fact drift, knowledge divergence, update
  inconsistency and lifecycle fragmentation would all reappear as status
  drift.
- The ratified reconciliation of scope is threefold:

```text
Status        — one, canonical, global (Lattice-owned)
Rules         — domain-scoped (governance domains apply their own
                acceptance rules to the one status)
Evaluations   — context-scoped and derived (Perspective- or
                Collection-scoped acceptance evaluations are
                interpretations, never reassignments)
```

Contextual acceptance evaluation is a derived layer, aligned with the ratified
confidence model (canonical confidence on the Assertion; perspective-specific
confidence as derived evaluation, F:2.13A). Its detailed semantics are
reserved to CAND-0122 (perspective evaluation) and CAND-0128 (collection
governance); this ADR claims neither.

### Determination 6 — Governance/Lattice Boundary for Fact Status

The ratified boundary, consistent with F:7.2 and ADR-0115 Determination 4:

```text
Governance determines whether status may change.
Lattice records that status change occurred.
```

- **Lattice owns:** current Fact Status state, status history, and confidence
  state. Lattice executes transitions and records them; Lattice determines
  **admissibility** — whether an Assertion and its recorded status are
  structurally valid (F:7.2).
- **Governance owns:** acceptance rules, review rules, escalation rules and
  authorisation rules — the policy that decides which transitions are
  permitted, by whom, and with what evidence.
- **Engines determine admissibility. Governance determines acceptance**
  (F:7.2). Lattice never decides that a statement *should* be accepted;
  Governance never stores or executes the status state.
- This preserves the ADR-0115 separation: *Governance determines what may
  occur; services determine how it occurs.*

The mechanisms (policy representation, workflows, automation) are CAND-0126's
concern; this ADR fixes only the boundary and the concepts — per ECOS-F-04
sequencing note 1, CAND-0126 ratifies with full detail and consumers are
reviewed against it before closure.

### Determination 7 — Canonical Confidence

This resolves the ADR-0116 carry-forward F-2: the attribution of confidence
semantics to CAND-0118 is **confirmed**.

**Canonical Confidence is the Assertion's own confidence in its statement.**
It records **strength of belief** in the statement as made. It is:

- **Assertion semantics** — a property of the canonical Assertion itself,
  not of any evaluation of it (F:2.5 Confidence; F:2.13A).
- **Lattice-owned** — carried on the Assertion, maintained with the
  Assertion's lifecycle (ADR-0116 Determination 3).
- **Independent of Fact Status** — the two are related but distinct:

```text
Fact Status         = acceptance position   (where the ecosystem stands)
Canonical Confidence = strength of belief   (how strongly the statement
                                             is believed)
```

High confidence with low status is possible (a strongly believed but formally
unevaluated claim); low confidence with high status is possible (a governance-
authorised statement whose support has weakened). **Both may influence one
another; neither determines the other.** Both contribute to challenge
thresholds (F:7 §10).

Canonical Confidence is distinct from every derived or structural confidence
class:

- **Perspective Confidence** — a derived evaluation of the same Assertion by
  a RegistryHub-stewarded Perspective; never creates a new Assertion instance
  (F:2.5, F:2.13A). Reserved to CAND-0122.
- **Relationship Confidence** — the strength of a connection between
  knowledge structures; a Synaptic property of a Relationship, not of an
  Assertion (F:2.7). Reserved to CAND-0119.
- **Understanding Confidence** — the confidence of understanding outputs and
  Engrams; derived from the understanding process, not canonical. Reserved to
  CAND-0123 and CAND-0124.
- **Governance Confidence** — a governance-context evaluation of an artefact,
  present in F:2.5's confidence examples; a governance evaluation concern.
  Reserved to CAND-0126.

Only Canonical Confidence is Assertion semantics. Every other confidence
class is a derived, structural or process evaluation and belongs to its own
steward and ADR.

### Determination 8 — Knowledge Behaviour Profiles

The four ratified profiles (F:2.3) are defined across the behaviour
dimensions: mutability, authority discipline, evidence discipline,
reconstruction, lifecycle, mutation expectations and governance expectations.
Profiles are ratified at **responsibility grade** — they define what governs
an Assertion's behaviour, not how it is implemented.

**Deterministic** — the statement is fully determined by its declaration or
derivation definition.

- *Mutability:* none through experience; content changes only by
  re-declaration, producing a superseding Assertion.
- *Authority discipline:* the declaring definition or declarer.
- *Evidence discipline:* declarative — the declaration is the evidence.
- *Reconstruction:* fully reconstructable from the declaration.
- *Lifecycle:* stable; changes are declaration events, not organic drift.
- *Governance expectation:* admissibility suffices; acceptance review is
  minimal.

**Governed** — the statement lives under formal governance control.

- *Mutability:* only through governed review; no organic mutation.
- *Authority discipline:* a formal governance regime.
- *Evidence discipline:* strict — status changes require recorded evidence
  under governance-defined criteria.
- *Reconstruction:* per governance retention and archival rules.
- *Lifecycle:* controlled, reviewed transitions between defined states.
- *Governance expectation:* review before every acceptance transition;
  challenges fully workflowed (F:7.3).

**Experiential** — the statement arises from experience and observation.

- *Mutability:* accumulates and may be revised as experience continues.
- *Authority discipline:* experiential provenance; lower initial formal
  authority, rising with corroboration.
- *Evidence discipline:* experiential traces; evidence formalises as the
  statement consolidates.
- *Reconstruction:* from recorded experiential lineage, possibly partial.
- *Lifecycle:* growth and consolidation; promotion expected where evidence
  formalises.
- *Governance expectation:* periodic consolidation review; challenge on
  contradiction with consolidated knowledge.

**Adaptive** — the statement is expected to evolve with the fabric,
typically derived, inferred or correlated.

- *Mutability:* highest; routine revision as derivations and correlations
  evolve.
- *Authority discipline:* rests on lineage — the Derived From and Provenance
  chain (ADR-0116 Determination 3).
- *Evidence discipline:* derivation trace; provenance is the load-bearing
  record.
- *Reconstruction:* re-derivable from lineage where the derivation inputs
  persist.
- *Lifecycle:* continuous revision; supersession chains are expected, not
  exceptional.
- *Governance expectation:* review focuses on lineage validity; challenges
  most often arrive from mesh re-evaluation.

Behaviour profiles interact with, but do not absorb, Fact Status: a
Deterministic Assertion may be Supposed; an Adaptive Assertion may be
Authorised. Status records acceptance position; behaviour records how the
Assertion may lawfully move through its lifecycle.

### Determination 9 — Behaviour Ownership and Boundaries

**Why behaviour exists:** to let one lifecycle discipline govern many
Assertions coherently, without hard-coding lifecycle rules per artefact.

**What behaviour controls:** mutability, authority discipline, evidence
requirements, reconstruction and lifecycle characteristics (F:2.3), plus the
mutation and governance expectations elaborated in Determination 8.

**What behaviour is — and is not:**

- Behaviour is a **property of the Assertion** — the Behaviour field
  (ADR-0116 Determination 3), Lattice-owned — referencing a **shared
  profile**. Multiple Assertions may share one profile; multiple Collections
  may share the same profile (F:2.3).
- Behaviour is **distinct from ownership.** Lattice stewards an Assertion
  regardless of its profile (F:2.3: knowledge ownership and knowledge
  behaviour are distinct concerns). Behaviour never re-routes stewardship.
- Behaviour is **distinct from Collection membership.** F:2.3's
  "Collections may implement different behavioural models" is honoured as:
  Collections may adopt behaviour profiles for their knowledge — a
  membership-time and Collection Model concern reserved to CAND-0128. The
  Assertion's Behaviour field remains the per-assertion carrier of the
  profile; this ADR ratifies the profile semantics, not the adoption
  mechanism.
- Behaviour is **distinct from Perspective.** Perspectives interpret;
  behaviour disciplines lifecycle. No profile changes what a Perspective may
  evaluate.
- Behaviour is **distinct from Fact Status** (Determination 7's
  independence, extended to lifecycle): status is an acceptance position;
  behaviour is a lifecycle discipline.

### Determination 10 — Fact and Behaviour Boundary Clarifications

The ratified separations most at risk of conflation by successor ADRs:

| Concern | Distinct from Fact Status because… | Belongs to |
|---|---|---|
| **Relationship Confidence / Strength** | properties of a connection between knowledge structures, not of an assertion's acceptance | Synaptic — CAND-0119 |
| **Understanding Confidence** | confidence of understanding outputs, derived from a process | Synthesis — CAND-0123, CAND-0124 |
| **Governance Acceptance State** | a governance review outcome about a *proposal* (Accepted / Rejected / Restricted / Escalated / Pending Review, F:7 §8) — a state of a promotion workflow, not of the Assertion's canonical standing | Governance — CAND-0126 |
| **Perspective acceptance evaluation** | a derived, context-scoped evaluation of the same Assertion | RegistryHub-stewarded Perspectives — CAND-0122 |

The explicit anti-conflation ruling: the word "Accepted" in F:7 §8's
promotion outcomes and the Fact Status rung "Accepted" are **different
concepts** — one is a proposal-review outcome, the other is canonical
standing.

**Behaviour** is distinct from every artefact lifecycle:

| Lifecycle | Interaction with behaviour | Belongs to |
|---|---|---|
| **Assertion lifecycle** | behaviour informs it; the lifecycle machinery is Lattice's | Lattice |
| **Collection lifecycle** | independent; behaviour adoption at membership is a Collection Model concern | CAND-0128 |
| **Engram lifecycle** | independent; Engram refresh and decay are understanding concerns | CAND-0123 |
| **Relationship lifecycle** | independent; formation, decay and contradiction are Synaptic concerns | CAND-0119, CAND-0120 |

### Non-Goals

CAND-0118 does **not** define:

- Relationship confidence, strength, decay, vocabulary, classification or
  acceptance (CAND-0119, CAND-0120).
- Understanding, reasoning or Engram confidence (CAND-0123, CAND-0124).
- Perspective/Lens registry semantics, interpretation linkage or perspective
  confidence profiles (CAND-0122).
- Collection membership, visibility, governance, or membership-time behaviour
  adoption mechanisms (CAND-0128).
- Governance policy models, RBAC, authority regimes, workflows, automation,
  provenance governance, or challenge workflow mechanics (CAND-0126 — this
  ADR consumes governance stewardship concepts only, per ECOS-F-04
  sequencing note 1).
- Status-history record structure, storage or serialisation (implementation).
- Assertion storage representation, indexing or store implementation.
- Paradigms and Heuristics (F1-OQ1, F1-OQ2 — deferred; F1-FC1).
- Chord declaration representation.

## Consequences

**Benefits.**

- F1-OQ3 is resolved with a graduated authority model that keeps Synthesis
  out of authoritative fact creation and Governance in control of acceptance,
  without making governance a bottleneck for ordinary knowledge admission.
- The five confidence classes are now cleanly separated, unblocking
  CAND-0119, CAND-0122, CAND-0123/0124 and CAND-0126.
- Behaviour profiles give every successor ADR a stable lifecycle vocabulary
  (mutability, evidence discipline, reconstruction) that decouples lifecycle
  rules from ownership.
- Status evolution is explainable: challenge, review, promotion and demotion
  are distinct, recorded, and provenance-linked.

**Costs.**

- Status history must be preserved for every status-bearing Assertion — a
  permanent record-keeping obligation on Lattice.
- Graduated assignment authority introduces workflow boundaries that simple
  systems would not have; admission defaults (Supposed) and mechanically
  verifiable Evidenced promotion mitigate, but do not remove, this overhead.
- Four behaviour profiles must be maintained as living definitions; profile
  proliferation (per-collection variants) is a foreseeable pressure and is
  deliberately not provided for here.

**Trade-offs.**

- Global singular status trades contextual flexibility for canonical
  integrity. The flexibility is recoverable through derived evaluations
  (CAND-0122, CAND-0128) rather than through status fragmentation.
- Governed evolution trades immutability's simplicity for accuracy under
  changing evidence, paid for in review discipline and history records.
- Behaviour-as-property (rather than behaviour-as-collection) trades
  per-collection uniformity for per-assertion precision; uniformity remains
  achievable when Collections adopt shared profiles.

## Risks

- **Governance mechanism gap until CAND-0126.** The boundary is ratified
  here, but acceptance rules, review workflows and authority regimes are
  CAND-0126's. *Mitigation:* the boundary is defined solely from ratified
  concepts (F:7.2, F:7 §8, ADR-0115 D4); CAND-0126 ratifies with full detail
  and consumers are reviewed against it before closure (sequencing note 1).
- **Challenge misuse as de facto demotion.** Implementations may treat
  challenge counts as soft demotion signals. *Mitigation:* Determination 4
  explicitly separates challenge from demotion and forbids demotion on
  challenge alone.
- **Confidence/status conflation.** Future authors may merge the scales for
  convenience. *Mitigation:* Determination 7's independence ruling and the
  Determination 10 boundary table.
- **"Accepted" ambiguity.** F:7 §8's promotion outcome "Accepted" and the
  Fact Status rung "Accepted" collide in vocabulary. *Mitigation:* the
  explicit anti-conflation ruling in Determination 10.
- **Profile semantics creep.** Behaviour definitions may be pulled toward
  implementation machinery (state machines, scheduling). *Mitigation:*
  responsibility-grade ratification; implementation concerns are Non-Goals.

## Alternatives Rejected

- **Facts as separate artefacts.** Rejected by F1-D5 (Accepted): Fact =
  Assertion + Fact Status. A parallel Fact object would fragment canonicality
  and duplicate lifecycle.
- **Binary facthood.** Rejected: facthood is explicitly not binary (F:1 §9);
  a boolean would collapse the governance-graded acceptance model the ladder
  encodes.
- **Per-Collection canonical status values.** Rejected (Determination 5):
  recreates status drift and lifecycle fragmentation; inconsistent with the
  Assertion existing once.
- **Per-Perspective status.** Rejected for the same reason; perspective
  evaluation is the ratified derived-evaluation pattern (F:2.13A) and is
  reserved to CAND-0122.
- **Immutable status.** Rejected: knowledge changes; evidence is disproven;
  authority is withdrawn. Immutable status would force supersession for every
  correction and destroy status explainability.
- **Challenge-reactive demotion.** Rejected: contradicts F:7.3 ("challenge
  does not automatically invalidate an artefact") and would let popularity or
  dispute volume override evidence.
- **Confidence and status unified on one scale.** Rejected (Determination 7):
  the source corpus treats them as distinct (F:1 §9 governs facthood *by*
  confidence among other inputs; F:2.5 records confidence alongside, not as,
  status); unification would make "authorised but weakly believed" and
  "believed but unevaluated" inexpressible.
- **Governance-owned canonical confidence.** Rejected: canonical confidence
  is assertion semantics carried on the canonical object (F:2.5, F:2.13A);
  governance evaluates — it does not own the Assertion's own belief state.
- **Behaviour as ownership class.** Rejected: explicitly contra F:2.3
  (ownership and behaviour are distinct); behaviour never re-routes
  stewardship.
- **Collection-only behaviour (inheritance without an Assertion field).**
  Rejected: F:2.5/ADR-0116 D3 place Behaviour on the Assertion; a
  collection-only model could not express mixed-behaviour knowledge within a
  Collection or mesh behaviour absent membership.
- **Synthesis assigning Authorised/Incontrovertible status.** Rejected:
  contradicts ADR-0115 Determination 4 and F:7 §8's proposal/decision
  split.

## Follow-On Considerations

- **CAND-0119 (Relationship Model)** authors relationship confidence,
  strength and lifecycle against Determination 10's boundary table; the
  Supersedes and Derived From vocabulary alignment it owns intersects
  Determination 4's promotion provenance. The semantics of the "Status
  Split" review outcome belong to that supersession alignment; "Status
  Archived" belongs to the preservation boundary (Iceberg) and the
  operational wave.
- **CAND-0122 (Perspective and Lens Registry Model)** authors perspective
  confidence profiles and the derived contextual-acceptance evaluation layer
  reserved by Determinations 3 and 5 (including F12-OQ1, per ECOS-F-05).
- **CAND-0123 / CAND-0124 (Engram Model / Understanding Model)** author
  understanding confidence against Determination 7's separation; Engram
  lifecycle independence per Determination 10.
- **CAND-0126 (Governance Stewardship Model)** ratifies the acceptance,
  review, escalation and authorisation rule sets this ADR's boundary assumes;
  Determination 6 is the seam. CAND-0118's consumers are reviewed against
  CAND-0126 before closure.
- **CAND-0128 (Collection Model)** authors membership, visibility and
  membership-time behaviour adoption against Determinations 5 and 9.
- **F1-OQ3 is closed** by this ADR. **F-2 is closed** — the
  confidence-semantics attribution to CAND-0118 is confirmed in
  Determination 7.
- **Status-history representation** and any per-status promotion-criteria
  configuration model are successor/implementation concerns flagged for the
  operational wave.
