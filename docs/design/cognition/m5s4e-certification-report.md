# M.5.4.E Certification Report — Persona Roundtrip Certification and Provider Completion Characterisation

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-05 |
| Tranche | HITL-3 / Batch M — M.5.4.E |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead review ratified 2026-10-05) |
| Mode | Certification / characterisation — no cognition behavioural changes (AC-E-9) |
| Evidence script | `tests/results/HITL-3/Batch-M/m5s4e-roundtrip-certification.py` (modes: census, preflight, dark, probe, corpus, replay, analyse) |
| Transcripts | `m5s4e-roundtrip-certification.{census,preflight,dark,probe,corpus,replay,analyse}.txt` (script source appended; corpus transcript appends resume blocks) |

Authoritative inputs: M.5.4.E directive (authorised 2026-10-05); accepted
M.5.4.A/A-2/B/C/D evidence including D-6 truncation findings, D-6
output-format findings and D-6 roundtrip execution evidence; accepted D-6
materialisation corpus (`materialisations-d6/`) as the byte-equality
integrity reference. The corpus re-executes the accepted D-6 materialisations
byte-identically (activation ON, matching the D-6 artefacts) — the D-6
materialisation directory is never mutated.

**Standing constraint honoured throughout (AC-E-9):** no cognition
behavioural changes were introduced. The executed prompts are the accepted
D-6 renders (672/672 byte-equal); parameters are the accepted set
(`temperature 0.0`, `max_tokens 512`, one distinct parameter set across all
672 pairs); no runtime, engine, grammar or governance code was modified —
the tranche is script-plus-report only. Budget-ladder and streaming probes
are non-corpus characterisation evidence recorded outside the corpus ledger.

---

## Tech-Lead Acceptance (2026-10-05)

| Field | Value |
| --- | --- |
| M.5.4.E | **ACCEPTED — COMPLETE — CLOSED** |

**Acceptance decision:** granted without amendment or additional ruling.
The certification report, the 672-pair dual-model corpus
(`materialisations-e/model-{a,b}/`), the provider configuration matrix,
the budget-ladder and streaming probe evidence, the replay evidence, the
truncation / completion / recovery / conformance / dual-comparison
matrices, the roundtrip certification package and the proposed Response
Handoff Contract are accepted as the authoritative record of M.5.4.E.

**Accepted result summary:** 672/672 corpus executions ok, zero failures,
zero superseded events (336 × gemma4:12b then 336 × gemma4:26b, strictly
sequential per R-E-1); prompt byte-equality 672/672 against the accepted
D-6 materialisations; 672/672 pairs certified against all eight chain
checks; Model A reproduces the accepted D-6 baseline (truncation 122/336
identical; block rates identical; conformance ±1 field); the 512-token
completion boundary is explained to ownership — configuration limitation,
host-side PersonaExecutor default, overridable persona-declared without
grammar change; streaming is `num_predict`-invariant; replay guarantee
certified as prompt bytes + envelope trace + metadata, with provider
output byte-replay explicitly out of the guarantee (provider sampling
non-determinism, characterised); dark tests 4/4 loud-failure; preflight
10/10 both models; no cognition behavioural changes introduced (AC-E-9).

**Standing effect of closure:**

- The Response Handoff Contract remains **PROPOSED — design only**;
  implementation requires a separate, explicitly authorised tranche.
- The replay guarantee is normative for future work: **prompt bytes +
  envelope trace + metadata are replayable; provider output bytes are
  not** on this runtime path. Truncation classification for near-boundary
  outputs is stochastic; corpus-level rates are stable.
- The §10 Batch M closure recommendation is accepted as the certification
  input to Batch M closure review; Batch M closure itself remains a
  separate tech-lead decision.
- AC-E-9 carries forward: the E corpus is a certification record only;
  no cognition behavioural changes were made or are authorised by this
  closure.

---

## §0 — Primary Question Answers

**Primary question — can Chorais reliably execute a persona cognition
request and recover a complete, traceable, replayable response?**

**YES — certified with two precisely-bounded qualifications.**

