"""Defaults subsystem persona-executor tiers — DM-M2/DM-M3 conformance.

AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-SUBSYSTEM-INTEGRATION-COMMISSION-01.

Guarantees under test (DP-2..DP-9):

1. Budget tier order (M.5.4.F F-1 lineage, DP-4): persona expansion config >
   persona field > defaults.persona.metadata.max_tokens >
   defaults.providers.llm[<provider>].max_tokens > host provider_context
   config > authorised last-resort default. Each defaults tier applies only
   while nothing earlier resolved.
2. Temperature (DP-7): expansion config > persona field (presence-checked, so
   an authored explicit 0.0 wins) > defaults.persona.metadata.temperature >
   0.0.
3. num_ctx carriage (DP-3): defaults-only, additive keys present ONLY when a
   defaults tier supplied a value; sources attributed; invalid values fail
   loudly. Without num_ctx the built ProviderRequest parameters are
   byte-identical to the accepted contract.
4. Allow-list enforcement (DP-9): a defaults-configured provider with
   allowed_models refuses a resolved final model outside the list — loudly,
   fail-closed, no silent bypass.
5. Additive attribution (DP-8): ``defaults_model_applied`` appears ONLY when
   a defaults tier supplied the resolved model; absence keeps the existing
   attribution payload byte-identical.
6. Ollama adapter (DM-M3): num_ctx rides the ollama Options map additively;
   absent num_ctx leaves the wire payload byte-identical; invalid values fail
   closed before any transport call.

All tests use injectable constructor kwargs — the global defaults singleton
is never touched.
"""

from __future__ import annotations

from copy import deepcopy
from typing import Any

import pytest

from chord.ir.types import NumberIR, PersonaIR, StringIR
from chorais.providers.models import ProviderRequest, ProviderSignal
from chorais.providers.ollama_llm import OllamaLLMProviderBackend
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.delegated_provider import DEFAULT_COMPLETION_BUDGET
from chorais.runtime.errors import PersonaExecutionError
from chorais.runtime.persona_executor import PersonaExecutor


# ---------------------------------------------------------------------------
# Harness
# ---------------------------------------------------------------------------


def _persona_ir(**fields: Any) -> PersonaIR:
    return PersonaIR(
        name="Member", version="1.0.0", cognition=dict(fields), config={}
    )


def _executor(
    runtime_defaults: dict[str, Any] | None = None,
    *,
    declared_provider_models: dict[str, str] | None = None,
) -> PersonaExecutor:
    return PersonaExecutor(
        ProviderRegistry(),
        declared_provider_models=declared_provider_models,
        runtime_defaults=runtime_defaults,
    )


def _initialize(
    executor: PersonaExecutor,
    context: Any,
    persona_ir: PersonaIR | None = None,
) -> tuple[str, str, str | None]:
    logs: list[str] = []
    return executor._initialize_context(
        persona_ir or _persona_ir(),
        context,
        logs,
    )


def _budget(
    executor: PersonaExecutor,
    *,
    expansion_config: dict[str, Any] | None = None,
    fields: dict[str, Any] | None = None,
    context: Any = None,
    provider_name: str | None = None,
) -> tuple[int, str]:
    return executor._resolve_completion_budget(
        fields or {},
        expansion_config or {},
        context if context is not None else {},
        provider_name=provider_name,
    )


def _provider_context_budget(budget: int) -> Any:
    class _Cfg:
        provider_config = {"max_tokens": budget}

    class _Ctx:
        provider_context = _Cfg()

    return _Ctx()


