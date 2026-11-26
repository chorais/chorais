"""ECOS-E FC-003B — Provider Configuration Consumption Implementation suite.

Work unit: ECOS-E-FC-003B (Provider Configuration Consumption Implementation).
Tranche ECOS-E. Origin: ECOS-E-FC-003A authority disposition — the
configuration gap is *wiring*, not missing baseline capability (G-1 admission
validation hop; G-2 hydration→runtime consumption hop).

Scope validated here (wiring only; no architecture, ADR, Chord grammar,
manifest-schema, or scenario modification):
- G-1: provider- and memory-registry admission validation of declared
  ``configuration_requirements`` (Required Present / Required Missing /
  Unknown Values / Admission Outcome), through the existing registration
  seam and recorded as a redacted ``configuration_admission`` metadata
  domain (key names and status only, never values).
- G-2 (AI): hydration→runtime consumption — chord-authored provider values
  hydrate into ``RuntimeProviderInstance.config``, cross into the execution
  pipeline as canonical declarations, and are consumed by the real provider
  invocation path (X.9 gate → request build → ProviderExecutionRuntime →
  backend transport).
- G-2 (Memory): the same consumption path for a durable SQLite memory
  provider through ``memory_retrieve``.
- I-1: per-key configuration provenance (``configuration_provenance``)
  recording value origin — key names only, never values.

Real-path mandate (ECOS-E:6 precedent): the AI-side runtime-consumption test
executes the real pipeline — real hub, real production Ollama adapter family
registration, real hydration, real ``invoke_provider``. Only the network
boundary is replaced with a deterministic recording poster (transport seam).
"""

from __future__ import annotations

import json
import tempfile
from datetime import datetime, timezone
from types import SimpleNamespace
from typing import Any

import pytest

from chorais.cli.cognition_integration import build_runtime_hub
from chorais.memory.backends.sqlite_memory import SQLiteMemoryBackend
from chorais.memory.registry import MemoryCapabilities, MemoryMetadataError
from chorais.memory.runtime import MemoryRetrievalError, memory_retrieve
from chorais.providers.ollama_runtime_transport import register_ollama_production_provider
from chorais.providers.registry import ProviderMetadataError
from chorais.registry.base_registry import parse_configuration_requirements
from chorais.runtime.context import (
    ExecutionContextError,
    ProviderContext,
    declaration_config_for,
)
from chorais.runtime.hydration import (
    RuntimeHydrationLayer,
    provider_declarations_from_runtime_scena,
)
from chorais.runtime.provider_runtime import _build_provider_request
from chorais.runtime.provider_runtime import invoke_provider
from chorais.runtime.scena_executor import ScenaExecutor

OLLAMA_ENDPOINT = "http://localhost:11434"
PROVIDER = "fc003b-ollama"

SCENA_CHORD = """
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > Flow@1.0 {
  run { chorus: Suite@1.0 }
  providers {
    svc: { provider: "fc003b-ollama", max_tokens: 77 }
  }
  stage Start {}
  stage End {}
}
"""


class _ConfiguredBackend:
    """Deterministic reference-family backend with public configuration attrs."""

    def __init__(self, *, base_url: str | None = None, model: str | None = None) -> None:
        self.base_url = base_url
        self.model = model

    def capabilities(self) -> Any:
        from chorais.providers.models import ProviderBackendCapabilities

        return ProviderBackendCapabilities()

    def invoke(self, request: Any) -> Any:
        from chorais.providers.models import ProviderResponse

        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name,
            output_text="configured-ok",
            raw_output={},
            metadata={},
        )


class _ChorusRegistryStub:
    def get_chorus(self, key: str) -> dict[str, Any]:
        return {}


def _request_context(provider_context: ProviderContext) -> SimpleNamespace:
    """Minimal ExecutionContext-shaped stand-in for request-build unit tests."""
    return SimpleNamespace(
        provider_context=provider_context,
        request_id="fc003b-request",
        persona_id=None,
        cluster_id=None,
    )


