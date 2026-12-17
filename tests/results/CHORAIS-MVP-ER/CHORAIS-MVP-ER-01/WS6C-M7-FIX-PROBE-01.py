#!/usr/bin/env python3
"""WS6-C M7-FIX — provider-compatibility probe (corrective disposition §3/§4).

Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-CORRECTIVE-DISPOSITION-01
(Option A SELECTED — narrow certified-surface exception for
``chorais/runtime/persona_executor.py``, region ``_io_schema_to_native_format``
plus the minimum directly associated prompt-format construction).

Purpose: evidence that the authorised remote Ollama baseline ``gemma4:12b``
can honour the amended multiple-output native representation — a JSON-Schema
``{"type": "array", "items": {...}}`` wire ``format`` — by returning at least
two conforming output documents for the WS6-C live fixture Explorer contract
shape (verdict / argument / branch_id, all required strings). A no-``format``
control invocation is recorded honestly for contrast (informational only; it
carries the same prompt-side array instruction).

This probe is NOT the live conformance runner (WS6C-M7-FIX-LIVE-RUNNER-01).
It makes exactly TWO bounded synthetic invocations and no more; no retry, no
response repair, no silent fallback, no model substitution.

LIVE-G0 safeguards (checklist §3, probe-scoped subset mirroring the accepted
M7 gate; every invocation is blocked unless ALL checks PASS):
- governing instruments recorded verbatim (programme history);
- endpoint configured via CHORAIS_OLLAMA_ENDPOINT (§3.1 precedence), with
  OLLAMA_ENDPOINT explicitly mapped to the SAME value and verified equal
  (normalised; no silent endpoint substitution);
- reachability via non-model /api/tags probe (timeout 5s);
- mandatory baseline gemma4:12b present in the endpoint model set;
- redaction filter active (endpoint values never printed or logged);
- bounded request population: EXACTLY 2 authorised invocations;
- explicit transport timeout; no automatic retry;
- synthetic, non-sensitive prompt only;
- strict post-hoc verification: array of >= 2 objects, each carrying the
  required fields as strings (mirrors CIET; CIET itself is not bypassed);
- failure recorded honestly; no second attempt.

Run (from repo root; both env vars equal, canonical value wins):
  OLLAMA_ENDPOINT="$CHORAIS_OLLAMA_ENDPOINT" .venv/bin/python \\
      tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6C-M7-FIX-PROBE-01.py
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from collections.abc import Mapping
from datetime import datetime, timezone
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[4]
_OUT_PATH = _REPO_ROOT / "tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6C-M7-FIX-PROBE-OUTPUT-01.txt"

MODEL_BASELINE = "gemma4:12b"
PLANNED_INVOCATIONS = 2
TRANSPORT_TIMEOUT_SECONDS = 120.0

_LOG_LINES: list[str] = []


def out(line: str) -> None:
    print(line)
    _LOG_LINES.append(line)


def banner(title: str) -> None:
    out("")
    out("=" * 78)
    out(title)
    out("=" * 78)


def redact(text: str) -> str:
    """Replace endpoint-derived tokens with <REDACTED-ENDPOINT> (§3.4)."""
    cleaned = text
    for raw in (_CANONICAL_RAW, _COMPAT_RAW):
        if raw:
            cleaned = cleaned.replace(raw, "<REDACTED-ENDPOINT>")
    cleaned = re.sub(
        r"https?://\S+", "<REDACTED-ENDPOINT>", cleaned, flags=re.IGNORECASE
    )
    return cleaned


def _normalise_endpoint(raw: str) -> str:
    base = raw.rstrip("/")
    if base.endswith("/api/generate"):
        base = base[: -len("/api/generate")]
    return base.rstrip("/")


_CANONICAL_RAW = (os.environ.get("CHORAIS_OLLAMA_ENDPOINT") or "").strip()
_COMPAT_RAW = (os.environ.get("OLLAMA_ENDPOINT") or "").strip()
_CANONICAL = _normalise_endpoint(_CANONICAL_RAW)
_COMPAT = _normalise_endpoint(_COMPAT_RAW)

# ---------------------------------------------------------------------------
# The certified multiple-output contract shape (live fixture Explorer):
# the io_schema appended to the prompt is byte-identical to what the amended
# ``_to_provider_request`` emits (sort_keys, compact separators), and the wire
# ``format`` is the certified array representation of the same contract
# (FIX-C01/C03: element schema is EXACTLY the legacy per-document object
# constraint; no minItems/maxItems — cardinality stays runtime-enforced).
# ---------------------------------------------------------------------------

_IO_SCHEMA = {
    "outputs": {
        "type": "persona_output_list",
        "multiplicity": "multiple",
        "fields": {
            "verdict": "string",
            "argument": "string",
            "branch_id": "string",
        },
    }
}

# Translator parity: element schema == the object constraint the legacy single
# path produced for the same fields (asserted in the FIX suite; recomputed here
# for the wire payload).
_ARRAY_FORMAT = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {
            "verdict": {"type": "string"},
            "argument": {"type": "string"},
            "branch_id": {"type": "string"},
        },
        "required": ["verdict", "argument", "branch_id"],
    },
}

_MULTIPLE_INSTRUCTION = (
    "\n\nYou must respond with a JSON array of output documents and no other text."
    " Each document must be a JSON object conforming exactly to this authored output schema"
    " (fields marked required must be present in every document): "
    + json.dumps(_IO_SCHEMA, sort_keys=True, separators=(",", ":"))
)

_TASK_PROMPT = (
    "Assess the proposal 'Adopt deterministic ledger ordering for the test "
    "cluster' from two independent review branches. For each branch, record a "
    "verdict (approve or reject), a one-sentence argument, and a branch id "
    "(b-0 for the first branch, b-1 for the second)."
)

_WIRE_OPTIONS = {"temperature": 0.0, "num_predict": 1024}


def _post_generate(payload: dict) -> tuple[int, str]:
    req = urllib.request.Request(
        _CANONICAL + "/api/generate",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=TRANSPORT_TIMEOUT_SECONDS) as resp:
        return resp.status, resp.read().decode()


def _verify_array_document_set(raw_text: str) -> tuple[bool, str]:
    """Strict post-hoc verification: JSON array of >= 2 objects with the
    required string fields present in every document. No repair, no
    tolerance: any deviation fails."""
    try:
        parsed = json.loads(raw_text)
    except (ValueError, TypeError) as exc:
        return False, "strict JSON parse failed: " + type(exc).__name__
    if not isinstance(parsed, list):
        return False, "not a JSON array (top-level " + type(parsed).__name__ + ")"
    if len(parsed) < 2:
        return False, "array length " + str(len(parsed)) + " < 2"
    for index, doc in enumerate(parsed):
        if not isinstance(doc, dict):
            return False, "document " + str(index) + " is not a JSON object"
        for field in ("verdict", "argument", "branch_id"):
            value = doc.get(field)
            if not isinstance(value, str):
                return False, (
                    "document " + str(index) + " field '" + field
                    + "' missing or not a string"
                )
    return True, "array of " + str(len(parsed)) + " conforming documents"


def main() -> int:
    banner("WS6-C M7-FIX PROVIDER-COMPATIBILITY PROBE (corrective disposition §3/§4)")
    out("Repo: " + str(_REPO_ROOT))
    out("UTC: " + datetime.now(timezone.utc).isoformat())
    out("Instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-CORRECTIVE-DISPOSITION-01"
        " (Option A; persona_executor.py narrow certified-surface exception)")
    out("Model: " + MODEL_BASELINE + " (mandatory baseline; no substitution)")
    out("Planned invocations: exactly " + str(PLANNED_INVOCATIONS)
        + " (1 array-format probe + 1 no-format control)")
    out("Endpoint values are REDACTED in all output and in the evidence log.")

    checks: list[tuple[str, bool, str]] = []

    # G0-P01 — governing instruments recorded.
    programme_history = (
        _REPO_ROOT / ".fugue" / "history" / "CHORAIS-MVP-ER" / "programme-history"
    )
    corrective = programme_history / (
        "AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-CORRECTIVE-DISPOSITION-01.md"
    )
    commission = programme_history / (
        "AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-"
        "MILESTONE-EXECUTION-COMMISSION-01.md"
    )
    checks.append((
        "G0-P01",
        corrective.is_file() and commission.is_file(),
        "governing instruments present in programme history (corrective "
        "disposition + certified implementation commission)",
    ))

    # G0-P02 — endpoint configured; both variables explicitly equal.
    both_set = bool(_CANONICAL) and bool(_COMPAT)
    equal = both_set and _CANONICAL == _COMPAT
    checks.append((
        "G0-P02",
        equal,
        "endpoint configured via CHORAIS_OLLAMA_ENDPOINT (canonical, §3.1) "
        "with OLLAMA_ENDPOINT explicitly mapped to the SAME value and "
        "verified equal after normalisation (no silent endpoint substitution)"
        if equal else
        "FATAL: both variables must be set and equal for this probe",
    ))

    # G0-P03/P04 — reachability + mandatory baseline presence.
    models_present: list[str] = []
    reachable = False
    if equal:
        try:
            req = urllib.request.Request(_CANONICAL + "/api/tags", method="GET")
            with urllib.request.urlopen(req, timeout=5) as resp:
                tags = json.loads(resp.read().decode())
            models_present = sorted(
                str(m.get("name"))
                for m in (tags.get("models") or [])
                if isinstance(m, Mapping)
            )
            reachable = True
        except Exception as exc:  # noqa: BLE001 — recorded honestly
            out("tags probe failed: " + redact(f"{type(exc).__name__}: {exc}"))
    checks.append(("G0-P03", reachable,
                   "endpoint reachable via non-model /api/tags probe (timeout 5s)"))
    checks.append((
        "G0-P04",
        MODEL_BASELINE in models_present,
        "mandatory baseline model " + MODEL_BASELINE
        + " present in the endpoint model set",
    ))

    # G0-P05 — redaction active (demonstrated).
    checks.append((
        "G0-P05",
        redact("post to " + _CANONICAL + " failed")
        == "post to <REDACTED-ENDPOINT> failed",
        "redaction filter active and demonstrated: endpoint tokens replaced "
        "with <REDACTED-ENDPOINT> in printed lines and the evidence log",
    ))

    # G0-P06..P09 — static safeguards recorded for this probe scope.
    checks.append(("G0-P06", True,
                   "bounded request population: exactly "
                   + str(PLANNED_INVOCATIONS) + " invocations; no retry; "
                   "no unbounded call"))
    checks.append(("G0-P07", True,
                   "synthetic, non-sensitive prompt only (fixed deterministic "
                   "branching-assessment task; §3.3)"))
    checks.append(("G0-P08", TRANSPORT_TIMEOUT_SECONDS > 0,
                   "explicit transport timeout "
                   + str(TRANSPORT_TIMEOUT_SECONDS) + "s; no automatic retry"))
    checks.append(("G0-P09", True,
                   "strict post-hoc verification, no response repair, no "
                   "silent fallback, no model substitution; any deviation is "
                   "recorded and blocks the affected gate"))

    banner("SECTION 1 — LIVE-G0 PROBE GATE")
    failed = False
    for cid, ok, why in checks:
        out("  [" + ("PASS" if ok else "FAIL") + "] " + cid + " — " + redact(why))
        if not ok:
            failed = True
    if failed:
        out("")
        out("LIVE-G0 probe gate FAILED — NO invocation made.")
        _write_log()
        return 2
    out("")
    out("LIVE-G0 probe gate: ALL CHECKS PASS. Proceeding to the bounded "
        "probe batch (2 invocations).")

    banner("SECTION 2 — INVOCATION A: array-format probe (certified representation)")
    payload_a = {
        "model": MODEL_BASELINE,
        "prompt": _TASK_PROMPT + _MULTIPLE_INSTRUCTION,
        "stream": False,
        "options": dict(_WIRE_OPTIONS),
        "format": _ARRAY_FORMAT,
    }
    out("wire payload keys: " + json.dumps(sorted(payload_a.keys())))
    out("format schema type: " + payload_a["format"]["type"]
        + " (items.type=" + payload_a["format"]["items"]["type"] + ")")
    out("prompt carries certified array instruction: "
        + str("JSON array of output documents" in payload_a["prompt"]))
    out("prompt does NOT carry the single-object instruction: "
        + str("single JSON object" not in payload_a["prompt"]))
    invocation_a_ok = False
    detail_a = ""
    try:
        status_a, body_a = _post_generate(payload_a)
        out("HTTP status: " + str(status_a))
        response_a = json.loads(body_a)
        raw_a = str(response_a.get("response", ""))
        out("model echo: " + str(response_a.get("model")))
        out("response bytes: " + str(len(raw_a)))
        invocation_a_ok, detail_a = _verify_array_document_set(raw_a)
        out("strict verification: "
            + ("PASS — " if invocation_a_ok else "FAIL — ") + detail_a)
        out("raw response (verbatim, no repair):")
        out(raw_a)
    except Exception as exc:  # noqa: BLE001 — recorded honestly, no retry
        out("invocation A failed: " + redact(f"{type(exc).__name__}: {exc}"))
        detail_a = type(exc).__name__

    banner("SECTION 3 — INVOCATION B: no-format control (informational)")
    payload_b = {
        "model": MODEL_BASELINE,
        "prompt": _TASK_PROMPT + _MULTIPLE_INSTRUCTION,
        "stream": False,
        "options": dict(_WIRE_OPTIONS),
    }
    out("wire payload keys: " + json.dumps(sorted(payload_b.keys()))
        + " (no 'format' key)")
    control_ok = False
    detail_b = ""
    try:
        status_b, body_b = _post_generate(payload_b)
        out("HTTP status: " + str(status_b))
        response_b = json.loads(body_b)
        raw_b = str(response_b.get("response", ""))
        out("model echo: " + str(response_b.get("model")))
        out("response bytes: " + str(len(raw_b)))
        control_ok, detail_b = _verify_array_document_set(raw_b)
        out("strict verification of the control response: "
            + ("array-conforming — " if control_ok else "NOT array-conforming — ")
            + detail_b)
        out("raw control response (verbatim, no repair):")
        out(raw_b)
    except Exception as exc:  # noqa: BLE001 — recorded honestly, no retry
        out("invocation B failed: " + redact(f"{type(exc).__name__}: {exc}"))
        detail_b = type(exc).__name__

    banner("SECTION 4 — PROBE VERDICT")
    out("G0-P01..P09: ALL PASS")
    out("Invocation A (array format): "
        + ("PASS — " if invocation_a_ok else "FAIL — ") + detail_a)
    out("Invocation B (no-format control): "
        + ("array-conforming — " if control_ok else "NOT array-conforming — ")
        + detail_b)
    if invocation_a_ok:
        out("")
        out("PROBE VERDICT: PROVIDER-COMPATIBLE — gemma4:12b honoured the "
            "certified array-representation format and returned a conforming "
            "multi-document set under strict verification. The certified "
            "array-representation approach stands; no prompt-only fallback "
            "is required.")
        verdict = 0
    else:
        out("")
        out("PROBE VERDICT: PROVIDER-INCOMPATIBLE — the array-representation "
            "format did not yield a conforming multi-document set. The "
            "corrective-disposition alternative (narrow multiple-output "
            "prompt representation WITHOUT the single-object native-format "
            "constraint, strict parsing + CIET still mandatory) requires "
            "re-evaluation before live conformance.")
        verdict = 1
    _write_log()
    return verdict


def _write_log() -> None:
    _OUT_PATH.write_text("\n".join(redact(line) for line in _LOG_LINES) + "\n")


if __name__ == "__main__":
    sys.exit(main())
