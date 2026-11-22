# ECOS-F:4:6 — D-4 Provider Equivalence & SD-1 Report

## Status

Submitted for Authority Acceptance Review.

## 1. Method

SD-1 restart validation executed via `cmd/restartcheck` in the mandated two-phase form: persist and verify as **separate OS processes** for each certified provider, then a third process for cross-provider comparison. Fresh scratch roots under `/tmp/ecos-f-4-6-cp1/`; storage parent directories pre-created in line with the recorded cosmetic parent-directory behaviour (carried since ECOS-F:4:1). Verification and compare phases legitimately use `-report`; no fixture mutation occurs.

## 2. SD-1 Restart Validation (E-16)

### 2.1 Filesystem provider

Persist: 42/42 positives persisted (one per realised class). Verify (new process):

```
POSITIVES:         42/42 PASS  (exists, retrieved, byte_identical, sha256_match, contract_valid)
NEGATIVE RETRIES: 359/359 PASS  (expected rules matched post-restart corpus-wide)
PROBES:            3/3 PASS  (absent → ET-2, corrupt → ET-2, duplicate → ET-1)
FAIL lines: 0
RESTART VALIDATION: PASS
```

Report: `/tmp/ecos-f-4-6-cp1/restart-fs/report.yaml`
sha256 `cba0275796db69e0867fae97a27f4a30a8fffa56117c03681c05762810e6e6e6`

### 2.2 SQLite provider

Persist: 42/42 positives persisted. Verify (new process):

```
POSITIVES:         42/42 PASS
NEGATIVE RETRIES: 359/359 PASS
PROBES:            3/3 PASS
FAIL lines: 0
RESTART VALIDATION: PASS
```

Report: `/tmp/ecos-f-4-6-cp1/restart-sq/report.yaml`
sha256 `e601ec8a123682333165dc0be6135a344ca3ba87ec1f6767a944bf967408458f`

### 2.3 Identity resolution

All 42 positives resolve through the register-driven identity path (`gen.RecordIdentityField`); identity extraction remains register-driven as accepted under OBS-4:1-A and OBS-4:3-A.

## 3. Provider Equivalence (E-15)

Compare phase (third process):

```
PROVIDERS: filesystem, sqlite
filesystem vs sqlite — AGREE — after-restart verdict, classification and rule identity
                       agree across providers
RESTART EQUIVALENCE: PASS
```

Comparison report: `/tmp/ecos-f-4-6-cp1/restart-compare.yaml`
sha256 `5c3adeb284a08dd7ed6714d0a0f5c01e339d10771a2432cc7242cc1afe80c92b`

> Determinism corroboration: this comparison report is **byte-identical** (same sha256) to the ECOS-F:4:5 comparison report produced in an independent execution earlier the same day. The cross-provider equivalence surface is itself deterministic at the completed realised population.

## 4. Disposition

**C-5 Provider Equivalence — PASS. C-6 SD-1 Restart Validation — PASS** for both certified providers across the full 42-class realised population and the complete 401-fixture corpus. No certification step abbreviated.
