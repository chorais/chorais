# ECOS-F:9:5 — D-1: Stimulus Realisation

> Work unit: ECOS-F:9:5 — Lifecycle Machinery and Integration
> Realisation. Commission: AUTHORITY-ECOS-F-9-5-COMMISSION-01
> (EFFECTUAL UPON ISSUE, received verbatim 2026-11-27, filed unmodified
> in this directory). Deliverable D-1. Executor: Fugue agent ·
> 2026-11-27. REALISATION CANDIDATE grade — PROPOSED, not ratified,
> binding nothing until Authority review.

## 1. Scope of realisation

Implements the governing stimulus specification adopted by
AUTHORITY-ECOS-F-9-3-REVIEW-01 (AD-2):

- **ST-9-1 .. ST-9-7** — stimulus classes (record kinds
  STIMULUS-RECORD, OBSERVATION-STIMULUS and typed-failure stimulus
  records; `kinds.go` `isRecordKind`, `isStimulusClass`).
- **SA-9-1 .. SA-9-7** — stimulus admissibility scans:
  identity (SA-9-1/2), trust-content scan (SA-9-3), content
  vocabulary scan (SA-9-4), machinery-marker scan on carriage,
  inference scan (SCR-9-6), pause-marker scan (SA-9-7 — pause
  vocabulary passes carriage but never opens a pause; refusal routes
  RO-5-style, never a pause evaluation or lift).
- **SIF-9-1 .. SIF-9-6** — stimulus identity format: deterministic
  identity via `machineryIdentity` (`construct.go`), ULID-class
  record ids `lifecycle-*`, sequence binding.
- **SCR-9-1 .. SCR-9-7** — stimulus consumption rules:
  identity → admissibility scans → idempotency (SCR-9-4) → input
  admissibility (RIC-9-3) → request-and-record outcome.

## 2. Consumption pipeline (realised)

`internal/lifecycle/stimulus.go` — `func (p *Path) Consume(s Stimulus,
inputs []reeval.Reference) (ConsumeResult, error)`:

1. **Identity validation** — stimulus identity and class checked
   against the closed class set (`isStimulusClass`).
2. **Admissibility scans** — trust (SA-9-3), content (SA-9-4),
   inference (SCR-9-6) and pause (SA-9-7) marker scans over the
   stimulus payload and carriage surfaces (`scanKeys`/
   `scanAllCarriage`, shared admission machinery in `admission.go`).
3. **Idempotency (SCR-9-4)** — `stimulusIdempotencyKey` derives a
   deterministic key; re-presentation resolves through duplicate
   handling (a duplicate-handling record, not a second consumption).
4. **Input admissibility (RIC-9-3)** — attached re-evaluation inputs
   are validated as closed-typed reeval references.
5. **Request-and-record** — the machinery **declares** a
   re-evaluation request (STIMULUS-RECORD with pinned inputs and
   request payload) and **never invokes the engine itself**
   (TRG-9-2/RVW-9-2). Invocation authority rests solely with the
   review surface (D-3).

Typed failures (SA refusal, SCR violation, RIC failure) emit
**typed-failure stimulus records** with the offending scope
**never persisted** — the record carries only a sanitised scope
(`{handling, stimulus-class}`). Example from the CLI transcript:
`DEF-SA-9-3-TRUST typed-failure record
lifecycle-0c7205c0505bc6dfd2d8251777bc; offending scope never
persisted` (a stimulus carrying `{"trust verdict":"grant"}`).

## 3. Fail-closed posture

Every refusal path is a recorded, typed, deterministic failure —
never silence, never implicit grant, never an authority effect. The
outcome space consumed is the accepted closed reeval outcome space
(RO-1..RO-5); the machinery itself emits no outcomes at all, only
records.

## 4. Test anchors

- **T-GOLD-1** Lifecycle golden corpus — valid stimulus consumption
  happy paths (`TestGoldOneLifecycleCorpus`).
- **T-DARK-1** Stimulus refusal corpus — all invalid stimulus
  classes fail closed (`TestDarkOneStimulusRefusal`).
- **T-INT-1** Engine integration — consumption operates through the
  accepted `ecos/reeval` engine contracts (`TestIntOneEngineIntegration`).
- **T-INT-2** Understanding integration (`TestIntTwoUnderstandingIntegration`).
- Duplicate handling — `TestAdmissionDuplicateRefusal` (re-presentation
  → duplicate record, CLI `lifecycle-67f302978d503cede6561c60fbfa`).

## 5. Findings

**F-9-5-D1-1 — Machinery declares, never invokes.** The stimulus
surface produces request-declaring records only. No code path from
`Consume` reaches the engine; the review surface is the sole
evaluation entry point. This structurally preserves the ratified
lineage: stimulus → record → review → routing → governance, with
Re-evaluation Never Grants (SR-1/REQ-9-05) intact — the machinery
cannot grant because it cannot evaluate.

*End of D-1.*
