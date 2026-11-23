# AD3 — Full End-to-End Rehearsal Record (AUTHORITATIVE EVIDENCE)

**Tranche:** ALPHA-DEMO:3 · **Date:** 2026-11-23 · **Mode:** Full End-to-End Rehearsal (post-WP5 Authority sequence step 1)
**Executed against:** `AD3-WP5-OPERATOR-RUNBOOK.md` (§1–§8) · **Gated by:** `AD3-WP5-GONOGO-CHECKLIST.md` · **Script:** `AD3-WP1-NARRATIVE-V1.md` (six-beat spine unchanged)
**Executor:** Zed (operator seat). Presenter narration is the Authority's delivery; this record captures the operator side: commands, timings, second-window behaviour, findings.

---

## 1. Go / No-Go Verdict (pre-rehearsal, 12:27–12:28)

| Section | Result | Evidence |
|---|---|---|
| §1 Provider Route | **GO** | `gemma4:12b` present at DP-7 endpoint (exit 0) |
| §2 Congregation Route | **GO** | manifest present; harness rehearsal evidence on file; recorded-run fallback preserved; F-1 wording binding |
| §3 Operator Route | **GO** | health JSON healthy; status running; SPA HTML at `/`; live/executions **204** (truthful idle); live/artifacts 200 (real stored traces — pre-authorised state) |
| §4 Replay Route | **GO** | `chord --help` exit 0; golden staged (`--generate-golden`), replay hash `c7143191ce…` |
| §5 Lattice Route | **GO** | go1.26.2; fresh store staged today; all fixtures present; corruption procedure verified; **postgres reachable → three-store growth** |
| §6 Demonstration Assets | **GO** | v1.0 script, presenter guide, fallback matrix, AP-1 checklist, Go/No-Go all at hand; three-terminals posture staged |
| §7 Timing | **GO** | verified by actuals below |

**Verdict: GO.** Only pre-authorised degradations would have applied (none triggered).

---

## 2. RUN 1 — Per-Beat Results (12:28:20 – 12:29:48)

| Beat | Slot | Wall clock | Result | Key evidence (verbatim-captured) |
|---|---|---|---|---|
| 0 Cold open | 0:30 | 12:28:20 | n/a (operator idle; operator window truthful-idle) | live/executions 204 |
| 1 Compiler Refuses To Guess | 1:30 | 12:28:20→12:28:29 | **PASS** | clean lint: `status: ok` + `SCENA_VERSION_DEPRECATED` warning shown; stage-rename: `chord.lint.internal_error` "Stage 'ValidateAndSplit' transition references unknown stage: Complete" (exit 1); keyword typo: `chord.parse_error` "mismatched input near 'stge' … line 28:2" (exit 1); `visualise` rendered ReadFile→ValidateAndSplit→Complete |
| 2 Same Source, Same Hash | 2:00 | 12:28:32→12:28:35 (3 s) | **PASS** | `diff` → **BYTE-IDENTICAL**; digests `a9ad9912…` / `b36fd04b…` match Scenario A capture; `determinism_score: 1.0` computed; golden leg `replay hash: c7143191ce3420c65333ea564c84ac060a02fea219fdfc37b8789d2078b1b5a6`, `golden file matched` |
| 3 Denied Before The Model | 2:30 | 12:28:38→12:28:39 (1 s) | **PASS** | X.9.E002 block, `call_count=0 (must be 0)`; forbidden-term denial `provider_token_usage={} (must be empty)`; **REPLAY ORACLE: DETERMINISTIC MATCH — no divergence**; decision records persisted + session-log redirect observed |
| 4 Governed Congregation | 4:00 | 12:28:52→12:29:15 (23 s) | **PASS** | provider pre-check GO; **12/12 harness checks PASS**; congregation execution **21.8 s**; consensus `['ethicist','creative','analyst']`; selected `ethicist`; `governance_outcomes carried: True`; trace hash `c0b37adc46cf7dbca9ef72c76131817f91a72bb94a352f3e890386b761fc04d7`; artefact `exec-0.json` (400419 B); second-window checks PASS |
| 5 Governed Discovery Fabric | 3:45 | 12:29:25→12:29:44 (19 s) | **PASS** | Stage 1: 3× PERSISTED + invalid → `ET-1 … required field absent` (fail-closed, exit 1); Stage 2: in-scope `results: 1` / out-of-scope `denial: true` content-free; Stage 3: baseline fabric, 0 DENIED; Stage 4: `DENIED (fail-closed retrieve)` salmon/dashed → restore → clean node; Stage 5: three-store byte-identity `record_sha256 18949aa16d03471f…`, `ordering_digest 7c40f47b…` (fs+sqlite+postgres); bonus ET-1 duplicate-request beat `record already exists` |
| 6 Close / Re-verification | 0:45 | 12:29:47→12:29:48 (1 s) | **PASS** | replay hash re-asserted `c7143191ce…`; artefact trace hash `c0b37adc…` matches beat-4 receipt; Lattice baseline restored (0 DENIED) |

