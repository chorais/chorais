"""ECOS-E:6 — Reference AI Provider validation suite (real-wired).

Work unit: ECOS-E:6 (Reference AI Providers — Streams A+C). Tranche ECOS-E.
Authority context: Implementation Authority LIMITED (reference provider
implementation only); Architecture Authority NONE. No ADR modification, no
platform modification: this suite validates the accepted baseline and records
evidence, it does not repair observed gaps (R1: validation != redesign).

Real-wired mandate (ECOS-D:5 precedent P-S5): every provider-path test
executes the REAL pipeline — real ``build_runtime_hub()`` hub, real provider
registration through the shipped production Ollama adapter family
(``register_ollama_production_provider`` → ``register_backend`` conformance),
real ``ExecutionContext``/``ProviderContext`` construction
(``build_cli_provider_context``), real ``invoke_provider`` (X.9 gate →
registry capability lookup → request build → ``ProviderExecutionRuntime`` →
backend transport), and real observation writes. No provider-path component
is mocked or stubbed.

Live mandate: DV-4 executes a REAL network invocation against a locally
running Ollama endpoint (``http://localhost:11434``) using a locally
available model (``llama3.1:8b``). When the endpoint is unreachable the live
test skips with an explicit reason (the skip is itself recorded evidence in
the junit artefact); it never fabricates a response. Non-live tests use the
deterministic ``MockProviderAdapter`` or transport-level reachability
failures only — never a mocked provider path.

Evidence pair: tests/results/ECOS/ECOS-E/ECOS-E-6-reference-ai-provider-validation.{log,xml}.

Validation targets (commission DV-1..DV-5):
- DV-1 Discovery: runtime registry discovery surface + declarative bundle
  discovery surface (ensemble loader), including their disjointness.
- DV-2 Admission: ``register_backend`` conformance enforcement; the
  uncertified-registration reality (certification engine unwired).
- DV-3 Selection: deterministic name/priority-based selection; absence of
  capability-conditional or model-profile matching in selection.
- DV-4 Invocation: live Ollama invocation; streaming capability gate;
  fallback chain advance.
- DV-5 Observation: ``context.provider_info`` observation family,
  completion-metadata handoff, real token accounting fields.
"""

from __future__ import annotations

import json
import urllib.request
from typing import Any

import pytest

from chorais.cli.cognition_integration import (
    DEFAULT_PERSONA_REFERENCE,
    build_runtime_hub,
)
from chorais.cli.provider_transport import build_cli_provider_context
from chorais.provider.backend.interface import ProviderBackend, ProviderBackendConformanceError
from chorais.providers.completion_handoff import derive_completion_metadata
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.models import ProviderBackendCapabilities, ProviderRequest, ProviderResponse
from chorais.providers.ollama_llm import OllamaLLMProviderBackend
from chorais.providers.ollama_runtime_transport import (
    build_ollama_provider_backend,
    register_ollama_production_provider,
)
from chorais.runtime.errors import (
    ProviderInvocationRuntimeError,
    ProviderSelectionRuntimeError,
)
from chorais.runtime.provider_runtime import (
    fallback_to_next_provider,
    invoke_provider,
    select_provider,
)

# Live endpoint and model: evidence-driven choices (ECOS-E:1 landscape; the
# Ollama adapter family is the shipped production transport path).
OLLAMA_ENDPOINT = "http://localhost:11434"
LIVE_MODEL = "llama3.1:8b"
UNREACHABLE_ENDPOINT = "http://127.0.0.1:9"

PROVIDER = "ecose6-ollama"
UNREACHABLE_PROVIDER = "ecose6-ollama-unreachable"
MOCK_PROVIDER = "ecose6-mock"
NOSTREAM_PROVIDER = "ecose6-nostream"

LIVE_PROMPT = "Reply with the single token: ECOS-E6-LIVE-OK"
LIVE_MAX_TOKENS = 24

_ollama_live_cache: bool | None = None


def _ollama_reachable() -> bool:
    global _ollama_live_cache
    if _ollama_live_cache is None:
        try:
            with urllib.request.urlopen(f"{OLLAMA_ENDPOINT}/api/tags", timeout=2) as response:
                _ollama_live_cache = response.status == 200
        except Exception:
            _ollama_live_cache = False
    return _ollama_live_cache


