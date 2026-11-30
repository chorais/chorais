# ECOS-F:10:2 — D-7: Certification Readiness Model

> Deliverable of ECOS-F:10:2 — Platform Surface Specification
> (Authority execution directive following AUTHORITY-ECOS-F-10-1-REVIEW-01
> SD-1; specification only — no implementation, no tooling).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Purpose: the **Evidence → Verification → Certification → Validation**
> mapping for all milestone conditions M8-1..M8-12, and the
> certification-readiness gates for :10:4/:10:5/:10:V-01.

## 1. Model

For every milestone condition, four planes are named:

- **Evidence** — the EV-10 corpus that demonstrates it (D-5 of :10:1
  architecture; produced at :10:3/:10:4).
- **Verification** — the :10:4 obligation that exercises it (D-6 §2–§4).
- **Certification** — how :10:5 assembles and claims it (including the
  CP4-C1..C8 re-demonstration on the platform plane).
- **Validation** — the :10:V-01 challenge surface (VT-10-1..VT-10-8).

## 2. Milestone mapping

| Condition | Evidence | Verification | Certification claim | Validation target |
|---|---|---|---|---|
| M8-1 | G-1; I-2; RT-1..RT-9 provenance | Gate + reproducibility run (D-2 §3–§4) | Package exists, reproducibly built, gate-passing, provenance-complete | VT-10-5 |
| M8-2 | G-2; O-2; I-4 | Accept/refuse corpus + provenance chain (D-1 §4–§7) | Configuration formalised, deny-by-default, provenance-recorded | VT-10-4 (config flank) |
| M8-3 | G-5; O-3 | Absence-of-persistence corpus (D-4 §4) | Secrets handling validated; absence evidenced | VT-10-3 |
| M8-4 | G-4; DX-7 | Role corpus + trust-separation dark test (D-4 §3) | Authentication = operator legitimacy only | VT-10-6 |
| M8-5 | DX-4; I-3 | Governance-mintage dark test + finding-routing chain (D-5 §3, §5) | Governance doctrine preserved under operator action | VT-10-4 |
| M8-6 | O-3; DX-3; DX-7 | Trust-separation corpus across operator paths (D-4 §4–§5) | Trust doctrine preserved; secrets never create trust | VT-10-3 + VT-10-6 |
| M8-7 | I-1; G-6; DX-8 | Through-platform replay digest match (D-2/D-3/D-5) | Pinned replay (REQ-9-08) survives the full platform path | VT-10-2 |
| M8-8 | DX-6; O-4; OPS-10..12 | Lineage-preservation corpus (D-5 §4, §6) | AppendOnlyLineage untouched by operational events | VT-10-7 |
| M8-9 | G-3; DX-9 | Bypass dark test + rollback demonstration (D-3 §4–§5, §7) | No certified-surface bypass required or available | VT-10-8 flank |
| M8-10 | — | — | Not claimable at :10:5 — records readiness only | **:10:V-01 itself** |
| M8-11 (mandatory) | DX-1; G-2; G-4 | Aggregate zero-grant sweep over every surface path (D-6 §2) | Zero grant propagation demonstrated on the platform plane | VT-10-1 |
| M8-12 (mandatory) | DX-1..DX-9 | Aggregate dark gate — all nine fail closed (D-6 §2) | Class-X estate passed in full | All VT targets' adversarial flank |

## 3. Certification-readiness gates (:10:5 entry conditions)

Certification assembly may begin only when **all** of the following hold
(EV-10 required set, :10:1 D-5 §4):

| Gate | Content | Source |
|---|---|---|
| CR-G1 | G-1..G-7 golden corpora complete — one per surface family | EV-10-B required |
| CR-G2 | DX-1..DX-9 dark corpora complete and **all fail closed** (M8-12 aggregate) | EV-10-X required |
| CR-G3 | I-1 (replay-through-platform) and I-2 (gate-through-distribution) chains demonstrated | M8-7 / M8-1 anchors |
| CR-G4 | O-3 absence-of-persistence corpus complete | M8-3/M8-6 anchor |
| CR-G5 | SP-3 posture evidenced: every package provenance record names gate result + Register Revision identity | D-2 §4 |
| CR-G6 | SP-4 posture evidenced: non-assessment marker present in demonstrated record formats; DX-6 exercised | D-5 §6 |
| CR-G7 | Recommended corpora (I-3, I-4, I-5, per-role G-4, HN registry refresh) produced or their absence carried as recorded findings | EV-10 recommended set |
| CR-G8 | M8-10 recorded as **NOT VALIDATED** — readiness only | Implemented ≠ Validated |

Recommended-item absences are recorded findings, not certification
blockers, unless the Authority determines otherwise at :10:5 review.

## 4. CP-4 continuity

- The :10:5 certification estate **re-demonstrates CP4-C1..CP4-C8 on the
  platform plane** (:10:0 D-8 §5 posture, carried unchanged).
- No new certification family exists; **CP-5 DOES NOT EXIST** (E-12).
- The certified capability estates (`ecos/understanding`, `ecos/reeval`,
  `ecos/lifecycle`) and their EV-9 evidence are **consumed, never
  modified** (PB-1, PB-11): EV-10 is a distinct, non-merging class
  family.
- Certification claims attach **only to artefacts whose provenance
  satisfies RT-4..RT-6** (SP-3): a claim on an unverifiable artefact is
  impossible by construction.

## 5. Validation readiness posture

- VT-10-1..VT-10-8 are fully grounded in :10:2-specified surfaces (D-6
  §3): independent validators can perform review **without additional
  assembly work** (SC-4 posture carried from :10:6 precedent).
- M8-10 is the model's Implemented-vs-Validated gate: **M-8 remains
  UNACHIEVED until :10:V-01 succeeds** — the same discipline that
  governed M-7 (F:9 AD-6/AD-8 precedent).
- Known-assurance limitation carried: digest-depth (presence +
  recomputation match demonstrated; deep verification remains future
  assurance scope, FCQR-9-01 lineage). The platform estate inherits this
  limitation; it shall be recorded in the :10:5 certification estate.

## 6. Namespace posture

No namespace registration is made by :10:2. **`ecos/platform` remains a
candidate**, to be evidenced at :10:4/:10:5 under the established
registration doctrine (exists / tested / demonstrated / integrated /
stable identity surface) — exactly as `ecos/reeval` and `ecos/lifecycle`
proceeded in F:9.

## 7. Exclusions

- Assembles no certification estate (that is :10:5 work).
- Produces no evidence (that is :10:3/:10:4 work).
- Modifies no doctrine, no M-6/M-7, no CP-4 conclusion, no namespace.

*End of D-7.*