def _provider_metadata(**overrides: Any) -> dict[str, Any]:
    metadata: dict[str, Any] = {
        "security_contract": {"trust_level": "low"},
        "governance_contract": {"risk_class": "low", "impact_class": "low"},
        "version_contract": {"version": "1.0.0"},
        "provenance_contract": {"source": "fc003b-test"},
        "federation_contract": {"scope": "local"},
    }
    metadata.update(overrides)
    return metadata


def _entry_metadata(registry: Any, name: str) -> dict[str, Any]:
    return dict(registry.get_entry(name).metadata_extensions)


def _sqlite_backend(path: str) -> SQLiteMemoryBackend:
    return SQLiteMemoryBackend(path)


def _write_entries(backend: SQLiteMemoryBackend, count: int) -> None:
    from chorais.memory.models import MemoryEntry

    for index in range(count):
        backend.write(
            MemoryEntry(
                id=f"entry-{index}",
                text=f"fc003b memory entry {index}",
                source="fc003b-test",
                timestamp=datetime.now(timezone.utc),
                metadata={},
            )
        )


def _memory_persona() -> SimpleNamespace:
    return SimpleNamespace(name="Analyst", version="1.0.0", cognition={}, config={})


# ---------------------------------------------------------------------------
# G-1 — Provider admission validation
# ---------------------------------------------------------------------------


class TestG1ProviderAdmission:
    def test_required_configuration_missing_rejects_registration(self) -> None:
        hub = build_runtime_hub()
        with pytest.raises(ProviderMetadataError, match="missing required values: base_url"):
            hub.providers.register_backend(
                "fc003b-incomplete",
                _ConfiguredBackend(base_url=None),
                metadata_extensions=_provider_metadata(
                    configuration_requirements={"required": ["base_url"], "optional": ["model"]},
                ),
             identity_version="1.0")
        assert "fc003b-incomplete" not in hub.providers.list_providers()

    def test_required_configuration_present_admits_with_redacted_outcome(self) -> None:
        hub = build_runtime_hub()
        hub.providers.register_backend(
            "fc003b-configured",
            _ConfiguredBackend(base_url="http://localhost:9/v1", model="demo"),
            metadata_extensions=_provider_metadata(
                configuration_requirements={"required": ["base_url"], "optional": ["model"]},
            ),
         identity_version="1.0")
        admission = _entry_metadata(hub.providers, "fc003b-configured")["configuration_admission"]
        assert admission["status"] == "admitted"
        assert admission["required_declared"] == ["base_url"]
        assert admission["required_satisfied"] == ["base_url"]
        assert admission["optional_declared"] == ["model"]
        assert admission["missing_required"] == []
        assert admission["undeclared_values"] == []
        # I-1: key names and status only — the committed entry never carries
        # configuration values.
        assert admission["redacted"] is True
        assert "http://localhost:9/v1" not in json.dumps(admission)
        # The declared requirements themselves ride the entry as declaration
        # content.
        requirements = _entry_metadata(hub.providers, "fc003b-configured")[
            "configuration_requirements"
        ]
        assert requirements["required"] == ["base_url"]

    def test_undeclared_supplied_values_warn_without_rejecting(self) -> None:
        hub = build_runtime_hub()
        backend = _ConfiguredBackend(base_url="http://localhost:9/v1")
        backend.extra_undeclared = "supplied-but-not-declared"
        hub.providers.register_backend(
            "fc003b-undeclared",
            backend,
            metadata_extensions=_provider_metadata(
                configuration_requirements={
                    "required": ["base_url"],
                    "optional": ["model"],
                },
            ),
         identity_version="1.0")
        admission = _entry_metadata(hub.providers, "fc003b-undeclared")["configuration_admission"]
        assert admission["status"] == "admitted_with_warnings"
        assert admission["undeclared_values"] == ["extra_undeclared"]
        warning_codes = [d.code for d in hub.providers.boundary_diagnostics]
        assert "X7402" in warning_codes

    def test_malformed_requirements_fail_loudly(self) -> None:
        with pytest.raises(ProviderMetadataError, match="unsupported keys"):
            parse_configuration_requirements({"secret": ["x"]}, error_factory=ProviderMetadataError)
        with pytest.raises(ProviderMetadataError, match="non-empty strings"):
            parse_configuration_requirements(
                {"required": ["ok", ""]}, error_factory=ProviderMetadataError
            )
        with pytest.raises(ProviderMetadataError, match="duplicate"):
            parse_configuration_requirements(
                {"required": ["a", "a"]}, error_factory=ProviderMetadataError
            )
        with pytest.raises(ProviderMetadataError, match="must be a mapping"):
            parse_configuration_requirements(["a"], error_factory=ProviderMetadataError)

    def test_registration_without_requirements_is_unchanged(self) -> None:
        hub = build_runtime_hub()
        hub.providers.register_backend(
            "fc003b-plain",
            _ConfiguredBackend(base_url="http://localhost:9/v1"),
            metadata_extensions=_provider_metadata(),
         identity_version="1.0")
        entry = _entry_metadata(hub.providers, "fc003b-plain")
        assert "configuration_admission" not in entry
        assert "configuration_requirements" not in entry