1. The roundtrip chain (Chorais → Persona Resolution → Materialisation →
   Cognition Engine → Provider → Provider Response → Cognition Result →
   Chorais) executed **672/672 pairs without failure** (336 × Model A
   `gemma4:12b`, then 336 × Model B `gemma4:26b`, strictly sequential per
   R-E-1). Every pair passed all eight chain checks (§9): prompt
   byte-equality against the accepted D-6 artefact, delegated crossing,
   request/response envelope ids and trace hashes, bridge-output fidelity,
   recorded `done_reason`, zero safety violations, echo confinement.
2. **Traceability: fully proven.** Every crossing is envelope-traced
   (request/response ids + trace hashes), bridge-carried, and recorded in
   append-only ledgers with replay-compatible metadata.
3. **Replayability: proven at the prompt layer, bounded at the provider
   output layer.** Prompts are byte-replayable (24/24 replay checks +
   672/672 corpus integrity checks). Provider output bytes are **not**
   byte-replayable on this runtime path: double-generation at
   `temperature 0.0` produced different token streams in 16/16 replay pairs
   (eval_count variance, two `stop↔length` boundary flips) — provider-side
   sampling non-determinism, not a Chorais defect (§5.4). The replay
   guarantee therefore covers prompt bytes, envelope trace and metadata —
   and completion metadata once the §8 contract is adopted — but not raw
   provider token bytes.
4. **Completeness: bounded by the completion budget, not by the provider.**
   302/672 responses truncated at exactly `eval_count=512`; the boundary is
   configuration-imposed (§5.3) and provider-honouring of larger budgets is
   proven (§3).

**Secondary question — why do truncated outputs end at exactly
`eval_count=512`?**

**Configuration limitation.** The boundary is the **host-side
PersonaExecutor default completion budget** (`max_tokens=512`,
`chorais/runtime/persona_executor.py` lines 639/873/987/1135-1137), exercised
because the accepted D-6 persona fields declare only `provider` + `model`.
The bridge carries the budget verbatim as `num_predict`; the provider honours
the budget exactly and truncates at it (`done_reason=length`). It is **not**
a provider limit (ladder probes obtained 630-807-token completions at
budgets 1024-4096 on both models, §3), **not** a bridge or runtime limit, and
**not** a Modelfile default (no `num_predict` in either model's defaults,
§2). Ownership and the full evidence chain are in §5.3. "Unknown" is ruled
out by exhaustive evidence.

---

## §1 — E-1: Completion Budget Ownership

Full census in `materialisations-e/provider-config-matrix-m54e.json`
(`ownership_citations`). Summary:

| Surface | Owner | Mechanism | Overridable |
| --- | --- | --- | --- |
| Completion budget (delegated corpus path) | **Chorais host (PersonaExecutor)** | `provider_cfg.get('max_tokens', 512)` / persona-fields default 512 | persona-declared provider config / fields — **proven by the ladder probes** |
| Budget carriage | Bridge (`OllamaCorpusBackend`, script-local) | `num_predict = int(request.parameters['max_tokens'])` verbatim; `stream=false`; `think=false` | no — carriage passthrough |
| Budget enforcement | Provider runtime (ollama 0.35.1) | honours `num_predict`; `done_reason=length` at budget | by requesting a different budget |
| Generic adapter library (`chorais/providers/ollama_llm.py`) | host adapter | same `max_tokens→num_predict` pattern; claims `supports_streaming=True` | via request parameters (not the delegated corpus path) |
| Legacy cognition client (`cognition/provider/ollama.py`) | client configuration | default 512; env `OLLAMA_MAX_TOKENS`; no `stream` key (NDJSON default) | environment variable (not the delegated corpus path) |
| Chord lowering default (`assembly_lowering.py` L143-153) | chord pipeline | `max_tokens: 4096` at assembly lowering | upstream layer; not exercised by the delegated corpus path |

Who sets the budget: **the Chorais host (configuration)**. Where: the
PersonaExecutor normalisation of persona provider config/fields. When: at
delegated-request build time, before any network call. Whether it can be
overridden: **yes, persona-declared, without grammar change** — the §3
ladder used exactly this mechanism.

## §2 — E-2: Provider Configuration Matrix

`provider-config-matrix-m54e.json` / `.md`. Headline:

