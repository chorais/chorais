from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Mapping

from cognition.provider.base import LLMClient, ProviderError
from cognition.provider.render import render_text_prompt


class AzureClient(LLMClient):
    """Minimal Azure OpenAI chat client using stdlib HTTP."""

    supports_json = True

    def __init__(
        self,
        endpoint: str | None = None,
        deployment: str | None = None,
        api_key: str | None = None,
        api_version: str = "2024-02-15-preview",
    ) -> None:
        self.endpoint = (endpoint or os.getenv("AZURE_OPENAI_ENDPOINT", "")).rstrip("/")
        self.deployment = deployment or os.getenv("AZURE_OPENAI_DEPLOYMENT", "")
        self.api_key = api_key or os.getenv("AZURE_OPENAI_API_KEY", "")
        self.api_version = api_version

    def _request(self, body: Mapping[str, Any]) -> Mapping[str, Any]:
        if not self.endpoint or not self.deployment or not self.api_key:
            raise ProviderError("azure", "missing_config", "endpoint/deployment/api key not set")

        path = f"/openai/deployments/{self.deployment}/chat/completions"
        query = urllib.parse.urlencode({"api-version": self.api_version})
        url = f"{self.endpoint}{path}?{query}"

        req = urllib.request.Request(
            url,
            data=json.dumps(body).encode("utf-8"),
            headers={
                "api-key": self.api_key,
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            if not isinstance(payload, dict):
                raise ProviderError("azure", "invalid_response", "response was not a JSON object")
            return payload
        except urllib.error.HTTPError as exc:
            raise ProviderError("azure", "http_error", f"{exc.code} {exc.reason}") from exc
        except urllib.error.URLError as exc:
            raise ProviderError("azure", "network_error", str(exc.reason)) from exc

    def generate(self, prompt: Mapping[str, Any]) -> str:
        rendered = render_text_prompt(prompt)
        body = {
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
