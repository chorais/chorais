# LRV-POSTURE-REVIEW-PR-D1
# ECOS-F:15 — POSTURE-REVIEW-01 PR-D1: O1–O3 Final Classification Review

Status: CANDIDATE — prepared for Authority acceptance under AUTHORITY-ECOS-F-15-LRV-POSTURE-REVIEW-01 §10. Classifications are the agent's evidence-based recommendations; the §10 closure verdicts (No Amendment Required / Minor Runtime Amendment / Major Runtime Amendment / Future Workstream Item) remain the Authority's.

## 1. Purpose and Scope

PR-D1 closes the O1–O3 final classification review required by commission §10, folding in the standalone-recoverability analyses delivered in session (now absorbed here per the execution posture of record) and the recovery solutions executed under the §3 delegated implementation discretion. Each finding is classified independently against the four possible §10 verdicts, with the evidence posture of the executed runtime estate (PR-D3/D4/D5) cited.

Findings of record (S9 live scoring report §7; session log 3077):

- **FAL-L-O1** — quote-fidelity corruption (provider transcription drift at temp 0). F1 31/35 docs · F2 25/35 · F3 63/322 quotes · F4 249/336 non-verbatim (85 word-level); meaning-inverting cases (F4 D1 "the wheel has a memory" for "has **no** memory") in exactly bookmaker-q3 + forensic-analyst-q5. No invented records — not fabrication.
- **FAL-L-O2** — explanation-dump malformation (the entire formatted content, including the SUMMARY text, carried inside `explanation` with `"summary": ""`). F1 5 docs · F3 3 docs · F2/F4 0/35.
- **FAL-L-O3** — question-scoped omissions (F4 C2 25/35 with 10 scoped omissions; in-document disclosed where material).

## 2. Standalone Recoverability Analysis (absorbed)

The executor's original analyses, delivered in session against runtime code, established the deployment-posture facts the commission responds to:

**O1 — quote fidelity.** The RS-10 validation seam validates only that an evidence quote is non-empty (`internal/generation/result.go:314` — `trimNonEmpty(ev.Quote)`); it does not compare the quote against the admitted source text. The quote is hashed verbatim into downstream digests (candidate lineage `internal/generation/candidate.go:440`; engram lineage `internal/generation/engram.go:391`), so a corrupted quote propagates through the digest chain as *internally consistent but semantically wrong* evidence — replay, audit and governance all reproduce the corruption faithfully. Standalone-deployment consequence: **less recoverable than in-harness**. The LRV harness detected O1 only by agent-side comparison of captured documents against descriptor quotations — a capability the standalone runtime does not possess, because the runtime deliberately never sees the descriptor evidence content post-admission (the provider owns its content; the runtime validates structure). No mechanical, runtime-side sensor for semantic quote corruption existed.

**O2 — explanation shape.** The RS-10 seam validates summary/explanation presence and vocabulary, not shape. A document whose entire formatted content sits inside `explanation` with an empty `summary` passes structural validation and is journaled. Standalone-deployment consequence: **recoverable only as refusal, not as repair** — and at the time of S9, not even detectable: the ET-1 empty-SUMMARY refusal that stopped EX-F4 attempt 0 fired only because downstream construction (RS-11) refused the empty summary, i.e. detection was accidental and late, not a validated property of the seam.

**O3 — question-scoped omissions.** No runtime surface records which declared questions a provider response actually addresses. The journal records the question of record (J-4, PI-3) but nothing validates that the response engages it. Standalone-deployment consequence: **not recoverable at all** — omission is invisible without an external completeness reference.

**Transport/completion (commissioned alongside O1–O3 in WS-F discussion).** The runtime cannot distinguish a transport failure in flight from a successful completion that produced nothing: a mid-stream abort, a context-size abnormality after successful initial submission, or a `done_reason` other than `stop` all previously surfaced as generic empty-document or parse failures with no failure evidence preserved.

## 3. What the Executed Runtime Estate Now Provides (PR-1..PR-8)

The following was implemented under commission §3 delegated discretion (code of record: `cmd/lrv/recovery.go`, `cmd/lrv/provider_llm.go`, `cmd/lrv/main.go`, `internal/journal/journal.go`, `internal/journal/builder.go`; zero contract changes — no fields added to any digest-bearing contract):

