"""Live-provider cluster demo fixtures — like-for-like provider swap.

Direct-executor instruction recorded on the WS-9 demo return (fixture
variants of the accepted WS6-A/WS6-B cluster demo fixtures): each live
fixture is byte-identical to its mock counterpart EXCEPT the providers
block, which declares the live ``ollama`` provider (WP4/ALPHA-DEMO:4
fail-closed activation signal) instead of ``mock-llm``, and the member
``question:`` literals, which carry the canonical binding environment's
``inputs.query`` (the demo question) instead of the mock fixture's literal
``hi``.

Guarantees under test:

1. Like-for-like: the live fixture text differs from the accepted fixture
   ONLY in the providers block and the demo-question carriage (no other
   member, stage, arbitration or output edits).
2. Fail-closed: without ``CHORAIS_OLLAMA_ENDPOINT`` the declared live
   provider is a loud refusal — no provider substitution, no fabricated
   execution (FAT-2).
3. Live dispatch: with an endpoint, every cluster member dispatches through
   the ratified production transport with the providers-block declared model
   sent verbatim, and the R29 model attribution stays truthful
   (request-resolved == effective-wire == provider-reported). No mock
   substitution occurs anywhere on the path.
4. Mock preservation: the accepted mock resolution (``"default"``) is
   byte-identical — the declared-model carriage is consulted only at the
   terminal ``"default"`` fallback of the accepted resolution order and only
   for providers whose live backend was activated.

Executed through the real production bootstrap (``run_chord_file``) with an
injectable Ollama transport — no fake execution engine, no fixture output
fabrication.
"""

from __future__ import annotations

from typing import Any

import pytest

import chorais.providers.ollama_runtime_transport as ollama_runtime_transport
from chord.bootstrap.run_chord import run_chord_file
from chord.errors import ChordRuntimeError
from chord.ir.types import PersonaIR, StringIR
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.persona_executor import PersonaExecutor

MOCK_TO_LIVE = (
    (
        "tests/fixtures/cluster/ws6a_cluster_execution.chord",
        "tests/fixtures/cluster/ws6a_cluster_execution_live.chord",
    ),
    (
        "tests/fixtures/cluster/ws6b_cluster_three_member.chord",
        "tests/fixtures/cluster/ws6b_cluster_three_member_live.chord",
    ),
)

MOCK_PROVIDERS_BLOCK = """  providers {
    mock-llm: {
      provider_id: "mock-llm"
      model: "mock-model"
    }
  }"""

LIVE_PROVIDERS_BLOCK = """  providers {
    ollama: {
      provider_id: "ollama"
      model: "gemma4:12b"
    }
  }"""


# ---------------------------------------------------------------------------
# Like-for-like fixture identity
# ---------------------------------------------------------------------------


def _strip_leading_comments(text: str) -> str:
    """Drop the leading contiguous ``//`` comment header (provenance note)."""
    lines = text.splitlines(keepends=True)
    index = 0
    while index < len(lines) and lines[index].lstrip().startswith("//"):
        index += 1
    return "".join(lines[index:])


@pytest.mark.parametrize(("mock_path", "live_path"), MOCK_TO_LIVE)
def test_live_fixture_differs_from_mock_only_in_providers_block(
    mock_path: str, live_path: str
) -> None:
    mock_text = open(mock_path, encoding="utf-8").read()
    live_text = open(live_path, encoding="utf-8").read()
    assert LIVE_PROVIDERS_BLOCK in live_text
    # The live fixture IS the accepted fixture with exactly two edits: the
    # providers block swapped and the demo-question carriage applied (the
    # leading comment header records the variant provenance) — no other byte
    # differs.
    expected = _strip_leading_comments(mock_text).replace(
        MOCK_PROVIDERS_BLOCK, LIVE_PROVIDERS_BLOCK
    )
    expected = expected.replace(
        'question: "hi"', 'question: "${inputs.query}"'
    )
    assert _strip_leading_comments(live_text) == expected


