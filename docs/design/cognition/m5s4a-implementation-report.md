# M.5.4.A Implementation Report — Persona Materialisation Audit

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5 (Cognition Activation), stage M.5.4.A |
| Status | COMPLETE — PAUSED FOR TECH-LEAD PROMPT REVIEW |
| Mode | Capture / audit / analysis only — no provider execution, no OLLAMA usage, no remote execution, no production mutation |

> **Path convention.** All paths are repository-relative. Authorisation basis: the M.5.4.A
> Tranche Authorisation Directive (HITL-3 / Batch M, 2026-10-01) with acceptance criteria
> AC-A1..AC-A10; standing context: M.5 Authorisation Package (DP-1..DP-7, mandatory guards),
> M.5.3 acceptance, ADR-0092, ADR-0093 (EBA-P) incl. the ratified registry amendment.

---

## 1. Scope Executed

M.5.4.A executed exactly as authorised: **capture, audit, and analysis of the final
provider-ready prompts** for all non-cluster standard-library personas across a fixed
five-question corpus. The objective was to determine whether **persona materialisation
produces meaningful, observable, auditable cognitive differentiation**.

| Mandate element | Executed as | Evidence |
|---|---|---|
| Fixed audit corpus | Q1..Q5 adopted as the fixed corpus; stable for the entire tranche | §2 (corpus evaluation) |
| Prompt capture requirement | The FINAL provider-ready prompt only — no IR, no intermediate builder state, no debug structures, no internal contracts, no cognition objects | `materialisations/prompts.<q>/<persona>/prompt.txt` (80 artefacts) |
| Artefact storage | Exact directive layout; canonical persona names, versions excluded from directory names | `tests/results/HITL-3/Batch-M/materialisations/` |
| Determinism requirement | Repeated capture byte-compared; identity-independent differences only (fixed canonical execution context) | §5.3; `determinism-evidence.json` (80/80 byte-identical) |
| Audit matrix | Complete matrix covering all 16 personas × 5 questions | `materialisation-matrix.md`; `matrix.json` |
| Prompt differentiation analysis | Behaviour/constraint/weight/hook/memory/governance/framing representation audit + common/unique/missing surfaces | `differentiation-analysis.md` |
| Comparative analysis | Cross-persona similarity metrics (600 pairwise comparisons), weak/strong differentiation | §5.4 |
| EBA-P review | No ownership drift; no authority duplication; harness-side only | §6 |
| Mutation authority | Prompt capture / audit / storage / analysis artefacts / test harness extension ONLY | §3 (zero production mutations) |
| Mandatory pause | Paused; M.5.4.B not commenced; no `output.txt` artefacts; no behavioural analysis | §8 |

**No provider execution occurred.** The only backend in the audit harness is the in-process
capture backend (`_CaptureBackend`), which records the final provider-ready request and
returns a canned deterministic response (`M5S4A_CAPTURE::<len>`). No network, no OLLAMA,
no provider environment reads (the hermetic test proves provider env vars cannot influence
materialisation: `test_capture_hermetic_to_provider_environment`).

---

## 2. Corpus Evaluation (directive prerequisite)

The directive required evaluating any existing approved validation corpus before
introducing a new one. Discovery performed during M.5.4.A opening (greps across `tests/`,
`tests/fixtures/`, golden surfaces, and the M.5.1/M.5.2/M.5.3 suites) found **no reusable
approved question corpus**. The directive's Q1..Q5 set was therefore adopted verbatim as
the fixed corpus:

| # | Question |
|---|---|
| Q1 | Explain delegated cognition. |
| Q2 | Evaluate the risks of introducing a second provider authority. |
| Q3 | Provide a solution strategy for an architectural conflict between ownership and capability. |
| Q4 | Review an architectural proposal and identify weaknesses. |
| Q5 | Explain the responsibilities of an engine under EBA-P. |

Corpus membership is pinned by `test_audit_corpus_matches_standard_library`, which discovers
the non-cluster persona set from `standard_library/personas/{core,adversarial,specialists}`
(`*.chord` only — flat `.chord.txt` cluster-typed surfaces are not loaded by the stdlib
registry and remain out of scope) and fails loudly on corpus drift.

**Audit corpus (16 personas):**

- **core (6):** analyst, creative, ethicist, researcher, safety_officer, strategist
- **adversarial (4):** adversarial_critic, chaos_monkey, devils_advocate, red_team_operator
- **specialists (6):** critic, engineer, historian, librarian, linguist, optimiser

---

## 3. Mutation Inventory

**Production mutations: NONE.** No production file was created, modified, retired, or
re-pinned. XM8 lockdown unaffected (additive test artefacts outside the pinned-file set,
S6/S7 precedent).

