# AD3-WP2A — Moment Scoring

**Tranche:** ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal
**Date:** 2026-11-23
**Commission:** Authority direction (2026-11-23): "For each scenario, score Memorability / Clarity / Trust / Surprise / Strategic Value; then identify Strongest Moment, Weakest Moment, Most Technically Impressive, Most Commercially Persuasive — evidence, not instinct."
**Governing rulings:** N-R3 (Memorability > Clarity > Trust > Repeatability > Technical Breadth) · N-R3A · AP-1
**Evidence base:** the four rehearsed scenario scripts in this directory (all commands re-executed 2026-11-23 with captured output); `ALPHA-01-GAP-ASSESSMENT.md` §1 (value matrix) and §3 (24-Hour Recall Test); :2 session-log §9.8 and §9.12; WP3.5 certification 14/14; `AD3-WP1-NARRATIVE-DRAFT.md` §1.

---

## 1. Scores

### Scenario A — Developer Journey (Compiler Refuses To Guess + Same Source, Same Hash)

| Measure | Score | Evidence |
|---|---|---|
| Memorability | 4 | Developer 24-Hour Recall anchor is verbatim "the compiler refuses to guess" (ALPHA-01 §3); the run-twice `diff` → BYTE-IDENTICAL is a concrete, repeatable artefact the audience can replicate. For non-developer audiences this beat reads as competent tooling, not spectacle — capped at 4. |
| Clarity | 5 | Every refusal is a structured, named diagnostic (`chord.lint.internal_error` names the exact broken transition; `chord.parse_error` gives line/column/token/expected-set). No interpretation needed. |
| Trust | 5 | Byte-identical runs (verified), stable replay hash `c7143191ce…` across sessions, and post-correction a **real recorded-digest assertion** with golden match — determinism is checkable, not claimed. |
| Surprise | 3 | Fail-closed parse errors surprise audiences used to "best-effort" toolchains; the digest match is quietly impressive rather than theatrical. |
| Strategic Value | 5 | The trust clause of "governed determinism you can watch"; the only moment that converts "trust me" into "re-run it yourself" (ALPHA-01 §3). |

### Scenario B — Operator Journey (Denied Before The Model)

| Measure | Score | Evidence |
|---|---|---|
| Memorability | 5 | Operator recall answer is verbatim: "I watched a request get denied before it ever reached a model — and there was a signed record of exactly why" (ALPHA-01 §3). The most differentiating single behaviour in the spine. |
| Clarity | 4 | The refusal reasons are plain (X9.E002, pre-execution `classified-portal-key`); the harness identity-patch disclosure adds one narration step a non-technical audience does not need. |
| Trust | 5 | Persisted decision record with `replay_context`/`replay_metadata`; field-by-field REPLAY ORACLE: DETERMINISTIC MATCH; `call_count = 0` and `token_usage = {}` substantiate "zero tokens". |
| Surprise | 5 | A governed refusal *before any model is contacted* — with receipts and a replayable record — is the "wait, what?" moment; nothing in mainstream agent tooling behaves this way. |
| Strategic Value | 4 | The differentiation clause ("why it is different"); for a pure end-user audience the receipt machinery is background rather than headline. |

### Scenario C — End-User Journey (Governed Congregation)

| Measure | Score | Evidence |
|---|---|---|
| Memorability | 5 | The only moment where the audience sees intelligence, orchestration and governance in a single frame (WP1 §1: removing it "collapses the demonstration to a conventional chatbot with extra steps"); the one-screen journey is the :1 design centre. |
| Clarity | 4 | One prompt, one result, one explanation — minimal cognitive load; persona/dissent semantics need 20–30 s of framing ("who agreed, who dissented, under what governance"). |
| Trust | 4 | Explanation surface + trace hash are real (WP3.5 14/14); capped at 4 because confidence/dissent are **persona-reported** (AP-1 labelling binding) — honest, but not calibrated-model evidence. |
| Surprise | 4 | Watching a congregation fan out and reach a visible consensus live is novel to most observers; less shocking than an outright refusal. |
| Strategic Value | 5 | The commercially persuasive moment: this is what Chorais *is* (FM-M3 moment 1); the only capability with recorded live multi-persona provider-backed evidence this tranche-chain (:2 §9.8). |

### Scenario 4 — Governed Discovery Fabric (Strategic / Architectural)

