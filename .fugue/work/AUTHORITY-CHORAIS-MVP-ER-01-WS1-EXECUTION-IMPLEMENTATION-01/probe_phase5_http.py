"""WS-1 Phase-5 probe: EP-05 Sutarti POST /api/execute — real HTTP execution.

Real deployment posture: real ``SutartiRuntime`` wired with the real hub
constructor used by ``sutarti start`` (``_create_chorais_runtime_hub``),
real uvicorn server on an ephemeral loopback port, real HTTP login + POST.
Read-only against production code; evidence printed as JSON.
"""
from __future__ import annotations

import json
import sys

# Process-boundary observer installed BEFORE any import (Phase-4 RC2-06
# pattern): counts every subprocess start in this server process.
import subprocess

_OBSERVED_STARTS = []
_original_popen_init = subprocess.Popen.__init__


def _observing_popen_init(self, argv, *args, **kwargs):
    _OBSERVED_STARTS.append([str(a) for a in argv])
    _original_popen_init(self, argv, *args, **kwargs)


subprocess.Popen.__init__ = _observing_popen_init

import threading
import time

import bcrypt

chord_file = sys.argv[1]
password_file = sys.argv[2]
policy = sys.argv[3]

import os

os.environ["CHORAIS_LOCAL_DEVELOPMENT_PLUGINS"] = policy
os.environ["SUTARTI_ADMIN_PASSWORD_FILE"] = password_file
os.environ.setdefault("SUTARTI_SECURITY_POLICY", password_file + ".no-policy")

payload_out: dict = {}

try:
    import httpx
    import uvicorn

    from sutarti.cli.main import _create_chorais_runtime_hub
    from sutarti.runtime.core import SutartiRuntime
    from sutarti.web.api import create_sutarti_api

    hub = _create_chorais_runtime_hub()
    runtime = SutartiRuntime(node_id="sutarti-ws1-phase5", chorais_runtime_hub=hub)
    app = create_sutarti_api(runtime)

    config = uvicorn.Config(app, host="127.0.0.1", port=0, log_level="error")
    server = uvicorn.Server(config)
    thread = threading.Thread(target=server.run, daemon=True)
    thread.start()
    deadline = time.time() + 60
    while not server.started and time.time() < deadline:
        time.sleep(0.1)
    port = server.servers[0].sockets[0].getsockname()[1]

    with httpx.Client(base_url=f"http://127.0.0.1:{port}", timeout=120.0) as client:
        login = client.post(
            "/auth/login", json={"username": "admin", "password": "operator-pass-123"}
        )
        payload_out["login_status"] = login.status_code
        login.raise_for_status()
        csrf = login.json()["csrf_token"]
        response = client.post(
            "/api/execute",
            json={"chord_file": chord_file},
            headers={"X-CSRF-Token": csrf},
        )
        payload_out["http_status"] = response.status_code
        payload_out["body"] = response.json()

    server.should_exit = True
    thread.join(timeout=30)
    payload_out["observed_subprocess_starts"] = _OBSERVED_STARTS
    payload_out["plugin_imported"] = "chorais_probe" in sys.modules
except Exception as exc:  # noqa: BLE001
    payload_out["raised"] = True
    payload_out["exception"] = f"{type(exc).__name__}: {exc}"
    payload_out["observed_subprocess_starts"] = _OBSERVED_STARTS
    payload_out["plugin_imported"] = "chorais_probe" in sys.modules

print(json.dumps(payload_out, indent=1, default=str))
