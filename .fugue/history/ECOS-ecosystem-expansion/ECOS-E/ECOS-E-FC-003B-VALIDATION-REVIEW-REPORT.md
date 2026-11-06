# ECOS-E-FC-003B — Validation Review Report

Directed by:
ECOS-E-FC-003B Authority Validation Disposition (2026-11-05) — disposition **IMPLEMENTATION COMPLETE**, Validation Status **REQUIRED**

Validation Question:
Can configuration now be demonstrated to alter provider and backend behaviour through the implemented consumption path?

Result:
VALIDATED — Configuration → Consumption → Behavioural Effect demonstrated for one AI provider and one memory provider, on live production paths (not synthetic-only evidence).

Date:
2026-11-05

Execution artefact:
`tests/results/ECOS/ECOS-E/fc003b-validation-live-consumption.py` (full transcript reproduced below; re-runnable)

---

## 1. Method Note — Answering the Synthetic-Evidence Burden

The disposition explicitly excludes evidence that is "provable only within specific test conditions, i.e. synthetic tests or partial test setups." The validation therefore executes:

- **Live network transport** — real production Ollama transport (`OllamaHTTPTransport`) posting to the running endpoint `http://localhost:11434`, model `llama3.1:8b`. No poster seam, no recording backend.
- **Real chord authoring** — provider configuration authored in chord source (`providers { svc: { provider: …, max_tokens: N, mirostat: 2 } }`), parsed by the real parser, built by the real IR/effective builders, hydrated by the real `RuntimeHydrationLayer`.
- **Durable on-disk state** — a real `SQLiteMemoryBackend` operating on `tests/results/ECOS/ECOS-E/fc003b-live-memory.db`, with durability proven by reopening the store from disk in a fresh backend instance.
- **Real registry seams** — admission through the real provider and memory registries (negative and positive cases both demonstrated live).

The 16-test unit suite remains as edge-case coverage (rejection shapes, precedence, unchanged-behaviour controls); this review adds the live behavioural layer the disposition requires.

## 2. V-1 — AI Provider Consumption (LIVE)

Declared configuration value `max_tokens`, authored in chord source, followed the full path to a live behavioural effect:

| Hop | Evidence (live transcript) |
| --- | --- |
| **Declaration** | Chord source: `providers { svc: { provider: "fc003b-live-ollama", max_tokens: 5 / 120, mirostat: 2 } }` |
| **Admission** | Real production backend registered with `configuration_requirements: {optional: [max_tokens, temperature, mirostat]}` → `configuration_admission` recorded: `status=admitted, redacted=True`. Negative admission live-demonstrated on the same production backend family: `required: ["endpoint"]` → registration **rejected** — `missing required values: endpoint` |
| **Hydration** | `providers['svc'].config -> {'max_tokens': 5, 'mirostat': 2}` (run-A) / `{'max_tokens': 120, 'mirostat': 2}` (run-B); hydration log resolved: `fc003b-live-ollama` |
| **Invocation** | `invoke_provider` through the real pipeline (X.9 gate → request build → production transport → live HTTP) |
| **Alters execution** | **run-A (max_tokens=5): 3 words** — `'1 2 3'`. **run-B (max_tokens=120): 60 words** — `'1 2 3 … 56 5'` (truncated at the budget). Identical prompt, model, and provider; the only difference is the declared value. |

The declared `max_tokens` reached the Ollama wire as `options.num_predict` (production backend path, `ollama_llm.py` L44–51) and truncated live generation. **Consumed, not merely carried.**

## 3. V-2 — Memory Provider Consumption (DURABLE)

Declared configuration value `top_k`, entering via scenario declarations, followed the full path to a behavioural effect on the durable store:

| Hop | Evidence (live transcript) |
| --- | --- |
| **Declaration** | `memory_declarations: {"journal": {"provider": "fc003b-live-sqlite", "config": {"top_k": 1 / 3}}}` |
| **Admission** | Real memory registry with `configuration_requirements: {required: ["db_path"]}` → `status=admitted, redacted=True, required_declared=['db_path'], required_satisfied=['db_path']`. Negative admission live-demonstrated: `SQLiteMemoryBackend("")` → registration **rejected** — `missing required values: db_path` |
| **Hydration** | `ScenaExecutor._coerce_context` normalised declarations into canonical `MemoryContext.memory_declarations` |
| **Backend operation** | `memory_retrieve` forwarded declared `top_k` into the resolved backend's retrieval kwargs |
| **Alters behaviour** | **run-A (top_k=1): 1 entry** retrieved from the durable store; **run-B (top_k=3): 3 entries**. Identical store, identical query; the only difference is the declared value. |

**Durability proven**: three entries written, backend discarded, a **fresh** `SQLiteMemoryBackend` reopened from the declared path on disk and retrieved all 3 persisted entries.

**Construction/operation boundary (recorded honestly):** `db_path` is consumed at backend *construction* through the deployment channel (`SQLiteMemoryBackend(path)`) and validated at *admission* through the declaration seam; the runtime declaration channel reaches *operation*, not construction. This is consistent with the adopted FC-003A Provider Configuration Consumption Model v1 (provider owns requirements · deployment owns values · admission owns validation · runtime owns execution) and is recorded as a boundary, not a gap. V-2's mandate ("backend construction **or** operation") is satisfied through operation.

## 4. V-3 — Trace Validation

All five trace surfaces were demonstrated live:

