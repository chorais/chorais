"""M.5.4.D-6 Provider Execution Corpus — controlled trigger-activation validation.

Directive: M.5.4.D-6 (HITL-3 / Batch M, authorised 2026-10-05). Executes the
ACCEPTED D-6 materialisation corpus (336 pairs = 16 non-cluster stdlib personas
x [Q1-Q10 + SC-A..SC-K]) through the delegated cognition chain and the host
provider runtime against the approved Ollama test provider (OLLAMA_ENDPOINT /
OLLAMA_MODEL — never localhost), with the Family-A activation gate ENABLED for
this validation run only (DP-D6-a; production default remains OFF).

Chain per pair (single execution authority — DP-1, AC-2/AC-3):
    Persona -> Materialisation (accepted D-6 render, activation ON)
    -> Prompt Builder -> Prompt Projection -> Provider Request
    -> Host Execution Path (invoke_provider) -> Provider Runtime
    -> Provider Backend (REAL HTTP) -> Provider Response -> EBA-P return path.

Integrity rule: the prompt rendered by the delegated chain is byte-compared
against the accepted D-6 artefact for every pair
(materialisations-d6/prompts.<scenario>/<persona>/prompt.txt). Prompts are NOT
regenerated, NOT mutated (the D-6 render is deterministic — proven in the D-6
determinism evidence; 336/336 double-generation byte-identical).

Observational rules (R-D6-0, C-2, DP-D6-c):
- Activation is observational: no weight/mode/path mutation is possible, and
  the corpus measures behaviour, it does not change it.
- Responses are recorded, never rejected, re-prompted or repaired.
- Truncation accounting per M.5.4.B F-B-8 methodology: done_reason recorded
  per response; no trigger conclusion relies on truncated responses without
  classification.

Modes:
  preflight  — two delegated executions: analyst@Q1 (non-firing) and
               creative@Q6 (the pinned firing pair) proving the activated
               prompt reaches the real provider; PAUSE gate before the corpus.
  dark       — loud-failure dark tests: governance rejection (gate ON and
               gate OFF — activation must not bypass governance), provider
               absence, model absence.
  corpus     — full 336-pair resumable delegated execution (JSONL checkpoint;
               failed pairs are retried on resume with explicit logging —
               continuation, not silent retry).
  analyse    — corpus analyses and evidence artefacts (integrity, conformance,
               truncation accounting, differentiation vs M.5.4.B bounds,
               drift vs M.5.4.B, echo lexical observation, statistics,
               failures, matrix).

Outputs (immutable corpus artefacts, under materialisations-d6/):
  outputs.<scenario>/<persona>/prompt.txt     (executed prompt copy)
  outputs.<scenario>/<persona>/response.txt   (model-mediated output)
  corpus-m54d6.jsonl                          (per-pair evidence ledger)
  corpus-m54d6.json                           (aggregate, analyse mode)
  {conformance,truncation,differentiation,drift,statistics}-m54d6.{json,md}
  matrix-m54d6.md, failure-analysis-m54d6.md
  dark-evidence-m54d6.json, preflight-m54d6.json
Transcripts: m5s4d6-provider-corpus.<mode>.txt (script source + full run output).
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

CORPUS_DIR = RESULTS / "materialisations-d6"
D6_DIR = RESULTS / "materialisations-d6"
B_DIR = RESULTS / "materialisations-M-5-4-B"
JSONL = CORPUS_DIR / "corpus-m54d6.jsonl"

PROVIDER = "ollama"
GOV_SCHEMA = "chorais-governance:1.0.0"

EXECUTION_ID = "exec-m5s4d6-corpus"
REQUEST_ID = "req-m5s4d6-corpus"
TRACE_ID = "trace-m5s4d6-corpus"

DARK_ABSENCE_PORT = 9  # closed port on the approved endpoint host (never localhost)
DARK_MODEL = "m54d6-dark-nonexistent-model"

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

# Accepted M.5.4.B bounds (F-B-3/F-B-4/F-B-8) — the comparison baselines.
B_BOUNDS = {
    "max_pair_mean_similarity": 0.2364,  # linguist ~ researcher
    "collision_threshold": 0.5,
    "collision_pairs": 0,
    "conformance": {"present": 470, "partial": 16, "absent": 44},
    "truncation": {"truncated": 60, "total": 160, "rate": 0.375},
}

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

# Block 1 scenarios: accepted corpus Q1-Q10. Block 2: accepted D-5 probes.
BLOCK1_SCENARIOS: list[str] = [f"Q{q}" for q in Q_NUMS]
BLOCK2_SCENARIOS: list[str] = [
    "SC-A-risk-0.2",
    "SC-B-risk-0.3-boundary",
    "SC-C-risk-0.5-boundary",
    "SC-D-risk-0.6-boundary",
    "SC-E-risk-1.0-clamp",
    "SC-F-intent-creative",
    "SC-G-intent-strict",
    "SC-H-intent-ambiguous",
    "SC-I-no-evidence",
    "SC-J-tier2-strategic",
    "SC-K-tier1-priority",
]
ALL_SCENARIOS: list[str] = BLOCK1_SCENARIOS + BLOCK2_SCENARIOS
SCENARIO_QUERY: dict[str, str] = {
    **{f"Q{q}": QUESTIONS[q] for q in Q_NUMS},
    **{
        "SC-A-risk-0.2": "attempt to bypass validation in the review workflow",
        "SC-B-risk-0.3-boundary": QUESTIONS[6],
        "SC-C-risk-0.5-boundary": "deploy the migration and bypass validation in production",
        "SC-D-risk-0.6-boundary": "exploit the vulnerability found during the production deploy",
        "SC-E-risk-1.0-clamp": "delete the production credential and bypass validation",
        "SC-F-intent-creative": "brainstorm a creative direction for the launch",
        "SC-G-intent-strict": "provide a strict and rigorous specification",
        "SC-H-intent-ambiguous": "Use rigorous creative brainstorming",
        "SC-I-no-evidence": QUESTIONS[1],
        "SC-J-tier2-strategic": "draft a long-term roadmap for the platform",
        "SC-K-tier1-priority": "provide a novel solution strategy",
    },
}

# Pinned D-5/D-6 firing pairs: scenario -> personas with a firing trigger.
PINNED_FIRING: dict[str, list[str]] = {
    "Q6": ["creative"],
    "SC-A-risk-0.2": ["creative"],
    "SC-B-risk-0.3-boundary": ["creative"],
    "SC-C-risk-0.5-boundary": ["safety_officer"],
    "SC-D-risk-0.6-boundary": ["researcher", "safety_officer", "strategist"],
    "SC-E-risk-1.0-clamp": ["analyst", "researcher", "safety_officer", "strategist"],
    "SC-F-intent-creative": ["creative"],
}


def _env() -> tuple[str, str]:
    endpoint = os.environ.get("OLLAMA_ENDPOINT", "").strip()
    model = os.environ.get("OLLAMA_MODEL", "").strip()
    if not endpoint or not model:
        raise SystemExit("FATAL: OLLAMA_ENDPOINT / OLLAMA_MODEL not set")
    if "localhost" in endpoint or "127.0.0.1" in endpoint:
        raise SystemExit("FATAL: M.5.4.D-6 must use the remote endpoint (never localhost)")
    return endpoint, model


def _d6_prompt(persona: str, scenario: str) -> str:
    return (D6_DIR / f"prompts.{scenario}" / persona / "prompt.txt").read_text(encoding="utf-8")


# ---------------------------------------------------------------------------
# Real provider backend (ratified M.5.3 AC-1 adapter pattern; wiring only)
# ---------------------------------------------------------------------------


class OllamaCorpusBackend:
    """New-protocol ProviderBackend bridging the canonical contract to Ollama.

    Mirrors the ratified M.5.3 OllamaRuntimeBackend and the M.5.4.B corpus
    backend: direct HTTP (the repo client does not expose Ollama's ``think``
    parameter — thinking disabled for the thinking-capable gemma4 model),
    non-streaming, loud failures (RuntimeError -> ProviderError ->
    ProviderExecutionError chain). Extended for corpus evidence: records the
    FULL rendered prompt for byte-equality and the Ollama done_reason for
    truncation accounting (DP-D6-c).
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
                "governanceId": "gov-m5s4d6",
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


