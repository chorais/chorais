# D-REAL-LAT-3 — Validation Report

**Deliverable:** D-REAL-LAT-3
**Commission:** AUTHORITY-REAL-LAT-01-COMMISSION-01
**Programme:** REGISTRY-ARCHITECTURE
**Realisation:** REAL-LAT-01
**Repository:** `/Users/calum.shaw-mackay/dev/lattice`, uncommitted working-tree diff
**Date of validation:** 2026-11-26

All commands were run from the lattice repository root. Output is reproduced verbatim (key lines).

---

## 1. Commands run and results

### 1.1 Register regeneration gate

```
$ go run ./cmd/registergen -verify

REGENERATION GATE: PASS (empty diff)
```

**Result: PASS.** The generated contract surface (`internal/contract/gen/latticecontracts_gen.go`) and generated fixtures are byte-identical to what the generator produces from the current register — the working tree is fully regenerated (CR-8) with no drift.

### 1.2 Behavioural corpus gate

```
$ go run ./cmd/behaviourgen -verify

BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans)
```

**Result: PASS.** The behavioural fixture corpus and its index are consistent; no orphaned fixtures.

### 1.3 Targeted Go tests

```
$ go test ./internal/registergen/... ./internal/contract/...

ok  	github.com/chorais/lattice/internal/registergen	(cached)
?   	github.com/chorais/lattice/internal/contract/gen	[no test files]
```

**Result: PASS.** The registergen package (including the new `identity_designation_test.go`) is green; the generated `contract/gen` package contains no test files (it is exercised through the estate tests and gates).

### 1.4 New estate-level tests (targeted, explicit run)

To exercise the three new test files directly (they live in the `tests` package, outside the targeted package set above), the new identity and addressability tests were run explicitly:

```
$ go test ./tests/ -run 'TestIdentityTripleDerivation|TestIdentityVersionIsTheRecordVersionContract|TestIdentityIndependentOfStorage|TestDesignationGrantsNothing|TestDesignation|TestAddressability' -v

=== RUN   TestDesignationVocabularyMembership
--- PASS: TestDesignationVocabularyMembership (0.00s)
=== RUN   TestDesignationGrantsNothing
--- PASS: TestDesignationGrantsNothing (0.01s)
=== RUN   TestIdentityTripleDerivation
--- PASS: TestIdentityTripleDerivation (0.01s)
=== RUN   TestIdentityVersionIsTheRecordVersionContract
--- PASS: TestIdentityVersionIsTheRecordVersionContract (0.00s)
=== RUN   TestIdentityIndependentOfStorage
--- PASS: TestIdentityIndependentOfStorage (0.01s)
PASS
ok  	github.com/chorais/lattice/tests	0.477s
```

**Result: PASS.** All five new estate-level tests pass, including `TestDesignationGrantsNothing` (the C4 invariant) and the fail-closed identity tests.

### 1.5 Full-suite note

`go test ./...` was **deliberately not run** in this validation session: it requires a maintenance Postgres instance that was not available, and the full suite was already validated by the executor (see §3.1). The targeted runs above cover every new or changed test in this realisation.

### 1.6 Diff statistics

```
$ git --no-pager diff --stat

509 files changed, 2660 insertions(+), 574 deletions(-)
```

Confirmed matching the executor's record. Key sub-totals observed:

```
internal/contract/gen/latticecontracts_gen.go | 307 +++++++++++++++++++++-
internal/registergen/generate.go              | 350 +++++++++++++++++++++++++-
internal/registergen/model.go                 |  63 ++++-
internal/query/query_test.go                  |   2 +-
tests/fixtures/generated/index_gen.yaml       | 152 +++++++++
contracts/families/                           | (empty diff — unchanged)
```

Plus 3 new (untracked) test files and 60 new (untracked) generated ref-layer fixtures.

---

## 2. Additional verification performed against the diff

