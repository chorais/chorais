# F14-RC-D3 — Deferred and Routed Matrix (F14-RC-D3)

> Work unit: **ECOS-F:14:5** — Lattice 1.0 Release Candidate Assessment
> Commission: AUTHORITY-ECOS-F-14-5-COMMISSION-01 (§6, RC-3/RC-4)
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-5-REVIEW-01.

## 1. Deferred (explicitly routed to the adopted F:15 boundary)

The ten AD-14-UL-3 domains, adopted as F:15 scope by COND-B of
AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01. None is a defect; each is bounded by a
named executable negative.

| Deferred capability | Bounding executable negative | Source |
|---|---|---|
| Perspective Execution | Ordering digest identical before/after perspective creation — LS-1 `9d8dd600…`, LS-3 `e929d81a…`, LS-7 `4c12e5f7…` | D12; DS G-1 |
| Lens Execution | `discover` exposes no lens input surface (F:14:4 D-3 transcript) | D12 |
| Interpretive Discovery | FA-PERSPECTIVE/FA-LENS outside ratified discovery scope set (content-free ECOS-F:6 denial) | WTW-4; DS G-1 |
| Understanding Generation | Echo producer — `cmd/understanding` returns pinned results (IA-05/WTW-8) | D11/D12 |
| Understanding Services | No operator-invokable generation/service surface (G-2); named explicitly per RV-2 | D11; RV-2 |
| Engram Production | Engram creation is operator craft over placeholder `fa-understanding-event-000` (`internal/operator/craft.go:296`) | G-2; D12 |
| Engram Maturity | Preservation Mode declares Mutable-with-history (ADR-0122 D-6) but no executable maturity/decay machinery | D12 |
| Derived Assertions | Echo producer returns pinned results; no derived-assertion record ever materialised | D11 |
| Confidence-Aware Retrieval | Discovery ordering confidence-invariant (digest evidence LS-4/LS-7); no retrieval operator (G-5) | D12 |
| Re-Evaluation | FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS declared, `re_evaluation_executed: false`, zero sessions | D11/D12 |

## 2. Routed (tracked concerns with recorded destinations)

| Concern | Route / destination | Authority basis |
|---|---|---|
| PSU-004 divergence (record-path identity, attribution, roles, permissions) | F:15 candidate scope (mandatory entries, commission §11); **non-blocking for F:14; blocking for a future multi-actor understanding platform**; remains tracked until formally commissioned or dispositioned | COND-A of AUTHORITY-ECOS-F-14-4-REVIEW-DISPOSITION-01 |
| G-1 Perspective-scoped discovery | F:15 scope (Perspective Execution / Lens Execution / Interpretive Discovery); corpus continues to demonstrate as NOT YET DEMONSTRABLE | DS-RV-1 / COND-DS-A |
| G-3 Retired-content posture | Behavioural posture requiring future Authority disposition; tracked (COND-DS-B) | AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-DISPOSITION-01 DS-RV-2 |
| G-5 Confidence retrieval posture | Behavioural posture; tracked (COND-DS-B); capability routed F:15 as Confidence-Aware Retrieval | DS-RV-2 / COND-DS-B |
| G-7 Understanding-content visibility posture | Behavioural posture; tracked (COND-DS-B) | DS-RV-2 / COND-DS-B |
| WTW-3 VG-2 fail-closed withholding posture | Posture confirmation tracked into closure artefacts | COND-C |
| WTW-4 Discovery scope exclusion (FA-PERSPECTIVE/FA-LENS) | Posture confirmation tracked; interpretive discovery routed F:15 | COND-C; WTW-10-R3 |
| Signal record class disposition (IR-1) | Routed alongside F:15 (corpus G-4: `lattice lookup -class SIGNAL` → `UNRESOLVED (IR-1)`) | WTW-10-R3 additions |
| Retired-content plane (G-3 capability) | Routed alongside F:15 | WTW-10-R3 additions |
| Programmatic integration surface (CLI-only boundary) | Routed alongside F:15 | WTW-5 / WTW-10-R3 additions |
| Mesh machinery | Authorised-absent — F14-ARCH-1 Option B; ADR-0149/ADR-0150; D-3 standing pause; absence machine-verified (AB-1..7) | F14-ARCH-1-DISPOSITION-01 |
| WTW-9 numbering gap | Register-hygiene observation RV-1 — no finding was ever filed under WTW-9; none fabricated | AUTHORITY-ECOS-F-14-4-REVIEW-01 Section 5 |

## 3. RC-3 / RC-4 answers

**RC-3 — What was deferred?** The ten AD-14-UL-3 interpretive domains (§1), adopted as
the F:15 boundary by COND-B. They are deferred scope, not defects.

**RC-4 — What was routed?** PSU-004 (identity/roles/permissions/attribution) to the F:15
candidate scope with COND-A conditions; G-1 to F:15; G-3/G-5/G-7 to tracked behavioural
postures; the WTW-10-R3 additions (Signal class, retired-content plane, content-visibility,
programmatic surface) alongside F:15; mesh/federation to authorised-absence.
