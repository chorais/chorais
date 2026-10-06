"""M.5.3 AC-1 demonstration — REAL provider-mediated response via remote Ollama.

One-off demonstration evidence (tech-lead directive, M.5.3 review). NOT a
committed test. Mirrors the ratified golden harness
(test_hitl_3_batch_m_m5s3_provider_execution.py, TestGoldenProviderBackedDelegation)
except the provider backend is REAL: a new-protocol ProviderBackend bridging the
canonical ProviderRequest contract to the remote Ollama HTTP endpoint (direct
HTTP, non-streaming, thinking disabled for the thinking-capable gemma4 model).

Chain exercised:
    Persona -> Request Assembly -> Host Execution Path (invoke_provider)
    -> Provider Runtime -> Provider Backend (REAL HTTP) -> Provider Response
    -> EBA-P return path -> Chorais.

Writes script + full run output to m5s3-ac1-ollama-demonstration.txt.
"""

import sys
import tempfile
import traceback
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(REPO))

import chorais.execution.x9_enforcement_runtime as x9mod

from cognition.engine.runtime import CognitionEngineRuntime

from chord.ir.types import (
    BooleanIR,
    ListIR,
    MapIR,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from chorais.providers.models import ProviderBackendCapabilities, ProviderResponse
from chorais.runtime.context import ExecutionContext, ProviderContext
from chorais.runtime.persona_executor import PersonaExecutor

EVIDENCE = Path(__file__).resolve().parent / "m5s3-ac1-ollama-demonstration.txt"

ENDPOINT = ""
MODEL = ""
PROVIDER = "ollama"
ACTOR = "analyst@1.0.0"
QUERY = "In one sentence, explain what a delegated cognition request is."
EXECUTION_ID = "exec-m5s3-ac1"


def _emit(line: str, fh) -> None:
    print(line)
    fh.write(line + "\n")
    fh.flush()


class OllamaRuntimeBackend:
    """New-protocol backend bridging the canonical contract to real Ollama.

    Conforms to the runtime ProviderBackend protocol (invoke + capabilities).
    Failures inside the Ollama call raise ProviderError -> wrapped loud; the
    host pipeline converts that to ProviderExecutionError -> loud chain. The
    client is NOT mutated (outside M.5.3 mutation authority).
    """

    def __init__(self, endpoint: str) -> None:
        self._endpoint = endpoint
        self.calls: list[dict] = []

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(
            supports_streaming=False,
            metadata={"backend": "ollama-remote", "transport": "http"},
        )

    def invoke(self, request) -> ProviderResponse:
        import json as _json
        import time as _time
        import urllib.request

        body = {
            "model": request.model_name,
            "prompt": request.signal.text,
            "stream": False,
            # gemma4:12b is a thinking-capable model: the generation budget is
            # consumed by the thinking channel before visible text (observed
            # via direct curl: response="", thinking=<text>,
            # done_reason="length", and identically through the repo client at
            # 512 and 2048 num_predict — the client accumulates only the
            # "response" field). The repo OllamaClient does not expose
            # Ollama's `think` parameter and is outside M.5.3 mutation
            # authority, so this demo adapter posts directly with thinking
            # disabled. Failures remain loud (raise -> ProviderExecutionError).
            "think": False,
            "options": {
                "temperature": float(request.parameters.get("temperature", 0.0)),
                "num_predict": int(request.parameters.get("max_tokens", 512)),
            },
        }
        data = _json.dumps(body).encode("utf-8")
        http_req = urllib.request.Request(
            self._endpoint, data=data, headers={"Content-Type": "application/json"}
        )
        started = _time.monotonic()
        try:
            with urllib.request.urlopen(http_req, timeout=180) as resp:
                payload = _json.loads(resp.read().decode("utf-8"))
        except Exception as exc:
            raise RuntimeError(f"ollama provider failure: {exc}") from exc
        self._latency_ms = (_time.monotonic() - started) * 1000.0

        text = str(payload.get("response", ""))
        self.calls.append(
            {
                "model": request.model_name,
                "prompt_chars": len(request.signal.text),
                "prompt_head": request.signal.text[:120],
                "prompt_contains_query": QUERY in request.signal.text,
                "metadata_keys": sorted(request.metadata.keys()),
                "delegation_counter": request.metadata.get("delegation_counter"),
                "delegation_identity": request.metadata.get("delegation_identity"),
                "governance_schema_version": (
                    request.metadata.get("governance_contract") or {}
                ).get("governance_schema_version"),
                "raw_summary": {
                    "response_chars": len(text),
                    "thinking_chars": len(str(payload.get("thinking") or "")),
                    "done_reason": payload.get("done_reason"),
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
                "latency_ms": round(self._latency_ms, 1),
            },
        )


class _ProvidersRegistry:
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


class _PersonasRegistry:
    # Empty personas registry -> cognition stdlib resolver fallback (AC-9 style).
    def get(self, key: str):
        return None


class _Hub:
    def __init__(self, backend) -> None:
        self.personas = _PersonasRegistry()
        self.providers = _ProvidersRegistry(backend)
        self.backend = backend

    def get_provider(self, name: str):
        raise KeyError(name)

    def get_registry(self, name: str):
        if name == "personas":
            return self.personas
        raise KeyError(name)


def _runtime_context() -> ExecutionContext:
    return ExecutionContext(
        request_id="req-m5s3-ac1",
        timestamp=datetime.now(timezone.utc),
        persona_id=ACTOR,
        cluster_id=None,
        assembly_id=None,
        execution_id=EXECUTION_ID,
        trace_id="trace-m5s3-ac1",
        provider_context=ProviderContext(),
        metadata={
            "governanceMetadata": {
                "governanceId": "gov-m5s3-ac1",
                "governance_schema_version": "chorais-governance:1.0.0",
                "provider_allowlist": [PROVIDER],
            }
        },
    )


def _persona_ir() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="analyst",
        version="1.0.0",
        fields={"provider": StringIR(PROVIDER), "model": StringIR(MODEL)},
        governance_metadata={
            "delegation": MapIR(
                entries={
                    "max_depth": NumberIR(1),
                    "allowed_targets": ListIR(items=[StringIR(ACTOR)]),
                    "forbidden_targets": ListIR(items=[]),
                    "require_explicit": BooleanIR(False),
                }
            )
        },
    )


def main() -> int:
    global ENDPOINT, MODEL
    import os

    ENDPOINT = os.environ.get("OLLAMA_ENDPOINT", "").strip()
    MODEL = os.environ.get("OLLAMA_MODEL", "").strip()
    if not ENDPOINT or not MODEL:
        print("FATAL: OLLAMA_ENDPOINT / OLLAMA_MODEL not set")
        return 2
    if "localhost" in ENDPOINT or "127.0.0.1" in ENDPOINT:
        print("FATAL: demo must use the remote endpoint (never localhost)")
        return 2

    with open(__file__, "r", encoding="utf-8") as src, open(EVIDENCE, "w", encoding="utf-8") as fh:
        fh.write("M.5.3 AC-1 DEMONSTRATION — REAL PROVIDER EXECUTION (OLLAMA, REMOTE)\n")
        fh.write(f"date: {datetime.now(timezone.utc).isoformat()}\n")
        fh.write(f"endpoint: {ENDPOINT}\n")
        fh.write(f"model: {MODEL}\n")
        fh.write("directive: M.5.3 review — run AC-1 demonstration now\n")
        fh.write("\n" + "=" * 70 + "\nSCRIPT SOURCE\n" + "=" * 70 + "\n")
        fh.write(src.read())
        fh.write("\n" + "=" * 70 + "\nRUN OUTPUT\n" + "=" * 70 + "\n")

        _emit(f"endpoint: {ENDPOINT}", fh)
        _emit(f"model:    {MODEL}", fh)
        _emit(f"query:    {QUERY!r}", fh)
        _emit("", fh)

        x9_log = Path(tempfile.mkdtemp(prefix="m5s3-ac1-x9-")) / "x9-session.md"
        x9mod._X9_SESSION_LOG_PATH = x9_log
        _emit(f"X.9 session log redirected to: {x9_log}", fh)

        backend = OllamaRuntimeBackend(ENDPOINT)
        hub = _Hub(backend)

        # Mirrors the ratified golden harness (hub coercion identity patch).
        with patch(
            "chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda h: h
        ):
            executor = PersonaExecutor(registry_hub=hub)

        # Capture the REAL bridge response envelope (same technique as the
        # golden _EnvelopeCapture) — D-7/D-8 echo evidence.
        captured = {"requests": [], "responses": []}
        original_execute = CognitionEngineRuntime.execute_delegation

        def _capturing_execute(facade, envelope, **kwargs):
            captured["requests"].append(dict(envelope))
            response = original_execute(facade, envelope, **kwargs)
            captured["responses"].append(dict(response))
            return response

        CognitionEngineRuntime.execute_delegation = _capturing_execute

        _emit("Executing delegated chain TWICE (fresh contexts, real provider):", fh)
        _emit("  run 1 -> AC-1 evidence; run 2 -> D-8 determinism comparison", fh)
        # Thinking-model observation: gemma4:12b consumed the entire visible-
        # response budget in the thinking channel through the repo client
        # (response="" at num_predict 512 and 2048; direct curl confirmed
        # thinking text with done_reason="length"). The repo OllamaClient does
        # not expose Ollama's `think` parameter and is outside M.5.3 mutation
        # authority, so the demo adapter posts directly with think=false.
        # Note: input_data-level provider_config is NOT consumed by the
        # delegated request normalisation (_normalize_request derives
        # provider_config from the persona) — the default 512-token budget is
        # sufficient with thinking disabled (59 tokens observed).
        input_data = {"query": QUERY}
        runs = []
        try:
            for attempt in (1, 2):
                with patch(
                    "chorais.runtime.persona_executor.coerce_runtime_registry_hub", lambda h: h
                ):
                    executor = PersonaExecutor(registry_hub=hub)
                context = _runtime_context()
                calls_before = len(backend.calls)
                result = executor.execute(_persona_ir(), input_data, context)
                runs.append(
                    {
                        "attempt": attempt,
                        "context": context,
                        "result": result,
                        "request": captured["requests"][-1],
                        "response": captured["responses"][-1],
                        "call": backend.calls[calls_before],
                        "calls_used": len(backend.calls) - calls_before,
                    }
                )
        except Exception as exc:
            CognitionEngineRuntime.execute_delegation = original_execute
            _emit("", fh)
            _emit(f"DELEGATED EXECUTION FAILED LOUDLY: {type(exc).__name__}: {exc}", fh)
            cause = exc.__cause__
            while cause is not None:
                _emit(f"  caused by: {type(cause).__name__}: {cause}", fh)
                cause = cause.__cause__
            _emit("", fh)
            _emit(traceback.format_exc(), fh)
            _emit("AC-1 DEMONSTRATION: FAIL (loud failure captured — evidence preserved)", fh)
            return 1
        CognitionEngineRuntime.execute_delegation = original_execute

        first, second = runs[0], runs[1]
        result = first["result"]
        context = first["context"]
        call = first["call"]
        response_envelope = first["response"]

        _emit("", fh)
        _emit("== RUN 1 RESULT ENVELOPE (PersonaResult) ==", fh)
        _emit(f"requested_provider: {result.provider_metadata.get('requested_provider')}", fh)
        _emit(f"requested_model:    {result.provider_metadata.get('requested_model')}", fh)
        _emit(f"delegated meta:     {result.provider_metadata}", fh)
        _emit(f"safety_violations:  {result.safety_violations}", fh)
        _emit("", fh)
        _emit("== MODEL-MEDIATED OUTPUT (AC-1) ==", fh)
        _emit(result.output, fh)
        _emit("", fh)
        _emit(f"== RUN 2 MODEL-MEDIATED OUTPUT (probabilistic, R-2 separation) ==", fh)
        _emit(second["result"].output, fh)
        _emit("", fh)

        out = result.output
        checks = []
        checks.append(("delegated=True metadata", result.provider_metadata.get("delegated") is True))
        checks.append(("actor_reference echo", result.provider_metadata.get("actor_reference") == ACTOR))
        checks.append(("output non-empty", bool(out.strip())))
        checks.append(("output is not prompt echo", out.strip() != QUERY))
        checks.append(("output is not stub marker", not out.startswith("PROVIDER_EXECUTED::")))
        checks.append(("output is not an ollama error marker", not out.startswith("[ollama:")))
        checks.append(("provider recorded in context", context.provider_info.get("provider") == PROVIDER))
        checks.append(("model recorded in context", context.provider_info.get("model") == MODEL))
        checks.append(("exactly one real backend call per execution", first["calls_used"] == 1 and second["calls_used"] == 1))

        call = backend.calls[0] if backend.calls else {}
        carriage_keys = set(call.get("metadata_keys", []))
        required_carriage = {
            "governance_contract",
            "delegation_execution_id",
            "delegation_stage_id",
            "actor_reference",
            "actor_type",
            "delegation_counter",
            "delegation_identity",
            "query",
        }
        checks.append(("delegation carriage in provider request", required_carriage <= carriage_keys))
        checks.append(("call model == OLLAMA_MODEL", call.get("model") == MODEL))
        checks.append(("query lineage reached the rendered prompt", call.get("prompt_contains_query") is True))
        checks.append(("delegation_counter == 1 (first crossing)", call.get("delegation_counter") == 1))
        carriage_identity = call.get("delegation_identity")

        response_envelope = captured["responses"][0] if captured["responses"] else {}
        payload = dict(response_envelope.get("payload") or {})
        replay = dict(payload.get("replay_metadata") or {})
        checks.append(("D-7 replay echo present", bool(replay)))
        checks.append(("replay echoes delegation_counter", replay.get("delegation_counter") == 1))
        checks.append(("replay echoes delegation_identity", replay.get("delegation_identity") == carriage_identity))
        checks.append(("response envelope id derives from identity", str(response_envelope.get("id", "")).endswith(str(carriage_identity))))
        outputs = dict(payload.get("outputs") or {})
        provider_block = dict(outputs.get("provider") or {})
        checks.append(("D-M5.3-4 provider block present", provider_block.get("provider_name") == PROVIDER))
        checks.append(("bridge output == backend model output", str(outputs.get("output")) == out))
        checks.append(("CR-08 governance carriage", call.get("governance_schema_version") == "chorais-governance:1.0.0"))

        # D-8 determinism through the REAL bridge: identical logical inputs
        # (fresh context each run -> counter 1) must yield identical request
        # artefacts regardless of execution time. Response payloads vary with
        # the probabilistic model — deterministic infrastructure vs
        # probabilistic output are explicitly separated (R-2).
        first_request = dict(first["request"])
        second_request = dict(second["request"])
        checks.append(
            ("D-8: delegation identity identical across executions",
             call.get("delegation_identity") == second["call"].get("delegation_identity"))
        )
        checks.append(
            ("D-8: request envelope id identical across executions",
             first_request.get("id") == second_request.get("id"))
        )
        checks.append(
            ("D-8: request trace_hash identical across executions",
             first_request.get("trace_hash") == second_request.get("trace_hash"))
        )
        checks.append(
            ("D-8: request payload identical across executions",
             first_request.get("payload") == second_request.get("payload"))
        )

        _emit("== AC-1 EVIDENCE CHECKS ==", fh)
        all_ok = True
        for name, ok in checks:
            _emit(f"  [{'PASS' if ok else 'FAIL'}] {name}", fh)
            all_ok = all_ok and ok

        _emit("", fh)
        _emit("== DELEGATION CARRIAGE CAPTURED AT THE REAL BACKEND ==", fh)
        for k, v in call.items():
            _emit(f"  {k}: {v}", fh)
        _emit("", fh)
        _emit("== PROVIDER RAW OUTPUT SUMMARY (thinking-model observation) ==", fh)
        _emit(f"  {call.get('raw_summary')}", fh)
        _emit("", fh)
        _emit("== D-7/D-8 REPLAY ECHO (real bridge envelopes) ==", fh)
        _emit(f"  request envelope id:         {first_request.get('id')}", fh)
        _emit(f"  request envelope trace_hash: {first_request.get('trace_hash')}", fh)
        _emit(f"  response envelope id:        {response_envelope.get('id')}", fh)
        _emit(f"  response envelope type:      {response_envelope.get('envelope_type')}", fh)
        _emit(f"  response trace_hash (run 1): {response_envelope.get('trace_hash')}", fh)
        _emit(f"  response trace_hash (run 2): {second['response'].get('trace_hash')}", fh)
        _emit("  (response trace_hash varies with probabilistic model output;", fh)
        _emit("   request artefacts are identical — R-2 separation)", fh)
        _emit(f"  replay_metadata (run 1): {replay}", fh)
        _emit(f"  replay_metadata (run 2): {dict(dict(second['response'].get('payload') or {}).get('replay_metadata') or {})}", fh)
        _emit(f"  outputs.provider: {provider_block}", fh)
        _emit("", fh)
        _emit(f"== X.9 GATES (persona + provider) session log lines: {len(x9_log.read_text().splitlines()) if x9_log.exists() else 0} ==", fh)

        _emit("", fh)
        if all_ok:
            _emit("AC-1 DEMONSTRATION: PASS — real provider-mediated response through the existing host-owned provider runtime", fh)
        else:
            _emit("AC-1 DEMONSTRATION: FAIL — see failing checks above", fh)
        return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())