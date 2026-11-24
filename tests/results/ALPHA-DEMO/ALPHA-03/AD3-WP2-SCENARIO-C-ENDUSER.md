# AD3-WP2 — Scenario C: End-User Journey

**Tranche:** ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal
**Date:** 2026-11-23
**Perspective:** C — End User · **Audience:** non-architectural observer
**Chain:** Ask → Congregation → Answer → Explanation → Trust
**Anchored against:** Governed Congregation (narrative beat 4, 6:30–10:30 — centre of the whole demonstration)
**Core message (AD3-WP4 Scenario 1 anchor):** *Intelligence can be governed without becoming opaque.*
**Cross-mapping:** this script is the demonstration asset for both AD3-WP2 Scenario C and AD3-WP4 Scenario 1; per N-R2 and the :1 finding it is the primary implementation value of the Alpha demonstration ("one screen, one prompt, one congregation, one result, one explanation").
**Governing rulings:** N-R3 · N-R3A · N-R3B · AP-1 · AP-5 · N-R2 ordering · DP-7
**Evidence base:** :2 session-log §9.8 live D2 rehearsal (live provider-backed multi-persona execution) + WP3.5 operator dashboard certification 14/14; end-user surface implemented in :2 (D1–D4); DP-7 endpoint reachability re-verified 2026-11-23.

---

## 1. Preconditions

| # | Precondition | State |
|---|---|---|
| P-1 | DP-7 boundary: remote Ollama at `http://192.168.68.86:11434`, model `gemma4:12b` **only** — the only claimable provider route | Re-check before every rehearsal: `curl -s -m 5 http://192.168.68.86:11434/api/tags` (verified reachable 2026-11-23) |
| P-2 | Runtime startup recipe (as rehearsed in :2 §9.8): `SutartiRuntime` → `runtime.startup()` → `create_sutarti_api(runtime)` → uvicorn, with env `CHORAIS_OLLAMA_ENDPOINT=http://192.168.68.86:11434` | Documented; re-verify at rehearsal |
| P-3 | End-user surface (D1–D4 substrate) serving; one screen showing prompt, congregation, result, explanation | Implemented in :2 (AF-1 PASS) |
| P-4 | Operator dashboard (second window) rendering real execution events only (AC-P33/AC-P35 discipline) | Implemented in :2 (AF-2 PASS) |

## 2. The Script (beat 4 slot, 6:30–10:30)

**Story line:** "Ask one question; a congregation of governed specialists answers as one — and you can watch it happen, from both seats."

### Step 1 — Ask (one screen, one prompt)

Open the end-user surface. Enter **one prompt**. Nothing else is on the screen. No architecture is explained first — the observer sees a question being asked.

### Step 2 — Congregation (watch the governed fan-out)

The declared multi-persona cluster executes through the governed pipeline via the certified DP-7 route (`gemma4:12b`). Persona generations fan out visibly. Second window: the operator dashboard shows the **same execution** from real events (no fixtures — AC-P33 dispositions binding).

### Step 3 — Answer + Explanation (who agreed, who dissented, under what governance)

The result arrives with its explanation surface:

- consensus ordering of persona responses;
- who agreed / who dissented — **labelled persona-reported** (AP-1: never presented as model-calibrated confidence);
- governance outcomes visible on the result;
- arbitration labelled `first_non_empty` (O-R10 respected — no hidden consensus machinery implied);
- **trace hash** on the result.

### Step 4 — Trust (the receipt)

Point at the trace hash and the explanation surface: "Every element of this answer can be traced to a recorded execution with evidence. The operator window and the user window are watching the same run."

## 3. Timing

| Step | Allocation |
|---|---|
| Ask | ~30 s |
| Congregation (fan-out + dashboard) | ~2 min (provider latency dominates; narrate over it) |
| Answer + Explanation | ~1 min |
| Trust (trace hash) | ~30 s |

Total 4:00 against the 6:30–10:30 slot.

## 4. Fallbacks (binding on rehearsal)

- **DP-7 endpoint unavailable** → run the recorded live rehearsal trace (:2 §9.8) + the golden determinism path, and say so plainly (AP-1: "live provider unavailable; here is the recorded governed run"). Never present a recorded run as live.
- **Provider latency blowout** → narrate the operator window during the wait (the waiting is part of the story: governed execution is visible *while* it happens).
- This scenario is the **only spine beat with a live-provider dependency**; every other beat is endpoint-independent (see Scenario A/B/4 scripts).

