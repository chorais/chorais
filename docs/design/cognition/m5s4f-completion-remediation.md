# M.5.4.F Completion Remediation Report (F-1)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-06 |
| Tranche | HITL-3 / Batch M — M.5.4.F (close-out), workstream F-1 |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead close-out review 2026-10-06; Batch M closed; Single-Persona Cognition Runtime CERTIFIED — WITH DEFERRED ITEMS) |
| Scope | Removal of the hardcoded/default 512-token execution path; provider-config driven completion budgets per the M.5.4.E ownership model |
| Ruling | "I authorise the increase of the DEFAULT_COMPLETION_BUDGET to be 1024 instead of 512." (tech lead, 2026-10-05) |
| Evidence | `tests/results/HITL-3/Batch-M/m5s4f-natural-completion.py` (`census` PASS); regression suites 888 tests PASS |

---

## 1. Objective (from the F directive)

M.5.4.E established ownership of the 512-token completion boundary: a
**Configuration Limitation, Host-Owned, Overridable**. F-1 was authorised to:

- remove the hardcoded/default 512-token execution path where appropriate;
- replace it with **provider-config driven completion budgets** using the
  ownership model validated by M.5.4.E;
- demonstrate that completion length is derived from configuration rather
  than an embedded runtime constant.

## 2. Remediation implemented

### 2.1 `chorais/runtime/persona_executor.py` (host)

- **`DEFAULT_COMPLETION_BUDGET = 1024`** (line 69) — single named constant,
  tech-lead-authorised, replacing the scattered literal-512 execution
  defaults (comment block lines 62–68 cites the ruling).
- **`_resolve_completion_budget()`** (lines 1254–1303) — deterministic,
  engine-side resolution in the M.5.4.E-validated order:
  1. persona expansion `provider_config["max_tokens"]` → source `persona_expansion_config`
  2. persona fields `max_tokens` (NumberIR / StringIR, coerced via `int()`) → source `persona_field`
  3. `provider_context.provider_config["max_tokens"]` → source `provider_context_config`
  4. `DEFAULT_COMPLETION_BUDGET` → source `default`
- **Loud failure (M-S9)**: a present-but-invalid budget (non-integer,
  non-positive) raises `ValueError` naming the offending value and its
  source **before any provider invocation** — no silent degradation, no
  best-effort interpretation.
- **`_normalize_request()`** (lines 1148–1165) embeds
  `{max_tokens, max_tokens_source}` in the request payload for
  explainability; `execute()` emits the `persona.provider.budget
  max_tokens=<v> source=<s>` log line (lines 157–166). The source key is
  executor-internal and **never crosses the delegated contract** —
  `execution_parameters` carry the resolved integer only (census leakage
  guard proves this).
- **Retired literal fallbacks** (lines 657, 891, 1005):
  `_build_delegation_request`, `_delegated_provider_execution` and
  `_to_provider_request` now fall back to `DEFAULT_COMPLETION_BUDGET`
  (defensive only — the value is resolved upstream).

### 2.2 `chorais/providers/ollama_llm.py` (carriage)

- `DEFAULT_COMPLETION_BUDGET = 1024` (lines 12–16) mirrored as a
  **carriage-level fallback only** — the PersonaExecutor always supplies a
  resolved budget on delegated and in-process paths; the constant is
  exercised solely by direct adapter use. `num_predict` derives from
  `request.parameters["max_tokens"]` (line 47).

### 2.3 `cognition/provider/ollama.py` (legacy, deliberately unchanged)

- Constructor default `max_tokens=512`, env override `OLLAMA_MAX_TOKENS`
  (lines 25, 31; `num_predict` at 41, 109) — **Mode-A path only**, not
  reachable from the delegated seam. Left unchanged deliberately and
  documented; any remediation belongs to the Mode-A client's own owner.

## 3. Census evidence (offline, no network)

`m5s4f-natural-completion.py census` — **PASS**, all scenarios
(`budget-resolution-matrix-m54f.json` / `.md`):

