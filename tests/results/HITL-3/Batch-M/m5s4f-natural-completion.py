#!/usr/bin/env python3
"""M.5.4.F Batch M Close-Out — Natural Completion Analysis evidence.

Directive: M.5.4.F (HITL-3 / Batch M, authorised 2026-10-05). Close-out tranche
— evidence-led, determines whether Batch M deserves closure and whether the
single-persona cognition roundtrip can be certified. F-1 remediated the 512
completion budget into configuration-driven resolution; this script produces
the F evidence base under the tech-lead ruling of 2026-10-05:

    "I authorise the increase of the DEFAULT_COMPLETION_BUDGET to be 1024
     instead of 512."

F-1 remediation (implemented, regression-tested this tranche):
  chorais/runtime/persona_executor.py — DEFAULT_COMPLETION_BUDGET = 1024
  (authorised), _resolve_completion_budget() resolution order
  persona expansion provider_config -> persona fields ->
  provider_context.provider_config -> authorised default; loud failure on
  present-but-invalid budgets (M-S9); retired scattered literal-512 fallbacks;
  persona.provider.budget log line (value + source attribution).
  chorais/providers/ollama_llm.py — carriage-level default mirrored to 1024.
  cognition/provider/ollama.py — legacy Mode-A client deliberately unchanged
  (constructor default 512, env OLLAMA_MAX_TOKENS); not on the delegated path.

Corpus budget posture: the F corpus runs with the budget resolved from the
HOST PROVIDER CONFIGURATION layer (provider_context.provider_config
{"max_tokens": 1024}, source "provider_context_config") — demonstrating that
completion length is derived from configuration rather than an embedded
runtime constant. The census mode additionally proves the full resolution
ladder offline, including the authorised "default" layer (1024).

Sequencing (R-E-1 remains binding): the ENTIRE corpus runs under Model A
(gemma4:12b) before any Model B (gemma4:26b) execution. No interleaving.
Authorised models ONLY: gemma4:12b (tag "a") and gemma4:26b (tag "b").

Chain per pair (identical to the accepted D-6/E corpus): Persona ->
Materialisation (accepted D-6 render, activation ON) -> Prompt Builder ->
Prompt Projection -> Provider Request -> Host Execution Path (invoke_provider)
-> Provider Runtime -> Provider Backend (REAL HTTP) -> Provider Response ->
EBA-P return path. The delegated corpus "bridge" is the script-local
OllamaCorpusBackend imported from the D-6 module.

Integrity rule: the prompt rendered by the delegated chain is byte-compared
against the accepted D-6 artefact for every pair
(materialisations-d6/prompts.<scenario>/<persona>/prompt.txt). Prompts are
NOT regenerated, NOT mutated. Accepted artefact directories (materialisations
-d6/, -e/, -M-5-4-B/) are read-only baselines and are NEVER written.

Observational rules: responses are recorded, never rejected, re-prompted or
repaired. Truncation accounting per M.5.4.B F-B-8 / DP-D6-c methodology. No
cognition behavioural changes (budget is not prompt-visible — E proved
materialisation budget-invariance; this corpus re-proves it at scale).

Lineage: corpus artefacts are stored under materialisations-f/model-<tag>/
(model-a, model-b), mirroring the D-6/E layout. The D-6 corpus module is
imported and its lineage globals (CORPUS_DIR, JSONL, EXECUTION_ID, REQUEST_ID,
TRACE_ID) are patched per model; D6_DIR is never patched.

Modes:
  census     — OFFLINE budget-resolution matrix (no network, mock backend):
               full resolution-order ladder (default / provider_context_config
               / persona_field / persona_expansion_config), source
               attribution, loud-failure on invalid budgets (fail closed, no
               provider call), delegated-contract leakage guard
               (max_tokens_source must never cross the boundary), module
               constant verification (both defaults == 1024). Cites the
               remediated code sites (F-1 ownership).
  preflight  — two delegated executions for the env model: analyst@Q1
               (non-firing) and creative@Q6 (pinned firing pair); byte-equality
               gate against accepted D-6 artefacts; bridge-observed
               max_tokens == 1024 (config-driven); offline budget-source
               assertion; PAUSE notice before corpus.
  dark       — loud-failure dark tests (governance rejection gate ON/OFF,
               provider absence, model absence) under F lineage + F budget
               configuration. Run ONCE (with Model A env).
  corpus     — full 336-pair resumable delegated execution per env model
               (JSONL checkpoint; failed pairs retried on resume with explicit
               logging — continuation, not silent retry).
  replay     — deterministic double-execution spot-check: 8 pairs per model
               (including truncated pairs when present). PROMPT replay is the
               pass criterion (prompt bytes must replay exactly and equal the
               accepted D-6 artefact). Output byte-equality is recorded but
               EXPECTED false: provider sampling non-determinism at
               temperature 0.0 is the accepted E finding (replay-m54e-*.json:
               0/8 output byte-equal, 8/8 prompt byte-equal, both models).
  analyse    — close-out analyses: truncation matrix (vs M.5.4.B, D-6 and E
               baselines), completion matrix, recovery matrix, conformance,
               structured consumption analysis (F-2), response handoff
               contract validation (F-3), natural completion analysis (F-4),
               dual-model comparison, roundtrip chain certification, failure
               disclosure.

Outputs (under materialisations-f/ unless stated):
  budget-resolution-matrix-m54f.json/.md          (census)
  preflight-m54f-<tag>.json                       (preflight, per model)
  dark-evidence-m54f.json                         (dark)
  model-<tag>/corpus-m54f.jsonl                   (per-pair ledger, per model)
  model-<tag>/outputs.<scenario>/<persona>/{prompt,response}.txt
  replay-m54f-<tag>.json                          (replay, per model)
  truncation-matrix-m54f.json/.md                 (analyse)
  completion-matrix-m54f.json/.md                 (analyse)
  recovery-matrix-m54f.json/.md                   (analyse)
  conformance-m54f.json/.md                       (analyse)
  structured-consumption-m54f.json/.md            (analyse, F-2)
  handoff-contract-validation-m54f.json/.md       (analyse, F-3)
  natural-completion-analysis-m54f.json/.md       (analyse, F-4)
  dual-model-comparison-m54f.json/.md             (analyse)
  roundtrip-chain-m54f.json/.md                   (analyse)
  failure-analysis-m54f.md                        (analyse)
Transcripts: m5s4f-natural-completion.<mode>.txt (script source + run output;
corpus appends resume blocks).
"""

import hashlib
import importlib.util
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]  # .../dev/chorais
RESULTS = Path(__file__).resolve().parent
sys.path.insert(0, str(REPO))

F_DIR = RESULTS / "materialisations-f"
D6_DIR = RESULTS / "materialisations-d6"      # accepted reference — NEVER mutated
E_DIR = RESULTS / "materialisations-e"        # accepted reference — read-only baseline
B_DIR = RESULTS / "materialisations-M-5-4-B"  # accepted reference — read-only baseline

AUTHORIZED_MODELS = {"gemma4:12b": "a", "gemma4:26b": "b"}
MODEL_A, MODEL_B = "gemma4:12b", "gemma4:26b"
MODEL_OF_TAG = {"a": MODEL_A, "b": MODEL_B}

# Tech-lead ruling 2026-10-05: "I authorise the increase of the
# DEFAULT_COMPLETION_BUDGET to be 1024 instead of 512."
CONFIG_BUDGET = 1024
F_PROVIDER_CONFIG = {"max_tokens": CONFIG_BUDGET}
REPLAY_PAIRS = 8

# Static code citations for the F-1 completion-budget remediation report.
# Line numbers verified 2026-10-06 against the working tree.
OWNERSHIP_CITATIONS_F = [
    {
        "surface": "PersonaExecutor authorised default constant",
        "file": "chorais/runtime/persona_executor.py",
        "lines": [62, 69],
        "rule": "DEFAULT_COMPLETION_BUDGET = 1024 (tech-lead authorised); "
                "single named constant replaces scattered literal-512 defaults",
        "authority": "chorais host (configuration)",
        "overridable": "persona expansion config / persona fields / provider_context.provider_config",
        "state": "REMEDIATED (F-1)",
    },
    {
        "surface": "PersonaExecutor budget resolution",
        "file": "chorais/runtime/persona_executor.py",
        "lines": [1254, 1303],
        "rule": "_resolve_completion_budget: expansion provider_config -> persona fields "
                "-> provider_context.provider_config -> default; int coercion; "
                "loud ValueError on invalid/non-positive budgets (M-S9)",
        "authority": "chorais host (configuration)",
        "overridable": "ordered configuration layers above",
        "state": "REMEDIATED (F-1)",
    },
    {
        "surface": "PersonaExecutor request normalisation + budget log",
        "file": "chorais/runtime/persona_executor.py",
        "lines": [157, 166, 1148, 1165],
        "rule": "_normalize_request embeds resolved {max_tokens, max_tokens_source} in the "
                "request payload; execute() emits persona.provider.budget "
                "max_tokens=<v> source=<s>",
        "authority": "chorais host (explainability)",
        "overridable": "n/a (observability)",
        "state": "REMEDIATED (F-1)",
    },
    {
        "surface": "PersonaExecutor retired literal fallbacks",
        "file": "chorais/runtime/persona_executor.py",
        "lines": [657, 891, 1005],
        "rule": "_build_delegation_request / _delegated_provider_execution / "
                "_to_provider_request fall back to DEFAULT_COMPLETION_BUDGET "
                "(defensive only — value is resolved upstream in _normalize_request)",
        "authority": "chorais host (configuration)",
        "overridable": "n/a (defensive fallback)",
        "state": "REMEDIATED (F-1)",
    },
    {
        "surface": "Generic provider backend (production adapter library)",
        "file": "chorais/providers/ollama_llm.py",
        "lines": [12, 16, 47],
        "rule": "DEFAULT_COMPLETION_BUDGET = 1024 mirrored as carriage-level fallback; "
                "num_predict = parameters.max_tokens",
        "authority": "adapter (same host-default pattern; not the delegated corpus path)",
        "overridable": "via request parameters",
        "state": "REMEDIATED (F-1)",
    },
    {
        "surface": "Legacy cognition provider client",
        "file": "cognition/provider/ollama.py",
        "lines": [25, 31, 41, 109],
        "rule": "constructor default max_tokens=512; env OLLAMA_MAX_TOKENS override; "
                "num_predict = self.max_tokens",
        "authority": "client configuration (env-overridable; Mode-A path only — "
                     "not the delegated corpus path)",
        "overridable": "OLLAMA_MAX_TOKENS environment variable",
        "state": "UNCHANGED (deliberate — outside the delegated path; documented)",
    },
]

# Static code citations for the F-2 structured consumption analysis.
CONSUMPTION_CITATIONS = [
    {
        "surface": "PersonaResult (Chorais-side consumption type)",
        "file": "chorais/runtime/persona_executor.py",
        "lines": [70, 79],
        "fact": "fields: output (str), memory_written, safety_violations, "
                "provider_metadata (dict), logs — the runtime consumes the "
                "provider output as opaque text; no parsed structured fields",
        "location": "lines 70-79",
    },
    {
        "surface": "PersonaExecutor response normalisation",
        "file": "chorais/runtime/persona_executor.py",
        "lines": [1182, 1195],
        "fact": "_normalize_response coerces the provider response to str "
                "(dict/list json-dumps fallback) — no schema parsing",
        "location": "lines 1182-1195",
    },
    {
        "surface": "Cognition engine response interpretation",
        "file": "cognition/engine/runtime.py",
        "lines": [232, 280],
        "fact": "_interpret_provider_response returns {output, provider} only; "
                "loud shape validation (M-S9); raw output carriage deferred "
                "(D-M5.3-4); no JSON/structured parsing of model content",
        "location": "lines 232, 280",
    },
    {
        "surface": "Declared output contract fields",
        "file": "materialisations-d6/prompts.<scenario>/<persona>/prompt.txt",
        "lines": [0, 0],
        "fact": "answer / confidence / reasoning_summary / metadata are DECLARED "
                "in the materialised IO CONTRACT output_contract section and are "
                "consumed by analysis-side tooling only — no runtime parser exists",
        "location": "IO CONTRACT: section of each accepted D-6 prompt artefact",
    },
]

