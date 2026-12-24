# WS-9 Presence Visual Polish Cycle — Authority Sign-Off Record

**Record:** WS9-VPC-SIGN-OFF-01
**Programme:** CHORAIS-MVP-ER-01
**Workstream:** WS-9, Browser Demonstration and Integration (visual polish cycle only)
**Authority:** figurativelycthulhu
**Executor:** Zed (FM-M7 Fugue-Fast)
**Recorded:** 2026-12-24
**Recording baseline:** HEAD `a510120e` on `main` (local commits only, no remote push)
**Preserved ledger digest (SHA-256):** `5446deff7f3f8266278b3f890258a61843941e83b8a4529b541cc2fd9f21305c`

---

## 1. Authority instruction of record (verbatim)

> lets park this refinement now, happy to sign off on this as authority and book this in as a potential MVP extenstion piece of work so its recorded in fugue history accordingly. Then give me the current state of play for the WVP tranche, the ECOS-F and ECOS-G tranches

(delivered 2026-12-24; "this refinement" = the CCE equal-score tiebreak residual finding from cycle Turn 4b, ledger D-12 residual; "WVP tranche" = the MVP tranche CHORAIS-MVP-ER-01, Authority shorthand.)

## 2. Disposition

**SIGN-OFF / WS-9 VISUAL POLISH CYCLE CLOSED / CCE SCORE-TIEBREAK REFINEMENT PARKED AND ROUTED AS AN MVP-EXTENSION CONCERN (R-34) / NO WS-9 CLOSURE / NO MVP-ER-01 CLOSURE / NO SUCCESSOR ACTIVATION.**

This sign-off closes the human-in-the-loop discuss/edit/fix/check **visual polish cycle** (work-area protocol D-0 of the preserved ledger). It does NOT close WS-9: WS-9 remains ESSENTIAL / implementation returned GREEN at `:27` with the executable browser suite as the GREEN evidence of record; its **formal closure remains a separate Authority act**. It does not close MVP-ER-01, activate ECOS-F/G or CLE, or confer implementation authority for the parked concern.

## 3. Cycle scope and commit lineage

The cycle operated under the user-agreed discuss/edit/fix/check protocol with the work-area ledger `.fugue/work/WS9-PRESENCE-VISUAL-POLICY-CYCLE-01/CYCLE-LEDGER.md` as the running record (D-0), in lieu of per-turn Authority dispositions. Commit lineage (all local, `main`):

| Commit | Content |
|---|---|
| `24d2a702` | Turns 1–2: three-tab execution result (Trace map / Persona answers / Decision) with `mermaid@11.17.2`, `demo-analysis.ts`, `ExecutionResultTabs.svelte`, map spinner, member-call + adjudicator map nodes, per-type colours; new WS6-D live fixtures `ws6d_cluster_cce_live.chord` + `ws6d_cluster_both_live.chord`; Sutarti allow-list 7→9; Chorais core zero changes |
| `518cc204` | Turn 3: guided-rubric fixture `ws6d_cluster_cce_live_guided.chord` (D-10); allow-list 9→10 |
| `d4ce364a` | Turn 4: std-lib-mirror fixture `ws6d_cluster_cce_live_stdlib.chord` via local verbatim Analyst/DevilsAdvocate mirrors (uses mechanisms disproven, D-11); allow-list 10→11; e2e spec parity |
| `a510120e` | Turn 4b: persona-distinct CCE rubrics + `grounds` in the stdlib fixture only (D-12 fix); 54-check verification ALL PASS; live repro confirms divergent member documents |

## 4. Cycle record by reference

Turns 0–4b and decisions D-0..D-12 are recorded in the preserved cycle ledger `CYCLE-LEDGER-PRESERVED-01.md` (this directory; byte-identical to the work-area ledger at sign-off, digest above). Key accepted outcomes:

