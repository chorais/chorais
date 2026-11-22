# ECOS-F:5
# Behaviour & Invariants
# Charter (Redraft)

## Status

**APPROVED — OPEN (ACTIVE TRANCHE).**

(Opening executed by the ECOS-F:5 Opening Determination authority act
(`ECOS-F-5-opening-determination-authority-act.md`) — see the
post-issuance annotation and Opening-Gate Preconditions.)

This redraft charter was produced under the ECOS-F:5:R-01 Charter
Redraft commission (documentation only). It opens nothing, approves
nothing, grants no execution authority, lifts no standing pause, and
presumes no opening determination.

This charter supersedes the draft successor charter at
`Tranche-4-Domain-Model-Realisation/SUCCESSOR_TRANCHE_CHARTER.md`
(retained unmodified as historical evidence). The ECOS-F:5 Charter
Evaluation determined that draft INSUFFICIENT in scope definition and
adopted Recommendation C — RETURN FOR REDRAFT — with binding
requirements R-1..R-7. This redraft exists to satisfy those
requirements and nothing beyond them.

Opening of ECOS-F:5 requires separate authority acts comprising:

```text
Charter Approval Review
                  (COMPLETE — ECOS-F:5 Charter Approval Evaluation
                   ACCEPTED & CLOSED; charter APPROVED by the
                   ECOS-F:5 Charter Approval Determination subject
                   to AM-1..AM-3, now incorporated)

OG-1 Disposition  X-12 Estate Policy Pack
                  (DISCHARGED by the X-12 Disposition Review
                   authority act — see post-issuance annotation)

OG-3 Disposition  B-2 Tranche-Overlap Reconciliation
                  (ACCEPTED & DISCHARGED by the Charter Approval
                   Determination — see Routed Obligations
                   Register annotation)

OG-4 Disposition  Charter Approval
                  (DISCHARGED by the Charter Approval
                   Determination)

OG-2 Disposition  G-7 Layer-2 Validation Posture Amendment
                  (DISCHARGED by the G-7 Layer-2 Validation
                   Posture Amendment authority act — see
                   post-issuance annotation and the Layer
                   Architecture annotation)

Opening Determination
                  (EXECUTED — ECOS-F:5 Opening Determination
                   authority act; ECOS-F:5 OPEN as active tranche
                   — see post-issuance annotation)
```

Nothing in this charter executes any of the above. No gate is
executed, no pause is lifted, no work unit is opened, and no runtime
behaviour work begins under this document.

**Post-issuance annotation (authority acts, not charter execution):**
OG-1 has since been DISCHARGED by the X-12 Estate Policy Pack
Disposition Review authority act (`ECOS-F-X12-estate-policy-pack-
disposition-review-authority-act.md`): X-12 INCLUDED IN ECOS-F:5
SCOPE, destination ECOS-F:5:3 Trust & Visibility Behaviours,
disposition ACCEPTED. The conditional framing in ECOS-F:5:3 scope
and the X-12 Disposition Proposal section below is resolved by that
act — see the annotations there. The ECOS-F:5 Charter Approval
Evaluation (`ECOS-F-5-charter-approval-evaluation-d8-approval-
recommendation-report.md`) was subsequently ACCEPTED & CLOSED, and
the ECOS-F:5 Charter Approval Determination authority act has:
ACCEPTED and DISCHARGED OG-3 (B-2 overlap reconciliation adopted —
ladder evaluation semantics → ECOS-F:5; evolution-pipeline and mesh
re-evaluation consumption → ECOS-F:7, gated G-6); DISCHARGED OG-4;
and APPROVED this charter subject to incorporation of amendments
AM-1 through AM-3 (now incorporated — see the amendment annotations
in Programme Alignment, Excluded E-2/E-3, Routed Obligations
Register, AC-12, Constraint C-9 and Governance Notes N-7/N-8).
AM-4 (optional editorial OG-listing alignment) was left to Authority
discretion and was not directed, and has not been applied. OG-2
(G-7 posture amendment) has since been DISCHARGED by the G-7
Layer-2 Validation Posture Amendment authority act
(`ECOS-F-5-G7-layer-2-validation-posture-amendment-authority-act.md`),
which establishes the authoritative Layer-1/Layer-2 interpretation
for Behaviour & Invariants execution — see the Layer Architecture
annotation and Opening-Gate Preconditions. All four opening gates
(OG-1..OG-4) are now DISCHARGED. The ECOS-F:5 Opening Determination
authority act has since been recorded and has executed the opening:
ECOS-F:5 Behaviour & Invariants is OPEN as the active ECOS-F tranche
(programme state ECOS-F OPEN · ACTIVE-TRANCHE), with M-3 established
as the active-tranche milestone and CP-2 as the active certification
boundary. ECOS-F:5:0 is NOT commissioned by that act — each work
unit remains subject to separate commissioning acts. See
`ECOS-F-5-opening-determination-authority-act.md`.

---

# Authority Basis

This charter is prepared under the ratified programme planning and
governance baseline established by:

```text
ECOS-F:P-01
Programme Completion Planning & Dependency Analysis
ACCEPTED & CLOSED
  D-4 Behavioural Work Packages        RATIFIED (B-1..B-13)
  D-5 Candidate Tranche Structure      RATIFIED
  D-6 Recommended Programme Roadmap    RATIFIED
      (T2 Behaviour & Invariants; M-3; CP-2 seed;
       WBS gates G-1..G-8)

ECOS-F:P-02
Programme DECOR Reconciliation & Complexity Review
ACCEPTED & CLOSED
  Programme DECOR Baseline             ACTIVATED
  P-CON-01..07 governance constraints  BINDING
```

and follows the accepted and closed:

