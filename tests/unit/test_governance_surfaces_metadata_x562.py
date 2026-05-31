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
    AuditabilityLevel,
    ComplianceTag,
    CompatibilityDeclaration,
    DelegationProfile,
    ExplainabilityLevel,
    GovernanceProfile,
    ImpactClass,
    LineageProfile,
    ProvenanceProfile,
    RiskClass,
    TrustBoundary,
    normalize_compliance_tags,
    resolve_effective_ir_governance_profile,
    validate_chord_load_governance_metadata,
    validate_effective_ir_governance_metadata,
)
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


class TestGovernanceSurfacesMetadataX562(unittest.TestCase):
    def test_compliance_tags_are_strongly_typed(self) -> None:
        tags = normalize_compliance_tags(["gdpr", "eu-ai-act", "gdpr"])
        self.assertEqual(tags, (ComplianceTag.EU_AI_ACT, ComplianceTag.GDPR))

    def test_invalid_compliance_tag_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            normalize_compliance_tags(["not-a-tag"])

    def test_chord_load_governance_validation_for_raise_aligned(self) -> None:
        result = validate_chord_load_governance_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="config",
            governance_profile=None,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
        )
        self.assertFalse(result.is_valid)
        self.assertIn("governance_profile_required_for_posture", result.errors)

    def test_effective_ir_governance_validation_floor_ceiling_conflict(self) -> None:
        governance = GovernanceProfile(
            risk_class=RiskClass.MEDIUM,
            impact_class=ImpactClass.HIGH,
            explainability=ExplainabilityLevel.FULL,
            auditability=AuditabilityLevel.FULL,
            provenance=ProvenanceProfile(model_origin="internal", data_origin="workspace", certifications=("soc2",)),
            lineage=LineageProfile(inputs=("i1",), transforms=("t1",), outputs=("o1",)),
            delegation=DelegationProfile(max_depth=2, allowed_targets=("A",), forbidden_targets=("B",), require_explicit=True),
            trust_boundary=TrustBoundary.INTERNAL,
            compliance=(ComplianceTag.GDPR, ComplianceTag.SOC2),
        )
        result = validate_effective_ir_governance_metadata(
            selected_posture_model="raise-aligned@1.0",
            merged_governance_profile=governance,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
            authority_floor_classes=("cap.read",),
            authority_ceiling_forbidden_classes=("cap.read",),
        )
        self.assertFalse(result.is_valid)
        self.assertIn("governance_floor_ceiling_conflict", result.errors)

    def test_effective_ir_governance_resolution_merges_layers(self) -> None:
        persona_governance = GovernanceProfile(
            risk_class=RiskClass.HIGH,
            impact_class=ImpactClass.HIGH,
            provenance=ProvenanceProfile(model_origin="vendor", data_origin="workspace", certifications=("iso-42001",)),
            lineage=LineageProfile(inputs=("p-input",), transforms=("sanitize",), outputs=("p-output",)),
            delegation=DelegationProfile(max_depth=3, allowed_targets=("persona.a",), forbidden_targets=(), require_explicit=True),
            trust_boundary=TrustBoundary.CROSS_TENANT,
            compliance=(ComplianceTag.GDPR,),
        )
        workspace_governance = GovernanceProfile(
            risk_class=RiskClass.MEDIUM,
            impact_class=ImpactClass.MEDIUM,
            provenance=ProvenanceProfile(model_origin="internal", data_origin="internal", certifications=("soc2",)),
            lineage=LineageProfile(inputs=("w-input",), transforms=("aggregate",), outputs=("w-output",)),
            delegation=DelegationProfile(max_depth=1, allowed_targets=("workspace.a",), forbidden_targets=("workspace.z",), require_explicit=False),
            trust_boundary=TrustBoundary.INTERNAL,
            compliance=(ComplianceTag.INTERNAL_POLICY,),
        )

        resolution = resolve_effective_ir_governance_profile(
            selected_posture_model="raise-aligned@1.0",
            persona_governance=persona_governance,
            cluster_governance=None,
            workspace_governance=workspace_governance,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
            authority_floor_classes=("cap.read",),
            authority_ceiling_forbidden_classes=("cap.admin",),
        )

        self.assertTrue(resolution.validation.is_valid)
        self.assertEqual(resolution.resolved_governance_profile.risk_class, RiskClass.HIGH)
        self.assertIn(ComplianceTag.GDPR, resolution.resolved_governance_profile.compliance)
        self.assertIn(ComplianceTag.INTERNAL_POLICY, resolution.resolved_governance_profile.compliance)
        self.assertIn("persona", resolution.merged_layers)
        self.assertIn("workspace", resolution.merged_layers)

    def test_registry_extensions_store_governance_metadata(self) -> None:
        governance = GovernanceProfile(
            risk_class=RiskClass.MEDIUM,
            impact_class=ImpactClass.MEDIUM,
            trust_boundary=TrustBoundary.EXTERNAL,
            compliance=(ComplianceTag.HIPAA,),
        )
        compat = CompatibilityDeclaration(("chorais@1.0.0", "raise-aligned@1.0"))

        persona_registry = PersonaRegistry()
        cluster_registry = ClusterRegistry()
        provider_registry = ProviderRegistry()

        persona_registry.register_metadata_extension(
            "Analyst@1.0",
            PersonaMetadataExtension(governance=governance, posture="raise-aligned@1.0", compatibility=compat),
        )
        cluster_registry.register_metadata_extension(
            "ReviewCluster@1.0",
            ClusterMetadataExtension(governance=governance, posture="raise-aligned@1.0", compatibility=compat),
        )
        provider_registry.register_metadata_extension(
            "provider:default",
            ProviderMetadataExtension(governance=governance, posture="raise-aligned@1.0", compatibility=compat),
        )

        self.assertIsNotNone(persona_registry.get_metadata_extension("Analyst@1.0").governance)
        self.assertIsNotNone(cluster_registry.get_metadata_extension("ReviewCluster@1.0").governance)
        self.assertIsNotNone(provider_registry.get_metadata_extension("provider:default").governance)

    def test_effective_ir_carries_governance_metadata_fields(self) -> None:
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(
                    name="Analyst",
                    version="1.0",
                    cognition={},
                    config={
                        "governance": MapIR(
                            entries={
                                "risk_class": StringIR("high"),
                                "impact_class": StringIR("medium"),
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
                        "governance": MapIR(
                            entries={
                                "risk_class": StringIR("medium"),
                                "impact_class": StringIR("low"),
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
                            "governance": MapIR(
                                entries={
                                    "risk_class": StringIR("critical"),
                                    "impact_class": StringIR("high"),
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

        self.assertIn("risk_class", persona_effective.governance_metadata)
        self.assertIn("risk_class", cluster_effective.governance_metadata)
        self.assertIn("risk_class", chorus_effective.governance_metadata)

    def test_governance_compatibility_error_is_emitted(self) -> None:
        governance = GovernanceProfile(compliance=(ComplianceTag.GDPR,))
        result = validate_chord_load_governance_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="config",
            governance_profile=governance,
            compatibility=CompatibilityDeclaration(("chorais@1.0.0",)),
            registries={
                "provider": {
                    "provider:secure": {"compatible_postures": ["chorais@1.0.0"]}
                }
            },
        )
        self.assertFalse(result.is_valid)
        self.assertIn("selected_posture_not_in_compatibility_declaration", result.errors)


if __name__ == "__main__":
    unittest.main()
