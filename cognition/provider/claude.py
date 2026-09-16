from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Any, Mapping

from cognition.provider.base import LLMClient, ProviderError
from cognition.provider.render import render_text_prompt


class ClaudeClient(LLMClient):
    """Minimal Anthropic Claude adapter using stdlib HTTP."""

    supports_json = True

    def __init__(
        self,
        model: str = "claude-3-5-haiku-latest",
        api_key: str | None = None,
        endpoint: str | None = None,
    ) -> None:
        self.model = model
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY", "")
        self.endpoint = endpoint or os.getenv("ANTHROPIC_ENDPOINT", "https://api.anthropic.com/v1/messages")

    def _request(self, prompt_text: str) -> Mapping[str, Any]:
        if not self.api_key:
            raise ProviderError("claude", "missing_api_key", "ANTHROPIC_API_KEY not set")

        body = {
            "model": self.model,
            "max_tokens": 512,
            "temperature": 0.0,
            "messages": [{"role": "user", "content": prompt_text}],
        }
        req = urllib.request.Request(
            self.endpoint,
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "x-api-key": self.api_key,
                "anthropic-version": "2023-06-01",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            if not isinstance(payload, dict):
                raise ProviderError("claude", "invalid_response", "response was not a JSON object")
            return payload
        except urllib.error.HTTPError as exc:
            raise ProviderError("claude", "http_error", f"{exc.code} {exc.reason}") from exc
        except urllib.error.URLError as exc:
            raise ProviderError("claude", "network_error", str(exc.reason)) from exc

    def generate(self, prompt: Mapping[str, Any]) -> str:
        rendered = render_text_prompt(prompt)
        try:
            payload = self._request(rendered)
        except ProviderError as exc:
            return str(exc)

        content = payload.get("content", [])
        if not isinstance(content, list) or not content:
            return ""
        first = content[0]
        if isinstance(first, dict):
            return str(first.get("text", ""))
        return ""

    def generate_json(self, prompt: Mapping[str, Any]) -> Mapping[str, Any]:
        text = self.generate(prompt)
        try:
            parsed = json.loads(text)
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            pass
        return {"output": text}