```text
ECOS-F:4  Domain Model Realisation
          CLOSED — CP-1 ACHIEVED · M-2 ACHIEVED ·
          Independent Validation (V-01) PASSED ·
          Repository Truth VERIFIED · 0 Closure Blockers

ECOS-F:4:V-01  Independent Validation Review
          ACCEPTED & CLOSED — 0 structural, composition,
          reference, persistence, equivalence or fidelity
          defects; observations OBS-V-01-A..F recorded with
          destinations

ECOS-F:5 Opening Readiness Review
          ACCEPTED — OUTCOME B: READY WITH CONDITIONS
          (runtime, persistence, validation, provider and
          repository-truth prerequisites verified present)

ECOS-F:5 Charter Evaluation
          ACCEPTED & CLOSED — Recommendation C:
          RETURN FOR REDRAFT; requirements R-1..R-7 adopted
          as binding (CE-F-1..CE-F-6)

ECOS-F:5:R-01 Charter Redraft
          COMMISSIONED — AUTHORISED FOR EXECUTION
          (documentation only)
```

The active programme DECOR baseline at
`.fugue/state/ecos/programme-decor.md` is the governing programme
constraint surface for this charter. No authority source supersedes
the binding inputs named by the ECOS-F:5:R-01 commission.

---

# Charter Classification

```text
Tranche Class      Execution Tranche
Execution Model    Behaviour & Invariants
Behaviour Type     Runtime-Capable · Model-Consuming ·
                   Semantics-Activating · Non-Realising
Milestone Target   M-3 — Semantics Executable
Certification      CP-2 — Behaviour & Semantics Certification
                   (name ratified at P-01 D-6; components defined
                   herein; adopted as the authoritative tranche
                   certification boundary)
Certification Floor CP-1 (standing; any CP-2 execution that
                   regresses a CP-1 element fails CP-2)
```

ECOS-F:4 completed the model-realisation obligation: 42 implemented
classes, FABRIC-FF-A determined-no-derivation, 43/43
dispositioned-or-better at Register Revision 11. This tranche
consumes that realised model and does not realise, modify or extend
it. It activates recorded semantics as executable behaviour through a
layer-2 semantic-evaluation capability, per the ratified roadmap
identity: **Behaviour & Invariants** (R-1). It is not a
semantic-enforcement-only tranche; the relationship between Layer-1
structural validation and Layer-2 semantic evaluation is defined
below.

---

# Programme Alignment

| Programme Element | Relationship to ECOS-F:5 |
|---|---|
| P-01 D-6 roadmap T2 | This tranche is the primary execution vehicle for T2 |
| M-3 (recorded semantics execute) | Closing milestone target — see Milestone M-3 |
| CP-2 (behaviour suites PASS; behavioural corpus) | Authoritative acceptance boundary — see Acceptance Boundary |
| B-1..B-7, B-12 (ratified behavioural work packages) | Chartered scope — see Behaviour Surface |
| B-8..B-11, B-13 | Remain with their ratified tranches (F:6, F:7, F:8, F:12) — excluded |
| G-7 (layer-2 posture amendment) | Opening-gate precondition — discharged by authority act before B-1 work |
| G-3 / G-4 / G-8 | Downstream gate acknowledgements — see Governance Notes; not F:5 work |
| X-12 Estate Policy Pack | Deferred to ECOS-F:5 by ECOS-F:4 OG-4; INCLUDED by the X-12 Disposition Review authority act — see X-12 Disposition Proposal |
| OBS-4:3-C · OBS-4:4-C · TemporalInstant · OBS-V-01-D | Routed obligations — explicitly incorporated, see Routed Obligations Register |
| OBS-V-01-A/B/C · OBS-4:5-B | Derivation Authority Review items — design inputs and constraints, not F:5 execution work |
| P-CON-01 (standing pauses) | All 13 standing pauses remain unlifted |
| P-CON-02 (serial commissioning) | Every work unit requires its own commission |
| Register authority (ECOS-F:4 acceptance acts; P-CON-07) | Register Revision 11 remains the sole derivation authority; never modified by behaviour work — see Governance Note N-7 (AM-1 citation correction) |
| P-CON-04 (gate discipline) | Gates execute only under owning-authority acts; deferral is governed, never silent |
| P-CON-05 (SD-1 restart validation) | Mandatory on every store-semantics change, per provider, at expanded corpus |
| P-CON-07 (no regression) | No accepted outcome may regress; CP-1 posture held throughout |

---

# Layer Architecture (ADR-0140 D-5, as amended by G-7)

The tranche operates within the four-layer authority separation
ratified at ADR-0140 D-5:

```text
L1  Schema Validation      Structural: required fields, types,
                           cardinality, optionality, closed-enum
                           membership, reference typing, structural
                           invariants. Owned by the canonical schema
                           (ECOS-F:4 realised surface). Outcome:
                           contract-conformant / defective.

L2  Semantic Validation    Meaningful and correct per ratified
                           semantic models. Owned by semantic
                           services and semantic ADRs. NEVER
                           performed by schema validation.
                           This tranche's primary surface.

L3  Governance Validation  Owned by governance (ADR-0124).

L4  Runtime Validation     Implementation layer; grants no
                           architectural authority.
```

**Boundary consequence (ratified verbatim):**

> Schema ≠ Governance — a contract-conformant object is not thereby
> governed, accepted, trusted, visible, ranked or authoritative.

Schema-validation failure never triggers repair, re-derivation or
re-evaluation of meaning. Layer-2 evaluation never grants governance
outcomes: engines propose, governance decides (B-2 doctrine).

**G-7 interaction.** The ratified WBS records G-7 — "Layer-2
validation posture amendment (ADR-0140 D-5 interpretation)" — as
requiring an authority act *before B-1*. This charter does not amend
ADR-0140 and does not discharge G-7. The layer-2 engine (B-1) operates
under the G-7 amendment once discharged; until then no B-1 work
begins (see Opening-Gate Preconditions). Layer-1 remains structural
throughout (R-1); the posture change is an owning-authority act, not
charter content.

