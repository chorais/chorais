# ECOS-F:9:3 — D-3: Review and Projection Specification (Review Instances, Projections, Lifecycle Review States, State Progression)

> Deliverable of ECOS-F:9:3 (commission §5 D-3; specification only, no
> implementation). Executor: Fugue agent · Date: 2026-11-27. Commission
> questions served: Q1 (AC-9-3-3).
>
> **Status: SPECIFICATION CANDIDATE** — PROPOSED, not ratified. Produced
> inside the ratified perimeter; consumes the accepted :9:2 estate and
> D-1/D-2 without modification.

## 0. Position in the estate

D-3 completes the normative machinery specification of **LC-2 (Review)**
and **LC-5 (Projection)** at full clause grade and completes **LC-6
(State progression)** with explicit progression rules. It also fixes
the two-tier structure that keeps lifecycle machinery inside SR-1:
record states are machinery-managed append events; authority states are
governance-only.

## 1. Review instances (RVW-9-1 .. RVW-9-6)

- **RVW-9-1 — A review instance is a provenance-carrying record.** A
  review is a governed examination instance over certified state,
  opened as an appended CR-5 record identifying its scope, trigger
  (SIF-9 identity reference) and input manifest (NSR-4; A-5). Opening
  a review is a record act, never an authority act.
- **RVW-9-2 — Reviews examine; re-evaluation evaluates.** A review
  instance SHALL assemble its examination inputs through the D-2 input
  model (RI-1..RI-6, A-1..A-7) and SHALL route its evaluation through
  the REVAL request model (REQ-9-01..10). Review machinery SHALL NOT
  contain an evaluation path of its own (NSR-2) — a review is a
  lifecycle surface onto re-evaluation, not a second engine.
- **RVW-9-3 — Review outcomes are re-evaluation outcomes.** The only
  results a review may produce are RO-1..RO-5 classes (closed space,
  D-3 :9:2), routed per REQ-9-04. A review never determines, never
  concludes reconsideration by itself (SR-1; AD-8 of
  AUTHORITY-ECOS-F-9-2-REVIEW-01).
- **RVW-9-4 — Review scope is pinned.** The examined state range is
  pinned at opening (SIF-9-3 seed) and SHALL NOT widen during the
  review's life; a widened examination requires a new review instance
  (determinism; REQ-9-03).
- **RVW-9-5 — Review triggering is stimulus-borne.** Reviews are opened
  by admissible stimuli (ST-9-3 or other classes per D-1) under
  RIC-9-1..6; no path opens a review outside the stimulus/admissibility
  frame (NSR-1).
- **RVW-9-6 — Reviews are auditable inputs.** Review instances and
  their phase records are RI-4-admissible lifecycle inputs for later
  re-evaluations (M7-8 audit posture).

## 2. Lifecycle review states (RST-9-1 .. RST-9-5)

The review-instance record state space is **closed**:

| State | Meaning | Entered by |
|---|---|---|
| **RST-9-1** — OPENED | Instance record appended; input assembly pending | Stimulus handling (SCR-9-2 output class) |
| **RST-9-2** — INPUTS-ASSEMBLED | Pinned input set recorded against the instance | Input assembly record |
| **RST-9-3** — EVALUATED | REVAL outcome recorded against the instance | Outcome record (RO-1..RO-5) |
| **RST-9-4** — ROUTED | Governance routing record appended (REQ-9-04) | Routing record |
| **RST-9-5** — CLOSED | Terminal state | Governance closure record or typed-failure closure record |

- **RST-9-A — Record states are not authority states.** A transition
  between RST-9-1..RST-9-5 is itself an appended lifecycle record and
  SHALL NOT confer, revoke, elevate or alter any authority, status,
  determination or artefact state (NSR-1; REQ-9-05). The zero-grant
  property holds on every state transition.
- **RST-9-B — Fail-closed states.** Any condition not covered by the
  state space SHALL produce a typed failure record (RO-5 posture)
  closing the instance at RST-9-5 with the failure recorded — never a
  silent or undefined state (REQ-9-10).
- **RST-9-C — Terminal closure authority.** Closure after an RO-1
  proposal SHALL be recorded as a governance routing result; machinery
  records the closure event but the closure's *consequence* (whether
  reconsideration proceeds) remains a governance act (LC-3; AD-8).