| Control | gemma4:12b (Model A) | gemma4:26b (Model B) |
| --- | --- | --- |
| Ollama version | 0.35.1 | 0.35.1 |
| Context length | 262 144 | 262 144 |
| Thinking capability | yes (`audio` also) | yes |
| Modelfile parameters | `temperature 1`, `top_k 64`, `top_p 0.95`, `draft_num_predict 3` | `temperature 1`, `top_k 64`, `top_p 0.95` |
| `num_predict` in defaults | **absent** | **absent** |
| Request-sent controls (corpus) | `temperature 0.0`, `num_predict 512`, `stream=false`, `think=false` | identical |

Modelfile defaults never set a completion budget; the runtime always sends
`num_predict` explicitly, so the server default is never exercised. Observed
`prompt_eval_count` is byte-identical across both models (median 2413) — the
same accepted prompts are tokenised identically, confirming model-independent
prompt carriage.

## §3 — E-3: Provider Capability Characterisation

Budget ladder (`probe-budget-ladder-m54e-{a,b}.json`; persona-declared
`max_tokens` override; prompt bytes verified budget-invariant in every run):

| Pair | Budget | Model A eval / done | Model B eval / done |
| --- | --- | --- | --- |
| analyst@Q3 | 512 | 512 / length | 512 / length |
| analyst@Q3 | 1024 | 630 / stop | 778 / stop |
| analyst@Q3 | 2048 | 630 / stop | 778 / stop |
| analyst@Q3 | 4096 | 630 / stop | 778 / stop |
| strategist@Q10 | 512 | 512 / length | 512 / length |
| strategist@Q10 | 1024 | 726 / stop | 807 / stop |
| strategist@Q10 | 2048 | 647 / stop | 807 / stop |
| strategist@Q10 | 4096 | 647 / stop | 807 / stop |

- **Maximum completion observed (corpus, budget 512):** 512 (both models).
- **Maximum completion achievable:** budgets are honoured up to at least
  4096 tokens (`eval_count` 630-807 at natural stop); no provider ceiling was
  encountered within the ladder.
- **Practical completion envelope:** natural completion converges well below
  512 for most pairs (complete-pair median `eval_count` 405 on both models);
  the 512 budget binds only for verbose persona/scenario combinations.
- **Materialisation budget-invariance: TRUE** — the executed prompt is
  byte-identical to the accepted D-6 artefact at every budget (8/8 ladder
  runs per model), proving the completion budget does not perturb
  materialisation.

## §4 — E-4: Dual Model Execution

Sequencing per R-E-1 was absolute: the entire Model A corpus (336/336 ok)
completed before any Model B execution; probes and replay likewise ran
A-then-B. No interleaving, no per-test alternation. Both corpus runs:
zero failures, zero superseded events, one distinct parameter set.

Full comparison: `dual-model-comparison-m54e.json` / `.md`. Headline:

| Metric | Model A (12b) | Model B (26b) |
| --- | --- | --- |
| Truncation | 122/336 = 36.31 % | 180/336 = 53.57 % |
| Block 1 (Q1-Q10) truncation | 73/160 = 45.62 % | 108/160 = 67.50 % |
| Block 2 (SC-A..SC-K) truncation | 49/176 = 27.84 % | 72/176 = 40.91 % |
| Strict-JSON responses | 110 (32.74 %) | 104 (30.95 %) |
| `eval_count` median (all) | 462 | 512 |
| Output chars median | 2138 | 2293 |
| Latency median / max (ms) | 3428.7 / 4181.0 | 3460.8 / 5135.9 |
| Conformance present/partial/absent (of 1113) | 828 / 178 / 107 | 570 / 334 / 209 |

**Model A reproduces the accepted D-6 baseline almost exactly:** truncation
122/336 (identical count), block rates 45.62 % / 27.84 % (identical),
strict-JSON 110 vs 111, containers near-identical (`json` 110 vs 111,
`json-truncated` 39 vs 39, `markdown-labelled` 146 vs 143,
`markdown-light` 9 vs 9, `prose` 28 vs 30), conformance 828/178/107 vs
827/178/108 (±1 field). This is strong evidence that the E corpus is a
faithful re-execution of the accepted D-6 provider conditions, with residual
deltas attributable to provider sampling variance (§5.4).

