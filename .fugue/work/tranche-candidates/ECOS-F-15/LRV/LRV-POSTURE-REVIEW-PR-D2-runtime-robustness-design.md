# LRV-POSTURE-REVIEW-PR-D2
# ECOS-F:15 — POSTURE-REVIEW-01 PR-D2: Runtime Robustness Design

Status: CANDIDATE — prepared for Authority acceptance under AUTHORITY-ECOS-F-15-LRV-POSTURE-REVIEW-01 §10. The design was executed under commission §3 delegated implementation discretion; this pack records the design of record for Authority review.

## 1. Design Principles (from commission §2/§6)

1. **The runtime never rewrites content.** Every recovery mechanism observes, refuses, or retries — it never edits, corrects, or re-derives a provider document. The provider owns its content; the runtime validates it (RS-10) and now additionally *senses* it.
2. **The gate is a sensor, not a judge.** Only mechanically-declared defect classes trigger retry (Substituted quote-fidelity class; transport/completion refusals). Shape and lesser fidelity findings are disclosed, never acted on. No semantic winner selection exists anywhere.
3. **Every variance source is declared.** The execution salt is appended to the prompt as a declared, recorded, replayable input-side variation. The sampler remains frozen at temperature 0. No provider or sampler randomness is assumed, introduced, or relied upon (AC-PR-5).
4. **Write-once discipline is absolute.** Each attempt owns a fresh write-once capture directory; refused attempts preserve their captures as evidence before any refusal; no capture directory or journal is ever reused or overwritten.
5. **Echo path untouched.** The deterministic provider of record executes exactly as before every amendment; echo journals are byte-identical to the recorded estate (verified 35/35, PR-D5 §2).

## 2. Architecture of Record

```
descriptor → harness → ┌ echo provider  (unchanged, byte-identical)
                       └ llm transport  (salted, recovery loop)
                              │
                              ▼ per attempt (max 3)
   capture dir (write-once, fresh per attempt: base · -a2 · -a3)
     request.json · prompt.txt (final line: EXECUTION SALT: <uuid>)
     response.json · thinking.txt · document.json
     completion.json  ← PR-3: captured before any gate
     transport-error.json ← PR-2: written before refusal, when a failure occurs
                              │
                              ▼ harness-side sensors (post ExecuteProvider)
   quote-fidelity classifier (PR-1): Verbatim/Fringe/Elided/Substituted
     · Substituted (incl. negator elision) → gate-refused, retry
     · Verbatim/Fringe/Elided → disclosed, accepted
   explanation-shape classifier (PR-8): Focused / Explanation Dump
     · disclosure-only — never a retry trigger
                              │
                              ▼ journal (write-once, closed vocabulary)
   optional stages: Provider Recovery (attempt lineage) · Question Coverage (PR-7)
```

## 3. Component Specifications

### 3.1 Execution salt (PR-4)

- Format: UUID-shaped value minted from `crypto/rand` at run start when the run declares none (`-llm-salt` empty); otherwise the declared value of record.
- Carriage: appended verbatim as the final line of every prompt (`EXECUTION SALT: <salt>`), captured in `prompt.txt`, recorded in the attempt lineage and the journal's `Provider Recovery` stage.
- Replay property: the same declared salt over the same conditioned prompt reproduces the prompt bytes byte-for-byte (demonstrated, PR-D5 §5). The salt is the Authority-approved alternative to sampler seeding: input-side variation that "nudges the pinball" away from a corruptible outcome while permitting byte-for-byte prompt replay when reused.
- Refusals: a live provider constructed with an empty salt is refused (typed ET-1) — no live execution exists without a declared or minted salt.

### 3.2 Bounded recovery loop (PR-5)

- Maximum 3 attempts per run (`llmMaxAttempts`); attempt 1 captures into the derived capture directory, retries into `-a2`/`-a3` suffixed fresh directories (matching the S9 attempt-lineage convention).
- Attempt 1 binds the run's declared salt (or a minted one); every recovery attempt mints a fresh salt — a declared, recorded, replayable input-side variation. The sampler stays at temperature 0 throughout.
- Retry triggers (exhaustive): provider typed refusals (transport, completion); quote-fidelity Substituted-class defects. Everything else accepts.
- Acceptance outcomes: `accepted` · `accepted-with-disclosed-defects` (gate findings present at the final attempt; disclosed, never silently absorbed) · `provider-refused` (lineage preserved, fail-closed after all attempts).
- Prohibited by construction: silent retry (every attempt is journaled), undisclosed prompt mutation (salt declared), answer shopping (only Substituted-class defects trigger; the first defect-free attempt is accepted — no comparison, no selection), semantic winner selection (no such code path).

