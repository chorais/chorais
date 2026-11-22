# ECOS-F:4:1 — D-4 Fixture & Test Evidence Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Evidence that the realised FA cohort is exercised by executable test artefacts: fixture populations, unit tests, provider conformance tests, certification tests and restart tests — with repository locations for every claim.

## 2. Fixture Population (81 fixtures, 8 accepted / 73 rejected)

Directory: `tests/fixtures/generated/`. Expectation index: `tests/fixtures/generated/index_gen.yaml` (81 entries, complete, no orphans — certification-verified).

Per-class population and negative rule coverage:

| Class | Fixtures | Negative rules exercised |
|-------|----------|--------------------------|
| FA-ASSERTION | 11 (1 pos, 10 neg) | UNKNOWN-FIELD, MISSING-REQUIRED, CARDINALITY, REF-TYPING (untyped/wrong-type/embedding), ENUM-MEMBERSHIP, MALFORMED-VALUE, YAML-PROFILE, VERSION |
| FA-RELATIONSHIP | 12 (1 pos, 11 neg) | above + `min-count` (E-CARDINALITY on two-or-more Participants) |
| FA-RELATIONSHIP-AGGREGATE | 11 (1 pos, 10 neg) | above + `ref-null` (E-REF-TYPING null member) |
| FA-COLLECTION | 8 (1 pos, 7 neg) | UNKNOWN-FIELD, MISSING-REQUIRED, CARDINALITY, ENUM-MEMBERSHIP, MALFORMED-VALUE, YAML-PROFILE, VERSION |
| FA-PERSPECTIVE | 8 (1 pos, 7 neg) | as FA-COLLECTION |
| FA-LENS | 8 (1 pos, 7 neg) | as FA-COLLECTION |
| FA-ENGRAM | 12 (1 pos, 11 neg) | as FA-COLLECTION + REF-TYPING (untyped/wrong-type/embedding/null) |
| FA-UNDERSTANDING-EVENT | 11 (1 pos, 10 neg) | as FA-COLLECTION + REF-TYPING (untyped/wrong-type/embedding) |

All fixture verdicts were executed by the certification battery: `81/81 expected=accepted/rejected validator=... provider=... PASS` (D-6).

## 3. Test Surfaces Modified or Added (repository locations)

All previously frozen FA-ASSERTION-era constants were made register-truthful so that cohort realisation does not silently break test intent:

| Test file | Change | Purpose |
|-----------|--------|---------|
| `internal/registergen/generate_test.go` | Multi-class capability count derived from live derivation counts (43); revision-envelope mutations derived from live `reg.Revision` | Proves generator is not FA-ASSERTION-only and envelope tracks the register |
| `tests/revision_envelope_test.go` | Acceptance loop over live `supported_revisions: [1..7]`; rejection of `{0, 8, 99}`; added `loadRegisterHeader` YAML reader | Envelope evidence generated from register truth |
| `internal/certify/certify_test.go` | Index-entry count vs live index (`countIndexEntries`) | Certification test no longer assumes single-class index |
| `internal/store/sqlite/sqlite_test.go` | Accepted/rejected counts from `loadIndex` | Provider conformance against full corpus |
| `internal/store/postgres/postgres_test.go` | Accepted/rejected counts from `loadIndex` | Provider conformance against full corpus |
| `internal/harness/harness_test.go` | Positive count from `countIndexExpectations` | Harness exercises all positives |
| `internal/restart/restart_test.go` | Positive/negative counts from `loadGeneratedIndex`; all positives checked | Restart validation exercises every class |

## 4. Test Execution Evidence (fresh, 2026-11-19)

```
go build ./...  → BUILD-PASS
go vet ./...    → VET-PASS
go test ./...   → all packages ok:
  internal/assertion, internal/certify, internal/harness, internal/identity,
  internal/registergen, internal/restart, internal/store/fs,
  internal/store/postgres, internal/store/sqlite, tests
```

Certification battery (D-6) additionally executed every fixture through validator and both providers with expected-rule assertions on all 73 negatives.

## 5. Dark / Regression Coverage

- **Dark-path probes** (ET-1 fail-closed / ET-2 explicit degradation) across absent, invalid, duplicate and corrupt probes: certified PASS (`ERROR TAXONOMY: PASS`).
- **Regression proof**: FA-ASSERTION struct block and registry entry byte-identical to the Revision 6 baseline snapshot (`/tmp/ecos-f-4-1-baseline`); legacy fixtures differ only on the `revision:` line; `negative-version-violation.yaml` unchanged (revision 99 by design). 16/16 legacy artefact surfaces otherwise unchanged.
- **Restart negative retries**: all 73 negatives retried post-restart under both filesystem and sqlite providers with expected rules (`pass: true`, `failed: 0` in both restart reports).

## 6. Test Inflation Statement

No planned, conceptual or future test is counted in this report. Every count above was executed this session with the outputs shown. Tests that exist only as certification-battery steps are identified as such and are not attributed to standalone test files.
