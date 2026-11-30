# ECOS-F:9:3 — D-1: Stimulus Specification

> Deliverable of ECOS-F:9:3 (commission §5 D-1; specification only, no
> implementation). Executor: Fugue agent · Date: 2026-11-27. Commission
> questions served: Q1 (AC-9-3-1).
>
> **Status: SPECIFICATION CANDIDATE** — PROPOSED, not ratified. Produced
> inside the ratified perimeter (S-1..S-4, BX-9-1..BX-9-9, SR-1..SR-7,
> M7-1..M7-10) and consumes the accepted :9:2 estate (REQ-9-01..10,
> RI-1..RI-6, A-1..A-7, RO-1..RO-5, PO-1..PO-10, LC-1..LC-6,
> NSR-1..NSR-7) without modification.

## 0. Position in the estate

D-1 completes the normative machinery specification of **LC-1
(Stimulus)** at full clause grade. A stimulus remains — per :9:2-D-4
LC-1 — an **admitted trigger signal**, never an evaluation input (RI-5)
and never a grant (PO-1). This deliverable defines *what stimuli exist*,
*when they are admissible*, *what identity they carry* and *how they are
consumed*.

## 1. Stimulus classes (ST-9-1 .. ST-9-7)

The stimulus space is **closed**. Any signal not of a class below is
inadmissible and, if observed, SHALL be recorded as a typed deficiency
record (RO-5 posture) — never consumed, never ignored silently.

| Class | Definition | Origin | Produced by |
|---|---|---|---|
| **ST-9-1** — Schedule-Due Stimulus | Emitted when a schedule condition (D-2 SCH-9-1) evaluates true over certified state | LC-4 scheduling | Schedule evaluation |
| **ST-9-2** — Projection-Observation Stimulus | Emitted when a projection surface (D-3 PRJ-9-1) exposes an observation meeting a declared observation condition | LC-5 projections | Projection maintenance |
| **ST-9-3** — Review-Instance Stimulus | Emitted when a review instance (D-3 RVW-9-1) is opened or reaches an evaluation point | LC-2 reviews | Review machinery |
| **ST-9-4** — Lifecycle-Event Stimulus | Emitted by a certified lifecycle event record (RI-4) meeting a declared trigger condition | Certified lifecycle records | Lifecycle machinery |
| **ST-9-5** — Upstream-Process Stimulus | Emitted by certified upstream runtimes (determination runtime :7:2, assessment runtime :7:1, discovery estate) through their recorded output surfaces | Certified :7:3 foundations | Upstream runtimes |
| **ST-9-6** — External-Origin Stimulus | A signal of declared external origin, admissible only after origin attestation and only for classes declared externally consumable | Outside the certified estate | External actors |
| **ST-9-7** — Replay-Triggered Stimulus | Emitted by an authorised replay operation re-invoking a pinned prior request context (RP-1..RP-6 lineage) | Replay machinery | Replay operations |

Class restrictions:

- **ST-9-6 (external-origin) SHALL NOT** carry evaluation inputs inline;
  it carries at most a trigger identity and a target-scope reference
  (RI-5 boundary). All inputs are assembled from the certified estate
  (A-1..A-2).
- **ST-9-7 (replay-triggered) SHALL** carry the pinned replay context of
  the original request and SHALL produce outcomes under the identical
  determinism obligations (REQ-9-03); a replay stimulus never widens
  scope beyond the pinned request.

## 2. Stimulus admissibility (SA-9-1 .. SA-9-7)

A stimulus is **admissible** if and only if all of the following hold:

- **SA-9-1 — Certified origin.** The stimulus originates from a source
  on the certified path (NSR-2) or is an attested ST-9-6. Unattested
  external signals are inadmissible.
- **SA-9-2 — Typed identity.** The stimulus carries complete identity
  per §3 (SIF-9-1..SIF-9-6). Identity-incomplete signals are
  inadmissible.
- **SA-9-3 — No trust carriage.** The stimulus carries no trust verdict
  and no trust-derived field (NSR-3; A-3; BX-9-7). A trust-bearing
  signal is inadmissible and SHALL be recorded as a typed deficiency
  (RO-5 posture).
- **SA-9-4 — Trigger-not-input.** The stimulus carries no evaluation
  content; it references at most target scope and origin (RI-5; LC-1).
  Content-bearing signals are inadmissible as stimuli and, if their
  content is certified provenance-carrying state, MAY be recorded as
  RI-4 lifecycle-event inputs instead.
- **SA-9-5 — Provenance appendability.** Handling the stimulus will
  append CR-5 lineage (NSR-4). A stimulus whose handling cannot append
  provenance is inadmissible.
