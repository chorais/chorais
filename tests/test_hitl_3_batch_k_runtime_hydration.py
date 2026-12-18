"""Batch K / Phase K.4 — Runtime persona hydration tests.

Covers the Phase K.4 opening prompt:
- A. Hydration correctness: RuntimePersona surfaces hydrate deterministically
  from PersonaIR (unified grammar, resolved form) and from the
  PersonaEffectiveIR envelope; overrides exclude "_conflicts" and keep
  deterministic order; profile precedence is config-wins (P-1).
- B. Determinism: same PersonaIR → equal RuntimePersona; same EffectiveIR →
  equal RuntimePersona; cross-path equality on the seven persona surfaces +
  profile (metadata surfaces are an intentional effective-path superset,
  K.4-R2); round-trip stability hydrate(lower₂(raised)) == hydrate₁.
- C. Safety: no injected metadata surfaces, no uses surface, hydration never
  mutates PersonaIR / EffectiveIR.
- D. Scena integration: ``hydrate(persona_effective_ir=...)`` embeds the
  RuntimePersona in the persona context (key mismatch raises
  PersonaHydrationError); legacy flows (no kwarg) keep the exact Batch I
  canonical shape.

Grammar note: description/reasoning_modality/profile require COLON in the
hardened grammar; these tests use colon forms exclusively.
"""

from __future__ import annotations

import copy
import json
import unittest
from dataclasses import FrozenInstanceError
from types import MappingProxyType

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.raising import raise_chord_file
from chord.ir.types import ListIR, PersonaEffectiveIR, PersonaIR, StringIR
from chord.parser.ast import parse_chord_text
from tests.fixtures.governance.canonical_fixtures import (
    canonical_postures,
    canonical_profiles,
)

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.adapter import MemoryAdapter
from chorais.memory.models import (
    EmbeddingVector,
    MemoryEntry,
    MemoryWriteEntry,
    ScoredEntry,
)
from chorais.memory.registry import MemoryRegistry
from chorais.persona.registry import PersonaRegistry
from chorais.provider.backend.interface import ProviderBackend
from chorais.providers.models import (
    ProviderBackendCapabilities,
    ProviderRequest,
    ProviderResponse,
)
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.hydration import (
    PersonaHydrationError,
    RuntimeHydrationLayer,
    RuntimePersona,
    RuntimePersonaContext,
    value_to_python,
    validate_runtime_scena,
)
from chorais.safety.adapter import SafetyAdapter
from chorais.safety.registry import SafetyRegistry

# ---------------------------------------------------------------------------
# Sources (unified persona grammar — colon forms only)
# ---------------------------------------------------------------------------
PERSONA_SRC = """\
persona > Base@1.0 {
    cognition {
        reasoning_modality: "analytical"
    }
    config {
        governance { max_stages 50 }
        io_multiplicity { mode "bounded" }
    }
}

persona > Shared@1.0 {
    cognition {
        description: "Shared"
    }
}

persona > Plain@1.0 {
    cognition {
        description: "Plain persona"
        reasoning_modality: "analytical"
    }
    config {
        identity { role "plain" }
        governance { max_stages 10 }
        compatibility { supported_envelopes ["gov-v1"] }
        io_multiplicity { mode "single" }
    }
}

persona > Analyst@1.0 {
    cognition {
        description: "Analyst persona"
    }
    config {
        identity { role "analyst" }
        compatibility { supported_envelopes ["gov-v1"] }
        use profile "base@1.0"
    }
    inheritance {
        extends Base@1.0
    }
    visibility {
        scope "public"
    }
    imports {
        persona Shared@1.0
    }
    uses {
        cognition Base@1.0
        config Base@1.0
    }
    overrides {
        override Base@1.0 {
            config { governance { max_stages 30 } }
        }
    }
    capabilities {
        requires "risk-analysis"
    }
}

persona > Profiled@1.0 {
    cognition {
        description: "Profiled persona"
    }
    config {
        profile: "regulated@1.0"
    }
}
"""

