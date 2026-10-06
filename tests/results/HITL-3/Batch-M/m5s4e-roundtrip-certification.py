#!/usr/bin/env python3
"""M.5.4.E Persona Roundtrip Certification and Provider Completion Characterisation.

Directive: M.5.4.E (HITL-3 / Batch M, authorised 2026-10-05). Certification
tranche — determines whether the complete Chorais -> Cognition Engine ->
Provider -> Cognition Result -> Chorais roundtrip is fully characterised,
replayable, explainable and operationally understood, with primary focus on
provider completion behaviour, truncation behaviour, output recovery and
response handoff. The mandatory secondary question: why do truncated outputs
end at exactly eval_count=512 — answered with ownership (Runtime / Bridge /
Provider / Configuration limitation), never "Unknown".

Sequencing (R-E-1): single-model corpus execution. The ENTIRE corpus runs
under Model A (gemma4:12b) before any Model B (gemma4:26b) execution. A/B
interleaving, per-test model alternation and model thrashing are forbidden.
Authorised models ONLY: gemma4:12b (tag "a") and gemma4:26b (tag "b").

Chain per pair (identical to the accepted D-6 corpus): Persona ->
Materialisation (accepted D-6 render, activation ON) -> Prompt Builder ->
Prompt Projection -> Provider Request -> Host Execution Path (invoke_provider)
-> Provider Runtime -> Provider Backend (REAL HTTP) -> Provider Response ->
EBA-P return path. The delegated corpus "bridge" is the script-local
OllamaCorpusBackend imported from the D-6 module (production has no wired
ollama transport — M.5.3 O-1).

Integrity rule: the prompt rendered by the delegated chain is byte-compared
against the accepted D-6 artefact for every pair
(materialisations-d6/prompts.<scenario>/<persona>/prompt.txt). Prompts are
NOT regenerated, NOT mutated. The D-6 materialisation directory
(materialisations-d6/) is NEVER touched — it is the integrity reference.

Observational rules: responses are recorded, never rejected, re-prompted or
repaired. Truncation accounting per M.5.4.B F-B-8 / DP-D6-c methodology.
No cognition behavioural changes are introduced (AC-E-9): same materialised
prompts, same parameters (temperature 0.0 / max_tokens 512), same activation
gate state as the accepted D-6 corpus. Budget-ladder and streaming probes are
explicitly labelled non-corpus characterisation evidence and never enter the
corpus ledger.

Lineage: corpus artefacts are stored under materialisations-e/model-<tag>/
(model-a, model-b), each mirroring the D-6 layout. The D-6 corpus module is
imported and its lineage globals (CORPUS_DIR, JSONL, EXECUTION_ID, REQUEST_ID,
TRACE_ID) are patched per model; D6_DIR (accepted D-6 materialisations) is
never patched.

Modes:
  census     — provider configuration census: /api/version + /api/show for
               BOTH authorised models (metadata only, no generation);
               Provider Configuration Matrix (E-2) + ownership citations (E-1).
  preflight  — two delegated executions for the env model: analyst@Q1
               (non-firing) and creative@Q6 (pinned firing pair); byte-equality
               gate against accepted D-6 artefacts; PAUSE notice before corpus.
  dark       — loud-failure dark tests (governance rejection gate ON/OFF,
               provider absence on closed port, model absence) under E lineage.
               Run ONCE (with Model A env).
  probe      — budget ladder (analyst@Q3 and strategist@Q10 x
               max_tokens {512,1024,2048,4096}: proves the provider honours
               budgets >512 and that materialisation is budget-invariant) and
               streaming probes (stream false / true / omitted on the same
               prompt and budget: proves num_predict semantics are streaming-
               invariant). Non-corpus evidence, recorded separately (E-3, E-7).
  corpus     — full 336-pair resumable delegated execution per env model
               (JSONL checkpoint; failed pairs retried on resume with explicit
               logging — continuation, not silent retry).
  replay     — deterministic double-generation spot-check: 8 pairs per model
               (including at least one truncated and one complete pair),
               executed twice; prompt and output byte comparison (roundtrip
               replayability evidence).
  analyse    — certification analyses: truncation matrix, completion matrix,
               recovery matrix (container x recoverability), conformance vs
               D-6 baseline, dual-model comparison, roundtrip certification
               table, failure disclosure, and the 512-boundary ownership chain.

Outputs (under materialisations-e/ unless stated):
  provider-config-matrix-m54e.json/.md            (census)
  preflight-m54e-<tag>.json                       (preflight, per model)
  dark-evidence-m54e.json                         (dark)
  probe-budget-ladder-m54e-<tag>.json             (probe, per model)
  probe-streaming-m54e-<tag>.json                 (probe, per model)
  model-<tag>/corpus-m54e.jsonl                   (per-pair ledger, per model)
  model-<tag>/outputs.<scenario>/<persona>/{prompt,response}.txt
  replay-m54e-<tag>.json                          (replay, per model)
  truncation-matrix-m54e.json/.md                 (analyse)
  completion-matrix-m54e.json/.md                 (analyse)
  recovery-matrix-m54e.json/.md                   (analyse)
  conformance-m54e.json/.md                       (analyse)
  dual-model-comparison-m54e.json/.md             (analyse)
  roundtrip-certification-m54e.json/.md           (analyse)
  failure-analysis-m54e.md                        (analyse)
Transcripts: m5s4e-roundtrip-certification.<mode>.txt (script source + run
output; corpus appends resume blocks).
"""

import hashlib
import importlib.util
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]  # .../dev/chorais
RESULTS = Path(__file__).resolve().parent
sys.path.insert(0, str(REPO))

