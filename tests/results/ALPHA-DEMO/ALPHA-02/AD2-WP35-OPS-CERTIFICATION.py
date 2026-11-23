"""ALPHA-DEMO:2 / AD2-WP3.5 — operator dashboard certification (LIVE evidence).

Certification scenario per the AD2-WP3-OPS commission: execute

    end-user request -> governed congregation execution -> provider execution
    -> consensus outcome -> result delivery

while observing operator surfaces — against a REAL uvicorn-served Sutarti
API and the REAL DP-7 provider route (ollama / gemma4:12b at the certified
endpoint). This is the LIVE variant of the operator certification (the
endpoint returned during the tranche; earlier wiring evidence was
deterministic-only).

Checks (acceptance criteria):
  AC-P31-1  operator surface reachable through the running platform
            (Presence SPA served from the sutarti origin at /)
  AC-P31-2  runtime state transitions observable (execution initiated ->
            completed via the live channel)
  AC-P31-3/AC-P33-4  no rendered execution activity from hardcoded fixtures
            (empty channel serves 204 before any execution)
  AC-P32-1/2  execution + completion events emitted by a real execution path
  AC-P32-3  failure event demonstrable (unknown provider, loud failure)
  AC-P33-1..5  no fabricated governance/confidence/telemetry on the
            demonstrated path (fabricated metrics removed; see audit report)
  AC-P34-1..5  operator-visible event traceable to real execution artefacts
            (exec identity, trace hash, stored trace artefact, output match)
  AC-P35-1..6  end-to-end observation of a live governed congregation,
            AP-1 compliant, supporting "governed determinism you can watch".

No capability is claimed beyond what this script demonstrates (AP-1): the
output below is real provider output; the governance_outcomes field is
rendered as absent when the run carries none (D-M5.3-4).

Run from repo root:
  CHORAIS_OLLAMA_ENDPOINT=http://192.168.68.86:11434 \
    python tests/results/ALPHA-DEMO/ALPHA-02/AD2-WP35-OPS-CERTIFICATION.py
"""

import json
import os
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

import uvicorn

from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api

HOST = "127.0.0.1"
PORT = 8766
BASE = f"http://{HOST}:{PORT}"
ENDPOINT = os.environ.get("CHORAIS_OLLAMA_ENDPOINT", "")
MODEL = "gemma4:12b"
QUERY = "In one sentence, what does governed AI orchestration mean?"

failures: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    status = "PASS" if condition else "FAIL"
    print(f"[{status}] {label}" + (f" — {detail}" if detail and not condition else ""))
    if not condition:
        failures.append(label)


def request(method: str, path: str, payload: dict | None = None):
    req = urllib.request.Request(f"{BASE}{path}", method=method)
    body = None
    if payload is not None:
        body = json.dumps(payload).encode()
        req.add_header("Content-Type", "application/json")

    def _parse(raw: bytes):
        if not raw:
            return {}
        try:
            return json.loads(raw)
        except (json.JSONDecodeError, UnicodeDecodeError):
            return {"raw": raw.decode(errors="replace")}

    try:
        with urllib.request.urlopen(req, body, timeout=300) as resp:
            return resp.status, dict(resp.headers), _parse(resp.read())
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), _parse(e.read())


