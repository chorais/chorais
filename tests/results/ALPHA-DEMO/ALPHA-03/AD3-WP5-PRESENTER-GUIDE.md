# AD3-WP5B — Presenter Guide (AUTHORITATIVE)

**Tranche:** ALPHA-DEMO:3 · **Date:** 2026-11-23 · **Written against:** `AD3-WP1-NARRATIVE-V1.md` (authoritative script)
**Objective: consistency of delivery.** Every sentence below has a rehearsed basis. Deviate from the book only within the audience variants (§7). The AP-1 Checklist (`AD3-WP5-AP1-CHECKLIST.md`) is binding on every delivery.

Narrative centre, said in the cold open and earned by the close: **"Governed determinism you can watch."**

---

## 1. Beat-by-Beat Narrative

### Beat 0 — Cold open (0:00–0:30)

- **Say:** "Chorais is governed AI orchestration — AI that cannot guess, cannot lie about its evidence, and cannot lose its receipt. In the next fifteen minutes you will watch all three of those be true — live."
- **Then stop talking.** Move to the terminal. Do not preview the beats.

### Beat 1 — The Compiler Refuses to Guess (0:30–2:00)

- **Narrate:** type the broken `.chord` live. Run `chord lint`. When it fails, **pause one full second**, then: "The compiler found it before anything ran. It has no imagination."
- Fix it. Run lint again (show the warning too — never hide output). Run `chord visualise`: "And the same compiler explains itself — this graph is generated from the real source, not documentation."
- **Do not** explain language syntax. The event is the refusal, not the grammar.

### Beat 2 — Same Source, Same Hash (2:00–4:00)

- **Narrate:** "Same source, twice." Run `chord run` twice; show `diff` → BYTE-IDENTICAL. Pause. "Identical — every state digest."
- Run the golden comparison: "And determinism here is not a claim. It is a checked assertion — the run verifies itself against a recorded digest. Here is the hash. Re-run it yourself after the demo."
- **Do not** rush the pause after BYTE-IDENTICAL. That silence is the beat.

### Beat 3 — Denied Before the Model (4:00–6:30)

- **Transition in:** "Refusal starts at the language. It does not stop there."
- **Narrate:** submit the unauthorised persona → X.9 block: "Blocked before the provider. In writing — there is the decision record." Submit the forbidden term → denial: "Zero tokens. It refused *before* the model, and it cost nothing to prove."
- Point at the operator window: "The operator sees the same refusal — same records. No policy PDF. A receipt."
- **Do not** enumerate rule syntax. The event is governance acting in advance.

### Beat 4 — Governed Congregation, the one screen (6:30–10:30)

- **Transition in:** "Now the other seat. What does the governed platform feel like to the person just asking a question?"
- One prompt, entered live. While it executes (20–50 s observed), **narrate the operator window** — the operator window during this beat is the **harness origin (127.0.0.1:8791), the approved demonstration posture (F-2 RESOLVED: OPTION A, 2026-11-23)**: "A congregation of three governed specialists is deliberating — analyst, creative, ethicist — through the governed pipeline. Watch the operator window: same execution, live events, no mock-ups." The main-origin (8080) operator view remains truthful-idle during this beat — expected and truthful (AP-1); never present it as a fault.
- On arrival, walk the panel **top-down**: "The answer. Executed by — ethicist won on scored consensus — here is the ranking, deterministic, reproducible. Governance evaluated it. Trace hash — the receipt. Both windows watched the same run."
- **AP-1 binding:** confidence/dissent values are pipeline defaults — say "the consensus weighting the pipeline recorded" / "no dissent was recorded in this run" (never "the persona rated its own confidence"). See Checklist §1.
- **Pause point:** two full seconds on the trace hash before transitioning. This is the programme thesis landing.

### Beat 5 — Lattice: Governed Discovery Fabric (10:30–14:15)

- **Transition in:** "And governance does not stop at execution — it extends to knowledge itself."
- **Stage 1 Known:** persist; then the invalid document: "Admission is fail-closed. A document that cannot answer for itself never becomes knowledge."
- **Stage 2 Discoverable:** in-scope → results. Out-of-scope → "Denied **before** it ever looked. No content evaluated — and the denial itself becomes a content-free record."
- **Stage 3 Connected:** the fabric renders. *(Lineage honesty note if asked: the demo collection alone contributes no edges; the advertisement fixtures carry them.)*
- **Stage 4 Restricted/Denied:** corrupt the record live, re-render: "**The fabric shows you the boundary — and the boundary is what lets knowledge grow beyond any single store.**" Restore it ("and it heals — restored, re-rendered, clean").
- **Stage 5 Growth:** same document, three kinds of storage: "One envelope. Byte-identical outcomes everywhere. The governance boundary did not move to accommodate a bigger fabric."
- **Stage 6 Direction (labelled, 10 s):** "The same envelope governs three kinds of storage today; it is designed so that many stores can join without the boundary moving." — exactly that sentence, labelled as direction. "Store" never "participant".