**G-7 discharge annotation (authority act):** the G-7 Layer-2
Validation Posture Amendment authority act
(`ECOS-F-5-G7-layer-2-validation-posture-amendment-authority-act.md`)
has since discharged OG-2. The act reaffirms ADR-0140 D-5 ("Schema
≠ Governance"; contract-conformant ≠ governed, trusted, visible,
accepted or authoritative), establishes Layer-2 Semantic Evaluation
as a distinct execution surface authorised to evaluate meaning but
not to alter structural truth or grant governance outcomes
("Engines Propose, Governance Decides" remains binding), confirms
the chartered behavioural categories (invariant evaluation,
fact-status, relationship, collection, lifecycle, trust, visibility)
as Layer-2 concerns, adopts the OBS-V-01-D ghost-identifier posture
as the starting point (no correction performed by the act), and
confirms OBS-4:3-C, OBS-4:4-C and TemporalInstant enforcement as
legitimate Layer-2 concerns. The layer architecture above is
henceforth interpreted under that amendment. Layer-1 authority is
unchanged; no governance authority enters Layer-1.

---

# Behaviour Surface (Scale Facts)

Entry state, inherited from ECOS-F:4 closure (achieved and verified,
not re-executed):

```text
Register Revision       11

Implemented classes     42
Determined classes      1   (FABRIC-FF-A determined-no-derivation;
                             exclusion guard active standing behaviour)
Derived classes         0
Staged classes          0
Total                   43  (43/43 dispositioned-or-better — M-2)

Fields                  426 implemented
Invariants              259 registered (the layer-2 corpus input)
Conformance corpus      401 fixtures, index-verified, 0 orphans
Providers certified     Filesystem · SQLite · PostgreSQL
                        (provider equivalence at realised-model level;
                         three-way restart equivalence)
Certification           CP-1 ACHIEVED (byte-stable, deterministic)
Milestone               M-2 ACHIEVED & VERIFIED
Validation              ECOS-F:4:V-01 PASSED (0 closure blockers)
```

Chartered behavioural scope (ratified work packages, P-01 D-5
ECOS-F:5 column):

```text
B-1   Layer-2 semantic-invariant evaluation engine over the
      recorded invariant corpus; layer-1 remains structural;
      posture change requires authority (G-7)
B-2   Fact-status ladder behaviour — challenge/review/promotion/
      demotion evaluation semantics; engines propose, governance
      decides (ADR-0117)
B-3   Relationship lifecycle and acceptance-state behaviour
      (ADR-0118/0119/0120)
B-4   Collection membership, boundary, split, merge behaviour;
      collections are reference sets, not partitions (ADR-0125)
B-5   Lifecycle state machines — F-C semantics realised
      (ADR-0136)
B-6   Trust evaluation — fail-closed at use, event-bound, never
      cached (ADR-0134 D3–D4)
B-7   Visibility evaluation and propagation — evaluation at
      access, no visibility-path caching (ADR-0133)
B-12  Engram construction boundary — non-mutation of canonical
      knowledge (IA-05-AC8/AC9), adopted as an engine invariant

X-12  Estate Policy Pack consumption behaviours — INCLUDED in
      ECOS-F:5 scope by the X-12 Disposition Review authority
      act; destination ECOS-F:5:3 Trust & Visibility Behaviours
      (see X-12 Disposition Proposal annotation)
```

---

# Purpose

To convert the realised, certified and validated model of ECOS-F:4
into executing recorded semantics: a layer-2 semantic-evaluation
capability over the registered invariant corpus, the ratified family
behaviours over realised records, and the routed enforcement
obligations — without regressing any accepted programme outcome.

The objective is that, at tranche closure, recorded semantics execute:
M-3.

---

# Scope

## Included

### Layer-2 Invariant Engine

Implementation of B-1: the semantic-invariant evaluation engine
operating over the recorded invariant corpus (259 registered
invariants at Register Revision 11), producing semantic-evaluation
outcomes per the ratified semantic ADRs; failure semantics
fail-closed per owning doctrine.

### Routed Enforcement Obligations

Absorption of the routed runtime-enforcement items as engine
semantics: OBS-4:3-C, OBS-4:4-C, TemporalInstant bare-shape — see
Routed Obligations Register. Nothing silently inherited.

### Knowledge-Object Family Behaviours

B-2 fact-status ladder evaluation semantics (no governance outcome
granted by evaluation); B-3 relationship lifecycle and
acceptance-state behaviour; B-4 collection membership, boundary,
split and merge behaviour; B-5 lifecycle state machines (F-C
semantics).

### Trust & Visibility Behaviours

B-6 trust evaluation under the ADR-0134 doctrine (fail-closed at
use, event-bound, never cached); B-7 visibility evaluation and
propagation under the ADR-0133 doctrine (evaluation at access, no
visibility-path caching); X-12 estate-policy consumption behaviours
— INCLUDED per the X-12 Disposition Review authority act
(destination ECOS-F:5:3 recorded; see X-12 Disposition Proposal
annotation).

### Engram Boundary Invariant

B-12 engram construction boundary adopted as an engine invariant:
behaviour surfaces never mutate canonical knowledge (IA-05-AC8/AC9).

### Behavioural Corpus Expansion

Extension of the conformance corpus with behavioural fixtures across
all realised behaviours; index integrity maintained; negative,
dark-path and fail-closed fixture population; regenerable,
deterministic outputs.

### Certification

Execution of the CP-2 battery per the Acceptance Boundary, including
re-execution of the CP-1 structural battery as the standing floor,
provider equivalence over behaviour surfaces, and SD-1 restart
validation per provider.

### Closing Truth Inspection

Complete, non-sampled repository-truth inspection over behaviour
surfaces at tranche close.

## Excluded

ECOS-F:5 SHALL NOT:

