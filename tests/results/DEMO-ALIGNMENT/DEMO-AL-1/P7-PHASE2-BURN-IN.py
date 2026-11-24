"""P7 Phase 2 burn-in — /api/registry/local explicit unimplemented signal.

Authority: AD-P7-REVIEW-01 (2026-11-24), ruling D-D; execution authorised
under the approved sequencing model (phase 2: truthfulness corrections).
Evidence contract per determination Condition 5 (burn-in evidence for every
phase) and Condition 4 (complete provenance trail).

Checks:
  P7D2-1  authenticated READ subject -> HTTP 501, structured not_implemented
          signal (implemented=False, authority reference present)
  P7D2-2  unauthenticated subject   -> HTTP 401 (authentication still
          precedes the signal; WS-1 posture unchanged)
  P7D2-3  the endpoint remains declared in ROUTE_PERMISSIONS visibility
          (GET /api/security/policy lists registry/local under READ)

Dedicated harness port 8797 (operator live origin :8377 never touched).
"""
from __future__ import annotations

import bcrypt
import json
import os
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from http.cookiejar import CookieJar
from pathlib import Path

# Harness estate: env overrides set BEFORE any sutarti import / create call.
_TMP = tempfile.mkdtemp(prefix="p7-phase2-")
PASSWORD = "p7-phase2-operator-pass"
os.environ["SUTARTI_ADMIN_PASSWORD_FILE"] = str(Path(_TMP) / "admin.pass")
os.environ["SUTARTI_SECURITY_POLICY"] = str(Path(_TMP) / "security.yaml")
os.environ["SUTARTI_ROLES_FILE"] = str(Path(_TMP) / "roles.yaml")  # absent -> default
(Path(_TMP) / "admin.pass").write_bytes(
    bcrypt.hashpw(PASSWORD.encode("utf-8"), bcrypt.gensalt())
)

PORT = 8797
BASE = f"http://127.0.0.1:{PORT}"
OUT = Path("tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE2-BURN-IN.json")
CHECKS: list[dict] = []


def record(check_id, expected, observed, passed):
    CHECKS.append(
        {
            "check": check_id,
            "expected": expected,
            "observed": observed,
            "passed": passed,
        }
    )
    print(f"[{'PASS' if passed else 'FAIL'}] {check_id}: {observed}")


def _open(opener, req):
    try:
        with opener.open(req, timeout=10) as resp:
            return resp.status, dict(resp.headers), resp.read().decode()
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode()


# One opener per identity: cookies must persist across calls.
AUTH_OPENER = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(CookieJar()))
ANON_OPENER = urllib.request.build_opener()


def request(path, *, headers=None, data=None, method="GET", auth=True):
    req = urllib.request.Request(BASE + path, headers=headers or {}, data=data, method=method)
    return _open(AUTH_OPENER if auth else ANON_OPENER, req)


def main() -> int:
    from sutarti.runtime.core import SutartiRuntime
    from sutarti.web.api import create_sutarti_api
    import uvicorn

    artifacts = Path(_TMP)
    runtime = SutartiRuntime(node_id="p7-phase2-burnin")
    app = create_sutarti_api(runtime, artifacts_dir=artifacts)
    config = uvicorn.Config(app, host="127.0.0.1", port=PORT, log_level="warning")
    server = uvicorn.Server(config)
    threading.Thread(target=server.run, daemon=True).start()

    deadline = time.time() + 15
    while time.time() < deadline:
        try:
            if request("/api/health")[0] == 200:
                break
        except Exception:
            time.sleep(0.2)
    else:
        print("FAIL: origin never became healthy")
        return 1

    # login (admin)
    status, _, body = request(
        "/auth/login",
        data=json.dumps({"username": "admin", "password": PASSWORD}).encode(),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    assert status == 200, f"login failed: {status} {body}"
    csrf = json.loads(body)["csrf_token"]

    # P7D2-1 — authenticated READ subject sees the explicit signal
    status, _, body = request(
        "/api/registry/local",
        headers={"X-CSRF-Token": csrf, "Origin": BASE},
    )
    payload = json.loads(body)
    detail = payload.get("detail", payload)
    record(
        "P7D2-1",
        "HTTP 501 with structured not_implemented signal",
        f"HTTP {status}; error={detail.get('error')}; implemented={detail.get('implemented')}; authority={detail.get('authority')}",
        status == 501
        and detail.get("error") == "not_implemented"
        and detail.get("implemented") is False
        and "D-D" in str(detail.get("authority", "")),
    )

    # P7D2-2 — unauthenticated subject still gets 401 (WS-1 posture intact)
    status2, _, _ = request("/api/registry/local", auth=False)
    record(
        "P7D2-2",
        "HTTP 401 for unauthenticated subject",
        f"HTTP {status2}",
        status2 == 401,
    )

    # P7D2-3 — route remains visible in the security policy (READ mapping)
    status3, _, body3 = request(
        "/api/security/policy",
        headers={"X-CSRF-Token": csrf, "Origin": BASE},
    )
    policy_text = body3
    record(
        "P7D2-3",
        "/api/registry/local present in security policy visibility",
        f"HTTP {status3}; registry/local in policy={('registry/local' in policy_text)}",
        status3 == 200 and "registry/local" in policy_text,
    )

    server.should_exit = True

    passed = sum(1 for c in CHECKS if c["passed"])
    OUT.write_text(
        json.dumps(
            {
                "authority": "AD-P7-REVIEW-01 ruling D-D (2026-11-24)",
                "phase": "P7 Phase 2 — truthfulness correction",
                "port": PORT,
                "result": f"{passed}/{len(CHECKS)}",
                "checks": CHECKS,
            },
            indent=2,
        )
        + "\n"
    )
    print(f"BURN-IN RESULT: {passed}/{len(CHECKS)}")
    return 0 if passed == len(CHECKS) else 1


if __name__ == "__main__":
    sys.exit(main())
