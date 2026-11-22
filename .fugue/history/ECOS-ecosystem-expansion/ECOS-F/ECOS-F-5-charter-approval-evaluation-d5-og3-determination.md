# ECOS-F:5:A-01 Charter Approval Evaluation — D-5
# OG-3 Determination — B-2 Tranche Overlap Reconciliation

## Status

Produced under the ECOS-F:5:A-01 Charter Approval Evaluation
commission. This deliverable executes the designated OG-3
confirmation activity (AE-5). The determination below is the review
determination submitted for Authority adoption at the approval
determination act; adoption remains an Authority act.

---

## The Overlap (verified genuine)

The ratified planning record assigns work package B-2 to two tranches:

```text
P-01 D-5 tranche table:
  ECOS-F:5 scope column:  "B-1..B-7, B-12; G-7 posture amendment"
  ECOS-F:7 scope column:  "B-2, B-11, R-6; G-3 (record-status grant)
                           precondition"

P-01 D-5 objective lines:
  ECOS-F:5  "Make recorded semantics executable: layer-2 invariants +
             family behaviours"
  ECOS-F:7  "Knowledge Execution & Determinations — Fact-status
             behaviour, evolution pipeline, mesh re-evaluation"

P-01 D-6 roadmap (verified verbatim):
  M-3 (end F:5):  "...family behaviours (fact status, relationships,
                   collections, lifecycle states, trust, visibility)"
  M-5 (end F:7):  "knowledge evolves"
```

B-2 (fact-status ladder behaviour: challenge/review/promotion/
demotion, ADR-0117, "engines propose, governance decides") therefore
appears in both the F:5 and F:7 scope columns of the ratified record.
This is the overlap the redraft flagged for confirmation (charter
Routed Obligations Register flag; Governance Note N-5; OG-3).

## The Proposed Reconciliation

```text
Ladder evaluation semantics          →  ECOS-F:5  (under M-3)
Evolution-pipeline consumption and
mesh re-evaluation of ladder
outcomes                             →  ECOS-F:7  (gated G-6)
```

## Assessment

**The reconciliation is coherent with every ratified surface:**

1. **M-3 requires it.** The M-3 verbatim core names "fact status"
   among the F:5 family behaviours. F:5 cannot achieve M-3 without
   executing ladder evaluation semantics. Excluding B-2 from F:5
   would contradict the ratified milestone.

2. **F:7's identity requires the split.** F:7 is "Knowledge Execution
   & Determinations" with acceptance "Status-evolution behaviour with
   governance boundary respected; evolution candidate flows tested"
   and milestone M-5 "knowledge evolves". Its work is the evolution
   pipeline and mesh re-evaluation that *consume* ladder outcomes —
   flows that depend on F:5 (evaluation exists) and F:6 (query/discovery
   substrate), per the ratified dependency table.

3. **No duplication.** Under the reconciliation, the ladder's
   evaluation behaviour (proposing status transitions per ADR-0117
   doctrine) is built once in F:5; F:7 builds the determination and
   evolution flows over it. The governance boundary is identical in
   both tranches: engines propose, governance decides — F:5 grants no
   governance outcome; F:7's status-evolution behaviour respects the
   same boundary at execution level.

4. **Gate alignment.** F:7's evolution flows carry the record-status
   grant gate (P-02 table G-3; the historic record's ACA-08 gap
   numbering — reconciled by charter N-4) and G-6 (ADR-C07) gates
   parts of B-11. Neither gate touches F:5 scope. The reconciliation
   therefore leaves F:5 ungated by gates that belong downstream —
   correct gate discipline.

5. **Residual roadmap wording.** With the reconciliation adopted, the
   B-2 entry in the F:7 scope column is read as *consumption of
   B-2's ladder outcomes within evolution flows*, not independent
   re-implementation. The residual two-column wording is prose
   divergence in the ratified record, resolved by recorded
   reconciliation rather than record rewriting — consistent with the
   established discipline for ratified-record prose divergence
   (cf. the IC2-3 handling of plural wording).

## Determination

```text
OG-3 — B-2 Tranche Overlap Reconciliation: ACCEPTED

Ladder evaluation semantics  → ECOS-F:5 (under M-3)
Evolution-pipeline consumption and
mesh re-evaluation           → ECOS-F:7 (gated G-6; record-status
                                grant per P-02 gate table)
```

Submitted for Authority adoption at the ECOS-F:5 Charter Approval
Determination. Upon adoption, charter flag N-5 and the OG-3
precondition are discharged by that act.

## End Of D-5
