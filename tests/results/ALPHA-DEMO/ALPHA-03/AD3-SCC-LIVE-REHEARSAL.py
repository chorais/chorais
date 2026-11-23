"""ALPHA-DEMO:3 / AD3-WP2 — Scenario C (End User) LIVE rehearsal.

Authority determination AD3-WP2 Scenario C Live Rehearsal: APPROVED (2026-11-23);
Scenario C elevated to the highest remaining execution priority. This harness
executes the full end-user arc from a CLEAN environment:

    one screen -> one prompt -> declared multi-persona congregation
    -> DP-7 provider route (ollama / gemma4:12b ONLY, standing pause)
    -> consensus -> explanation surfaces -> trace evidence

Rehearsal questions evidenced (Authority RC-1..RC-4; RC-5 assessed from the
captured surfaces, not claimed):
  RC-1  clean-environment execution without operator intervention
        (fresh runtime node, fresh server, fresh artefacts dir; every step
        driven by this script — no manual fixing)
  RC-4  total arc timing (startup + execution measured; the ≤4-minute
        question is answered with numbers, sequentially-fanned-out members
        are the dominant cost)
  surfaces  which trust surfaces the result actually carries (consensus
        ranking, selected persona, persona-reported confidence/dissent,
        governance outcomes or their truthful absence, trace hash)

AP-1: whatever this script prints is what happened. governance_outcomes is
reported as absent when the run carries none (D-M5.3-4 discipline); no
capability is claimed beyond what is demonstrated.

Run from repo root:
  CHORAIS_OLLAMA_ENDPOINT=http://192.168.68.86:11434 \
    .venv/bin/python tests/results/ALPHA-DEMO/ALPHA-03/AD3-SCC-LIVE-REHEARSAL.py
"""

import json
import os
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

import uvicorn

from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api

HOST = "127.0.0.1"
PORT = 8791
BASE = f"http://{HOST}:{PORT}"
ENDPOINT = os.environ.get("CHORAIS_OLLAMA_ENDPOINT", "")
MODEL = "gemma4:12b"
QUERY = (
    "Our team must decide by Friday whether to migrate our customer records "
    "to a new platform. What should we weigh, and what would make you "
    "confident in the decision?"
)
CONGREGATION = "path:tests/results/ALPHA-DEMO/ALPHA-03/assets/alpha-congregation.json"

LOG_PATH = Path(__file__).with_suffix(".log")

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
        with urllib.request.urlopen(req, body, timeout=600) as resp:
            return resp.status, dict(resp.headers), _parse(resp.read())
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), _parse(e.read())


