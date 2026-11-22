# D-V2 — Repository Truth Validation Report (ECOS-F:7:V-01)

**Date:** 2026-11-22 · **Scope:** VS-2 · **Posture:** disproof-seeking, non-sampled

## Bidirectional inspection

### Direction A — Claim → Code → Test → Fixture → Evidence

| Claim | Code (verified fresh) | Test | Fixture | Evidence (fresh) |
|---|---|---|---|---|
| B-11 assessment runtime | `internal/assessment/` (assess, assessment, outcome, request) + `KindAssess` | 22 test fns incl. `TestDeterminismAndZeroGrantPaths`, `TestTrustNoCacheTriPhase` | assessment corpus (14 fixtures + seeds) | battery green; live `assess` smoke idempotent ×2 |
| Determination runtime | `internal/determination/` (propose, determine) + `KindPropose`/`KindDetermine` | 38 test fns incl. `TestTrustNoCacheTriPhase` | determination corpus | battery green; SD-1 determination-verify 5/5 + 3/3 ×4 runs |
| Candidate/foundation runtime | `internal/evolution/` (execute, foundation, record) + `KindFoundation` | 38 test fns | foundation corpus | battery green; SD-1 foundation-verify FD 5/5 ×4 runs; compare AGREE |
| Assessment Never Grants / zero grant paths | 0 `Persist|WriteRecord` in assessment production (grep fresh: 0) | zero-delta population invariants; live idempotence probe | corpus negatives | battery + live probe (no collision on re-run) |
| Trust Never Cached | 32 cache/memo grep hits — **all `//` comments**, zero executable memoisation | tri-phase no-cache tests in both packages | corpus trust expectations | battery + smoke `trust: consumed: true` |
| Visibility Evaluated At Access | VIS-EVAL-AT-ACCESS gates in executors; live smoke `gated: true` | visibility-denied corpus fixtures green | `ass-denial-visibility-denied`, `fnd-denial-visibility-denied` | battery + live smoke fields |
| Schema ≠ Governance | layer-1 validator + ET-1 enforcement | ET-1 negative corpus coverage | 9-rule ET-1 negatives | battery green |
| Provider equivalence | single Store seam, three providers, shared comparators | provider-conformance corpus legs (sqlite+postgres per estate) | — | battery + 4-run compares all AGREE |
| Restart equivalence (SD-1) | `cmd/restartcheck` fresh-process phases | 28 restart test fns | per-phase reports | 4 × 11-phase chains, all PASS |
| Single implementation point | `cmd/lattice/main.go:83-118` — one executor per kind (read fresh); kinds `invocation.go:31-34` | usage/exit tests | — | direct read this session |

### Direction B — Evidence → Fixture → Test → Code → Claim

Traced backwards from fresh evidence artefacts produced this session:

- `/tmp/lattice-v01-compare-fnd.yaml` → `fnd-*.yaml` phase reports → `restartcheck` foundation-verify phase (`cmd/restartcheck`) → `internal/restart`/`internal/evolution` → claim: foundation restart equivalence.
- `/tmp/lattice-v01-smoke-fs.out` + first sqlite smoke → `foundation` dispatch (`cmd/lattice/main.go:117-123`) → `evolution.FoundationExecutor.Execute` (`internal/evolution/execute.go:106`) → claim: invocation reachability + round-trip persistence.
- `/tmp/lattice-v01-assess-{1,2}.out` (idempotent) → `assess` dispatch → `assessment.NewExecutor` → zero `Persist` in production → claim: Assessment Never Grants.
- Collision failure surface (`ET-1 persist: record already exists`) → ET-1 enforcement → claim: record-identity collision is fail-closed.

## Special-focus searches (all fresh)

- **Documentation-only implementation:** none — every claim traced to executable code and green tests; the 32 "cache/memo" grep hits are all comment-text doctrine assertions, not constructs.
- **Shadow implementation:** 3 hits (TODO/FIXME/unimplemented/panic search), all benign fail-closed `mapNode` invariants (`assessment/outcome.go:474`, `determination/outcome.go:739`, `evolution/outcome.go:380`), identical to the certification inspection and the CP-3 precedent (`query/outcome.go:246`). No shadow behaviour.
- **Untested behaviour:** every production file in the three :7 estates has test-file references (file↔test pairing sweep); test inventories 22/38/38 (+28 restart) match certification.
- **Evidence without implementation:** none — every `/tmp/lattice-v01-*` artefact traces to a phase or CLI command executed this session against real executors.

## Work-estate integrity

Validation modified nothing: `git status` shows exactly the pre-existing uncommitted :7 work estate (3 modified files from :7:1..:7:3; untracked :7 packages, fixtures, binaries, README). No new modifications.

## Verdict

**NO MATERIAL REPOSITORY TRUTH DIVERGENCE FOUND.** Repository truth claim REPRODUCED under independent challenge.
