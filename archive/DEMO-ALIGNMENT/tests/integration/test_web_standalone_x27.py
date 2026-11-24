"""
Integration tests for standalone web server.
"""

import pytest
import time
import subprocess
import sys
import json
import bcrypt
import requests
from pathlib import Path


def _write_config(tmp_path: Path, port: int) -> Path:
    """Write a standalone-mode config with a pre-seeded admin password file."""
    password_file = tmp_path / "admin.pass"
    password_file.write_bytes(bcrypt.hashpw(b"test_admin_password", bcrypt.gensalt()))
    config_file = tmp_path / "chorais.yaml"
    config_file.write_text(f"""
web:
  enabled: true
  mode: standalone
  port: {port}
  host: 127.0.0.1
  reload: false
  admin_password_file: {password_file}
""")
    return config_file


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


@pytest.mark.slow
class TestStandaloneMode:
    """Tests for standalone web server mode."""
    
    def test_standalone_start_and_health(self, tmp_path):
        """Test starting standalone server and checking health."""
        # Create a minimal config
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
web:
  enabled: true
  mode: standalone
  port: 28080
  host: 127.0.0.1
  reload: false
""")
        
        # Start the server using the standalone CLI
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.standalone_cli", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            # Wait for server to start
            time.sleep(2)
            
            # Check health
            response = requests.get("http://127.0.0.1:28080/api/health", timeout=5)
            
            assert response.status_code == 200
            data = response.json()
            assert "status" in data
        finally:
            # Kill the server
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
    
    def test_standalone_root_endpoint(self, tmp_path):
        """Test standalone server root endpoint."""
        config_file = _write_config(tmp_path, 28081)
        
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.standalone_cli", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            time.sleep(2)
            
            response = requests.get("http://127.0.0.1:28081/", timeout=5)
            
            # The root now serves the SPA shell rather than a JSON stub.
            assert response.status_code == 200
            assert response.headers["content-type"].startswith("text/html")
            assert response.text.strip()
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
    
    def test_standalone_runtime_story_endpoint(self, tmp_path):
        """Test standalone server runtime story endpoint."""
        config_file = _write_config(tmp_path, 28082)
        
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.standalone_cli", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            time.sleep(2)
            
            session_id = _login_admin(28082)
            
            response = requests.get(
                "http://127.0.0.1:28082/api/runtime/story",
                cookies={"session_id": session_id},
                timeout=5,
            )
            
            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "ok"
            assert "story" in data
            assert "human_readable" in data
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
    
    def test_standalone_artifacts_endpoint(self, tmp_path):
        """Test standalone server artifacts endpoint."""
        config_file = _write_config(tmp_path, 28083)
        
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.standalone_cli", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            time.sleep(2)
            
            session_id = _login_admin(28083)
            
            response = requests.get(
                "http://127.0.0.1:28083/api/runtime/artifacts",
                cookies={"session_id": session_id},
                timeout=5,
            )
            
            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "ok"
            assert "artifacts" in data
            
            artifacts = data["artifacts"]
            assert "determinism" in artifacts
            assert "governance" in artifacts
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
    
    def test_standalone_ready_endpoint(self, tmp_path):
        """Test standalone server ready endpoint."""
        config_file = tmp_path / "chorais.yaml"
        config_file.write_text("""
web:
  enabled: true
  mode: standalone
  port: 28084
  host: 127.0.0.1
  reload: false
""")
        
        process = subprocess.Popen(
            [sys.executable, "-m", "chorais.web.standalone_cli", "--config", str(config_file)],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        
        try:
            time.sleep(2)
            
            response = requests.get("http://127.0.0.1:28084/api/ready", timeout=5)
            
            assert response.status_code == 200
            data = response.json()
            assert "ready" in data
        finally:
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