# ---------------------------------------------------------------------------
# 1. Completion budget tier order (DP-4)
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("kwargs", "expected"),
    [
        pytest.param(
            {"expansion_config": {"max_tokens": 100}},
            (100, "persona_expansion_config"),
            id="expansion_config",
        ),
        pytest.param(
            {"fields": {"max_tokens": NumberIR(value=200)}},
            (200, "persona_field"),
            id="persona_field",
        ),
        pytest.param(
            {
                "runtime_defaults": {
                    "persona_metadata": {"max_tokens": 4096},
                }
            },
            (4096, "defaults_persona_metadata"),
            id="defaults_persona_metadata",
        ),
        pytest.param(
            {
                "runtime_defaults": {
                    "llm_providers": {"ollama": {"max_tokens": 8192}},
                },
                "provider_name": "ollama",
            },
            (8192, "defaults_llm_providers:ollama"),
            id="defaults_llm_providers",
        ),
        pytest.param(
            {"context": _provider_context_budget(300)},
            (300, "provider_context_config"),
            id="provider_context_config",
        ),
        pytest.param({}, (DEFAULT_COMPLETION_BUDGET, "default"), id="default"),
    ],
)
def test_budget_tier_order_all_six_sources(kwargs: dict, expected: tuple) -> None:
    runtime_defaults = kwargs.pop("runtime_defaults", None)
    executor = _executor(runtime_defaults)
    assert _budget(executor, **kwargs) == expected


def test_budget_defaults_tiers_apply_only_when_nothing_earlier_resolved() -> None:
    executor = _executor(
        {
            "persona_metadata": {"max_tokens": 4096},
            "llm_providers": {"ollama": {"max_tokens": 8192}},
        }
    )
    # Expansion config beats persona field, defaults tiers and host config.
    assert _budget(executor, expansion_config={"max_tokens": 7}) == (
        7,
        "persona_expansion_config",
    )
    # Persona field beats both defaults tiers and host config.
    assert _budget(executor, fields={"max_tokens": NumberIR(value=11)}) == (
        11,
        "persona_field",
    )
    # persona_metadata tier beats the per-provider tier.
    assert _budget(executor, provider_name="ollama") == (
        4096,
        "defaults_persona_metadata",
    )
    # Without persona_metadata, the per-provider tier applies.
    executor = _executor({"llm_providers": {"ollama": {"max_tokens": 8192}}})
    assert _budget(executor, provider_name="ollama") == (
        8192,
        "defaults_llm_providers:ollama",
    )
    # Defaults never apply for a provider with no providers-block entry.
    assert _budget(executor, provider_name="other") == (DEFAULT_COMPLETION_BUDGET, "default")


def test_budget_invalid_defaults_fail_loudly_m_s9() -> None:
    executor = _executor({"persona_metadata": {"max_tokens": "abc"}})
    with pytest.raises(ValueError, match="invalid completion budget"):
        _budget(executor)
    executor = _executor({"persona_metadata": {"max_tokens": 0}})
    with pytest.raises(ValueError, match="positive integer"):
        _budget(executor)


# ---------------------------------------------------------------------------
# 2. Temperature resolution (DP-7)
# ---------------------------------------------------------------------------


def _temperature(
    executor: PersonaExecutor,
    *,
    expansion_config: dict[str, Any] | None = None,
    fields: dict[str, Any] | None = None,
    provider_name: str = "ollama",
) -> Any:
    payload = executor._normalize_request(
        _persona_ir(**(fields or {})),
        "hello",
        [],
        {"provider": provider_name, **(expansion_config or {})},
        provider_name=provider_name,
    )
    return payload["provider_config"]["temperature"]


def test_temperature_absent_persona_field_unlocks_defaults_tier() -> None:
    executor = _executor({"persona_metadata": {"temperature": 0.2}})
    assert _temperature(executor) == 0.2


def test_temperature_explicit_authored_zero_wins_over_defaults() -> None:
    executor = _executor({"persona_metadata": {"temperature": 0.2}})
    # Presence-checked persona-field tier: an authored explicit 0.0 is NOT
    # overridden by the defaults tier.
    assert _temperature(executor, fields={"temperature": NumberIR(value=0.0)}) == 0.0


def test_temperature_defaults_absent_falls_back_to_zero() -> None:
    executor = _executor({"persona_metadata": {"model": "gemma4:12b"}})
    assert _temperature(executor) == 0.0


