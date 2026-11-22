# ECOS-F:4:1 — D-6 Certification Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Record the full certification battery executed at Register Revision 7 with the realised FA cohort in place. Certification was executed without `-report` (no fixture mutation); fixtures remain at their designed revision values, including `negative-version-violation.yaml` at revision 99.

## 2. Battery Results (fresh, 2026-11-19)

| Gate | Result |
|------|--------|
| Build (`go build ./...`) | PASS |
| Vet (`go vet ./...`) | PASS |
| Tests (`go test ./...`) | PASS — all packages |
| Register linkage | PASS — revision 7, cohort classes declared in Register |
| Index | PASS — 81 entries complete, no orphans |
| Regeneration | PASS — empty diff against repository |
| Error taxonomy | PASS — ET-1 fail-closed / ET-2 explicit degradation type-distinguishable across absent, invalid, duplicate, corrupt probes |
| Path | PASS — admission, retrieval, supersession, preservation |
| Drift | PASS — no information outside the Register; provider verdicts match validator verdicts; index rules contracted |
| Fixtures | PASS — 81/81 (8 accepted → admitted; 73 rejected → rejected with expected rules) |
| **Certification** | **PASS** |

## 3. Fixture Verdict Summary

| Class | Accepted | Rejected | First-rule correctness |
|-------|----------|----------|------------------------|
| FA-ASSERTION | 1 | 10 | All expected rules matched |
| FA-RELATIONSHIP | 1 | 11 | Incl. `min-count` → E-CARDINALITY; ref negatives → E-REF-TYPING |
| FA-RELATIONSHIP-AGGREGATE | 1 | 10 | Incl. `ref-null` → E-REF-TYPING |
| FA-COLLECTION | 1 | 7 | All expected rules matched |
| FA-PERSPECTIVE | 1 | 7 | All expected rules matched |
| FA-LENS | 1 | 7 | All expected rules matched |
| FA-ENGRAM | 1 | 11 | Incl. `ref-null` → E-REF-TYPING |
| FA-UNDERSTANDING-EVENT | 1 | 10 | All expected rules matched |
| **Total** | **8** | **73** | 81/81 PASS |

Every negative fixture's reported rule matched its contracted expectation; provider verdicts matched validator verdicts for every fixture (drift gate).

## 4. SD-1 Restart Validation (two-phase, separate OS processes)

Executed via `cmd/restartcheck` with persist and verify as separate processes.

### 4.1 Filesystem provider

Report: `/tmp/lattice-restart-fs41/report.yaml` (sha256 `d494838686a3cfac4883551af1ebf6b9ba19a21d3ac3fbbad3bf0199a9c1368e`, verified 2026-11-19T22:33:15Z)

- Positives: **8/8 PASS** — one positive fixture per realised class, each `exists_after_restart: true`, `retrieved: true`, `byte_identical: true`, `sha256_match: true`, `contract_valid: true`. Includes FA-RELATIONSHIP-AGGREGATE (identity via `Aggregate Identity`, see D-1 §6).
- Negative retries: **73/73 PASS** — expected rule matched post-restart for every negative across all classes.
- Probes: absent (ET-2, exists=false) and duplicate (ET-1) — PASS.
- Report disposition: `pass: true, failed: 0`.

### 4.2 SQLite provider

Report: `/tmp/lattice-restart-sq41/report.yaml` (sha256 `a6c9820ba268707ae526abc845e2d5f5d3ecf960bf422025aca498e0a9586071`, verified 2026-11-19T22:33:39Z)

- Positives: **8/8 PASS** — identical per-positive criteria, including byte-identical SHA-256 agreement with the filesystem run for every class.
- Negative retries: **73/73 PASS**; probes PASS.
- Report disposition: `pass: true, failed: 0`.

Restart validation is therefore certified for both providers across the full realised population, with cross-provider byte-identity of persisted records.

## 5. Certification Posture Statement

The certified posture established in ECOS-F:2 and extended by ECOS-F:4:0 is preserved and extended by ECOS-F:4:1:

- Revision envelope advanced 6 → 7 with persisted revision 1–6 records still conformant.
- Index, taxonomy, path and drift gates all hold under the eight-class population.
- No certification step was abbreviated, sampled or substituted (CP-1 discipline respected).

## 6. Boundary Statement

Certification evidences contract conformance of generated artefacts and provider behaviour. It does not evidence runtime semantics, behavioural execution, discovery or understanding capabilities — these remain out of scope per charter and pause posture.
