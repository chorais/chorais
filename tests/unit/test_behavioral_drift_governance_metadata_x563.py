from __future__ import annotations

import unittest

from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import (
    ChordFileIR,
    ChorusIR,
    ClusterIR,
    MapIR,
    MetadataIR,
    PersonaIR,
    StringIR,
)
from chorais.cluster.registry import ClusterMetadataExtension, ClusterRegistry
from chorais.persona.registry import PersonaMetadataExtension, PersonaRegistry
from chorais.providers.registry import ProviderMetadataExtension, ProviderRegistry
from chorais.runtime.orchestration import (
    BehavioralProfile,
    BehavioralRiskScore,
    CompatibilityDeclaration,
    DriftDimension,
    DriftProfile,
    DriftSensitivity,
    ToolConstraintProfile,
    normalize_drift_dimensions,
    resolve_effective_ir_behavioral_profile,
    validate_chord_load_behavioral_metadata,
    validate_effective_ir_behavioral_metadata,
)
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


class TestBehavioralDriftGovernanceMetadataX563(unittest.TestCase):
    def test_drift_dimensions_are_strongly_typed(self) -> None:
        dims = normalize_drift_dimensions(["behavioral", "semantic", "behavioral"])
        self.assertEqual(dims, (DriftDimension.BEHAVIORAL, DriftDimension.SEMANTIC))

    def test_invalid_drift_dimension_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            normalize_drift_dimensions(["not-a-dimension"])

    def test_chord_load_behavioral_requires_config_placement(self) -> None:
        result = validate_chord_load_behavioral_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="cognition",
            behavioral_profile=BehavioralProfile(),
            compatibility=CompatibilityDeclaration(("chorais@1.0.0",)),
        )
        self.assertFalse(result.is_valid)
        self.assertIn("behavioral_metadata_must_be_in_config_block", result.errors)

    def test_effective_ir_behavioral_validation_detects_tool_conflict(self) -> None:
        profile = BehavioralProfile(
            drift_detection=DriftProfile(enabled=True, dimensions=(DriftDimension.BEHAVIORAL,)),
            tool_constraints=ToolConstraintProfile(
                allowed_tools=("web.search",),
                forbidden_tools=("web.search",),
            ),
            risk_score=BehavioralRiskScore.MEDIUM,
        )

        result = validate_effective_ir_behavioral_metadata(
            selected_posture_model="raise-aligned@1.0",
            merged_behavioral_profile=profile,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
        )
        self.assertFalse(result.is_valid)
        self.assertTrue(any(err.startswith("tool_constraint_conflict:") for err in result.errors))

    def test_behavioral_resolution_builds_declarative_circuit_breaker_surface(self) -> None:
        resolution = resolve_effective_ir_behavioral_profile(
            selected_posture_model="raise-aligned@1.0",
            persona_behavioral=BehavioralProfile(
                drift_detection=DriftProfile(
                    enabled=True,
                    sensitivity=DriftSensitivity.HIGH,
                    dimensions=(DriftDimension.BEHAVIORAL,),
                ),
                risk_score=BehavioralRiskScore.HIGH,
            ),
            cluster_behavioral=None,
            workspace_behavioral=None,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
        )

        self.assertTrue(resolution.validation.is_valid)
        self.assertIn("posture_default", resolution.merged_layers)
        self.assertIn("persona", resolution.merged_layers)
        self.assertEqual(
            resolution.behavioral_surface_binding.circuit_breaker_surface["declarative_only"],
            True,
        )

    def test_registry_extensions_store_behavioral_metadata(self) -> None:
        behavioral = BehavioralProfile(
            drift_detection=DriftProfile(
                enabled=True,
                dimensions=(DriftDimension.BEHAVIORAL,),
            )
        )
        compat = CompatibilityDeclaration(("chorais@1.0.0", "raise-aligned@1.0"))

        persona_registry = PersonaRegistry()
        cluster_registry = ClusterRegistry()
        provider_registry = ProviderRegistry()

        persona_registry.register_metadata_extension(
            "Analyst@1.0",
            PersonaMetadataExtension(behavioral=behavioral, posture="raise-aligned@1.0", compatibility=compat),
        )
        cluster_registry.register_metadata_extension(
            "ReviewCluster@1.0",
            ClusterMetadataExtension(behavioral=behavioral, posture="raise-aligned@1.0", compatibility=compat),
        )
        provider_registry.register_metadata_extension(
            "provider:default",
            ProviderMetadataExtension(behavioral=behavioral, posture="raise-aligned@1.0", compatibility=compat),
        )

        self.assertIsNotNone(persona_registry.get_metadata_extension("Analyst@1.0").behavioral)
        self.assertIsNotNone(cluster_registry.get_metadata_extension("ReviewCluster@1.0").behavioral)
        self.assertIsNotNone(provider_registry.get_metadata_extension("provider:default").behavioral)

    def test_effective_ir_carries_behavioral_metadata_fields(self) -> None:
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(
                    name="Analyst",
                    version="1.0",
                    cognition={},
                    config={
                        "behavioral": MapIR(
                            entries={
                                "risk_score": StringIR("high"),
                            }
                        )
                    },
                    profile="base@1.0",
                    profile_refs=["base@1.0"],
                )
            },
            clusters={
                "Review@1.0": ClusterIR(
                    name="Review",
                    version="1.0",
                    cognition={},
                    config={
                        "behavioral": MapIR(
                            entries={
                                "risk_score": StringIR("medium"),
                            }
                        )
                    },
                    profile="base@1.0",
                    profile_refs=["base@1.0"],
                )
            },
            assemblies={},
            choruses={
                "Main@1.0": ChorusIR(
                    name="Main",
                    version="1.0",
                    profile_refs=["base@1.0"],
                    metadata=MetadataIR(
                        values={
                            "behavioral": MapIR(
                                entries={
                                    "risk_score": StringIR("critical"),
                                }
                            )
                        }
                    ),
                )
            },
            profiles=canonical_profiles(),
            postures=canonical_postures(),
        )

        builder = EffectiveIRBuilder(file_ir)
        persona_effective = builder.build_effective_persona(file_ir.personas["Analyst@1.0"])
        cluster_effective = builder.build_effective_cluster(file_ir.clusters["Review@1.0"])
        chorus_effective = builder.build_chorus_effective_ir(file_ir.choruses["Main@1.0"])

        self.assertIn("risk_score", persona_effective.behavioral_metadata)
        self.assertIn("risk_score", cluster_effective.behavioral_metadata)
        self.assertIn("risk_score", chorus_effective.behavioral_metadata)

    def test_raise_aligned_requires_behavioral_profile(self) -> None:
        result = validate_chord_load_behavioral_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="config",
            behavioral_profile=None,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
        )
        self.assertFalse(result.is_valid)
        self.assertIn("behavioral_profile_required_for_posture", result.errors)


if __name__ == "__main__":
    unittest.main()