# ---------------------------------------------------------------------------
# G-1 — Memory admission validation
# ---------------------------------------------------------------------------


class TestG1MemoryAdmission:
    def test_required_db_path_satisfied_through_private_attribute(self) -> None:
        hub = build_runtime_hub()
        with tempfile.NamedTemporaryFile(suffix=".db") as tmp:
            hub.memory.register_durable_backend(
                "fc003b-sqlite-admitted",
                _sqlite_backend(tmp.name),
                capabilities=MemoryCapabilities(supports_persistence=True),
                metadata_extensions={
                    "security_contract": {"trust_level": "low"},
                    "configuration_requirements": {"required": ["db_path"]},
                },
             identity_version="1.0")
        admission = _entry_metadata(hub.memory, "fc003b-sqlite-admitted")["configuration_admission"]
        assert admission["status"] == "admitted"
        assert admission["required_satisfied"] == ["db_path"]
        assert admission["redacted"] is True

    def test_required_db_path_missing_rejects_registration(self) -> None:
        hub = build_runtime_hub()
        with pytest.raises(MemoryMetadataError, match="missing required values: db_path"):
            hub.memory.register_durable_backend(
                "fc003b-sqlite-incomplete",
                _sqlite_backend(""),
                metadata_extensions={
                    "security_contract": {"trust_level": "low"},
                    "configuration_requirements": {"required": ["db_path"]},
                },
             identity_version="1.0")
        assert "fc003b-sqlite-incomplete" not in hub.memory.list_backends()


# ---------------------------------------------------------------------------
# G-2 — AI: hydration → runtime consumption (real pipeline, seam transport)
# ---------------------------------------------------------------------------


