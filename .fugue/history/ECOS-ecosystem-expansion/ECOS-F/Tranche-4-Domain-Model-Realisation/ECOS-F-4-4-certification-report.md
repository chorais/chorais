# ECOS-F:4:4 — D-6 Certification Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Record the full certification battery executed at Register Revision 10 with the 35-class realised population. Certification executed without `-report` (no fixture mutation); `negative-version-violation.yaml` remains at revision 99.

## 2. Battery Results (fresh, 2026-11-19)

| Gate | Result |
|------|--------|
| Build (`go build ./...`) | PASS |
| Vet (`go vet ./...`) | PASS |
| Tests (`go test ./...`) | PASS — all packages |
| Register linkage | PASS — revision 10, classes declared in Register |
| Index | PASS — 333 entries complete, no orphans |
| Regeneration | PASS — empty diff against repository |
| Error taxonomy | PASS — ET-1 fail-closed / ET-2 explicit degradation type-distinguishable across absent, invalid, duplicate, corrupt probes |
| Path | PASS — admission, retrieval, supersession, preservation |
| Drift | PASS — no information outside the Register; provider verdicts match validator verdicts; index rules contracted |
| Fixtures | PASS — 333/333 (35 accepted → admitted; 298 rejected → rejected with expected rules) |
| **Certification** | **PASS** |

## 3. Fixture Verdict Summary

| Class family | Accepted | Rejected | Rule correctness |
|--------------|----------|----------|------------------|
| FA-ASSERTION | 1 | 10 | All expected rules matched |
| FA cohort (CCR-STAGE-1..7) | 7 | 66 | All expected rules matched |
| FB cohort (CCR-STAGE-8..14) | 7 | 54 | All expected rules matched |
| FC cohort (CCR-STAGE-15..23) | 9 | 67 | All expected rules matched |
| FABRIC (FF-B, FF-C) | 2 | 15 | All expected rules matched |
| FD cohort (CCR-STAGE-24..29) | 6 | 59 | All expected rules matched |
| FE cohort (CCR-STAGE-30..32) | 3 | 30 | All expected rules matched |
| **Total** | **35** | **298** | **333/333 PASS** |

Every negative's reported rule matched its contracted expectation — including the cohort enum violations (E-ENUM-MEMBERSHIP across eight scalar closed-set surfaces), the set-form reference triples (E-REF-TYPING untyped/wrong-type/embedding across all eight set-form classes) and the register-authoritative absence of singular-reference null negatives (every cohort singular reference is zero-or-more; OBS-4:4-B). Provider verdicts matched validator verdicts for every fixture (drift gate).

## 4. SD-1 Restart Validation (two-phase, separate OS processes)

Executed via `cmd/restartcheck`, persist and verify as separate processes.

### 4.1 Filesystem provider

Report: `/tmp/lattice-restart-fs44/report.yaml` (sha256 `b2f1d02a72d02bed4c0f38ee3a06c6347e7016d5f07cf9bc5de59fd4d1c3fcf1`)

- Positives: **35/35 PASS** — one positive per realised class (8 FA + 7 FB + 9 FC + 2 FABRIC + 6 FD + 3 FE), each `exists_after_restart: true`, `retrieved: true`, `byte_identical: true`, `sha256_match: true`, `contract_valid: true`.
- Negative retries: **298/298 PASS** — expected rule matched post-restart across ET-1, FA, FB, FC, FABRIC, FD and FE negatives.
- Probes: absent (ET-2) and duplicate (ET-1) — PASS.
- Disposition: `pass: true, failed: 0`.

### 4.2 SQLite provider

Report: `/tmp/lattice-restart-sq44/report.yaml` (sha256 `2856da15165cd328b0efc9cb98a35086002dbe5e8c7f2b873055fe8a4ebc91c0`)

- Positives: **35/35 PASS** — identical per-positive criteria.
- Negative retries: **298/298 PASS**; probes PASS.
- Disposition: `pass: true, failed: 0`.
- Note: the sqlite persist phase required the storage parent directory to pre-exist (`unable to open database file (14)` until `mkdir -p`), re-confirming the recorded cosmetic parent-directory behaviour (carried from ECOS-F:4:1); no behaviour change since.

### 4.3 Provider equivalence

Comparison report: `/tmp/lattice-restart-compare44.yaml` — `pass: true`; filesystem and sqlite **agree** on after-restart verdict, classification and rule identity across the full corpus.

Restart validation is certified for both providers across the full 35-class realised population. Identities resolve through the register-driven identity path (`gen.RecordIdentityField`); all nine cohort classes resolve through `Id`.

## 5. Certification Posture Statement

The certified posture is preserved and extended: revision envelope advanced 9 → 10 with persisted revision 1–9 records still conformant; index, taxonomy, path and drift gates hold at the expanded realised population; provider equivalence re-certified; no certification step abbreviated, sampled or substituted (CP-1 discipline).

## 6. Boundary Statement

Certification evidences contract conformance of generated artefacts and provider behaviour. It does not evidence discovery, ranking, exchange, distributed-discovery, re-evaluation, analytics, aggregation or health *behaviour* (query execution, candidate evaluation, ranking execution, boundary operation, observation execution, aggregation execution) — these remain excluded by charter scope and standing pauses (TA-01 D-7). The realised records observe and record; they do not act.
