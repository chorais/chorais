"""
Sutarti CLI HTTP client - communicates with running Sutarti server.

Provides helper functions to make HTTP calls to local Sutarti runtime instance.
"""

from __future__ import annotations

import httpx
import sys
from typing import Any, Optional
from pathlib import Path
import json


def _error_payload(e: Exception) -> dict[str, Any]:
    """Build a structured error payload from an exception.

    HTTP status errors preserve the status code and server detail so CLI
    callers can surface authority denials (401/403) truthfully.
    """
    if isinstance(e, httpx.HTTPStatusError):
        response = e.response
        try:
            detail = response.json().get("detail")
        except Exception:
            detail = None
        if detail is None:
            detail = (response.text or "")[:200]
        return {
            "error": f"HTTP {response.status_code}",
            "status_code": response.status_code,
            "detail": detail,
        }
    return _error_payload(e)


class SutartiClient:
    """HTTP client for Sutarti runtime."""
    
    def __init__(
        self,
        endpoint: str = "http://127.0.0.1:8080",
        insecure: bool = False,
        token: str | None = None,
        transport: httpx.BaseTransport | None = None,
    ):
        """
        Initialize client.
        
        Args:
            endpoint: Base URL of Sutarti server
            insecure: Skip SSL certificate verification (for self-signed certs)
            token: Governed API token (AL3-WP-3 Stream A) presented as a
                Bearer credential on every request
            transport: Optional httpx transport override (test seam)
        """
        self.endpoint = endpoint
        self.insecure = insecure
        self.token = token
        
        # Configure SSL verification
        verify_ssl = not insecure
        
        self.client = httpx.Client(
            base_url=endpoint,
            timeout=10.0,
            verify=verify_ssl,
            transport=transport,
        )
        if token:
            self.client.headers["Authorization"] = f"Bearer {token}"
    
    def is_server_running(self) -> bool:
        """Check if server is running."""
        try:
            response = self.client.get("/api/health")
            return response.status_code == 200
        except Exception:
            return False
    
    def get_health(self) -> dict[str, Any]:
        """Get runtime health status."""
        try:
            response = self.client.get("/api/health")
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def execute(self, file: str, persona: str | None = None, scenario: str | None = None, query: str | None = None) -> dict[str, Any]:
        """Execute a Chord file."""
        try:
            response = self.client.post(
                "/api/execute",
                json={
                    "chord_file": file,
                    "persona": persona,
                    "scenario": scenario,
                    "query": query,
                },
            )
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def get_status(self) -> dict[str, Any]:
        """Get runtime status."""
        try:
            response = self.client.get("/api/diagnostics")
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def registry_snapshot(self, output_file: str | None = None) -> dict[str, Any]:
        """Get registry snapshot."""
        try:
            response = self.client.get("/api/registry/distributed")
            response.raise_for_status()
            data = response.json()
            
            if output_file:
                with open(output_file, "w") as f:
                    json.dump(data, f, indent=2, sort_keys=True)
                return {"status": "saved", "file": output_file}
            
            return data
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def registry_merge(self, snapshot_file: str) -> dict[str, Any]:
        """Merge registry snapshot."""
        try:
            with open(snapshot_file) as f:
                snapshot = json.load(f)
            
            response = self.client.post(
                "/api/registry/merge",
                json={"snapshot": snapshot},
            )
            response.raise_for_status()
            return response.json()
        except FileNotFoundError:
            return {"error": f"Snapshot file not found: {snapshot_file}"}
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def registry_export(self, object_type: str | None = None) -> dict[str, Any]:
        """Export registry."""
        try:
            response = self.client.post(
                "/api/registry/export",
                json={"object_type": object_type},
            )
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def cluster_list(self) -> dict[str, Any]:
        """List cluster members."""
        try:
            response = self.client.get("/api/cluster/list")
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def cluster_join(self, peer_node_id: str, peer_endpoint: str) -> dict[str, Any]:
        """Join mesh cluster."""
        try:
            response = self.client.post(
                "/api/cluster/join",
                json={
                    "peer_node_id": peer_node_id,
                    "peer_endpoint": peer_endpoint,
                },
            )
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def cluster_leave(self) -> dict[str, Any]:
        """Leave mesh cluster."""
        try:
            response = self.client.post("/api/cluster/leave")
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def health_check(self) -> dict[str, Any]:
        """Get full health report."""
        try:
            response = self.client.get("/api/health")
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def observe(self, tail: int = 50, filter_type: str | None = None) -> dict[str, Any]:
        """Get observability events."""
        try:
            params = {"tail": tail}
            if filter_type:
                params["filter_type"] = filter_type
            
            response = self.client.get("/api/observe", params=params)
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def proxy_request(self, peer_node_id: str, method: str, path: str, data: dict[str, Any] | None = None) -> dict[str, Any]:
        """Proxy request to another node."""
        try:
            response = self.client.post(
                "/api/cluster/proxy",
                json={
                    "peer_node_id": peer_node_id,
                    "method": method,
                    "path": path,
                    "data": data,
                },
            )
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def issue_token(self, username: str, password: str) -> dict[str, Any]:
        """Exchange operator credentials for a governed API token."""
        try:
            response = self.client.post(
                "/auth/token",
                json={"username": username, "password": password},
            )
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def revoke_token(self) -> dict[str, Any]:
        """Revoke the presented API token (server-side)."""
        try:
            response = self.client.post("/auth/token/revoke")
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except Exception as e:
            return _error_payload(e)
    
    def shutdown(self) -> dict[str, Any]:
        """Request governed runtime shutdown (AL5-WP2, R-01).

        Posts to the authoritative /api/shutdown surface directly instead of
        routing through the cluster proxy (which 404s for "local" in
        standalone mode).

        Error handling is deliberately local: non-HTTP transport failures are
        reported as a flat error payload rather than funnelled through
        ``_error_payload`` (R-15 recursion defect is out of WP-2 scope and
        must not be triggered by the stop journey).
        """
        try:
            response = self.client.post("/api/shutdown")
            response.raise_for_status()
            return response.json()
        except httpx.ConnectError:
            return {"error": "Could not connect to Sutarti server"}
        except httpx.HTTPStatusError as e:
            response = e.response
            try:
                detail = response.json().get("detail")
            except Exception:
                detail = None
            if detail is None:
                detail = (response.text or "")[:200]
            return {
                "error": f"HTTP {response.status_code}",
                "status_code": response.status_code,
                "detail": detail,
            }
        except Exception as e:
            return {"error": str(e)}
    
    def close(self):
        """Close client connection."""
        self.client.close()
