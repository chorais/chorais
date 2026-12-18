"""HITL-3 Batch M — M.1 provider-surface contract (row-12, ruling R-C Hybrid).

Pins the hybrid provider contract ratified for the M.1A table row-12:

- Authored chord source: the map form (``alias: { provider: "backend" }``) is
  the canonical representation. The string form at authored scena provider
  scope is a parse error (ratified narrowing
  ``ScenaProviderEntry ::= ReferencePart ":" Map``).
- Hydration boundary: the legacy string form is an explicit, documented
  compatibility pathway. A string-valued provider entry in a
  ``ScenaEffectiveIR`` hydrates identically to the equivalent map form.
- Recorded outcome (governance requirement of ruling R-C): both forms
  canonicalise to the single internal form ``provider_config[alias] ==
  backend_name`` with an empty instance ``config``; residual map keys are
  preserved as the instance's runtime ``config`` (semantic preservation).

Future ownership of the provider surface stack: M.2 provider-surface
unification.
"""

import pytest
from chord.errors import ChordParseError
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import NumberIR, ScalarIR, ScenaEffectiveIR, StringIR
from chord.parser.ast import parse_chord_text

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.adapter import MemoryAdapter
from chorais.memory.models import EmbeddingVector, MemoryEntry, MemoryWriteEntry, ScoredEntry
from chorais.memory.registry import MemoryRegistry
from chorais.persona.registry import PersonaRegistry
from chorais.provider.backend.interface import ProviderBackend
from chorais.providers.models import ProviderBackendCapabilities, ProviderRequest, ProviderResponse
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.hydration import ProviderHydrationError, RuntimeHydrationLayer, RuntimeScena
from chorais.safety.adapter import SafetyAdapter
from chorais.safety.registry import SafetyRegistry

# Map form is the canonical authored representation (scena scope requires
# map values since the row-12 grammar narrowing).
CONTRACT_CHORD = """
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
    primary: { provider: "openai" }
  }
  stage Start {
    goto End
  }
  stage End {}
}
"""


def with_provider_entry(entry: str) -> str:
    """Return CONTRACT_CHORD with the providers entry replaced."""
    return CONTRACT_CHORD.replace(
        'primary: { provider: "openai" }',
        entry,
    )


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


def build_contract_hub() -> RuntimeRegistryHub:
    providers = ProviderRegistry()
    providers.register_backend("openai", _FakeProviderBackend(), identity_version="1.0")

    memory = MemoryRegistry()
    memory.register("default", _FakeMemoryBackend(), identity_version="1.0")

    personas = PersonaRegistry()
    personas.register("Analyst@1.0", {"name": "Analyst", "version": "1.0"})

    safety = SafetyRegistry()
    safety.register("default", _FakeSafetyAdapter(), identity_version="1.0")

    return RuntimeRegistryHub(
        providers=providers,
        memory=memory,
        personas=personas,
        safety=safety,
    )


class MockRegistry:
    def __init__(self) -> None:
        self.choruses: dict[str, object] = {"Suite@1.0": {}}

    def get_chorus(self, key: str) -> object | None:
        return {} if key == "Suite@1.0" else None

    def merged_registry_entries(self) -> dict[str, ScalarIR]:
        return {}


def build_effective_ir(chord_text: str) -> ScenaEffectiveIR:
    ast = parse_chord_text(chord_text)
    file_ir = IRBuilder().build_file_ir(ast)
    scena_ir = file_ir.scenas["Flow@1.0"]
    return EffectiveIRBuilder(file_ir).build_scena_effective_ir(
        scena_ir, MockRegistry()
    )


def hydrate(chord_text: str) -> RuntimeScena:
    effective_ir = build_effective_ir(chord_text)
    return RuntimeHydrationLayer(timestamp="t0").hydrate(
        effective_ir, build_contract_hub()
    )


# -- Leg A: authored map form (canonical) -------------------------------------
def test_leg_a_authored_map_form_hydrates():
    scena = hydrate(CONTRACT_CHORD)

    assert scena.providers["primary"].provider_name == "openai"
    assert scena.providers["primary"].config == {}
    assert scena.provider_config == {"primary": "openai"}


