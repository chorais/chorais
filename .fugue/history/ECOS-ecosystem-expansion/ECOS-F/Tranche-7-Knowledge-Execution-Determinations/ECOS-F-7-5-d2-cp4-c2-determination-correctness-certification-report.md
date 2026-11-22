# ECOS-F:7:5
# D-2 CP4-C2 Determination Correctness — Certification Report

## Status

Execution deliverable of ECOS-F:7:5 "CP-4 Certification" (M-5),
commissioned under Part II of the Combined ECOS-F:7:4 Acceptance
Determination & ECOS-F:7:5 CP-4 Certification Commissioning Authority
Act (fourth Fugue-Fast AF-2 activity). This report certifies CP-4
component **CP4-C2 Determination Correctness** against evidence
executed fresh this session (2026-11-22, session of record) in
`/Users/calum.shaw-mackay/dev/lattice` (read-only in this work unit),
against the final code state. This is a per-component certification
verdict recorded as execution evidence; **the CP-4 certification
determination itself remains the Authority's** — it is requested at the
close of this report, not asserted. Exclusions E-1..E-5 hold: no
tranche closure, no validation execution, no closure determination, no
ECOS-F:9 scope, no ECOS-F:11 scope. All thirteen standing pauses remain
unlifted. Nothing herein is self-accepted.

## Component Definition

CP4-C2 — **Determination Correctness** (ratified at charter approval
CA-F-2): the determination runtime produces correct, mechanically
expressed governance outcomes — positives promote, denials deny with
verbatim reasons, boundaries fail closed — with exact candidate and
governance deltas, across every provider, with the proposal record and
the governance outcome kept strictly distinct.

## Corpus Execution Evidence (fresh, 2026-11-22)

The determination corpus (15 fixtures, 5 seeds incl. the hand-crafted
FF-EVOLUTION-CANDIDATE seed) executed fresh green in this battery,
through the real production executor. Fixture classes:

```text
positives  3   assertion promotion; relationship promotion;
               determination over the hand-crafted FF-EVOLUTION-CANDIDATE
               seed
denials    2   subject/proposal not realised
boundary   1   store-identity collision — ET-1 op persist, empty rule
negatives  9   incl. E-EVIDENCE-SUBJECT-MISMATCH and
               E-ENUM-MEMBERSHIP ladder/outcome
total      15  (index + 15 fixtures + 5 seeds intact)
```

Mechanical expression: every fixture declares `executor
propose|determine` — **Engines Propose / Governance Decides** is
mechanically expressed in the corpus itself, not asserted in narrative.
Each fixture asserts exact `candidate_delta` and `governance_delta`
class-count deltas and verbatim denial reasons; all fixtures were
calibrated against real executor output and none was weakened to pass.

```text
TestDeterminationCorpusEstateIntegrity    PASS (fresh)
TestDeterminationCorpusConformance        PASS (fresh) — exact deltas,
                                          verbatim denial reasons
TestDeterminationCorpusProviderConformance PASS (fresh) — sqlite and
                                          postgres legs
```

## Boundary / ET-1 Evidence (fresh)

The boundary fixture `det-boundary-record-identity-collision` executes
the store-identity collision against the real executor and asserts the
fail-closed boundary: **ET-1 at the store identity level (op persist,
empty rule)** — the colliding determination is denied, the existing
record is never overwritten.

## SD-1 Determination-Verify Cross-Provider (fresh ×3 providers)

SD-1 was executed fresh this session (2026-11-22) across all three
certified providers with determination-verify legs in the chain:

```text
determination-verify per provider
  candidates  5/5 per provider (filesystem, sqlite, postgres)
  governance  3/3 per provider (filesystem, sqlite, postgres)
trust posture stable across restart (see D-3)
```

Counts are this session's fresh re-execution; prior :7:3/:7:4 SD-1
results are provenance only (MR-1).

## Proposal-vs-Outcome Distinction (fresh)

The propose/determine split is verified live, not merely declared:

```text
propose    persists candidate records (candidates 5/5 verified per
           provider)
determine  produces the governance outcome via the executor
           (governance 3/3 verified per provider)
subjects   never mutated by the determination path — subject records
           carry only the stored Evidenced observation; no
           determination writes to subject state
```

## Verdict

**CP4-C2 Determination Correctness: CERTIFIED — PASS**

Positives promote, denials deny with verbatim reasons, the store-identity
boundary fails closed at ET-1, deltas are exact class-count deltas
across all three providers, and the proposal record and governance
outcome remain strictly distinct — all evidenced fresh 2026-11-22.

## MR Compliance Note

MR-1 (no evidence reuse) — satisfied: all evidence executed fresh
2026-11-22 this session. MR-2 (batteries rerun from final code state) —
satisfied. MR-3 (all provider legs executed; PostgreSQL not skipped) —
satisfied. MR-6 (certification fails if any component fails) — no
component failed.

---

This report records the CP4-C2 per-component certification verdict as
execution evidence and is submitted for the **ECOS-F:7:5 Certification
Determination**. The CP-4 certification determination itself remains an
act of the Authority; no self-acceptance occurs; nothing is closed
(E-1..E-5); all thirteen standing pauses remain unlifted.