```text
E-1   realise, modify or extend any realised model class;
      FABRIC-FF-A remains determined-no-derivation
E-2   modify register derivation content; Register Revision 11
      remains the sole derivation authority (ECOS-F:4 acceptance
      acts; P-CON-07 — see Governance Note N-7)
E-3   modify generated layer-1 contracts, validators, fixtures or
      manifests except through the behavioural corpus extension
      machinery (CP-2 C-3), which adds fixtures and never alters
      existing layer-1 outputs
E-4   create semantic, governance or runtime authority within the
      schema layer (ADR-0140 D-5 boundary preserved as amended
      by G-7)
E-5   grant governance outcomes through evaluation; engines
      propose, governance decides
E-6   cache trust or visibility-path results (ADR-0134/0133
      doctrines are binding, not advisory)
E-7   perform B-8/B-9 (discovery, graph traversal — ECOS-F:6)
E-8   perform B-10 (orchestration — ECOS-F:8, gated G-4)
E-9   perform B-11 (evolution pipeline / mesh re-evaluation —
      ECOS-F:7, gated G-6)
E-10  perform B-13 identity issuance (ECOS-F:12, gated G-8)
E-11  perform Derivation Authority Review work (OBS-4:5-B,
      OBS-V-01-A/B/C, OBS-4:6-A); consumed as design inputs only
E-12  access extended repository surfaces beyond the standing
      pause gates (TA-01 D-7 / ADR-0137 / IA-01 remain gate-bound)
E-13  lift any of the thirteen standing pauses
E-14  discharge G-3, G-4, G-7 or G-8; gates execute only under
      owning-authority acts (P-CON-04)
E-15  open ECOS-F:6, ECOS-F:7 or any successor tranche
```

---

# Routed Obligations Register (R-4)

Every obligation routed into ECOS-F:5 by previously accepted acts is
explicitly incorporated. Nothing silently inherited.

| Obligation | Source & Routing | Chartered Treatment |
|---|---|---|
| OBS-4:3-C — Sequence-of-ClosedEnumValue element membership | ECOS-F:4:3, carried to ECOS-F:5; reaffirmed at 4:4 and 4:5 acceptance | Engine enforcement semantics (B-1 scope): Sequence-of-ClosedEnumValue evaluates element membership at layer 2 |
| OBS-4:4-C — same item, second routing | ECOS-F:4:4 acceptance | Same treatment; dual routing reconciled into a single implementation obligation |
| TemporalInstant bare-shape enforcement | ECOS-F:4:1 routing; carried through 4:5 | Engine enforcement semantics (B-1 scope): TemporalInstant bare-shape constraint evaluated at layer 2 |
| OBS-V-01-D — ghost-identifier admission boundary | V-01, recorded to ECOS-F:5 awareness | Design input reviewed at ECOS-F:5:0 before behaviour design; the recorded-not-corrected posture is preserved pending authority review — the review determines whether and how behaviour surfaces interact with the admission boundary. No unilateral correction |
| OBS-V-01-A — graph component separation (4 components; FB bridge classes connect via untyped references) | V-01 → Derivation Authority Review | Design input (RA-1); no execution work |
| OBS-V-01-B — 9 untyped `RecordReference`/`RecordReferenceSet` fields accept any target class | V-01 → Derivation Authority Review | Design input (RA-2); runtime reference semantics must be designed against this recorded posture, never assumed away |
| OBS-V-01-C — `RecordReference` zero-or-more effectively capped 0..1 by type shape | V-01; classification refinement already ACCEPTED (OBS-4:5-C) | Design input (RA-3); multiplicity assumption recorded |
| OBS-V-01-F / SI-4 — indirect-only coverage of generated contracts and store internals | V-01, recorded to future programme consideration; SI-4 flags for any tranche touching generator or store internals | Test-discipline constraint (chartered as Constraint C-9 / Governance Note N-8 per Charter Approval Determination AM-3): direct tests supplement indirect coverage wherever F:5 work touches generator or store internals |

**B-2 tranche-overlap flag (for Authority confirmation, not resolved
here):** the ratified roadmap records B-2 fact-status behaviour in
both the ECOS-F:5 and ECOS-F:7 scope columns. The redraft
reconciliation — adopted in D-1/D-2 — is: **ladder evaluation
semantics belong to ECOS-F:5 under M-3; the evolution pipeline and
mesh re-evaluation consumption of ladder outcomes belong to ECOS-F:7
(gated G-6).** This flag is carried to the ECOS-F:5 Charter Approval
Review for confirmation.

**Disposition annotation (authority act):** the ECOS-F:5 Charter
Approval Determination has ACCEPTED this reconciliation (Finding
AP-F-4: consistent with M-3, tranche sequencing, G-6 ownership and
the ratified roadmap posture) and DISCHARGED OG-3 — ladder
evaluation semantics belong to ECOS-F:5; evolution-pipeline and
mesh re-evaluation consumption belong to ECOS-F:7 (gated G-6).

---

# X-12 Disposition Proposal (R-5)

ECOS-F:4 OG-4 recorded: *"X-12 shall be deferred to ECOS-F:5
Behaviour & Invariants. A recorded destination exists and the
dependency is explicit. X-12 — DEFERRED TO ECOS-F:5."*

This charter stages a **proposal**; it does not dispose X-12. The
disposition is made by the separately commissioned X-12 Estate Policy
Pack Disposition Review — the Authority's next activity alongside
charter approval evaluation.

**Disposition annotation (recorded authority act):** The X-12 Estate
Policy Pack Disposition Review authority act
(`ECOS-F-X12-estate-policy-pack-disposition-review-authority-act.md`)
has since determined: **X-12 Estate Policy Pack — DISPOSED. INCLUDED
IN ECOS-F:5 SCOPE. Destination ECOS-F:5:3 Trust & Visibility
Behaviours. Disposition Status: ACCEPTED. Outstanding Dependency
Removed: YES.** The proposal below is retained as the historical
basis of the adopted disposition; the conditionality in ECOS-F:5:3
scope is resolved to INCLUDED by the act, subject to the charter
constraints and certification boundaries (CP-2 C-1 inventory
expands accordingly).