| Mutation | Type | Purpose |
|---|---|---|
| `tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py` | NEW (validation suite, 88 tests) | In-memory validation of the 80 captures: materialisation, carriage, lineage, representative determinism, hermeticity, corpus pinning |
| `tests/results/HITL-3/Batch-M/m5s4a-materialisation-audit.py` | NEW (evidence script) | Full-corpus capture ×2 (160 delegated crossings), artefact generation, matrix + differentiation analysis |
| `tests/results/HITL-3/Batch-M/m5s4a-materialisation-audit.txt` | NEW (transcript) | Script source + console transcript (demo precedent) |
| `tests/results/HITL-3/Batch-M/materialisations/prompts.{1..5}/<persona>/prompt.txt` | NEW ×80 | The final provider-ready prompts (the directive's primary artefact) |
| `tests/results/HITL-3/Batch-M/matrix.json` | NEW | Per-pair matrix: generated / deterministic / review_ready / prompt_chars / sha256 / carriage summary |
| `tests/results/HITL-3/Batch-M/determinism-evidence.json` | NEW | First/second capture byte-comparison evidence (80 pairs) |
| `tests/results/HITL-3/Batch-M/materialisation-matrix.md` | NEW | Directive-format audit matrix + AC evidence mapping |
| `tests/results/HITL-3/Batch-M/differentiation-analysis.md` | NEW | Differentiation analysis + materialisation-loss findings (record-only) |
| `conversation_history/HITL-3/Batch-M/session-log.md` | APPENDED (§22) | M.5.4.A execution record |

Reused (not mutated) authority surfaces: `chorais.runtime.persona_executor.PersonaExecutor`,
`cognition.engine.runtime` (`_assemble_provider_request_artefact`),
`cognition.prompt_builder.persona.PersonaPromptBuilder`, `cognition.provider.render.render_text_prompt`,
`cognition.registry.resolve` (stdlib fallback), `chorais.providers.adapter.ProviderResponse`,
X.9 enforcement runtime (session log redirected per test; production path untouched).

---

## 4. Capture Mechanics (evidence basis)

- **Chain exercised:** `PersonaExecutor.execute(persona_ir, {"query": q}, context)` →
  `actor_reference = "<persona>@1.0.0"` → `_resolve_delegation_actor` (empty hub personas
  registry → cognition stdlib resolver fallback, AC-9 golden precedent) →
  `CognitionEngineRuntime._assemble_provider_request_artefact` → `orchestrator.prepare_persona_prompt`
  → `PersonaPromptBuilder().build` → `render_text_prompt(stage.prompt)`. The capture backend
  receives the typed `ProviderRequest`; `request.signal.text` IS the final rendered prompt.
- **Routing (harness-authored, DP-7):** no stdlib persona declares provider/model routing;
  the harness supplies uniform routing per the golden-harness convention — provider
  `"openai"`, model `"gpt-4"`, allowlist `["openai"]`, governance schema
  `chorais-governance:1.0.0`. Routing is execution metadata, not persona grammar.
- **Canonical execution context (determinism methodology):** `exec-m5s4a-audit` /
  `req-m5s4a-audit` / `trace-m5s4a-audit`, identical across all captures. The rendered
  prompt embeds `execution_id`/`request_id` from the builder's context section, so the
  canonical context is part of the "same logical inputs" definition (identity-independent
  differences only). Fresh executor/hub/backend/context per capture →
  `delegation_counter == 1` and D-8 identity echo identical across fresh runs.

---

## 5. Findings (record-only; evidence-first)

### 5.1 Answer to the primary question

**Are personas materially different after materialisation? YES — differentiation is real,
strong, and carried entirely by the `persona` JSON section of the prompt.**

- 0 of 120 persona-payload pairs per question reach ≥ 0.8 similarity (no suspiciously
  similar personas anywhere in the corpus).
- 120 of 120 pairs per question are ≤ 0.6 (materially distinct).
- Most similar pair: `analyst` vs `engineer` — 0.4563 (the only pair above 0.45).
- Least similar pair: `optimiser` vs `red_team_operator` — 0.0228.
- Differentiation is value-level: every persona projects the SAME 21 universal cognition
  keys — zero structural variation was observed. Structure is uniform; content differs.

### 5.2 Differentiation strength ranking (persona-payload mean similarity)

| Strongly differentiated (lowest sim to corpus) | Weakly differentiated (highest sim to corpus) |
|---|---|
| ethicist (0.0733), safety_officer (0.0801), red_team_operator (0.0889), analyst (0.0932) | researcher (0.1824), linguist (0.1664), engineer (0.1620) |

Note: the weakest-differentiated persona (`researcher`) also produces the second-LARGEST
prompt (7,769 chars at Q1) — volume is not differentiation; its extra content is largely
shared structure. Largest prompt: `safety_officer` (7,913 chars); smallest:
`devils_advocate` (6,320 chars). Full ranking in `differentiation-analysis.md`.

### 5.3 Determinism (AC-A4)

`determinism-evidence.json`: **80/80 pairs byte-identical** on repeated capture under the
canonical context; **80/80 D-8 identity echoes identical** across fresh executions;
`delegation_counter == 1` on every fresh crossing (160 delegated crossings total, one per
capture). Prompts contain no wall-clock surfaces.

### 5.4 Representation audit (directive surfaces)

| Surface | In final prompt? | Evidence |
|---|---|---|
| Behaviour representation | YES (declared) | `persona.cognition.behaviour_modes` + `behaviour_state.active_modes` (e.g. analyst `strict_analysis` with actions/triggers/output_requirements) |
| Constraint representation | YES (declared) | `governance_boundaries`, `interaction_rights`, `operation_constraints`, `transformation_rules.constraints`, `config.io_*` fully carried |
| Weight representation | PARTIAL — declared only | `persona.cognition.weights` (base + dynamic rules) carried; the builder's COMPUTED `weights` / `cognition.effective_weights` are NOT projected |
| Hook representation | PARTIAL — declared only | `persona.cognition.hooks` (hook names) carried; hook execution state not observable |
| Memory representation | PARTIAL — declared only | `persona.cognition.memory` (fields/retention/scope) carried; `memory_snapshot` NOT projected (only empty `context.input_payload.memory_references`) |
| Governance representation | METADATA ONLY | `governance_contract` travels in request metadata per the ratified carriage model (CR-08); builder `system.governance_profile` / `cognition.governance` not in prompt body |
| Cognitive framing | YES | `description`, `temperament`, `cognitive_priorities`, `reasoning_modality`, `signature_hierarchy`, `composability` fully carried |

**Suspected materialisation loss (record-only — not defects, audit findings):**

1. **Effective weights** — the builder computes effective weights after dynamic-rule
   application; neither `weights` nor `cognition.effective_weights` is projected. A prompt
   consumer cannot observe which dynamic rules fired for this execution.
2. **Memory snapshot contents** — `memory_snapshot` is never projected (projection surface
   absent; contents empty for this corpus in any case — memory activation is out of scope).
3. **Hook execution state** — declared hook names carried; hook prelude computation is not
   observable in the prompt body.
4. **`instructions`/`system` as distinct sections** — dropped by the renderer; their
   persona-relevant content survives via `context`/`persona` (redundant projection, not
   loss), with `governance_profile` excluded from the body entirely.

Whether any of these surfaces SHOULD be projected is a prompt-architecture question
explicitly out of M.5.4.A scope. No fixes proposed or applied.

### 5.5 Identity naming drift (lexical finding — record-only)

The stdlib chords declare **PascalCase** persona names; directories are snake_case;
materialisation derives `persona_id` from the declared chord name lowercased:

| Directory | Declared chord name | Materialised `persona_id` |
|---|---|---|
| safety_officer | SafetyOfficer | `safetyofficer` |
| adversarial_critic | AdversarialCritic | `adversarialcritic` |
| chaos_monkey | ChaosMonkey | `chaosmonkey` |
| devils_advocate | DevilsAdvocate | `devilsadvocate` |
| red_team_operator | RedTeamOperator | `redteamoperator` |

The 11 single-word personas (`Analyst` → `analyst` etc.) match their directories
coincidentally. Additionally, chords declare `@1.0` while the delegated actor_reference
uses `@1.0.0` (resolved by the resolver's version-candidate chain). All 80 prompts still
materialised deterministically; this is a **corpus naming inconsistency, not a capture
failure**. No fix applied (persona grammar/naming is outside M.5.4.A mutation authority).
Flagged for tech-lead awareness because M.5.4.B behavioural outputs may surface the
unseparated `persona_id` values.

### 5.6 Interpretations adopted (no conflict requiring pause)

- The hermeticity test SETS provider env vars and asserts no effect — the harness itself
  never reads provider environment (no OLLAMA/OPENAI reads anywhere in the harness).
- "Prompt generation must be verified as deterministic … identity-independent differences
  only": the canonical execution context is FIXED across captures, making byte-identity
  the correct strictness (a wall-clock-free prompt with changing execution ids would be
  identity-dependent variation, not noise).
- `tests/results/` artefacts are produced by the dedicated evidence script (M.5.3 demo
  precedent); the pytest suite validates captures in-memory (no precedent for tests
  writing into `tests/results/` under the governed runner).

---

## 6. EBA-P Conformance Review (mandatory)

Re-confirmed against ADR-0093 as amended:

- **Host owns authority** — identity (D-8 echo, counter), governance (contract carriage,
  schema `chorais-governance:1.0.0`), routing (harness-authored contract surface), and
  transport authority remain host-side; the audit mutated none of them.
- **Boundary owns translation** — ingress/envelope translation and dematerialisation
  surfaces untouched; the capture backend observes the crossing without altering it.
- **Engine owns capability** — prompt construction (builder + renderer) and persona
  cognition assembly remain engine-side; the audit treats the rendered prompt as the
  engine's capability output.
- **Registry ownership** — stdlib persona resolution went through the existing resolver
  fallback (`cognition.registry.resolve`); no registry/capability/discovery/admission/
  precedence changes; no new registry surface.
- **No drift:** capture is harness-side only; zero production mutations (§3); the S1
  import-direction surface is untouched (no new imports anywhere).

---

## 7. Validation Report — GREEN

| Validation | Result | Evidence |
|---|---|---|
| New validation suite | **88 passed in 21.42s** | 1 corpus-pin + 80 capture/lineage + 5 representative determinism + 1 hermetic + 1 lineage |
| Batch-M scoped regression | **181 passed in 34.50s** | All 7 Batch-M contract/M.5 suites incl. M.5.1/M.5.2/M.5.3 |
| Governed runner (scoped) | **160 tests, 160 passed, 0 failed, 0 timed out, 100% pass rate** | `tests/results/HITL-3/Batch-M/testsuite-m5s4a.json` (runner lists all tests under a mislabelled `FAILURES:` section header — authoritative counts are the summary block; cosmetic, pre-existing) |
| Determinism evidence | 80/80 byte-identical; 80/80 identity echo stable | `determinism-evidence.json` |
| Artefact tree | 80 prompt.txt files under the exact directive layout | `tests/results/HITL-3/Batch-M/materialisations/` |
| Matrix integrity | 80/80 generated, 80/80 deterministic, 80/80 review_ready, 0 failures | `matrix.json` summary |
| Provider hermeticity | PASS | `test_capture_hermetic_to_provider_environment` |
| Query lineage (AC-A5) | PASS | USER section == canonical question verbatim (all 80 pairs); `user_intent` present in the context section (all pairs); corpus suite asserts `query → user_intent → builder query → rendered prompt` |

### AC evidence summary

| AC | Verdict |
|---|---|
| AC-A1 every non-cluster stdlib persona materialises | ✅ 16/16 × 5 questions |
| AC-A2 every persona generates a captured prompt artefact | ✅ 80 artefacts, exact directive layout |
| AC-A3 no prompt-capture failures | ✅ 0 failures |
| AC-A4 deterministic prompt generation | ✅ 80/80 byte-identical (canonical-context methodology, §4) |
| AC-A5 query lineage intact | ✅ verbatim USER section + user_intent carriage, all pairs |
| AC-A6 prompt matrix covers all personas | ✅ `materialisation-matrix.md` |
| AC-A7 differentiation report exists | ✅ `differentiation-analysis.md` |
| AC-A8 common/unique/weak/strong differentiation identified | ✅ §5.1–5.4 + analysis artefact |
| AC-A9 no EBA-P ownership drift | ✅ §6 |
| AC-A10 no provider execution | ✅ capture backend only; hermetic; no network; no outputs |

---

## 8. Rollback Verification

- All mutations are NEW additive files (§3). Rollback = plain deletion of the listed new
  files; no reverse-apply needed; **no `git checkout HEAD --` anywhere** (no modified
  tracked files, consistent with the git-HEAD drift caveat from S5).
- The audit script is re-runnable from scratch: it removes and regenerates
  `materialisations/` and the four analysis artefacts on each run (idempotent).
- Session-log §22 is an append; rollback is a truncate of that section.

---

## 9. Pause Statement

M.5.4.A is **COMPLETE**. Per the mandatory pause:

- M.5.4.B is **NOT** commenced or self-authorised.
- No provider execution, no OLLAMA usage, no remote execution occurred.
- No `output.txt` (model-output) artefacts were generated; no behavioural analysis was run.
- The 80 captured prompts await **tech-lead review** before any M.5.4.B consideration.

The directive's review-gate question — *"Are these personas materially different after
materialisation?"* — is answered YES by the evidence (§5.1), with the caveat that
differentiation is confined to the `persona` JSON section and computed surfaces (effective
weights, memory snapshot contents, hook state) are not observable in the prompt body (§5.4).

One item is flagged for tech-lead attention beyond the gate question: the **identity
naming drift** across the corpus (§5.5) — 5/16 personas materialise an unseparated
`persona_id` (`safetyofficer`, `adversarialcritic`, …) that diverges from their directory
names. Capture is unaffected, but M.5.4.B behavioural artefacts will carry those ids.
Disposition (corpus naming normalisation vs. accepted-as-is) is a tech-lead ruling, not an
M.5.4.A action.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu) — M.5.4.A tech-lead review gate
**Scope:** Capture/audit/analysis evidence only; no production mutation; no stage
self-authorisation beyond M.5.4.A.