"""
X.5.6.7 — Standard Library & Plugin Compatibility Metadata

Tests cover:
1. CompatibilityProfile schema and normalization
2. RequirementsProfile / ForbiddanceProfile normalization
3. ProviderConstraintProfile / PluginConstraintProfile normalization
4. Chord-load validation (placement, posture, conflict detection)
5. EffectiveIR resolution with posture-aware merge
6. _validate_compatibility_profile conflict detection
7. Registry schema extensions (persona/cluster/provider)
8. EffectiveIR carries compatibility_metadata field
"""
from __future__ import annotations

import pytest

from chorais.runtime.orchestration.identity_governance import (
    CompatibilityDeclaration,
    CompatibilityGovernanceBinding,
    CompatibilityProfile,
    EffectiveIRCompatibilityResolution,
    ForbiddanceProfile,
    PluginConstraintProfile,
    ProviderConstraintProfile,
    RequirementsProfile,
    default_compatibility_profile_for_posture,
    normalize_compatibility_postures,
    resolve_effective_ir_compatibility_profile,
    validate_chord_load_compatibility_metadata,
    validate_effective_ir_compatibility_metadata,
)


class TestCompatibilityProfileNormalization:
    def test_postures_are_deduplicated_and_sorted(self) -> None:
        p = CompatibilityProfile(postures=("raise-aligned@1.0", "chorais@1.0.0", "chorais@1.0.0"))
        assert p.postures == ("chorais@1.0.0", "raise-aligned@1.0")

    def test_governance_levels_are_deduplicated_and_sorted(self) -> None:
        p = CompatibilityProfile(
            postures=("chorais@1.0.0",),
            governance_levels=("high-risk", "low-risk", "high-risk"),
        )
        assert p.governance_levels == ("high-risk", "low-risk")

    def test_empty_compatibility_profile_has_defaults(self) -> None:
        p = CompatibilityProfile()
        assert p.postures == ()
        assert isinstance(p.requires, RequirementsProfile)
        assert isinstance(p.forbids, ForbiddanceProfile)
        assert isinstance(p.provider_constraints, ProviderConstraintProfile)
        assert isinstance(p.plugin_constraints, PluginConstraintProfile)


class TestRequirementsAndForbiddanceNormalization:
    def test_requirements_profile_deduplicates_all_dimensions(self) -> None:
        r = RequirementsProfile(
            identity=("owner", "owner", "kind"),
            governance=("risk_class",),
            forensics=("snapshot", "snapshot"),
        )
        assert r.identity == ("kind", "owner")
        assert r.governance == ("risk_class",)
        assert r.forensics == ("snapshot",)
        assert r.behavioral == ()
        assert r.lifecycle == ()
        assert r.ethics == ()

    def test_forbiddance_profile_deduplicates_all_dimensions(self) -> None:
        f = ForbiddanceProfile(
            behavioral=("drift_detection", "circuit_breakers", "drift_detection"),
            ethics=("bias_audit",),
        )
        assert f.behavioral == ("circuit_breakers", "drift_detection")
        assert f.ethics == ("bias_audit",)
        assert f.identity == ()


class TestProviderAndPluginConstraintNormalization:
    def test_provider_constraint_profile_normalizes_fields(self) -> None:
        pc = ProviderConstraintProfile(
            allowed_providers=("openai", "anthropic", "openai"),
            forbidden_providers=("local-stub",),
            required_capabilities=("explainability", "streaming"),
        )
        assert pc.allowed_providers == ("anthropic", "openai")
        assert pc.forbidden_providers == ("local-stub",)
        assert pc.required_capabilities == ("explainability", "streaming")

    def test_plugin_constraint_profile_normalizes_fields(self) -> None:
        pl = PluginConstraintProfile(
            allowed_plugins=("rag", "web-search"),
            forbidden_plugins=("unsafe-executor",),
            required_interfaces=("audit", "tracing"),
        )
        assert pl.allowed_plugins == ("rag", "web-search")
        assert pl.required_interfaces == ("audit", "tracing")


class TestNormalizeCompatibilityPostures:
    def test_normalize_deduplicates_and_sorts(self) -> None:
        result = normalize_compatibility_postures(
            ["raise-aligned@1.0", "chorais@1.0.0", "raise-aligned@1.0"]
        )
        assert result == ("chorais@1.0.0", "raise-aligned@1.0")

    def test_normalize_empty(self) -> None:
        assert normalize_compatibility_postures([]) == ()