# -- Leg B: legacy string form (hydration-boundary compatibility) -------------
def test_leg_b_legacy_string_form_hydrates_at_boundary():
    effective_ir = build_effective_ir(CONTRACT_CHORD)
    # Inject the legacy string form at the hydration boundary; the authored
    # grammar no longer accepts string provider values at scena scope.
    effective_ir.providers.values["primary"] = StringIR("openai")

    scena = RuntimeHydrationLayer(timestamp="t0").hydrate(
        effective_ir, build_contract_hub()
    )

    assert scena.providers["primary"].provider_name == "openai"
    assert scena.providers["primary"].config == {}
    assert scena.provider_config == {"primary": "openai"}


# -- Recorded outcome: intentional canonicalisation to one internal form ------
def test_both_forms_canonicalise_to_single_internal_form():
    map_scena = hydrate(CONTRACT_CHORD)

    string_effective_ir = build_effective_ir(CONTRACT_CHORD)
    string_effective_ir.providers.values["primary"] = StringIR("openai")
    string_scena = RuntimeHydrationLayer(timestamp="t0").hydrate(
        string_effective_ir, build_contract_hub()
    )

    assert map_scena.provider_config == string_scena.provider_config
    assert (
        map_scena.providers["primary"].to_canonical_dict()
        == string_scena.providers["primary"].to_canonical_dict()
    )
    # Single internal form: alias -> backend-name string.
    assert dict(map_scena.provider_config) == {"primary": "openai"}


# -- Map-form semantic preservation -------------------------------------------
def test_map_form_residual_keys_become_instance_config():
    chord = with_provider_entry(
        'primary: { provider: "openai", model: "gpt-4o", temperature: 0.2 }'
    )
    scena = hydrate(chord)

    # Residual keys are preserved on the instance config (semantic
    # equivalence), while provider_config keeps the single internal form.
    assert scena.providers["primary"].config == {
        "model": "gpt-4o",
        "temperature": 0.2,
    }
    assert dict(scena.provider_config) == {"primary": "openai"}
    assert scena.providers["primary"].provider_name == "openai"


# -- Negative pins -------------------------------------------------------------
def test_authored_string_form_is_parse_illegal_at_scena_scope():
    legacy_chord = with_provider_entry('primary: "openai"')

    with pytest.raises(ChordParseError):
        parse_chord_text(legacy_chord)


def test_map_without_provider_key_is_hydration_error():
    chord = with_provider_entry('primary: { model: "gpt-4o" }')
    effective_ir = build_effective_ir(chord)

    with pytest.raises(ProviderHydrationError) as excinfo:
        RuntimeHydrationLayer(timestamp="t0").hydrate(
            effective_ir, build_contract_hub()
        )
    # Row-12 R-C compatibility pathway broadened the message to name the
    # chord-authored 'backend' key alternative; failure contract unchanged.
    assert "map form requires a 'provider' (or chord-authored 'backend') key" in excinfo.value.message


def test_map_with_empty_provider_name_is_hydration_error():
    chord = with_provider_entry('primary: { provider: "" }')
    effective_ir = build_effective_ir(chord)

    with pytest.raises(ProviderHydrationError) as excinfo:
        RuntimeHydrationLayer(timestamp="t0").hydrate(
            effective_ir, build_contract_hub()
        )
    # Empty provider name is treated as absent by the Row-12 R-C map-form
    # contract and fails closed through the same map-form hydration error.
    assert "map form requires a 'provider' (or chord-authored 'backend') key" in excinfo.value.message


def test_non_string_non_map_value_is_hydration_error():
    effective_ir = build_effective_ir(CONTRACT_CHORD)
    effective_ir.providers.values["primary"] = NumberIR(42)

    with pytest.raises(ProviderHydrationError) as excinfo:
        RuntimeHydrationLayer(timestamp="t0").hydrate(
            effective_ir, build_contract_hub()
        )
    assert "resolved to a non-string name" in excinfo.value.message