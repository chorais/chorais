from __future__ import annotations

import os
from typing import Any, Mapping

from cognition.provider.base import LLMClient
from cognition.provider.render import render_text_prompt


class LocalClient(LLMClient):
    """Deterministic local adapter for text-only models."""

    supports_json = True

    def __init__(self, model_name: str = "local-text", offline: bool | None = None) -> None:
        self.model_name = model_name
        self.offline = bool(int(os.getenv("COGNITION_LOCAL_OFFLINE", "1"))) if offline is None else offline

    def generate(self, prompt: Mapping[str, Any]) -> str:
        rendered = render_text_prompt(prompt)
        if self.offline:
            return f"[{self.model_name}:offline] {rendered[:400]}"
        return f"[{self.model_name}] {rendered[:400]}"

    def generate_json(self, prompt: Mapping[str, Any]) -> Mapping[str, Any]:
        rendered = render_text_prompt(prompt)
        return {
            "provider": "local",
            "model": self.model_name,
            "rendered_prompt": rendered,
            "output": self.generate(prompt),
        }
