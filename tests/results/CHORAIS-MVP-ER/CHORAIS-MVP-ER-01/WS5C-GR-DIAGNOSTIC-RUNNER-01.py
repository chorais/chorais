#!/usr/bin/env python3
"""WS5C-GR-DIAGNOSTIC-RUNNER-01 — WS5-C generation-robustness diagnostics.

Governing instruments:
  AUTHORITY-CHORAIS-MVP-ER-01-WS5C-LIVE-STRUCTURED-OUTPUT-CORRECTIVE-ASSESSMENT-01
  ADDENDUM WS5-C-LIVE-GENERATION-ROBUSTNESS-01 (GR-01..GR-20, GR-D1..D10)
  ADDENDUM WS5-C-EXECUTION-MEMORY-DETERMINISM-01 (EMD gates; investigation only)

Scope (addendum §1): diagnostic investigation ONLY. No runtime correction, no
runtime modification, no manifest modification, no automatic retry, no
response repair. The sole runtime surface change in the working tree remains
the ledgered WS5-C schema carriage (W5C-1) in persona_executor.py.

Execution route: the canonical ``run_chord`` bootstrap pipeline mirrored via
``tests.unit.test_ws5a_persona_e2e.run_mirror`` (the accepted WS5-A/WS5-B/WS5-C
route; ``run_chord.py`` is XM8-pinned — recorded qualification), with the
production Ollama transport behind a recording/override poster. The poster is
RUNNER-LOCAL evidence tooling: it records the wire payload (declared
generation settings) and MAY apply an explicitly recorded effective-temperature
override for the §5 controlled comparison. No repository file is modified.

Ladder discipline: every live invocation is an EXPLICIT SEQUENTIAL
``run_mirror`` call. No for/while loop may enclose a ``run_mirror`` call
(AST-checked in preflight). There is NO retry of any invocation.

Redaction: every output line passes through ``redact()``; no endpoint value
may appear in source, log or evidence (D-1 restriction preserved).

Usage:
  python3 WS5C-GR-DIAGNOSTIC-RUNNER-01.py --mock-only   # preflight + corruption suite
  python3 WS5C-GR-DIAGNOSTIC-RUNNER-01.py               # full: + live batches
"""

from __future__ import annotations

import ast
import copy
import json
import os
import subprocess
import sys
import urllib.request
from pathlib import Path
from typing import Any, Mapping

_HERE = Path(__file__).resolve()
_REPO_ROOT = _HERE
for _candidate in _HERE.parents:
    if (_candidate / "chorais" / "runtime" / "persona_executor.py").is_file() and (
        _candidate / "tests"
    ).is_dir():
        _REPO_ROOT = _candidate
        break
sys.path.insert(0, str(_REPO_ROOT))

from chorais.providers.ollama_llm import OllamaLLMProviderBackend  # noqa: E402
from chorais.providers.ollama_runtime_transport import (  # noqa: E402
    OllamaHTTPTransport,
)
from chorais.providers.registry import ProviderRegistry  # noqa: E402
from chorais.runtime.persona_executor import PersonaExecutor  # noqa: E402
from tests.unit.test_ws5a_persona_e2e import (  # noqa: E402
    _first_error,
    _provenances,
    _spy_for,
    run_mirror,
)

# ---------------------------------------------------------------------------
# Environment and authorised configuration
# ---------------------------------------------------------------------------

OLLAMA_ENDPOINT_RAW = (os.environ.get("OLLAMA_ENDPOINT") or "").strip()
_base = OLLAMA_ENDPOINT_RAW.rstrip("/")
if _base.endswith("/api/generate"):
    _base = _base[: -len("/api/generate")]
ENDPOINT_BASE = _base.rstrip("/")

LIVE_TIMEOUT_SECONDS = float(os.environ.get("CHORAIS_WS5C_LIVE_TIMEOUT", "600") or "600")

MODEL_BASELINE = (os.environ.get("OLLAMA_MODEL") or "").strip() or "gemma4:12b"
MODEL_AUTHORITY_BASELINE = "gemma4:12b"
SUPPLEMENTARY_MODELS = ["qwen2.5-coder:14b", "llama3.1:8b"]

# HEAD moved 9e6bdbb7… → 6217047b… on 2026-12-16 by commit "Add docs-import
# skill (DOCS-IMPORT-SKILL-01)": a SINGLE additive .agents/skills/docs-import/
# SKILL.md file. No runtime, pinned-surface or manifest impact (verified by
# git show --stat; manifest digest and certified-surface digests reverified
# by preflight). Head baseline updated with this attribution.
EXPECTED_HEAD = "6217047b1753cb224bf1e887cace9e41903f4dbe"
CERTIFIED_SURFACE = "chorais/runtime/persona_executor.py"
CERTIFIED_DIGEST_LEDGERED = (
    "947431ac52c358df1f515df8c2d3f0f9db277fa0b146b463bbdc167699017aa7"
)
MANIFEST_EXPECTED = (
    "73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255"
)
MANIFEST_MEMBERSHIP = 398