# ---------------------------------------------------------------------------
# Fail-closed activation (FAT-2 — no provider substitution)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(("mock_path", "live_path"), MOCK_TO_LIVE)
def test_live_fixture_fails_closed_without_endpoint(
    mock_path: str, live_path: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.delenv("CHORAIS_OLLAMA_ENDPOINT", raising=False)
    with pytest.raises(ChordRuntimeError) as excinfo:
        run_chord_file(live_path)
    assert "CHORAIS_OLLAMA_ENDPOINT" in str(excinfo.value)
    assert "no provider substitution" in str(excinfo.value)


# ---------------------------------------------------------------------------
# Live dispatch through the ratified production transport
# ---------------------------------------------------------------------------


class _CaptureTransport:
    """Captures every wire payload; returns a deterministic Ollama response."""

    def __init__(self) -> None:
        self.payloads: list[dict[str, Any]] = []

    def __call__(self, payload: dict[str, Any]) -> dict[str, Any]:
        self.payloads.append(payload)
        return {"response": f"live output for {payload.get('model')}", "model": payload.get("model")}


@pytest.fixture()
def captured_live_transport(monkeypatch: pytest.MonkeyPatch) -> _CaptureTransport:
    capture = _CaptureTransport()
    monkeypatch.setenv("CHORAIS_OLLAMA_ENDPOINT", "http://127.0.0.1:11434")
    monkeypatch.setattr(
        ollama_runtime_transport,
        "OllamaHTTPTransport",
        lambda endpoint, poster=None, timeout_seconds=600.0: capture,
    )
    return capture


def _trace_cluster_provenance(result: Any) -> dict[str, Any] | None:
    for event in result.trace:
        data = event if isinstance(event, dict) else getattr(event, "__dict__", {})
        metadata = data.get("metadata") or {}
        if metadata.get("cluster_provenance"):
            return metadata["cluster_provenance"]
    return None


def _member_provider_metadata(result: Any, member: str) -> dict[str, Any]:
    members = result.accumulated_outputs["stage_Deliberate"]["members"]
    return members[member]["outputs"]["provider_metadata"]


def test_ws6a_live_cluster_dispatches_declared_model_to_ollama(
    captured_live_transport: _CaptureTransport,
) -> None:
    result = run_chord_file(
        "tests/fixtures/cluster/ws6a_cluster_execution_live.chord",
        query="Is Democracy worth fighting for?",
    )

    assert result.status == "terminated"
    provenance = _trace_cluster_provenance(result)
    assert provenance is not None
    assert provenance["member_statuses"] == {"Analyst": "succeeded", "Skeptic": "succeeded"}
    assert provenance["arbitration"]["selected_participant"] == "persona:Analyst#0"
    # Every member dispatch reached the live transport with the DECLARED
    # model on the wire — no "default"/"mock" substitution anywhere.
    assert len(captured_live_transport.payloads) == 2
    for payload in captured_live_transport.payloads:
        assert payload["model"] == "gemma4:12b"
        # Demo-question carriage: the canonical binding environment's
        # inputs.query reaches the member prompt verbatim.
        assert "Is Democracy worth fighting for?" in payload["prompt"]
    for member in ("Analyst", "Skeptic"):
        metadata = _member_provider_metadata(result, member)
        attribution = metadata["model_attribution"]
        assert metadata["provider"] == "ollama"
        assert metadata["model"] == "gemma4:12b"
        assert attribution["request_resolved_provider"] == "ollama"
        assert attribution["request_resolved_model"] == "gemma4:12b"
        assert attribution["effective_wire_model"] == "gemma4:12b"
        assert attribution["provider_reported_model"] == "gemma4:12b"


def test_ws6b_live_three_member_cluster_dispatches_declared_model_to_ollama(
    captured_live_transport: _CaptureTransport,
) -> None:
    result = run_chord_file(
        "tests/fixtures/cluster/ws6b_cluster_three_member_live.chord",
        query="State the single most important property of deterministic arbitration.",
    )

    assert result.status == "terminated"
    provenance = _trace_cluster_provenance(result)
    assert provenance is not None
    assert set(provenance["member_statuses"].values()) == {"succeeded"}
    assert len(provenance["member_statuses"]) == 3
    # Three members, three live dispatches, declared model verbatim, and the
    # demo question carried on every member prompt.
    assert len(captured_live_transport.payloads) == 3
    assert {p["model"] for p in captured_live_transport.payloads} == {"gemma4:12b"}
    for payload in captured_live_transport.payloads:
        assert "deterministic arbitration" in payload["prompt"]


# ---------------------------------------------------------------------------
# Mock-path preservation (declared-model carriage is additive only)
# ---------------------------------------------------------------------------


def _initialize(
    executor: PersonaExecutor,
    context: Any,
    persona_ir: PersonaIR | None = None,
) -> tuple[str, str, str | None]:
    logs: list[str] = []
    return executor._initialize_context(
        persona_ir or PersonaIR(name="Member", version="1.0.0", cognition={}, config={}),
        context,
        logs,
    )


def test_persona_executor_without_declared_models_resolves_default() -> None:
    executor = PersonaExecutor(ProviderRegistry())
    provider_name, model_name, defaults_source = _initialize(executor, {"provider": "mock-llm"})
    assert (provider_name, model_name, defaults_source) == ("mock-llm", "default", None)


def test_declared_model_carries_only_at_terminal_default_fallback() -> None:
    executor = PersonaExecutor(
        ProviderRegistry(), declared_provider_models={"ollama": "gemma4:12b"}
    )
    provider_name, model_name, defaults_source = _initialize(executor, {"provider": "ollama"})
    assert (provider_name, model_name, defaults_source) == ("ollama", "gemma4:12b", None)


def test_authored_persona_field_model_wins_over_declared_provider_model() -> None:
    executor = PersonaExecutor(
        ProviderRegistry(), declared_provider_models={"ollama": "gemma4:12b"}
    )
    persona_ir = PersonaIR(
        name="Member",
        version="1.0.0",
        cognition={"model": StringIR(value="authored-model")},
        config={},
    )
    _, model_name, defaults_source = _initialize(executor, {"provider": "ollama"}, persona_ir)
    assert defaults_source is None
    assert model_name == "authored-model"


def test_declared_model_map_ignores_empty_declarations() -> None:
    executor = PersonaExecutor(
        ProviderRegistry(), declared_provider_models={"ollama": ""}
    )
    _, model_name, defaults_source = _initialize(executor, {"provider": "ollama"})
    assert defaults_source is None
    assert model_name == "default"
