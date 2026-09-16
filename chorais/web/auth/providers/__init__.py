"""
OAuth providers (Microsoft 365, Google).
"""

from .microsoft import MicrosoftProvider
from .google import GoogleProvider

__all__ = [
    "MicrosoftProvider",
    "GoogleProvider",
]