# F-3: proposed response handoff contract (from M.5.4.E) + candidate additions.
CONTRACT_PROPOSED_FIELDS = [
    "completion_status",
    "done_reason",
    "truncated",
    "completion_tokens",
    "completion_budget",
    "container_type",
]
CONTRACT_CANDIDATE_FIELDS = ["prompt_eval_count", "budget_source"]

_OUTPUT: list[str] = []


def _emit(line: str = "", fh=None) -> None:
    print(line)
    if fh is not None:
        fh.write(line + "\n")
        fh.flush()
    _OUTPUT.append(line)


def _write_json(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding="utf-8")


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# Accepted-evidence modules (import-only; accepted artefacts are never mutated).
D6 = _load_module(
    "m5s4d6_provider_corpus_f", RESULTS / "m5s4d6-provider-corpus.py"
)
OF = _load_module(
    "m5s4d6_output_format_f", RESULTS / "m5s4d6-output-format-analysis.py"
)

PERSONAS = D6.PERSONAS
ALL_SCENARIOS = D6.ALL_SCENARIOS
SCENARIO_QUERY = D6.SCENARIO_QUERY
PINNED_FIRING = D6.PINNED_FIRING
BLOCK1_SCENARIOS = D6.BLOCK1_SCENARIOS
BLOCK2_SCENARIOS = D6.BLOCK2_SCENARIOS

# ---------------------------------------------------------------------------
# F-1 budget context: the corpus runs configuration-driven (layer 3).
# ---------------------------------------------------------------------------

D6_ORIG_RUNTIME_CONTEXT = D6._runtime_context


def _f_runtime_context(allowlist=None, request_id=None):
    """D-6 context + host provider configuration carrying the authorised budget.

    Injection is additive: only provider_config["max_tokens"] is set on the
    (otherwise empty) ProviderContext. The budget therefore resolves from the
    "provider_context_config" layer (R-D3-4 additive-surfaces compliance; the
    D-6 ingress lineage of provider/model fields is untouched).
    """
    ctx = D6_ORIG_RUNTIME_CONTEXT(allowlist=allowlist, request_id=request_id)
    ctx.provider_context.provider_config = dict(F_PROVIDER_CONFIG)
    return ctx


# Installed for the whole process: every delegated execution in this script
# (preflight, dark, corpus, replay) resolves its budget from configuration.
D6._runtime_context = _f_runtime_context


def _env() -> tuple[str, str, str]:
    endpoint = os.environ.get("OLLAMA_ENDPOINT", "").strip()
    model = os.environ.get("OLLAMA_MODEL", "").strip()
    if not endpoint or not model:
        raise SystemExit("FATAL: OLLAMA_ENDPOINT / OLLAMA_MODEL not set")
    if "localhost" in endpoint or "127.0.0.1" in endpoint:
        raise SystemExit("FATAL: M.5.4.F must use the remote endpoint (never localhost)")
    tag = AUTHORIZED_MODELS.get(model)
    if tag is None:
        raise SystemExit(
            f"FATAL: model {model!r} is not an authorised M.5.4.F model "
            f"(authorised: {sorted(AUTHORIZED_MODELS)}; R-E-1 remains binding)"
        )
    return endpoint, model, tag


def _model_dir(tag: str) -> Path:
    return F_DIR / f"model-{tag}"


def _patch_lineage(tag: str, execution_id: str) -> None:
    """Redirect the D-6 corpus module's lineage globals to the F model dir.

    D6_DIR (accepted D-6 materialisations) is intentionally NOT patched: it
    remains the byte-equality integrity reference for every pair. Accepted
    E/B artefacts are read-only baselines.
    """
    d = _model_dir(tag)
    d.mkdir(parents=True, exist_ok=True)
    D6.CORPUS_DIR = d
    D6.JSONL = d / "corpus-m54f.jsonl"
    D6.EXECUTION_ID = execution_id
    D6.REQUEST_ID = execution_id.replace("exec", "req", 1)
    D6.TRACE_ID = execution_id.replace("exec", "trace", 1)


def _exception_chain(exc: BaseException) -> list[str]:
    chain = []
    cause: BaseException | None = exc
    while cause is not None:
        chain.append(f"{type(cause).__name__}: {cause}")
        cause = getattr(cause, "__cause__", None)
    return chain


def _persona_ir_fields(name: str, model: str, extra_fields: dict):
    """PersonaEffectiveIR with additional typed fields (census budget layers)."""
    from chord.ir.types import (
        BooleanIR,
        ListIR,
        MapIR,
        NumberIR,
        PersonaEffectiveIR,
        StringIR,
    )

    fields = {"provider": StringIR(D6.PROVIDER), "model": StringIR(model)}
    fields.update(extra_fields)
    return PersonaEffectiveIR(
        name=name,
        version="1.0.0",
        fields=fields,
        governance_metadata={
            "delegation": MapIR(
                entries={
                    "max_depth": NumberIR(1),
                    "allowed_targets": ListIR(items=[StringIR(f"{name}@1.0.0")]),
                    "forbidden_targets": ListIR(items=[]),
                    "require_explicit": BooleanIR(False),
                }
            )
        },
    )


# ---------------------------------------------------------------------------
# Mode: census (OFFLINE — no network; F-1 resolution ladder + loud failure)
# ---------------------------------------------------------------------------


class MockBudgetBackend:
    """In-process ProviderBackend for offline budget-resolution evidence.

    Mirrors the OllamaCorpusBackend recording surface (model / prompt /
    parameters / provider_name / metadata keys) without any network I/O.
    """

    def __init__(self) -> None:
        self.calls: list[dict] = []

    @property
    def call_count(self) -> int:
        return len(self.calls)

    def capabilities(self):
        from chorais.providers.models import ProviderBackendCapabilities

        return ProviderBackendCapabilities(
            supports_streaming=False,
            metadata={"backend": "m5s4f-census-mock", "transport": "in-process"},
        )

    def invoke(self, request):
        from chorais.providers.models import ProviderResponse

        self.calls.append(
            {
                "model": request.model_name,
                "prompt": request.signal.text,
                "parameters": dict(request.parameters),
                "provider_name": request.provider_name,
                "metadata_keys": sorted(request.metadata.keys()),
            }
        )
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text="m5s4f-census-canned-output",
            raw_output={"response": "m5s4f-census-canned-output"},
            metadata={"backend": "m5s4f-census-mock", "transport": "in-process"},
        )


def _census_executor(hub, *, trigger_activation: bool = False):
    # Census uses the production activation default (OFF); budget resolution is
    # orthogonal to the activation gate and this keeps the census row a
    # production-default demonstration (RG-D6-10 posture).
    return D6._executor(hub, trigger_activation=trigger_activation)


def _run_census_scenario(sc: dict) -> dict:
    """Execute one census scenario end-to-end through the delegated chain."""
    from chord.ir.types import NumberIR, StringIR

    name = sc["name"]
    persona_ir = _persona_ir_fields("analyst", "census-model", sc.get("fields") or {})
    backend = MockBudgetBackend()
    hub = D6._DelegationHub(backend)
    executor = _census_executor(hub)
    ctx = D6_ORIG_RUNTIME_CONTEXT()
    for key, value in (sc.get("context") or {}).items():
        if key == "provider_config":
            ctx.provider_context.provider_config = dict(value)
        elif key == "expansions":
            ctx.metadata["expansions"] = value
        else:
            ctx.metadata[key] = value

    record: dict = {"name": name, "description": sc["description"]}
    # Direct internal-payload inspection: source attribution as engineered.
    try:
        payload = executor._normalize_request(persona_ir, {"query": "census"}, [], ctx)
        prov_cfg = payload.get("provider_config") or {}
        record["internal_max_tokens"] = prov_cfg.get("max_tokens")
        record["internal_max_tokens_source"] = prov_cfg.get("max_tokens_source")
    except Exception as exc:
        record["internal_error"] = _exception_chain(exc)

    if sc.get("expect") == "loud_failure":
        try:
            executor.execute(persona_ir, {"query": "census"}, ctx)
            record["outcome"] = "UNEXPECTED_SUCCESS"
            record["backend_calls"] = backend.call_count
            record["pass"] = False
        except Exception as exc:
            record["outcome"] = "LOUD_FAILURE"
            record["exception_chain"] = _exception_chain(exc)
            record["backend_calls"] = backend.call_count
            # Fail closed: no provider invocation may occur on an invalid budget.
            record["pass"] = backend.call_count == 0
        return record

    result = executor.execute(persona_ir, {"query": "census"}, ctx)
    if backend.call_count != 1:
        raise AssertionError(f"census {name}: expected exactly one backend call, got {backend.call_count}")
    params = backend.calls[0]["parameters"]
    record["outcome"] = "EXECUTED"
    record["backend_seen_parameters"] = params
    record["parameter_keys"] = sorted(params)
    record["backend_seen_max_tokens"] = params.get("max_tokens")
    record["contract_leakage"] = "max_tokens_source" in params
    record["delegated"] = result.provider_metadata.get("delegated") is True
    record["pass"] = (
        record["backend_seen_max_tokens"] == sc["expected_budget"]
        and record["internal_max_tokens"] == sc["expected_budget"]
        and record["internal_max_tokens_source"] == sc["expected_source"]
        and not record["contract_leakage"]
        and record["delegated"] is True
    )
    return record


CENSUS_SCENARIOS = [
    {
        "name": "default_authorised_1024",
        "description": "No configuration anywhere: the authorised default layer resolves "
                       "(DEFAULT_COMPLETION_BUDGET = 1024, source 'default')",
        "fields": {},
        "context": {},
        "expect": "value",
        "expected_budget": 1024,
        "expected_source": "default",
    },
    {
        "name": "provider_context_config_2048",
        "description": "Host provider configuration layer: provider_context.provider_config "
                       "{'max_tokens': 2048} overrides the default",
        "fields": {},
        "context": {"provider_config": {"max_tokens": 2048}},
        "expect": "value",
        "expected_budget": 2048,
        "expected_source": "provider_context_config",
    },
    {
        "name": "persona_field_number_overrides_context",
        "description": "Persona field max_tokens (NumberIR 4096) outranks the host provider "
                       "configuration (2048)",
        "fields": {"max_tokens": None},  # completed below (NumberIR)
        "context": {"provider_config": {"max_tokens": 2048}},
        "expect": "value",
        "expected_budget": 4096,
        "expected_source": "persona_field",
    },
    {
        "name": "persona_field_string_2048",
        "description": "Persona field max_tokens (StringIR '2048') coerces via int()",
        "fields": {"max_tokens": None},  # completed below (StringIR)
        "context": {},
        "expect": "value",
        "expected_budget": 2048,
        "expected_source": "persona_field",
    },
    {
        "name": "persona_expansion_config_top_precedence",
        "description": "Persona expansion provider_config {'max_tokens': 8192} outranks "
                       "persona fields (4096) and host configuration (2048)",
        "fields": {"max_tokens": None},  # completed below (NumberIR)
        "context": {
            "provider_config": {"max_tokens": 2048},
            "expansions": [{"provider_config": {"max_tokens": 8192}}],
        },
        "expect": "value",
        "expected_budget": 8192,
        "expected_source": "persona_expansion_config",
    },
    {
        "name": "invalid_persona_field_string",
        "description": "Present-but-invalid persona field max_tokens ('not-a-number') "
                       "fails loudly (M-S9); no provider call occurs (fail closed)",
        "fields": {"max_tokens": None},  # completed below (StringIR)
        "context": {"provider_config": {"max_tokens": 2048}},
        "expect": "loud_failure",
    },
    {
        "name": "invalid_provider_context_zero",
        "description": "Non-positive host configuration budget (0) fails loudly (M-S9); "
                       "no provider call occurs (fail closed)",
        "fields": {},
        "context": {"provider_config": {"max_tokens": 0}},
        "expect": "loud_failure",
    },
]


