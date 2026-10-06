# M.5.4.F Structured Consumption Analysis (F-2)

Generated: 2026-10-06T09:34:04.372467+00:00

- runtime structured parser exists: **False**
- runtime consumption: provider output as opaque text (PersonaResult.output); provider_metadata carries provider/model/latency/delegation carriage
- declared structured fields: answer / confidence / reasoning_summary / metadata are declared in the materialised IO CONTRACT (output_contract) and consumed by analysis-side tooling only

## Consumption path citations

- **PersonaResult (Chorais-side consumption type)** — `chorais/runtime/persona_executor.py` (lines 70-79): fields: output (str), memory_written, safety_violations, provider_metadata (dict), logs — the runtime consumes the provider output as opaque text; no parsed structured fields
- **PersonaExecutor response normalisation** — `chorais/runtime/persona_executor.py` (lines 1182-1195): _normalize_response coerces the provider response to str (dict/list json-dumps fallback) — no schema parsing
- **Cognition engine response interpretation** — `cognition/engine/runtime.py` (lines 232, 280): _interpret_provider_response returns {output, provider} only; loud shape validation (M-S9); raw output carriage deferred (D-M5.3-4); no JSON/structured parsing of model content
- **Declared output contract fields** — `materialisations-d6/prompts.<scenario>/<persona>/prompt.txt` (IO CONTRACT: section of each accepted D-6 prompt artefact): answer / confidence / reasoning_summary / metadata are DECLARED in the materialised IO CONTRACT output_contract section and are consumed by analysis-side tooling only — no runtime parser exists

## Per-model empirical parse profile

| model | rows | strict JSON | strict rate | trunc-JSON repairable | complete | recoverable | partial | unrecoverable |
|---|---|---|---|---|---|---|---|---|
| model-a | 336 | 147 | 0.4375 | 0/0 | 256 | 1 | 74 | 5 |
| model-b | 336 | 165 | 0.4911 | 0/0 | 229 | 0 | 95 | 12 |

## Container distribution

- model-a: {"json": 147, "json-malformed": 7, "markdown-labelled": 146, "markdown-light": 10, "prose": 26}
- model-b: {"json": 165, "json-malformed": 2, "markdown-labelled": 131, "markdown-light": 1, "prose": 37}

## Conformance of declared fields (observations)

- model-a: present=958 partial=100 absent=55 of 1113 observations
- model-b: present=828 partial=196 absent=89 of 1113 observations
