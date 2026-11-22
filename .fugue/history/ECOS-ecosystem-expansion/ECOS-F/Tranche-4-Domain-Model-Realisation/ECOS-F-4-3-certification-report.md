# ECOS-F:4:3 — D-6 Certification Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Record the full certification battery executed at Register Revision 9 with the 26-class realised population. Certification executed without `-report` (no fixture mutation); `negative-version-violation.yaml` remains at revision 99.

## 2. Battery Results (fresh, 2026-11-19)

| Gate | Result |
|------|--------|
| Build (`go build ./...`) | PASS |
| Vet (`go vet ./...`) | PASS |
| Tests (`go test ./...`) | PASS — all packages |
| Register linkage | PASS — revision 9, classes declared in Register |
| Index | PASS — 235 entries complete, no orphans |
| Regeneration | PASS — empty diff against repository |
| Error taxonomy | PASS — ET-1 fail-closed / ET-2 explicit degradation type-distinguishable across absent, invalid, duplicate, corrupt probes |
| Path | PASS — admission, retrieval, supersession, preservation |
| Drift | PASS — no information outside the Register; provider verdicts match validator verdicts; index rules contracted |
| Fixtures | PASS — 235/235 (26 accepted → admitted; 209 rejected → rejected with expected rules) |
| **Certification** | **PASS** |

## 3. Fixture Verdict Summary

| Class family | Accepted | Rejected | Rule correctness |
|--------------|----------|----------|------------------|
| FA-ASSERTION | 1 | 10 | All expected rules matched |
| FA cohort (CCR-STAGE-1..7) | 7 | 66 | All expected rules matched |
| FB cohort (CCR-STAGE-8..14) | 7 | 54 | All expected rules matched |
| FC cohort (CCR-STAGE-15..23) | 9 | 67 | All expected rules matched |
| FABRIC (FF-B, FF-C) | 2 | 15 | All expected rules matched |
| **Total** | **26** | **209** | **235/235 PASS** |

Every negative's reported rule matched its contracted expectation — including the cohort enum violations (E-ENUM-MEMBERSHIP across nine closed-set surfaces, with FF-B correctly anchored on Advertisement State per OBS-4:3-B), singular-reference nulls (E-REF-TYPING) and the set-form reference violations on Bridge Governance and Lifecycle Records. Provider verdicts matched validator verdicts for every fixture (drift gate).

## 4. SD-1 Restart Validation (two-phase, separate OS processes)

Executed via `cmd/restartcheck`, persist and verify as separate processes.

### 4.1 Filesystem provider

Report: `/tmp/lattice-restart-fs43/report.yaml` (sha256 `2a097a953bc1092c178ea89b5033c7a3e2450221a8713ef5daee20c118795ab4`)

- Positives: **26/26 PASS** — one positive per realised class (8 FA + 7 FB + 9 FC + 2 FABRIC), each `exists_after_restart: true`, `retrieved: true`, `byte_identical: true`, `sha256_match: true`, `contract_valid: true`.
- Negative retries: **209/209 PASS** — expected rule matched post-restart across ET-1, FA, FB, FC and FABRIC negatives.
- Probes: absent (ET-2) and duplicate (ET-1) — PASS.
- Disposition: `pass: true, failed: 0`.

### 4.2 SQLite provider

Report: `/tmp/lattice-restart-sq43/report.yaml` (sha256 `feebcefadbb10eb3a00ba162a27d41ad45ed6d6d5a76047039e977f9d0a6cf0d`)

- Positives: **26/26 PASS** — identical per-positive criteria.
- Negative retries: **209/209 PASS**; probes PASS.
- Disposition: `pass: true, failed: 0`.

### 4.3 Provider equivalence

Comparison report: `/tmp/lattice-restart-compare43.yaml` — `pass: true`; filesystem and sqlite **agree** on after-restart verdict, classification and rule identity across the full corpus.

Restart validation is certified for both providers across the full 26-class realised population. Identities resolve through the register-driven identity path (`gen.RecordIdentityField`): all FB classes through `Id`; FABRIC-FF-B through `Advertisement Id` and FABRIC-FF-C through `Membership Record Id` — the first exercise of register-marked non-`Id` identity extraction (OBS-4:3-A).

## 5. Certification Posture Statement

The certified posture is preserved and extended: revision envelope advanced 8 → 9 with persisted revision 1–8 records still conformant; index, taxonomy, path and drift gates hold at the expanded realised population; no certification step abbreviated, sampled or substituted (CP-1 discipline).

## 6. Boundary Statement

Certification evidences contract conformance of generated artefacts and provider behaviour. It does not evidence governance, trust, bridge, mesh or federation *behaviour* (authority-act evaluation, trust assessment, alignment negotiation, bridge lifecycle operation, capability advertisement, membership operation) — these remain excluded by charter scope and standing pauses (TA-01 D-7).
