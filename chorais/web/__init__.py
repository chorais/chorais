"""
Web server package for Chorais.

Provides embedded and standalone web server with FastAPI.
"""

from .config import WebConfig
from .app import create_app
from .embedded import run_embedded
from .standalone import run_standalone
from .unified import run_unified_web

__all__ = [
    "WebConfig",
    "create_app",
    "run_embedded",
    "run_standalone",
    "run_unified_web",
]
