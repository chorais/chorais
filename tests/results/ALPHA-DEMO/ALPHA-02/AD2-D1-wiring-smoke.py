"""ALPHA-DEMO:2 / D1 wiring smoke — real HTTP surface (evidence script).

Verifies, against a REAL uvicorn-served Sutarti API (not TestClient):

1. CORS preflight: OPTIONS /api/execute with Origin +
   Access-Control-Request-Method: POST returns CORS headers — the browser
   preflight the Presence end-user surface depends on (D1 wiring gap fix).
2. POST /api/execute (Origin'd, congregation fields, ollama route) without
   CHORAIS_OLLAMA_ENDPOINT configured: loud failure contract — result.status
   == "failed", error names the missing endpoint configuration, and no
   "output" key is present (AP-1: error never presented as model output).
   This is a deterministic wiring check only — it makes NO live-cognition
   claim (the DP-7 live crossing stays blocked/skipped per PR4 posture).
3. Legacy no-chord contract preserved over the same real server.

Run from repo root: .venv/bin/python tests/results/ALPHA-DEMO/ALPHA-02/AD2-D1-wiring-smoke.py
"""

import json
import sys
import threading
import time
import urllib.error
import urllib.request

import uvicorn

from sutarti.runtime.core import SutartiRuntime
from sutarti.web.api import create_sutarti_api

HOST = "127.0.0.1"
PORT = 8765
BASE = f"http://{HOST}:{PORT}"
ORIGIN = "http://127.0.0.1:5173"  # presence dev-server origin shape

failures: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    status = "PASS" if condition else "FAIL"
    print(f"[{status}] {label}" + (f" — {detail}" if detail and not condition else ""))
    if not condition:
        failures.append(label)


def request(method: str, path: str, payload: dict | None = None, origin: str | None = None, preflight: bool = False):
    req = urllib.request.Request(f"{BASE}{path}", method=method)
    if origin:
        req.add_header("Origin", origin)
    if preflight:
        req.add_header("Access-Control-Request-Method", "POST")
        req.add_header("Access-Control-Request-Headers", "content-type")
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
        with urllib.request.urlopen(req, body, timeout=10) as resp:
            return resp.status, dict(resp.headers), _parse(resp.read())
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), _parse(e.read())


def main() -> int:
    runtime = SutartiRuntime(node_id="sutarti-alpha02-d1-smoke")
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
        # 1. CORS preflight
        status, headers, _ = request(
            "OPTIONS",
            "/api/execute",
            origin=ORIGIN,
            preflight=True,
        )
        preflight_headers = {
            k.lower(): v for k, v in headers.items()
        }
        # Default posture is allow_origins=["*"] (SUTARTI_CORS_ORIGINS unset);
        # browsers accept "*" for credentialess requests — either "*" or an
        # origin echo satisfies the preflight.
        check(
            "CORS preflight returns CORS headers",
            preflight_headers.get("access-control-allow-origin") in ("*", ORIGIN),
            str(preflight_headers),
        )
        check(
            "CORS preflight allows POST",
            "POST" in preflight_headers.get("access-control-allow-methods", "")
            or preflight_headers.get("access-control-allow-methods") == "*",
            str(preflight_headers.get("access-control-allow-methods")),
        )

        # 2. Congregation route, ollama without endpoint: loud failure (AP-1)
        status, headers, body = request(
            "POST",
            "/api/execute",
            payload={
                "query": "What is the governed congregation position on replay?",
                "actor_reference": "analyst@1.0.0",
                "actor_type": "persona",
                "provider": "ollama",
                "model": "gemma4:12b",
            },
            origin=ORIGIN,
        )
        post_headers = {k.lower(): v for k, v in headers.items()}
        result = body.get("result") or {}
        check(
            "POST /api/execute reachable cross-origin (CORS header on POST)",
            post_headers.get("access-control-allow-origin") in ("*", ORIGIN),
            str(post_headers),
        )
        check(
            "congregation route: loud failure without endpoint config",
            result.get("status") == "failed"
            and "CHORAIS_OLLAMA_ENDPOINT" in str(result.get("error", "")),
            json.dumps(result),
        )
        check(
            "AP-1: no output key on failure",
            "output" not in result,
            json.dumps(result),
        )

        # 3. Legacy contract preserved
        status, _, body = request("POST", "/api/execute", payload={"query": "hi"})
        result = body.get("result") or {}
        check(
            "legacy no-chord contract preserved",
            result.get("error") == "No chord file specified",
            json.dumps(result),
        )
    finally:
        server.should_exit = True
        thread.join(timeout=5)

    print()
    if failures:
        print(f"D1 WIRING SMOKE: FAILED ({len(failures)} failure(s))")
        return 1
    print("D1 WIRING SMOKE: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
