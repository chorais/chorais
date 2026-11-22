# ECOS-F:3:1 — Derivation Readiness Assessment (D-4)

**Work unit:** ECOS-F:3:1 — Register Audit & Derivation Baseline
**Date:** 2026-11-19
**Machine-readable companion:** `results/ECOS-F-3-1-register-inventory.yaml` (per-class readiness, rationale and rationale_source for all 43 classes)

---

## 1. Classification Scheme

Applied per the commission: **Ready For Derivation / Requires Clarification / Blocked / Superseded / Already Satisfied**. The inventory additionally distinguishes Implemented / Derived / Staged / Deferred / Superseded (ECOS-F:3:1-AC4).

## 2. Readiness Summary

| Readiness | Count | Classes |
|---|---|---|
| Already Satisfied — Implemented & Derived | 1 | FA-ASSERTION (generation active) |
| Already Satisfied — No Derivation Owed | 1 | FABRIC-FF-A (CCR-STAGE-40) |
| Ready For Derivation | 34 | CCR-STAGE-1..32, CCR-STAGE-41, CCR-STAGE-42 |
| Requires Clarification | 7 | CCR-STAGE-33..39 (family F-F) |
| Blocked | 0 | — |
| Superseded | 0 | — |
| **Total** | **43** | 42 staging refs + FA-ASSERTION |

## 3. Rationale Classes

### 3.1 Ready For Derivation (34)

Every class in this band names a ratified responsibility table (or specific determinations) as its `derivation_source`, satisfying the register's mechanical-derivation rule D2-1. Standing pauses (Relationships, Collections, Understanding, Governance Runtime, Mesh, Federation, Recovery, Analytics — TA-01 D-7) are **implementation** pauses recorded in deferral notes; none is a **derivation** blocker, and this tranche's mandate is model derivation only. Rationale and source citations per class are in the YAML inventory.

Notable readiness notes:

- **FA-RELATIONSHIP-AGGREGATE (S2)** — derivation depends on FA-RELATIONSHIP (dependency D1); the six ADR-0139 D-3 responsibilities are enumerated in the register entry.
- **FA-UNDERSTANDING-EVENT (S7)** — co-owned with ADR-0122; remediation F-3 co-citation note gives an explicit derivation hook.
- **FABRIC-FF-B / FF-C (S41/S42)** — ADR-0143 responsibility table; the FF- prefix label collision must be carried into derivation documentation (OBS-2).
- **Determination-level pinning** — several entries cite a whole-ADR table without a determination pin (OBS-3); pinning is recorded at derivation time, not a readiness failure.

### 3.2 Requires Clarification (7 — family F-F)

CCR-STAGE-33..39 cite **architecture records** (IA-07, IA-08, IA-09 §2.4/§13) as their structural source alongside the ACA-09 D-3/D-4/D-5 ratifications. The register's derivation rule D2-1 (`contracts/register.yaml:9-13`) derives fields *mechanically from ratified responsibility tables of the owning ADRs*. The register entries do not name a ratified responsibility table for these classes — the ratified field surface must be located in the owning record or a clarification determination obtained before field-level derivation proceeds.

| Staging ref | Class | Owning determination | Cited structure source |
|---|---|---|---|
| CCR-STAGE-33 | FF-EVOLUTION-STATE | ACA-09 D-3 | IA-07; IA-09 §2.4/§13 |
| CCR-STAGE-34 | FF-EVOLUTION-EVIDENCE | ACA-09 D-3 | IA-07; IA-09 §2.4/§13 |
| CCR-STAGE-35 | FF-EVOLUTION-CANDIDATE | ACA-09 D-3 | IA-07; IA-09 §2.4/§13 |
| CCR-STAGE-36 | FF-MATURITY-EVIDENCE | ACA-09 D-4 | IA-08 (per ACA-07 D-2) |
| CCR-STAGE-37 | FF-MATURITY-CANDIDATE | ACA-09 D-4 | IA-08 |
| CCR-STAGE-38 | FF-DISSONANCE-EVIDENCE | ACA-09 D-5 | IA-08 |
| CCR-STAGE-39 | FF-DISSONANCE-CANDIDATE | ACA-09 D-5 | IA-08 |

**Blocker and destination (AC7/AC8):** blocker = architecture-record-based derivation source with no named ratified field table; destination = clarification step inside the F-F derivation work unit, routed to the owning ACA-09 determinations. Deriving field models from architecture prose without that determination would breach AC23 (no placeholder field models accepted as complete) and the D2-2 anti-elaboration rule.

### 3.3 Already Satisfied

- **FA-ASSERTION** — field-level implemented, generated (types, validator, 11-fixture corpus, docs) and certified through ECOS-F:2. Residual CAND deferrals (OBS-1) live inside the derived class and route to owning CAND records, not to IC-1.
- **FABRIC-FF-A (CCR-STAGE-40)** — the register records `field_derivation: not-applicable`: an identity-discipline class with **no stored record class**; nothing to derive or generate (`post-ratification-fabric.yaml:22-38`). IC-1 discharge therefore requires an **explicit no-derivation-owed determination** for this staging ref, recorded in the derivation sequence — it must never silently lapse (AC2/AC9).

### 3.4 Blocked / Superseded

None. No staged entry records a blocking condition and no entry is marked superseded anywhere in the register or crosswalk.

## 4. IC-1 Transformation Statement

IC-1 (CCR-STAGE-1..42 field-level derivations) is transformed from a broad inherited obligation into a measurable execution plan:

| Disposition required for IC-1 discharge | Count |
|---|---|
| Field-level derivations produced | 34 |
| Clarifications resolved, then derivations produced | 7 |
| Explicit no-derivation-owed determinations recorded | 1 |
| **Total staging refs dispositioned** | **42** |

## 5. Derivation-Quality Posture

All derivations must be contract-capable (tranche classification): typed through the register type vocabulary, constraint-carrying via the enumeration-authority model, and mechanically traceable to owning determinations. No placeholder field models are acceptable (AC23). Weak derivations would recreate the placeholder problem at field level (tranche DECOR risk 1).