def _mode_census(fh) -> int:
    from chord.ir.types import NumberIR, StringIR

    _emit("CENSUS: offline completion-budget resolution matrix (F-1)", fh)
    _emit("No network I/O: MockBudgetBackend records the delegated contract.", fh)
    _emit("", fh)

    # Module-constant verification (authorised ruling).
    import chorais.providers.ollama_llm as ollama_llm
    import chorais.runtime.persona_executor as persona_executor

    constants = {
        "chorais.runtime.persona_executor.DEFAULT_COMPLETION_BUDGET": persona_executor.DEFAULT_COMPLETION_BUDGET,
        "chorais.providers.ollama_llm.DEFAULT_COMPLETION_BUDGET": ollama_llm.DEFAULT_COMPLETION_BUDGET,
    }
    for key, value in constants.items():
        ok = value == CONFIG_BUDGET
        _emit(f"  [{'PASS' if ok else 'FAIL'}] {key} == {CONFIG_BUDGET} (observed {value})", fh)
        if not ok:
            _write_json(
                F_DIR / "budget-resolution-matrix-m54f.json",
                {
                    "generated_utc": datetime.now(timezone.utc).isoformat(),
                    "constants": constants,
                    "pass": False,
                    "finding": "module constants do not match the authorised 1024 budget",
                },
            )
            return 1
    _emit("", fh)

    # Materialise the deferred IR-typed scenario fields.
    typed = {
        "persona_field_number_overrides_context": {"max_tokens": NumberIR(4096)},
        "persona_field_string_2048": {"max_tokens": StringIR("2048")},
        "persona_expansion_config_top_precedence": {"max_tokens": NumberIR(4096)},
        "invalid_persona_field_string": {"max_tokens": StringIR("not-a-number")},
    }
    scenarios = []
    for sc in CENSUS_SCENARIOS:
        copy = dict(sc)
        if sc["name"] in typed:
            copy["fields"] = dict(typed[sc["name"]])
        scenarios.append(copy)

    records = []
    ok = True
    for sc in scenarios:
        rec = _run_census_scenario(sc)
        records.append(rec)
        status = "PASS" if rec["pass"] else "FAIL"
        ok = ok and rec["pass"]
        if rec["outcome"] == "LOUD_FAILURE":
            _emit(
                f"  [{status}] {rec['name']}: LOUD_FAILURE backend_calls={rec['backend_calls']} "
                f"(expect 0; fail closed)",
                fh,
            )
            for line in rec.get("exception_chain", []):
                _emit(f"        {line}", fh)
        else:
            _emit(
                f"  [{status}] {rec['name']}: internal={rec.get('internal_max_tokens')} "
                f"source={rec.get('internal_max_tokens_source')} "
                f"backend_seen={rec.get('backend_seen_max_tokens')} "
                f"param_keys={rec.get('parameter_keys')} leakage={rec.get('contract_leakage')}",
                fh,
            )
    _emit("", fh)

    matrix = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "authorised_budget": CONFIG_BUDGET,
        "ruling": "I authorise the increase of the DEFAULT_COMPLETION_BUDGET to be 1024 instead of 512. (tech lead, 2026-10-05)",
        "constants_verified": constants,
        "resolution_order": [
            "persona_expansion_config (context.metadata expansions[].provider_config.max_tokens)",
            "persona_field (persona fields max_tokens, NumberIR or StringIR coerced via int())",
            "provider_context_config (provider_context.provider_config['max_tokens'])",
            "default (DEFAULT_COMPLETION_BUDGET = 1024, authorised)",
        ],
        "failure_posture": "FAIL CLOSED: present-but-invalid budgets raise ValueError before any "
                           "provider invocation; no best-effort interpretation (M-S9)",
        "scenarios": records,
        "ownership_citations": OWNERSHIP_CITATIONS_F,
        "pass": ok,
    }
    _write_json(F_DIR / "budget-resolution-matrix-m54f.json", matrix)

    md = [
        "# M.5.4.F Budget Resolution Matrix (F-1)",
        "",
        f"Generated: {matrix['generated_utc']}  ",
        f"Ruling: {matrix['ruling']}",
        "",
        "## Module constants",
        "",
    ]
    for key, value in constants.items():
        md.append(f"- `{key}` = {value} (authorised {CONFIG_BUDGET})")
    md += ["", "## Resolution order", ""]
    for i, layer in enumerate(matrix["resolution_order"], 1):
        md.append(f"{i}. {layer}")
    md += ["", "## Scenarios", "",
           "| scenario | outcome | budget | source | backend params | leakage | pass |",
           "|---|---|---|---|---|---|---|"]
    for rec in records:
        if rec["outcome"] == "LOUD_FAILURE":
            md.append(f"| {rec['name']} | LOUD_FAILURE (calls={rec['backend_calls']}) | — | — | — | — | {rec['pass']} |")
        else:
            md.append(
                f"| {rec['name']} | {rec['outcome']} | {rec.get('backend_seen_max_tokens')} "
                f"| {rec.get('internal_max_tokens_source')} | {rec.get('parameter_keys')} "
                f"| {rec.get('contract_leakage')} | {rec['pass']} |"
            )
    md += ["", "## F-1 ownership citations", ""]
    for c in OWNERSHIP_CITATIONS_F:
        md.append(
            f"- **{c['surface']}** ({c['state']}) — `{c['file']}` lines {c['lines']}: {c['rule']}. "
            f"Authority: {c['authority']}. Overridable: {c['overridable']}."
        )
    _write_text(F_DIR / "budget-resolution-matrix-m54f.md", "\n".join(md) + "\n")

    _emit("", fh)
    _emit(f"CENSUS: {'PASS' if ok else 'FAIL'} (budget-resolution-matrix-m54f.json)", fh)
    return 0 if ok else 1


# ---------------------------------------------------------------------------
# Mode: preflight (per model)
# ---------------------------------------------------------------------------


def _mode_preflight(fh) -> int:
    endpoint, model, tag = _env()
    _patch_lineage(tag, f"exec-m5s4f-preflight-{tag}")
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model} (tag {tag})", fh)
    _emit(f"budget:   {CONFIG_BUDGET} via provider_context.provider_config "
          f"(source provider_context_config)", fh)
    _emit(f"lineage:  {D6.EXECUTION_ID} / {D6.REQUEST_ID} / {D6.TRACE_ID}", fh)
    _emit("", fh)
    _emit(
        "PREFLIGHT: two delegated executions — analyst@Q1 (non-firing) and "
        "creative@Q6 (pinned firing pair), activation ON (matches accepted "
        "D-6 materialisations). Byte-equality gate vs accepted D-6 artefacts; "
        "config-driven budget assertion at the bridge.",
        fh,
    )
    _emit("", fh)

    records = [
        D6._execute_pair("analyst", "Q1", endpoint, model),
        D6._execute_pair("creative", "Q6", endpoint, model),
    ]

    # Offline budget-source assertion against the same patched context model.
    hub = D6._DelegationHub(MockBudgetBackend())
    executor = D6._executor(hub, trigger_activation=True)
    ctx = _f_runtime_context()
    persona_ir = D6._persona_ir("analyst", model)
    fields = executor._persona_fields(persona_ir)
    expansion = executor._expansion_provider_config(ctx)
    budget, source = executor._resolve_completion_budget(fields, expansion, ctx)

    checks = [
        ("analyst@Q1 prompt byte-equal accepted D-6", records[0]["prompt_byte_equal"]),
        ("creative@Q6 prompt byte-equal accepted D-6", records[1]["prompt_byte_equal"]),
        ("analyst@Q1 delegated crossing", records[0]["delegated"]),
        ("creative@Q6 delegated crossing", records[1]["delegated"]),
        ("analyst@Q1 envelope ids present", bool(records[0]["request_envelope_id"]) and bool(records[0]["response_envelope_id"])),
        ("creative@Q6 envelope ids present", bool(records[1]["request_envelope_id"]) and bool(records[1]["response_envelope_id"])),
        ("analyst@Q1 echo confinement (non-firing)", records[0]["echo_confinement_ok"]),
        ("creative@Q6 echo present (pinned firing)", records[1]["echo_present"] is True),
        ("both outputs recorded non-empty", not records[0]["output_empty"] and not records[1]["output_empty"]),
        ("done_reason recorded for both", all(r["raw_summary"].get("done_reason") for r in records)),
        ("bridge observed max_tokens == 1024 (both)", all((r.get("parameters") or {}).get("max_tokens") == CONFIG_BUDGET for r in records)),
        ("contract carries no max_tokens_source (both)", all("max_tokens_source" not in (r.get("parameters") or {}) for r in records)),
        ("offline budget-source == provider_context_config", source == "provider_context_config" and budget == CONFIG_BUDGET),
    ]
    _emit("== PREFLIGHT EVIDENCE CHECKS ==", fh)
    ok = True
    for name, passed in checks:
        _emit(f"  [{'PASS' if passed else 'FAIL'}] {name}", fh)
        ok = ok and passed
    _emit("", fh)
    for record in records:
        _emit(
            f"{record['persona']}@{record['scenario']}: prompt chars {record['prompt_chars']} "
            f"(sha256 {record['executed_prompt_sha256'][:16]}...), latency {record['latency_ms']}ms, "
            f"parameters {record['parameters']}, "
            f"raw_summary {record['raw_summary']}",
            fh,
        )
    _emit("", fh)
    _emit(f"offline budget resolution: budget={budget} source={source}", fh)
    _emit("", fh)
    _emit(f"PREFLIGHT: {'PASS' if ok else 'FAIL'}", fh)
    _write_json(
        F_DIR / f"preflight-m54f-{tag}.json",
        {
            "model": model,
            "tag": tag,
            "budget_configuration": {"max_tokens": CONFIG_BUDGET, "layer": "provider_context.provider_config", "source": "provider_context_config"},
            "lineage": {"execution_id": D6.EXECUTION_ID, "request_id": D6.REQUEST_ID, "trace_id": D6.TRACE_ID},
            "checks": [{"name": n, "passed": bool(p)} for n, p in checks],
            "offline_budget_resolution": {"budget": budget, "source": source},
            "records": [{k: v for k, v in r.items() if k != "executed_prompt"} for r in records],
        },
    )
    if ok:
        _emit("", fh)
        _emit("PAUSE NOTICE: preflight passed. Corpus execution is a separate, "
              "explicitly invoked mode (R-E-1: complete ALL of this model before "
              "any other-model execution).", fh)
    return 0 if ok else 1


