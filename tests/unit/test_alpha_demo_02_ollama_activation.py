"""ALPHA-DEMO:2 AD2-WP2 — production Ollama transport activation seam.

Work unit: AD2-WP2 (Live Cognition Demonstration Path), ALPHA-DEMO:2
(Implementation and Demonstration Integration, FM-M7 Fast-Fugue).

Establishes the evidence that the CLI ``--provider ollama`` route activates
the ratified production transport backend
(``chorais.providers.ollama_runtime_transport``, Batch N N1) through the
handler-layer activation seam (``chorais.cli.provider_transport``), with:

- loud endpoint resolution (``CHORAIS_OLLAMA_ENDPOINT`` base URL; absence
  fails loudly — no silent localhost default; the path-suffixed legacy
  ``OLLAMA_ENDPOINT`` convention is deliberately not consumed);
- conformance-checked admission through ``register_backend`` with the
  fc003b-ratified metadata pattern;
- idempotent activation;
- the deterministic ``--provider``-unset path untouched.

The live provider crossing itself is NOT part of this suite (network-free
evidence); the live rehearsal is executed separately against the DP-7
endpoint and recorded under tests/results/ALPHA-DEMO/ALPHA-02/.
"""

from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

from chorais.cli import cognition_integration as cognition_integration_module
from chorais.cli.cognition_integration import (
    DEFAULT_PERSONA_REFERENCE,
    handle_cognition_run,
)
from chorais.cli.main import _build_parser
from chorais.cli.provider_transport import activate_ollama_production_backend
from chorais.providers.ollama_llm import OllamaLLMProviderBackend
from chorais.providers.ollama_runtime_transport import OllamaHTTPTransport

# Inert base endpoint: registration performs no network I/O; any invocation
# against it fails fast (connection refused) — loud, never fabricated.
INERT_ENDPOINT = "http://127.0.0.1:9"
MODEL = "gemma4:12b"
QUERY = "Summarise the congregation positions"


def _parse(argv: list[str]) -> Any:
    return _build_parser().parse_args(argv)


def _version_context(execution_id: str) -> SimpleNamespace:
    return SimpleNamespace(execution_id=execution_id, trace_id=None)


def _real_hub() -> Any:
    return cognition_integration_module.build_runtime_hub()


# ---------------------------------------------------------------------------
# Activation seam
# ---------------------------------------------------------------------------


class TestOllamaActivationSeam:
    def test_activation_registers_conformant_production_backend(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setenv("CHORAIS_OLLAMA_ENDPOINT", INERT_ENDPOINT)
        hub = _real_hub()

        activate_ollama_production_backend(hub)

        backend = hub.providers.get("ollama")
        assert isinstance(backend, OllamaLLMProviderBackend)
        assert isinstance(backend._transport, OllamaHTTPTransport)
        assert backend._transport.endpoint == INERT_ENDPOINT
        entry = hub.providers.get_entry("ollama")
        admission = entry.metadata_extensions["configuration_admission"]
        assert admission["status"] == "admitted"

    def test_activation_without_endpoint_fails_loudly(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.delenv("CHORAIS_OLLAMA_ENDPOINT", raising=False)
        hub = _real_hub()

        with pytest.raises(ValueError, match="CHORAIS_OLLAMA_ENDPOINT"):
            activate_ollama_production_backend(hub)

    def test_activation_is_idempotent(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        monkeypatch.setenv("CHORAIS_OLLAMA_ENDPOINT", INERT_ENDPOINT)
        hub = _real_hub()

        activate_ollama_production_backend(hub)
        first = hub.providers.get("ollama")
        activate_ollama_production_backend(hub)

        assert hub.providers.get("ollama") is first


# ---------------------------------------------------------------------------
# Handler route wiring (network-free: inert endpoint fails fast and loud)
# ---------------------------------------------------------------------------


class TestHandlerProviderRouteWiring:
    def test_provider_route_fails_loudly_without_endpoint(
        self,
        tmp_path: Path,
        capsys: pytest.CaptureFixture[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        monkeypatch.delenv("CHORAIS_OLLAMA_ENDPOINT", raising=False)
        args = _parse(
            [
                "cognition",
                "run",
                QUERY,
                "--persona",
                DEFAULT_PERSONA_REFERENCE,
                "--provider",
                "ollama",
                "--model",
                MODEL,
                "--trace-out",
                str(tmp_path / "t.json"),
            ]
        )
        exit_code = handle_cognition_run(
            args, version_context=_version_context("exec-alpha2-d2-no-endpoint")
        )
        assert exit_code == 1
        out = capsys.readouterr().out
        assert "CHORAIS_OLLAMA_ENDPOINT" in out

    def test_provider_route_reaches_production_transport_and_fails_loud(
        self,
        tmp_path: Path,
        capsys: pytest.CaptureFixture[str],
        monkeypatch: pytest.MonkeyPatch,
    ) -> None:
        monkeypatch.setenv("CHORAIS_OLLAMA_ENDPOINT", INERT_ENDPOINT)
        args = _parse(
            [
                "cognition",
                "run",
                QUERY,
                "--persona",
                DEFAULT_PERSONA_REFERENCE,
                "--provider",
                "ollama",
                "--model",
                MODEL,
                "--trace-out",
                str(tmp_path / "t.json"),
            ]
        )
        exit_code = handle_cognition_run(
            args, version_context=_version_context("exec-alpha2-d2-inert-1")
        )
        # The route crosses activation → registry gate → delegation → real
        # production transport; the inert endpoint fails loudly (never
        # fabricated output). The live crossing is separate rehearsal
        # evidence against the DP-7 endpoint.
        assert exit_code == 1
        out = capsys.readouterr().out
        assert "fail" in out.lower()