class TestG2AIConfigurationConsumption:
    def _hydrate_declarations(self, hub: Any) -> tuple[Any, dict[str, dict[str, Any]]]:
        from chord.ir.builder import IRBuilder
        from chord.ir.effective_builder import EffectiveIRBuilder
        from chord.parser.ast import parse_chord_text

        ast = parse_chord_text(SCENA_CHORD, filename="fc003b.chord")
        file_ir = IRBuilder().build_file_ir(ast)
        scena_ir = file_ir.scenas["Flow@1.0"]
        effective = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena_ir, _ChorusRegistryStub()
        )
        scena = RuntimeHydrationLayer().hydrate(effective, hub)
        return scena, provider_declarations_from_runtime_scena(scena)

    def test_declaration_values_flow_hydration_to_provider_wire(self) -> None:
        hub = build_runtime_hub()
        payloads: list[dict[str, Any]] = []

        def _recording_poster(payload: dict[str, Any]) -> dict[str, Any]:
            payloads.append(payload)
            return {"response": "fc003b-ok", "done": True}

        register_ollama_production_provider(
            hub.providers, PROVIDER, OLLAMA_ENDPOINT, poster=_recording_poster,
    identity_version="1.0",)

        scena, declarations = self._hydrate_declarations(hub)

        # Hydration hop: the chord-authored value hydrates into the runtime
        # provider instance and the canonical declaration form.
        assert dict(scena.providers["svc"].config) == {"max_tokens": 77}
        assert scena.providers["svc"].provider_name == PROVIDER
        assert declarations == {
            "svc": {"provider": PROVIDER, "config": {"max_tokens": 77}}
        }
        provider_logs = [entry for entry in scena.hydration_logs if entry.step == "provider"]
        assert any(entry.resolved_object == PROVIDER for entry in provider_logs)

        # Runtime hop: declarations cross into the execution pipeline through
        # the accepted initial-context structures and are consumed by the real
        # invocation path down to the transport payload.
        executor = ScenaExecutor(hub)
        context = executor._coerce_context({"provider_declarations": declarations})
        response = invoke_provider(
            context,
            PROVIDER,
            {"provider": PROVIDER, "model": "llama3.2", "prompt": "FC003B"},
        )
        assert response.output_text == "fc003b-ok"
        assert payloads, "provider transport was never invoked"
        # The declared max_tokens (77) reached the wire as options.num_predict,
        # overriding the invocation default (512).
        assert payloads[-1]["options"]["num_predict"] == 77

    def test_hydration_is_deterministic(self) -> None:
        hub = build_runtime_hub()

        def _poster(payload: dict[str, Any]) -> dict[str, Any]:
            return {"response": "fc003b-ok"}

        register_ollama_production_provider(
            hub.providers, PROVIDER, OLLAMA_ENDPOINT, poster=_poster,
    identity_version="1.0",)
        _, declarations_a = self._hydrate_declarations(hub)
        _, declarations_b = self._hydrate_declarations(hub)
        assert declarations_a == declarations_b

    def test_provenance_records_origins_keys_only(self) -> None:
        provider_context = ProviderContext(
            provider_registry={},
            provider_config={"context_key": "context-value"},
            provider_declarations={
                "svc": {
                    "provider": PROVIDER,
                    "config": {
                        "max_tokens": 77,
                        "api_key": "sk-never-record-this-value",
                    },
                }
            },
        )
        context = _request_context(provider_context)
        request = _build_provider_request(
            context,
            PROVIDER,
            {
                "model": "llama3.2",
                "prompt": "FC003B",
                "provider_config": {"request_key": "request-value"},
            },
        )
        provenance = request.metadata["configuration_provenance"]
        assert provenance == {
            "context_key": "context",
            "max_tokens": "declaration:svc",
            "api_key": "declaration:svc",
            "request_key": "request",
        }
        # I-1: key names only — no configuration value is ever recorded.
        assert "sk-never-record-this-value" not in json.dumps(dict(request.metadata))

    def test_precedence_request_over_declaration_over_context(self) -> None:
        provider_context = ProviderContext(
            provider_registry={},
            provider_config={"temperature": 0.1, "max_tokens": 11},
            provider_declarations={
                "svc": {
                    "provider": PROVIDER,
                    "config": {"temperature": 0.4, "max_tokens": 77},
                }
            },
        )
        context = _request_context(provider_context)
        request = _build_provider_request(
            context,
            PROVIDER,
            {
                "model": "llama3.2",
                "prompt": "FC003B",
                "provider_config": {"temperature": 0.9},
            },
        )
        assert request.parameters["temperature"] == 0.9
        assert request.parameters["max_tokens"] == 77

    def test_requests_without_declarations_are_unchanged(self) -> None:
        provider_context = ProviderContext(
            provider_registry={},
            provider_config={"temperature": 0.1},
        )
        context = _request_context(provider_context)
        request = _build_provider_request(
            context, PROVIDER, {"model": "m", "prompt": "p", "provider_config": {}}
        )
        assert "configuration_provenance" not in request.metadata
        assert request.parameters["temperature"] == 0.1

    def test_malformed_declarations_fail_loudly_at_context_coercion(self) -> None:
        hub = build_runtime_hub()
        executor = ScenaExecutor(hub)
        with pytest.raises(ExecutionContextError, match="provider"):
            executor._coerce_context(
                {"provider_declarations": {"svc": {"provider": ""}}}
            )
        with pytest.raises(ExecutionContextError, match="must be a mapping"):
            executor._coerce_context({"provider_declarations": ["svc"]})

    def test_declaration_config_for_is_deterministic_across_aliases(self) -> None:
        declarations = {
            "b_second": {"provider": PROVIDER, "config": {"top_k": 2}},
            "a_first": {"provider": PROVIDER, "config": {"top_k": 1, "filters": {"s": 1}}},
            "other": {"provider": "other-backend", "config": {"top_k": 9}},
        }
        assert declaration_config_for(declarations, PROVIDER) == {
            "top_k": 2,
            "filters": {"s": 1},
        }
        assert declaration_config_for(declarations, "other-backend") == {"top_k": 9}
        assert declaration_config_for(declarations, "absent") == {}