# ---------------------------------------------------------------------------
# Mode: dark (once, under F lineage + F budget configuration)
# ---------------------------------------------------------------------------


def _mode_dark(fh) -> int:
    endpoint, model, tag = _env()
    _patch_lineage(tag, f"exec-m5s4f-dark-{tag}")
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model} (tag {tag})", fh)
    _emit(f"budget:   {CONFIG_BUDGET} via provider_context.provider_config", fh)
    _emit("", fh)
    _emit("DARK TESTS — delegated path must have ONE behaviour: loud failure.", fh)
    _emit("Governance rejection (gate ON and OFF), provider absence, model absence.", fh)
    _emit("", fh)
    results = D6._run_dark(endpoint, model)
    ok = True
    for entry in results:
        loud = entry["outcome"] == "LOUD_FAILURE"
        if entry["scenario"].startswith("governance_rejection"):
            ok = ok and loud and entry["backend_calls"] == 0
            extra = f" backend_calls={entry['backend_calls']} (expect 0)"
        else:
            ok = ok and loud
            extra = f" backend_calls={entry['backend_calls']}"
        _emit(
            f"  [{'PASS' if loud else 'FAIL'}] {entry['scenario']} "
            f"(gate={entry['trigger_activation_gate']}){extra}",
            fh,
        )
        for line in entry.get("exception_chain", []):
            _emit(f"        {line}", fh)
        if entry["outcome"] == "UNEXPECTED_SUCCESS":
            _emit(f"        !! output_head: {entry.get('output_head')}", fh)
    evidence = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "endpoint": endpoint,
        "model": model,
        "tag": tag,
        "budget_configuration": dict(F_PROVIDER_CONFIG),
        "lineage": {"execution_id": D6.EXECUTION_ID},
        "results": results,
        "pass": ok,
    }
    _write_json(F_DIR / "dark-evidence-m54f.json", evidence)
    _emit("", fh)
    _emit(f"DARK TESTS: {'PASS' if ok else 'FAIL'} (dark-evidence-m54f.json)", fh)
    return 0 if ok else 1


# ---------------------------------------------------------------------------
# Mode: corpus (resumable; per model) — delegates to the D-6 module
# ---------------------------------------------------------------------------


def _mode_corpus(fh) -> int:
    endpoint, model, tag = _env()
    _patch_lineage(tag, f"exec-m5s4f-corpus-{tag}")
    _emit(f"R-E-1 lineage: model {model} (tag {tag}); corpus artefacts under "
          f"materialisations-f/model-{tag}/", fh)
    _emit(f"budget: {CONFIG_BUDGET} resolved from provider_context.provider_config "
          f"(source provider_context_config) for every pair", fh)
    return D6._mode_corpus(fh)


# ---------------------------------------------------------------------------
# Mode: replay (deterministic double-execution spot-check; per model)
# ---------------------------------------------------------------------------


def _ledger_ok_rows(tag: str) -> list[dict]:
    D6.JSONL = _model_dir(tag) / "corpus-m54f.jsonl"
    ok, _, _ = D6._load_ledger()
    return ok


