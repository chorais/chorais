# M.5.4.B Execution Report — Provider Execution Corpus

| | |
|---|---|
| **Authority** | Calum (figurativelycthulhu), HITL-3 / Batch M |
| **Executor** | Zed (GC) |
| **Date** | 2026-10-02 |
| **Tranche** | M.5.4.B — Provider Execution Corpus |
| **Status** | COMPLETE — **PAUSED** for tech-lead review |
| **Mode** | Discovery is closed; this tranche is evidence generation (record-only analyses) |

---

## 1. Directive and objective

Generate a provider-backed behavioural corpus from the **accepted M.5.4.A-2
materialisation set** by executing all 16 non-cluster standard-library personas
against Q1–Q10 through the delegated cognition chain and the host provider
runtime, using the approved test provider (`OLLAMA_ENDPOINT` / `OLLAMA_MODEL` =
`http://192.168.68.86:11434/api/generate` / `gemma4:12b` — remote LLM machine,
never localhost).

The purpose was **evidence generation**, not prompt analysis:

- how real models respond to materialised cognition prompts;
- whether personas exhibit behavioural differentiation;
- whether declared output contracts influence generated responses;
- whether realised cognition state materially alters outputs.

## 2. Execution model

Each of the 160 pairs (16 personas × 10 questions) was executed through the
**delegated chain** — the single execution authority (DP-1, AC-2/AC-3):

```
Persona → Materialisation (accepted A-2 render) → Prompt Builder
→ Prompt Projection → Provider Request → Host Execution Path (invoke_provider)
→ Provider Runtime → Provider Backend (real HTTP) → Provider Response
→ EBA-P return path → Chorais
```

Implementation: `tests/results/HITL-3/Batch-M/m5s4b-provider-corpus.py`
(modes: `preflight`, `dark`, `corpus`, `analyse`). The real-provider backend
follows the **M.5.3-ratified `OllamaRuntimeBackend` pattern** (direct HTTP,
non-streaming, thinking disabled for the thinking-capable gemma4 model, loud
failures). Wiring only — no new execution, provider, transport, routing, or
retry authority.

**Integrity rule (directive: "Use A-2 artefacts exactly as accepted"):** the
prompt rendered by the delegated chain was byte-compared against the accepted
A-2 artefact `materialisations-a2/prompts.<q>/<persona>/prompt.txt` for **every
pair**. Result: **160/160 byte-equal** (`prompt_byte_equal` per pair in
`corpus-m54b.jsonl`). No prompt was regenerated or mutated. The A-2 render is
id-neutral (proven in M.5.4.A-2), so canonical fixed context ids
(`exec/req/trace-m5s4b-corpus`) do not perturb prompt bytes.

**Governance (CR-08):** every execution carried
`governance_schema_version=chorais-governance:1.0.0` with provider allowlist
`["ollama"]` in the delegated request metadata; `delegation_counter == 1`
(first crossing) and delegation identity echoed in D-7 replay metadata on every
response envelope.

## 3. Corpus and data capture

Immutable corpus artefacts under
`tests/results/HITL-3/Batch-M/materialisations-M-5-4-B/`:

- `outputs.<q>/<persona>/prompt.txt` — the executed prompt (byte-equal to the
  accepted A-2 artefact) — 160 files;
- `outputs.<q>/<persona>/response.txt` — the raw model-mediated output — 160
  files;
- `corpus-m54b.jsonl` — per-pair evidence ledger (status, carriage, parameters,
  latency, raw provider summary, request/response envelope ids and trace
  hashes, D-7 replay metadata, bridge provider block, provider_info,
  timestamps);
- `corpus-m54b.json` — aggregate (statistics, field rates, failures);
- analysis artefacts: `conformance-m54b.{json,md}`,
  `differentiation-m54b.{json,md}`, `realised-state-m54b.{json,md}`,
  `statistics-m54b.{json,md}`, `failure-analysis-m54b.{json,md}`,
  `matrix-m54b.md`, `dark-evidence-m54b.json`, `preflight-m54b.json`.