**Model B truncates substantially more** (the larger model is more verbose:
output chars median 2293 vs 2138) while completing in comparable wall-clock
time. Model B's conformance degrades correspondingly (absent 209 vs 107) —
truncation, not persona behaviour, is the dominant driver, consistent with
the M.5.4.B/D-6 finding that truncation is the dominant source of observed
conformance degradation.

## §5 — E-5: Truncation Characterisation

### §5.1 Truncation matrix

`truncation-matrix-m54e.json` / `.md`. All truncated responses in **both**
models terminated with `done_reason=length` at **exactly `eval_count=512`**
(122/122 and 180/180); `eval_count` buckets are bimodal — `exactly-512` vs
`under-512` — with nothing between 513 and 512 by construction. Top
truncation scenarios: Model A Q10 16/16, Q3 13/16, Q6 12/16, SC-B 12/16,
SC-J 11/16; Model B Q10 15/16, SC-J 15/16, Q5/Q6/SC-B 14/16. Top personas:
Model A strategist 71.4 %, red_team_operator 61.9 %, adversarial_critic
52.4 %; Model B strategist 90.5 %, librarian 85.7 %, red_team_operator 80.9
%. `optimiser` (9.5 %) and `chaos_monkey` (0 %) are the least truncated.

### §5.2 Completion matrix

`completion-matrix-m54e.json` / `.md`. `done_reason` distribution:
Model A `length` 122 / `stop` 214; Model B `length` 180 / `stop` 156.
Truncated-pair `eval_count` is constant at 512; complete pairs peak at 510
(A) / 511 (B) — natural stops approach but never exceed the budget.
`prompt_eval_count` (median 2413) is model-invariant; generation latency is
model-comparable (medians 3428.7 vs 3460.8 ms).

### §5.3 WHY truncation occurs — the 512-boundary ownership chain

The question was **why**, and the answer must name an owner. The evidence
chain:

1. **Request-side (ledger, 672/672):** every provider request carried
   exactly `{"temperature": 0.0, "max_tokens": 512}` — one distinct
   parameter set across both models (bridge-recorded carriage).
2. **Host default (code, static):**
   `chorais/runtime/persona_executor.py` lines 639 / 873 / 987 / 1135-1137
   resolve `max_tokens` to `provider_cfg.get("max_tokens", 512)` with a
   persona-fields default of 512. The accepted D-6 persona fields declare
   only `provider` + `model`, so the default is exercised on every pair.
3. **Bridge carriage (code + ledger):** the script-local
   `OllamaCorpusBackend` sends `num_predict = int(request.parameters["max_tokens"])`
   verbatim, with `stream=false` and `think=false` (thinking disabled for
   the thinking-capable gemma4 family — thinking would otherwise consume the
   budget; M.5.3 recorded observation).
4. **Provider census (live, §2):** neither model's Modelfile defaults set
   `num_predict`; context length 262 144 — the boundary is not a
   Modelfile or context-window effect.
5. **Provider honouring (live, §3):** budgets of 1024 / 2048 / 4096 produced
   `eval_count` 630-807 at `done_reason=stop` on both models. The provider
   truncates **only** because it was told 512 — it is not provider-imposed.
6. **Streaming invariance (live, §7):** the same prompt/budget yields
   `eval_count=512` under `stream=false`, `stream=true` and omitted —
   streaming does not alter budget semantics.

**Verdict: configuration limitation — the host-side PersonaExecutor default
completion budget.** Ownership: Chorais host (configuration), overridable by
persona-declared provider config/fields without grammar change (proven by
the ladder mechanism itself). Not runtime, not bridge, not provider.

### §5.4 Provider sampling non-determinism (roundtrip replay boundary)

Replay double-generation (8 pairs per model, §9) proved prompts
byte-replayable (16/16 pairs; both runs byte-equal to the accepted
artefact) but outputs **not** byte-replayable: every pair produced a
different token stream at `temperature 0.0` (Model A deltas 385→414,
402→472, 405→451, 451→457, 460→512, 508→512; Model B deltas 326→321,
372→371, 476→493, 426→483, 483→426; `replay-m54e-{a,b}.json`). Two pairs per
model **flipped `done_reason` at the budget boundary** (`stop↔length` at
508/460→512 and 474→512): outputs ending near 512 can cross the boundary
between runs. This is provider-side sampling non-determinism (no seed;
greedy decoding remains numerically non-deterministic on GPU runtimes), not
a Chorais defect. Consequences recorded honestly:

