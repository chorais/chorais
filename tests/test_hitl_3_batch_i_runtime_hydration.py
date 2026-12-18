"""Batch I — Phase I.1: Runtime Hydration Layer tests.

Verifies the ``ScenaEffectiveIR → RuntimeScena`` transformation: structure,
provenance carry-forward, deterministic ordering, hydration logs, and the
preliminary validation hooks.
"""

import pytest
from chord.parser.ast import parse_chord_text
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.adapter import MemoryAdapter
from chorais.memory.models import EmbeddingVector, MemoryEntry, MemoryWriteEntry, ScoredEntry
from chorais.memory.registry import MemoryRegistry
from chorais.persona.registry import PersonaRegistry
from chorais.provider.backend.interface import ProviderBackend
from chorais.providers.models import ProviderBackendCapabilities, ProviderRequest, ProviderResponse
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.hydration import (
    RuntimeHydrationLayer,
    RuntimeScena,
    canonical_entity_key,
    validate_runtime_scena,
)
from chorais.safety.adapter import SafetyAdapter
from chorais.safety.registry import SafetyRegistry


TEST_CHORD = """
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
  uses {
    persona Analyst@1.0 as analyst
  }
  providers {
    llm: { provider: "openai-gpt4" }
    search: { provider: "google" }
  }
  safety {
    guard: {
      pipeline: "default"
    }
  }
  resources {
    compute {
      cores: 4
    }
  }
  stage Start {
    tool greet_user(text: "hello", provider_id: "llm")
    goto End
  }
  stage End {}
}
"""


class _FakeProviderBackend(ProviderBackend):
    def invoke(self, request: ProviderRequest) -> ProviderResponse:
        return ProviderResponse(
            provider_name=request.provider_name,
            model_name=request.model_name or "model.test",
            output_text=f"test:{request.signal.text}",
            raw_output={"ok": True},
            latency_ms=1.0,
            metadata={"source": "test"},
        )

    def capabilities(self) -> ProviderBackendCapabilities:
        return ProviderBackendCapabilities()


class _FakeMemoryBackend(MemoryAdapter):
    def retrieve(self, query: str, context: object) -> list[ScoredEntry]:
        del query, context
        return []

    def embed(self, text: str, context: object) -> EmbeddingVector:
        del text, context
        return EmbeddingVector((0.0,))

    def write(self, entry: MemoryEntry | MemoryWriteEntry, context: object) -> None:
        del entry, context
        return None


class _FakeSafetyAdapter(SafetyAdapter):
    def check_input(self, input_data: object, context: object) -> None:
        del input_data, context
        return None

    def check_output(self, output_data: object, context: object) -> None:
        del output_data, context
        return None


def build_test_hub() -> RuntimeRegistryHub:
    providers = ProviderRegistry()
    for name in ("openai-gpt4", "google"):
        # ADR-0151 fail-closed versioning: registrations declare identity_version.
        providers.register_backend(name, _FakeProviderBackend(), identity_version="1.0")

    memory = MemoryRegistry()
    memory.register("default", _FakeMemoryBackend(), identity_version="1.0")

    personas = PersonaRegistry()
    personas.register("Analyst@1.0", {"name": "Analyst", "version": "1.0"})

    safety = SafetyRegistry()
    safety.register("default", _FakeSafetyAdapter(), identity_version="1.0")

    return RuntimeRegistryHub(
        providers=providers,
        memory=memory,
        safety=safety,
        personas=personas,
    )


def build_effective_ir() -> object:
    ast = parse_chord_text(TEST_CHORD)
    file_ir = IRBuilder().build_file_ir(ast)
    scena_ir = file_ir.scenas["Flow@1.0"]

    class MockRegistry:
        def __init__(self) -> None:
            self.choruses = {"Suite@1.0": {}}

        def get_chorus(self, key: str) -> object:
            return {} if key == "Suite@1.0" else None

    return EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena_ir, MockRegistry())


def test_runtime_scena_structure_and_identity():
    effective_ir = build_effective_ir()
    hub = build_test_hub()
    scena = RuntimeHydrationLayer(timestamp="t0").hydrate(effective_ir, hub)

    assert isinstance(scena, RuntimeScena)
    assert scena.scena_name == "Flow"
    assert scena.scena_version == "1.0"
    assert scena.scena_id == "Flow@1.0"
    assert scena.extends is None
    assert scena.parent_chain == ()


def test_provider_hydration_deterministic_ordering():
    effective_ir = build_effective_ir()
    hub = build_test_hub()
    scena = RuntimeHydrationLayer(timestamp="t0").hydrate(effective_ir, hub)

    # Providers ordered by canonical alias key.
    assert list(scena.providers.keys()) == ["llm", "search"]
    assert scena.providers["llm"].provider_name == "openai-gpt4"
    assert scena.providers["search"].provider_name == "google"
    assert scena.providers["llm"].adapter is not None
    assert scena.provider_config == {"llm": "openai-gpt4", "search": "google"}


