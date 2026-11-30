# ECOS-F:9:5 — D-2: Scheduling and Trigger Realisation

> Work unit: ECOS-F:9:5 — Lifecycle Machinery and Integration
> Realisation. Commission: AUTHORITY-ECOS-F-9-5-COMMISSION-01
> (EFFECTUAL UPON ISSUE, received verbatim 2026-11-27, filed
> unmodified in this directory). Deliverable D-2. Executor: Fugue
> agent · 2026-11-27. REALISATION CANDIDATE grade — PROPOSED, not
> ratified, binding nothing until Authority review.

## 1. Scope of realisation

Implements the governing scheduling specification adopted by
AUTHORITY-ECOS-F-9-3-REVIEW-01 (AD-3):

- **SCH-9-1 .. SCH-9-5** — schedule model: declarative schedule
  conditions evaluated against the certified estate; schedule kinds
  from a closed set (`scheduling.go` `isScheduleKind`).
- **TRG-9-1 .. TRG-9-5** — trigger model: trigger bindings registered
  as records; a registered binding declares when a schedule condition
  may fire, never when work executes.
- **TC-9-1 .. TC-9-6** — timing constraints: **no wall-clock is ever
  consulted (TC-9-2)** — timing is expressed purely as declarative
  state conditions over the certified estate; a deadline miss is a
  **recorded result**, not a runtime event.
- **RIC-9-1 .. RIC-9-6** — re-evaluation invocation conditions: the
  schedule emits stimuli (ST-9-1) that enter the consumption pipeline
  (D-1); scheduling never directly triggers evaluation.

## 2. Realised surfaces (`internal/lifecycle/scheduling.go`)

| Surface | Behaviour |
|---|---|
| `RegisterTrigger(b TriggerBinding, sequence string)` | Admits a trigger-binding record (kind SCHEDULE-HISTORY-RECORD). CLI: `lifecycle-58df35080e2816aa3932fb71952b registered (SCHEDULE-HISTORY-RECORD)`. Declarative only — no timer, no goroutine, no daemon. |
| `EvaluateSchedule(cond ScheduleCondition, targetScope map[string]any, sequence string)` | Evaluates the condition against the certified estate (`evaluateScheduleCondition`). Fired conditions emit an **ST-9-1 stimulus record** into the consumption pipeline. CLI: `fired; history lifecycle-a5b78ceccc8327da1a1f5c5b495c; stimulus ST-9-1 emitted`. |
| Deadline miss | Recorded as a deterministic schedule-evaluation result — typed, appended, never a runtime exception or retry loop. |
| `ScheduleKindSuperseded` | Worked example (CLI): a superseded-condition schedule fired against the seeded estate. |

## 3. Governing invariants preserved

- **Declarative, deterministic, certified-state constrained** —
  `EvaluateSchedule` is a pure function of the condition and the
  admitted estate: equivalent inputs produce equivalent results
  (exercised by T-PROG-2 at the progression level).
- **Runtime scheduling does not become planning** — no schedule may
  compose strategies, select providers or plan execution; the only
  consequence of a fired schedule is a stimulus record.
- **No timing oracle** — nothing in the package reads a clock; all
  timing semantics are recorded state conditions (TC-9-2 honoured by
  construction: `grep` for `time.Now`/`time.Since` in
  `internal/lifecycle/` returns nothing).
- **No distributed scheduling** — single-process, single-estate;
  no network, no mesh, no federation surface (BX-9 set honoured).

## 4. Test anchors

- **T-GOLD-1** — schedule happy paths (trigger → schedule → consume).
- **T-DARK-2** Scheduling refusal corpus — invalid triggers, invalid
  schedules, invalid timing contexts all fail closed
  (`TestDarkTwoSchedulingRefusal`).
- **T-INT-3** Replay integration — scheduled behaviour remains
  replay-compatible (`TestIntThreeReplayIntegration`).

## 5. Findings

**F-9-5-D2-1 — Scheduling is record production, not execution
authority.** A fired schedule's sole output is an ST-9-1 stimulus
record; evaluation authority remains exclusively with the review
surface and governance. This keeps M7-8's "governed progression"
property: the machinery can cause records to exist, never causes
determinations to be made.

*End of D-2.*
