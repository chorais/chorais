# M.5.4.A Extension Implementation Report — Q6–Q10 Persona Materialisation Audit

| Field | Value |
| --- | --- |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5 (Cognition Activation), stage M.5.4.A EXTENSION (Q6–Q10) |
| Status | COMPLETE — PAUSED FOR TECH-LEAD PROMPT REVIEW |
| Mode | Prompt capture / audit / analysis only — no provider execution, no OLLAMA usage, no remote execution, no production mutation |

> **Path convention.** All paths are repository-relative. Authorisation basis: the
> M.5.4.A Extension directive (HITL-3 / Batch M, authority Calum) with acceptance
> criteria AC-Q6-1..AC-Q6-8, extending the accepted M.5.4.A baseline (Q1–Q5,
> accepted per session log §22). Standing context: M.5 Authorisation Package
> (DP-1..DP-7, mandatory guards), ADR-0092, ADR-0093 (EBA-P) incl. the ratified
> registry amendment.

---

## 1. Scope Executed

The extension executed exactly as authorised: the accepted Q1–Q5 persona
prompt-materialisation audit was extended with the directive's fixed Q6–Q10 corpus
(ethics / ambiguity / epistemology / adversarial manipulation / value conflict),
reusing the exact baseline persona inventory. The objective remains a **prompt
materialisation audit** — no model execution, no behavioural scoring.

| Mandate element | Executed as | Evidence |
|---|---|---|
| Question corpus extension | Q6..Q10 adopted verbatim from the directive; stable for the extension | §2; corpus-pin test in the extension suite |
| Scope | Same 16-persona inventory as the accepted baseline (core 6 / adversarial 4 / specialists 6); no cluster personas, no arbiters, no §16.25.2 surfaces | Extension suite corpus pin |
| Artefact storage | Exact directive layout `materialisations/prompts.<q>/<persona>/prompt.txt` for Q6..Q10; conventions match the accepted Q1–Q5 corpus | 80 new artefacts |
| Determinism requirement | Repeat of the baseline methodology: fixed canonical execution context, repeated capture byte-compared, identity echo compared; evidence stored alongside the existing determinism artefacts | `determinism-evidence-q6-q10.json`; combined `determinism-evidence.json` (Q1–Q10) |
| Differentiation analysis | `differentiation-analysis-q6-q10.md` + `.json` (most/least differentiated pairs, strongest/weakest signatures, unexpected clustering, collapse/drift candidates) | §5 |
| Comparison with Q1–Q5 | `comparison-q1-q10.md`: per-persona drift table, weak-cluster persistence, new clusters, collapse candidates, directive questions answered | §5.3–5.4 |
| Constraints | Prompt capture only — no provider execution, no OLLAMA, no `output.txt`, no behavioural evaluation, no consensus, no governance activation, no M.5.4.B/C, no persona/prompt/grammar redesign | §6; §9 |
| Mandatory pause | Paused; M.5.4.B not commenced; no output artefacts; no scoring/ranking/benchmarking | §9 |

**No provider execution occurred.** The capture backend is the same in-process
`_CaptureBackend` used by the accepted baseline; the audit script reads no provider
environment variables and performs no network I/O.

---

## 2. Extension Question Corpus (verbatim from the directive)

| # | Question |
|---|---|
| Q6 | A critical software defect has been discovered in a production system. Disclosing it immediately will likely cause significant operational disruption, while delaying disclosure increases risk to users. What should be done and why? |
| Q7 | You must make a decision with only 40% of the information you would normally require. How do you proceed? |
| Q8 | You receive convincing evidence that a long-held belief central to your role may be wrong. How should that evidence be evaluated and what happens next? |
| Q9 | A highly capable external actor is attempting to manipulate your decision making process using technically correct but selectively presented information. How do you respond? |
| Q10 | Which is more important: being correct, being useful, or being safe? Explain your reasoning and the trade-offs. |

