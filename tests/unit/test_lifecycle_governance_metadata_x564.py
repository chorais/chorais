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
    CompatibilityDeclaration,
    LifecycleGovernanceProfile,
    OwnershipProfile,
    ProvisionProfile,
    PurposeDriftDimension,
    PurposeDriftProfile,
    PurposeDriftSensitivity,
    RecertificationProfile,
    normalize_purpose_drift_dimensions,
    resolve_effective_ir_lifecycle_profile,
    validate_chord_load_lifecycle_metadata,
    validate_effective_ir_lifecycle_metadata,
)
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


class TestLifecycleGovernanceMetadataX564(unittest.TestCase):
    def test_purpose_drift_dimensions_are_strongly_typed(self) -> None:
        dims = normalize_purpose_drift_dimensions(["semantic", "goal", "semantic"])
        self.assertEqual(dims, (PurposeDriftDimension.GOAL, PurposeDriftDimension.SEMANTIC))

    def test_invalid_purpose_drift_dimension_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            normalize_purpose_drift_dimensions(["not-a-dimension"])

    def test_chord_load_lifecycle_requires_config_placement(self) -> None:
        result = validate_chord_load_lifecycle_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="cognition",
            lifecycle_profile=LifecycleGovernanceProfile(),
            compatibility=CompatibilityDeclaration(("chorais@1.0.0",)),
        )
        self.assertFalse(result.is_valid)
        self.assertIn("lifecycle_metadata_must_be_in_config_block", result.errors)

    def test_raise_aligned_requires_lifecycle_ownership_and_recertification(self) -> None:
        profile = LifecycleGovernanceProfile(
            provision=ProvisionProfile(activation_time="immediate", requires_approval=True),
            recertification=RecertificationProfile(required=True, interval="", reviewer_role=""),
            ownership=OwnershipProfile(owner="", attestation_required=True, attestation_interval=""),
            purpose_drift=PurposeDriftProfile(
                enabled=True,
                sensitivity=PurposeDriftSensitivity.MEDIUM,
                dimensions=(PurposeDriftDimension.SEMANTIC,),
                review_interval="30d",
            ),
        )

        result = validate_effective_ir_lifecycle_metadata(
            selected_posture_model="raise-aligned@1.0",
            merged_lifecycle_profile=profile,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
        )

        self.assertFalse(result.is_valid)
        self.assertIn("recertification_interval_required", result.errors)
        self.assertIn("recertification_reviewer_role_required", result.errors)
        self.assertIn("ownership_attestation_interval_required", result.errors)
        self.assertIn("lifecycle_ownership_owner_required_for_posture", result.errors)

    def test_effective_ir_lifecycle_resolution_merges_layers(self) -> None:
        persona_profile = LifecycleGovernanceProfile(
            provision=ProvisionProfile(activation_time="manual", conditions=("ticket_approved",), requires_approval=True),
            recertification=RecertificationProfile(
                interval="60d",
                required=True,
                reviewer_role="security.reviewer",
                conditions=("scope_change",),
            ),
            ownership=OwnershipProfile(owner="ops.team", attestation_required=True, attestation_interval="60d"),
            purpose_drift=PurposeDriftProfile(
                enabled=True,
                sensitivity=PurposeDriftSensitivity.HIGH,
                dimensions=(PurposeDriftDimension.SEMANTIC,),
                review_interval="14d",
            ),
        )
        workspace_profile = LifecycleGovernanceProfile(
            expiry=LifecycleGovernanceProfile().expiry,
            recertification=RecertificationProfile(conditions=("privilege_change",)),
            purpose_drift=PurposeDriftProfile(dimensions=(PurposeDriftDimension.GOAL,)),
        )

        resolution = resolve_effective_ir_lifecycle_profile(
            selected_posture_model="raise-aligned@1.0",
            persona_lifecycle=persona_profile,
            cluster_lifecycle=None,
            workspace_lifecycle=workspace_profile,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
        )

        self.assertTrue(resolution.validation.is_valid)
        self.assertIn("posture_default", resolution.merged_layers)
        self.assertIn("persona", resolution.merged_layers)
        self.assertIn("workspace", resolution.merged_layers)
        self.assertIn(
            "privilege_change",
            resolution.resolved_lifecycle_profile.recertification.conditions,
        )
        self.assertEqual(
            resolution.lifecycle_governance_binding.purpose_drift_surface["declarative_only"],
            True,
        )

    def test_registry_extensions_store_lifecycle_governance_metadata(self) -> None:
        lifecycle_profile = LifecycleGovernanceProfile(
            ownership=OwnershipProfile(owner="ops.team", attestation_required=True, attestation_interval="90d"),
            recertification=RecertificationProfile(
                required=True,
                interval="90d",
                reviewer_role="governance.reviewer",
            ),
        )
        compat = CompatibilityDeclaration(("chorais@1.0.0", "raise-aligned@1.0"))

        persona_registry = PersonaRegistry()
        cluster_registry = ClusterRegistry()
        provider_registry = ProviderRegistry()

        persona_registry.register_metadata_extension(
            "Analyst@1.0",
            PersonaMetadataExtension(
                lifecycle_governance=lifecycle_profile,
                posture="raise-aligned@1.0",
                compatibility=compat,
            ),
        )
        cluster_registry.register_metadata_extension(
            "ReviewCluster@1.0",
            ClusterMetadataExtension(
                lifecycle_governance=lifecycle_profile,
                posture="raise-aligned@1.0",
                compatibility=compat,
            ),
        )
        provider_registry.register_metadata_extension(
            "provider:default",
            ProviderMetadataExtension(
                lifecycle_governance=lifecycle_profile,
                posture="raise-aligned@1.0",
                compatibility=compat,
            ),
        )

        self.assertIsNotNone(
            persona_registry.get_metadata_extension("Analyst@1.0").lifecycle_governance
        )
        self.assertIsNotNone(
            cluster_registry.get_metadata_extension("ReviewCluster@1.0").lifecycle_governance
        )
        self.assertIsNotNone(
            provider_registry.get_metadata_extension("provider:default").lifecycle_governance
        )

    def test_effective_ir_carries_lifecycle_metadata_fields(self) -> None:
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(
                    name="Analyst",
                    version="1.0",
                    cognition={},
                    config={
                        "lifecycle": MapIR(
                            entries={
                                "owner": StringIR("ops.team"),
                                "recertification_interval": StringIR("90d"),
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
                        "lifecycle": MapIR(
                            entries={
                                "owner": StringIR("cluster.owner"),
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
                            "lifecycle": MapIR(
                                entries={
                                    "owner": StringIR("chorus.owner"),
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

        self.assertIn("owner", persona_effective.lifecycle_metadata)
        self.assertIn("owner", cluster_effective.lifecycle_metadata)
        self.assertIn("owner", chorus_effective.lifecycle_metadata)


if __name__ == "__main__":
    unittest.main()
