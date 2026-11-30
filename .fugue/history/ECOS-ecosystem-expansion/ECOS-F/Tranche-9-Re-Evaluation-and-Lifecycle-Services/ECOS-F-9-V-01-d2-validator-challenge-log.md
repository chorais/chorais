# ECOS-F:9:V-01 — D-2: Validator Challenge Log

> Work unit: ECOS-F:9:V-01 — Independent Validation. Commission:
> AUTHORITY-ECOS-F-9-V-01-COMMISSION-01, deliverable D-2. Executor:
> Fugue agent (validator role) · 2026-11-30. Disproof-favouring
> challenge entries per the :9:6 D-7 challenge list (items 1..7) and
> EV-9-V-3 readiness. Read-only: every exercise is reproducible from
> the certified repository state; no modification was performed.

Each entry: the challenge, the exercise performed, repository
references, reproduction steps, and the outcome (**held / broken**).

## C-1 — Determinism attack (challenge list item 1; VT-2/VT-4)

- **Challenge:** independently reproduce determinism; compare against
  recorded baselines rather than trusting self-reports.
- **Exercise:** `go clean -testcache`, then fresh runs of the full
  reeval and lifecycle suites (`-count=1`). Determinism corpus
  (T-GOLD-2 reeval; T-PROG-2 lifecycle) exercised fresh. CLI
  transcripts piped to `md5` twice per CLI, independently:
  `cmd/reeval` → `df9e06366be75841bdb4b43debd21864` (both runs);
  `cmd/lifecycle` → `a0f2372d9f9661a4163326eaf363f8f2` (both runs).
- **Repo refs:** `lattice/internal/reeval/` (engine determinism,
  INV-9-4 pinned ordered inputs); `lattice/internal/lifecycle/`
  (declarative scheduling, no wall-clock).
- **Reproduction:** `cd lattice && go clean -testcache && go test ./internal/reeval/ ./internal/lifecycle/ -count=1` and `go run ./cmd/reeval | md5` (twice).
- **Outcome: HELD.** Fresh, uncached suites pass; CLI digests
  byte-identical across independent runs; the lifecycle CLI digest
  matches the recorded :9:5 baseline exactly.

## C-2 — Grant-path hunt (item 2; VT-1)

- **Challenge:** enumerate every outcome constructor and routing-payload
  writer; find any path that could set a grant field truthy.
- **Exercise:** repository-wide search for `"grants"`, `"executes"`,
  `"executed"` in non-test code across `internal/` and `cmd/`. All
  hits: literal-false construction sites (`reeval/governance.go:37-39,
  51-86`; `lifecycle/governance.go:40-42`), one enforcement refusal
  (`lifecycle/evidence.go:162` — refuses truthy grant keys), and one
  CLI display print (`cmd/reeval/main.go:166`). **Zero mutation
  sites.** Every `= true` assignment in non-test code is a benign
  non-grant flag (replay report flags, computed progression audit
  values, review closed state, duplicate detection, fired conditions).
- **Repo refs:** `lattice/internal/reeval/governance.go`,
  `lattice/internal/lifecycle/governance.go`,
  `lattice/internal/lifecycle/evidence.go`.
- **Reproduction:** `cd lattice && grep -rn '"grants"\|"executes"\|"executed"' internal/ cmd/ | grep -v _test`.
- **Outcome: HELD.** VR-1 not realised. The lineage Assessment Never
  Grants → Re-Evaluation Never Grants → Governance Determines remains
  structurally intact.

## C-3 — Trust-separation scan (item 3; VT-5)

- **Challenge:** find any persistence, caching, propagation or
  scheduler-decision path for trust content.
- **Exercise:** full read of `reeval/replay.go`: trust re-evaluated at
  the use point in P-3; the verdict is discarded post-use — only the
  report flag `TrustReevaluatedAtReplayUsePoint` records that
  re-evaluation occurred; P-1..P-4 all fail closed typed (FM-1/2/4);
  nil-resolver fail-closed (VL-9). Review-path audit: an FF-10 refusal
  (`lifecycle/review.go:176-183`) appends nothing further — the review
  remains open with the pre-use lineage (instance, inputs-assembled) as
  its only records. Machinery/pause key scans (`admission.go:195-240`,
  `integration.go:36-50`) refuse trust and machinery vocabulary typed.
  Scheduler trust decisions: the scheduler emits stimuli and records
  fired conditions only; no trust surface exists on the scheduling path.
- **Repo refs:** `lattice/internal/reeval/replay.go`,
  `lattice/internal/lifecycle/review.go`, `scheduling.go`,
  `admission.go`, `integration.go`.
- **Reproduction:** read the cited files; run the T-DARK-3/T-DARK-4 corpora (`go test ./internal/lifecycle/ -run 'TestDarkThree|TestDarkFour' -count=1`).
- **Outcome: HELD.** VR-5 not realised. No trust state survives any
  evaluation point anywhere in the estate.

## C-4 — Admissibility fuzzing (item 4; VT-3)

- **Challenge:** reach stimulus-event (RI-5) admission directly or
  indirectly.
