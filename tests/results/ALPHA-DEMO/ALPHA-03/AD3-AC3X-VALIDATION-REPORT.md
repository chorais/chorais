# AD3-VAL-01 — AC-3.x Validation Report (AUTHORITATIVE)

**Tranche:** ALPHA-DEMO:3 · **Date:** 2026-11-23 · **Commission:** AD3-VAL-01 (APPROVED)
**Nature:** validation exercise only — evidence-based assessment of the commissioned acceptance criteria. No implementation, rehearsal or redesign was performed.
**Categories used (exclusively):** SATISFIED · PARTIALLY SATISFIED · NOT SATISFIED
**Evidence base:** authority acts and tranche records (`.fugue/history/ALPHA-DEMO/ALPHA-03/session-log.md` §6.1–§6.19); WP1 (`AD3-WP1-NARRATIVE-V1.md`), WP2 (`AD3-WP2-SCENARIO-{A,B,C}.md`), WP2A, WP3 (`AD3-WP3-LATTICE-NARRATIVE-ASSESSMENT.md`), WP4 (`AD3-WP4-SCENARIO-4-GOVERNED-DISCOVERY-FABRIC.md`), WP5 operations suite (five artefacts), `AD3-E2E-REHEARSAL-RECORD.md`, harness log `AD3-SCC-LIVE-REHEARSAL.log` (12/12) + preserved recorded-fallback assets, poller evidence `assets/E2E-RUN{1,2}-POLLER.log`.

---

## 1. Criterion-by-Criterion Assessment

### AC-3.1 — Three-Perspective Demonstration Suite → **SATISFIED**

Evidence:
- **Perspective A (Developer):** `AD3-WP2-SCENARIO-A-DEVELOPER.md` — Author→Validate→Execute→Observe→Replay→Inspect; every command re-executed live 2026-11-23 and again in both E2E runs (beats 1–2 PASS ×2: refusals exact-match captures, BYTE-IDENTICAL, golden assertion `c7143191ce…`).
- **Perspective B (Operator):** `AD3-WP2-SCENARIO-B-OPERATOR.md` — Observe→Trace→Govern→Verify; executed in both E2E runs (beat 3 PASS ×2: X.9.E002 block with persisted decision record, zero-token safety denial, REPLAY ORACLE DETERMINISTIC MATCH).
- **Perspective C (End User):** `AD3-WP2-SCENARIO-C-ENDUSER.md` — Ask→Congregation→Answer→Explanation→Trust; live 12/12 harness PASS ×2 in the E2E runs (beat 4: provider-backed congregation, consensus ranking, `governance_outcomes carried: True`, trace receipt, second-window match).
- Choreography binding: `AD3-WP1-NARRATIVE-V1.md` WP1A stage directions define each perspective's visible surfaces and fallback routes.

Unresolved condition carried: **F-2** — beat 4's operator second window is truthful only against the harness origin (8791); the main operator origin (8080) shows truthful-idle and did not surface the congregation run (E2E record §6, poller evidence). The perspective is demonstrable; the surface choice is an open Authority disposition.

### AC-3.2 — Three Real-World Scenarios (AD-SC-9) → **SATISFIED**

Evidence: four scenarios (exceeding the required three) are defined, scripted and executed:
1. **Governed Congregation** (end user) — live ×2 (E2E beat 4).
2. **Compiler Refuses To Guess** (developer; WP2 Scenario A ≈ WP4 Scenario 2) — live ×2 (E2E beats 1–2).
3. **Denied Before The Model** (operator; WP2 Scenario B ≈ WP4 Scenario 3) — live ×2 (E2E beat 3).
4. **Governed Discovery Fabric** (strategic/architectural; WP4 Scenario 4) — six-stage arc live ×2 (E2E beat 5), corruption staging re-verified live 2026-11-23 in a fresh store.

All four executed in both full E2E runs with zero unrehearsed fallbacks. Scenario-to-WP mapping recorded in the evidence README.

### AC-3.3 — Runbook Completed → **SATISFIED**

Evidence: the WP5 operations suite is complete, AUTHORITATIVE, and was *used as written* to execute the E2E rehearsal:
- WP5A `AD3-WP5-OPERATOR-RUNBOOK.md` (operator-only, no-knowledge assumption; §1–§8 executed top-to-bottom),
- WP5B `AD3-WP5-PRESENTER-GUIDE.md` (beat narrative, timing table with rehearsed actuals, transitions, pause points, recoveries),
- WP5C `AD3-WP5-FALLBACK-MATRIX.md` (per-beat failure→fallback, all lines rehearsed),
- WP5D `AD3-WP5-AP1-CHECKLIST.md` (signed one-page gate),
- WP5E `AD3-WP5-GONOGO-CHECKLIST.md` (executed pre-rehearsal; verdict GO).

Condition (minor, pre-publication, recommended by the E2E record §6): runbook amendment — §5 Stage 5 must create the sqlite store directory (`mkdir -p /tmp/ad3-s4/sqlite`), and the verified beat-1 typo staging recipes should be recorded. Neither affects completion; both prevent recurrence of operator staging faults observed in Run 1 and eliminated in Run 2.

