from __future__ import annotations

import unittest

from chorais.runtime.orchestration import (
    AuditabilityLevel,
    CompatibilityDeclaration,
    ComplianceTag,
    ExplainabilityLevel,
    GovernanceProfile,
    IdentityKind,
    IdentityLifecycle,
    IdentityProfile,
    IdentityScope,
    REGISTRY_LAYERING_RULES,
    RiskClass,
    TrustBoundary,
    default_posture_models,
    validate_chord_load_metadata,
    validate_effective_ir_metadata,
)


class TestIdentityGovernanceFoundationsX560(unittest.TestCase):
    def test_default_and_optional_posture_models_are_available(self) -> None:
        models = default_posture_models()

        self.assertIn("chorais@1.0.0", models)
        self.assertIn("raise-aligned@1.0", models)

    def test_identity_profile_is_strongly_typed_and_normalized(self) -> None:
        profile = IdentityProfile(
            kind=IdentityKind.AGENT,
            purpose="analysis",
            scopes=(IdentityScope.MEMORY_WORKSPACE, IdentityScope.MEMORY_LOCAL, IdentityScope.MEMORY_WORKSPACE),
            lifecycle=IdentityLifecycle(provision="ticket", reevaluate="daily", expire="never"),
            owner="platform-team",
            posture="chorais@1.0.0",
        )

        self.assertEqual(profile.scopes, (IdentityScope.MEMORY_LOCAL, IdentityScope.MEMORY_WORKSPACE))

    def test_governance_profile_is_strongly_typed_and_normalized(self) -> None:
        profile = GovernanceProfile(
            risk_class=RiskClass.HIGH,
            explainability=ExplainabilityLevel.FULL,
            auditability=AuditabilityLevel.FULL,
            delegation_rules={"allow": ["cluster.lead"]},
            trust_boundary=TrustBoundary.CROSS_TENANT,
            compliance=("gdpr", "ai-act", "gdpr"),
        )

        self.assertEqual(profile.compliance, (ComplianceTag.EU_AI_ACT, ComplianceTag.GDPR))
        self.assertEqual(profile.delegation_rules["allow"], ("cluster.lead",))

    def test_compatibility_declaration_requires_non_empty_postures(self) -> None:
        with self.assertRaises(ValueError):
            CompatibilityDeclaration(compatible_postures=())

        declaration = CompatibilityDeclaration(
            compatible_postures=("raise-aligned@1.0", "chorais@1.0.0", "raise-aligned@1.0")
        )
        self.assertEqual(declaration.compatible_postures, ("chorais@1.0.0", "raise-aligned@1.0"))

    def test_chord_load_validation_allows_default_posture_with_optional_metadata(self) -> None:
        result = validate_chord_load_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="config",
            identity_profile=None,
            governance_profile=None,
            compatibility=None,
        )

        self.assertTrue(result.is_valid)
        self.assertEqual(result.stage, "chord_load")
        self.assertIn("identity_profile_missing_defaulting_to_minimal", result.warnings)
        self.assertIn("governance_profile_missing_defaulting_to_minimal", result.warnings)

    def test_chord_load_validation_rejects_non_config_placement(self) -> None:
        identity = IdentityProfile(
            kind=IdentityKind.SERVICE,
            purpose="compliance-review",
            scopes=(IdentityScope.CONTEXT_WORKSPACE,),
            lifecycle=IdentityLifecycle(provision="manual"),
            owner="governance",
            posture="raise-aligned@1.0",
        )
        governance = GovernanceProfile()
        compatibility = CompatibilityDeclaration(compatible_postures=("raise-aligned@1.0",))

        result = validate_chord_load_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="cognition",
            identity_profile=identity,
            governance_profile=governance,
            compatibility=compatibility,
        )

        self.assertFalse(result.is_valid)
        self.assertIn("identity_governance_metadata_must_be_in_config_block", result.errors)

    def test_chord_load_validation_requires_profiles_for_non_default_posture(self) -> None:
        result = validate_chord_load_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="config",
            identity_profile=None,
            governance_profile=None,
            compatibility=None,
        )

        self.assertFalse(result.is_valid)
        self.assertIn("identity_profile_required_for_posture", result.errors)
        self.assertIn("governance_profile_missing_for_posture_optional_in_x561", result.warnings)
        self.assertIn("compatibility_declaration_required_for_non_default_posture", result.errors)

    def test_chord_load_validation_enforces_compatibility_declaration(self) -> None:
        identity = IdentityProfile(
            kind=IdentityKind.SERVICE,
            purpose="compliance-review",
            scopes=(IdentityScope.CONTEXT_WORKSPACE,),
            lifecycle=IdentityLifecycle(provision="manual"),
            owner="governance",
            posture="raise-aligned@1.0",
        )
        governance = GovernanceProfile()
        compatibility = CompatibilityDeclaration(compatible_postures=("chorais@1.0.0",))

        result = validate_chord_load_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="config",
            identity_profile=identity,
            governance_profile=governance,
            compatibility=compatibility,
        )

        self.assertFalse(result.is_valid)
        self.assertIn("selected_posture_not_in_compatibility_declaration", result.errors)

    def test_effective_ir_validation_enforces_floor_and_ceiling_alignment(self) -> None:
        identity = IdentityProfile(
            kind=IdentityKind.SERVICE,
            purpose="provider-routing",
            scopes=(IdentityScope.CONTEXT_WORKSPACE, IdentityScope.MEMORY_WORKSPACE),
            lifecycle=IdentityLifecycle(provision="manual"),
            owner="runtime",
            posture="raise-aligned@1.0",
        )
        governance = GovernanceProfile(auditability=AuditabilityLevel.NONE)
        compatibility = CompatibilityDeclaration(compatible_postures=("raise-aligned@1.0",))

        result = validate_effective_ir_metadata(
            selected_posture_model="raise-aligned@1.0",
            merged_identity_profile=identity,
            merged_governance_profile=governance,
            compatibility=compatibility,
            authority_floor_classes=("cap.read", "cap.write"),
            authority_ceiling_forbidden_classes=("cap.admin",),
            resolved_capabilities=("cap.read", "cap.admin"),
        )

        self.assertFalse(result.is_valid)
        self.assertIn("authority_floor_unsatisfied:cap.write", result.errors)
        self.assertIn("authority_ceiling_violated:cap.admin", result.errors)
        self.assertIn("auditability_none_reduces_forensic_visibility", result.warnings)

    def test_registry_layering_rules_are_defined(self) -> None:
        self.assertIn("merge order is std -> plugin -> workspace", REGISTRY_LAYERING_RULES)
        self.assertIn("validation always runs after layered merge and before runtime execution", REGISTRY_LAYERING_RULES)


if __name__ == "__main__":
    unittest.main()