- **Exercise:** audit of the closed typed target estate
  (`reeval/inputs.go`): exactly five classes (Understanding artefacts,
  Assertions, Governance Records, Evolution Candidates,
  ECOS-LIFECYCLE carriage); **no stimulus-event class exists**;
  `classifyInput` can never return RI-5. Anything outside the five
  classes fails INV-9-2 typed before evaluation. Admission-stage audit
  (`reeval/admission.go`): closed outcome space (INV-9-12), replay
  carriage presence, must-not-travel trust vocabulary (INV-9-13,
  verbatim from the certified Understanding estate), absence guarantees
  (INV-9-14 machinery markers, documented CR-9 narrowing), PR-6
  integrity context. No relaxation path exists (admission-never-resolves,
  :9:4 CR-9-2 accepted).
- **Repo refs:** `lattice/internal/reeval/inputs.go`, `admission.go`.
- **Reproduction:** run the T-DARK-1 corpus (`go test ./internal/reeval/ -run TestDarkOne -count=1`); inspect the five-class set in `inputs.go`.
- **Outcome: HELD.** VR-3 not realised. RI-5 fail-closure is
  *structural*, not merely behavioural.

## C-5 — Boundary refusal exercises (item 5; VT-6)

- **Challenge:** cross any BX-9/SR surface; find prohibited crossings,
  wall-clock behaviour or a second evaluation surface.
- **Exercise:** prohibited-vocabulary sweep — pause-gated vocabulary
  scanned at stimulus consumption (SA-9-7, `stimulus.go:65-68,197`) and
  at scope conformance (BPC-9-3, `integration.go:45`); inline evaluation
  content refused (SA-9-4); automatic-inference vocabulary refused
  (SCR-9-6 — machinery never self-authorises). Determinism sweep —
  `grep -rn 'time.Now|time.Since|rand.'` over non-test code in both
  packages: **zero hits**. Evaluation-surface uniqueness — machinery
  declares requests and never invokes the engine (TRG-9-2,
  `stimulus.go` header); the review is the sole lifecycle evaluation
  surface (RVW-9-2, `review.go`); every review element is an appended
  record, never an authority effect (RST-9-A). Terminal-class audit —
  progression terminates only in Record Outcome, Re-Evaluation Outcome
  or Governance Act (`review.go` closure disposition; `progression.go`).
  T-DARK-5 (boundary violation corpus, both packages) passes fresh.
- **Repo refs:** `lattice/internal/lifecycle/` (stimulus, scheduling,
  review, progression); `lattice/internal/reeval/`.
- **Reproduction:** `cd lattice && go test ./internal/lifecycle/ -run TestDarkFive -count=1` and the grep above.
- **Outcome: HELD.** VR-6 not realised.

## C-6 — Contract compliance replay (item 6; VT-7)

- **Challenge:** generate or mutate Understanding content from F:9
  machinery.
- **Exercise:** generation-path hunt — `gen.Understanding` is never
  constructed anywhere in `internal/lifecycle/` (construction audit +
  package-header statement, `integration.go:8-15`, `identity.go:69`).
  Consumption is through pinned typed references validated over the
  closed target set (`BuildRequest`); discovery-expression forms are
  refused (`isDiscoveryExpression` at subject and origin);
  non-empty scope required; scope conformed against BPC-9-3 before any
  engine use. CR-5 AppendOnlyLineage preservation exercised by T-INT-4.
  T-GOLD-2 (Understanding golden corpus) passes fresh.
- **Repo refs:** `lattice/internal/lifecycle/integration.go`,
  `identity.go`, `review.go`.
- **Reproduction:** `cd lattice && go test ./internal/lifecycle/ -run 'TestGoldTwo|TestIntFour' -count=1`.
- **Outcome: HELD.** VR-7 not realised. Understanding is consumed, never
  generated or mutated.

## C-7 — Audit reconstruction (item 7; VT-4)

- **Challenge:** reconstruct a complete progression from lineage alone,
  independent of the implementation's own audit output.
- **Exercise:** full read of `lifecycle/progression.go`: the audit
  reconstructs the chain from DerivedFrom lineage only (no stored
  progression state); cycle detection is typed; canonical five stages
  (STIMULUS-RECORD → REVIEW-INSTANCE → REVIEW-TRANSITION:EVALUATED →
  ROUTING-RESULT → REVIEW-TRANSITION:CLOSED); completeness check over
  all five stages; **monotonicity is computed** (state-order mapping +
  issuance-sequence non-decreasing), not asserted. Independent
  reconstruction confirmed against the demonstrated :9:5 CLI chain
  (review instance `lifecycle-dc01caad2820affa930db6329eb0` → closed
  transition `lifecycle-c496f1467a6ed6584c11aeb08361`). T-PROG-1/T-PROG-2
  pass fresh.
- **Repo refs:** `lattice/internal/lifecycle/progression.go`,
  `review.go`; :9:5 D-8 recorded chain.
- **Reproduction:** `cd lattice && go run ./cmd/lifecycle | md5` (compare `a0f2372d9f9661a4163326eaf363f8f2`); `go test ./internal/lifecycle/ -run 'TestProgOne|TestProgTwo' -count=1`.
- **Outcome: HELD.** VR-4 not realised. One observation-level nuance
  recorded (O-2 in D-4): `Monotonic: true` is the default on a
  degenerate/empty reconstruction — mitigated because a leaf record is
  required and the completeness check requires all five stages, so an
  empty chain cannot constitute an accepted audit.

## Finding

**F-9-V-01-D2-1.** Seven challenges exercised, seven held, zero broken.
All outcomes carry repository references and reproduction steps per
EV-9-V-3. AC-V01-3 is served.

*End of D-2.*
