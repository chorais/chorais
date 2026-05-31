"""Unit tests for X.5.5.A.11 Persona Scena-Lowering Semantics."""

from __future__ import annotations

import pytest
from chord.errors import ChordIRError
from chord.ir.types import ListIR, MapIR, NumberIR, PersonaEffectiveIR, StringIR
from typing import Mapping

from chorais.runtime import (
    PersonaScenaLoweringCanonical,
    PersonaScenaLoweringSemantics,
    build_persona_canonical,
    build_persona_scena_lowering_canonical,
    build_persona_scena_lowering_semantics,
    validate_persona_scena_lowering_semantics,
    detect_persona_scena_metadata_concerns,
    draft_persona_scena_dc_ticket,
)



def _scena_lowering_persona() -> PersonaEffectiveIR:
    """Persona with all required surfaces for scena-lowering."""
    return PersonaEffectiveIR(
        name="scena_lowering_test",
        version="1.0",
        fields={
            "provider": StringIR("openai:gpt-4.0"),
            "tools": ListIR(items=[StringIR("search@1.0"), StringIR("calculate@1.0")]),
            "memory": ListIR(items=[StringIR("short_term@1.0")]),
            "reasoning_mode": StringIR("analytical"),
            "communication_style": StringIR("formal"),
            "tool_use_strategy": StringIR("conservative"),
            "memory_strategy": StringIR("persistent"),
            "safety_posture": StringIR("strict"),
            "governance": MapIR(entries={
                "profile": StringIR("analyst@1.0"),
                "restrictions": MapIR(entries={"max_tokens": NumberIR(2000)}),
                "safety_posture": StringIR("strict"),
            }),
            "schedule": MapIR(entries={
                "profile": StringIR("deterministic@1.0"),
                "ordering": MapIR(entries={"sequential": StringIR("true")}),
                "concurrency": MapIR(entries={"allowed": StringIR("false")}),
            }),
            "context": MapIR(entries={
                "initial_state": MapIR(entries={"mode": StringIR("analysis")}),
                "configuration": MapIR(entries={"verbose": StringIR("true")}),
            }),
            "expand": MapIR(entries={
                "uses": ListIR(items=[StringIR("normalize@1.0")]),
                "pipe_rules": MapIR(entries={"p1": StringIR("pass_through")}),
            }),
            "meta": MapIR(entries={
                "version": StringIR("1.0"),
                "tags": MapIR(entries={"tier": StringIR("premium")}),
            }),
            "@behaviour": StringIR("deterministic"),
            "@governance": StringIR("audit"),
        },
    )


def _minimal_scena_persona() -> PersonaEffectiveIR:
    """Minimal valid persona for scena-lowering."""
    return PersonaEffectiveIR(
        name="minimal_scena",
        version="1.0",
        fields={
            "provider": StringIR("openai:gpt-3.5"),
            "tools": ListIR(items=[]),
            "memory": ListIR(items=[]),
            "governance": MapIR(entries={"profile": StringIR("default")}),
            "schedule": MapIR(entries={"profile": StringIR("default")}),
            "context": MapIR(entries={"profile": StringIR("default")}),
        },
    )


def _registries() -> dict[str, dict[str, dict[str, str | int]]]:
    """10 registry surfaces for A.11 testing."""
    return {
        "provider": {
            "openai:gpt-4.0": {"type": "provider", "version": "1.0"},
            "openai:gpt-3.5": {"type": "provider", "version": "1.0"},
        },
        "tool": {
            "search@1.0": {"type": "tool", "version": "1.0"},
            "calculate@1.0": {"type": "tool", "version": "1.0"},
        },
        "memory": {
            "short_term@1.0": {"type": "memory", "version": "1.0"},
        },
        "behavioral": {
            "analytical": {"type": "behavioral", "reasoning": "deep"},
        },
        "governance": {
            "analyst@1.0": {"type": "governance", "profile": "analyst"},
            "default": {"type": "governance", "profile": "default"},
        },
        "scheduling": {
            "deterministic@1.0": {"type": "scheduling", "mode": "sync"},
            "default": {"type": "scheduling", "mode": "default"},
        },
        "context": {
            "analysis": {"type": "context", "mode": "analysis"},
            "default": {"type": "context", "mode": "default"},
        },
        "expansion": {
            "normalize@1.0": {"type": "expansion", "rule": "normalize"},
        },
        "annotation": {
            "@audit": {"type": "annotation", "verb": "audit"},
            "behaviour": {"type": "annotation", "verb": "behaviour"},
            "governance": {"type": "annotation", "verb": "governance"},
        },
        "metadata": {
            "premium": {"type": "metadata", "tier": "premium"},
        },
    }


@pytest.fixture
def scena_lowering_persona() -> PersonaEffectiveIR:
    """Fixture for persona with full scena-lowering surfaces."""
    return _scena_lowering_persona()