def _context(hub: Any, execution_id: str) -> Any:
    return build_cli_provider_context(
        hub,
        execution_id=execution_id,
        actor_reference=DEFAULT_PERSONA_REFERENCE,
        actor_type="persona",
    )


def _request(provider: str, model: str, prompt: str, **extra: Any) -> dict[str, Any]:
    request: dict[str, Any] = {
        "provider": provider,
        "model": model,
        "prompt": prompt,
        "temperature": 0.0,
        "max_tokens": LIVE_MAX_TOKENS,
    }
    request.update(extra)
    return request


class _NoStreamBackend(ProviderBackend):
    """Test-defined backend declaring supports_streaming=False (conformant)."""

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities(
            supports_streaming=False,
            metadata={"provider": NOSTREAM_PROVIDER, "backend_kind": "llm"},
        )

    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text="nostream-ok",
            raw_output={},
            metadata={"provider": NOSTREAM_PROVIDER},
        )


# ---------------------------------------------------------------------------
# DV-1 — Discovery surfaces
# ---------------------------------------------------------------------------


class TestDV1Discovery:
    def test_registry_discovery_surface_projects_real_capabilities(self) -> None:
        hub = build_runtime_hub()
        registered = register_ollama_production_provider(
            hub.providers, PROVIDER, OLLAMA_ENDPOINT,
    identity_version="1.0",)
        assert isinstance(registered, OllamaLLMProviderBackend)
        assert PROVIDER in hub.providers.list_providers()
        assert hub.providers.backend_kind(PROVIDER) == "llm"

        capabilities = hub.providers.get_capabilities(PROVIDER)
        # Capabilities are projected from the adapter (registry.py:344-366),
        # not declared statically: the runtime registry carries the adapter's
        # own declaration.
        assert capabilities.supports_streaming is True
        assert capabilities.metadata["vendor"] == "ollama"
        assert capabilities.metadata["backend_kind"] == "llm"
        # ECOS-E:2 Object Model slot evidence: no protocol-surface, trait, or
        # resource declaration fields exist on the registry capability object.
        capability_fields = {
            "supports_streaming",
            "supports_batch",
            "supported_models",
        }
        assert capability_fields.issubset(set(vars(capabilities)))

    def test_discovery_surfaces_are_disjoint(self) -> None:
        hub = build_runtime_hub()
        register_ollama_production_provider(hub.providers, PROVIDER, OLLAMA_ENDPOINT,
    identity_version="1.0",)

        from ensemble.providers.loader import ProviderBundleLoader

        loader = ProviderBundleLoader()
        loader.load()
        discovered = loader.discover_metadata_files()
        bundle_ids = sorted({path.parent.name for path in discovered})
        # The declarative bundle ecosystem is loadable...
        assert bundle_ids == ["echo_basic", "upper_ops"]
        # ...but is disjoint from the runtime invocation registry: bundle
        # provider ids never appear as runtime-registered providers, and the
        # runtime provider never appears as a bundle.
        for bundle_id in bundle_ids:
            assert bundle_id not in hub.providers.list_providers()
        assert PROVIDER not in bundle_ids


# ---------------------------------------------------------------------------
# DV-2 — Admission
# ---------------------------------------------------------------------------


class TestDV2Admission:
    def test_register_backend_enforces_protocol_conformance(self) -> None:
        hub = build_runtime_hub()
        # Conformant backend is admitted through the conformance-checked path.
        backend = build_ollama_provider_backend(OLLAMA_ENDPOINT)
        hub.providers.register_backend("ecose6-conformant", backend, identity_version="1.0")
        assert "ecose6-conformant" in hub.providers.list_providers()

        # Non-conformant object fails loudly (interface.py:62-68).
        with pytest.raises(ProviderBackendConformanceError):
            hub.providers.register_backend("ecose6-nonconformant", object(), identity_version="1.0")

    def test_admission_does_not_require_certification(self) -> None:
        # The certification engine exists (chorais/providers/certification.py)
        # but is not an admission gate: an uncertified backend is admitted
        # without any certificate artefact. Recorded as evidence, not repaired.
        from chorais.providers.certification import get_certification_engine

        from chorais.providers.certification import ProviderCertificationEngine

        engine = get_certification_engine()  # engine constructible and present
        assert isinstance(engine, ProviderCertificationEngine)

        hub = build_runtime_hub()
        hub.providers.register_backend("ecose6-uncertified", build_ollama_provider_backend(OLLAMA_ENDPOINT), identity_version="1.0")
        assert "ecose6-uncertified" in hub.providers.list_providers()

    def test_register_path_admits_adapter_without_backend_conformance(self) -> None:
        # Two registration paths with different enforcement depth: register()
        # (registry.py:74-96) admits any adapter-shaped object without the
        # backend protocol conformance assert used by register_backend().
        hub = build_runtime_hub()
        adapter = MockProviderAdapter(default_output="admission-evidence")
        hub.providers.register(MOCK_PROVIDER, adapter, identity_version="1.0")
        assert MOCK_PROVIDER in hub.providers.list_providers()


