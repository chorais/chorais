# CHORD-REFINEMENT-RETURN-AND-RATIFICATION-PROPOSAL-01

Instrument executed: AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Classification: Return of amended package, acceptance findings and PROPOSED ratification instrument — nothing herein is ratified
Baseline: HEAD `4601ad89` (prior commit) → this recording commit; no tracked-source change made
Date: 2026-12-22

---

## 1. Deliverable return (R1..R6)

| Deliverable | Artefact(s) | Status |
|---|---|---|
| R1 — five-item AR amendment with exact changed clauses | `CHORD-AR01-AR05-REFINEMENT-AMENDMENT-01.md` + dated in-place amendments to D1 (`R-7`, §12 note), D2 (§2.2/§2.3/§2.5), D3 (§1.4), D4 (§4 table, rules 3+7), D8 (§7) | Complete — additive, dated, no historical rewriting |
| R2 — revised D5 roadmap | `CHORD-PROGRAMME-AND-RC-ROADMAP-01.md` **Revision 01** | Complete — portfolio slices P1-M0..P1-M6, P0-A/P0-B split, dependency graph, NOT STARTED |
| R3 — open-programme charter + recording proposal | `CHORD-FUTURE-LANGUAGE-EVOLUTION-PROGRAMME-CHARTER-01.md` | Complete — DRAFT; becomes OPEN / DESIGNED / RATIFIED / NOT STARTED only on ratification |
| R4 — updated D6 register | `CHORD-AD-RECONCILIATION-AND-DECISION-REGISTER-01.md` — refinement update block; ND-8 amended (arithmetic-first preference, retained open scheduling); ND-10 added | Complete — recommendations only |
| R5 — D7 closure crosswalk confirmation | `CHORD-WSLE-HANDOFF-AND-CLOSURE-CROSSWALK-01.md` §6 | Complete — §2 sequence verbatim-untouched |
| R6 — acceptance matrix | `CHORD-REFINEMENT-ACCEPTANCE-MATRIX-01.md` | Complete — 5/5 AR GREEN, 10/10 instrument checks GREEN, reserved-decisions table |
| Instrument recording | `AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01.md` | Recorded verbatim |

## 2. Acceptance findings

**Overall verdict: GREEN for the amendment execution; the package now awaits Authority ratification, which remains a separate act.**

- All five refinements are incorporated with exact changed clauses recorded; every original clause remains visible (withdrawn clauses marked in place, not deleted).
- No language keyword is ratified by this work; D2's ratification boundary and every document's NOT RATIFIED preamble are intact.
- Phase 1 is now independently commissionable as slices with owners, dependency gates and verifiable outcomes; there is no blanket Phase-0 unlock and no committed schedule.
- WS-LE closure sequence untouched; D7 §6 confirms the future concern can remain open independently of WS-LE closure.
- Preservation: Pause #12 and the thirteen standing pauses binding; XM8 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`/405/LOCKED; M7 pins; parser pins `8602cb31`/`ab94d675`/`f1bf628f`; reserved words 118; FCQR R-31/R-32 OPEN/DEFERRED (R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED); no `.fugue/` change; no certified-surface change; no grammar/runtime/NATOS change; no second evaluator/resolver/scheduler; no competing error taxonomy. Scratch (`BLOCK-FIXTURES/`, `WSLE-*-FIXTURES/`, `MVP-R2-FIXTURES/work/`, `WS7-M6-FIXTURES` strays, `sky_blue.chord.txt`) preserved untracked.
- Local commit only; **no remote push**.

## 3. Unresolved matters for Authority decision