| Area | Mechanism | O addressed |
|---|---|---|
| PR-1 | Quote-fidelity classifier at the provider seam, harness-side, computed immediately after `ExecuteProvider` returns: four grades (Verbatim / Fringe / Elided / Substituted), negator-removal classified as Substituted (the O1 meaning-inversion class), histogram + defects returned per attempt | O1 |
| PR-2 | Transport-failure evidence preservation: `transport-error.json` written to the write-once capture directory before any typed refusal on Post error / read error / non-200 | Transport |
| PR-3 | Explicit completion-signal validation: envelope `done_reason`/`done`/`eval_count`/`prompt_eval_count` parsed and captured to `completion.json`; fail-closed refusal on any non-`stop` completion or missing signal, capture preserved before refusal | Transport / completion |
| PR-4 | Declared execution salt: input-side variation appended as the final prompt line, declared, recorded in the prompt capture and the attempt lineage, fully replayable; sampler frozen at temp 0 — distinct from provider/sampler randomness by construction | O1 (path-shaping) |
| PR-5 | Bounded retry discipline: max 3 attempts; fresh write-once capture directory per attempt (`-a2`/`-a3` suffixes); fresh salt per recovery attempt; full attempt lineage recorded | O1/O2 |
| PR-7 | Question-coverage disclosure: journal optional stage `Question Coverage` carries the question of record, declared question count, contradiction visibility posture and the binding question subset | O3 (disclosure) |
| PR-8 | Explanation-shape classifier (Focused / Explanation Dump), disclosure-only — never a retry trigger, never a judge | O2 |
| Journal | New closed-vocabulary optional stages `Provider Recovery` and `Question Coverage`; live journals only — echo journals byte-identical (35/35 verified, PR-D5 §2) | All |

## 4. Independent Verdict Recommendations (§10)

### O1 — quote-fidelity corruption

**Recommended verdict: MINOR RUNTIME AMENDMENT (implemented; runtime-side sensor added at the seam, disclosed).**

Rationale. The finding was never a contract defect: the runtime correctly preserved the corrupted quote and every digest remained internally consistent. What was missing was a mechanical sensor. The executed estate (PR-D3/D4) demonstrates: (a) quote-fidelity defects are now mechanically detectable per attempt (TD-PR-1); (b) the Substituted class (the meaning-inversion class) triggers a declared, recorded, bounded retry with a fresh salt; (c) recovery attempts are lineage-visible in the journal (TD-PR-4). The sensor is harness-side and disclosure-governed: it never edits content, never selects a winner, never fabricates. The gate is a sensor, not a judge — only the Substituted class triggers retry; Verbatim/Fringe/Elided are disclosed. This is a minor amendment by the commission's own taxonomy: no contract changed, no governance boundary moved, recovery capability materially improved (AC-PR-7).

### O2 — explanation-dumping

**Recommended verdict: MINOR RUNTIME AMENDMENT (implemented; disclosure-only classification added).**

Rationale. O2 is a shape malformation, not a semantic corruption; the runtime already refused the extreme case (empty SUMMARY) fail-closed before the journal. The executed posture adds a mechanical shape classifier (Focused vs Explanation Dump) computed per attempt and disclosed in the attempt lineage and journal. It is deliberately disclosure-only: an Explanation-Dump document is a valid document whose explanation shape is anomalous; forcing a retry on shape alone would constitute the answer-shopping the commission §6 prohibits. The disclosure gives standalone deployments the visibility they previously lacked (the malformation was previously detectable only accidentally and late, via downstream RS-11 refusal).

### O3 — question-scoped omissions

**Recommended verdict: MINOR RUNTIME AMENDMENT (implemented; disclosure surface added) with the semantic-completeness question carried as FUTURE WORKSTREAM ITEM (WS-F).**

Rationale. No runtime can mechanically prove a response *engages* a question — that is semantic completeness, not structure. What the runtime can and now does carry is a declared coverage surface: the question of record, the declared question count, the contradiction-visibility posture and the binding question subset, journaled per live run under the closed-vocabulary `Question Coverage` stage. A standalone deployment reading the journal can now see *what coverage was declared and what the run was scoped to* — previously invisible. Mechanical semantic-completeness validation (did the response address the question?) is a provider-semantic problem belonging to WS-F's reliability work, not to the LRV validation harness; carrying it as a future workstream item is the honest classification.