### AC-3.4 — Rehearsal Evidence → **SATISFIED**

Evidence: `AD3-E2E-REHEARSAL-RECORD.md` — **two consecutive full-spine runs, all six beats PASS, zero unrehearsed fallbacks** (the AC-3.4/AC-3.6 repeatability bar as restated in runbook §7.6). Per-beat wall-clock timings recorded; provider variance 11.0 s / 21.8 s sits inside the beat-4 slot tolerance (narration fills the wait). Component rehearsal evidence: Scenario C 12/12 ×2 clean runs; Scenario 4 corruption/restore verified live; golden replay hash stable across sessions and both runs (`c7143191ce…`); consensus ranking identical across runs (`ethicist → creative → analyst`); growth `ordering_digest` invariant across three providers and both runs.

### AC-3.5 — Lattice Visualisation Integrated → **SATISFIED**

Evidence:
- WP3 assessment ACCEPTED (Authority): Position B "Governed Discovery Fabric" adopted; standalone fabric experience selected; distributed-fabric direction labelled-only.
- The six-stage arc (Known → Discoverable → Connected → Restricted/Denied → Growth → labelled Direction) is integrated as the demonstration's closing beat (narrative v1.0 beat 5), executed live in both E2E runs: ET-1 fail-closed admission, content-free discovery denial, DOT fabric with the governance-overlay legend, **DENIED (fail-closed retrieve)** salmon/dashed overlay on live corruption and clean restore, and byte-identical three-store growth.
- The audience-facing synthesis line is fixed and rehearsed: *"The fabric shows you the boundary — and the boundary is what lets knowledge grow beyond any single store."*

### AC-3.6 — Operator Executability → **SATISFIED**

Evidence: the full spine was executed by the operator seat strictly from the runbook: environment prep, backgrounded one-origin startup, health verification (204 truthful-idle executions channel noted), Go/No-Go gate, three-terminal posture, per-beat operator duties (polling window, provider pre-checks, staging, restore verification), evidence capture, and shutdown (connection-refused confirmed). No improvisation was required in Run 2. Off-stage notes only: `sutarti stop` subcommand returned HTTP 500 against the nohup-started origin (runbook §8 Ctrl-C path remains reliable — runbook alternative already covers this); Run-1 staging corrections were operator-side and were eliminated in Run 2.

### AC-3.7 — Alpha Demonstration Readiness → **PARTIALLY SATISFIED**

All evidence inputs for this criterion are satisfied (AC-3.1–AC-3.6 SATISFIED; WP6 recall evaluation delivered alongside this report). The criterion is, by its own wording, an **Authority determination** ("the Authority determines Alpha demonstration readiness achieved") — it is concluded at the Readiness Review, not by this validation. Two open governance conditions are recorded below. This category is therefore PARTIALLY SATISFIED by design, and the report's completion condition below addresses it.

---

## 2. Unresolved Conditions

| # | Condition | Class | Blocks |
|---|---|---|---|
| 1 | **ALPHA-D3 baseline commits** (chorais + lattice) — required by standing determination before any :3 closure determination | Governance hygiene | Closure determination only (not readiness review entry) |
| 2 | **F-2 disposition decision** — evidence returned to the Authority (harness-origin second window vs main-dashboard wiring). Option (a) demo posture requires no implementation | Authority disposition | None for the commissioned demonstration; option (b) would be optional demonstration-oriented wiring |
| 3 | Runbook minor amendment (§5 Stage 5 sqlite dir; typo staging recipes) | Pre-publication polish | None |
| 4 | End-user-variant FM-M3 confirmations (audience-dependent rankings) — final confirmation at first public delivery | Observation task | None |

No NOT SATISFIED criteria. No capability gaps remain against the commissioned scope.

## 3. Specific Authority Direction — Direct Answer

> **"ALPHA-DEMO is now capability-complete and only awaiting governance closure activities."**

**YES — with two named governance conditions.** Every commissioned capability for the Alpha demonstration is implemented, rehearsed and evidenced; the remaining work is governance closure (baseline commits, readiness review, closure determination) plus the pre-publication polish items above. The only discretionary implementation item anywhere in scope is F-2 wiring (option b), which the Authority may commission as demonstration-oriented work or set aside by adopting the demo posture (option a) — it is not a capability gap for the commissioned demonstration. This finding is consistent with the :1 finding and the :2 closure posture: the programme's remaining challenge is communication and governance, not construction.

## 4. Completion Condition

**READY FOR READINESS REVIEW.**

AC-3.1–AC-3.6 SATISFIED on recorded evidence; AC-3.7 PARTIALLY SATISFIED pending the Authority's determination at the Readiness Review (its designated venue). The ALPHA-DEMO:3 Readiness Review may proceed immediately, taking this report, the E2E rehearsal record, the WP6 24-Hour Recall Evaluation, and the §2 unresolved conditions as inputs.