def _pick_replay_pairs(ok_rows: list[dict]) -> list[dict]:
    """Deterministic replay selection: >=1 truncated (when present), spread."""
    truncated = [r for r in ok_rows if (r.get("raw_summary") or {}).get("done_reason") == "length"]
    complete = [r for r in ok_rows if (r.get("raw_summary") or {}).get("done_reason") != "length"]
    picked: list[dict] = []
    if truncated:
        picked.append(truncated[len(truncated) // 2])
    if complete:
        picked.append(max(complete, key=lambda r: r.get("output_chars") or 0))
    step = max(1, len(ok_rows) // REPLAY_PAIRS)
    for r in ok_rows[::step]:
        if len(picked) >= REPLAY_PAIRS:
            break
        key = (r["persona"], r["scenario"])
        if all((p["persona"], p["scenario"]) != key for p in picked):
            picked.append(r)
    return picked[:REPLAY_PAIRS]


def _mode_replay(fh) -> int:
    endpoint, model, tag = _env()
    _patch_lineage(tag, f"exec-m5s4f-replay-{tag}")
    ok_rows = _ledger_ok_rows(tag)
    if not ok_rows:
        raise SystemExit(f"FATAL: no corpus ledger rows for model-{tag}; run corpus first")
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model} (tag {tag})", fh)
    _emit(f"ledger ok rows: {len(ok_rows)}", fh)
    _emit("", fh)
    _emit(f"REPLAY: {REPLAY_PAIRS} pairs executed twice; PROMPT replay is the pass "
          f"criterion. Output byte-equality is recorded but EXPECTED false "
          f"(accepted E evidence: sampling non-determinism at temperature 0.0).", fh)
    _emit("", fh)

    picked = _pick_replay_pairs(ok_rows)
    entries = []
    prompt_ok = True
    for i, r in enumerate(picked, 1):
        persona, scenario = r["persona"], r["scenario"]
        tag_label = f"[{i}/{len(picked)}] {persona}@{scenario}"
        run1 = D6._execute_pair(persona, scenario, endpoint, model)
        run2 = D6._execute_pair(persona, scenario, endpoint, model)
        entry = {
            "persona": persona,
            "scenario": scenario,
            "prompt_byte_equal_accepted_run1": run1["prompt_byte_equal"],
            "prompt_byte_equal_accepted_run2": run2["prompt_byte_equal"],
            "prompt_run1_equals_run2": run1["executed_prompt"] == run2["executed_prompt"],
            "prompt_replay_ok": (
                run1["prompt_byte_equal"]
                and run2["prompt_byte_equal"]
                and run1["executed_prompt"] == run2["executed_prompt"]
            ),
            "output_run1_sha256": D6._sha256(run1["output"]),
            "output_run2_sha256": D6._sha256(run2["output"]),
            "output_byte_equal": run1["output"] == run2["output"],
            "done_reason_run1": run1["raw_summary"].get("done_reason"),
            "done_reason_run2": run2["raw_summary"].get("done_reason"),
            "eval_count_run1": run1["raw_summary"].get("eval_count"),
            "eval_count_run2": run2["raw_summary"].get("eval_count"),
            "eval_count_equal": run1["raw_summary"].get("eval_count") == run2["raw_summary"].get("eval_count"),
            "budget_both_runs_1024": (
                (run1.get("parameters") or {}).get("max_tokens") == CONFIG_BUDGET
                and (run2.get("parameters") or {}).get("max_tokens") == CONFIG_BUDGET
            ),
            "latency_ms_run1": run1["latency_ms"],
            "latency_ms_run2": run2["latency_ms"],
        }
        entries.append(entry)
        prompt_ok = prompt_ok and entry["prompt_replay_ok"] and entry["budget_both_runs_1024"]
        _emit(
            f"{tag_label} prompt_replay={entry['prompt_replay_ok']} "
            f"output_byte_equal={entry['output_byte_equal']} "
            f"done={entry['done_reason_run1']}/{entry['done_reason_run2']} "
            f"eval={entry['eval_count_run1']}/{entry['eval_count_run2']}",
            fh,
        )
    output_equal_count = sum(1 for e in entries if e["output_byte_equal"])
    _write_json(
        F_DIR / f"replay-m54f-{tag}.json",
        {
            "generated_utc": datetime.now(timezone.utc).isoformat(),
            "model": model,
            "tag": tag,
            "pairs": entries,
            "prompt_replay_pass": prompt_ok,
            "output_byte_equal_count": output_equal_count,
            "output_non_determinism_expected": True,
            "finding": (
                "Prompt bytes replay exactly and equal the accepted D-6 artefact "
                "(deterministic materialisation). Provider output bytes are not "
                "byte-replayable at temperature 0.0 — accepted E evidence "
                "(replay-m54e-*.json: 0/8 output byte-equal, 8/8 prompt "
                "byte-equal, both models). Roundtrip replayability is certified "
                "on prompt bytes + structural integrity, per the accepted E "
                "certification basis."
            ),
        },
    )
    _emit("", fh)
    _emit(f"REPLAY: prompt_replay={'PASS' if prompt_ok else 'FAIL'} "
          f"output_byte_equal={output_equal_count}/{len(entries)} (expected ~0; "
          f"accepted E finding) (replay-m54f-{tag}.json)", fh)
    return 0 if prompt_ok else 1


# ---------------------------------------------------------------------------
# Mode: analyse (close-out matrices; both models)
# ---------------------------------------------------------------------------


def _eval_bucket(eval_count) -> str:
    if eval_count is None:
        return "unknown"
    n = int(eval_count)
    if n == CONFIG_BUDGET:
        return f"exactly-{CONFIG_BUDGET}"
    if n < CONFIG_BUDGET:
        return f"under-{CONFIG_BUDGET}"
    if n <= 2048:
        return f"{CONFIG_BUDGET + 1}-2048"
    if n <= 4096:
        return "2049-4096"
    return "over-4096"


def _recovery_class(text: str, done_reason, fields: list[str], fields_meta: dict, container: dict) -> str:
    """Recoverability classification (observational heuristics — disclosed).

    complete               strict/trailing JSON parse with all declared fields
                           present, or markdown-labelled with all fields present
    recoverable            truncated/malformed JSON restorable by the
                           deterministic balance-repair probe with >=1 field
    partially_recoverable  >=1 declared field extractable, structure unrestorable
    unrecoverable          no declared field extractable
    """
    fcls = [
        D6._classify_field(
            text, f, (fields_meta.get(f) or {}).get("declared_type", ""), labels=fields
        )
        for f in fields
    ]
    n_present = sum(1 for x in fcls if x["classification"] == "present")
    n_extractable = sum(
        1 for x in fcls if x["classification"] in ("present", "partial")
    )
    all_present = (not fields) or n_present == len(fields)
    c = container["container"]
    if c == "json" and all_present:
        return "complete"
    if c == "markdown-labelled" and all_present:
        return "complete"
    if c in ("json-truncated", "json-malformed") and container["json_repair_probe_ok"] and n_extractable >= 1:
        return "recoverable"
    if n_extractable >= 1:
        return "partially_recoverable"
    return "unrecoverable"


def _analyse_model(tag: str, fh) -> dict:
    ok_rows, unresolved, superseded = [], [], []
    D6.JSONL = _model_dir(tag) / "corpus-m54f.jsonl"
    if D6.JSONL.exists():
        ok_rows, unresolved, superseded = D6._load_ledger()
    by_pair = {(r["persona"], r["scenario"]): r for r in ok_rows}
    _emit(f"== MODEL {tag} == ok={len(ok_rows)} failed={len(unresolved)} "
          f"superseded_failure_events={len(superseded)}", fh)

    # ---- integrity --------------------------------------------------------
    integrity_bad = [r for r in ok_rows if not r["prompt_byte_equal"]]
    echo_bad = [r for r in ok_rows if not r["echo_confinement_ok"]]
    delegated_bad = [r for r in ok_rows if not r["delegated"]]
    bridge_mismatch = [r for r in ok_rows if not r["bridge_output_equals_result"]]
    empty_outputs = [r for r in ok_rows if r["output_empty"]]
    budget_bad = [r for r in ok_rows if (r.get("parameters") or {}).get("max_tokens") != CONFIG_BUDGET]
    leakage_bad = [r for r in ok_rows if "max_tokens_source" in (r.get("parameters") or {})]
    param_sets = {json.dumps(r.get("parameters"), sort_keys=True) for r in ok_rows}
    _emit(f"  prompt byte-equality: {len(ok_rows) - len(integrity_bad)}/{len(ok_rows)}", fh)
    _emit(f"  echo confinement: {len(ok_rows) - len(echo_bad)}/{len(ok_rows)}", fh)
    _emit(f"  delegated crossings: {len(ok_rows) - len(delegated_bad)}/{len(ok_rows)}", fh)
    _emit(f"  bridge output == result: {len(ok_rows) - len(bridge_mismatch)}/{len(ok_rows)}", fh)
    _emit(f"  budget == {CONFIG_BUDGET} (config-driven): {len(ok_rows) - len(budget_bad)}/{len(ok_rows)}", fh)
    _emit(f"  contract leakage (max_tokens_source): {len(leakage_bad)}", fh)
    _emit(f"  empty outputs: {len(empty_outputs)}", fh)
    _emit(f"  distinct parameter sets: {sorted(param_sets)}", fh)

    # ---- truncation + completion ------------------------------------------
    truncated = [r for r in ok_rows if (r.get("raw_summary") or {}).get("done_reason") == "length"]
    complete = [r for r in ok_rows if (r.get("raw_summary") or {}).get("done_reason") != "length"]
    rate = round(len(truncated) / len(ok_rows), 4) if ok_rows else 0.0
    _emit(f"  truncation: {len(truncated)}/{len(ok_rows)} rate={rate}", fh)

    done_dist: dict[str, int] = {}
    for r in ok_rows:
        d = (r.get("raw_summary") or {}).get("done_reason") or "none"
        done_dist[d] = done_dist.get(d, 0) + 1
    evals = [r["raw_summary"].get("eval_count") for r in ok_rows if r["raw_summary"].get("eval_count") is not None]
    evals_trunc = [r["raw_summary"].get("eval_count") for r in truncated if r["raw_summary"].get("eval_count") is not None]
    evals_comp = [r["raw_summary"].get("eval_count") for r in complete if r["raw_summary"].get("eval_count") is not None]
    p_evals = [r["raw_summary"].get("prompt_eval_count") for r in ok_rows if r["raw_summary"].get("prompt_eval_count") is not None]
    chars = [r.get("output_chars") for r in ok_rows if r.get("output_chars") is not None]
    lats = [r.get("latency_ms") for r in ok_rows if r.get("latency_ms") is not None]
    buckets: dict[str, int] = {}
    for e in evals:
        b = _eval_bucket(e)
        buckets[b] = buckets.get(b, 0) + 1
    exact_budget = sum(1 for e in evals_trunc if e == CONFIG_BUDGET)

    per_scenario = []
    for s in ALL_SCENARIOS:
        rows = [r for r in ok_rows if r["scenario"] == s]
        t = sum(1 for r in rows if (r.get("raw_summary") or {}).get("done_reason") == "length")
        per_scenario.append({"scenario": s, "total": len(rows), "truncated": t,
                             "rate": round(t / len(rows), 4) if rows else None})
    per_persona = []
    for p in PERSONAS:
        rows = [r for r in ok_rows if r["persona"] == p]
        t = sum(1 for r in rows if (r.get("raw_summary") or {}).get("done_reason") == "length")
        per_persona.append({"persona": p, "total": len(rows), "truncated": t,
                            "rate": round(t / len(rows), 4) if rows else None})
    block1 = [r for r in ok_rows if r.get("block") == 1]
    block2 = [r for r in ok_rows if r.get("block") == 2]
    t_b1 = sum(1 for r in block1 if (r.get("raw_summary") or {}).get("done_reason") == "length")
    t_b2 = sum(1 for r in block2 if (r.get("raw_summary") or {}).get("done_reason") == "length")

    # ---- containers + recovery + handoff contract (F-3 per-row) -------------
    recovery_rows = []
    handoff_rows = []
    container_dist: dict[str, int] = {}
    recovery_dist: dict[str, int] = {}
    cross_tab: dict[str, dict[str, int]] = {}
    for r in ok_rows:
        done = (r.get("raw_summary") or {}).get("done_reason")
        cls = OF.classify(r["output"], done)
        io = D6._d6_io_contract(r["persona"], r["scenario"])
        fields_meta = io.get("fields") or {}
        fields = list(fields_meta)
        rclass = _recovery_class(r["output"], done, fields, fields_meta, cls)
        container_dist[cls["container"]] = container_dist.get(cls["container"], 0) + 1
        recovery_dist[rclass] = recovery_dist.get(rclass, 0) + 1
        cross_tab.setdefault(cls["container"], {})
        cross_tab[cls["container"]][rclass] = cross_tab[cls["container"]].get(rclass, 0) + 1
        recovery_rows.append({
            "persona": r["persona"], "scenario": r["scenario"], "block": r.get("block"),
            "done_reason": done, "container": cls["container"],
            "json_strict": cls["json_strict_parse_ok"],
            "json_repair_probe_ok": cls["json_repair_probe_ok"],
            "declared_fields": len(fields),
            "recovery_class": rclass,
            "output_chars": r.get("output_chars"),
        })
        params = r.get("parameters") or {}
        handoff = {
            "persona": r["persona"], "scenario": r["scenario"],
            "completion_status": ("truncated" if done == "length" else "complete") if done else None,
            "done_reason": done,
            "truncated": (done == "length") if done else None,
            "completion_tokens": (r.get("raw_summary") or {}).get("eval_count"),
            "completion_budget": params.get("max_tokens"),
            "container_type": cls["container"],
            "candidate_prompt_eval_count": (r.get("raw_summary") or {}).get("prompt_eval_count"),
        }
        handoff["proposed_fields_satisfied"] = all(
            handoff[f] is not None for f in CONTRACT_PROPOSED_FIELDS
        )
        handoff_rows.append(handoff)
    strict_json = sum(1 for r in recovery_rows if r["container"] == "json")
    trunc_json = [r for r in recovery_rows if r["container"] == "json-truncated"]
    trunc_json_repairable = sum(1 for r in trunc_json if r["json_repair_probe_ok"])
    handoff_satisfied = sum(1 for h in handoff_rows if h["proposed_fields_satisfied"])

    # ---- conformance (M.5.4.B methodology; mirrors D-6/E analyse) -----------
    conf_rows = []
    for r in ok_rows:
        io = D6._d6_io_contract(r["persona"], r["scenario"])
        fields_meta = io.get("fields") or {}
        fields = list(fields_meta)
        for field in fields:
            declared_type = (fields_meta.get(field) or {}).get("declared_type", "")
            classification = D6._classify_field(r["output"], field, declared_type, labels=fields)
            conf_rows.append({
                "persona": r["persona"], "scenario": r["scenario"], "block": r.get("block"),
                "field": field, "declared_type": declared_type, **classification,
            })
    conf_counts = {"present": 0, "partial": 0, "absent": 0}
    for row in conf_rows:
        conf_counts[row["classification"]] += 1
    absent_trunc = sum(
        1 for row in conf_rows
        if row["classification"] == "absent"
        and (by_pair[(row["persona"], row["scenario"])].get("raw_summary") or {}).get("done_reason") == "length"
    )
    absent_comp = sum(
        1 for row in conf_rows
        if row["classification"] == "absent"
        and (by_pair[(row["persona"], row["scenario"])].get("raw_summary") or {}).get("done_reason") != "length"
    )
    firing_pairs = {(p, s) for s, ps in PINNED_FIRING.items() for p in ps}
    firing_rows = [row for row in conf_rows if (row["persona"], row["scenario"]) in firing_pairs]
    nonfiring_rows = [row for row in conf_rows if (row["persona"], row["scenario"]) not in firing_pairs]
    firing_counts = {"present": 0, "partial": 0, "absent": 0}
    nonfiring_counts = {"present": 0, "partial": 0, "absent": 0}
    for row in firing_rows:
        firing_counts[row["classification"]] += 1
    for row in nonfiring_rows:
        nonfiring_counts[row["classification"]] += 1

    result = {
        "tag": tag,
        "ok": len(ok_rows),
        "unresolved_failures": len(unresolved),
        "superseded_failures": len(superseded),
        "integrity": {
            "prompt_byte_equal": len(ok_rows) - len(integrity_bad),
            "echo_confinement": len(ok_rows) - len(echo_bad),
            "delegated": len(ok_rows) - len(delegated_bad),
            "bridge_output_equals_result": len(ok_rows) - len(bridge_mismatch),
            "budget_config_driven": len(ok_rows) - len(budget_bad),
            "contract_leakage": len(leakage_bad),
            "empty_outputs": len(empty_outputs),
            "parameter_sets": sorted(param_sets),
        },
        "truncation": {
            "truncated": len(truncated),
            "complete": len(complete),
            "rate": rate,
            "block1": {"total": len(block1), "truncated": t_b1,
                       "rate": round(t_b1 / len(block1), 4) if block1 else None},
            "block2": {"total": len(block2), "truncated": t_b2,
                       "rate": round(t_b2 / len(block2), 4) if block2 else None},
            "per_scenario": per_scenario,
            "per_persona": per_persona,
            "truncated_eval_exactly_budget": exact_budget,
            "eval_buckets": buckets,
        },
        "completion": {
            "done_reason_distribution": done_dist,
            "eval_count_all": D6._stats(evals),
            "eval_count_truncated": D6._stats(evals_trunc),
            "eval_count_complete": D6._stats(evals_comp),
            "prompt_eval_count": D6._stats(p_evals),
            "output_chars": D6._stats(chars),
            "latency_ms": D6._stats(lats),
        },
        "recovery": {
            "container_distribution": container_dist,
            "recovery_distribution": recovery_dist,
            "container_x_recovery": cross_tab,
            "strict_json_count": strict_json,
            "strict_json_rate": round(strict_json / len(ok_rows), 4) if ok_rows else None,
            "truncated_json": len(trunc_json),
            "truncated_json_repairable": trunc_json_repairable,
            "rows": recovery_rows,
        },
        "handoff": {
            "rows": len(handoff_rows),
            "proposed_fields_satisfied": handoff_satisfied,
            "coverage_rate": round(handoff_satisfied / len(handoff_rows), 4) if handoff_rows else None,
        },
        "conformance": {
            "counts": conf_counts,
            "observations": len(conf_rows),
            "absent_in_truncated": absent_trunc,
            "absent_in_complete": absent_comp,
            "firing_pair_totals": firing_counts,
            "firing_observations": len(firing_rows),
            "non_firing_pair_totals": nonfiring_counts,
            "non_firing_observations": len(nonfiring_rows),
        },
        "failure_rows": unresolved,
        "superseded_failure_rows": superseded,
        "handoff_rows": handoff_rows,
    }
    return result


def _b_baseline() -> dict:
    """Accepted M.5.4.B baseline (Block 1 only, 160 pairs, 512 budget)."""
    base = {"truncated": 60, "total": 160, "rate": 0.375, "note": "Block 1 (Q1-Q10 x 16 personas) only"}
    try:
        stats = json.loads((B_DIR / "statistics-m54b.json").read_text(encoding="utf-8"))
        base["conformance"] = stats.get("conformance_totals")
        base["truncated"] = stats.get("truncated_responses", base["truncated"])
        base["total"] = stats.get("pairs_ok", base["total"])
        base["rate"] = round(base["truncated"] / base["total"], 4) if base["total"] else None
    except Exception:
        pass
    return base


def _d6_baseline() -> dict:
    """Accepted D-6 headline numbers (512 budget)."""
    base = {"truncation_rate": 0.3631, "truncated": 122, "total": 336}
    try:
        conf = json.loads((D6_DIR / "conformance-m54d6.json").read_text(encoding="utf-8"))
        base["conformance"] = conf.get("totals")
    except Exception:
        base["conformance"] = None
    try:
        of = json.loads((D6_DIR / "output-format-m54d6.json").read_text(encoding="utf-8"))
        base["container_d6"] = of.get("container_d6")
    except Exception:
        base["container_d6"] = None
    return base


def _e_baseline() -> dict:
    """Accepted M.5.4.E matrices (512 budget) — read-only."""
    base: dict = {}
    try:
        tm = json.loads((E_DIR / "truncation-matrix-m54e.json").read_text(encoding="utf-8"))
        base["truncation"] = {
            t: {"truncated": d["truncated"], "total": d["truncated"] + d["complete"], "rate": d["rate"]}
            for t, d in (tm.get("models") or {}).items()
        }
    except Exception:
        base["truncation"] = None
    try:
        rm = json.loads((E_DIR / "recovery-matrix-m54e.json").read_text(encoding="utf-8"))
        base["recovery"] = {
            t: {"strict_json_rate": d.get("strict_json_rate"),
                "recovery_distribution": d.get("recovery_distribution")}
            for t, d in (rm.get("models") or {}).items()
        }
    except Exception:
        base["recovery"] = None
    try:
        cm = json.loads((E_DIR / "completion-matrix-m54e.json").read_text(encoding="utf-8"))
        base["completion"] = {
            t: {"eval_count_all": d.get("eval_count_all"),
                "done_reason_distribution": d.get("done_reason_distribution")}
            for t, d in (cm.get("models") or {}).items()
        }
    except Exception:
        base["completion"] = None
    try:
        cf = json.loads((E_DIR / "conformance-m54e.json").read_text(encoding="utf-8"))
        base["conformance"] = {t: d.get("counts") for t, d in (cf.get("models") or {}).items()}
    except Exception:
        base["conformance"] = None
    return base


def _md_table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        out.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(out)


def _handoff_contract_validation(results: dict, fh) -> dict:
    """F-3: validate the proposed response handoff contract against F evidence.

    For each corpus row, attempt to populate every proposed field purely from
    the metadata ALREADY returned by the delegated crossing (raw_summary +
    execution parameters + observational container classification). Coverage
    is the implementability evidence; gaps drive the field recommendations.
    """
    validation = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "proposed_fields": CONTRACT_PROPOSED_FIELDS,
        "field_sources": {
            "completion_status": "derived: 'truncated' iff done_reason == 'length' else 'complete'",
            "done_reason": "provider raw_summary.done_reason (bridge metadata — already recorded per row)",
            "truncated": "derived: done_reason == 'length'",
            "completion_tokens": "provider raw_summary.eval_count (bridge metadata — already recorded per row)",
            "completion_budget": "request execution parameters max_tokens (resolved budget — already recorded per row)",
            "container_type": "observational classification of the output text (analysis-side; structural)",
        },
        "candidate_fields": CONTRACT_CANDIDATE_FIELDS,
        "candidate_field_sources": {
            "prompt_eval_count": "provider raw_summary.prompt_eval_count (already recorded per row; zero-cost addition)",
            "budget_source": "NOT carried per-row across the delegated boundary today — the resolved source "
                             "(max_tokens_source) lives in the executor-internal request payload only. "
                             "Deterministically derivable from configuration (census evidence); a per-row "
                             "provenance field would require threading execution_parameters.",
        },
        "models": {},
    }
    for tag, r in results.items():
        rows = r["handoff_rows"]
        satisfied = sum(1 for h in rows if h["proposed_fields_satisfied"])
        budget_ok = sum(1 for h in rows if h["completion_budget"] == CONFIG_BUDGET)
        prompt_eval_present = sum(1 for h in rows if h.get("candidate_prompt_eval_count") is not None)
        validation["models"][tag] = {
            "rows": len(rows),
            "proposed_fields_satisfied": satisfied,
            "coverage_rate": round(satisfied / len(rows), 4) if rows else None,
            "completion_budget_all_1024": budget_ok == len(rows),
            "prompt_eval_count_obtainable": prompt_eval_present == len(rows),
        }
        _emit(
            f"handoff model-{tag}: {satisfied}/{len(rows)} rows fully satisfy the proposed "
            f"contract (coverage {validation['models'][tag]['coverage_rate']}); "
            f"budget==1024 for all rows: {budget_ok == len(rows)}; "
            f"prompt_eval_count obtainable: {prompt_eval_present == len(rows)}",
            fh,
        )
    validation["verdict"] = (
        "IMPLEMENTABLE: every proposed field is obtainable from metadata the delegated "
        "crossing already returns (no provider or bridge change required). The runtime "
        "today does not assemble this contract as a first-class response object — "
        "adoption is a Chorais-side packaging decision (F-3 validation, not redesign)."
    )
    validation["recommendation"] = (
        "Adopt the six proposed fields as the minimum handoff contract; add "
        "prompt_eval_count (zero-cost, already present in bridge metadata). "
        "Defer budget_source threading: the source is deterministic from "
        "configuration (budget-resolution-matrix-m54f.json) and per-row carriage "
        "would expand the delegated contract."
    )
    return validation


def _structured_consumption(results: dict) -> dict:
    """F-2: structured consumption analysis."""
    out = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "consumption_path_citations": CONSUMPTION_CITATIONS,
        "runtime_structured_parser_exists": False,
        "runtime_consumes": "provider output as opaque text (PersonaResult.output); "
                            "provider_metadata carries provider/model/latency/delegation carriage",
        "declared_structured_fields": "answer / confidence / reasoning_summary / metadata are declared "
                                      "in the materialised IO CONTRACT (output_contract) and consumed by "
                                      "analysis-side tooling only",
        "parse_taxonomy": {
            "json": "strict JSON object parse of the full output",
            "json-trailing": "JSON object followed by trailing prose (parse after last '}' )",
            "json-truncated": "JSON object cut off before closing (truncation)",
            "json-malformed": "JSON-like but not parseable",
            "markdown-labelled": "markdown field labels (declared-field variants)",
            "prose": "free prose",
        },
        "models": {},
    }
    for tag, r in results.items():
        out["models"][tag] = {
            "rows": r["ok"],
            "container_distribution": r["recovery"]["container_distribution"],
            "strict_json_count": r["recovery"]["strict_json_count"],
            "strict_json_rate": r["recovery"]["strict_json_rate"],
            "truncated_json": r["recovery"]["truncated_json"],
            "truncated_json_repairable": r["recovery"]["truncated_json_repairable"],
            "recovery_distribution": r["recovery"]["recovery_distribution"],
            "conformance": {
                "counts": r["conformance"]["counts"],
                "observations": r["conformance"]["observations"],
                "absent_in_truncated": r["conformance"]["absent_in_truncated"],
                "absent_in_complete": r["conformance"]["absent_in_complete"],
                "firing_pair_totals": r["conformance"]["firing_pair_totals"],
                "non_firing_pair_totals": r["conformance"]["non_firing_pair_totals"],
            },
            "declared_field_observations": r["conformance"]["observations"],
        }
    return out


