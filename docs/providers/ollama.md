# Ollama Provider — Configuration Surface

Reference AI provider configuration surface, documented using the
[Provider Configuration Blueprint](provider_configuration_blueprint.md).
Evidence basis: ECOS-E:6 Reference AI Provider Validation, FC-003B
implementation and live validation review (2026-11-05).

## Provider Identity

```
provider:
  id: ollama            # registered per deployment via register_ollama_production_provider
  family: ollama
  version: 1.0.0
```

Backend: `OllamaLLMProviderBackend` (`chorais/providers/ollama_llm.py`),
deterministic Ollama-compatible generate backend with injectable transport.
Production transport: `OllamaHTTPTransport` bound via
`build_ollama_provider_backend` / `register_ollama_production_provider`
(`chorais/providers/ollama_runtime_transport.py`); opt-in registration
(Activation Default OFF).

## Purpose

Local/remote LLM completion through an Ollama-compatible HTTP generate
endpoint. Primary runtime role: `llm.generate` provider backend.
Dependencies: a reachable Ollama endpoint supplied by the deployment.

## Configuration Surface

| Key | Required | Consumed | Default | Behavioural Effect |
|---|---|---|---|---|
| endpoint | Yes (engine/deployment channel) | Yes (engine) | — | Connection target bound into the transport |
| timeout_seconds | No (engine/deployment channel) | Yes (engine) | 600.0 | Transport timeout |
| model | No | Yes | `llama3.2` | Selects the model sent on the wire (`payload.model`) |
| max_tokens | No | Yes | 512 (invocation default) | Completion budget → wire `options.num_predict` |
| temperature | No | Yes | 0.0 | Sampling temperature → wire `options.temperature` |
| stream | No | Yes* | `false` | Payload `stream` flag; *production transport forces `false` (non-streaming transport) |
| mirostat | No | No — carried only | — | Merged into the request but has no backend carriage path today (disclosed; see Ignored Keys) |

Engine-channel keys (`endpoint`, `timeout_seconds`) are deployment-owned
and bound at backend construction; they are not provider-declaration keys.

## Required Keys

Declared per deployment through the opt-in registration seam. The FC-003B
reference registration declared:

```
configuration_requirements:
  required: [base_url]
  optional: [model]
```

Required values are validated at admission; the shape above is the
machine-readable source of truth for that registration.

## Optional Keys

`model`, `max_tokens`, `temperature`, `stream` — plus any
deployment-declared optional keys.

## Consumed Keys

- `model` — alters which model executes.
- `max_tokens` — alters completion length (wire `options.num_predict`).
- `temperature` — alters sampling (wire `options.temperature`).
- `stream` — alters streaming behaviour (transport-dependent; production
  transport forces `stream: false`, per the ECOS-E:6 PR-3 evidence).

## Ignored Keys

- `mirostat` (and other Ollama options not listed above, e.g. `keep_alive`,
  `format`) — admitted, hydrated, and merged into the request, but the
  backend has no carriage path for them today. Disclosed per the
  consumed-or-disclosed principle (FC-003B honest finding F-2 /
  consumption-vocabulary pressure, consistent with CED-21 and PR-2). They
  may become consumed keys when backend carriage surfaces are extended;
  until then they are carried only.

## Admission Behaviour

- Missing Required: REJECT (`ProviderMetadataError`)
- Malformed: REJECT (malformed requirement shapes fail loudly)
- Unknown: WARN (`X7402`, status `admitted_with_warnings`)
- Ignored: DISCLOSED (this page)

The admission outcome is committed as a redacted `configuration_admission`
metadata domain (key names and status only).

## Provenance Surfaces

- Requirements: `configuration_requirements` on the registry entry.
- Admission Result: redacted `configuration_admission` (`redacted: True`).
- Hydration Result: chord map-form provider values hydrate into
  `RuntimeProviderInstance.config` and cross into the runtime context as
  canonical declarations.
- Consumption Result: `configuration_provenance` per-key origin
  (`context` / `declaration:<alias>` / `request`); deterministic
  precedence request > declaration > context. Secret values are never
  recorded (test-asserted).

## Runtime Effects

| Key | Runtime Effect |
|---|---|
| max_tokens | Alters completion length (live: 5 → 3 words vs 120 → 60 words on llama3.1:8b) |
| temperature | Alters sampling temperature on the wire |
| model | Alters which model executes |

## Validation Evidence

- ECOS-E:6 live validation: real transport, real endpoint, real invocation
  (`ECOS-E-6-reference-ai-provider-validation` evidence pair; live Ollama).
- FC-003B Validation Review (2026-11-05): declared `max_tokens` altered
  live provider execution (V-1, consumed); `mirostat` confirmed carried
  only (V-4). Suite: `tests/unit/test_ecose_fc003b_configuration_consumption.py`
  (16/16) — declaration value 77 reaches the wire as `options.num_predict`.
- Last validation date: 2026-11-05.

## Known disclosures

- Declared `supported_models` (`llama3.2`, `mistral`) are not enforced at
  selection (declaration inertness; PR-2 escalation candidate, retained
  for authority). Disclosed, not repaired here.
- Keys beyond the consumed set are carried, not filtered (Filtered posture
  is Reserved — Not Implemented).