```text
Proposal  INCLUDE X-12 consumption behaviours within ECOS-F:5:3
          (Trust & Visibility Behaviours), as estate vitality,
          retention and decay policy consumed by trust/visibility
          evaluation surfaces.

Basis     OG-4's recorded dependency is explicit and points at
          ECOS-F:5; trust and visibility are the natural load-
          bearing consumers; deferral beyond F:5 would leave the
          routed destination dangling.

Alternative  EXCLUDE with a re-routed recorded destination (e.g.
          ECOS-F:6 or ECOS-F:7) — requires an authority act
          amending the OG-4 destination; not proposed as the
          default.

Either way  X-12 does not remain ambient. If included, ECOS-F:5:3
          scope and the CP-2 C-1 behaviour inventory expand
          accordingly; if excluded, the destination is re-recorded
          and ECOS-F:5:3 proceeds without it.
```

---

# Analysis Register (RA-1..RA-5)

Required analyses, dispositioned as scope, assumptions, constraints
or exclusions. None ignored.

| ID | Subject | Disposition |
|---|---|---|
| RA-1 | OBS-V-01-A — typed-reference graph has 4 components over 42 classes; 6 FB bridge classes connect to other families only via untyped Identifier-bearing references; FA-LENS isolated via untyped Vocabulary | **CONSTRAINT** — layer-2 evaluation operates per component; cross-component semantic flows run over untyped reference surfaces whose governance implications are recorded (RA-2); no structural change authorised |
| RA-2 | OBS-V-01-B — 9 registered untyped reference fields accept any target class at runtime | **SCOPE INPUT** — behaviour semantics over untyped references must be designed against the recorded posture; any runtime typing-tightening is a Derivation Authority matter, not F:5 work |
| RA-3 | OBS-V-01-C — `RecordReference` zero-or-more instances effectively capped 0..1 by type shape; `RecordReferenceSet` is the list form | **ASSUMPTION** — behaviour engines assume the effective multiplicity; flagged for derivation-authority confirmation as part of the recorded classification refinement |
| RA-4 | WBS gate G-7 — layer-2 validation posture amendment must execute before B-1 | **PROCESS GATE** — staged as Opening-Gate Precondition OG-2; no B-1 work before discharge. (Subsequently DISCHARGED by the G-7 Layer-2 Validation Posture Amendment authority act — see Opening-Gate Preconditions and Layer Architecture annotations) |
| RA-5 | ADR-0140 D-5 — Layer-1/Layer-2 boundary; schema validation never evaluates meaning | **BOUNDARY** — verbatim layer architecture adopted (see Layer Architecture); enforced structurally by CP-2 C-4 |

---

# Opening-Gate Preconditions

The following dispositions are staged (not executed) and are executed
by the opening authority acts, not by ECOS-F:5 work:

```text
OG-1  X-12 Estate Policy Pack — DISCHARGED by the X-12 Estate
      Policy Pack Disposition Review authority act: INCLUDED in
      ECOS-F:5 scope, destination ECOS-F:5:3, disposition
      ACCEPTED. Recorded at
      `ECOS-F-X12-estate-policy-pack-disposition-review-authority-act.md`.

OG-2  G-7 Layer-2 Validation Posture Amendment — DISCHARGED by the
      G-7 Layer-2 Validation Posture Amendment authority act
      (`ECOS-F-5-G7-layer-2-validation-posture-amendment-authority-act.md`),
      recorded before any B-1 work (P-01 D-4: "authority act before
      B-1" satisfied). ADR-0140 D-5 REAFFIRMED; Layer-2 Semantic
      Evaluation Authority ESTABLISHED; Layer-1 authority UNCHANGED;
      Schema ≠ Governance PRESERVED.

OG-3  B-2 tranche-overlap confirmation — ACCEPTED & DISCHARGED by
      the ECOS-F:5 Charter Approval Determination (Finding AP-F-4):
      the ladder-semantics (F:5) vs evolution-pipeline (F:7)
      reconciliation is adopted.

OG-4  Charter Approval Determination — DISCHARGED by the ECOS-F:5
      Charter Approval Determination: this charter is APPROVED
      subject to incorporation of AM-1..AM-3 (incorporated).

Opening Determination — a separate act. Approval is not opening.
```

No behaviour work begins before OG-1..OG-4 are discharged.

**Gate-posture annotation (authority acts):** OG-1, OG-2, OG-3 and
OG-4 are all DISCHARGED. The sole remaining precondition for
behaviour work is the Opening Determination authority act; the
tranche remains NOT OPENED until that act.

**Opening-posture annotation (2026-11-20):** the Opening
Determination has been executed by the ECOS-F:5 Opening Determination
authority act (`ECOS-F-5-opening-determination-authority-act.md`).
All four opening gates stand DISCHARGED and the opening itself is
EXECUTED: ECOS-F:5 Behaviour & Invariants is OPEN as the active
ECOS-F tranche (programme state ECOS-F OPEN · ACTIVE-TRANCHE);
findings O-1..O-5 recorded (Charter APPROVED; M-3 ESTABLISHED; CP-2
ESTABLISHED; Opening Gates SATISFIED; Readiness Posture VERIFIED);
inherited position Register Revision 11 — 42 implemented / 0 derived
/ 0 staged / 1 determined / 43 total, CP-1 ACHIEVED, M-2 ACHIEVED &
VERIFIED. Binding constraints C-1..C-8 of the act apply (pauses
unlifted; serial commissioning; Register Revision 11 authoritative;
CP-1 floor; no self-acceptance; Schema ≠ Governance; Engines Propose,
Governance Decides; F:6/7/8 unopened). The act authorises
commissioning activity for ECOS-F:5:0 only — ECOS-F:5:0 is NOT
commissioned and awaits its separate commissioning act.