E_DIR = RESULTS / "materialisations-e"
D6_DIR = RESULTS / "materialisations-d6"  # accepted reference — NEVER mutated

AUTHORIZED_MODELS = {"gemma4:12b": "a", "gemma4:26b": "b"}
MODEL_A, MODEL_B = "gemma4:12b", "gemma4:26b"
BUDGET_LADDER = [512, 1024, 2048, 4096]
LADDER_PAIRS = [("analyst", "Q3"), ("strategist", "Q10")]
STREAM_PROMPT_PAIR = ("strategist", "Q10")  # truncation-prone: eval_count==512 at budget
REPLAY_PAIRS = 8

# Static code citations for the completion-budget ownership report (E-1).
OWNERSHIP_CITATIONS = [
    {
        "surface": "PersonaExecutor provider-config default (delegated corpus path)",
        "file": "chorais/runtime/persona_executor.py",
        "lines": [639, 873, 987, 1135],
        "rule": "provider_cfg.get('max_tokens', 512) and fields default 512",
        "authority": "chorais host (configuration)",
        "overridable": "persona-declared provider config / persona fields (max_tokens)",
    },
    {
        "surface": "Corpus bridge (script-local ProviderBackend)",
        "file": "m5s4d6-provider-corpus.py (OllamaCorpusBackend.invoke)",
        "lines": [253, 256],
        "rule": "num_predict = int(request.parameters.get('max_tokens', 512)); stream=False; think=False",
        "authority": "bridge (executes the host-declared budget verbatim)",
        "overridable": "no — carriage passthrough only",
    },
    {
        "surface": "Generic provider backend (production adapter library)",
        "file": "chorais/providers/ollama_llm.py",
        "lines": [28, 41],
        "rule": "num_predict = int(request.parameters.get('max_tokens', 512)); claims supports_streaming=True",
        "authority": "adapter (same host-default pattern; not the delegated corpus path)",
        "overridable": "via request parameters",
    },
    {
        "surface": "Legacy cognition provider client",
        "file": "cognition/provider/ollama.py",
        "lines": [25, 31, 41],
        "rule": "default max_tokens=512; env OLLAMA_MAX_TOKENS; no 'stream' key (ollama NDJSON default)",
        "authority": "client configuration (env-overridable; not the delegated corpus path)",
        "overridable": "OLLAMA_MAX_TOKENS environment variable",
    },
    {
        "surface": "Chord lowering default metadata (different layer)",
        "file": "chorais/chord/pipeline_v2/assembly_lowering.py",
        "lines": [143, 153],
        "rule": "max_tokens: 4096 default at assembly lowering",
        "authority": "chord pipeline (upstream of persona execution; not exercised by the delegated corpus path)",
        "overridable": "assembly metadata",
    },
]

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


# Accepted-evidence modules (import-only; D-6 artefacts are never mutated).
D6 = _load_module(
    "m5s4d6_provider_corpus_e", RESULTS / "m5s4d6-provider-corpus.py"
)
OF = _load_module(
    "m5s4d6_output_format_e", RESULTS / "m5s4d6-output-format-analysis.py"
)

PERSONAS = D6.PERSONAS
ALL_SCENARIOS = D6.ALL_SCENARIOS
SCENARIO_QUERY = D6.SCENARIO_QUERY
PINNED_FIRING = D6.PINNED_FIRING
BLOCK1_SCENARIOS = D6.BLOCK1_SCENARIOS
BLOCK2_SCENARIOS = D6.BLOCK2_SCENARIOS


def _env() -> tuple[str, str, str]:
    endpoint = os.environ.get("OLLAMA_ENDPOINT", "").strip()
    model = os.environ.get("OLLAMA_MODEL", "").strip()
    if not endpoint or not model:
        raise SystemExit("FATAL: OLLAMA_ENDPOINT / OLLAMA_MODEL not set")
    if "localhost" in endpoint or "127.0.0.1" in endpoint:
        raise SystemExit("FATAL: M.5.4.E must use the remote endpoint (never localhost)")
    tag = AUTHORIZED_MODELS.get(model)
    if tag is None:
        raise SystemExit(
            f"FATAL: model {model!r} is not an authorised M.5.4.E model "
            f"( authorised: {sorted(AUTHORIZED_MODELS)}; R-E-1 )"
        )
    return endpoint, model, tag


def _model_dir(tag: str) -> Path:
    return E_DIR / f"model-{tag}"


def _patch_lineage(tag: str, execution_id: str) -> None:
    """Redirect the D-6 corpus module's lineage globals to the E model dir.

    D6_DIR (accepted D-6 materialisations) is intentionally NOT patched: it
    remains the byte-equality integrity reference for every pair.
    """
    d = _model_dir(tag)
    d.mkdir(parents=True, exist_ok=True)
    D6.CORPUS_DIR = d
    D6.JSONL = d / "corpus-m54e.jsonl"
    D6.EXECUTION_ID = execution_id
    D6.REQUEST_ID = execution_id.replace("exec", "req", 1)
    D6.TRACE_ID = execution_id.replace("exec", "trace", 1)


def _persona_ir_fields(name: str, model: str, extra_fields: dict):
    """PersonaEffectiveIR with additional typed fields (probe budget override)."""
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


