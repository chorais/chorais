# ECOS-F:10:5 — D-2: Milestone Certification Assessment

Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:10 — Platform Surfaces
Work Unit: ECOS-F:10:5 · Deliverable: D-2
Executor: Fugue · Status: COMPLETE · M8-1..M8-9, M8-11, M8-12 CERTIFIED (implementation-grade); M8-10 NOT VALIDATED (readiness-only)

> Commission obligation (AUTHORITY-ECOS-F-10-5-COMMISSION-01): "map all
> evidence against M8-1 .. M8-12." Mapping per the ratified four-plane
> model (ECOS-F-10-2-d7 §2) — Evidence → Verification → Certification →
> Validation — with certification claims issued here at assembly grade.

## 1. Milestone certification map

| Condition | Evidence (EV-10) | Verification (:10:4) | **Certification claim (:10:5)** | Validation target |
|---|---|---|---|---|
| M8-1 package exists, reproducible, distributable, gate-passing | G-1; I-2; RT-1..RT-9 | D-1/D-3 corpora | **CERTIFIED** — a deployable platform package exists, reproducibly built (digest-identical across independent builds), gate-passing (REGENERATION GATE PASS, empty diff at `56a7f2f`), provenance-complete | VT-10-5 |
| M8-2 configuration formalised, validated, deny-by-default, provenance-recorded | G-2; O-2; I-4 | D-1 §config; D-4 O-2 | **CERTIFIED** — configuration is schema-formalised, deny-by-default, provenance-recorded; frozen kernel unrepresentable at any schema version | VT-10-4 (config flank) |
| M8-3 secrets defined and validated, absence-of-persistence evidenced | G-5; O-3 | D-1 G-5; D-4 O-3 | **CERTIFIED** — secrets handling validated with redaction, fingerprint refusal and demonstrated absence across all durable record classes | VT-10-3 |
| M8-4 authentication boundaries validated (operator-legitimacy only) | G-4; DX-7 | D-1 G-4; D-2 DX-7 | **CERTIFIED** — authentication = operator legitimacy only across full A-1..A-14, all three roles; no identity semantics | VT-10-6 |
| M8-5 operational controls preserve governance doctrine | DX-4; I-3 | D-2 DX-4; D-3 I-3 | **CERTIFIED** — governance-mintage fail-closed; findings route to Authority only; PB-4/OB-1 held | VT-10-4 |
| M8-6 operational controls preserve trust doctrine | O-3; DX-3; DX-7 | D-4; D-2 DX-3/DX-7 | **CERTIFIED** — trust doctrine preserved across every operator path; secrets never create trust (PB-2); authentication ≠ identity (PB-3) | VT-10-3 + VT-10-6 |
| M8-7 operational controls preserve replay doctrine | I-1; G-6; DX-8 | D-3 I-1; D-1 G-6; D-2 DX-8 | **CERTIFIED** — pinned replay (REQ-9-08) survives the full platform path: packaging → distribution → deployment → restart, digest-invariance spine held | VT-10-2 |
| M8-8 operational controls preserve AppendOnlyLineage and provenance | DX-6; O-4; OPS-10..12 | D-2 DX-6; D-4 O-4 | **CERTIFIED** — no operational event touches capability lineage; SP-4-marked operational records; rollback without capability-state rewrite | VT-10-7 |
| M8-9 deployment without certified-surface bypass | G-3; DX-9 | D-1 G-3; D-2 DX-9 | **CERTIFIED** — every surface need satisfied within the certified estate or routed as a finding; bypass fail-closed; deployment of verified packages only | VT-10-8 flank |
| M8-10 independent validation confirms operational readiness | — | — | **NOT CLAIMABLE — readiness recorded only.** Implemented ≠ Validated gate preserved; only :10:V-01 can convert this condition | **:10:V-01 itself** |
| M8-11 zero grant propagation (**mandatory**) | DX-1; G-2; G-4 | D-2 DX-1; D-5 VT-10-1 | **CERTIFIED** — zero grant propagation demonstrated in aggregate over every surface path (configuration, packaging, distribution, deployment, authentication, secrets, operations, observability); no exceptions | VT-10-1 |
| M8-12 Class-X dark-test estate passes (**mandatory**) | DX-1..DX-9 | D-2 aggregate 9/9 | **CERTIFIED** — the Class-X dark-test estate passes in full: all nine dark corpora fail closed, no exception, waiver or partial treatment | All VT targets' adversarial flank |

## 2. Determination summary

1. **M8-1..M8-9, M8-11, M8-12: CERTIFIED at implementation grade.** Each
   claim rests on accepted :10:4 evidence (AD-2..AD-6) bound to
   provenance-verified artefacts (D-1 §3–§4); no claim extends beyond
   its evidence.
2. **Mandatory conditions hold without exception.** M8-11 (zero grant
   propagation) and M8-12 (9/9 dark corpora fail closed) are satisfied
   as required by AUTHORITY-ECOS-F-10-1-REVIEW-01 AD-11.
3. **M8-10: NOT VALIDATED — readiness only.** M-8 Platform Operational
   Readiness remains **UNACHIEVED** until ECOS-F:10:V-01 completes
   successfully. This preserves the ratified doctrine Implemented ≠
   Validated and mirrors the M-7 discipline of F:9 (AD-6/AD-8
   precedent).
4. **No orphan conditions.** Every M8 condition traces to named
   producing surfaces, evidence classes and validator targets per the
   normative producers table (ECOS-F-10-2-d6 §4); no condition is
   uncertified, and no certification claim exists without a condition.

## 3. Exclusions

- Performs no validation; converts no implementation-grade claim into a
  validated claim.
- Modifies no milestone condition, no acceptance model and no M-8
  wording (ratified unchanged at AUTHORITY-ECOS-F-10-1-REVIEW-01 AD-9).
- Claims no F:12 capability; lifts no pause.

*End of D-2.*
