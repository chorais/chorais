"""
Standalone Presence Admin UI runner for HITL-2.

This module implements the 'chorais presence' command which starts a
dedicated frontend webserver for Presence Admin UI with live observability
dashboards, connected to a configurable Sutarti runtime endpoint.

Features:
- Standalone frontend (SvelteKit dev or preview mode)
- Configurable backend endpoint
- Support for chorais-web, sutarti standalone, sutarti mesh
- Live presence, observability, registry, and cluster data
"""

from __future__ import annotations

import json
import sys
import subprocess
import time
from pathlib import Path
from typing import Literal


class PresenceRunner:
    """
    Runs Presence Admin UI as a standalone frontend webserver.
    
    Supports both development mode (SvelteKit dev server) and preview mode
    (serving pre-built static files).
    """
    
    def __init__(
        self,
        endpoint: str = "http://localhost:8080",
        host: str = "127.0.0.1",
        port: int = 5173,
        mode: Literal["dev", "preview"] = "preview",
    ):
        """
        Initialize Presence Runner.
        
        Args:
            endpoint: Backend Sutarti runtime endpoint (default: http://localhost:8080)
            host: Host to bind Presence UI to (default: 127.0.0.1)
            port: Port for Presence UI server (default: 5173)
            mode: UI server mode - 'dev' (SvelteKit dev) or 'preview' (static)
        """
        self.endpoint = endpoint
        self.host = host
        self.port = port
        self.mode = mode
        self.presence_dir = Path(__file__).parent.parent.parent / "presence"
        
        if not self.presence_dir.exists():
            raise RuntimeError(f"Presence directory not found: {self.presence_dir}")
    
    def _validate_endpoint(self) -> bool:
        """Validate that backend endpoint is reachable."""
        import urllib.request
        try:
            with urllib.request.urlopen(f"{self.endpoint}/api/health", timeout=2) as resp:
                data = json.loads(resp.read())
                print(f"✓ Backend endpoint reachable: {self.endpoint}", file=sys.stderr)
                print(f"  Health status: {data.get('health_status', 'unknown')}", file=sys.stderr)
                return True
        except Exception as e:
            print(f"⚠ Backend endpoint not reachable: {self.endpoint}", file=sys.stderr)
            print(f"  Error: {e}", file=sys.stderr)
            print(f"  Will retry on first connection...", file=sys.stderr)
            return False
    
    def _run_dev_mode(self) -> None:
        """Run Presence UI in development mode using SvelteKit dev server."""
        print(f"\n🚀 Starting Presence Admin UI (dev mode)", file=sys.stderr)
        print(f"  UI server:      http://{self.host}:{self.port}", file=sys.stderr)
        print(f"  Backend:        {self.endpoint}", file=sys.stderr)
        print(f"  Mode:           development (SvelteKit dev server)", file=sys.stderr)
        print(f"  Directory:      {self.presence_dir}", file=sys.stderr)
        print(f"", file=sys.stderr)
        
        # Validate endpoint (non-blocking - will retry on first connection)
        self._validate_endpoint()
        
        # Set environment variables for SvelteKit dev server
        env = {
            "VITE_API_ENDPOINT": self.endpoint,
            "HOST": self.host,
            "PORT": str(self.port),
        }
        
        # Run npm run dev
        try:
            cmd = ["npm", "run", "dev", "--", "--host", self.host, "--port", str(self.port)]
            print(f"Running: {' '.join(cmd)}", file=sys.stderr)
            
            result = subprocess.run(
                cmd,
                cwd=self.presence_dir,
                env={**subprocess.os.environ, **env},
            )
            sys.exit(result.returncode)
        except FileNotFoundError:
            print("❌ npm not found. Please install Node.js and npm.", file=sys.stderr)
            sys.exit(1)
    
    def _run_preview_mode(self) -> None:
        """Run Presence UI in preview mode serving pre-built static files."""
        print(f"\n🚀 Starting Presence Admin UI (preview mode)", file=sys.stderr)
        print(f"  UI server:      http://{self.host}:{self.port}", file=sys.stderr)
        print(f"  Backend:        {self.endpoint}", file=sys.stderr)
        print(f"  Mode:           preview (static files)", file=sys.stderr)
        print(f"  Directory:      {self.presence_dir}", file=sys.stderr)
        print(f"", file=sys.stderr)
        
        # Check if dist directory exists
        dist_dir = self.presence_dir / "build"
        if not dist_dir.exists():
            print(f"\n⚠ Build directory not found: {dist_dir}", file=sys.stderr)
            print(f"  Building Presence UI...", file=sys.stderr)
            result = subprocess.run(
                ["npm", "run", "build"],
                cwd=self.presence_dir,
            )
            if result.returncode != 0:
                print("❌ Build failed. Please run 'npm install' and 'npm run build' in presence/", file=sys.stderr)
                sys.exit(1)
        
        # Validate endpoint (non-blocking)
        self._validate_endpoint()
        
        # Run npm run preview
        try:
            cmd = ["npm", "run", "preview", "--", "--host", self.host, "--port", str(self.port)]
            print(f"Running: {' '.join(cmd)}", file=sys.stderr)
            
            result = subprocess.run(
                cmd,
                cwd=self.presence_dir,
                env={
                    **subprocess.os.environ,
                    "VITE_API_ENDPOINT": self.endpoint,
                },
            )
            sys.exit(result.returncode)
        except FileNotFoundError:
            print("❌ npm not found. Please install Node.js and npm.", file=sys.stderr)
            sys.exit(1)
    
    def run(self) -> None:
        """Start Presence Admin UI with configured mode."""
        if self.mode == "dev":
            self._run_dev_mode()
        elif self.mode == "preview":
            self._run_preview_mode()
        else:
            raise ValueError(f"Invalid mode: {self.mode}")
