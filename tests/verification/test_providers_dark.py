from __future__ import annotations

import io
import urllib.error

from cognition.provider.ollama import OllamaClient
from cognition.provider.vllm import VllmClient


class _MockResponse:

    def __init__(self, payload: bytes) -> None:

        self._payload = payload

        self._consumed = False


    def read(self, _size: int = -1) -> bytes:

        # Exhaustible stream semantics: a real HTTP response ends with an empty
        # read. Returning the payload forever spins the clients' read-until-empty
        # loops forever.
        if self._consumed:
            return b""
        self._consumed = True
        return self._payload

    def __enter__(self) -> "_MockResponse":
        return self

    def __exit__(self, exc_type, exc, tb) -> bool:
        return False


def test_dark_ollama_missing_model_config() -> None:
    client = OllamaClient(model="", endpoint="http://localhost:11434/api/generate")
    output = client.generate({"prompt": "x"})
    assert output.startswith("[ollama:missing_config]")


def test_dark_vllm_missing_model_config() -> None:
    client = VllmClient(model="", endpoint="http://localhost:8000/v1/completions")
    output = client.generate({"prompt": "x"})
    assert output.startswith("[vllm:missing_config]")


def test_dark_ollama_network_error(monkeypatch) -> None:

    client = OllamaClient(model="llama3", endpoint="http://localhost:11434/api/generate")



    def _raise_url_error(*_args, **_kwargs):

        raise urllib.error.URLError("timed out")



    def _no_curl_fallback(_self, _prompt_text):
        # Keep the dark test hermetic: without this patch the client's curl
        # fallback escapes the urlopen monkeypatch and can reach a live local
        # Ollama server. The client maps non-ProviderError curl failures to
        # [ollama:network_error] by design (except Exception branch).
        raise FileNotFoundError("curl disabled for dark test")

    monkeypatch.setattr("urllib.request.urlopen", _raise_url_error)

    monkeypatch.setattr(OllamaClient, "_request_with_curl", _no_curl_fallback)
    output = client.generate({"prompt": "x"})

    assert output.startswith("[ollama:network_error]")


def test_dark_ollama_timeout_error(monkeypatch) -> None:
    client = OllamaClient(model="llama3", endpoint="http://localhost:11434/api/generate", timeout_seconds=1)

    def _raise_timeout(*_args, **_kwargs):
        raise TimeoutError("timed out")

    monkeypatch.setattr("urllib.request.urlopen", _raise_timeout)
    output = client.generate({"prompt": "x"})
    assert output.startswith("[ollama:timeout]")


def test_dark_vllm_http_error(monkeypatch) -> None:
    client = VllmClient(model="mock", endpoint="http://localhost:8000/v1/completions")

    def _raise_http_error(*_args, **_kwargs):
        raise urllib.error.HTTPError(
            url="http://localhost:8000/v1/completions",
            code=500,
            msg="server error",
            hdrs=None,
            fp=io.BytesIO(b"{}"),
        )

    monkeypatch.setattr("urllib.request.urlopen", _raise_http_error)
    output = client.generate({"prompt": "x"})
    assert output.startswith("[vllm:http_error]")


def test_dark_ollama_malformed_response(monkeypatch) -> None:
    client = OllamaClient(model="llama3", endpoint="http://localhost:11434/api/generate")
    monkeypatch.setattr("urllib.request.urlopen", lambda *_a, **_k: _MockResponse(b"{}"))
    output = client.generate({"prompt": "x"})
    assert output.startswith("[ollama:invalid_response]")


def test_dark_vllm_malformed_response(monkeypatch) -> None:
    client = VllmClient(model="mock", endpoint="http://localhost:8000/v1/completions")
    monkeypatch.setattr("urllib.request.urlopen", lambda *_a, **_k: _MockResponse(b"{}"))
    output = client.generate({"prompt": "x"})
    assert output.startswith("[vllm:invalid_response]")
