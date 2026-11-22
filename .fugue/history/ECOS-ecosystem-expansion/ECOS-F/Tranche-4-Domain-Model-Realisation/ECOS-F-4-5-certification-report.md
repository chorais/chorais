# ECOS-F:4:5 — D-6 Certification Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Record the full certification battery executed at Register Revision 11 with the 42-class realised population. Certification executed without `-report` (no fixture mutation); version-violation negatives remain at revision 99.

## 2. Battery Results (fresh, 2026-11-19)

| Gate | Result |
|------|--------|
| Build (`go build ./...`) | PASS |
| Vet (`go vet ./...`) | PASS |
| Tests (`go test ./...`) | PASS — all packages |
| Register linkage | PASS — revision 11, classes declared in Register (REGISTER: revision 11 … 43 classes listed) |
| Index | PASS — 401 entries complete, no orphans |
| Regeneration | PASS — empty diff against repository |
| Error taxonomy | PASS — ET-1 fail-closed / ET-2 explicit degradation type-distinguishable across absent, invalid, duplicate, corrupt probes |
| Path | PASS — admission, retrieval, supersession, preservation |
| Drift | PASS — no information outside the Register; provider verdicts match validator verdicts; index rules contracted |
| Fixtures | PASS — 401/401 (42 accepted → admitted; 359 rejected → rejected with expected rules) |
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
| **FF cohort (CCR-STAGE-33..39)** | **7** | **61** | **All expected rules matched** |
| **Total** | **42** | **359** | **401/401 PASS** |

FF negative rule identity (all 61 verified by name in the battery output and the restart reports): E-UNKNOWN-FIELD 7, E-MISSING-REQUIRED 7, E-CARDINALITY 7, E-MALFORMED-VALUE 7, E-YAML-PROFILE 7, E-VERSION 7, E-REF-TYPING 19 (7 ref-null + 12 set-form triple). Zero expected-rule mismatches corpus-wide.

## 4. SD-1 Restart Validation (two-phase, separate OS processes)

Executed via `cmd/restartcheck`; persist and verify as separate processes for each provider.

### 4.1 Filesystem provider

Report: `/tmp/lattice-restart-fs45/report.yaml` (sha256 `e863c062302be7b3689e8676f96332a71993a1d42dd518a91e5aa1dbd9883baf`)

- Positives: **42/42 PASS** — one positive per realised class (1 FA-ASSERTION + 7 FA + 7 FB + 9 FC + 2 FABRIC + 6 FD + 3 FE + 7 FF), each `exists_after_restart: true`, `retrieved: true`, `byte_identical: true`, `sha256_match: true`, `contract_valid: true`.
- Negative retries: **359/359 PASS** — expected rule matched post-restart corpus-wide, including all 61 FF negatives.
- Probes: absent (ET-2) and duplicate (ET-1) — PASS.
- Disposition: `pass: true, failed: 0`.

### 4.2 SQLite provider

Report: `/tmp/lattice-restart-sq45/report.yaml` (sha256 `2f705d07637bd9878c4838389bb2dd923f8cfc71fc1d817ed4ae9d51500923f6`)

- Positives: **42/42 PASS** — identical per-positive criteria.
- Negative retries: **359/359 PASS**; probes PASS.
- Disposition: `pass: true, failed: 0`.
- Note: the storage parent directories were pre-created before the persist phase in line with the recorded cosmetic parent-directory behaviour (carried since ECOS-F:4:1); the behaviour itself was not re-probed this unit.

### 4.3 Provider equivalence

Comparison report: `/tmp/lattice-restart-compare45.yaml` (sha256 `5c3adeb284a08dd7ed6714d0a0f5c01e339d10771a2432cc7242cc1afe80c92b`) — `RESTART EQUIVALENCE: PASS`; filesystem and sqlite **agree** on after-restart verdict, classification and rule identity across the full corpus.

Restart validation is certified for both providers across the full 42-class realised population. Identities resolve through the register-driven identity path (`gen.RecordIdentityField`); all seven FF classes resolve through `Id`.

## 5. Certification Posture Statement

The certified posture is preserved and completed: revision envelope advanced 10 → 11 with persisted revision 1–10 records still conformant; index, taxonomy, path and drift gates hold at the completed realised population; provider equivalence re-certified; no certification step abbreviated, sampled or substituted (CP-1 discipline).

## 6. Boundary Statement

Certification evidences contract conformance of generated artefacts and provider behaviour. It does not evidence evolution, maturity evaluation, dissonance processing or any semantic/behavioural execution — these remain excluded by charter scope, FF-G-4 and standing pauses. The realised records observe and record; they do not act. OBS-4:3-C (sequence-of-ClosedEnumValue element membership) remains routed to ECOS-F:5 and introduces no runtime semantic enforcement here.
