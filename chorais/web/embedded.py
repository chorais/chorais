"""
Embedded web server mode.

Runs FastAPI server embedded within Chorais process.
"""

from __future__ import annotations

import sys
import uvicorn
from pathlib import Path
from typing import Optional

from .config import WebConfig
from .app import create_app


def run_embedded(
    config_path: Optional[Path] = None,
    host: Optional[str] = None,
    port: Optional[int] = None,
    reload: bool = False,
) -> None:
    """
    Run web server in embedded mode.
    
    Args:
        config_path: Path to chorais.yaml
        host: Host to bind to (overrides config)
        port: Port to listen on (overrides config)
        reload: Enable auto-reload (development)
    """
    # Load configuration
    config = WebConfig.load_from_file(config_path)
    
    # Override with CLI args if provided
    if host:
        config = WebConfig(
            enabled=config.enabled,
            mode=config.mode,
            port=config.port,
            admin_password_file=config.admin_password_file,
            user_file=config.user_file,
            plugin_root=config.plugin_root,
            logo_path=config.logo_path,
            host=host,
            reload=reload,
        )
    
    if port:
        config = WebConfig(
            enabled=config.enabled,
            mode=config.mode,
            port=port,
            admin_password_file=config.admin_password_file,
            user_file=config.user_file,
            plugin_root=config.plugin_root,
            logo_path=config.logo_path,
            host=config.host,
            reload=reload,
        )
    
    # Validate configuration
    is_valid, errors = config.validate()
    if not is_valid:
        print("Configuration errors:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        sys.exit(1)
    
    # Create directories
    config.ensure_directories()
    
    # Create FastAPI app
    app = create_app(config)
    
    # Print startup info
    print(f"Starting Chorais Web (Embedded Mode)")
    print(f"  Host: {config.host}")
    print(f"  Port: {config.port}")
    print(f"  Reload: {reload}")
    print(f"  Plugin root: {config.plugin_root}")
    print(f"  Logo: {config.logo_path}")
    print()
    print(f"API available at: http://{config.host}:{config.port}/api/")
    print(f"Docs available at: http://{config.host}:{config.port}/docs")
    print()
    
    # Start uvicorn server
    uvicorn.run(
        app,
        host=config.host,
        port=config.port,
        reload=reload,
        log_level="info",
    )
