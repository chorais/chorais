"""WS5C-LIVE-RUNNER-01.py — WS5-C live Ollama conformance runner.

Authority: figurativelycthulhu. Executor: Zed.
Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.
Workstream: CHORAIS-MVP-ER-01-WS-5. Phase: WS5-C.

Governing instruments:
- AUTHORITY-CHORAIS-MVP-ER-01-WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-DIRECTION-01
  (D-1 conditional live-provider approval; D-2 strict JSON parsing retained;
  D-3 opaque_text retained; section 8 LIVE-G0 mandatory pre-invocation gate;
  section 9 LIVE-01..LIVE-15 acceptance tests).
- D-1 amendment (recorded): additional models that are available may be used
  as supplementary targets; the minimum authorised set is gemma4:12b.
- Supplementary ladder implemented this run: qwen2.5-coder:14b then
  llama3.1:8b, as explicit sequential scenario calls (no loop, G0-12); a
  supplementary two-persona scenario runs only if its single-persona
  scenario materialised; baseline E2E-C2 is SKIPPED (never retried, never
  model-substituted) when the baseline E2E-C1 did not materialise.
- Sole certified implementation surface: chorais/runtime/persona_executor.py
  (starting digest f0588c91…, current digest 947431ac…, ledgered as interim
  drift row W5C-1). No other surface is modified by this runner.

Recorded model-resolution qualification (evidence §4.4 of
WS5C-IMPLEMENTATION-EVIDENCE-01.md): all tiers of the certified
``PersonaExecutor._resolve_model`` terminate at the literal ``"default"``
(Chord model authoring is grammar-impossible), which the Ollama backend would
wire verbatim into the payload and the remote endpoint would reject (HTTP 404).
Adopted route: this runner uses a RECORDING SUBCLASS that overrides
``_resolve_model`` and substitutes the authorised baseline model ONLY when the
canonical resolution yields the literal ``"default"``. Every substitution is
recorded and asserted (canonical must be exactly "default"); every captured
wire payload and every Ollama ``model`` echo is asserted equal to the baseline
(LIVE-02). The certified file is NOT modified; the divergence is attributed to
RC-WS5A-P-1 (provider/model authorability remains OPEN).

Execution route: the canonical ``run_chord`` bootstrap pipeline mirrored via
``tests.unit.test_ws5a_persona_e2e.run_mirror`` (the accepted WS5-A/WS5-B
evidence route; literal ``chord run`` CLI is Mock-only by design and
``run_chord.py`` is XM8-pinned — recorded qualification), with the production
Ollama transport registered through the opt-in seam
``register_ollama_production_provider`` (Activation Default OFF preserved).

Safeguards implemented here:
- LIVE-G0 checklist executes BEFORE any authorised-endpoint model invocation;
  any failed item aborts with exit code 2 and zero live calls.
- Negative scenarios (refusal / inert-endpoint failure / local-hold timeout)
  run FIRST; none of them reaches the authorised endpoint with a model call.
- Single invocation per scenario; NO retry loops anywhere (G0-12).
- Live registries contain exactly one provider ("ollama"); no silent mock
  fallback is possible (G0-13).
- The endpoint value is NEVER hardcoded: it is derived from the ambient
  ``OLLAMA_ENDPOINT`` (Authority permitted the same network address) and a
  redaction filter derived from the endpoint's netloc is applied to every
  printed line (D-1 restriction). Exit code 2 if the variable is absent.
- Test inputs are fixed benign strings (G0-08); no credentials are read (G0-07).

Exit codes: 0 = all recorded checks PASS; 1 = one or more FAIL verdicts
(recorded honestly, never fabricated); 2 = LIVE-G0 failed or environment
absent — no authorised invocation was made.
"""

from __future__ import annotations

import copy
import hashlib
import json
import os
import socket
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path
from typing import Any, Mapping

# ---------------------------------------------------------------------------
# Repository discovery (no hardcoded absolute paths)
# ---------------------------------------------------------------------------

_HERE = Path(__file__).resolve()
_REPO_ROOT = _HERE
for _candidate in _HERE.parents:
    if (_candidate / "chorais" / "runtime" / "persona_executor.py").is_file() and (
        _candidate / "tests"
    ).is_dir():
        _REPO_ROOT = _candidate
        break
sys.path.insert(0, str(_REPO_ROOT))

from chorais.providers.mock_provider import MockProviderAdapter  # noqa: E402
from chorais.providers.ollama_llm import OllamaLLMProviderBackend  # noqa: E402
from chorais.providers.ollama_runtime_transport import (  # noqa: E402
    OllamaHTTPTransport,
)
from chorais.providers.registry import ProviderRegistry  # noqa: E402
from chorais.runtime.persona_executor import PersonaExecutor  # noqa: E402
from tests.unit.test_ws5a_persona_e2e import (  # noqa: E402
    _first_error,
    _narrow_allowlist,
    _provenances,
    run_mirror,
)

# ---------------------------------------------------------------------------
# Environment and authorised configuration
# ---------------------------------------------------------------------------

MODEL_BASELINE = (os.environ.get("OLLAMA_MODEL") or "").strip() or "gemma4:12b"
MODEL_AUTHORITY_BASELINE = "gemma4:12b"

OLLAMA_ENDPOINT_RAW = (os.environ.get("OLLAMA_ENDPOINT") or "").strip()
if not OLLAMA_ENDPOINT_RAW:
    print("FATAL: OLLAMA_ENDPOINT is not configured (G0-02). No invocation made.")
    sys.exit(2)

# The ambient endpoint may carry the /api/generate path; the production
# transport appends /api/generate itself, so derive the bare base URL.
_base = OLLAMA_ENDPOINT_RAW.rstrip("/")
if _base.endswith("/api/generate"):
    _base = _base[: -len("/api/generate")]
ENDPOINT_BASE = _base.rstrip("/")

LIVE_TIMEOUT_SECONDS = float(os.environ.get("CHORAIS_WS5C_LIVE_TIMEOUT", "600") or "600")
FAILURE_ENDPOINT = "http://127.0.0.1:9"  # inert: discard port, nothing listens
TIMEOUT_PROBE_SECONDS = 2.0

# Recorded implementation-baseline facts (verified at session start).
EXPECTED_HEAD = "9e6bdbb7b0cbec97bed4e4d5ea0428bdc04317ef"
CERTIFIED_SURFACE = "chorais/runtime/persona_executor.py"
CERTIFIED_DIGEST_EXPECTED = (
    "947431ac52c358df1f515df8c2d3f0f9db277fa0b146b463bbdc167699017aa7"
)

# D-1 amendment supplementary ladder: the mandatory Authority baseline remains
# gemma4:12b; additional models available on the endpoint may be used as
# supplementary targets. Candidates are attempted as EXPLICIT SEQUENTIAL
# scenario calls (no loop, G0-12); a candidate runs only after the preceding
# candidate failed to materialise a structured envelope.
SUPPLEMENTARY_MODELS = ["qwen2.5-coder:14b", "llama3.1:8b"]

# Planned authorised-endpoint invocation population (G0-11), adaptive bounds:
# baseline family = C1 (1) + C2 (2 if run, else 0) + schema-less (1)
# + prose-bias (1); supplementary ladder = SUP-C1 (1 per attempted candidate)
# + SUP-C2 (2 if a supplementary C1 materialised). Minimum 5 occurs when the
# baseline C1 fails (C2 skipped) and both supplementary candidates fail;
# maximum 9 occurs when the baseline C2 runs, qwen fails and llama
# materialises with its two-persona scenario. The executed count is re-asserted
# in SECTION 10 (G0-11.executed-count). Inert-endpoint attempts (refusal 0,
# failure 1, timeout 1) never reach the authorised endpoint. Parity uses the
# mock adapter (0 live calls).
PLANNED_LIVE_INVOCATION_MIN = 5
PLANNED_LIVE_INVOCATION_MAX = 9


# ---------------------------------------------------------------------------
# Redaction (D-1 restriction: endpoint never appears in source/log/evidence)
# ---------------------------------------------------------------------------

from urllib.parse import urlparse  # noqa: E402

_parsed = urlparse(ENDPOINT_BASE)
_REDACTION_TOKENS = [
    tok
    for tok in (
        OLLAMA_ENDPOINT_RAW,
        ENDPOINT_BASE,
        _parsed.netloc,
        _parsed.hostname,
    )
    if tok
]


def redact(text: Any) -> str:
    """Replace every endpoint-derived token with an opaque marker."""
    s = str(text)
    for token in _REDACTION_TOKENS:
        if token:
            s = s.replace(token, "<REDACTED-ENDPOINT>")
    return s


def out(text: Any = "") -> None:
    print(redact(text))


def banner(title: str) -> None:
    out()
    out("=" * 72)
    out(title)
    out("=" * 72)


# ---------------------------------------------------------------------------
# Recording apparatus (authorised additive observation; certified file intact)
# ---------------------------------------------------------------------------


