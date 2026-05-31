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
    IdentityKind,
    IdentityProfile,
    IdentityScope,
    LifecycleProfile,
    normalize_identity_scopes,
    resolve_effective_ir_identity_profile,
    validate_chord_load_metadata,
    validate_posture_compatibility_declarations,
)
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


class TestIdentityMetadataScopingX561(unittest.TestCase):
    def test_identity_scopes_are_strongly_typed(self) -> None:
        scopes = normalize_identity_scopes(["memory.local", "trace.workspace", "memory.local"])

        self.assertEqual(scopes, (IdentityScope.MEMORY_LOCAL, IdentityScope.TRACE_WORKSPACE))

    def test_unknown_scope_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            normalize_identity_scopes(["memory.unknown"])

    def test_raise_posture_requires_owner_purpose_lifecycle(self) -> None:
        identity = IdentityProfile(
            kind=IdentityKind.AGENT,
            purpose="",
            owner="",
            scopes=(IdentityScope.MEMORY_LOCAL,),
            lifecycle=None,
            posture="raise-aligned@1.0",
        )

        result = validate_chord_load_metadata(
            selected_posture_model="raise-aligned@1.0",
            placement_surface="config",
            identity_profile=identity,
            governance_profile=None,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
        )

        self.assertFalse(result.is_valid)
        self.assertIn("identity_owner_required_for_posture", result.errors)
        self.assertIn("identity_purpose_required_for_posture", result.errors)
        self.assertIn("identity_lifecycle_required_for_posture", result.errors)

    def test_effective_ir_resolution_merges_identity_layers(self) -> None:
        workspace_identity = IdentityProfile(
            kind=IdentityKind.SYSTEM,
            purpose="workspace-policy",
            owner="workspace-owner",
            scopes=(IdentityScope.CONTEXT_WORKSPACE,),
            lifecycle=LifecycleProfile(provision="startup", reevaluate="30d", expire="365d"),
            posture="chorais@1.0.0",
        )
        cluster_identity = IdentityProfile(
            kind=IdentityKind.SERVICE,
            purpose="cluster-routing",
            owner="cluster-owner",
            scopes=(IdentityScope.MEMORY_WORKSPACE,),
            lifecycle=None,
            posture="chorais@1.0.0",
        )
        persona_identity = IdentityProfile(
            kind=IdentityKind.AGENT,
            purpose="persona-analysis",
            owner="persona-owner",
            scopes=(IdentityScope.MEMORY_LOCAL, IdentityScope.TRACE_LOCAL),
            lifecycle=LifecycleProfile(provision="ticket", reevaluate="7d", expire="90d"),
            posture="chorais@1.0.0",
        )

        resolution = resolve_effective_ir_identity_profile(
            selected_posture_model="chorais@1.0.0",
            persona_identity=persona_identity,
            cluster_identity=cluster_identity,
            workspace_identity=workspace_identity,
            compatibility=CompatibilityDeclaration(("chorais@1.0.0",)),
            roles=("analyst",),
            capabilities=("cap.read",),
            authority_floor_classes=("cap.read",),
            authority_ceiling_forbidden_classes=("cap.admin",),
            security_classes=("sc.low",),
        )

        self.assertTrue(resolution.validation.is_valid)
        self.assertEqual(resolution.resolved_identity_profile.owner, "persona-owner")
        self.assertEqual(resolution.resolved_identity_profile.purpose, "persona-analysis")
        self.assertIn("persona", resolution.merged_layers)
        self.assertIn("cluster", resolution.merged_layers)
        self.assertIn("workspace", resolution.merged_layers)

    def test_identity_to_governance_mapping_is_semantic_and_bounded(self) -> None:
        identity = IdentityProfile(
            kind=IdentityKind.AGENT,
            purpose="routing",
            owner="ops",
            scopes=(IdentityScope.MEMORY_LOCAL, IdentityScope.CONTEXT_LOCAL),
            lifecycle=LifecycleProfile(provision="manual", reevaluate="14d", expire="180d"),
            posture="raise-aligned@1.0",
        )

        resolution = resolve_effective_ir_identity_profile(
            selected_posture_model="raise-aligned@1.0",
            persona_identity=identity,
            cluster_identity=None,
            workspace_identity=None,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
            roles=("runtime.operator",),
            capabilities=("scope.memory.local", "scope.context.local"),
            authority_floor_classes=("scope.memory.local",),
            authority_ceiling_forbidden_classes=("scope.trace.workspace",),
            security_classes=("sc.low",),
        )

        self.assertTrue(resolution.validation.is_valid)
        self.assertIn("memory.local", resolution.identity_governance_binding.scope_bindings)
        self.assertIn("scope.memory.local", resolution.identity_governance_binding.capabilities)

    def test_posture_compatibility_checks_cover_persona_cluster_plugin_provider(self) -> None:
        registries = {
            "persona": {
                "Analyst@1.0": {"compatible_postures": ["chorais@1.0.0"]},
            },
            "cluster": {
                "ReviewCluster@1.0": {"compatible_postures": ["chorais@1.0.0", "raise-aligned@1.0"]},
            },
            "plugin": {
                "plugin:risk": {"compatible_postures": ["raise-aligned@1.0"]},
            },
            "provider": {
                "provider:default": {"compatible_postures": ["chorais@1.0.0"]},
            },
        }

        errors = validate_posture_compatibility_declarations(
            selected_posture_model="raise-aligned@1.0",
            registries=registries,
        )

        self.assertIn("persona_incompatible_posture:Analyst@1.0:raise-aligned@1.0", errors)
        self.assertIn("provider_incompatible_posture:provider:default:raise-aligned@1.0", errors)

    def test_registry_extensions_store_identity_metadata(self) -> None:
        persona_registry = PersonaRegistry()
        cluster_registry = ClusterRegistry()
        provider_registry = ProviderRegistry()

        identity = IdentityProfile(
            kind=IdentityKind.AGENT,
            purpose="analysis",
            owner="ops",
            scopes=(IdentityScope.MEMORY_LOCAL,),
            lifecycle=LifecycleProfile(provision="manual", reevaluate="30d", expire="365d"),
            posture="chorais@1.0.0",
        )
        compat = CompatibilityDeclaration(("chorais@1.0.0", "raise-aligned@1.0"))

        persona_registry.register_metadata_extension(
            "Analyst@1.0",
            PersonaMetadataExtension(identity=identity, lifecycle=identity.lifecycle, posture=identity.posture, compatibility=compat),
        )
        cluster_registry.register_metadata_extension(
            "ReviewCluster@1.0",
            ClusterMetadataExtension(identity=identity, lifecycle=identity.lifecycle, posture=identity.posture, compatibility=compat),
        )
        provider_registry.register_metadata_extension(
            "provider:default",
            ProviderMetadataExtension(posture="chorais@1.0.0", compatibility=compat),
        )

        self.assertIsNotNone(persona_registry.get_metadata_extension("Analyst@1.0"))
        self.assertIsNotNone(cluster_registry.get_metadata_extension("ReviewCluster@1.0"))
        self.assertIsNotNone(provider_registry.get_metadata_extension("provider:default"))

    def test_effective_ir_carries_identity_metadata_fields(self) -> None:
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(
                    name="Analyst",
                    version="1.0",
                    cognition={},
                    config={
                        "identity": MapIR(
                            entries={
                                "posture": StringIR("chorais@1.0.0"),
                                "purpose": StringIR("analysis"),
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
                        "identity": MapIR(
                            entries={
                                "posture": StringIR("chorais@1.0.0"),
                                "purpose": StringIR("review"),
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
                            "identity": MapIR(
                                entries={
                                    "posture": StringIR("chorais@1.0.0"),
                                    "purpose": StringIR("orchestration"),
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

        self.assertIn("owner", persona_effective.identity_metadata)
        self.assertIn("owner", cluster_effective.identity_metadata)
        self.assertIn("owner", chorus_effective.identity_metadata)


if __name__ == "__main__":
    unittest.main()