---

# Work-Unit Structure (R-6)

```text
ECOS-F:5:0  Layer-2 Framework & Corpus Extension Establishment
            Framework architecture; semantic fixture extension
            machinery; behaviour inventory derived from owning
            ADRs; OBS-V-01-D admission-boundary review (design
            input); X-12 design review (included per the X-12
            Disposition Review authority act).
            Depends on: opening determinations.
            No behaviour implementation yet.

ECOS-F:5:1  Layer-2 Invariant Engine
            B-1 over the recorded invariant corpus; routed
            enforcement items (OBS-4:3-C, OBS-4:4-C,
            TemporalInstant) absorbed as engine semantics; B-12
            non-mutation invariant. Layer-1 byte-stable throughout
            (empty-diff regeneration).
            Depends on: ECOS-F:5:0.

ECOS-F:5:2  Knowledge-Object Family Behaviours
            B-2 ladder evaluation semantics; B-3 relationship
            lifecycle; B-4 collection behaviours; B-5 lifecycle
            state machines. Governance boundaries respected
            throughout.
            Depends on: ECOS-F:5:1.

ECOS-F:5:3  Trust & Visibility Behaviours
            B-6 (fail-closed, event-bound, never cached);
            B-7 (evaluation at access, no path caching);
            X-12 consumption behaviours — INCLUDED per the
            X-12 Disposition Review authority act (destination
            ECOS-F:5:3 recorded).
            Depends on: ECOS-F:5:1 (engine);
            ECOS-F:5:2 (metadata surfaces exercised).

ECOS-F:5:4  Behaviour Corpus Expansion & Conformance
            Behavioural fixture extension across all realised
            behaviours; index integrity; negative and dark-path
            populations; regenerable deterministic outputs.
            Depends on: ECOS-F:5:1..5:3.

ECOS-F:5:5  CP-2 Certification & Closing Truth Inspection
            Full CP-2 boundary (C-1..C-8); closing non-sampled
            repository-truth inspection; reconciliation review;
            closure-readiness package. No implementation
            authority — findings surface, never self-correct.
            Depends on: ECOS-F:5:0..5:4.
```

Dependency sequencing:

```text
[Authority acts: OG-1..OG-4 + Opening Determination]
        │
        ▼
ECOS-F:5:0 ──► ECOS-F:5:1 ──► ECOS-F:5:2 ──► ECOS-F:5:3
                    │             │             │
                    └─────────────┴─────────────┘
                                  ▼
                            ECOS-F:5:4 ──► ECOS-F:5:5 ──► CP-2 / M-3
```

Serial commissioning throughout (P-CON-02): one authority act per
work unit; recognition is not commission; no work unit self-accepts.

---

# Objectives

```text
O-1  Make recorded semantics execute: achieve M-3 over the realised
     model without regressing any accepted outcome (P-CON-07)

O-2  Preserve the layer architecture: layer-1 remains structural;
     no semantic, governance or runtime authority enters the
     schema layer (ADR-0140 D-5 as amended by G-7)

O-3  Implement every routed enforcement obligation explicitly —
     nothing silently inherited, discarded or left implicit

O-4  Respect every recorded governance boundary: engines propose,
     governance decides; trust never cached; visibility evaluated
     at access; canonical knowledge never mutated (B-12)

O-5  Hold the certification floor: CP-1 battery PASS at every
     behaviour advance; byte-stability and determinism maintained

O-6  Produce CP-2 evidence sufficient for an informed ECOS-F:5
     closure determination
```

---

# Required Activities

```text
A-1  Establish the layer-2 evaluation framework and behaviour
     inventory (ECOS-F:5:0)
A-2  Implement the layer-2 semantic-invariant engine over the
     registered invariant corpus (B-1)
A-3  Absorb routed enforcement obligations as engine semantics
A-4  Implement family behaviours B-2..B-5 under their owning
     doctrines
A-5  Implement trust and visibility behaviours B-6/B-7 under their
     fail-closed and evaluation-at-access doctrines
A-6  Adopt the B-12 non-mutation invariant across behaviour
     surfaces
A-7  Expand the conformance corpus with behavioural fixtures and
     maintain index integrity
A-8  Execute provider equivalence and SD-1 restart validation over
     behaviour surfaces, per provider
A-9  Re-execute the CP-1 structural battery as the certification
     floor
A-10 Execute the CP-2 battery and closing truth inspection
```

---

# Deliverables

```text
D-1  ECOS-F:5:0 Framework & Behaviour Inventory Report
D-2  Layer-2 Invariant Engine Report (incl. routed-item
     implementation evidence)
D-3  Family Behaviours Report (B-2..B-5)
D-4  Trust & Visibility Behaviours Report (B-6/B-7; X-12)
D-5  Behaviour Corpus Expansion & Conformance Report
D-6  CP-2 Certification Report
D-7  Closing Truth Inspection Report
D-8  M-3 Verification & Reconciliation Report
D-9  Execution Records (per work unit)
```

---

# Milestone M-3 — Semantics Executable (R-2)

**Ratified core (adopted verbatim, P-01 D-6, T2):** *"Milestone M-3:
'recorded semantics execute' — layer-2 invariant engine + family
behaviours (fact status, relationships, collections, lifecycle
states, trust, visibility)."*

**Definition.** M-3 is achieved when the recorded semantics of the
realised model execute as runtime behaviour through a layer-2
semantic-evaluation capability, without any regression of the
realised model or its certification posture.

**Achievement criteria:**

