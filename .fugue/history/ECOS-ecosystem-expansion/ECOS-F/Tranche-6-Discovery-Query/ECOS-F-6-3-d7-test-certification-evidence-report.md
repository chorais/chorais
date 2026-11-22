# ECOS-F:6:3 D-7 — Test & Certification Evidence Report

Implementation deliverable, produced under the ECOS-F:6:3 Query
Behaviour Implementation commission (T-1..T-31, AC-25..AC-30,
AC-31..AC-35). Reports the verification battery, the test inventory
mapped to the commissioned testing requirements, and the CP-3 evidence
produced. Submitted for the ECOS-F:6:3 Disposition Review; no
self-acceptance occurs.

---

# 1. Verification Battery (fresh execution, no reuse)

| Check | Result |
|---|---|
| `go build ./...` | PASS |
| `go vet ./...` | PASS |
| `go test ./... -count=1` | PASS — **1192 test executions / 0 failures** (ECOS-F:6:2 baseline 1108; +84 from this unit's additive suites) |
| `go run ./cmd/registergen -verify` | PASS — Register Revision 11 unchanged, empty diff |
| `go run ./cmd/behaviourgen -verify` | PASS — behavioural corpus intact, zero orphans |
| `go run ./cmd/certify` | PASS — **CP-1 certification holds** (all fixture expectations accepted/rejected as declared) |
| Fresh-process restart chain (per provider) | PASS × 3 providers (D-6 §3) |
| Cross-provider comparisons | AGREE × 3 pairs each for record, enumeration, discovery and query estates (D-6 §4) |

# 2. Test Inventory → Commissioned Testing Requirements

**IA-04 conformance (T-1..T-3)**

| T | Requirement | Evidence |
|---|---|---|
| T-1 | Clause-by-clause IA-04 verification | `TestQueryParseValid`, `TestQueryParseMalformed` (37 negative cases), `TestQueryFilterOperators`, `TestQuerySortAndLimit`, `TestQueryResultShapes`, `TestQueryFromSchemes` — clause mapping in D-2 §2 |
| T-2 | Conformance matrix verification | D-2 §2 row set; every row carries its evidence test |
| T-3 | Coverage verification | D-2 §3 completeness statement — no clause unimplemented |

**Validation (T-4..T-7)**

| T | Requirement | Evidence |
|---|---|---|
| T-4 | Malformed-query tests | `TestQueryParseMalformed` — 37 cases: structure, keys, chaining keywords, AND/OR, escapes, sort suffix, limit typing, AS shape |
| T-5 | Unsupported-field tests | `E-UNKNOWN-FIELD` cases in `TestQueryParseMalformed`; advertisement authority in D-2 §18 row |
| T-6 | Unsupported-operator tests | operator validation at parse; `E-BOOLEAN-OPERATOR` cases |
| T-7 | Unsafe-input tests | unsafe-component gate; escape-handling cases (D-3 §4) |

**Query behaviour (T-8..T-11)** — `TestQueryEndToEnd`, `TestQueryFilterOperators` (positive/negative/boundary per operator), `TestQuerySortAndLimit` (boundaries incl. `limit: 0`), `TestQueryDeterminism`.

**Visibility (T-12..T-14)** — `TestQueryVisibilityGateMeshDenial` (denial + content-free counting), `TestQueryVisibilityEvaluationAtAccess` + `TestQueryVisibilityNoCache` (no-cache proof by posture mutation), boundary rows in the denial test (D-4 §2).

**Trust (T-15..T-17)** — `TestQueryTrustConsumption` (consumption + proposal tallies), `TestQueryTrustNoCache` (divergent posture between executions), `TestQueryTrustFailClosedBoundaries` (Suspended/Terminated/partial/unrecorded/None — D-4 §3).

**Provider (T-18..T-22)** — `TestQueryProviderEquivalence` (5 cases × 3 providers, byte-identical), `TestQueryProviderMalformedEquivalence` (identical error surfaces), provider legs of the restart chain (D-5, D-6).

**Regression (T-23..T-27)** — discovery regression: full `go test ./...` green including the 6:2 discovery suites; CP-1: `certify` PASS; CP-2: `behaviourgen -verify` PASS; register: `registergen -verify` PASS; corpus: behaviour verification PASS.

**Restart (T-28..T-31)** — `TestQueryRestart{Filesystem,Sqlite,Postgres}`, `TestCompareQueryReportsAgreement`; certified fresh-process chain PASS × 3 with three-way AGREE (D-6).

# 3. CP-3 Evidence Produced (AC-31..AC-35)

| CP3 Component | Evidence produced by 6:3 |
|---|---|
| CP3-C1 (realisation completeness) | B-9 implemented and evidenced end to end: executor registered under `KindQuery`, INV-1 realised, clause map closed (D-1, D-2) |
| CP3-C2 (semantic correctness) | Positive/negative/dark-path batteries green; every invalid construct rejected fail-closed (D-3, D-7 §2) |
| CP3-C3 (corpus) | Behaviour corpus intact and verified (0 orphans); query fixtures ride the generated fixture estate; expansion obligations remain with the CP-3 certification unit per the 6:0 plan |
| CP3-C4 (layer-boundary integrity) | `TestQueryNonMutation` (§11/§12 no-op non-mutation evidence: every register class population byte-stable across query executions); layer-1 untouched; register unchanged (D-2 §2 §11/§12 rows) |
| CP3-C7 (runtime-governance evidence) | Visibility evaluated at access with no-cache proof; trust consumed at use with no-cache proof and proposal tallies; `TestQueryNonMutation` B-12 non-mutation posture (D-4) |

CP3-C5 (structural floor revalidation) and CP3-C6 (persistence/restart
re-execution) have their 6:3-stage inputs produced here (fresh battery
PASS; three-way provider and restart equivalence AGREE) but their
certification-stage execution remains the CP-3 unit's obligation per
the ECOS-F:6:0 D-7 plan — fresh execution, no result reuse.

End of D-7.