# GR-D1 experiment plan — recorded BEFORE testing (addendum §5).
# The runtime's existing default temperature is 0.0 (persona_executor.py
# provider_cfg.get("temperature", 0.0)); the adapter forwards float(temperature)
# unchanged (ollama_llm.py). No seed or other sampling parameter is forwarded
# by the existing transport (GR-01/GR-02 audit finding).
TEMP_DECLARED_DEFAULT = 0.0          # the currently accepted default
TEMP_NONZERO = 0.7                   # the ONE bounded non-zero value (§5)
REPEATS_PER_CELL = 2                 # identical-request repeatability (§4/§6)
LIVE_INVOCATION_MIN = 12             # bounds for the GLOBAL population gate
LIVE_INVOCATION_MAX = 20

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


def _check(cid: str, ok: bool, note: str) -> dict:
    return {"id": cid, "ok": bool(ok), "note": note}


def _print_checks(checks: list) -> None:
    for c in checks:
        out("  [" + ("PASS" if c["ok"] else "FAIL") + "] " + c["id"] + " — " + c["note"])


def _all_ok(checks: list) -> bool:
    return all(c["ok"] for c in checks)


# ---------------------------------------------------------------------------
# Recording apparatus (runner-local observation; certified file intact)
# ---------------------------------------------------------------------------