```text
M3-1  The layer-2 semantic-invariant engine is operational over
      the recorded invariant corpus (259 registered invariants at
      Register Revision 11), producing semantic-evaluation
      outcomes per the ratified semantic ADRs.
M3-2  The family behaviours execute over realised records: fact
      status (ladder evaluation semantics), relationships,
      collections, lifecycle states, trust, visibility.
M3-3  The routed enforcement obligations (OBS-4:3-C, OBS-4:4-C,
      TemporalInstant bare-shape) are implemented within the
      engine.
M3-4  Behaviour suites PASS per family, including negative and
      fail-closed paths per the owning doctrines.
M3-5  The realised model, its contracts, fixtures and register
      content are unregressed: CP-1 battery held PASS;
      regeneration byte-stable; layer-1 unchanged.
```

**Relationship to M-2.** M-2 (43/43 dispositioned-or-better at
Register Revision 11) is the entry state of ECOS-F:5 — achieved,
verified and inherited, not re-executed. M-3 converts that static
realised surface into executing semantics. M-3 is the exit milestone
of ECOS-F:5 and the entry dependency of ECOS-F:6 (Discovery & Query)
and ECOS-F:7 (Knowledge Execution).

---

# Acceptance Boundary — CP-2

**Name and basis.** CP-2 is recorded in the ratified roadmap (P-01
D-6): *"behaviour suites PASS; corpus extended with behavioural
fixtures."* The ratified record supplies the name and seed; this
charter defines the boundary components, acceptance evidence and
certification expectations. The boundary is not implied (R-3).

| ID | Component | Acceptance Evidence |
|---|---|---|
| C-1 | Behaviour realisation completeness — every chartered behaviour implemented and evidenced; per-family inventory reconciles to charter scope and owning ADRs | Complete per-family behaviour inventory; no partially realised behaviour |
| C-2 | Semantic evaluation correctness — layer-2 outcomes agree with the ratified semantic models; failure semantics fail-closed per owning doctrine | Per-family evaluation evidence; dark/negative suites (rejection and fail-closed paths) PASS |
| C-3 | Behavioural corpus expansion — corpus extended with behavioural fixtures; index integrity maintained; no orphans | Fixture inventory reconciliation; index verification |
| C-4 | Layer-boundary integrity — no semantic, governance or runtime authority created in the schema layer; layer-1 outputs unchanged; ADR-0140 D-5 boundary maintained under the G-7 amendment | Layer-1 byte-stability evidence (empty-diff regeneration); boundary verification against the G-7 amendment act |
| C-5 | Structural-gate stability — the CP-1 battery re-executed and held PASS over the realised model | Build, vet, test, register linkage, index, regeneration, error taxonomy, path, drift, certification — all PASS |
| C-6 | Persistence, provider and restart stability over behaviour surfaces — provider equivalence and SD-1 restart validation re-executed; evaluation outcomes provider-invariant where ratified (trust never cached; visibility evaluated at access) | Pairwise provider equivalence; SD-1 restart (positive + negative populations) per provider; three-way restart equivalence |
| C-7 | Runtime-governance evidence — governance-adjacent behaviours (trust, visibility) execute with their recorded governance boundaries respected | Per-behaviour governance-boundary evidence; non-mutation invariant evidence (B-12) |
| C-8 | Closing repository truth — complete, non-sampled inspection; implementation claims supported by executable evidence; documentation never counted as implementation; shadow-implementation search clean | Closing truth inspection report |

**Certification expectations:**

```text
X-1  CP-2 is executed once, at ECOS-F:5:5, over the complete
     behaviour population — no sampling.
X-2  Every component must PASS; no component may be abbreviated.
X-3  CP-1 is the standing certification floor: any CP-2 execution
     that regresses a CP-1 element fails CP-2.
X-4  CP-2 evidence feeds the ECOS-F:5 closure determination,
     following the CP-1 → ECOS-F:4:6 → V-01 pattern (certification,
     closing inspection, then adversarial validation at the
     Authority's discretion).
```

---

# Strong Acceptance Criteria

## Behaviour Realisation

```text
AC-1   Every chartered behaviour (B-1..B-7, B-12; X-12) is
       implemented and evidenced.
AC-2   No chartered behaviour remains partially realised.
AC-3   Every realised behaviour traces to its owning ADR and
       ratified work package.
AC-4   The behaviour inventory reconciles to charter scope with no
       fabricated behaviour introduced.
```

## Semantic Correctness & Enforcement

```text
AC-5   Layer-2 evaluation outcomes agree with the ratified
       semantic models across the invariant corpus.
AC-6   OBS-4:3-C, OBS-4:4-C and TemporalInstant bare-shape are
       enforced at layer 2 and evidenced.
AC-7   Negative and fail-closed paths PASS per owning doctrine.
AC-8   The OBS-V-01-D admission-boundary review is recorded at
       ECOS-F:5:0 before behaviour design; no unilateral posture
       change occurs.
```

## Layer Boundary & Model Integrity

```text
AC-9   No semantic, governance or runtime authority is created in
       the schema layer (ADR-0140 D-5 as amended by G-7).
AC-10  Layer-1 outputs are unchanged; empty-diff regeneration
       demonstrated; regeneration byte-stable and deterministic.
AC-11  Canonical knowledge is never mutated by behaviour surfaces
       (B-12 non-mutation invariant evidenced).
AC-12  Register Revision 11 content is unregressed (ECOS-F:4
       acceptance acts; P-CON-07 — see Governance Note N-7).
```

## Governance Boundaries

```text
AC-13  Engines propose, governance decides: no evaluation grants a
       governance outcome.
AC-14  Trust is never cached; event-bound, fail-closed at use
       (ADR-0134 D3–D4) — evidenced under adversarial test paths.
AC-15  Visibility is evaluated at access; no visibility-path
       caching (ADR-0133) — evidenced.
AC-16  No standing pause is lifted; all thirteen remain unlifted.
AC-17  No gate (G-3, G-4, G-7, G-8) is discharged by ECOS-F:5
       work.
```

