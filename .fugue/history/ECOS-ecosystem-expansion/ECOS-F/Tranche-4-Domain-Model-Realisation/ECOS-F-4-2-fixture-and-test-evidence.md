# ECOS-F:4:2 — D-4 Fixture & Test Evidence Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Evidence that the realised FC cohort is exercised by executable test artefacts, with repository locations for every claim.

## 2. Fixture Population (corpus 157: 17 accepted / 140 rejected)

Directory: `tests/fixtures/generated/`. Expectation index: `tests/fixtures/generated/index_gen.yaml` (157 entries, complete, no orphans — certification-verified).

FC cohort: 76 fixtures (9 positives, 67 negatives). Negative rule coverage:

| Rule | Coverage |
|------|----------|
| E-UNKNOWN-FIELD, E-MISSING-REQUIRED, E-CARDINALITY, E-MALFORMED-VALUE, E-YAML-PROFILE, E-VERSION | all 9 FC classes |
| E-ENUM-MEMBERSHIP | the 5 classes with closed enum fields (Lifecycle State, Snapshot Layer, Verification Gate, Recovery Outcome, Retention Enforcement) |
| E-REF-TYPING — null member | the 5 classes with singular typed references (Lifecycle State, Dark Tier, Snapshot Layer, Rehydration, Drift Observation) |
| E-REF-TYPING — untyped / wrong-type / embedded | FC-SNAPSHOT-MANIFEST (set-form Archive References) |

FA population: 81 fixtures unchanged from ECOS-F:4:1 apart from the revision-line advance (7 → 8). `negative-version-violation.yaml` unchanged (revision 99 by design).

## 3. Test Surfaces

**No test file was modified in this work unit.** The register-derived test constants established in ECOS-F:4:1 (live derivation counts, live revision envelope, live index counts, live provider accepted/rejected counts, live restart counts) adapted automatically to the 17-class population. This is itself evidence of the 4:1 truthing investment: the test suite derives its expectations from the register rather than from frozen numbers.

Test files exercised (unchanged, repository locations):

| Test file | Role |
|-----------|------|
| `tests/revision_envelope_test.go` | Acceptance loop over live `supported_revisions: [1..8]`; rejection of `{0, 9, 99}` |
| `internal/registergen/generate_test.go` | Multi-class capability vs live derivation counts |
| `internal/certify/certify_test.go` | Index entries vs live index |
| `internal/store/sqlite/sqlite_test.go`, `internal/store/postgres/postgres_test.go` | Provider conformance vs `loadIndex` |
| `internal/harness/harness_test.go` | All positives exercised vs `countIndexExpectations` |
| `internal/restart/restart_test.go` | All positives checked vs `loadGeneratedIndex` |

## 4. Test Execution Evidence (fresh, 2026-11-19)

```
go build ./...  → BUILD-PASS
go vet ./...    → VET-PASS
go test ./...   → all packages ok:
  internal/assertion, internal/certify, internal/harness, internal/identity,
  internal/registergen, internal/restart, internal/store/fs,
  internal/store/postgres, internal/store/sqlite, tests
```

Certification battery (D-6) additionally executed all 157 fixtures through validator and both providers with expected-rule assertions on all 140 negatives.

## 5. Dark / Regression Coverage

- ET-1 / ET-2 dark-path probes across absent, invalid, duplicate, corrupt: certified PASS (`ERROR TAXONOMY: PASS`).
- Restart negative retries: all 140 negatives retried post-restart under both providers with expected rules (`pass: true`, `failed: 0`).
- Regression proof: all 8 FA struct blocks and registry entries byte-identical to the Revision 7 baseline (`/tmp/ecos-f-4-2-baseline`); legacy fixtures and docs differ only on revision lines; `negative-version-violation.yaml` unchanged.

## 6. Test Inflation Statement

No planned, conceptual or future test is counted. Every result cited was executed this session with outputs shown in D-6/D-5.
