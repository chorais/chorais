# M.5.4.F Budget Resolution Matrix (F-1)

Generated: 2026-10-06T08:40:17.152530+00:00  
Ruling: I authorise the increase of the DEFAULT_COMPLETION_BUDGET to be 1024 instead of 512. (tech lead, 2026-10-05)

## Module constants

- `chorais.runtime.persona_executor.DEFAULT_COMPLETION_BUDGET` = 1024 (authorised 1024)
- `chorais.providers.ollama_llm.DEFAULT_COMPLETION_BUDGET` = 1024 (authorised 1024)

## Resolution order

1. persona_expansion_config (context.metadata expansions[].provider_config.max_tokens)
2. persona_field (persona fields max_tokens, NumberIR or StringIR coerced via int())
3. provider_context_config (provider_context.provider_config['max_tokens'])
4. default (DEFAULT_COMPLETION_BUDGET = 1024, authorised)

## Scenarios

| scenario | outcome | budget | source | backend params | leakage | pass |
|---|---|---|---|---|---|---|
| default_authorised_1024 | EXECUTED | 1024 | default | ['max_tokens', 'temperature'] | False | True |
| provider_context_config_2048 | EXECUTED | 2048 | provider_context_config | ['max_tokens', 'temperature'] | False | True |
| persona_field_number_overrides_context | EXECUTED | 4096 | persona_field | ['max_tokens', 'temperature'] | False | True |
| persona_field_string_2048 | EXECUTED | 2048 | persona_field | ['max_tokens', 'temperature'] | False | True |
| persona_expansion_config_top_precedence | EXECUTED | 8192 | persona_expansion_config | ['max_tokens', 'temperature'] | False | True |
| invalid_persona_field_string | LOUD_FAILURE (calls=0) | — | — | — | — | True |
| invalid_provider_context_zero | LOUD_FAILURE (calls=0) | — | — | — | — | True |

## F-1 ownership citations

- **PersonaExecutor authorised default constant** (REMEDIATED (F-1)) — `chorais/runtime/persona_executor.py` lines [62, 69]: DEFAULT_COMPLETION_BUDGET = 1024 (tech-lead authorised); single named constant replaces scattered literal-512 defaults. Authority: chorais host (configuration). Overridable: persona expansion config / persona fields / provider_context.provider_config.
- **PersonaExecutor budget resolution** (REMEDIATED (F-1)) — `chorais/runtime/persona_executor.py` lines [1254, 1303]: _resolve_completion_budget: expansion provider_config -> persona fields -> provider_context.provider_config -> default; int coercion; loud ValueError on invalid/non-positive budgets (M-S9). Authority: chorais host (configuration). Overridable: ordered configuration layers above.
- **PersonaExecutor request normalisation + budget log** (REMEDIATED (F-1)) — `chorais/runtime/persona_executor.py` lines [157, 166, 1148, 1165]: _normalize_request embeds resolved {max_tokens, max_tokens_source} in the request payload; execute() emits persona.provider.budget max_tokens=<v> source=<s>. Authority: chorais host (explainability). Overridable: n/a (observability).
- **PersonaExecutor retired literal fallbacks** (REMEDIATED (F-1)) — `chorais/runtime/persona_executor.py` lines [657, 891, 1005]: _build_delegation_request / _delegated_provider_execution / _to_provider_request fall back to DEFAULT_COMPLETION_BUDGET (defensive only — value is resolved upstream in _normalize_request). Authority: chorais host (configuration). Overridable: n/a (defensive fallback).
- **Generic provider backend (production adapter library)** (REMEDIATED (F-1)) — `chorais/providers/ollama_llm.py` lines [12, 16, 47]: DEFAULT_COMPLETION_BUDGET = 1024 mirrored as carriage-level fallback; num_predict = parameters.max_tokens. Authority: adapter (same host-default pattern; not the delegated corpus path). Overridable: via request parameters.
- **Legacy cognition provider client** (UNCHANGED (deliberate — outside the delegated path; documented)) — `cognition/provider/ollama.py` lines [25, 31, 41, 109]: constructor default max_tokens=512; env OLLAMA_MAX_TOKENS override; num_predict = self.max_tokens. Authority: client configuration (env-overridable; Mode-A path only — not the delegated corpus path). Overridable: OLLAMA_MAX_TOKENS environment variable.