| Check | Result |
| --- | --- |
| `chorais.runtime.persona_executor.DEFAULT_COMPLETION_BUDGET == 1024` | PASS |
| `chorais.providers.ollama_llm.DEFAULT_COMPLETION_BUDGET == 1024` | PASS |
| No configuration anywhere → 1024, source `default` | PASS |
| `provider_context.provider_config {"max_tokens": 2048}` → 2048, source `provider_context_config` | PASS |
| Persona field NumberIR 4096 over host config 2048 → 4096, source `persona_field` | PASS |
| Persona field StringIR "2048" → 2048 (int coercion), source `persona_field` | PASS |
| Expansion provider_config 8192 over field 4096 over config 2048 → 8192, source `persona_expansion_config` | PASS |
| Invalid persona field `"not-a-number"` → LOUD_FAILURE, backend_calls=0 | PASS |
| Invalid host config `0` → LOUD_FAILURE, backend_calls=0 | PASS |
| Delegated-contract leakage (`max_tokens_source` in bridge-seen parameters) | 0 occurrences |

Every valid scenario was executed **end-to-end through the delegated chain**
to a recording mock backend: the resolved budget reached
`request.parameters.max_tokens` verbatim, and the bridge-seen parameter keys
contained no source attribution (contract integrity).

## 4. Regression evidence

| Suite | Result |
| --- | --- |
| PersonaExecutor-adjacent unit tests (12 files) | 201 passed |
| Batch-M dark s3/s4 + golden s1/s2/s3 + fastlane persona-provider | 76 passed |
| Accepted M.5.4 regression suites (M.5.1–M.5.4, A/D-1/D-2/D-4/D-6, provider/transition/chorus contracts) | 611 passed |
| **Total** | **888 passed, 0 failed** |

No repo test pinned the former 512 default (verified by search before
editing). No test required modification.

## 5. Natural-behaviour demonstration (config-driven end-to-end)

The F corpus (336 pairs × 2 models) executed with the budget resolved from
the **host provider configuration layer** (`provider_context.provider_config
{"max_tokens": 1024}`, source `provider_context_config`):

- bridge-observed `max_tokens == 1024` for **672/672** pairs;
- distinct parameter set per model: exactly `{"max_tokens": 1024, "temperature": 0.0}`;
- prompt bytes byte-equal the accepted D-6 artefacts for 672/672 pairs
  (budget is not prompt-visible — E ladder finding re-proven at scale);
- truncation collapsed from 36.31 % / 53.57 % (E, budget 512) to
  **0.30 % / 0.30 %** (1/336 each) — see `m5s4f-natural-completion-analysis.md`.

Together: the census proves the resolution ladder and the authorised default;
the corpus proves a configuration layer drives completion length in real
executions. Completion length is **derived from configuration, not an
embedded runtime constant**.

## 6. Rollback assessment

- **RG-F-1 (config-driven):** satisfied — census layer precedence + corpus
  `max_tokens_source = provider_context_config` evidence.
- **RG-F-2 (loud failure):** satisfied — invalid budgets raise before any
  provider call (census scenarios 6–7: backend_calls=0).
- **RG-F-3 (no contract change):** satisfied — execution_parameters remain
  the resolved integer; no leakage (0/672); no grammar change; no schema
  change; no persona migration.
- **RG-F-4 (regression):** satisfied — 888/888 suites pass.
- **RG-F-5 (determinism):** resolution is a pure function of configuration
  (no environment reads, no LLM involvement); same inputs → same budget.
- **Rollback path:** revert the two files; the sole behavioural surface is
  budget resolution. Legacy Mode-A client untouched.

## 7. Ownership summary (post-remediation)

| Surface | Authority | State |
| --- | --- | --- |
| Completion budget default (1024) | Chorais host (authorised constant) | REMEDIATED |
| Budget resolution order | Chorais host (`_resolve_completion_budget`) | REMEDIATED |
| Budget carriage (`num_predict`) | Bridge/adapter (verbatim passthrough) | Verified (census + corpus) |
| Per-persona override | Persona expansion config / persona fields | Verified (census layers 1–2) |
| Host runtime configuration | `provider_context.provider_config` | Verified (census layer 3 + corpus) |
| Legacy Mode-A client default (512 + env) | Legacy client owner | UNCHANGED (documented) |

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration