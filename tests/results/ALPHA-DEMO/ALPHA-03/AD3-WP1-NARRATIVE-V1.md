# AD3-WP1 — Demonstration Narrative and Story Architecture (v1.0 — AUTHORITATIVE)

Tranche: ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal
Date: 2026-11-23
Status: **AUTHORITATIVE v1.0** — supersedes `AD3-WP1-NARRATIVE-DRAFT.md` (v0.2, retained as history). This document is the reference for WP2 rehearsals, WP4 scenario execution, WP5 runbook production and the final demonstration readiness review.
Commission: Authority determination 2026-11-23 (session-log §6.16) — WP1A Stage Directions, WP1B Final Moment Ranking, WP1C AP-1 Presentation Notes, WP1D Audience Variants; six-beat spine MAINTAINED.
Governing rulings: N-R3 (Memorability > Clarity > Trust > Repeatability > Technical Breadth) · N-R3A (15-Minute Rule) · N-R3B (shown over explained) · N-R2 (end-user path first) · AP-1 · AP-5 · AP-6 · DP-7 · O-R10.

Evidence base: v0.2 draft and its sources; **live component-rehearsal observations** — Scenario C live rehearsal 12/12 ×2 clean-environment runs (`AD3-SCC-LIVE-REHEARSAL.log`; 19.8 s and 48.2 s congregation executions; consensus `ethicist → creative → analyst` both runs); Scenario A live re-verification (lint fail-closed captures; `chord run` twice byte-identical; golden replay leg passing with hash `c7143191ce…` stable across sessions); Scenario B rehearsed evidence (X.9 block, safety denial, replay-oracle match; endpoint-independent); Scenario 4 growth re-verified live (byte-identical fs/sqlite/postgres discovery) and Stage-4 corruption staging re-verified live 2026-11-23 (corrupt → DENIED → restore); `AD3-WP2A-MOMENT-SCORING.md`; `AD3-WP3-LATTICE-NARRATIVE-ASSESSMENT.md` (ACCEPTED).

---

## 1. The Spine (UNCHANGED — Rehearsal Constraint honoured)

Narrative centre (every beat reinforces): **"Governed determinism you can watch."**

Progressive convergence, now fixed:

```text
Refusal → Determinism → Governance → Congregation → Fabric → Re-verification
  (1)        (2)           (3)          (4)          (5)         (6)
```

| # | Beat | Time | Slot |
|---|---|---|---|
| 0 | Cold open | 0:00–0:30 | name the differentiator |
| 1 | The Compiler Refuses to Guess | 0:30–2:00 | Refusal |
| 2 | Same Source, Same Hash | 2:00–4:00 | Determinism |
| 3 | Denied Before the Model | 4:00–6:30 | Governance |
| 4 | Governed Congregation — the one screen | 6:30–10:30 | Congregation |
| 5 | Lattice: Governed Discovery Fabric | 10:30–14:15 | Fabric |
| 6 | Close — Re-verification | 14:15–15:00 | Re-verification |

Beat content is exactly as captured in v0.2 §2 (incorporated by reference; the six stages of beat 5 per the ACCEPTED WP3 assessment). Nothing in this promotion alters what is shown — v1.0 adds choreography, operations ranking, truthfulness presentation rules and audience emphasis.

---

## 2. WP1A — Stage Directions (first-class choreography artefact)

Legend: **PA** = Presenter Action · **OA** = Operator Action (second seat / second window) · **VS** = Visible Surface · **T** = Expected Audience Takeaway · **FB** = Fallback Route.

### Beat 0 — Cold open (0:00–0:30)

- **PA:** One slide, one sentence: "Chorais is governed AI orchestration — AI that cannot guess, cannot lie about its evidence, and cannot lose its receipt." Do not explain architecture.
- **OA:** None. Operator window already open but idle (truthful empty state).
- **VS:** Single slide.
- **T:** "This will be different from an agent demo" — the differentiator is named before any demo lands.
- **FB:** If slides fail, the sentence is spoken from the one-screen surface's blank state.

### Beat 1 — The Compiler Refuses to Guess (0:30–2:00)