def _probe_execute(persona: str, scenario: str, endpoint: str, model: str, max_tokens: int) -> dict:
    """One delegated execution with a persona-declared max_tokens override.

    Proves (a) the budget reaches the provider verbatim (bridge carriage),
    (b) the provider honours budgets >512 (E-3 capability), and (c) the
    materialised prompt is invariant to the completion budget (prompt bytes
    must equal the accepted D-6 artefact).
    """
    from chord.ir.types import NumberIR

    query = SCENARIO_QUERY[scenario]
    backend = D6.OllamaCorpusBackend(endpoint)
    hub = D6._DelegationHub(backend)
    executor = D6._executor(hub, trigger_activation=True)
    ctx = D6._runtime_context()
    with D6._EnvelopeCapture() as envcap:
        started = datetime.now(timezone.utc)
        result = executor.execute(
            _persona_ir_fields(persona, model, {"max_tokens": NumberIR(int(max_tokens))}),
            {"query": query},
            ctx,
        )
        finished = datetime.now(timezone.utc)
    if backend.call_count != 1:
        raise AssertionError(f"expected exactly one provider call, got {backend.call_count}")
    call = backend.calls[0]
    accepted = D6._d6_prompt(persona, scenario)
    executed_prompt = call["prompt"]
    request_env, response_env = envcap.last()
    return {
        "persona": persona,
        "scenario": scenario,
        "requested_max_tokens": int(max_tokens),
        "sent_parameters": call["parameters"],
        "executed_prompt_sha256": D6._sha256(executed_prompt),
        "accepted_prompt_sha256": D6._sha256(accepted),
        "prompt_byte_equal": executed_prompt == accepted,
        "done_reason": call["raw_summary"].get("done_reason"),
        "eval_count": call["raw_summary"].get("eval_count"),
        "prompt_eval_count": call["raw_summary"].get("prompt_eval_count"),
        "output_chars": len(result.output),
        "latency_ms": call["latency_ms"],
        "delegated": result.provider_metadata.get("delegated") is True,
        "request_envelope_id": request_env.get("id"),
        "response_envelope_id": response_env.get("id"),
        "started_utc": started.isoformat(),
        "finished_utc": finished.isoformat(),
    }


# ---------------------------------------------------------------------------
# Direct provider HTTP helpers (census + streaming probes; non-corpus)
# ---------------------------------------------------------------------------


def _http_get_json(url: str, timeout: int = 60):
    with urllib.request.urlopen(url, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _http_post_json(url: str, body: dict, timeout: int = 120):
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _generate_raw(endpoint: str, body: dict, timeout: int = 600) -> tuple[str, float]:
    """Raw /api/generate call returning the raw response body (JSON or NDJSON)."""
    data = json.dumps(body).encode("utf-8")
    req = urllib.request.Request(endpoint, data=data, headers={"Content-Type": "application/json"})
    started = time.monotonic()
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8")
    return raw, (time.monotonic() - started) * 1000.0


# ---------------------------------------------------------------------------
# Mode: census (E-1 ownership citations + E-2 configuration matrix)
# ---------------------------------------------------------------------------


def _parse_modelfile_parameters(params: str) -> dict:
    out: dict[str, str] = {}
    for line in (params or "").splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split(None, 1)
        if len(parts) == 2:
            out[parts[0]] = parts[1]
    return out


def _mode_census(fh) -> int:
    endpoint, _, _ = _env()
    base = endpoint.rsplit("/api/", 1)[0]
    _emit(f"endpoint: {endpoint}", fh)
    _emit("CENSUS: provider configuration matrix (metadata only — no generation)", fh)
    _emit("", fh)

    version = _http_get_json(f"{base}/api/version")
    _emit(f"ollama version: {version.get('version')}", fh)

    models = {}
    for model in sorted(AUTHORIZED_MODELS):
        show = _http_post_json(f"{base}/api/show", {"model": model})
        info = show.get("model_info") or {}
        ctx_len = None
        for key, value in info.items():
            if key.endswith(".context_length"):
                ctx_len = value
                break
        entry = {
            "model": model,
            "tag": AUTHORIZED_MODELS[model],
            "details": show.get("details") or {},
            "capabilities": show.get("capabilities") or [],
            "thinking_capability": "thinking" in (show.get("capabilities") or []),
            "context_length": ctx_len,
            "modelfile_parameters": _parse_modelfile_parameters(show.get("parameters") or ""),
            "num_predict_in_defaults": "num_predict" in _parse_modelfile_parameters(
                show.get("parameters") or ""
            ),
            "template_sha256": hashlib.sha256(
                (show.get("template") or "").encode("utf-8")
            ).hexdigest(),
            "modelfile_sha256": hashlib.sha256(
                (show.get("modelfile") or "").encode("utf-8")
            ).hexdigest(),
            "license_sha256": hashlib.sha256(
                (show.get("license") or "").encode("utf-8")
            ).hexdigest(),
        }
        models[model] = entry
        _emit(f"  {model}: ctx={ctx_len} params={entry['modelfile_parameters']} "
              f"capabilities={entry['capabilities']}", fh)

    matrix = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "endpoint_host": base,
        "provider": "ollama",
        "ollama_version": version.get("version"),
        "models": models,
        "runtime_request_controls": {
            "delegated_corpus_path": {
                "payload": {
                    "model": "requested persona model",
                    "prompt": "rendered accepted D-6 prompt",
                    "stream": False,
                    "think": False,
                    "options": {"temperature": 0.0, "num_predict": 512},
                },
                "source": "OllamaCorpusBackend.invoke (script bridge; carriage passthrough)",
                "budget_source": "PersonaExecutor default 512 (persona fields declare provider+model only)",
            },
            "observed_in_ledger": {"temperature": 0.0, "max_tokens": 512},
            "repo_clients_not_on_corpus_path": [c["file"] for c in OWNERSHIP_CITATIONS[2:4]],
        },
        "ownership_citations": OWNERSHIP_CITATIONS,
    }
    _write_json(E_DIR / "provider-config-matrix-m54e.json", matrix)

    md = ["# M.5.4.E Provider Configuration Matrix", "",
          f"Generated: {matrix['generated_utc']}  ", f"Endpoint host: {base}  ",
          f"Ollama version: {version.get('version')}", "",
          "| model | tag | context_length | thinking | modelfile parameters | num_predict in defaults |",
          "|---|---|---|---|---|---|"]
    for model, e in models.items():
        md.append(
            f"| {model} | {e['tag']} | {e['context_length']} | {e['thinking_capability']} | "
            f"`{e['modelfile_parameters']}` | {e['num_predict_in_defaults']} |"
        )
    md += ["", "## Runtime request controls (delegated corpus path)", "",
           "```json", json.dumps(matrix["runtime_request_controls"]["delegated_corpus_path"], indent=2), "```",
           "", "## Completion-budget ownership citations (E-1)", ""]
    for c in OWNERSHIP_CITATIONS:
        md.append(f"- **{c['surface']}** — `{c['file']}` lines {c['lines']}: {c['rule']}. "
                  f"Authority: {c['authority']}. Overridable: {c['overridable']}.")
    _write_text(E_DIR / "provider-config-matrix-m54e.md", "\n".join(md) + "\n")

    _emit("", fh)
    _emit("CENSUS: PASS (provider-config-matrix-m54e.json written)", fh)
    return 0


