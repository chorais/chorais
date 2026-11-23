# AD3-WP6 — 24-Hour Recall Evaluation (AUTHORITATIVE)

**Tranche:** ALPHA-DEMO:3 · **Date:** 2026-11-23 · **Commission:** AD3-WP6 (APPROVED)
**Governing question:** *"If an informed observer watched the demonstration today, what would they remember tomorrow?"*
**Nature:** memorability/retention evaluation — not implementation quality. All findings are evidence-based, derived from: WP1 narrative v1.0 (spine, WP1B ranking, WP1C truthfulness notes, WP1D variants), WP2A moment scoring, WP3 Lattice assessment (ACCEPTED), scenario scripts, rehearsal observations (Scenario C RC-1..RC-5), FM-M3 findings, and the `AD3-E2E-REHEARSAL-RECORD.md` (2× full-spine PASS).

---

## 1. Observer-Class Findings

### Observer A — Developer

- **Primary memory:** *"The compiler refuses to guess."* Evidence: this is the verbatim developer 24-hour recall anchor from ALPHA-01 §3; the beat's events (named transition refusal, parse error with line/column/token) scored Clarity 5 in WP2A; executed identically in both E2E runs.
- **Secondary memory:** *"Same source, same hash — and I can re-run it."* The checked assertion form (byte-identical runs, golden match, hash `c7143191ce…` stable across sessions) converts trust into something checkable; WP2A Trust 5.
- **Lost message (risk):** the *governance* framing of beat 1 — without the presenter's framing, a developer may file the compiler beat under "good lint tooling" rather than "governance starts at the language". Mitigation: transition line ("Refusal starts at the language. It does not stop there.") must be delivered verbatim.
- **Differentiator:** fail-closed at the language level and determinism as a *checked assertion* — no competing agent toolchain behaves this way.

### Observer B — Operator

- **Primary memory:** *"I watched a request get denied before it ever reached a model — with a signed record, and it cost zero tokens."* Evidence: verbatim operator recall answer (ALPHA-01 §3); WP2A Memorability 5 + Surprise 5; replay-oracle DETERMINISTIC MATCH reproduced in both E2E runs.
- **Secondary memory:** the two-window story — the same execution visible from both seats, correlated by `exec_id` and `trace_hash`, with real telemetry (204 truthful-idle → live events). Evidence: E2E poller capture, harness second-window PASS ×2.
- **Lost message (risk):** the anatomy of the decision records (replay context/metadata fields) — the *fact* of receipts survives; the *structure* will not. Acceptable loss: the replay-oracle match re-proves it live.
- **Differentiator:** governance acts **in advance**, in writing, replayably — receipts, not policy PDFs.

### Observer C — End User

- **Primary memory:** *"I asked one question and three governed specialists answered as one — and I got a receipt."* Evidence: WP2A Memorability 5; RC-2 rehearsal observation that audience attention moves **answer → receipt**; the one-screen journey is the :1 design centre and the only moment carrying Value-5 across all perspectives.
- **Secondary memory:** the receipt itself — the trace hash as "my answer has evidence". Two-second pause on the hash is scripted (Presenter Guide §5.4) precisely to fix this memory.
- **Lost message (risk):** consensus mechanics — the deterministic scored ranking (epistemic scores × weights) risks being remembered as "three AIs voted"; and per F-1 the confidence/dissent values are pipeline defaults, so the presenter must not let the panel numbers become the memory (AP-1 Checklist §1 binding). The sanctioned phrasings keep the ranking — which *is* genuinely derived and reproducible — as the truthful anchor.
- **Differentiator:** a trustworthy answer with visible explanation and a traceable receipt — **why this is not a chatbot** (RC-5). For pure end-user rooms this beat, not the denial, is the sticky moment (WP2A refinement; WP1D §5.3 caveat applies).

### Observer D — Strategic Observer

- **Primary memory:** *"The boundary holds while the fabric grows."* Evidence: the Growth stage (byte-identical `ordering_digest` across filesystem, sqlite, postgres — reproduced in both E2E runs) plus the fixed closing line. WP2A Strategic Value 5; WP3 assessment: the only high-impact position with zero AP-1 risk.
- **Secondary memory:** Governed Congregation as the *shape of the product* — intelligence, orchestration and governance in one frame (Most Commercially Persuasive, evidence-supported).
- **Lost message (risk):** the labelled future-direction line may be remembered as "already distributed" — an AP-1 hazard. Binding controls: WP1C §4.4 wording ("store", never "participant"; direction labelled only), AP-1 Checklist. Presenter discipline is the sole mitigation; no capability change is needed or authorised.
- **Differentiator:** governance framed as the **enabler** of scale — *"governance is not merely constraining the system; it is what lets knowledge and intelligence grow beyond any single store, safely"* (strategic variant lead takeaway, WP1D §5.3).

## 2. Recall Analysis (cross-class)

The demonstration is engineered so that each observer class receives a distinct primary memory, and all four memories are **events witnessed, not claims heard**: a refusal (A), a denial-with-receipt (B), an answered-with-receipt question (C), a growing fabric under an unmoved boundary (D). Each is backed by a checkable artefact the audience may re-run (golden hash, replay oracle, trace hash, digests) — the mechanism by which 24-hour memory becomes durable belief (Presenter Guide beat 6: "Re-run it — the artefacts are yours").

Residual cross-class risks, all presentation-level:
1. Over-claiming the direction line (Observer D) — controlled by WP1C/AP-1 checklist.
2. Beat 1's governance framing lost on developers — controlled by the verbatim transition line.
3. Congregation consensus oversimplified to "voting" — controlled by WP1C §4.2 phrasings ("consensus ranking"; never "voting"/"average").

