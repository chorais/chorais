# ECOS-F:4:4 — D-4 Fixture & Test Evidence Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Evidence that the realised FD + FE cohort is exercised by executable test artefacts, with repository locations for every claim.

## 2. Fixture Population (corpus 333: 35 accepted / 298 rejected)

Directory: `tests/fixtures/generated/`. Expectation index: `tests/fixtures/generated/index_gen.yaml` (333 entries, complete, no orphans — certification-verified).

FD/FE cohort: 98 fixtures (9 positives, 89 negatives). Negative rule coverage:

| Rule | Coverage |
|------|----------|
| E-UNKNOWN-FIELD, E-MISSING-REQUIRED, E-CARDINALITY, E-MALFORMED-VALUE, E-YAML-PROFILE, E-VERSION | all 9 cohort classes |
| E-ENUM-MEMBERSHIP | the 8 classes with scalar closed enum fields (FD-RESULT Materialisation Policy; FD-CONTEXT context structure; FD-RANKING composition mode; FD-EXCHANGE exchange family; FD-RE-EVAL family distinction; FE-ANALYTICS materialisation outcome; FE-AGGREGATE aggregate product; FE-HEALTH record classification). FD-DISTRIBUTED carries no scalar closed enum field (its enum-bearing surfaces are Sequence-of-ClosedEnumValue, which do not anchor enum negatives per OBS-4:3-B) and therefore has no enum-violation negative |
| E-REF-TYPING — null member | **none** — every cohort singular reference is register-optional (zero-or-more cardinality), so the null-reference violation is unreachable by register authority (OBS-4:4-B) |
| E-REF-TYPING — untyped / wrong-type / embedded | all 8 classes with set-form typed references (the full triple per class) |

All 98 new fixtures carry `revision: 10`. No fixture was hand-authored or hand-corrected; all are generator output.

FA/FB/FC/FABRIC populations: 235 fixtures unchanged from ECOS-F:4:3 apart from the revision-line advance (9 → 10) where the register revision envelope requires it. The 26 `version-violation` negatives (25 class-level + 1 legacy) are byte-unchanged — they carry an invalid revision payload by design and correctly remain outside the envelope bump.

## 3. Test Surfaces

**No test file was modified in this work unit.** The register-derived test constants established in ECOS-F:4:1 (live derivation counts, live revision envelope, live index counts, live provider accepted/rejected counts, live restart counts) adapted automatically to the 35-class population. The FF-A exclusion test in `internal/registergen/generate_test.go` (established in ECOS-F:4:0) was exercised unchanged against the realised population and passes.

Test files exercised (unchanged, repository locations):

| Test file | Role |
|-----------|------|
| `tests/revision_envelope_test.go` | Acceptance loop over live `supported_revisions: [1..10]`; rejection of out-of-envelope revisions |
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

Certification battery (D-6) additionally executed all 333 fixtures through validator and both providers with expected-rule assertions on all 298 negatives.

## 5. Dark / Regression Coverage

- ET-1 / ET-2 dark-path probes across absent, invalid, duplicate, corrupt: certified PASS (`ERROR TAXONOMY: PASS`).
- Restart negative retries: all 298 negatives retried post-restart under both providers with expected rules (`pass: true`, `failed: 0`).
- Regression proof: all pre-existing struct blocks (26 FA/FB/FC/FABRIC classes) byte-identical to the Revision 9 baseline (`/tmp/ecos-f-4-4-baseline`); the gen file diff contains 3 replaced header lines (revision, derivation counts, revision envelope) and additive-only content; legacy fixtures differ on the revision line only; the 26 version-violation negatives are byte-unchanged; docs differ on revision lines only.

## 6. Test Inflation Statement

No planned, conceptual or future test is counted. Every result cited was executed this session with outputs shown in D-6/D-5.
