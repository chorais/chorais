from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Any, Mapping

from cognition.provider.base import LLMClient, ProviderError
from cognition.provider.render import render_text_prompt


class VllmClient(LLMClient):
    """Minimal vLLM adapter using OpenAI-compatible completions API."""

    supports_json = True

    def __init__(
        self,
        model: str | None = None,
        endpoint: str | None = None,
        api_key: str | None = None,
        temperature: float = 0.0,
        max_tokens: int = 512,
        timeout_seconds: int = 30,
    ) -> None:
        self.model = (model or os.getenv("VLLM_MODEL", "")).strip()
        self.endpoint = (endpoint or os.getenv("VLLM_ENDPOINT", "http://localhost:8000/v1/completions")).strip()
        self.api_key = (api_key or os.getenv("VLLM_API_KEY", "")).strip()
        self.temperature = float(os.getenv("VLLM_TEMPERATURE", str(temperature)))
        self.max_tokens = int(os.getenv("VLLM_MAX_TOKENS", str(max_tokens)))
        self.timeout_seconds = int(os.getenv("VLLM_TIMEOUT_SECONDS", str(timeout_seconds)))

    def _request(self, prompt_text: str) -> Mapping[str, Any]:
        if not self.model:
            raise ProviderError("vllm", "missing_config", "VLLM_MODEL not set")
        if not self.endpoint:
            raise ProviderError("vllm", "missing_config", "VLLM_ENDPOINT not set")

        body = {
            "model": self.model,
            "prompt": prompt_text,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"

        req = urllib.request.Request(
            self.endpoint,
            data=json.dumps(body).encode("utf-8"),
            headers=headers,
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=self.timeout_seconds) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            if not isinstance(payload, dict):
                raise ProviderError("vllm", "invalid_response", "response was not a JSON object")
            return payload
        except urllib.error.HTTPError as exc:
            raise ProviderError("vllm", "http_error", f"{exc.code} {exc.reason}") from exc
        except urllib.error.URLError as exc:
            raise ProviderError("vllm", "network_error", str(exc.reason)) from exc

    def generate(self, prompt: Mapping[str, Any]) -> str:
        rendered = render_text_prompt(prompt)
        try:
            payload = self._request(rendered)
            choices = payload.get("choices", [])
            if not isinstance(choices, list) or not choices:
                raise ProviderError("vllm", "invalid_response", "missing or empty 'choices'")
            first = choices[0]
            if not isinstance(first, dict):
                raise ProviderError("vllm", "invalid_response", "invalid first choice payload")
        except ProviderError as exc:
            return str(exc)

        text = first.get("text", "")
        if isinstance(text, str):
            return text
        return str(text)

    def generate_json(self, prompt: Mapping[str, Any]) -> Mapping[str, Any]:
        text = self.generate(prompt)
        try:
            parsed = json.loads(text)
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            pass
        return {"output": text}
