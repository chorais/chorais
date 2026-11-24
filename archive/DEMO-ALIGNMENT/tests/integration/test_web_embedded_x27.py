"""
Integration tests for embedded web server.

Modernized in Batch L: the tests previously booted ``python -m
chorais.web.embedded``, but that module never had a ``__main__`` entry point
(it only defines ``run_embedded``), so nothing ever bound the port. They now
boot the real production entry ``run_embedded(config_path)`` in a subprocess,
and use the current endpoint contract:

- root serves the SPA shell (HTML, not a JSON stub)
- runtime endpoints require an authenticated session with ``runtime.read``
  (login via ``/auth/login``, session cookie passed explicitly because the
  middleware issues it with the Secure flag, which ``requests`` will not
  resend over plain http)
"""

import bcrypt
import pytest
import time
import subprocess
import sys
import requests
from pathlib import Path


def _write_config(tmp_path: Path, port: int) -> Path:
    """Write an embedded-mode config with a pre-seeded admin password file."""
    password_file = tmp_path / "admin.pass"
    password_file.write_bytes(bcrypt.hashpw(b"test_admin_password", bcrypt.gensalt()))
    config_file = tmp_path / "chorais.yaml"
    config_file.write_text(f"""
web:
  enabled: true
  mode: embedded
  port: {port}
  host: 127.0.0.1
  reload: false
  admin_password_file: {password_file}
""")
    return config_file


def _boot_embedded(config_file: Path) -> subprocess.Popen:
    """Start the embedded server through its real production entry point."""
    return subprocess.Popen(
        [
            sys.executable, "-c",
            "import sys; from pathlib import Path; "
            "from chorais.web.embedded import run_embedded; "
            "run_embedded(Path(sys.argv[1]))",
            str(config_file),
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )


def _login_admin(port: int) -> str:
    """Authenticate and return the session id.

    The session cookie is issued with the Secure flag, so requests will not
    resend it over plain http; callers must pass it explicitly via cookies=.
    """
    response = requests.post(
        f"http://127.0.0.1:{port}/auth/login",
        json={"username": "admin", "password": "test_admin_password"},
        timeout=5,
    )
    assert response.status_code == 200, (
        f"admin login failed: {response.status_code} {response.text}"
    )
    session_id = response.cookies.get("session_id")
    assert session_id, "login did not issue a session_id cookie"
    return session_id


def _terminate(process: subprocess.Popen) -> None:
    """Terminate the server process."""
    process.terminate()
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        process.kill()


@pytest.mark.slow
class TestEmbeddedMode:
    """Tests for embedded web server mode."""

    def test_embedded_start_and_health(self, tmp_path):
        """Test starting embedded server and checking health."""
        config_file = _write_config(tmp_path, 18080)
        process = _boot_embedded(config_file)

        try:
            # Wait for server to start
            time.sleep(2)

            # Check health
            response = requests.get("http://127.0.0.1:18080/api/health", timeout=5)

            assert response.status_code == 200
            data = response.json()
            assert "status" in data
        finally:
            _terminate(process)

    def test_embedded_root_endpoint(self, tmp_path):
        """Test embedded server root endpoint serves the SPA."""
        config_file = _write_config(tmp_path, 18081)
        process = _boot_embedded(config_file)

        try:
            time.sleep(2)

            response = requests.get("http://127.0.0.1:18081/", timeout=5)

            # The root now serves the SPA shell rather than a JSON stub.
            assert response.status_code == 200
            assert response.headers["content-type"].startswith("text/html")
            assert response.text.strip()
        finally:
            _terminate(process)

    def test_embedded_runtime_summary_endpoint(self, tmp_path):
        """Test embedded server runtime summary endpoint (authenticated)."""
        config_file = _write_config(tmp_path, 18082)
        process = _boot_embedded(config_file)

        try:
            time.sleep(2)

            session_id = _login_admin(18082)

            response = requests.get(
                "http://127.0.0.1:18082/api/runtime/summary",
                cookies={"session_id": session_id},
                timeout=5,
            )

            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "ok"
            assert "summary" in data
            assert "human_readable" in data
        finally:
            _terminate(process)

    def test_embedded_ready_endpoint(self, tmp_path):
        """Test embedded server ready endpoint."""
        config_file = _write_config(tmp_path, 18083)
        process = _boot_embedded(config_file)

        try:
            time.sleep(2)

            response = requests.get("http://127.0.0.1:18083/api/ready", timeout=5)

            assert response.status_code == 200
            data = response.json()
            assert "ready" in data
        finally:
            _terminate(process)