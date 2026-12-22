# MVP-PC-D5 — Three-Option Comparison

**Programme:** CHORAIS-MVP-ER-01
**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-PROGRAMME-COMPLETION-AND-DESIRABLE-SCOPE-ASSESSMENT-01 (ISSUED)
**Deliverable:** D5 (per commission §7)
**Executor:** Zed (FM-M7 Fugue-Fast)
**Date:** 2026-12-22
**Assessment baseline:** HEAD `d6e9c8fb` on `main`
**Discipline:** Read-only. This comparison recommends nothing executable; it prepares the Authority decision.

---

## 0. Inputs to the comparison

| Input | Value | Source |
|---|---|---|
| Essential workstream state | WS-1, WS-3, WS-4, WS-5, WS-6, WS-7, WS-2, WS-LE: all formally CLOSED with instruments + commits | MVP-PC-D1 §2 |
| Essential exception | **WS-9 Browser Demonstration and Integration: ESSENTIAL, NOT STARTED, no commission, no reclassification** | MVP-PC-D1 §3–§4 |
| Desirable inventory | Exactly 3 formal desirable workstreams: WS-8 (MCP), WS-10 (Lattice Knowledge Integration), WS-11 (Understanding Continuity); all NOT STARTED | MVP-PC-D2 §1 |
| Desirable residues | Option C knowledge-capability set; WS3-D advanced-semantics residue | MVP-PC-D2 §1 |
| ECOS-F/G readiness | ECOS-F:17 resumable upon MVP disposition (D-5 pause); ECOS-G not opened (P-1/P-2/D-10 gates) | MVP-PC-D3 §2–§3 |
| Desirable-as-prerequisite set | **EMPTY** — zero WS-8/10/11 dependencies in ECOS records | MVP-PC-D3 §5 |
| Closure blockers | **ZERO** | MVP-PC-D4 §0 |
| Charter constraint on desirable scope | Desirable milestones "SHALL NOT block acceptance of the core Chorais MVP" (programme charter) | MVP-PC-D2 §1 |

---

## 1. The five Authority criteria (commission §4), applied

| Criterion | Question | WS-8 (MCP) | WS-10 (Lattice Knowledge) | WS-11 (Understanding Continuity) |
|---|---|---|---|---|
| MVP value | Materially improves the minimum viable capability? | No — charter states desirable scope SHALL NOT block core acceptance; core (essential) capability is accepted and regression-reconciled | No — enhances ecosystem/knowledge posture, not the minimum viable capability | No — continuity is an operational-desirable enhancement, not core capability |
| ECOS dependency | Required before ECOS-F/G can proceed? | **No** — zero dependencies recorded | **No** — zero dependencies recorded | **No** — zero dependencies recorded |
| Implementation risk | Could it destabilise accepted MVP contracts? | Non-trivial: new integration surface (MCP) touching the accepted execution and evidence contracts would create new regression surface after a GREEN 11,981-test baseline | Moderate: knowledge integration would extend the IR/graph surfaces accepted at WS-LE/WS-6 closures | Moderate: continuity semantics would touch replay/journal-adjacent contracts where WS-7 guarantees are binding |
| Cost and duration | Bounded and proportionate? | Each is a NOT-STARTED workstream — a full commission, implementation, evidence and closure cycle each; not small | Same | Same |
| Ownership | Does it belong to MVP? | Formally yes (MVP desirable), but its *need* is ecosystem-shaped | Formally yes; value is ecosystem-shaped | Formally yes; value is operational |

**Criterion verdicts:** all three desirable workstreams fail the MVP-value test, pass the ECOS-independence test (i.e. not needed), carry non-trivial regression risk against a freshly reconciled GREEN baseline, and each represents a full unstarted workstream cycle in cost. Ownership is formal-MVP but value-ecosystem.

---

## 2. Option A — Complete essential + desirable MVP

**Definition (commission §5.3):** continue the MVP programme until the accepted desirable milestone set is complete.

**Evidence-based assessment:**

- The desirable set is exactly WS-8, WS-10, WS-11 (plus two residues — see MVP-PC-D2 §1). All are NOT STARTED; each requires its own commission, implementation, test matrix, evidence and closure cycle.
- **Option A fails the MVP-value criterion**: the programme charter explicitly states desirable milestones SHALL NOT block acceptance of the core MVP. Implementing them is optional by the programme's own governing definition.
- **Option A fails the ECOS-dependency criterion**: none is an ECOS-F/G prerequisite (D3 §5 — the Option C precondition is empty).
- **Option A increases risk for no required return**: any new integration surface (WS-8 MCP especially) creates regression exposure against the accepted 11,981/3/12/412 baseline and the protected-surface ledger, immediately after the cumulative reconciliation the Authority just accepted.
- **Option A delays ECOS-F:17 resumption** — currently paused by D-5 precisely pending the MVP decision — with no compensating MVP benefit.

**Next required Authority instrument if chosen:** a sequence of desirable-milestone implementation commissions (one per workstream), each with its own acceptance gates; MVP programme completion assessment would follow their closure.

**D5 determination: NOT RECOMMENDED.** It extends the MVP programme against its own charter's blocking rule and against the evidence.

---

## 3. Option B — Accept essential MVP and return to ECOS-F/G

**Definition (commission §5.3):** prepare formal MVP programme closure with carried qualifications and separately governed successor routing.

**Evidence-based assessment:**

