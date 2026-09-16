from __future__ import annotations

import argparse

import pytest

from cognition.cli.main import run
from cognition.provider.dispatcher import get_llm_client
from cognition.provider.vllm import VllmClient


pytestmark = pytest.mark.integration


def _args() -> argparse.Namespace:
    return argparse.Namespace(
        provider="vllm",
        persona=["core/analyst@1.0"],
        cluster="arbiter@1.0",
        query="Why is the sky blue",
        config_provider="",
    )


def test_dispatcher_selects_vllm_client() -> None:
    client = get_llm_client("vllm")
    assert isinstance(client, VllmClient)


def test_cli_runtime_with_mocked_vllm(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setenv("VLLM_MODEL", "meta-llama/Llama-3-8B-Instruct")

    def _fake_request(self: VllmClient, prompt_text: str) -> dict[str, list[dict[str, str]]]:
        assert prompt_text
        return {"choices": [{"text": "The sky looks blue because molecules in air scatter blue wavelengths most efficiently."}]}

    monkeypatch.setattr(VllmClient, "_request", _fake_request)

    code = run(_args())
    captured = capsys.readouterr().out

    assert code == 0
    assert "selected_persona=" in captured
    assert "trace_hash=" in captured
    assert "llm_output=" in captured