- **Turns 1–2 (D-1..D-4, D-6..D-9):** three-tab truthful presentation of the real execution trace/accumulated outputs (mermaid trace map from real trace events only; per-persona answer cards surfacing confidence only when the persona's own answer carries it; decision tab for join/arbitration and WS6-D collective outcomes); spinner while the diagram generates; member-call + adjudicator nodes with payload-declared colour vocabulary; two new WS6-D live fixtures exercising CCE-only and Equal-Voice+CCE arbitration.
- **Turn 3 (D-10):** guided-rubric fixture — not hardcoded/emulated 0.5/neutral; bare-token io_schema → no rubric in the WS5-C prompt → identical hedged documents at temp 0.2 → truthful CCE tie.
- **Turn 4 (D-11):** both `uses`-inclusion mechanisms disproven by source evidence; local verbatim std-lib mirror fixture; **future concern: true registry-resolved uses composition is a governed core/language-semantics change** (recorded in D-11d, preserved — NOT implemented, NOT re-routed here).
- **Turn 4b (D-12):** source-proven that persona cognition never reaches the member model prompt (`PersonaExecutor._request_prompt`, `chorais/runtime/persona_executor.py` ~L1335); fixture-only persona-distinct rubric fix applied to the stdlib fixture only; guided/unguided siblings preserved as controls; **residual finding parked (see §5)**.

## 5. Parked refinement — CCE equal-score tiebreak (routed to R-34)

The Turn 4b residual finding is PARKED by Authority direction: a genuine equal-score tie between DISTINCT member documents (e.g. both 0.75/democracy on divergent prompts) still resolves `cce_ranking_tie` → NO_AGREEMENT under `fail_explicit`, because `highest_rank_to_typed_decision` has no score tiebreak. This is **truthful behaviour, not a code defect**; any tiebreak policy change is a separately governed CCE-adapter core change and is **NOT authorised by this sign-off**. It is registered as **R-34 · RC-WS6D-CCE-SCORE-TIEBREAK-01** in `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (MVP-extension candidate; OPEN / NOT COMMISSIONED). The guided/unguided ws6d fixtures and the CCE adapter remain untouched.

D-11d (registry-resolved `uses` composition) remains a preserved future concern inside the ledger record; it is not re-registered or re-routed here.

## 6. Evidence and known limitations

- e2e suite NOT re-run during the cycle: the user's live Sutarti demo session (live Ollama endpoint) was active; BT-07 is endpoint-unset-specific. The executable browser suite (9/9 PASSED against a real hermetic Sutarti + real Chorais core, `:27`) **remains the WS-9 GREEN evidence of record**; the cycle made no product changes to the execution path it exercises (`npm run build` PASSED each turn; Sutarti fixture allow-list growth was additively tested).
- Bundle churn under `chorais/web/static` (regenerated adapter-static output from the cycle's builds) was attributed and committed with this sign-off per the D-5 deferral, following the `:27` precedent for deterministic generated output.
- Standing regression of record 11,981 passed / 3 attributed failures (C-1/C-2/C-3) / 12 skipped / 412 subtests unchanged; the cycle re-ran no full regression (suite-once policy; the standing XM7-drift failures pre-date the cycle and are declared-not-repinned for the next implementation cycle per prior Authority ruling).

## 7. Non-effects (binding)

This sign-off does NOT: close WS-9 (formal closure = separate Authority act); close MVP-ER-01; implement or activate R-34; change the CCE adapter, its tiebreak policy, the guided/unguided ws6d fixtures, or any Chorais core code; activate ECOS-F/G, CLE, INC-5 or any successor; waive any standing failure or qualification; alter XM8 LOCKED (405 members, `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`), parser pins `8602cb31`/`ab94d675`/`f1bf628f`, reserved-word pin 118, M7 pins, x140/x141 frozen contracts, FCQR R-31/R-32/R-33, or the thirteen standing pauses.

## 8. Recording

Additive Fugue recording with this sign-off: history directory (this record + `CYCLE-LEDGER-PRESERVED-01.md`); register addendum R-34; session-log `:29-ws9-visual-polish-cycle-signed-off`; tranche-map addendum bullet `:01-ws9-visual-polish-cycle-signed-off`; active-tranche `:29-` section. Work-area ledger gains a signed-off status note only (history copy untouched). No registry INDEX.md edit (R-2: sign-off within an open tranche is not a state-changing act). Explicit per-path staging, local commits only, NO remote push; all pre-existing untracked scratch preserved.

**Signed (recorded execution of Authority sign-off):** figurativelycthulhu / Zed (FM-M7 Fugue-Fast) — 2026-12-24