Captured per response: prompt identity, persona, question, raw provider
response, latency, token data (`prompt_eval_count`, `eval_count` where
reported), provider metadata (`done_reason`, thinking chars), and failure
information (none). Full transcripts (script source + run output):
`m5s4b-provider-corpus.{preflight,dark,corpus,analyse}.txt`.

## 4. Validation evidence

| Check | Result |
|---|---|
| Preflight (analyst Q1): 13 evidence checks (delegated=True, byte-equality, non-empty non-echo output, CR-08 carriage, counter=1, D-7 replay echo, bridge provider block, bridge output == result output, no safety violations) | **PASS** |
| Prompt byte-equality vs accepted A-2 (all pairs) | **160/160** |
| Corpus completeness | **160/160 executed, 0 failed** |
| Persona coverage | **16/16** |
| Scenario coverage | **Q1–Q10 (10/10)** |
| Artefact integrity (files present, JSONL parses, sha256 per pair) | **PASS** |
| Empty outputs / prompt echoes / capture markers | **0** |
| Dark test: governance rejection (allowlist excludes provider) | **PASS — loud, 0 backend calls** (`X.9 enforcement blocked provider invocation: Persona not authorised for provider`) |
| Dark test: provider absence (closed port on approved host) | **PASS — loud** (`ProviderExecutionError` chain; host retry authority `retry_limit: 0`, `fallbacks: []`) |
| Dark test: model absence (unloadable model, reachable endpoint) | **PASS — loud** (`HTTP Error 404` → `ProviderExecutionError`) |

The dark tests exercise the ratified Decision-1 behaviour: the delegated path
has **one behaviour** — authorised delegated execution always invokes the
provider path (absence scenarios reached the transport layer and failed loudly);
no infrastructure-conditional execution, no silent fallback.

## 5. Acceptance criteria

| AC | Criterion | Status |
|---|---|---|
| AC-B-1 | Full provider corpus generated | **SATISFIED** (160/160) |
| AC-B-2 | All approved personas executed | **SATISFIED** (16/16) |
| AC-B-3 | All approved scenarios executed | **SATISFIED** (10/10) — see §8 note on directive truncation |
| AC-B-4+ | (directive text truncated in transmission) | Validated against the directive's Validation and Data Capture sections instead: completeness, execution success, persona/scenario coverage, artefact integrity — all satisfied; all failures reported (none occurred) |

## 6. EBA-P conformance review

- **Host owns authority** — provider execution, routing, transport, retries and
  fallback remained host-owned throughout. The dark-test failure chains show
  the host retry authority (`retry_limit: 0`, `fallbacks: []`) governing the
  delegated path; no engine-managed transport, no secondary transport layer, no
  provider-specific transport inside Cognition (AC-2/AC-3 shape preserved from
  M.5.3).
- **Boundary owns translation** — all 160 crossings translated through the
  existing EBA-P bridge (`delegated=True` on every result; bridge provider
  block present; bridge output identical to the returned result output).
- **Engine owns capability** — Cognition constructed capability (materialised
  persona + request assembly) and interpreted responses; it did not acquire
  any execution, routing, or retry authority.
- **No ownership drift, no duplicate authority, no shadow execution path.**
- **Identity semantics (observation, record-only):** delegation identity and
  request/response envelope ids are stable per (persona, execution context) —
  16 distinct values across 160 pairs — while the request `trace_hash` is
  content-derived and distinct for all 160 pairs. The channel identity is
  therefore D-8-stable for identical logical delegation inputs, and per-message
  distinction is carried by the trace hash. Consistent with the M.5.3-ratified
  identity behaviour; recorded for M.5.4.C context.