def test_temperature_persona_field_non_zero_wins_over_defaults() -> None:
    executor = _executor({"persona_metadata": {"temperature": 0.2}})
    assert _temperature(executor, fields={"temperature": NumberIR(value=0.9)}) == 0.9


# ---------------------------------------------------------------------------
# 3. num_ctx carriage (DP-3)
# ---------------------------------------------------------------------------


def _payload_config(
    executor: PersonaExecutor,
    provider_name: str = "ollama",
) -> dict[str, Any]:
    payload = executor._normalize_request(
        _persona_ir(), "hello", [], {"provider": provider_name},
        provider_name=provider_name,
    )
    return payload["provider_config"]


def test_num_ctx_persona_metadata_source() -> None:
    executor = _executor({"persona_metadata": {"num_ctx": 8192}})
    cfg = _payload_config(executor)
    assert cfg["num_ctx"] == 8192
    assert cfg["num_ctx_source"] == "defaults_persona_metadata"


def test_num_ctx_llm_providers_source() -> None:
    executor = _executor({"llm_providers": {"ollama": {"num_ctx": 4096}}})
    cfg = _payload_config(executor)
    assert cfg["num_ctx"] == 4096
    assert cfg["num_ctx_source"] == "defaults_llm_providers:ollama"


def test_num_ctx_persona_metadata_wins_over_provider_tier() -> None:
    executor = _executor(
        {
            "persona_metadata": {"num_ctx": 8192},
            "llm_providers": {"ollama": {"num_ctx": 4096}},
        }
    )
    cfg = _payload_config(executor)
    assert cfg["num_ctx"] == 8192
    assert cfg["num_ctx_source"] == "defaults_persona_metadata"


def test_num_ctx_absent_leaves_provider_config_untouched() -> None:
    executor = _executor({"persona_metadata": {"model": "gemma4:12b"}})
    cfg = _payload_config(executor)
    assert "num_ctx" not in cfg
    assert "num_ctx_source" not in cfg


def test_num_ctx_invalid_fails_loudly() -> None:
    executor = _executor({"persona_metadata": {"num_ctx": "abc"}})
    with pytest.raises(ValueError, match="invalid num_ctx"):
        _payload_config(executor)
    executor = _executor({"persona_metadata": {"num_ctx": 0}})
    with pytest.raises(ValueError, match="positive integer"):
        _payload_config(executor)


def test_wire_parameters_byte_identical_without_num_ctx() -> None:
    """Without a defaults num_ctx, the built ProviderRequest parameters are
    byte-identical to the accepted contract — no invented keys."""
    base_executor = _executor(None)
    empty_defaults_executor = _executor({})
    for executor in (base_executor, empty_defaults_executor):
        payload = executor._normalize_request(
            _persona_ir(), "hello", [], {"provider": "ollama"},
            provider_name="ollama",
        )
        request = executor._to_provider_request("ollama", "gemma4:12b", payload)
        assert request.parameters == {"temperature": 0.0, "max_tokens": 1024}


def test_wire_parameters_carry_num_ctx_when_defaults_supply_it() -> None:
    executor = _executor({"persona_metadata": {"num_ctx": 8192}})
    payload = executor._normalize_request(
        _persona_ir(), "hello", [], {"provider": "ollama"}, provider_name="ollama"
    )
    request = executor._to_provider_request("ollama", "gemma4:12b", payload)
    assert request.parameters["num_ctx"] == 8192
    assert request.parameters["max_tokens"] == 1024


def test_empty_runtime_defaults_byte_identical_request() -> None:
    """An empty runtime_defaults mapping leaves the dispatched request
    identical to the no-defaults constructor state."""
    payload = _executor({})._normalize_request(
        _persona_ir(), "hello", [], {"provider": "ollama"}, provider_name="ollama"
    )
    baseline = _executor(None)._to_provider_request("ollama", "gemma4:12b", deepcopy(payload))
    empty = _executor({})._to_provider_request("ollama", "gemma4:12b", deepcopy(payload))
    assert empty.parameters == baseline.parameters
    assert empty.signal.text == baseline.signal.text
    assert empty.metadata == baseline.metadata


