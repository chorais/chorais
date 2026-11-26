"""X.8.1.J — WorkspaceRegistry canonicalization tests."""

from __future__ import annotations

import unittest

from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.pipes.adapter import PipeSecurityError
from chorais.pipes.registry import PipeCapabilityContract
from chorais.workspace.registry import WorkspaceMetadataError, WorkspaceRegistry


class _Pipe:
    def __call__(self, input, *, context=None):
        del context
        return input


def _workspace_metadata(*, source_id: str = "workspace:ws-a") -> dict:
    return {
        "workspace_category": "pipes",
        "governance_contract": {"pipe_constraints": {}},
        "security_contract": {"trust_level": "authorized", "allow_cross_workspace": True, "sandboxed": True},
        "provenance_contract": {"source_type": "workspace", "source_id": source_id, "workspace_id": source_id.split(":", 1)[1]},
        "federation_contract": {
            "source_id": source_id,
            "source_type": "workspace",
            "source_uri": "workspace://unit",
            "trust_level": "trusted",
            "precedence_policy": "local-default",
            "conflict_policy": "local-default",
            "federation_boundary": "local",
            "extension_points": [],
            "source_lineage": [source_id],
        },
        "precedence_contract": {
            "layer": "workspace_overlay",
            "source_type": "workspace",
            "overlay_depth": 0,
            "override_flags": {"workspace": True},
            "precedence_policy": "authoritative",
            "federation_precedence": None,
        },
    }


class TestWorkspaceRegistryUnitX81J(unittest.TestCase):
    def test_register_workspace_pipe_creates_registry_entry(self) -> None:
        reg = WorkspaceRegistry()
        caps = PipeCapabilityContract(input_schema="text", output_schema="text")
        meta = _workspace_metadata()
        reg.register(
            "workspace.pipe",
            _Pipe(),
            capabilities=caps,
            metadata_extensions=meta,
            workspace_category="pipes",
         identity_version="1.0")

        entry = reg.get_entry("workspace.pipe")
        self.assertEqual(entry.id, "workspace.pipe")
        self.assertEqual(entry.namespace, "workspace")
        self.assertIn("governance_contract", entry.metadata_extensions)
        self.assertIn("capabilities_contract", entry.metadata_extensions)
        self.assertEqual(entry.metadata_extensions.get("workspace_category"), "pipes")
        self.assertIsNotNone(reg.get("workspace.pipe"))
        self.assertIsNotNone(reg.capabilities("workspace.pipe"))

    def test_register_workspace_persona_and_cluster_entries(self) -> None:
        reg = WorkspaceRegistry()
        meta_persona = _workspace_metadata()
        meta_persona["workspace_category"] = "personas"
        reg.register(
            "workspace.persona",
            {"name": "Analyst"},
            metadata_extensions=meta_persona,
            workspace_category="personas",
         identity_version="1.0")

        meta_cluster = _workspace_metadata()
        meta_cluster["workspace_category"] = "clusters"
        reg.register(
            "workspace.cluster",
            {"name": "Review"},
            metadata_extensions=meta_cluster,
            workspace_category="clusters",
         identity_version="1.0")

        self.assertEqual(sorted(reg.list()), ["workspace.cluster", "workspace.persona"])

    def test_validate_metadata_requires_workspace_category(self) -> None:
        reg = WorkspaceRegistry()
        meta = _workspace_metadata()
        meta.pop("workspace_category", None)
        with self.assertRaises(WorkspaceMetadataError):
            reg.register(
                "workspace.bad",
                _Pipe(),
                metadata_extensions=meta,
                workspace_category="",
             identity_version="1.0")

    def test_validate_metadata_enforces_required_domains(self) -> None:
        reg = WorkspaceRegistry()
        reg.register(
            "workspace.partial",
            _Pipe(),
            metadata_extensions={"workspace_category": "pipes", "security_contract": {"trust_level": "authorized"}},
            workspace_category="pipes",
         identity_version="1.0")
        codes = [d.code for d in reg.boundary_diagnostics]
        self.assertTrue(any(code.startswith("X7W") for code in codes))