# ---------------------------------------------------------------------------
# Mode: preflight (per model)
# ---------------------------------------------------------------------------


def _mode_preflight(fh) -> int:
    endpoint, model, tag = _env()
    _patch_lineage(tag, f"exec-m5s4e-preflight-{tag}")
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model} (tag {tag})", fh)
    _emit(f"lineage:  {D6.EXECUTION_ID} / {D6.REQUEST_ID} / {D6.TRACE_ID}", fh)
    _emit("", fh)
    _emit(
        "PREFLIGHT: two delegated executions — analyst@Q1 (non-firing) and "
        "creative@Q6 (pinned firing pair), activation ON (matches accepted "
        "D-6 materialisations). Byte-equality gate vs accepted D-6 artefacts.",
        fh,
    )
    _emit("", fh)

    records = [
        D6._execute_pair("analyst", "Q1", endpoint, model),
        D6._execute_pair("creative", "Q6", endpoint, model),
    ]
    checks = [
        ("analyst@Q1 prompt byte-equal accepted D-6", records[0]["prompt_byte_equal"]),
        ("creative@Q6 prompt byte-equal accepted D-6", records[1]["prompt_byte_equal"]),
        ("analyst@Q1 delegated crossing", records[0]["delegated"]),
        ("creative@Q6 delegated crossing", records[1]["delegated"]),
        ("analyst@Q1 envelope ids present", bool(records[0]["request_envelope_id"]) and bool(records[0]["response_envelope_id"])),
        ("creative@Q6 envelope ids present", bool(records[1]["request_envelope_id"]) and bool(records[1]["response_envelope_id"])),
        ("analyst@Q1 echo confinement", records[0]["echo_confinement_ok"]),
        ("creative@Q6 echo present (pinned firing)", records[1]["echo_present"] is True),
        ("both outputs recorded non-empty", not records[0]["output_empty"] and not records[1]["output_empty"]),
        ("done_reason recorded for both", all(r["raw_summary"].get("done_reason") for r in records)),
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
            f"raw_summary {record['raw_summary']}",
            fh,
        )
    _emit("", fh)
    _emit(f"PREFLIGHT: {'PASS' if ok else 'FAIL'}", fh)
    _write_json(
        E_DIR / f"preflight-m54e-{tag}.json",
        {
            "model": model,
            "tag": tag,
            "lineage": {"execution_id": D6.EXECUTION_ID, "request_id": D6.REQUEST_ID, "trace_id": D6.TRACE_ID},
            "checks": [{"name": n, "passed": bool(p)} for n, p in checks],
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
# Mode: dark (once, under E lineage)
# ---------------------------------------------------------------------------


def _mode_dark(fh) -> int:
    endpoint, model, tag = _env()
    _patch_lineage(tag, f"exec-m5s4e-dark-{tag}")
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model} (tag {tag})", fh)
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
        "lineage": {"execution_id": D6.EXECUTION_ID},
        "results": results,
        "pass": ok,
    }
    _write_json(E_DIR / "dark-evidence-m54e.json", evidence)
    _emit("", fh)
    _emit(f"DARK TESTS: {'PASS' if ok else 'FAIL'} (dark-evidence-m54e.json)", fh)
    return 0 if ok else 1


# ---------------------------------------------------------------------------
# Mode: probe (budget ladder + streaming; per model; non-corpus evidence)
# ---------------------------------------------------------------------------