# ---------------------------------------------------------------------------
# DV-3 — Selection
# ---------------------------------------------------------------------------


class TestDV3Selection:
    def test_selection_is_deterministic_name_and_priority_based(self) -> None:
        hub = build_runtime_hub()
        register_ollama_production_provider(hub.providers, PROVIDER, OLLAMA_ENDPOINT,
    identity_version="1.0",)
        hub.providers.register(MOCK_PROVIDER, MockProviderAdapter(default_output="m"), identity_version="1.0")
        context = _context(hub, "exec-ecose6-sel-1")
        context.provider_context.provider_config = {
            "priority": [MOCK_PROVIDER, PROVIDER],
        }

        # Explicit request-level provider wins over configured priority.
        selected = select_provider(context, _request(PROVIDER, LIVE_MODEL, LIVE_PROMPT))
        assert selected == PROVIDER
        assert context.provider_context.active_provider == PROVIDER

        # Without an explicit provider, configured priority order decides
        # (request carries no 'provider' key).
        context.provider_context.active_provider = None
        request_without_provider = _request(MOCK_PROVIDER, LIVE_MODEL, LIVE_PROMPT)
        request_without_provider.pop("provider")
        selected = select_provider(context, request_without_provider)
        assert selected == MOCK_PROVIDER

    def test_selection_does_not_match_capabilities_or_models(self) -> None:
        # Selection accepts a request whose model is outside the adapter's
        # declared supported_models ("llama3.2", "mistral"): selection is
        # name-based, with no model-profile or capability-conditional
        # matching (PR-2 evidence at runtime surface).
        hub = build_runtime_hub()
        register_ollama_production_provider(hub.providers, PROVIDER, OLLAMA_ENDPOINT,
    identity_version="1.0",)
        context = _context(hub, "exec-ecose6-sel-2")
        declared_models = OllamaLLMProviderBackend().capabilities().supported_models
        assert LIVE_MODEL not in declared_models
        selected = select_provider(context, _request(PROVIDER, LIVE_MODEL, LIVE_PROMPT))
        assert selected == PROVIDER

    def test_unknown_provider_fails_loudly(self) -> None:
        hub = build_runtime_hub()
        context = _context(hub, "exec-ecose6-sel-3")
        with pytest.raises(ProviderSelectionRuntimeError, match="not available"):
            select_provider(context, _request("ecose6-absent", "m", LIVE_PROMPT))


# ---------------------------------------------------------------------------
# DV-4 — Invocation (live where the endpoint is reachable)
# ---------------------------------------------------------------------------


