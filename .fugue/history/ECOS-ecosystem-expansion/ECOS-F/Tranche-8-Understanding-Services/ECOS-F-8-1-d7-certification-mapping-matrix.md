# ECOS-F:8:1 — D-7 Certification Mapping Matrix

> Work unit: **ECOS-F:8:1** — Understanding Artefact Class Realisation.
> Commission: **AUTHORITY-ECOS-F-8-1-COMMISSION-01**. Date: 2026-11-27.
>
> **REALISATION RECORD — SPECIFICATION ONLY.** Commission question Q7.
> Maps the realised class to M6-1..M6-10, the CP4-C1..CP4-C8 floor and
> the Understanding Capability Extension. Every certification claim
> traces to evidence. Certification posture per DI-A
> (AUTHORITY-ECOS-F-8-CHARTER-APPROVAL-01 §4; AD-10): **CP-4 Certified
> Estate + Understanding Capability Extension = ECOS-F:8 Certification
> Target; no new certification family; no CP-5.**

---

## 1. Milestone mapping (M6-1..M6-10, DI-B verbatim)

| Milestone | Realisation element (this work unit) | Evidence source | Evidence work unit |
|---|---|---|---|
| **M6-1** Understanding Artefact class exists as executable capability | D-1 record-class specification (five semantic blocks, absence guarantees, contract family) | D-1; D-6 invariants; approved baseline D-8 (:8:0) as ratified | :8:1 (specification) + :8:8 (assembly) |
| **M6-2** Understanding production is deterministic | R-C5 pinned-input carriage; INV-8-21/8-22 | D-2 §R-C5; D-6 I-E | :8:5 (demonstration) |
| **M6-3** No understanding path grants authority | INV-8-16 (no governance effect); R-C6 zero-authority linkage; D-4 conformant-by-absence Arbitrate | D-6 I-D; D-2 §R-C6; D-4 §2 | :8:6 (boundary demonstration) |
| **M6-4** PR-1..PR-6 provenance + monotonicity | D-3 carriage shape; INV-8-7/8-9 | D-3; D-6 I-B | :8:4 (carriage demonstration) |
| **M6-5** Mapped admission surface + CR-9 deltas | D-4 stage representation; INV-8-11..8-14 | D-4; ECOS-CON-ADM-01 | :8:3 (integration + delta records) |
| **M6-6** Discovery candidate sets only; ADR-0156 prohibitions | INV-8-19 (no discovery expression persisted); D-2 §1 determinism-of-intent | D-2; D-6 I-D | :8:2 (consumption demonstration) |
| **M6-7** Resolution exclusively through the Registry Seam | D-5 pathways; all references seam-resolved (D-2 §3) | D-5; D-REAL-LAT-13 (certified) | :8:7 |
| **M6-8** Trust Layer-B only: evaluated at use, never cached, never propagated | INV-8-26..8-29 | D-6 I-F; D-5 §5 | :8:7 |
| **M6-9** Provider equivalence preserved | INV-8-24 (provider-independent replay); no provider semantics added | D-6 I-E; ECOS-CON-ADM-01 §2A | :8:5/:8:8 |
| **M6-10** Deterministic Replay + Engram Boundaries demonstrated and certified | INV-8-21/8-22/8-23/8-25 (replay); INV-8-15/8-18 (boundaries) | D-6 I-E/I-D; B-1..B-5; R-1..R-6 | :8:5 + :8:6 (both closure-critical) |

## 2. CP4-C1..CP4-C8 floor obligations

The floor remains in force and is **re-demonstrated beneath the
extension** (:8:8); the extension must not disturb any floor claim:

| Floor claim | Extension contact | Posture |
|---|---|---|
| CP4-C1 Knowledge execution realised | The class consumes knowledge surfaces read-only (R-C1) | Extension additive; execution machinery untouched |
| CP4-C2 Determination correctness verified | The class produces no determinations (AD-3) | No contact; absence-guaranteed (INV-8-16) |
| CP4-C3 Trust consumption certified | Layer-B posture consumed unchanged (INV-8-27..8-29) | Extension consumes; never alters |
| CP4-C4 Governance-boundary verification | Boundary invariants I-D are the extension's boundary evidence | Extension strengthens the boundary surface |
| CP4-C5 CP-1/CP-2/CP-3 floor revalidation | No contact — the class adds no persistence, behaviour or discovery machinery | Unchanged |
| CP4-C6 Provider and restart certification | Provider independence preserved (INV-8-24; M6-9) | Re-demonstrated with the extension in place |
| CP4-C7 Evolution-candidate certification | The class carries no evolution machinery (INV-8-17; L-4) | No contact; IA-08 ownership untouched |
| CP4-C8 Repository truth inspection | Class records are repository-truth subjects once admitted | Re-demonstrated including class records |

## 3. Understanding Capability Extension component

The extension component comprises five claim groups, each traceable to
a realised element and a demonstration work unit:

| Claim group | Realised element | Evidence |
|---|---|---|
| **E-1 Class realisation** | D-1 record-class specification + D-6 invariants (M6-1) | :8:1 deliverables; :8:8 assembly |
| **E-2 Admission integration** | D-4 admission contract + CR-9 delta records (M6-5) | :8:3 |
| **E-3 Provenance carriage** | D-3 carriage specification + monotonicity demonstrations (M6-4) | :8:4 |
| **E-4 Discovery + resolution consumption** | D-2/D-5 seam-resolved, candidate-set-only posture (M6-6, M6-7) | :8:2, :8:7 |
| **E-5 Replay + boundary certification** | Replay demonstrations (M6-2/M6-10) + Engram boundary demonstrations (M6-3/M6-10) | :8:5, :8:6 |

Every certification claim traces to evidence; no claim rests on
demonstration-grade machinery without certified-grade re-realisation
(AP-6 caveat, :8:0 D-7 §2).

## 4. Evidence integrity rules

- Replay evidence records, if persisted, enter through admission
  themselves (:8:0 D-7 §4) — no self-admission path.
- CR-9 delta records are certification evidence, produced at :8:3
  (D-4 §4).
- The 159-trace corpus pattern is consumed as a pattern; the certified
  trace corpus for M6-10 is assembled at :8:5/:8:8.
- No certification claim is made by this work unit; the matrix fixes
  traceability only (:8:8 assembles; :8:V-01 validates).

*End of D-7.*
