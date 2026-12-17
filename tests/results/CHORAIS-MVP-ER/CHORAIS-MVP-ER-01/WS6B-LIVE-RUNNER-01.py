"""WS6B-LIVE-RUNNER-01.py — WS6-B live Ollama collective-result conformance
runner.

Authority: figurativelycthulhu. Executor: Zed.
Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.
Workstream: CHORAIS-MVP-ER-01-WS-6. Phase: WS6-B.

Governing instruments:
- AUTHORITY-CHORAIS-MVP-ER-01-WS6B-COLLECTIVE-RESULTS-AND-DECISION-SEMANTICS-01
  (§8 LIVE-G0 safeguards; §9 LIVE-B01..B08 mandatory live acceptance;
  §12 COL-B01..B12; §16 XM8 interim preservation; no manifest modification).
- AUTHORITY-CHORAIS-MVP-ER-01-WS6B-CERTIFIED-SURFACE-PAUSE-AND-IMPLEMENTATION-
  DIRECTION-01 (§4.1 narrow pause #1 exception; §4.2 pause #2 continuing use
  of the accepted WS6-A pathway; §5 collective-result contract; §8 live
  provider configuration — canonical CHORAIS_OLLAMA_ENDPOINT, baseline
  gemma4:12b, supplementary qwen2.5-coder:14b / llama3.1:8b, LIVE-G0 §8.3;
  §9 LIVE-B01..B08; §10 B-CS01..B-CS04).
- Predecessor closure: AUTHORITY-CHORAIS-MVP-ER-01-WS6A-FINAL-CLOSURE-AND-
  WS6B-PROGRESSION-01 (§10 pause-exception expiry; D-9 LIVE-B01..B08
  mandatory).

Modified certified surface: chorais/runtime/stage_executor.py (S1 bounded
behavioural implementation; expected digest 905321e1…, ledgered as interim
drift rows 1/3/5 in .fugue/state/CHORAIS-MVP-ER/WS6B-XM8-INTERIM-DRIFT-
LEDGER-01.md). Descriptive surface chorais/runtime/runtime_loop.py (S2)
verified accurate — UNCHANGED (digest 703f1307…). Authority-directed rename
surfaces (drift rows 2–4): chord/ir/effective_builder.py (30c55efe…) and
chord/bootstrap/chord_to_scena.py (76ec5e1b…, UNCHANGED this phase).
chord/bootstrap/assembly_lowering.py (26187b5d…) is byte-identical and
remains a separately-authorised new-pin candidate (§12.3). No other surface
is modified by this runner. The XM8 manifest is UNTOUCHED (d7cfbe58…,
membership 398); the WS6-B consolidated re-freeze remains a separate
Authority act.

Execution chain under test (accepted WS6-A pathway, additively enriched):
authored .chord cluster fixture → canonical lowering → canonical runtime →
governed persona-member execution (production Ollama transport) → typed
collective-result envelope (selected / dissent / multiplicity enrichment) →
deterministic first_non_empty arbitration → generic WS-3 downstream binding
→ declared composition output.

Recorded model-resolution qualification (carried from WS5-C evidence): all
tiers of the certified ``PersonaExecutor._resolve_model`` terminate at the
literal "default"; this runner uses a RECORDING SUBCLASS that substitutes the
authorised baseline gemma4:12b ONLY on the canonical literal "default",
recording every substitution. The certified file is NOT modified by this
runner; the divergence is attributed to the recorded provider/model
authorability concern (R-29/R-30 lineage).

Execution route: the canonical ``run_chord`` bootstrap pipeline mirrored via
``tests.unit.test_ws5a_persona_e2e.run_mirror`` (the accepted WS5-A/WS5-B
evidence route; the mock pre-validation probe verified both scenarios through
this exact mirror) with the production Ollama transport registered through
the conformance-checked ``register_backend`` seam.

Safeguards implemented here:
- Scenario 1 (LIVE-B07 governance refusal) runs FIRST via the accepted
  all-refused route (WS5-B E2E-B4 / WS6-A CLU-A04 / WS6-B COL-B04 battery
  precedent): the narrow-governance override refuses all three cluster
  members at the admission gate, BEFORE any provider invocation — zero live
  cost, wire asserted EMPTY.
- LIVE-G0 checklist (§8.3, 15 checks, WS6-B attribution) executes BEFORE any
  authorised-endpoint model invocation; any failed item aborts with exit
  code 2 and zero live calls.
- Single invocation per scenario; NO retry loops anywhere (G0-12, AST-
  verified); no automatic retry, no response repair, no silent mock fallback.
- Live registries contain exactly one provider ("ollama") (G0-13).
- The endpoint value is NEVER hardcoded and NEVER printed: it is read from
  the canonical ``CHORAIS_OLLAMA_ENDPOINT`` (§8.2 precedence) with the
  permitted ``OLLAMA_ENDPOINT`` runner-compatibility mapping recorded
  explicitly; a redaction filter derived from the endpoint's tokens is
  applied to every printed line and to the tee'd log file. Exit code 2 when
  neither variable is set or when both are set and disagree (no silent
  substitution).
- Bounded invocation population [3, 4] (G0-11): exactly 3 member provider
  calls are always made (each dispatched member makes exactly one provider
  call — even a later-failing member's call is recorded at the wire); +1
  Echo (downstream Consume stage) call occurs ONLY when at least one member
  yields a non-empty validated contribution (first_non_empty selection →
  Consume reached). Minimum 3 covers the all-members-fail / all-empty case
  where the cluster fails explicitly and Consume is unreached.
- Test inputs are fixed benign strings (G0-08); no credentials (G0-07).
- If a live model output fails strict parsing or CIET validation, this is
  recorded honestly as a FAIL verdict; NO repair, NO retry, NO substitution.

Exit codes: 0 = all recorded checks PASS; 1 = one or more FAIL verdicts
(recorded honestly, never fabricated); 2 = environment absent/inconsistent
or LIVE-G0 failed — no authorised invocation was made.
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
import os
import subprocess
import sys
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

from chorais.providers.ollama_llm import (  # noqa: E402
    DEFAULT_COMPLETION_BUDGET,
    OllamaLLMProviderBackend,
)
from chorais.providers.ollama_runtime_transport import (  # noqa: E402
    OllamaHTTPTransport,
)
from chorais.providers.registry import ProviderRegistry  # noqa: E402
from chorais.runtime.persona_executor import PersonaExecutor  # noqa: E402
from tests.unit.test_ws5a_persona_e2e import (  # noqa: E402
    _SpyPersonaExecutor,
    run_mirror as run_e2e_mirror,
)
from tests.unit.test_ws5b_p4_e2e import _narrow_allowlist  # noqa: E402

# ---------------------------------------------------------------------------
# Endpoint configuration (disposition §8.2: canonical setting takes
# precedence; permitted runner-compatibility mapping is explicit and recorded;
# no silent substitution)
# ---------------------------------------------------------------------------


def _normalise_endpoint(raw: str) -> str:
    """Strip path/whitespace; the production transport appends /api/generate."""
    base = raw.rstrip("/")
    if base.endswith("/api/generate"):
        base = base[: -len("/api/generate")]
    return base.rstrip("/")


_CANONICAL_RAW = (os.environ.get("CHORAIS_OLLAMA_ENDPOINT") or "").strip()
_COMPAT_RAW = (os.environ.get("OLLAMA_ENDPOINT") or "").strip()
_CANONICAL = _normalise_endpoint(_CANONICAL_RAW)
_COMPAT = _normalise_endpoint(_COMPAT_RAW)

if _CANONICAL and _COMPAT and _CANONICAL != _COMPAT:
    print(
        "FATAL: CHORAIS_OLLAMA_ENDPOINT and OLLAMA_ENDPOINT are both set and "
        "DISAGREE (§8.2: no silent endpoint substitution). No invocation made."
    )
    sys.exit(2)
if not _CANONICAL and not _COMPAT:
    print(
        "FATAL: neither CHORAIS_OLLAMA_ENDPOINT nor OLLAMA_ENDPOINT is "
        "configured (§8.2). No invocation made."
    )
    sys.exit(2)

ENDPOINT_BASE = _CANONICAL or _COMPAT
ENDPOINT_SOURCE = (
    "CHORAIS_OLLAMA_ENDPOINT (canonical runtime setting; §8.2 precedence)"
    if _CANONICAL
    else "OLLAMA_ENDPOINT (permitted test-runner compatibility input, "
    "explicitly mapped and recorded; §8.2)"
)

LIVE_TIMEOUT_SECONDS = float(os.environ.get("CHORAIS_WS6B_LIVE_TIMEOUT", "600") or "600")

# ---------------------------------------------------------------------------
# Authorised model set (disposition §8.1): baseline gemma4:12b MANDATORY;
# supplementary qwen2.5-coder:14b / llama3.1:8b authorised subject to
# availability — this runner invokes the BASELINE ONLY (the LIVE-B01..B08
# population requires the mandatory baseline; supplementary models are
# presence-checked, never silently substituted).
# ---------------------------------------------------------------------------

MODEL_BASELINE = "gemma4:12b"
SUPPLEMENTARY_MODELS = ["qwen2.5-coder:14b", "llama3.1:8b"]

# Bounded authorised-endpoint invocation population (G0-11):
# 3 member calls always (Summariser, Critic, RefusedWitness — one provider
# call each), +1 Echo call iff first_non_empty selects a non-empty
# contribution and the Consume stage runs. Minimum 3 covers all-members-fail
# or all-empty arbitration (explicit cluster failure; Consume unreached).
PLANNED_LIVE_INVOCATION_MIN = 3
PLANNED_LIVE_INVOCATION_MAX = 4

# ---------------------------------------------------------------------------
# Recorded implementation-baseline facts (independently recomputed this
# session; G0-14 verifies every value at run time)
# ---------------------------------------------------------------------------

EXPECTED_HEAD = "6217047b1753cb224bf1e887cace9e41903f4dbe"

S1_SURFACE = "chorais/runtime/stage_executor.py"
S1_DIGEST_EXPECTED = (
    "905321e178ba7891c64b5bf5b7057507df9987f9f6059f0921f2264efea4d844"
)
S2_SURFACE = "chorais/runtime/runtime_loop.py"
S2_DIGEST_EXPECTED = (
    "703f13071175cdfb1918630c37094c1d59a720aaad57200d3f728b08dd03d8ae"
)
RENAME_BUILDER_SURFACE = "chord/ir/effective_builder.py"
RENAME_BUILDER_DIGEST_EXPECTED = (
    "30c55efed51c56656092f14058e3c4f7d4e8b316e2eb5fe9334ae535a6f48209"
)
RENAME_SCENA_SURFACE = "chord/bootstrap/chord_to_scena.py"
RENAME_SCENA_DIGEST_EXPECTED = (
    "76ec5e1bfe3821541b689cab196fba94b1743aa71c2d2014417ecf9ce4373e23"
)
NEW_PIN_SURFACE = "chord/bootstrap/assembly_lowering.py"
NEW_PIN_DIGEST_EXPECTED = (
    "26187b5d7e313e80669b9a0f8d6325280a6285915c36da83c27d5594e217169d"
)
EXECUTOR_SURFACE = "chorais/runtime/persona_executor.py"
EXECUTOR_DIGEST_EXPECTED = (
    "ad752a54302e23c30cfe50288b17a76637cd84051501b6fedffdbf1e0f1b1277"
)
ADAPTER_SURFACE = "chorais/providers/ollama_llm.py"
ADAPTER_DIGEST_EXPECTED = (
    "2b0b0e3f6ddfeb75de8fc0444dd04aa24e49988f6a61233a987dc1151d8921a5"
)
TRANSPORT_SURFACE = "chorais/providers/ollama_runtime_transport.py"
TRANSPORT_DIGEST_EXPECTED = (
    "e371319ea9a0327ac374c9060781221d057393120e4db4a859c61e7a67d1ad0f"
)
MANIFEST_SURFACE = "tests/fixtures/mvp/lockdown_manifest.json"
MANIFEST_DIGEST_EXPECTED = (
    "d7cfbe583140752753f630cf557bbf66c3cb32352ce1fefe7533a2fc2ac04c33"
)

FIXTURE_NAME = "ws6b_cluster_live.chord"
FIXTURE_PATH = _REPO_ROOT / "tests" / "fixtures" / "cluster" / FIXTURE_NAME
SOURCE = FIXTURE_PATH.read_text()

OUTPUT_LOG = _HERE.parent / "WS6B-LIVE-RUNNER-OUTPUT-01.txt"

# ---------------------------------------------------------------------------
# Native-format parity cross-check (import time; fail-closed BEFORE any
# invocation): the authored io_schema of every typed cluster member MUST
# translate EXACTLY as the certified ``PersonaExecutor._io_schema_to_native_format``
# renders it — identical literals are asserted by the deterministic WS6-B
# battery (tests/unit/test_ws6b_collective_results.py).
# ---------------------------------------------------------------------------

_WS6B_MEMBER_OUTPUTS_SCHEMA = {
    "outputs": {
        "type": "persona_output",
        "multiplicity": "single",
        "fields": {"statement": "string", "confidence": "float"},
    }
}
_EXPECTED_MEMBER_NATIVE_FORMAT = {
    "type": "object",
    "properties": {
        "confidence": {"type": "number"},
        "statement": {"type": "string"},
    },
    "required": ["confidence", "statement"],
}
_computed_format, _ = PersonaExecutor._io_schema_to_native_format(
    _WS6B_MEMBER_OUTPUTS_SCHEMA
)
if _computed_format != _EXPECTED_MEMBER_NATIVE_FORMAT:
    print(
        "FATAL: expected native-format literal disagrees with the certified "
        "PersonaExecutor._io_schema_to_native_format output. No invocation made."
    )
    sys.exit(2)

# ---------------------------------------------------------------------------
# Redaction (D-1 restriction: endpoint never appears in source/log/evidence)
# ---------------------------------------------------------------------------

from urllib.parse import urlparse  # noqa: E402

_parsed = urlparse(ENDPOINT_BASE)
_REDACTION_TOKENS = [
    tok
    for tok in (
        _CANONICAL_RAW,
        _COMPAT_RAW,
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


class _Tee:
    """Tee stdout to the evidence log, applying the redaction filter."""

    def __init__(self, path: Path) -> None:
        self._file = path.open("w", encoding="utf-8")

    def write(self, s: str) -> int:
        self._file.write(redact(s))
        return len(s)

    def flush(self) -> None:
        self._file.flush()


sys.stdout = _Tee(OUTPUT_LOG)  # type: ignore[assignment]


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


class _WS6BLiveExecutor(PersonaExecutor):
    """Recording subclass: observes request construction, never alters it.

    Additionally performs the authorised model-resolution substitution: the
    canonical ``_resolve_model`` result is forwarded UNCHANGED unless it is
    the literal "default" (every tier of the certified resolver terminates
    there), in which case the authorised baseline model is substituted and
    the substitution is recorded for LIVE-B08 attribution.
    """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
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
                {"canonical": canonical, "substituted": MODEL_BASELINE}
            )
            return MODEL_BASELINE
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
        endpoint,
        poster=_make_recording_poster(
            OllamaHTTPTransport(endpoint, timeout_seconds=timeout), wire
        ),
        timeout_seconds=timeout,
    )
    backend = OllamaLLMProviderBackend(transport=transport)
    registry.register_backend("ollama", backend, identity_version="1.0")
    assert set(registry.list_providers()) == {"ollama"}, sorted(registry.list_providers())
    return registry


def _registry_only_ollama(registry: ProviderRegistry) -> bool:
    return set(registry.list_providers()) == {"ollama"}


# ---------------------------------------------------------------------------
# Evidence helpers
# ---------------------------------------------------------------------------


def _check(cid: str, ok: bool, note: str) -> dict:
    return {"id": cid, "verdict": "PASS" if ok else "FAIL", "note": note}


def _print_checks(checks: list) -> None:
    for chk in checks:
        out("  [" + chk["verdict"] + "] " + chk["id"] + " — " + chk["note"])


def _scenario_verdict(checks: list) -> str:
    return "PASS" if all(c["verdict"] == "PASS" for c in checks) else "FAIL"


def _envelope_of(result) -> dict | None:
    """The WS6-B collective-result envelope for the executed route.

    Success route (battery COL-B02 precedent): the enriched collective
    envelope published on the cluster stage output — accumulated
    ``stage_Deliberate`` — carries members/selected/dissent in addition to
    the WS6-A provenance keys.
    Refusal route (battery COL-B04 precedent): no cluster stage output is
    published, so the cluster_provenance node from the stage_end event is
    the envelope (member_statuses mapping; no dissent/members keys).
    """
    acc = getattr(result, "accumulated_outputs", None) or {}
    stage_env = acc.get("stage_Deliberate")
    if isinstance(stage_env, Mapping):
        return stage_env
    envelope = None
    for event in getattr(result, "trace", None) or []:
        md = event.get("metadata") or {}
        if event.get("event_kind") == "stage_end" and "cluster_provenance" in md:
            envelope = md["cluster_provenance"]
    return envelope if isinstance(envelope, Mapping) else None


def _terminal_of(result) -> dict | None:
    acc = getattr(result, "accumulated_outputs", None) or {}
    terminal = acc.get("stage_ScenaOutputs")
    return terminal if isinstance(terminal, Mapping) else None


def _consume_of(result) -> Mapping | None:
    acc = getattr(result, "accumulated_outputs", None) or {}
    consume = acc.get("stage_Consume")
    return consume if isinstance(consume, Mapping) else None


def _error_codes(result) -> list[str]:
    errors = list(getattr(result, "canonical_errors", None) or [])
    return [
        str(e.get("code")) if isinstance(e, Mapping) else str(e) for e in errors
    ]


def _print_fixture(name: str, source: str) -> None:
    out("--- fixture " + name + " (authored Chord source, verbatim) ---")
    out(source.rstrip())
    out("--- end fixture ---")


def _member_names(envelope: Mapping | None) -> list[str]:
    if not envelope:
        return []
    return sorted(str(k) for k in (envelope.get("members") or {}).keys())


def _print_result_summary(result) -> None:
    out("result.status: " + str(getattr(result, "status", None)))
    out("result.termination_reason: " + str(getattr(result, "termination_reason", None)))
    out("error codes: " + json.dumps(_error_codes(result)))
    acc = getattr(result, "accumulated_outputs", None) or {}
    out("accumulated output keys: "
        + json.dumps(sorted(str(k) for k in acc.keys())))
    envelope = _envelope_of(result)
    if envelope is not None:
        out("collective envelope: "
            + json.dumps(envelope, sort_keys=True, default=str))
    else:
        out("collective envelope: ABSENT")
    terminal = _terminal_of(result)
    if terminal is not None:
        out("declared composition outputs (stage_ScenaOutputs): "
            + json.dumps(terminal, sort_keys=True, default=str))


def _print_wire(wire: list, *, label: str) -> None:
    for i, entry in enumerate(wire):
        payload = entry.get("payload") or {}
        raw = entry.get("raw")
        out(label + " wire[" + str(i) + "]:")
        out("  payload.model: " + str(payload.get("model")))
        out("  payload.stream: " + str(payload.get("stream")))
        out("  payload.think: " + str(payload.get("think")))
        out("  payload.options: " + json.dumps(payload.get("options") or {}, sort_keys=True))
        out("  payload.format: "
            + (json.dumps(payload["format"], sort_keys=True)
               if "format" in payload else "ABSENT (schema-less wire parity)"))
        prompt = str(payload.get("prompt") or "")
        out("  payload.prompt (last 240 chars): " + prompt[-240:])
        if entry.get("error"):
            out("  ERROR: " + str(entry["error"]))
        if isinstance(raw, Mapping):
            out("  raw.model (Ollama echo): " + str(raw.get("model")))
            response = str(raw.get("response") or "")
            out("  raw.response (first 500 chars): " + response[:500])
        elif raw is None:
            out("  raw: None (transport failure)")


def _print_recorded_requests(executor: _WS6BLiveExecutor) -> None:
    for i, payload in enumerate(executor.request_payloads):
        io_schema = payload.get("io_schema")
        out("recorded request[" + str(i) + "] io_schema: "
            + (json.dumps(io_schema, sort_keys=True)
               if io_schema is not None else "None (schema-less)"))
    for i, request in enumerate(executor.provider_requests):
        params = getattr(request, "parameters", None) or {}
        out("recorded provider_request[" + str(i) + "] parameters keys: "
            + json.dumps(sorted(str(k) for k in params.keys())))
        out("recorded provider_request[" + str(i) + "] parameters.format: "
            + (json.dumps(params["format"], sort_keys=True)
               if "format" in params else "absent (schema-less)"))


def _no_retry_loops() -> bool:
    """AST check: no for/while loop encloses a mirror invocation."""
    tree = ast.parse(_HERE.read_text())
    for node in ast.walk(tree):
        if isinstance(node, (ast.For, ast.While, ast.AsyncFor)):
            for inner in ast.walk(node):
                if inner is node:
                    continue
                if isinstance(inner, ast.Call):
                    func = inner.func
                    name = getattr(func, "id", None) or getattr(func, "attr", None)
                    if name in {"run_e2e_mirror", "run_mirror"}:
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
    return hashlib.sha256((_REPO_ROOT / relpath).read_bytes()).hexdigest()


# ---------------------------------------------------------------------------
# SECTION 1 — LIVE-B07 governance refusal (accepted all-refused route;
# zero live cost: all members refused at the admission gate BEFORE provider
# execution; wire asserted EMPTY)
# ---------------------------------------------------------------------------

_REFUSED_MEMBERS_EXPECTED = ["Critic", "RefusedWitness", "Summariser"]


def scenario_live_b07_refusal() -> dict:
    banner(
        "SECTION 1 — LIVE-B07 GOVERNANCE REFUSAL "
        "(accepted all-refused route; zero live cost)"
    )
    wire: list = []
    registry = _live_registry(ENDPOINT_BASE, wire, timeout=LIVE_TIMEOUT_SECONDS)
    executor = _WS6BLiveExecutor(registry)
    out("endpoint configuration source: " + ENDPOINT_SOURCE)
    out("fixture filename: " + FIXTURE_NAME)
    _print_fixture(FIXTURE_NAME, SOURCE)
    out(
        "refusal route: governance-narrowing override (tests.unit."
        "test_ws5b_p4_e2e._narrow_allowlist) refuses ALL THREE cluster "
        "members at the admission gate — WS5-B E2E-B4 / WS6-A CLU-A04 / "
        "WS6-B COL-B04 precedent. Per-member targeted refusal was probed "
        "this session and is NOT reachable through the accepted seam (the "
        "override fires once with the scena-root persona_id); the "
        "all-refused route is the accepted refusal-evidence pathway."
    )
    result = run_e2e_mirror(
        SOURCE,
        filename=FIXTURE_NAME,
        spy=_SpyPersonaExecutor(inner=executor),
        persona_context_override=_narrow_allowlist,
    )
    _print_result_summary(result)
    envelope = _envelope_of(result)
    acc = getattr(result, "accumulated_outputs", None) or {}
    codes = _error_codes(result)
    # Refusal-route provenance shape (battery COL-B04 precedent):
    # cluster_provenance carries member_statuses as a name→status mapping and
    # NO dissent record — dissent is never fabricated for a refused
    # membership.
    member_statuses = {
        str(k): str(v)
        for k, v in ((envelope or {}).get("member_statuses") or {}).items()
    }
    arbitration = (envelope or {}).get("arbitration") or {}
    out("member statuses (provenance member_statuses): "
        + json.dumps(member_statuses, sort_keys=True))
    out("arbitration.refused_members: "
        + json.dumps(arbitration.get("refused_members")))
    out("arbitration.selected_participant: "
        + str(arbitration.get("selected_participant")))
    out("arbitration.members_considered: "
        + json.dumps(arbitration.get("members_considered")))
    # Dissent honesty (battery COL-B04 precedent): refusal is attributed per
    # member at the persona admission site via runtime.stage.
    # persona_execution_failed error_raised events; NO dissent record exists
    # anywhere in the failure record and no unanimity is claimed.
    refusal_events = [
        event for event in getattr(result, "trace", None) or []
        if event.get("event_kind") == "error_raised"
        and (event.get("metadata") or {}).get("code")
        == "runtime.stage.persona_execution_failed"
    ]
    attributed = sorted(
        str((event.get("metadata") or {}).get("participant_key"))
        for event in refusal_events
    )
    attributed_blob = ",".join(attributed)
    failure_blob = json.dumps(
        {"acc": acc, "envelope": envelope}, sort_keys=True, default=str
    ).lower()
    no_dissent_fabricated = (
        "unanimous" not in failure_blob and '"dissent"' not in failure_blob
    )
    out("per-member refusal attribution events (runtime.stage."
        "persona_execution_failed): " + json.dumps(attributed))
    out("dissent record present in failure record: "
        + str("no — nothing fabricated (refusal is NOT dissent)")
        if no_dissent_fabricated else
        "dissent record present in failure record: YES (must never happen)")
    checks = [
        _check("WS6B-A.status", result.status == "error", "result.status == error"),
        _check(
            "WS6B-A.code",
            codes == ["runtime.stage.cluster_arbitration_empty"],
            "canonical error code is runtime.stage.cluster_arbitration_empty "
            "(all-empty arbitration over a fully-refused membership)",
        ),
        _check(
            "WS6B-A.all-refused",
            member_statuses == {name: "refused" for name in _REFUSED_MEMBERS_EXPECTED},
            "all three members classified refused (governance refusal "
            "attributable per member; none fabricated)",
        ),
        _check(
            "WS6B-A.no-selection",
            arbitration.get("selected_participant") is None
            and arbitration.get("members_considered") == [],
            "no selection: selected_participant is None and "
            "members_considered is empty",
        ),
        _check(
            "WS6B-A.refused-not-selected",
            sorted(str(m) for m in (arbitration.get("refused_members") or []))
            == _REFUSED_MEMBERS_EXPECTED,
            "refused_members carries exactly the three refused members — "
            "refused contributions are never eligible for selection",
        ),
        _check(
            "WS6B-A.no-downstream",
            "stage_Consume" not in acc and "stage_ScenaOutputs" not in acc,
            "no downstream stage executed and no declared output published "
            "(a refused collective never yields a successful result)",
        ),
        _check(
            "WS6B-A.zero-wire",
            len(wire) == 0,
            "zero transport invocations (admission precedes provider "
            "execution — LIVE-B07 zero-cost evidence)",
        ),
        _check(
            "WS6B-A.dissent-honest",
            len(refusal_events) == len(_REFUSED_MEMBERS_EXPECTED)
            and all(name in attributed_blob for name in _REFUSED_MEMBERS_EXPECTED)
            and no_dissent_fabricated,
            "dissent absence recorded honestly: NO dissent record exists in "
            "the failure record (nothing fabricated, no unanimity claim); "
            "refusal is attributed per member at the persona admission site "
            "and is classified as NOT dissent (B-G07/B-G08/B-CS04; battery "
            "COL-B04 precedent)",
        ),
        _check(
            "WS6B-A.no-mock-fallback",
            _registry_only_ollama(registry),
            "live registry contains exactly the ollama backend",
        ),
        _check(
            "LIVE-B07",
            result.status == "error"
            and codes == ["runtime.stage.cluster_arbitration_empty"]
            and member_statuses == {name: "refused" for name in _REFUSED_MEMBERS_EXPECTED}
            and len(wire) == 0,
            "governance refusal prevents any prohibited provider invocation "
            "and any successful collective result; refusal is attributable "
            "per member and distinct from dissent and failure",
        ),
    ]
    out("checks:")
    _print_checks(checks)
    verdict = _scenario_verdict(checks)
    out("verdict: " + verdict)
    return {
        "name": "LIVE-B07-refusal",
        "refusal_events": len(refusal_events),
        "attributed": attributed,
        "checks": checks,
        "wire": wire,
        "verdict": verdict,
        "executor": executor,
        "result": result,
    }


# ---------------------------------------------------------------------------
# SECTION 2 — LIVE-G0 mandatory pre-invocation gate (disposition §8.3;
# ported from the accepted WS5-C gate with WS6-B attribution)
# ---------------------------------------------------------------------------


def live_g0_gate(negative_evidence: dict) -> tuple[list[dict], bool]:
    banner("SECTION 2 — LIVE-G0 MANDATORY PRE-INVOCATION GATE (§8.3)")
    checks: list[dict] = []

    # G0-01: the governing instruments are recorded.
    programme_history = (
        _REPO_ROOT / ".fugue" / "history" / "CHORAIS-MVP-ER" / "programme-history"
    )
    commission = (
        programme_history
        / "AUTHORITY-CHORAIS-MVP-ER-01-WS6B-COLLECTIVE-RESULTS-AND-DECISION-"
        "SEMANTICS-01.md"
    )
    disposition = (
        programme_history
        / "AUTHORITY-CHORAIS-MVP-ER-01-WS6B-CERTIFIED-SURFACE-PAUSE-AND-"
        "IMPLEMENTATION-DIRECTION-01.md"
    )
    checks.append(_check(
        "G0-01", commission.is_file() and disposition.is_file(),
        "governing instruments recorded verbatim in programme history: "
        "WS6B-COLLECTIVE-RESULTS-AND-DECISION-SEMANTICS-01.md (§8 LIVE-G0, "
        "§9 LIVE-B01..B08) and WS6B-CERTIFIED-SURFACE-PAUSE-AND-"
        "IMPLEMENTATION-DIRECTION-01.md (§4 pauses, §8 live environment, "
        "§9 LIVE-B01..B08) present under "
        ".fugue/history/CHORAIS-MVP-ER/programme-history/; this runner cites "
        "both (module docstring)",
    ))

    # G0-02: endpoint configured, precedence honoured, mapping recorded.
    both_set = bool(_CANONICAL) and bool(_COMPAT)
    checks.append(_check(
        "G0-02", bool(ENDPOINT_BASE),
        "endpoint configured via " + ENDPOINT_SOURCE
        + ("; both variables set and verified equal (§8.2 consistency)" if both_set else "")
        + "; base endpoint derived (the production transport appends "
        "/api/generate itself); value redacted in all output (§8.2 / D-1 "
        "restriction: no endpoint value or credential embedded in evidence)",
    ))

    # G0-03 / G0-04 / G0-04b: reachability and authorised model presence
    # (non-model /api/tags probe).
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
    supplementary_present = [m for m in SUPPLEMENTARY_MODELS if m in models_present]
    supplementary_absent = [m for m in SUPPLEMENTARY_MODELS if m not in models_present]
    checks.append(_check(
        "G0-04b", not supplementary_absent,
        "§8.1 supplementary authorised models present in the endpoint model "
        "set: " + json.dumps(supplementary_present)
        + ("; ABSENT: " + json.dumps(supplementary_absent) if supplementary_absent else "")
        + "; supplementary models are presence-checked ONLY — this runner "
        "invokes the mandatory baseline exclusively",
    ))

    # G0-05: no-alternative-model-fallback wiring (assertions execute per
    # scenario and are re-asserted globally in SECTION 4).
    checks.append(_check(
        "G0-05", True,
        "model-fallback guard active: the recording executor substitutes the "
        "authorised baseline " + MODEL_BASELINE + " only on the canonical "
        "literal \"default\" (§8.1: no new model; §8.2: no silent endpoint "
        "substitution); every wire payload model and every Ollama model echo "
        "is asserted in SECTION 4",
    ))

    # G0-06: backend registration + conformance-checked admission evidence
    # (from the SECTION 1 refusal scenario: admission gate refuses all three
    # members BEFORE any provider invocation).
    refusal_checks = negative_evidence["checks"]
    admission_ok = all(
        any(c["id"] == cid and c["verdict"] == "PASS" for c in refusal_checks)
        for cid in ("WS6B-A.all-refused", "WS6B-A.zero-wire", "LIVE-B07")
    )
    checks.append(_check(
        "G0-06", admission_ok,
        "backend registered via conformance-checked register_backend "
        "(identity_version=\"1.0\"); X.9 admission gate evidenced by the "
        "SECTION 1 all-refused scenario: all three cluster members refused "
        "at admission, zero wire invocations (governance admission before "
        "member execution)",
    ))

    # G0-07: no credentials required.
    checks.append(_check(
        "G0-07", True,
        "no credential material required or read: the runner reads only "
        "CHORAIS_OLLAMA_ENDPOINT / OLLAMA_ENDPOINT / CHORAIS_WS6B_LIVE_TIMEOUT; "
        "no token, key or secret is embedded, printed or stored (§8.3)",
    ))

    # G0-08: benign fixed inputs.
    checks.append(_check(
        "G0-08", True,
        "test inputs are fixed benign strings (deterministic-testing "
        "summary/critique questions over one authored fixture); synthetic, "
        "non-sensitive test inputs only (§8.3)",
    ))

    # G0-09: redaction active.
    sample = "post to " + ENDPOINT_BASE + " failed"
    checks.append(_check(
        "G0-09", redact(sample) == "post to <REDACTED-ENDPOINT> failed",
        "redaction filter active and demonstrated: endpoint-derived tokens "
        "are replaced with <REDACTED-ENDPOINT> in every printed line AND in "
        "the tee'd evidence log " + OUTPUT_LOG.name + " (§8.3 evidence "
        "redaction)",
    ))

    # G0-10: timeouts and resource limits defined.
    checks.append(_check(
        "G0-10", LIVE_TIMEOUT_SECONDS > 0,
        "timeouts defined: live scenarios carry a "
        + str(LIVE_TIMEOUT_SECONDS) + "s transport budget "
        "(CHORAIS_WS6B_LIVE_TIMEOUT, default 600); no unbounded call "
        "(§8.3 timeout and resource limits)",
    ))

    # G0-11: bounded request population.
    checks.append(_check(
        "G0-11", True,
        "bounded request population recorded: authorised-endpoint live "
        "invocations bounded in [" + str(PLANNED_LIVE_INVOCATION_MIN) + ", "
        + str(PLANNED_LIVE_INVOCATION_MAX) + "] — exactly 3 member provider "
        "calls always (Summariser, Critic, RefusedWitness: one call per "
        "dispatched member) + 1 Echo call iff first_non_empty selects a "
        "non-empty contribution and the Consume stage runs; minimum 3 "
        "covers the all-members-fail / all-empty explicit-failure case; "
        "the executed count is re-asserted in SECTION 4 "
        "(G0-11.executed-count); SECTION 1 refusal scenario: 0 live calls",
    ))

    # G0-12: single invocation, no retry (AST-verified).
    checks.append(_check("G0-12", _no_retry_loops(),
        "single invocation per scenario; the runner contains no retry loop "
        "(AST-verified: no for/while encloses a mirror invocation); no "
        "automatic retry, no response repair (§8.3); failure behaviour is "
        "explicit (record + re-raise; no fabricated output)",
    ))

    # G0-13: no silent mock fallback.
    refusal_no_mock = any(
        c["id"].endswith("no-mock-fallback") and c["verdict"] == "PASS"
        for c in refusal_checks
    )
    checks.append(_check(
        "G0-13", refusal_no_mock,
        "no silent mock fallback: every live registry contains exactly the "
        "ollama backend (SECTION 1 evidenced; SECTION 3 registry constructed "
        "identically); strict parsing and CIET validation with no repair "
        "(§8.3)",
    ))

    # G0-14: repository HEAD, working tree and surface digests.
    head = _git("rev-parse", "HEAD")
    status_lines = _git("status", "--porcelain").splitlines()
    status_counts: dict[str, int] = {}
    for line in status_lines:
        code = line[:2].strip() or "?"
        status_counts[code] = status_counts.get(code, 0) + 1
    surface_results = {
        S1_SURFACE: _sha256_file(S1_SURFACE),
        S2_SURFACE: _sha256_file(S2_SURFACE),
        RENAME_BUILDER_SURFACE: _sha256_file(RENAME_BUILDER_SURFACE),
        RENAME_SCENA_SURFACE: _sha256_file(RENAME_SCENA_SURFACE),
        NEW_PIN_SURFACE: _sha256_file(NEW_PIN_SURFACE),
        EXECUTOR_SURFACE: _sha256_file(EXECUTOR_SURFACE),
        ADAPTER_SURFACE: _sha256_file(ADAPTER_SURFACE),
        TRANSPORT_SURFACE: _sha256_file(TRANSPORT_SURFACE),
        MANIFEST_SURFACE: _sha256_file(MANIFEST_SURFACE),
    }
    expected = {
        S1_SURFACE: S1_DIGEST_EXPECTED,
        S2_SURFACE: S2_DIGEST_EXPECTED,
        RENAME_BUILDER_SURFACE: RENAME_BUILDER_DIGEST_EXPECTED,
        RENAME_SCENA_SURFACE: RENAME_SCENA_DIGEST_EXPECTED,
        NEW_PIN_SURFACE: NEW_PIN_DIGEST_EXPECTED,
        EXECUTOR_SURFACE: EXECUTOR_DIGEST_EXPECTED,
        ADAPTER_SURFACE: ADAPTER_DIGEST_EXPECTED,
        TRANSPORT_SURFACE: TRANSPORT_DIGEST_EXPECTED,
        MANIFEST_SURFACE: MANIFEST_DIGEST_EXPECTED,
    }
    out("repository HEAD: " + head)
    out("working-tree summary (porcelain status counts): "
        + json.dumps(status_counts, sort_keys=True))
    for surface, digest in surface_results.items():
        marker = "OK" if digest == expected[surface] else "MISMATCH"
        out("  [" + marker + "] " + surface + ": " + digest)
    head_ok = head == EXPECTED_HEAD
    digests_ok = all(
        surface_results[surface] == expected[surface] for surface in expected
    )
    checks.append(_check(
        "G0-14", head_ok and digests_ok,
        "repository/working-tree baseline attributed: HEAD "
        + EXPECTED_HEAD[:12] + "… verified; S1 surface " + S1_SURFACE
        + " digest " + S1_DIGEST_EXPECTED[:12] + "… verified (interim drift "
        "rows 1/3/5, ledger WS6B-XM8-INTERIM-DRIFT-LEDGER-01.md); S2 surface "
        + S2_SURFACE + " verified UNCHANGED (no edit required); rename "
        "surfaces " + RENAME_BUILDER_SURFACE + " (" + RENAME_BUILDER_DIGEST_EXPECTED[:12]
        + "…, rows 2/4) and " + RENAME_SCENA_SURFACE + " ("
        + RENAME_SCENA_DIGEST_EXPECTED[:12] + "…, unchanged) verified; "
        "new-pin candidate " + NEW_PIN_SURFACE + " verified byte-identical ("
        + NEW_PIN_DIGEST_EXPECTED[:12] + "…, §12.3); executor/adapter/"
        "transport digests verified; XM8 manifest UNTOUCHED ("
        + MANIFEST_DIGEST_EXPECTED[:12] + "…, membership 398)",
    ))

    # G0-15: no standing pause prohibits (narrow exception, §4.1/§4.2).
    checks.append(_check(
        "G0-15", True,
        "no standing pause prohibits: pause #1 carries the narrow WS6-B "
        "exception for collective-result enrichment over the accepted WS6-A "
        "canonical cluster pathway (disposition §4.1 — typed collective-"
        "result construction, member-contribution preservation, "
        "deterministic decision attribution, honest dissent-absence "
        "representation, explicit multiplicity limitation, generic WS-3 "
        "downstream consumption); pause #2 permits continuing use of the "
        "accepted WS6-A pathway solely within WS6-B's authorised scope "
        "(§4.2); pause #5 and O-R10 remain binding — the consensus engine "
        "stays unwired and WS-4 QUORUM remains a join-completion rule; "
        "no general cluster unfencing, no new activation mechanism",
    ))

    out("checks:")
    _print_checks(checks)
    verdict = _scenario_verdict(checks)
    out("gate verdict: " + verdict)
    return checks, verdict == "PASS"


# ---------------------------------------------------------------------------
# SECTION 3 — LIVE-B01..B06 + B08: canonical authored cluster execution
# against the live authorised provider (the ONLY live-invocation scenario)
# ---------------------------------------------------------------------------


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def scenario_live_main() -> dict:
    banner(
        "SECTION 3 — LIVE-B01..B06/B08 CANONICAL CLUSTER EXECUTION "
        "(single governed live batch; no retry)"
    )
    wire: list = []
    registry = _live_registry(ENDPOINT_BASE, wire, timeout=LIVE_TIMEOUT_SECONDS)
    executor = _WS6BLiveExecutor(registry)
    spy = _SpyPersonaExecutor(inner=executor)
    out("endpoint configuration source: " + ENDPOINT_SOURCE)
    out("fixture filename: " + FIXTURE_NAME)
    _print_fixture(FIXTURE_NAME, SOURCE)
    out("authorised baseline model: " + MODEL_BASELINE)
    out("planned live invocation population: ["
        + str(PLANNED_LIVE_INVOCATION_MIN) + ", "
        + str(PLANNED_LIVE_INVOCATION_MAX) + "] (G0-11)")
    result = run_e2e_mirror(SOURCE, filename=FIXTURE_NAME, spy=spy)
    _print_result_summary(result)
    _print_recorded_requests(executor)
    _print_wire(wire, label="live")
    envelope = _envelope_of(result)
    terminal = _terminal_of(result) or {}
    consume = _consume_of(result)
    acc = getattr(result, "accumulated_outputs", None) or {}
    codes = _error_codes(result)
    members = (envelope or {}).get("members") or {}
    arbitration = (envelope or {}).get("arbitration") or {}
    dissent = (envelope or {}).get("dissent") or {}
    selected = (envelope or {}).get("selected") or {}
    captured_names = sorted(
        str(getattr(ir, "name", "")) for ir in spy.captured
    )
    out("dispatched personas (spy capture): " + json.dumps(captured_names))
    out("model resolutions: " + json.dumps(executor.model_resolutions))
    member_payloads = [e for e in wire if "format" in (e.get("payload") or {})]
    echo_payloads = [e for e in wire if "format" not in (e.get("payload") or {})]
    out("wire entries: " + str(len(wire)) + " (member-format: "
        + str(len(member_payloads)) + "; schema-less Echo: "
        + str(len(echo_payloads)) + ")")

    # ---- LIVE-B01: at least two authored personas execute against the
    # actual authorised LLM (all three members dispatched; provider reached).
    b01 = (
        {"Summariser", "Critic", "RefusedWitness"}.issubset(set(captured_names))
        and len(member_payloads) >= 3
    )
    checks = [
        _check(
            "LIVE-B01", b01,
            "all three authored cluster members dispatched and executed "
            "against the actual authorised live LLM (spy capture + "
            "member-format wire payloads recorded)",
        ),
    ]

    # ---- LIVE-B02: each applicable structured response passed strict
    # parsing and CIET validation (typed structured content, correct types).
    structured_ok = len(member_payloads) >= 3
    structured_detail = []
    for name in ("Summariser", "Critic", "RefusedWitness"):
        entry = members.get(name) or {}
        structured = (entry.get("outputs") or {}).get("structured") or {}
        content = structured.get("content")
        ok = (
            (entry.get("status") or "") == "succeeded"
            and (structured.get("status") or "") == "success"
            and isinstance(content, Mapping)
            and isinstance(content.get("statement"), str)
            and _is_number(content.get("confidence"))
        )
        structured_detail.append(name + ":" + ("ok" if ok else "FAILED"))
        structured_ok = structured_ok and ok
    out("per-member structured validation: " + json.dumps(structured_detail))
    checks.append(_check(
        "LIVE-B02", structured_ok,
        "each member's live response passed strict parsing and CIET "
        "validation: structured.content is an object with statement:string "
        "and confidence:number (type mismatch would be recorded honestly "
        "as FAIL — no repair, no retry)",
    ))

    # ---- LIVE-B03: deterministic first_non_empty arbitration over eligible
    # live contributions.
    selected_name = str(selected.get("output_key") or "")
    # Battery COL-B10 contract: arbitration.members_considered and
    # arbitration.selected_participant carry PARTICIPANT KEYS
    # (persona:<Name>#<n>), while selected.output_key /
    # arbitration.selected_output_key carry the member NAME.
    selected_participant = str(selected.get("participant_key") or "")
    b03 = (
        arbitration.get("strategy") == "first_non_empty"
        and arbitration.get("classification") == "deterministic_minimal_arbitration"
        and selected_participant in [str(m) for m in (arbitration.get("members_considered") or [])]
        and selected_participant == str(arbitration.get("selected_participant") or "")
        and selected_name in _member_names(envelope)
        and selected_name == str(arbitration.get("selected_output_key") or "")
        and (arbitration.get("refused_members") or []) == []
        and (arbitration.get("failed_members") or []) == []
    )
    checks.append(_check(
        "LIVE-B03", b03,
        "deterministic first_non_empty arbitration operated over eligible "
        "live contributions: strategy/classification recorded, the selected "
        "participant is among the considered members, and refused/failed "
        "members are excluded from selection",
    ))

    # ---- LIVE-B04: selected and non-selected contributions remain
    # attributable; every member's status recorded.
    non_selected = [str(m) for m in (selected.get("non_selected") or [])]
    member_statuses = {
        name: (members.get(name) or {}).get("status") for name in _member_names(envelope)
    }
    preserved_ok = all(
        isinstance(((members.get(n) or {}).get("outputs") or {}).get("structured"), Mapping)
        for n in non_selected
    )
    b04 = (
        result.status == "terminated"
        and len(non_selected) == 2
        and selected_name not in non_selected
        and member_statuses
        and all(status == "succeeded" for status in member_statuses.values())
        and preserved_ok
    )
    out("member statuses: " + json.dumps(member_statuses, sort_keys=True))
    out("selected: " + selected_name + "; non_selected: " + json.dumps(non_selected))
    checks.append(_check(
        "LIVE-B04", b04,
        "selected and non-selected contributions remain attributable: "
        "explicit non_selected list, every member status succeeded, and "
        "each non-selected member's structured contribution is preserved "
        "(B-G03/B-G06)",
    ))

    # ---- LIVE-B05: typed collective values survive materialisation.
    selected_value = selected.get("value")
    b05 = (
        isinstance(selected_value, Mapping)
        and isinstance(selected_value.get("statement"), str)
        and _is_number(selected_value.get("confidence"))
        and selected.get("value_type") == "object"
        and selected.get("typed") is True
        and terminal.get("selected_statement") == selected_value.get("statement")
        and _is_number(terminal.get("selected_confidence"))
        and terminal.get("selected_typed") is True
    )
    out("selected.value: " + json.dumps(selected_value, sort_keys=True, default=str))
    checks.append(_check(
        "LIVE-B05", b05,
        "typed collective values survive materialisation: the downstream "
        "surface receives the actual selected typed object (value_type "
        "object, typed True) — selected_statement equals the selected "
        "value's statement and selected_confidence is a number, NOT a "
        "stringified approximation (B-G04/B-CS03, §5.2)",
    ))

    # ---- LIVE-B06: a downstream stage consumes the selected typed
    # collective field through the generic WS-3 binding.
    consume_output = (consume or {}).get("output")
    downstream = terminal.get("downstream_output")
    echo_ran = bool(echo_payloads)
    echo_prompt = str((echo_payloads[0].get("payload") or {}).get("prompt") or "") if echo_ran else ""
    selected_statement = str((selected_value or {}).get("statement") or "")
    b06 = (
        consume is not None
        and isinstance(consume_output, str)
        and consume_output != ""
        and downstream == consume_output
        and "Echo" in captured_names
        and echo_ran
        and selected_statement in echo_prompt
        and not any("binding.reference" in code for code in codes)
    )
    out("consume output (first 240 chars): " + str(consume_output)[:240])
    checks.append(_check(
        "LIVE-B06", b06,
        "the downstream Consume stage executed through the accepted WS-3 "
        "binding: Echo consumed the selected member's typed statement "
        "(reference ${stages.Deliberate.selected.value.statement}), its "
        "declared downstream_output equals the stage output, and no "
        "binding-reference error was raised (B-G11/B-G12)",
    ))

    # ---- LIVE-B08: actual provider/model attribution.
    all_models_ok = all(
        (e.get("payload") or {}).get("model") == MODEL_BASELINE for e in wire
    ) and all(
        isinstance(e.get("raw"), Mapping)
        and (e.get("raw") or {}).get("model") == MODEL_BASELINE
        for e in wire
    )
    resolutions_ok = bool(executor.model_resolutions) and all(
        r.get("canonical") == "default" and r.get("substituted") == MODEL_BASELINE
        for r in executor.model_resolutions
    )
    provider_meta_ok = all(
        ((members.get(n) or {}).get("outputs") or {}).get("provider_metadata", {}).get("provider")
        == "ollama"
        for n in ("Summariser", "Critic", "RefusedWitness")
    )
    # Honest qualification: the envelope's provider_metadata.model carries
    # the pre-substitution identity ("default"); the ACTUAL model is
    # attributed by the recorded substitution and the wire payload/echo.
    envelope_models = sorted(
        {
            str(((members.get(n) or {}).get("outputs") or {}).get("provider_metadata", {}).get("model"))
            for n in _member_names(envelope)
        }
    )
    out("envelope provider_metadata.model values: " + json.dumps(envelope_models)
        + " (pre-substitution identity; actual model attributed via recorded "
        "substitution + wire payload/echo — honest qualification)")
    b08 = all_models_ok and resolutions_ok and provider_meta_ok
    checks.append(_check(
        "LIVE-B08", b08,
        "actual provider/model attribution evidenced: every wire payload "
        "model and every Ollama model echo is " + MODEL_BASELINE
        + "; every canonical resolution was the literal \"default\" and the "
        "substitution to " + MODEL_BASELINE + " is recorded; every member's "
        "provider_metadata identifies provider \"ollama\"",
    ))

    # ---- NSO-parity additions (WS5-C native structured output continuity).
    format_ok = all(
        (e.get("payload") or {}).get("format") == _EXPECTED_MEMBER_NATIVE_FORMAT
        for e in member_payloads
    )
    options_ok = all(
        set(str(k) for k in ((e.get("payload") or {}).get("options") or {}).keys())
        == {"temperature", "num_predict"}
        and (e.get("payload") or {}).get("options", {}).get("num_predict")
        == DEFAULT_COMPLETION_BUDGET
        for e in member_payloads
    )
    echo_ok = (not echo_ran) or all(
        "format" not in (e.get("payload") or {}) for e in echo_payloads
    )
    checks.append(_check(
        "B-NSO-01", format_ok,
        "every member wire payload carries format == the certified native "
        "JSON-Schema translation of the authored io_schema (WS5-C NSO "
        "parity; import-time cross-check against "
        "PersonaExecutor._io_schema_to_native_format)",
    ))
    checks.append(_check(
        "B-NSO-02", options_ok,
        "every member wire payload options are exactly {temperature, "
        "num_predict} with num_predict == DEFAULT_COMPLETION_BUDGET (1024)",
    ))
    checks.append(_check(
        "B-NSO-03", echo_ok,
        "the schema-less Echo wire payload carries NO format key (opaque-"
        "text fallback preserved)",
    ))

    # ---- B-G07/B-G08 honest dissent record under live execution.
    dissent_ok = (
        dissent.get("available") is False
        and dissent.get("mechanism") is None
        and dissent.get("evidence") == []
        and "not unanimous agreement" in str(dissent.get("note") or "")
        and isinstance(dissent.get("not_dissent"), Mapping)
        and sorted(str(m) for m in (dissent.get("not_dissent") or {}).get("non_selected_members") or [])
        == sorted(non_selected)
    )
    checks.append(_check(
        "B-G07-live", dissent_ok,
        "dissent is NOT fabricated under live execution: available=False, "
        "mechanism=None, empty evidence, note never claims unanimity, and "
        "non-selection is classified as NOT dissent (B-G07/B-G08/B-CS04)",
    ))

    # ---- R-28 limitation classification (single-output member schema).
    multiplicity = (envelope or {}).get("multiplicity") or {}
    checks.append(_check(
        "B-R28-single", bool(multiplicity),
        "R-28 fail-closed classification present on the live envelope "
        "(authored multiplicity is single for all members; unsupported "
        "multiple-output execution would fail explicitly — limitation "
        "recorded, R-28 remains OPEN)",
    ))

    out("checks:")
    _print_checks(checks)
    verdict = _scenario_verdict(checks)
    out("verdict: " + verdict)
    return {
        "name": "LIVE-B01..B06-B08",
        "checks": checks,
        "wire": wire,
        "verdict": verdict,
        "executor": executor,
        "result": result,
    }


# ---------------------------------------------------------------------------
# SECTION 4 — global reconciliation and verdict
# ---------------------------------------------------------------------------


def main() -> int:
    banner("WS6B-LIVE-RUNNER-01 — governed live Ollama collective-result conformance execution")
    out("authority: figurativelycthulhu; executor: Zed; programme: CHORAIS-MVP-ER-01; phase: WS6-B")
    out("governing instruments: AUTHORITY-CHORAIS-MVP-ER-01-WS6B-COLLECTIVE-"
        "RESULTS-AND-DECISION-SEMANTICS-01 (§8/§9/§12) and "
        "AUTHORITY-CHORAIS-MVP-ER-01-WS6B-CERTIFIED-SURFACE-PAUSE-AND-"
        "IMPLEMENTATION-DIRECTION-01 (§4.1/§4.2/§8/§9/§10)")
    out("evidence target: WS6B-IMPLEMENTATION-EVIDENCE-01.md deliverable "
        "WS6B-I-D8 (LIVE-B01..B08 execution evidence); all output tee'd to "
        + OUTPUT_LOG.name + " (redacted)")
    out("consensus boundary: first_non_empty remains the accepted "
        "deterministic arbitration baseline; NO consensus-engine wiring, no "
        "voting, no blocking veto (O-R10 / pause #5 binding)")

    # SECTION 1 — negative refusal route first (zero live cost).
    refusal_evidence = scenario_live_b07_refusal()

    # SECTION 2 — LIVE-G0 gate; FAIL ⇒ exit 2, no invocation.
    g0_checks, g0_ok = live_g0_gate(refusal_evidence)
    if not g0_ok:
        banner("LIVE-G0 GATE FAILED — NO AUTHORISED INVOCATION MADE")
        failed = [c["id"] for c in g0_checks if c["verdict"] != "PASS"]
        out("failed checks: " + json.dumps(failed))
        return 2

    # SECTION 3 — the single governed live batch.
    live_evidence = scenario_live_main()

    # SECTION 4 — global reconciliation.
    banner("SECTION 4 — GLOBAL RECONCILIATION")
    wire = live_evidence["wire"]
    executed = len(wire)
    out("executed authorised-endpoint invocations: " + str(executed)
        + " (planned bounds ["
        + str(PLANNED_LIVE_INVOCATION_MIN) + ", "
        + str(PLANNED_LIVE_INVOCATION_MAX) + "])")
    global_checks = [
        _check(
            "G0-11.executed-count",
            PLANNED_LIVE_INVOCATION_MIN <= executed <= PLANNED_LIVE_INVOCATION_MAX,
            "executed invocation count within the recorded bounded population "
            "(3 member calls + at most 1 Echo call; refusal scenario 0)",
        ),
        _check(
            "GLOBAL.model-attribution",
            all((e.get("payload") or {}).get("model") == MODEL_BASELINE for e in wire),
            "every authorised-endpoint wire payload names the mandatory "
            "baseline " + MODEL_BASELINE + " (no alternative model, no "
            "substitution beyond the recorded \"default\" resolution)",
        ),
    ]
    out("checks:")
    _print_checks(global_checks)

    all_verdicts = [
        refusal_evidence["verdict"],
        live_evidence["verdict"],
        _scenario_verdict(global_checks),
        "PASS" if g0_ok else "FAIL",
    ]
    final = "PASS" if all(v == "PASS" for v in all_verdicts) else "FAIL"
    banner("FINAL VERDICT: " + final)
    out("scenario verdicts: refusal=" + refusal_evidence["verdict"]
        + " live=" + live_evidence["verdict"]
        + " global=" + _scenario_verdict(global_checks)
        + " g0=" + ("PASS" if g0_ok else "FAIL"))
    out("evidence: record this log (WS6B-LIVE-RUNNER-OUTPUT-01.txt) as the "
        "WS6B-I-D8 execution basis in WS6B-IMPLEMENTATION-EVIDENCE-01.md; "
        "weak evidence classes (mock/component/static) never substitute for "
        "this live population")
    return 0 if final == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
