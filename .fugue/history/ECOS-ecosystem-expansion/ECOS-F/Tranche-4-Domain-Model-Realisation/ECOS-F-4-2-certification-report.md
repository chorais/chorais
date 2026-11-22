# ECOS-F:4:2 — D-6 Certification Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Record the full certification battery executed at Register Revision 8 with the 17-class realised population. Certification executed without `-report` (no fixture mutation); `negative-version-violation.yaml` remains at revision 99.

## 2. Battery Results (fresh, 2026-11-19)

| Gate | Result |
|------|--------|
| Build (`go build ./...`) | PASS |
| Vet (`go vet ./...`) | PASS |
| Tests (`go test ./...`) | PASS — all packages |
| Register linkage | PASS — revision 8, classes declared in Register |
| Index | PASS — 157 entries complete, no orphans |
| Regeneration | PASS — empty diff against repository |
| Error taxonomy | PASS — ET-1 fail-closed / ET-2 explicit degradation type-distinguishable across absent, invalid, duplicate, corrupt probes |
| Path | PASS — admission, retrieval, supersession, preservation |
| Drift | PASS — no information outside the Register; provider verdicts match validator verdicts; index rules contracted |
| Fixtures | PASS — 157/157 (17 accepted → admitted; 140 rejected → rejected with expected rules) |
| **Certification** | **PASS** |

## 3. Fixture Verdict Summary

| Class family | Accepted | Rejected | Rule correctness |
|--------------|----------|----------|------------------|
| FA-ASSERTION | 1 | 10 | All expected rules matched |
| FA cohort (CCR-STAGE-1..7) | 7 | 66 | All expected rules matched |
| FC cohort (CCR-STAGE-15..23) | 9 | 67 | All expected rules matched |
| **Total** | **17** | **140** | **157/157 PASS** |

Every negative's reported rule matched its contracted expectation — including the FC enum violations (E-ENUM-MEMBERSHIP on five closed sets), singular-reference nulls (E-REF-TYPING) and the set-form reference violations on Snapshot Manifest. Provider verdicts matched validator verdicts for every fixture (drift gate).

## 4. SD-1 Restart Validation (two-phase, separate OS processes)

Executed via `cmd/restartcheck`, persist and verify as separate processes.

### 4.1 Filesystem provider

Report: `/tmp/lattice-restart-fs42/report.yaml` (sha256 `12a5d023883b740c47d581bc8b1c821647624ce5b1ccd479c37f18ec7986b846`)

- Positives: **17/17 PASS** — one positive per realised class (8 FA + 9 FC), each `exists_after_restart: true`, `retrieved: true`, `byte_identical: true`, `sha256_match: true`, `contract_valid: true`.
- Negative retries: **140/140 PASS** — expected rule matched post-restart across ET-1, FA and FC negatives.
- Probes: absent (ET-2) and duplicate (ET-1) — PASS.
- Disposition: `pass: true, failed: 0`.

### 4.2 SQLite provider

Report: `/tmp/lattice-restart-sq42/report.yaml` (sha256 `fc20025857a0a1c1a5fb6c347a31cbf15ed3e0d97ec229857ec66b3b96362648`)

- Positives: **17/17 PASS** — identical per-positive criteria.
- Negative retries: **140/140 PASS**; probes PASS.
- Disposition: `pass: true, failed: 0`.

Restart validation is certified for both providers across the full 17-class realised population. All FC identities resolve through the register-driven identity path (`Id` is the exactly-one Identifier field for every FC class).

## 5. Certification Posture Statement

The certified posture is preserved and extended: revision envelope advanced 7 → 8 with persisted revision 1–7 records still conformant; index, taxonomy, path and drift gates hold at double the previous realised population; no certification step abbreviated, sampled or substituted (CP-1 discipline).

## 6. Boundary Statement

Certification evidences contract conformance of generated artefacts and provider behaviour. It does not evidence lifecycle/preservation *behaviour* (transitions, retention evaluation, recovery execution) — these remain excluded by charter scope and standing pauses.
