"""
Plugin system for user_runtime.
"""

from .base import (
    UserRuntimePlugin,
    DashboardPlugin,
)
from .registry import (
    PluginRegistry,
    get_global_registry,
)

__all__ = [
    "UserRuntimePlugin",
    "DashboardPlugin",
    "PluginRegistry",
    "get_global_registry",
]