- All capability preconditions for this option are evidenced: essential workstreams closed (with one reconciliation exception — see §5 below), desirable set verified non-blocking, zero closure blockers, successor routing complete and attributed.
- ECOS-F:17 is the real resumable target and its gate is the MVP decision itself (D-5). ECOS-G is not an immediate target (D3 §3) — Option B correctly means *ECOS-F first*.
- Option B preserves everything: SR-1/SR-2/SR-3/SR-4, WS-LE C-1..C-9, R-31/R-32, INC-5, plugin/tool successors — all remain carried qualifications or independent successors (D4 §2–§4). Nothing disappears.
- WS-8/WS-10/WS-11, if ever wanted, would need *new* commissions wherever they land (MVP successor, ECOS, or retired) — Option B does not lose them, it records them.

**Next required Authority instruments if chosen:**

1. A **WS-9 disposition instrument** (see §5 — WS-9 is essential, not desirable, so it must be explicitly adjudicated before closure): either (i) a bounded WS-9 implementation commission (the assessment package already scoped it: one additive Presence route, ~1–2 days, no substantial new frontend), or (ii) an explicit Authority act deferring or reclassifying WS-9 with a recorded destination.
2. A **formal MVP programme acceptance + closure instrument** (preparation, in the W2-M4 pattern: acceptance assessment → closure commission), which must also disposition the programme-close-timed C-4 obligation and record the desirable inventory's fate (deferred/retired/transferred per item).

**D5 determination: RECOMMENDED — conditional on WS-9 disposition first** (§5).

---

## 4. Option C — Selective desirable completion

**Definition (commission §5.3):** implement only verified prerequisite desirable milestones, then return to ECOS-F/G.

**Evidence-based assessment:**

- **Option C's precondition is verifiably EMPTY.** Option C exists to capture desirable milestones that are genuine ECOS-F/G prerequisites. The D3 assessment found **zero** WS-8/WS-10/WS-11 dependencies anywhere in ECOS-F:17's records, entry conditions, DECOR or successors, and ECOS-G's gates (P-1, P-2, D-10) reference no MVP desirable work at all.
- With an empty prerequisite set, Option C degenerates to "implement a subset of WS-8/10/11 for its own sake" — which is Option A with fewer items and the same failed value test, or to "do nothing desirable" — which is Option B.
- **D5 determination: NOT APPLICABLE / NOT RECOMMENDED as a distinct option on current evidence.** If the Authority later establishes a desirable milestone as an ECOS prerequisite (e.g. an ECOS-F:18 or ECOS-G entry condition), Option C would become live — the next required instrument in that case would be a prerequisite-verification commission for that specific dependency. Today that instrument is vacuous.

---

## 5. The WS-9 material finding — why no option applies cleanly without it

**This is the assessment's most important qualification on Option B.**

- MVP-PC-D1 established that **WS-9 Browser Demonstration and Integration is ESSENTIAL** (tranche-map dependency sequence D: "WS-9 + end-to-end demonstration + MVP acceptance"; charter lists browser-based presentation) **and NOT STARTED** with no commission and no reclassification.
- Therefore the literal statement "ESSENTIAL MVP IMPLEMENTATION: COMPLETE" is **not verified** on current records — it overstates by one workstream. AC-02's rule ("do not infer closure from implementation completion alone") forbids papering over this.
- WS-9 is essential, not desirable, so:
  - **Option A** as defined (essential + desirable) does not resolve WS-9 either — it would complete WS-8/10/11 while the essential gap persists;
  - **Option B** (close MVP) cannot proceed until WS-9 is either implemented or explicitly deferred/reclassified by Authority act;
  - **Option C** (desirable prerequisites) does not touch WS-9 at all.
- **Evidence-based resolution:** a small, bounded WS-9 commission first. The assessment package (D6 scoping recorded in MVP-PC-D1 §3) already scoped it: one additive Presence route, approximately 1–2 days, no substantial new frontend justified. This is far smaller than any desirable workstream and is the only genuine gap between "accepted implementation" and "essential closure".
- The CLE crosswalk's "WS-9 desirable" label is a recorded variance and is NOT adopted — MVP governing records win (MVP-PC-D1 §3).

---

## 6. Side-by-side summary

| Criterion | Option A (all desirable) | Option B (close essential → ECOS-F) | Option C (selective desirable) |
|---|---|---|---|
| MVP value test | FAIL (desirable non-blocking by charter) | PASS (essential capability accepted) | FAIL (prerequisite set empty) |
| ECOS dependency test | Not advanced by WS-8/10/11 | Directly satisfies D-5 gate | Vacuous |
| Risk | New regression surface on GREEN baseline | Zero new implementation surface (given WS-9 is ~1–2 days bounded, or deferred by explicit act) | Same as A for chosen items |
| Cost/duration | 3 full workstream cycles | 1 bounded disposition (WS-9) + closure recording | ≥ subset of A |
| Ownership fit | Formal-MVP, value-ecosystem | Clean; WS-8/10/11 fate recorded at closure | Same as A |
| Preserves qualifications? | Yes | Yes (nothing lost; D4 §2–§4) | Yes |
| D5 verdict | NOT RECOMMENDED | **RECOMMENDED, conditional on WS-9 disposition** | NOT APPLICABLE (precondition empty) |

---

## 7. D5 conclusions

1. **Option B is the evidence-supported recommendation**, conditional on an explicit WS-9 disposition (bounded implementation commission or Authority deferral/reclassification act) preceding MVP acceptance.
2. **Option A fails the charter's own desirable-blocking rule** and adds risk for no required return.
3. **Option C's precondition is verifiably empty** — no desirable milestone is an ECOS-F/G prerequisite.
4. WS-9 (essential, NOT STARTED) is the single genuine gap; it must be adjudicated before any MVP closure regardless of option.
5. Any option preserves all carried qualifications and successor routing (D4).

This deliverable contributes evidence to gate AC-08.
