"""
FastAPI application factory.

Creates and configures the FastAPI app for web server.

P7 Stage 4B (AD-P7-PHASE4-COMPOSITE-01, 2026-11-24): the duplicate
operator surfaces (runtime, health, auth-session, live, SPA mount) retired
from this app — the sutarti origin is the authoritative served surface
(CAND-0146-D1 D1/D2). This app retains only the DEMO-AL:4-deferred
stress/chaos capability surfaces and their coupled envelope/auth machinery
(retirement deferred per D-F/R-10 and DP-PH4-1). Archived surface modules:
archive/DEMO-ALIGNMENT/chorais/web/.
"""

from __future__ import annotations

from fastapi import FastAPI
from pathlib import Path

from .config import WebConfig
from .auth import (
    AuthMiddleware,
    AuthService,
    PasswordManager,
    load_admin_password,
    load_users,
    set_auth_service,
    set_oauth_config,
)


def create_app(config: WebConfig) -> FastAPI:
    """Create and configure FastAPI application."""
    app = FastAPI(
        title="Chorais Web",
        description="Web interface for Chorais distributed runtime",
        version="1.0.0",
    )

    # Store config in app state
    app.state.config = config

    # Initialize authentication
    # Load admin password
    admin_pass_file = config.admin_password_file
    admin_password_hash, is_new, plaintext_password = load_admin_password(admin_pass_file)

    if is_new and plaintext_password:
        # Print password once on first generation
        print(f"\n{'='*60}")
        print(f"IMPORTANT: Admin password generated and saved")
        print(f"Location: {admin_pass_file}")
        print(f"Password: {plaintext_password}")
        print(f"This is your only chance to see it!")
        print(f"{'='*60}\n")

    # Load users
    user_file = Path.home() / ".chorais" / "web_users.yaml"
    try:
        users = load_users(user_file) if user_file.exists() else []
    except Exception as e:
        app.state.config.logger = f"Failed to load users: {e}"
        users = []

    # Create auth service
    password_manager = PasswordManager(password_file=admin_pass_file)
    auth_service = AuthService(
        admin_password_hash=admin_password_hash,
        users=users,
        password_manager=password_manager,
    )
    set_auth_service(auth_service)

    # Initialize OAuth config (backend preserved per AD-P7-REVIEW-01 D-A)
    set_oauth_config(config.oauth)

    # Register auth middleware (coupled to deferred stress/chaos envelope auth)
    app.add_middleware(AuthMiddleware)

    # Register routes: only the DEMO-AL:4-deferred capability surfaces
    from chorais.stress import router as stress_router
    from chorais.chaos import router as chaos_router

    app.include_router(stress_router, tags=["mesh-stress"])
    app.include_router(chaos_router, tags=["mesh-chaos"])

    # API root endpoint with metadata
    @app.get("/api")
    async def api_root() -> dict:
        """API root endpoint with service metadata."""
        # Return with sorted keys for determinism
        return {
            "endpoints": [
                "/api/docs",
                "/api/mesh/chaos/*",
                "/api/mesh/stress/*",
                "/api/openapi.json",
            ],
            "service": "chorais-web",
            "status": "ok",
            "version": "1.0.0",
        }

    return app