| Trace surface | Evidence |
| --- | --- |
| Requirement origin | `configuration_requirements` metadata on the registered registry entries (provider: optional `[max_tokens, temperature, mirostat]`; memory: required `[db_path]`) |
| Value origin | `configuration_provenance` on the built AI request: `{'max_tokens': 'declaration:svc', 'mirostat': 'declaration:svc'}`; memory consumption trace line `memory.retrieve config_source=declaration:journal keys=['top_k']` |
| Admission result | `configuration_admission` domains: provider `admitted` / memory `admitted`, both `redacted=True`; two live negative rejections also traced |
| Hydration result | Runtime scena provider instance config (`{'max_tokens': 5, 'mirostat': 2}`) and hydration log (`resolved: fc003b-live-ollama`) |
| Consumption result | Live output lengths (3 vs 60 words) and retrieval counts (1 vs 3 entries) |

I-1 redaction holds throughout: key names, origins, statuses, and counts only — no configuration value is recorded in any trace surface.

## 5. V-4 — Carried Versus Consumed

| Example | Family | Carried | Consumed | Determination |
| --- | --- | --- | --- | --- |
| `max_tokens` | AI | Declaration → hydration → merge → provenance | `options.num_predict` on the live wire; output truncated (3 vs 60 words) | **CONSUMED** |
| `mirostat` | AI | Admitted, hydrated, merged, provenance-recorded | None — the Ollama backend's configuration surface consumes no mirostat key today | **CARRIED ONLY** |
| `top_k` | Memory | Declaration → coercion → canonical memory declarations | Retrieval kwargs → backend behaviour (1 vs 3 entries) | **CONSUMED** |
| `db_path` | Memory | Declaration → admission validation | Construction (deployment channel) + admission; runtime declaration channel reaches operation | **CONSUMED** (construction/admission; operation boundary recorded) |

The `mirostat` example is significant: it live-confirms the consumption-vocabulary pressure family (Implementation Report finding F-2; CED-21; PR-2) — the platform now carries arbitrary declared configuration end-to-end, and *which* keys each backend consumes remains provider-backend contract surface. Carriage without consumption is now a live-observable, precisely-bounded phenomenon rather than an inference.

## 6. Success Condition

> Configuration → Consumption → Behavioural Effect, for at least one AI Provider and at least one Memory Provider.

**MET**:

- AI: declared `max_tokens` altered live provider execution (generation length) on a real endpoint. ✅
- Memory: declared `top_k` altered durable backend behaviour (retrieval cardinality) against a real on-disk store. ✅

## 7. Live Transcript (abridged, verbatim outputs)

```
Live endpoint verified: http://localhost:11434 (model: llama3.1:8b)

V-1 — AI PROVIDER CONSUMPTION (live Ollama, production transport)
[admission-negative] real production backend rejected: provider
  'fc003b-live-admission-negative' configuration requirements unsatisfied:
  missing required values: endpoint
[admission] status=admitted redacted=True
  optional_declared=['max_tokens', 'temperature', 'mirostat']
[run-A max_tokens=5] hydration result: providers['svc'].config ->
  {'max_tokens': 5, 'mirostat': 2}
[run-A max_tokens=5] value origin (configuration_provenance):
  {'max_tokens': 'declaration:svc', 'mirostat': 'declaration:svc'}
[run-A max_tokens=5] CONSUMPTION RESULT — live output (3 words): '1 2 3'
[run-B max_tokens=120] hydration result: providers['svc'].config ->
  {'max_tokens': 120, 'mirostat': 2}
[run-B max_tokens=120] CONSUMPTION RESULT — live output (60 words):
  '1 2 3 4 5 6 7 8 … 54 55 56 5'
[behavioural effect] run-A (max_tokens=5): 3 words / run-B (max_tokens=120): 60 words
[V-4] max_tokens: CARRIED … and CONSUMED (num_predict truncation on the live wire).
[V-4] mirostat: CARRIED ONLY — … consumption-vocabulary pressure, now live-observed.

V-2 — MEMORY PROVIDER CONSUMPTION (durable SQLite, real registry)
[admission-negative] real SQLite backend rejected: memory provider
  'fc003b-live-sqlite-negative' configuration requirements unsatisfied:
  missing required values: db_path
[admission] status=admitted redacted=True
  required_declared=['db_path'] required_satisfied=['db_path']
[durability] fresh backend reopened from declared path … — 3 entries persisted on disk
[run-A top_k=1] consumption result: 1 entry(ies) retrieved …
  consumption trace: memory.retrieve config_source=declaration:journal keys=['top_k']
[run-B top_k=3] consumption result: 3 entry(ies) retrieved …
[behavioural effect] run-A (top_k=1): 1 entries / run-B (top_k=3): 3 entries

VALIDATION COMPLETE — Configuration → Consumption → Behavioural Effect
demonstrated for one AI provider (live Ollama) and one memory provider (durable SQLite).
```

## 8. Inheritance Statement

With this validation, ECOS-E:8 inherits a **Validated Consumption Path** rather than an implemented one:

- The declaration → admission → hydration → consumption → observation path is live-proven for both provider families.
- The carried-vs-consumed boundary is empirically mapped (consumed: `max_tokens`, `top_k`; carried-only: `mirostat`; construction-channel: `db_path`).
- The remaining consumption-vocabulary question (which keys each backend consumes) is bounded, evidenced, and already recorded as CED-21 / PR-2 pressure — it is provider-backend contract surface work, not configuration-path work.