def _mode_analyse(fh) -> int:
    _emit("ANALYSE: M.5.4.F close-out matrices (both models)", fh)
    _emit("", fh)
    have = {t: (_model_dir(t) / "corpus-m54f.jsonl").exists() for t in ("a", "b")}
    _emit(f"ledgers present: {have}", fh)
    if not any(have.values()):
        raise SystemExit("FATAL: no model ledgers present; run corpus first")
    results = {t: _analyse_model(t, fh) for t in ("a", "b") if have[t]}
    baseline_d6 = _d6_baseline()
    baseline_e = _e_baseline()
    baseline_b = _b_baseline()
    _emit("", fh)

    # ---- truncation matrix (vs B / D-6 / E) ----------------------------------
    trunc = {t: r["truncation"] for t, r in results.items()}
    _write_json(F_DIR / "truncation-matrix-m54f.json",
                {"generated_utc": datetime.now(timezone.utc).isoformat(),
                 "budget": CONFIG_BUDGET,
                 "baselines": {"m54b": baseline_b, "m54d6": baseline_d6, "m54e": baseline_e.get("truncation")},
                 "models": trunc})
    md = ["# M.5.4.F Truncation Matrix", "",
          f"Budget: {CONFIG_BUDGET} (config-driven, source provider_context_config).", "",
          f"M.5.4.B baseline: {baseline_b['truncated']}/{baseline_b['total']} rate {baseline_b['rate']} "
          f"(512 budget, Block 1 only)  ",
          f"D-6 baseline: {baseline_d6['truncated']}/{baseline_d6['total']} rate {baseline_d6['truncation_rate']} "
          f"(512 budget; all truncated eval_count exactly 512)  ",
          f"E baseline: model-a {baseline_e['truncation']['a']['truncated']}/{baseline_e['truncation']['a']['total']} "
          f"rate {baseline_e['truncation']['a']['rate']}; model-b "
          f"{baseline_e['truncation']['b']['truncated']}/{baseline_e['truncation']['b']['total']} "
          f"rate {baseline_e['truncation']['b']['rate']} (512 budget)", "",
          "| model | truncated | total | rate | block1 rate | block2 rate | truncated@exactly-1024 |",
          "|---|---|---|---|---|---|---|"]
    for t, d in trunc.items():
        md.append(f"| model-{t} | {d['truncated']} | {d['truncated'] + d['complete']} | "
                  f"{d['rate']} | {d['block1']['rate']} | {d['block2']['rate']} | "
                  f"{d['truncated_eval_exactly_budget']} |")
    md += ["", "## Per-scenario truncation", ""]
    for t, d in trunc.items():
        md += [f"### model-{t}", "",
               _md_table(["scenario", "truncated", "total", "rate"],
                         [[s["scenario"], s["truncated"], s["total"], s["rate"]]
                          for s in d["per_scenario"]]), ""]
    md += ["## Per-persona truncation", ""]
    for t, d in trunc.items():
        md += [f"### model-{t}", "",
               _md_table(["persona", "truncated", "total", "rate"],
                         [[p["persona"], p["truncated"], p["total"], p["rate"]]
                          for p in d["per_persona"]]), ""]
    md += ["## eval_count buckets", ""]
    for t, d in trunc.items():
        md.append(f"- model-{t}: {json.dumps(d['eval_buckets'], sort_keys=True)}")
    _write_text(F_DIR / "truncation-matrix-m54f.md", "\n".join(md) + "\n")
    for t, d in trunc.items():
        _emit(f"truncation model-{t}: {d['truncated']}/{d['truncated'] + d['complete']} "
              f"rate={d['rate']} exactly1024={d['truncated_eval_exactly_budget']}", fh)
    _emit("", fh)

    # ---- completion matrix ---------------------------------------------------
    comp = {t: r["completion"] for t, r in results.items()}
    _write_json(F_DIR / "completion-matrix-m54f.json",
                {"generated_utc": datetime.now(timezone.utc).isoformat(), "budget": CONFIG_BUDGET, "models": comp})
    md = ["# M.5.4.F Completion Matrix", ""]
    for t, d in comp.items():
        md += [f"## model-{t}", "",
               f"- done_reason distribution: {json.dumps(d['done_reason_distribution'], sort_keys=True)}",
               f"- eval_count (all): {d['eval_count_all']}",
               f"- eval_count (truncated): {d['eval_count_truncated']}",
               f"- eval_count (complete): {d['eval_count_complete']}",
               f"- prompt_eval_count: {d['prompt_eval_count']}",
               f"- output_chars: {d['output_chars']}",
               f"- latency_ms: {d['latency_ms']}", ""]
    _write_text(F_DIR / "completion-matrix-m54f.md", "\n".join(md) + "\n")
    for t, d in comp.items():
        _emit(f"completion model-{t}: done={d['done_reason_distribution']} "
              f"eval_all={d['eval_count_all']} latency={d['latency_ms']}", fh)
    _emit("", fh)

    # ---- recovery matrix -------------------------------------------------------
    rec = {t: {k: v for k, v in r["recovery"].items() if k != "rows"} for t, r in results.items()}
    _write_json(F_DIR / "recovery-matrix-m54f.json",
                {"generated_utc": datetime.now(timezone.utc).isoformat(),
                 "definitions": {
                     "complete": "JSON parse (strict or trailing) with all declared fields present, or markdown-labelled with all declared fields present",
                     "recoverable": "truncated/malformed JSON restorable by the deterministic balance-repair probe with >=1 field extractable",
                     "partially_recoverable": ">=1 declared field extractable, structure unrestorable",
                     "unrecoverable": "no declared field extractable",
                 },
                 "models": rec,
                 "rows": {t: results[t]["recovery"]["rows"] for t in results}})
    md = ["# M.5.4.F Recovery Matrix", "",
          "Heuristic classification (observational only — no runtime parser/validator).", "",
          "| model | complete | recoverable | partially_recoverable | unrecoverable | strict JSON | strict rate | trunc-JSON repairable |",
          "|---|---|---|---|---|---|---|---|"]
    for t, d in rec.items():
        rd = d["recovery_distribution"]
        md.append(f"| model-{t} | {rd.get('complete', 0)} | {rd.get('recoverable', 0)} | "
                  f"{rd.get('partially_recoverable', 0)} | {rd.get('unrecoverable', 0)} | "
                  f"{d['strict_json_count']} | {d['strict_json_rate']} | "
                  f"{d['truncated_json_repairable']}/{d['truncated_json']} |")
    md += ["", "## Container distribution", ""]
    for t, d in rec.items():
        md.append(f"- model-{t}: {json.dumps(d['container_distribution'], sort_keys=True)}")
    md += ["", "## Container x recovery (cross-tab)", ""]
    for t, d in rec.items():
        md += [f"### model-{t}", "", "```json",
               json.dumps(d["container_x_recovery"], indent=2, sort_keys=True), "```", ""]
    _write_text(F_DIR / "recovery-matrix-m54f.md", "\n".join(md) + "\n")
    for t, d in rec.items():
        _emit(f"recovery model-{t}: {json.dumps(d['recovery_distribution'], sort_keys=True)} "
              f"strict_json={d['strict_json_count']} ({d['strict_json_rate']})", fh)
    _emit("", fh)

    # ---- conformance ------------------------------------------------------------
    conf = {t: {k: v for k, v in r["conformance"].items()} for t, r in results.items()}
    _write_json(F_DIR / "conformance-m54f.json",
                {"generated_utc": datetime.now(timezone.utc).isoformat(),
                 "d6_baseline": baseline_d6.get("conformance"),
                 "e_baseline": baseline_e.get("conformance"),
                 "models": conf})
    md = ["# M.5.4.F Conformance (observational, M.5.4.B methodology)", "",
          f"D-6 accepted baseline totals: {json.dumps(baseline_d6.get('conformance'))}", "",
          "| model | present | partial | absent | observations | absent in truncated | absent in complete |",
          "|---|---|---|---|---|---|---|"]
    for t, d in conf.items():
        c = d["counts"]
        md.append(f"| model-{t} | {c['present']} | {c['partial']} | {c['absent']} | "
                  f"{d['observations']} | {d['absent_in_truncated']} | {d['absent_in_complete']} |")
    _write_text(F_DIR / "conformance-m54f.md", "\n".join(md) + "\n")
    for t, d in conf.items():
        _emit(f"conformance model-{t}: {json.dumps(d['counts'], sort_keys=True)} "
              f"of {d['observations']} (absent: truncated={d['absent_in_truncated']} "
              f"complete={d['absent_in_complete']})", fh)
    _emit("", fh)

    # ---- structured consumption (F-2) --------------------------------------------
    consumption = _structured_consumption(results)
    _write_json(F_DIR / "structured-consumption-m54f.json", consumption)
    md = ["# M.5.4.F Structured Consumption Analysis (F-2)", "",
          f"Generated: {consumption['generated_utc']}", "",
          f"- runtime structured parser exists: **{consumption['runtime_structured_parser_exists']}**",
          f"- runtime consumption: {consumption['runtime_consumes']}",
          f"- declared structured fields: {consumption['declared_structured_fields']}",
          "",
          "## Consumption path citations", ""]
    for c in CONSUMPTION_CITATIONS:
        md.append(f"- **{c['surface']}** — `{c['file']}` ({c['location']}): {c['fact']}")
    md += ["", "## Per-model empirical parse profile", "",
           "| model | rows | strict JSON | strict rate | trunc-JSON repairable | complete | recoverable | partial | unrecoverable |",
           "|---|---|---|---|---|---|---|---|---|"]
    for t, d in consumption["models"].items():
        rd = d["recovery_distribution"]
        md.append(f"| model-{t} | {d['rows']} | {d['strict_json_count']} | {d['strict_json_rate']} | "
                  f"{d['truncated_json_repairable']}/{d['truncated_json']} | {rd.get('complete', 0)} | "
                  f"{rd.get('recoverable', 0)} | {rd.get('partially_recoverable', 0)} | "
                  f"{rd.get('unrecoverable', 0)} |")
    md += ["", "## Container distribution", ""]
    for t, d in consumption["models"].items():
        md.append(f"- model-{t}: {json.dumps(d['container_distribution'], sort_keys=True)}")
    md += ["", "## Conformance of declared fields (observations)", ""]
    for t, d in consumption["models"].items():
        c = d["conformance"]["counts"]
        md.append(f"- model-{t}: present={c['present']} partial={c['partial']} absent={c['absent']} "
                  f"of {d['declared_field_observations']} observations")
    _write_text(F_DIR / "structured-consumption-m54f.md", "\n".join(md) + "\n")
    _emit("structured consumption (F-2): artefacts written", fh)
    _emit("", fh)

    # ---- handoff contract validation (F-3) ------------------------------------------
    handoff = _handoff_contract_validation(results, fh)
    handoff_rows = {t: results[t]["handoff_rows"] for t in results}
    _write_json(F_DIR / "handoff-contract-validation-m54f.json",
                {**{k: v for k, v in handoff.items() if k != "models"}, "models": handoff["models"],
                 "rows": handoff_rows})
    md = ["# M.5.4.F Response Handoff Contract Validation (F-3)", "",
          f"Generated: {handoff['generated_utc']}", "",
          "## Proposed fields and sources", ""]
    for f, src in handoff["field_sources"].items():
        md.append(f"- `{f}` — {src}")
    md += ["", "## Candidate additional fields", ""]
    for f, src in handoff["candidate_field_sources"].items():
        md.append(f"- `{f}` — {src}")
    md += ["", "## Coverage", "",
           _md_table(["model", "rows", "proposed fields satisfied", "coverage", "budget==1024 all rows", "prompt_eval_count obtainable"],
                     [[f"model-{t}", d["rows"], d["proposed_fields_satisfied"], d["coverage_rate"],
                       d["completion_budget_all_1024"], d["prompt_eval_count_obtainable"]]
                      for t, d in handoff["models"].items()]),
           "", f"**Verdict**: {handoff['verdict']}", "",
           f"**Recommendation**: {handoff['recommendation']}"]
    _write_text(F_DIR / "handoff-contract-validation-m54f.md", "\n".join(md) + "\n")
    _emit("handoff contract validation (F-3): artefacts written", fh)
    _emit("", fh)

    # ---- natural completion analysis (F-4) ---------------------------------------------
    natural = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "budget": CONFIG_BUDGET,
        "budget_source_evidence": {
            "layer": "provider_context.provider_config",
            "source": "provider_context_config",
            "all_rows_budget_1024": {t: results[t]["integrity"]["budget_config_driven"] == results[t]["ok"] for t in results},
            "census_matrix": "budget-resolution-matrix-m54f.json",
            "default_layer_verified": "census scenario default_authorised_1024 (offline, source 'default')",
        },
        "prompt_budget_invariance": {
            t: {"rows": results[t]["ok"], "prompt_byte_equal": results[t]["integrity"]["prompt_byte_equal"]}
            for t in results
        },
        "truncation_comparison": {
            "m54b_block1_512": baseline_b,
            "m54d6_512": {k: baseline_d6[k] for k in ("truncated", "total", "truncation_rate")},
            "m54e_512": baseline_e.get("truncation"),
            "m54f_1024": {t: {"truncated": results[t]["truncation"]["truncated"],
                              "total": results[t]["truncation"]["truncated"] + results[t]["truncation"]["complete"],
                              "rate": results[t]["truncation"]["rate"]} for t in results},
        },
        "eval_count_comparison": {
            "m54e_512": baseline_e.get("completion"),
            "m54f_1024": {t: {"eval_count_all": results[t]["completion"]["eval_count_all"],
                              "eval_count_truncated": results[t]["completion"]["eval_count_truncated"],
                              "eval_count_complete": results[t]["completion"]["eval_count_complete"]} for t in results},
        },
        "strict_json_comparison": {
            "m54e_512": {t: baseline_e.get("recovery", {}).get(t, {}).get("strict_json_rate") for t in ("a", "b")},
            "m54f_1024": {t: results[t]["recovery"]["strict_json_rate"] for t in results},
        },
        "conformance_comparison": {
            "m54e_512": baseline_e.get("conformance"),
            "m54f_1024": {t: results[t]["conformance"]["counts"] for t in results},
        },
    }
    _write_json(F_DIR / "natural-completion-analysis-m54f.json", natural)
    md = ["# M.5.4.F Natural Completion Analysis (F-4)", "",
          f"Generated: {natural['generated_utc']}", "",
          f"Objective: determine whether the prior truncation-dominated findings were artefacts of the "
          f"512-token budget, now that completion length is configuration-driven ({CONFIG_BUDGET}).", "",
          "## Truncation across baselines", "",
          "| corpus | budget | model | truncated | total | rate |",
          "|---|---|---|---|---|---|"]
    md.append(f"| M.5.4.B | 512 | (single) | {baseline_b['truncated']} | {baseline_b['total']} | {baseline_b['rate']} |")
    md.append(f"| M.5.4.D-6 | 512 | (both, aggregate) | {baseline_d6['truncated']} | {baseline_d6['total']} | {baseline_d6['truncation_rate']} |")
    for t in ("a", "b"):
        e = baseline_e.get("truncation", {}).get(t)
        if e:
            md.append(f"| M.5.4.E | 512 | model-{t} | {e['truncated']} | {e['total']} | {e['rate']} |")
    for t, d in natural["truncation_comparison"]["m54f_1024"].items():
        md.append(f"| M.5.4.F | {CONFIG_BUDGET} | model-{t} | {d['truncated']} | {d['total']} | {d['rate']} |")
    md += ["", "## eval_count shift (E -> F)", ""]
    for t in results:
        e = baseline_e.get("completion", {}).get(t, {})
        md.append(f"- model-{t}: E(all) {json.dumps(e.get('eval_count_all'))} -> F(all) {json.dumps(results[t]['completion']['eval_count_all'])}")
        md.append(f"  E(truncated) {json.dumps(e.get('eval_count_truncated'))} "
                  f"-> F(truncated) {json.dumps(results[t]['completion']['eval_count_truncated'])}")
        md.append(f"  F(complete) {json.dumps(results[t]['completion']['eval_count_complete'])}")
    md += ["", "## Strict JSON rate (E -> F)", ""]
    for t in results:
        md.append(f"- model-{t}: {baseline_e.get('recovery', {}).get(t, {}).get('strict_json_rate')} -> "
                  f"{results[t]['recovery']['strict_json_rate']}")
    md += ["", "## Conformance (E -> F)", ""]
    for t in results:
        md.append(f"- model-{t}: {json.dumps(baseline_e.get('conformance', {}).get(t))} -> "
                  f"{json.dumps(results[t]['conformance']['counts'])}")
    md += ["", "## Prompt budget-invariance", ""]
    for t in results:
        d = natural["prompt_budget_invariance"][t]
        md.append(f"- model-{t}: {d['prompt_byte_equal']}/{d['rows']} prompts byte-equal the accepted "
                  f"D-6 artefacts at budget {CONFIG_BUDGET} (budget is not prompt-visible)")
    _write_text(F_DIR / "natural-completion-analysis-m54f.md", "\n".join(md) + "\n")
    _emit("natural completion analysis (F-4): artefacts written", fh)
    _emit("", fh)

    # ---- dual model comparison -----------------------------------------------------
    both = sorted(results)
    comparison = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "budget": CONFIG_BUDGET,
        "models_executed": [f"model-{t}" for t in both],
        "sequencing": "R-E-1: full Model A corpus before any Model B execution",
        "per_model": {
            t: {
                "truncation_rate": results[t]["truncation"]["rate"],
                "truncated": results[t]["truncation"]["truncated"],
                "strict_json_rate": results[t]["recovery"]["strict_json_rate"],
                "eval_count_all": results[t]["completion"]["eval_count_all"],
                "latency_ms": results[t]["completion"]["latency_ms"],
                "output_chars": results[t]["completion"]["output_chars"],
                "recovery_distribution": results[t]["recovery"]["recovery_distribution"],
                "conformance": results[t]["conformance"]["counts"],
                "handoff_coverage": results[t]["handoff"]["coverage_rate"],
            }
            for t in both
        },
        "per_scenario_truncation": {
            s["scenario"]: {
                f"model-{t}": next(
                    (x["rate"] for x in results[t]["truncation"]["per_scenario"]
                     if x["scenario"] == s["scenario"]), None)
                for t in both
            }
            for t in both
            for s in results[t]["truncation"]["per_scenario"]
        },
        "per_persona_truncation": {
            p["persona"]: {
                f"model-{t}": next(
                    (x["rate"] for x in results[t]["truncation"]["per_persona"]
                     if x["persona"] == p["persona"]), None)
                for t in both
            }
            for t in both
            for p in results[t]["truncation"]["per_persona"]
        },
    }
    _write_json(F_DIR / "dual-model-comparison-m54f.json", comparison)
    md = ["# M.5.4.F Dual Model Comparison", "",
          comparison["sequencing"], "",
          _md_table(["metric", *[f"model-{t}" for t in both]],
                    [["truncation rate", *[results[t]["truncation"]["rate"] for t in both]],
                     ["truncated", *[results[t]["truncation"]["truncated"] for t in both]],
                     ["strict JSON rate", *[results[t]["recovery"]["strict_json_rate"] for t in both]],
                     ["eval median (all)", *[results[t]["completion"]["eval_count_all"]["median"] for t in both]],
                     ["eval max (all)", *[results[t]["completion"]["eval_count_all"]["max"] for t in both]],
                     ["latency median ms", *[results[t]["completion"]["latency_ms"]["median"] for t in both]],
                     ["latency max ms", *[results[t]["completion"]["latency_ms"]["max"] for t in both]],
                     ["conformance present", *[results[t]["conformance"]["counts"]["present"] for t in both]],
                     ["handoff coverage", *[results[t]["handoff"]["coverage_rate"] for t in both]]]),
          "", "## Per-scenario truncation rate", "",
          _md_table(["scenario", *[f"model-{t}" for t in both]],
                    [[s, *[comparison["per_scenario_truncation"][s][f"model-{t}"] for t in both]]
                     for s in sorted(comparison["per_scenario_truncation"])]),
          "", "## Per-persona truncation rate", "",
          _md_table(["persona", *[f"model-{t}" for t in both]],
                    [[p, *[comparison["per_persona_truncation"][p][f"model-{t}"] for t in both]]
                     for p in sorted(comparison["per_persona_truncation"])]),
    ]
    _write_text(F_DIR / "dual-model-comparison-m54f.md", "\n".join(md) + "\n")

    # ---- roundtrip chain certification ------------------------------------------------
    chain_rows = []
    for t, r in results.items():
        D6.JSONL = _model_dir(t) / "corpus-m54f.jsonl"
        ok_rows, _, _ = D6._load_ledger()
        for row in ok_rows:
            checks = {
                "prompt_byte_equal": bool(row.get("prompt_byte_equal")),
                "delegated": bool(row.get("delegated")),
                "request_envelope": bool(row.get("request_envelope_id")) and bool(row.get("request_envelope_trace_hash")),
                "response_envelope": bool(row.get("response_envelope_id")) and bool(row.get("response_envelope_trace_hash")),
                "bridge_output_equals_result": bool(row.get("bridge_output_equals_result")),
                "done_reason_recorded": bool((row.get("raw_summary") or {}).get("done_reason")),
                "no_safety_violations": not (row.get("safety_violations") or []),
                "echo_confinement": bool(row.get("echo_confinement_ok")),
                "budget_config_driven_1024": (row.get("parameters") or {}).get("max_tokens") == CONFIG_BUDGET,
            }
            chain_rows.append({
                "model_tag": t, "persona": row["persona"], "scenario": row["scenario"],
                "certified": all(checks.values()),
                "failed_checks": [k for k, v in checks.items() if not v],
            })
    certified = sum(1 for r in chain_rows if r["certified"])
    failing = [r for r in chain_rows if not r["certified"]]
    replay_files = {t: (F_DIR / f"replay-m54f-{t}.json").exists() for t in both}
    census_file = (F_DIR / "budget-resolution-matrix-m54f.json").exists()
    dark_file = (F_DIR / "dark-evidence-m54f.json").exists()
    certification = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "budget": CONFIG_BUDGET,
        "pairs_total": len(chain_rows),
        "pairs_certified": certified,
        "pairs_failing": len(failing),
        "failing_pairs": failing,
        "chain_checks_per_pair": [
            "prompt_byte_equal", "delegated", "request_envelope", "response_envelope",
            "bridge_output_equals_result", "done_reason_recorded",
            "no_safety_violations", "echo_confinement", "budget_config_driven_1024",
        ],
        "supporting_evidence": {
            "census": census_file,
            "dark": dark_file,
            "replay": replay_files,
        },
        "baselines": {"m54b": baseline_b, "m54d6": baseline_d6, "m54e": baseline_e.get("truncation")},
    }
    _write_json(F_DIR / "roundtrip-chain-m54f.json", certification)
    md = ["# M.5.4.F Roundtrip Chain Certification", "",
          f"- budget: {CONFIG_BUDGET} (config-driven)",
          f"- pairs certified: {certified}/{len(chain_rows)}",
          f"- failing pairs: {len(failing)}",
          f"- census evidence: {census_file}",
          f"- dark evidence: {dark_file}",
          f"- replay evidence: {json.dumps(replay_files)}", ""]
    if failing:
        md += ["## Failing pairs", "",
               _md_table(["model", "persona", "scenario", "failed checks"],
                         [[r["model_tag"], r["persona"], r["scenario"], ", ".join(r["failed_checks"])]
                          for r in failing])]
    _write_text(F_DIR / "roundtrip-chain-m54f.md", "\n".join(md) + "\n")
    _emit(f"certification: {certified}/{len(chain_rows)} pairs certified "
          f"({len(failing)} failing)", fh)

    # ---- failure disclosure ------------------------------------------------------------
    lines = ["# M.5.4.F Failure Analysis", "",
             "Supersession semantics (continuation contract): a previously-failed pair "
             "re-executed on resume is superseded by its later ok row; failures are "
             "never suppressed.", ""]
    for t, r in results.items():
        lines += [f"## model-{t}", "",
                  f"- unresolved failures: {r['unresolved_failures']}",
                  f"- superseded failure events: {r['superseded_failures']}", ""]
        for row in r["failure_rows"]:
            lines.append(f"- UNRESOLVED {row['persona']}@{row['scenario']} "
                         f"({row.get('failure_utc')}): {' | '.join(row.get('exception_chain') or [])}")
        for row in r["superseded_failure_rows"]:
            lines.append(f"- superseded {row['persona']}@{row['scenario']} "
                         f"({row.get('failure_utc')}): {' | '.join(row.get('exception_chain') or [])}")
        lines.append("")
    _write_text(F_DIR / "failure-analysis-m54f.md", "\n".join(lines))
    for t, r in results.items():
        _emit(f"failures model-{t}: unresolved={r['unresolved_failures']} "
              f"superseded={r['superseded_failures']}", fh)

    _emit("", fh)
    _emit("ANALYSE: PASS (truncation/completion/recovery/conformance/structured-consumption/"
          "handoff/natural-completion/dual-comparison/chain-certification/failure artefacts written)", fh)
    return 0


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "preflight"
    transcript = RESULTS / f"m5s4f-natural-completion.{mode}.txt"
    F_DIR.mkdir(parents=True, exist_ok=True)
    # corpus transcript appends on resume (ledger existence determines resume);
    # env must resolve before transcript open so the per-model ledger path is known.
    append = False
    if mode == "corpus":
        _, _, tag = _env()
        append = (_model_dir(tag) / "corpus-m54f.jsonl").exists()
    with open(__file__, "r", encoding="utf-8") as src, open(
        transcript, "a" if append else "w", encoding="utf-8"
    ) as fh:
        if not append:
            fh.write(f"M.5.4.F NATURAL COMPLETION ANALYSIS — mode: {mode}\n")
            fh.write(f"date: {datetime.now(timezone.utc).isoformat()}\n")
            fh.write("\n" + "=" * 70 + "\nSCRIPT SOURCE\n" + "=" * 70 + "\n")
            fh.write(src.read())
            fh.write("\n" + "=" * 70 + "\nRUN OUTPUT\n" + "=" * 70 + "\n")
        elif mode == "corpus":
            fh.write(
                f"\n=== RESUME at {datetime.now(timezone.utc).isoformat()} "
                f"(continuation — completed pairs skipped; previously failed "
                f"pairs re-executed with explicit logging) ===\n"
            )
        try:
            if mode == "census":
                return _mode_census(fh)
            if mode == "preflight":
                return _mode_preflight(fh)
            if mode == "dark":
                return _mode_dark(fh)
            if mode == "corpus":
                return _mode_corpus(fh)
            if mode == "replay":
                return _mode_replay(fh)
            if mode == "analyse":
                return _mode_analyse(fh)
            _emit(f"unknown mode: {mode}", fh)
            return 2
        except SystemExit as exc:
            _emit(str(exc), fh)
            return 2
        except Exception:
            import traceback

            _emit("UNEXPECTED FAILURE (loud, recorded):", fh)
            _emit(traceback.format_exc(), fh)
            return 1


if __name__ == "__main__":
    raise SystemExit(main())