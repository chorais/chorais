# ECOS-F:3:5
# D-1 — Discovery & Exchange Derivation Report

## Status

Execution Deliverable — Derivation Evidence

## Work Unit

```text
ECOS-F:3:5
F-D Discovery & Exchange + F-E Observation & Health Cohort Derivation
```

## Scope Of This Report

Field-level derivation evidence for the six F-D cohort classes:

```text
CCR-STAGE-24   FD-DISCOVERY-RESULT-RECORDS
CCR-STAGE-25   FD-DISCOVERY-CONTEXT-RECORDS
CCR-STAGE-26   FD-RANKING-SELECTION-RECORDS
CCR-STAGE-27   FD-DISTRIBUTED-DISCOVERY-RECORDS
CCR-STAGE-28   FD-EXCHANGE-RECORDS
CCR-STAGE-29   FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS
```

Register location:

```text
lattice/contracts/families/fd-discovery-exchange.yaml
```

---

# Derivation Order

The commission mandates no derivation order; the recorded order follows the
accepted ECOS-F:3:1 dependency model (ADR dependency flow 0126 → 0127 →
0128 → 0129 → 0130 → 0132):

```text
CCR-STAGE-24 (ADR-0126)
    ↓
CCR-STAGE-25 (ADR-0127)
    ↓
CCR-STAGE-26 (ADR-0128)
    ↓
CCR-STAGE-27 (ADR-0129)
    ↓
CCR-STAGE-28 (ADR-0130)
    ↓
CCR-STAGE-29 (ADR-0132)
```

No class was accepted ahead of its dependency chain; all six were derived
and promoted in the recorded order.

---

# Per-Class Evidence

## CCR-STAGE-24 — FD-DISCOVERY-RESULT-RECORDS (ADR-0126, Discovery)

```text
Grade:            derived-doctrine
Fields:           8   (Id, Request Linkage, Result References,
                       Ranking Strategy, Visibility Context,
                       Materialisation Policy, Expiry, Provenance)
Invariants:       7
Verbatim enums:   1   (materialisation classes [Transient, Session,
                       Persisted, Collection] — ADR-0126 D-3, verbatim)
Typed edges:      2   (Result References → FA knowledge classes;
                       Ranking Strategy → FD-RANKING-SELECTION-RECORDS)
```

Derives from ADR-0126 D-3 result responsibilities with D-2 request
doctrine: identity, request linkage, result references, ranking strategy
by reference, visibility context, materialisation policy, expiry,
provenance and metadata; the closed five-class provenance set; the
fail-closed denial, monotonic narrowing, canonical ordering and read-only
reference disciplines. ADR-0126 transcribes no stored record table; the
grade records that honestly. The discovery request surface has no separate
register class — its target-class binding is recorded-not-enumerated and
serialisation remains a successor concern (disclosed in Request Linkage).

## CCR-STAGE-25 — FD-DISCOVERY-CONTEXT-RECORDS (ADR-0127, Context)

```text
Grade:            full
Fields:           32
Invariants:       8
Verbatim enums:   4   (Structure Class — D-7 six ratified context
                       structures, verbatim; Decay Mode — decay taxonomy,
                       verbatim; Visibility Class — D-6 snapshot visibility
                       classes, verbatim; Reconstructable — snapshot
                       reconstructability taxonomy, verbatim)
Typed edges:      16  (11 intra-class state lineages; Candidate Set and
                       Ranking Strategy Reference to sibling FD classes;
                       Activated Assertions/Relationships/Engrams/
                       Collections to FA knowledge classes)
```

ADR-0127 D-7 transcribes the six context structures verbatim at
responsibility grade (untyped); the `full` grade is applied with the
responsibility-grade, untyped nature disclosed in the classification
basis, and structure attribution recorded per field (ECOS-F:3:5 standard
for the transcription grade). Conditional presence follows the ratified
Structure Class discriminator — conditional fields are recorded
zero-or-more with "may be empty where the record is not a ⟨Structure⟩
structure" value rules.