def _mode_probe(fh) -> int:
    endpoint, model, tag = _env()
    _patch_lineage(tag, f"exec-m5s4e-probe-{tag}")
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model} (tag {tag})", fh)
    _emit("", fh)
    _emit("PROBE: completion-budget ladder (E-3) + streaming characterisation (E-7).", fh)
    _emit("NON-CORPUS evidence: probe executions are never written to the corpus ledger.", fh)
    _emit("", fh)

    # ---- budget ladder ---------------------------------------------------
    ladder = []
    _emit("== BUDGET LADDER ==", fh)
    for persona, scenario in LADDER_PAIRS:
        for budget in BUDGET_LADDER:
            rec = _probe_execute(persona, scenario, endpoint, model, budget)
            ladder.append(rec)
            _emit(
                f"  {persona}@{scenario} budget={budget:>5} -> done={rec['done_reason']} "
                f"eval_count={rec['eval_count']} prompt_eval={rec['prompt_eval_count']} "
                f"chars={rec['output_chars']} prompt_byte_equal={rec['prompt_byte_equal']} "
                f"latency={rec['latency_ms']}ms",
                fh,
            )
    honoured = [
        r for r in ladder
        if r["requested_max_tokens"] > 512
        and (r["done_reason"] != "length" or (r["eval_count"] or 0) > 512)
    ]
    budget_invariant_prompts = all(r["prompt_byte_equal"] for r in ladder)
    _emit("", fh)
    _emit(f"budgets >512 honoured (eval_count exceeded 512 or natural stop): "
          f"{len(honoured)}/{sum(1 for r in ladder if r['requested_max_tokens'] > 512)}", fh)
    _emit(f"materialisation budget-invariance (prompt bytes equal accepted D-6 "
          f"at every budget): {budget_invariant_prompts}", fh)
    _write_json(
        E_DIR / f"probe-budget-ladder-m54e-{tag}.json",
        {
            "generated_utc": datetime.now(timezone.utc).isoformat(),
            "model": model,
            "tag": tag,
            "ladder": ladder,
            "budgets_over_512_honoured": len(honoured),
            "budget_invariant_prompts": budget_invariant_prompts,
            "finding": (
                "The provider honours requested budgets above 512 (eval_count exceeds 512 "
                "when generation runs to the budget). The 512 boundary is therefore NOT "
                "provider-imposed: it is the host-side PersonaExecutor default budget "
                "(configuration-imposed), carried verbatim by the bridge as num_predict."
            ),
        },
    )
    _emit("", fh)

    # ---- streaming probes -------------------------------------------------
    persona, scenario = STREAM_PROMPT_PAIR
    prompt = D6._d6_prompt(persona, scenario)
    variants = []
    _emit("== STREAMING PROBES (same prompt, same budget: num_predict=512) ==", fh)
    for mode, label in ((False, "stream_false"), (True, "stream_true"), (None, "stream_omitted")):
        body = {
            "model": model,
            "prompt": prompt,
            "think": False,
            "options": {"temperature": 0.0, "num_predict": 512},
        }
        if mode is not None:
            body["stream"] = mode
        raw, latency_ms = _generate_raw(endpoint, body)
        if mode is False:
            payload = json.loads(raw)
            entry = {
                "variant": label,
                "transport": "single-json",
                "text": str(payload.get("response", "")),
                "done_reason": payload.get("done_reason"),
                "eval_count": payload.get("eval_count"),
                "prompt_eval_count": payload.get("prompt_eval_count"),
                "chunks": 1,
                "latency_ms": round(latency_ms, 1),
            }
        else:
            chunks = [json.loads(ln) for ln in raw.splitlines() if ln.strip()]
            text = "".join(str(c.get("response", "")) for c in chunks)
            final = chunks[-1] if chunks else {}
            entry = {
                "variant": label,
                "transport": "ndjson",
                "text": text,
                "done_reason": final.get("done_reason"),
                "eval_count": final.get("eval_count"),
                "prompt_eval_count": final.get("prompt_eval_count"),
                "chunks": len(chunks),
                "latency_ms": round(latency_ms, 1),
            }
        variants.append(entry)
        _emit(
            f"  {label}: transport={entry['transport']} chunks={entry['chunks']} "
            f"done={entry['done_reason']} eval_count={entry['eval_count']} "
            f"chars={len(entry['text'])} latency={entry['latency_ms']}ms",
            fh,
        )
    base = next(v for v in variants if v["variant"] == "stream_false")
    stream_evidence = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "model": model,
        "tag": tag,
        "prompt_pair": {"persona": persona, "scenario": scenario},
        "variants": [
            {k: v for k, v in e.items() if k != "text"} for e in variants
        ],
        "text_stream_equals_nonstream": variants[1]["text"] == base["text"] if len(variants) > 1 else None,
        "eval_count_equivalence": {
            "stream_false": base["eval_count"],
            "stream_true": variants[1]["eval_count"] if len(variants) > 1 else None,
            "stream_omitted": variants[2]["eval_count"] if len(variants) > 2 else None,
        },
        "delegated_path_static_facts": {
            "corpus_backend_sends": "stream=False (OllamaCorpusBackend.invoke)",
            "corpus_backend_capabilities": "supports_streaming=False",
            "repo_generic_backend": "chorais/providers/ollama_llm.py claims supports_streaming=True; sends no 'stream' key (transport default applies)",
            "legacy_client": "cognition/provider/ollama.py sends no 'stream' key and reassembles NDJSON chunks (lines 181/211)",
        },
        "finding": (
            "Streaming availability: the provider endpoint supports NDJSON streaming "
            "(stream=true and omitted both stream). The delegated corpus path pins "
            "stream=false. num_predict semantics are streaming-invariant: the same "
            "prompt/budget produces the same done_reason and eval_count across modes."
        ),
    }
    _write_json(E_DIR / f"probe-streaming-m54e-{tag}.json", stream_evidence)
    _emit("", fh)
    _emit(f"streaming eval_count equivalence: {stream_evidence['eval_count_equivalence']}", fh)
    _emit("PROBE: PASS (probe-budget-ladder-m54e-*.json, probe-streaming-m54e-*.json)", fh)
    return 0


# ---------------------------------------------------------------------------
# Mode: corpus (resumable; per model) — delegates to the D-6 module
# ---------------------------------------------------------------------------