@pytest.mark.skipif(
    not _ollama_reachable(),
    reason="Live Ollama endpoint unreachable at http://localhost:11434 "
    "(DV-4 live invocation recorded as INSUFFICIENT EVIDENCE in this run)",
)
class TestDV4LiveInvocation:
    def test_live_invocation_real_ollama_pipeline_and_observation(self) -> None:
        hub = build_runtime_hub()
        register_ollama_production_provider(hub.providers, PROVIDER, OLLAMA_ENDPOINT,
    identity_version="1.0",)
        context = _context(hub, "exec-ecose6-live-1")

        response = invoke_provider(context, PROVIDER, _request(PROVIDER, LIVE_MODEL, LIVE_PROMPT))

        # Real invocation: non-empty output produced by the live model.
        assert isinstance(response.output_text, str) and response.output_text.strip()
        raw = response.raw_output
        assert raw.get("model") == LIVE_MODEL
        assert raw.get("done") is True
        assert raw.get("total_duration", 0) > 0

        # DV-5 observation family written to the execution context.
        assert context.provider_info["provider"] == PROVIDER
        assert context.provider_info["model"] == LIVE_MODEL
        assert context.provider_info["capabilities"]["supports_streaming"] is True
        assert context.provider_info["last_response_metadata"].get("vendor") == "ollama"

        # Completion-metadata handoff (N6) carries real token accounting
        # fields when the payload sources them.
        assert response.metadata.get("completion_budget") == LIVE_MAX_TOKENS
        assert "completion_tokens" in response.metadata or "prompt_eval_count" in response.metadata

        # Capability-declaration divergence (recorded evidence): the invoked
        # live model is outside the adapter's declared supported_models and
        # nothing in the invocation path enforced the declaration.
        declared = OllamaLLMProviderBackend().capabilities().supported_models
        assert LIVE_MODEL not in declared

    def test_streaming_gate_blocks_non_streaming_capability(self) -> None:
        hub = build_runtime_hub()
        hub.providers.register_backend(NOSTREAM_PROVIDER, _NoStreamBackend(), identity_version="1.0")
        context = _context(hub, "exec-ecose6-stream-1")
        with pytest.raises(ProviderInvocationRuntimeError, match="does not support streaming"):
            invoke_provider(
                context,
                NOSTREAM_PROVIDER,
                _request(NOSTREAM_PROVIDER, "any-model", LIVE_PROMPT, stream=True),
            )
        # Streaming gate operates on the registry-projected capability
        # (provider_runtime.py:276-280); the block is observable in the X.9
        # diagnostics-free invocation error path.

    def test_fallback_chain_advances_after_transport_failure(self) -> None:
        hub = build_runtime_hub()
        register_ollama_production_provider(
            hub.providers,
            UNREACHABLE_PROVIDER,
            UNREACHABLE_ENDPOINT,
            timeout_seconds=5.0,
    identity_version="1.0",
)
        hub.providers.register(
            MOCK_PROVIDER, MockProviderAdapter(default_output="fallback-ok"), identity_version="1.0"
        )
        context = _context(hub, "exec-ecose6-fb-1")
        context.provider_context.provider_config = {
            "priority": [UNREACHABLE_PROVIDER],
            "fallbacks": {UNREACHABLE_PROVIDER: [MOCK_PROVIDER]},
        }

        selected = select_provider(
            context, _request(UNREACHABLE_PROVIDER, LIVE_MODEL, LIVE_PROMPT)
        )
        assert selected == UNREACHABLE_PROVIDER

        with pytest.raises(ProviderInvocationRuntimeError):
            invoke_provider(
                context,
                UNREACHABLE_PROVIDER,
                _request(UNREACHABLE_PROVIDER, LIVE_MODEL, LIVE_PROMPT),
            )

        response = fallback_to_next_provider(
            context, _request(UNREACHABLE_PROVIDER, LIVE_MODEL, LIVE_PROMPT)
        )
        assert response.output_text == "fallback-ok"
        assert context.provider_info["provider"] == MOCK_PROVIDER


# ---------------------------------------------------------------------------
# DV-2/DV-3 — Governance invocation gate (X.9)
# ---------------------------------------------------------------------------


class TestAdmissionGovernanceGate:
    def test_admission_blocks_provider_outside_persona_allowlist(self) -> None:
        hub = build_runtime_hub()
        hub.providers.register(MOCK_PROVIDER, MockProviderAdapter(default_output="x"), identity_version="1.0")
        context = _context(hub, "exec-ecose6-admission-1")
        context.metadata["governanceMetadata"] = {
            "governance_schema_version": "chorais-governance:1.0.0",
            "governanceId": "ecose6-gov-1",
            "provider_allowlist": ["some-other-provider"],
        }
        with pytest.raises(ProviderInvocationRuntimeError, match="admission gate blocked"):
            invoke_provider(
                context, MOCK_PROVIDER, _request(MOCK_PROVIDER, "mock-model", LIVE_PROMPT)
            )

    def test_admission_allows_provider_inside_persona_allowlist(self) -> None:
        hub = build_runtime_hub()
        hub.providers.register(
            MOCK_PROVIDER, MockProviderAdapter(default_output="allowlisted"), identity_version="1.0"
        )
        context = _context(hub, "exec-ecose6-admission-2")
        context.metadata["governanceMetadata"] = {
            "governance_schema_version": "chorais-governance:1.0.0",
            "governanceId": "ecose6-gov-2",
            "provider_allowlist": [MOCK_PROVIDER],
        }
        response = invoke_provider(
            context, MOCK_PROVIDER, _request(MOCK_PROVIDER, "mock-model", LIVE_PROMPT)
        )
        assert response.output_text == "allowlisted"