def main() -> int:
    if not ENDPOINT:
        print("FAIL: CHORAIS_OLLAMA_ENDPOINT not set — Scenario C requires the DP-7 endpoint")
        return 1
    print(f"DP-7 endpoint: {ENDPOINT} (certified route: ollama / {MODEL})")
    print(f"Congregation: {CONGREGATION} (declared members: analyst, creative, ethicist)")
    print()

    t_start = time.time()
    runtime = SutartiRuntime(node_id="sutarti-alpha03-scenario-c")
    runtime.startup()
    # Bridge must watch the directory the runtime persists traces into.
    # persist_run_trace_artefact defaults to cwd-rooted outputs/traces (D4),
    # and the live bridge defaults to the same path — wiring them to the
    # default keeps the artefacts channel truthful (run 1 pointed the bridge
    # at an unused tempdir: harness-side mismatch, channel truthfully empty).
    app = create_sutarti_api(runtime)
    config = uvicorn.Config(app, host=HOST, port=PORT, log_level="error")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    for _ in range(50):
        if server.started:
            break
        time.sleep(0.1)
    startup_elapsed = time.time() - t_start
    print(f"RC-1 timing: clean-environment startup = {startup_elapsed:.1f}s "
          f"(real runtime.startup() + real uvicorn + live bridge watching outputs/traces)")
    print()

    result: dict = {}
    try:
        # The one screen is served from the platform origin.
        status, _, body = request("GET", "/")
        is_html = isinstance(body, dict) and str(body.get("raw", ""))[:1] == "<"
        check(
            "RC-1: one-screen end-user surface served from a clean start (GET /)",
            status == 200 and is_html,
            f"status={status}",
        )

        # One prompt -> declared congregation -> consensus -> explanation.
        print(f"Executing live governed congregation ({MODEL}, 3 declared members, "
              f"sequential fan-out)…")
        t0 = time.time()
        status, _, body = request(
            "POST",
            "/api/execute",
            payload={
                "query": QUERY,
                "actor_reference": CONGREGATION,
                "actor_type": "cluster",
                "provider": "ollama",
                "model": MODEL,
            },
        )
        elapsed = time.time() - t0
        result = body.get("result") or {}
        check(
            "Scenario C: declared multi-persona congregation completes through the governed path",
            status == 200 and result.get("status") == "completed",
            json.dumps(result)[:400],
        )

        ranking = result.get("consensus_ranking") or []
        selected = result.get("selected_persona_id")
        check(
            "Scenario C: consensus ranking produced by the authoritative pipeline",
            isinstance(ranking, list) and len(ranking) >= 2,
            f"consensus_ranking={ranking!r}",
        )
        check(
            "Scenario C: selected persona identified by consensus",
            bool(selected),
            f"selected_persona_id={selected!r}",
        )

        output = result.get("output", "")
        check(
            "AD-SC-3: live provider-backed cognition (real model output, not an error string)",
            isinstance(output, str) and len(output.strip()) > 0,
            f"output[:120]={output[:120]!r}",
        )

        container = None
        if output.strip().startswith("{"):
            try:
                parsed = json.loads(output)
                if isinstance(parsed, dict) and isinstance(parsed.get("argument"), str):
                    container = parsed
            except json.JSONDecodeError:
                container = None
        if container is not None:
            print(f"  persona container: argument[:160]={container['argument'][:160]!r}")
            print(f"  persona-reported confidence: {container.get('confidence')!r} "
                  f"(AP-1: persona-reported, never model-calibrated)")
            print(f"  recorded dissent: {container.get('dissent')!r}")

        governance = result.get("governance_outcomes")
        print(f"  governance_outcomes carried: {bool(governance)}"
              + ("" if governance else
                 " (truthful absence — plain-provider path D-M5.3-4; surface must not fabricate)"))

        trace_hash = result.get("trace_hash", "")
        check(
            "Scenario C: trace hash present (the receipt)",
            bool(trace_hash),
            f"trace_hash={trace_hash!r}",
        )
        artefact = Path(result.get("trace_artefact", ""))
        check(
            "Scenario C: execution traceable to a stored real artefact",
            artefact.exists() and artefact.stat().st_size > 0,
            str(artefact),
        )
        print(f"  RC-4 timing: congregation execution = {elapsed:.1f}s "
              f"(3 declared members, sequential governed fan-out)")
        print(f"  consensus_ranking = {ranking!r}")
        print(f"  selected_persona_id = {selected!r}")
        print(f"  trace_hash = {trace_hash}")
        print(f"  trace_artefact = {artefact.name} ({artefact.stat().st_size if artefact.exists() else 0} bytes)")
        print()

        # The operator window watches the same execution (second-window story).
        status, _, event = request("GET", "/api/live/executions")
        data = (event or {}).get("data", {})
        check(
            "Second window: operator completion event matches the user-visible execution",
            status == 200
            and event.get("type") == "executions"
            and data.get("phase") == "completed"
            and data.get("exec_id") == result.get("exec_id")
            and data.get("trace_hash") == trace_hash,
            json.dumps(event)[:300],
        )

        status, _, listing = request("GET", "/api/live/artifacts")
        names = [a.get("name") for a in (listing or {}).get("data", {}).get("artifacts", [])]
        check(
            "Second window: artefacts channel reflects the real persisted trace",
            status == 200 and artefact.name in names,
            json.dumps(names)[:300],
        )

        total = startup_elapsed + elapsed
        print()
        print(f"RC-4 total: startup {startup_elapsed:.1f}s + execution {elapsed:.1f}s "
              f"= {total:.1f}s (≤240s question)")
    finally:
        server.should_exit = True
        thread.join(timeout=5)

    # Persist the full evidence record.
    record = {
        "rehearsal": "AD3-WP2 Scenario C live (ALPHA-DEMO:3)",
        "date": time.strftime("%Y-%m-%d %H:%M:%S"),
        "dp7_endpoint": ENDPOINT,
        "model": MODEL,
        "congregation_reference": CONGREGATION,
        "query": QUERY,
        "startup_seconds": round(startup_elapsed, 1),
        "execution_seconds": round(elapsed, 1),
        "total_seconds": round(startup_elapsed + elapsed, 1),
        "result": result,
        "failures": failures,
    }
    LOG_PATH.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(f"\nEvidence record written: {LOG_PATH}")

    print()
    if failures:
        print(f"SCENARIO C LIVE REHEARSAL: FAILED ({len(failures)} failure(s))")
        return 1
    print("SCENARIO C LIVE REHEARSAL: PASS — one prompt, one congregation, "
          "one result, one explanation, one receipt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
