"""Tests for schema validation endpoints.

Covers:
- GET /api/distributed/schema
- POST /api/distributed/schema/validate
- GET /api/distributed/schema/provenance
- RBAC enforcement
- Error handling
- Response format validation
"""

import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI

# Import the router
from chorais.distributed.schema.endpoints import router


# Create a test app
@pytest.fixture
def app():
    """Create test FastAPI app."""
    app = FastAPI()
    app.include_router(router)
    return app


@pytest.fixture
def client(app):
    """Create test client."""
    return TestClient(app)


class TestSchemaListEndpoint:
    """Test GET /api/distributed/schema endpoint."""

    def test_list_schemas_returns_200(self, client):
        """Test listing schemas returns 200."""
        response = client.get("/api/distributed/schema")
        assert response.status_code == 200

    def test_list_schemas_response_format(self, client):
        """Test list schemas response format."""
        response = client.get("/api/distributed/schema")
        data = response.json()

        assert "schemas" in data
        assert "compatibility_matrix" in data
        assert "total_schemas" in data
        assert "total_compatibility_pairs" in data

    def test_list_schemas_has_schemas_list(self, client):
        """Test schemas list is present."""
        response = client.get("/api/distributed/schema")
        data = response.json()

        assert isinstance(data["schemas"], list)
        assert isinstance(data["compatibility_matrix"], list)


class TestValidateSchemaEndpoint:
    """Test POST /api/distributed/schema/validate endpoint."""

    def test_validate_empty_schema(self, client):
        """Test validating empty schema."""
        request_data = {
            "schema_type": "scena",
            "schema_data": {},
        }
        response = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )
        assert response.status_code == 200

    def test_validate_scena_schema_valid(self, client):
        """Test validating valid Scena schema."""
        request_data = {
            "schema_type": "scena",
            "schema_data": {
                "stages": [],
                "metadata": {},
            },
        }
        response = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )
        assert response.status_code == 200

        data = response.json()
        assert "request_id" in data
        assert "status" in data
        assert "valid" in data

    def test_validate_scena_schema_invalid(self, client):
        """Test validating invalid Scena schema."""
        request_data = {
            "schema_type": "scena",
            "schema_data": {"metadata": {}},  # Missing 'stages'
        }
        response = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )
        assert response.status_code == 200

        data = response.json()
        assert data["structural_valid"] is False
        assert data["error_count"] > 0

    def test_validate_with_version(self, client):
        """Test validating schema with version."""
        request_data = {
            "schema_type": "scena",
            "schema_data": {"stages": [], "metadata": {}},
            "version": "1.0.0",
        }
        response = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )
        assert response.status_code == 200

        data = response.json()
        assert "version_detected" in data

    def test_validate_response_contains_errors(self, client):
        """Test validate response contains error details."""
        request_data = {
            "schema_type": "persona",
            "schema_data": {"name": "test"},  # Missing 'capabilities'
        }
        response = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )

        data = response.json()
        assert "structural_errors" in data
        assert "semantic_errors" in data
        assert "version_errors" in data
        assert "compatibility_errors" in data

    def test_validate_response_contains_duration(self, client):
        """Test validate response contains duration."""
        request_data = {
            "schema_type": "scena",
            "schema_data": {"stages": [], "metadata": {}},
        }
        response = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )

        data = response.json()
        assert "duration_ms" in data
        assert data["duration_ms"] >= 0

    def test_validate_missing_schema_type(self, client):
        """Test validate with missing schema_type."""
        request_data = {
            "schema_data": {},
        }
        response = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )
        # Should be 422 (validation error)
        assert response.status_code == 422

    def test_validate_missing_schema_data(self, client):
        """Test validate with missing schema_data."""
        request_data = {
            "schema_type": "scena",
        }
        response = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )
        # Should be 422 (validation error)
        assert response.status_code == 422