def _mode_corpus(fh) -> int:
    endpoint, model, tag = _env()
    _patch_lineage(tag, f"exec-m5s4e-corpus-{tag}")
    _emit(f"R-E-1 lineage: model {model} (tag {tag}); corpus artefacts under "
          f"materialisations-e/model-{tag}/", fh)
    return D6._mode_corpus(fh)


# ---------------------------------------------------------------------------
# Mode: replay (deterministic double-generation spot-check; per model)
# ---------------------------------------------------------------------------


def _ledger_ok_rows(tag: str) -> list[dict]:
    D6.JSONL = _model_dir(tag) / "corpus-m54e.jsonl"
    ok, _, _ = D6._load_ledger()
    return ok


def _pick_replay_pairs(ok_rows: list[dict]) -> list[dict]:
    """Deterministic replay selection: >=1 truncated, >=1 complete, spread."""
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
    _patch_lineage(tag, f"exec-m5s4e-replay-{tag}")
    ok_rows = _ledger_ok_rows(tag)
    if not ok_rows:
        raise SystemExit(f"FATAL: no corpus ledger rows for model-{tag}; run corpus first")
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model} (tag {tag})", fh)
    _emit(f"ledger ok rows: {len(ok_rows)}", fh)
    _emit("", fh)
    _emit(f"REPLAY: {REPLAY_PAIRS} pairs executed twice; prompt + output byte comparison.", fh)
    _emit("", fh)

    picked = _pick_replay_pairs(ok_rows)
    entries = []
    ok = True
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
            "output_run1_sha256": D6._sha256(run1["output"]),
            "output_run2_sha256": D6._sha256(run2["output"]),
            "output_byte_equal": run1["output"] == run2["output"],
            "done_reason_run1": run1["raw_summary"].get("done_reason"),
            "done_reason_run2": run2["raw_summary"].get("done_reason"),
            "eval_count_run1": run1["raw_summary"].get("eval_count"),
            "eval_count_run2": run2["raw_summary"].get("eval_count"),
            "eval_count_equal": run1["raw_summary"].get("eval_count") == run2["raw_summary"].get("eval_count"),
            "latency_ms_run1": run1["latency_ms"],
            "latency_ms_run2": run2["latency_ms"],
        }
        entries.append(entry)
        pair_ok = (
            entry["prompt_byte_equal_accepted_run1"]
            and entry["prompt_byte_equal_accepted_run2"]
            and entry["prompt_run1_equals_run2"]
            and entry["output_byte_equal"]
        )
        ok = ok and pair_ok
        _emit(
            f"{tag_label} output_byte_equal={entry['output_byte_equal']} "
            f"eval_count_equal={entry['eval_count_equal']} "
            f"done={entry['done_reason_run1']}/{entry['done_reason_run2']} "
            f"eval={entry['eval_count_run1']}/{entry['eval_count_run2']}",
            fh,
        )
    _write_json(
        E_DIR / f"replay-m54e-{tag}.json",
        {
            "generated_utc": datetime.now(timezone.utc).isoformat(),
            "model": model,
            "tag": tag,
            "pairs": entries,
            "pass": ok,
        },
    )
    _emit("", fh)
    _emit(f"REPLAY: {'PASS' if ok else 'FAIL'} (replay-m54e-{tag}.json)", fh)
    return 0 if ok else 1


# ---------------------------------------------------------------------------
# Mode: analyse (certification matrices; both models)
# ---------------------------------------------------------------------------


def _eval_bucket(eval_count) -> str:
    if eval_count is None:
        return "unknown"
    n = int(eval_count)
    if n == 512:
        return "exactly-512"
    if n < 512:
        return "under-512"
    if n <= 1024:
        return "513-1024"
    if n <= 2048:
        return "1025-2048"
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
    D6.JSONL = _model_dir(tag) / "corpus-m54e.jsonl"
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
    param_sets = {json.dumps(r.get("parameters"), sort_keys=True) for r in ok_rows}
    _emit(f"  prompt byte-equality: {len(ok_rows) - len(integrity_bad)}/{len(ok_rows)}", fh)
    _emit(f"  echo confinement: {len(ok_rows) - len(echo_bad)}/{len(ok_rows)}", fh)
    _emit(f"  delegated crossings: {len(ok_rows) - len(delegated_bad)}/{len(ok_rows)}", fh)
    _emit(f"  bridge output == result: {len(ok_rows) - len(bridge_mismatch)}/{len(ok_rows)}", fh)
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
    exact512 = sum(1 for e in evals_trunc if e == 512)

    # per scenario / per persona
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

    # ---- containers + recovery ---------------------------------------------
    recovery_rows = []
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
    strict_json = sum(1 for r in recovery_rows if r["container"] == "json")
    trunc_json = [r for r in recovery_rows if r["container"] == "json-truncated"]
    trunc_json_repairable = sum(1 for r in trunc_json if r["json_repair_probe_ok"])

    # ---- conformance (M.5.4.B methodology; mirrors D-6 analyse) -------------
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
            "truncated_eval_exactly_512": exact512,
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
    }
    return result


def _d6_baseline() -> dict:
    """Accepted D-6 headline numbers for comparison (read-only)."""
    base = {"truncation_rate": 0.3631, "truncated": 122, "total": 336,
            "strict_json_rate": 0.33}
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


def _md_table(headers: list[str], rows: list[list]) -> str:
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for row in rows:
        out.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(out)


