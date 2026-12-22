# MVP-PC-D6 — Recommended Programme Disposition and Authority Decision Register

**Programme:** CHORAIS-MVP-ER-01
**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-PROGRAMME-COMPLETION-AND-DESIRABLE-SCOPE-ASSESSMENT-01 (ISSUED)
**Deliverable:** D6 (per commission §7)
**Executor:** Zed (FM-M7 Fugue-Fast)
**Date:** 2026-12-22
**Assessment baseline:** HEAD `d6e9c8fb` on `main`
**Discipline:** Evidence-only. This document makes a recommendation; it executes nothing, records no programme state change, and releases nothing.

---

## 1. Required recommendation (commission §7)

**RECOMMENDATION: OPTION B — ACCEPT ESSENTIAL MVP AND RETURN TO ECOS-F — CONDITIONAL ON WS-9 DISPOSITION FIRST.**

Stated precisely:

> The Authority is recommended to (i) first adjudicate WS-9 — either by issuing a bounded WS-9 Browser Demonstration and Integration implementation commission (pre-scoped: one additive Presence route, ~1–2 days, no substantial new frontend) or by an explicit deferral/reclassification act with a recorded destination — and then (ii) prepare and execute formal MVP programme acceptance and closure with carried qualifications and separately governed successor routing, releasing development attention to ECOS-F:17 (which is already resumable upon that decision). ECOS-G is not an immediate target; it remains gated behind F:17 closure, BC-5 disposition and a separate Authority opening act (D-10).

**Why this recommendation (evidence chain):**

1. The desirable inventory (WS-8/WS-10/WS-11) is formally desirable, non-blocking by the charter's own rule, carries no ECOS prerequisite, and each item is a full unstarted workstream cycle with non-trivial regression risk against a freshly reconciled GREEN baseline (MVP-PC-D2, D5 §1–§2).
2. Option C's precondition is verifiably empty — no desirable milestone is an ECOS-F/G prerequisite (MVP-PC-D3 §5).
3. Option B preserves everything: zero closure blockers, all qualifications carried with explicit routing (MVP-PC-D4), nothing discharged by inference.
4. WS-9 is the one genuine gap: ESSENTIAL and NOT STARTED (MVP-PC-D1 §3). It cannot be silently deferred — it requires an explicit Authority act either way. Because it is essential (not desirable), Options A/B/C as literally defined do not cover it; the evidence-based path resolves it first, then closes.
5. ECOS-F:17's gate is precisely this decision (D-5). Resuming it after MVP disposition is the highest-value use of development attention and duplicates nothing.

---

## 2. Next required Authority instrument — per option (commission §7)

| Option | Next required Authority instrument(s) |
|---|---|
| **A** — Complete essential + desirable MVP | A sequence of desirable-milestone implementation commissions (one each for WS-8, WS-10, WS-11, each with its own acceptance gates and test matrix), then a further programme-completion assessment. Note: even Option A must still adjudicate essential WS-9 (MVP-PC-D5 §5). |
| **B** — Accept essential MVP, return to ECOS-F (RECOMMENDED) | (i) **WS-9 disposition instrument**: either a bounded `AUTHORITY-CHORAIS-MVP-ER-01-WS9-BROWSER-DEMONSTRATION-IMPLEMENTATION-COMMISSION-…` (pre-scoped, ~1–2 days, one additive Presence route, no new frontend) or an explicit Authority WS-9 deferral/reclassification act with recorded destination; then (ii) **MVP programme acceptance + closure commission** (acceptance assessment, closure-readiness verification including the programme-close-timed C-4 obligation, formal closure recording, successor handover confirmation, disposition of the desirable inventory per item: deferred / retired / transferred). |
| **C** — Selective desirable completion | A prerequisite-verification instrument for the specific desirable dependency claimed — **vacuous on current evidence** (the prerequisite set is empty; MVP-PC-D3 §5). Would become live only if the Authority later establishes a desirable milestone as an ECOS entry condition. |

---

## 3. Decision register

| # | Decision point | Recommendation | Rationale (evidence) | Authority treatment |
|---|---|---|---|---|
| D-PC-1 | Programme continuation option | **Option B**, conditional on WS-9 | D5 §6 summary table; charter desirable-blocking rule; empty Option C precondition; ECOS-F:17 resumable | RESERVED — Authority decision |
| D-PC-2 | WS-9 disposition | Bounded implementation commission preferred (~1–2 days, one additive Presence route, no substantial new frontend); deferral/reclassification acceptable only by explicit recorded act | MVP-PC-D1 §3 (essential classification, tranche-map sequence D, charter "browser-based presentation", ECOS-F-15 D-7 did not commission it, CLE crosswalk label = variance not adopted) | RESERVED — Authority decision |
| D-PC-3 | Desirable inventory fate under Option B | Record per-item at MVP closure: WS-8, WS-10, WS-11 each as DEFERRED with destination candidates (MVP successor, ECOS, or retired) — never silently dropped; WS3-D advanced-semantics residue and Option C knowledge set recorded alongside | MVP-PC-D2 §1; D5 §3 | RESERVED — Authority decision |
| D-PC-4 | FCQR R-4 (Stream H) catalogue staleness | Refresh proposal: update the FCQR catalogue entry to the state-domain reading (ECOS-F:17 OPEN + implicitly PAUSED per D-5), via the existing FCQR governance process | D3 §6 discrepancy disclosure | RESERVED — separate Authority act; NOT actioned by this assessment |
| D-PC-5 | SR-1 / SR-2 sequencing vs ECOS-F:17 | No change now. If Option B is chosen, SR-1 (concurrent-abort attribution) and SR-2 (deadline policy) remain open managed-runtime successors; the Authority may weigh their priority against ECOS-F:17 resumption at the MVP disposition | D4 §2, §6 | RESERVED — Authority decision |
| D-PC-6 | C-4 fastlane fingerprint pins | Attach explicitly to the future MVP programme-close instrument (it is programme-close-timed, not disposition-blocking) | D4 §3, §6 | RESERVED — surfaces at programme close |
| D-PC-7 | RC-WS5A-TOOL-BINDING-01 ownership | Remains OWNER DESIGNATION PENDING; no owner invented or transferred by this assessment | D4 §4; WS-2 closure §4 ownership rule | RESERVED — Authority designation decision |
| D-PC-8 | ECOS-G opening | Remains gated: F:17 closure + BC-5 disposition + separate Authority act (D-10). No action now | D3 §3 | RESERVED — Authority decision |

---

## 4. What this recommendation does NOT do

1. It does not close MVP-ER-01, WS-2 (already closed), WS-LE (already closed) or any workstream.
2. It does not release WS-8, WS-10, WS-11, or WS-9 — no commission is drafted beyond the scoped description in D-PC-2.
3. It does not activate ECOS-F:17, ECOS-F:18, ECOS-G, CLE, INC-5, ECOS-J or any successor.
4. It does not action the FCQR R-4 refresh — proposed only.
5. It does not change any protected surface, pin, pause, or standing disposition.

---

## 5. D6 conclusions

1. **Option B is recommended, conditional on an explicit WS-9 disposition.** This is the single evidence-supported path that honours the essential/desirable distinction, the charter's non-blocking rule for desirable scope, the empty ECOS-prerequisite set, and the zero-blocker qualification posture.
2. The decision register (§3) preserves every open Authority decision point with its evidence basis — nothing is resolved by inference.
3. WS-9 is the material finding of the whole assessment and is placed first in the decision register (D-PC-2) so it cannot disappear during closure preparation.

This deliverable contributes evidence to gate AC-09.
