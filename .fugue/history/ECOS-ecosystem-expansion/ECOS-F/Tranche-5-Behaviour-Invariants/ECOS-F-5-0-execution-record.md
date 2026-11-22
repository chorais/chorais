# ECOS-F:5:0 — Execution Record

## Work Unit

ECOS-F:5:0 Layer-2 Framework & Corpus Extension Establishment
(founding execution work unit of ECOS-F:5 Behaviour & Invariants).

## Commission

Recorded verbatim at
`ECOS-F-5-0-commission-authority-act.md` (recorded 2026-11-20).
Commission date 2026-11-20; execution same day.

## Execution Method

Documentation-and-establishment work only, per the commission
(Class: Foundational; Implementation Authority: NONE). Execution
proceeded scope-by-scope (S-1..S-6), each grounded in recorded
authority sources and repository truth:

- Authority sources read: approved ECOS-F:5 charter (charter of
  record, AM-1..AM-3 incorporated); G-7 Layer-2 Validation Posture
  Amendment act; X-12 Estate Policy Pack Disposition Review act;
  Opening Determination act; Charter Approval Determination act;
  P-01 D-4 ratified work-package table; IA-05 implementation-
  architecture record (AC8/AC9); owning ADRs (ADR-0117, 0118, 0119,
  0120, 0124, 0125, 0133, 0134, 0136, 0140); ECOS-F:4:V-01
  determination (observation texts OBS-V-01-A..F).
- Repository truth verified (read-only) in the realised-model
  repository `lattice`: `contracts/register.yaml` (Register Revision
  11, revised 2026-11-19), `contracts/families/` (7 family files),
  `internal/contract/gen/latticecontracts_gen.go`,
  `internal/store/{fs,sqlite,postgres}`,
  `tests/fixtures/generated/` (402 files = 401 fixtures + index),
  `docs/contracts/generated/` (44 files), `cmd/{certify,conformance,
  registergen,restartcheck,lattice}`. Zero writes to `lattice`.

## Work Performed

| Scope | Output |
|---|---|
| S-1 Behaviour inventory | D-1 — 9/9 inventory entries (INV-B-1..B-12, INV-X-12) with owning authority, owning ADR lineage, consuming surfaces, evaluation surface, acceptance evidence requirement, work-unit destination; reconciled to charter scope; 0 fabricated |
| S-2 Layer-2 framework | D-2 — execution responsibilities, per-layer authority boundaries, evaluation boundaries (EB-1..EB-4), persistence interaction (PI-1..PI-4); ADR-0140 D-5 / G-7 compatibility demonstrated |
| S-3 Routed obligations | D-3 — OBS-4:3-C, OBS-4:4-C (merged), TemporalInstant, OBS-V-01-D, X-12: implementation/work-unit/acceptance destinations explicit |
| S-4 Observation review | D-4 — OBS-V-01-A/B/C/F catalogued Identify/Understand/Position/Trace; none resolved or reclassified |
| S-5 Corpus strategy | D-5 — representation, generation, organisation, indexing, certification, tracing; 0-orphans/determinism/traceability/byte-stability preserved |
| S-6 CP-2 preparation | D-6 — all 8 CP-2 components positioned with producing work units; fixture/conformance/restart/provider-equivalence obligations enumerated |
| D-7 | Crosswalk: scope → deliverables → ACs → 5:1..5:5 destinations → design-input bindings |
| D-8 | Completion statement assessed TRUE; 5 evidence-backed recommendations |

## Deliverables Produced

```text
ECOS-F-5-0-commission-authority-act.md              (recorded commission)
ECOS-F-5-0-execution-record.md                      (this record)
ECOS-F-5-0-d1-behaviour-inventory-report.md
ECOS-F-5-0-d2-layer2-framework-definition.md
ECOS-F-5-0-d3-routed-obligation-reconciliation-report.md
ECOS-F-5-0-d4-observation-design-input-assessment.md
ECOS-F-5-0-d5-corpus-extension-strategy.md
ECOS-F-5-0-d6-cp2-preparation-assessment.md
ECOS-F-5-0-d7-execution-readiness-crosswalk.md
ECOS-F-5-0-d8-work-unit-completion-recommendations.md
```

Location: `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-5-Behaviour-Invariants/` — the tranche-local record directory, created at first work-unit records per the ECOS-F:4 precedent.

## Constraints & Exclusions Verification

- C-1 Register Revision 11 authoritative — verified intact; E-8 held.
- C-2/C-3 CP-1 floor / CP-2 target — preparation only; CP-2 not
  executed (AC-17, AC-21).
- C-4 all thirteen standing pauses unlifted — none touched (AC-19).
- C-5 Schema ≠ Governance; C-6 Engines Propose, Governance Decides —
  embedded as binding framework rules (D-2 §§2–3) (AC-18).
- C-7 no implementation authority — none exercised; `lattice`
  read-only (AC-17, AC-20, AC-21).
- Exclusions E-1..E-11 — all held (D-8 §4).

## Observations Generated

None requiring new registration. The review confirmed the inherited
design-input set unchanged (D-4); no new defect, discrepancy or risk
arose during establishment work.

## Disposition

**ECOS-F:5:0 — EXECUTION COMPLETE.** Submitted for Authority
Disposition Review. No self-acceptance occurs; the work unit is not
accepted by this record.

**Disposition annotation (recorded authority act, 2026-11-20):** the
ECOS-F:5:0 Disposition Review authority act
(`ECOS-F-5-0-acceptance-determination-authority-act.md`) has accepted
and closed this work unit: findings 5:0-F-1..F-7 ACCEPTED (D-1..D-6
accepted; Execution Readiness VERIFIED); Exclusions E-1..E-11 HELD;
AC-1..AC-24 PASS; Completion Statement TRUE; **ECOS-F:5:0 — ACCEPTED
& CLOSED**. The Authority adopted recommendation R-2/R-3 posture:
the OBS-V-01-A/B/C/F design-input bindings and the test-discipline
expectation are to be carried explicitly into the ECOS-F:5:1
commission. Next authority activity per the act: ECOS-F:5:1
Commissioning Authority Act (Layer-2 Invariant Engine).