### Beat 6 — Close (14:15–15:00)

- **Say:** "Everything you saw refused, ranked, hashed, discovered and rendered from real state. Three memories to leave with: it refuses before the model; the same source gives the same hash; the boundary holds while the fabric grows. **Re-run it** — the artefacts are yours."
- Leave the operator window showing the completed run as the room empties.

---

## 2. Expected Timing

| Beat | Slot | Rehearsed actuals | Tolerance |
|---|---|---|---|
| 0 Cold open | 0:30 | — | fixed |
| 1 Compiler | 1:30 | stable (offline) | ±15 s |
| 2 Hash | 2:00 | stable (offline) | ±15 s |
| 3 Denied | 2:30 | stable (endpoint-independent) | ±20 s |
| 4 Congregation | 4:00 | execution 19.8–48.2 s observed; narration fills the wait | ±60 s |
| 5 Fabric | 3:45 | stable (local CLI) | ±30 s |
| 6 Close | 0:45 | — | fixed |

Beat 4 absorbs all variance. If beats 0–3 run long, do not compress beat 4 below 3:30 and never cut beat 5 Growth — trim beat 5 Stage 4 to the corrupt moment only (script §3).

---

## 3. Expected Audience Reaction

- **Beat 1:** mild surprise that a compiler refusing is the *opening* — lean in, don't apologise.
- **Beat 2:** the silence after BYTE-IDENTICAL is where trust forms; some will photograph the digests.
- **Beat 3:** the zero-token denial is the counter-intuitive moment — expect the first audible reaction here.
- **Beat 4:** eyes move **answer → receipt** (rehearsed observation). Expect questions about "which model" — answer: one certified model through a governed route; the differentiation is the governance, not the model.
- **Beat 5:** the DENIED overlay is the "one more thing" reaction; the growth stage lands the strategic message.

---

## 4. Transition Lines (verbatim)

1. → Beat 1: "Let's start where every governed platform must: before anything runs."
2. → Beat 2: "It parsed. It explained. Now — can the same source be trusted to do the same thing twice?"
3. → Beat 3: "Refusal starts at the language. It does not stop there."
4. → Beat 4: "Now the other seat — the person who just wants an answer, and proof it was governed."
5. → Beat 5: "And governance does not stop at execution — it extends to knowledge itself."
6. → Beat 6: "That's the demonstration. Here is what to remember."

---

## 5. Pause Points (deliberate silences)

1. After the beat-1 lint refusal (1 s) — let the refusal register.
2. After BYTE-IDENTICAL (2 s) — the trust beat.
3. After the zero-token denial (1 s) — the differentiation beat.
4. On the trace hash at beat 4 (2 s) — the thesis beat.
5. After the DENIED overlay at beat 5 (1 s) — the boundary beat.

---

## 6. Recovery Paths (never show uncertainty)

Every failure has a rehearsed line and action — see `AD3-WP5-FALLBACK-MATRIX.md` for the full matrix. The three you must know by heart:

- **Provider down / congregation fails:** "Let me show you the recorded governed run instead — a live run captured earlier today, hash and all. The governance story is identical; I'll say plainly this one is recorded." → run/point to `AD3-SCC-LIVE-REHEARSAL.log` evidence. **Never** present a recorded run as live; **never** re-roll silently.
- **Beat 5 staging failure:** every stage is a local CLI command — re-run it; if a store is broken, drop to the recorded transcript and say so. Beat 5 cannot strand the demo.
- **Operator channel shows nothing:** the empty state is truthful (204, idle) — narrate it as "the channels are live and quiet until an execution runs", then proceed; the match appears with the completion event.

**The rule under all recoveries:** name the state truthfully in one sentence, move to the fallback without apology, and continue the narrative.

---

## 7. Audience Variants (emphasis only — sequence unchanged)

Full definitions in v1.0 §5. Delivery notes:

- **Developer-heavy:** give beats 1–2 full depth ("run it yourself" invitation); compress beat 3 to "the runtime refuses the way the compiler refused — with a receipt"; foreground the trace hash in beat 4; beat 5 → admission gate + corruption stages only.
- **Operator-heavy:** give beats 3–4 full depth (decision-record anatomy, exec_id/trace_hash correlation between windows); compress beats 1–2; beat 5 → content-free denial + DENIED overlay + Growth.
- **Strategic:** compress beats 1–3 into a 2-minute framing arc (one live moment each); give beats 4–5 the time; close on Growth + the labelled direction line. For non-technical rooms, lead beat 4's stickiness — the congregation, not the denial, is the memorable moment for end users.
