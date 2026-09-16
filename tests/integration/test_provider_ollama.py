from __future__ import annotations

import argparse

import pytest

from cognition.cli.main import run
from cognition.provider.dispatcher import get_llm_client
from cognition.provider.ollama import OllamaClient


pytestmark = pytest.mark.integration


def _args() -> argparse.Namespace:
    return argparse.Namespace(
        provider="ollama",
        persona=["core/analyst@1.0"],
        cluster="arbiter@1.0",
        query="Why is the sky blue",
        config_provider="",
    )


def test_dispatcher_selects_ollama_client() -> None:
    client = get_llm_client("ollama")
    assert isinstance(client, OllamaClient)


def test_cli_runtime_with_mocked_ollama(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setenv("OLLAMA_MODEL", "llama3")

    def _fake_request(self: OllamaClient, prompt_text: str) -> dict[str, str]:
        assert prompt_text
        return {"response": "The sky appears blue because shorter wavelengths scatter more strongly."}

    monkeypatch.setattr(OllamaClient, "_request", _fake_request)

    code = run(_args())
    captured = capsys.readouterr().out

    assert code == 0
    assert "selected_persona=" in captured
    assert "trace_hash=" in captured
    assert "llm_output=" in captured