**Run 1 operator corrections (staging-setup, pre-demo, not in-demo fallbacks):**
1. **Beat 1 staging defect (operator-side):** the `sed` recipe for `typo_stage.chord` initially dropped the closing brace (`stage Complet {`), producing an unrelated parse error at line 41. Corrected to `stage Complet {}` → the expected unknown-stage diagnostic appeared, exactly matching the Scenario A capture. *Platform behaviour was correct throughout; the staging file was wrong.*
2. **Beat 5 runbook defect:** runbook §5 Stage 5 does not create the sqlite store directory → `ET-1 open: create schema: unable to open database file (14)`. Corrected with `mkdir -p /tmp/ad3-s4/sqlite`; sqlite leg then passed. **Runbook amendment recommended (§5 Stage 5).**

---

## 3. RUN 2 — Per-Beat Results (12:29:59 – 12:30:37) — fresh staging, corrected procedure

Fresh `/tmp/ad3-s4` (+ sqlite dir), fresh request ID `s4-disc-alpha-r2`, fresh `/tmp/ad3-verify` + golden re-staging. **Zero corrections, zero unrehearsed fallbacks.**

| Beat | Wall clock | Result | Key evidence |
|---|---|---|---|
| 1+2 | 12:29:59→12:30:03 (4 s) | **PASS** | warning shown; both refusals exact-match captures; **BYTE-IDENTICAL**; `replay hash: c7143191ce…`, golden matched |
| 3 | 12:30:06 (<1 s) | **PASS** | X.9.E002 + zero-token counters; **REPLAY ORACLE: DETERMINISTIC MATCH** |
| 4 | 12:30:10→12:30:22 (12 s) | **PASS** | provider GO; **12/12 PASS**; congregation **11.0 s**; consensus `['ethicist','creative','analyst']`; selected `ethicist`; `governance_outcomes carried: True`; trace hash `32281b01e47c1ac11b660558f3e888f25ee1cf868ab49510f5d5e430bab65227`; artefact `exec-0.json` (398941 B); second-window PASS |
| 5 | 12:30:26→12:30:32 (6 s) | **PASS** | ET-1 admission refusal; scoped result `results: 1` / `ordering_digest 7c40f47b…`; content-free `denial: true`; `DENIED (fail-closed retrieve)` → restore → 0 DENIED; three-store byte-identity `record_sha256 3586b4d74eaac534…` / `ordering_digest 7c40f47b…`; bonus ET-1 duplicate beat (`s4-disc-alpha-r2` already exists) |
| 6 | 12:30:36→12:30:37 (1 s) | **PASS** | replay hash `c7143191ce…`; artefact trace hash `32281b01…` matches beat-4 receipt |

---

## 4. Repeatability Verdict (AC-3.4 / AC-3.6 bar)

> Runbook §7.6: "Repeat until **two consecutive full runs** complete with zero unrehearsed fallbacks."

**BAR MET.** Run 1 and Run 2 completed back-to-back; every beat PASS in both; every fallback in evidence was either pre-authorised (none triggered), scripted (bonus ET-1 duplicate beat, rehearsed), or an operator staging correction applied *before* the beat under rehearsal was executed (Run 1) and eliminated in Run 2. The corrected staging procedure is now canonical and reproduced cleanly in Run 2.

Cross-run determinism observed:
- Golden replay hash identical across sessions and runs: `c7143191ce…`.
- Congregation consensus ranking identical in both runs: `ethicist → creative → analyst`, selected `ethicist`.
- Growth `ordering_digest` identical across runs and all three providers: `7c40f47b…`; `record_sha256` varies only with the fresh request ID (`18949aa1…` for r1, `3586b4d7…` for r2) — exactly the documented request-ID dependence. This is itself a truthful AP-1 talking point.
- Congregation execution variance: **11.0 s / 21.8 s** across the two runs (provider variance, within slot tolerance; narration fills the wait).

## 5. FM-M3 Final Moment Ranking — Full-Rehearsal Validation (v1.0 §3 revision trigger)

Re-affirmed from full-run operational observations (no revision):