# ---------------------------------------------------------------------------
# 4. Allow-list enforcement (DP-9, fail-closed)
# ---------------------------------------------------------------------------


def test_allow_list_refuses_terminal_default_model() -> None:
    executor = _executor({"llm_providers": {"ollama": {"allowed_models": ["gemma4:12b"]}}})
    with pytest.raises(PersonaExecutionError, match="outside the allow-list"):
        _initialize(executor, {"provider": "ollama"})


def test_allow_list_refuses_out_of_list_resolved_model() -> None:
    executor = _executor(
        {
            "persona_metadata": {"model": "unauthorised-model"},
            "llm_providers": {"ollama": {"allowed_models": ["gemma4:12b"]}},
        }
    )
    with pytest.raises(PersonaExecutionError, match="unauthorised-model"):
        _initialize(executor, {"provider": "ollama"})


def test_allow_list_admits_listed_declared_model() -> None:
    executor = _executor(
        {"llm_providers": {"ollama": {"allowed_models": ["gemma4:12b"]}}},
        declared_provider_models={"ollama": "gemma4:12b"},
    )
    provider_name, model_name, source = _initialize(executor, {"provider": "ollama"})
    assert (provider_name, model_name, source) == ("ollama", "gemma4:12b", None)


def test_allow_list_admits_listed_defaults_model() -> None:
    executor = _executor(
        {
            "persona_metadata": {"model": "gemma4:12b"},
            "llm_providers": {"ollama": {"allowed_models": ["gemma4:12b"]}},
        }
    )
    provider_name, model_name, source = _initialize(executor, {"provider": "ollama"})
    assert (provider_name, model_name, source) == (
        "ollama",
        "gemma4:12b",
        "defaults_persona_metadata",
    )


def test_allow_list_absent_leaves_resolution_untouched() -> None:
    executor = _executor({"llm_providers": {"ollama": {"max_tokens": 8192}}})
    provider_name, model_name, source = _initialize(executor, {"provider": "ollama"})
    assert (provider_name, model_name, source) == ("ollama", "default", None)


# ---------------------------------------------------------------------------
# 5. Model tier order (DP-2) — defaults only at the terminal fallback
# ---------------------------------------------------------------------------


def test_defaults_model_applies_only_at_terminal_default_fallback() -> None:
    executor = _executor({"persona_metadata": {"model": "gemma4:12b"}})
    # Authored persona-field model wins over the defaults tier.
    _, model_name, source = _initialize(
        executor,
        {"provider": "ollama"},
        _persona_ir(model=StringIR(value="authored-model")),
    )
    assert (model_name, source) == ("authored-model", None)


def test_defaults_model_tier_after_declared_model_tier() -> None:
    executor = _executor(
        {"persona_metadata": {"model": "defaults-model"}},
        declared_provider_models={"ollama": "declared-model"},
    )
    _, model_name, source = _initialize(executor, {"provider": "ollama"})
    assert (model_name, source) == ("declared-model", None)


def test_defaults_model_applies_when_nothing_earlier_resolved() -> None:
    executor = _executor({"persona_metadata": {"model": "gemma4:12b"}})
    _, model_name, source = _initialize(executor, {"provider": "ollama"})
    assert (model_name, source) == ("gemma4:12b", "defaults_persona_metadata")


# ---------------------------------------------------------------------------
# 6. Additive attribution (DP-8) — full execute() path
# ---------------------------------------------------------------------------