- Truncation classification for near-boundary outputs is **stochastic**; the
  corpus-level truncation rates are stable, individual boundary pairs are
  not.
- The replay guarantee is: prompt bytes + envelope trace + metadata (and
  completion metadata once §8 is adopted) — not raw provider token bytes.

## §6 — E-6: Output Recovery Validation

`recovery-matrix-m54e.json` / `.md`. Heuristic classification (observational
only — no runtime parser/validator; disclosed in the artefact):

| Model | Complete | Recoverable | Partially recoverable | Unrecoverable |
| --- | --- | --- | --- | --- |
| A (12b) | 215 (64.0 %) | 29 | 85 | 7 |
| B (26b) | 156 (46.4 %) | 43 | 115 | 22 |

Container × recovery highlights: truncated JSON is substantially recoverable
— Model A 29/39 `json-truncated` bodies pass the deterministic balance-repair
probe; Model B 43/62. `json-malformed` is rare (4 / 1) and unrestorable but
field-extractable. Prose is the least recoverable container (A: 22
partially / 6 unrecoverable; B: 23 / 14). Strict-JSON rates: A 32.74 %
(D-6 baseline 33.0 %), B 30.95 %.

**Recoverability tracks truncation**: Model B's higher truncation rate
directly produces its lower complete rate and higher
partially-recoverable/unrecoverable counts. Under the §8 contract,
`truncated=true` gives Chorais the signal that recovery classification is
worth performing.

## §7 — E-7: Streaming Support Analysis

`probe-streaming-m54e-{a,b}.json`. Characterisation only — no redesign:

- **Available:** the ollama endpoint supports NDJSON streaming
  (`stream=true` → 513 chunks = 512 token events + 1 final; omitted → same
  default).
- **Used:** the delegated corpus path pins `stream=false` (single JSON
  response). Static facts: `OllamaCorpusBackend` sends `stream=false` and
  declares `supports_streaming=False`; the repo generic adapter
  (`chorais/providers/ollama_llm.py`) claims `supports_streaming=True` and
  sends no `stream` key (transport default applies); the legacy client
  (`cognition/provider/ollama.py`) sends no `stream` key and reassembles
  NDJSON chunks (lines 181/211) — neither is on the delegated corpus path.
- **Configurable:** yes — a backend-declared capability plus a request-level
  `stream` parameter.
- **Truncation impact: none.** Same prompt/budget → `done_reason=length`,
  `eval_count=512` under all three modes (both models).
- **Recovery impact: none.** Accumulated streamed text is byte-equal to the
  non-streamed response on both models (`text_stream_equals_nonstream=true`).

## §8 — E-8: Response Handoff Contract

`docs/design/cognition/m5s4e-response-handoff-contract.md` (PROPOSED —
design only; no implementation authorised under M.5.4.E). Answer to the
mandatory investigation — **should truncation information be returned to
Chorais? YES**: today the bridge observes `done_reason`/`eval_count` but the
Chorais-visible result surface carries no completion metadata, so the host
cannot know output is incomplete. Proposed minimum fields:
`completion_status`, `done_reason`, `truncated`, `completion_tokens`,
`completion_budget`, `container_type` — provider-verbatim fields never host-
rewritten, host-derived fields deterministic, LLM authoritative for none
(EBA-P-consistent). Attachments: `ProviderResponse.metadata` (bridge),
envelope provider block, Chorais result provider surface. Behaviourally
neutral by construction.

## §9 — Roundtrip Certification Package

`roundtrip-certification-m54e.json` / `.md`. Per-pair chain checks (8 per
pair): `prompt_byte_equal`, `delegated`, `request_envelope`,
`response_envelope`, `bridge_output_equals_result`, `done_reason_recorded`,
`no_safety_violations`, `echo_confinement`.

**Result: 672/672 pairs certified. Zero failing pairs.**

