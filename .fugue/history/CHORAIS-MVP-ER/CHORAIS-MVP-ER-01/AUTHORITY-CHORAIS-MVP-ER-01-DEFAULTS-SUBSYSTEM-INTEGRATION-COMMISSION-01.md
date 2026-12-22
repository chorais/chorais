# AUTHORITY COMMISSION

## AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-SUBSYSTEM-INTEGRATION-COMMISSION-01

Programme: CHORAIS-MVP-ER-01
Executor: Zed (FM-M7 Fugue-Fast)
Authority: figurativelycthulhu
Status: ISSUED
Disposition: AUTHORISE DEFAULTS SUBSYSTEM INTEGRATION INTO THE CHORAIS EXECUTION BUDGET AND PROVIDER RESOLUTION PATH / BOUNDED IMPLEMENTATION / NO PROTECTED-SURFACE MODIFICATION / STOP AT MILESTONE RETURN

---

## 1. Purpose

Wire the existing `chorais.chord.defaults.DefaultsRegistry` (user-level `~/.chorais/config.yaml` and project-level `./chorais.yaml`, two-tier merged) into the Chorais runtime so that persona LLM execution can draw completion budgets, models, temperature and context-window carriage from a governed defaults source.

Motivation of record: the WS-9 live cluster demonstration (`ws6a_cluster_execution.chord (live)`) executes against a live ollama transport but hard-truncates persona answers at the authorised 1024-token default (`DEFAULT_COMPLETION_BUDGET`, M.5.4.F F-1). Without a governed way to raise the completion budget, the live cluster demonstration cannot produce a real, complete answer and the essential MVP demonstration capability is not genuinely demonstrable. The closed grammar has blocked every prior route (persona cognition-block `max_tokens` → parse error; persona invocation kwarg → ignored; providers-block entry → ignored).

This commission closes that gap through the defaults subsystem, not through grammar or runtime-API changes.

## 2. Precedent of record

The design is grounded in existing, accepted evidence:

1. **M.5.4.F F-1 budget resolution matrix** (`tests/results/HITL-3/Batch-M/materialisations-f/budget-resolution-matrix-m54f.md`): the authorised tier order `persona_expansion_config → persona_field → provider_context_config → DEFAULT_COMPLETION_BUDGET (1024)`; loud `ValueError` on invalid/non-positive budgets (M-S9); `max_tokens_source` provenance in the request payload and the `persona.provider.budget max_tokens=<v> source=<s>` log line. This commission inserts defaults tiers into that exact order.
2. **Lattice ECOS-F T-15 LRV live transport** (`lattice/cmd/lrv/provider_llm.go`, AUTHORITY-ECOS-F-15 lineage): transport budget (num_ctx 8192 / num_predict 2048) resolved once at construction — Execute never re-reads the environment; budget carried additively via the ollama `Options` map; invalid budget values are typed loud refusals, never silently defaulted; closed model allow-list (gemma4:26b / gemma4:12b / gpt-oss:latest) with out-of-set overrides refused.
3. **PB-1 transport lesson** (Lattice LLM-V7): a thinking-model exhausted `num_predict` inside the thinking channel producing empty documents; lesson of record — "disable the channel or raise num_predict; keep the posture disclosure". This commission adopts the raise-the-budget option via defaults. Adding a `think`/thinking-channel control is NOT in the authorised field set and is recorded as a forward concern, not implemented.
4. **In-repo template precedent**: the `chord config edit` template already documents `defaults.persona.metadata.max_tokens: 4096`.

## 3. Authorised schema

The user-level defaults file is `~/.chorais/config.yaml`. The authorised schema (mapping-keyed providers block, not list):

```yaml
defaults:
  persona:
    metadata:
      provider: "ollama"       # default provider for personas lacking one
      model: "gpt-4.1"         # default model (terminal "default" fallback tier only)
      temperature: 0.2
      max_tokens: 4096
      num_ctx: 8192            # carriage only; never an invented default
  providers:
    llm:
      ollama:
        allowed_models: ["gemma4:12b", "gpt-oss"]
        max_tokens: 16384
        num_ctx: 8192
      openai:
        key_env: "OPENAI_API_KEY"   # environment REFERENCE only
        allowed_models: ["abc", "def"]
        max_tokens: 65536
```

## 4. Decision points (settled)

- **DP-1**: Defaults are a default layer, not an override layer. Authored persona/stage/expansion values always win; defaults fill only what remains unresolved.
- **DP-2**: Model defaults are IN scope. The defaults model applies ONLY at the terminal `"default"` model fallback tier. Precedence: authored/declared persona model > `declared_provider_models` (providers block declaration) > `defaults.persona.metadata.model` > `"default"`.
- **DP-3**: `num_ctx` is carriage only — forwarded to the provider transport when present, never invented as a default where absent, never written into `execution_parameters` on the delegated path (identity risk).
- **DP-4**: Budget resolution tier order of record: persona expansion config → persona fields → `defaults.persona.metadata.max_tokens` → `defaults.providers.llm[<provider>].max_tokens` → host provider_context config → `DEFAULT_COMPLETION_BUDGET` (1024). Source strings for provenance: `defaults_persona_metadata`, `defaults_llm_providers:<provider>`.
- **DP-5**: The providers block is mapping-keyed by provider name. Lists are replaced wholesale by the existing merge function; a mapping-keyed form is required.
- **DP-6**: Per-provider `max_tokens` is a DEFAULT, not a ceiling. No clamping of higher-authored values is authorised.
- **DP-7**: Temperature resolution: expansion config → persona field → `defaults.persona.metadata.temperature` → 0.0. Absent and explicit 0.0 must be distinguished (explicit presence check; the current `_extract_numeric_value` helper cannot distinguish).
- **DP-8**: Attribution is additive-only: a `defaults_model_applied` key (with source) is added to `model_attribution` ONLY when a defaults value was applied. Absence semantics keep all existing evidence byte-identical.
- **DP-9**: `allowed_models` enforcement applies only to providers with a registered production transport (ollama). Other providers' entries are schema-validated but inert. Enforcement is fail-closed: a resolved final model outside a defaults-configured provider's allow-list is a loud refusal, never a silent pass.
- **DP-10**: Secrets: only `key_env` (an environment variable REFERENCE) is accepted. A literal `key` field is rejected loudly. Defaults never carry or log secret material.
- **DP-11**: Validation is closed-field-set: unknown fields under `defaults.providers.llm[<provider>]` (permitted: `allowed_models`, `max_tokens`, `num_ctx`, `key_env`) and malformed values are loud errors. Malformed defaults refuse loudly rather than being ignored.