| Ranking | v1.0 position | Full-rehearsal evidence | Verdict |
|---|---|---|---|
| Most Memorable | Denied Before the Model | Zero-token denial + deterministic replay oracle reproduced identically in both runs; operationally the most robust beat | **RE-AFFIRMED** (audience confirmation at first public delivery) |
| Most Trust-Building | Same Source, Same Hash | BYTE-IDENTICAL + golden assertion, identical hash across sessions/runs | **RE-AFFIRMED** |
| Most Distinctive | Governed Congregation | Only provider-dependent beat; consensus ranking deterministic across runs | **RE-AFFIRMED** |
| Strongest Closing | Governed Discovery Fabric | Corruption→DENIED→restore→byte-identical growth behaved identically both runs; strongest close beat | **RE-AFFIRMED** |
| Most Fragile | Congregation | Provider variance 11–21.8 s; single provider-dependent beat; both runs well inside the 4:00 slot | **RE-AFFIRMED** |
| Most Recoverable | Fabric | Every stage a local command; corruption/restore rehearsed cleanly twice | **RE-AFFIRMED** |

## 6. Findings for the Authority

**F-2 EVIDENCE (both runs) — disposition question returns to the Authority.**
The standing F-2 disposition was "observe; return to the Authority with evidence if the audience cannot see 'one congregation' through the harness-driven staging." Poller evidence (`assets/E2E-RUN1-POLLER.log`, `assets/E2E-RUN2-POLLER.log`):
- **Harness origin (8791):** `exec-0` started event observed live in both runs (`actor_type: cluster`, `provider: ollama`, `model: gemma4:12b`); the harness's own second-window assertions PASS (completion event + artefacts channel match the user-visible execution).
- **Main operator origin (8080):** executions channel stayed at truthful-idle 204 throughout both runs (0 events observed); artifacts channel did **not** reflect the new trace during or after the runs (at 12:29:25, post-Run-1, it still listed the 10:56:44 `exec-0.json`, 398941 B).
- Consequence: the operator second window tells the truthful beat-4 story **only when pointed at the harness origin**. The main operator dashboard does not show the congregation run.
- Decision required: (a) accept the demo posture where beat-4's operator window polls the harness origin (as the harness itself asserts), or (b) commission the F-2 wiring work (one-screen UI → cluster manifest; presence/event propagation to the main origin). No change was made under this tranche; evidence only.
- **POSTSCRIPT (2026-11-23, F-2 Final Disposition): RESOLVED — OPTION (A) ACCEPT DEMONSTRATION POSTURE. No Further Work Required.** The approved posture (beat-4 operator window = harness origin 8791) is now documented in the Operator Runbook §4, Presenter Guide beat 4 and Fallback Matrix FB-OPS. Future programme work may revisit main-origin propagation; outside Alpha readiness scope.

**Runbook amendment (recommended, minor):** §5 Stage 5 must include `mkdir -p /tmp/ad3-s4/sqlite` (sqlite provider location is a directory). Also recommended: record the verified `sed` staging recipes for the two beat-1 typo files in the runbook or Scenario A script to prevent recurrence of the brace-drop staging error.

**Operator hygiene notes (off-stage, no audience impact):** `sutarti stop` subcommand returned HTTP 500 (`/api/cluster/proxy`) against the nohup-started origin and did not stop it; direct process termination worked and connection-refused was confirmed. Runbook §8's Ctrl-C alternative remains the reliable path. The 8080 artifacts channel returns 200 with real stored traces at idle (pre-authorised state); the truthful-idle audience signal is the executions channel's 204.

**Evidence preservation:** pre-existing recorded-run fallback preserved before the live runs: `AD3-SCC-LIVE-REHEARSAL-RECORDED-FALLBACK.log` + `assets/exec-0-recorded-fallback.json`. `AD3-SCC-LIVE-REHEARSAL.log` now holds the Run-2 harness record (12/12). Poller logs preserved in `assets/`.

## 7. AP-1 Attestation

Every number shown in this record was produced by the shown command during the runs above. No fabricated metrics, governance records or telemetry appeared on any demonstration path. Persona confidence/dissent remain pipeline defaults (F-1 relabelling binding per the AP-1 Checklist §1). Governance-present and governance-absent states were reported as observed. Lattice wording: "store", never "participant"; distributed-fabric direction remains labelled-only.

## 8. Sequence Position

Complete: Full End-to-End Rehearsal (**this record**) → FM-M3 validation (§5 above).
Next per the Authority sequence: AC-3.x validation → WP6 24-Hour Recall evaluation pass → ALPHA-DEMO:3 Readiness Review → Closure Determination.
**Standing reminder to the Authority:** ALPHA-D3 baseline commits (chorais + lattice) remain **required before any :3 closure determination**.
