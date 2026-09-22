from __future__ import annotations

import json
import os
import socket
import subprocess
import urllib.error
import urllib.request
from typing import Any, Mapping

from cognition.provider.base import LLMClient, ProviderError
from cognition.provider.render import render_text_prompt


class OllamaClient(LLMClient):
    """Minimal Ollama adapter using stdlib HTTP."""

    supports_json = True

    def __init__(
        self,
        model: str | None = None,
        endpoint: str | None = None,
        temperature: float = 0.0,
        max_tokens: int = 512,
        timeout_seconds: int = 30,
    ) -> None:
        self.model = (model or os.getenv("OLLAMA_MODEL", "")).strip()
        self.endpoint = (endpoint or os.getenv("OLLAMA_ENDPOINT", "http://localhost:11434/api/generate")).strip()
        self.temperature = float(os.getenv("OLLAMA_TEMPERATURE", str(temperature)))
        self.max_tokens = int(os.getenv("OLLAMA_MAX_TOKENS", str(max_tokens)))
        self.timeout_seconds = int(os.getenv("OLLAMA_TIMEOUT_SECONDS", str(timeout_seconds)))

    def _request_with_curl(self, prompt_text: str) -> Mapping[str, Any]:
        """Fallback HTTP request using curl subprocess. Handles both JSON and JSONL responses."""
        body = {
            "model": self.model,
            "prompt": prompt_text,
            "options": {
                "temperature": self.temperature,
                "num_predict": self.max_tokens,
            },
        }
        data = json.dumps(body)
        
        try:
            result = subprocess.run(
                ["curl", "-s", "-X", "POST", self.endpoint, "-d", data],
                capture_output=True,
                text=True,
                timeout=self.timeout_seconds,
            )
            
            if result.returncode != 0:
                raise ProviderError("ollama", "curl_error", result.stderr)
            
            if result.stdout.strip():
                raw = result.stdout.strip()
                
                # First try single JSON object payload
                try:
                    payload = json.loads(raw)
                    if isinstance(payload, dict):
                        return payload
                except json.JSONDecodeError:
                    pass
                
                # Fallback to JSONL parsing
                responses: list[str] = []
                for line in raw.splitlines():
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        obj = json.loads(line)
                        if isinstance(obj, dict):
                            if "response" in obj:
                                responses.append(str(obj.get("response", "")))
                            if bool(obj.get("done")):
                                break
                    except json.JSONDecodeError:
                        continue
                
                if responses:
                    return {"response": "".join(responses)}
                
                # If nothing was parsed, raise an error
                raise ProviderError("ollama", "invalid_json", f"Could not parse response: {raw[:100]}")
            
            return {"response": ""}
        except subprocess.TimeoutExpired:
            raise ProviderError("ollama", "timeout", f"curl timed out after {self.timeout_seconds}s")
        except ProviderError:
            raise
        except Exception as exc:
            raise ProviderError("ollama", "curl_error", str(exc))

    def _request(self, prompt_text: str) -> Mapping[str, Any]:
        if not self.model:
            raise ProviderError("ollama", "missing_config", "OLLAMA_MODEL not set")
        if not self.endpoint:
            raise ProviderError("ollama", "missing_config", "OLLAMA_ENDPOINT not set")

        body = {
            "model": self.model,
            "prompt": prompt_text,
            "options": {
                "temperature": self.temperature,
                "num_predict": self.max_tokens,
            },
        }
        data = json.dumps(body).encode("utf-8")
        print(f"Calling Endpoint at [{self.endpoint}]")
        req = urllib.request.Request(
            self.endpoint,
            data=data,

        )

        def _parse_jsonl(raw_text: str) -> dict[str, Any]:
            responses: list[str] = []
            for raw_line in raw_text.splitlines():
                line = raw_line.strip()
                if not line:
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    # Ignore malformed fragments/chunks and continue parsing.
                    continue
                if not isinstance(obj, dict):
                    continue
                if "response" in obj:
                    responses.append(str(obj.get("response", "")))
                if bool(obj.get("done")):
                    break
            return {"response": "".join(responses)}

        try:
            with urllib.request.urlopen(req, timeout=self.timeout_seconds) as resp:
                chunks: list[str] = []
                done_seen = False
                partial = ""
                responses: list[str] = []

                while True:
                    try:
                        chunk = resp.read(4096)
                    except TypeError:
                        # Some test/mocked response objects only implement read() with no size arg.
                        chunk = resp.read()
                    if not chunk:
                        break

                    text = chunk.decode("utf-8", errors="replace")
                    chunks.append(text)
                    partial += text

                    # Parse complete JSONL lines as they arrive so we can stop on done=true.
                    while "\n" in partial:
                        line, partial = partial.split("\n", 1)
                        stripped = line.strip()
                        if not stripped:
                            continue
                        try:
                            obj = json.loads(stripped)
                        except json.JSONDecodeError:
                            # Keep parsing subsequent lines; malformed fragments are tolerated.
                            continue
                        if not isinstance(obj, dict):
                            continue
                        if "response" in obj:
                            responses.append(str(obj.get("response", "")))
                        if bool(obj.get("done")):
                            done_seen = True
                            break

                    if done_seen:
                        break

                # If stream ended with a final non-newline JSON fragment, parse it too.
                trailing = partial.strip()
                if trailing:
                    try:
                        obj = json.loads(trailing)
                    except json.JSONDecodeError:
                        obj = None
                    if isinstance(obj, dict):
                        if "response" in obj:
                            responses.append(str(obj.get("response", "")))
                        if bool(obj.get("done")):
                            done_seen = True

                raw = "".join(chunks).strip()

            # First try single JSON object payload.
            if raw:
                try:
                    payload = json.loads(raw)
                except json.JSONDecodeError:
                    payload = None
                if isinstance(payload, dict):
                    return payload

            # Fallback to JSONL parsing (including malformed/empty-line tolerant mode).
            if raw:
                parsed = _parse_jsonl(raw)
                if parsed.get("response", ""):
                    return parsed

            # If we already parsed streamed chunks, return accumulated response even if done=false.
            return {"response": "".join(responses)}
        except urllib.error.HTTPError as exc:
            raise ProviderError("ollama", "http_error", f"{exc.code} {exc.reason}") from exc
        except TimeoutError as exc:
            raise ProviderError(
                "ollama",
                "timeout",
                f"request timed out after {self.timeout_seconds}s",
            ) from exc
        except urllib.error.URLError as exc:
            # Try curl as a fallback when urllib fails (e.g., on some macOS Python builds)
            try:
                return self._request_with_curl(prompt_text)
            except ProviderError as curl_err:
                # If curl also fails with a ProviderError, raise that
                raise
            except Exception as curl_exc:
                # If curl fails with some other error, raise the original urllib error
                raise ProviderError("ollama", "network_error", str(exc.reason)) from exc

    def generate(self, prompt: Mapping[str, Any]) -> str:
        rendered = render_text_prompt(prompt)
        try:
            payload = self._request(rendered)
            if "response" not in payload:
                raise ProviderError("ollama", "invalid_response", "missing 'response' field")
        except ProviderError as exc:
            return str(exc)

        response = payload.get("response", "")
        if isinstance(response, str):
            return response
        return str(response)

    def generate_json(self, prompt: Mapping[str, Any]) -> Mapping[str, Any]:
        text = self.generate(prompt)
        try:
            parsed = json.loads(text)
            if isinstance(parsed, dict):
                return parsed
        except json.JSONDecodeError:
            pass
        return {"output": text}