## 5. Implementation scope

### DM-M1: DefaultsRegistry extension (`chord/defaults.py`)

- Add the `providers` key to the fixed defaults key set in both `load_from_files` and `load_from_config`.
- Add `get_llm_provider_defaults()` returning the mapping-keyed providers block.
- Closed-field-set validation per DP-9..DP-11; loud errors on malformed input.
- Existing behaviour unchanged when the file lacks the new key.

### DM-M2: Persona executor budget/model/temperature tiers (`chorais/runtime/persona_executor.py`)

- New constructor kwarg `runtime_defaults: Mapping | None = None` (pattern of `declared_provider_models`; empty → byte-identical behaviour).
- Insert defaults budget tiers into `_resolve_completion_budget` after the persona-field tier and before the host provider_context tier, with DP-4 source strings.
- Extend `_normalize_request`: temperature tier (DP-7, explicit presence check), `num_ctx`/`num_ctx_source` carriage, defaults-model tier and additive `defaults_model_applied` attribution key (DP-2, DP-8, only-when-present keys).
- `_initialize_context`: defaults-model tier after the declared-model fallback tier; `allowed_models` fail-closed enforcement (DP-9).
- Thread `provider_name` from `execute()` into `_normalize_request` as an optional kwarg (existing evidence script call sites unaffected).

### DM-M3: Transport carriage (`chorais/providers/ollama_llm.py`) and wiring (`chord/bootstrap/run_chord.py`)

- `ollama_llm.py` `invoke`: map `parameters["num_ctx"]` → ollama `options["num_ctx"]` additively; absent → payload byte-identical; invalid value → loud `ProviderNormalizationError`.
- `run_chord.py` `_build_persona_executor`: build `runtime_defaults` from the DefaultsRegistry (`persona_metadata`, `llm_providers`) and pass to `PersonaExecutor`. Only `run_chord` passes it; other executor construction sites are untouched.
- **Disclosure**: this touches `ollama_llm.py`, whose digest feeds the standing M7/C-1/SR-3 reconciliation lane. The digest change is expected, disclosed, and never repinned.

### DM-M4: Live verification and regression

- Create `~/.chorais/config.yaml` with the authorised defaults for the demo (ollama, gemma4:12b, max_tokens 4096, num_ctx 8192, temperature 0.2).
- Execute `tests/fixtures/cluster/ws6a_cluster_execution_live.chord` live through the CLI with the demo question; verify a real, complete answer, budget resolved from defaults with correct source attribution, no 1024 truncation.
- Full-unit regression: `python3 -m pytest tests/ -x0 -q` against baseline 11,981 passed / 3 attributed failures (C-1, C-2, C-3) / 12 skipped / 412 subtests. No unexplained drift.

## 6. Acceptance criteria

| Gate | Requirement |
|---|---|
| AC-D1 | DefaultsRegistry accepts the authorised schema; closed-field-set and loud-failure validation evidenced |
| AC-D2 | Budget tier order matches DP-4 exactly; source attribution records the defaults tier actually used |
| AC-D3 | Model precedence matches DP-2; `allowed_models` fail-closed enforcement evidenced |
| AC-D4 | Temperature resolves per DP-7 with absent-vs-0.0 distinction |
| AC-D5 | `num_ctx` carriage additive-only; absent-num_ctx wire payload byte-identical (exact wire capture) |
| AC-D6 | Empty/absent defaults leave every existing resolution byte-identical |
| AC-D7 | Live fixture executes end to end with a complete answer and defaults-sourced budget |
| AC-D8 | Full-unit regression matches baseline; three standing failures retain identities; zero unexplained drift |
| AC-D9 | Protected surfaces unchanged except the disclosed `ollama_llm.py` digest; no repinning |
| AC-D10 | Complete Fugue recording, per-path staging, local commits only, no push, STOP at Authority review |

## 7. Explicit non-effects

This commission does not:

- Modify Chord grammar, parser pins, or the reserved-word pin.
- Add a `think`/thinking-channel control (PB-1 forward concern only).
- Introduce a default timeout, deadline or cancellation policy (SR-2 untouched).
- Authorise M7, XM8 or DS18 repinning (SR-3/SR-4 untouched).
- Extend defaults to the delegated corpus path's `execution_parameters` (DP-3).
- Add file upload, arbitrary path carriage, or new fixtures.
- Touch WS-9's accepted Presence/Sutarti surfaces beyond what the live fixtures already require.
- Close WS-9, close MVP-ER-01, or activate any successor.

## 8. Recording

Zed shall record this issued instrument verbatim, execute DM-M1 through DM-M4, produce the evidence report, record via dated supersession (session log, active tranche, tranche map, INDEX.md), use explicit per-path staging, local commits only, no remote push, preserve all pre-existing scratch, and STOP at Authority review.

Signed: figurativelycthulhu