def test_persona_hydration():
    effective_ir = build_effective_ir()
    hub = build_test_hub()
    scena = RuntimeHydrationLayer(timestamp="t0").hydrate(effective_ir, hub)

    assert scena.persona is not None
    assert scena.persona.name == "Analyst@1.0"
    assert scena.persona.payload["name"] == "Analyst"
    assert scena.persona_inheritance_chain == ()


def test_safety_hydration():
    effective_ir = build_effective_ir()
    hub = build_test_hub()
    scena = RuntimeHydrationLayer(timestamp="t0").hydrate(effective_ir, hub)

    assert scena.safety_posture == "default"
    assert len(scena.safety_guards) == 1
    guard = scena.safety_guards[0]
    assert guard.name == "guard"
    assert guard.pipeline_name == "default"
    assert guard.adapter is not None


def test_resource_hydration():
    effective_ir = build_effective_ir()
    hub = build_test_hub()
    scena = RuntimeHydrationLayer(timestamp="t0").hydrate(effective_ir, hub)

    assert "cores" in scena.resources
    resource = scena.resources["cores"]
    assert resource.category == "compute"
    assert resource.descriptor == {"value": 4}


def test_transition_graph_and_reachability():
    effective_ir = build_effective_ir()
    hub = build_test_hub()
    scena = RuntimeHydrationLayer(timestamp="t0").hydrate(effective_ir, hub)

    # Stage ids are normalized (e.g. "start__0"); names are human-readable.
    assert scena.entry_stage in scena.stages
    assert len(scena.stages) == 2
    by_name = {stage.name: stage for stage in scena.stages.values()}
    assert set(by_name.keys()) == {"Start", "End"}
    start_transitions = scena.transition_graph[by_name["Start"].id]
    assert len(start_transitions) == 1
    assert start_transitions[0].target_stage == by_name["End"].id
    assert start_transitions[0].kind == "goto"


def test_provenance_and_hydration_logs():
    effective_ir = build_effective_ir()
    hub = build_test_hub()
    scena = RuntimeHydrationLayer(timestamp="t0").hydrate(effective_ir, hub)

    assert scena.origins == dict(effective_ir.origins)
    assert scena.conflicts == tuple(effective_ir.conflicts)
    assert scena.inheritance_traces == tuple(effective_ir.inheritance_traces)

    # Hydration logs present, deterministic, ordered by pipeline step.
    assert len(scena.hydration_logs) > 0
    steps = [entry.step for entry in scena.hydration_logs]
    assert steps == ["provider", "provider", "persona", "safety", "resource", "transition", "transition"]
    assert all(entry.timestamp == "t0" for entry in scena.hydration_logs)


def test_determinism_across_hydrations():
    effective_ir = build_effective_ir()
    hub = build_test_hub()
    layer = RuntimeHydrationLayer(timestamp="t0")

    first = layer.hydrate(effective_ir, hub)
    second = layer.hydrate(effective_ir, hub)

    assert first.to_canonical_json() == second.to_canonical_json()


def test_validation_hooks_pass_for_valid_scena():
    effective_ir = build_effective_ir()
    hub = build_test_hub()
    scena = RuntimeHydrationLayer(timestamp="t0").hydrate(effective_ir, hub)

    assert validate_runtime_scena(scena) == []


def test_canonical_entity_key_version_keying():
    # Version-aware keying without rejigging name/version fields.
    assert canonical_entity_key("Analyst", "1.0") == "Analyst@1.0"
    assert canonical_entity_key("Flow", "1.0") == "Flow@1.0"
    # No version -> bare name.
    assert canonical_entity_key("openai-gpt4") == "openai-gpt4"
    # Already-versioned name is returned unchanged (no double-versioning).
    assert canonical_entity_key("Analyst@1.0", "1.0") == "Analyst@1.0"


def test_missing_provider_raises_typed_error():
    effective_ir = build_effective_ir()
    # Build a hub that only registers "openai-gpt4" (not "google") so
    # hydration of the "search" provider must fail.
    providers = ProviderRegistry()
    providers.register_backend("openai-gpt4", _FakeProviderBackend(), identity_version="1.0")
    memory = MemoryRegistry()
    memory.register("default", _FakeMemoryBackend(), identity_version="1.0")
    personas = PersonaRegistry()
    personas.register("Analyst@1.0", {"name": "Analyst", "version": "1.0"})
    safety = SafetyRegistry()
    safety.register("default", _FakeSafetyAdapter(), identity_version="1.0")
    hub = RuntimeRegistryHub(
        providers=providers,
        memory=memory,
        safety=safety,
        personas=personas,
    )

    with pytest.raises(Exception) as excinfo:
        RuntimeHydrationLayer(timestamp="t0").hydrate(effective_ir, hub)
    assert "provider" in str(excinfo.value)