> **[STATUS UPDATE 2026-12-22 — post-review]** The Authority review (`AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-REFINEMENT-REVIEW-ACCEPTANCE-01.md`) has accepted the refinement execution GREEN and item 5 below is **RESOLVED**: the review adopted the "designed for deterministic durable execution" wording (now incorporated into D1 §1 by dated amendment). Items 1–4 remain reserved, pending specific Authority acts. Item 4 (`.fugue/` placement, deferred per review item H) has since been addressed by the separate direction **AUTHORITY-CLE-FUGUE-TRANCHE-OPENING-ADDENDUM-01**, which commissions the official Fugue tranche `CHORD-LANGUAGE-EXTERNSIONS` (key `CLE`) — its execution is recorded in the CLE opening artefacts; placement decisions via that addendum do not modify this return's substance.

The matters below were unresolved as of the original return:

1. **Ratification of the direction + charter + revised roadmap** (ND-10) — the single decision this return requests.
2. **Individual AD-01..AD-12 and ND-1..ND-9 dispositions** (as amended by the refinement block) — each a separate act if taken individually.
3. **Scheduling/start** of any slice — retained open by design (charter §3.1).
4. **`.fugue/` register placement** for the future concern (D7 §4 adjacency).
5. **The durable-execution wording qualification** (review §2: "designed for durable execution" vs "durable") — surfaced in the acceptance matrix §3; adopt or decline at ratification.

## 4. PROPOSED Authority ratification instrument (for the Authority to issue, amend or discard)

> **[STATUS UPDATE 2026-12-22 — post-review]** This draft instrument has been **reviewed and accepted by the Authority subject to the wording adjustment** (the review's final recommendation: "I would use Zed's existing draft in `CHORD-REFINEMENT-RETURN-AND-RATIFICATION-PROPOSAL-01.md` rather than create a competing instrument"). The wording adjustment is incorporated into D1 §1 by dated amendment. Status of this draft: **READY-FOR-ISSUANCE / PENDING FORMAL AUTHORITY ISSUANCE**. The draft items below are unchanged in substance; the instrument carries no authority until formally signed and issued by the Authority. Per the review, the next formal action is issuance of `AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-RATIFICATION-01` from this draft.

> **AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-RATIFICATION-01**
> Authority: figurativelycthulhu — Executor: Zed
>
> 1. The Authority RATIFIES the CHORD future-language architectural direction: D1 identity (portable, statically analysable, governed, event-capable agent-native language **designed for** durable execution, with a deliberately small computational core; Chorais = reference managed environment), the D2 reserved-semantics matrix (reserved semantics, not grammar), D3 contract-proposal structure, D4 boundary model as refined by AR-02/AR-03/AR-04, D5 Revision 01 portfolio roadmap, D6 register as amended, D7 crosswalk, D8 evidence report, and the C-1 addendum.
> 2. The programme `CHORD-FUTURE-LANGUAGE-EVOLUTION` enters state **OPEN / DESIGNED / RATIFIED / NOT STARTED** per the charter. Ratification fixes direction, not schedule; no slice, phase, keyword or contract is released.
> 3. AD-01..AD-12 and ND-1..ND-9 are ACCEPTED as architectural direction, each remaining subject to its recorded conditions and gates. ND-10 (charter) is ACCEPTED. ND-3 stands ACCEPTED (terminology). ND-4 remains DEFERRED (optional candidate GOV model, AR-04). ND-6/ND-7 deferrals stand. ND-8's arithmetic-first preference is RECORDED, scheduling retained open.
> 4. No grammar, runtime, NATOS, certified-surface, `.fugue/` or XM8/M7/FCQR change is authorised. Pause #12 and all thirteen standing pauses remain binding. WS-LE closure proceeds only through its existing three-step sequence.
> 5. Implementation of any slice requires a separate explicit commission (owner, scope, prerequisites, tests, rollback, capacity allocation, start decision) passing the charter's organic-alignment test.
> 6. No remote push.
>
> *(Drafted by Zed as a proposal; carries no authority until signed and issued by the Authority.)*

## 5. Stop

**STOP at Authority review.** No implementation, branch, grammar, runtime or certified-surface work has been started or authorised. The recording commit contains only the amendment artefacts listed in §1.

---

End of return.

CHORD-REFINEMENT-RETURN-AND-RATIFICATION-PROPOSAL-01