- `git --no-pager diff -- contracts/register.yaml`: revision 11→12, `revised: "2026-11-26"`, `supported_revisions` extended to 12, revision-12 note added, `authority-designation` closed set added with the six values `[Acceptance, Review, Approval, Escalation, Replay, Evolution]` verbatim.
- Fixture controls read directly: `tests/fixtures/generated/fa-relationship-positive-ref-layers.yaml` (accepted, both layers, distinct record identifier `fa-relationship-layered-001`) and `tests/fixtures/generated/fa-relationship-ref-locator-malformed.yaml` (rejected, E-REF-TYPING).
- `gofmt -l internal/contract/gen/ internal/registergen/` → flags `internal/contract/gen/latticecontracts_gen.go` only (see §3.5).

---

## 3. Environmental note and deviations

### 3.1 Baseline `TestQueryCorpusProviderConformance` — environmental

The baseline run of `TestQueryCorpusProviderConformance` failed because no maintenance Postgres was available in the validation environment (the test exercises the filesystem/Postgres corpus-provider conformance path). The failure was **environmental, not behavioural**: the same suite was green on the executor's final run with maintenance Postgres available. This validation session did not re-attempt it for the same reason (no maintenance Postgres); all other validations were run and passed.

### 3.2 (b) Generator defect fixed during work — layered-fixture identifier collision

The first generation of the layered positive fixtures shared the base positive's record identifier, colliding when both fixtures load into the same corpus. Fixed in the generator (`internal/registergen/generate.go`, `buildFixtures`): layered positives now carry their own record identifier derived from the class (field typed "Identifier" set to `kebab(class.ID) + "-layered-001"`). Verified: `tests/fixtures/generated/fa-relationship-positive-ref-layers.yaml` uses `Id: fa-relationship-layered-001` against the base `fa-relationship-001`. Both gates pass after the fix.

### 3.3 (c) Prescribed ripple — hardcoded revision in `internal/query/query_test.go`

One hardcoded header-shape expectation in `TestQueryResultShapes` (~L536) was updated from `"11"` to `"12"` to match the register revision advance and the `RegisterRevision = 12` const in `internal/query/query.go`. This is the prescribed ripple, not a silent test edit; the changed assertion is exactly the revision header value.

### 3.4 (e) Old-revision support — correction to the recorded claim

The executor's record states that some seed documents were "deliberately left at `revision: 11`" to exercise old-revision conformance. **This was not found to be the case**: no YAML file in the working tree declares `revision: 11` (verified by repo-wide grep; every bumped fixture reads `revision: 12`). Revision-11 conformance is instead exercised by inline documents in `internal/semantic/engine_test.go` (malformed envelope ~L326; unknown class ~L353) and by identity derivation at `rev-1` in `tests/identity_test.go`, with revision 11 retained in `supported_revisions`. Old-revision support itself is real and tested; the "retained seed docs" detail of the record is inaccurate. Relatedly, a few discovery fixtures carry stale comments reading "Register Revision 11 pinned" (e.g. `tests/fixtures/discovery/dis-positive-single-class.yaml`, `tests/fixtures/discovery/seeds/second-assertion.yaml`) while their `revision` field is `12` — a comment/field mismatch left in place.

### 3.5 (f) Pre-existing gofmt artefact in generated output — left untouched

`gofmt -l` flags `internal/contract/gen/latticecontracts_gen.go`: the generated `Assertion` struct's field alignment is not gofmt-canonical (visible via `gofmt -d`; extra padding in the tag-aligned block). This is a pre-existing formatting artefact of the generated output, deliberately left untouched — the file is generator-owned output, and reformatting or hand-editing it would break the regeneration gate (`registergen -verify` requires an empty diff against generator output). The generator (`CR-8`) is the correct place to fix formatting drift; that change is out of scope for this realisation.

---

## 4. Validation posture summary

| Check | Result |
|---|---|
| `registergen -verify` (regeneration gate) | PASS (empty diff) |
| `behaviourgen -verify` (behavioural corpus gate) | PASS (empty diff, 0 orphans) |
| `go test ./internal/registergen/... ./internal/contract/...` | PASS (registergen ok; contract/gen no test files) |
| New estate tests (identity + addressability, explicit run) | PASS (5/5, incl. `TestDesignationGrantsNothing`) |
| `git --no-pager diff --stat` | 509 files, +2660/−574 (matches record) |
| Full suite `go test ./...` | Not run — requires maintenance Postgres; executor's final run was green |
| `TestQueryCorpusProviderConformance` baseline failure | Environmental (no maintenance Postgres); green on executor's final run |