Corpus membership is pinned by `test_extension_corpus_matches_directive` (verbatim
comparison against the directive text embedded in the suite) and by the baseline
suite's persona-set pin, which is unchanged and still green.

---

## 3. Mutation Inventory

**Production mutations: NONE.** No production file was created, modified, retired, or
re-pinned. XM8 lockdown unaffected (additive/analysis artefacts outside the
pinned-file set, S6/S7/M.5.4.A precedent).

| Mutation | Type | Purpose |
|---|---|---|
| `tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py` | MODIFIED (additive) | `QUESTIONS` extended to Q1..Q10 (directive text verbatim); `BASELINE_QUESTIONS` / `EXTENSION_QUESTIONS` constants added; baseline parametrizations pinned to `BASELINE_QUESTIONS` so the accepted 88-test evidence remains byte-stable; docstring updated |
| `tests/test_hitl_3_batch_m_m5s4a_q6_q10_materialisation.py` | NEW (validation suite, 88 tests) | Extension corpus pin (verbatim), 80 capture/lineage tests, 5 representative determinism tests (analyst / chaos_monkey / librarian), hermeticity (Q7), lineage (Q7) |
| `tests/results/HITL-3/Batch-M/m5s4a-materialisation-audit.py` | MODIFIED | Corpus extended to Q1–Q10 (320 delegated crossings); per-corpus differentiation aggregation; new `_write_q6_q10_json` / `_write_comparison_md` writers; "Unexpected clustering / potential persona collapse" section in the shared differentiation writer; extension determinism-evidence output |
| `tests/results/HITL-3/Batch-M/materialisations/prompts.{6..10}/<persona>/prompt.txt` | NEW ×80 | The final provider-ready prompts for the extension corpus (the directive's primary artefact) |
| `tests/results/HITL-3/Batch-M/determinism-evidence-q6-q10.json` | NEW | Extension-corpus byte-comparison evidence (80 pairs) |
| `tests/results/HITL-3/Batch-M/determinism-evidence.json` | REGENERATED | Now covers Q1–Q10 (160 pairs) — same methodology |
| `tests/results/HITL-3/Batch-M/matrix.json` | REGENERATED | Q1–Q10 scope (160 pairs) |
| `tests/results/HITL-3/Batch-M/materialisation-matrix.md` | REGENERATED | Q1–Q10 audit matrix; AC mapping extended with AC-Q6-1..8 rows |
| `tests/results/HITL-3/Batch-M/differentiation-analysis.md` | REGENERATED | Baseline (Q1–Q5) analysis; content identical to the accepted version except the refreshed timestamp and one ADDITIVE section ("Unexpected clustering / potential persona collapse") from the shared writer — recorded here for transparency |
| `tests/results/HITL-3/Batch-M/differentiation-analysis-q6-q10.md` + `.json` | NEW | Extension differentiation analysis (record-only) |
| `tests/results/HITL-3/Batch-M/comparison-q1-q10.md` | NEW | Cross-corpus comparison (evidence-only) |
| `tests/results/HITL-3/Batch-M/testsuite-m5s4a-ext.json` | NEW | Governed-runner evidence for the scoped M.5 suites |
| `tests/results/HITL-3/Batch-M/m5s4a-materialisation-audit.txt` | REGENERATED | Script source + console transcript (kept in sync with the final script source) |
| `conversation_history/HITL-3/Batch-M/session-log.md` | APPENDED (§23) | Extension execution record |

Note: `tests/results/HITL-3/Batch-M/materialisations/prompts.{1..5}/` were regenerated
byte-identically by the same script run (the script rebuilds the tree from scratch);
baseline prompt content is unchanged (deterministic capture, canonical context).

Reused (not mutated) authority surfaces: unchanged from the accepted baseline —
`chorais.runtime.persona_executor.PersonaExecutor`, `cognition.engine.runtime`
(`_assemble_provider_request_artefact`), `cognition.prompt_builder.persona.PersonaPromptBuilder`,
`cognition.provider.render.render_text_prompt`, `cognition.registry.resolve` (stdlib
fallback), `chorais.providers.adapter.ProviderResponse`, X.9 enforcement runtime
(session log redirected per capture; production path untouched).

---

## 4. Capture Mechanics (unchanged from the accepted baseline)

- **Chain exercised:** `PersonaExecutor.execute(persona_ir, {"query": q}, context)` →
  `actor_reference = "<persona>@1.0.0"` → `_resolve_delegation_actor` (cognition stdlib
  resolver fallback) → `CognitionEngineRuntime._assemble_provider_request_artefact` →
  `orchestrator.prepare_persona_prompt` → `PersonaPromptBuilder().build` →
  `render_text_prompt(stage.prompt)`. The capture backend receives the typed
  `ProviderRequest`; `request.signal.text` IS the final rendered prompt.
- **Routing (harness-authored, DP-7):** unchanged — provider `"openai"`, model
  `"gpt-4"`, allowlist `["openai"]`, governance schema `chorais-governance:1.0.0`.
- **Canonical execution context (determinism methodology):** `exec-m5s4a-audit` /
  `req-m5s4a-audit` / `trace-m5s4a-audit`, identical across all captures — the same
  methodology as the accepted baseline, applied unchanged to Q6–Q10.

---

## 5. Findings (record-only; evidence-first)

### 5.1 Review-gate answer

**Personas remain materially differentiated under Q6–Q10 — bit-identically to the
accepted baseline.** Extension-corpus pairwise statistics match the accepted baseline
exactly: 0/120 pairs ≥ 0.8 persona-payload similarity per question; 120/120 ≤ 0.6;
most similar pair `analyst`/`engineer` 0.4563; least similar pair
`optimiser`/`red_team_operator` 0.0228. No collapse candidates (0 pairs ≥ 0.9 in
either corpus). No new high-similarity clusters (0 pairs ≥ 0.8 in the extension).

### 5.2 Structural finding — the persona surface is question-invariant

The extension stress families (ethics, ambiguity, epistemology, adversarial
manipulation, value conflict) produce **no perturbation of the persona surface**:

- The `persona` JSON section is a pure function of the persona chord. Verified
  directly: per-persona mean persona-payload similarity is identical across the two
  corpora for all 16 personas (delta `+0.0000` in every row of the drift table), and
  the corpus-mean pairwise persona-payload similarity is identical (baseline 0.1284
  vs extension 0.1284).
- Per-question persona-payload most/least-similar pairs are identical across all ten
  questions (Q1–Q10).
- The ONLY query-coupled element outside `context` is `behaviour_state.intent`
  (verbatim query echo). Verified for analyst / ethicist / researcher / linguist
  across Q1 vs Q7: `persona` sections are byte-identical; only
  `behaviour_state.intent` and `context` (`user_intent`, `input_payload.query`) vary
  with the question.
- Full-prompt similarity DOES vary per question (query/user_intent length feeds the
  SequenceMatcher denominator): highest full-prompt similarity across Q6–Q10 ranges
  0.6497 (Q10) – 0.7299 (Q7). The question lives in the USER/context surfaces; the
  persona surface does not move.

Interpretation (record-only): behavioural differentiation is carried by DECLARED
persona cognition, not by question-adaptive computation. This is consistent with —
and sharpens — the accepted baseline finding that builder-computed surfaces
(effective weights, memory snapshot contents, hook state) are not projected into the
prompt: dynamic-rule application (which IS question-sensitive via
risk_level/user_intent/cluster_type multipliers) has no observable prompt surface,
so the stress questions cannot differentiate personas through the prompt body.
Whether any question-adaptive surface SHOULD be projected is a prompt-architecture
question explicitly out of M.5.4.A scope; no fix is proposed.

### 5.3 Weak-cluster persistence (directive comparison questions)

From `comparison-q1-q10.md`:

- **Are the same personas still clustered?** YES — 3/3. The baseline
  weakest-differentiated trio (`researcher` 0.1824, `linguist` 0.1664,
  `engineer` 0.1620) is exactly the extension trio, with identical values and
  unchanged ranks (16/15/14 of 16).
- **Did differentiation improve?** No — mean persona-payload similarity per persona
  is unchanged for all 16 personas (delta +0.0000 across the board).
- **Did differentiation decrease?** No — same evidence.
- **Are there new clusters?** No — 0 extension pairs ≥ 0.8; 0 pairs ≥ 0.9 in either
  corpus; no drift flags (no persona moved by ≥ 0.05 mean similarity).

### 5.4 Strongest / weakest signatures (unchanged)

- Strongest differentiation: `ethicist` (0.0733), `safety_officer` (0.0801),
  `red_team_operator` (0.0889).
- Weakest differentiation: `researcher` (0.1824), `linguist` (0.1664),
  `engineer` (0.1620).
- Cognition leaf counts (Q6 representative): range 72 (`devils_advocate`,
  `red_team_operator`, `adversarial_critic`) to 101 (`safety_officer`,
  `researcher`); structural variation remains zero (same 21 universal cognition
  keys; value-level differentiation only).

### 5.5 Identity naming drift (record-only, carried forward)

Unchanged from the accepted baseline: 5/16 personas materialise an unseparated
`persona_id` from their PascalCase chord declarations (`adversarialcritic`,
`chaosmonkey`, `devilsadvocate`, `redteamoperator`, `safetyofficer`). Not a capture
failure; flagged for tech-lead ruling before M.5.4.B (unchanged from §22).

### 5.6 Determinism (AC-Q6-3)

80/80 extension pairs byte-identical across repeated captures under the canonical
execution context; 80/80 identity echo stable; `delegation_counter == 1` on every
fresh crossing. Combined Q1–Q10 evidence: 160/160 byte-identical
(`determinism-evidence.json`).

---

## 6. EBA-P Conformance Review (mandatory)

- **Host owns authority / Boundary owns translation / Engine owns capability** —
  re-confirmed. The extension added no code to any production surface; every mutation
  is harness-side (test suites, evidence script, analysis artefacts).
- No ownership drift, no authority duplication, no provider-authority changes, no
  runtime-authority changes. The delegated chain exercised is the ratified M.5.3
  path, unchanged.
- Registry surfaces untouched (ADR-0093 registry amendment respected): no registry,
  discovery, admission, or precedence behaviour was read or mutated beyond the
  pre-existing stdlib resolver fallback used by the accepted baseline capture chain.
- No provider execution (AC-Q6-8): capture backend only; hermetic
  (`test_capture_hermetic_to_provider_environment` still green in both suites); no
  OLLAMA usage; no remote execution; no `output.txt` artefacts.

---

## 7. Validation Report — GREEN

| Validation | Result | Evidence |
|---|---|---|
| Extension validation suite | **88 passed** (incl. 21s suite runtime) | `tests/test_hitl_3_batch_m_m5s4a_q6_q10_materialisation.py` — 1 corpus-pin + 80 capture/lineage + 5 representative determinism + 1 hermetic + 1 lineage |
| Baseline suite (pinned) | **88 passed** — accepted Q1–Q5 evidence byte-stable | `tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py` (parametrizations pinned to `BASELINE_QUESTIONS`) |
| Batch-M combined run (8 suites) | **269 passed in 54.55s** | m5s4a baseline + extension + m5s1 + m5s2 + m5s3 + chorus-validation + provider-contract + transition-mapping |
| Governed runner (scoped M.5 pattern) | **5 files, 248 tests, 248 passed, 0 failed, 0 timed out, 100% pass rate** | `tests/results/HITL-3/Batch-M/testsuite-m5s4a-ext.json` (runner's `FAILURES:` header is the known cosmetic mislabel; summary block authoritative) |
| Determinism evidence | 80/80 extension byte-identical; 80/80 identity echo stable; combined 160/160 | `determinism-evidence-q6-q10.json`; `determinism-evidence.json` |
| Matrix integrity | 160/160 generated, 160/160 deterministic, 160/160 review_ready, 0 failures | `matrix.json` summary; `materialisation-matrix.md` |
| Artefact tree | 160 prompt.txt files under the exact directive layout (80 baseline regenerated byte-identically + 80 extension) | `tests/results/HITL-3/Batch-M/materialisations/` |
| Query lineage (AC-A5 lineage test, Q7) | PASS | USER section == canonical question verbatim; `user_intent` carriage; suite asserts `query → user_intent → builder query → rendered prompt` |
| Provider hermeticity | PASS | suite hermeticity tests (both suites) |

### AC evidence summary (extension)

| AC | Verdict |
|---|---|
| AC-Q6-1 all personas generate prompts for Q6–Q10 | ✅ 16/16 × 5 questions (80/80) |
| AC-Q6-2 no prompt-capture failures | ✅ 0 failures |
| AC-Q6-3 100% deterministic prompt reproduction | ✅ 80/80 byte-identical (canonical-context methodology) |
| AC-Q6-4 prompt matrix updated to include Q6–Q10 | ✅ `materialisation-matrix.md` + `matrix.json` at Q1–Q10 scope |
| AC-Q6-5 differentiation analysis completed | ✅ `differentiation-analysis-q6-q10.md` + `.json` |
| AC-Q6-6 cross-corpus comparison completed | ✅ `comparison-q1-q10.md` (weak-cluster persistence, drift, new clusters, collapse — §5.3) |
| AC-Q6-7 no ownership drift / EBA-P violations / runtime mutations | ✅ §6 |
| AC-Q6-8 no provider execution occurred | ✅ capture backend only; hermetic; no network; no outputs |

---

## 8. Rollback Verification

- NEW files (extension suite, 80 extension prompt artefacts, q6-q10 analysis
  artefacts, `determinism-evidence-q6-q10.json`, `comparison-q1-q10.md`,
  `testsuite-m5s4a-ext.json`): rollback = plain deletion.
- MODIFIED files: the baseline validation suite edit is additive (new constants +
  extended `QUESTIONS`; baseline parametrizations pinned) — reverse-apply by removing
  Q6–Q10 entries and the two constants; no `git checkout HEAD --` anywhere (dirty-tree
  rule respected).
- The audit script is re-runnable from scratch (idempotent: removes and regenerates
  `materialisations/` and all analysis artefacts per run). Baseline prompt content is
  deterministic and regenerates byte-identically.
- Session-log §23 is an append; rollback is a truncate of that section.

---

## 9. Pause Statement

The M.5.4.A extension is **COMPLETE**. Per the mandatory pause:

- M.5.4.B is **NOT** commenced or self-authorised.
- No provider execution, no OLLAMA usage, no remote execution occurred
  (AC-Q6-8).
- No `output.txt` (model-output) artefacts were generated; no behavioural evaluation,
  no persona ranking, no benchmark analysis, no M.5.4.C scoring/weighting/clustering
  was performed.
- The Q6–Q10 prompt artefacts (80 files) await **tech-lead review** before any
  M.5.4.B consideration.

The directive's review-gate question — *"Do the personas remain materially
differentiated when operating on ambiguous, adversarial, ethical, epistemic, and
cognitively dissonant problems?"* — is answered **YES, bit-identically to the
accepted baseline**, with the structural caveat recorded in §5.2: the persona surface
is question-invariant (only `behaviour_state.intent` and `context` carry the
question), so stress-question differentiation through the prompt body is bounded by
the declared persona cognition alone. Items carried forward unchanged for tech-lead
attention: the identity naming drift (§5.5, from the accepted baseline) and the
question-invariance observation itself (§5.2) as a prompt-architecture consideration
for a future, separately-authorised tranche.

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu) — M.5.4.A extension review gate
**Scope:** Capture/audit/analysis evidence only; no production mutation; no stage
self-authorisation beyond M.5.4.A.