"""
Golden tests for web runtime endpoints with deterministic output.
"""

import bcrypt
import pytest
import json
from fastapi.testclient import TestClient
from pathlib import Path
from unittest.mock import patch, MagicMock
from chorais.web.config import WebConfig
from chorais.web.app import create_app
from chorais.web.auth import (
    AuthService,
    PasswordManager,
    set_auth_service,
)


@pytest.fixture
def config():
    """Provide test config."""
    return WebConfig(
        enabled=True,
        mode="embedded",
        port=8080,
        admin_password_file=Path("/tmp/admin.pass"),
        user_file=Path("/tmp/users.yaml"),
        plugin_root=Path("/tmp/plugins"),
        logo_path="/static/logo.png",
    )


@pytest.fixture
def client(config):
    """Create test client with configured auth service."""
    app = create_app(config)

    password_manager = PasswordManager(password_file=config.admin_password_file)
    test_password = "test_admin_password"
    hashed_password = bcrypt.hashpw(
        test_password.encode("utf-8"), bcrypt.gensalt()
    ).decode("utf-8")
    auth_service = AuthService(
        admin_password_hash=hashed_password,
        users=[],
        password_manager=password_manager,
    )
    set_auth_service(auth_service)

    # https base_url so the middleware's Secure session cookies are sent on
    # every request (over http://testserver httpx only carries them once).
    return TestClient(app, base_url="https://testserver")


@pytest.fixture
def auth_client(client):
    """Create a test client authenticated as admin.

    Runtime endpoints require an authenticated session (auth middleware
    loads the session from the ``session_id`` cookie and attaches the user
    to ``request.state``); TestClient preserves cookies across requests.
    """
    response = client.post(
        "/auth/login",
        json={"username": "admin", "password": "test_admin_password"},
    )
    assert response.status_code == 200
    return client


