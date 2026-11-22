# ECOS-F:3:3
# D-1 — Lifecycle-State Derivation Report

## Status

Execution Deliverable — Derivation Evidence

## Work Unit

```text
ECOS-F:3:3
F-C Lifecycle & Preservation Cohort Derivation
```

## Scope Of This Report

Field-level derivation evidence for the mandated Phase 1 classes:

```text
CCR-STAGE-15   FC-LIFECYCLE-STATE-RECORDS
               (critical-path class)

CCR-STAGE-16   FC-DARK-TIER-DELETION-RECORDS
```

Register location:

```text
lattice/contracts/families/fc-lifecycle-preservation.yaml
```

Phase ordering was honoured: S15 was derived and registered before S16,
and no Phase 2 class was derived before Phase 1 completed
(ECOS-F:3:3 mandated order).

---

# CCR-STAGE-15 — FC-LIFECYCLE-STATE-RECORDS

## Owning Record

```text
ADR-0136 — Knowledge Lifecycle and Storage Tiering
chorais/docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md
```

Owning determinations: **D-1** (lifecycle identity — the six-state model,
the nine-signal read-only set, the six structural negations and the
governance-record exemption), **D-4** (governance and authority record
persistence) and **D-11** (lifecycle–governance interaction — governance-bound
transitions and the recorded posture), with the **ACA-09 D-8 crosswalk**
(IA-08 Engram lifecycle plane separation, L1590-1652).

Classification grounding: **D-3** lifecycle-records row (L601-605) —
lifecycle act records "persist as governance records of the acts
themselves (the R-2 pattern, ADR-0129)" under estate retention policy;
**D-11** — operational transitions "remain fully recorded where the
estate's policy records them"; governance-bound transitions (Archive,
Delete) "persist as governance records of the acts". Grade:
**retained-operational**, never ephemeral (D-3 closing rule, L637-644).

## Derived Field Surface (6 fields)

| # | Field | Source locator | Carriage / notes |
|---|-------|----------------|------------------|
| 1 | Id | IR-1 (ADR-0140) | Identifier; single canonical identity. |
| 2 | Subject Artefact | ADR-0136 D-1 applicability (L418-431) | RecordReference, exactly-one; typed [FA-ASSERTION, FA-RELATIONSHIP, FA-COLLECTION, FA-ENGRAM] — the four register classes D-1 names as lifecycle participants; governance records exempt and never subjects (D-1 exemption; D-4). One record observes one subject. |
| 3 | Lifecycle Stage | ADR-0136 D-1 lifecycle model (L334-364; ratified chain L14, L334) | ClosedEnumValue, value-carrying; enum [Active, Ageing, Decaying, Review, Archive, Rehydrate-or-Delete] transcribed verbatim. Observation only — never a transition trigger. |
| 4 | Observed Signals | ADR-0136 D-1 signal set (L367-383) | StructuredRecord, exactly-one; mapping may be empty where no signal is yet observed. Four ratified families: usage (last used, last referenced, last traversed), confidence (ADR-0117), relationship (ADR-0118), governance (supersession, contradiction pressure ADR-0132 read-only, governance status, review age). |
| 5 | Stage Recorded At | ADR-0136 D-1 (review-age signal); D-11 recorded posture | TemporalInstant; lifecycle observation is recorded, never ambient. |
| 6 | Metadata | ADR-0140 D-2 Metadata rule | Metadata, exactly-one; may be empty; operational and carrying only. |

## Derived Invariant Surface (5 invariants)

| # | Invariant | Source |
|---|-----------|--------|
| 1 | Signals are read-only observations — the record never mutates its subject, never evaluates meaning, never triggers a transition | ADR-0136 D-1 signal doctrine ("signals are inputs", L378-383); D-11 |
| 2 | Governance records exempt — never observed, aged, decayed or archived by the lifecycle | ADR-0136 D-1 exemption (L418-431); D-4 |
| 3 | The six structural negations hold — Not A Fact Status Change, Not A Governance Decision, Not An Acceptance Act, Not A Visibility Outcome, Not A Trust Signal, Not Discovery Behaviour | ADR-0136 D-1 negations (L385-416), transcribed verbatim |
| 4 | Engram lifecycle plane separation — IA-08 dormancy/hydration/materialisation is a distinct plane from the ADR-0136 knowledge lifecycle; no shared states; dormancy is not a knowledge-lifecycle state and not a tier | ACA-09 D-8 crosswalk (L1590-1652) |
| 5 | Single canonical identity — exactly one Id field value | IR-1 |

## Derivation Disclosures

- **Signal formality deferred, not silently assumed**: the D-1 signal set
  is deliberately informal pending F12-FC2's future vitality standards
  (ADR-0136 F-5, L1568-1569; monitoring item O-4). The four-family set is
  ratified and transcribed; field structure inside `Observed Signals`
  claims no formality beyond it.
- **Stage as observation, not actor**: the enum is value-carrying
  observation. ADR-0136 places all lifecycle consequence (review
  candidacy; governance-bound Archive/Delete outcomes) outside the
  record; the derivation invents no transition semantics.

---

# CCR-STAGE-16 — FC-DARK-TIER-DELETION-RECORDS

