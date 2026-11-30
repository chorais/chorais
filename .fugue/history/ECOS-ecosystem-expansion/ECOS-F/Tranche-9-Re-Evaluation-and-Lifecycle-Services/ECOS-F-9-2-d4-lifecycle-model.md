# ECOS-F:9:2 — D-4: Lifecycle Model (Stimulus, Review, Reconsideration, Scheduling, Projection)

> Deliverable of ECOS-F:9:2 (commission §5 D-4; specification only).
> Executor: Fugue agent · Date: 2026-11-27. Commission questions served:
> Q4(concepts), Q6 (AC-9-2-4).
>
> **Status: SPECIFICATION CANDIDATE** — PROPOSED, not ratified. Defines
> the lifecycle concepts at model grade within the ratified perimeter;
> their full normative machinery specification is recommended for :9:3
> (D-7).

## 1. Lifecycle concepts (LC-1 .. LC-6)

### LC-1 — Stimulus

A stimulus is an **admitted trigger signal** handled by S-2 stimulus
handling: internal origin (schedule-due, projection observation, review
instance) or external origin. Normative properties:

- A stimulus is a trigger, never an evaluation input (D-2 RI-5) and
  never a grant (PO-1).
- Handling a stimulus MAY produce a lifecycle event record (RI-4) and/or
  cause a REVAL request (D-1).
- Stimulus handling operates on the certified path (NSR-2), single-node
  (NSR-6); no stimulus engine is specified or built by this work unit
  (commission N-4).

### LC-2 — Review

A review is a **governed examination instance** over certified state —
determinations, assessments, Understanding artefacts, execution
outcomes. Normative properties:

- A review instance is a provenance-carrying record (RI-4 admissible)
  identifying its scope and trigger.
- Review outcomes are re-evaluation outcomes (D-3) routed to governance;
  a review never determines (SR-1).
- Reviews are the lifecycle surface by which "review triggering" (RF-4,
  :9:0 review) is realised conceptually.

### LC-3 — Reconsideration

Reconsideration is the **governance-side act** of re-examining a
determination following a re-evaluation proposal (RO-1). Normative
properties:

- The reconsideration **decision** is a governance act, not a lifecycle
  act (SR-1/NSR-1; PO-1/PO-5).
- RE-EVALUATE's role is preparatory: assembling reconsideration inputs
  (the proposal's pinned input set, provenance and replay context) so
  the governance act is traceable and repeatable (M7-4, M7-8).
- Historic reconsideration wording implying autonomous re-decision is
  read through SR-1: propose, never decide.

### LC-4 — Scheduling

Scheduling is the **deterministic evaluation of schedule conditions over
certified state** producing schedule-due stimuli (LC-1). Normative
properties:

- Schedule evaluation consumes only certified state and produces only
  typed stimuli/records (NSR-2; RI-4/RI-5).
- For equivalent schedule conditions and equivalent certified state,
  schedule output is deterministic (M7-3 posture; REQ-9-03 analogue).
- Trust plays no role in scheduling decisions beyond use-time
  consumption (NSR-3); no scheduler-driven trust decisions exist
  (reformulation §3.2 non-objective).
- Pause-gated scheduling elements ("as pause permits" corpus lineage)
  remain **UNCHANGED and UNLIFTED** (BX-9-6; thirteen pauses).
- Single-node only (NSR-6). No scheduling service is built by this work
  unit (commission N-3).

### LC-5 — Projection

A projection is a **read-only derived view over certified state**,
produced through the certified seam. Normative properties:

- Projections consume admitted, provenance-carrying state and produce
  derived surfaces; they never become authoritative state and never
  write back (NSR-2; PO-1).
- Projection construction/maintenance events are provenance-carrying
  lifecycle records (NSR-4).
- Projections MAY surface observation stimuli (LC-1) that trigger
  re-evaluation.
- No projection engine is built by this work unit (commission N-5).

### LC-6 — State progression

Lifecycle state progression is **governed and auditable** (M7-8):
transitions occur only via governance acts; lifecycle machinery proposes
(RO-4), records (RO-2), and appends provenance (NSR-4). The lifecycle
model therefore contains exactly one authority boundary: the
governance routing record.

## 2. Concept interaction map

```text
Stimulus (LC-1) ──▶ triggers ──▶ REVAL request (D-1)
Scheduling (LC-4) ──▶ produces schedule-due stimuli ──▶ LC-1
Projection (LC-5) ──▶ surfaces observations ──▶ LC-1 (optional)
Review (LC-2) ──▶ governed examination instance ──▶ re-evaluation outcomes (D-3)
RE-EVALUATE ──▶ proposals (RO-1) ──▶ governance ──▶ Reconsideration (LC-3)
Governance ──▶ decisions ──▶ State progression (LC-6)
All lifecycle records ──▶ RI-4 (admissible re-evaluation inputs)
```

The map is closed: every arrow terminates either in a record, a
re-evaluation outcome, or a governance act. No arrow terminates in an
unrecorded effect.

## 3. Interaction with doctrine (Q6)

### 3.1 Replay

- REVAL requests carry replay context (D-1); outcomes (RO-2) are
  deterministic for equivalent inputs (REQ-9-03); lifecycle records
  (RI-4) are replay-disciplined per the RP-1..RP-6 / FM-1..FM-5 lineage:
  pinned inputs, deterministic reproduction, typed fail-closed handling,
  verdict-free replay reporting (M7-6).
- Lifecycle records are therefore certifiable evidence candidates for
  :9:6 assembly (evidence-grade posture per the F:8 :8:9 → :8:10
  pattern).

### 3.2 Provenance

- Every lifecycle record appends CR-5 lineage and never rewrites (NSR-4;
  M7-4). The chain trigger → request → outcome → routing is fully
  lineage-linked (REQ-9-02/REQ-9-06; A-5).
- Lifecycle events produced outside the certified path are inadmissible
  as inputs (RI-4 admissibility) — provenance is the admissibility
  boundary.

### 3.3 Trust

- Trust is consumed at use time only, everywhere in the lifecycle model
  (NSR-3; BX-9-7; M7-5). No lifecycle record carries, caches or
  propagates a verdict; scheduling and triggering make no persisted
  trust decisions; trust content never becomes provenance (PO-3).

### 3.4 Boundary doctrine

- Understanding enters the lifecycle model only as RI-1 inputs consumed
  read-only through the S-3 contracts; interactions reference canonical
  B-1..B-5 and respect IP-1..IP-6 / IX-1..IX-8 (NSR-5; BX-9-8).
- No lifecycle concept constructs, elevates or governs Engrams.
- Projections over Understanding state are views over certified records,
  never new Understanding artefacts (BX-9-8; PO-2).

## 4. Finding

**F-9-2-D4-1.** The five commissioned concepts (stimulus, review,
reconsideration, scheduling, projection) are normatively defined as
LC-1..LC-6 within the ratified perimeter, with a closed interaction map
in which every lifecycle arrow terminates in a record, a re-evaluation
outcome, or a governance act. Doctrine interaction (Q6) is explicit for
replay, provenance, trust and boundary; each reduces to one of NSR-1..
NSR-7. AC-9-2-4 is served at candidate grade; AC-9-2-7 spot-checked.

*End of D-4.*
