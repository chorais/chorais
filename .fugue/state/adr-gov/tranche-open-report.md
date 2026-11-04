# ADR-GOV-T4 Tranche Open Report

Date: 2026-11-03
Action: Inter-tranche → active-tranche transition for ADR-GOV-T4 (Programme Governance Evidence Acquisition), executed under the ADR-GOV-T4 Opening Commission (Status: Authorised) via fugue-tranche-open.

---

## 1. Summary of the Transition

ADR-GOV-T3 closed 2026-11-03 (ADR-GOV-T3-CLOSURE-01), leaving ADR-GOV in OPEN / INTER-TRANCHE with the successor recommendation ADR-GOV-0106 REQUIRE ADDITIONAL EVIDENCE. The programme authority issued the ADR-GOV-T4 Opening Commission (Action Type: Evidence Acquisition; Status: Authorised), establishing ADR-GOV-T4 to expand the programme-governance evidence population — programme behaviour, between-cycle behaviour, closure behaviour, carry-forward behaviour, successor behaviour, deferred governance territory — and reassess 0106 readiness at a future decision gate (DG-04/DG-05) without assuming any outcome.

The opening was executed: preconditions verified (all MET), T4 working state created, DECOR generated and promoted, opening records promoted, T4-D1…D3 completed at opening, working state updated (active-tranche marker, tranche map, staged DECOR, open report), results directory created.

## 2. Evidence Sources Examined (priority-ordered)

1. ADR-GOV-T4 Opening Commission (user-issued, this session) — tranche identity, mandate, objectives TO-18…TO-22, gates DG-04/DG-05, deliverables, non-goals; verbatim A2 grant
2. `.fugue/history/governance/ADR-GOV/ADR-GOV-T3/ADR-GOV-T3-CLOSURE-01.md` — predecessor closure evidence (§Closure Determination, §Governance Effect, §Carry-Forward Record CF-A…CF-F, §Successor Recommendation)
3. `.fugue/history/governance/ADR-GOV/ADR-GOV-T3/ADR-GOV-T3-Reconciliation-Report.md` and `ADR-GOV-T3-Closure-Assessment.md` — reconciliation/closure outcomes (READY FOR CLOSURE WITH CARRY-FORWARDS)
4. `.fugue/history/governance/ADR-GOV/ADR-GOV-programme-record.md` §14 + `ADR-GOV-charter.md` §5/§7 — programme state and domains
5. `.fugue/history/governance/FM-M4/FM-M4-D11-AUTHORITY-01.md` §6 — 0106 CONDITIONALLY APPROVED (L285–286, conditions from L288; verified fresh at T3 ratification)
6. `.fugue/state/adr-gov/tranche-map.md` §3 T-4 expectation; `.fugue/state/adr-gov/active-tranche.md` (pre-opening Status: CLOSED)
7. `.fugue/history/governance/ADR-GOV/ADR-GOV-T3/ADR-GOV-T3-Authority-and-Programme-Evidence-Assessment.md` §2–§3 — AB/PB baseline inventories consumed as T4-D3 starting point
8. Governance core (`fugue-governance` v1.5) and `fugue-tranche-open` v1.6 skill contract

## 3. Charter Provenance

TIER-3 — user-supplied ADR-GOV-T4 Opening Commission. No successor charter exists in ADR-GOV-T3 records (verified by directory listing); the promoted opening record (session log) serves as charter-of-record. Corroborated by tranche-map §3 T-4 expectation (refined to evidence-first — consistent refinement, not a contradiction), T3-CLOSURE-01 §Successor Recommendation, and FM-M4-D11 §6 conditional approval. Lifecycle gap noted per skill: the predecessor closed without leaving a successor charter (consistent with programme-wide commission-driven practice).