- **SA-9-6 — Distribution-origin governance.** Stimuli
  distributedly-originating are consumable under the governed
  consumption model (BX-9-1 clarification AD-4; A-6); no admissibility
  rule assumes, creates or requires distributed execution machinery
  (NSR-6).
- **SA-9-7 — Pause respect.** Stimulus classes whose corpus lineage is
  pause-gated ("as pause permits" scheduling lineage) remain
  inadmissible while the relevant standing pauses are UNLIFTED (BX-9-6;
  A-7; thirteen pauses UNLIFTED).

## 3. Stimulus identity (SIF-9-1 .. SIF-9-6)

Every admissible stimulus SHALL carry exactly these identity fields:

- **SIF-9-1 — Class tag.** One of ST-9-1..ST-9-7 (closed class space).
- **SIF-9-2 — Origin reference.** A typed reference to the emitting
  certified source (schedule instance, projection surface, review
  record, lifecycle record, upstream output, attested external origin,
  replay operation) — never an inline value.
- **SIF-9-3 — Target scope.** The determination/assessment/outcome/
  lifecycle-state range the stimulus targets (the requested-scope seed
  of any resulting REVAL request, D-1 :9:2).
- **SIF-9-4 — Issuance ordering.** A monotonic issuance sequence within
  its emitting source plus an issuance timestamp; wall-clock time is a
  pinned identity field, never an evaluation input (TC-9-2).
- **SIF-9-5 — Provenance link.** The CR-5 lineage anchor binding the
  stimulus to its origin's lineage chain (A-5; NSR-4).
- **SIF-9-6 — Idempotency key.** A deterministic key derived from
  SIF-9-1..SIF-9-5 under which duplicate emissions of the same stimulus
  resolve to one handling (SCR-9-4).

## 4. Stimulus consumption rules (SCR-9-1 .. SCR-9-7)

- **SCR-9-1 — Certified-path handling.** Stimulus handling SHALL occur
  exclusively on the certified path (NSR-2); handling builds no
  persistence, admission or determination machinery.
- **SCR-9-2 — Closed handling outputs.** Handling an admissible
  stimulus SHALL produce exactly one of: (a) a REVAL request, (b) a
  lifecycle record (RI-4), (c) both, or (d) a typed failure record
  (RO-5 posture). No other effect exists; handling never effects an
  elevation, determination, construction or lifecycle authority
  transition (NSR-1; PO-1..PO-5; REQ-9-05).
- **SCR-9-3 — Fail-closed.** Any condition not covered by the closed
  handling outputs SHALL produce a typed failure and SHALL NOT default
  to silent drop, implicit consumption or any grant behaviour
  (REQ-9-10).
- **SCR-9-4 — Idempotent handling.** A stimulus whose SIF-9-6 key has
  already been handled at the same certified state SHALL produce a
  duplicate-handling record (RI-4 class), not a second REVAL request.
  Idempotency is a determinism guarantee (M7-3), not an optimisation.
- **SCR-9-5 — Monotonic consumption order.** Within an emitting source,
  stimuli SHALL be consumed in SIF-9-4 issuance order; consumption
  order is a pinned replay-context field.
- **SCR-9-6 — No cross-stimulus inference.** Stimulus handling SHALL
  NOT infer grants, priorities or authority consequences from stimulus
  patterns; pattern observation MAY produce records only (NSR-1).
- **SCR-9-7 — Use-time trust.** Where stimulus handling consumes trust
  at all, it is consumed at use time only and never persisted,
  propagated or converted into provenance (NSR-3; REQ-9-07).

## 5. Conformance check

ST-9-1..ST-9-7, SA-9-1..SA-9-7, SIF-9-1..SIF-9-6 and SCR-9-1..SCR-9-7
reduce to NSR-1..NSR-7 without exception: no class, admissibility rule,
identity field or consumption rule grants, builds machinery, persists
trust, rewrites lineage, leaves the canonical boundary vocabulary,
assumes distribution or opens a pause. Zero conflicts with the ratified
perimeter (AC-9-3-9 posture).

## 6. Finding

**F-9-3-D1-1.** Stimulus machinery is fully specified at normative
clause grade: a closed seven-class stimulus space (ST-9-1..7), complete
admissibility (SA-9-1..7) preserving the trigger/input boundary (RI-5)
and pause gates, complete typed identity (SIF-9-1..6) with deterministic
idempotency, and closed fail-closed consumption rules (SCR-9-1..7)
holding the zero-grant property (REQ-9-05/NSR-1) on every handling path.
AC-9-3-1 is served at candidate grade.

*End of D-1.*