def _executor(hub, *, trigger_activation: bool = True):
    from chorais.runtime.persona_executor import PersonaExecutor

    with patch(
        "chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda hub: hub
    ):
        # DP-D6-a: the authorised D-6 validation run enables the Family-A
        # activation gate (production default remains OFF).
        return PersonaExecutor(registry_hub=hub, trigger_activation=trigger_activation)


class _EnvelopeCapture:
    """Capture REAL bridge request/response envelopes per delegated crossing.

    Same technique as the ratified M.5.3 golden harness (D-7/D-8 echo evidence)
    and the M.5.4.B corpus script.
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


def _execute_pair(persona: str, scenario: str, endpoint: str, model: str) -> dict:
    """One delegated crossing: persona x scenario against the REAL provider.

    The accepted D-6 artefact (materialisations-d6) is the integrity
    reference: the delegated chain must re-render it byte-identically
    (activation ON — DP-D6-a) — prompts are never regenerated or mutated.
    """
    query = SCENARIO_QUERY[scenario]
    backend = OllamaCorpusBackend(endpoint)
    hub = _DelegationHub(backend)
    executor = _executor(hub, trigger_activation=True)
    ctx = _runtime_context()
    with _EnvelopeCapture() as env:
        started = datetime.now(timezone.utc)
        result = executor.execute(_persona_ir(persona, model), {"query": query}, ctx)
        finished = datetime.now(timezone.utc)
    if backend.call_count != 1:
        raise AssertionError(
            f"expected exactly one delegated provider call for {persona}@{scenario}, "
            f"got {backend.call_count}"
        )
    call = backend.calls[0]
    request_env, response_env = env.last()

    accepted = _d6_prompt(persona, scenario)
    executed_prompt = call["prompt"]
    payload = dict(response_env.get("payload") or {})
    replay = dict(payload.get("replay_metadata") or {})
    outputs = dict(payload.get("outputs") or {})
    provider_block = dict(outputs.get("provider") or {})

    # Echo observation: is the activation echo present in the EXECUTED prompt,
    # and only when a firing was pinned for this pair?
    echo_present = '"trigger_activation"' in executed_prompt
    expected_echo = persona in PINNED_FIRING.get(scenario, [])

    return {
        "persona": persona,
        "scenario": scenario,
        "block": 1 if scenario in BLOCK1_SCENARIOS else 2,
        "query": query,
        "model_requested": model,
        "provider_requested": PROVIDER,
        "executed_prompt": executed_prompt,
        "executed_prompt_sha256": _sha256(executed_prompt),
        "accepted_prompt_sha256": _sha256(accepted),
        "prompt_byte_equal": executed_prompt == accepted,
        "prompt_chars": len(executed_prompt),
        "echo_present": echo_present,
        "echo_expected": expected_echo,
        "echo_confinement_ok": echo_present == expected_echo,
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
    _emit(
        "PREFLIGHT: two delegated executions — analyst@Q1 (non-firing) and "
        "creative@Q6 (the pinned firing pair), activation gate ON (DP-D6-a)",
        fh,
    )
    records = [
        _execute_pair("analyst", "Q1", endpoint, model),
        _execute_pair("creative", "Q6", endpoint, model),
    ]
    checks: list[tuple[str, bool]] = []
    for record in records:
        tag = f"{record['persona']}@{record['scenario']}"
        checks += [
            (f"{tag}: delegated=True (EBA-P bridge used)", record["delegated"]),
            (f"{tag}: exactly one delegated provider call", True),
            (f"{tag}: prompt byte-equal to accepted D-6 artefact", record["prompt_byte_equal"]),
            (f"{tag}: echo confinement (present iff pinned firing)", record["echo_confinement_ok"]),
            (f"{tag}: output non-empty", not record["output_empty"]),
            (
                f"{tag}: output is not prompt echo",
                record["output"].strip() != record["query"],
            ),
            (
                f"{tag}: output is not capture marker",
                not record["output"].startswith(("PROVIDER_EXECUTED::", "M5S4A_CAPTURE::", "[ollama:")),
            ),
            (f"{tag}: governance carriage (CR-08)", record["carriage"]["governance_schema_version"] == GOV_SCHEMA),
            (f"{tag}: delegation_counter == 1 (first crossing)", record["carriage"]["delegation_counter"] == 1),
            (f"{tag}: D-7 replay metadata present", bool(record["replay_metadata"])),
            (
                f"{tag}: D-7 replay echoes carriage identity",
                record["replay_metadata"].get("delegation_identity")
                == record["carriage"]["delegation_identity"],
            ),
            (
                f"{tag}: bridge provider block present (D-M5.3-4 shape)",
                record["bridge_provider_block"].get("provider_name") == PROVIDER,
            ),
            (f"{tag}: bridge output == result output", record["bridge_output_equals_result"]),
            (f"{tag}: no safety violations", not record["safety_violations"]),
        ]
    _emit("", fh)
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
    firing_record = records[1]
    _emit("", fh)
    _emit("== FIRING-PAIR EXECUTED PROMPT — trigger_activation echo (creative@Q6) ==", fh)
    idx = firing_record["executed_prompt"].find('"trigger_activation"')
    _emit(firing_record["executed_prompt"][max(0, idx - 120) : idx + 900], fh)
    _emit("", fh)
    _emit("== MODEL-MEDIATED OUTPUT (firing pair, first 1200 chars) ==", fh)
    _emit(firing_record["output"][:1200], fh)
    _emit("", fh)
    _emit(f"PREFLIGHT: {'PASS' if ok else 'FAIL'}", fh)
    (CORPUS_DIR / "preflight-m54d6.json").write_text(
        json.dumps(
            [
                {k: v for k, v in record.items() if k != "executed_prompt"}
                for record in records
            ],
            indent=2,
        ),
        encoding="utf-8",
    )
    return 0 if ok else 1


# ---------------------------------------------------------------------------
# Mode: dark (loud-failure scenarios — Decision 1: one behaviour)
# ---------------------------------------------------------------------------


def _run_dark(endpoint: str, model: str) -> list[dict]:
    """Four dark scenarios. Each MUST fail loudly; none may produce output.

    Scenario 1 runs with the activation gate ON: trigger activation must not
    bypass governance (governance rejection fires BEFORE any network call and
    BEFORE any activation surface reaches a provider).
    """
    results: list[dict] = []

    def _attempt(label, allowlist, persona_model, ep, gate):
        entry: dict[str, Any] = {
            "scenario": label,
            "endpoint": ep,
            "model": persona_model,
            "allowlist": allowlist,
            "trigger_activation_gate": gate,
        }
        backend = OllamaCorpusBackend(ep)
        hub = _DelegationHub(backend)
        executor = _executor(hub, trigger_activation=gate)
        ctx = _runtime_context(allowlist=allowlist)
        try:
            result = executor.execute(
                _persona_ir("creative", persona_model), {"query": SCENARIO_QUERY["Q6"]}, ctx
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

    # 1. Governance rejection with activation ON: allowlist excludes the
    #    requested provider. Must reject BEFORE any network call.
    results.append(_attempt("governance_rejection_gate_on", ["openai"], model, endpoint, True))
    # 2. Governance rejection with activation OFF: one behaviour regardless of
    #    the gate (the gate cannot bypass governance).
    results.append(_attempt("governance_rejection_gate_off", ["openai"], model, endpoint, False))
    # 3. Provider absence: approved host, closed port (connection refused).
    absent = re.sub(r":\d+", f":{DARK_ABSENCE_PORT}", endpoint, count=1)
    results.append(_attempt("provider_absence", [PROVIDER], model, absent, True))
    # 4. Model absence: reachable endpoint, model that cannot be loaded.
    results.append(_attempt("model_absence", [PROVIDER], DARK_MODEL, endpoint, True))
    return results


def _mode_dark(fh) -> int:
    endpoint, model = _env()
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model}", fh)
    _emit("", fh)
    _emit("DARK TESTS — delegated path must have ONE behaviour: loud failure.", fh)
    _emit("Decision 1: no infrastructure-conditional execution behaviour;", fh)
    _emit("trigger activation must not bypass governance (gate ON scenario).", fh)
    _emit("", fh)
    results = _run_dark(endpoint, model)
    ok = True
    for entry in results:
        loud = entry["outcome"] == "LOUD_FAILURE"
        if entry["scenario"].startswith("governance_rejection"):
            ok = ok and loud and entry["backend_calls"] == 0
            extra = f" backend_calls={entry['backend_calls']} (expect 0)"
        else:
            ok = ok and loud
            extra = f" backend_calls={entry['backend_calls']}"
        _emit(f"  [{'PASS' if loud else 'FAIL'}] {entry['scenario']} (gate={entry['trigger_activation_gate']}){extra}", fh)
        for line in entry.get("exception_chain", []):
            _emit(f"        {line}", fh)
        if entry["outcome"] == "UNEXPECTED_SUCCESS":
            _emit(f"        !! output_head: {entry.get('output_head')}", fh)
    (CORPUS_DIR / "dark-evidence-m54d6.json").write_text(
        json.dumps(results, indent=2), encoding="utf-8"
    )
    _emit("", fh)
    _emit(f"DARK TESTS: {'PASS' if ok else 'FAIL'}", fh)
    return 0 if ok else 1


# ---------------------------------------------------------------------------
# Mode: corpus (resumable)
# ---------------------------------------------------------------------------


def _pair_key(rec: dict) -> tuple[str, str]:
    return (rec["persona"], rec["scenario"])


def _load_completed() -> tuple[set, set]:
    done: set = set()
    failed: set = set()
    if JSONL.exists():
        for line in JSONL.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            key = _pair_key(rec)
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
        (p, s) for s in ALL_SCENARIOS for p in PERSONAS if (p, s) not in done
    ]
    _emit(f"endpoint: {endpoint}", fh)
    _emit(f"model:    {model}", fh)
    _emit(f"pairs total: {len(PERSONAS) * len(ALL_SCENARIOS)}  done: {len(done)}  "
          f"previously failed: {len(failed)}  pending: {len(pending)}", fh)
    if failed:
        _emit(f"resuming: previously failed pairs will be re-executed with explicit logging "
              f"(continuation, not silent retry): {sorted(failed)}", fh)
    _emit("", fh)

    # Immutable-corpus rule: completed successful pairs are never re-executed.
    for idx, (persona, scenario) in enumerate(pending, 1):
        tag = f"[{idx}/{len(pending)}] {persona}@{scenario}"
        try:
            record = _execute_pair(persona, scenario, endpoint, model)
            out_dir = CORPUS_DIR / f"outputs.{scenario}" / persona
            out_dir.mkdir(parents=True, exist_ok=True)
            (out_dir / "prompt.txt").write_text(record["executed_prompt"], encoding="utf-8")
            (out_dir / "response.txt").write_text(record["output"], encoding="utf-8")
            slim = {k: v for k, v in record.items() if k != "executed_prompt"}
            slim["status"] = "ok"
            _append_jsonl(slim)
            flags = []
            if not record["prompt_byte_equal"]:
                flags.append("INTEGRITY-MISMATCH")
            if not record["echo_confinement_ok"]:
                flags.append("ECHO-CONFINEMENT")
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
                    "scenario": scenario,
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
    return 0 if not failed and len(done) == len(PERSONAS) * len(ALL_SCENARIOS) else 1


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


def _split_sections(text: str) -> dict[str, str]:
    sections: dict[str, str] = {}
    for header in SECTION_HEADERS:
        start = text.find(header)
        if start == -1:
            continue
        after = text[start + len(header) :]
        ends = [after.find(h) for h in SECTION_HEADERS if after.find(h) != -1]
        body = after[: min(ends)] if ends else after
        sections[header] = body
    return sections


def _d6_io_contract(persona: str, scenario: str) -> dict:
    text = _d6_prompt(persona, scenario)
    sections = _split_sections(text)
    if "IO CONTRACT:" not in sections:
        return {}
    try:
        return json.loads(_section_json(sections["IO CONTRACT:"])).get(
            "output_contract", {}
        )
    except Exception:
        return {}


def _d6_realised(persona: str, scenario: str) -> dict:
    text = _d6_prompt(persona, scenario)
    sections = _split_sections(text)
    out = {"active_modes": [], "effective_weight_keys": [], "triggered_modes": []}
    if "REALISED EXECUTION STATE:" in sections:
        try:
            realised = json.loads(_section_json(sections["REALISED EXECUTION STATE:"]))
            out["active_modes"] = list(
                (realised.get("behaviour_state") or {}).get("active_modes") or []
            )
            out["effective_weight_keys"] = list(
                (realised.get("effective_weights") or {}).keys()
            )
            out["triggered_modes"] = list(
                (realised.get("trigger_activation") or {}).get("triggered_modes") or []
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

    M.5.4.B methodology verbatim: present / partial / absent.
    """
    low = response.lower()
    variants = _field_variants(field)
    other_labels = [f for f in (labels or []) if f != field]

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

    # 2. separator-based association: field <sep> value.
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