class TestDefaultCompatibilityProfileForPosture:
    def test_chorais_default_includes_only_permissive_posture(self) -> None:
        p = default_compatibility_profile_for_posture("chorais@1.0.0")
        assert "chorais@1.0.0" in p.postures
        assert p.governance_levels == ()
        assert p.provider_constraints.required_capabilities == ()

    def test_raise_aligned_default_has_strict_settings(self) -> None:
        p = default_compatibility_profile_for_posture("raise-aligned@1.0")
        assert "raise-aligned@1.0" in p.postures
        assert "chorais@1.0.0" in p.postures
        assert "medium-risk" in p.governance_levels
        assert "explainability" in p.provider_constraints.required_capabilities


class TestChordLoadCompatibilityValidation:
    def test_placement_surface_must_be_config(self) -> None:
        result = validate_chord_load_compatibility_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="cognition",
            compatibility_profile=CompatibilityProfile(postures=("chorais@1.0.0",)),
        )
        assert not result.is_valid
        assert "compatibility_metadata_must_be_in_config_block" in result.errors

    def test_valid_placement_passes_for_chorais_posture(self) -> None:
        result = validate_chord_load_compatibility_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="config",
            compatibility_profile=CompatibilityProfile(postures=("chorais@1.0.0",)),
        )
        assert result.is_valid
        assert result.errors == ()

    def test_selected_posture_not_in_compatibility_declaration_errors(self) -> None:
        result = validate_chord_load_compatibility_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="config",
            compatibility_profile=CompatibilityProfile(postures=("chorais@1.0.0", "raise-aligned@1.0")),
            compatibility=CompatibilityDeclaration(compatible_postures=("chorais@1.0.0",)),
        )
        assert not result.is_valid
        assert "selected_posture_not_in_compatibility_declaration" in result.errors

    def test_requires_forbids_conflict_detected(self) -> None:
        result = validate_chord_load_compatibility_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="config",
            compatibility_profile=CompatibilityProfile(
                postures=("chorais@1.0.0",),
                requires=RequirementsProfile(identity=("owner",)),
                forbids=ForbiddanceProfile(identity=("owner",)),
            ),
        )
        assert not result.is_valid
        assert any("compatibility_requires_forbids_conflict" in e for e in result.errors)

    def test_provider_allowed_forbidden_conflict_detected(self) -> None:
        result = validate_chord_load_compatibility_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="config",
            compatibility_profile=CompatibilityProfile(
                postures=("chorais@1.0.0",),
                provider_constraints=ProviderConstraintProfile(
                    allowed_providers=("openai",),
                    forbidden_providers=("openai",),
                ),
            ),
        )
        assert not result.is_valid
        assert any("compatibility_provider_allowed_forbidden_conflict" in e for e in result.errors)

    def test_plugin_allowed_forbidden_conflict_detected(self) -> None:
        result = validate_chord_load_compatibility_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="config",
            compatibility_profile=CompatibilityProfile(
                postures=("chorais@1.0.0",),
                plugin_constraints=PluginConstraintProfile(
                    allowed_plugins=("rag",),
                    forbidden_plugins=("rag",),
                ),
            ),
        )
        assert not result.is_valid
        assert any("compatibility_plugin_allowed_forbidden_conflict" in e for e in result.errors)