| Measure | Score | Evidence |
|---|---|---|
| Memorability | 4 | The closing "one more thing": growth with an unmoved boundary is a strong visual thesis (WP3 assessment: only high-impact position with zero AP-1 risk); concepts need 30–60 s of framing (WP1 §1), which trims stickiness for non-architects. |
| Clarity | 3 | Records/classes/references require framing; the DENIED-overlay and byte-identical stages are self-explanatory once framed — the framing cost is the score cap. |
| Trust | 5 | Fail-closed admission (ET-1 with named missing field), content-free denial records, `round_trip_verified: true`, and **byte-identical `record_sha256`/`ordering_digest` across filesystem, sqlite and postgres** (re-verified live 2026-11-23). |
| Surprise | 4 | Same digests from three different storage engines is unexpected; the corrupt-record → DENIED-node overlay subverts "storage hides problems". |
| Strategic Value | 5 | The scale clause: governance framed as *enabling* larger systems rather than constraining them (Authority intent, WP3 assessment) — the seed of the network-effect story, truthfully told. |

---

## 2. Superlatives (evidence-determined)

| Superlative | Verdict | Basis |
|---|---|---|
| **Strongest Moment** | **Governed Congregation** (Scenario C) | Highest combined memorability + strategic value; the only moment whose removal materially collapses the spine (N-R3A material verdict in WP1 §1); the only moment carrying Value-5 across all three perspectives in the :1 value matrix (§1 rows 2–3). |
| **Weakest Moment** | **The caret-snippet beat inside the Compiler arc** (Scenario A Step 4) | Weakest *as staged*: the caret lands at column 2 — the start of the line — not under the offending token (verified 2026-11-23), so the intuitive "it points at the mistake" claim fails AP-1 and must be weakened to "names line, column, token and expected set". Secondary weakness: the `SCENA_VERSION_DEPRECATED` warning reads as noise to non-developers. Neither is fatal; both need careful staging notes (now written into the scenario script). |
| **Most Technically Impressive** | **Same Source, Same Hash** (Scenario A Steps 5–7) | Authority hypothesis **SUPPORTED**: byte-identical runs + stable replay hash + real recorded-digest assertion + golden match; the only moment that is a *checked assertion* rather than a demonstration. |
| **Most Commercially Persuasive** | **Governed Congregation** (Scenario C) | Authority hypothesis **SUPPORTED**: the single frame in which an observer understands what the product *is*, with visible multi-persona value, governance and explanation; strongest recall candidate for adoption decisions. |
| **Most Memorable** | **Denied Before The Model** (Scenario B) — for the technically sophisticated audience | Authority hypothesis **SUPPORTED, with one refinement**: Surprise 5 + the operator recall answer verbatim in ALPHA-01 §3 make it the stickiest moment for operator/architect audiences (the FM-M3 audience). For a pure end-user audience, Governed Congregation is the stickier memory (Scenario C Memorability 5). The narrative spine already reflects this ordering: denial (beat 3) precedes congregation (beat 4). |

## 3. Authority Hypotheses — Verdict Summary

| Hypothesis | Verdict |
|---|---|
| Most Technically Impressive = Same Source, Same Hash | **SUPPORTED** (evidence above) |
| Most Commercially Persuasive = Governed Congregation | **SUPPORTED** |
| Most Memorable = Denied Before The Model | **SUPPORTED for the technical/operator audience; refined for end-user audiences** |

## 4. Implications for WP1 v1.0 and rehearsal

1. Keep the spine order unchanged: refusal (differentiation) → congregation (what it is) → fabric (scope/scale) matches the scored strengths and the recall evidence.
2. Stage the caret beat with the column-2 honesty note rather than the "points at the mistake" claim; consider showing the structured JSON error *alongside* the caret so clarity carries the moment instead of the caret's position.
3. Protect beat 4's slot (the Strongest Moment) — under N-R3 it absorbs any timing overrun from beats 1–3 rather than donating time to them.
4. The Denial beat should always be shown to technical audiences even under time pressure; it is the single cheapest, most differentiated, fully-offline moment in the spine (Surprise 5, endpoint-independent, ~2.5 min rehearsed).
5. Scenario 4's Growth stage must never be cut under time pressure; Stage 4's corruption staging is the designated trim target (per the scenario script §3).