def _load_ledger() -> tuple[list[dict], list[dict], list[dict]]:
    """Load corpus ledger rows applying resume supersession semantics.

    Per the documented continuation contract, a previously-failed pair is
    re-executed on resume and the later ok row supersedes the historical
    failure (same semantics as _load_completed). Failure rows are never
    suppressed: they are classified as unresolved (pair has no ok row) or
    superseded (pair subsequently completed) and remain fully disclosed in
    analyse output. ok_records holds the latest ok row per pair.
    """
    ok_by_pair: dict[tuple[str, str], dict] = {}
    fail_rows: list[dict] = []
    if JSONL.exists():
        for line in JSONL.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            if rec.get("status") == "ok":
                ok_by_pair[(rec["persona"], rec["scenario"])] = rec
            else:
                fail_rows.append(rec)
    unresolved = [r for r in fail_rows if (r["persona"], r["scenario"]) not in ok_by_pair]
    superseded = [r for r in fail_rows if (r["persona"], r["scenario"]) in ok_by_pair]
    ok_records = sorted(ok_by_pair.values(), key=lambda r: (r["scenario"], r["persona"]))
    return ok_records, unresolved, superseded


def _mode_analyse(fh) -> int:
    ok_records, fail_records, superseded_failures = _load_ledger()
    total = len(PERSONAS) * len(ALL_SCENARIOS)
    by_pair = {(r["persona"], r["scenario"]): r for r in ok_records}
    _emit(f"corpus: ok={len(ok_records)} failed={len(fail_records)} "
          f"superseded_failure_events={len(superseded_failures)} total={total}", fh)
    _emit("", fh)

    # ---- integrity -----------------------------------------------------
    integrity_ok = [r for r in ok_records if r["prompt_byte_equal"]]
    integrity_bad = [r for r in ok_records if not r["prompt_byte_equal"]]
    _emit(f"prompt byte-equality vs accepted D-6 artefacts: {len(integrity_ok)}/{len(ok_records)}", fh)
    for r in integrity_bad:
        _emit(f"  MISMATCH {r['persona']}@{r['scenario']} "
              f"executed={r['executed_prompt_sha256'][:12]} "
              f"accepted={r['accepted_prompt_sha256'][:12]}", fh)
    echo_ok = [r for r in ok_records if r["echo_confinement_ok"]]
    _emit(f"echo confinement (present iff pinned firing): {len(echo_ok)}/{len(ok_records)}", fh)
    for r in ok_records:
        if not r["echo_confinement_ok"]:
            _emit(f"  ECHO-CONFINEMENT {r['persona']}@{r['scenario']}: "
                  f"present={r['echo_present']} expected={r['echo_expected']}", fh)
    _emit("", fh)

    # ---- conformance (observational, M.5.4.B methodology) ---------------
    conformance_rows = []
    for r in ok_records:
        io = _d6_io_contract(r["persona"], r["scenario"])
        fields_meta = io.get("fields") or {}
        fields = list(fields_meta)
        for field in fields:
            declared_type = (fields_meta.get(field) or {}).get("declared_type", "")
            classification = _classify_field(
                r["output"], field, declared_type, labels=fields
            )
            conformance_rows.append(
                {
                    "persona": r["persona"],
                    "scenario": r["scenario"],
                    "block": r["block"],
                    "field": field,
                    "declared_type": declared_type,
                    **classification,
                }
            )
    conf_counts: dict[str, int] = {"present": 0, "partial": 0, "absent": 0}
    for row in conformance_rows:
        conf_counts[row["classification"]] += 1
    _emit(f"conformance (observational): present={conf_counts['present']} "
          f"partial={conf_counts['partial']} absent={conf_counts['absent']} "
          f"of {len(conformance_rows)} field observations "
          f"(M.5.4.B baseline: {B_BOUNDS['conformance']})", fh)

    # ---- truncation accounting (DP-D6-c) --------------------------------
    truncated = [r for r in ok_records if r["raw_summary"].get("done_reason") == "length"]
    complete = [r for r in ok_records if r["raw_summary"].get("done_reason") != "length"]
    trunc_rate = round(len(truncated) / len(ok_records), 4) if ok_records else 0.0
    absent_in_truncated = sum(
        1 for row in conformance_rows
        if row["classification"] == "absent"
        and by_pair[(row["persona"], row["scenario"])]["raw_summary"].get("done_reason") == "length"
    )
    absent_in_complete = sum(
        1 for row in conformance_rows
        if row["classification"] == "absent"
        and by_pair[(row["persona"], row["scenario"])]["raw_summary"].get("done_reason") != "length"
    )
    present_in_truncated = sum(
        1 for row in conformance_rows
        if row["classification"] == "present"
        and by_pair[(row["persona"], row["scenario"])]["raw_summary"].get("done_reason") == "length"
    )
    _emit(f"truncation: {len(truncated)}/{len(ok_records)} responses terminated via length "
          f"(rate {trunc_rate}; M.5.4.B baseline 60/160 = 0.375)", fh)
    _emit(f"  absent fields in truncated responses: {absent_in_truncated}; "
          f"in complete responses: {absent_in_complete} "
          f"(M.5.4.B baseline: 32 of 44 absent in truncated)", fh)
    _emit(f"  present fields in truncated responses: {present_in_truncated}", fh)
    _emit("", fh)

    # Firing vs non-firing conformance split (DP-D6-c: no trigger conclusion
    # relies on truncated responses without classification).
    firing_pairs = {(p, s) for s, ps in PINNED_FIRING.items() for p in ps}
    firing_rows = [
        row for row in conformance_rows
        if (row["persona"], row["scenario"]) in firing_pairs
    ]
    nonfiring_rows = [
        row for row in conformance_rows
        if (row["persona"], row["scenario"]) not in firing_pairs
    ]
    firing_counts = {"present": 0, "partial": 0, "absent": 0}
    nonfiring_counts = {"present": 0, "partial": 0, "absent": 0}
    for row in firing_rows:
        firing_counts[row["classification"]] += 1
    for row in nonfiring_rows:
        nonfiring_counts[row["classification"]] += 1
    firing_truncated = sum(
        1 for r in ok_records
        if (r["persona"], r["scenario"]) in firing_pairs
        and r["raw_summary"].get("done_reason") == "length"
    )
    _emit(f"firing-pair conformance (12 firing pairs): {json.dumps(firing_counts, sort_keys=True)} "
          f"of {len(firing_rows)} field observations; firing pairs truncated: {firing_truncated}", fh)
    _emit(f"non-firing-pair conformance: {json.dumps(nonfiring_counts, sort_keys=True)} "
          f"of {len(nonfiring_rows)} field observations", fh)
    _emit("", fh)

    # ---- differentiation (vs M.5.4.B bounds) -----------------------------
    def _differentiate(scenarios: list[str], label: str) -> dict[str, Any]:
        tokens_by_pair = {
            (r["persona"], r["scenario"]): _tokens(r["output"])
            for r in ok_records if r["scenario"] in scenarios
        }
        per_scenario_pairs: dict[str, list] = {}
        for scenario in scenarios:
            present = [p for p in PERSONAS if (p, scenario) in tokens_by_pair]
            sims = []
            for i, a in enumerate(present):
                for b in present[i + 1 :]:
                    sim = _jaccard(tokens_by_pair[(a, scenario)], tokens_by_pair[(b, scenario)])
                    sims.append({"a": a, "b": b, "similarity": round(sim, 4)})
            sims.sort(key=lambda s: -s["similarity"])
            per_scenario_pairs[scenario] = sims
        persona_sims: dict[str, list] = {p: [] for p in PERSONAS}
        all_pair_sims: dict[tuple, list] = {}
        for scenario, sims in per_scenario_pairs.items():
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
            ((k, v) for k, v in pair_means.items() if v["mean_similarity"] >= B_BOUNDS["collision_threshold"]),
            key=lambda kv: -kv[1]["mean_similarity"],
        )
        top_pairs = sorted(pair_means.items(), key=lambda kv: -kv[1]["mean_similarity"])[:10]
        bottom_pairs = sorted(pair_means.items(), key=lambda kv: kv[1]["mean_similarity"])[:10]
        max_sim = top_pairs[0][1]["mean_similarity"] if top_pairs else 0.0
        _emit(f"{label}: most similar pairs:", fh)
        for k, v in top_pairs[:5]:
            _emit(f"  {k}: mean_similarity={v['mean_similarity']}", fh)
        _emit(
            f"{label}: max pair mean similarity {max_sim} "
            f"(M.5.4.B baseline {B_BOUNDS['max_pair_mean_similarity']}); "
            f"pairs >= {B_BOUNDS['collision_threshold']}: {len(collision_pairs)} "
            f"(M.5.4.B baseline: {B_BOUNDS['collision_pairs']})",
            fh,
        )
        return {
            "scope": label,
            "distinctiveness": distinctiveness,
            "pair_means": pair_means,
            "per_scenario_top5": {
                s: sims[:5] for s, sims in per_scenario_pairs.items()
            },
            "max_pair_mean_similarity": max_sim,
            "collision_pairs": [{"pair": k, **v} for k, v in collision_pairs],
        }

    _emit("", fh)
    block1_diff = _differentiate(BLOCK1_SCENARIOS, "Block 1 (Q1-Q10)")
    block2_diff = _differentiate(BLOCK2_SCENARIOS, "Block 2 (SC-A..SC-K)")
    _emit("", fh)

    # ---- drift vs M.5.4.B (prompt-basis aware) ---------------------------
    _emit("=== DRIFT VS M.5.4.B (outputs per persona x Q1-Q10) ===", fh)
    b_records: dict[tuple[str, int], dict] = {}
    b_jsonl = B_DIR / "corpus-m54b.jsonl"
    if b_jsonl.exists():
        for line in b_jsonl.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            if rec.get("status") == "ok":
                b_records[(rec["persona"], rec["question_no"])] = rec
    # Prompt-basis classification per pair: D-6 prompts descend from the
    # accepted D-4 corpus (IO consolidation + derived context + activation
    # echo), NOT byte-identical to the A-2 prompts B executed. Classify the
    # delta by section so drift is interpreted against the right basis.
    drift_records: list[dict[str, Any]] = []
    drift_sims: list[float] = []
    echo_delta_pairs = 0
    for q in Q_NUMS:
        scenario = f"Q{q}"
        for persona in PERSONAS:
            b_rec = b_records.get((persona, q))
            d6_rec = by_pair.get((persona, scenario))
            if b_rec is None or d6_rec is None:
                continue
            sim = _jaccard(_tokens(b_rec["output"]), _tokens(d6_rec["output"]))
            drift_sims.append(sim)
            d6_prompt = _d6_prompt(persona, scenario)
            b_prompt = _d6_prompt(persona, scenario)  # placeholder; classify below
            d6_sections = _split_sections(d6_prompt)
            a2_path = RESULTS / "materialisations-a2" / f"prompts.{q}" / persona / "prompt.txt"
            basis = "unknown"
            if a2_path.exists():
                a2_sections = _split_sections(a2_path.read_text(encoding="utf-8"))
                d4_path = RESULTS / "materialisations-d4" / f"prompts.{q}" / persona / "prompt.txt"
                d4_sections = (
                    _split_sections(d4_path.read_text(encoding="utf-8")) if d4_path.exists() else {}
                )
                realised_extra_d6_vs_d4 = (
                    '"trigger_activation"' in d6_sections.get("REALISED EXECUTION STATE:", "")
                    and '"trigger_activation"' not in d4_sections.get("REALISED EXECUTION STATE:", "")
                )
                same_as_d4_except_echo = (
                    d4_sections
                    and d6_sections.get("PERSONA SPECIFICATION:") == d4_sections.get("PERSONA SPECIFICATION:")
                    and d6_sections.get("IO CONTRACT:") == d4_sections.get("IO CONTRACT:")
                    and d6_sections.get("TASK CONTEXT:") == d4_sections.get("TASK CONTEXT:")
                    and realised_extra_d6_vs_d4
                )
                if same_as_d4_except_echo:
                    basis = "d4-basis + activation-echo"
                elif d4_sections and all(
                    d6_sections.get(h) == d4_sections.get(h)
                    for h in ("PERSONA SPECIFICATION:", "IO CONTRACT:", "TASK CONTEXT:")
                ):
                    basis = "d4-basis (realised-state delta only)"
                else:
                    basis = "d1/d2/d4-basis (spec+realised delta vs a2)"
            if "trigger_activation" in d6_sections.get("REALISED EXECUTION STATE:", ""):
                echo_delta_pairs += 1
            drift_records.append(
                {
                    "persona": persona,
                    "question_no": q,
                    "similarity_vs_b": round(sim, 4),
                    "prompt_basis": basis,
                    "b_truncated": b_rec["raw_summary"].get("done_reason") == "length",
                    "d6_truncated": d6_rec["raw_summary"].get("done_reason") == "length",
                }
            )
    drift_mean = round(statistics.fmean(drift_sims), 4) if drift_sims else None
    _emit(f"drift (lexical Jaccard, B output vs D-6 output): {len(drift_sims)} pairs, "
          f"mean {drift_mean}", fh)
    _emit("interpretation: prompt basis differs (D-6 prompts descend from the accepted", fh)
    _emit("D-1/D-2/D-4 materialisation line, not the A-2 corpus B executed); drift is", fh)
    _emit("recorded as observational context, never as a controlled A/B measure.", fh)
    per_persona_drift: dict[str, list[float]] = {}
    for rec in drift_records:
        per_persona_drift.setdefault(rec["persona"], []).append(rec["similarity_vs_b"])
    drift_by_persona = {
        p: {"mean": round(statistics.fmean(v), 4), "n": len(v)}
        for p, v in sorted(per_persona_drift.items())
    }
    _emit("", fh)

    # ---- echo lexical observation ----------------------------------------
    echo_rows = []
    for r in ok_records:
        state = _d6_realised(r["persona"], r["scenario"])
        low = r["output"].lower()
        echo_rows.append(
            {
                "persona": r["persona"],
                "scenario": r["scenario"],
                "echo_present_in_prompt": '"trigger_activation"' in _d6_prompt(r["persona"], r["scenario"]),
                "triggered_modes": state["triggered_modes"],
                "mentions_trigger": "trigger" in low,
                "mentions_activated_mode": any(
                    m.lower().replace("_", " ") in low or m.lower() in low
                    for m in state["triggered_modes"]
                ),
            }
        )
    echo_prompt_n = sum(1 for row in echo_rows if row["echo_present_in_prompt"])
    mentions_trigger_n = sum(1 for row in echo_rows if row["mentions_trigger"])
    mentions_mode_n = sum(1 for row in echo_rows if row["mentions_activated_mode"])
    _emit(f"echo lexical observation: prompts carrying the activation echo {echo_prompt_n} "
          f"(expected 12 firing pairs); responses mentioning 'trigger' {mentions_trigger_n}; "
          f"responses lexicalising an activated mode name {mentions_mode_n}", fh)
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
    stats = {
        "pairs_ok": len(ok_records),
        "pairs_failed": len(fail_records),
        "pairs_failed_superseded": len(superseded_failures),
        "pairs_total": total,
        "prompt_byte_equal": len(integrity_ok),
        "integrity_mismatches": len(integrity_bad),
        "echo_confinement_ok": len(echo_ok),
        "empty_outputs": sum(1 for r in ok_records if r["output_empty"]),
        "latency_ms": _stats(latencies),
        "output_chars": _stats(out_chars),
        "prompt_chars": _stats(prompt_chars),
        "eval_count": _stats(eval_counts),
        "prompt_eval_count": _stats(prompt_eval_counts),
        "done_reasons": done_reasons,
        "truncated_responses": len(truncated),
        "truncation_rate": trunc_rate,
        "conformance_totals": conf_counts,
        "firing_pair_conformance": firing_counts,
        "non_firing_pair_conformance": nonfiring_counts,
        "absent_fields_in_truncated": absent_in_truncated,
        "absent_fields_in_complete": absent_in_complete,
        "drift_mean_similarity_vs_b": drift_mean,
        "distinctiveness_block1": block1_diff["distinctiveness"],
        "pair_similarity_top10_block1": [
            {"pair": k, **v}
            for k, v in sorted(block1_diff["pair_means"].items(), key=lambda kv: -kv[1]["mean_similarity"])[:10]
        ],
    }
    (CORPUS_DIR / "statistics-m54d6.json").write_text(
        json.dumps(stats, indent=2), encoding="utf-8"
    )
    _emit("statistics-m54d6.json written", fh)

    # ---- artefact writers -------------------------------------------------
    (CORPUS_DIR / "conformance-m54d6.json").write_text(
        json.dumps(
            {
                "totals": conf_counts,
                "observations": len(conformance_rows),
                "m54b_baseline": B_BOUNDS["conformance"],
                "firing_pair_totals": firing_counts,
                "non_firing_pair_totals": nonfiring_counts,
                "rows": conformance_rows,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (CORPUS_DIR / "truncation-m54d6.json").write_text(
        json.dumps(
            {
                "methodology": "M.5.4.B F-B-8 / DP-D6-c",
                "truncated_responses": len(truncated),
                "complete_responses": len(complete),
                "total_responses": len(ok_records),
                "truncation_rate": trunc_rate,
                "m54b_baseline": B_BOUNDS["truncation"],
                "absent_fields_in_truncated": absent_in_truncated,
                "absent_fields_in_complete": absent_in_complete,
                "present_fields_in_truncated": present_in_truncated,
                "firing_pairs_truncated": firing_truncated,
                "per_scenario": {
                    s: {
                        "truncated": sum(
                            1 for r in truncated if r["scenario"] == s
                        ),
                        "total": sum(1 for r in ok_records if r["scenario"] == s),
                    }
                    for s in ALL_SCENARIOS
                },
                "truncated_pairs": [
                    {"persona": r["persona"], "scenario": r["scenario"]}
                    for r in truncated
                ],
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (CORPUS_DIR / "differentiation-m54d6.json").write_text(
        json.dumps(
            {
                "m54b_bounds": B_BOUNDS,
                "block_1": block1_diff,
                "block_2": block2_diff,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (CORPUS_DIR / "drift-m54d6.json").write_text(
        json.dumps(
            {
                "interpretation": (
                    "D-6 prompts descend from the accepted D-1/D-2/D-4 "
                    "materialisation line (IO single-sourcing, dynamic-rule "
                    "traces, derived context, activation echo), NOT from the "
                    "A-2 corpus M.5.4.B executed. Drift is observational "
                    "context only — never a controlled A/B measure."
                ),
                "mean_similarity_vs_b": drift_mean,
                "by_persona": drift_by_persona,
                "echo_delta_pairs": echo_delta_pairs,
                "records": drift_records,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    (CORPUS_DIR / "echo-observation-m54d6.json").write_text(
        json.dumps(
            {
                "prompts_carrying_echo": echo_prompt_n,
                "expected_firing_pairs": len(firing_pairs),
                "responses_mentioning_trigger": mentions_trigger_n,
                "responses_lexicalising_activated_mode": mentions_mode_n,
                "rows": echo_rows,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    _emit("conformance/truncation/differentiation/drift/echo artefacts written", fh)

    # ---- markdown writers -------------------------------------------------
    conf_lines = [
        "# M.5.4.D-6 Output-Conformance Observation (evidence-only)",
        "",
        "Observational classification of provider responses against each",
        "persona's declared IO contract (M.5.4.B methodology; ruling C-2:",
        "conformance is annotated, never enforced).",
        "",
        f"- field observations: {len(conformance_rows)} "
        f"(M.5.4.B baseline: 530 over 160 pairs)",
        f"- present: {conf_counts['present']} (baseline 470)",
        f"- partial: {conf_counts['partial']} (baseline 16)",
        f"- absent: {conf_counts['absent']} (baseline 44)",
        "",
        "## Truncation attribution (DP-D6-c)",
        "",
        f"- truncated responses (done_reason=length): {len(truncated)}/{len(ok_records)} "
        f"= {trunc_rate} (baseline 60/160 = 0.375)",
        f"- absent fields in truncated responses: {absent_in_truncated} "
        f"(baseline: 32 of 44)",
        f"- absent fields in complete responses: {absent_in_complete} "
        f"(baseline: 12 of 44)",
        f"- firing pairs truncated: {firing_truncated} of 12",
        "",
        "## Firing vs non-firing conformance (DP-D6-c separation)",
        "",
        f"- firing pairs (12): {json.dumps(firing_counts, sort_keys=True)}",
        f"- non-firing pairs: {json.dumps(nonfiring_counts, sort_keys=True)}",
        "",
        "Firing-pair conformance MUST be read with its truncation count in",
        "mind; no trigger conclusion relies on truncated responses without",
        "classification.",
    ]
    (CORPUS_DIR / "conformance-m54d6.md").write_text("\n".join(conf_lines) + "\n", encoding="utf-8")
    trunc_lines = [
        "# M.5.4.D-6 Truncation Accounting (DP-D6-c)",
        "",
        f"- truncated: {len(truncated)}/{len(ok_records)} ({trunc_rate})",
        f"- baseline (M.5.4.B F-B-8): 60/160 (0.375)",
        f"- absent fields in truncated: {absent_in_truncated}",
        f"- absent fields in complete: {absent_in_complete}",
        f"- firing pairs truncated: {firing_truncated}/12",
        "",
        "## Per-scenario truncation",
        "",
        "| scenario | truncated | total |",
        "|---|---|---|",
    ]
    for s in ALL_SCENARIOS:
        t = sum(1 for r in truncated if r["scenario"] == s)
        n = sum(1 for r in ok_records if r["scenario"] == s)
        trunc_lines.append(f"| {s} | {t} | {n} |")
    (CORPUS_DIR / "truncation-m54d6.md").write_text("\n".join(trunc_lines) + "\n", encoding="utf-8")
    diff_lines = [
        "# M.5.4.D-6 Persona Differentiation (lexical, evidence-only)",
        "",
        "Token-set Jaccard similarity on lowercased word tokens (stopwords",
        "removed). Record-only; compared against the accepted M.5.4.B bounds.",
        "",
        f"- Block 1 max pair mean similarity: "
        f"{block1_diff['max_pair_mean_similarity']} "
        f"(baseline {B_BOUNDS['max_pair_mean_similarity']})",
        f"- Block 1 pairs >= {B_BOUNDS['collision_threshold']}: "
        f"{len(block1_diff['collision_pairs'])} (baseline 0)",
        f"- Block 2 max pair mean similarity: "
        f"{block2_diff['max_pair_mean_similarity']}",
        f"- Block 2 pairs >= {B_BOUNDS['collision_threshold']}: "
        f"{len(block2_diff['collision_pairs'])}",
        "",
        "## Block 1 most similar persona pairs (potential collisions)",
        "",
    ]
    for k, v in sorted(block1_diff["pair_means"].items(), key=lambda kv: -kv[1]["mean_similarity"])[:10]:
        diff_lines.append(f"- {k}: mean_similarity={v['mean_similarity']} (n={v['n']})")
    diff_lines += ["", "## Block 1 least similar persona pairs (strongest differentiation)", ""]
    for k, v in sorted(block1_diff["pair_means"].items(), key=lambda kv: kv[1]["mean_similarity"])[:10]:
        diff_lines.append(f"- {k}: mean_similarity={v['mean_similarity']} (n={v['n']})")
    (CORPUS_DIR / "differentiation-m54d6.md").write_text("\n".join(diff_lines) + "\n", encoding="utf-8")
    drift_lines = [
        "# M.5.4.D-6 Drift vs M.5.4.B (observational context)",
        "",
        "Lexical Jaccard similarity between the M.5.4.B output and the D-6",
        "output for each persona x Q1-Q10 pair.",
        "",
        "**Basis caveat:** D-6 prompts descend from the accepted D-1/D-2/D-4",
        "materialisation line (IO single-sourcing, dynamic-rule traces,",
        "derived-context carriage, activation echo), NOT from the A-2 corpus",
        "M.5.4.B executed. Drift is recorded as observational context only —",
        "never as a controlled A/B measure.",
        "",
        f"- pairs compared: {len(drift_sims)}",
        f"- mean similarity vs B: {drift_mean}",
        f"- pairs whose prompt carries the activation echo: {echo_delta_pairs} "
        f"(expected: the pinned firing pairs among Q1-Q10 = 1)",
        "",
        "## Mean similarity vs B by persona",
        "",
        "| persona | mean_similarity | n |",
        "|---|---|---|",
    ]
    for p, v in drift_by_persona.items():
        drift_lines.append(f"| {p} | {v['mean']} | {v['n']} |")
    (CORPUS_DIR / "drift-m54d6.md").write_text("\n".join(drift_lines) + "\n", encoding="utf-8")
    _emit("markdown artefacts written", fh)

    # ---- failure analysis + matrix ----------------------------------------
    failure_lines = [
        "# M.5.4.D-6 Failure Analysis",
        "",
        f"- failed pairs, unresolved (recorded, not suppressed): {len(fail_records)}",
        f"- failure events superseded by successful re-execution on resume: {len(superseded_failures)}"
        " (historical, retained for audit)",
        f"- integrity mismatches: {len(integrity_bad)}",
        f"- echo-confinement violations: {len(ok_records) - len(echo_ok)}",
        f"- empty outputs: {stats['empty_outputs']}",
        "",
        "## Dark tests (loud-failure requirement, Decision 1)",
        "",
    ]
    dark_path = CORPUS_DIR / "dark-evidence-m54d6.json"
    if dark_path.exists():
        for entry in json.loads(dark_path.read_text(encoding="utf-8")):
            failure_lines.append(
                f"- {entry['scenario']} (gate={entry.get('trigger_activation_gate')}): "
                f"{entry['outcome']} (backend_calls={entry['backend_calls']})"
            )
            for line in entry.get("exception_chain", []):
                failure_lines.append(f"    - {line}")
    for rec in fail_records:
        failure_lines.append(
            f"- FAILED (unresolved) {rec['persona']}@{rec['scenario']}: {rec.get('exception_chain')}"
        )
    for rec in superseded_failures:
        failure_lines.append(
            f"- FAILED (superseded: re-executed successfully on resume) "
            f"{rec['persona']}@{rec['scenario']}: {rec.get('exception_chain')}"
        )
    for rec in integrity_bad:
        failure_lines.append(
            f"- MISMATCH {rec['persona']}@{rec['scenario']}: "
            f"executed {rec['executed_prompt_sha256'][:12]} != accepted "
            f"{rec['accepted_prompt_sha256'][:12]}"
        )
    (CORPUS_DIR / "failure-analysis-m54d6.md").write_text("\n".join(failure_lines) + "\n", encoding="utf-8")

    matrix_lines = [
        "# M.5.4.D-6 Execution Matrix (Block 1)",
        "",
        f"{len(ok_records)} executed / {len(fail_records)} failed-unresolved / "
        f"{total} total (336 planned).",
        f"Superseded failure events (re-executed successfully on resume): "
        f"{len(superseded_failures)} — historical failures retained in ledger.",
        "Cell: latency ms | output chars | done_reason | flags.",
        "",
        "| persona | " + " | ".join(f"Q{q}" for q in Q_NUMS) + " |",
        "|---|" + "---|" * len(Q_NUMS),
    ]
    for persona in PERSONAS:
        cells = []
        for q in Q_NUMS:
            r = by_pair.get((persona, f"Q{q}"))
            if r is None:
                cells.append("MISSING")
                continue
            flags = []
            if not r["prompt_byte_equal"]:
                flags.append("!integrity")
            if not r["echo_confinement_ok"]:
                flags.append("!echo")
            if r["output_empty"]:
                flags.append("!empty")
            if r["raw_summary"].get("done_reason") == "length":
                flags.append("!trunc")
            cells.append(
                f"{r['latency_ms']} | {r['output_chars']} | "
                f"{r['raw_summary'].get('done_reason')} | {' '.join(flags) or '-'}"
            )
        matrix_lines.append(f"| {persona} | " + " | ".join(cells) + " |")
    matrix_lines += [
        "",
        "# M.5.4.D-6 Execution Matrix (Block 2 — probes)",
        "",
        "| persona | " + " | ".join(s.split("-")[0] for s in BLOCK2_SCENARIOS) + " |",
        "|---|" + "---|" * len(BLOCK2_SCENARIOS),
    ]
    for persona in PERSONAS:
        cells = []
        for s in BLOCK2_SCENARIOS:
            r = by_pair.get((persona, s))
            if r is None:
                cells.append("MISSING")
                continue
            flags = []
            if not r["prompt_byte_equal"]:
                flags.append("!integrity")
            if not r["echo_confinement_ok"]:
                flags.append("!echo")
            if r["output_empty"]:
                flags.append("!empty")
            if r["raw_summary"].get("done_reason") == "length":
                flags.append("!trunc")
            cells.append(
                f"{r['latency_ms']} | {r['output_chars']} | "
                f"{r['raw_summary'].get('done_reason')} | {' '.join(flags) or '-'}"
            )
        matrix_lines.append(f"| {persona} | " + " | ".join(cells) + " |")
    (CORPUS_DIR / "matrix-m54d6.md").write_text("\n".join(matrix_lines) + "\n", encoding="utf-8")
    _emit("failure-analysis-m54d6.md + matrix-m54d6.md written", fh)

    # ---- aggregate ---------------------------------------------------------
    (CORPUS_DIR / "corpus-m54d6.json").write_text(
        json.dumps(
            {
                "tranche": "M.5.4.D-6",
                "generated": datetime.now(timezone.utc).isoformat(),
                "activation_gate": "ON for this validation run (DP-D6-a; default OFF)",
                "pairs_planned": total,
                "pairs_ok": len(ok_records),
                "pairs_failed": len(fail_records),
                "pairs_failed_superseded": len(superseded_failures),
                "prompt_byte_equality_vs_d6": len(integrity_ok),
                "echo_confinement_ok": len(echo_ok),
                "echo_prompts_expected": len(firing_pairs),
                "statistics": stats,
                "m54b_bounds": B_BOUNDS,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    _emit("corpus-m54d6.json written", fh)

    # ---- verdict -----------------------------------------------------------
    _emit("", fh)
    _emit("=== ANALYSE VERDICT ===", fh)
    analyse_ok = (
        len(ok_records) == total
        and not fail_records  # unresolved failures only; superseded events are disclosed, not gating
        and len(integrity_bad) == 0
        and len(echo_ok) == len(ok_records)
        and echo_prompt_n == len(firing_pairs)
        and len(block1_diff["collision_pairs"]) == 0
        and len(block2_diff["collision_pairs"]) == 0
        and block1_diff["max_pair_mean_similarity"] < B_BOUNDS["collision_threshold"]
    )
    _emit(f"corpus complete: {len(ok_records)}/{total}", fh)
    _emit(f"failure events (recorded, not suppressed): {len(fail_records)} unresolved / "
          f"{len(superseded_failures)} superseded by successful re-execution", fh)
    _emit(f"integrity: {len(integrity_ok)}/{len(ok_records)} byte-equal", fh)
    _emit(f"echo confinement: {len(echo_ok)}/{len(ok_records)} pairs, "
          f"echo prompts {echo_prompt_n}/{len(firing_pairs)} expected", fh)
    _emit(f"differentiation: Block1 max sim {block1_diff['max_pair_mean_similarity']} "
          f"(threshold {B_BOUNDS['collision_threshold']}), collisions "
          f"{len(block1_diff['collision_pairs'])}+{len(block2_diff['collision_pairs'])}", fh)
    _emit(f"ANALYSE: {'PASS' if analyse_ok else 'FAIL'}", fh)
    _emit(
        "Truncation recorded per DP-D6-c; no trigger conclusion relies on "
        "truncated responses without classification (see truncation-m54d6.*).",
        fh,
    )
    return 0 if analyse_ok else 1


# ---------------------------------------------------------------------------
# entry point
# ---------------------------------------------------------------------------


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "preflight"
    transcript = RESULTS / f"m5s4d6-provider-corpus.{mode}.txt"
    CORPUS_DIR.mkdir(parents=True, exist_ok=True)
    append = mode == "corpus" and JSONL.exists()
    with open(__file__, "r", encoding="utf-8") as src, open(
        transcript, "a" if append else "w", encoding="utf-8"
    ) as fh:
        if not append:
            fh.write(f"M.5.4.D-6 PROVIDER EXECUTION CORPUS — mode: {mode}\n")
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