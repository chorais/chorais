"""Batch I — Phase I.2: Execution Envelope Integration tests.

Verifies the ``RuntimeScena → ExecutionEnvelope`` transformation: structure,
determinism metadata, lineage metadata, governance metadata, and replay semantics.
"""

import dataclasses
import pytest
from datetime import datetime, timezone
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
from chorais.runtime.hydration import RuntimeHydrationLayer
from chorais.runtime.envelope import (
    ExecutionEnvelope,
    ExecutionEnvelopeHydrationLayer,
    EnvelopeHydrationLogEntry,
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


def build_runtime_scena() -> object:
    effective_ir = build_effective_ir()
    hub = build_test_hub()
    return RuntimeHydrationLayer(timestamp="t0").hydrate(effective_ir, hub)


def test_execution_envelope_structure_and_identity():
    runtime_scena = build_runtime_scena()
    envelope = ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_new(
        runtime_scena,
        run_id="run-001",
    )

    assert isinstance(envelope, ExecutionEnvelope)
    assert envelope.run_id == "run-001"
    assert envelope.scena_name == "Flow"
    assert envelope.scena_version == "1.0"
    assert envelope.scena_id == "Flow@1.0"
    assert envelope.execution_mode == "new"
    assert envelope.extends is None
    assert envelope.parent_chain == ()


def test_envelope_embedded_runtime_scena():
    runtime_scena = build_runtime_scena()
    envelope = ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_new(
        runtime_scena,
        run_id="run-001",
    )

    assert envelope.embedded_runtime_scena is runtime_scena
    assert envelope.embedded_runtime_scena.scena_name == "Flow"


def test_determinism_metadata_present():
    runtime_scena = build_runtime_scena()
    envelope = ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_new(
        runtime_scena,
        run_id="run-001",
    )

    # All determinism hashes must be present and non-empty
    assert envelope.provider_resolution_hash
    assert envelope.persona_resolution_hash
    assert envelope.safety_resolution_hash
    assert envelope.resource_resolution_hash
    assert envelope.transition_graph_hash
    assert envelope.envelope_construction_hash
    assert envelope.envelope_determinism_hash

    # All hashes should be hex strings
    for hash_val in [
        envelope.provider_resolution_hash,
        envelope.persona_resolution_hash,
        envelope.safety_resolution_hash,
        envelope.resource_resolution_hash,
        envelope.transition_graph_hash,
        envelope.envelope_construction_hash,
        envelope.envelope_determinism_hash,
    ]:
        assert len(hash_val) == 64  # SHA256 hex digest length
        assert all(c in "0123456789abcdef" for c in hash_val)


def test_lineage_metadata_present():
    runtime_scena = build_runtime_scena()
    envelope = ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_new(
        runtime_scena,
        run_id="run-001",
    )

    assert envelope.lineage_id
    assert envelope.lineage_chain
    assert len(envelope.lineage_chain) > 0
    assert envelope.lineage_id in envelope.lineage_chain


def test_governance_metadata_present():
    runtime_scena = build_runtime_scena()
    envelope = ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_new(
        runtime_scena,
        run_id="run-001",
    )

    assert envelope.governance_posture
    assert isinstance(envelope.governance_requirements, tuple)
    assert isinstance(envelope.governance_forbids, tuple)
    assert isinstance(envelope.governance_compatibility, tuple)


def test_provenance_carried_forward():
    runtime_scena = build_runtime_scena()
    envelope = ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_new(
        runtime_scena,
        run_id="run-001",
    )

    # Origins, conflicts, inheritance_traces carried forward from RuntimeScena
    assert envelope.origins == dict(runtime_scena.origins)
    assert envelope.conflicts == runtime_scena.conflicts
    assert envelope.inheritance_traces == runtime_scena.inheritance_traces


def test_execution_context_parameters():
    runtime_scena = build_runtime_scena()
    params = {"key1": "value1", "key2": 42}
    env = {"ENV_VAR": "test"}
    envelope = ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_new(
        runtime_scena,
        run_id="run-001",
        workspace_id="ws-001",
        posture="authorized",
        security_level="trusted",
        parameters=params,
        environment=env,
    )

    assert envelope.run_id == "run-001"
    assert envelope.workspace_id == "ws-001"
    assert envelope.posture == "authorized"
    assert envelope.security_level == "trusted"
    assert dict(envelope.parameters) == params
    assert dict(envelope.environment) == env


def test_envelope_hydration_logs_present():
    runtime_scena = build_runtime_scena()
    envelope = ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_new(
        runtime_scena,
        run_id="run-001",
    )

    assert len(envelope.envelope_hydration_logs) > 0
    for entry in envelope.envelope_hydration_logs:
        assert isinstance(entry, EnvelopeHydrationLogEntry)
        assert entry.timestamp == "t0"
        assert entry.step in ("identity", "determinism", "lineage", "governance", "context", "diagnostics")


def test_envelope_id_deterministic():
    runtime_scena = build_runtime_scena()
    layer = ExecutionEnvelopeHydrationLayer(timestamp="t0")

    envelope1 = layer.hydrate_new(runtime_scena, run_id="run-001")
    envelope2 = layer.hydrate_new(runtime_scena, run_id="run-001")

    # Same inputs should produce same envelope_id
    assert envelope1.envelope_id == envelope2.envelope_id


def test_determinism_hashes_deterministic():
    runtime_scena = build_runtime_scena()
    layer = ExecutionEnvelopeHydrationLayer(timestamp="t0")

    envelope1 = layer.hydrate_new(runtime_scena, run_id="run-001")
    envelope2 = layer.hydrate_new(runtime_scena, run_id="run-001")

    # All hashes should be identical
    assert envelope1.provider_resolution_hash == envelope2.provider_resolution_hash
    assert envelope1.persona_resolution_hash == envelope2.persona_resolution_hash
    assert envelope1.safety_resolution_hash == envelope2.safety_resolution_hash
    assert envelope1.resource_resolution_hash == envelope2.resource_resolution_hash
    assert envelope1.transition_graph_hash == envelope2.transition_graph_hash
    assert envelope1.envelope_construction_hash == envelope2.envelope_construction_hash
    assert envelope1.envelope_determinism_hash == envelope2.envelope_determinism_hash


def test_envelope_deterministic_json():
    runtime_scena = build_runtime_scena()
    layer = ExecutionEnvelopeHydrationLayer(timestamp="t0")

    envelope1 = layer.hydrate_new(runtime_scena, run_id="run-001")
    envelope2 = layer.hydrate_new(runtime_scena, run_id="run-001")

    # Deterministic JSON output
    json1 = envelope1.to_canonical_json()
    json2 = envelope2.to_canonical_json()
    assert json1 == json2


def test_replay_mode_preserves_identity():
    runtime_scena = build_runtime_scena()
    layer = ExecutionEnvelopeHydrationLayer(timestamp="t0")

    # First-time execution
    envelope_new = layer.hydrate_new(runtime_scena, run_id="run-001")

    # Replay execution
    envelope_replay = layer.hydrate_replay(envelope_new, runtime_scena, timestamp="t0")

    # Identity must be preserved
    assert envelope_replay.envelope_id == envelope_new.envelope_id
    assert envelope_replay.run_id == envelope_new.run_id
    assert envelope_replay.scena_id == envelope_new.scena_id


def test_replay_mode_preserves_determinism_hashes():
    runtime_scena = build_runtime_scena()
    layer = ExecutionEnvelopeHydrationLayer(timestamp="t0")

    # First-time execution
    envelope_new = layer.hydrate_new(runtime_scena, run_id="run-001")

    # Replay execution
    envelope_replay = layer.hydrate_replay(envelope_new, runtime_scena, timestamp="t0")

    # All determinism hashes must be identical
    assert envelope_replay.provider_resolution_hash == envelope_new.provider_resolution_hash
    assert envelope_replay.persona_resolution_hash == envelope_new.persona_resolution_hash
    assert envelope_replay.safety_resolution_hash == envelope_new.safety_resolution_hash
    assert envelope_replay.resource_resolution_hash == envelope_new.resource_resolution_hash
    assert envelope_replay.transition_graph_hash == envelope_new.transition_graph_hash
    assert envelope_replay.envelope_construction_hash == envelope_new.envelope_construction_hash
    assert envelope_replay.envelope_determinism_hash == envelope_new.envelope_determinism_hash


def test_replay_mode_preserves_lineage():
    runtime_scena = build_runtime_scena()
    layer = ExecutionEnvelopeHydrationLayer(timestamp="t0")

    # First-time execution
    envelope_new = layer.hydrate_new(runtime_scena, run_id="run-001")

    # Replay execution
    envelope_replay = layer.hydrate_replay(envelope_new, runtime_scena, timestamp="t0")

    # Lineage must be identical
    assert envelope_replay.lineage_id == envelope_new.lineage_id
    assert envelope_replay.lineage_chain == envelope_new.lineage_chain


def test_replay_mode_preserves_governance():
    runtime_scena = build_runtime_scena()
    layer = ExecutionEnvelopeHydrationLayer(timestamp="t0")

    # First-time execution
    envelope_new = layer.hydrate_new(runtime_scena, run_id="run-001")

    # Replay execution
    envelope_replay = layer.hydrate_replay(envelope_new, runtime_scena, timestamp="t0")

    # Governance metadata must be identical
    assert envelope_replay.governance_posture == envelope_new.governance_posture
    assert envelope_replay.governance_requirements == envelope_new.governance_requirements
    assert envelope_replay.governance_forbids == envelope_new.governance_forbids
    assert envelope_replay.governance_compatibility == envelope_new.governance_compatibility


def test_replay_mode_flag():
    runtime_scena = build_runtime_scena()
    layer = ExecutionEnvelopeHydrationLayer(timestamp="t0")

    # First-time execution
    envelope_new = layer.hydrate_new(runtime_scena, run_id="run-001")
    assert envelope_new.execution_mode == "new"

    # Replay execution
    envelope_replay = layer.hydrate_replay(envelope_new, runtime_scena, timestamp="t0")
    assert envelope_replay.execution_mode == "replay"


def test_replay_fails_on_scena_mismatch():
    runtime_scena1 = build_runtime_scena()
    
    # Create a different scena by parsing different code
    different_chord = """
    profile chorais@1.0 {
      posture: "chorais@1.0.0"
      compatibility: { postures ["chorais@1.0.0"] }
    }
    assembly Main@1.0 {}
    chorus > Suite@1.0 {
      assemblies { main Main@1.0 }
    }

    scena > OtherFlow@1.0 {
      run { chorus: Suite@1.0 }
      stage Start {}
    }
    """
    ast = parse_chord_text(different_chord)
    file_ir = IRBuilder().build_file_ir(ast)
    scena_ir = file_ir.scenas["OtherFlow@1.0"]
    
    class MockRegistry:
        def __init__(self):
            self.choruses = {"Suite@1.0": {}}

        def get_chorus(self, key: str):
            return {} if key == "Suite@1.0" else None

    effective_ir = EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena_ir, MockRegistry())
    runtime_scena2 = RuntimeHydrationLayer(timestamp="t0").hydrate(effective_ir, build_test_hub())

    layer = ExecutionEnvelopeHydrationLayer(timestamp="t0")

    # First-time execution with scena1
    envelope_new = layer.hydrate_new(runtime_scena1, run_id="run-001")

    # Replay with different scena should fail
    with pytest.raises(Exception) as excinfo:
        layer.hydrate_replay(envelope_new, runtime_scena2, timestamp="t0")
    assert "identity does not match" in str(excinfo.value).lower()


def test_envelope_is_frozen():
    runtime_scena = build_runtime_scena()
    envelope = ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_new(
        runtime_scena,
        run_id="run-001",
    )

    # ExecutionEnvelope is frozen; cannot modify
    with pytest.raises((AttributeError, TypeError, dataclasses.FrozenInstanceError)):
        envelope.run_id = "run-002"