def _execute_with_defaults(
    runtime_defaults: dict[str, Any] | None, monkeypatch: pytest.MonkeyPatch
) -> dict[str, Any]:
    registry = ProviderRegistry()
    registry.register("ollama", object(), identity_version="1.0")
    executor = PersonaExecutor(registry, runtime_defaults=runtime_defaults)
    monkeypatch.setattr(
        "chorais.runtime.persona_executor.invoke_provider_backend",
        lambda adapter, request, context, strict_response=False: {
            "output": "ok",
            "provider_metadata": {"provider": "ollama", "model": "gemma4:12b"},
        },
    )
    monkeypatch.setattr(
        "chorais.runtime.persona_executor.memory_retrieve", lambda *a, **kw: []
    )
    monkeypatch.setattr(
        "chorais.runtime.persona_executor.memory_writeback", lambda *a, **kw: None
    )
    result = executor.execute(_persona_ir(), "hello", {"provider": "ollama"})
    return result.provider_metadata


def test_defaults_model_attribution_present_when_defaults_applied(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    metadata = _execute_with_defaults(
        {
            "persona_metadata": {"model": "gemma4:12b"},
            "llm_providers": {"ollama": {"allowed_models": ["gemma4:12b"]}},
        },
        monkeypatch,
    )
    attribution = metadata["model_attribution"]
    assert attribution["request_resolved_model"] == "gemma4:12b"
    assert attribution["defaults_model_applied"] == {
        "source": "defaults_persona_metadata"
    }


def test_defaults_model_attribution_absent_without_defaults(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    metadata = _execute_with_defaults(
        {
            "llm_providers": {"ollama": {"max_tokens": 8192}},
            "persona_metadata": {"temperature": 0.2},
        },
        monkeypatch,
    )
    attribution = metadata["model_attribution"]
    assert "defaults_model_applied" not in attribution
    assert attribution["request_resolved_model"] == "default"


# ---------------------------------------------------------------------------
# 7. Ollama adapter num_ctx carriage (DM-M3)
# ---------------------------------------------------------------------------


class _CaptureTransport:
    def __init__(self) -> None:
        self.payloads: list[dict[str, Any]] = []

    def __call__(self, payload: dict[str, Any]) -> dict[str, Any]:
        self.payloads.append(payload)
        return {"response": "ok", "model": payload.get("model")}


def _ollama_request(parameters: dict[str, Any]) -> ProviderRequest:
    return ProviderRequest(
        provider_name="ollama",
        model_name="gemma4:12b",
        signal=ProviderSignal(text="hello", metadata={}, source="user"),
        parameters=parameters,
        metadata={},
    )


def test_ollama_wire_payload_byte_identical_without_num_ctx() -> None:
    transport = _CaptureTransport()
    backend = OllamaLLMProviderBackend(transport=transport)
    backend.invoke(_ollama_request({"temperature": 0.2, "max_tokens": 4096}))
    assert transport.payloads == [
        {
            "model": "gemma4:12b",
            "prompt": "hello",
            "stream": False,
            "options": {"temperature": 0.2, "num_predict": 4096},
        }
    ]


def test_ollama_wire_payload_carries_num_ctx_in_options() -> None:
    transport = _CaptureTransport()
    backend = OllamaLLMProviderBackend(transport=transport)
    backend.invoke(
        _ollama_request({"temperature": 0.2, "max_tokens": 4096, "num_ctx": 8192})
    )
    assert transport.payloads[0]["options"]["num_ctx"] == 8192
    assert transport.payloads[0]["options"]["num_predict"] == 4096


def test_ollama_num_ctx_invalid_fails_closed_before_transport() -> None:
    from chorais.runtime.errors import TypedProviderError

    transport = _CaptureTransport()
    backend = OllamaLLMProviderBackend(transport=transport)
    with pytest.raises(TypedProviderError, match="must be an integer"):
        backend.invoke(_ollama_request({"num_ctx": "abc"}))
    with pytest.raises(TypedProviderError, match="must be a positive integer"):
        backend.invoke(_ollama_request({"num_ctx": 0}))
    assert transport.payloads == []