### 3.3 Quote-fidelity sensor (PR-1)

- Four grades: Verbatim (exact substring), Fringe (present with boundary drift), Elided (present with interior gaps), Substituted (absent in a way indicating word substitution — including negator removal, the O1 meaning-inversion class: elision that removes a negator reclassifies to Substituted).
- Inputs: the returned document's evidence quotes against the descriptor-of-record declared evidence content (the same quotations binding the live transport) — harness-side only, computed immediately after `ExecuteProvider` returns, before any digest-bearing contract is touched.
- Outputs per attempt: fidelity histogram + defect list, carried in the attempt lineage and journal. No runtime contract gained a field.

### 3.4 Explanation-shape sensor (PR-8)

- Two classes: Focused (summary carries the compressed reading; explanation carries the reasoning) and Explanation Dump (the O2 malformation: formatted content filling the explanation with the summary compressed to empty or trivial).
- Disclosure-only: recorded in the attempt lineage and journal; never triggers retry; never refuses. Rationale: an Explanation-Dump document is structurally valid; forcing regeneration on shape alone is the answer-shopping §6 prohibits.

### 3.5 Transport-failure evidence (PR-2) and completion gate (PR-3)

- PR-2: any transport abnormality (connection failure, read failure, non-200) writes `transport-error.json` to the attempt's capture directory before the typed refusal returns — the failure evidence survives the refusal.
- PR-3: the response envelope's completion signal (`done_reason`/`done`/`eval_count`/`prompt_eval_count`) is parsed and captured to `completion.json` immediately after envelope parse. A `done_reason` other than `stop`, or a missing completion signal, is refused fail-closed after capture — an abnormal completion after successful initial submission is no longer indistinguishable from success. This is the WS-F in-flight-failure answer of record.

### 3.6 Journal carriage (PR-7 + recovery lineage)

- Two new optional stages in the closed journal vocabulary: `Provider Recovery` (attempt lineage: index, salt, capture dir, outcome, trigger, fidelity histogram, shape class, defects) and `Question Coverage` (question of record, declared question count, contradiction-visibility posture, binding question subset).
- Live journals only. Echo runs set neither stage — echo journals remain byte-identical to the recorded estate (PR-D5 §2). Recorded journals still verify: digest reproduction is over recorded content, and the vocabulary extension is additive.

## 4. What Was Deliberately NOT Done

- **No runtime contract changes.** No field was added to `ProviderExecution`, RS-10, candidates, engrams, or the governance handoff. All recovery evidence rides capture directories and journal optional stages. Downstream digests are unaffected; recorded estates remain valid without migration.
- **No runtime-side semantic completeness check** (O3 residual): mechanical question-engagement validation is a provider-semantic problem; recommended WS-F destination (PR-D1 §4).
- **No provider-side sampler changes.** Temperature stays 0; no seed plumbing was added to the provider envelope; the salt is the only variance source and it is ours, not the LLM's.
- **No resubmission-on-failure without declaration.** Every retry is journaled with its trigger; the §6 prohibition list is enforced by construction, not convention.

## 5. Deployment Posture (standalone-app answer of record)

The S9 findings were harness-detectable because the LRV harness possessed the descriptor evidence content. The design above moves the sensors into the runtime-adjacent harness layer at the provider seam, where they operate over the same quotations the live transport binds — so a standalone deployment of the runtime plus its live transport inherits: transport-failure evidence preservation, completion-signal validation, bounded declared recovery, fidelity/shape disclosure surfaces, and journal-carried recovery lineage. What remains harness/authority-side is the descriptor-of-record provisioning; the sensors run against whatever declared quotations the deployment binds. The O3 semantic-completeness residual remains a WS-F concern regardless of deployment posture.
