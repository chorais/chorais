# ECOS-F:5:0 — D-7 Execution Readiness Crosswalk

## Status

Submitted for Authority Acceptance Review (AC-22, AC-16).

The crosswalk connects commission scope → deliverables → acceptance
criteria → future work-unit destinations → binding design inputs.

## 1. Scope → Deliverable → Acceptance Criteria

| Commission scope | Deliverable | Acceptance criteria satisfied |
|---|---|---|
| S-1 Behaviour Inventory Derivation | D-1 | AC-1, AC-2, AC-3, AC-4 |
| S-2 Layer-2 Framework Definition | D-2 | AC-5, AC-6, AC-7, AC-8 |
| S-3 Routed Obligation Reconciliation | D-3 | AC-9, AC-10, AC-11, AC-12, AC-13 |
| S-4 Observation & Design-Input Review | D-4 | AC-16 (future destinations), feeds AC-22 |
| S-5 Corpus Extension Strategy | D-5 | AC-15 |
| S-6 Certification Preparation | D-6 | AC-14 |
| — (cross-cutting) | D-7 | AC-22 |
| — (cross-cutting) | D-8 | AC-23, AC-24 |

Governance constraints verified across all deliverables: AC-17/AC-21
(no implementation performed — lattice untouched; no semantic engine
exists); AC-18 (no authority boundary violated — D-2 §6 compatibility
table; G-7 amendment respected); AC-19 (no standing pause impacted —
all thirteen remain unlifted; nothing in 5:0 touches pause-gated
surfaces); AC-20 (no layer-1 authority modified — Register Revision 11
untouched; no generated surface touched).

## 2. Work-Unit Destination Map (AC-16)

| Future work unit | Authorised subject (charter R-6) | Consumes from 5:0 | Separate commission required |
|---|---|---|---|
| ECOS-F:5:1 | Layer-2 Invariant Engine (B-1; routed items OBS-4:3-C/4:4-C/TemporalInstant; B-12 adoption) | INV-B-1/INV-B-12; D-2 framework; D-3 §1–3/§5; D-5 machinery constraints; C-9 test discipline if gen/store touched | YES |
| ECOS-F:5:2 | Knowledge-Object Family Behaviours (B-2..B-5) | INV-B-2..B-5; D-1 owning-ADR lineage; D-4 design inputs (RA-1..RA-3); engine from 5:1 | YES |
| ECOS-F:5:3 | Trust & Visibility Behaviours (B-6/B-7; X-12 INCLUDED) | INV-B-6/B-7/INV-X-12; D-2 doctrine boundaries; X-12 disposition (recorded act) | YES |
| ECOS-F:5:4 | Behaviour Corpus Expansion & Conformance | D-5 strategy in full; suites from 5:1..5:3 | YES |
| ECOS-F:5:5 | CP-2 Certification & Closing Truth Inspection | D-6 preparation in full; all prior evidence | YES |

Dependency sequencing is unchanged from the charter (5:0 → 5:1 → 5:2
→ 5:3 → 5:4 → 5:5; 5:3 also depends on 5:1 and 5:2). Serial
commissioning governs every unit (P-CON-02); this work unit
commissioned none of them.

## 3. Design-Input Binding Map

| Design input | Binds | Work units |
|---|---|---|
| OBS-V-01-A (RA-1 constraint: per-component evaluation; untyped cross-component flows) | relationship/collection semantics; multi-hop evaluation | 5:1, 5:2, 5:3 |
| OBS-V-01-B (RA-2 scope input: untyped references designed against recorded posture) | reference evaluation; relationship edges; collection sets | 5:1, 5:2 |
| OBS-V-01-C (RA-3 assumption: effective multiplicity) | reference-cardinality evaluation | 5:1, 5:2 |
| OBS-V-01-D (admission-boundary posture; G-7 A-3) | evaluation of unresolved references; no layer-1 alteration | 5:1, 5:2, 5:3 |
| OBS-V-01-F / SI-4 (Constraint C-9 test discipline) | direct tests where gen/store internals are touched | any unit touching them (expected: 5:1, possibly 5:4) |

## 4. Readiness Statement

With D-1..D-6 submitted, the tranche possesses: an authoritative
behaviour inventory (execution baseline), a defined layer-2 framework
(implementation blueprint under ADR-0140 D-5 + G-7), reconciled routed
obligations (zero implicit), catalogued design inputs (zero silent),
a corpus-extension strategy preserving CP-1 discipline, and a complete
CP-2 preparation map. ECOS-F:5:1 is commissionable.

## 5. Disposition

**Execution Readiness Crosswalk — COMPLETE.**
