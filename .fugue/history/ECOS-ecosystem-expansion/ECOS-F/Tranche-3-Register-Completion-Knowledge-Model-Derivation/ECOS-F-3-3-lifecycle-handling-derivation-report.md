# ECOS-F:3:3
# D-2 — Lifecycle-Handling Derivation Report

## Status

Execution Deliverable — Derivation Evidence

## Work Unit

```text
ECOS-F:3:3
F-C Lifecycle & Preservation Cohort Derivation
```

## Scope Of This Report

Handling-semantics evidence for the Phase 1 lifecycle surface:

```text
CCR-STAGE-15   FC-LIFECYCLE-STATE-RECORDS
CCR-STAGE-16   FC-DARK-TIER-DELETION-RECORDS
```

D-1 (lifecycle-state report) carries the field and invariant tables.
This report records the **handling semantics** — how these record
classes are created, persisted, retained, exempted and bounded — as
derived from the owning record's handling determinations. The commission
names CCR-STAGE-16 "FC-LIFECYCLE-HANDLING-RECORDS"; the accepted
ECOS-F:3:1 inventory maps CCR-STAGE-16 to register class
FC-DARK-TIER-DELETION-RECORDS (disclosed in D-1). The handling surface
of both Phase 1 classes is recorded here.

---

# Handling Semantics — FC-LIFECYCLE-STATE-RECORDS (CCR-STAGE-15)

## Persistence Grade And Retention

```text
Grade:        retained-operational (ADR-0136 D-3 lifecycle-records row)
Retention:    estate retention policy
Never:        ephemeral (D-3 closing rule — no default path leads to
              ephemeral; no governance record is ever ephemeral)
```

D-3 L601-605: lifecycle act records "persist as governance records of
the acts themselves (the R-2 pattern, ADR-0129)". D-11 grounds the
recorded posture: operational transitions (Ageing, Decaying, tier
migration) "remain fully recorded where the estate's policy records
them"; governance-bound transitions (Archive, Delete) "persist as
governance records of the acts". Handling consequence: the record
class is a record **of observed acts and observed states** — the estate's
policy determines whether Ageing/Decaying observations are recorded, and
when recorded, they persist under estate retention policy.

## Creation And Act Discipline

- A lifecycle state record is created by lifecycle **observation** — the
  recording of a subject's stage and the signals observed. The record is
  never created by a transition mechanism: transitions are performed by
  their own ratified actors (review outcomes under ADR-0136 D-1; tier
  migration under D-2; governance-authorised Archive/Delete under D-11).
- The R-2 input/outcome binding (ADR-0129, adopted by ADR-0136 D-3's
  lifecycle-records row and D-8's restored-record trail) is the pattern:
  what was observed, of what subject, at what time, bound as one record.
- Governance-bound act outcomes (Archive, Delete) that involve the
  subject produce their own governance records (D-4 review records;
  D-9 deletion records); the lifecycle state record observes the
  resulting stage and never substitutes for those act records.

## Exemption And Boundary Handling

- Governance records are **never subjects**: no lifecycle state record
  may observe, age, decay or archive a Trust Posture Record, Alignment
  Record, event history, review record, audit trail, the Bridge Lattice
  Agreement or any bridge record class (D-1 exemption, L418-431; D-4).
- Engram handling is dual-plane: IA-08 owns Engram lifecycle state
  (dormancy, hydration, materialisation, pruning); ADR-0136 owns the
  knowledge-lifecycle observation of Engrams. A lifecycle state record
  observing an FA-ENGRAM subject records a knowledge-lifecycle stage
  only; it never records, infers or implies an IA-08 plane state
  (ACA-09 D-8 crosswalk). No state in one machine is a state in the
  other.
- The six structural negations are handling boundaries: the record
  handling never converts an observation into a Fact Status change, a
  governance decision, an acceptance act, a visibility outcome, a trust
  signal or discovery behaviour (D-1, structural).

## Recovery Handling

Recovery of lifecycle state records restores them **as recorded**
(ADR-0136 D-8 "recorded lifecycle" row, L911-913): "a restored artefact
resumes the lifecycle state its records record". No recovery mechanism
re-derives dormancy or lifecycle state (the never-recomputes list, D-8
L921-949). The record class is therefore recovery-restorable recorded
state, and its restoration binds to the restored act trail (R-2).

---

# Handling Semantics — FC-DARK-TIER-DELETION-RECORDS (CCR-STAGE-16)

## Persistence Grade And Retention

```text
Grade:        full — contract-grade (ADR-0136 D-3 deletion records row)
Retention:    dark-tier retention duration is recorded estate policy
              (F12-OQ3 resolved policy-determined, D-9 L1017-1025)
Disposal:     governance act only — never storage-side, never
              enforcement-side without the governance act behind it
```

D-3 L579 classifies deletion records in the contract-grade block ("must
persist; lineage reconstructable"). Handling consequence: the dark
record is preservation-mandatory material, outlives the deleted
knowledge ("proof of deletion outlives the deleted knowledge", D-9
Consequences L1370-1372), and its lineage (which act, which authority,
which policy) is reconstructable from the record itself plus its
governance history.

## Creation And Act Discipline

- A dark record is created by, and only by, a completed **governance-
  authorised deletion act** (D-9: deletion "requires explicit governance
  authority (ADR-0124; AB-01) and is never a lifecycle automatic
  (DD-4)"). Deletion without a dark record is prohibited (D-2, D-9).
- The record binds the ratified metadata triple — reason, authority,
  timestamp (F:12.10, transcribed verbatim) — to the deleted artefact's
  identity reference. No content of the deleted artefact is carried
  (D-2 Dark row; AR-3).
- The authority element records the ADR-0124 governance authority that
  performed the act. The record stores an outcome; it exercises no
  authority (D-4 storage-never-promotes, AB-01).

## Retention And Disposal Handling

- Dark records are governance records: "never aged, decayed or pruned by
  storage rules; their disposal is a governance act against recorded
  retention policy" (D-9 L1001-1004).
- Retention duration is deliberately unratified at corpus level —
  policy-determined per estate (F12-OQ3). The derivation adds no
  retention-duration field; the duration lives in estate policy, and
  enforcement of it is ADR-0137 D-10's discipline (CCR-STAGE-23), whose
  dark-tier handling clause (D-10 L1198-1206) binds: dark records are
  "never aged, pruned or expired by storage-side or enforcement-side
  rules, and no enforcement schedule may dispose a dark record without
  the governance act behind it".
- Disposal of a dark record itself produces its own act record (D-10).

## Recovery Handling

Deleted knowledge is never resurrected: "Terminated postures, retired
bridges, withdrawn legs and deleted knowledge (dark records) are never
resurrected by recovery" (ADR-0136 D-8 never-recomputes, L938-940;
ADR-0137 D-5 no-resurrection). The dark record itself persists across
recovery as recorded state, and rehydration never applies to a deleted
artefact — "a dark record is terminal — deleted knowledge has no archive
state to rehydrate from" (ADR-0137 D-7 never-list, L987-992).

---

# Boundary Statement

The handling recorded here implements no runtime: no observation engine,
no transition machinery, no retention enforcement and no deletion
mechanism exists in the lattice. Lifecycle Automation and Recovery
remain TA-01 D-7 exclusions; all nine F-C classes remain
`generation: deferred`. What ECOS-F:3:3 delivers is the field-level
contract surface that future implementation and certification consume —
the handling semantics above are the contract's behavioural boundary,
derived from ratified authority and ratified nowhere else.