## Owning Record

```text
ADR-0136 — Knowledge Lifecycle and Storage Tiering
chorais/docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md
```

Owning determination: **D-9** (retention, archival and disposal — deletion
exceptional, governance-authorised, dark-recorded; the metadata triple;
dark records are governance records), with **D-2** (Dark tier row,
L461-466; terminality, L509-513) and **D-3** (deletion records row,
L579 — contract-grade).

Classification grounding: **D-3** classifies deletion records as
**contract-grade** ("must persist; lineage reconstructable"). The
derivation therefore transcribes the full metadata surface — no residual
derivation is owed. Grade: **full**.

## Commission Label Mapping (disclosed)

The ECOS-F:3:3 commission's Phase 1 sequence labels CCR-STAGE-16 as
"FC-LIFECYCLE-HANDLING-RECORDS". The accepted ECOS-F:3:1 inventory
(CTR-STAGE audit, ECOS-F-3-1-ccr-stage-inventory) maps CCR-STAGE-16 to
register class **FC-DARK-TIER-DELETION-RECORDS** (owning determination
ADR-0136 D-9), the identity the register has carried since ADR-0140 D-2.
The derivation derives CCR-STAGE-16 under its registered identity; the
commission's label is recorded here as a naming variance with no
derivation consequence — the handling semantics the commission intends
for S15/S16 are carried by the D-2 deliverable (lifecycle-handling
report). No register rename was performed; no silent relapse.

## Derived Field Surface (6 fields)

| # | Field | Source locator | Carriage / notes |
|---|-------|----------------|------------------|
| 1 | Id | IR-1 (ADR-0140) | Identifier; single canonical identity. |
| 2 | Deleted Artefact Reference | ADR-0136 D-2 Dark row (L461-466); AR-3 (L1487-1493) | RecordReference, exactly-one; typed [FA-ASSERTION, FA-RELATIONSHIP, FA-COLLECTION, FA-ENGRAM]. Identity only — the Dark Tier holds deletion metadata, not deleted knowledge; no content or recoverable copy is carried. Terminal — no archive state to rehydrate from (ADR-0137 D-7). |
| 3 | Deletion Reason | ADR-0136 D-9 (L995-999); D-2 (L461-463); F:12.10 | Text, exactly-one — first element of the ratified metadata triple (reason, authority, timestamp), transcribed verbatim. |
| 4 | Deletion Authority | ADR-0136 D-9 (L988-993); DD-4 (L234-237); ADR-0124 (AB-01) | StructuredRecord, exactly-one — the governance authority under which the deletion act was performed. Deletion is never lifecycle-automatic (DD-4); authority structure follows the ADR-0124 model; formal RBAC/policy mechanics deferred to GOV (F7-OQ3). |
| 5 | Deletion Timestamp | ADR-0136 D-9 (L995-999); F:12.10 | TemporalInstant, exactly-one — third element of the metadata triple. |
| 6 | Metadata | ADR-0140 D-2 Metadata rule | Metadata, exactly-one; may be empty; operational and carrying only. |

## Derived Invariant Surface (4 invariants)

| # | Invariant | Source |
|---|-----------|--------|
| 1 | Proof of deletion, not deleted knowledge — no content or recoverable copy of the deleted artefact is carried | ADR-0136 D-2 Dark row; AR-3 ("deletion that can be silently undone was never deletion") |
| 2 | Dark records are governance records — never aged, decayed or pruned by storage rules; disposal is a governance act against recorded retention policy | ADR-0136 D-9 (L1001-1004); F12-OQ3 resolved policy-determined (L1017-1025) |
| 3 | Terminality — deletion without a dark-tier record is prohibited; the dark record is the only deletion record; deleted knowledge is never resurrected by recovery and has no archive state to rehydrate from | ADR-0136 D-2 (L509-513); D-9; ADR-0137 D-5 (no resurrection); D-7 |
| 4 | Single canonical identity — exactly one Id field value | IR-1 |

## Derivation Disclosures

- **No dark-record class expansion**: ADR-0136 D-9 fixes the metadata
  triple exactly; the derivation adds no retention-duration field
  (retention duration is estate policy, F12-OQ3 policy-determined) and no
  lifecycle fields (dark records are exempt from the knowledge lifecycle,
  D-1).
- **Authority as record, not mechanism**: `Deletion Authority` records
  the governance authority of the completed act; it exercises no
  authority and creates none (ADR-0124 AB-01; ADR-0136 D-4 storage-never
  rules).

---

# Cohort Outcome (D-1 Scope)

```text
CCR-STAGE-15  DERIVED  retained-operational  6 fields   5 invariants
CCR-STAGE-16  DERIVED  full                 6 fields   4 invariants
```

Both classes registered as `field-level-derived`, `generation: deferred`
(standing TA-01 D-7/D-8 exclusions preserved), `staging_ref` retained,
`field_derivation: complete`. The critical-path class **CCR-STAGE-15** is
discharged (ECOS-F:3:3 SC-4).

Every field and invariant in this report is present verbatim in the
register at `lattice/contracts/families/fc-lifecycle-preservation.yaml`
and carries its source locator in the register entry itself.