- **Registry surfaces untouched**; grammar, Chord, materialisation, prompts,
  contracts, adapters, governance: unchanged (A-2 artefacts consumed exactly as
  accepted).

## 7. Key findings (record-only; detail in the analysis reports)

1. **Declared output contracts materially shape real responses.** Of 530
   declared-field observations, **470 present (88.7%)**, 16 partial (3.0%),
   44 absent (8.3%). Directive-highlighted fields:
   `historian.precedents_used` 9/10, `devils_advocate.adversarial_notes` 9/10,
   `ethicist.ethical_score` 8/10, `ethicist.ethical_notes` 8/10,
   `creative.confidence` 7/10, `creative.dissent` 7/10. Strongest:
   `analyst` and `critic` confidence/dissent/argument 10/10.
2. **Personas remain behaviourally differentiated under real execution.** Max
   cross-persona mean lexical similarity **0.236** (`linguist~researcher`);
   no pair reached the 0.5 collision threshold. Most distinctive: `chaos_monkey`
   (min similarity ~0.10 to all others). Closest cluster: the
   `librarian/linguist/researcher/safety_officer` group (~0.235) — the same
   weak-differentiation cluster identified in M.5.4.A remains, but at low
   absolute similarity.
3. **Realised state surfaces weakly in outputs.** Responses mention weights in
   59/160 cases and lexicalise weight-key tokens in 257/970 observations, but
   declared active behaviour modes appear lexically in only 4/160 responses —
   A-2 realised-state carriage is not strongly reflected in model prose
   (evidence for M.5.4.C consideration).
4. **Provider output budget truncation is the dominant execution risk.**
   **60/160 responses** ended `done_reason=length` at the delegated default
   budget (`num_predict=512`, persona-derived; token budget work explicitly not
   authorised). Truncated responses show a **15.7% absent-field rate vs 3.7%**
   for complete responses (32 of 44 absent observations occur in truncated
   responses) — truncation, not conformance failure, drives most missing
   declared fields.
5. **Observation-only conformance held (ruling C-2 / R-2).** No output was
   rejected, re-prompted, or repaired; no deterministic enforcement was
   introduced.

## 8. Notes and flags for tech-lead review

- **Directive truncation.** The M.5.4.B directive text was received truncated
  mid-way through the Success Criteria (after "AC-B-3 All approved…").
  Criteria beyond AC-B-3 could not be read verbatim; acceptance was validated
  against the directive's Validation, Data Capture, and Deliverables sections,
  which were received in full. **Request: confirm whether additional AC-B
  criteria exist beyond AC-B-3.**
- **Classifier conservatism (documented, not tuned).** The conformance
  classifier requires the value association directly after the field label.
  Values announced as "Confidence Score:" or "Risk Score:" classify as
  *partial* rather than *present*; multi-line list/object values after a label
  **are** counted present. Present rates are therefore conservative lower
  bounds. No output was altered.
- **Truncation is a finding, not a defect.** With token budget work outside
  M.5.4.B scope, the default persona-derived budget was used unchanged. If the
  tech lead wishes to reduce truncation for M.5.4.C, that is a decision for
  review (it touches the persona-declared routing surface, DP-7).

## 9. Mutation inventory

Evidence-only session. No production source, test, grammar, contract, or
configuration mutations:

- `tests/results/HITL-3/Batch-M/m5s4b-provider-corpus.py` (new evidence script)
- `tests/results/HITL-3/Batch-M/m5s4b-provider-corpus.{preflight,dark,corpus,analyse}.txt` (transcripts)
- `tests/results/HITL-3/Batch-M/materialisations-M-5-4-B/` (new corpus dir:
  320 artefact files + JSONL/JSON ledgers + analysis artefacts)
- `docs/design/cognition/m5s4b-*.md` (this report and the five analysis reports)
- `conversation_history/HITL-3/Batch-M/session-log.md` (§26 appended)

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — M.5.4.B Provider Execution Corpus