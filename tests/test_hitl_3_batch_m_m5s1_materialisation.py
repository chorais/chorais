"""HITL-3 Batch M — M.5.1 Persona Materialisation tests.

Covers the M.5.1 stage:

- Golden: declared persona cognition surfaces (weights, behaviour_modes,
  hooks, memory) materialise faithfully through the delegated stdlib path and
  the chord effective path; the fabricated adapter constants (weights
  ``{"base": 1.0}``, ``default`` behaviour mode, ``working_set`` memory) are
  retired in favour of derivation from the declared fields.
- Engine compatibility: the derived surfaces compose through the live
  cognition subsystem engines (weights / behaviour / hooks / memory) without
  error, proving the derived shapes match the engine contracts.
- Dark: undeclared surfaces are omitted (no fabrication) and semantic
  violations fail loudly at materialisation (M-S9 loud-fail family).
- Integration: the production hydration caller feeds the scena's co-declared
  persona through the effective builder (K.4 kwarg; MP-6,
  docs/design/cognition/m3-mutation-proposals.md) while external persona
  references keep the exact Batch I payload-only shape.

Grammar note: cognition blocks use colon forms; config identity uses the
space form (Batch K hardened-grammar conventions).
"""

from __future__ import annotations

import copy
from pathlib import Path

import pytest

from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.parser.ast import parse_chord_text

from cognition.behaviour.engine import BehaviourEngine
from cognition.engine.contracts import ExecutionContext, GovernanceContext
from cognition.hooks.runtime import HookOrchestrationRuntime
from cognition.memory.manager import EphemeralMemoryManager
from cognition.persona.model import PersonaDefinition
from cognition.registry.chord_adapter import (
    ChordAdapterError,
    _derive_behaviour_config,
    _derive_hooks_config,
    _derive_memory_spec,
    _derive_weights,
    _persona_model_payload,
    materialize_persona_ir,
)
from cognition.registry.resolve import resolve_reference
from cognition.weights.engine import WeightCompositionEngine

from chorais.cli.runtime_cli import load_effective_ir, run_runtime_pipeline
from chorais.runtime.hydration import RuntimePersona

