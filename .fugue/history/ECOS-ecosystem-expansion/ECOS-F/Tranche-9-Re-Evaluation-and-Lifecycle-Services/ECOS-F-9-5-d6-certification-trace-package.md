# ECOS-F:9:5 — D-6: Certification Trace Package

> Work unit: ECOS-F:9:5 — Lifecycle Machinery and Integration
> Realisation. Commission: AUTHORITY-ECOS-F-9-5-COMMISSION-01
> (EFFECTUAL UPON ISSUE, received verbatim 2026-11-27, filed
> unmodified in this directory). Deliverable D-6. Executor: Fugue
> agent · 2026-11-27. TRACE PACKAGE grade — PROPOSED, not ratified.
> **No certification is performed by this work unit** (:9:6 scope);
> this package provides executable trace evidence for certification
> assembly.

## 1. Purpose

Demonstrates executable satisfaction of the M-7 certification mapping
adopted by AUTHORITY-ECOS-F-9-3-REVIEW-01 (AD-6) — **CEM-9-1 ..
CEM-9-5** and **CD-9-1 .. CD-9-10** — for the lifecycle behaviour
implemented in this work unit, extending **CP-4** without creating
**CP-5** (no new certification family exists; CP-5 DOES NOT EXIST).

## 2. CEM-9 conformance (implemented behaviour)

| CEM | Conformance requirement | :9:5 realisation |
|---|---|---|
| CEM-9-1 | Certified-state constrained machinery | All machinery records admitted through the certified pipeline (`admission.go` `validatePosture`/`checkReferences`/`checkMustNotTravel`/`checkAbsenceGuarantees`); register class ECOS-LIFECYCLE, 46th class in-14. |
| CEM-9-2 | Closed outcome/progression space | Progression terminates only in Record Outcome / Re-Evaluation Outcome / Governance Act (D-4); review outcomes restricted to RO-1..RO-5 (D-3). |
| CEM-9-3 | Governance separation | Zero grant paths; machinery declares requests, never invokes/grants (F-9-5-D1-1, F-9-5-D3-1); T-DARK-3 governance escape corpus passes. |
| CEM-9-4 | Provenance traceability | CR-5 AppendOnlyLineage preserved (T-INT-4); AuditProgression reconstructs chains from the estate alone (T-PROG-1). |
| CEM-9-5 | Trust/boundary doctrine | FF-10 use-point trust; BPC-9-3 carriage scans; T-DARK-4/T-DARK-5 pass; SI-1 untouched; no distributed machinery. |

## 3. CD-9 demonstration map (lifecycle-grade obligations)

| CD | Obligation | Evidence |
|---|---|---|
| CD-9-1 | Deterministic machinery behaviour | T-PROG-2; CLI transcript byte-reproducible (md5 `a0f2372d9f9661a4163326eaf363f8f2` across runs). |
| CD-9-2 | Fail-closed consumption | T-DARK-1 (all invalid stimulus classes), T-DARK-2 (invalid triggers/schedules/timing). |
| CD-9-3 | Zero grant paths | T-DARK-3; routing data-only `grants:false executes:false executed:false`. |
| CD-9-4 | Trust separation | T-DARK-4; FF-10 pre-use lineage (CLI REFUSE line; nothing persisted at engine). |
| CD-9-5 | Boundary preservation | T-DARK-5; BPC-9-3 scans; BX-9 aggregate — zero violations. |
| CD-9-6 | Idempotent stimulus consumption | SCR-9-4 duplicate handling; CLI re-presentation record; `TestAdmissionDuplicateRefusal`. |
| CD-9-7 | Provenance-complete chains | T-INT-4; T-PROG-1 audit complete=true. |
| CD-9-8 | Monotonic progression | T-PROG-1/T-PROG-2 monotonic=true; non-decreasing mapping (ΔR-14). |
| CD-9-9 | Replay compatibility | T-INT-3; CLI `carried == recomputed, match=true` (digest `89362f070e4c0936…`). |
| CD-9-10 | Conditional evidence builders | `TestEvidenceBuildersAreConditional`; D-7 package. |

## 4. CP-4 extension posture

The lifecycle machinery extends the CP-4 certification estate with
lifecycle-grade demonstrations (CD-9 obligations above) mapped onto
the CP4-C1..CP4-C8 relationships adopted at :9:3 (D-5 of that estate).
No new certification family was created and **CP-5 does not exist** —
the extension rides the accepted CP-4 structure exactly as the :9:3
certification mapping (CEM-9) prescribed.

## 5. What this package does not do

- It does not certify (Authority + :9:6 assembly).
- It does not validate independently (:9:V-01, M7-10).
- It does not lift any of the thirteen standing pauses.
- It does not modify M-7, M7-1..M7-10, BX-9-1..BX-9-9 or SR-1..SR-7.

## 6. Findings

**F-9-5-D6-1 — Certification assembly is feasible.** Every CD-9
obligation has executable, repository-committed evidence at lifecycle
grade. The remaining assembly work (:9:6) is packaging and
acceptance-mapping, not capability creation.

*End of D-6.*