## 3. FM-M3 Final Confirmation

Re-evaluated against the complete rehearsal evidence (E2E record §5, 2× full-spine PASS):

| Category | Current ranking | Verdict | Basis |
|---|---|---|---|
| Most Memorable Moment | Denied Before the Model | **CONFIRM** | Surprise 5 + verbatim operator recall anchor; reproduced identically in both E2E runs; WP2A end-user refinement retained (Governed Congregation sticky for end-user rooms) |
| Most Trust-Building Moment | Same Source, Same Hash | **CONFIRM** | Checked assertion form; hash stable across sessions and runs; byte-identical digests ×2 |
| Most Distinctive Moment | Governed Congregation | **CONFIRM** | Only single frame showing intelligence + orchestration + governance; consensus ranking deterministic across runs; RC-5 verdict |
| Strongest Closing Moment | Governed Discovery Fabric | **CONFIRM** | Growth + unmoved boundary reproduced ×2; endpoint-independent; carries the synthesis line |
| Most Fragile Moment | Governed Congregation | **CONFIRM** | Sole live-provider dependency; observed variance 11.0–21.8 s in E2E (within slot); F-1/F-2 presentation-level risks with scripted mitigations |
| Most Recoverable Moment | Governed Discovery Fabric | **CONFIRM** | Every stage local; corruption/restore clean in both runs; scripted truthful degradation for the postgres leg |

**No revision.** The v1.0 §3 re-affirmation at the full-rehearsal trigger stands; audience-dependent confirmations complete at first public delivery.

## 4. Lattice Assessment — Beat 5 Message Survival

Assessment question: does Beat 5 communicate **"Governance enables knowledge growth"** without architectural explanation?

**Yes — supported by implemented capability and rehearsal evidence**, with one framing dependency:

- The message is carried by *events*, not exposition: admission refused (ET-1) → discovery denied content-free → DENIED overlay appears on corruption and clears on restore → same envelope, three stores, byte-identical outcomes. The boundary and the growth are both *shown* (N-R3B: shown over explained).
- The fixed closing line synthesises the two halves correctly: *"The fabric shows you the boundary — and the boundary is what lets knowledge grow beyond any single store."* It was stress-tested through the WP3 assessment (Position B adopted) and rehearsed to the point of being scripted verbatim.
- The "greater than the node" claim is presented exactly as classified in WP3: **supported by architectural direction with an implemented seed** (multi-provider envelope, byte-identical outcomes) — the seed is demonstrated; the direction is labelled. This is the truthful maximum and it is sufficient for the strategic memory.
- **Framing dependency:** WP2A scored Beat 5 Clarity 3 for non-architects — the stages need 30–60 s of framing. The message survives the 24-hour test **when the Growth stage is never cut** (already a hard rule: Presenter Guide §2 — never cut Growth; trim Stage 4 to the corrupt moment only) and the closing line is delivered verbatim. If both are honoured, the strategic memory forms; if Growth is cut, the beat degrades to "nice visual" and the enabling-governance message is lost.

## 5. Strategic Question — Direct Answer

> **"Does the demonstration communicate why Chorais matters, or merely what Chorais does?"**

**Why, not merely what.** Every beat pairs a capability with its reason, and the spine is architected so the *why* is stated before it is earned: the cold open names the differentiator ("AI that cannot guess, cannot lie about its evidence, and cannot lose its receipt"); beats 1–5 each *earn* one clause of it (refusal → determinism → governance-in-advance → governed intelligence → governance-enabled scale); beat 6 returns it as three memories plus a re-verification invitation. The programme thesis — *"governed determinism you can watch"* — is the answer to "why Chorais matters", and the evidence chain (E2E record, harness logs, stable hashes) makes the thesis a witnessed property rather than a marketing line. The differentiation is demonstrated, not asserted: at no point does the audience need to take a claim on faith — every claim has a re-runnable artefact attached.

## 6. Narrative-Strength Assessment

| Strength | Evidence |
|---|---|
| Single thesis, six reinforcing beats | Spine fixed through five rehearsal cycles; N-R3A 15-minute rule applied per element |
| Distinct primary memory per observer class | §1 above; ALPHA-01 §3 anchors confirmed |
| Claims are checkable artefacts | Golden hash, replay oracle, trace hash, three-store digests — all reproduced ×2 in E2E |
| Truthfulness engineered into the script | WP1C binding phrasings; AP-1 Checklist gate; F-1/F-3 dispositions honoured in narration |
| Audience-variant depth without structural drift | WP1D variants change emphasis only — sequence and timings unchanged |

Weaknesses (managed, non-blocking): Beat 5 framing cost for non-architects (§4); direction-line over-claim risk (§1 Observer D); consensus-mechanics oversimplification risk (§1 Observer C). All are presenter-discipline items already controlled by WP1C, the Presenter Guide and the AP-1 Checklist.

## 7. Closure-Readiness Recommendation

The narrative objective of ALPHA-DEMO:3 is met on evidence. Recommendation: proceed to the ALPHA-DEMO:3 Readiness Review, taking this evaluation, the AC-3.x validation report and the E2E rehearsal record as the demonstration-quality inputs, with the standing conditions (ALPHA-D3 baseline commits; F-2 disposition) carried into the review.

## 8. Completion Condition

**NARRATIVE OBJECTIVE ACHIEVED.**

Reasoning: the governing question has a concrete, evidence-backed answer per observer class (§1); the FM-M3 ranking is confirmed without revision (§3); the Lattice message survives with a named, already-ruled framing dependency (§4); and the strategic question is answered directly in favour of "why" (§5). The demonstration does not merely show that Chorais works — it leaves, 24 hours later, four distinct witnessed memories that all resolve to the same thesis: governed determinism you can watch.
