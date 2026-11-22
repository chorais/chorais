# ECOS-F:5:V-01 — Execution Record

## Activity

ECOS-F:5:V-01 Independent Validation Review (independent-validation
activity of ECOS-F:5 Behaviour & Invariants; authority mode Adversarial
Review; implements code: No; remediates findings: No).

## Commission

Recorded verbatim at
`ECOS-F-5-V-01-commission-authority-act.md` (recorded 2026-11-20).
Commission date 2026-11-20; execution same day.

## Execution Method

Adversarial validation per the commission (VV-1..VV-6), executed
against repository truth with independence from the ECOS-F:5:5 evidence
path wherever a different instrument existed:

- VV-1: full fresh battery (build/vet/test `-count=1`, 13 packages ok);
  the invariant population re-classified through `cmd/semantic-matrix`
  — independently reproducing 259 invariants / 43 classes / Register
  revision 11; CP-1, register and corpus gates re-executed fresh.
- VV-2: behaviour reality challenged via the runtime dispatch table
  (23 action kinds / 6 chartered classes) cross-checked against corpus
  runtime fixtures (7 kinds, class-complete) and unit tests (all 23
  kinds + the TRANSMUTE unsupported-action probe). No dead behaviour.
- VV-3: governance boundaries attacked from the violation direction:
  grant-path search (all occurrences are explicit prohibitions),
  write-path search (zero persistence usage in behaviour/semantic),
  layer-1 file-time census (0 touched), register drift (none).
- VV-4: provider conformance ×3 re-executed fresh (401/42/359/0 each);
  equivalence PASS; full SD-1 persist/verify/compare cycle re-executed
  on NEW storage roots (`/tmp/lv01-*`) — three-way RESTART
  EQUIVALENCE: PASS.
- VV-5: shadow-implementation sweep (zero markers);
  documentation-vs-implementation audit (no claim rests on narrative);
  kind-coverage distribution census.
- VV-6: closure blockers (none), risks (R-1..R-3, carried), new
  observations (OBS-V01-A/B/C).

Findings surfaced, never remediated: zero code changes across the whole
activity.

## New Findings

- OBS-V01-A — production invocation surface for behaviours B-2..X-12
  not yet wired (tests + corpus runtime gate execute them; `cmd/lattice`
  is the declared placeholder; B-1 has `cmd/semantic-matrix`).
- OBS-V01-B — corpus runtime fixtures class-complete but kind-partial
  (7 of 23 kinds); full kind coverage in unit tests.
- OBS-V01-C — restartcheck sqlite storage-root precondition reproduced
  (carried from 5:5 OBS-5:5-B).

## Deliverables

- `ECOS-F-5-V-01-d1-m3-validation-report.md`
- `ECOS-F-5-V-01-d2-behaviour-reality-report.md`
- `ECOS-F-5-V-01-d3-governance-boundary-report.md`
- `ECOS-F-5-V-01-d4-provider-restart-validation-report.md`
- `ECOS-F-5-V-01-d5-repository-truth-validation-report.md`
- `ECOS-F-5-V-01-d6-closure-risk-assessment.md`
- `ECOS-F-5-V-01-d7-validation-determination.md`
- `ECOS-F-5-V-01-d8-validation-recommendations.md`

## Governance Posture

- No implementation, no remediation, no self-acceptance.
- Register Revision 11 unchanged; layer-1 unchanged; governance
  authority external to evaluation; thirteen standing pauses unlifted.
- Determination submitted: CP-2 and M-3 remain defensible; ECOS-F:5 is
  sound for ECOS-F:5 Closure Determination. No closure performed.