## 3. Projection models (PRJ-9-1 .. PRJ-9-6)

- **PRJ-9-1 — Projections are typed read-only derived views.** A
  projection SHALL be a declaratively defined, typed read-only view
  over certified state, computed through the Store seam (NSR-2). A
  projection definition is itself certified, lineage-appended state.
- **PRJ-9-2 — Projections never become authoritative.** Projection
  output SHALL never be written back, promoted to authoritative state
  or treated as determination/assessment content (LC-5; PO-1; BX-9-8).
- **PRJ-9-3 — Deterministic projection content.** For equivalent
  certified state and equivalent projection definition, projected
  content SHALL be identical (M7-3 posture); all projection
  nondeterminism SHALL be pinned or excluded (REQ-9-03 analogue).
- **PRJ-9-4 — Provenance-carrying maintenance.** Projection
  construction, refresh and expiry SHALL append CR-5 lineage records
  (NSR-4; LC-5).
- **PRJ-9-5 — Observation stimuli only.** The only lifecycle effect a
  projection may cause is emission of an admissible ST-9-2
  observation stimulus meeting a declared observation condition
  (D-1); projections SHALL NOT invoke the engine, alter records
  beyond their own maintenance lineage or effect any authority change
  (NSR-1).
- **PRJ-9-6 — Projections over Understanding are views, not artefacts.**
  A projection consuming Understanding records produces a view over
  certified records; it SHALL NOT produce, modify or simulate an
  Understanding artefact (BX-9-8; PO-2; NSR-5).

## 4. State progression rules (SPR-9-1 .. SPR-9-6)

Lifecycle state progression — the LC-6 governed-and-auditable surface
(M7-8) — SHALL obey:

- **SPR-9-1 — Two-tier separation.** Machinery progression is
  record-level only (appended records per RST-9-A); authority-level
  progression (determinations, statuses, lifecycle authority states)
  occurs exclusively via governance acts. Lifecycle machinery proposes
  (RO-4), records (RO-2) and appends provenance (NSR-4); it never
  progresses authority (SR-1).
- **SPR-9-2 — Lineage-linked transitions.** Every transition SHALL
  append lineage linking the transition to its cause (stimulus, outcome
  or governance record) (A-5; M7-4).
- **SPR-9-3 — Closed transition space.** Transitions exist only between
  the closed states defined in this estate (RST-9-1..5 for reviews;
  equivalent closed spaces for other lifecycle records). Undefined
  transitions are typed failures, never silent rewrites (REQ-9-10).
- **SPR-9-4 — Monotonic progression.** Record states SHALL NOT reverse
  (RST-9-n → RST-9-m where m < n). A genuinely new examination is a new
  review instance; reversal of any authority consequence is a governance
  reconsideration act, never a machinery transition (SR-1; LC-3).
- **SPR-9-5 — Auditable completeness.** Every lifecycle progression
  SHALL be reconstructable from appended lineage: trigger → stimulus →
  instance → outcome → routing → closure (M7-8; audit posture).
- **SPR-9-6 — Single-node progression.** All progression machinery
  SHALL operate single-node (NSR-6; M7-9); distributedly-originating
  inputs remain consumable under A-6 without distributed machinery.

## 5. Conformance check

RVW-9/RST-9/PRJ-9/SPR-9 reduce to NSR-1..NSR-7 without exception: every
review and projection path is certified-path (NSR-2), trust-free at
machinery level (NSR-3), lineage-appending (NSR-4), canonically
bounded (NSR-5), single-node (NSR-6), fail-closed (REQ-9-10) and
zero-grant (NSR-1) — including every state transition. Zero conflicts
with the ratified perimeter (AC-9-3-9 posture).

## 6. Finding

**F-9-3-D3-1.** Review, projection and state progression are fully
specified at normative clause grade: review instances whose only
outcomes are closed re-evaluation outcome classes (RVW-9-1..6), a
closed five-state review record lifecycle whose transitions are
themselves records and never authority effects (RST-9-1..5, RST-9-A..C),
typed read-only deterministic projections whose sole lifecycle effect is
observation stimuli (PRJ-9-1..6), and two-tier progression rules
holding SR-1 across the entire lifecycle surface (SPR-9-1..6). AC-9-3-3
is served at candidate grade.

*End of D-3.*
