# HITL-3 Programme Close Checklist

**Execution:** programme-close, 2026-10-14
**Canonical placement:** `.fugue/history/HITL-3/programme-state/closure-checklist.md` (working-state copy at `.fugue/state/programme-close-checklist.md`)
**Predecessor rehearsal:** `.fugue/state/fm-29-validation/programme-close-checklist.md` (FM-29 Validation Activity 3, 2026-10-14) — preserved in place; its blockers B1–B4 were resolved by the completion-authority record (see §Governance below).
**Standing:** archival record of closure verification.

---

## Governance

- [x] **Programme Determine completed** — `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` exists (analysis artefact by standing, L8–14) and was **accepted as the determination-of-record** by the Completion Authority (§3.3, resolving rehearsal blocker B3 / PC-1 and the F7 ambiguity for this programme). Result: COMPLETE WITH ROUTED DEBT (L436–448).
- [x] **Programme Completion Authority recorded** — `completion-authority-record.md` (2026-10-14): **AUTHORISED_COMPLETE_WITH_ROUTED_DEBT**; exactly one outcome; Q1–Q5 answered (resolves rehearsal blocker B1 / PC-2 — that record *is* the completion authority).
- [x] **No active tranche exists** — `.fugue/state/tranche-map.md`: every evidenced batch CLOSED (Batch-P CLOSED 2026-10-13, P-R15, ratified P-R14, disposition CLOSED — not CLOSED WITH RECORDED VARIANCE); `.fugue/state/prior-tranche.md` §Final Disposition: CLOSED; no active-tranche state file exists under `.fugue/state/` (directory listing verified 2026-10-14: only `prior-tranche.md`, `tranche-map.md`, `fm-29-validation/`). PC-3 satisfied.
- [x] **Successor state identified** — ECOS recorded as authorised successor destination (`completion-authority-record.md` §10), consuming `SUCCESSOR_INPUTS.md` §2/§6; DRAFT successor charter raw material, identity TBD BY AUTHORITY (resolves rehearsal blocker B2 / PC-4 at programme level). PC-4 satisfied.
- [x] **Readiness Evaluation exists** — `readiness-determination.md` + `readiness-gap-register.md` + `readiness-authority-brief.md` (FM-29 Validation Activity 2; CONDITIONALLY_READY, confidence 65; decision-support standing recorded in the artefacts themselves).

## Artefacts

Modern programme artefacts are **absent** — expected for a hybrid programme and recorded per the Legacy Programme Rule as the Legacy Programme Governance Gap, **not** as closure defects (`programme-closure-record.md` §2). Each absent artefact has a recorded authoritative substitute:

| Artefact | Present? | Substitute (authoritative, accepted by the Completion Authority §3.3) |
| --- | --- | --- |
| programme-charter.md | NO — Legacy Programme Governance Gap | determination findings: `HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` Part 1 (objective evolution L69–106) |
| programme-completion-model.md | NO — Legacy Programme Governance Gap | determination outcome (Part 7 verdict L436–448) + readiness findings (T1–T8; C1–C6) |
| programme-inputs.md | NO — Legacy Programme Governance Gap | historical tranche lineage (`tranche-map.md`; determination lineage L46–69), successor inputs + routed debt (`Batch-P/SUCCESSOR_INPUTS.md` §2–§6), governance records (FM-29 validation outputs) |
| programme-map.md | NO — Legacy Programme Governance Gap | `tranche-map.md` + determination lineage analysis (Parts 1–2; Lineage at a Glance L46–69) |
| programme-debt-register.md | NO — Legacy Programme Governance Gap | determination Part 7 ledger + `SUCCESSOR_INPUTS.md` §2 routing table (12 rows, 0 UNKNOWN) |
| programme-open-report.md | NO — Legacy Programme Governance Gap | tranche records (Batch-N onward) + determination lineage analysis |
| tranche-map.md | YES | archived copy at `programme-state/tranche-map.md`; live original preserved at `.fugue/state/tranche-map.md` |

## Historical Readiness

- [x] **Programme determination archived** — `programme-history/HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md` (copy; root original preserved).
- [x] **Final tranche closures archived** — Batch P corpus at `.fugue/history/HITL-3/Batch-P/` (closure-record.md, closure-authority-record.md P-R15, ratification-record.md P-R14, SUCCESSOR_INPUTS.md, capability assessment, provenance freeze P7, state preservation Batch-P/state/) — pre-existing, preserved, cited.
- [x] **Debt disposition state captured** — five-class ledger with destinations (see `programme-state-summary.md` §Final Debt State); 0 UNKNOWN routing destinations.
- [x] **Successor inputs preserved** — `Batch-P/SUCCESSOR_INPUTS.md` and `SUCCESSOR_TRANCHE_CHARTER.md` in the History Root (pre-existing, preserved, cited).

## State Retirement

- [x] **Operational artefacts identified** — `.fugue/state/` holds only `prior-tranche.md` (post-closure inter-tranche reference), `tranche-map.md` (all CLOSED), and `fm-29-validation/` (FM-29 validation workspace). No file presents HITL-3 as ACTIVE/OPEN/CURRENT.
- [x] **Archive paths confirmed** — `.fugue/history/HITL-3/programme-state/` and `.fugue/history/HITL-3/programme-history/` created and populated (verification in `programme-closure-record.md` §8).
- [x] **Archival structure created** — programme-level records placed at the HITL-3 programme root of the History Root, per the directive archive mapping; batch corpora untouched.

## Directive Validations (1–5)

| # | Validation | Result | Evidence |
| --- | --- | --- | --- |
| 1 | Programme Determine exists | PASS | determination file + Completion Authority §3.3 acceptance |
| 2 | Completion Authority exists | PASS | `completion-authority-record.md` — AUTHORISED_COMPLETE_WITH_ROUTED_DEBT |
| 3 | Readiness Evaluation exists | PASS | `readiness-determination.md` (+ gap register + authority brief) |
| 4 | No active tranche remains | PASS | tranche-map all CLOSED; prior-tranche CLOSED; no active-state files |
| 5 | Successor disposition recorded | PASS | Completion Authority §10; SUCCESSOR_INPUTS §2/§6; prior-tranche §Successor-Input Location |

## Result

**ALL CHECKS PASS — closure eligible. No blockers. Programme closure proceeded.**

Rehearsal blockers from FM-29 Validation Activity 3 (`closure-blockers.md`), for the record: B1 resolved by the completion-authority record (PC-2); B3 resolved by determination-of-record acceptance (PC-1); B4 resolved as the Legacy Programme Governance Gap (not a blocker, per the directive rule); B2 resolved at programme level (PC-4 — successor programme recorded; successor tranche identity remains TBD BY AUTHORITY at the next tranche-open by design); PC-3 already satisfied; advisory B5 answered by the completion-authority record §6 (material state committed and pushed at `a5e2d52e`/`0d20ecba`).