# ---------------------------------------------------------------------------
# G-2 — Memory: hydration → runtime consumption (durable SQLite provider)
# ---------------------------------------------------------------------------


class TestG2MemoryConfigurationConsumption:
    def test_memory_declaration_values_consumed_at_runtime(self) -> None:
        hub = build_runtime_hub()
        with tempfile.NamedTemporaryFile(suffix=".db") as tmp:
            backend = _sqlite_backend(tmp.name)
            _write_entries(backend, 3)
            hub.memory.register_durable_backend(
                "fc003b-sqlite",
                backend,
                capabilities=MemoryCapabilities(supports_persistence=True),
                # Contract shapes accepted by the hub's registry-entry-resolution
                # evaluator gates (hub.py synthesises these defaults; provenance
                # source_type must be a default-trusted source).
                metadata_extensions={
                    "security_contract": {"trust_level": "trusted", "posture": "default"},
                    "provenance_contract": {
                        "source_type": "workspace",
                        "source_id": "fc003b-sqlite",
                        "trust_level": "trusted",
                    },
                    "configuration_requirements": {"required": ["db_path"]},
                },
             identity_version="1.0")

            executor = ScenaExecutor(hub)
            context = executor._coerce_context(
                {
                    "memory_backend": "fc003b-sqlite",
                    "memory_declarations": {
                        "journal": {
                            "provider": "fc003b-sqlite",
                            "config": {"top_k": 1},
                        }
                    },
                }
            )
            logs: list[str] = []
            context.log = lambda **kwargs: logs.append(str(kwargs.get("message", "")))

            entries = memory_retrieve(_memory_persona(), context)
            # Declaration config (top_k=1) was consumed by the durable memory
            # provider at runtime: one entry retrieved from three stored.
            assert len(entries) == 1
            # I-1: provenance records the declaration origin and key names
            # only — never the configuration values.
            consumption_logs = [
                line for line in logs if "config_source=declaration:journal" in line
            ]
            assert consumption_logs
            assert "keys=['top_k']" in consumption_logs[0]

            # Control: without declarations, the pre-existing baseline behaviour
            # applies unchanged — the persona-path retrieve call passes the
            # context positionally, which MemoryBackend-protocol backends
            # (SQLite) do not accept. This pre-existing consumption gap is
            # recorded evidence (FC-003A finding); FC-003B wires the declaration
            # path and does not repair unrelated baseline behaviour.
            control_context = executor._coerce_context(
                {"memory_backend": "fc003b-sqlite"}
            )
            with pytest.raises(MemoryRetrievalError):
                memory_retrieve(_memory_persona(), control_context)

    def test_adapter_style_backends_without_declarations_are_unchanged(self) -> None:
        """No-declaration behaviour for adapter-style backends is untouched."""
        from chorais.memory.models import ScoredEntry

        class _AdapterStyleBackend:
            """MemoryAdapter-protocol shaped: retrieve(query, context)."""

            def __init__(self) -> None:
                self.calls: list[tuple[Any, Any]] = []

            def retrieve(self, query: str, context: Any) -> list[ScoredEntry]:
                self.calls.append((query, context))
                return []

            def embed(self, text: str, context: Any) -> Any:
                raise NotImplementedError

            def write(self, entry: Any, context: Any) -> None:
                raise NotImplementedError

        hub = build_runtime_hub()
        backend = _AdapterStyleBackend()
        hub.memory.register("fc003b-adapter", backend, identity_version="1.0")

        executor = ScenaExecutor(hub)
        context = executor._coerce_context({"memory_backend": "fc003b-adapter"})
        entries = memory_retrieve(_memory_persona(), context)
        assert entries == []
        assert len(backend.calls) == 1  # existing call shape, unchanged


if __name__ == "__main__":
    import unittest

    unittest.main()
