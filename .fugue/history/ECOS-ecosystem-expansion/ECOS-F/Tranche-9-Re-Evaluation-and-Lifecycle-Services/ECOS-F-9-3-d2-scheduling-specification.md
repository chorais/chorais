# ECOS-F:9:3 — D-2: Scheduling Specification

> Deliverable of ECOS-F:9:3 (commission §5 D-2; specification only, no
> implementation). Executor: Fugue agent · Date: 2026-11-27. Commission
> questions served: Q1 (AC-9-3-2).
>
> **Status: SPECIFICATION CANDIDATE** — PROPOSED, not ratified. Produced
> inside the ratified perimeter; consumes the accepted :9:2 estate and
> D-1 (ST-9/SA-9/SIF-9/SCR-9) without modification.

## 0. Position in the estate

D-2 completes the normative machinery specification of **LC-4
(Scheduling)** at full clause grade. Scheduling remains — per :9:2-D-4
LC-4 — the **deterministic evaluation of schedule conditions over
certified state** producing schedule-due stimuli (ST-9-1). It decides
*when* re-evaluation may be triggered; it never decides *what* the
re-evaluation concludes (SR-1) and never makes trust decisions
(reformulation §3.2 non-objective; NSR-3).

## 1. Schedule model (SCH-9-1 .. SCH-9-5)

- **SCH-9-1 — Schedule conditions are typed declarative predicates.**
  A schedule condition SHALL be a typed, declarative predicate over
  certified state (determinations, assessments, Understanding artefact
  records, execution outcomes, lifecycle records, schedule history) —
  expressed as references to certified state, never inline values
  (A-1/A-2; NSR-2).
- **SCH-9-2 — Certified-state consumption only.** Schedule evaluation
  SHALL consume only admitted, provenance-carrying certified state
  through the Store seam (NSR-2; A-1..A-7). No schedule condition SHALL
  consume inline data, external unattested state or trust-derived
  fields (NSR-3).
- **SCH-9-3 — Schedule output space is closed.** Evaluation of a
  schedule condition SHALL produce exactly one of: (a) a schedule-due
  stimulus (ST-9-1), (b) a schedule-history record (RI-4 class), or
  (c) a typed failure record. No other output exists (NSR-1; REQ-9-05).
- **SCH-9-4 — Determinism.** For equivalent schedule conditions against
  equivalent certified state, schedule output SHALL be identical
  (stimulus emitted or not, history record content) (M7-3; REQ-9-03
  analogue). All nondeterminism sources SHALL be pinned (TC-9-2) or
  excluded from condition inputs.
- **SCH-9-5 — Schedule history is provenance.** Every schedule
  evaluation SHALL append CR-5 lineage linking condition, evaluated
  state and output (NSR-4; M7-4). Schedule history is admissible RI-4
  input for later re-evaluations.

## 2. Trigger model (TRG-9-1 .. TRG-9-5)

- **TRG-9-1 — Triggers are declared, not coded.** A trigger SHALL be a
  declared binding of (condition, stimulus class, target scope).
  Trigger logic SHALL NOT exist as free imperative code paths; the
  trigger registry is itself certified state appended with lineage.
- **TRG-9-2 — Trigger outputs are stimuli or records only.** Trigger
  firing SHALL produce an admissible stimulus (ST-9 class) and/or a
  record; it SHALL NEVER directly invoke engine evaluation, effect any
  authority change or bypass the stimulus admissibility rules (SA-9-1..
  SA-9-7; NSR-1).
- **TRG-9-3 — Trigger sources are certified only.** Conditions may bind
  schedule evaluations (LC-4), projection observations (LC-5), review
  instances (LC-2), lifecycle records (RI-4), upstream outputs
  (ST-9-5) and attested external origins (ST-9-6). No trigger binds to
  unattested or trust-carrying sources (NSR-2/NSR-3).
- **TRG-9-4 — Trigger evaluation is deterministic.** Trigger evaluation
  SHALL satisfy the SCH-9-4 determinism obligation; for equivalent
  conditions and equivalent certified state, the same triggers fire
  (M7-3).
- **TRG-9-5 — No scheduler-driven trust decisions.** No trigger,
  schedule or timing element SHALL evaluate, weight, cache or act on
  trust. Trust enters only at use time inside a re-evaluation, never
  inside the machinery that causes one (NSR-3; BX-9-7; SR-3).