CONFLICT_SRC = """\
persona > Base@1.0 {
    cognition {
        description: "Base persona"
        reasoning_modality: "analytical"
    }
    config {
        io_multiplicity { mode "bounded" }
    }
}

persona > Caller@1.0 {
    cognition {
        description: "Caller persona"
    }
    config {
        io_multiplicity { mode "pair" }
    }
    uses {
        cognition Base@1.0
        config Base@1.0
    }
}
"""


def _build(source: str) -> tuple[IRBuilder, object]:
    ast = parse_chord_text(source, filename="k4.chord")
    builder = IRBuilder()
    file_ir = builder.build_file_ir(ast)
    return builder, file_ir


def _build_effective(
    source: str, persona_key: str = "Analyst@1.0"
) -> tuple[PersonaIR, PersonaEffectiveIR]:
    ast = parse_chord_text(source, filename="k4-effective.chord")
    file_ir = IRBuilder().build_file_ir(ast)
    patched = copy.deepcopy(file_ir)
    if not patched.profiles:
        patched.profiles = canonical_profiles()
    if not patched.postures:
        patched.postures = canonical_postures()
    persona_ir = patched.personas[persona_key]
    effective = EffectiveIRBuilder(patched).build_effective_persona(persona_ir)
    return persona_ir, effective


