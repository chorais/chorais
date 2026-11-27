# ECOS-F:8:2 — D-5 Certification Evidence Package

> Work unit: **ECOS-F:8:2** — Discovery Candidate-Set Consumption.
> Commission: **AUTHORITY-ECOS-F-8-2-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-2-commission-authority-act.md`; EFFECTUAL UPON
> ISSUE). Tranche: ECOS-F:8. Date: 2026-11-27.
>
> **CONSUMPTION/SPECIFICATION RECORD — IMPLEMENTS NO CODE.** This
> package creates no discovery runtime and no discovery grammar and
> amends no doctrine. It assembles reviewable evidence for the claims
> named by commission §3 D-5 — **M6-6 · CP4-C4 · Understanding
> Capability Extension** — and grants no certification claim itself
> (authority act required; :8:1 D-7 §4 posture).

---

## 1. Claims in scope (C-5)

| Claim | Verbatim basis |
|---|---|
| **M6-6** | "Discovery candidate sets only; ADR-0156 prohibitions satisfied" (:8:1 D-7 L25; :8:0 D-1 §6; opening package §4). Evidence work unit for M6-6 is :8:2 ("consumption demonstration" — :8:1 D-7 evidence column) |
| **CP4-C4** | "Governance-boundary verification — boundary invariants I-D are the extension's boundary evidence" (:8:1 D-7 L41) |
| **Understanding Capability Extension, E-4** | "Discovery + resolution consumption" (:8:1 D-7 L57): the discovery half is evidenced here; the resolution half (M6-7) remains :8:7 scope |

## 2. Evidence items (EI-1..EI-9)

| ID | Acceptance criterion / claim | Evidence artefact | Evidence content | Verification method | Grade |
|---|---|---|---|---|---|
| EI-1 | **AC-8-2-1** — candidate sets remain Candidate Sets Only through every realised path | D-1 §3 (paths P-1..P-6) + D-1 §4 (CS-1..CS-10) + D-3 §3 | Each realised path's output class identified; no path promotes, interprets or materialises | Specification inspection against ADR-0156 D-1/D-3 | Specification (this work unit) |
| EI-2 | **AC-8-2-2** — Discovery never grants | D-4 V-1/V-4; ADR-0156 D-1 (L220–222); seam Outcome "grants nothing" (`seam.go` L139–143); INV-8-16 | No grant path exists in the consumption posture; the seam — the only outcome-producing surface — grants nothing | Prohibition-by-prohibition verification (D-4 §1 method) | Specification + certified estate evidence |
| EI-3 | **AC-8-2-3** — Discovery never resolves | D-4 V-3; D-1 CS-10; seam exactness RG-1 (`seam.go` L28–32, L367–373); INV-8-20 | Resolution is deferred to use time via the Registry Seam only; discovery-side resolution is structurally absent | D-4 verification + estate inspection | Specification + certified estate evidence |
| EI-4 | **AC-8-2-4** — Discovery never interprets | D-4 V-1/V-4; D-1 CS-5; INV-8-8/8-16; ADR-0157 D-5 (MUST-NOT-travel, L339–343) | Candidate presence/absence/ordering acquires no interpretation; no interpretation travels in provenance | D-4 verification | Specification |
| EI-5 | **AC-8-2-5** — no persisted discovery expression exists on the artefact | INV-8-19/INV-8-20 (:8:1 D-6 I-D); :8:1 D-2 §1 (determinism of intent); D-1 CS-7; D-3 S-5 | No wildcard/filter/expansion form and no locator is persistable in any field or reference | Invariant inspection (S-mechanism class — structural check) | Specification (inherited realisation) |
| EI-6 | **AC-8-2-6** — all touched surfaces classified under ECOS-CON-DIS-01 D2 before use | D-2 §2 (surfaces S-1..S-7, classified) + D-2 §3 (findings) | Seven surfaces classified with confidence and basis; no extension into ADR-0156 layer semantics; fresh-commission trigger not activated | Classification-report inspection against ECOS-CON-DIS-01 §4 D2 vocabulary | Specification (this work unit) |
| EI-7 | **AC-8-2-7** — no work product enters AC-08-2/ADR-C11 restricted territory | D-2 §4 (untouched surfaces); D-1 §7; execution record §6 | Zero contact with discovery-materialisation, visibility-scope, retrieval-ranking, discoverability-policy behaviour | Restriction audit across D-1..D-5 | Specification (this work unit) |
| EI-8 | **AC-8-2-8** — M6-6 evidence package complete and reviewable | This package + D-1..D-4 + execution record §8 | Claims mapped to evidence with method and grade; gaps absent (fail-closed verification, D-4 §1) | Reviewability check: every AC-8-2 item resolves to an evidence item in this table | Specification (this work unit) |
| EI-9 | **C-3** — Revision 14 compatibility | `lattice/contracts/register.yaml` L29, L43–69; `lattice/internal/registryseam/seam.go` L52–58, L177–192; AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 (RC-1 CLOSED) | Specification adds no register contract; evidence read against the confirmed Revision 14 baseline | Direct estate inspection (read-only) | Certified estate evidence |

## 3. Milestone and certification-claim impact

| Claim | Impact of ECOS-F:8:2 | Evidence obligation | Discharged where |
|---|---|---|---|
| M6-6 | Evidence **established** for the consumption posture and prohibitions | Behavioural demonstration of candidate-set-only execution in the realised estate remains a certification obligation | :8:2 (this package — specification/evidence grade); behavioural demonstration obligations recorded for the certification sequence per :8:1 D-7 (assembly :8:8; validation :8:V-01) |
| CP4-C4 | Boundary evidence **strengthened** by D-2/D-4 (boundary invariants I-D + prohibition verification) | Floor re-demonstrated beneath the extension | :8:8 (per :8:1 D-7 §2) |
| E-4 (discovery half) | Discovery-consumption claim evidenced | Resolution half of E-4 (M6-7) | :8:7 |
| CP4-C1..C8 (other floor claims) | **No contact** — the work package adds no persistence, behaviour or discovery machinery (D-2 §4; D-4 V-11) | Unchanged | :8:8 re-demonstration |

## 4. Evidence integrity rules

- No certification claim is granted by this work unit; the package fixes
  traceability and reviewability only (:8:1 D-7 §4 pattern).
- No claim rests on demonstration-grade machinery without certified-grade
  re-realisation (AP-6 caveat; :8:0 D-7 §2).
- **Fail-closed preservation (C-4):** every ambiguous or non-conforming
  condition defaults closed (D-1 §5; D-3 §4); nothing defaults to
  success; provenance requirements are non-optional (INV-8-9; FF-9).
- Evidence records, if ever persisted, enter through admission
  themselves — no self-admission path (:8:0 D-7 §4).

## 5. Acceptance-criteria coverage

EI-1..EI-8 cover AC-8-2-1..AC-8-2-8 respectively; EI-9 covers common
criterion C-3. The full self-assessment tables are recorded in the
execution record §8.

*End of D-5.*