## CCR-STAGE-26 — FD-RANKING-SELECTION-RECORDS (ADR-0128, Ranking & Selection)

```text
Grade:            full
Fields:           31
Invariants:       8
Verbatim enums:   3   (Structure Class — D-8 four ratified structures,
                       verbatim; Composition Model — D-3 composition modes,
                       verbatim; Subscription State — D-6 four-state
                       subscription lifecycle, verbatim)
Typed edges:      3   (Stage Pipeline and Strategy References intra-class;
                       Result References → FD-DISCOVERY-RESULT-RECORDS)
```

ADR-0128 D-8 transcribes the four ranking/selection structures verbatim
at responsibility grade (untyped); `full` grade with the same disclosure
as S25. The nine delivery-surface names are kept recorded-not-enumerated
(Delivery Expectations) — no closed delivery-state set is ratified and
none was minted. Conditional presence follows the ratified Structure Class
discriminator.

## CCR-STAGE-27 — FD-DISTRIBUTED-DISCOVERY-RECORDS (ADR-0129, Distributed Discovery)

```text
Grade:            derived-doctrine
Fields:           10
Invariants:       8
Verbatim enums:   0
Typed edges:      2   (Candidate Set → FA knowledge classes;
                       Context Linkage → FD-DISCOVERY-CONTEXT-RECORDS)
```

ADR-0129 ratifies the distributed-discovery doctrine (candidate-set
combination, denial records, canonical ordering, completion posture) but
no stored record table. Participation tokens are kept
recorded-not-enumerated (Contributing Node Capability Participation) —
no participation token set is ratified and none was minted. Federation
standing pause preserved in the deferral note.

## CCR-STAGE-28 — FD-EXCHANGE-RECORDS (ADR-0130, Exchange)

```text
Grade:            derived-doctrine
Fields:           12
Invariants:       10
Verbatim enums:   1   (Record Kind — ratified exchange record classes,
                       verbatim)
Typed edges:      1   (Candidate References → FA knowledge classes)
```

ADR-0130 ratifies the exchange doctrine (record kinds, exchange
directives, boundary evaluation, recorded disposition) but no stored
record table. Mesh semantics remain a standing pause (recorded in the
deferral note); no mesh capability was implemented or implied.

## CCR-STAGE-29 — FD-RE-EVALUATION-TRIGGER-AND-OUTCOME-RECORDS (ADR-0132, Re-Evaluation)

```text
Grade:            derived-doctrine
Fields:           10
Invariants:       10
Verbatim enums:   4   (Record Class; Trigger Class — trigger set, verbatim;
                       Review Passes Executed — pass set, verbatim;
                       Outcome Class — outcome taxonomy, verbatim)
Typed edges:      1   (Reassessed Units → FA-ASSERTION)
```

ADR-0132 ratifies closed trigger, negative-condition, pass and outcome
sets with the outcome tuple binding — transcribed verbatim. ACA-10
degraded labels are kept recorded-not-enumerated; no degraded-state
vocabulary was minted. Background Re-Evaluation remains excluded (TA-01
D-7; deferral note preserved).

---

# Cohort Totals (counted from register source)

```text
Classes derived:          6
Fields:                   103
Invariants:               51
Verbatim closed enums:    13
Typed reference fields:   25
Typed targets:            34   — 17 cross-family crystallised
                                    (all FA knowledge classes)
                                 —  5 intra-cohort crystallised
                                    (FD cross-class)
                                 — 12 intra-class self-references
                                    (context state lineage; ranking
                                    pipeline)

F-E source-anchoring edges onto FD surfaces are recorded under D-2.
```

---

# Evidence Quality

```text
Every field cites its owning determination            YES
No field introduced solely through inference          YES
No field introduced solely through architectural
preference                                            YES
Unratified vocabularies minted                        NONE
                                                      (ACA-10 degraded labels,
                                                      participation tokens,
                                                      delivery-state set,
                                                      nine-surface names kept
                                                      recorded-not-enumerated)
Traceability to owning ADR determinations             COMPLETE
```

## End Of Discovery & Exchange Derivation Report
