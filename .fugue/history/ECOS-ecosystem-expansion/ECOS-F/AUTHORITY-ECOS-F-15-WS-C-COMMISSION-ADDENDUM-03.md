# AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01 — ADDENDUM-03

**M-C1-2 Initial Working Set Formation**

- **Authority:** ECOS Authority
- **Parent Workstream:** WS-C Perspective Execution Realisation (AUTHORITY-ECOS-F-15-WS-C-COMMISSION-01)
- **Status:** ACTIVE ADDENDUM

---

## 1. Purpose

M-C1-2 is the first behavioural milestone of ECOS-F:15.

M-C1-1 demonstrated that: **A Perspective can execute.**

M-C1-2 must demonstrate: **A Perspective matters.**

Specifically, it shall establish and verify:

**RS-4 — Initial Working Set Formation**

and prove that differing Perspectives may legitimately produce differing:

**Initial Working Sets**

while remaining:

Replayable · Attributable · Explainable · Bounded

and compliant with DG-06, DG-09 and DG-10.

## 2. Scope

Implement:

- Initial Working Set Selection
- Initial Working Set Attribution
- Initial Working Set Replay
- Selection Explanation
- Perspective Selection Influence

This milestone does **not** implement:

- Lens Execution
- Understanding Generation
- Derived Assertion Production
- Confidence Mutation
- Visibility Expansion
- Governance Decisions

## 3. Core Principle

The Authority adopts:

**Perspective influences selection. Perspective does not create truth.**

The working set may change. The underlying record corpus may not.

## 4. Deliverables

- **WS-C-M2-D1** — Initial Working Set Construction Model
- **WS-C-M2-D2** — Working Set Attribution Model
- **WS-C-M2-D3** — Working Set Replay Model
- **WS-C-M2-D4** — Selection Explanation Matrix
- **WS-C-M2-D5** — Perspective Selection Verification Report
- **WS-C-M2-D6** — Initial Working Set Audit Report

## 5. Selection Explanation Matrix

Produce:

**WS-C-M2-D4 — Selection Explanation Matrix**

For every included or excluded item:

| Item | Included? | Perspective Influence | Rule Applied | Explanation |

The goal is that replay can answer:

*Why is this item here? Why is this item absent?*

without external reconstruction.

## 6. Initial Working Set Rules

**IWS-1** — The Initial Working Set is: Perspective-influenced. Not: Perspective-created.

**IWS-2** — All selected items must exist in: The visible corpus — before selection.

**IWS-3** — Perspective execution may: Include · Exclude · Prioritise · Weight — within the admitted corpus.

**IWS-4** — Perspective execution may never: Expand visibility · Create new records · Invent evidence · Create knowledge.

## 7. Acceptance Criteria

- **AC-C1-2-1** — Different Perspectives may produce different working sets.
- **AC-C1-2-2** — Differences are explainable.
- **AC-C1-2-3** — Differences are replayable.
- **AC-C1-2-4** — Differences are attributable.
- **AC-C1-2-5** — Working-set creation respects visibility boundaries.
- **AC-C1-2-6** — Working-set creation respects governance boundaries.
- **AC-C1-2-7** — No Perspective mutates canonical confidence.
- **AC-C1-2-8** — No Perspective creates knowledge.
- **AC-C1-2-9** — No Perspective bypasses DG-09 visibility posture.
- **AC-C1-2-10** — No Perspective bypasses DG-10 runtime boundaries.

## 8. Golden Acceptance Tests

- **RAT-C1-2-G1** — Perspective A and Perspective B produce different valid working sets.
- **RAT-C1-2-G2** — All included items explain their inclusion.
- **RAT-C1-2-G3** — Replaying the same Perspective recreates the working set.
- **RAT-C1-2-G4** — Working-set attribution preserved.
- **RAT-C1-2-G5** — Selection Explanation Matrix reconstructs every selection.

## 9. Dark-Path Tests

- **RAT-C1-2-D1** — Perspective = Explicit None. Pass: Default selection posture disclosed.
- **RAT-C1-2-D2** — Competing Perspectives. Pass: Selection differences explicit.
- **RAT-C1-2-D3** — Empty Working Set. Pass: No fabrication.
- **RAT-C1-2-D4** — Weighting Absent. Pass: Canonical behaviour retained.
- **RAT-C1-2-D5** — Historical Perspective Replay. Pass: Selection reproduced.

## 10. Failure Tests

- **RAT-C1-2-F1** — Perspective expands visibility. Pass: Refused.
- **RAT-C1-2-F2** — Perspective mutates confidence. Pass: Refused.
- **RAT-C1-2-F3** — Perspective creates records. Pass: Refused.
- **RAT-C1-2-F4** — Perspective creates knowledge. Pass: Refused.
- **RAT-C1-2-F5** — Perspective bypasses governance. Pass: Refused.

## 11. Integration Tests

- **RAT-C1-2-I1** — Perspective → Working Set
- **RAT-C1-2-I2** — Perspective → Working Set → Replay
- **RAT-C1-2-I3** — Perspective → Working Set → Attribution
- **RAT-C1-2-I4** — Perspective → Working Set → Future Lens Consumption
- **RAT-C1-2-I5** — Perspective → Working Set → Engram Provenance (provenance only, no Engram creation)

## 12. Verification Checklist

**Behaviour:** Working Set changes · Selection explainable · Selection replayable

**Replay:** Working Set reproduced · Historical selections preserved · No replay fabrication

**Governance:** Visibility boundaries honoured · Runtime boundaries honoured · No authority leakage

**Perspective:** DG-06 honoured · No confidence mutation · No knowledge creation

## 13. Authority Acceptance Gate

M-C1-2 may only be marked **COMPLETE · ACCEPTED** when:

- All Golden tests pass
- All Dark tests pass
- All Failure tests pass
- All Integration tests pass
- All AC-C1-2-* criteria are satisfied

and the implementation demonstrates the first observable behavioural divergence caused by differing Perspectives.

## 14. Authority Intent

This milestone is the first place in ECOS-F:15 where **two Perspectives** should be able to produce **two different outcomes** — without changing:

Truth · Visibility · Confidence · Governance

The Authority expects M-C1-2 to demonstrate the first real behavioural effect of Perspective Execution and therefore mark the beginning of true Understanding Behaviour Realisation.