class _WS5CGRExecutor(PersonaExecutor):
    """Recording subclass: observes request construction, never alters it.

    Performs the same authorised model-resolution substitution as the
    WS5C-LIVE-RUNNER-01 executor: the canonical ``_resolve_model`` result is
    forwarded UNCHANGED unless it is the literal "default", in which case the
    target model is substituted and recorded (RC-WS5A-P-1 qualification).
    """

    def __init__(self, *args: Any, model_substitute: str = MODEL_BASELINE, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._model_substitute = model_substitute
        self.request_payloads: list[dict] = []
        self.model_resolutions: list[dict] = []

    def _to_provider_request(self, provider_name, model_name, request_payload):
        self.request_payloads.append(copy.deepcopy(request_payload))
        return super()._to_provider_request(provider_name, model_name, request_payload)

    def _resolve_model(self, persona_ir, context) -> str:
        canonical = super()._resolve_model(persona_ir, context)
        if canonical == "default":
            self.model_resolutions.append(
                {"canonical": canonical, "substituted": self._model_substitute}
            )
            return self._model_substitute
        self.model_resolutions.append({"canonical": canonical, "substituted": None})
        return canonical


def _make_override_poster(real_transport: OllamaHTTPTransport, wire: list, *, temp_override: float | None):
    """Recording poster with an OPTIONAL diagnostic effective-temperature
    override. The override exists ONLY inside this runner (never in the
    runtime); the declared temperature is always recorded alongside the
    effective one so GR-13 attribution distinguishes declared vs effective."""

    def poster(payload: dict) -> dict:
        declared = ((payload.get("options") or {}).get("temperature"))
        effective = declared
        if temp_override is not None:
            options = dict(payload.get("options") or {})
            options["temperature"] = float(temp_override)
            payload = dict(payload)
            payload["options"] = options
            effective = float(temp_override)
        try:
            raw = real_transport(payload)
        except Exception as exc:  # noqa: BLE001 - recorded (redacted) then re-raised
            wire.append({
                "payload": payload, "raw": None,
                "error": redact(f"{type(exc).__name__}: {exc}"),
                "declared_temperature": declared,
                "effective_temperature": effective,
            })
            raise
        wire.append({
            "payload": payload, "raw": raw, "error": None,
            "declared_temperature": declared,
            "effective_temperature": effective,
        })
        return raw

    return poster


def _real_transport_for(endpoint: str, timeout: float) -> OllamaHTTPTransport:
    return OllamaHTTPTransport(endpoint, timeout_seconds=timeout)


def _live_registry(endpoint: str, wire: list, *, timeout: float, temp_override: float | None = None) -> ProviderRegistry:
    """Registry containing EXACTLY the production Ollama backend."""
    registry = ProviderRegistry()
    transport = OllamaHTTPTransport(
        endpoint,
        poster=_make_override_poster(_real_transport_for(endpoint, timeout), wire, temp_override=temp_override),
        timeout_seconds=timeout,
    )
    backend = OllamaLLMProviderBackend(transport=transport)
    registry.register_backend("ollama", backend, identity_version="1.0")
    assert set(registry.list_providers()) == {"ollama"}, sorted(registry.list_providers())
    return registry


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

_OLLAMA_PROVIDERS = (
    "  providers {\n"
    "    ollama: {\n"
    '      provider_id: "ollama"\n'
    "    }\n"
    "  }\n"
)

_MOCK_PROVIDERS = (
    "  providers {\n"
    "    mock-llm: {\n"
    '      provider_id: "mock-llm"\n'
    '      model: "mock-model"\n'
    "    }\n"
    "  }\n"
)

_BASELINE_QUESTION = (
    "Summarise the benefit of deterministic mock-provider testing in runtime "
    "conformance work, in one or two sentences, and rate its importance from "
    "0 to 1."
)

# §6 permitted perturbations (schema and task UNCHANGED; recorded before use).
Q_WS = (
    "Summarise  the benefit of deterministic mock-provider testing in runtime "
    "conformance work,  in one or two sentences,  and rate its importance "
    "from 0 to 1."
)
Q_EQUIV = (
    "Explain briefly why deterministic mock-provider testing helps runtime "
    "conformance work, and give that an importance rating between 0 and 1."
)
Q_REORDER = (
    "Rate the importance of deterministic mock-provider testing for runtime "
    "conformance work from 0 to 1, then summarise its benefit in one or two "
    "sentences."
)


def _structured_src(question: str, *, providers_block: str, persona: str = "Analyst") -> str:
    return (
        "persona > cognition " + persona + "@1.0.0 {\n"
        "  description: \"Generation-robustness diagnostic persona.\"\n"
        "  reasoning_modality: \"analytical\"\n"
        "}\n"
        "\n"
        "persona > config " + persona + "@1.0.0 {\n"
        + _RESEARCH_SCHEMA_BODY +
        "}\n"
        "\n"
        "scena > Demo@1.0.0 {\n"
        + providers_block +
        "  stage Invoke : persona {\n"
        "    " + persona + "(question: \"" + question + "\")\n"
        "    goto End\n"
        "  }\n"
        "  stage End {\n"
        "  }\n"
        "  run {\n"
        "    chorus: PatternChorus@1.0.0\n"
        "  }\n"
        "}\n"
        "\n"
        "chorus > PatternChorus@1.0.0 {}\n"
    )


# ---------------------------------------------------------------------------
# Response classification and runtime-outcome extraction
# ---------------------------------------------------------------------------

_FENCE_LEAD = "```"


def classify_raw(text: Any) -> dict:
    """Classify a raw provider response (GR-07). Never repairs anything."""
    if text is None:
        return {"class": "transport-error", "valid_json": False}
    s = str(text).strip()
    if not s:
        return {"class": "empty", "valid_json": False}
    if s.startswith(_FENCE_LEAD):
        inner = s[3:]
        if inner.lower().startswith("json"):
            inner = inner[4:]
        inner = inner.lstrip(" \t")
        if inner.startswith("\n"):
            inner = inner[1:]
        close = inner.find(_FENCE_LEAD)
        body = inner[:close] if close >= 0 else inner
        try:
            doc = json.loads(body)
            return {"class": "markdown-fenced", "valid_json": True, "doc_kind": type(doc).__name__}
        except Exception:
            return {"class": "markdown-fenced", "valid_json": False}
    if s[0] not in "{[":
        return {"class": "non-json-prose", "valid_json": False}
    try:
        doc = json.loads(s)
    except Exception:
        return {"class": "invalid-json", "valid_json": False}
    if isinstance(doc, dict) and isinstance(doc.get("outputs"), Mapping) and isinstance(
        doc["outputs"].get("fields"), Mapping
    ):
        return {"class": "schema-wrapper-mirrored", "valid_json": True}
    return {"class": "direct-json", "valid_json": True, "doc_kind": type(doc).__name__}


def _runtime_outcome(result) -> dict:
    """Runtime-side classification of a mirrored execution (never fabricates)."""
    if result.status == "terminated":
        acc = result.accumulated_outputs or {}
        stage = acc.get("stage_Invoke") or {}
        structured = stage.get("structured") if isinstance(stage, Mapping) else None
        if structured is not None:
            return {
                "outcome": "materialised",
                "code": None,
                "content_keys": sorted((structured.get("content") or {}).keys()),
            }
        return {"outcome": "no-structured-envelope", "code": None, "content_keys": None}
    err = _first_error(result) or {}
    provs = _provenances(result)
    mat = provs[0].get("materialisation") if provs else None
    return {
        "outcome": "failed",
        "code": err.get("code"),
        "reason": (err.get("metadata") or {}).get("reason"),
        "detail": (err.get("metadata") or {}).get("detail"),
        "materialisation": mat,
    }


# ---------------------------------------------------------------------------
# Preflight (GR §10 safeguards)
# ---------------------------------------------------------------------------


def _sha256(path: str) -> str:
    import hashlib
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _no_retry_ast_check() -> bool:
    """AST check: no for/while loop encloses a ``run_mirror`` invocation."""
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, (ast.For, ast.While, ast.AsyncFor)):
            for sub in ast.walk(node):
                if isinstance(sub, ast.Call):
                    fn = sub.func
                    name = fn.id if isinstance(fn, ast.Name) else (
                        fn.attr if isinstance(fn, ast.Attribute) else None
                    )
                    if name == "run_mirror":
                        return False
    return True