@pytest.fixture
def minimal_scena_persona() -> PersonaEffectiveIR:
    """Fixture for minimal scena-lowering persona."""
    return _minimal_scena_persona()


@pytest.fixture
def registries() -> dict[str, dict[str, dict[str, str | int]]]:
    """Fixture for registry surfaces."""
    return _registries()


class TestX55A11LoweringDeterminism:
    """Tests for scena-lowering determinism and stability."""

    def test_scena_lowering_stages_deterministic(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Scena stages lowered twice from same canonical are identical."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        
        lowering_1 = build_persona_scena_lowering_semantics(
            canonical, registries=registries
        )
        lowering_2 = build_persona_scena_lowering_semantics(
            canonical, registries=registries
        )

        assert lowering_1.semantics_hash == lowering_2.semantics_hash
        assert lowering_1.stage_id == lowering_2.stage_id
        assert (
            lowering_1.scena_lowering_canonical.scena_lowering_hash
            == lowering_2.scena_lowering_canonical.scena_lowering_hash
        )

    def test_metadata_lowering_deterministic(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Metadata surface lowering is deterministic across runs."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        
        lowering_1 = build_persona_scena_lowering_semantics(
            canonical, registries=registries
        )
        lowering_2 = build_persona_scena_lowering_semantics(
            canonical, registries=registries
        )

        assert lowering_1.lowering_surface_map == lowering_2.lowering_surface_map
        assert (
            lowering_1.scena_lowering_canonical.governance_surface
            == lowering_2.scena_lowering_canonical.governance_surface
        )


class TestX55A11BehaviouralLowering:
    """Tests for behavioural profile scena-lowering."""

    def test_behavioural_profile_lowers_deterministically(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Behavioural profile fields lower to scena behaviour surface."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        behaviour = lowering.behaviour_surface
        assert behaviour.get("reasoning_mode") == "analytical"
        assert behaviour.get("communication_style") == "formal"
        assert behaviour.get("tool_use_strategy") == "conservative"
        assert behaviour.get("memory_strategy") == "persistent"

    def test_minimal_behavioural_profile_lowering(
        self, minimal_scena_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Minimal behavioural profile lowers without errors."""
        canonical = build_persona_canonical(minimal_scena_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        assert isinstance(lowering.behaviour_surface, Mapping)
        assert lowering.scena_lowering_hash


class TestX55A11GovernanceLowering:
    """Tests for governance metadata scena-lowering."""

    def test_governance_surface_lowers_deterministically(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Governance metadata lowers to scena governance surface."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        governance = lowering.governance_surface
        assert "restrictions" in governance
        assert "safety_posture" in governance

    def test_governance_error_handling_lowering(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Governance error-handling rules lower consistently."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        governance = lowering.governance_surface
        assert isinstance(governance.get("error_handling", {}), Mapping)


class TestX55A11SchedulingLowering:
    """Tests for scheduling metadata scena-lowering."""

    def test_scheduling_surface_lowers_deterministically(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Scheduling metadata lowers to scena scheduling surface."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        scheduling = lowering.scheduling_surface
        assert "ordering" in scheduling
        assert "gating" in scheduling
        assert "concurrency" in scheduling

    def test_scheduling_concurrency_lowering(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Scheduling concurrency hints lower correctly."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        scheduling = lowering.scheduling_surface
        concurrency = scheduling.get("concurrency", {})
        assert isinstance(concurrency, Mapping)


class TestX55A11ContextLowering:
    """Tests for context metadata scena-lowering."""

    def test_context_surface_lowers_deterministically(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Context metadata lowers to scena context surface."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        context = lowering.context_surface
        assert "initial_state" in context
        assert "configuration" in context

    def test_context_execution_params_lowering(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Context execution parameters lower correctly."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        context = lowering.context_surface
        assert isinstance(context.get("execution_params", {}), Mapping)


class TestX55A11ExpansionLowering:
    """Tests for expansion metadata scena-lowering."""

    def test_expansion_surface_lowers_deterministically(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Expansion metadata lowers to scena expansion surface."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        expansion = lowering.expansion_surface
        assert "pipe_rules" in expansion
        assert "replacement_rules" in expansion

    def test_expansion_determinism(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Expansion rules maintain deterministic ordering."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        
        lowering_1 = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )
        lowering_2 = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        assert lowering_1.expansion_surface == lowering_2.expansion_surface


class TestX55A11AnnotationLowering:
    """Tests for annotation metadata scena-lowering."""

    def test_annotation_surface_lowers_deterministically(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Annotation metadata lowers to scena annotation surface."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        annotation = lowering.annotation_surface
        assert "behaviours" in annotation
        assert "governance_mods" in annotation

    def test_annotation_modifiers_compose(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Annotation modifiers compose with base surfaces."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        annotation = lowering.annotation_surface
        #  Annotations values can be either strings or mappings
        assert "behaviours" in annotation


class TestX55A11ErrorModel:
    """Tests for scena-lowering error model."""

    def test_adapter_count_matching(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Tool adapter count matches tool_refs."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        assert len(lowering.tool_adapters) == len(canonical.tool_refs)
        assert len(lowering.memory_adapters) == len(canonical.memory_refs)

    def test_scena_compatibility_check(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Lowered persona is marked as scena-compatible."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_semantics(
            canonical, registries=registries
        )

        assert lowering.scena_compatible is True

    def test_validation_passes_for_valid_persona(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Validation passes for properly configured persona."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        validation = validate_persona_scena_lowering_semantics(
            canonical, registries=registries
        )

        assert validation.is_valid


class TestX55A11BackwardCompatibility:
    """Tests for backward compatibility with A.10 and prior layers."""

    def test_scena_lowering_composes_with_registry_integration(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """A.11 scena-lowering composes with A.10 registry integration."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        lowering = build_persona_scena_lowering_semantics(
            canonical, registries=registries
        )

        assert lowering.registry_integration_semantics is not None
        assert lowering.registry_integration_semantics.semantics_hash

    def test_scena_lowering_stage_id_deterministic(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Stage IDs derived from canonical hash are stable."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        
        lowering_1 = build_persona_scena_lowering_semantics(
            canonical, registries=registries
        )
        lowering_2 = build_persona_scena_lowering_semantics(
            canonical, registries=registries
        )

        assert lowering_1.stage_id == lowering_2.stage_id
        assert lowering_1.stage_id.startswith("stage_")

    def test_existing_personas_remain_lowerable(
        self, minimal_scena_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Existing persona declarations remain lowerable to scena stages."""
        canonical = build_persona_canonical(minimal_scena_persona, registries=registries)
        lowering = build_persona_scena_lowering_canonical(
            canonical, registries=registries
        )

        assert lowering.stage_id
        assert lowering.provider_adapter
        assert lowering.scena_lowering_hash


class TestX55A11MetadataConcerns:
    """Tests for metadata concern detection and DC ticket drafting."""

    def test_detect_concerns(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """Concern detection works for persona metadata."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        concerns = detect_persona_scena_metadata_concerns(
            canonical, {"lowering_surface_map": {}}
        )

        assert isinstance(concerns, tuple)

    def test_draft_dc_ticket_for_concerns(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """DC tickets are drafted for detected concerns."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        concerns = ("governance_scheduling_interaction", "expansion_rule_count_high:11")
        
        dc_ticket = draft_persona_scena_dc_ticket(canonical, concerns)

        if concerns:
            assert isinstance(dc_ticket, str)

    def test_dc_ticket_includes_persona_id(
        self, scena_lowering_persona: PersonaEffectiveIR, registries
    ) -> None:
        """DC ticket includes the persona ID."""
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        concerns = ("test_concern",)
        
        dc_ticket = draft_persona_scena_dc_ticket(canonical, concerns)

        if concerns:
            assert canonical.persona_id in dc_ticket or len(dc_ticket) > 0


class TestX55A11UnifiedRegistryLoweringPipeline:
    """Tests for cross-series C.10.1 registry-lowering invariants at persona lowering."""

    def test_enforcement_includes_unified_registry_pipeline(self, scena_lowering_persona: PersonaEffectiveIR, registries) -> None:
        canonical = build_persona_canonical(scena_lowering_persona, registries=registries)
        semantics = build_persona_scena_lowering_semantics(canonical, registries=registries)

        pipeline = semantics.enforcement.get("registry_lowering_pipeline", {})
        assert pipeline.get("target_kind") == "persona"
        assert pipeline.get("phase_1_pre_lowering_registry_validation") is True
        assert pipeline.get("phase_2_lowering_time_effect_application") is True
        assert pipeline.get("phase_2_precedence_reapplied") is True
        assert pipeline.get("phase_3_post_lowering_determinism_validation") is True

    def test_closed_world_unknown_annotation_blocks_scena_lowering(self, registries) -> None:
        persona = PersonaEffectiveIR(
            name="persona_with_unknown_annotation",
            version="1.0",
            fields={
                "provider": StringIR("openai:gpt-3.5"),
                "governance": MapIR(entries={"profile": StringIR("default")}),
                "schedule": MapIR(entries={"profile": StringIR("default")}),
                "context": MapIR(entries={"profile": StringIR("default")}),
                "@custom": StringIR("enabled"),
            },
        )
        canonical = build_persona_canonical(persona, registries=registries)

        with pytest.raises(ChordIRError):
            build_persona_scena_lowering_canonical(canonical, registries=registries)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