## 3. Timing constraints (TC-9-1 .. TC-9-6)

- **TC-9-1 — Timing governs when, never whether-or-what.** Timing
  SHALL affect only *when* stimuli are issued and consumed. Timing
  SHALL NOT alter the content of any outcome, the admissibility of any
  input or the authority consequence of any record (M7-3 posture;
  NSR-1).
- **TC-9-2 — Wall-clock is pinned, not consulted.** Wall-clock time
  SHALL appear only as a pinned identity field (SIF-9-4) and in replay
  contexts. No evaluation, condition or outcome SHALL read wall-clock
  as an input (REQ-9-03; RP lineage).
- **TC-9-3 — Monotonic sequencing.** Issuance and consumption sequences
  SHALL be monotonic per source (SCR-9-5); sequence numbers SHALL NOT
  be reused or reordered.
- **TC-9-4 — No real-time guarantees.** The specification claims no
  latency, deadline or real-time property. Delay is never a correctness
  criterion; a delayed stimulus remains admissible and is handled in
  issuance order.
- **TC-9-5 — Deadline-miss handling is typed.** Where a declared
  schedule expectation is missed, the machinery SHALL produce a typed
  deadline-miss record (RI-4 class) — never a silent drop and never an
  automatic re-grant of anything (NSR-1; SCR-9-3).
- **TC-9-6 — Pause-gated timing elements.** Any schedule or timing
  element whose corpus lineage is pause-gated ("as pause permits")
  remains UNSPECIFIED-IN-FORCE until the relevant pause is lifted
  (BX-9-6; A-7); the machinery SHALL treat such elements as inadmissible
  while pauses stand. Thirteen pauses UNLIFTED — unchanged by this
  specification.

## 4. Re-evaluation invocation conditions (RIC-9-1 .. RIC-9-6)

A schedule or trigger path SHALL cause a REVAL request to be issued if
and only if all of the following hold:

- **RIC-9-1 — Admissible stimulus.** An admissible stimulus (SA-9-1..
  SA-9-7) exists, with complete identity (SIF-9-1..6).
- **RIC-9-2 — Certified target scope.** The stimulus target scope
  (SIF-9-3) references certified determinations/assessments/outcomes/
  lifecycle state (A-1/A-2).
- **RIC-9-3 — Assemblable input set.** The referenced scope admits a
  pinned input set satisfying A-1..A-7; where the input set cannot be
  assembled, the invocation SHALL produce a typed Input Deficiency
  Report path (RO-5 posture), not a partial or empty evaluation.
- **RIC-9-4 — Pause check passes.** No A-7 pause gate applies to the
  target scope or the stimulus class.
- **RIC-9-5 — Governance-visible routing predeclared.** The resulting
  request's routing destination (REQ-9-04) is the certified governance
  path; invocation SHALL NOT be commissioned by any path whose outcomes
  would terminate elsewhere (NSR-1).
- **RIC-9-6 — Single-node issuance.** Issuance SHALL occur on the
  single node (NSR-6); distributedly-originating *inputs* remain
  consumable under A-6, but no issuance path is distributed.

## 5. Conformance check

SCH-9/TRG-9/TC-9/RIC-9 reduce to NSR-1..NSR-7 without exception:
scheduling is certified-path (NSR-2), deterministic (M7-3 posture),
trust-free (NSR-3), provenance-appending (NSR-4), single-node (NSR-6),
fail-closed (REQ-9-10) and zero-grant (NSR-1) on every path; pause-gated
elements remain gated (BX-9-6). Zero conflicts with the ratified
perimeter (AC-9-3-9 posture).

## 6. Finding

**F-9-3-D2-1.** Scheduling and triggering are fully specified at
normative clause grade: typed declarative schedule conditions over
certified state only (SCH-9-1..5), a declared-not-coded trigger model
whose outputs are stimuli or records and never authority effects
(TRG-9-1..5), timing constraints that pin all nondeterminism and
confine timing to *when* (TC-9-1..6), and closed invocation conditions
(RIC-9-1..6) that make every schedule-to-REVAL path admissibility-
gated, governance-visible and single-node. AC-9-3-2 is served at
candidate grade.

*End of D-2.*