def preflight(*, live: bool) -> tuple[list, bool]:
    checks: list = []
    head = subprocess.run(
        ["git", "log", "-1", "--format=%H"], cwd=str(_REPO_ROOT),
        capture_output=True, text=True,
    ).stdout.strip()
    checks.append(_check("GR-G0.head", head == EXPECTED_HEAD,
                         "repository HEAD " + head + " matches the recorded implementation baseline"))
    manifest_digest = _sha256(str(_REPO_ROOT / "tests/fixtures/mvp/lockdown_manifest.json"))
    try:
        manifest = json.loads((_REPO_ROOT / "tests/fixtures/mvp/lockdown_manifest.json").read_text())
        membership = len(manifest.get("files") or [])
        status = manifest.get("status")
    except Exception:
        membership, status = -1, "?"
    checks.append(_check("GR-G0.manifest",
                         manifest_digest == MANIFEST_EXPECTED and membership == MANIFEST_MEMBERSHIP and status == "locked",
                         "XM8 manifest digest " + manifest_digest[:16] + "…, membership "
                         + str(membership) + ", status " + str(status)
                         + " — UNCHANGED, re-freeze DEFERRED (Authority directive)"))
    certified = _sha256(str(_REPO_ROOT / CERTIFIED_SURFACE))
    checks.append(_check("GR-G0.certified-surface", certified == CERTIFIED_DIGEST_LEDGERED,
                         CERTIFIED_SURFACE + " at ledgered W5C-1 digest " + certified[:16]
                         + "… (no further certified-surface modification)"))
    checks.append(_check("GR-G0.no-retry-ast", _no_retry_ast_check(),
                         "no for/while loop encloses any run_mirror invocation (no retry discipline)"))
    endpoint = (os.environ.get("OLLAMA_ENDPOINT") or "").strip()
    checks.append(_check("GR-G0.endpoint-configured", bool(endpoint) if live else True,
                         "OLLAMA_ENDPOINT is configured (value never printed)" if live
                         else "mock-only mode: endpoint not required"))
    r = redact(ENDPOINT_BASE)
    checks.append(_check("GR-G0.redaction", "<REDACTED-ENDPOINT>" in r and r != ENDPOINT_BASE,
                         "redaction self-check: endpoint-derived tokens are replaced in output"))
    models_needed = [MODEL_AUTHORITY_BASELINE] + SUPPLEMENTARY_MODELS
    if live:
        try:
            with urllib.request.urlopen(ENDPOINT_BASE + "/api/tags", timeout=10) as resp:
                tags = json.loads(resp.read().decode("utf-8"))
            present = {m.get("model") or m.get("name") for m in tags.get("models") or []}
            missing = [m for m in models_needed if m not in present]
            checks.append(_check("GR-G0.models-present", not missing,
                                 "authorised models present on the endpoint via non-model /api/tags probe"
                                 + (("; MISSING: " + ", ".join(missing)) if missing
                                    else "; no alternative or fallback model is selected")))
        except Exception as exc:  # noqa: BLE001
            checks.append(_check("GR-G0.models-present", False,
                                 "endpoint probe failed: " + redact(f"{type(exc).__name__}: {exc}")))
    else:
        checks.append(_check("GR-G0.models-present", True, "mock-only mode: skipped"))
    checks.append(_check("GR-G0.plan-recorded", True,
                         "declared experiment plan: default temperature " + repr(TEMP_DECLARED_DEFAULT)
                         + " (the runtime's existing default); one bounded non-zero value "
                         + repr(TEMP_NONZERO) + " (recorded BEFORE testing); repeats per cell "
                         + str(REPEATS_PER_CELL) + "; authorised models: " + MODEL_AUTHORITY_BASELINE
                         + " (mandatory baseline) + " + ", ".join(SUPPLEMENTARY_MODELS)
                         + " (D-1 amendment supplementary targets)"))
    ok = _all_ok(checks)
    return checks, ok