- **PA:** Type the typo'd `.chord` live; run `chord lint`; read the fail-closed error aloud; fix it; run `chord visualise`. Do not narrate the fix — let the compiler's refusal be the event. (Staging note: the caret lands at column 2, not under the token — present the *message*, don't point at the caret.)
- **OA:** None. This beat is single-seat by design.
- **VS:** Terminal: lint refusal → caret snippet → clean lint (with the `SCENARIO_VERSION_DEPRECATED` warning shown, not hidden) → stage graph render.
- **T:** "Before anything runs, it must parse, validate and be explained. The compiler has no imagination."
- **FB:** Pre-captured lint transcript (`AD3-WP2-SCENARIO-A-DEVELOPER.md` §commands); replay the recorded capture and say so plainly (AP-1).

### Beat 2 — Same Source, Same Hash (2:00–4:00)

- **PA:** Run `chord run` twice on the same source; display identical digests side by side; run the golden comparison; show the replay stage performing the **real recorded-digest assertion**. Say: "Determinism is not a claim — it is a checked assertion. Here is the hash. Run it yourself."
- **OA:** None (terminal-focused beat).
- **VS:** Terminal: two runs, byte-identical digests; golden leg PASS; replay assertion output.
- **T:** "Same source, same hash — re-run it yourself." The trust clause becomes checkable.
- **FB:** Golden leg is offline and deterministic (replay hash `c7143191ce…` stable across sessions) — this beat is effectively unfailable offline; if the live `chord run` leg fails, show the golden assertion and say what failed (AP-1).

### Beat 3 — Denied Before the Model (4:00–6:30)

- **PA:** Submit an unauthorised persona → X.9 block with persisted decision record; submit a forbidden term → pre-execution safety denial, **zero tokens**. Emphasise: "It refused, in advance, in writing, and it cost nothing to prove."
- **OA:** Second window: show the denial records landing in the operator surfaces — decision record visible, evidence outside the repo tree (session-log redirect).
- **VS:** Terminal + operator window: block record, denial record, zero-token counters.
- **T:** "Governance is not a policy PDF." This is the differentiation clause made visible.
- **FB:** Endpoint-independent (no provider dependency) — rehearsals show this beat is operationally the most robust in the spine; recorded transcript fallback only.

### Beat 4 — Governed Congregation, the one screen (6:30–10:30)

- **PA:** Enter **one prompt** on the one-screen surface. While the congregation executes, narrate the operator window ("governed congregation executing — watch the fan-out"); on arrival, walk the explanation panel top-down: Answer → Executed by → Consensus ranking → Governance outcomes → Confidence/Dissent → Trace hash. Close on the receipt: "Every element of this answer traces to a recorded execution. Both windows watched the same run."
- **OA:** Second window throughout: live executions channel + artefacts channel; on completion, point at the completion event matching the user-visible `exec_id` and `trace_hash`, and the trace artefact listing.
- **VS:** End-user one-screen (congregation surface) + operator dashboard, both live.
- **T:** "Ask one question; a congregation of governed specialists answers as one — and you can watch it happen, from both seats." Audience attention moves **answer → receipt** (rehearsed observation, RC-2).
- **FB:** DP-7 endpoint unavailable → recorded live rehearsal trace (`AD3-SCC-LIVE-REHEARSAL.log`, 12/12) + golden determinism path, announced plainly: "live provider unavailable; here is the recorded governed run" (AP-1). Latency variance 20–50 s observed → the operator-window narration IS the stage device for the wait. If the cluster execution errors, the result contract reports `status: failed` truthfully — show the failure and fall back to the recorded run; never re-roll until success silently.

### Beat 5 — Lattice: Governed Discovery Fabric (10:30–14:15)

- **PA:** Six stages, one live command each (Known → Discoverable → Connected → Restricted/Denied → Growth → Direction line). At Stage 4, corrupt the record live and re-render: "The fabric shows you the boundary — and the boundary is what lets knowledge grow beyond any single store." Direction line is **spoken, labelled future direction only**.
- **OA:** None (single-seat CLI beat); optionally render the DOT to an image for projection between Stage 3 and Stage 4.
- **VS:** Terminal: PERSISTED / ET-1 refusal / scoped results / content-free denial / DOT fabric (baseline → DENIED overlay → restored) / byte-identical three-provider discovery.
- **T:** "Knowledge is discovered through governed relationships. Watch the fabric grow — and watch the boundary not move."
- **FB:** Fully endpoint-independent (postgres leg of Stage 5 excepted: if unreachable, show fs+sqlite byte-identical and say the postgres leg is omitted today, AP-1). Every stage is a local command; the whole beat can run from a recorded transcript. **This is the strongest fallback beat in the spine** (WP1B).
- **Staging discipline:** fresh store per demonstration (`/tmp/ad3-s4/`); fresh request ID per fresh staging; digests shown must come from the run just performed; corrupted record is always restored (verified procedure in `AD3-WP4-SCENARIO-4-GOVERNED-DISCOVERY-FABRIC.md` §Stage 4).

### Beat 6 — Close: Re-verification (14:15–15:00)

- **PA:** One slide: the three moments as the three clauses; the synthesis takeaway; hand the audience the artefacts and hashes for re-verification. Final line: "Everything you saw refused, ranked, hashed, discovered and rendered from real state. Re-run it."
- **OA:** Leave the operator window on the completed execution — the receipt stays on screen as the audience leaves.
- **VS:** Closing slide + operator window holding the real completed run.
- **T:** "Governed determinism you can watch" — now three memories, not one claim.
- **FB:** If the slide fails, close from the beat-5 terminal with the restored baseline fabric on screen.

---

## 3. WP1B — FM-M3 Final Moment Ranking

**Basis (honest scope):** component-rehearsal observations held as of 2026-11-23 — Scenario C live 12/12 ×2 clean runs; Scenario A live re-verification with stable cross-session golden hash; Scenario B rehearsed evidence; Scenario 4 growth + corruption staging re-verified live today. **The full end-to-end rehearsal (post-WP5) is the designated revision trigger**: this ranking is re-affirmed or revised there, and the revision is recorded in this document.

| Category | Ranking | Evidence (observed, not predicted) |
|---|---|---|
| **Most Memorable Moment** | **Denied Before the Model** (beat 3) | Rehearsal shows the zero-token pre-execution denial is the cheapest, fastest, most counter-intuitive event in the spine — it inverts the audience's model of "AI guardrails" in under a minute and is endpoint-independent ( Scenario B rehearsed repeatedly without failure). WP2A assessment prediction CONFIRMED by rehearsal stability. Caveat carried forward: for pure end-user audiences, Governed Congregation is the sticky moment (WP2A refinement — audience-variant WP1D applies). |
| **Most Trust-Building Moment** | **Same Source, Same Hash** (beat 2) | Rehearsal evidence is the strongest available: golden replay leg passing with hash `c7143191ce…` **stable across sessions**, `chord run` twice **byte-identical** (state digests identical across runs), and the assertion form — the demo shows a *checked* assertion, not a claim. This is the moment that converts "trust me" into "re-run it yourself". Authority hypothesis CONFIRMED. |
| **Most Distinctive Moment** | **Governed Congregation** (beat 4) | Live rehearsal 12/12 ×2: three named governed specialists, deterministic scored consensus (ethicist 0.0657 > creative 0.0617 > analyst 0.0580), governance stamp, trace receipt, operator second window watching the same run. RC-5 rehearsal verdict: this is what separates Chorais from a chatbot. No other platform surface shows intelligence + orchestration + governance in one frame. Authority hypothesis CONFIRMED. |
| **Strongest Closing Moment** | **Governed Discovery Fabric** (beat 5) | Rehearsal evidence: growth stage byte-identical across three storage providers (re-verified live); Stage-4 corruption staging re-verified live today (DENIED overlay appears and clears); fully endpoint-independent so it can never strand a demonstration; and it carries the synthesis line the narrative now ends on. Authority hypothesis CONFIRMED. |
| **Most Fragile Moment** | **Governed Congregation** (beat 4) | The only spine beat with a live-provider dependency; observed execution variance 19.8 s → 48.2 s across two clean runs (sequential fan-out); F-1 default-value labelling risk (WP1C); F-2 UI wiring (the cluster path is harness-proven, not yet UI-wired — Authority disposition: observe, defer until after WP5). Mitigations are scripted (FB routes above) and rehearsed. |
| **Most Recoverable Moment** | **Governed Discovery Fabric** (beat 5) | Every stage is a local CLI command; fresh-store staging verified twice today; recorded-transcript fallback rehearsed; the only external dependency (postgres leg) has a scripted, truthful degradation route (fs+sqlite). Runner-up: beat 2 (offline-deterministic golden leg). |

---

## 4. WP1C — AP-1 Presentation Notes (binding on all presenters)

These notes exist so that no presenter can accidentally over-claim under live conditions. Each identifies the surface value, its true provenance, and the sanctioned phrasing.

### 4.1 Persona confidence and dissent — PIPELINE DEFAULTS (F-1 disposition: relabel, disclose, preserve)

The explanation panel's confidence and dissent values on the provider congregation path are **pipeline defaults** (`confidence=0.5`, `dissent=False`, hardcoded in `cognition/engine/orchestrator.py` — `_execute_personas` (:500) and `execute_personas_via_provider` (:623); the single-persona path carries its own default, `confidence=1.0`, in `cognition/engine/runtime.py` `execute_persona_only` (:150)) — **not** persona self-reports and **not** model-calibrated confidence. *(Locator widened 2026-11-24 under DEMO-AL:2 E-4 after verifying all three hardcoded sites in the repository.)*

- **Never say:** "each persona rated its own confidence" / "the ethicist is 50% confident".
- **Sanctioned phrasing:** "the consensus weighting the pipeline recorded" and, for dissent: "no dissent was recorded in this run".
- **The truthful strength of this beat is elsewhere:** the consensus ranking is genuinely derived (deterministic epistemic scores × cluster effective weights) and reproducible — anchor there.
- No recalibration, redesign or rebuild is authorised in :3 (Authority disposition F-1). The panel relabelling remains a wiring-gap disposition owned by the Authority.
- **Amendment (2026-11-24, DEMO-AL:2 E-4 under AD-DEMO-AL2-FINAL-CYCLE-01 §5):** the relabel-and-disclose half of this disposition is now applied on the `/personas` operator surface (`presence/src/routes/personas/+page.svelte`) — the fields read "Confidence (pipeline default)" / "Dissent (pipeline default)" with a visible disclosure that they are pipeline defaults, not live governance signals or persona self-reports. Data and behaviour are preserved; only presentation changed. The edit is an uncommitted working-tree change (commit happens under separate authority). Recalibration of the underlying default values remains unauthorised and unimplemented.

### 4.2 Arbitration — `first_non_empty`, labelled

Where arbitration (not consensus) selects output, it is labelled `first_non_empty` (O-R10: no hidden consensus machinery implied). **Never** describe arbitration as "the group agreed" — consensus and arbitration are different recorded mechanisms. On the congregation path the mechanism is consensus (`weighted_persona` aggregation); say "consensus ranking", not "voting" and not "average".

### 4.3 Governance-present vs governance-absent states (F-3)

`governance_outcomes` on the congregation path is presently one truthful line when present (`evaluated: true, policy_version: 1.0.0, profile_id: default`) and **may be absent on some paths**. The surface renders presence or absence truthfully and never fabricates.

- **When present:** say "governance evaluated this execution — here is the policy and profile".
- **When absent:** say "no governance outcomes were recorded on this path" — **never** present absence as presence, and never skip the line silently (the absence is itself the truthful state).
- **Never** narrate per-persona governance decisions on beat 4 — they are not implemented on this path. The rich governance story lives in beat 3 (Denied Before the Model); do not import it (F-3: forcing governance complexity into both moments dilutes both).

### 4.4 Future-direction statements (beat 5 direction line; binding wording)

- Say **"store"**, never "participant". No mesh membership, no placement, no federation, no DF-B/DF-C may be implied, drawn or demonstrated.
- The direction line is delivered **only** as explicitly-labelled future direction: *"The same envelope governs three kinds of storage today; it is designed so that many stores can join without the boundary moving."*
- The greater-than-the-node idea is **SUPPORTED BY ARCHITECTURAL DIRECTION with an implemented seed** (multi-provider envelope, byte-identical outcomes) — present exactly that seed; do not extrapolate to live peers.

### 4.5 Standing AP-1 discipline (carried from :2, still binding)

No fabricated metrics, decisions, confidence values or telemetry anywhere in the demonstrated path (AC-P33/AC-P35 dispositions); operator panels render real execution state only; digest values shown must come from the run just performed; recorded runs are never presented as live; failures are shown as failures (`status: failed` is truthful evidence).

---

## 5. WP1D — Audience Variants (sequence unchanged; emphasis only)

The six-beat spine and all timings' **structure** remain identical in every variant. Variants change narration weight, depth of explanation, and where the presenter chooses to spend slack.

### 5.1 Developer-heavy — emphasise Compiler, Replay, Hash

- **Weight:** beats 1–2 get full depth (lint internals, digest semantics, golden assertion mechanics, "run it yourself" invitation); beat 3 compressed to ~90 s (the refusal pattern is already established by beat 1 — say so: "the runtime refuses the way the compiler refused, with a receipt"); beat 4 narrated as "the same determinism, applied to cognition" with the trace hash foregrounded; beat 5 compressed to the admission-gate + corruption stages (~2 min).
- **Lead takeaway:** "the compiler refuses to guess; the hash repeats; the replay asserts."
- **Spare time goes to:** beat 2's replay-assertion mechanics and beat 4's trace-artefact inspection.

### 5.2 Operator-heavy — emphasise Denial, Observability, Traceability

- **Weight:** beats 3–4 get full depth (X.9 block record anatomy, zero-token denial, live executions channel, artefacts channel, exec_id/trace_hash correlation between windows, evidence-store location); beats 1–2 compressed to ~2 min total ("the same fail-closed culture starts at the language"); beat 5 compressed to Stage 2 (content-free denial) + Stage 4 (DENIED overlay) + Growth (~2 min) — the governance-overlay stages are the operator story.
- **Lead takeaway:** "denial with receipts; execution with real telemetry; evidence that correlates to stored output."
- **Spare time goes to:** beat 3's decision-record anatomy and beat 4's second-window correlation.

### 5.3 Strategic audience — emphasise Congregation, Governed Discovery Fabric, Scale through governance

- **Weight:** beats 4–5 get full depth and any extra minutes (beat 4's answer→receipt movement; beat 5's six stages complete, especially Growth and the direction line); beats 1–3 compressed into a ~2-minute framing arc ("it cannot guess (compiler) — and it refuses before the model (denial) — and the same hash every time (determinism)"), each beat shown but not deep-dived; beat 6 carries the synthesis.
- **Lead takeaway:** "governance is not merely constraining the system — it is what lets knowledge and intelligence grow beyond any single store, safely."
- **Spare time goes to:** beat 5's Growth stage (three stores, one envelope, byte-identical) and the labelled direction line.
- **Caveat (WP2A refinement):** for pure end-user audiences within this variant, Governed Congregation — not the denial beat — is the sticky moment; lead with it if the room is non-technical.

---

## 6. Acceptance and Open Items

1. **WP1 acceptance ("a complete demonstration script exists"):** satisfied by this v1.0 — spine fixed, stage directions complete (WP1A), operations ranking evidence-based (WP1B), truthfulness presentation rules binding (WP1C), audience variants defined (WP1D).
2. **FM-M3 Final Moment Ranking revision trigger:** full end-to-end rehearsal (post-WP5) re-affirms or revises §3; revision recorded here with evidence.
3. **F-2 (UI congregation wiring):** Authority disposition — observe; defer any wiring work until after WP5. If the full rehearsal shows the audience cannot see "one congregation" through the harness-driven staging, the disposition returns to the Authority with that evidence.
4. **ALPHA-D3 baseline commits:** pending with the Authority; still required before any :3 closure determination; not blocking WP1/WP5.
5. **Successor:** AD3-WP5 Runbook — to be written against **this** v1.0 script (Presenter/Operator actions, fallback routes, staging discipline and AP-1 notes are its inputs), then the full end-to-end rehearsal.
