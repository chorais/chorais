# ECOS-F:4:3 — D-4 Fixture & Test Evidence Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Evidence that the realised FB + FABRIC cohort is exercised by executable test artefacts, with repository locations for every claim.

## 2. Fixture Population (corpus 235: 26 accepted / 209 rejected)

Directory: `tests/fixtures/generated/`. Expectation index: `tests/fixtures/generated/index_gen.yaml` (235 entries, complete, no orphans — certification-verified).

FB/FABRIC cohort: 78 fixtures (9 positives, 69 negatives). Negative rule coverage:

| Rule | Coverage |
|------|----------|
| E-UNKNOWN-FIELD, E-MISSING-REQUIRED, E-CARDINALITY, E-MALFORMED-VALUE, E-YAML-PROFILE, E-VERSION | all 9 cohort classes |
| E-ENUM-MEMBERSHIP | all 9 classes — each carries at least one scalar closed enum (FB-GOVERNANCE authority class; FB-TRUST-POSTURE trust level; FB-ALIGNMENT alignment level; FB-TRUST-EVENT event class; FB-BRIDGE-LATTICE-AGREEMENT ownership posture; FB-BRIDGE-PER-LEG leg status; FB-BRIDGE-GOVERNANCE lifecycle stage; FF-B advertisement state; FF-C membership state) |
| E-REF-TYPING — null member | the 3 classes with singular typed references (FB-TRUST-EVENT-RECORDS, FB-BRIDGE-PER-LEG-POSTURE-RECORDS, FABRIC-FF-C) |
| E-REF-TYPING — untyped / wrong-type / embedded | FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS (set-form Per-Leg Event Reference) |

FABRIC fixtures use qualified class identifiers on machine surfaces (`type: FABRIC-FF-B` / `type: FABRIC-FF-C`); no unqualified FABRIC identifier appears in any fixture.

FA and FC populations: 157 fixtures unchanged from ECOS-F:4:2 apart from the revision-line advance (8 → 9) where required. `negative-version-violation.yaml` unchanged (revision 99 by design).

## 3. Test Surfaces

**No test file was modified in this work unit.** The register-derived test constants established in ECOS-F:4:1 (live derivation counts, live revision envelope, live index counts, live provider accepted/rejected counts, live restart counts) adapted automatically to the 26-class population. The FF-A exclusion test in `internal/registergen/generate_test.go` (established in ECOS-F:4:0) was exercised unchanged against the realised FABRIC population.

Test files exercised (unchanged, repository locations):

| Test file | Role |
|-----------|------|
| `tests/revision_envelope_test.go` | Acceptance loop over live `supported_revisions: [1..9]`; rejection of `{0, 10, 99}` |
| `internal/registergen/generate_test.go` | Multi-class capability vs live derivation counts; FABRIC-FF-A no-generation guard |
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

Certification battery (D-6) additionally executed all 235 fixtures through validator and both providers with expected-rule assertions on all 209 negatives.

## 5. Dark / Regression Coverage

- ET-1 / ET-2 dark-path probes across absent, invalid, duplicate, corrupt: certified PASS (`ERROR TAXONOMY: PASS`).
- Restart negative retries: all 209 negatives retried post-restart under both providers with expected rules (`pass: true`, `failed: 0`).
- Regression proof: all pre-existing struct blocks (17 FA/FC) byte-identical to the Revision 8 baseline (`/tmp/ecos-f-4-3-baseline`); registry entries differ only by added `IdentityField` lines (OBS-4:3-A, disclosed); legacy fixtures and docs differ only on revision lines; `negative-version-violation.yaml` unchanged.

## 6. Test Inflation Statement

No planned, conceptual or future test is counted. Every result cited was executed this session with outputs shown in D-6/D-5.