# ---------------------------------------------------------------------------
# SECTION 2 — mock corruption suite (GR-D5; no live invocation)
# ---------------------------------------------------------------------------

_MOCK_CASES: list[tuple[str, str, str, str]] = [
    # (case id, crafted output, expected code prefix, expected origin)
    ("invalid-json", "definitely not json at all",
     "runtime.stage.persona_output_parse_failed", "parsing"),
    ("truncated-json", '{"summary": "partial", "score": 0.',
     "runtime.stage.persona_output_parse_failed", "parsing"),
    ("markdown-fenced-json", '```json\n{"summary": "fenced", "score": 0.5}\n```',
     "runtime.stage.persona_output_parse_failed", "parsing"),
    ("missing-required-field", json.dumps({"score": 0.5}),
     "runtime.stage.persona_output_schema_failed", "schema validation"),
    ("wrong-field-type", json.dumps({"summary": 123, "score": 0.5}),
     "runtime.stage.persona_output_schema_failed", "schema validation"),
    ("schema-wrapper-mirrored", json.dumps({"outputs": {"fields": {"summary": "w", "score": 0.5}}}),
     "runtime.stage.persona_output_schema_failed", "schema validation"),
    ("empty-response", "",
     "runtime.stage.persona_output_parse_failed", "parsing"),
    ("valid-control", json.dumps({"summary": "ok", "score": 0.75, "tags": ["a"]}),
     "MATERIALISED", "none"),
]


def _gr_mock(case_id: str, crafted: str, expected_code: str, expected_origin: str):
    """Single explicit mock corruption execution (no retry; no loop encloses
    this call — the no-retry AST check requires explicit sequential cases)."""
    spy = _spy_for({"mock-llm": crafted})
    result = run_mirror(
        _structured_src("hi", providers_block=_MOCK_PROVIDERS),
        filename="gr_corruption_" + case_id + ".chord",
        spy=spy,
    )
    outcome = _runtime_outcome(result)
    if expected_code == "MATERIALISED":
        ok = outcome["outcome"] == "materialised"
        note = "control case materialised a typed structured envelope"
    else:
        ok = outcome["outcome"] == "failed" and outcome.get("code") == expected_code
        note = ("explicit failure preserved: code=" + str(outcome.get("code"))
                + " reason=" + str(outcome.get("reason"))
                + " origin=" + expected_origin)
        # GR-12: raw response text must never be embedded in evidence.
        # (A crafted empty string is a substring of everything; the embedding
        # check is vacuous for it and is satisfied by definition.)
        if crafted:
            ok = ok and crafted not in json.dumps(result.canonical_errors or [])
    raw_class = classify_raw(crafted)
    record = {
        "case": case_id, "raw_class": raw_class["class"],
        "runtime": outcome, "origin": expected_origin,
    }
    check = _check("GR-D5." + case_id, ok, note)
    return record, check


def mock_corruption_suite() -> tuple[list, list]:
    banner("SECTION 2 — MOCK CORRUPTION AND UNREADABLE-RESPONSE SUITE (GR-D5; no live invocation)")
    checks: list = []
    records: list = []
    # Eight EXPLICIT sequential cases — unrolled by hand so no for/while loop
    # ever encloses a run_mirror invocation (no-retry discipline, GR-16).
    record, check = _gr_mock(*_MOCK_CASES[0])
    records.append(record); checks.append(check)
    record, check = _gr_mock(*_MOCK_CASES[1])
    records.append(record); checks.append(check)
    record, check = _gr_mock(*_MOCK_CASES[2])
    records.append(record); checks.append(check)
    record, check = _gr_mock(*_MOCK_CASES[3])
    records.append(record); checks.append(check)
    record, check = _gr_mock(*_MOCK_CASES[4])
    records.append(record); checks.append(check)
    record, check = _gr_mock(*_MOCK_CASES[5])
    records.append(record); checks.append(check)
    record, check = _gr_mock(*_MOCK_CASES[6])
    records.append(record); checks.append(check)
    record, check = _gr_mock(*_MOCK_CASES[7])
    records.append(record); checks.append(check)
    _print_checks(checks)
    out("verdict: " + ("PASS" if _all_ok(checks) else "FAIL"))
    return checks, records


# ---------------------------------------------------------------------------
# Live batches — explicit sequential ladder (NO loops around run_mirror)
# ---------------------------------------------------------------------------