# ---------------------------------------------------------------------------
# Scena integration fixtures (Batch I patterns)
# ---------------------------------------------------------------------------
SCENA_CHORD = """\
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


class _MockChorusRegistry:
    def __init__(self) -> None:
        self.choruses = {"Suite@1.0": {}}

    def get_chorus(self, key: str) -> object:
        return {} if key == "Suite@1.0" else None


def build_k4_hub() -> RuntimeRegistryHub:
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


def build_scena_effective_ir() -> object:
    ast = parse_chord_text(SCENA_CHORD)
    file_ir = IRBuilder().build_file_ir(ast)
    scena_ir = file_ir.scenas["Flow@1.0"]
    return EffectiveIRBuilder(file_ir).build_scena_effective_ir(
        scena_ir, _MockChorusRegistry()
    )


# ---------------------------------------------------------------------------
# A. Hydration correctness
# ---------------------------------------------------------------------------
class TestHydrationCorrectness(unittest.TestCase):
    def test_persona_hydrates_all_surfaces(self):
        _, file_ir = _build(PERSONA_SRC)
        analyst = file_ir.personas["Analyst@1.0"]
        rt = RuntimeHydrationLayer().hydrate_persona(analyst)

        self.assertIsInstance(rt, RuntimePersona)
        self.assertEqual(rt.name, "Analyst")
        self.assertEqual(rt.version, "1.0")
        self.assertEqual(rt.persona_id, "Analyst@1.0")
        # cognition: own field + merged field from Base via uses (resolved form)
        self.assertEqual(
            dict(rt.cognition),
            {"description": "Analyst persona", "reasoning_modality": "analytical"},
        )
        # config: merged io_multiplicity from Base (survives extraction)
        self.assertEqual(
            dict(rt.config), {"io_multiplicity": {"mode": "bounded"}}
        )
        # identity/governance/compatibility from the dedicated K.1 fields;
        # governance is NOT carried across uses (extracted at Base's build)
        self.assertEqual(dict(rt.identity), {"role": "analyst"})
        self.assertEqual(dict(rt.governance), {})
        self.assertEqual(
            dict(rt.compatibility), {"supported_envelopes": ["gov-v1"]}
        )
        # "use profile" refs live in profile_refs only (K.2-R3); the
        # dedicated profile field is unset for Analyst
        self.assertIsNone(rt.profile)
        self.assertEqual(set(rt.overrides), {"Base@1.0"})
        self.assertNotIn("_conflicts", rt.overrides)
        # imports/inheritance/visibility/capabilities (resolved forms)
        self.assertEqual(dict(rt.imports), {"persona": ["Shared@1.0"]})
        self.assertEqual(dict(rt.inheritance), {"extends": ["Base@1.0"]})
        self.assertEqual(dict(rt.visibility), {"scope": "public"})
        self.assertEqual(dict(rt.capabilities), {"requires": ["risk-analysis"]})

    def test_effective_path_hydrates_envelope(self):
        _, effective = _build_effective(PERSONA_SRC)
        rt = RuntimeHydrationLayer().hydrate_persona_effective(effective)

        self.assertEqual(rt.persona_id, "Analyst@1.0")
        # the seven persona_* surfaces mirror the resolved PersonaIR surfaces
        self.assertEqual(
            dict(rt.cognition),
            {
                "description": "Analyst persona",
                "reasoning_modality": "analytical",
            },
        )
        self.assertEqual(
            dict(rt.config), {"io_multiplicity": {"mode": "bounded"}}
        )
        # envelope-resolved metadata (authored + safe derived; Addendum 6)
        self.assertEqual(
            dict(rt.identity),
            {k: value_to_python(v) for k, v in effective.identity_metadata.items()},
        )
        self.assertEqual(
            dict(rt.governance),
            {k: value_to_python(v) for k, v in effective.governance_metadata.items()},
        )
        self.assertEqual(
            dict(rt.compatibility),
            {
                k: value_to_python(v)
                for k, v in effective.compatibility_metadata.items()
            },
        )
        self.assertIsNone(rt.profile)
        self.assertEqual(set(rt.overrides), set(effective.persona_overrides))
        self.assertNotIn("_conflicts", rt.overrides)
        self.assertEqual(dict(rt.imports), {"persona": ["Shared@1.0"]})
        self.assertEqual(dict(rt.inheritance), {"extends": ["Base@1.0"]})
        self.assertEqual(dict(rt.visibility), {"scope": "public"})
        self.assertEqual(dict(rt.capabilities), {"requires": ["risk-analysis"]})

    def test_overrides_exclude_conflicts_namespace(self):
        _, file_ir = _build(CONFLICT_SRC)
        caller = file_ir.personas["Caller@1.0"]
        self.assertIn("_conflicts", caller.overrides)

        rt = RuntimeHydrationLayer().hydrate_persona(caller)
        self.assertEqual(dict(rt.overrides), {})

        # effective path: persona_overrides already excludes _conflicts (K.2);
        # hydration excludes it defensively as well
        _, effective = _build_effective(CONFLICT_SRC, persona_key="Caller@1.0")
        rt_eff = RuntimeHydrationLayer().hydrate_persona_effective(effective)
        self.assertEqual(dict(rt_eff.overrides), {})

    def test_override_order_preserved_from_ir(self):
        # Manual PersonaIR: stored dict order must survive hydration; the
        # "_conflicts" namespace is filtered out without disturbing order.
        persona_ir = PersonaIR(
            name="Ordered",
            version="1.0",
            cognition={"b": StringIR(value="bee"), "a": StringIR(value="aye")},
            config={},
            overrides={
                "_conflicts": ListIR(items=[]),
                "z": StringIR(value="zed"),
                "a": StringIR(value="aye"),
            },
        )
        rt = RuntimeHydrationLayer().hydrate_persona(persona_ir)

        self.assertEqual(tuple(rt.cognition), ("b", "a"))
        self.assertEqual(tuple(rt.overrides), ("z", "a"))
        # canonical serialization sorts independently of stored order
        canonical = rt.to_canonical_dict()
        self.assertEqual(list(canonical["cognition"]), ["a", "b"])
        self.assertEqual(list(canonical["overrides"]), ["a", "z"])

    def test_profile_precedence_config_wins(self):
        layer = RuntimeHydrationLayer()
        # P-1: when config carries a profile key it wins over the dedicated
        # field in the merged configuration view.
        cfg_wins = PersonaIR(
            name="CfgWins",
            version="1.0",
            cognition={},
            config={"profile": StringIR(value="config-profile")},
            profile="dedicated-profile",
        )
        self.assertEqual(
            layer.hydrate_persona(cfg_wins).configuration["profile"],
            "config-profile",
        )
        # dedicated field fills when config lacks the key
        dedicated = PersonaIR(
            name="Dedicated",
            version="1.0",
            cognition={},
            config={},
            profile="dedicated-profile",
        )
        self.assertEqual(
            layer.hydrate_persona(dedicated).configuration["profile"],
            "dedicated-profile",
        )
        # no profile anywhere → no profile key in the merged view
        none_rt = layer.hydrate_persona(
            PersonaIR(name="None", version="1.0", cognition={}, config={})
        )
        self.assertNotIn("profile", none_rt.configuration)

    def test_dedicated_profile_field_hydrates(self):
        # dedicated `profile:` field (canonical name per K.4-R4) hydrates via
        # the persona path; name validation happens on the effective path
        _, file_ir = _build(PERSONA_SRC)
        profiled = file_ir.personas["Profiled@1.0"]
        rt = RuntimeHydrationLayer().hydrate_persona(profiled)

        self.assertEqual(rt.profile, "regulated@1.0")
        self.assertEqual(rt.configuration.get("profile"), "regulated@1.0")
        self.assertEqual(dict(rt.config), {})

    def test_configuration_merges_surfaces_collision_free(self):
        _, file_ir = _build(PERSONA_SRC)
        analyst = file_ir.personas["Analyst@1.0"]
        rt = RuntimeHydrationLayer().hydrate_persona(analyst)

        configuration = rt.configuration
        self.assertEqual(
            configuration,
            {
                "io_multiplicity": {"mode": "bounded"},
                "role": "analyst",
                "supported_envelopes": ["gov-v1"],
            },
        )

    def test_surfaces_are_read_only(self):
        _, file_ir = _build(PERSONA_SRC)
        analyst = file_ir.personas["Analyst@1.0"]
        rt = RuntimeHydrationLayer().hydrate_persona(analyst)

        self.assertIsInstance(rt.cognition, MappingProxyType)
        self.assertIsInstance(rt.config, MappingProxyType)
        self.assertIsInstance(rt.overrides, MappingProxyType)
        with self.assertRaises(FrozenInstanceError):
            rt.name = "other"  # type: ignore[misc]
        with self.assertRaises(TypeError):
            rt.cognition["description"] = "mutated"  # type: ignore[index]


# ---------------------------------------------------------------------------
# B. Determinism
# ---------------------------------------------------------------------------
class TestHydrationDeterminism(unittest.TestCase):
    def test_same_persona_ir_is_deterministic(self):
        _, file_ir = _build(PERSONA_SRC)
        analyst = file_ir.personas["Analyst@1.0"]
        layer = RuntimeHydrationLayer()

        rt1 = layer.hydrate_persona(analyst)
        rt2 = layer.hydrate_persona(analyst)

        self.assertEqual(rt1, rt2)
        self.assertEqual(rt1.to_canonical_dict(), rt2.to_canonical_dict())
        self.assertEqual(rt1.to_canonical_json(), rt2.to_canonical_json())

    def test_same_effective_ir_is_deterministic(self):
        _, effective = _build_effective(PERSONA_SRC)
        layer = RuntimeHydrationLayer()

        rt1 = layer.hydrate_persona_effective(effective)
        rt2 = layer.hydrate_persona_effective(effective)

        self.assertEqual(rt1, rt2)
        self.assertEqual(rt1.to_canonical_dict(), rt2.to_canonical_dict())
        self.assertEqual(rt1.to_canonical_json(), rt2.to_canonical_json())

    def test_cross_path_equality_seven_surfaces_and_profile(self):
        # K.4-R2: canonical equality holds on the seven persona surfaces +
        # profile. The metadata surfaces (identity/governance/compatibility)
        # are intentionally a superset on the effective path: the envelope
        # resolver injects default-profile derived metadata (chorais@1.0)
        # for personas without profile refs (design intent, recorded in the
        # K.4 session log with evidence).
        persona_ir, effective = _build_effective(PERSONA_SRC, persona_key="Plain@1.0")
        layer = RuntimeHydrationLayer()

        rt_persona = layer.hydrate_persona(persona_ir)
        rt_effective = layer.hydrate_persona_effective(effective)

        # seven surfaces: canonically equal across paths
        self.assertEqual(dict(rt_persona.cognition), dict(rt_effective.cognition))
        self.assertEqual(dict(rt_persona.config), dict(rt_effective.config))
        self.assertEqual(dict(rt_persona.overrides), dict(rt_effective.overrides))
        self.assertEqual(dict(rt_persona.imports), dict(rt_effective.imports))
        self.assertEqual(dict(rt_persona.inheritance), dict(rt_effective.inheritance))
        self.assertEqual(dict(rt_persona.visibility), dict(rt_effective.visibility))
        self.assertEqual(dict(rt_persona.capabilities), dict(rt_effective.capabilities))
        self.assertIsNone(rt_persona.profile)
        self.assertIsNone(rt_effective.profile)

        # metadata superset: every authored key survives envelope resolution
        # with its authored value (inline wins over derived defaults)
        for authored_surface, resolved in (
            (persona_ir.identity, effective.identity_metadata),
            (persona_ir.governance, effective.governance_metadata),
            (persona_ir.compatibility, effective.compatibility_metadata),
        ):
            authored = {k: value_to_python(v) for k, v in authored_surface.items()}
            envelope = {k: value_to_python(v) for k, v in resolved.items()}
            for key, val in authored.items():
                self.assertEqual(envelope.get(key), val, key)

        # and the superset is real: the default profile injects a derived
        # owner key absent from the authored identity block
        self.assertEqual(
            set(effective.identity_metadata) - set(persona_ir.identity), {"owner"}
        )
        self.assertIn("auditability", effective.governance_metadata)
        self.assertIn("provider_tier", effective.compatibility_metadata)

    def test_round_trip_hydration_stability(self):
        layer = RuntimeHydrationLayer()
        _, file_ir1 = _build(PERSONA_SRC)
        persona1 = file_ir1.personas["Analyst@1.0"]
        hydrate1 = layer.hydrate_persona(persona1).to_canonical_dict()

        raised = raise_chord_file(file_ir1)
        _, file_ir2 = _build(raised)
        persona2 = file_ir2.personas["Analyst@1.0"]
        hydrate2 = layer.hydrate_persona(persona2).to_canonical_dict()

        self.assertEqual(hydrate2, hydrate1)

    def test_canonical_json_round_trips(self):
        _, file_ir = _build(PERSONA_SRC)
        analyst = file_ir.personas["Analyst@1.0"]
        rt = RuntimeHydrationLayer().hydrate_persona(analyst)

        parsed = json.loads(rt.to_canonical_json())
        self.assertEqual(parsed, rt.to_canonical_dict())

    def test_ordering_index_default_and_override(self):
        _, file_ir = _build(PERSONA_SRC)
        analyst = file_ir.personas["Analyst@1.0"]
        layer = RuntimeHydrationLayer()

        self.assertEqual(layer.hydrate_persona(analyst).ordering_index, 0)
        self.assertEqual(
            layer.hydrate_persona(analyst, ordering_index=3).ordering_index, 3
        )

    def test_persona_context_default_runtime_persona_is_none(self):
        # Trailing defaulted field: 4-arg positional construction stays safe.
        context = RuntimePersonaContext("p", {}, (), 0)
        self.assertIsNone(context.runtime_persona)
        self.assertEqual(
            set(context.to_canonical_dict()),
            {"name", "inheritance_chain", "ordering_index"},
        )


# ---------------------------------------------------------------------------
# C. Safety
# ---------------------------------------------------------------------------
class TestHydrationSafety(unittest.TestCase):
    def test_no_uses_surface(self):
        self.assertNotIn("uses", RuntimePersona.__dataclass_fields__)
        _, file_ir = _build(PERSONA_SRC)
        analyst = file_ir.personas["Analyst@1.0"]
        rt = RuntimeHydrationLayer().hydrate_persona(analyst)
        self.assertFalse(hasattr(rt, "uses"))

    def test_no_injected_metadata_surfaces(self):
        _, file_ir = _build(PERSONA_SRC)
        analyst = file_ir.personas["Analyst@1.0"]
        rt = RuntimeHydrationLayer().hydrate_persona(analyst)

        # Hydrated surface key sets match the authored PersonaIR key sets
        # exactly — no registry/org/security-posture metadata can appear
        # (provenance: AUTHORED hydrates; INJECTED never reaches hydration).
        self.assertEqual(set(rt.identity), set(analyst.identity))
        self.assertEqual(set(rt.governance), set(analyst.governance))
        self.assertEqual(set(rt.compatibility), set(analyst.compatibility))
        self.assertEqual(set(rt.imports), set(analyst.imports))
        self.assertEqual(set(rt.inheritance), set(analyst.inheritance))
        self.assertEqual(set(rt.visibility), set(analyst.visibility))
        self.assertEqual(set(rt.capabilities), set(analyst.capabilities))
        self.assertEqual(set(rt.overrides), {"Base@1.0"})

    def test_hydration_does_not_mutate_persona_ir(self):
        _, file_ir = _build(PERSONA_SRC)
        analyst = file_ir.personas["Analyst@1.0"]
        snapshot = repr(analyst)

        layer = RuntimeHydrationLayer()
        layer.hydrate_persona(analyst)
        layer.hydrate_persona(analyst, ordering_index=1)

        self.assertEqual(repr(analyst), snapshot)

    def test_hydration_does_not_mutate_effective_ir(self):
        persona_ir, effective = _build_effective(PERSONA_SRC)
        snapshot_persona = repr(persona_ir)
        snapshot_effective = repr(effective)

        RuntimeHydrationLayer().hydrate_persona_effective(effective)

        self.assertEqual(repr(persona_ir), snapshot_persona)
        self.assertEqual(repr(effective), snapshot_effective)


# ---------------------------------------------------------------------------
# D. Scena integration
# ---------------------------------------------------------------------------
class TestScenaPersonaIntegration(unittest.TestCase):
    def setUp(self):
        self.layer = RuntimeHydrationLayer(timestamp="t0")
        self.effective_ir = build_scena_effective_ir()
        self.hub = build_k4_hub()
        _, self.analyst_effective = _build_effective(PERSONA_SRC)

    def test_hydrate_embeds_runtime_persona(self):
        scena = self.layer.hydrate(
            self.effective_ir, self.hub, persona_effective_ir=self.analyst_effective
        )

        self.assertIsNotNone(scena.persona)
        runtime_persona = scena.persona.runtime_persona
        self.assertIsInstance(runtime_persona, RuntimePersona)
        self.assertEqual(runtime_persona.persona_id, "Analyst@1.0")
        self.assertIsNone(runtime_persona.profile)
        # resolved persona surfaces ride along in the embedded persona
        self.assertEqual(
            dict(runtime_persona.cognition),
            {
                "description": "Analyst persona",
                "reasoning_modality": "analytical",
            },
        )
        self.assertEqual(runtime_persona.identity.get("role"), "analyst")
        self.assertEqual(
            dict(runtime_persona.capabilities), {"requires": ["risk-analysis"]}
        )
        # canonical persona dict gains the runtime_persona key
        canonical = scena.persona.to_canonical_dict()
        self.assertIn("runtime_persona", canonical)
        self.assertEqual(canonical["runtime_persona"], runtime_persona.to_canonical_dict())
        # extended structure still passes the unchanged Batch I validation
        validate_runtime_scena(scena)

    def test_hydration_key_mismatch_raises(self):
        _, other_effective = _build_effective(
            'persona > Other@2.0 {\n    cognition {\n        description: "Other"\n    }\n}\n',
            persona_key="Other@2.0",
        )
        with self.assertRaises(PersonaHydrationError):
            self.layer.hydrate(
                self.effective_ir, self.hub, persona_effective_ir=other_effective
            )

    def test_no_kwarg_preserves_batch_i_shape(self):
        scena = self.layer.hydrate(self.effective_ir, self.hub)

        self.assertIsNotNone(scena.persona)
        self.assertIsNone(scena.persona.runtime_persona)
        self.assertEqual(
            set(scena.persona.to_canonical_dict()),
            {"name", "inheritance_chain", "ordering_index"},
        )

    def test_scena_hydration_deterministic_with_persona(self):
        scena1 = self.layer.hydrate(
            self.effective_ir, self.hub, persona_effective_ir=self.analyst_effective
        )
        scena2 = self.layer.hydrate(
            self.effective_ir, self.hub, persona_effective_ir=self.analyst_effective
        )
        self.assertEqual(scena1.to_canonical_dict(), scena2.to_canonical_dict())


if __name__ == "__main__":
    unittest.main()