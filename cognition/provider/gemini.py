from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Mapping

from cognition.provider.base import LLMClient, ProviderError
from cognition.provider.render import render_text_prompt


class GeminiClient(LLMClient):
    """Minimal Google Gemini adapter using stdlib HTTP."""

    supports_json = True

    def __init__(
        self,
        model: str = "gemini-1.5-flash",
        api_key: str | None = None,
        endpoint: str | None = None,
    ) -> None:
        self.model = model
        self.api_key = api_key or os.getenv("GEMINI_API_KEY", "")
        self.endpoint = endpoint or os.getenv(
            "GEMINI_ENDPOINT",
            "https://generativelanguage.googleapis.com/v1beta/models",
        )

    def _request(self, prompt_text: str) -> Mapping[str, Any]:
        if not self.api_key:
            raise ProviderError("gemini", "missing_api_key", "GEMINI_API_KEY not set")

        root = self.endpoint.rstrip("/")
        path = f"{root}/{urllib.parse.quote(self.model)}:generateContent"
        url = f"{path}?key={urllib.parse.quote(self.api_key)}"
        body = {
            "contents": [
                {
                    "role": "user",
                    "parts": [{"text": prompt_text}],
                }
            ],
            "generationConfig": {"temperature": 0.0},
        }

        req = urllib.request.Request(
            url,
            data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            if not isinstance(payload, dict):
                raise ProviderError("gemini", "invalid_response", "response was not a JSON object")
            return payload
        except urllib.error.HTTPError as exc:
            raise ProviderError("gemini", "http_error", f"{exc.code} {exc.reason}") from exc
        except urllib.error.URLError as exc:
            raise ProviderError("gemini", "network_error", str(exc.reason)) from exc

    def generate(self, prompt: Mapping[str, Any]) -> str:
        rendered = render_text_prompt(prompt)
        try:
            payload = self._request(rendered)
        except ProviderError as exc:
            return str(exc)

        candidates = payload.get("candidates", [])
        if not isinstance(candidates, list) or not candidates:
            return ""
        content = candidates[0].get("content", {})
        parts = content.get("parts", []) if isinstance(content, dict) else []
        if not isinstance(parts, list) or not parts:
            return ""
        first = parts[0]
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
