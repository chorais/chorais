# M.5.4.F Structured Consumption Report (F-2)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-06 |
| Tranche | HITL-3 / Batch M — M.5.4.F (close-out), workstream F-2 |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead close-out review 2026-10-06; Batch M closed; Single-Persona Cognition Runtime CERTIFIED — WITH DEFERRED ITEMS) |
| Scope | Validate the provider-response consumption path: Provider Output → Output Processing → Structured Result → Chorais Consumption |
| Evidence | `tests/results/HITL-3/Batch-M/m5s4f-natural-completion.py` (`corpus` 672/672; `analyse` PASS); artefacts `structured-consumption-m54f.json` / `.md`, `recovery-matrix-m54f.json` / `.md`, `conformance-m54f.json` / `.md` |

---

## 1. Objective (from the F directive)

The provider response must be traced beyond generation. For each response
determine: parse success, parse failure, recovery success, recovery failure —
with special attention to `answer`, `confidence`, `reasoning_summary`,
`metadata` and all other provider-facing fields required by Chorais.

## 2. Consumption path census (code)

| Surface | Location | Fact |
| --- | --- | --- |
| `PersonaResult` | `chorais/runtime/persona_executor.py:70-79` | fields: `output` (str), `memory_written`, `safety_violations`, `provider_metadata` (dict), `logs` — Chorais consumes the provider output as **opaque text**; no parsed structured fields |
| Response normalisation | `chorais/runtime/persona_executor.py:1182-1195` | `_normalize_response` coerces the response to str (dict/list → json-dumps fallback); no schema parsing |
| Engine interpretation | `cognition/engine/runtime.py:232, 280` | `_interpret_provider_response` returns `{output, provider}` only; loud shape validation (M-S9); raw-output carriage deferred (D-M5.3-4); **no JSON/structured parsing of model content** |
| Declared output contract | Accepted D-6 prompt artefacts, `IO CONTRACT:` section | `answer` / `confidence` / `reasoning_summary` / `metadata` are **declared** in `output_contract` and consumed by analysis-side tooling only |

**Finding F2-1:** a runtime structured parser does **not exist**. The
consumption contract today is: engine-side shape validation of the transport
response (loud, M-S9), then opaque-text carriage into `PersonaResult.output`
with provider/model/latency/delegation metadata in `provider_metadata`. The
declared fields live in the materialised IO CONTRACT and are exercised by
corpus analysis tooling, not by the runtime.

## 3. Empirical parse profile (F corpus, 672 executions, budget 1024)

Container distribution (heuristic classification, observational only —
`OF.classify`, deterministic):

| Container | model-a (gemma4:12b) | model-b (gemma4:26b) |
| --- | --- | --- |
| `json` (strict parse) | 147 | 165 |
| `json-malformed` | 7 | 2 |
| `markdown-labelled` | 146 | 131 |
| `markdown-light` | 10 | 1 |
| `prose` | 26 | 37 |
| `json-truncated` | 0 | 0 |

### 3.1 Parse rates

| Metric | model-a | model-b |
| --- | --- | --- |
| Strict JSON parse success | 147/336 = **43.75 %** | 165/336 = **49.11 %** |
| JSON-family parse success (strict) as share of JSON-attempted | 147/154 = 95.5 % | 165/167 = 98.8 % |
| Truncated JSON | **0** | **0** |
| Parse failure (JSON attempted, not parseable) | 7 | 2 |
| E baseline strict JSON (budget 512) | 32.74 % | 30.95 % |

**Finding F2-2:** with truncation removed (see F-4), `json-truncated`
disappeared entirely. Parse failures are now **malformation, not
truncation** (7 + 2 occurrences across 672) — a residual model-behaviour
class, not a budget artefact.

### 3.2 Recovery classification

| Recovery class | model-a | model-b |
| --- | --- | --- |
| `complete` (structure parses, all declared fields present) | 256 | 229 |
| `recoverable` (balance-repair probe restores ≥1 field) | 1 | 0 |
| `partially_recoverable` (≥1 declared field extractable) | 74 | 95 |
| `unrecoverable` | 5 | 12 |

**Finding F2-3:** recovery value concentrated in `partially_recoverable` —
declared fields are extractable from markdown-labelled and prose containers
even when the overall structure does not parse. Truncated-JSON recovery
(2/7 + 2/2 repairable in E) is now an empty class: there is nothing left to
repair-by-balance at budget 1024 except the two malformed-JSON sets.

### 3.3 Declared-field conformance (M.5.4.B methodology, 1113 observations/model)

| Metric | model-a | model-b | E baseline (a / b) |
| --- | --- | --- | --- |
| present | 958 | 828 | 828 / 570 |
| partial | 100 | 196 | 178 / 334 |
| absent | 55 | 89 | 107 / 209 |
| absent in truncated outputs | 3 | 0 | (truncation-dominated in E) |
| absent in complete outputs | 52 | 89 | — |

**Finding F2-4:** the absent-in-truncated component of field absence has
collapsed (3 and 0 of 1113). The residual absent population (52 + 89
observations) sits in **complete** outputs — it is container/format-driven
(prose and light-markdown responses not carrying every declared label), not
truncation-driven. Structured-consumption design must therefore address
format discipline (or tolerant extraction), which no completion budget can
fix.

**Finding F2-5:** model differentiation persists under natural completion
(model-a skews JSON: 147 strict vs markdown 156+26; model-b skews JSON more
strongly: 165 strict with only 2 malformed). Persona differentiation and
output-contract behaviour remain persona- and model-dependent — consistent
with accepted D-6 differentiation findings.

## 4. Chorais-side fields required for consumption

Per the directive: `answer`, `confidence`, `reasoning_summary`, `metadata`.

- All four are **declared** in every accepted D-6 IO CONTRACT
  (`output_contract.fields`) and are the fields the conformance/recovery
  analysis measures.
- Empirically (strict-JSON + markdown-labelled complete classes): a
  deterministic extractor can obtain all declared fields from
  `complete`-class outputs (256 + 229 = 485 of 672 = 72.2 %) without any
  heuristic repair; a further 169 outputs yield ≥1 field
  (`partially_recoverable`); 17 outputs (5 + 12) yield none.
- No runtime code path consumes these fields today (§2). Adoption of a
  structured consumer is a **Chorais-side packaging decision** with the
  handoff contract (see `m5s4f-response-handoff-validation.md`) as its
  precondition — not an engine redesign.

## 5. Consumption safety assessment

| Concern | Assessment |
| --- | --- |
| Malformed provider response shape | Loud (M-S9) — engine raises `TypeError`/`ValueError`; no silent degradation |
| Empty output | Recorded (`output_empty` flag); corpus observed 0 empty outputs of 672 |
| Truncated output | Detectable via `done_reason == "length"` + `eval_count == budget` (handoff contract, F-3) |
| Unparseable content | Observational classes defined; no runtime parser to fail — consumption remains text-carriage |
| Safety violations | `PersonaResult.safety_violations` loud path preserved (dark evidence) |

## 6. Verdict (F-2)

The roundtrip consumption path is **characterised end-to-end**: transport
shape validated loudly, output carriage text-opaque, declared structured
fields measured empirically at 72.2 % complete-class extraction with zero
truncation-driven absence. Structured consumption of `answer` /
`confidence` / `reasoning_summary` / `metadata` by the runtime remains
**future work** (Chorais-side packaging), now with a validated handoff
contract and an empirical parse base to design against.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration