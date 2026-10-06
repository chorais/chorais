"""M.5.4.B Provider Execution Corpus — delegated real-provider execution (Ollama).

Directive: M.5.4.B (HITL-3 / Batch M, authorised 2026-10-02). Executes the
ACCEPTED M.5.4.A-2 materialisation corpus (160 pairs = 16 non-cluster stdlib
personas x Q1-Q10) through the delegated cognition chain and the host provider
runtime against the approved Ollama test provider (OLLAMA_ENDPOINT /
OLLAMA_MODEL — never localhost).

Chain per pair (single execution authority — DP-1, AC-2/AC-3):
    Persona -> Materialisation (accepted A-2 render) -> Prompt Builder
    -> Prompt Projection -> Provider Request -> Host Execution Path
    (invoke_provider) -> Provider Runtime -> Provider Backend (REAL HTTP)
    -> Provider Response -> EBA-P return path -> Chorais.

Integrity rule: the prompt rendered by the delegated chain in M.5.4.B is
byte-compared against the accepted A-2 artefact for every pair
(materialisations-a2/prompts.<q>/<persona>/prompt.txt). Prompts are NOT
regenerated, NOT mutated (A-2 render is deterministic and id-neutral — proven
in the M.5.4.A-2 determinism evidence).

Conformance is OBSERVATIONAL only (ruling C-2, R-2): responses are recorded,
never rejected, re-prompted or repaired. No token budget work: the delegated
path's natural provider parameters flow through unchanged.

Modes:
  preflight  — one delegated execution (analyst Q1): byte-equality, response
               capture, latency; PAUSE gate before the full corpus run.
  dark       — loud-failure dark tests: governance rejection, provider
               absence, model absence. No successful provider call expected.
  corpus     — full 160-pair resumable delegated execution (JSONL checkpoint;
               failed pairs are retried on resume with explicit logging —
               continuation, not silent retry).
  analyse    — corpus analyses and evidence artefacts (conformance,
               differentiation, realised-state, statistics, failures, matrix).

Outputs (immutable corpus artefacts):
  materialisations-M-5-4-B/outputs.<q>/<persona>/prompt.txt    (executed prompt copy)
  materialisations-M-5-4-B/outputs.<q>/<persona>/response.txt  (model-mediated output)
  materialisations-M-5-4-B/corpus-m54b.jsonl                   (per-pair evidence ledger)
  materialisations-M-5-4-B/corpus-m54b.json                    (aggregate, analyse mode)
  materialisations-M-5-4-B/{conformance,differentiation,realised-state,
                             statistics,failure-analysis}-m54b.{json,md}
  materialisations-M-5-4-B/matrix-m54b.md
  materialisations-M-5-4-B/dark-evidence-m54b.json
Transcripts: m5s4b-provider-corpus.<mode>.txt (script source + full run output).
"""

import hashlib
import json
import os
import re
import statistics
import sys
import time
import traceback
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[4]  # .../dev/chorais
RESULTS = Path(__file__).resolve().parent
sys.path.insert(0, str(REPO))

CORPUS_DIR = RESULTS / "materialisations-M-5-4-B"
A2_DIR = RESULTS / "materialisations-a2"
MATRIX_A2 = RESULTS / "matrix-a2.json"
JSONL = CORPUS_DIR / "corpus-m54b.jsonl"

PROVIDER = "ollama"
GOV_SCHEMA = "chorais-governance:1.0.0"

EXECUTION_ID = "exec-m5s4b-corpus"
REQUEST_ID = "req-m5s4b-corpus"
TRACE_ID = "trace-m5s4b-corpus"

DARK_ABSENCE_PORT = 9  # closed port on the approved endpoint host (never localhost)
DARK_MODEL = "m54b-dark-nonexistent-model"

SECTION_HEADERS = (
    "PERSONA SPECIFICATION:",
    "REALISED EXECUTION STATE:",
    "IO CONTRACT:",
    "TASK CONTEXT:",
)

STOPWORDS = frozenset(
    "a an and are as at be but by for from has have i if in into is it its of on "
    "or that the their then there these they this to was were will with would you "
    "your we our us not no yes do does did can could should shall may might must "
    "than when where which who whom what why how also very more most such other".split()
)

_OUTPUT: list[str] = []


def _emit(line: str = "", fh: Any = None) -> None:
    print(line)
    if fh is not None:
        fh.write(line + "\n")
        fh.flush()
    _OUTPUT.append(line)


def _sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _load_harness() -> Any:
    """Load the M.5.4.A validation module (persona inventory + question corpus).

    NOTE: repo root only on sys.path. Inserting ``tests/`` would shadow the
    production ``cognition`` package and break the delegated chain.
    """
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "m5s4a_harness",
        REPO / "tests" / "test_hitl_3_batch_m_m5s4a_prompt_materialisation.py",
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


H = _load_harness()
PERSONAS = sorted(H.EXPECTED_PERSONAS)
QUESTIONS: dict[int, str] = dict(H.QUESTIONS)
Q_NUMS = sorted(QUESTIONS)


def _env() -> tuple[str, str]:
    endpoint = os.environ.get("OLLAMA_ENDPOINT", "").strip()
    model = os.environ.get("OLLAMA_MODEL", "").strip()
    if not endpoint or not model:
        raise SystemExit("FATAL: OLLAMA_ENDPOINT / OLLAMA_MODEL not set")
    if "localhost" in endpoint or "127.0.0.1" in endpoint:
        raise SystemExit("FATAL: M.5.4.B must use the remote endpoint (never localhost)")
    return endpoint, model


# ---------------------------------------------------------------------------
# Real provider backend (ratified M.5.3 AC-1 adapter pattern; wiring only)
# ---------------------------------------------------------------------------


class OllamaCorpusBackend:
    """New-protocol ProviderBackend bridging the canonical contract to Ollama.

    Mirrors the M.5.3-ratified OllamaRuntimeBackend: direct HTTP (the repo
    client does not expose Ollama's ``think`` parameter — thinking disabled for
    the thinking-capable gemma4 model), non-streaming, loud failures
    (RuntimeError -> ProviderError -> ProviderExecutionError chain). Extended
    for corpus evidence: records the FULL rendered prompt for byte-equality.
    """

    def __init__(self, endpoint: str) -> None:
        self._endpoint = endpoint
        self.calls: list[dict] = []

    @property
    def call_count(self) -> int:
        return len(self.calls)

    def capabilities(self):
        from chorais.providers.models import ProviderBackendCapabilities

        return ProviderBackendCapabilities(
            supports_streaming=False,
            metadata={"backend": "ollama-remote", "transport": "http"},
        )

    def invoke(self, request):
        from chorais.providers.models import ProviderResponse

        body = {
            "model": request.model_name,
            "prompt": request.signal.text,
            "stream": False,
            "think": False,
            "options": {
                "temperature": float(request.parameters.get("temperature", 0.0)),
                "num_predict": int(request.parameters.get("max_tokens", 512)),
            },
        }
        data = json.dumps(body).encode("utf-8")
        http_req = urllib.request.Request(
            self._endpoint, data=data, headers={"Content-Type": "application/json"}
        )
        started = time.monotonic()
        try:
            with urllib.request.urlopen(http_req, timeout=300) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
        except Exception as exc:
            self.calls.append(
                {
                    "model": request.model_name,
                    "prompt": request.signal.text,
                    "failure": f"{type(exc).__name__}: {exc}",
                }
            )
            raise RuntimeError(f"ollama provider failure: {exc}") from exc
        latency_ms = (time.monotonic() - started) * 1000.0

        text = str(payload.get("response", ""))
        self.calls.append(
            {
                "model": request.model_name,
                "prompt": request.signal.text,
                "carriage": {
                    "actor_reference": request.metadata.get("actor_reference"),
                    "actor_type": request.metadata.get("actor_type"),
                    "delegation_counter": request.metadata.get("delegation_counter"),
                    "delegation_identity": request.metadata.get("delegation_identity"),
                    "delegation_execution_id": request.metadata.get(
                        "delegation_execution_id"
                    ),
                    "delegation_stage_id": request.metadata.get("delegation_stage_id"),
                    "governance_schema_version": (
                        request.metadata.get("governance_contract") or {}
                    ).get("governance_schema_version"),
                    "metadata_keys": sorted(request.metadata.keys()),
                },
                "parameters": dict(request.parameters),
                "provider_name": request.provider_name,
                "latency_ms": round(latency_ms, 1),
                "raw_summary": {
                    "response_chars": len(text),
                    "thinking_chars": len(str(payload.get("thinking") or "")),
                    "done_reason": payload.get("done_reason"),
                    "prompt_eval_count": payload.get("prompt_eval_count"),
                    "eval_count": payload.get("eval_count"),
                },
            }
        )
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text=text,
            raw_output={
                "response": text,
                "thinking": str(payload.get("thinking") or ""),
                "done_reason": payload.get("done_reason"),
                "model": payload.get("model"),
                "done": payload.get("done"),
                "total_duration_ns": payload.get("total_duration"),
                "prompt_eval_count": payload.get("prompt_eval_count"),
                "eval_count": payload.get("eval_count"),
            },
            metadata={
                "backend": "ollama-remote",
                "transport": "http",
                "think_disabled": True,
                "latency_ms": round(latency_ms, 1),
            },
        )


# ---------------------------------------------------------------------------
# Delegated chain (mirrors the M.5.4.A harness + ratified M.5.3 wiring)
# ---------------------------------------------------------------------------


class _PersonasRegistryStub:
    # Empty personas registry -> cognition stdlib resolver fallback (AC-9 style).
    def get(self, key: str):
        return None


class _ProvidersRegistryStub:
    def __init__(self, backend) -> None:
        self._backend = backend

    def get(self, name: str):
        if name != PROVIDER:
            raise KeyError(name)
        return self._backend

    def get_capabilities(self, name: str):
        if name != PROVIDER:
            raise KeyError(name)
        return self._backend.capabilities()


class _DelegationHub:
    def __init__(self, backend) -> None:
        self.personas = _PersonasRegistryStub()
        self.providers = _ProvidersRegistryStub(backend)
        self.backend = backend

    def get_provider(self, name: str):
        raise KeyError(name)

    def get_registry(self, name: str):
        if name == "personas":
            return self.personas
        raise KeyError(name)


def _runtime_context(allowlist=None, request_id=None):
    from chord.ir.types import PersonaEffectiveIR  # noqa: F401 (parity with harness)
    from chorais.runtime.context import ExecutionContext, ProviderContext

    return ExecutionContext(
        request_id=request_id or REQUEST_ID,
        timestamp=datetime.now(timezone.utc),
        persona_id=f"{EXECUTION_ID}-persona",
        cluster_id=None,
        assembly_id=None,
        execution_id=EXECUTION_ID,
        trace_id=TRACE_ID,
        provider_context=ProviderContext(),
        metadata={
            "governanceMetadata": {
                "governanceId": "gov-m5s4b",
                "governance_schema_version": GOV_SCHEMA,
                "provider_allowlist": list(allowlist or [PROVIDER]),
            }
        },
    )


def _persona_ir(name: str, model: str):
    from chord.ir.types import (
        BooleanIR,
        ListIR,
        MapIR,
        NumberIR,
        PersonaEffectiveIR,
        StringIR,
    )

    return PersonaEffectiveIR(
        name=name,
        version="1.0.0",
        fields={"provider": StringIR(PROVIDER), "model": StringIR(model)},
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


def _executor(hub):
    from chorais.runtime.persona_executor import PersonaExecutor

    with patch(
        "chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub
    ):
        return PersonaExecutor(registry_hub=hub)


class _EnvelopeCapture:
    """Capture REAL bridge request/response envelopes per delegated crossing.

    Same technique as the ratified M.5.3 golden harness (D-7/D-8 echo evidence).
    """

    def __init__(self) -> None:
        from cognition.engine.runtime import CognitionEngineRuntime

        self._runtime = CognitionEngineRuntime
        self._original = CognitionEngineRuntime.execute_delegation
        self.requests: list[dict] = []
        self.responses: list[dict] = []
        self._active = False

    def __enter__(self) -> "_EnvelopeCapture":
        original = self._original
        capture = self

        def _spy(facade, envelope, **kwargs):
            capture.requests.append(dict(envelope))
            response = original(facade, envelope, **kwargs)
            capture.responses.append(dict(response))
            return response

        self._runtime.execute_delegation = _spy
        self._active = True
        return self

    def __exit__(self, *exc) -> None:
        self._runtime.execute_delegation = self._original
        self._active = False

    def last(self) -> tuple[dict, dict]:
        return self.requests[-1], self.responses[-1]


def _accepted_prompt(persona: str, q: int) -> str:
    return (A2_DIR / f"prompts.{q}" / persona / "prompt.txt").read_text()


def _execute_pair(persona: str, q: int, endpoint: str, model: str) -> dict:
    """One delegated crossing: persona x question against the REAL provider."""
    question = QUESTIONS[q]
    backend = OllamaCorpusBackend(endpoint)
    hub = _DelegationHub(backend)
    executor = _executor(hub)
    ctx = _runtime_context()
    with _EnvelopeCapture() as env:
        started = datetime.now(timezone.utc)
        result = executor.execute(_persona_ir(persona, model), {"query": question}, ctx)
        finished = datetime.now(timezone.utc)
    if backend.call_count != 1:
        raise AssertionError(
            f"expected exactly one delegated provider call for {persona}@Q{q}, "
            f"got {backend.call_count}"
        )
    call = backend.calls[0]
    request_env, response_env = env.last()

    accepted = _accepted_prompt(persona, q)
    executed_prompt = call["prompt"]
    payload = dict(response_env.get("payload") or {})
    replay = dict(payload.get("replay_metadata") or {})
    outputs = dict(payload.get("outputs") or {})
    provider_block = dict(outputs.get("provider") or {})

    return {
        "persona": persona,
        "question_no": q,
        "question": question,
        "model_requested": model,
        "provider_requested": PROVIDER,
        "executed_prompt": executed_prompt,
        "executed_prompt_sha256": _sha256(executed_prompt),
        "accepted_prompt_sha256": _sha256(accepted),
        "prompt_byte_equal": executed_prompt == accepted,
        "prompt_chars": len(executed_prompt),
        "carriage": call["carriage"],
        "parameters": call["parameters"],
        "provider_name": call["provider_name"],
        "latency_ms": call["latency_ms"],
        "raw_summary": call["raw_summary"],
        "delegated": result.provider_metadata.get("delegated") is True,
        "actor_echo": result.provider_metadata.get("actor_reference"),
        "requested_provider": result.provider_metadata.get("requested_provider"),
        "requested_model": result.provider_metadata.get("requested_model"),
        "safety_violations": list(result.safety_violations),
        "output": result.output,
        "output_chars": len(result.output),
        "output_empty": not result.output.strip(),
        "request_envelope_id": request_env.get("id"),
        "request_envelope_trace_hash": request_env.get("trace_hash"),
        "response_envelope_id": response_env.get("id"),
        "response_envelope_trace_hash": response_env.get("trace_hash"),
        "response_envelope_type": response_env.get("envelope_type"),
        "replay_metadata": replay,
        "bridge_provider_block": provider_block,
        "bridge_output_equals_result": str(outputs.get("output")) == result.output,
        "provider_info": dict(ctx.provider_info or {}),
        "started_utc": started.isoformat(),
        "finished_utc": finished.isoformat(),
    }


# ---------------------------------------------------------------------------
# Mode: preflight
# ---------------------------------------------------------------------------


def _mode_preflight(fh) -> int:
    endpoint, model = _env()
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model}", fh)
    _emit("", fh)
    _emit("PREFLIGHT: one delegated execution (analyst Q1) through the host path", fh)
    record = _execute_pair("analyst", 1, endpoint, model)
    checks = [
        ("delegated=True (EBA-P bridge used)", record["delegated"]),
        ("exactly one delegated provider call", True),
        ("prompt byte-equal to accepted A-2 artefact", record["prompt_byte_equal"]),
        ("output non-empty", not record["output_empty"]),
        (
            "output is not prompt echo",
            record["output"].strip() != QUESTIONS[1],
        ),
        (
            "output is not capture marker",
            not record["output"].startswith(("PROVIDER_EXECUTED::", "M5S4A_CAPTURE::", "[ollama:")),
        ),
        ("governance carriage (CR-08)", record["carriage"]["governance_schema_version"] == GOV_SCHEMA),
        ("delegation_counter == 1 (first crossing)", record["carriage"]["delegation_counter"] == 1),
        ("D-7 replay metadata present", bool(record["replay_metadata"])),
        (
            "D-7 replay echoes carriage identity",
            record["replay_metadata"].get("delegation_identity")
            == record["carriage"]["delegation_identity"],
        ),
        (
            "bridge provider block present (D-M5.3-4 shape)",
            record["bridge_provider_block"].get("provider_name") == PROVIDER,
        ),
        ("bridge output == result output", record["bridge_output_equals_result"]),
        ("no safety violations", not record["safety_violations"]),
    ]
    _emit("", fh)
    _emit("== PREFLIGHT EVIDENCE CHECKS ==", fh)
    ok = True
    for name, passed in checks:
        _emit(f"  [{'PASS' if passed else 'FAIL'}] {name}", fh)
        ok = ok and passed
    _emit("", fh)
    _emit(f"prompt chars: {record['prompt_chars']} (sha256 {record['executed_prompt_sha256'][:16]}...)", fh)
    _emit(f"latency_ms: {record['latency_ms']}", fh)
    _emit(f"raw_summary: {record['raw_summary']}", fh)
    _emit(f"provider_info: {record['provider_info']}", fh)
    _emit("", fh)
    _emit("== MODEL-MEDIATED OUTPUT (first 1200 chars) ==", fh)
    _emit(record["output"][:1200], fh)
    _emit("", fh)
    _emit(
        f"PREFLIGHT: {'PASS' if ok else 'FAIL'}",
        fh,
    )
    (CORPUS_DIR / "preflight-m54b.json").write_text(
        json.dumps({k: v for k, v in record.items() if k != "executed_prompt"}, indent=2)
    )
    return 0 if ok else 1


# ---------------------------------------------------------------------------
# Mode: dark (loud-failure scenarios — Decision 1: one behaviour)
# ---------------------------------------------------------------------------


def _run_dark(endpoint: str, model: str) -> list[dict]:
    """Three dark scenarios. Each MUST fail loudly; none may produce output."""
    results: list[dict] = []

    def _attempt(label, allowlist, persona_model, ep, expect_no_backend_call=None):
        entry: dict[str, Any] = {
            "scenario": label,
            "endpoint": ep,
            "model": persona_model,
            "allowlist": allowlist,
        }
        backend = OllamaCorpusBackend(ep)
        hub = _DelegationHub(backend)
        executor = _executor(hub)
        ctx = _runtime_context(allowlist=allowlist)
        try:
            result = executor.execute(
                _persona_ir("analyst", persona_model), {"query": QUESTIONS[1]}, ctx
            )
            entry["outcome"] = "UNEXPECTED_SUCCESS"
            entry["output_head"] = str(result.output)[:200]
        except Exception as exc:
            chain = []
            cause = exc
            while cause is not None:
                chain.append(f"{type(cause).__name__}: {cause}")
                cause = getattr(cause, "__cause__", None)
            entry["outcome"] = "LOUD_FAILURE"
            entry["exception_chain"] = chain
        entry["backend_calls"] = backend.call_count
        return entry

    # 1. Governance rejection: allowlist excludes the requested provider.
    #    Must reject BEFORE any network call (backend_calls == 0).
    results.append(
        _attempt(
            "governance_rejection",
            ["openai"],
            model,
            endpoint,
        )
    )
    # 2. Provider absence: approved host, closed port (connection refused).
    absent = re.sub(r":\d+", f":{DARK_ABSENCE_PORT}", endpoint, count=1)
    results.append(_attempt("provider_absence", [PROVIDER], model, absent))
    # 3. Model absence: reachable endpoint, model that cannot be loaded.
    results.append(_attempt("model_absence", [PROVIDER], DARK_MODEL, endpoint))
    return results


def _mode_dark(fh) -> int:
    endpoint, model = _env()
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model}", fh)
    _emit("", fh)
    _emit("DARK TESTS — delegated path must have ONE behaviour: loud failure.", fh)
    _emit("Decision 1: no infrastructure-conditional execution behaviour.", fh)
    _emit("", fh)
    results = _run_dark(endpoint, model)
    ok = True
    for entry in results:
        loud = entry["outcome"] == "LOUD_FAILURE"
        # governance rejection must reject before the backend; absence scenarios
        # reach the transport layer (backend call attempted) — that is the one
        # behaviour: the provider path is always invoked.
        if entry["scenario"] == "governance_rejection":
            ok = ok and loud and entry["backend_calls"] == 0
            extra = f" backend_calls={entry['backend_calls']} (expect 0)"
        else:
            ok = ok and loud
            extra = f" backend_calls={entry['backend_calls']}"
        _emit(f"  [{'PASS' if loud else 'FAIL'}] {entry['scenario']}{extra}", fh)
        for line in entry.get("exception_chain", []):
            _emit(f"        {line}", fh)
        if entry["outcome"] == "UNEXPECTED_SUCCESS":
            _emit(f"        !! output_head: {entry.get('output_head')}", fh)
    (CORPUS_DIR / "dark-evidence-m54b.json").write_text(
        json.dumps(results, indent=2), encoding="utf-8"
    )
    _emit("", fh)
    _emit(f"DARK TESTS: {'PASS' if ok else 'FAIL'}", fh)
    return 0 if ok else 1


# ---------------------------------------------------------------------------
# Mode: corpus (resumable)
# ---------------------------------------------------------------------------


def _load_completed() -> tuple[set, set]:
    done: set = set()
    failed: set = set()
    if JSONL.exists():
        for line in JSONL.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            key = (rec["persona"], rec["question_no"])
            if rec.get("status") == "ok":
                done.add(key)
                failed.discard(key)
            elif rec.get("status") == "failed":
                failed.add(key)
    return done, failed


def _append_jsonl(rec: dict) -> None:
    JSONL.parent.mkdir(parents=True, exist_ok=True)
    with JSONL.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, ensure_ascii=False) + "\n")


def _mode_corpus(fh) -> int:
    endpoint, model = _env()
    done, failed = _load_completed()
    pending = [
        (p, q) for q in Q_NUMS for p in PERSONAS if (p, q) not in done
    ]
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model}", fh)
    _emit(f"pairs total: {len(PERSONAS) * len(Q_NUMS)}  done: {len(done)}  "
          f"previously failed: {len(failed)}  pending: {len(pending)}", fh)
    if failed:
        _emit(f"resuming: previously failed pairs will be re-executed with explicit logging "
              f"(continuation, not silent retry): {sorted(failed)}", fh)
    _emit("", fh)

    # Immutable-corpus rule: completed successful pairs are never re-executed.
    for idx, (persona, q) in enumerate(pending, 1):
        tag = f"[{idx}/{len(pending)}] {persona}@Q{q}"
        try:
            record = _execute_pair(persona, q, endpoint, model)
            out_dir = CORPUS_DIR / f"outputs.{q}" / persona
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "prompt.txt").write_text(record["executed_prompt"], encoding="utf-8")
            (out_dir / "response.txt").write_text(record["output"], encoding="utf-8")
            slim = {k: v for k, v in record.items() if k != "executed_prompt"}
            slim["status"] = "ok"
            _append_jsonl(slim)
            flags = []
            if not record["prompt_byte_equal"]:
                flags.append("INTEGRITY-MISMATCH")
            if record["output_empty"]:
                flags.append("EMPTY-OUTPUT")
            if record["raw_summary"].get("done_reason") == "length":
                flags.append("TRUNCATED")
            _emit(f"{tag} OK  latency={record['latency_ms']}ms  "
                  f"out_chars={record['output_chars']}  "
                  f"done_reason={record['raw_summary'].get('done_reason')}  "
                  f"{' '.join(flags)}", fh)
        except Exception as exc:
            chain = []
            cause = exc
            while cause is not None:
                chain.append(f"{type(cause).__name__}: {cause}")
                cause = getattr(cause, "__cause__", None)
            _append_jsonl(
                {
                    "status": "failed",
                    "persona": persona,
                    "question_no": q,
                    "failure_utc": datetime.now(timezone.utc).isoformat(),
                    "exception_chain": chain,
                }
            )
            _emit(f"{tag} FAILED (recorded, not suppressed)", fh)
            for line in chain:
                _emit(f"        {line}", fh)

    done, failed = _load_completed()
    _emit("", fh)
    _emit(f"CORPUS RUN COMPLETE: ok={len(done)} failed={len(failed)} "
          f"total={len(done) + len(failed)}", fh)
    return 0 if not failed and len(done) == len(PERSONAS) * len(Q_NUMS) else 1


# ---------------------------------------------------------------------------
# Mode: analyse
# ---------------------------------------------------------------------------


def _section_json(section: str) -> str:
    """Strip prose to the first '{' and balance braces (m5s4a2 methodology)."""
    start = section.find("{")
    if start == -1:
        raise ValueError("no JSON object in section")
    depth = 0
    for i in range(start, len(section)):
        if section[i] == "{":
            depth += 1
        elif section[i] == "}":
            depth -= 1
            if depth == 0:
                return section[start : i + 1]
    raise ValueError("unbalanced JSON in section")


def _accepted_io_contract(persona: str, q: int) -> dict:
    text = _accepted_prompt(persona, q)
    sections: dict[str, str] = {}
    for header in SECTION_HEADERS:
        start = text.find(header)
        if start == -1:
            continue
        after = text[start + len(header) :]
        ends = [after.find(h) for h in SECTION_HEADERS if after.find(h) != -1]
        body = after[: min(ends)] if ends else after
        sections[header] = body
    if "IO CONTRACT:" not in sections:
        return {}
    try:
        return json.loads(_section_json(sections["IO CONTRACT:"])).get(
            "output_contract", {}
        )
    except Exception:
        return {}


def _realised_state(persona: str, q: int) -> dict:
    text = _accepted_prompt(persona, q)
    sections: dict[str, str] = {}
    for header in SECTION_HEADERS:
        start = text.find(header)
        if start == -1:
            continue
        after = text[start + len(header) :]
        ends = [after.find(h) for h in SECTION_HEADERS if after.find(h) != -1]
        body = after[: min(ends)] if ends else after
        sections[header] = body
    out = {"active_modes": [], "effective_weight_keys": []}
    if "REALISED EXECUTION STATE:" in sections:
        try:
            realised = json.loads(_section_json(sections["REALISED EXECUTION STATE:"]))
            out["active_modes"] = list(
                (realised.get("behaviour_state") or {}).get("active_modes") or []
            )
            out["effective_weight_keys"] = list(
                (realised.get("effective_weights") or {}).keys()
            )
        except Exception:
            pass
    return out


def _field_variants(field: str) -> list[str]:
    base = field.lower()
    spaced = base.replace("_", " ")
    return [base, spaced, base.replace("_", "-"), spaced.title()]


def _classify_field(response: str, field: str, declared_type: str, labels=None) -> dict:
    """Observational conformance classification (ruling C-2 — never enforced).

    present : field is identifiable with an associated value (JSON key with a
              non-empty value, or ``field`` followed by a separator whose
              association window — up to the next field label — is non-empty,
              including multi-line list/object values).
    partial : field is mentioned but no clear value association is visible.
    absent  : field not identifiable in the response.
    """
    low = response.lower()
    variants = _field_variants(field)
    other_labels = [f for f in (labels or []) if f != field]
    evidence = ""

    # 1. JSON-object detection (fenced or bare).
    for match in re.finditer(r"\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}", response, re.S):
        try:
            obj = json.loads(match.group(0))
        except Exception:
            continue
        if isinstance(obj, dict):
            for key in obj:
                if key.lower().replace("-", "_") == field.lower():
                    value = obj[key]
                    filled = value not in (None, "", [], {})
                    return {
                        "field": field,
                        "classification": "present" if filled else "partial",
                        "via": "json",
                        "evidence": f'"{key}": {json.dumps(value)[:80]}',
                    }

    # 2. separator-based association: field <sep> value. The association
    #    window extends past the separator until the next field label or a
    #    600-char cap — multi-line list/object values count as present.
    def _window_value(sep_end: int) -> str:
        ends = []
        for other in other_labels:
            for other_variant in _field_variants(other):
                idx = low.find(other_variant, sep_end)
                if idx != -1:
                    ends.append(idx)
        window_end = min(min(ends, default=sep_end + 600), sep_end + 600)
        value = low[sep_end:window_end]
        return value.strip(" \t\n\r*:|-`)\"'[")

    for variant in variants:
        # Responses commonly render labels with markdown emphasis
        # (``**field**:``) — allow emphasis/whitespace between label and value.
        for match in re.finditer(
            re.escape(variant) + r"[\s*`]*[:=]\s*", low
        ):
            value = _window_value(match.end())
            if value:
                start = max(0, match.start() - 20)
                return {
                    "field": field,
                    "classification": "present",
                    "via": "separator",
                    "evidence": response[start : match.end() + 80].replace("\n", " ")[
                        :120
                    ],
                }

    # 3. bare mention (word-boundary) without a value association
    for variant in variants:
        match = re.search(r"\b" + re.escape(variant) + r"\b", low)
        if match:
            start = max(0, match.start() - 60)
            return {
                "field": field,
                "classification": "partial",
                "via": "mention",
                "evidence": response[start : match.end() + 60].replace("\n", " ")[:120],
            }

    return {"field": field, "classification": "absent", "via": None, "evidence": ""}


def _tokens(text: str) -> set:
    return {
        t
        for t in re.findall(r"[a-z0-9_]+", text.lower())
        if t not in STOPWORDS and len(t) > 1
    }


def _jaccard(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def _mode_analyse(fh) -> int:
    done, failed = _load_completed()
    ok_records = []
    fail_records = []
    if JSONL.exists():
        for line in JSONL.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            (ok_records if rec.get("status") == "ok" else fail_records).append(rec)
    ok_records.sort(key=lambda r: (r["question_no"], r["persona"]))
    by_pair = {(r["persona"], r["question_no"]): r for r in ok_records}

    matrix_a2 = json.loads(MATRIX_A2.read_text())
    declared = {
        (p["persona"], p["question_no"]): p.get("output_fields_declared") or []
        for p in matrix_a2["pairs"]
    }

    total = len(PERSONAS) * len(Q_NUMS)
    _emit(f"corpus: ok={len(ok_records)} failed={len(fail_records)} "
          f"total={total}", fh)
    _emit("", fh)

    # ---- integrity -----------------------------------------------------
    integrity_ok = [r for r in ok_records if r["prompt_byte_equal"]]
    integrity_bad = [r for r in ok_records if not r["prompt_byte_equal"]]
    _emit(f"prompt byte-equality vs accepted A-2: {len(integrity_ok)}/{len(ok_records)}", fh)
    for r in integrity_bad:
        _emit(f"  MISMATCH {r['persona']}@Q{r['question_no']} "
              f"executed={r['executed_prompt_sha256'][:12]} "
              f"accepted={r['accepted_prompt_sha256'][:12]}", fh)
    _emit("", fh)

    # ---- conformance (observational) ------------------------------------
    conformance_rows = []
    for r in ok_records:
        io = _accepted_io_contract(r["persona"], r["question_no"])
        fields_meta = io.get("fields") or {}
        fields = declared.get((r["persona"], r["question_no"])) or list(fields_meta)
        for field in fields:
            declared_type = (fields_meta.get(field) or {}).get("declared_type", "")
            classification = _classify_field(
                r["output"], field, declared_type, labels=fields
            )
            conformance_rows.append(
                {
                    "persona": r["persona"],
                    "question_no": r["question_no"],
                    "field": field,
                    "declared_type": declared_type,
                    **classification,
                }
            )
    conf_counts: dict[str, int] = {"present": 0, "partial": 0, "absent": 0}
    for row in conformance_rows:
        conf_counts[row["classification"]] += 1
    per_field: dict[tuple, list] = {}
    for row in conformance_rows:
        per_field.setdefault((row["persona"], row["field"]), []).append(
            row["classification"]
        )
    field_rates = {
        f"{persona}.{field}": {
            "present": vals.count("present"),
            "partial": vals.count("partial"),
            "absent": vals.count("absent"),
            "n": len(vals),
            "present_rate": round(vals.count("present") / len(vals), 3),
        }
        for (persona, field), vals in sorted(per_field.items())
    }
    _emit(f"conformance (observational): present={conf_counts['present']} "
          f"partial={conf_counts['partial']} absent={conf_counts['absent']} "
          f"of {len(conformance_rows)} field observations", fh)
    _emit("", fh)

    # ---- differentiation -------------------------------------------------
    tokens_by_pair = {
        (r["persona"], r["question_no"]): _tokens(r["output"]) for r in ok_records
    }
    per_question_pairs = {}
    for q in Q_NUMS:
        present = [p for p in PERSONAS if (p, q) in tokens_by_pair]
        sims = []
        for i, a in enumerate(present):
            for b in present[i + 1 :]:
                sim = _jaccard(tokens_by_pair[(a, q)], tokens_by_pair[(b, q)])
                sims.append({"a": a, "b": b, "similarity": round(sim, 4)})
        sims.sort(key=lambda s: -s["similarity"])
        per_question_pairs[q] = sims
    # persona-level distinctiveness: mean similarity to every other persona
    persona_sims: dict[str, list] = {p: [] for p in PERSONAS}
    all_pair_sims: dict[tuple, list] = {}
    for q, sims in per_question_pairs.items():
        for s in sims:
            persona_sims[s["a"]].append(s["similarity"])
            persona_sims[s["b"]].append(s["similarity"])
            all_pair_sims.setdefault(tuple(sorted((s["a"], s["b"]))), []).append(
                s["similarity"]
            )
    distinctiveness = {
        p: {
            "mean_similarity": round(statistics.fmean(v), 4) if v else None,
            "distinctiveness": round(1 - statistics.fmean(v), 4) if v else None,
            "n": len(v),
        }
        for p, v in persona_sims.items()
    }
    pair_means = {
        f"{a} ~ {b}": {
            "mean_similarity": round(statistics.fmean(v), 4),
            "n": len(v),
        }
        for (a, b), v in all_pair_sims.items()
    }
    collision_pairs = sorted(
        ((k, v) for k, v in pair_means.items() if v["mean_similarity"] >= 0.5),
        key=lambda kv: -kv[1]["mean_similarity"],
    )
    top_pairs = sorted(
        pair_means.items(), key=lambda kv: -kv[1]["mean_similarity"]
    )[:10]
    bottom_pairs = sorted(
        pair_means.items(), key=lambda kv: kv[1]["mean_similarity"]
    )[:10]
    _emit("differentiation: most similar pairs (potential collisions):", fh)
    for k, v in top_pairs[:5]:
        _emit(f"  {k}: mean_similarity={v['mean_similarity']}", fh)
    _emit("differentiation: least similar pairs (strongest differentiation):", fh)
    for k, v in bottom_pairs[:5]:
        _emit(f"  {k}: mean_similarity={v['mean_similarity']}", fh)
    _emit("", fh)

    # ---- realised-state review (lexical evidence) ------------------------
    realised_rows = []
    for r in ok_records:
        state = _realised_state(r["persona"], r["question_no"])
        low = r["output"].lower()
        hits = {
            "active_modes": [
                m
                for m in state["active_modes"]
                if m.lower().replace("_", " ") in low
                or m.lower() in low
            ],
            "effective_weight_keys": [
                k
                for k in state["effective_weight_keys"]
                if k.lower().replace("_", " ") in low or k.lower() in low
            ],
            "mentions_weights": "weight" in low,
            "mentions_triggered": "trigger" in low,
            "mentions_memory": "memory" in low,
        }
        realised_rows.append({"persona": r["persona"], "question_no": r["question_no"], **hits})
    mode_hit_n = sum(len(row["active_modes"]) for row in realised_rows)
    mode_obs_n = sum(len(_realised_state(r["persona"], r["question_no"])["active_modes"]) for r in ok_records)
    weight_hit_n = sum(len(row["effective_weight_keys"]) for row in realised_rows)
    weight_obs_n = sum(len(_realised_state(r["persona"], r["question_no"])["effective_weight_keys"]) for r in ok_records)
    mentions_weights = sum(1 for row in realised_rows if row["mentions_weights"])
    _emit(f"realised-state lexical evidence: mode tokens in outputs "
          f"{mode_hit_n}/{mode_obs_n} observed; weight-key tokens "
          f"{weight_hit_n}/{weight_obs_n}; responses mentioning weights "
          f"{mentions_weights}/{len(ok_records)}", fh)
    _emit("", fh)

    # ---- statistics -------------------------------------------------------
    latencies = [r["latency_ms"] for r in ok_records]
    out_chars = [r["output_chars"] for r in ok_records]
    prompt_chars = [r["prompt_chars"] for r in ok_records]
    eval_counts = [
        r["raw_summary"]["eval_count"]
        for r in ok_records
        if r["raw_summary"].get("eval_count") is not None
    ]
    prompt_eval_counts = [
        r["raw_summary"]["prompt_eval_count"]
        for r in ok_records
        if r["raw_summary"].get("prompt_eval_count") is not None
    ]
    done_reasons: dict[str, int] = {}
    for r in ok_records:
        reason = str(r["raw_summary"].get("done_reason"))
        done_reasons[reason] = done_reasons.get(reason, 0) + 1
    truncated = done_reasons.get("length", 0)

    def _stats(values):
        if not values:
            return None
        return {
            "n": len(values),
            "min": round(min(values), 1),
            "median": round(statistics.median(values), 1),
            "mean": round(statistics.fmean(values), 1),
            "max": round(max(values), 1),
        }

    stats = {
        "pairs_ok": len(ok_records),
        "pairs_failed": len(fail_records),
        "pairs_total": total,
        "prompt_byte_equal": len(integrity_ok),
        "integrity_mismatches": len(integrity_bad),
        "empty_outputs": sum(1 for r in ok_records if r["output_empty"]),
        "latency_ms": _stats(latencies),
        "output_chars": _stats(out_chars),
        "prompt_chars": _stats(prompt_chars),
        "eval_count": _stats(eval_counts),
        "prompt_eval_count": _stats(prompt_eval_counts),
        "done_reasons": done_reasons,
        "truncated_responses": truncated,
        "conformance_totals": conf_counts,
        "distinctiveness": distinctiveness,
        "pair_similarity_top10": [
            {"pair": k, **v} for k, v in top_pairs
        ],
        "pair_similarity_bottom10": [
            {"pair": k, **v} for k, v in bottom_pairs
        ],
        "collision_pairs_ge_0_5": [{"pair": k, **v} for k, v in collision_pairs],
    }
    _emit(f"latency_ms: {stats['latency_ms']}", fh)
    _emit(f"output_chars: {stats['output_chars']}", fh)
    _emit(f"done_reasons: {done_reasons}  truncated={truncated}", fh)
    _emit("", fh)

    # ---- failures ----------------------------------------------------------
    failure_report = {
        "failed_pairs": fail_records,
        "integrity_mismatches": [
            {
                "persona": r["persona"],
                "question_no": r["question_no"],
                "executed_prompt_sha256": r["executed_prompt_sha256"],
                "accepted_prompt_sha256": r["accepted_prompt_sha256"],
            }
            for r in integrity_bad
        ],
        "empty_outputs": [
            {"persona": r["persona"], "question_no": r["question_no"]}
            for r in ok_records
            if r["output_empty"]
        ],
        "dark_tests": _dark_json(),
    }
    _emit(f"failures: failed_pairs={len(fail_records)} "
          f"integrity_mismatches={len(integrity_bad)} "
          f"empty_outputs={len(failure_report['empty_outputs'])}", fh)

    # ---- persist artefacts ---------------------------------------------------
    conformance_md = _conformance_md(conformance_rows, field_rates, conf_counts)
    diff_md = _differentiation_md(distinctiveness, top_pairs, bottom_pairs,
                                  collision_pairs, per_question_pairs)
    realised_md = _realised_md(realised_rows)
    stats_md = _stats_md(stats)
    fail_md = _failure_md(failure_report)
    matrix_md = _matrix_md(ok_records, fail_records, total)

    artefacts = {
        "conformance-m54b.json": conformance_rows,
        "differentiation-m54b.json": {
            "distinctiveness": distinctiveness,
            "pair_means": pair_means,
            "per_question_top5": {
                str(q): sims[:5] for q, sims in per_question_pairs.items()
            },
        },
        "realised-state-m54b.json": realised_rows,
        "statistics-m54b.json": stats,
        "failure-analysis-m54b.json": failure_report,
    }
    for name, payload in artefacts.items():
        (CORPUS_DIR / name).write_text(json.dumps(payload, indent=2), encoding="utf-8")
    for name, text in {
        "conformance-m54b.md": conformance_md,
        "differentiation-m54b.md": diff_md,
        "realised-state-m54b.md": realised_md,
        "statistics-m54b.md": stats_md,
        "failure-analysis-m54b.md": fail_md,
        "matrix-m54b.md": matrix_md,
    }.items():
        (CORPUS_DIR / name).write_text(text, encoding="utf-8")

    aggregate = {
        "tranche": "M.5.4.B",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "provider": PROVIDER,
        "model_env": os.environ.get("OLLAMA_MODEL", ""),
        "corpus_source": "materialisations-a2 (accepted M.5.4.A-2 baseline)",
        "stats": stats,
        "field_rates": field_rates,
        "failures": failure_report,
    }
    (CORPUS_DIR / "corpus-m54b.json").write_text(
        json.dumps(aggregate, indent=2), encoding="utf-8"
    )
    _emit("artefacts written (conformance/differentiation/realised-state/"
          "statistics/failure/matrix + corpus-m54b.json)", fh)
    return 0


def _dark_json() -> Any:
    path = CORPUS_DIR / "dark-evidence-m54b.json"
    return json.loads(path.read_text()) if path.exists() else None


# ---------------------------------------------------------------------------
# markdown renderers
# ---------------------------------------------------------------------------


def _conformance_md(rows, field_rates, counts) -> str:
    lines = [
        "# M.5.4.B Output Conformance (Observational)",
        "",
        "Ruling C-2 / R-2: conformance is observed, never enforced. No output",
        "was rejected, re-prompted, or repaired.",
        "",
        f"- observations: {len(rows)}",
        f"- present: {counts['present']}  partial: {counts['partial']}  "
        f"absent: {counts['absent']}",
        "",
        "## Per-persona/field rates",
        "",
        "| persona.field | present | partial | absent | n | present_rate |",
        "|---|---|---|---|---|---|",
    ]
    for key, v in field_rates.items():
        lines.append(
            f"| {key} | {v['present']} | {v['partial']} | {v['absent']} | "
            f"{v['n']} | {v['present_rate']} |"
        )
    lines += [
        "",
        "## Directive-highlighted fields",
        "",
    ]
    for want in (
        "historian.precedents_used",
        "ethicist.ethical_score",
        "devils_advocate.adversarial_notes",
        "creative.confidence",
        "creative.dissent",
    ):
        v = field_rates.get(want)
        lines.append(f"- {want}: {v}")
    lines += [
        "",
        "## Evidence snippets (first observation per classification)",
        "",
    ]
    seen = set()
    for row in rows:
        if row["classification"] in seen or not row["evidence"]:
            continue
        seen.add(row["classification"])
        lines.append(
            f"- {row['classification']} ({row['persona']}@Q{row['question_no']} "
            f"`{row['field']}` via {row['via']}): {row['evidence'][:110]}"
        )
    return "\n".join(lines) + "\n"


def _differentiation_md(distinctiveness, top, bottom, collisions, per_question) -> str:
    lines = [
        "# M.5.4.B Persona Differentiation (lexical, evidence-only)",
        "",
        "Token-set Jaccard similarity on lowercased word tokens (stopwords",
        "removed). Record-only: no ranking judgment, no redesign proposal.",
        "",
        "## Persona distinctiveness (1 - mean pairwise similarity)",
        "",
        "| persona | mean_similarity | distinctiveness | n |",
        "|---|---|---|---|",
    ]
    for p, v in sorted(distinctiveness.items(), key=lambda kv: -kv[1]["distinctiveness"]):
        lines.append(f"| {p} | {v['mean_similarity']} | {v['distinctiveness']} | {v['n']} |")
    lines += ["", "## Most similar persona pairs (potential collisions)", ""]
    for k, v in top:
        lines.append(f"- {k}: mean_similarity={v['mean_similarity']} (n={v['n']})")
    lines += ["", "## Least similar persona pairs (strongest differentiation)", ""]
    for k, v in bottom:
        lines.append(f"- {k}: mean_similarity={v['mean_similarity']} (n={v['n']})")
    lines += [
        "",
        f"## Pairs at or above 0.5 mean similarity (collision candidates): {len(collisions)}",
        "",
    ]
    for k, v in collisions:
        lines.append(f"- {k}: {v['mean_similarity']}")
    lines += ["", "## Per-question most-similar pairs", ""]
    for q in sorted(per_question):
        sims = per_question[q][:3]
        joined = "; ".join(f"{s['a']}~{s['b']}={s['similarity']}" for s in sims)
        lines.append(f"- Q{q}: {joined}")
    return "\n".join(lines) + "\n"


def _realised_md(rows) -> str:
    mode_rows = sum(1 for r in rows if r["active_modes"])
    weight_rows = sum(1 for r in rows if r["effective_weight_keys"])
    lines = [
        "# M.5.4.B Realised-State Review (lexical evidence, record-only)",
        "",
        "Whether A-2 realised-state content (active behaviour modes, effective",
        "weights, memory surfaces) surfaces lexically in model outputs.",
        "",
        f"- responses observed: {len(rows)}",
        f"- responses lexicalising >=1 declared active mode: {mode_rows}",
        f"- responses lexicalising >=1 effective weight key: {weight_rows}",
        f"- responses mentioning 'weight': "
        f"{sum(1 for r in rows if r['mentions_weights'])}",
        f"- responses mentioning 'trigger': "
        f"{sum(1 for r in rows if r['mentions_triggered'])}",
        f"- responses mentioning 'memory': "
        f"{sum(1 for r in rows if r['mentions_memory'])}",
        "",
        "Note: lexical presence is weak evidence of realised-state influence;",
        "recorded for M.5.4.C consideration only.",
    ]
    return "\n".join(lines) + "\n"


def _stats_md(stats) -> str:
    lines = [
        "# M.5.4.B Corpus Statistics",
        "",
        f"- pairs ok: {stats['pairs_ok']} / {stats['pairs_total']} "
        f"(failed: {stats['pairs_failed']})",
        f"- prompt byte-equality vs accepted A-2: {stats['prompt_byte_equal']}",
        f"- integrity mismatches: {stats['integrity_mismatches']}",
        f"- empty outputs: {stats['empty_outputs']}",
        f"- latency_ms: {stats['latency_ms']}",
        f"- output_chars: {stats['output_chars']}",
        f"- prompt_chars: {stats['prompt_chars']}",
        f"- eval_count: {stats['eval_count']}",
        f"- prompt_eval_count: {stats['prompt_eval_count']}",
        f"- done_reasons: {stats['done_reasons']}",
        f"- truncated responses (done_reason=length): "
        f"{stats['truncated_responses']}",
        f"- conformance totals: {stats['conformance_totals']}",
        "",
        "Note: truncation is recorded, never repaired (no token budget work",
        "was authorised).",
    ]
    return "\n".join(lines) + "\n"


def _failure_md(report) -> str:
    lines = [
        "# M.5.4.B Failure Analysis",
        "",
        f"- failed pairs (recorded, not suppressed): {len(report['failed_pairs'])}",
        f"- integrity mismatches: {len(report['integrity_mismatches'])}",
        f"- empty outputs: {len(report['empty_outputs'])}",
        "",
        "## Dark tests (loud-failure requirement, Decision 1)",
        "",
    ]
    for entry in report.get("dark_tests") or []:
        lines.append(
            f"- {entry['scenario']}: {entry['outcome']} "
            f"(backend_calls={entry['backend_calls']})"
        )
        for line in entry.get("exception_chain", []):
            lines.append(f"    - {line}")
    for rec in report["failed_pairs"]:
        lines.append(
            f"- FAILED {rec['persona']}@Q{rec['question_no']}: "
            f"{rec.get('exception_chain')}"
        )
    for rec in report["integrity_mismatches"]:
        lines.append(
            f"- MISMATCH {rec['persona']}@Q{rec['question_no']}: "
            f"executed {rec['executed_prompt_sha256'][:12]} != accepted "
            f"{rec['accepted_prompt_sha256'][:12]}"
        )
    return "\n".join(lines) + "\n"


def _matrix_md(ok_records, fail_records, total) -> str:
    by_pair = {(r["persona"], r["question_no"]): r for r in ok_records}
    failed = {(r["persona"], r["question_no"]) for r in fail_records}
    lines = [
        "# M.5.4.B Execution Matrix",
        "",
        f"{len(ok_records)} executed / {len(failed)} failed / {total} total.",
        "Cell: latency ms | output chars | done_reason | flags.",
        "",
        "| persona | " + " | ".join(f"Q{q}" for q in Q_NUMS) + " |",
        "|---|" + "---|" * len(Q_NUMS),
    ]
    for persona in PERSONAS:
        cells = []
        for q in Q_NUMS:
            r = by_pair.get((persona, q))
            if r is None:
                cells.append("FAILED" if (persona, q) in failed else "MISSING")
                continue
            flags = []
            if not r["prompt_byte_equal"]:
                flags.append("!integrity")
            if r["output_empty"]:
                flags.append("!empty")
            if r["raw_summary"].get("done_reason") == "length":
                flags.append("!trunc")
            cells.append(
                f"{r['latency_ms']} | {r['output_chars']} | "
                f"{r['raw_summary'].get('done_reason')} | {' '.join(flags) or '-'}"
            )
        lines.append(f"| {persona} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# entry point
# ---------------------------------------------------------------------------


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "preflight"
    transcript = RESULTS / f"m5s4b-provider-corpus.{mode}.txt"
    CORPUS_DIR.mkdir(parents=True, exist_ok=True)
    append = mode == "corpus" and JSONL.exists()
    with open(__file__, "r", encoding="utf-8") as src, open(
        transcript, "a" if append else "w", encoding="utf-8"
    ) as fh:
        if not append:
            fh.write(f"M.5.4.B PROVIDER EXECUTION CORPUS — mode: {mode}\n")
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
            if mode == "preflight":
                return _mode_preflight(fh)
            if mode == "dark":
                return _mode_dark(fh)
            if mode == "corpus":
                return _mode_corpus(fh)
            if mode == "analyse":
                return _mode_analyse(fh)
            _emit(f"unknown mode: {mode}", fh)
            return 2
        except SystemExit as exc:
            _emit(str(exc), fh)
            return 2
        except Exception:
            _emit("UNEXPECTED FAILURE (loud, recorded):", fh)
            _emit(traceback.format_exc(), fh)
            return 1


if __name__ == "__main__":
    raise SystemExit(main())