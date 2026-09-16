from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Any, Mapping

from cognition.provider.base import LLMClient, ProviderError
from cognition.provider.render import render_text_prompt


class OpenAIClient(LLMClient):
    """Minimal OpenAI chat-completions client using stdlib HTTP."""

    supports_json = True

    def __init__(self, model: str = "gpt-4o-mini", api_key: str | None = None) -> None:
        self.model = model
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "")
        self.endpoint = "https://api.openai.com/v1/chat/completions"

    def _request(self, body: Mapping[str, Any]) -> Mapping[str, Any]:
        if not self.api_key:
            raise ProviderError("openai", "missing_api_key", "OPENAI_API_KEY not set")

        data = json.dumps(body).encode("utf-8")
        req = urllib.request.Request(
            self.endpoint,
            data=data,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            if not isinstance(payload, dict):
                raise ProviderError("openai", "invalid_response", "response was not a JSON object")
            return payload
        except urllib.error.HTTPError as exc:
            raise ProviderError("openai", "http_error", f"{exc.code} {exc.reason}") from exc
        except urllib.error.URLError as exc:
            raise ProviderError("openai", "network_error", str(exc.reason)) from exc

    def generate(self, prompt: Mapping[str, Any]) -> str:
        rendered = render_text_prompt(prompt)
        body = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "You are a deterministic cognition adapter."},
                {"role": "user", "content": rendered},
            ],
            "temperature": 0.0,
        }
        try:
            payload = self._request(body)
        except ProviderError as exc:
            return str(exc)

        return (
            payload.get("choices", [{}])[0]
            .get("message", {})
            .get("content", "")
        )

    def generate_json(self, prompt: Mapping[str, Any]) -> Mapping[str, Any]:
        rendered = render_text_prompt(prompt)
        body = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": "Return strict JSON."},
                {"role": "user", "content": rendered},
            ],
            "response_format": {"type": "json_object"},
            "temperature": 0.0,
        }
        try:
            payload = self._request(body)
            content = (
                payload.get("choices", [{}])[0]
                .get("message", {})
                .get("content", "{}")
            )
            parsed = json.loads(content)
            if isinstance(parsed, dict):
                return parsed
        except (ProviderError, json.JSONDecodeError):
            pass
        return {"output": self.generate(prompt)}