## 4. Preconditions Disposition (five-state)

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| P1 | Predecessor T3 closed and reconciled | MET | T3-CLOSURE-01 §Closure Determination, §Governance Effect; T3 reconciliation/closure assessment outcomes |
| P2 | Programme open with independent domains | MET | Programme record §14; Charter §7 |
| P3 | 0106 conditionally approved, commission authorised | MET | FM-M4-D11-AUTHORITY-01 §6 (L285–286/L288); T4 Opening Commission Status: Authorised |
| P4 | Evidence population physically present | MET | Corpus 0101–0105 + authority acts across T1/T2/T3; full lifecycle chains; three closure acts; 39 active OQs; FM-M4 set |
| P5 | No active tranche | MET | active-tranche.md recorded Status: CLOSED (T3) pre-opening |
| P6 | Working-state domain exclusive | MET | Charter §7; Programme Opening Commission State Governance |
| P7 | Startup state present and current | MET (by substitution) | Global startup-report session-scoped and absent; programme-local equivalents present and current — documented substitution (same as T3 P7) |

7 MET / 0 resolved-by-decision / 0 accepted-unknown. No A3 decisions required; the Phase 2.5 queue was empty.

## 5. Authority Grants (verbatim)

- **A1 pause lifts:** none required — no standing pause names ADR-GOV-T4 or tranche-opening in ADR-GOV.
- **A2 opening authorisation:** "ADR-GOV-T4 Opening Commission — Programme: ADR-GOV. Tranche: ADR-GOV-T4. Action Type: Evidence Acquisition. Status: Authorised. … T4 exists to expand the programme-governance evidence population. T4 does not assume: ADR-GOV-0106 readiness / drafting / evaluation / adoption. … ADR-GOV STATUS = OPEN, STATE = INTER-TRANCHE; ADR-GOV-T4 STATUS = ACTIVE. Primary Objective: Acquire Additional Evidence For ADR-GOV-0106." — programme authority (user), 2026-11-03.
- **A3 precondition decisions:** none required — all preconditions MET with documentary evidence.

## 6. Contradictions Surfaced

None detected. Lineage is consistent across the commission, tranche map §3 T-4 expectation (refined, refinement recorded in DECOR §2 and tranche map §3), T3-CLOSURE-01 successor recommendation, and FM-M4-D11 §6 conditional approval. Predecessor closure evidence is unambiguous.

## 7. Confidence Score

**50 (LOW)** — explicit predecessor closure (+15), verbatim A2 grant (+10), all entry preconditions MET with locators (+15), consistent lineage (+10), programme state agrees with repository signals (+10), TIER-3 provenance no charter bonus (−10). Per the Governance Core decoupling rule, the LOW band reflects provenance modesty, not unlawful state — no hard-stop condition fired.

## 8. Artefacts Created

Working state (`.fugue/state/adr-gov/`):

- `active-tranche.md` — T4 ACTIVE marker (supersedes T3 CLOSED marker)
- `tranche-decor.md` — staged copy pointing to the promoted DECOR
- `tranche-map.md` — T4 row `[>] OPENED`; refinement note added under §3 T-4
- `tranche-open-report.md` — this report

Programme records (`.fugue/history/governance/ADR-GOV/ADR-GOV-T4/`):

- `session-log.md` — opening record (charter-of-record, TIER-3)
- `DECOR.md` — DECOR-ADR-GOV.T4
- `TRANCHE_OPEN_SUMMARY.md` — executive summary (FM-M1, informational, non-authoritative)
- `ADR-GOV-T4-programme-record.md` — T4-D1, COMPLETE at opening
- `ADR-GOV-T4-shared-understanding.md` — T4-D2, COMPLETE at opening
- `ADR-GOV-T4-evidence-baseline.md` — T4-D3, COMPLETE at opening

Results: `tests/results/ADR-GOV/ADR-GOV-T4/` created (empty).

Programme record (programme level): `ADR-GOV-programme-record.md` Opening Declaration updated to the T4 state (T3 CLOSED, T4 ACTIVE, corpus 0101–0105, 39 ACTIVE).

No other tranche's records were touched. FM-M4 and ECOS untouched.

## 9. Uncertainty Classification

```text
Programme state:      KNOWN
Predecessor closure:  KNOWN (T3-CLOSURE-01)
Tranche identity:     KNOWN (user-supplied commission)
Charter provenance:   TIER-3
Preconditions:        KNOWN (all MET; P7 documented substitution)
Authority:            KNOWN (verbatim A2; A1/A3 none required)
DECOR routing:        INFERRED (T3-CLOSURE-01 §Carry-Forward Record + commission)
```

---

End of Tranche Open Report — ADR-GOV-T4