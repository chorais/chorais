"""
Health and readiness endpoints.

Used by reverse proxies and orchestrators.

Endpoints:
  /health → Container/runtime health (at root level for container orchestrators)
  /api/health → API service health (at API root level)
  /api/ready → Service readiness check
"""

from __future__ import annotations

from fastapi import APIRouter, Request
from pathlib import Path
from typing import Any

router = APIRouter()


@router.get("/health")
async def health(request: Request) -> dict[str, Any]:
    """
    API health check endpoint.
    
    Returns basic system health status for the API service.
    Used by orchestrators and health monitors.
    
    Response fields (deterministically ordered):
      - admin_pass_dir_exists: Admin password directory exists
      - config_valid: Configuration is valid
      - errors: List of configuration errors (empty list if none)
      - mode: Server mode (embedded/standalone)
      - plugins_dir_exists: Plugins directory exists
      - port: Server port
      - static_dir_exists: Static files directory exists
      - status: Overall health status (ok/degraded)
    """
    config = request.app.state.config
    
    # Check config validity
    is_valid, errors = config.validate()
    
    # Check directories exist
    admin_pass_ok = config.admin_password_file.parent.exists()
    plugins_ok = config.plugin_root.exists()
    static_ok = (Path(__file__).parent.parent / "static").exists()
    
    status = "ok" if (is_valid and admin_pass_ok and plugins_ok and static_ok) else "degraded"
    
    # Return deterministically ordered response
    return {
        "admin_pass_dir_exists": admin_pass_ok,
        "config_valid": is_valid,
        "errors": errors if errors else [],
        "mode": config.mode,
        "plugins_dir_exists": plugins_ok,
        "port": config.port,
        "static_dir_exists": static_ok,
        "status": status,
    }


@router.get("/ready")
async def ready(request: Request) -> dict[str, Any]:
    """
    Readiness check endpoint.
    
    Used by orchestrators to determine if service is ready to accept traffic.
    
    Response fields (deterministically ordered):
      - enabled: Service is enabled
      - ready: Service is ready to accept traffic
      - valid: Configuration is valid
    """
    config = request.app.state.config
    is_valid, errors = config.validate()
    
    # Service is ready if config is valid and mode is set
    is_ready = is_valid and config.enabled
    
    # Return deterministically ordered response
    return {
        "enabled": config.enabled,
        "ready": is_ready,
        "valid": is_valid,
    }
