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
    BiasAuditDimension,
    BiasAuditProfile,
    CompatibilityDeclaration,
    EthicalPosture,
    EthicalProfile,
    GovernanceCommitteeProfile,
    GovernanceKPIProfile,
    HumanInLoopProfile,
    TransparencyLevel,
    TransparencyProfile,
    normalize_bias_audit_dimensions,
    resolve_effective_ir_ethical_profile,
    validate_chord_load_ethical_metadata,
    validate_effective_ir_ethical_metadata,
)
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


class TestEthicalOrganizationalGovernanceMetadataX566(unittest.TestCase):
    def test_bias_audit_dimensions_are_strongly_typed(self) -> None:
        dims = normalize_bias_audit_dimensions(["provider", "semantic", "provider"])
        self.assertEqual(dims, (BiasAuditDimension.PROVIDER, BiasAuditDimension.SEMANTIC))

    def test_invalid_bias_audit_dimension_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            normalize_bias_audit_dimensions(["not-a-dimension"])

    def test_chord_load_ethical_requires_config_placement(self) -> None:
        result = validate_chord_load_ethical_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="cognition",
            ethical_profile=EthicalProfile(),
            compatibility=CompatibilityDeclaration(("chorais@1.0.0",)),
        )
        self.assertFalse(result.is_valid)
        self.assertIn("ethical_metadata_must_be_in_config_block", result.errors)

    def test_effective_ir_ethical_validation_detects_missing_required_fields(self) -> None:
        profile = EthicalProfile(
            ethical_posture=EthicalPosture.CRITICAL,
            bias_audit=BiasAuditProfile(required=True, frequency="", dimensions=(), reviewer_role=""),
            transparency=TransparencyProfile(level=TransparencyLevel.FULL, required_disclosures=()),
            human_in_loop=HumanInLoopProfile(required=True, reviewer_role=""),
            governance_committee=GovernanceCommitteeProfile(committees=()),
            kpi=GovernanceKPIProfile(metrics=("bias-score",), targets={}),
        )

        result = validate_effective_ir_ethical_metadata(
            selected_posture_model="raise-aligned@1.0",
            merged_ethical_profile=profile,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
        )

        self.assertFalse(result.is_valid)
        self.assertIn("bias_audit_frequency_required", result.errors)
        self.assertIn("bias_audit_reviewer_role_required", result.errors)
        self.assertIn("bias_audit_dimensions_required", result.errors)
        self.assertIn("transparency_disclosures_required", result.errors)
        self.assertIn("human_in_loop_reviewer_role_required", result.errors)
        self.assertIn("governance_committee_required_for_critical_posture", result.errors)

    def test_effective_ir_ethical_resolution_merges_layers(self) -> None:
        persona_ethical = EthicalProfile(
            ethical_posture=EthicalPosture.ENHANCED,
            bias_audit=BiasAuditProfile(
                required=True,
                frequency="90d",
                dimensions=(BiasAuditDimension.DEMOGRAPHIC,),
                reviewer_role="ethics.reviewer",
            ),
            transparency=TransparencyProfile(
                level=TransparencyLevel.ENHANCED,
                required_disclosures=("model_origin",),
                conditions=("high_risk",),
            ),
            human_in_loop=HumanInLoopProfile(
                required=True,
                conditions=("high_risk_decision",),
                reviewer_role="human.reviewer",
                review_interval="30d",
            ),
            governance_committee=GovernanceCommitteeProfile(
                committees=("responsible-ai",),
                escalation_path=("responsible-ai", "risk-board"),
            ),
            kpi=GovernanceKPIProfile(
                metrics=("bias-score",),
                targets={"bias-score": 0.95},
            ),
        )
        workspace_ethical = EthicalProfile(
            bias_audit=BiasAuditProfile(dimensions=(BiasAuditDimension.PROVIDER,)),
            transparency=TransparencyProfile(required_disclosures=("limitations",)),
            governance_committee=GovernanceCommitteeProfile(committees=("safety-council",)),
            kpi=GovernanceKPIProfile(metrics=("transparency-completeness",), targets={"transparency-completeness": 0.9}),
        )

        resolution = resolve_effective_ir_ethical_profile(
            selected_posture_model="raise-aligned@1.0",
            persona_ethical=persona_ethical,
            cluster_ethical=None,
            workspace_ethical=workspace_ethical,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
        )

        self.assertTrue(resolution.validation.is_valid)
        self.assertIn("posture_default", resolution.merged_layers)
        self.assertIn("persona", resolution.merged_layers)
        self.assertIn("workspace", resolution.merged_layers)
        self.assertIn(BiasAuditDimension.PROVIDER, resolution.resolved_ethical_profile.bias_audit.dimensions)
        self.assertIn("safety-council", resolution.resolved_ethical_profile.governance_committee.committees)
        self.assertEqual(
            resolution.ethical_governance_binding.posture_surface["declarative_only"],
            True,
        )

    def test_registry_extensions_store_ethical_metadata(self) -> None:
        ethics = EthicalProfile(
            ethical_posture=EthicalPosture.ENHANCED,
            bias_audit=BiasAuditProfile(required=True, frequency="90d", dimensions=(BiasAuditDimension.SEMANTIC,), reviewer_role="ethics.reviewer"),
            transparency=TransparencyProfile(level=TransparencyLevel.ENHANCED, required_disclosures=("model_origin",)),
            human_in_loop=HumanInLoopProfile(required=True, reviewer_role="human.reviewer", review_interval="30d"),
            governance_committee=GovernanceCommitteeProfile(committees=("responsible-ai",)),
            kpi=GovernanceKPIProfile(metrics=("bias-score",), targets={"bias-score": 0.95}),
        )
        compat = CompatibilityDeclaration(("chorais@1.0.0", "raise-aligned@1.0"))

        persona_registry = PersonaRegistry()
        cluster_registry = ClusterRegistry()
        provider_registry = ProviderRegistry()

        persona_registry.register_metadata_extension(
            "Analyst@1.0",
            PersonaMetadataExtension(ethics=ethics, posture="raise-aligned@1.0", compatibility=compat),
        )
        cluster_registry.register_metadata_extension(
            "ReviewCluster@1.0",
            ClusterMetadataExtension(ethics=ethics, posture="raise-aligned@1.0", compatibility=compat),
        )
        provider_registry.register_metadata_extension(
            "provider:default",
            ProviderMetadataExtension(ethics=ethics, posture="raise-aligned@1.0", compatibility=compat),
        )

        self.assertIsNotNone(persona_registry.get_metadata_extension("Analyst@1.0").ethics)
        self.assertIsNotNone(cluster_registry.get_metadata_extension("ReviewCluster@1.0").ethics)
        self.assertIsNotNone(provider_registry.get_metadata_extension("provider:default").ethics)

    def test_effective_ir_carries_ethical_metadata_fields(self) -> None:
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(
                    name="Analyst",
                    version="1.0",
                    cognition={},
                    config={
                        "ethics": MapIR(
                            entries={
                                "ethical_posture": StringIR("enhanced"),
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
                        "ethics": MapIR(
                            entries={
                                "transparency": StringIR("enhanced"),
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
                            "ethics": MapIR(
                                entries={
                                    "committee": StringIR("responsible-ai"),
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

        self.assertIn("ethical_posture", persona_effective.ethical_metadata)
        self.assertIn("transparency", cluster_effective.ethical_metadata)
        self.assertIn("committee", chorus_effective.ethical_metadata)


if __name__ == "__main__":
    unittest.main()
