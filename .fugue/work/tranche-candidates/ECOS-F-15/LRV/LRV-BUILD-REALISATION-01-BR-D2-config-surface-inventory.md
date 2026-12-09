# LRV-BUILD-REALISATION-01 BR-D2 — Configuration Surface Inventory

**Programme:** ECOS-F:15 LRV · **Act:** AUTHORITY-ECOS-F-15-LRV-BUILD-REALISATION-01
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Governing requirement:** BR-2 — promote hidden operational dependencies to explicit runtime configuration surfaces. The requirement is *no hidden operational dependency*, not *no defaults*.

## 1. Resolution precedence of record

**flag > environment > built-in default**, implemented in `resolveLLMTransport` (`cmd/lrv/provider_llm.go`). An invocation that declares nothing resolves every parameter to the default of record and reproduces the pre-act posture byte-for-byte (AC-BR-7/AC-BR-8: no accepted evidence invalidated; existing estates remain replayable — estates are captured journals, not CLI sessions).

## 2. Live transport parameters

| Parameter | Flag (new) | Environment (pre-existing) | Default of record | Validation posture |
|---|---|---|---|---|
| Endpoint | `-llm-endpoint` | `WS_D_LLM_ENDPOINT` | `http://192.168.68.86:11434` | any non-empty value admissible; disclosed operator LAN default |
| Model | `-llm-model` | `WS_D_LLM_MODEL` | `gemma4:26b` | **closed set** `gemma4:26b` / `gemma4:12b` / `gpt-oss:latest` (ADDENDUM-05) — outside set refused from *either* source; refusal names both surfaces |
| Context window | `-llm-num-ctx` | `LATTICE_TEST_LLM_NUM_CTX` | `8192` | positive integer; invalid value from any source is a typed ET-1 refusal |
| Generation limit | `-llm-num-predict` | `LATTICE_TEST_LLM_NUM_PREDICT` | `2048` | positive integer; typed ET-1 refusal |
| Recovery attempts | `-llm-max-attempts` | — | `3` | **governed bound** (POSTURE-REVIEW-01 PR-5): admissible range 1..3; exceeding 3 refused ("configuration may tighten the bounded recovery posture but never exceed the POSTURE-REVIEW-01 PR-5 bound of record") |
| Execution salt | `-llm-salt` (pre-existing, PR-4) | — | minted per attempt | declared, recorded, replayable input-side variation; temp 0 always |

## 3. Pre-act vs post-act posture

| Dependency | Before | After |
|---|---|---|
| Endpoint | env-only, hidden LAN default | flag > env > default; default disclosed in `docs/developer-build-guide.md` §5 |
| Model | env-only, hidden | flag > env > default; closed set documented (AC-BR-5) |
| Context / generation budget | env-only, hidden | flag > env > default |
| Recovery bound | hard-coded const, not configurable | flag-declared 1..3, governed ceiling, rendered in the journal disclosure line |
| Recovery bound disclosure | rendered the const (3) always | renders the **runtime bound of the run**; byte-identical to pre-act output when the bound is 3 (journal byte-neutrality preserved) |

## 4. Refusal discipline (no silent configuration)

- Invalid values from any source are typed refusals — nothing is ever silently defaulted (pre-existing posture, now uniform across flag and env sources).
- **New disclosure refusal:** declaring any `-llm-*` transport flag (including `-llm-salt`) on an echo run is refused rather than silently ignored — configuration that has no effect on the selected provider must not pass unnoticed. **Disclosure:** `-llm-salt` on an echo run was previously silently ignored; the refusal is a new CLI-surface behaviour, disclosed here. It cannot affect any accepted estate (no accepted estate was produced by such an invocation; estates are journals, not CLI sessions).

## 5. What was deliberately NOT changed

- Defaults of record: endpoint, model, budget, bound — all byte-identical.
- Closed model set — not widened; widening would be a governance act, not a build act.
- PR-5 ceiling of 3 — not raised; only tightenable.
- Temperature — 0 always; salt remains the sole declared input perturbation (POSTURE-REVIEW-01 §5/§6 of record).
- Env vars remain supported — the flag surface is additive; no operator workflow is broken.
