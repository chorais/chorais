# MVP-PC-D3 — ECOS-F/G Scope, Readiness and Dependency Assessment

**Programme:** CHORAIS-MVP-ER-01
**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-PROGRAMME-COMPLETION-AND-DESIRABLE-SCOPE-ASSESSMENT-01 (ISSUED)
**Deliverable:** D3 (per commission §7)
**Executor:** Zed (FM-M7 Fugue-Fast)
**Date:** 2026-12-22
**Assessment baseline:** HEAD `d6e9c8fb` on `main`, tracked tree clean
**Discipline:** Read-only. No ECOS-F/G activation, no charter or tranche modification, no status rewriting. All findings are source-grounded; source paths cited inline.

---

## 1. Headline determinations

1. **ECOS-G does not exist as an opened or chartered programme.** It appears exclusively as a forward reference. There is no ECOS-G commission, charter, tranche plan, state directory or session log. The "return to ECOS-F/G" framing in the commission's Option B must therefore be read precisely: only ECOS-F:17 is an existing, real, currently-paused execution context; ECOS-G is a post-MVP successor whose opening is itself Authority-reserved.
2. **ECOS-F:17 is OPEN and ACTIVE, implicitly PAUSED** by D-5 pending MVP final acceptance. It is not dormant by state-domain reading, but its active tranche is gated on an MVP decision — which is exactly the decision this assessment supports.
3. **No remaining desirable MVP milestone (WS-8, WS-10, WS-11) is a hard prerequisite for ECOS-F:17 or any ECOS successor.** Zero hits for WS-8/WS-10/WS-11 in the ECOS-F:17 tranche DECOR, entry conditions or dependencies.
4. One stale FCQR status exists (R-4, Stream H) and is disclosed here as a read-only variance; it is NOT actioned (see §6).

---

## 2. ECOS-F:17 — current scope, status and entry conditions

**Sources:** `.fugue/state/ecos-f/` (tranche-map, active-tranche, session-log); ECOS-F:17 tranche-open records; D-5 realignment disposition recorded in the ECOS-F history.

| Aspect | Finding (source-grounded) |
|---|---|
| Programme state | OPEN. Charter and governing records exist under `.fugue/state/ecos-f/` and `.fugue/history/ECOS-F/`. |
| Current tranche | **ECOS-F:17**, OPEN and implicitly PAUSED by D-5 (MVP realignment) pending MVP final acceptance. |
| WS-G (Tranche-17 work group) | Substantially executed. Closure is pending on WSG-C11 and conditional items G10 plus AD-DP-1..AD-DP-4 adjudication — these are recorded closure conditions, not new work. |
| WS-S | Uncommenced. Routed forward to **ECOS-F:18** (a separate, not-yet-opened successor tranche). |
| Entry prerequisite for resuming F:17 | MVP final acceptance / MVP programme disposition — precisely the decision this assessment feeds. |
| Standing pauses | No standing pause was found that independently blocks F:17 resumption. The effective gate is D-5's MVP-acceptance dependency. |

**Readiness determination:** ECOS-F:17 is *resumable upon MVP disposition*. Its remaining work (WSG-C11 closure conditions, G10/AD-DP-1..4 adjudication) is bounded and recorded. Its entry condition is not blocked by any MVP capability gap.

---

## 3. ECOS-G — not opened, not chartered

**Sources:** realignment plan §ECOS-G (forward reference); FCQR record `ECOSG-FC-01` (forward-concern registration); D-10 (authority-reserved opening pending post-MVP review).

- ECOS-G has **no charter, no tranche plan, no state directory, no commissioned work**. It exists only as:
  - a named successor in the realignment plan;
  - FCQR forward concern `ECOSG-FC-01`;
  - an Authority-reserved future opening decision (D-10), pending post-MVP review.
- Recorded ECOS-G prerequisites: **P-1** — F:17 records reconciled (F:17 is substantially executed; its closure conditions are the reconcilable residue); **P-2** — BC-5 disposition (recorded, outstanding to Authority).
- **Determination:** any "return to ECOS-G" option is itself gated on (i) ECOS-F:17 closure and (ii) a separate Authority opening decision. It cannot be treated as an immediately available execution target, and this assessment does not activate it.

---

## 4. Verdicts required by commission §5.2.C (a)–(f)