## 5. AP-1 Annotations (binding)

- Persona confidence and dissent: labelled per the F-1 relabelling (below).
  - **CORRECTED BY LIVE REHEARSAL (2026-11-23, §8 finding F-1):** on the provider cluster path, the container values displayed are pipeline **defaults** (`confidence=0.5, dissent=False` hardcoded in `cognition/engine/orchestrator.py` `execute_personas_via_provider`), not persona self-reports. Presenting them as "persona-reported confidence" would be an AP-1 violation.
  - **RELABELLING APPLIED (2026-11-24, E-4 Narrative Estate Reconciliation, DEMO-AL:2 Final Cycle):** the interim "until relabelled" presenter instruction is **superseded**. The `/personas` surface now labels confidence as "pipeline defaults — not live governance signals" (F-1 relabelling implemented in `presence/src/routes/personas/+page.svelte`; defaults verified at `orchestrator.py` `execute_personas_via_provider` / `runtime.py`). The presenter should describe confidence as "pipeline defaults (epistemic pipeline value, not a live governance signal)" and the "Recorded dissent" line as "no dissent recorded in this run". Relabelling of the underlying default values themselves remains an authority-owned wiring-gap disposition — data preserved, not recalibrated.
- Arbitration: labelled `first_non_empty`.
- No fabricated metrics, decisions, confidence values or telemetry anywhere in the demonstrated path (truthfulness audit dispositions; AC-P33-*, AC-P35-*).
- The operator dashboard shows real execution events only; no fixture-backed surface may appear in the demonstrated path.

## 6. Staging Disclosures

1. DP-7 claim boundary: only remote Ollama `gemma4:12b` is claimable on stage. Never name or imply other providers.
2. The end-user surface is a demonstration-grade experience (:2 AF-1); if asked, present it as "the minimum viable user journey — one screen, one prompt, one congregation, one result, one explanation", not the future product.

## 7. Rehearsal Status

**LIVE RE-REHEARSAL COMPLETE (2026-11-23) — PASS.** See §8. Prior evidence: :2 §9.8 live rehearsal + WP3.5 certification 14/14.

## 8. Live Rehearsal Record (2026-11-23)

Harness: `tests/results/ALPHA-DEMO/ALPHA-03/AD3-SCC-LIVE-REHEARSAL.py` — clean-environment rehearsal driving the real chain: real `SutartiRuntime` + real uvicorn origin + POST `/api/execute` (`actor_type: 'cluster'`, `actor_reference: 'path:tests/results/ALPHA-DEMO/ALPHA-03/assets/alpha-congregation.json'`, congregation `alpha_congregation@1.0.0`, members `analyst@1.0.0`, `creative@1.0.0`, `ethicist@1.0.0`) → governed pipeline → DP-7 route (`ollama` / `gemma4:12b` @ `http://192.168.68.86:11434`, endpoint re-checked before the run) → explanation surfaces → trace evidence. Full evidence JSON: `AD3-SCC-LIVE-REHEARSAL.log`.

### Run record

| | Run 1 | Run 2 (final) |
|---|---|---|
| Checks | 11/12 | **12/12 PASS** |
| Startup (RC-1) | 0.1 s | 0.1 s |
| Congregation execution (RC-4) | 48.2 s | **19.8 s** |
| Total | 48.3 s | **19.9 s** |
| Consensus ranking | ethicist → creative → analyst | ethicist → creative → analyst |
| Selected persona | ethicist | ethicist |
| Trace hash | `c0b37adc46cf7dbca9ef72c76131817f91a72bb94a352f3e890386b761fc04d7` | `32281b01e47c1ac11b660558f3e888f25ee1cf868ab49510f5d5e430bab65227` |
| Trace artefact | `exec-0.json` (400,419 B) | `exec-0.json` (398,941 B) |
| Governance outcomes | present: `{evaluated: true, policy_version: 1.0.0, profile_id: default}` | present (same) |
| Operator second window | completion event matched; artefacts channel empty | completion event **and** artefacts channel matched |