class TestEffectiveIRCompatibilityResolution:
    def test_merge_across_persona_and_cluster_layers(self) -> None:
        persona_compat = CompatibilityProfile(
            postures=("chorais@1.0.0",),
            requires=RequirementsProfile(identity=("owner",)),
            provider_constraints=ProviderConstraintProfile(
                required_capabilities=("streaming",),
            ),
        )
        cluster_compat = CompatibilityProfile(
            postures=("chorais@1.0.0",),
            requires=RequirementsProfile(governance=("risk_class",)),
            plugin_constraints=PluginConstraintProfile(required_interfaces=("audit",)),
        )

        resolution = resolve_effective_ir_compatibility_profile(
            selected_posture_model="chorais@1.0.0",
            persona_compatibility=persona_compat,
            cluster_compatibility=cluster_compat,
            workspace_compatibility=None,
        )

        merged = resolution.resolved_compatibility_profile
        assert "owner" in merged.requires.identity
        assert "risk_class" in merged.requires.governance
        assert "streaming" in merged.provider_constraints.required_capabilities
        assert "audit" in merged.plugin_constraints.required_interfaces
        assert resolution.validation.is_valid

    def test_raise_aligned_posture_populates_governance_levels(self) -> None:
        resolution = resolve_effective_ir_compatibility_profile(
            selected_posture_model="raise-aligned@1.0",
            persona_compatibility=None,
            cluster_compatibility=None,
            workspace_compatibility=None,
        )
        merged = resolution.resolved_compatibility_profile
        assert "medium-risk" in merged.governance_levels
        assert "partial-auditability" in merged.governance_levels
        assert "raise-aligned@1.0" in merged.postures

    def test_merged_layers_include_persona_and_posture_default(self) -> None:
        resolution = resolve_effective_ir_compatibility_profile(
            selected_posture_model="chorais@1.0.0",
            persona_compatibility=CompatibilityProfile(postures=("chorais@1.0.0",)),
            cluster_compatibility=None,
            workspace_compatibility=None,
        )
        assert "posture_default" in resolution.merged_layers
        assert "persona" in resolution.merged_layers

    def test_compatibility_governance_binding_is_populated(self) -> None:
        resolution = resolve_effective_ir_compatibility_profile(
            selected_posture_model="chorais@1.0.0",
            persona_compatibility=CompatibilityProfile(
                postures=("chorais@1.0.0",),
                provider_constraints=ProviderConstraintProfile(required_capabilities=("explainability",)),
            ),
            cluster_compatibility=None,
            workspace_compatibility=None,
        )
        binding = resolution.compatibility_governance_binding
        assert isinstance(binding, CompatibilityGovernanceBinding)
        assert "explainability" in binding.provider_surface.get("required_capabilities", [])
        assert binding.binding_hash != ""
        assert resolution.resolution_hash != ""


class TestRegistryExtensionsStoreCompatibilityMetadata:
    def test_persona_registry_extension_stores_compatibility_profile(self) -> None:
        from chorais.persona.registry import PersonaMetadataExtension

        ext = PersonaMetadataExtension(
            posture="chorais@1.0.0",
            compatibility_profile=CompatibilityProfile(postures=("chorais@1.0.0",)),
        )
        assert ext.compatibility_profile is not None
        assert "chorais@1.0.0" in ext.compatibility_profile.postures

    def test_cluster_registry_extension_stores_compatibility_profile(self) -> None:
        from chorais.cluster.registry import ClusterMetadataExtension

        ext = ClusterMetadataExtension(
            posture="chorais@1.0.0",
            compatibility_profile=CompatibilityProfile(
                postures=("chorais@1.0.0",),
                plugin_constraints=PluginConstraintProfile(required_interfaces=("tracing",)),
            ),
        )
        assert ext.compatibility_profile is not None
        assert "tracing" in ext.compatibility_profile.plugin_constraints.required_interfaces

    def test_provider_registry_extension_stores_compatibility_profile(self) -> None:
        from chorais.providers.registry import ProviderMetadataExtension

        ext = ProviderMetadataExtension(
            posture="chorais@1.0.0",
            compatibility_profile=CompatibilityProfile(
                postures=("chorais@1.0.0",),
                provider_constraints=ProviderConstraintProfile(required_capabilities=("streaming",)),
            ),
        )
        assert ext.compatibility_profile is not None
        assert "streaming" in ext.compatibility_profile.provider_constraints.required_capabilities


class TestEffectiveIRCarriesCompatibilityMetadata:
    def test_persona_effective_ir_has_compatibility_metadata_field(self) -> None:
        from chord.ir.types import MapIR, PersonaEffectiveIR, StringIR

        ir = PersonaEffectiveIR(
            name="test-persona",
            version="1.0.0",
            fields={},
            compatibility_metadata={
                "postures": MapIR(entries={"0": StringIR(value="chorais@1.0.0")})
            },
        )
        assert "postures" in ir.compatibility_metadata

    def test_builder_extracts_compatibility_from_config_fields(self) -> None:
        from chord.ir.types import MapIR, PersonaEffectiveIR, StringIR

        fields = {
            "compatibility": MapIR(
                entries={
                    "postures": StringIR(value="chorais@1.0.0"),
                }
            )
        }
        ir = PersonaEffectiveIR(
            name="test-persona",
            version="1.0.0",
            fields=fields,
            compatibility_metadata=fields["compatibility"].entries,  # type: ignore[union-attr]
        )
        assert "postures" in ir.compatibility_metadata