| # | Question (commission §5.2.C) | Verdict | Evidence basis |
|---|---|---|---|
| a | Current authorised scope of ECOS-F and ECOS-G | ECOS-F:17 scope = WS-G closure conditions (WSG-C11, G10, AD-DP-1..4) + WS-S routed to F:18. ECOS-G = forward reference only; no authorised scope exists. | `.fugue/state/ecos-f/` records; realignment plan §ECOS-G; FCQR ECOSG-FC-01; D-10 |
| b | Present execution status | ECOS-F:17 OPEN + implicitly PAUSED (D-5) pending MVP acceptance; WS-G substantially executed, closure pending; WS-S uncommenced. ECOS-G NOT OPENED. | D-5; ECOS-F:17 tranche records |
| c | Actual entry prerequisites | F:17 resumption gate = MVP final acceptance/disposition (this assessment's decision). ECOS-G opening gate = P-1 (F:17 records reconciled) + P-2 (BC-5 disposition) + separate Authority act (D-10). | Realignment plan; D-10; FCQR ECOSG-FC-01 |
| d | Which MVP capabilities ECOS-F/G consume | ECOS-F:17 consumes the accepted MVP core (Chord execution, persona/cluster execution, WS-7 evidence contracts) — all **essential-capability** items, all accepted. **No desirable-milestone dependency found.** | Zero WS-8/WS-10/WS-11 references in ECOS-F:17 DECOR/entry conditions (MVP-PC-D2 §2 negative finding, cross-referenced) |
| e | Would returning to ECOS-F/G duplicate desirable MVP work? | **No duplication found.** No ECOS record assumes WS-8 (MCP), WS-10 (Lattice knowledge) or WS-11 (understanding continuity) as an input or dependency. Duplication risk is *adjacency only* (WS-11 knowledge-capability themes near ECOS ecosystem goals) and is suppressed by the D-5 sequencing rule (MVP first). | Zero-hit searches documented in MVP-PC-D2 §2; D-5 sequencing |
| f | Does any existing pause prevent ECOS-F/G execution? | No standing pause independently blocks F:17. The operative gate is D-5's MVP-acceptance dependency. For ECOS-G, the gates are P-1/P-2/D-10, not pauses. | §2 above; §3 above |

---

## 5. Dependency and duplication assessment (commission gate AC-06)

1. **MVP → ECOS-F:17 dependency direction:** ECOS-F:17 waits on the MVP decision; the MVP does not wait on any ECOS work. The dependency is one-directional and is discharged by *this* assessment's recommendation being adjudicated.
2. **Desirable-milestone → ECOS prerequisite check:** For each of the three remaining desirable workstreams (WS-8 MCP, WS-10 Lattice Knowledge Integration, WS-11 Understanding Continuity — see MVP-PC-D2), the ECOS-F:17 tranche records contain **zero references**. None is a hard ECOS-F/G prerequisite.
3. **Duplication risk:** Only adjacency risk was identified (WS-11's knowledge-continuity themes overlap ecologically with ECOS ecosystem goals). This is mitigated by D-5 sequencing and would be mitigated further by Option C/B-style boundary recording if any desirable work were later commissioned. No concrete duplication scenario was found in the records.
4. **Conclusion for AC-06:** MVP-to-ECOS dependency and duplication assessment completed. Result: **Option C's precondition (a set of desirable milestones that are genuine ECOS prerequisites) is EMPTY** on the evidence.

---

## 6. Discrepancy disclosure — FCQR R-4 (Stream H) status staleness

- The FCQR catalogue records Stream H as **"ECOS OPEN · DORMANT"**.
- The governing ECOS state records (D-5) show ECOS-F:17 as OPEN + implicitly PAUSED pending MVP acceptance — an active-paused state, not a dormant programme state.
- **Treatment (read-only):** The state domain governs status (recorded precedence); the FCQR entry is stale by state-domain reading. Per the evidence-only discipline, this discrepancy is **surfaced, not actioned**. It is proposed as an FCQR-catalogue refresh item for Authority direction in MVP-PC-D6 (additive; no FCQR status is changed by this assessment).

---

## 7. D3 conclusions

1. **ECOS-F:17 is the real, resumable successor context** — gated solely on the MVP disposition this assessment produces.
2. **ECOS-G is not an executable target** — it requires F:17 closure, BC-5 disposition and a separate Authority opening act (D-10).
3. **No desirable MVP milestone is an ECOS-F/G prerequisite** — Option C's precondition is verifiably empty on current records.
4. **No duplication or pause blocker exists** for ECOS-F:17 resumption following MVP disposition.
5. R-4 FCQR staleness disclosed read-only; refresh proposed, not actioned.

This deliverable contributes evidence to gates AC-05 and AC-06.
