# ECOS-F:7:5
# D-8 CP4-C8 Repository Truth Inspection Report

## Status

Deliverable of ECOS-F:7:5 CP-4 Certification, commissioned under Part II
of the Combined ECOS-F:7:4 Acceptance Determination & ECOS-F:7:5 CP-4
Certification Commissioning Authority Act (fourth Fugue-Fast AF-2
activity). This report discharges the closing, non-sampled repository
truth inspection over the COMPLETE ECOS-F:7 tranche estate (MR-5),
following the CP-3/V-01 pattern (:6:5 D-6). Documentation never counts
as implementation. Submitted for the ECOS-F:7:5 Certification
Determination; no self-acceptance occurs.

## 1. Inspection Method

- **Non-sampled**: every certification assertion in D-1..D-7 traced to
  executable artefacts; every search run over complete populations
  (full production trees of the :7 packages, full fixture estates,
  full test-function inventories), not samples.
- **Fresh**: all inspections executed 2026-11-22; all cited test
  results come from this session's `-count=1` battery (MR-1/MR-2).
- **Read-only**: no production code, test or fixture was modified; the
  inspection altered nothing.

## 2. Claim → Code → Test → Fixture → Evidence Reconciliation

Per-claim reconciliation for the complete ECOS-F:7 estate:

| Claim | Code | Test | Fixture | Fresh evidence |
|---|---|---|---|---|
| B-11 assessment runtime (evolution/maturity/dissonance) | `internal/assessment/` (4 production files) + `KindAssess` registration | 22 test functions incl. `TestDeterminismAndZeroGrantPaths`, `TestTrustNoCacheTriPhase` | assessment corpus 14 fixtures + 7 seeds | battery fresh PASS; corpus provider legs green; smoke `fnd-cp4-cert-smoke-001` |
| Determination runtime (propose/determine) | `internal/determination/` + `KindPropose`/`KindDetermine` registrations | 38 test functions incl. `TestTrustNoCacheTriPhase` | determination corpus 15 fixtures + 5 seeds | battery fresh PASS; SD-1 determination-verify 5/5 + 3/3 ×3 providers |
| Candidate/foundation runtime (linkage, re-evaluation foundations) | `internal/evolution/` + `KindFoundation` registration | 38 test functions | foundation corpus 13 fixtures + 10 seeds | battery fresh PASS; SD-1 foundation-verify FD 5/5 ×3 providers; compare AGREE ×3 |
| Assessment Never Grants / zero grant paths | zero Persist/WriteRecord in assessment production (grep fresh: 0) | zero-delta population invariants; register sweep test | corpus negatives | D-4 fresh greps + battery |
| Trust Never Cached | TRUST-USE-DECISION per-call consumption | tri-phase no-cache tests (assessment + determination packages) | corpus trust/visibility expectations | battery fresh PASS; smoke `consumed: true, resolved: None` |
| Visibility Evaluated At Access | VIS-EVAL-AT-ACCESS gates in assessment/foundation executors | visibility-denied corpus fixtures green | `ass-denial-visibility-denied`, `fnd-denial-visibility-denied` | battery fresh PASS |
| Schema ≠ Governance | layer-1 validator + ET-1 enforcement | corpus negatives across all estates | 9-rule ET-1 negative coverage | battery fresh PASS |
| Provider equivalence | three certified providers, single Store seam, shared comparator | provider-conformance corpus legs (sqlite+postgres per estate) + store packages | — | battery fresh PASS; compare AGREE ×3 pairs |
| Restart equivalence (SD-1) | `cmd/restartcheck` fresh-process phases | 28 restart-package test functions | per-phase reports | D-6: 11-phase chains fresh ×3 providers, `pass: true / failed: 0` each |
| Register Revision 11 / layer-1 stability | `cmd/registergen`, `internal/contract/gen` | regeneration gate | register fixtures | `registergen -verify` PASS empty diff (fresh) |
| Corpus & traceability (42 fixtures) | `tests/fixtures/{assessment,determination,foundation}/` + 3 corpus runners | 10 corpus test functions | fixture estates + indexes | battery fresh PASS; `behaviourgen -verify` 0 orphans |

**Result: every CP-4 certification claim possesses repository evidence;
no claim rests on narrative alone.**

## 3. Documentation-Only Claim Search

Searched for assertions supported by documentation but not by
executable code/tests: **none identified**. Each :7:5 deliverable cites
commands run this session and artefacts verifiably present on disk
(`/tmp/lattice-cp4-cert-{fs,sqlite,pg}/` reports and compare manifest;
tranche-folder deliverables). The tranche's behaviour claims trace to
the accepted :7:1..:7:3 implementations, which remain in the uncommitted
work estate and were re-verified fresh this session (battery, chains,
smoke).

## 4. Shadow-Implementation Search

Full-population search over non-test Go in `internal/assessment`,
`internal/determination`, `internal/evolution`, `internal/invocation`
for `TODO|FIXME|not implemented|unimplemented|panic(` — **3 hits, all
benign** (fresh this session):

1. `internal/assessment/outcome.go:474` — panic on unsupported internal
   `mapNode` type: fail-closed internal invariant; unreachable via
   validated input.
2. `internal/determination/outcome.go:739` — same invariant pattern.
3. `internal/evolution/outcome.go:380` — same invariant pattern.

All three match the CP-3 precedent (`internal/query/outcome.go:246`,
:6:5 D-6 §4): fail-closed protection of the outcome materialiser,
consistent with the accepted fail-closed posture.

Single-implementation-point verification: each behavioural kind
(`assess`, `propose`, `determine`, `foundation`) is declared once in
`internal/invocation/invocation.go` (lines 31–34) and dispatched from
exactly one site in `cmd/lattice/main.go` (lines 83–118) to exactly one
executor constructor. **No shadow implementation exists.**

## 5. Observations Carried Forward (surfaced, not repaired)

| Observation | State at CP-4 |
|---|---|
| DI-4 armed, not activated across :7:1..:7:5 | four consecutive units on the certified Store seam; :7:0 test budget (W-2) unspent; activation expected on future store-touching work |
| R-1 PostgreSQL availability precondition | SATISFIED fresh (postgres chain ran; D-6); standing precondition carried |
| Foundation runner-level collision boundary | recorded at :7:4 (D-A); runner-level per fixture-format fallback clause; chain-level collision checks also PASS |
| Stale untracked repo binaries (`lattice`, `restartcheck`) | recorded at :7:4 (D-C); unused; all evidence from `go run ./cmd/...`; no commits made (Authority owns commits) |
| Outcome-class divergence on FD trigger events (outcome enum required non-empty) | recorded at :7:3 (D-A of :7:3 D-8); "Governance Review" carried as recorded process outcome; register text unchanged |

## 6. CP4-C8 Determination

**CP4-C8 — CERTIFIED — PASS.** Repository truth is established through
non-sampled inspection: implementation claims map to executable code,
executable tests, executable fixtures and executable results; no
documentation-only claim exists; no shadow implementation exists; all
observations are surfaced with explicit dispositions. The certification
determination itself remains the Authority's.

End of D-8.