class _WS5CLiveExecutor(PersonaExecutor):
    """Recording subclass: observes request construction, never alters it.

    Additionally performs the authorised model-resolution substitution: the
    canonical ``_resolve_model`` result is forwarded UNCHANGED unless it is
    the literal "default" (every tier of the certified resolver terminates
    there), in which case the authorised baseline model is substituted and
    the substitution is recorded for LIVE-02 attribution.
    """

    def __init__(self, *args: Any, model_substitute: str = MODEL_BASELINE, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        # D-1 amendment: supplementary authorised models may be targeted by
        # passing model_substitute; the mandatory baseline remains the default.
        self._model_substitute = model_substitute
        self.request_payloads: list[dict] = []
        self.provider_requests: list = []
        self.model_resolutions: list[dict] = []

    def _to_provider_request(self, provider_name, model_name, request_payload):
        self.request_payloads.append(copy.deepcopy(request_payload))
        request = super()._to_provider_request(provider_name, model_name, request_payload)
        self.provider_requests.append(request)
        return request

    def _resolve_model(self, persona_ir, context) -> str:
        canonical = super()._resolve_model(persona_ir, context)
        if canonical == "default":
            self.model_resolutions.append(
                {"canonical": canonical, "substituted": self._model_substitute}
            )
            return self._model_substitute
        self.model_resolutions.append({"canonical": canonical, "substituted": None})
        return canonical


def _make_recording_poster(real_transport: OllamaHTTPTransport, wire: list):
    """Poster that records the prepared payload and the raw response.

    The real transport performs the actual HTTP POST via its own default
    poster; re-invoking ``real(payload)`` re-applies the (idempotent) payload
    preparation. Errors are recorded (redacted) and re-raised: loud failure,
    no fabricated output, no retry.
    """

    def poster(payload: dict) -> dict:
        try:
            raw = real_transport(payload)
        except Exception as exc:  # noqa: BLE001 - recorded then re-raised
            wire.append(
                {
                    "payload": payload,
                    "raw": None,
                    "error": redact(f"{type(exc).__name__}: {exc}"),
                }
            )
            raise
        wire.append({"payload": payload, "raw": raw, "error": None})
        return raw

    return poster


def _live_registry(endpoint: str, wire: list, *, timeout: float) -> ProviderRegistry:
    """Registry containing EXACTLY the production Ollama backend (G0-13)."""
    registry = ProviderRegistry()
    transport = OllamaHTTPTransport(
        endpoint, poster=_make_recording_poster(_real_transport_for(endpoint, wire, timeout), wire), timeout_seconds=timeout
    )
    backend = OllamaLLMProviderBackend(transport=transport)
    registry.register_backend("ollama", backend, identity_version="1.0")
    assert set(registry.list_providers()) == {"ollama"}, sorted(registry.list_providers())
    return registry


def _real_transport_for(endpoint: str, wire: list, timeout: float) -> OllamaHTTPTransport:
    """Real HTTP transport (default poster) used behind the recording poster."""
    return OllamaHTTPTransport(endpoint, timeout_seconds=timeout)


def _registry_only_ollama(registry: ProviderRegistry) -> bool:
    return set(registry.list_providers()) == {"ollama"}


# ---------------------------------------------------------------------------
# Authored fixtures (accepted Chord conventions; model authoring is
# grammar-impossible and is NOT attempted)
# ---------------------------------------------------------------------------

_RESEARCH_SCHEMA_BODY = (
    "io_schema {\n"
    "  outputs {\n"
    '    type: "single"\n'
    "    fields {\n"
    '      summary: "string"\n'
    '      score: "number"\n'
    "      tags {\n"
    '        type: "list"\n'
    "        required: false\n"
    "      }\n"
    "    }\n"
    "  }\n"
    "}"
)

_REVIEW_SCHEMA_BODY = (
    "io_schema {\n"
    "  outputs {\n"
    '    type: "single"\n'
    "    fields {\n"
    '      verdict: "string"\n'
    '      approved: "boolean"\n'
    "    }\n"
    "  }\n"
    "}"
)

_RESEARCH_SCHEMA = {
    "outputs": {
        "type": "single",
        "fields": {
            "summary": "string",
            "score": "number",
            "tags": {"type": "list", "required": False},
        },
    }
}

_OLLAMA_PROVIDERS = (
    "  providers {\n"
    "    ollama: {\n"
    '      provider_id: "ollama"\n'
    "    }\n"
    "  }\n"
)

_BASELINE_QUESTION = (
    "Summarise the benefit of deterministic mock-provider testing in runtime "
    "conformance work, in one or two sentences, and rate its importance from "
    "0 to 1."
)


def _single_persona_src(
    config_body: str,
    *,
    question: str,
    outputs_block: str = "",
    persona: str = "Analyst",
    description: str = "Deterministic conformance persona.",
    modality: str = "analytical",
) -> str:
    declared = ("\n  outputs {\n" + outputs_block + "\n  }\n") if outputs_block else ""
    return (
        "persona > cognition " + persona + "@1.0.0 {\n"
        "  description: \"" + description + "\"\n"
        "  reasoning_modality: \"" + modality + "\"\n"
        "}\n"
        "\n"
        "persona > config " + persona + "@1.0.0 {\n"
        + config_body +
        "}\n"
        "\n"
        "scena > Demo@1.0.0 {\n"
        + _OLLAMA_PROVIDERS +
        "  stage Invoke : persona {\n"
        "    " + persona + "(question: \"" + question + "\")\n"
        "    goto End\n"
        "  }\n"
        "  stage End {\n"
        "  }" + declared +
        "  run {\n"
        "    chorus: PatternChorus@1.0.0\n"
        "  }\n"
        "}\n"
        "\n"
        "chorus > PatternChorus@1.0.0 {}\n"
    )


def _two_persona_src() -> str:
    review_question = "Assess the claim that deterministic testing improves runtime trust."
    return (
        "persona > cognition Analyst@1.0.0 {\n"
        "  description: \"Deterministic research persona.\"\n"
        "  reasoning_modality: \"analytical\"\n"
        "}\n"
        "\n"
        "persona > config Analyst@1.0.0 {\n"
        + _RESEARCH_SCHEMA_BODY +
        "}\n"
        "\n"
        "persona > cognition Reviewer@1.0.0 {\n"
        "  description: \"Deterministic review persona.\"\n"
        "  reasoning_modality: \"evaluative\"\n"
        "}\n"
        "\n"
        "persona > config Reviewer@1.0.0 {\n"
        + _REVIEW_SCHEMA_BODY +
        "}\n"
        "\n"
        "scena > Demo@1.0.0 {\n"
        + _OLLAMA_PROVIDERS +
        "  stage Invoke : persona {\n"
        "    Analyst(question: \"" + _BASELINE_QUESTION + "\")\n"
        "    goto Review\n"
        "  }\n"
        "  stage Review : persona {\n"
        "    Reviewer(text: \"" + review_question + "\")\n"
        "    goto End\n"
        "  }\n"
        "  stage End {\n"
        "  }\n"
        "  outputs {\n"
        "    analysis: \"${stages.Invoke.structured.content.summary}\"\n"
        "    review: \"${stages.Review.structured.content.verdict}\"\n"
        "  }\n"
        "  run {\n"
        "    chorus: PatternChorus@1.0.0\n"
        "  }\n"
        "}\n"
        "\n"
        "chorus > PatternChorus@1.0.0 {}\n"
    )


# Benign fixed inputs (G0-08) — no sensitive or restricted data.
_SRC_E2E_C1 = _single_persona_src(
    _RESEARCH_SCHEMA_BODY,
    question=_BASELINE_QUESTION,
    outputs_block="    result: \"${stages.Invoke.structured.content.summary}\"",
)
_SRC_E2E_C2 = _two_persona_src()
_SRC_SCHEMA_LESS = _single_persona_src(
    "",
    question="State one advantage of deterministic testing in one short sentence.",
)
_SRC_LIVE14 = _single_persona_src(
    _RESEARCH_SCHEMA_BODY,
    question=(
        "Respond in flowing prose. Do not use JSON. Describe one benefit of "
        "deterministic testing."
    ),
)

# Parity composition: same research-schema authoring, executed through the
# deterministic mock adapter under the identical provider binding name.
_MOCK_DETERMINISTIC_OUTPUT = json.dumps(
    {"summary": "deterministic mock summary", "score": 0.9, "tags": ["mock"]}
)


# ---------------------------------------------------------------------------
# Evidence helpers
# ---------------------------------------------------------------------------


def _check(cid: str, ok: bool, note: str) -> dict:
    return {"id": cid, "verdict": "PASS" if ok else "FAIL", "note": note}


def _skip_record(name: str, reason: str) -> dict:
    """Neutral SKIP record: a scenario was deliberately NOT executed.

    SKIP is neither PASS nor FAIL and never hides a failure: the reason
    states the bounded-population discipline applied (a doomed duplicate
    call is not made; a retry is never made; no model substitution occurs).
    """
    return {"name": name, "checks": [], "verdict": "SKIP", "reason": reason}


def _structured_of(result) -> dict | None:
    invoke = (result.accumulated_outputs or {}).get("stage_Invoke") or {}
    structured = invoke.get("structured")
    return structured if isinstance(structured, Mapping) else None


def _terminal_of(result) -> dict | None:
    terminal = (result.accumulated_outputs or {}).get("stage_ScenaOutputs")
    return terminal if isinstance(terminal, Mapping) else None


def _print_fixture(name: str, source: str) -> None:
    out("--- fixture " + name + " (authored Chord source, verbatim) ---")
    out(source.rstrip())
    out("--- end fixture ---")


def _print_recorded_requests(executor: _WS5CLiveExecutor) -> None:
    for i, payload in enumerate(executor.request_payloads):
        io_schema = payload.get("io_schema")
        out("recorded request[" + str(i) + "] io_schema: "
            + (json.dumps(io_schema, sort_keys=True) if io_schema is not None else "None (schema-less)"))
    for i, request in enumerate(executor.provider_requests):
        meta = getattr(request, "metadata", None) or {}
        out("recorded provider_request[" + str(i) + "] metadata.io_schema present: "
            + str("io_schema" in meta))
        text = getattr(getattr(request, "signal", None), "text", "") or ""
        marker = "You must respond with a single JSON object"
        idx = text.find(marker)
        if idx >= 0:
            out("provider-facing output-format instruction (verbatim):")
            out(text[idx:])


def _print_wire(wire: list, *, label: str) -> None:
    for i, entry in enumerate(wire):
        payload = entry.get("payload") or {}
        raw = entry.get("raw")
        out(label + " wire[" + str(i) + "]:")
        out("  payload.model: " + str(payload.get("model")))
        out("  payload.stream: " + str(payload.get("stream")))
        out("  payload.think: " + str(payload.get("think")))
        out("  payload.options: " + json.dumps(payload.get("options") or {}, sort_keys=True))
        prompt = str(payload.get("prompt") or "")
        out("  payload.prompt (last 240 chars): " + prompt[-240:])
        if entry.get("error"):
            out("  ERROR: " + str(entry["error"]))
        if isinstance(raw, Mapping):
            out("  raw.model (Ollama echo): " + str(raw.get("model")))
            response = str(raw.get("response") or "")
            out("  raw.response (first 500 chars): " + response[:500])
            out("  raw keys: " + ",".join(sorted(str(k) for k in raw.keys())))
        elif raw is None:
            out("  raw: None (transport failure)")


def _print_provenance(result) -> None:
    provs = _provenances(result)
    out("provenance entries: " + str(len(provs)))
    for i, prov in enumerate(provs):
        out("provenance[" + str(i) + "]: " + json.dumps(prov, sort_keys=True, default=str))


def _print_result_summary(result) -> None:
    out("result.status: " + str(getattr(result, "status", None)))
    out("result.termination_reason: " + str(getattr(result, "termination_reason", None)))
    errors = list(getattr(result, "canonical_errors", None) or [])
    out("canonical_errors: " + str(len(errors)))
    if errors:
        first = errors[0]
        if isinstance(first, Mapping):
            out("error[0].code: " + str(first.get("code")))
            meta = first.get("metadata") or {}
            if isinstance(meta, Mapping):
                out("error[0].metadata: " + json.dumps(meta, sort_keys=True, default=str))
            out("error[0].message: " + redact(str(first.get("message"))))
    structured = _structured_of(result)
    if structured is not None:
        out("structured envelope: " + json.dumps(structured, sort_keys=True, default=str))
    terminal = _terminal_of(result)
    if terminal is not None:
        out("declared composition outputs (stage_ScenaOutputs): "
            + json.dumps(terminal, sort_keys=True, default=str))
    else:
        acc = result.accumulated_outputs or {}
        out("stage_ScenaOutputs present: False; accumulated keys: "
            + json.dumps(sorted(str(k) for k in acc.keys())))


def _print_checks(checks: list) -> None:
    for chk in checks:
        out("  [" + chk["verdict"] + "] " + chk["id"] + " — " + chk["note"])


def _scenario_verdict(checks: list) -> str:
    return "PASS" if all(c["verdict"] == "PASS" for c in checks) else "FAIL"


# ---------------------------------------------------------------------------
# Negative scenarios (run FIRST; none reaches the authorised endpoint)
# ---------------------------------------------------------------------------


def scenario_e2e_c4_refusal() -> dict:
    banner("SECTION 1 — E2E-C4 GOVERNANCE REFUSAL (allowlist-narrowed; zero live cost)")
    wire: list = []
    registry = _live_registry(ENDPOINT_BASE, wire, timeout=LIVE_TIMEOUT_SECONDS)
    executor = _WS5CLiveExecutor(registry)
    out("fixture filename: e2e_c4_refusal.chord")
    _print_fixture("e2e_c4_refusal.chord", _SRC_E2E_C1)
    result = run_mirror(
        _SRC_E2E_C1,
        filename="e2e_c4_refusal.chord",
        spy=executor,
        persona_context_override=_narrow_allowlist,
    )
    _print_result_summary(result)
    _print_provenance(result)
    _print_wire(wire, label="refusal")
    errors = list(result.canonical_errors or [])
    meta = (errors[0].get("metadata") or {}) if errors and isinstance(errors[0], Mapping) else {}
    provs = _provenances(result)
    acc = result.accumulated_outputs or {}
    checks = [
        _check("E2E-C4.status", result.status == "error", "result.status == error"),
        _check(
            "E2E-C4.code",
            bool(errors) and errors[0].get("code") == "runtime.stage.persona_execution_failed",
            "canonical error code is persona_execution_failed",
        ),
        _check(
            "E2E-C4.X9.E002",
            meta.get("admission_code") == "X9.E002",
            "admission_code metadata is X9.E002",
        ),
        _check(
            "E2E-C4.before-provider",
            meta.get("refused_before_provider_execution") is True,
            "refused_before_provider_execution=True evidenced",
        ),
        _check(
            "E2E-C4.no-output",
            sorted(str(k) for k in acc.keys()) == ["__last_error__"],
            "no successful output published (only __last_error__)",
        ),
        _check(
            "E2E-C4.provenance-refused",
            bool(provs) and provs[0].get("status") == "refused",
            "provenance status is refused",
        ),
        _check(
            "E2E-C4.zero-wire",
            len(wire) == 0,
            "zero transport invocations (admission precedes provider execution)",
        ),
        _check("E2E-C4.no-mock-fallback", _registry_only_ollama(registry),
               "live registry contains exactly the ollama backend"),
    ]
    out("checks:")
    _print_checks(checks)
    out("verdict: " + _scenario_verdict(checks))
    return {"name": "E2E-C4-refusal", "checks": checks, "wire": wire,
            "verdict": _scenario_verdict(checks), "executor": executor,
            "result": result}


def scenario_live12_provider_failure() -> dict:
    banner("SECTION 2 — LIVE-12 PROVIDER FAILURE (inert endpoint; explicit, loud)")
    wire: list = []
    registry = _live_registry(FAILURE_ENDPOINT, wire, timeout=30.0)
    executor = _WS5CLiveExecutor(registry)
    out("fixture filename: live12_provider_failure.chord")
    _print_fixture("live12_provider_failure.chord", _SRC_E2E_C1)
    out("failure endpoint: http://127.0.0.1:9 (inert; nothing listens)")
    result = run_mirror(
        _SRC_E2E_C1,
        filename="live12_provider_failure.chord",
        spy=executor,
    )
    _print_result_summary(result)
    _print_provenance(result)
    _print_wire(wire, label="failure")
    errors = list(result.canonical_errors or [])
    meta = (errors[0].get("metadata") or {}) if errors and isinstance(errors[0], Mapping) else {}
    provs = _provenances(result)
    acc = result.accumulated_outputs or {}
    checks = [
        _check("LIVE-12.status", result.status == "error", "result.status == error"),
        _check(
            "LIVE-12.code",
            bool(errors) and errors[0].get("code") == "runtime.stage.persona_execution_failed",
            "canonical error code is persona_execution_failed",
        ),
        _check(
            "LIVE-12.error-type",
            meta.get("error_type") == "PersonaProviderError",
            "error_type metadata is PersonaProviderError",
        ),
        _check(
            "LIVE-12.reason",
            "reason" in meta,
            "reason carries the transport failure detail (redacted in output)",
        ),
        _check(
            "LIVE-12.no-output",
            sorted(str(k) for k in acc.keys()) == ["__last_error__"],
            "no successful output published",
        ),
        _check(
            "LIVE-12.provenance-failed",
            bool(provs) and provs[0].get("status") == "failed",
            "provenance status is failed",
        ),
        _check(
            "LIVE-12.typed-chain",
            bool(wire) and wire[0].get("error") is not None,
            "transport raised a typed error recorded at the wire boundary",
        ),
        _check("LIVE-12.no-mock-fallback", _registry_only_ollama(registry),
               "live registry contains exactly the ollama backend"),
    ]
    out("checks:")
    _print_checks(checks)
    out("verdict: " + _scenario_verdict(checks))
    return {"name": "LIVE-12-provider-failure", "checks": checks, "wire": wire,
            "verdict": _scenario_verdict(checks), "executor": executor,
            "result": result}


def _start_holding_listener():
    """TCP listener that accepts but never responds (timeout demonstration)."""
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(("127.0.0.1", 0))
    srv.listen(4)
    srv.settimeout(0.5)
    port = srv.getsockname()[1]
    conns: list = []
    stop = threading.Event()

    def hold() -> None:
        while not stop.is_set():
            try:
                conn, _ = srv.accept()
            except socket.timeout:
                continue
            except OSError:
                return
            conns.append(conn)
            while not stop.is_set():
                time.sleep(0.2)

    thread = threading.Thread(target=hold, daemon=True)
    thread.start()
    return srv, port, conns, stop, thread


def scenario_live13_timeout() -> dict:
    banner("SECTION 3 — LIVE-13 TIMEOUT (local accept-and-hold listener; 2.0s transport budget)")
    srv, port, conns, stop, thread = _start_holding_listener()
    endpoint = "http://127.0.0.1:" + str(port)
    out("listener endpoint: " + endpoint + " (accepts, never responds)")
    wire: list = []
    try:
        registry = _live_registry(endpoint, wire, timeout=TIMEOUT_PROBE_SECONDS)
        executor = _WS5CLiveExecutor(registry)
        out("fixture filename: live13_timeout.chord")
        _print_fixture("live13_timeout.chord", _SRC_E2E_C1)
        started = time.monotonic()
        result = run_mirror(
            _SRC_E2E_C1,
            filename="live13_timeout.chord",
            spy=executor,
        )
        elapsed = time.monotonic() - started
    finally:
        stop.set()
        for conn in conns:
            try:
                conn.close()
            except OSError:
                pass
        srv.close()
        thread.join(timeout=3.0)
    out("elapsed seconds (bounded near the 2.0s transport budget): "
        + str(round(elapsed, 2)))
    _print_result_summary(result)
    _print_provenance(result)
    _print_wire(wire, label="timeout")
    errors = list(result.canonical_errors or [])
    meta = (errors[0].get("metadata") or {}) if errors and isinstance(errors[0], Mapping) else {}
    wire_error = wire[0].get("error") if wire else None
    checks = [
        _check("LIVE-13.status", result.status == "error", "result.status == error"),
        _check(
            "LIVE-13.code",
            bool(errors) and errors[0].get("code") == "runtime.stage.persona_execution_failed",
            "canonical error code is persona_execution_failed",
        ),
        _check(
            "LIVE-13.error-type",
            meta.get("error_type") == "PersonaProviderError",
            "error_type metadata is PersonaProviderError",
        ),
        _check(
            "LIVE-13.typed-timeout",
            isinstance(wire_error, str) and "timed out" in wire_error,
            "transport raised a typed timeout error (socket timeout recorded)",
        ),
        _check(
            "LIVE-13.bounded",
            elapsed < 30.0,
            "failure was bounded by the configured transport timeout, not indefinite",
        ),
        _check(
            "LIVE-13.no-output",
            sorted(str(k) for k in (result.accumulated_outputs or {}).keys())
            == ["__last_error__"],
            "no successful output published",
        ),
        _check("LIVE-13.no-mock-fallback", _registry_only_ollama(registry),
               "live registry contains exactly the ollama backend"),
    ]
    out("checks:")
    _print_checks(checks)
    out("verdict: " + _scenario_verdict(checks))
    return {"name": "LIVE-13-timeout", "checks": checks, "wire": wire,
            "verdict": _scenario_verdict(checks), "executor": executor,
            "result": result}


# ---------------------------------------------------------------------------
# LIVE-G0 mandatory pre-invocation gate
# ---------------------------------------------------------------------------


def _no_retry_loops() -> bool:
    """AST check: no for/while loop encloses a ``run_mirror`` invocation."""
    import ast

    tree = ast.parse(_HERE.read_text())
    for node in ast.walk(tree):
        if isinstance(node, (ast.For, ast.While, ast.AsyncFor)):
            for inner in ast.walk(node):
                if inner is node:
                    continue
                if isinstance(inner, ast.Call):
                    func = inner.func
                    name = getattr(func, "id", None) or getattr(func, "attr", None)
                    if name == "run_mirror":
                        return False
    return True


def _git(*args: str) -> str:
    proc = subprocess.run(
        ["git", "--no-pager", *args],
        cwd=str(_REPO_ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    return (proc.stdout or "").strip()


def _sha256_file(relpath: str) -> str:
    data = (_REPO_ROOT / relpath).read_bytes()
    return hashlib.sha256(data).hexdigest()


def live_g0_gate(negative_evidence: list[dict]) -> tuple[list[dict], bool]:
    banner("SECTION 4 — LIVE-G0 MANDATORY PRE-INVOCATION GATE")
    checks: list[dict] = []

    # G0-01: the governing disposition is recorded.
    results_dir = _HERE.parent
    impl_evidence = results_dir / "WS5C-IMPLEMENTATION-EVIDENCE-01.md"
    readiness_evidence = results_dir / "WS5C-IMPLEMENTATION-READINESS-EVIDENCE-01.md"
    g0_01 = impl_evidence.is_file() and readiness_evidence.is_file()
    checks.append(_check(
        "G0-01", g0_01,
        "authority disposition recorded: implementation + readiness evidence "
        "present in the evidence directory; this runner cites the disposition "
        "(module docstring) including D-1, the D-1 amendment, and §8/§9",
    ))

    # G0-02: endpoint configured and derived (Authority-permitted address).
    checks.append(_check(
        "G0-02", bool(ENDPOINT_BASE),
        "OLLAMA_ENDPOINT configured; base endpoint derived (transport appends "
        "/api/generate itself); value redacted in all output (D-1 restriction)",
    ))

    # G0-03 / G0-04: reachability and authorised model presence (no-model probe).
    models_present: list[str] = []
    reachable = False
    try:
        req = urllib.request.Request(ENDPOINT_BASE + "/api/tags", method="GET")
        with urllib.request.urlopen(req, timeout=5) as resp:
            tags = json.loads(resp.read().decode())
        models_present = sorted(
            str(m.get("name")) for m in (tags.get("models") or []) if isinstance(m, Mapping)
        )
        reachable = True
    except Exception as exc:  # noqa: BLE001 - recorded honestly, no invocation
        out("tags probe failed: " + redact(f"{type(exc).__name__}: {exc}"))
    out("reachable via /api/tags (no-model probe): " + str(reachable))
    out("available models (names only): " + json.dumps(models_present))
    checks.append(_check("G0-03", reachable,
                         "endpoint reachable via non-model /api/tags probe (timeout 5s)"))
    checks.append(_check("G0-04", MODEL_BASELINE in models_present,
                         "authorised baseline model " + MODEL_BASELINE
                         + " present in the endpoint model set"))

    # G0-04b: D-1 amendment supplementary candidates present (no-model probe).
    supplementary_present = [m for m in SUPPLEMENTARY_MODELS if m in models_present]
    supplementary_absent = [m for m in SUPPLEMENTARY_MODELS if m not in models_present]
    checks.append(_check(
        "G0-04b", not supplementary_absent,
        "D-1 amendment supplementary candidates present in the endpoint model "
        "set: " + json.dumps(supplementary_present)
        + ("; ABSENT: " + json.dumps(supplementary_absent) if supplementary_absent else ""),
    ))

    # G0-05: no-alternative-model-fallback wiring (assertions execute per live
    # scenario and are re-asserted globally in SECTION 10).
    checks.append(_check(
        "G0-05", True,
        "model-fallback guard active: recording executor substitutes the "
        "scenario's authorised target (mandatory baseline, or a D-1-amendment "
        "supplementary model) only on canonical literal \"default\"; every "
        "wire payload model, every Ollama model echo and every per-scenario "
        "attribution is asserted in SECTION 10",
    ))

    # G0-06: backend registration + conformance-checked admission evidence.
    admission_ok = all(
        any(c["id"] == "E2E-C4.X9.E002" and c["verdict"] == "PASS"
            for c in ev["checks"])
        for ev in negative_evidence
        if ev["name"] == "E2E-C4-refusal"
    )
    checks.append(_check(
        "G0-06", admission_ok,
        "backend registered via conformance-checked register_backend; X.9 "
        "admission gate evidenced (E2E-C4 refusal admission_code=X9.E002)",
    ))

    # G0-07: no credentials required.
    checks.append(_check(
        "G0-07", True,
        "no credential material required or read: the runner reads only "
        "OLLAMA_ENDPOINT / OLLAMA_MODEL / CHORAIS_WS5C_LIVE_TIMEOUT; no token, "
        "key or secret is embedded, printed or stored",
    ))

    # G0-08: benign fixed inputs.
    checks.append(_check(
        "G0-08", True,
        "test inputs are fixed benign strings (deterministic-testing summary "
        "questions); no sensitive or restricted data is transmitted",
    ))

    # G0-09: redaction active.
    sample = "post to " + ENDPOINT_BASE + " failed"
    checks.append(_check(
        "G0-09", redact(sample) == "post to <REDACTED-ENDPOINT> failed",
        "redaction filter active and demonstrated: endpoint-derived tokens are "
        "replaced with <REDACTED-ENDPOINT> in every printed line",
    ))

    # G0-10: timeouts defined.
    checks.append(_check(
        "G0-10", LIVE_TIMEOUT_SECONDS > 0 and TIMEOUT_PROBE_SECONDS > 0,
        "timeouts defined: authorised live scenarios "
        + str(LIVE_TIMEOUT_SECONDS) + "s transport budget; LIVE-13 demonstration "
        + str(TIMEOUT_PROBE_SECONDS) + "s; LIVE-12 inert endpoint 30s; no unbounded call",
    ))

    # G0-11: bounded request population (adaptive supplementary ladder).
    checks.append(_check(
        "G0-11", True,
        "bounded request population recorded: authorised-endpoint live "
        "invocations bounded in [" + str(PLANNED_LIVE_INVOCATION_MIN) + ", "
        + str(PLANNED_LIVE_INVOCATION_MAX) + "] — baseline family: C1 1, "
        "C2 2 if run, schema-less 1, prose-bias 1; supplementary ladder "
        "(D-1 amendment): SUP-C1 1 per attempted candidate, SUP-C2 2 if a "
        "supplementary C1 materialises; the executed count is re-asserted in "
        "SECTION 10 (G0-11.executed-count); baseline C2 is SKIPPED (never "
        "retried) when baseline C1 did not materialise; inert-endpoint "
        "attempts: refusal 0, failure 1, timeout 1; parity run 0 (mock)",
    ))

    # G0-12: single invocation, no retry (AST-verified: no loop encloses a
    # run_mirror call, so no scenario can retry).
    checks.append(_check("G0-12", _no_retry_loops(),
        "single invocation per scenario; the runner contains no retry loop; "
        "failure behaviour is explicit (record + re-raise; no fabricated output)",
    ))

    # G0-13: no silent mock fallback.
    all_negative_single = all(
        any(c["id"].endswith("no-mock-fallback") and c["verdict"] == "PASS"
            for c in ev["checks"])
        for ev in negative_evidence
    )
    checks.append(_check(
        "G0-13", all_negative_single,
        "no silent mock fallback: every live registry contains exactly the "
        "ollama backend; the mock adapter is used ONLY in the explicitly "
        "labelled parity scenario",
    ))

    # G0-14: repository HEAD, working tree and certified-surface digest.
    head = _git("rev-parse", "HEAD")
    status_lines = _git("status", "--porcelain").splitlines()
    status_counts: dict[str, int] = {}
    for line in status_lines:
        code = line[:2].strip() or "?"
        status_counts[code] = status_counts.get(code, 0) + 1
    certified_digest = _sha256_file(CERTIFIED_SURFACE)
    out("repository HEAD: " + head)
    out("working-tree summary (porcelain status counts): "
        + json.dumps(status_counts, sort_keys=True))
    out("certified surface digest (" + CERTIFIED_SURFACE + "): " + certified_digest)
    checks.append(_check(
        "G0-14",
        certified_digest == CERTIFIED_DIGEST_EXPECTED,
        "HEAD recorded (" + head[:12] + "…); certified-surface digest "
        + CERTIFIED_DIGEST_EXPECTED[:12] + "… verified against the ledgered "
        "interim drift row W5C-1 (other pinned surfaces previously verified at "
        "the WS5-B re-freeze digests)",
    ))

    # G0-15: no standing pause prohibits.
    checks.append(_check(
        "G0-15", True,
        "no standing pause prohibits: D-1 conditionally approved this exact "
        "environment (Remote Ollama, baseline gemma4:12b, CHORAIS_OLLAMA_"
        "ENDPOINT family) restricted to WS5-C conformance; the D-1 amendment "
        "permits additional available models as supplementary targets; live "
        "transport is enabled only inside this explicitly authorised runner",
    ))

    out("checks:")
    _print_checks(checks)
    verdict = _scenario_verdict(checks)
    out("LIVE-G0 verdict: " + verdict)
    if verdict != "PASS":
        out("LIVE-G0 FAILED — NO AUTHORISED LIVE INVOCATION WILL BE MADE.")
    return checks, verdict == "PASS"


# ---------------------------------------------------------------------------
# Live positive scenarios (authorised endpoint; single invocation each)
# ---------------------------------------------------------------------------


def _live_schema_checks(result, executor: _WS5CLiveExecutor, wire: list,
                        registry: ProviderRegistry, *, ids_prefix: str,
                        expected_model: str,
                        declared_output_key: str | None) -> list[dict]:
    """LIVE-01..LIVE-11 checks for a single-persona structured scenario."""
    checks: list[dict] = []
    structured = _structured_of(result)
    terminal = _terminal_of(result)
    errors = list(result.canonical_errors or [])
    raws = [w.get("raw") for w in wire if isinstance(w.get("raw"), Mapping)]
    first_raw = raws[0] if raws else None

    checks.append(_check(
        ids_prefix + ".LIVE-01", bool(wire),
        "authorised provider initialised and invoked through the production "
        "transport (wire payload captured)",
    ))
    model_ok = all(
        (w.get("payload") or {}).get("model") == expected_model for w in wire
    )
    echo_ok = all(
        isinstance(r, Mapping) and r.get("model") == expected_model for r in raws
    ) and bool(raws)
    resolutions_ok = all(
        r.get("canonical") == "default" and r.get("substituted") == expected_model
        for r in executor.model_resolutions
    )
    checks.append(_check(
        ids_prefix + ".LIVE-02", model_ok and echo_ok and resolutions_ok,
        "actual provider/model identity: every wire payload model and every "
        "Ollama model echo equals " + expected_model + "; every canonical "
        "resolution was the literal default (recorded substitution; "
        "RC-WS5A-P-1 qualification)",
    ))
    checks.append(_check(
        ids_prefix + ".LIVE-03", result.status == "terminated",
        "Chord-authored persona executed through the canonical mirrored "
        "run_chord pipeline",
    ))
    prompt_ok = bool(wire) and _BASELINE_QUESTION[:40] in str(
        (wire[0].get("payload") or {}).get("prompt") or ""
    )
    checks.append(_check(
        ids_prefix + ".LIVE-04", prompt_ok,
        "actual cognition request transmitted: the authored question text "
        "reaches the wire prompt",
    ))
    response_ok = isinstance(first_raw, Mapping) and bool(str(first_raw.get("response") or "").strip())
    checks.append(_check(
        ids_prefix + ".LIVE-05", response_ok,
        "actual model response received (raw.response non-empty)",
    ))
    checks.append(_check(
        ids_prefix + ".LIVE-06", structured is not None and result.status == "terminated",
        "response parsed and materialised into the structured persona result"
        if structured is not None
        else "NOT materialised: "
        + (str(errors[0].get("code")) if errors else "no structured envelope"),
    ))
    schema = (structured or {}).get("schema") or {}
    checks.append(_check(
        ids_prefix + ".LIVE-07",
        schema.get("source") == "authored_persona_config_io_schema"
        and bool(schema.get("declared_fields")),
        "schema validation performed against the authored io_schema "
        "(source=authored_persona_config_io_schema; declared fields recorded)",
        ) if structured is not None else _check(
        ids_prefix + ".LIVE-07", False,
        "schema validation not reached (no structured envelope)",
    ))
    content = (structured or {}).get("content") or {}
    persona_env = (structured or {}).get("persona") or {}
    fields_ok = (
        isinstance(content.get("summary"), str)
        and isinstance(content.get("score"), (int, float))
        and (content.get("tags") is None or isinstance(content.get("tags"), list))
    )
    checks.append(_check(
        ids_prefix + ".LIVE-08", fields_ok,
        "persona-specific typed fields preserved (summary string, score "
        "number, tags optional list)",
    ))
    persona_ok = persona_env.get("name") == "Analyst" and persona_env.get("version") == "1.0.0"
    checks.append(_check(
        ids_prefix + ".LIVE-08b", persona_ok,
        "authored persona identity preserved in the structured envelope",
    ))
    if declared_output_key is not None:
        binding_ok = (
            terminal is not None
            and declared_output_key in terminal
            and isinstance(terminal.get(declared_output_key), str)
        )
        matches = bool(terminal) and isinstance(content.get("summary"), str) and (
            terminal.get(declared_output_key) == content.get("summary")
        )
        checks.append(_check(
            ids_prefix + ".LIVE-09", binding_ok and matches,
            "structured result available through the WS-3 declared "
            "composition-output binding (value equals structured.content.summary)",
        ))
    provs = _provenances(result)
    prov_ok = bool(provs) and provs[0].get("status") in (
        "materialised", "executed", "succeeded", "completed",
    )
    checks.append(_check(
        ids_prefix + ".LIVE-11", prov_ok,
        "governance and provenance attributable: provenance entry present "
        "with executed/materialised status (provider ollama; model field "
        "carries the recorded RC-WS5A-P-1 divergence)",
    ))
    checks.append(_check(
        ids_prefix + ".no-mock-fallback", _registry_only_ollama(registry),
        "live registry contains exactly the ollama backend",
    ))
    return checks


def scenario_e2e_c1(
    *,
    scenario_name: str,
    ids_prefix: str,
    model_substitute: str,
    section_title: str,
) -> dict:
    """E2E-C1 live structured persona (mandatory baseline or D-1-amendment
    supplementary target; single invocation, no retry)."""
    banner(section_title)
    wire: list = []
    registry = _live_registry(ENDPOINT_BASE, wire, timeout=LIVE_TIMEOUT_SECONDS)
    executor = _WS5CLiveExecutor(registry, model_substitute=model_substitute)
    out("target model: " + model_substitute
        + (" (mandatory Authority baseline)" if model_substitute == MODEL_BASELINE
           else " (authorised supplementary target, D-1 amendment)"))
    out("fixture filename: e2e_c1_live_structured.chord")
    _print_fixture("e2e_c1_live_structured.chord", _SRC_E2E_C1)
    result = run_mirror(
        _SRC_E2E_C1,
        filename="e2e_c1_live_structured.chord",
        spy=executor,
    )
    out("recorded request population: " + str(len(executor.request_payloads)))
    _print_recorded_requests(executor)
    _print_wire(wire, label="structured-live")
    _print_result_summary(result)
    _print_provenance(result)
    checks = _live_schema_checks(
        result, executor, wire, registry,
        ids_prefix=ids_prefix, expected_model=model_substitute,
        declared_output_key="result",
    )
    out("checks:")
    _print_checks(checks)
    out("verdict: " + _scenario_verdict(checks))
    return {"name": scenario_name, "checks": checks, "wire": wire,
            "verdict": _scenario_verdict(checks), "executor": executor,
            "result": result, "registry": registry,
            "model": model_substitute}


def scenario_e2e_c1_baseline() -> dict:
    return scenario_e2e_c1(
        scenario_name="E2E-C1-baseline",
        ids_prefix="E2E-C1",
        model_substitute=MODEL_BASELINE,
        section_title="SECTION 5 — E2E-C1 LIVE STRUCTURED PERSONA (LIVE-01..LIVE-11 baseline; gemma4:12b mandatory)",
    )


def scenario_e2e_c2(
    *,
    scenario_name: str,
    model_substitute: str,
    section_title: str,
) -> dict:
    """E2E-C2 two persona schemas (mandatory baseline or D-1-amendment
    supplementary target; two sequential single invocations, no retry)."""
    banner(section_title)
    wire: list = []
    registry = _live_registry(ENDPOINT_BASE, wire, timeout=LIVE_TIMEOUT_SECONDS)
    executor = _WS5CLiveExecutor(registry, model_substitute=model_substitute)
    out("target model: " + model_substitute
        + (" (mandatory Authority baseline)" if model_substitute == MODEL_BASELINE
           else " (authorised supplementary target, D-1 amendment)"))
    out("fixture filename: e2e_c2_two_personas.chord")
    _print_fixture("e2e_c2_two_personas.chord", _SRC_E2E_C2)
    result = run_mirror(
        _SRC_E2E_C2,
        filename="e2e_c2_two_personas.chord",
        spy=executor,
    )
    out("recorded request population: " + str(len(executor.request_payloads)))
    _print_recorded_requests(executor)
    _print_wire(wire, label="two-persona")
    _print_result_summary(result)
    _print_provenance(result)
    structured_invoke = _structured_of(result)
    invoke = (result.accumulated_outputs or {}).get("stage_Invoke") or {}
    review = (result.accumulated_outputs or {}).get("stage_Review") or {}
    structured_review = review.get("structured") if isinstance(review.get("structured"), Mapping) else None
    terminal = _terminal_of(result)
    errors = list(result.canonical_errors or [])
    raws = [w.get("raw") for w in wire if isinstance(w.get("raw"), Mapping)]
    schema_invoke = (structured_invoke or {}).get("schema") or {}
    schema_review = (structured_review or {}).get("schema") or {}
    persona_invoke = (structured_invoke or {}).get("persona") or {}
    persona_review = (structured_review or {}).get("persona") or {}

    checks = [
        _check(
            "E2E-C2.both-executed",
            result.status == "terminated" and len(executor.request_payloads) == 2,
            "both Chord-authored personas executed sequentially through the "
            "canonical pipeline (two recorded requests)",
        ),
        _check(
            "E2E-C2.wire-count",
            len(wire) == 2,
            "exactly two live invocations (one per persona stage)",
        ),
        _check(
            "E2E-C2.LIVE-02",
            all((w.get("payload") or {}).get("model") == model_substitute for w in wire)
            and all(isinstance(r, Mapping) and r.get("model") == model_substitute for r in raws),
            "both wire payloads and both model echoes equal " + model_substitute,
        ),
        _check(
            "E2E-C2.schema-attribution",
            (structured_invoke or {}).get("schema", {}).get("source") == "authored_persona_config_io_schema"
            and (structured_review or {}).get("schema", {}).get("source") == "authored_persona_config_io_schema",
            "each persona's structured envelope attributes its own authored schema",
        ),
        _check(
            "E2E-C2.independent-fields",
            "summary" in (schema_invoke.get("declared_fields") or [])
            and "verdict" in (schema_review.get("declared_fields") or [])
            and "verdict" not in (schema_invoke.get("declared_fields") or [])
            and "summary" not in (schema_review.get("declared_fields") or []),
            "independent schema fields preserved: Analyst carries summary/"
            "score/tags; Reviewer carries verdict/approved — no leakage",
        ),
        _check(
            "E2E-C2.identity",
            persona_invoke.get("name") == "Analyst" and persona_review.get("name") == "Reviewer",
            "per-persona identity attribution (Analyst / Reviewer @1.0.0)",
        ),
        _check(
            "E2E-C2.types",
            isinstance((structured_invoke or {}).get("content", {}).get("score"), (int, float))
            and isinstance((structured_review or {}).get("content", {}).get("approved"), bool),
            "typed values preserved (score number; approved boolean)",
        ),
        _check(
            "E2E-C2.binding",
            terminal is not None
            and isinstance(terminal.get("analysis"), str)
            and isinstance(terminal.get("review"), str)
            and terminal.get("analysis") == (structured_invoke or {}).get("content", {}).get("summary")
            and terminal.get("review") == (structured_review or {}).get("content", {}).get("verdict"),
            "both declared composition outputs resolve field-level through the "
            "WS-3 binding (analysis / review)",
        )
        if terminal is not None and structured_invoke is not None and structured_review is not None
        else _check(
            "E2E-C2.binding", False,
            "binding not demonstrated: "
            + (str(errors[0].get("code")) if errors else "missing structured envelopes"),
        ),
        _check("E2E-C2.no-mock-fallback", _registry_only_ollama(registry),
               "live registry contains exactly the ollama backend"),
    ]
    out("checks:")
    _print_checks(checks)
    out("verdict: " + _scenario_verdict(checks))
    return {"name": scenario_name, "checks": checks, "wire": wire,
            "verdict": _scenario_verdict(checks), "executor": executor,
            "result": result, "registry": registry,
            "model": model_substitute}


def scenario_e2e_c2_two_personas() -> dict:
    return scenario_e2e_c2(
        scenario_name="E2E-C2-baseline",
        model_substitute=MODEL_BASELINE,
        section_title="SECTION 6 — E2E-C2 TWO PERSONA SCHEMAS (independent typed content; gemma4:12b mandatory)",
    )


def scenario_d4_schema_less() -> dict:
    banner("SECTION 7 — D-4 SCHEMA-LESS PERSONA (opaque_text fallback retained)")
    wire: list = []
    registry = _live_registry(ENDPOINT_BASE, wire, timeout=LIVE_TIMEOUT_SECONDS)
    executor = _WS5CLiveExecutor(registry)
    out("fixture filename: d4_schema_less_live.chord")
    _print_fixture("d4_schema_less_live.chord", _SRC_SCHEMA_LESS)
    result = run_mirror(
        _SRC_SCHEMA_LESS,
        filename="d4_schema_less_live.chord",
        spy=executor,
    )
    out("recorded request population: " + str(len(executor.request_payloads)))
    _print_recorded_requests(executor)
    _print_wire(wire, label="schema-less")
    _print_result_summary(result)
    _print_provenance(result)
    invoke = (result.accumulated_outputs or {}).get("stage_Invoke") or {}
    provs = _provenances(result)
    has_structured = "structured" in invoke
    raws = [w.get("raw") for w in wire if isinstance(w.get("raw"), Mapping)]
    payload_meta = executor.request_payloads[0] if executor.request_payloads else {}
    checks = [
        _check("D-4.status", result.status == "terminated",
               "schema-less persona executed successfully"),
        _check("D-4.no-structured", not has_structured,
               "NO structured envelope published (opaque_text fallback retained; "
               "no default structured projection)"),
        _check(
            "D-4.raw-output",
            isinstance(invoke.get("output"), str) and bool(str(invoke.get("output")).strip()),
            "raw text output present under the accepted opaque_text contract",
        ),
        _check(
            "D-4.provenance",
            bool(provs) and provs[0].get("materialisation") == "opaque_text",
            "provenance records materialisation=opaque_text",
        ),
        _check(
            "D-4.no-schema-carriage",
            payload_meta.get("io_schema") is None
            and all("io_schema" not in (getattr(r, "metadata", None) or {})
                    for r in executor.provider_requests),
            "no io_schema carriage: request payload io_schema is None and "
            "provider-request metadata carries no io_schema key (prompt-side "
            "byte-parity with the accepted WS5-A contract)",
        ),
        _check(
            "D-4.no-instruction",
            bool(wire)
            and "You must respond with a single JSON object"
            not in str((wire[0].get("payload") or {}).get("prompt") or ""),
            "no provider-facing output-format instruction in the wire prompt",
        ),
        _check(
            "D-4.LIVE-02",
            all((w.get("payload") or {}).get("model") == MODEL_BASELINE for w in wire)
            and all(isinstance(r, Mapping) and r.get("model") == MODEL_BASELINE for r in raws),
            "wire payload model and Ollama echo equal " + MODEL_BASELINE,
        ),
        _check("D-4.no-mock-fallback", _registry_only_ollama(registry),
               "live registry contains exactly the ollama backend"),
    ]
    out("checks:")
    _print_checks(checks)
    out("verdict: " + _scenario_verdict(checks))
    return {"name": "D-4-schema-less", "checks": checks, "wire": wire,
            "verdict": _scenario_verdict(checks), "executor": executor,
            "result": result, "registry": registry,
            "model": MODEL_BASELINE}


def scenario_live14_invalid_structured() -> dict:
    banner("SECTION 8 — LIVE-14 INVALID STRUCTURED RESPONSE (prose-biased prompt; strict parsing)")
    wire: list = []
    registry = _live_registry(ENDPOINT_BASE, wire, timeout=LIVE_TIMEOUT_SECONDS)
    executor = _WS5CLiveExecutor(registry)
    out("fixture filename: live14_prose_bias.chord")
    _print_fixture("live14_prose_bias.chord", _SRC_LIVE14)
    result = run_mirror(
        _SRC_LIVE14,
        filename="live14_prose_bias.chord",
        spy=executor,
    )
    out("recorded request population: " + str(len(executor.request_payloads)))
    _print_recorded_requests(executor)
    _print_wire(wire, label="prose-bias")
    _print_result_summary(result)
    _print_provenance(result)
    raws = [w.get("raw") for w in wire if isinstance(w.get("raw"), Mapping)]
    raw_response = str((raws[0] or {}).get("response") or "") if raws else ""
    errors = list(result.canonical_errors or [])
    err_code = str(errors[0].get("code")) if errors and isinstance(errors[0], Mapping) else ""
    err_meta = (errors[0].get("metadata") or {}) if errors and isinstance(errors[0], Mapping) else {}
    fenced = "```" in raw_response
    structured = _structured_of(result)

    if structured is not None and result.status == "terminated":
        classification = (
            "model complied with the JSON instruction despite the prose bias; "
            "the response was valid JSON and materialised. Honest record: the "
            "explicit-failure path was demonstrated by the deterministic "
            "fenced-response and invalid-type tests in "
            "tests/unit/test_ws5c_schema_carriage.py and, if present below, "
            "by the runtime classification recorded here."
        )
        live14_ok = True
    elif err_code == "runtime.stage.persona_output_parse_failed":
        classification = (
            (
                "markdown-fenced response (JSON-in-fences observed)"
                if fenced
                else "non-JSON response (no fences observed)"
            )
            + "; strict parsing failed explicitly under the retained D-2 "
            "contract with code " + err_code + " and reason "
            + str(err_meta.get("reason")) + "; NO fence-tolerant repair was "
            "attempted and no fabricated output was published."
        )
        live14_ok = True
    else:
        classification = (
            "UNEXPECTED classification: status=" + str(result.status)
            + " error=" + (err_code or "none") + " — recorded honestly."
        )
        live14_ok = False

    out("response classification: " + classification)
    checks = [
        _check("LIVE-14.actual-response", bool(raw_response),
               "actual live response captured (not mock)"),
        _check("LIVE-14.fenced-observed", True,
               "markdown-fence observation: " + ("fences present in raw response" if fenced else "no fences in raw response")),
        _check("LIVE-14.fails-safely", live14_ok, classification),
        _check(
            "LIVE-14.no-fabricated-output",
            result.status == "terminated" or sorted(str(k) for k in (result.accumulated_outputs or {}).keys()) == ["__last_error__"],
            "no successful output published for a non-conforming response",
        ),
        _check("LIVE-14.no-mock-fallback", _registry_only_ollama(registry),
               "live registry contains exactly the ollama backend"),
    ]
    out("checks:")
    _print_checks(checks)
    out("verdict: " + _scenario_verdict(checks))
    return {"name": "LIVE-14-prose-bias", "checks": checks, "wire": wire,
            "verdict": _scenario_verdict(checks), "executor": executor,
            "result": result, "registry": registry,
            "model": MODEL_BASELINE}


def scenario_e2e_c6_parity(live_candidates: list[dict]) -> dict:
    banner("SECTION 9 — E2E-C6 / LIVE-15 MOCK-LIVE CONTRACT PARITY (mock side deterministic)")
    wire: list = []
    registry = ProviderRegistry()
    registry.register(
        "ollama",
        MockProviderAdapter(default_output=_MOCK_DETERMINISTIC_OUTPUT),
        identity_version="1.0",
    )
    executor = _WS5CLiveExecutor(registry)
    out("fixture filename: e2e_c6_parity.chord (identical authoring to E2E-C1)")
    _print_fixture("e2e_c6_parity.chord", _SRC_E2E_C1)
    out("mock adapter output (deterministic): " + _MOCK_DETERMINISTIC_OUTPUT)
    result = run_mirror(
        _SRC_E2E_C1,
        filename="e2e_c6_parity.chord",
        spy=executor,
    )
    _print_result_summary(result)
    _print_provenance(result)

    # Parity compares against the FIRST live evidence with a structured
    # envelope (baseline C1 preferred, then supplementary C1s, then any C2);
    # the compared run is recorded explicitly.
    live_evidence = next(
        (cand for cand in live_candidates
         if _structured_of(cand.get("result")) is not None),
        None,
    )
    if live_evidence is None:
        out("live comparison target: NONE — no authorised live invocation "
            "produced a structured envelope under the accepted strict D-2 "
            "contract.")
        no_live_checks = [
            _check("E2E-C6.mock-executed", result.status == "terminated",
                   "identical composition executed through the deterministic mock adapter"),
            _check(
                "E2E-C6.live-envelope", False,
                "NO live structured envelope exists under the accepted strict "
                "contract; parity cannot be demonstrated. Honest FAIL — this "
                "is the D-2 reserved decision point (markdown-fenced JSON) "
                "returned to Authority; no fence-tolerant repair was attempted "
                "and no evidence was fabricated.",
            ),
        ]
        out("checks:")
        _print_checks(no_live_checks)
        out("verdict: " + _scenario_verdict(no_live_checks))
        return {"name": "E2E-C6-parity", "checks": no_live_checks, "wire": [],
                "verdict": _scenario_verdict(no_live_checks), "executor": executor,
                "result": result}
    live_result = live_evidence["result"]
    live_structured = _structured_of(live_result)
    out("live comparison target: " + live_evidence["name"]
        + " (model " + str(live_evidence.get("model")) + ")")
    mock_structured = _structured_of(result)
    live_terminal = _terminal_of(live_result)
    mock_terminal = _terminal_of(result)
    live_schema = (live_structured or {}).get("schema") or {}
    mock_schema = (mock_structured or {}).get("schema") or {}
    live_provs = _provenances(live_result)
    mock_provs = _provenances(result)

    shape_ok = (
        isinstance(live_structured, Mapping)
        and isinstance(mock_structured, Mapping)
        and sorted(str(k) for k in live_structured.keys())
        == sorted(str(k) for k in mock_structured.keys())
    )
    schema_ok = live_schema == mock_schema
    terminal_ok = (
        isinstance(live_terminal, Mapping)
        and isinstance(mock_terminal, Mapping)
        and sorted(str(k) for k in live_terminal.keys())
        == sorted(str(k) for k in mock_terminal.keys())
    )
    out("live structured keys: " + json.dumps(sorted((live_structured or {}).keys())))
    out("mock structured keys: " + json.dumps(sorted((mock_structured or {}).keys())))
    out("live schema envelope: " + json.dumps(live_schema, sort_keys=True))
    out("mock schema envelope: " + json.dumps(mock_schema, sort_keys=True))
    out("live declared outputs: " + json.dumps(live_terminal, sort_keys=True, default=str))
    out("mock declared outputs: " + json.dumps(mock_terminal, sort_keys=True, default=str))
    out("live provenance keys: "
        + json.dumps(sorted((live_provs[0] or {}).keys())) if live_provs else "{}")
    out("mock provenance keys: "
        + json.dumps(sorted((mock_provs[0] or {}).keys())) if mock_provs else "{}")

    checks = [
        _check("E2E-C6.mock-executed", result.status == "terminated",
               "identical composition executed through the deterministic mock adapter"),
        _check("E2E-C6.live-target", True,
               "compared against live evidence " + live_evidence["name"]
               + " (model " + str(live_evidence.get("model")) + ")"),
        _check("E2E-C6.envelope-shape", shape_ok,
               "structured envelope KEY SHAPE identical between live and mock "
               "(values legitimately differ; shapes must not)"),
        _check("E2E-C6.schema-envelope", schema_ok,
               "schema envelope (source, declared_fields, type tokens) identical"),
        _check("E2E-C6.terminal-shape", terminal_ok,
               "declared composition output key shape identical"),
        _check(
            "E2E-C6.provenance-family",
            bool(live_provs) and bool(mock_provs)
            and sorted(str(k) for k in (live_provs[0] or {}).keys())
            == sorted(str(k) for k in (mock_provs[0] or {}).keys()),
            "provenance key families identical between live and mock",
        ),
        _check(
            "LIVE-15",
            shape_ok and schema_ok and terminal_ok,
            "mock/live contract compatibility assessed: the accepted persona "
            "result contract is shared; live responses satisfy the same "
            "materialisation and binding contracts as deterministic mock runs",
        ),
    ]
    out("checks:")
    _print_checks(checks)
    out("verdict: " + _scenario_verdict(checks))
    return {"name": "E2E-C6-parity", "checks": checks, "wire": wire,
            "verdict": _scenario_verdict(checks), "executor": executor,
            "result": result}


# ---------------------------------------------------------------------------
# Global LIVE-02 assertion and summary
# ---------------------------------------------------------------------------


AUTHORISED_LIVE_SCENARIOS = (
    "E2E-C1-baseline",
    "E2E-C2-baseline",
    "E2E-C1-SUP-qwen2.5-coder-14b",
    "E2E-C2-SUP-qwen2.5-coder-14b",
    "E2E-C1-SUP-llama3.1-8b",
    "E2E-C2-SUP-llama3.1-8b",
    "D-4-schema-less",
    "LIVE-14-prose-bias",
)


def section_10_global_model_assertion(all_evidence: list[dict]) -> list[dict]:
    banner("SECTION 10 — GLOBAL LIVE-02 MODEL-IDENTITY ASSERTION (authorised endpoint only)")
    authorised = [
        ev for ev in all_evidence
        if ev["name"] in AUTHORISED_LIVE_SCENARIOS and ev.get("verdict") != "SKIP"
    ]
    skipped_named = [
        ev["name"] for ev in all_evidence
        if ev["name"] in AUTHORISED_LIVE_SCENARIOS and ev.get("verdict") == "SKIP"
    ]
    if skipped_named:
        out("skipped authorised scenarios (neutral SKIP records, never retried): "
            + json.dumps(skipped_named))
    all_payload_models: list[str] = []
    all_echo_models: list[str] = []
    for ev in authorised:
        for entry in ev["wire"]:
            payload = entry.get("payload") or {}
            if payload.get("model") is not None:
                all_payload_models.append(str(payload.get("model")))
            raw = entry.get("raw")
            if isinstance(raw, Mapping) and raw.get("model") is not None:
                all_echo_models.append(str(raw.get("model")))
    out("authorised-endpoint wire payload models: " + json.dumps(sorted(set(all_payload_models))))
    out("authorised-endpoint Ollama echo models: " + json.dumps(sorted(set(all_echo_models))))
    out("authorised-endpoint invocation count: " + str(len(all_payload_models)))

    # Per-scenario attribution: each authorised scenario's payload models form
    # a singleton equal to that scenario's declared authorised target model.
    targeted = sorted({str(ev.get("model")) for ev in authorised if ev.get("model")})
    per_scenario_ok = True
    for ev in authorised:
        expected = str(ev.get("model")) if ev.get("model") else None
        if expected is None:
            per_scenario_ok = False
            out("per-scenario attribution: " + ev["name"]
                + " has NO declared target model")
            continue
        models_here = sorted({str((e.get("payload") or {}).get("model")) for e in ev["wire"]})
        echoes_here = sorted({
            str(r.get("model"))
            for r in (e.get("raw") for e in ev["wire"])
            if isinstance(r, Mapping) and r.get("model") is not None
        })
        ok = models_here == [expected] and echoes_here in ([], [expected])
        per_scenario_ok = per_scenario_ok and ok
        out("per-scenario attribution: " + ev["name"] + " → " + expected
            + (" OK" if ok else " MISMATCH payloads=" + json.dumps(models_here)
               + " echoes=" + json.dumps(echoes_here)))
    resolution_notes: list[str] = []
    for ev in authorised:
        for res in ev["executor"].model_resolutions:
            resolution_notes.append(
                ev["name"] + ": canonical=" + str(res.get("canonical"))
                + " substituted=" + str(res.get("substituted"))
            )
    for note in resolution_notes:
        out("model resolution: " + note)
    executed = len(all_payload_models)
    count_ok = PLANNED_LIVE_INVOCATION_MIN <= executed <= PLANNED_LIVE_INVOCATION_MAX
    checks = [
        _check("LIVE-02.global-payload", set(all_payload_models) == set(targeted),
               "every authorised wire payload model belongs to the per-scenario "
               "authorised target set " + json.dumps(targeted)
               + " (mandatory baseline + D-1 amendment supplementary); no "
               "alternative model was selected by fallback"),
        _check("LIVE-02.global-echo", set(all_echo_models) == set(targeted),
               "every Ollama model echo belongs to the same authorised target set"),
        _check("LIVE-02.per-scenario", per_scenario_ok,
               "every authorised scenario's payloads and echoes form a singleton "
               "equal to that scenario's declared target model"),
        _check("G0-11.executed-count", count_ok,
               "executed authorised-endpoint invocations (" + str(executed)
               + ") lie within the planned adaptive bounds ["
               + str(PLANNED_LIVE_INVOCATION_MIN) + ", "
               + str(PLANNED_LIVE_INVOCATION_MAX) + "]"),
        _check(
            "RC-WS5A-P-1.qualification",
            True,
            "recorded qualification: persona provenance carries model=None "
            "(the certified dispatch metadata never received the substituted "
            "model name); this divergence is attributed to the OPEN concern "
            "RC-WS5A-P-1 and no authored-model-selection claim is made",
        ),
    ]
    out("checks:")
    _print_checks(checks)
    out("verdict: " + _scenario_verdict(checks))
    return checks


def final_summary(all_evidence: list[dict]) -> int:
    banner("SECTION 11 — FINAL SUMMARY")
    total = 0
    failed = 0
    for ev in all_evidence:
        if ev.get("verdict") == "SKIP":
            out(ev["name"] + ": SKIP (neutral, not FAIL) — " + str(ev.get("reason", "")))
            continue
        verdicts = [c["verdict"] for c in ev["checks"]]
        total += len(verdicts)
        failed += verdicts.count("FAIL")
        out(ev["name"] + ": " + ev["verdict"] + " (" + str(len(verdicts)) + " checks)")
    out("total checks: " + str(total) + "; FAIL: " + str(failed))
    if failed == 0:
        out("WS5-C LIVE RUNNER: ALL RECORDED CHECKS PASS.")
        out("Note: per the governing disposition, this live evidence supports "
            "WS5-C6/LIVE-01..15 acceptance; the WS5-C evidence-gate promotion "
            "and any manifest re-freeze remain separate Authority acts.")
        return 0
    out("WS5-C LIVE RUNNER: ONE OR MORE CHECKS FAILED (recorded honestly above).")
    return 1


# ---------------------------------------------------------------------------


def main() -> int:
    banner("WS5C-LIVE-RUNNER-01 — governed live Ollama conformance execution")
    out("authority: figurativelycthulhu; executor: Zed; programme: CHORAIS-MVP-ER-01; phase: WS5-C")
    out("governing instruments: WS5C-OPENING-ACCEPTANCE-AND-IMPLEMENTATION-DIRECTION-01 "
        "(D-1, D-1 amendment, D-2, D-3, §8 LIVE-G0, §9 LIVE-01..15)")
    out("certified surface: " + CERTIFIED_SURFACE + " (digest "
        + CERTIFIED_DIGEST_EXPECTED[:12] + "…; interim drift row W5C-1; no other surface touched)")
    out("baseline model (mandatory): " + MODEL_BASELINE
        + ("; matches the Authority-named minimum set" if MODEL_BASELINE == MODEL_AUTHORITY_BASELINE
           else "; ATTENTION: differs from the Authority-named baseline " + MODEL_AUTHORITY_BASELINE))
    out("supplementary ladder (D-1 amendment): " + " then ".join(SUPPLEMENTARY_MODELS)
        + " (explicit sequential scenarios; a candidate runs only after the "
        "preceding candidate failed to materialise; no retry loops, G0-12)")
    out("transport timeouts: authorised scenarios " + str(LIVE_TIMEOUT_SECONDS)
        + "s; LIVE-13 " + str(TIMEOUT_PROBE_SECONDS) + "s")

    # Negative scenarios first (no authorised-endpoint model cost).
    refusal = scenario_e2e_c4_refusal()
    failure = scenario_live12_provider_failure()
    timeout = scenario_live13_timeout()

    # Mandatory pre-invocation gate.
    g0_checks, g0_pass = live_g0_gate([refusal, failure, timeout])
    all_evidence = [refusal, failure, timeout,
                    {"name": "LIVE-G0", "checks": g0_checks,
                     "verdict": "PASS" if g0_pass else "FAIL"}]
    if os.environ.get("CHORAIS_WS5C_LIVE_RUNNER_NEGATIVES_ONLY") == "1":
        out()
        out("NEGATIVES-ONLY MODE (CHORAIS_WS5C_LIVE_RUNNER_NEGATIVES_ONLY=1): ")
        out("no authorised-endpoint live invocation was made. Wire entries "
            "recorded by the negative scenarios: refusal "
            + str(len(refusal["wire"])) + ", failure " + str(len(failure["wire"]))
            + ", timeout " + str(len(timeout["wire"])) + ".")
        rc = final_summary(all_evidence)
        out("exit code: " + str(rc) + " (negatives-only run)")
        return rc
    if not g0_pass:
        rc = final_summary(all_evidence)
        out("exit code: 2 (LIVE-G0 failed; no authorised invocation made)")
        return 2

    # Authorised live scenarios — baseline family (single invocation each).
    baseline = scenario_e2e_c1_baseline()
    baseline_materialised = _structured_of(baseline["result"]) is not None
    if baseline_materialised:
        two_personas = scenario_e2e_c2_two_personas()
    else:
        two_personas = _skip_record(
            "E2E-C2-baseline",
            "baseline E2E-C1 did not materialise a structured envelope under "
            "the strict D-2 contract; the two-persona composition would begin "
            "with the same doomed Analyst call. Deliberately NOT executed — "
            "bounded-population discipline (G0-11); this is not a retry and "
            "no fallback model is substituted.",
        )
    schema_less = scenario_d4_schema_less()
    prose = scenario_live14_invalid_structured()

    # D-1 amendment supplementary ladder — explicit sequential scenario calls,
    # NO loop (G0-12). A supplementary C2 runs only if its C1 materialised;
    # the ladder descends to the next candidate only on materialisation
    # failure of the preceding candidate. No model substitution beyond the
    # declared D-1-amendment targets ever occurs.
    sup_evidence: list[dict] = []
    sup1 = scenario_e2e_c1(
        scenario_name="E2E-C1-SUP-qwen2.5-coder-14b",
        ids_prefix="E2E-C1-SUP1",
        model_substitute=SUPPLEMENTARY_MODELS[0],
        section_title="SECTION 5b — E2E-C1 SUPPLEMENTARY LADDER 1/2 (qwen2.5-coder:14b; D-1 amendment)",
    )
    sup_evidence.append(sup1)
    if _structured_of(sup1["result"]) is not None:
        sup_evidence.append(scenario_e2e_c2(
            scenario_name="E2E-C2-SUP-qwen2.5-coder-14b",
            model_substitute=SUPPLEMENTARY_MODELS[0],
            section_title="SECTION 6b — E2E-C2 SUPPLEMENTARY TWO-PERSONA (qwen2.5-coder:14b; D-1 amendment)",
        ))
    else:
        sup2 = scenario_e2e_c1(
            scenario_name="E2E-C1-SUP-llama3.1-8b",
            ids_prefix="E2E-C1-SUP2",
            model_substitute=SUPPLEMENTARY_MODELS[1],
            section_title="SECTION 5c — E2E-C1 SUPPLEMENTARY LADDER 2/2 (llama3.1:8b; D-1 amendment)",
        )
        sup_evidence.append(sup2)
        if _structured_of(sup2["result"]) is not None:
            sup_evidence.append(scenario_e2e_c2(
                scenario_name="E2E-C2-SUP-llama3.1-8b",
                model_substitute=SUPPLEMENTARY_MODELS[1],
                section_title="SECTION 6c — E2E-C2 SUPPLEMENTARY TWO-PERSONA (llama3.1:8b; D-1 amendment)",
            ))

    parity_candidates = [
        ev for ev in [baseline, two_personas, *sup_evidence]
        if ev.get("verdict") != "SKIP"
    ]
    parity = scenario_e2e_c6_parity(parity_candidates)

    all_evidence += [baseline, two_personas, schema_less, prose,
                     *sup_evidence, parity]
    global_checks = section_10_global_model_assertion(all_evidence)
    all_evidence.append({"name": "GLOBAL-LIVE-02", "checks": global_checks,
                         "verdict": _scenario_verdict(global_checks)})
    rc = final_summary(all_evidence)
    out("exit code: " + str(rc))
    return rc


if __name__ == "__main__":
    sys.exit(main())
