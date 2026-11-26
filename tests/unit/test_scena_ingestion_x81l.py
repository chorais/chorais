"""X.8.1.L — Scena creation, ingestion, and materialization tests."""

from __future__ import annotations

import unittest

from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.admission import _build_scena_metadata_extensions
from chorais.runtime.surface_fence import UnsupportedRuntimeSurfaceError
from chorais.scena.ingestion import GovernanceContext, create_scena, ingest_scena_payload
from chorais.scena.registry import (
    ScenaCapabilityContract,
    ScenaConfig,
    ScenaRegistry,
    ScenaStorageTier,
    ScenaTransitionError,
)


class TestScenaCreationApiX81L(unittest.TestCase):
    def test_create_scena_generates_unique_run_ids(self) -> None:
        reg = ScenaRegistry()
        ctx = GovernanceContext(
            register_scena=lambda run_id, cfg, caps, metadata, boundary, source: reg.ingest_scena(
                run_id,
                cfg,
                capabilities=caps,
                metadata_extensions=metadata,
                boundary=boundary,
                source=source,
            ),
            source_type="runtime",
            source_id="runtime",
            source_uri="runtime://create",
            trust_level="authorized",
            posture="default",
            allow_scena_creation=True,
        )

        run_a = create_scena(
            "assembly.alpha",
            {"temperature": 0.1},
            owner="user:a",
            workspace_id="ws-a",
            version="1.0",
            governance_context=ctx,
        )
        run_b = create_scena(
            "assembly.alpha",
            {"temperature": 0.1},
            owner="user:a",
            workspace_id="ws-a",
            version="1.0",
            governance_context=ctx,
        )

        self.assertNotEqual(run_a, run_b)
        self.assertIn(run_a, reg.list())
        self.assertIn(run_b, reg.list())

    def test_create_scena_blocks_governance_violations(self) -> None:
        reg = ScenaRegistry()
        diagnostics: list[dict] = []
        ctx = GovernanceContext(
            register_scena=lambda run_id, cfg, caps, metadata, boundary, source: reg.ingest_scena(
                run_id,
                cfg,
                capabilities=caps,
                metadata_extensions=metadata,
                boundary=boundary,
                source=source,
            ),
            attach_diagnostic=diagnostics.append,
            source_type="runtime",
            source_id="runtime",
            source_uri="runtime://create",
            trust_level="authorized",
            posture="default",
            allow_scena_creation=False,
        )

        with self.assertRaises(PermissionError):
            create_scena(
                "assembly.alpha",
                {"x": 1},
                owner="user:a",
                workspace_id="ws-a",
                version="1.0",
                governance_context=ctx,
            )

        self.assertTrue(any(d.get("code") == "X7C20" for d in diagnostics))


class TestScenaIngestionPipelineX81L(unittest.TestCase):
    def test_workspace_stdlib_plugin_ingest_through_builder_pipeline(self) -> None:
        ws_manifest = {
            "scenas": [
                {
                    "run_id": "ws-run-1",
                    "version": "1.0",
                    "assembly_id": "assembly.workspace",
                    "owner": "workspace-user",
                    "parameters": {"a": 1},
                    "capabilities": {"required_pipes": ["p1"]},
                }
            ]
        }
        std_manifest = {
            "scenas": [
                {
                    "run_id": "std-run-1",
                    "version": "1.0",
                    "assembly_id": "assembly.stdlib",
                    "owner": "stdlib",
                    "parameters": {"b": 2},
                }
            ]
        }
        plugin_manifest = {
            "scenas": [
                {
                    "run_id": "plugin-run-1",
                    "version": "1.0",
                    "assembly_id": "assembly.plugin",
                    "owner": "plugin",
                    "parameters": {"c": 3},
                }
            ]
        }
        distributed_manifest = {
            "scenas": [
                {
                    "run_id": "dist-run-1",
                    "assembly_id": "assembly.distributed",
                    "owner": "node",
                    "parameters": {"d": 4},
                }
            ]
        }

        hub = (
            RuntimeRegistryHubBuilder()
            .with_provider("prov", object(), identity_version="1.0")
            .with_memory("mem", object(), identity_version="1.0")
            .with_safety("safe", object(), identity_version="1.0")
            .with_workspace_scena_manifest(ws_manifest, workspace_id="ws-a")
            .with_stdlib_scena_manifest(std_manifest)
            .with_plugin_scena_manifest(plugin_manifest, plugin_id="plugin-a")
            .build()
        )

        names = sorted(entry.id for entry in hub.list_entries("scenas"))
        self.assertEqual(names, ["plugin-run-1", "std-run-1", "ws-run-1"])

        with self.assertRaises(UnsupportedRuntimeSurfaceError):
            RuntimeRegistryHubBuilder().with_distributed_scena_manifest(
                distributed_manifest,
                node_id="n-1",
            )

    def test_manifest_ingestion_emits_evaluator_ready_governance_contracts(self) -> None:
        required_policy = {
            "allowed_operations",
            "allowed_registry_categories",
            "allowed_assets",
            "allowed_scena_states",
            "allowed_ingestion_sources",
            "workspace_id",
            "retention_policy",
            "allow_replay",
        }

        cases = [
            ("workspace", "ws-run-gov-1", "assembly.workspace", "workspace-user", "workspace:ws-a", "workspace://ws-a", "authorized"),
            ("stdlib", "std-run-gov-1", "assembly.stdlib", "stdlib", "stdlib", "stdlib://manifest", "trusted"),
            ("plugin", "plugin-run-gov-1", "assembly.plugin", "plugin", "plugin:plugin-a", "plugin://plugin-a", "trusted"),
            ("distributed", "dist-run-gov-1", "assembly.distributed", "node", "distributed:n-1", "distributed://n-1", "authorized"),
        ]

        for source_type, run_id, assembly_id, owner, source_id, source_uri, trust_level in cases:
            ext = _build_scena_metadata_extensions(
                run_id=run_id,
                payload={"assembly_id": assembly_id, "owner": owner, "workspace_id": "ws-a"},
                source_type=source_type,
                source_id=source_id,
                source_uri=source_uri,
                trust_level=trust_level,
                posture="default",
            )

            governance_raw = ext.get("governance_contract")
            self.assertTrue(hasattr(governance_raw, "canonical_payload"))
            governance = governance_raw.canonical_payload()
            self.assertIn("compatibility", governance)
            policy = governance["compatibility"].get("compatibility_evaluator_inputs", {})

            self.assertTrue(required_policy.issubset(set(policy.keys())))
            self.assertIn("registry_resolution", policy["allowed_operations"])
            self.assertIn("scenas", policy["allowed_registry_categories"])
            self.assertIn(run_id, policy["allowed_assets"])

    def test_ingest_scena_payload_applies_metadata_and_capabilities(self) -> None:
        reg = ScenaRegistry()
        ctx = GovernanceContext(
            register_scena=lambda run_id, cfg, caps, metadata, boundary, source: reg.ingest_scena(
                run_id,
                cfg,
                capabilities=caps,
                metadata_extensions=metadata,
                boundary=boundary,
                source=source,
            ),
            source_type="workspace",
            source_id="workspace:ws-a",
            source_uri="workspace://ws-a",
            trust_level="authorized",
            posture="default",
            allow_scena_creation=True,
        )
        run_id = ingest_scena_payload(
            {
                "run_id": "ws-run-2",
                "version": "1.0",
                "assembly_id": "assembly.ingest",
                "owner": "u",
                "parameters": {"k": "v"},
                "capabilities": {
                    "required_providers": ["openai"],
                    "supports_streaming": True,
                    "input_schema": "schema:in",
                    "output_schema": "schema:out",
                },
            },
            governance_context=ctx,
            source_type="workspace",
            source_id="workspace:ws-a",
            source_uri="workspace://ws-a",
            boundary="workspace_scena_ingestion",
        )

        entry = reg.get_entry(run_id)
        self.assertEqual(entry.id, "ws-run-2")
        caps = reg.capabilities(run_id)
        self.assertIsInstance(caps, ScenaCapabilityContract)
        assert caps is not None
        self.assertTrue(caps.supports_streaming)


class TestScenaMaterializationRulesX81L(unittest.TestCase):
    def test_archived_scena_is_not_materialized_hot(self) -> None:
        reg = ScenaRegistry()
        cfg = ScenaConfig(run_id="arch-1", version="1.0", assembly_id="assembly.a", parameters_hash="sha256:x")
        tier = reg.ingest_scena(
            "arch-1",
            cfg,
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "authorized"},
                "provenance_contract": {},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "ARCHIVED", "storage_tier": "COLD"},
            },
            source="workspace_ingestion",
        )
        self.assertEqual(tier, ScenaStorageTier.COLD)
        self.assertNotIn("arch-1", reg.list())
        self.assertIn("arch-1", reg.cold_entries())

    def test_pending_and_active_materialize_hot(self) -> None:
        reg = ScenaRegistry()
        for run_id, state in (("p-1", "PENDING"), ("a-1", "ACTIVE")):
            cfg = ScenaConfig(run_id=run_id, version="1.0", assembly_id="assembly.h", parameters_hash="sha256:y")
            tier = reg.ingest_scena(
                run_id,
                cfg,
                metadata_extensions={
                    "governance_contract": {},
                    "security_contract": {"trust_level": "authorized"},
                    "provenance_contract": {},
                    "federation_contract": {},
                    "precedence_contract": {},
                    "scena_lifecycle_contract": {"state": state, "storage_tier": "HOT"},
                },
                source="runtime_creation",
            )
            self.assertEqual(tier, ScenaStorageTier.HOT)
            self.assertIn(run_id, reg.list())

    def test_promotion_from_cold_materializes_hot(self) -> None:
        reg = ScenaRegistry()
        cfg = ScenaConfig(run_id="cold-1", version="1.0", assembly_id="assembly.c", parameters_hash="sha256:z")
        reg.ingest_scena(
            "cold-1",
            cfg,
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "authorized"},
                "provenance_contract": {},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "ARCHIVED", "storage_tier": "COLD"},
            },
            source="workspace_ingestion",
        )

        reg.promote_scena("cold-1")
        self.assertIn("cold-1", reg.list())

    def test_invalid_promotion_state_raises(self) -> None:
        reg = ScenaRegistry()
        cfg = ScenaConfig(run_id="bad-promote", version="1.0", assembly_id="assembly.b", parameters_hash="sha256:q")
        reg.ingest_scena(
            "bad-promote",
            cfg,
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "authorized"},
                "provenance_contract": {},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "ACTIVE", "storage_tier": "HOT"},
            },
            source="runtime_creation",
        )
        with self.assertRaises(ScenaTransitionError):
            reg.promote_scena("bad-promote")


if __name__ == "__main__":
    unittest.main()
