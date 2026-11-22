# ECOS-F:6:V-01 D-7 — Traceability & Repository Truth Report

Work unit ECOS-F:6:V-01. Deliverable D-7: adversarial challenge to
traceability (VV-8) and repository truth (VV-9) (AC-7, AC-8). The
review searched for unbacked claims, orphaned obligations, missing
outcomes, documentation-as-implementation, shadow implementations,
stub certifications and dead behaviour. Status: Submitted for Authority
Acceptance Determination (no self-acceptance).

## 1. Traceability existence census (executed this review)

| Estate element | Census result |
|---|---|
| Query corpus test functions | 22 `func TestQuery…` present in `internal/query` |
| Discovery corpus test functions | 14 `func TestDiscovery…` present in `internal/discovery` |
| Generated fixtures on disk | 432 files under `tests/fixtures/generated/` |
| Behaviour corpus gate | `go run ./cmd/behaviourgen -verify` PASS — empty diff, **0 orphans** |
| Register gate | `go run ./cmd/registergen -verify` PASS — empty diff (Register Revision 11 unchanged) |
| IA-04 clause allocation | §1–§18 fully allocated (6:0 D-3 / 6:4 D-3 estates); §11/§12 evidenced no-op dispositions; §16 fail-closed — re-verified live this review via the E-REGISTRY-SURFACE probe |
| Fresh battery | `go test ./... -count=1` = 18 packages, 1293/1293 PASS, 0 failures |

No orphaned fixture, no unallocated clause, no test cited in the 6:5
certification package that is absent from the repository.

## 2. Shadow-implementation search

`grep` across the four runtime packages (production code):

- `TODO` / `FIXME` / `not implemented` / `unimplemented` / `stub` —
  **1 match**: `internal/store/fs/fs.go` L75, a capability-declaration
  comment ("operations only. Everything not implemented is declared
  false") — the fail-closed capability posture itself, not a hidden
  implementation.
- Two shadow-search hits reported at 6:5 remain benign internal
  assertions; re-verified benign this review.
- No second implementation of query or discovery semantics exists
  outside `internal/query` / `internal/discovery` (import census
  confirms consumers route through the invocation substrate).

## 3. Vacuous-test re-review (OBS-6:4-A)

`TestQueryNonMutation` (`internal/query/query_test.go` L746) was
re-read in full this review. It seeds a multi-class store, executes
three query shapes, and asserts **population invariance across all 42
register classes** before/after query execution — a substantive
mutation-absence check, not a vacuous assertion. The 6:4
characterisation (legacy invariant superseded by stronger certification
coverage) stands as recorded; this review records that the invariant is
in fact substantive, strengthening rather than weakening repository
truth.

## 4. Documentation-as-implementation hunt

Every claim in the D-1..D-6 reports of this review cites either (a) a
file-and-line repository artefact, (b) an executed command with its
exit code, or (c) a probe artefact persisted under the review workspace
(`/tmp/ecos-f-6-v01/probes/out/`). No certification claim in this
review relies on narrative alone. The documentation-only-claims count
for the tranche estate remains **zero** (6:5 CP3-C8 posture
re-confirmed by non-sampled re-inspection of the runtime packages).

## 5. Determination

Repository truth survives adversarial challenge. Determinations VD-6
(Repository Truth Preserved) components and the traceability inputs to
VD-7 are carried in D-8.
