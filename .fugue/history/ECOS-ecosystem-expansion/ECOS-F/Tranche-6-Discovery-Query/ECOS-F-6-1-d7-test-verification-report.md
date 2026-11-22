# ECOS-F:6:1 D-7 — Test & Verification Report

Implementation deliverable, produced under the ECOS-F:6:1 commission
(Required Testing T-1..T-19). Every test cited below was executed
fresh this session; no previous result was reused without
re-verification. Submitted for the ECOS-F:6:1 Disposition Review; no
self-acceptance occurs.

---

# 1. Test Battery Map (T-1..T-19)

| Test | Commission item | Location | Result |
|---|---|---|---|
| T-1 | Enumeration contract tests | `internal/store/enumeration_test.go` | PASS |
| T-2 | Ordering tests | `internal/store/enumeration_test.go` (comparator boundaries, determinism) | PASS |
| T-3 | Negative enumeration tests | `internal/store/enumeration_test.go` (class negatives → ET-1; undeclared capability → ET-2, never success-shaped) | PASS |
| T-4 | Boundary-condition tests | `internal/store/enumeration_test.go` + `internal/store/fs/enumeration_test.go` (empty class set, absent probe, canonical-band boundaries) | PASS |
| T-5 | Filesystem direct tests | `internal/store/fs/enumeration_test.go` — DI4-B direct surface incl. dark foreign-content ET-1, restart stability, determinism | PASS |
| T-6 | SQLite direct tests | `internal/store/sqlite/enumeration_test.go` | PASS |
| T-7 | PostgreSQL direct tests | `internal/store/postgres/enumeration_test.go` — executed, **no skip** (R-1 satisfied) | PASS |
| T-8 | Store-contract direct tests | `internal/store/enumeration_test.go` (interface-level contract semantics: per-class listing, empty set, presence-listing posture) | PASS |
| T-9 | Provider equivalence tests | `internal/harness/enumeration_test.go` — three-way over the full generated corpus | PASS |
| T-10 | Cross-provider determinism tests | `internal/harness/enumeration_test.go` — digest equality across providers and runs | PASS |
| T-11 | Canonical ordering tests | `internal/harness/enumeration_test.go` + `internal/store/enumeration_test.go` | PASS |
| T-12 | Filesystem restart verification | `internal/restart/enumeration_restart_test.go` + fresh-process CLI chain | PASS |
| T-13 | SQLite restart verification | `internal/restart/enumeration_restart_test.go` + fresh-process CLI chain | PASS |
| T-14 | PostgreSQL restart verification | `internal/restart/enumeration_restart_test.go` + fresh-process CLI chain — **no skip** | PASS |
| T-15 | Three-way restart equivalence | `internal/restart/enumeration_restart_test.go` + `restartcheck enumerate-compare` | PASS |
| T-16 | CP-1 regression verification | `go run ./cmd/certify` — CERTIFICATION: **PASS** | PASS |
| T-17 | CP-2 regression verification | full `go test ./...` (behaviour corpus suites) + `behaviourgen -verify` | PASS |
| T-18 | Behaviour corpus verification | `go run ./cmd/behaviourgen -verify` — BEHAVIOURAL CORPUS GATE: PASS (empty diff, **0 orphans**) | PASS |
| T-19 | Register verification | `go run ./cmd/registergen -verify` — REGENERATION GATE: PASS (**empty diff** — Register Revision 11 unchanged) | PASS |

DI-4 (active — `internal/store` touched): DI4-A direct store tests,
DI4-B provider-specific tests, DI4-C negative-path tests, DI4-D
restart tests, DI4-E provider-equivalence tests — all satisfied above
as direct test surfaces, not indirect coverage.

# 2. Fresh Verification Battery Outputs (this session)

```
go build ./...      → OK
go vet ./...        → OK
go test ./... -count=1
                    → all packages ok — 1059 test executions
                      (including subtests), 0 failures
go run ./cmd/registergen -verify
                    → REGENERATION GATE: PASS (empty diff)   EXIT=0
go run ./cmd/behaviourgen -verify
                    → BEHAVIOURAL CORPUS GATE: PASS
                      (empty diff, 0 orphans)                EXIT=0
go run ./cmd/certify
                    → full CP-1 battery over the generated corpus,
                      validator/provider agreement per fixture
                      (401 fixtures; 42 accepted / 359 rejected)
                      → CERTIFICATION: PASS
```

Fresh-process restart evidence (separate OS processes, D-6 §3):
persist → enumerate-verify per provider (filesystem, sqlite,
postgres — no skips), plus the postgres record-surface verify leg,
plus three-way `enumerate-compare` — **ENUMERATION RESTART
EQUIVALENCE: PASS**.

# 3. Certification Floor and Target

- **CP-1 floor: held** — the CP-1 battery re-executed fresh and
  passed after the store/provider/invocation changes (T-16).
- **CP-2 behavioural floor: held** — the full behaviour corpus
  suites and the behavioural corpus gate re-executed fresh and
  passed (T-17/T-18).
- **CP-3 target: prepared** — the enumeration machinery this unit
  added is the measurement surface CP3-C5/CP3-C6 will certify
  against (D-4 §5, D-5 §3). CP-3 itself is NOT executed by this
  unit.

# 4. Coverage Notes

- The generated corpus's runtime fixtures are class-complete for the
  enumeration surface (42 classes exercised through all three
  providers); kind-complete fixture expansion remains the recorded
  future corpus-strengthening opportunity (OBS-V01-B carriage,
  D-8 §3).
- PostgreSQL evidence this session was executed against a reachable
  local server (R-1 satisfied); the skip-record pattern exists in the
  test files but recorded no skips this session.