class TestRuntimeEndpointsGolden:
    """Golden tests for runtime endpoints."""
    
    def test_summary_golden_structure(self, auth_client):
        """Test summary endpoint returns deterministic structure."""
        response = auth_client.get("/api/runtime/summary")
        
        assert response.status_code == 200
        data = response.json()
        
        # Check structure
        assert "status" in data
        assert data["status"] == "ok"
        
        # Check summary structure
        assert "summary" in data
        summary = data["summary"]
        
        # Check for key fields from ExecutionSummary
        assert isinstance(summary, dict)
        assert "chord_path" in summary
        assert "status" in summary
        assert "duration_ms" in summary
        
        # Check types
        assert isinstance(summary["chord_path"], str)
        assert isinstance(summary["status"], str)
        assert isinstance(summary["duration_ms"], (int, float))
        
        # Check human readable
        assert "human_readable" in data
        assert isinstance(data["human_readable"], str)
    
    def test_story_golden_structure(self, auth_client):
        """Test story endpoint returns deterministic structure."""
        response = auth_client.get("/api/runtime/story")
        
        assert response.status_code == 200
        data = response.json()
        
        # Check structure
        assert "status" in data
        assert data["status"] == "ok"
        
        # Check story structure
        assert "story" in data
        story = data["story"]
        
        # Should be a dict with step information
        assert isinstance(story, dict)
        
        # Check for phases
        expected_phases = ["load", "parse", "validate", "route", "execute"]
        
        # Check human readable
        assert "human_readable" in data
        assert isinstance(data["human_readable"], str)
    
    def test_artifacts_golden_structure(self, auth_client):
        """Test artifacts endpoint returns deterministic structure."""
        response = auth_client.get("/api/runtime/artifacts")
        
        assert response.status_code == 200
        data = response.json()
        
        # Check structure
        assert "status" in data
        assert data["status"] == "ok"
        
        # Check artifacts structure
        assert "artifacts" in data
        artifacts = data["artifacts"]
        
        # All artifact types should be present
        expected_artifacts = {
            "determinism",
            "replay",
            "governance",
            "provenance",
            "routing",
            "registry"
        }
        
        for artifact_type in expected_artifacts:
            assert artifact_type in artifacts, f"Missing artifact: {artifact_type}"
    
    def test_operator_golden_structure(self, auth_client):
        """Test operator endpoint returns deterministic structure."""
        response = auth_client.get("/api/runtime/operator")
        
        assert response.status_code == 200
        data = response.json()
        
        # Check structure
        assert "status" in data
        assert data["status"] == "ok"
        
        # Check operator structure
        assert "operator" in data
        operator = data["operator"]
        
        # Check for required fields
        assert isinstance(operator, dict)
        assert "name" in operator
        assert "version" in operator
        # Can have either "configuration" or "config"
        assert "config" in operator or "configuration" in operator
    
    def test_background_golden_structure(self, auth_client):
        """Test background status endpoint returns deterministic structure."""
        response = auth_client.get("/api/runtime/background")
        
        assert response.status_code == 200
        data = response.json()
        
        # Check structure
        assert "status" in data
        assert data["status"] == "ok"
        
        # Check background structure
        assert "jobs" in data
        assert isinstance(data["jobs"], list)
    
    def test_plugins_golden_structure(self, auth_client):
        """Test plugins endpoint returns deterministic structure."""
        response = auth_client.get("/api/runtime/plugins")
        
        assert response.status_code == 200
        data = response.json()
        
        # Check structure
        assert "status" in data
        assert data["status"] == "ok"
        
        # Check plugins structure
        assert "plugins" in data
        assert isinstance(data["plugins"], list)
        
        # Check metadata
        assert "count" in data
        assert isinstance(data["count"], int)
    
    def test_health_golden_structure(self, client):
        """Test health endpoint returns deterministic structure."""
        response = client.get("/api/health")
        
        assert response.status_code == 200
        data = response.json()
        
        # Check structure
        assert "status" in data
        assert data["status"] in ("ok", "degraded")
        
        # Check checks
        if "checks" in data:
            checks = data["checks"]
            assert isinstance(checks, dict)
    
    def test_ready_golden_structure(self, client):
        """Test ready endpoint returns deterministic structure."""
        response = client.get("/api/ready")
        
        assert response.status_code == 200
        data = response.json()
        
        # Check structure
        assert "ready" in data
        assert isinstance(data["ready"], bool)
    
    def test_summary_with_params_golden(self, auth_client):
        """Test summary endpoint with parameters returns deterministic structure."""
        response = auth_client.get(
            "/api/runtime/summary?"
            "chord_path=example.chord&"
            "execution_target=production&"
            "status=success&"
            "duration_ms=250"
        )
        
        assert response.status_code == 200
        data = response.json()
        
        assert "summary" in data
        summary = data["summary"]
        
        # Parameters should be reflected
        assert summary["chord_path"] == "example.chord"
        assert summary["status"] == "success"
        assert summary["duration_ms"] == 250.0
    
    def test_story_with_phases_golden(self, auth_client):
        """Test story endpoint with phases parameter."""
        response = auth_client.get("/api/runtime/story?phases=5")
        
        assert response.status_code == 200
        data = response.json()
        
        assert "story" in data
        story = data["story"]
        assert isinstance(story, dict)
    
    def test_response_json_serializable(self, auth_client):
        """Test all responses are JSON serializable."""
        endpoints = [
            "/api/runtime/summary",
            "/api/runtime/story",
            "/api/runtime/artifacts",
            "/api/runtime/operator",
            "/api/runtime/background",
            "/api/runtime/plugins",
            "/api/health",
            "/api/ready",
        ]
        
        for endpoint in endpoints:
            response = auth_client.get(endpoint)
            assert response.status_code == 200
            
            # Should be able to parse and re-serialize
            data = response.json()
            json_str = json.dumps(data)
            assert len(json_str) > 0