def _gr_live(*, label: str, model: str, temp_override: float | None,
             question: str, prompt_class: str) -> dict:
    wire: list = []
    registry = _live_registry(ENDPOINT_BASE, wire,
                              timeout=LIVE_TIMEOUT_SECONDS,
                              temp_override=temp_override)
    executor = _WS5CGRExecutor(registry, model_substitute=model)
    out("[" + label + "] model=" + model
        + " declared_temp=" + repr(TEMP_DECLARED_DEFAULT)
        + " effective_temp=" + repr(temp_override if temp_override is not None else TEMP_DECLARED_DEFAULT)
        + " prompt_class=" + prompt_class + " — single invocation, no retry")
    result = run_mirror(
        _structured_src(question, providers_block=_OLLAMA_PROVIDERS),
        filename="gr_live_" + label + ".chord",
        spy=executor,
    )
    _ALL_WIRE_SETS.append(wire)
    raw_entry = wire[0] if wire else {}
    raw_text = None
    if raw_entry.get("raw") is not None:
        raw_text = (raw_entry["raw"] or {}).get("response")
    raw_class = classify_raw(raw_text)
    outcome = _runtime_outcome(result)
    payload = raw_entry.get("payload") or {}
    record = {
        "label": label, "model": model,
        "wire_model": payload.get("model"),
        "echo_model": (raw_entry.get("raw") or {}).get("model") if raw_entry.get("raw") else None,
        "declared_temperature": raw_entry.get("declared_temperature"),
        "effective_temperature": raw_entry.get("effective_temperature"),
        "num_predict": (payload.get("options") or {}).get("num_predict"),
        "prompt_class": prompt_class,
        "raw_class": raw_class,
        "runtime": outcome,
        "output_length": len(str(raw_text)) if raw_text is not None else 0,
        "transport_error": raw_entry.get("error"),
    }
    out("    raw_class=" + raw_class["class"] + " valid_json=" + str(raw_class["valid_json"])
        + " outcome=" + str(outcome.get("outcome"))
        + " code=" + str(outcome.get("code"))
        + " reason=" + str(outcome.get("reason"))
        + " declared_temp=" + repr(record["declared_temperature"])
        + " effective_temp=" + repr(record["effective_temperature"])
        + " output_length=" + str(record["output_length"]))
    return record


def integrity_check(record: dict) -> tuple[bool, str]:
    """GR-12: no false successful materialisation.

    A runtime materialised outcome REQUIRES the raw response to have been
    valid parseable JSON (direct-json or schema-wrapper-mirrored). A fenced,
    prose, invalid or empty raw response can NEVER produce success."""
    rc = record["raw_class"]["class"]
    outcome = record["runtime"]["outcome"]
    if outcome == "materialised":
        if rc not in ("direct-json", "schema-wrapper-mirrored"):
            return False, (record["label"] + ": INTEGRITY FAILURE — materialised outcome "
                           "over a non-parseable raw response (" + rc + ")")
        return True, record["label"] + ": materialised over parseable JSON (" + rc + ")"
    return True, record["label"] + ": outcome " + outcome + " over raw class " + rc