class TestWorkspaceRegistryIntegrationX81J(unittest.TestCase):
    def test_workspace_manifest_populates_workspace_registry_only_before_build(self) -> None:
        manifest = {
            "pipes": [
                {
                    "name": "project.clean_markdown",
                    "version": "1.0",
                    "module": "tests.unit.test_workspace_registry_x81j",
                    "factory": "_Pipe",
                    "capabilities": {"input_schema": "text", "output_schema": "text"},
                }
            ]
        }
        builder = RuntimeRegistryHubBuilder().with_workspace_pipe_manifest(manifest, workspace_id="ws-a")
        self.assertEqual(builder._pipes, {})
        self.assertIn("project.clean_markdown", builder._workspace_registry.list())

    def test_workspace_entries_visible_via_hub_workspace_category(self) -> None:
        manifest = {
            "pipes": [
                {
                    "name": "project.clean_markdown",
                    "version": "1.0",
                    "module": "tests.unit.test_workspace_registry_x81j",
                    "factory": "_Pipe",
                }
            ]
        }
        hub = RuntimeRegistryHubBuilder().with_workspace_pipe_manifest(manifest, workspace_id="ws-a").build()
        names = [e.adapter_config.get("name") for e in hub.list_entries("workspace")]
        self.assertIn("project.clean_markdown", names)
        ws_entry = hub.get_entry("workspace", "project.clean_markdown")
        self.assertEqual(ws_entry.metadata_extensions.get("workspace_category"), "pipes")

    def test_workspace_pipe_overrides_stdlib_pipe_via_materialized_view(self) -> None:
        std_manifest = {
            "pipes": [
                {
                    "name": "text.normalize_whitespace",
                    "version": "1.0",
                    "module": "tests.unit.test_workspace_registry_x81j",
                    "factory": "_stdlib_pipe",
                }
            ]
        }
        ws_manifest = {
            "pipes": [
                {
                    "name": "text.normalize_whitespace",
                    "version": "1.0",
                    "module": "tests.unit.test_workspace_registry_x81j",
                    "factory": "_workspace_pipe",
                }
            ]
        }

        hub = (
            RuntimeRegistryHubBuilder()
            .with_stdlib_pipe_manifest(std_manifest)
            .with_workspace_pipe_manifest(ws_manifest, workspace_id="ws-a")
            .build()
        )

        adapter = hub.get_pipe("text.normalize_whitespace")
        self.assertEqual(adapter("x"), "workspace:x")

    def test_workspace_materialized_entries_enforce_pipe_security(self) -> None:
        meta = _workspace_metadata(source_id="workspace:ws-a")
        meta["runtime_context"] = {
            "workspace_id": "ws-b",
            "execution_environment": "default",
            "posture": "default",
        }
        meta["security_contract"]["allow_cross_workspace"] = False

        hub = (
            RuntimeRegistryHubBuilder()
            .with_workspace_entry(
                "workspace.restricted_pipe",
                workspace_category="pipes",
                adapter=_Pipe(),
                identity_version="1.0",
                capabilities=PipeCapabilityContract(input_schema="x", output_schema="x"),
                metadata_extensions=meta,
                source="workspace_manifest",
                boundary="workspace_pipe_ingestion",
            )
            .build()
        )

        with self.assertRaises(PipeSecurityError):
            hub.get_pipe("workspace.restricted_pipe")

        diags = hub.collect_boundary_diagnostics()
        self.assertTrue(any(d.code == "X7B32" for d in diags))


class _stdlib_pipe:
    def __call__(self, input, *, context=None):
        del context
        return f"stdlib:{input}"


class _workspace_pipe:
    def __call__(self, input, *, context=None):
        del context
        return f"workspace:{input}"


if __name__ == "__main__":
    unittest.main()
