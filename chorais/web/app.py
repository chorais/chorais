"""
FastAPI application factory.

Creates and configures the FastAPI app for web server.
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pathlib import Path
import json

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
    
    # Initialize OAuth config
    set_oauth_config(config.oauth)
    
    # Register auth middleware
    app.add_middleware(AuthMiddleware)
    
    # Register routes
    from .routes import runtime, health
    from .auth import endpoints as auth_endpoints
    from .live.routes import router as live_router
    from chorais.stress import router as stress_router
    from chorais.chaos import router as chaos_router
    
    app.include_router(runtime.router, prefix="/api/runtime", tags=["runtime"])
    app.include_router(health.router, prefix="/api", tags=["health"])
    app.include_router(auth_endpoints.router, prefix="/auth", tags=["auth"])
    app.include_router(stress_router, tags=["mesh-stress"])
    app.include_router(chaos_router, tags=["mesh-chaos"])
    # AD2-WP3.1 (ALPHA-DEMO:2): mount the live-data machinery (W6 wiring
    # gap — WS /ws/live + polling /api/live/{channel} existed but were
    # mounted nowhere). The web-app feed is truthful-but-idle: no
    # publishers exist in this process, so channels serve no fabricated
    # content (AP-1). Operator surfaces are served from the sutarti origin.
    app.include_router(live_router, tags=["live"])
    
    # API root endpoint with metadata
    @app.get("/api")
    async def api_root() -> dict:
        """API root endpoint with service metadata."""
        # Return with sorted keys for determinism
        return {
            "endpoints": [
                "/api/health",
                "/api/ready",
                "/api/docs",
                "/api/openapi.json",
                "/auth/login",
                "/auth/logout",
                "/auth/me",
            ],
            "service": "chorais-web",
            "status": "ok",
            "version": "1.0.0",
        }
    
    # Static files - serve from chorais/web/static/ at root level
    # The SPA assets are referenced as /_app/*, not /static/_app/*
    static_dir = Path(__file__).parent / "static"
    if static_dir.exists():
        # Mount at root so /_app/*, /index.html, etc work
        app.mount("/", StaticFiles(directory=str(static_dir), html=True), name="static")
    
    return app