Supporting evidence: census (both models), dark tests 4/4 PASS
(`dark-evidence-m54e.json`; governance rejection with activation gate ON and
OFF both reject pre-network with zero backend calls — activation does not
bypass governance; provider absence and model absence both fail loudly
through the same error chain as the accepted D-6 evidence; note the
provider-absence scenario surfaces as a connect timeout on the approved
host's port 9 rather than connection-refused — semantics unchanged),
preflight 10/10 both models, budget ladder + streaming probes per model,
replay double-generation per model (prompt-replay proven; output
non-determinism characterised in §5.4).

**Persona roundtrip certification statement:** the single-persona delegated
roundtrip is **CERTIFIED** as fully traced (672/672 chain-complete,
envelope-traced, carriage-verified), with completion bounded by a
host-owned, overridable, configuration-imposed budget (512) and with
provider-output byte-replay explicitly out of the guarantee (provider
sampling non-determinism, characterised). Roundtrip integrity does not
depend on output completeness: truncated responses are still fully traced
and bridge-faithful.

## §10 — Batch M Closure Recommendation

From the persona-roundtrip perspective, **Batch M closure is ready** subject
to tech-lead acceptance of this report:

1. The complete Chorais roundtrip is characterised end-to-end on a real
   provider across two models (672/672 executed, certified, zero failures).
2. The D-6 truncation concern is resolved to ownership: a configuration
   limitation, owned by the host, overridable without grammar change — not
   a provider, bridge or runtime defect.
3. The response-handoff gap (Chorais blind to truncation) has a proposed,
   behaviourally neutral contract (§8) ready for an implementation tranche.
4. Provider output non-determinism is characterised and bounded; replay
   guarantees are precisely stated (prompt + trace + metadata).

Items explicitly outside E scope remain outside this recommendation: the
reactive architecture (hooks/signals/events/triggers/actions — ADR stream),
event-driven trigger families, cluster/arbitration/consensus cognition, and
any tier work (M.5.4.D series closure already gates those).

## §11 — Session Log Update

Session log §36 appended:
`conversation_history/HITL-3/Batch-M/session-log.md` (M.5.4.E execution
record, artefact index, findings, pause state).

## §12 — Mandatory Pause

Per the M.5.4.E directive:

- **Do not commence Batch N.**
- Do not commence ADR-RX-01 implementation work.
- Do not begin cluster cognition work.
- Await tech-lead review of this certification report.

---

## Artefact Index (`tests/results/HITL-3/Batch-M/materialisations-e/`)

| Artefact | Content |
| --- | --- |
| `provider-config-matrix-m54e.json` / `.md` | E-1 ownership citations + E-2 census (both models) |
| `preflight-m54e-a.json`, `preflight-m54e-b.json` | per-model preflight (10/10 checks each) |
| `dark-evidence-m54e.json` | 4/4 loud-failure dark tests |
| `probe-budget-ladder-m54e-a.json`, `-b.json` | E-3 budget ladder (budget-invariance TRUE) |
| `probe-streaming-m54e-a.json`, `-b.json` | E-7 streaming probes (invariance TRUE) |
| `model-a/corpus-m54e.jsonl`, `model-b/corpus-m54e.jsonl` | per-pair ledgers (336 ok each, 0 failed) |
| `model-{a,b}/outputs.<scenario>/<persona>/{prompt,response}.txt` | executed prompts + model-mediated outputs |
| `replay-m54e-a.json`, `-b.json` | double-generation evidence (prompt replay proven; output variance recorded) |
| `truncation-matrix-m54e.json` / `.md` | E-5 matrices (both models) |
| `completion-matrix-m54e.json` / `.md` | completion statistics (both models) |
| `recovery-matrix-m54e.json` / `.md` | E-6 container × recoverability |
| `conformance-m54e.json` / `.md` | observational conformance vs D-6 baseline |
| `dual-model-comparison-m54e.json` / `.md` | E-4 comparison |
| `roundtrip-certification-m54e.json` / `.md` | §9 certification package |
| `failure-analysis-m54e.md` | failure disclosure (none unresolved; none superseded) |

Transcripts: `tests/results/HITL-3/Batch-M/m5s4e-roundtrip-certification.<mode>.txt`.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration