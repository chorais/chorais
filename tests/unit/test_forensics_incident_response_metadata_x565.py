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
    AuditTrailCompleteness,
    AuditTrailProfile,
    ChainOfCustodyIntegrity,
    ChainOfCustodyProfile,
    CompatibilityDeclaration,
    ForensicsProfile,
    IncidentResponseProfile,
    IncidentSeverity,
    SnapshotGranularity,
    SnapshotProfile,
    TraceRetentionLevel,
    TraceRetentionProfile,
    resolve_effective_ir_forensics_profile,
    validate_chord_load_forensics_metadata,
    validate_effective_ir_forensics_metadata,
)
from tests.fixtures.governance.canonical_fixtures import canonical_postures, canonical_profiles


class TestForensicsIncidentResponseMetadataX565(unittest.TestCase):
    def test_chord_load_forensics_requires_config_placement(self) -> None:
        result = validate_chord_load_forensics_metadata(
            selected_posture_model="chorais@1.0.0",
            placement_surface="cognition",
            forensics_profile=ForensicsProfile(),
            compatibility=CompatibilityDeclaration(("chorais@1.0.0",)),
        )
        self.assertFalse(result.is_valid)
        self.assertIn("forensics_metadata_must_be_in_config_block", result.errors)

    def test_effective_ir_forensics_validation_detects_missing_required_fields(self) -> None:
        profile = ForensicsProfile(
            snapshot=SnapshotProfile(required=True, frequency=""),
            chain_of_custody=ChainOfCustodyProfile(required=True, handoff_roles=()),
            trace_retention=TraceRetentionProfile(minimum_level=TraceRetentionLevel.FULL, duration=""),
            audit_trail=AuditTrailProfile(completeness=AuditTrailCompleteness.FULL, required_events=()),
            incident_response=IncidentResponseProfile(severity=IncidentSeverity.CRITICAL, response_time="", escalation_roles=()),
        )

        result = validate_effective_ir_forensics_metadata(
            selected_posture_model="raise-aligned@1.0",
            merged_forensics_profile=profile,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
        )

        self.assertFalse(result.is_valid)
        self.assertIn("snapshot_frequency_required", result.errors)
        self.assertIn("chain_of_custody_handoff_roles_required", result.errors)
        self.assertIn("trace_retention_duration_required", result.errors)
        self.assertIn("audit_trail_required_events_missing", result.errors)
        self.assertIn("incident_response_time_required", result.errors)
        self.assertIn("incident_response_escalation_roles_required", result.errors)

    def test_effective_ir_forensics_resolution_merges_layers(self) -> None:
        persona_forensics = ForensicsProfile(
            snapshot=SnapshotProfile(
                required=True,
                frequency="12h",
                conditions=("incident_detected",),
                granularity=SnapshotGranularity.FULL,
            ),
            chain_of_custody=ChainOfCustodyProfile(
                required=True,
                integrity_level=ChainOfCustodyIntegrity.STRICT,
                handoff_roles=("forensics.analyst",),
                conditions=("regulatory_incident",),
            ),
            trace_retention=TraceRetentionProfile(
                duration="365d",
                minimum_level=TraceRetentionLevel.FULL,
                conditions=("compliance_review",),
            ),
            audit_trail=AuditTrailProfile(
                completeness=AuditTrailCompleteness.FULL,
                required_events=("incident.opened",),
                conditions=("critical_incident",),
            ),
            incident_response=IncidentResponseProfile(
                severity=IncidentSeverity.HIGH,
                response_time="4h",
                escalation_roles=("incident.command",),
                conditions=("critical_incident",),
            ),
        )
        workspace_forensics = ForensicsProfile(
            snapshot=SnapshotProfile(conditions=("manual_review",)),
            chain_of_custody=ChainOfCustodyProfile(handoff_roles=("security.lead",)),
            trace_retention=TraceRetentionProfile(conditions=("legal_hold",)),
            audit_trail=AuditTrailProfile(required_events=("incident.closed",)),
            incident_response=IncidentResponseProfile(escalation_roles=("oncall.manager",)),
        )

        resolution = resolve_effective_ir_forensics_profile(
            selected_posture_model="raise-aligned@1.0",
            persona_forensics=persona_forensics,
            cluster_forensics=None,
            workspace_forensics=workspace_forensics,
            compatibility=CompatibilityDeclaration(("raise-aligned@1.0",)),
        )

        self.assertTrue(resolution.validation.is_valid)
        self.assertIn("posture_default", resolution.merged_layers)
        self.assertIn("persona", resolution.merged_layers)
        self.assertIn("workspace", resolution.merged_layers)
        self.assertIn("manual_review", resolution.resolved_forensics_profile.snapshot.conditions)
        self.assertIn("security.lead", resolution.resolved_forensics_profile.chain_of_custody.handoff_roles)
        self.assertEqual(
            resolution.forensics_governance_binding.snapshot_surface["declarative_only"],
            True,
        )

    def test_registry_extensions_store_forensics_metadata(self) -> None:
        forensics = ForensicsProfile(
            snapshot=SnapshotProfile(required=True, frequency="24h"),
            chain_of_custody=ChainOfCustodyProfile(required=True, handoff_roles=("forensics.analyst",)),
            trace_retention=TraceRetentionProfile(duration="365d", minimum_level=TraceRetentionLevel.FULL),
            audit_trail=AuditTrailProfile(completeness=AuditTrailCompleteness.FULL, required_events=("incident.opened",)),
            incident_response=IncidentResponseProfile(severity=IncidentSeverity.HIGH, response_time="4h", escalation_roles=("incident.command",)),
        )
        compat = CompatibilityDeclaration(("chorais@1.0.0", "raise-aligned@1.0"))

        persona_registry = PersonaRegistry()
        cluster_registry = ClusterRegistry()
        provider_registry = ProviderRegistry()

        persona_registry.register_metadata_extension(
            "Analyst@1.0",
            PersonaMetadataExtension(forensics=forensics, posture="raise-aligned@1.0", compatibility=compat),
        )
        cluster_registry.register_metadata_extension(
            "ReviewCluster@1.0",
            ClusterMetadataExtension(forensics=forensics, posture="raise-aligned@1.0", compatibility=compat),
        )
        provider_registry.register_metadata_extension(
            "provider:default",
            ProviderMetadataExtension(forensics=forensics, posture="raise-aligned@1.0", compatibility=compat),
        )

        self.assertIsNotNone(persona_registry.get_metadata_extension("Analyst@1.0").forensics)
        self.assertIsNotNone(cluster_registry.get_metadata_extension("ReviewCluster@1.0").forensics)
        self.assertIsNotNone(provider_registry.get_metadata_extension("provider:default").forensics)

    def test_effective_ir_carries_forensics_metadata_fields(self) -> None:
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(
                    name="Analyst",
                    version="1.0",
                    cognition={},
                    config={
                        "forensics": MapIR(
                            entries={
                                "snapshot_required": StringIR("true"),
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
                        "forensics": MapIR(
                            entries={
                                "chain_of_custody": StringIR("strict"),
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
                            "forensics": MapIR(
                                entries={
                                    "retention": StringIR("365d"),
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

        self.assertIn("snapshot_required", persona_effective.forensics_metadata)
        self.assertIn("chain_of_custody", cluster_effective.forensics_metadata)
        self.assertIn("retention", chorus_effective.forensics_metadata)


if __name__ == "__main__":
    unittest.main()
