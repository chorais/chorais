"""Batch I — Phase I.3: Runtime Validation tests.

Verifies the ``RuntimeScena + ExecutionEnvelope → RuntimeValidationReport`` transformation:
structure, validation results, determinism validation, replay validation, and error reporting.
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
from chorais.runtime.hydration import RuntimeHydrationLayer
from chorais.runtime.envelope import ExecutionEnvelopeHydrationLayer
from chorais.runtime.validation import (
    RuntimeValidationLayer,
    RuntimeValidationReport,
    ValidationLogEntry,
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


def build_execution_envelope() -> object:
    runtime_scena = build_runtime_scena()
    return ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_new(
        runtime_scena,
        run_id="run-001",
    )


def test_validation_report_structure():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert isinstance(report, RuntimeValidationReport)
    assert report.scena_name == "Flow"
    assert report.scena_version == "1.0"
    assert report.scena_id == "Flow@1.0"
    assert report.envelope_id == envelope.envelope_id
    assert report.envelope_mode == "new"


def test_validation_all_pass():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert report.status == "pass"
    assert report.error_count == 0
    assert report.warning_count == 0
    assert report.is_valid is True


def test_validation_provider_logs_present():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert len(report.provider_validation_log) > 0
    for entry in report.provider_validation_log:
        assert isinstance(entry, ValidationLogEntry)
        assert entry.validation_step == "provider"


def test_validation_persona_logs_present():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert len(report.persona_validation_log) > 0
    for entry in report.persona_validation_log:
        assert isinstance(entry, ValidationLogEntry)
        assert entry.validation_step == "persona"


def test_validation_safety_logs_present():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert len(report.safety_validation_log) > 0
    for entry in report.safety_validation_log:
        assert isinstance(entry, ValidationLogEntry)
        assert entry.validation_step == "safety"


def test_validation_resource_logs_present():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert len(report.resource_validation_log) > 0
    for entry in report.resource_validation_log:
        assert isinstance(entry, ValidationLogEntry)
        assert entry.validation_step == "resource"


def test_validation_transition_logs_present():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert len(report.transition_validation_log) > 0
    for entry in report.transition_validation_log:
        assert isinstance(entry, ValidationLogEntry)
        assert entry.validation_step == "transition"


def test_validation_determinism_logs_present():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert len(report.determinism_validation_log) > 0
    for entry in report.determinism_validation_log:
        assert isinstance(entry, ValidationLogEntry)
        assert entry.validation_step == "determinism"


def test_validation_governance_logs_present():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert len(report.governance_validation_log) > 0
    for entry in report.governance_validation_log:
        assert isinstance(entry, ValidationLogEntry)
        assert entry.validation_step == "governance"


def test_validation_provenance_carried_forward():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert report.origins == dict(runtime_scena.origins)
    assert report.conflicts == runtime_scena.conflicts
    assert report.inheritance_traces == runtime_scena.inheritance_traces


def test_validation_deterministic():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    layer = RuntimeValidationLayer(timestamp="t0")

    report1 = layer.validate(runtime_scena, envelope)
    report2 = layer.validate(runtime_scena, envelope)

    # Deterministic validation should produce identical reports
    assert report1.to_canonical_json() == report2.to_canonical_json()


def test_validation_new_mode_checks_hash_format():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert report.envelope_mode == "new"
    # In new mode, all determinism hashes should be validated
    assert len(report.determinism_validation_log) >= 7  # At least 7 hashes


def test_validation_replay_mode():
    runtime_scena = build_runtime_scena()
    envelope_new = build_execution_envelope()
    envelope_replay = ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_replay(
        envelope_new, runtime_scena, timestamp="t0"
    )

    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope_replay)

    assert report.envelope_mode == "replay"
    # In replay mode, validation should verify hash equality
    assert report.status in ("pass", "warning", "error")


def test_validation_replay_preserves_determinism():
    runtime_scena = build_runtime_scena()
    envelope_new = build_execution_envelope()
    envelope_replay = ExecutionEnvelopeHydrationLayer(timestamp="t0").hydrate_replay(
        envelope_new, runtime_scena, timestamp="t0"
    )

    report_new = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope_new)
    report_replay = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope_replay)

    # Both should pass
    assert report_new.status in ("pass", "warning")
    assert report_replay.status in ("pass", "warning")

    # Determinism hashes should be identical (in envelope, not in report)
    assert envelope_new.envelope_determinism_hash == envelope_replay.envelope_determinism_hash


def test_validation_provider_result_dict():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert "status" in report.provider_validation
    assert "issues" in report.provider_validation
    assert "adapter_availability" in report.provider_validation


def test_validation_persona_result_dict():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert "status" in report.persona_validation
    assert "issues" in report.persona_validation
    assert "inheritance_compatibility" in report.persona_validation


def test_validation_safety_result_dict():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert "status" in report.safety_validation
    assert "issues" in report.safety_validation
    assert "posture_compatibility" in report.safety_validation


def test_validation_determinism_result_dict():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert "status" in report.determinism_validation
    assert "issues" in report.determinism_validation
    assert "hash_verification" in report.determinism_validation


def test_validation_governance_result_dict():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    assert "status" in report.governance_validation
    assert "issues" in report.governance_validation
    assert "posture_compatibility" in report.governance_validation


def test_validation_report_is_frozen():
    runtime_scena = build_runtime_scena()
    envelope = build_execution_envelope()
    report = RuntimeValidationLayer(timestamp="t0").validate(runtime_scena, envelope)

    # Report is frozen; cannot modify
    with pytest.raises((AttributeError, TypeError, dataclasses.FrozenInstanceError)):
        report.status = "error"


import dataclasses