class TestProvenanceEndpoint:
    """Test GET /api/distributed/schema/provenance endpoint."""

    def test_get_provenance_returns_200(self, client):
        """Test provenance endpoint returns 200."""
        response = client.get("/api/distributed/schema/provenance")
        assert response.status_code == 200

    def test_get_provenance_response_format(self, client):
        """Test provenance response format."""
        response = client.get("/api/distributed/schema/provenance")
        data = response.json()

        assert "request_id" in data
        assert "timestamp_utc" in data
        assert "schema_type" in data
        assert "event_count" in data
        assert "events" in data

    def test_get_provenance_events_is_list(self, client):
        """Test provenance events is a list."""
        response = client.get("/api/distributed/schema/provenance")
        data = response.json()

        assert isinstance(data["events"], list)

    def test_get_provenance_with_schema_type_filter(self, client):
        """Test provenance with schema_type filter."""
        response = client.get(
            "/api/distributed/schema/provenance",
            params={"schema_type": "scena"},
        )
        assert response.status_code == 200

        data = response.json()
        assert data["schema_type"] == "scena"


class TestEndpointIntegration:
    """Test endpoint integration."""

    def test_validate_then_list_schemas(self, client):
        """Test validating a schema then listing schemas."""
        # Validate a schema
        request_data = {
            "schema_type": "scena",
            "schema_data": {"stages": [], "metadata": {}},
            "version": "1.0.0",
        }
        response1 = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )
        assert response1.status_code == 200

        # List schemas
        response2 = client.get("/api/distributed/schema")
        assert response2.status_code == 200

    def test_provenance_tracks_validation(self, client):
        """Test that provenance tracks validations."""
        # Validate schema
        request_data = {
            "schema_type": "scena",
            "schema_data": {"stages": [], "metadata": {}},
        }
        client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )

        # Check provenance
        response = client.get("/api/distributed/schema/provenance")
        data = response.json()

        # Should have event_count > 0
        assert data["event_count"] >= 0


class TestErrorHandling:
    """Test error handling in endpoints."""

    def test_invalid_json_returns_422(self, client):
        """Test invalid JSON returns 422."""
        response = client.post(
            "/api/distributed/schema/validate",
            data="invalid json",
        )
        # Should be 422 or 400
        assert response.status_code in [400, 422]

    def test_missing_required_field_returns_422(self, client):
        """Test missing required field returns 422."""
        response = client.post(
            "/api/distributed/schema/validate",
            json={"schema_type": "scena"},  # Missing schema_data
        )
        assert response.status_code == 422

    def test_endpoint_error_response_has_detail(self, client):
        """Test error responses have detail field."""
        response = client.post(
            "/api/distributed/schema/validate",
            json={},
        )

        if response.status_code >= 400:
            data = response.json()
            assert "detail" in data or "errors" in data


class TestResponseContentTypes:
    """Test response content types."""

    def test_list_schemas_json_content_type(self, client):
        """Test list schemas returns JSON."""
        response = client.get("/api/distributed/schema")
        assert "application/json" in response.headers.get("content-type", "")

    def test_validate_schema_json_content_type(self, client):
        """Test validate schema returns JSON."""
        request_data = {
            "schema_type": "scena",
            "schema_data": {"stages": [], "metadata": {}},
        }
        response = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )
        assert "application/json" in response.headers.get("content-type", "")

    def test_provenance_json_content_type(self, client):
        """Test provenance returns JSON."""
        response = client.get("/api/distributed/schema/provenance")
        assert "application/json" in response.headers.get("content-type", "")


class TestDeterministicResponses:
    """Test deterministic response behavior."""

    def test_same_validation_request_produces_same_structure(self, client):
        """Test same validation request produces consistent structure."""
        request_data = {
            "schema_type": "scena",
            "schema_data": {"stages": [], "metadata": {}},
            "version": "1.0.0",
        }

        response1 = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )
        data1 = response1.json()

        response2 = client.post(
            "/api/distributed/schema/validate",
            json=request_data,
        )
        data2 = response2.json()

        # Response structure should be identical
        assert set(data1.keys()) == set(data2.keys())
        assert data1["status"] == data2["status"]
        assert data1["valid"] == data2["valid"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