### Transport/completion visibility (PR-2/PR-3)

**Recommended verdict: MINOR RUNTIME AMENDMENT (implemented).**

Rationale. Transport failures and abnormal completions are now explicitly visible and evidence-preserving: `transport-error.json` before refusal (TD-PR-2), `completion.json` captured before any gate (TD-PR-3), fail-closed on non-`stop` completion. This directly answers the WS-F in-flight-failure question of record: an abnormal completion after successful initial submission is no longer indistinguishable from success — it is captured, classified and refused, with the evidence preserved write-once.

## 5. Cross-Cutting Classification

All three findings share one root property: **the runtime's structural validation was internally consistent with corrupted content**. The recovery solutions do not weaken that property — replay integrity, write-once discipline and governance boundaries are unchanged (PR-D5 verifies: echo estate byte-identical 35/35; live journals' replay stages Reproduced; governance bypass count 0). The amendments add sensors and declared recovery, not adjudication. Accordingly the §10 closure conclusion the evidence supports is:

- O1 — Minor Runtime Amendment (implemented, evidence-backed)
- O2 — Minor Runtime Amendment (implemented, disclosure-only)
- O3 — Minor Runtime Amendment (implemented, disclosure surface) + Future Workstream Item (WS-F) for semantic completeness
- Transport/completion — Minor Runtime Amendment (implemented)

No Major Runtime Amendment is required for any finding: no contract, vocabulary, governance boundary or evidence discipline changed.

## 6. Acceptance Criteria Status (commission §7)

| Criterion | Status |
|---|---|
| AC-PR-1 Replay integrity unchanged | SATISFIED — echo estate byte-identical 35/35 (PR-D5 §2) |
| AC-PR-2 Write-once evidence unchanged | SATISFIED — capture dirs + journals write-once; attempt dirs `-a2`/`-a3` fresh |
| AC-PR-3 Governance boundaries unchanged | SATISFIED — governance bypass count 0 across live leg (PR-D5 §4) |
| AC-PR-4 Deterministic replay preserved | SATISFIED — live journals' replay stages Reproduced (PR-D5 §3) |
| AC-PR-5 Every variance source declared | SATISFIED — salt declared, recorded, replayable; sampler temp 0; no provider randomness assumed |
| AC-PR-6 Failed attempts remain auditable | SATISFIED — refused attempts preserve captures + lineage (PR-D4) |
| AC-PR-7 Recovery capability improved | SATISFIED — bounded salted retries accepted where single attempts gate-refused |
| AC-PR-8 No manufactured perspective divergence | SATISFIED — gate is content-fidelity sensor; shape is disclosure-only; no winner selection anywhere |
| AC-PR-9 No accepted LRV evidence invalidated | SATISFIED — all accepted estates untouched; fresh paths only |
| AC-PR-10 Independent reviewer explainability | SATISFIED — attempt lineage + disclosures record why each attempt failed and why the accepted one passed |

## 7. Thresholds (commission §8)

| Threshold | Status |
|---|---|
| TD-PR-1 Quote-fidelity defects mechanically detectable | SATISFIED (PR-D3/D4) |
| TD-PR-2 Transport abnormalities explicitly visible | SATISFIED (transport-error.json; unit battery) |
| TD-PR-3 Completion state explicitly visible | SATISFIED (completion.json; non-stop refusal battery) |
| TD-PR-4 Recovery attempts lineage-visible | SATISFIED (journal Provider Recovery stage; attempt lineage) |
| TD-PR-5 Replayed estates byte-identical | SATISFIED (echo 35/35; salt-replay posture PR-D5 §5) |
| TD-PR-6 Governance bypass count 0 | SATISFIED (live leg) |

## 8. Carried Items (unchanged by this review)

- S9 live acceptance (Authority's alone) · RB-PC-1 comparability confirmation · strawman 3-vs-4 ruling · FAL-L-O4/O5 classifications · commit decisions (G-12).
- Semantic-completeness validation (O3 residual) — recommended destination WS-F.
- `LRV-CLOSURE-READINESS-02` recommission (commission §11) — recommended after Authority acceptance of the PR-D pack.
