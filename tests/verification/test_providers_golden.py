from __future__ import annotations

import argparse

from cognition.cli.main import run
from cognition.provider.dispatcher import get_llm_client, resolve_provider_name
from cognition.provider.ollama import OllamaClient
from cognition.provider.vllm import VllmClient


def _args(provider: str) -> argparse.Namespace:
    return argparse.Namespace(
        provider=provider,
        persona=["core/analyst@1.0"],
        cluster="arbiter@1.0",
        query="Why is the sky blue",
        config_provider="",
    )


def test_provider_resolution_precedence_preserved(monkeypatch) -> None:
    monkeypatch.setenv("COGNITION_LLM_PROVIDER", "vllm")
    assert resolve_provider_name("ollama", {"provider": "openai"}) == "ollama"
    assert resolve_provider_name("", {"provider": "openai"}) == "vllm"

    monkeypatch.delenv("COGNITION_LLM_PROVIDER", raising=False)
    assert resolve_provider_name("", {"provider": "openai"}) == "openai"
    assert resolve_provider_name("", {}) == "local"


def test_golden_runtime_with_ollama_provider(monkeypatch, capsys) -> None:
    monkeypatch.setenv("OLLAMA_MODEL", "llama3")
    monkeypatch.setattr(OllamaClient, "_request", lambda _self, _text: {"response": "Rayleigh scattering in the atmosphere."})

    client = get_llm_client("ollama")
    assert isinstance(client, OllamaClient)

    code = run(_args("ollama"))
    captured = capsys.readouterr().out

    assert code == 0
    assert "trace_hash=" in captured
    assert "llm_output=" in captured
    assert "Rayleigh" in captured


def test_golden_runtime_with_vllm_provider(monkeypatch, capsys) -> None:
    monkeypatch.setenv("VLLM_MODEL", "meta-llama/Llama-3-8B-Instruct")
    monkeypatch.setattr(VllmClient, "_request", lambda _self, _text: {"choices": [{"text": "Blue light scatters more than red light."}]})

    client = get_llm_client("vllm")
    assert isinstance(client, VllmClient)

    code = run(_args("vllm"))
    captured = capsys.readouterr().out

    assert code == 0
    assert "trace_hash=" in captured
    assert "llm_output=" in captured
    assert "Blue light" in captured