## Certification & Verification

```text
AC-18  Behaviour suites PASS per family (C-1, C-2).
AC-19  Corpus extension complete; index verified; 0 orphans
       (C-3).
AC-20  CP-1 battery re-executed and held PASS (C-5).
AC-21  Provider equivalence PASS across all provider pairs over
       behaviour surfaces (C-6).
AC-22  SD-1 restart validation PASS per provider, positive and
       negative populations (C-6).
AC-23  CP-2 executed in full, non-sampled, unabbreviated (X-1,
       X-2).
```

## Repository Truth & Closure

```text
AC-24  Closing repository-truth inspection complete and
       non-sampled (C-8).
AC-25  Documentation is never counted as implementation; shadow-
       implementation search clean.
AC-26  M-3 achievement criteria M3-1..M3-5 verified.
AC-27  Every tranche observation possesses an explicit disposition
       or destination at closure.
AC-28  The completion statement is demonstrably true.
```

---

# Completion Statement

ECOS-F:5 shall not be closed unless the following statement is
demonstrably true:

> The recorded semantics of the realised ECOS-F:4 model execute as
> runtime behaviour through a certified layer-2 semantic-evaluation
> capability: the invariant corpus evaluates, the ratified family
> behaviours execute, every routed enforcement obligation is
> explicitly implemented, the layer architecture is preserved
> without semantic or governance authority entering the schema
> layer, all governance boundaries (engines propose, governance
> decides; trust never cached; visibility evaluated at access;
> canonical knowledge never mutated) are held under adversarial
> evidence, the certification floor CP-1 is unregressed, CP-2 is
> satisfied in full, repository truth is established through
> non-sampled inspection, M-3 is achieved, and no accepted programme
> posture has regressed.

---

# Constraints

```text
C-1   ECOS-F:5 remains NOT OPENED until the Opening Determination
      authority act.
C-2   Approval of this charter by a future act does not open the
      tranche.
C-3   All thirteen standing pauses remain unlifted throughout.
C-4   Serial commissioning (P-CON-02) governs every work unit.
C-5   Register Revision 11 remains the sole derivation authority;
      behaviour work never modifies it (ECOS-F:4 acceptance acts;
      P-CON-07 — see Governance Note N-7).
C-6   G-7 discharges before B-1; no exception (P-CON-04).
C-7   SD-1 restart validation is mandatory on every store-semantics
      change, per provider (P-CON-05).
C-8   ECOS-F:6, ECOS-F:7 and ECOS-F:8 remain unopened; B-8..B-11
      and B-13 remain with their ratified tranches.
C-9   Test discipline (OBS-V-01-F / SI-4; incorporated per the
      Charter Approval Determination AM-3): any ECOS-F:5 work that
      touches generator or store internals supplements the indirect
      coverage with direct tests within that work unit's acceptance
      evidence (see Governance Note N-8).
```

---

# Governance Notes

```text
N-1  G-3 (record-status grant): the FF-family grant exists
     (ECOS-F ACA-09 D-3..D-6, ratified and annotated into
     ADR-0140). Any residual G-3 disposition is due no later than
     F:5/F:6 execution per RK-2 — an owning-authority act, not
     ECOS-F:5 execution work.

N-2  G-4 (ADR-C01/C02 reconciliation): gates B-10 / ECOS-F:8;
     RK-2 deadline F:5/F:6 execution at latest — not ECOS-F:5
     work.

N-3  G-8 (identity issuance): gates B-13 / ECOS-F:12 — not
     ECOS-F:5 work.

N-4  Terminology discipline: gate numbering follows the P-02
     authoritative gate table (G-1 WP-08 · G-2 IC-2 · G-3
     record-status grant · G-4 ADR-C01/C02 · G-5 ADR-C11/AR-02 ·
     G-6 ADR-C07 · G-7 layer-2 posture · G-8 identity issuance).
     Historic ACA-08 gap numbering is not used in this charter.

N-5  The B-2 F:5/F:7 roadmap overlap is flagged in the Routed
     Obligations Register and requires Authority confirmation at
     charter approval (OG-3). It is not resolved by this charter.

N-6  OBS-4:6-A and OBS-4:5-B remain with Derivation Authority
     Review; this charter neither rewrites historic records nor
     acts on them.

N-7  Citation correction (Charter Approval Determination AM-1):
     four citations in this charter (Programme Alignment, Excluded
     E-2, AC-12, Constraint C-5) previously attributed register
     authority to P-CON-03. Programme DECOR records P-CON-03 as
     the Knowledge Corpus exclusion, not register authority.
     Register authority is anchored in the ECOS-F:4 acceptance
     acts (Register Revision 11 as the sole derivation authority)
     and reinforced by P-CON-07 (no regression). The citations
     have been corrected to those sources; the substantive
     posture is unchanged.

N-8  Test-discipline constraint (Charter Approval Determination
     AM-3; OBS-V-01-F / SI-4): the ECOS-F:4:V-01 validation review
     recorded that coverage of generated contracts and store
     implementation surfaces is indirect-only, and SI-4 flags this
     for any tranche touching generator or store internals. Any
     ECOS-F:5 work unit touching generator or store internals
     shall supplement indirect coverage with direct tests
     (Constraint C-9). Recorded as a chartered test-discipline
     constraint, not a routed execution obligation.
```

---

# Expected Outcome

Successful completion of ECOS-F:5 will establish that recorded
semantics execute over the realised model: M-3 achieved, CP-2
satisfied, the layer architecture preserved, governance boundaries
held, and the realised surface unregressed — providing the entry
substrate for ECOS-F:6 (Discovery & Query) and ECOS-F:7 (Knowledge
Execution).

---

## End Of Charter (Redraft — CANDIDATE, NOT APPROVED, NOT OPENED)