from tests.fixtures.governance.canonical_fixtures import (
    canonical_postures,
    canonical_profiles,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
ANALYST_PATH = (
    REPO_ROOT / "standard_library" / "personas" / "core" / "analyst" / "1.0.0" / "analyst.chord"
)

EXPECTED_ANALYST_WEIGHTS = {
    "logical_structure": 1.0,
    "consistency_checking": 0.9,
    "argument_decomposition": 0.8,
}
EXPECTED_ANALYST_HOOKS = {
    "before_reasoning": ["check_input_shape", "initialise_contradiction_map"],
    "after_reasoning": ["summarise_findings", "validate_structure"],
}
EXPECTED_ANALYST_MEMORY = {
    "scope": "node",
    "retention": "ephemeral",
    "fields": [{"name": "contradiction_map"}, {"name": "structural_notes"}],
}


# ---------------------------------------------------------------------------
# Fixtures / helpers
# ---------------------------------------------------------------------------


def _stdlib_analyst_persona_ir():
    """Parse the stdlib analyst persona into its raw ``PersonaIR``."""
    source = ANALYST_PATH.read_text(encoding="utf-8")
    ast = parse_chord_text(source, filename=str(ANALYST_PATH))
    file_ir = IRBuilder().build_file_ir(ast)
    return next(iter(file_ir.personas.values()))


def _materialise_inline_persona(source: str, persona_key: str):
    ast = parse_chord_text(source, filename="inline.chord")
    file_ir = IRBuilder().build_file_ir(ast)
    return materialize_persona_ir(file_ir.personas[persona_key])


def _execution_context() -> ExecutionContext:
    return ExecutionContext(
        execution_id="exec-m5s1",
        request_id="req-m5s1",
        input_payload={},
        user_intent="analysis",
        risk_level="high",
        cluster_type=None,
        governance=GovernanceContext(profile_id="p", policy_version="v", rights={}),
        determinism_seed="seed",
        routing_metadata={},
    )


# Co-declared persona + scena: the persona the scena depends on is declared in
# the same source file, so the production hydration caller can feed its
# effective IR through the K.4 kwarg.
M5S1_CHORD = """\
persona > Analyst@1.0 {
  cognition {
    description: "Analyst persona"

    weights {
      base {
        logical_structure: 1.0
        consistency_checking: 0.9
      }
    }

    behaviour_modes {
      strict_analysis {
        description: "Applies maximum structural rigor."

        triggers: [
          { type: "high_risk", threshold: 0.7 }
        ]
      }
    }

    hooks {
      before_reasoning: ["check_input_shape"]
      after_reasoning: ["validate_structure"]
    }

    memory {
      scope: "node"
      retention: "ephemeral"
      fields {
        contradiction_map: "object"
      }
    }
  }
  config {
    identity { role "analyst" }
  }
}

profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > FlowM5S1@1.0 {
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

# Batch-I-style scena whose persona dependency is external (hub-resolved, no
# co-declared persona): must keep the exact payload-only hydration shape.
EXTERNAL_PERSONA_CHORD = """\
profile chorais@1.0 {
  posture: "chorais@1.0.0"
  compatibility: { postures ["chorais@1.0.0"] }
}
assembly Main@1.0 {}
chorus > Suite@1.0 {
  assemblies { main Main@1.0 }
}

scena > FlowExt@1.0 {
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


# ---------------------------------------------------------------------------
# Golden — IR (stdlib) path
# ---------------------------------------------------------------------------


class TestGoldenIRPathMaterialisation:
    def test_ir_path_derives_declared_surfaces(self):
        model = materialize_persona_ir(_stdlib_analyst_persona_ir())

        assert model.weights == EXPECTED_ANALYST_WEIGHTS
        assert model.behaviour_config == {"active_modes": ["strict_analysis"]}
        assert model.hooks_config == EXPECTED_ANALYST_HOOKS
        assert model.memory_spec == EXPECTED_ANALYST_MEMORY

    def test_ir_path_declared_surfaces_remain_cognition_carried(self):
        model = materialize_persona_ir(_stdlib_analyst_persona_ir())

        weights = model.cognition["weights"]
        assert weights["base"]["logical_structure"] == 1.0
        # dynamic_rules have no engine consumer; they must remain verbatim.
        assert "dynamic_rules" in weights
        modes = model.cognition["behaviour_modes"]
        assert modes["strict_analysis"]["triggers"] == [
            {"type": "high_risk", "threshold": 0.7}
        ]
        assert model.cognition["memory"]["fields"]["contradiction_map"] == "object"

    def test_ir_path_no_fabricated_surfaces_remain(self):
        model = materialize_persona_ir(_stdlib_analyst_persona_ir())

        assert model.persona_id == "analyst"
        # The fabricated defaults are gone: no synthetic "default" mode and no
        # synthetic trigger conditions.
        assert "triggers" not in model.behaviour_config
        assert model.behaviour_config["active_modes"] == ["strict_analysis"]

    def test_delegated_resolution_path_derives_declared_surfaces(self):
        model = resolve_reference(
            kind="persona",
            reference="stdlib:analyst@1.0.0",
            repo_root=REPO_ROOT,
        )

        assert model.persona_id == "analyst"
        assert model.weights == EXPECTED_ANALYST_WEIGHTS
        assert model.behaviour_config == {"active_modes": ["strict_analysis"]}
        assert model.hooks_config == EXPECTED_ANALYST_HOOKS
        assert model.memory_spec == EXPECTED_ANALYST_MEMORY


# ---------------------------------------------------------------------------
# Golden — effective path
# ---------------------------------------------------------------------------


class TestGoldenEffectivePathMaterialisation:
    @staticmethod
    def _effective_analyst_model():
        """Build the stdlib analyst through the effective path.

        Stdlib personas carry the Batch K default-profile injection
        (``chorais@1.0``), so effective building requires the canonical
        governance context — the same patch pattern as the K.4 hydration
        test helper (``_build_effective``).
        """
        source = ANALYST_PATH.read_text(encoding="utf-8")
        ast = parse_chord_text(source, filename=str(ANALYST_PATH))
        file_ir = IRBuilder().build_file_ir(ast)
        patched = copy.deepcopy(file_ir)
        if not patched.profiles:
            patched.profiles = canonical_profiles()
        if not patched.postures:
            patched.postures = canonical_postures()
        persona_ir = next(iter(patched.personas.values()))
        effective = EffectiveIRBuilder(patched).build_effective_persona(persona_ir)
        return PersonaDefinition.load_from_dict(_persona_model_payload(effective))

    def test_effective_path_derives_declared_surfaces(self):
        model = self._effective_analyst_model()

        assert model.weights == EXPECTED_ANALYST_WEIGHTS
        assert model.behaviour_config == {"active_modes": ["strict_analysis"]}
        assert model.hooks_config == EXPECTED_ANALYST_HOOKS
        assert model.memory_spec == EXPECTED_ANALYST_MEMORY

    def test_effective_path_governance_spec_unchanged(self):
        model = self._effective_analyst_model()

        # The effective path's X.8 metadata-family governance_spec carriage is
        # pre-existing behaviour (recorded M.3 finding); M.5.1 does not alter it.
        assert model.governance_spec is not None
        assert "profile" in model.governance_spec


# ---------------------------------------------------------------------------
# Engine compatibility of the derived shapes
# ---------------------------------------------------------------------------


class TestDerivedSurfacesEngineCompatibility:
    def test_weights_engine_consumes_derived_weights(self):
        model = materialize_persona_ir(_stdlib_analyst_persona_ir())
        composed = WeightCompositionEngine().compose_persona_weights(
            model, _execution_context()
        )

        # M.5.4.D-2 (DP-C5-P1, G-1 ruling Option A Engine-Composed): declared
        # dynamic rules now contribute to effective-weight composition. The
        # M.5.1-era expectation (composed == declared base verbatim) encoded
        # the retired never-executed semantics and is re-baselined here: the
        # context carries risk_level="high", firing analyst's declared risk
        # rule (consistency_checking +0.3). user_intent="analysis" matches no
        # declared branch and cluster_type=None adds no cluster bias.
        assert composed["logical_structure"] == pytest.approx(1.0)
        assert composed["argument_decomposition"] == pytest.approx(0.8)
        assert composed["consistency_checking"] == pytest.approx(1.2)
        assert composed["intent_bias"] == pytest.approx(0.1)
        assert composed["risk_bias"] == pytest.approx(0.1)
        assert "cluster_bias" not in composed

    def test_behaviour_engine_lists_declared_modes_without_invented_triggers(self):
        model = materialize_persona_ir(_stdlib_analyst_persona_ir())
        state = BehaviourEngine().evaluate_pre_execution_behaviour(
            model, _execution_context()
        )

        assert state["active_modes"] == ["strict_analysis"]
        # No trigger projection is authorised (D-2): declared typed triggers
        # have no defined mapping onto the engine's string-equality model, so
        # no mode is silently marked triggered.
        assert state["triggered_modes"] == []

    def test_memory_manager_consumes_derived_spec(self):
        model = materialize_persona_ir(_stdlib_analyst_persona_ir())
        snapshot = EphemeralMemoryManager().allocate_persona_scope(
            "exec-m5s1", model.persona_id, model.memory_spec
        )

        assert snapshot["scope"] == "node"
        assert snapshot["retention"] == "ephemeral"
        assert snapshot["state"] == {
            "contradiction_map": None,
            "structural_notes": None,
        }

    def test_hook_runtime_consumes_derived_config(self):
        model = materialize_persona_ir(_stdlib_analyst_persona_ir())
        payload = HookOrchestrationRuntime().run_persona_before(
            model, _execution_context()
        )

        assert payload["executed_hooks"] == EXPECTED_ANALYST_HOOKS["before_reasoning"]


# ---------------------------------------------------------------------------
# Dark — omission and loud failure
# ---------------------------------------------------------------------------


class TestDarkDerivedSurfaceOmission:
    def test_undeclared_surfaces_are_omitted(self):
        model = _materialise_inline_persona(
            'persona > Plain@1.0 {\n    cognition {\n        description: "Plain persona"\n    }\n}\n',
            "Plain@1.0",
        )

        assert model.weights is None
        assert model.behaviour_config is None
        assert model.hooks_config is None
        assert model.memory_spec is None

    def test_weights_without_base_are_omitted(self):
        assert (
            _derive_weights({"weights": {"dynamic_rules": {"user_intent": {}}}})
            is None
        )


class TestDarkLoudFailures:
    def test_non_numeric_base_weight_fails_loudly(self):
        with pytest.raises(ChordAdapterError, match="not numeric"):
            _derive_weights({"weights": {"base": {"x": "oops"}}})

    def test_boolean_base_weight_fails_loudly(self):
        with pytest.raises(ChordAdapterError, match="not numeric"):
            _derive_weights({"weights": {"base": {"x": True}}})

    def test_non_mapping_declared_weights_fail_loudly(self):
        with pytest.raises(ChordAdapterError, match="weights must be a mapping"):
            _derive_weights({"weights": "oops"})

    def test_non_mapping_base_fails_loudly(self):
        with pytest.raises(ChordAdapterError, match="base must be a mapping"):
            _derive_weights({"weights": {"base": "oops"}})

    def test_non_mapping_behaviour_modes_fail_loudly(self):
        with pytest.raises(ChordAdapterError, match="behaviour_modes must be a mapping"):
            _derive_behaviour_config({"behaviour_modes": "oops"})

    def test_non_list_hook_stage_fails_loudly(self):
        with pytest.raises(ChordAdapterError, match="must be a list"):
            _derive_hooks_config({"hooks": {"before_reasoning": "pre_persona"}})

    def test_invalid_memory_fields_form_fails_loudly(self):
        with pytest.raises(ChordAdapterError, match="fields must be a mapping or list"):
            _derive_memory_spec({"memory": {"fields": "oops"}})


# ---------------------------------------------------------------------------
# Integration — production hydration caller feeds the K.4 kwarg (MP-6)
# ---------------------------------------------------------------------------


class TestRuntimePipelinePersonaHydration:
    def test_co_declared_persona_is_embedded_as_runtime_persona(self, tmp_path):
        chord = tmp_path / "flow_m5s1.chord"
        chord.write_text(M5S1_CHORD, encoding="utf-8")

        result = run_runtime_pipeline(str(chord), mode="new", timestamp="t0")
        runtime_scena = result["runtime_scena"]

        assert runtime_scena.persona is not None
        runtime_persona = runtime_scena.persona.runtime_persona
        assert isinstance(runtime_persona, RuntimePersona)
        assert runtime_persona.persona_id == "Analyst@1.0"
        # Authored cognition reaches the envelope instead of dying at the
        # hydration seam (CG-AT-2 / MP-6).
        assert runtime_persona.cognition["description"] == "Analyst persona"
        assert runtime_persona.cognition["weights"]["base"]["logical_structure"] == 1.0
        assert runtime_persona.cognition["behaviour_modes"]["strict_analysis"][
            "triggers"
        ] == [{"type": "high_risk", "threshold": 0.7}]
        assert runtime_persona.identity.get("role") == "analyst"
        # The extended structure still passes the unchanged Batch I validation.
        assert result["validation_report"].is_valid is True

    def test_external_persona_keeps_batch_i_payload_only_shape(self, tmp_path):
        chord = tmp_path / "flow_ext.chord"
        chord.write_text(EXTERNAL_PERSONA_CHORD, encoding="utf-8")

        result = run_runtime_pipeline(str(chord), mode="new", timestamp="t0")
        runtime_scena = result["runtime_scena"]

        assert runtime_scena.persona is not None
        assert runtime_scena.persona.runtime_persona is None

    def test_load_effective_ir_public_contract_preserved(self, tmp_path):
        chord = tmp_path / "flow_m5s1.chord"
        chord.write_text(M5S1_CHORD, encoding="utf-8")

        effective_ir = load_effective_ir(str(chord))
        assert effective_ir.name == "FlowM5S1"
        assert effective_ir.version == "1.0"

    def test_pipeline_deterministic_with_embedded_persona(self, tmp_path):
        chord = tmp_path / "flow_m5s1.chord"
        chord.write_text(M5S1_CHORD, encoding="utf-8")

        first = run_runtime_pipeline(str(chord), mode="new", timestamp="t0")
        second = run_runtime_pipeline(str(chord), mode="new", timestamp="t0")

        assert (
            first["runtime_scena"].to_canonical_dict()
            == second["runtime_scena"].to_canonical_dict()
        )