Run-1 single failure was a **harness-side wiring mismatch**, not a product defect: the harness pointed the live bridge's `artifacts_dir` at an unused tempdir while `persist_run_trace_artefact` correctly wrote to the cwd-rooted D4 default `outputs/traces/`; the artefacts channel therefore truthfully reported an empty directory. Harness corrected to the default bridge dir (matching the real demo posture) and re-run clean. Latency variance (48 s → 20 s) is provider-side; both runs inside RC-4.

### RC answers (Authority questions, evidence-based)

**RC-1 — clean environment, no operator intervention: PASS.** The harness starts the runtime and origin from nothing (0.1 s), serves the one-screen surface (GET / → 200, HTML), submits the prompt, and the full chain completes without intervention. Run 2 repeated the run-1 result with a fresh process — repeatability evidenced twice.

**RC-2 — where attention naturally lands: the Answer, then the receipt.** Evidence basis (honest limitation: a solo rehearsal cannot eye-track; this is derived from the surface's panel ordering and the timing structure): the explanation panel leads with **Answer**, then Executed by → Consensus ranking (visible `<ol>`) → Governance outcomes → Confidence → Dissent → Trace hash → Raw output. During Step 2 the user screen has **nothing to watch for 20–50 s** (sequential fan-out, no streaming) — attention drifts to the operator window, which is exactly the two-seat stage device the script already uses. Choreography holds: narrate the congregation over the latency gap, land on the Answer, close on the trace hash.

**RC-3 — weakest points in the flow (three findings, none fabricated-over):**

- **F-1 (AP-1 labelling — highest priority):** the displayed confidence/dissent values are pipeline defaults (`0.5` / `false`, hardcoded at `cognition/engine/orchestrator.py` `execute_personas_via_provider`), not persona self-reports. The consensus ranking itself is **truthfully derived** (deterministic epistemic scores × cluster effective weights: ethicist 0.0657 > creative 0.0617 > analyst 0.0580), but a presenter saying "each persona rated its own confidence" would be untruthful. §5 annotation corrected. Disposition candidate: relabel the panel fields (wiring gap) — for the Authority to commission; no implementation performed in rehearsal.
- **F-2 (UI wiring gap):** the one-screen congregation page (`presence/src/routes/congregation/+page.svelte`) sends `actor_type: 'persona'` / `analyst@1.0.0` — a **single persona** — while the cluster manifest path is proven live end-to-end by this rehearsal. Scenario C as staged is currently **harness-driven**, not UI-driven. Disposition candidate: point the page at the cluster manifest (small controlled implementation). Flagged; not implemented.
- **F-3 (governance beat thinner than the story):** `governance_outcomes` on this path is one truthful line (`evaluated: true, policy_version: 1.0.0, profile_id: default`) — real evaluation, no per-persona governance decisions. The "under what governance" beat has less visible substance than the Scenario 2/3 denial stories. Mitigation for stage: keep Scenario C's governance emphasis on the receipt + second window; leave the rich governance narrative to the Denied Before The Model beat.

**RC-4 — ≤ 4 minutes: PASS with margin.** Total 19.9 s (run 2) / 48.3 s (run 1) against the 240 s question; the script's 4:00 allocation absorbs a 7× latency blowout. Compression points identified but **not needed**: (a) 2-member congregation would cut ~1/3 of fan-out time; (b) the elapsed-timer narration device remains available if provider latency degrades on stage.

**RC-5 — "why this is different from a chatbot": SUPPORTED, with one condition.** The surface genuinely carries the differentiators: three named governed specialists deliberating as one congregation; a deterministic, reproducible consensus ranking with visible scores; a governance evaluation stamp; a trace hash resolving to a ~400 KB persisted evidence artefact (`outputs/traces/exec-0.json`, verified on disk); and an operator window watching the *same* execution from real events. **Condition:** the presenter must anchor memorability on ranking + receipt + two windows — **not** on the confidence/dissent fields (pipeline defaults, F-1). A chatbot shows an answer; Chorais shows *which governed specialist won, by what scored consensus, under what policy, with a receipt you can re-verify*. That contrast survives the 24-Hour Recall Test provided F-1 is never oversold.

### Verdict

Scenario C is **demonstration-ready as a harness-driven arc** and rehearsed twice from clean environments. The single blocking dependency for the *UI-driven* story is F-2 (one-screen → cluster manifest wiring); F-1 relabelling is required before any presenter script mentions persona-reported confidence. Both are small, evidenced dispositions for the Authority — neither expands scope beyond ALPHA-DEMO:1 findings.
