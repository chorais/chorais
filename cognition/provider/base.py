from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Mapping


class ProviderError(RuntimeError):
    """Deterministic provider-layer failure."""

    def __init__(self, provider: str, code: str, message: str) -> None:
        self.provider = provider
        self.code = code
        self.message = message
        super().__init__(f"[{provider}:{code}] {message}")


class LLMClient(ABC):
    """Unified provider interface for cognition prompt execution."""

    supports_json: bool = False

    @abstractmethod
    def generate(self, prompt: Mapping[str, Any]) -> str:
        """Generate a text completion for a structured prompt."""

    def generate_json(self, prompt: Mapping[str, Any]) -> Mapping[str, Any]:
        """Generate a JSON-shaped response for a structured prompt."""
        if not self.supports_json:
            raise ProviderError(self.__class__.__name__.lower(), "json_unsupported", "JSON mode not supported")
        return {"output": self.generate(prompt)}