def temperature_zero_baseline() -> tuple[list, list]:
    banner("SECTION 3 — TEMPERATURE-ZERO BASELINE (GR-D2; declared default "
           + repr(TEMP_DECLARED_DEFAULT) + ", NO override; 2 repeats per model)")
    records: list = []
    r = _gr_live(label="t0-baseline-r1", model=MODEL_AUTHORITY_BASELINE,
                 temp_override=None, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    r = _gr_live(label="t0-baseline-r2", model=MODEL_AUTHORITY_BASELINE,
                 temp_override=None, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    r = _gr_live(label="t0-sup1-r1", model=SUPPLEMENTARY_MODELS[0],
                 temp_override=None, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    r = _gr_live(label="t0-sup1-r2", model=SUPPLEMENTARY_MODELS[0],
                 temp_override=None, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    r = _gr_live(label="t0-sup2-r1", model=SUPPLEMENTARY_MODELS[1],
                 temp_override=None, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    r = _gr_live(label="t0-sup2-r2", model=SUPPLEMENTARY_MODELS[1],
                 temp_override=None, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    checks: list = []
    for rec in records:
        checks.append(_check("GR-03." + rec["label"],
                             rec["effective_temperature"] == TEMP_DECLARED_DEFAULT,
                             "effective temperature recorded from the wire: "
                             + repr(rec["effective_temperature"])))
        ok, note = integrity_check(rec)
        checks.append(_check("GR-12." + rec["label"], ok, note))
        checks.append(_check("GR-02." + rec["label"], rec["num_predict"] is not None,
                             "sampling parameters on the wire: temperature="
                             + repr(rec["declared_temperature"]) + " num_predict="
                             + repr(rec["num_predict"]) + " (no seed forwarded — GR-01/GR-02 audit finding)"))
    _print_checks(checks)
    out("verdict: " + ("PASS" if _all_ok(checks) else "FAIL"))
    return checks, records


def temperature_nonzero_comparison() -> tuple[list, list]:
    banner("SECTION 4 — CONTROLLED NON-ZERO TEMPERATURE COMPARISON (GR-D3; declared "
           + repr(TEMP_DECLARED_DEFAULT) + ", effective override " + repr(TEMP_NONZERO)
           + "; 2 repeats per model)")
    records: list = []
    r = _gr_live(label="t07-baseline-r1", model=MODEL_AUTHORITY_BASELINE,
                 temp_override=TEMP_NONZERO, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    r = _gr_live(label="t07-baseline-r2", model=MODEL_AUTHORITY_BASELINE,
                 temp_override=TEMP_NONZERO, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    r = _gr_live(label="t07-sup1-r1", model=SUPPLEMENTARY_MODELS[0],
                 temp_override=TEMP_NONZERO, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    r = _gr_live(label="t07-sup1-r2", model=SUPPLEMENTARY_MODELS[0],
                 temp_override=TEMP_NONZERO, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    r = _gr_live(label="t07-sup2-r1", model=SUPPLEMENTARY_MODELS[1],
                 temp_override=TEMP_NONZERO, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    r = _gr_live(label="t07-sup2-r2", model=SUPPLEMENTARY_MODELS[1],
                 temp_override=TEMP_NONZERO, question=_BASELINE_QUESTION, prompt_class="base")
    records.append(r)
    checks: list = []
    for rec in records:
        checks.append(_check("GR-05." + rec["label"],
                             rec["declared_temperature"] == TEMP_DECLARED_DEFAULT
                             and rec["effective_temperature"] == TEMP_NONZERO,
                             "declared " + repr(rec["declared_temperature"]) + " vs effective "
                             + repr(rec["effective_temperature"])
                             + " (runner-local diagnostic override; runtime untouched)"))
        ok, note = integrity_check(rec)
        checks.append(_check("GR-12." + rec["label"], ok, note))
    _print_checks(checks)
    out("verdict: " + ("PASS" if _all_ok(checks) else "FAIL"))
    return checks, records


def input_perturbation() -> tuple[list, list]:
    banner("SECTION 5 — INPUT PERTURBATION (GR-D4; baseline model, declared default "
           + repr(TEMP_DECLARED_DEFAULT) + "): whitespace / equivalent wording / reordered instructions")
    records: list = []
    r = _gr_live(label="perturb-identical-r3", model=MODEL_AUTHORITY_BASELINE,
                 temp_override=None, question=_BASELINE_QUESTION, prompt_class="identical-repeat")
    records.append(r)
    r = _gr_live(label="perturb-whitespace", model=MODEL_AUTHORITY_BASELINE,
                 temp_override=None, question=Q_WS, prompt_class="whitespace")
    records.append(r)
    r = _gr_live(label="perturb-equivalent", model=MODEL_AUTHORITY_BASELINE,
                 temp_override=None, question=Q_EQUIV, prompt_class="equivalent-wording")
    records.append(r)
    r = _gr_live(label="perturb-reordered", model=MODEL_AUTHORITY_BASELINE,
                 temp_override=None, question=Q_REORDER, prompt_class="reordered-instructions")
    records.append(r)
    checks: list = []
    for rec in records:
        ok, note = integrity_check(rec)
        checks.append(_check("GR-06." + rec["label"], ok, note))
        checks.append(_check("GR-04." + rec["label"] if rec["prompt_class"] == "identical-repeat"
                             else "GR-06." + rec["label"], True,
                             "prompt_class=" + rec["prompt_class"]
                             + " raw_class=" + rec["raw_class"]["class"]
                             + " outcome=" + str(rec["runtime"].get("outcome"))))
    _print_checks(checks)
    out("verdict: " + ("PASS" if _all_ok(checks) else "FAIL"))
    return checks, records


# ---------------------------------------------------------------------------
# Summary and global gates
# ---------------------------------------------------------------------------


def summarise(all_live: list, mock_records: list) -> tuple[list, bool]:
    banner("SECTION 6 — SUMMARY MATRIX AND GLOBAL GATES")
    checks: list = []
    out("per-invocation matrix:")
    for rec in all_live:
        out("  " + rec["label"] + ": model=" + str(rec["model"])
            + " eff_temp=" + repr(rec["effective_temperature"])
            + " raw=" + rec["raw_class"]["class"]
            + " -> " + str(rec["runtime"].get("outcome"))
            + (" (" + str(rec["runtime"].get("code")) + ")" if rec["runtime"].get("code") else ""))
    out("model-specific classification totals:")
    for model in [MODEL_AUTHORITY_BASELINE] + SUPPLEMENTARY_MODELS:
        rows = [r for r in all_live if r["model"] == model]
        classes: dict = {}
        for r in rows:
            key = r["raw_class"]["class"] + "/" + str(r["runtime"].get("outcome"))
            classes[key] = classes.get(key, 0) + 1
        out("  " + model + ": " + json.dumps(classes, sort_keys=True))
    live_count = len(all_live)
    checks.append(_check("GR-GLOBAL.live-count",
                         LIVE_INVOCATION_MIN <= live_count <= LIVE_INVOCATION_MAX,
                         "executed live invocations: " + str(live_count)
                         + " within planned bounds [" + str(LIVE_INVOCATION_MIN) + ","
                         + str(LIVE_INVOCATION_MAX) + "] (planned 15; each a single "
                         "run_mirror execution — no retry, GR-16)"))
    integrity = [integrity_check(r) for r in all_live]
    checks.append(_check("GR-GLOBAL.no-false-materialisation", all(ok for ok, _ in integrity),
                         "GR-12: no materialised outcome over an unparseable raw response"))
    single_wire = all(len(_live_wires) == 1 for _live_wires in _ALL_WIRE_SETS)
    checks.append(_check("GR-GLOBAL.single-invocation-per-scenario", single_wire,
                         "every live scenario produced exactly one wire payload "
                         "(one provider invocation; no silent retry, GR-16)"))
    models_only = all(
        r["model"] in [MODEL_AUTHORITY_BASELINE] + SUPPLEMENTARY_MODELS for r in all_live
    )
    checks.append(_check("GR-GLOBAL.authorised-models-only", models_only,
                         "only the mandatory baseline and D-1-amendment supplementary "
                         "models were targeted (no fallback, no substitution)"))
    temp_attributed = all(
        r["declared_temperature"] is not None and r["effective_temperature"] is not None
        for r in all_live
    )
    checks.append(_check("GR-GLOBAL.generation-attributable", temp_attributed,
                         "GR-13: declared and effective temperature recorded for every "
                         "live invocation (wire-level evidence)"))
    checks.append(_check("GR-D5.corruption-classified", len(mock_records) == len(_MOCK_CASES),
                         "GR-D5: " + str(len(mock_records)) + " crafted-response cases "
                         "classified (parsing vs schema-validation origins)"))
    _print_checks(checks)
    ok = _all_ok(checks)
    out("verdict: " + ("PASS" if ok else "FAIL"))
    return checks, ok


_ALL_WIRE_SETS: list[list] = []


def main(argv: list) -> int:
    mock_only = "--mock-only" in argv
    checks: list = []
    out("WS5C-GR-DIAGNOSTIC-RUNNER-01 — generation-robustness diagnostics")
    out("mode: " + ("MOCK-ONLY (no live invocation)" if mock_only else "FULL (live batches authorised)"))

    pf_checks, pf_ok = preflight(live=not mock_only)
    banner("SECTION 1 — PREFLIGHT (GR §10 safeguards)")
    _print_checks(pf_checks)
    checks.extend(pf_checks)
    if not pf_ok:
        out("PREFLIGHT FAILED — no invocation made.")
        return 1

    mock_checks, mock_records = mock_corruption_suite()
    checks.extend(mock_checks)

    if mock_only:
        out()
        out("MOCK-ONLY COMPLETE: " + str(sum(1 for c in checks if c["ok"])) + "/"
            + str(len(checks)) + " checks PASS.")
        return 0 if _all_ok(checks) else 1

    t0_checks, t0_records = temperature_zero_baseline()
    t07_checks, t07_records = temperature_nonzero_comparison()
    pert_checks, pert_records = input_perturbation()
    all_live = t0_records + t07_records + pert_records
    checks.extend(t0_checks + t07_checks + pert_checks)

    global_checks, global_ok = summarise(all_live, mock_records)
    checks.extend(global_checks)

    out()
    out("FINAL RUNNER VERDICT: " + ("PASS" if _all_ok(checks) else "FAIL")
        + " — " + str(sum(1 for c in checks if c["ok"])) + "/" + str(len(checks))
        + " checks PASS. Model compliance findings are RECORDED, not scored: "
        "structured-materialisation failures under the strict D-2 contract are "
        "expected observations feeding the corrective assessment, not runner defects.")
    return 0 if _all_ok(checks) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
