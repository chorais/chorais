# LRV-POSTURE-REVIEW-PR-D4
# ECOS-F:15 — POSTURE-REVIEW-01 PR-D4: Failure Recovery Posture

Status: CANDIDATE — prepared for Authority acceptance under AUTHORITY-ECOS-F-15-LRV-POSTURE-REVIEW-01 §10.

## 1. Estate of Record

All evidence at fresh write-once paths under `lattice/tests/results/ECOS/ECOS-F/Tranche-15-Understanding-Realisation/LRV-POSTURE-REVIEW/`; no accepted estate re-run; no prior workstream result affected — this programme validates only the salting/recovery process (Authority direction of record).

| Estate | Model | Content | Outcome |
|---|---|---|---|
| `journal-f4-echo-posture-review*` | echo | EX-F4 deterministic multi-perspective leg (35 journals + report) | **35/35 journals byte-identical** to the recorded S9 deterministic estate; report differs only by evidence-path carriage; 0 journals carry live-disclosure stages |
| `journal-f4-llm-posture-review-gambler-q1..q4` | gemma4:26b | 4 live conditioned runs through the salted recovery loop | each **3 attempts, accepted attempt 3** (gate-refused Substituted-class defects on attempts 1–2) |
| `journal-f4-llm-posture-review-gambler-q5-llm-captures(-a2)` | gemma4:26b | interrupted run — deliberately stopped (model switch directed by Authority) | orphan captures preserved write-once; no journal; disclosed interruption lineage |
| `journal-f4-llm-posture-review-m12-gambler-q1..q4` | gemma4:12b | 4 live conditioned runs | each **1 attempt, accepted attempt 1** (gate passing; Fringe-class findings disclosed, not retried) |
| `journal-f4-llm-posture-review-m12-gambler-q5-llm-captures` | gemma4:12b | interrupted run — deliberately stopped (re-proof scope directed by Authority: O1/O2/O3 only) | orphan capture preserved write-once; no journal |
| `journal-f4-llm-posture-review-salt-a/b` | gemma4:12b | same-salt pair, declared salt `posture-review-declared-salt-01`, question-qualified unconditioned runs | each 2 attempts, accepted attempt 2; **attempt-1 prompts byte-identical across the pair** |
| `journal-f4-llm-posture-review-transport-refusal-llm-captures*` | gemma4:12b | dead-endpoint run (port 11499) | **3 attempts, all provider-refused, fail-closed; `transport-error.json` in every capture; no journal written** |

Live totals: 10 live journals · 21 captured completions, **all `done_reason: stop`** · **110/110 replay entries `Reproduced`, 0 diverged** · **10/10 journals governance-clean** (governance boundary declared, intakes empty, citations empty) · **0 governance bypass · 0 knowledge fabrication**.

## 2. Failure Classes Now Handled (each with estate-level evidence)

**Quote-fidelity corruption (O1 / PR-1).** Attempt 1 of 26b gambler-q1: `gate-refused — trigger: quote-fidelity substituted-class defects — fidelity Fringe=5,Substituted=2` (journal line 211). The meaning-inversion class is mechanically detected from the returned document against the declared quotations — no agent-side comparison required. Recovery: fresh salt, fresh capture dir, re-generation. Final state of q1: attempt 3 `accepted-with-disclosed-defects — fidelity Fringe=2,Elided=4,Substituted=1` — residual defects are **disclosed in the journal**, never silently absorbed; bounded retries end in disclosure, not concealment.

**Explanation-dump malformation (O2 / PR-8).** The shape sensor ran on every attempt (every journal attempt line carries `shape Focused` or its class); no Explanation-Dump occurred in the live legs, which is the correct posture for a disclosure-only sensor: it reports, it never triggers. The extreme case (empty SUMMARY) was already refused fail-closed pre-journal in the S9 estate; the unit battery re-proves the classifier and the disclosure path.

**Question-scoped omissions (O3 / PR-7).** Every live journal carries the `Question Coverage` stage: `question of record: What should the gambler do at the table?; descriptor declares 5 question(s); declared contradiction posture: contradictions_visible=true`. A standalone reader can now see what coverage was declared and what the run was scoped to — previously invisible.

**Transport failure in flight (PR-2).** The dead-endpoint estate: three captures, each with `transport-error.json` recording `error_class: Transport`, the full error message, and `completion_reached: false` — the failure evidence survives the refusal; no document, no journal, fail-closed.

**Abnormal completion (PR-3).** Every captured completion records `done_reason`/`done`/`eval_count`/`prompt_eval_count` (`completion.json`, captured before any gate); 21/21 `stop` in the estate. Non-`stop` completion is refused fail-closed after capture (unit battery: `done_reason: length` → capture preserved + typed refusal). An in-flight abnormality after successful initial submission is no longer indistinguishable from success.

## 3. Attempt Lineage Discipline (PR-5)

- Attempt 1 captures into the derived capture dir; retries into `-a2`/`-a3` fresh write-once dirs — matching the S9 attempt-lineage convention.
- Attempt 1 binds the declared (or minted) salt; every recovery attempt mints a fresh salt (visible in the journal: three distinct UUID salts for q1 attempts 1–3).
- Every attempt carries: index, salt, capture path, outcome (`gate-refused` / `accepted` / `accepted-with-disclosed-defects` / `provider-refused`), trigger, fidelity histogram, shape class.
- The `Provider Recovery` journal stage is the one-line trust surface: `bounded recovery posture: max 3 attempts, first gate-passing attempt accepted, no semantic retry (POSTURE-REVIEW-01 PR-5; AC-PR-8)`.

## 4. Prohibition Compliance (commission §6)

| Prohibition | Estate verification |
|---|---|
| Silent retry | Every attempt journaled; recovery stage names the attempt count and outcome |
| Undisclosed prompt mutation | Only mutation is the declared salt, captured in `prompt.txt` |
| Answer shopping | First gate-passing attempt accepted; q1 accepted attempt 3 despite residual defects — no cross-attempt comparison exists in code |
| Semantic winner selection | No selection code path; shape disclosure-only; gate fidelity-only |
| Undocumented resubmission | Attempt lineage + journal stage document every resubmission |

## 5. Same-Salt Replay Posture (TD-PR-5)

The salt-a/salt-b pair, identical declared salt `posture-review-declared-salt-01`:

- **Attempt-1 prompts: byte-identical** (`cmp` clean) — the declared input-side variation replays byte-for-byte.
- Attempt-2 prompts: differ — fresh minted salts per recovery attempt (the designed nudge).
- Attempt-1 responses: differ — disclosed under the F-LLM-2 posture of record (temp-0 cross-invocation response identity is not a live-leg property; forcing it would fabricate evidence). The salt claim is about the input path, which is fully deterministic.

This is the commissioned property: the salt permits byte-for-byte replay of the prompt path when reused, and a genuine, declared pathway change when varied.

## 6. Echo Invariant (AC-PR-1)

The 35/35 echo byte-identity over the full EX-F4 multi-perspective estate is the strongest available demonstration that the amendments did not touch the deterministic path of record: every recorded digest invariant executes over byte-identical journals, and the comparative report differs only in the evidence paths it carries. Recorded journals still verify under `journal.Verify` (unit battery), because digest reproduction is over recorded content and the vocabulary extension is additive.
