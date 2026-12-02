# ECOS-F-13-2-d5 — Hardening Evidence Catalogue

Work Unit: ECOS-F:13:2 — Conformance Remediation and Hardening

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-13-2-REVIEW-01

---

## 1. Authority Basis

- AUTHORITY-ECOS-F-13-2-COMMISSION-01 §4 (Governing Scope: HR-1, HR-3, HR-4, HR-5 / GAP-1, GAP-3, GAP-4, GAP-5)
- AUTHORITY-ECOS-F-13-1-REVIEW-01 §6 (Gap Disposition)

## 2. Purpose

This catalogue consolidates the hardening evidence produced by the four
work packages and dispositions every commissioned hardening requirement
(HR-1, HR-3, HR-4, HR-5) and conformance gap (GAP-1, GAP-3, GAP-4, GAP-5).

## 3. Hardening Requirement Disposition

| Requirement | Gap | Work Package | Evidence deliverable | Disposition |
|---|---|---|---|---|
| HR-1 Structural-absence observability | GAP-1 | A | d1 §3-§5 (absence gate, AV-1..AV-8, CLI PASS) | **COMPLETED** |
| HR-3 Discovery-chain verification | GAP-3 | B | d2 §4 (DCV-1..DCV-7 stage matrix) | **COMPLETED** |
| HR-4 DM-9 access alignment | GAP-4 | C | d3 §4 (ACA-1..ACA-6 alignment matrix) | **COMPLETED** |
| HR-5 C-12 fidelity contract | GAP-5 | D | d4 §3-§5 (FID-1..FID-6; FV-1..FV-5 + unit dark paths) | **COMPLETED** |

All four commissioned gaps are closed. No gap outside the commissioned scope
was opened.

## 4. T-13-2 Testing Discipline

Where implementation changes were made (all four work packages), the
commission's testing requirements were applied:

| Requirement | Application | Evidence |
|---|---|---|
| T-13-2-1 Golden tests | Every new implementation artefact carries golden-path verification: absence golden estate (AV-1); discovery golden chain (DCV-1..DCV-4, DCV-7); DM-9 alignment (ACA-1, ACA-4, ACA-5, ACA-6); fidelity golden chain (FV-1, FV-5) | `go test ./tests/` PASS |
| T-13-2-2 Dark tests | Every new artefact carries fail-closed verification: planted violations in `t.TempDir()` only (AV-2..AV-5); content-free denial records (DCV-2); typed FF-4 failures (DCV-5); orphan findings (FV-2); admission-bypass injections (FV-3); unit dark paths for FID-3/FID-4/FID-6 | same corpus |
| T-13-2-3 Integration tests | Every seam crossing is exercised through the real estate: real store, real admission pipeline, real discovery executor, real visibility runtime, real registry seam — no simulation | same corpus |
| T-13-2-4 Regeneration discipline | Regeneration Gate executed post-change: `registergen -verify` PASS (empty diff); `behaviourgen -verify` PASS (empty diff, 0 orphans) | `ECOS-F-13-2-registergen-verify.log`, `ECOS-F-13-2-behaviourgen-verify.log` |
| T-13-2-5 Restart discipline (RC-11-1..3) | **NOT TRIGGERED** — see §5 | determination recorded in execution record |

## 5. RC-11 Restart Determination

RC-11-1, RC-11-2 and RC-11-3 (Restart discipline) are **not triggered** by
this work unit. Rationale:

- All implementation changes are **additive**: the new `internal/fidelity`
  package, the new `cmd/fidelitycheck` CLI, the new `cmd/absencecheck` CLI
  and the new test corpora. No existing store, admission, discovery,
  visibility, seam or lifecycle surface was modified.
- Store semantics are untouched: no record class, no admission gate, no
  identity or arbitration behaviour changed (regeneration gates confirm
  empty diff against the generated estate).
- The fidelity and absence validators are read-only consumers; they alter
  no persisted state, so restart semantics cannot be affected.

The determination is recorded so the review can confirm the restart
obligation was correctly assessed rather than silently skipped.

## 6. Estate Integrity Post-Gate

- `go test ./tests/ -count=1` — PASS (whole corpus)
- `go vet ./...` — clean
- `go build ./...` — clean
- `go run ./cmd/absencecheck` — ABSENCE: PASS (exit 0)
- `go run ./cmd/registergen -verify` — REGENERATION GATE: PASS (empty diff)
- `go run ./cmd/behaviourgen -verify` — BEHAVIOURAL CORPUS GATE: PASS (empty diff, 0 orphans)
- `gofmt -l` — empty across all new packages

Logs: `tests/results/ECOS/ECOS-F/Tranche-13-Integration-Hardening-and-Certification/ECOS-F-13-2-*.log`

## 7. Dark-Corpus Hygiene

All planted violations (absence dark trees, injected non-conformant
records, orphan stores) were created in temporary directories and
destroyed within the test run. No dark artefact persists in the repository
estate; absencecheck against the real estate passes after the full run
(ECOS-F-13-2-absencecheck.log).

## 8. Honest Negatives Carried Forward

The verification surfaced four posture notes ((a)-(d), recorded in d2 §5
and d3 §5). None is an architectural divergence; all are routed to
AUTHORITY-ECOS-F-13-2-REVIEW-01 for disposition. No posture note was
"fixed" — fixing any would be new architecture, prohibited by commission
§13.

## 9. Authority-Axis Statement

- **Where authority does not live:** in hardening evidence. Passing gates
  confer no authority; they evidence conformance of the realised estate to
  accepted doctrine.
- **Where authority does live:** in the accepted F:12 determinations the
  evidence is measured against, and in the Authority review act that
  accepts this catalogue.
- **What authority is exercised:** none by this work unit beyond the
  commissioned scope; all gates are read-only or fail-closed tests.
- **What authority is prohibited:** modification of accepted doctrine,
  activation of D-3 future-programme candidates, lifting of standing
  pauses, and "fixing" of honest posture notes without authority.

## 10. Disposition

The hardening estate for ECOS-F:13:2 is complete: every commissioned
requirement completed, every gap closed, full testing discipline satisfied,
regeneration gates green, restart obligations correctly assessed as not
triggered.