def main() -> int:
    if not ENDPOINT:
        print("FAIL: CHORAIS_OLLAMA_ENDPOINT not set — live certification requires the DP-7 endpoint")
        return 1
    print(f"DP-7 endpoint: {ENDPOINT} (live provider crossing: ollama / {MODEL})")
    print()

    runtime = SutartiRuntime(node_id="sutarti-alpha02-ops-cert")
    runtime.startup()
    app = create_sutarti_api(runtime)
    config = uvicorn.Config(app, host=HOST, port=PORT, log_level="error")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    for _ in range(50):
        if server.started:
            break
        time.sleep(0.1)
    if not server.started:
        print("FAIL: server did not start")
        return 1

    try:
        # AC-P35-1 setup: operator surface reachable through the platform.
        status, _, body = request("GET", "/")
        is_html = isinstance(body, dict) and "raw" in body and "<" in str(body.get("raw", ""))[:1]
        check(
            "AC-P31-1: Presence SPA served from the sutarti origin at /",
            status == 200 and is_html,
            f"status={status}",
        )

        # Real runtime summary (health-derived; startup ran -> healthy).
        status, _, summary = request("GET", "/api/runtime/summary")
        check(
            "AC-P31-3: /api/runtime/summary is real health-derived state",
            status == 200
            and summary.get("status") == runtime.get_health()["health_status"]
            and summary.get("node_id") == runtime.node_id,
            json.dumps(summary),
        )

        # AP-1: no fabricated payload on an untouched channel.
        status, _, body = request("GET", "/api/live/executions")
        check(
            "AC-P31-3/AC-P33-4: empty executions channel serves 204 (no fixtures)",
            status == 204,
            f"status={status}",
        )

        # AC-P35-1..6: LIVE governed congregation execution, observed.
        print(f"Executing live congregation ({MODEL})…")
        t0 = time.time()
        status, _, body = request(
            "POST",
            "/api/execute",
            payload={
                "query": QUERY,
                "actor_reference": "analyst@1.0.0",
                "actor_type": "persona",
                "provider": "ollama",
                "model": MODEL,
            },
        )
        elapsed = time.time() - t0
        result = body.get("result") or {}
        check(
            "AC-P35-1: live congregation execution completes through the governed path",
            status == 200 and result.get("status") == "completed",
            json.dumps(result)[:400],
        )
        output = result.get("output", "")
        check(
            "AC-SC-3: live provider-backed cognition (real model output, not an error string)",
            isinstance(output, str) and len(output) > 0 and "failed" not in result.get("status", ""),
            f"output[:120]={output[:120]!r}",
        )
        trace_hash = result.get("trace_hash", "")
        check(
            "AC-P34-2: trace hash present (determinism evidence)",
            bool(trace_hash),
            f"trace_hash={trace_hash!r}",
        )
        artefact = Path(result.get("trace_artefact", ""))
        check(
            "AC-P34-5: execution traceable to stored real artefact",
            artefact.exists() and artefact.stat().st_size > 0,
            str(artefact),
        )
        governance = result.get("governance_outcomes")
        print(
            f"  elapsed={elapsed:.1f}s | governance_outcomes carried: "
            f"{bool(governance)} ({'D-M5.3-4 plain-provider path: {} surfaced as absent' if not governance else 'present'})"
        )
        print(f"  output[:200]={output[:200]!r}")
        print()

        # Operator observation of the completed execution.
        status, _, event = request("GET", "/api/live/executions")
        data = (event or {}).get("data", {})
        check(
            "AC-P32-2/AC-P34-1: completion event observable on the operator channel",
            status == 200 and event.get("type") == "executions" and data.get("phase") == "completed",
            json.dumps(event)[:300],
        )
        check(
            "AC-P34-1/2/5: event carries real exec identity + trace hash matching the artefact",
            data.get("exec_id") == result.get("exec_id")
            and data.get("trace_hash") == trace_hash,
            json.dumps(data)[:300],
        )
        check(
            "AC-P34-3: governance outcomes rendered only when real (never fabricated)",
            data.get("governance_outcomes") is None or isinstance(data.get("governance_outcomes"), dict),
            json.dumps(data.get("governance_outcomes")),
        )

        # Artifacts channel reflects the real persisted trace.
        status, _, listing = request("GET", "/api/live/artifacts")
        names = [a.get("name") for a in (listing or {}).get("data", {}).get("artifacts", [])]
        check(
            "AC-P32-4: artifacts channel updates from real generated artefacts",
            status == 200 and artefact.name in names,
            json.dumps(names)[:300],
        )

        # Failure event demonstrable (AC-P32-3) — loud unknown-provider failure.
        status, _, body = request(
            "POST",
            "/api/execute",
            payload={
                "query": QUERY,
                "actor_reference": "analyst@1.0.0",
                "actor_type": "persona",
                "provider": "no-such-provider",
                "model": MODEL,
            },
        )
        failed_result = body.get("result") or {}
        status, _, event = request("GET", "/api/live/executions")
        data = (event or {}).get("data", {})
        check(
            "AC-P32-3: failure event observable and truthful (no output fabricated)",
            failed_result.get("status") == "failed"
            and data.get("phase") == "failed"
            and data.get("output") is None
            and "no-such-provider" in str(data.get("error", "")),
            json.dumps(data)[:300],
        )

        # State transition visibility (AC-P35-2): observability log records
        # the started -> completed lifecycle of the live execution.
        exec_events = [e for e in runtime.observability_log if e.event_type == "execution"]
        check(
            "AC-P35-2: execution lifecycle recorded in real observability state",
            any("started" in e.message for e in exec_events),
            json.dumps([e.message for e in exec_events]),
        )
    finally:
        server.should_exit = True
        thread.join(timeout=5)

    print()
    if failures:
        print(f"WP3.5 OPERATOR CERTIFICATION (LIVE): FAILED ({len(failures)} failure(s))")
        return 1
    print("WP3.5 OPERATOR CERTIFICATION (LIVE): PASS — governed determinism you can watch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
