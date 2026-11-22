# ECOS-F:5:0 — D-3 Routed Obligation Reconciliation Report

## Status

Submitted for Authority Acceptance Review (Commission S-3; AC-9..AC-13).

Every obligation routed into ECOS-F:5 by previously accepted acts is
reconciled into the tranche execution model with explicit
implementation, work-unit and acceptance destinations. Nothing remains
implicit; nothing is silently inherited or discarded.

## 1. OBS-4:3-C — Sequence-of-ClosedEnumValue Element Membership

```text
Provenance       ECOS-F:4:3 observation; carried to ECOS-F:5 at 4:3
                 acceptance; reaffirmed at 4:4 and 4:5 acceptance
                 (Tranche-4 repository-truth reports; closure-record
                 §successor routing)
Substance        Sequence-of-ClosedEnumValue elements: layer-1
                 validation performs structural checks only; element
                 membership against the closed enum is a meaning
                 question, deferred to layer 2 (ADR-0140 D-5)
Reconciliation   IMPLEMENTATION DESTINATION — engine semantics
                 within INV-B-1 (layer-2 invariant engine): the
                 engine evaluates element membership for
                 Sequence-of-ClosedEnumValue against the closed-enum
                 corpus as registered.
                 WORK-UNIT DESTINATION — ECOS-F:5:1.
                 ACCEPTANCE DESTINATION — CP-2 C-1 (behaviour
                 realisation completeness) and C-2 (semantic
                 evaluation correctness); M3-3.
Dual routing     OBS-4:4-C is the same item re-routed at 4:4; the
                 two routings reconcile into a single implementation
                 obligation (below). No separate treatment.
```

## 2. OBS-4:4-C — Same Item, Second Routing

```text
Provenance       ECOS-F:4:4 observation; acceptance-routed to
                 ECOS-F:5
Substance        identical to OBS-4:3-C
Reconciliation   merged with OBS-4:3-C into ONE implementation
                 obligation: Sequence-of-ClosedEnumValue element-
                 membership evaluation at layer 2 (INV-B-1 scope).
                 Work-unit destination ECOS-F:5:1; acceptance via
                 CP-2 C-1/C-2 and M3-3. The reconciliation is
                 explicit so neither routing can be read as a
                 distinct unimplemented obligation.
```

## 3. TemporalInstant Bare-Shape Enforcement

```text
Provenance       ECOS-F:4:1 repository-truth report §6 item 1:
                 "validator performs a bare shape check only;
                 ISO-8601 format enforcement is deferred to ECOS-F:5
                 per ADR-0140 D-5 layer-1 scope. Destination
                 recorded." Carried through 4:5 unchanged.
Substance        layer-1 validates TemporalInstant shape only;
                 ISO-8601 format correctness is a meaning question
                 belonging to layer 2.
Reconciliation   IMPLEMENTATION DESTINATION — engine semantics
                 within INV-B-1: TemporalInstant bare-shape
                 constraint evaluated at layer 2 (format evaluation
                 per the ratified posture, complementing — never
                 modifying — the layer-1 bare-shape check).
                 WORK-UNIT DESTINATION — ECOS-F:5:1.
                 ACCEPTANCE DESTINATION — CP-2 C-1/C-2; M3-3.
Layer-1 rule     E-9 holds: the layer-1 bare-shape check is not
                 modified, weakened or duplicated by hand; the
                 engine adds evaluation, not validation authority.
```

## 4. X-12 Estate Policy Pack (accepted disposition)

```text
Provenance       ECOS-F:4 OG-4 routed X-12 to ECOS-F:5; the X-12
                 Estate Policy Pack Disposition Review authority act
                 determined: INCLUDED IN ECOS-F:5 SCOPE,
                 destination ECOS-F:5:3 Trust & Visibility
                 Behaviours, disposition ACCEPTED, outstanding
                 dependency REMOVED
Substance        estate vitality, retention and decay policy,
                 consumed by trust and visibility evaluation
                 surfaces
Reconciliation   IMPLEMENTATION DESTINATION — consumption
                 behaviours within INV-X-12, riding the B-6/B-7
                 evaluation surfaces.
                 WORK-UNIT DESTINATION — ECOS-F:5:3 (recorded
                 authoritative destination).
                 ACCEPTANCE DESTINATION — CP-2 C-1 (inventory
                 expanded accordingly per the disposition
                 annotation) and the 5:3 family evidence; governance
                 boundaries per CP-2 C-7.
Position         INV-X-12 in the D-1 inventory; all gates for its
                 execution (OG-1 discharge; 5:1/5:2 dependencies)
                 already satisfied or sequenced.
```

## 5. OBS-V-01-D — Ghost-Identifier Admission Boundary

```text
Provenance       ECOS-F:4:V-01 observation; recorded to ECOS-F:5
                 awareness; adopted by the G-7 amendment (A-3) as
                 the starting posture
Substance        layer-1 may admit structurally-valid but unresolved
                 references ("ghost identifiers"); the admission
                 boundary is recorded, not corrected
Reconciliation   IMPLEMENTATION DESTINATION — none in ECOS-F:5:0
                 (review work unit only, per charter Routed
                 Obligations Register: "design input reviewed at
                 ECOS-F:5:0 before behaviour design").
                 WORK-UNIT DESTINATION — this review (5:0) positions
                 the posture; behavioural interaction is determined
                 during normal 5:1..5:3 execution under the G-7 A-3
                 posture: L1 may admit; L2 may evaluate the
                 condition; no mandated semantic outcome; no
                 unilateral correction.
                 ACCEPTANCE DESTINATION — CP-2 C-1/C-2 evidence must
                 show behaviour surfaces acting consistently with
                 the recorded posture; any future posture change is
                 a Derivation Authority matter (authority act), never
                 ECOS-F:5 execution work.
Review outcome   The review records the posture as the binding
                 design constraint: behaviour engines treat
                 unresolved-but-structurally-valid references as
                 evaluable layer-2 conditions (e.g. semantic
                 evaluation may flag, propose or fail-closed per
                 owning doctrine) and never as grounds to alter
                 layer-1 admission, mutate references, or reclassify
                 register content. No posture change is proposed.
```

## 6. Reconciliation Summary

| Obligation | Implementation destination | Work unit | Acceptance destination |
|---|---|---|---|
| OBS-4:3-C | Engine semantics (INV-B-1) | 5:1 | CP-2 C-1/C-2; M3-3 |
| OBS-4:4-C | Merged with OBS-4:3-C — single obligation | 5:1 | CP-2 C-1/C-2; M3-3 |
| TemporalInstant bare-shape | Engine semantics (INV-B-1) | 5:1 | CP-2 C-1/C-2; M3-3 |
| X-12 Estate Policy Pack | Consumption behaviours (INV-X-12) | 5:3 | CP-2 C-1/C-7; 5:3 family evidence |
| OBS-V-01-D | Posture review (this unit) → design constraint | 5:0 → binds 5:1..5:3 | CP-2 C-1/C-2 consistency evidence |

## 7. Disposition

**Routed Obligation Reconciliation — COMPLETE.** 5/5 routed items
reconciled with explicit destinations; 0 implicit; 0 lapsed (AC-9,
AC-10, AC-11, AC-12, AC-13).
