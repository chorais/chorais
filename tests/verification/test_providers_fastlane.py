from __future__ import annotations

import argparse
import time
import importlib

from cognition.cli.main import run
from cognition.engine.contracts import ClusterModel
from cognition.provider.ollama import OllamaClient
from cognition.provider.vllm import VllmClient
from tests.verification._helpers import minimal_cluster_model, minimal_persona_model


def _args(provider: str) -> argparse.Namespace:
    return argparse.Namespace(
        provider=provider,
        persona=["core/analyst@1.0"],
        cluster="arbiter@1.0",
        query="fastlane query",
        config_provider="",
    )


def test_fastlane_providers_local_ollama_vllm(monkeypatch, capsys) -> None:
    cli_main_module = importlib.import_module("cognition.cli.main")
    persona_model = minimal_persona_model()
    cluster_template = minimal_cluster_model([persona_model.persona_id])

    call_counts = {"persona": 0, "cluster": 0}

    def _resolve_persona(*, reference: str, repo_root):
        assert reference
        assert repo_root
        call_counts["persona"] += 1
        return persona_model

    def _resolve_cluster(*, reference: str, repo_root):
        assert reference
        assert repo_root
        call_counts["cluster"] += 1
        return ClusterModel(
            cluster_id=cluster_template.cluster_id,
            version=cluster_template.version,
            cognition=cluster_template.cognition,
            config=cluster_template.config,
            persona_ids=[persona_model.persona_id],
            weights=cluster_template.weights,
            hooks_config=cluster_template.hooks_config,
            memory_spec=cluster_template.memory_spec,
            governance_spec=cluster_template.governance_spec,
            metadata=cluster_template.metadata,
        )

    monkeypatch.setattr(cli_main_module, "resolve_persona_reference", _resolve_persona)
    monkeypatch.setattr(cli_main_module, "resolve_cluster_reference", _resolve_cluster)

    monkeypatch.setenv("OLLAMA_MODEL", "llama3")
    monkeypatch.setenv("VLLM_MODEL", "mock-vllm")
    monkeypatch.setattr(OllamaClient, "_request", lambda _self, _text: {"response": "ollama fastlane"})
    monkeypatch.setattr(VllmClient, "_request", lambda _self, _text: {"choices": [{"text": "vllm fastlane"}]})

    start = time.perf_counter()
    assert run(_args("local")) == 0
    assert run(_args("ollama")) == 0
    assert run(_args("vllm")) == 0
    elapsed = time.perf_counter() - start

    output = capsys.readouterr().out
    assert output.count("trace_hash=") == 3
    assert elapsed < 2.0
    assert call_counts == {"persona": 3, "cluster": 3}