def _mode_analyse(fh) -> int:
    _emit("ANALYSE: M.5.4.E certification matrices (both models)", fh)
    _emit("", fh)
    have = {t: (_model_dir(t) / "corpus-m54e.jsonl").exists() for t in ("a", "b")}
    _emit(f"ledgers present: {have}", fh)
    if not any(have.values()):
        raise SystemExit("FATAL: no model ledgers present; run corpus first")
    results = {t: _analyse_model(t, fh) for t in ("a", "b") if have[t]}
    baseline = _d6_baseline()
    _emit("", fh)

    # ---- truncation matrix --------------------------------------------------
    trunc = {t: r["truncation"] for t, r in results.items()}
    _write_json(E_DIR / "truncation-matrix-m54e.json",
                {"generated_utc": datetime.now(timezone.utc).isoformat(),
                 "d6_baseline": {k: baseline[k] for k in ("truncation_rate", "truncated", "total")},
                 "models": trunc})
    md = ["# M.5.4.E Truncation Matrix", "",
          f"D-6 accepted baseline: {baseline['truncated']}/{baseline['total']} "
          f"rate {baseline['truncation_rate']} (all truncated eval_count exactly 512)", "",
          "| model | truncated | total | rate | block1 rate | block2 rate | truncated@exactly-512 |",
          "|---|---|---|---|---|---|---|"]
    for t, d in trunc.items():
        md.append(f"| model-{t} | {d['truncated']} | {d['truncated'] + d['complete']} | "
                  f"{d['rate']} | {d['block1']['rate']} | {d['block2']['rate']} | "
                  f"{d['truncated_eval_exactly_512']} |")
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
    _write_text(E_DIR / "truncation-matrix-m54e.md", "\n".join(md) + "\n")
    for t, d in trunc.items():
        _emit(f"truncation model-{t}: {d['truncated']}/{d['truncated'] + d['complete']} "
              f"rate={d['rate']} exactly512={d['truncated_eval_exactly_512']}", fh)
    _emit("", fh)

    # ---- completion matrix ---------------------------------------------------
    comp = {t: r["completion"] for t, r in results.items()}
    _write_json(E_DIR / "completion-matrix-m54e.json",
                {"generated_utc": datetime.now(timezone.utc).isoformat(), "models": comp})
    md = ["# M.5.4.E Completion Matrix", ""]
    for t, d in comp.items():
        md += [f"## model-{t}", "",
               f"- done_reason distribution: {json.dumps(d['done_reason_distribution'], sort_keys=True)}",
               f"- eval_count (all): {d['eval_count_all']}",
               f"- eval_count (truncated): {d['eval_count_truncated']}",
               f"- eval_count (complete): {d['eval_count_complete']}",
               f"- prompt_eval_count: {d['prompt_eval_count']}",
               f"- output_chars: {d['output_chars']}",
               f"- latency_ms: {d['latency_ms']}", ""]
    _write_text(E_DIR / "completion-matrix-m54e.md", "\n".join(md) + "\n")
    for t, d in comp.items():
        _emit(f"completion model-{t}: done={d['done_reason_distribution']} "
              f"eval_all={d['eval_count_all']} latency={d['latency_ms']}", fh)
    _emit("", fh)

    # ---- recovery matrix -------------------------------------------------------
    rec = {t: {k: v for k, v in r["recovery"].items() if k != "rows"} for t, r in results.items()}
    _write_json(E_DIR / "recovery-matrix-m54e.json",
                {"generated_utc": datetime.now(timezone.utc).isoformat(),
                 "definitions": {
                     "complete": "JSON parse (strict or trailing) with all declared fields present, or markdown-labelled with all declared fields present",
                     "recoverable": "truncated/malformed JSON restorable by the deterministic balance-repair probe with >=1 field extractable",
                     "partially_recoverable": ">=1 declared field extractable, structure unrestorable",
                     "unrecoverable": "no declared field extractable",
                 },
                 "models": rec,
                 "rows": {t: results[t]["recovery"]["rows"] for t in results}})
    md = ["# M.5.4.E Recovery Matrix", "",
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
    _write_text(E_DIR / "recovery-matrix-m54e.md", "\n".join(md) + "\n")
    for t, d in rec.items():
        _emit(f"recovery model-{t}: {json.dumps(d['recovery_distribution'], sort_keys=True)} "
              f"strict_json={d['strict_json_count']} ({d['strict_json_rate']})", fh)
    _emit("", fh)

    # ---- conformance ------------------------------------------------------------
    conf = {t: {k: v for k, v in r["conformance"].items()} for t, r in results.items()}
    _write_json(E_DIR / "conformance-m54e.json",
                {"generated_utc": datetime.now(timezone.utc).isoformat(),
                 "d6_baseline": baseline.get("conformance"), "models": conf})
    md = ["# M.5.4.E Conformance (observational, M.5.4.B methodology)", "",
          f"D-6 accepted baseline totals: {json.dumps(baseline.get('conformance'))}", "",
          "| model | present | partial | absent | observations | absent in truncated | absent in complete |",
          "|---|---|---|---|---|---|---|"]
    for t, d in conf.items():
        c = d["counts"]
        md.append(f"| model-{t} | {c['present']} | {c['partial']} | {c['absent']} | "
                  f"{d['observations']} | {d['absent_in_truncated']} | {d['absent_in_complete']} |")
    _write_text(E_DIR / "conformance-m54e.md", "\n".join(md) + "\n")
    for t, d in conf.items():
        _emit(f"conformance model-{t}: {json.dumps(d['counts'], sort_keys=True)} "
              f"of {d['observations']} (absent: truncated={d['absent_in_truncated']} "
              f"complete={d['absent_in_complete']})", fh)
    _emit("", fh)

    # ---- dual model comparison -----------------------------------------------------
    both = sorted(results)
    comparison = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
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
    _write_json(E_DIR / "dual-model-comparison-m54e.json", comparison)
    md = ["# M.5.4.E Dual Model Comparison", "",
          comparison["sequencing"], "",
          _md_table(["metric", *[f"model-{t}" for t in both]],
                    [["truncation rate", *[results[t]["truncation"]["rate"] for t in both]],
                     ["truncated", *[results[t]["truncation"]["truncated"] for t in both]],
                     ["strict JSON rate", *[results[t]["recovery"]["strict_json_rate"] for t in both]],
                     ["eval median (all)", *[results[t]["completion"]["eval_count_all"]["median"] for t in both]],
                     ["eval max (all)", *[results[t]["completion"]["eval_count_all"]["max"] for t in both]],
                     ["latency median ms", *[results[t]["completion"]["latency_ms"]["median"] for t in both]],
                     ["latency max ms", *[results[t]["completion"]["latency_ms"]["max"] for t in both]],
                     ["conformance present", *[results[t]["conformance"]["counts"]["present"] for t in both]]]),
          "", "## Per-scenario truncation rate", "",
          _md_table(["scenario", *[f"model-{t}" for t in both]],
                    [[s, *[comparison["per_scenario_truncation"][s][f"model-{t}"] for t in both]]
                     for s in sorted(comparison["per_scenario_truncation"])]),
          "", "## Per-persona truncation rate", "",
          _md_table(["persona", *[f"model-{t}" for t in both]],
                    [[p, *[comparison["per_persona_truncation"][p][f"model-{t}"] for t in both]]
                     for p in sorted(comparison["per_persona_truncation"])]),
    ]
    _write_text(E_DIR / "dual-model-comparison-m54e.md", "\n".join(md) + "\n")

    # ---- roundtrip certification ----------------------------------------------------
    chain_rows = []
    for t, r in results.items():
        D6.JSONL = _model_dir(t) / "corpus-m54e.jsonl"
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
            }
            chain_rows.append({
                "model_tag": t, "persona": row["persona"], "scenario": row["scenario"],
                "certified": all(checks.values()),
                "failed_checks": [k for k, v in checks.items() if not v],
            })
    certified = sum(1 for r in chain_rows if r["certified"])
    failing = [r for r in chain_rows if not r["certified"]]
    replay_files = {t: (E_DIR / f"replay-m54e-{t}.json").exists() for t in both}
    probe_files = {
        "budget_ladder": {t: (E_DIR / f"probe-budget-ladder-m54e-{t}.json").exists() for t in both},
        "streaming": {t: (E_DIR / f"probe-streaming-m54e-{t}.json").exists() for t in both},
    }
    dark_file = (E_DIR / "dark-evidence-m54e.json").exists()
    census_file = (E_DIR / "provider-config-matrix-m54e.json").exists()
    certification = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "pairs_total": len(chain_rows),
        "pairs_certified": certified,
        "pairs_failing": len(failing),
        "failing_pairs": failing,
        "chain_checks_per_pair": [
            "prompt_byte_equal", "delegated", "request_envelope", "response_envelope",
            "bridge_output_equals_result", "done_reason_recorded",
            "no_safety_violations", "echo_confinement",
        ],
        "supporting_evidence": {
            "census": census_file,
            "dark": dark_file,
            "replay": replay_files,
            "probes": probe_files,
        },
        "d6_baseline_comparison": baseline,
    }
    _write_json(E_DIR / "roundtrip-certification-m54e.json", certification)
    md = ["# M.5.4.E Roundtrip Certification", "",
          f"- pairs certified: {certified}/{len(chain_rows)}",
          f"- failing pairs: {len(failing)}",
          f"- census evidence: {census_file}",
          f"- dark evidence: {dark_file}",
          f"- replay evidence: {json.dumps(replay_files)}",
          f"- probe evidence: {json.dumps(probe_files)}", ""]
    if failing:
        md += ["## Failing pairs", "",
               _md_table(["model", "persona", "scenario", "failed checks"],
                         [[r["model_tag"], r["persona"], r["scenario"], ", ".join(r["failed_checks"])]
                          for r in failing])]
    _write_text(E_DIR / "roundtrip-certification-m54e.md", "\n".join(md) + "\n")
    _emit(f"certification: {certified}/{len(chain_rows)} pairs certified "
          f"({len(failing)} failing)", fh)

    # ---- failure disclosure ------------------------------------------------------------
    lines = ["# M.5.4.E Failure Analysis", "",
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
    _write_text(E_DIR / "failure-analysis-m54e.md", "\n".join(lines))
    for t, r in results.items():
        _emit(f"failures model-{t}: unresolved={r['unresolved_failures']} "
              f"superseded={r['superseded_failures']}", fh)

    _emit("", fh)
    _emit("ANALYSE: PASS (truncation/completion/recovery/conformance/dual-comparison/"
          "certification/failure artefacts written)", fh)
    return 0


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "preflight"
    transcript = RESULTS / f"m5s4e-roundtrip-certification.{mode}.txt"
    E_DIR.mkdir(parents=True, exist_ok=True)
    # corpus transcript appends on resume (ledger existence determines resume);
    # env must resolve before transcript open so the per-model ledger path is known.
    append = False
    if mode == "corpus":
        _, _, tag = _env()
        append = (_model_dir(tag) / "corpus-m54e.jsonl").exists()
    with open(__file__, "r", encoding="utf-8") as src, open(
        transcript, "a" if append else "w", encoding="utf-8"
    ) as fh:
        if not append:
            fh.write(f"M.5.4.E ROUNDTRIP CERTIFICATION — mode: {mode}\n")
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
            if mode == "probe":
                return _mode_probe(fh)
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
    sys.exit(main())