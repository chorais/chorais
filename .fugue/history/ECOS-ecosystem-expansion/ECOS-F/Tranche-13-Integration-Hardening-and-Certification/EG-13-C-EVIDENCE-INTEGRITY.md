# EG-13-C — Evidence Integrity Assessment

Act: SD-13-2-2 ECOS-F:13 Certification Assembly (recommendation-only)
Status: REVIEW-READY — RECOMMENDATION ONLY · INEFFECTIVE UNTIL AUTHORITY DISPOSITION
Date: 2026-12-02

## 1. Evidence Lineage

| Evidence class | Origin | Preserved in |
|---|---|---|
| :13:1 conformance/gap/hardening/readiness estate (d1..d6) | ECOS-F:13:1 execution under AUTHORITY-ECOS-F-13-1-COMMISSION-01 | chorais `a8969613` (:13:1 review estate) |
| :13:2 remediation & hardening estate (d1..d6 + execution record; AV/DCV/ACA/FID evidence) | ECOS-F:13:2 execution under AUTHORITY-ECOS-F-13-2-COMMISSION-01 | lattice `605e6fe` (implementation) + chorais `a3c3f14e` (records) |
| :13:2 review report + review act | AUTHORITY-ECOS-F-13-2-REVIEW-01 execution | chorais `491f182a` |
| Authority disposition (PASS WITH CONDITIONS; COND-1/COND-2) | AUTHORITY-ECOS-F-13-2-REVIEW-DISPOSITION-01 | chorais working tree — filed verbatim; commit grant outstanding (offered, awaiting Authority instruction) |
| :13:1 review act (COMPLETE · ACCEPTED; READY TO BEGIN) | AUTHORITY-ECOS-F-13-1-REVIEW-01 | chorais `a8969613` |
| Review-grade gate logs (26/26 subtests, regen/behaviourgen empty-diff, vet/build/gofmt, ABSENCE PASS) | :13:2 review fresh re-runs | `tests/results/.../ECOS-F-13-2-review-*.log` (chorais) |
| Certification-assembly gate logs (fresh 2026-12-02) | SD-13-2-2 assembly re-runs | `tests/results/.../ECOS-F-13-certassembly-*.log` (chorais) |

## 2. Preservation Commit Verification (Section B)

| Check | Commit | Verified |
|---|---|---|
| B-1 Lattice preservation (`ECOS-F-13-2 conformance remediation and hardening`) | `605e6fe` (HEAD → main) | ✅ present; tree clean |
| B-2 Chorais review estate (`ECOS-F-13-1 review estate and certification evidence`) | `a8969613` | ✅ present |
| B-3 Chorais execution estate (`ECOS-F-13-2 execution record and state propagation`) | `a3c3f14e` | ✅ present |
| B-4 Chorais review report (`ECOS-F-13-2 review report and state propagation`) | `491f182a` | ✅ present (HEAD); 7 files, +561/−1 |
| B-5 Accepted disposition preserved | AUTHORITY-ECOS-F-13-2-REVIEW-DISPOSITION-01 filed verbatim in tranche directory | ✅ present; uncommitted (commit grant outstanding — see §4) |
| B-6 Trees clean at review baseline | lattice `605e6fe` clean; chorais clean at baseline `491f182a` | ✅ (chorais now carries authorised post-baseline propagation edits — §4) |

## 3. Reproducibility — Fresh Certification-Grade Re-Run (2026-12-02)

All discipline gates re-executed fresh against the preserved estate; logs written to `tests/results/ECOS/ECOS-F/Tranche-13-Integration-Hardening-and-Certification/ECOS-F-13-certassembly-*.log`:

| Gate | Result |
|---|---|
| `registergen -verify` | PASS (empty diff) |
| `behaviourgen -verify` | PASS (empty diff, 0 orphans) |
| `go test ./tests/ -count=1` | ok (full corpus) |
| Targeted suites (TestAbsence / TestDiscoveryChain / TestDM9 / TestFidelity) | **26/26 PASS, 0 FAIL** |
| `go vet ./...` | clean |
| `go build ./...` | clean |
| `gofmt -l` (absence/fidelity packages + CLIs) | clean |
| `absencecheck` | ABSENCE: PASS (AB-1..AB-7, 46 classes / 184 files) |
| `fidelitycheck -store tests/fixtures/fidelity` | FIDELITY: PASS (golden chain, incl. FID-1/FF-MATURITY-EVIDENCE resolution) |

Evidence is reproducible: every certification claim in the assembled package traces to a re-executable instrument over the real store/admission/discovery/visibility estate, re-run fresh today with identical outcomes.

## 4. Audit-Chain Integrity Notes

- Chorais working tree currently holds two authorised-but-uncommitted propagation sets: (i) the :13:2 disposition receipt + refresh-154 state propagation (commit offered, awaiting Authority grant) and (ii) this certification assembly estate. The review baseline `491f182a` was verified clean at review time; nothing uncommitted alters any accepted determination — the pending changes are records and state propagation only.
- Lattice tree is clean at `605e6fe`; the `56e0536..605e6fe` diff is verified additive-only (10 files, +3100/−0) with no `internal/contract` or generated-fixture paths touched.
- ADR-0145..0150 untouched: last `docs/adr/` change remains `8727ad05` (pre-F:13).
- Audit chain intact: commission → execution → review → disposition → assembly, each act filed verbatim in the tranche directory and traceable through commits, session-log sections §7–§13 and INDEX refresh log entries 150–154.

## 5. Gate Disposition

**EG-13-C — Evidence Integrity: PASS.** Evidence traceable; evidence reproducible (fresh same-day re-runs); preservation commits verified; audit chain intact.

## 6. Authority-Axis Statement

- **Where authority does not live:** in this assessment. Integrity verdicts are evidence.
- **Where authority does live:** in the Programme Authority's certification disposition.
- **What authority is exercised:** read-only forensics and gate re-execution against preserved artefacts. No record mutation, no retroactive evidence creation.
- **What authority is prohibited:** back-dating or altering preserved evidence; declaring the audit chain closed against uncommitted propagation (flagged, not concealed).
