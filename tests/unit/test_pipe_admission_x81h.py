"""X.8.1.H — Pipe admission and stdlib/workspace/plugin integration tests."""

from __future__ import annotations

import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.pipes.registry import PipeCapabilityContract


def _manifest_pipe_adapter(input, *, context=None):
    del context
    return {"value": input}


def _plugin_pipe_adapter(input, *, context=None):
    del context
    return f"plugin:{input}"


def _make_ep(name: str, value, entry_value: str | None = None) -> MagicMock:
    # A-1 three-source version-carrier double: entry-point name encodes
    # Name@Version and EntryPoint.dist.version cross-validates it.
    ep = MagicMock()
    ep.name = f"{name}@1.0"
    ep.value = entry_value or f"tests.unit.test_pipe_admission_x81h:{name}"
    ep.dist = SimpleNamespace(version="1.0")
    ep.load.return_value = value
    return ep


def _make_broken_ep(name: str) -> MagicMock:
    # Version gate passes so the failure surfaces at .load() (ImportError),
    # matching the X7B98 load-failure diagnostic this test exercises.
    ep = MagicMock()
    ep.name = f"{name}@1.0"
    ep.value = "broken.module:factory"
    ep.dist = SimpleNamespace(version="1.0")
    ep.load.side_effect = ImportError("simulated plugin import failure")
    return ep


class TestStdlibPipeManifestIngestion(unittest.TestCase):
    def test_stdlib_manifest_registers_pipe_and_capabilities(self) -> None:
        manifest = {
            "pipes": [
                {
                    "name": "text.normalize_whitespace",
                    "module": "tests.unit.test_pipe_admission_x81h",
                    "factory": "_manifest_pipe_adapter",
                    "capabilities": {
                        "input_schema": "text/plain",
                        "output_schema": "text/plain",
                        "supports_streaming": False,
                        "side_effects": [],
                        "tags": ["transform", "text"],
                    },
                    "version": "1.2.3",
                }
            ]
        }

        hub = RuntimeRegistryHubBuilder().with_stdlib_pipe_manifest(manifest).build()

        adapter = hub.get_pipe("text.normalize_whitespace")
        self.assertEqual(adapter("hello"), {"value": "hello"})

        caps = hub.get_pipe_capabilities("text.normalize_whitespace")
        self.assertIsInstance(caps, PipeCapabilityContract)
        self.assertEqual(caps.input_schema, "text/plain")
        self.assertIn("transform", caps.tags)

    def test_stdlib_manifest_attaches_metadata_contracts(self) -> None:
        manifest = {
            "pipes": [
                {
                    "name": "text.normalize_whitespace",
                    "module": "tests.unit.test_pipe_admission_x81h",
                    "factory": "_manifest_pipe_adapter",
                    "version": "1.0",
                }
            ]
        }

        hub = RuntimeRegistryHubBuilder().with_stdlib_pipe_manifest(manifest).build()
        entry = hub.get_entry("pipes", "text.normalize_whitespace")
        meta = entry.metadata_extensions

        self.assertIn("governance_contract", meta)
        self.assertIn("security_contract", meta)
        self.assertIn("provenance_contract", meta)
        self.assertIn("federation_contract", meta)
        self.assertIn("precedence_contract", meta)
        self.assertEqual(meta["provenance_contract"]["source_type"], "stdlib")
        self.assertIn("layer", meta["precedence_contract"])


class TestWorkspacePipeManifestIngestion(unittest.TestCase):
    def test_workspace_manifest_registers_pipe_with_workspace_provenance(self) -> None:
        manifest = {
            "pipes": [
                {
                    "name": "project.clean_markdown",
                    "module": "tests.unit.test_pipe_admission_x81h",
                    "factory": "_manifest_pipe_adapter",
                    "version": "1.0",
                    "governance": {"governance": {"constraints": ["workspace"]}},
                }
            ]
        }

        hub = (
            RuntimeRegistryHubBuilder()
            .with_workspace_pipe_manifest(
                manifest,
                workspace_id="ws-alpha",
                workspace_root="/tmp/workspace",
            )
            .build()
        )

        entry = hub.get_entry("pipes", "project.clean_markdown")
        meta = entry.metadata_extensions
        self.assertEqual(meta["provenance_contract"]["source_type"], "workspace")
        self.assertEqual(meta["provenance_contract"]["source_id"], "workspace:ws-alpha")
        self.assertIn("layer", meta["precedence_contract"])

    def test_workspace_can_override_stdlib_same_name_via_registry_path(self) -> None:
        std_manifest = {
            "pipes": [
                {
                    "name": "text.normalize_whitespace",
                    "module": "tests.unit.test_pipe_admission_x81h",
                    "factory": "_manifest_pipe_adapter",
                    "version": "1.0",
                }
            ]
        }
        ws_manifest = {
            "pipes": [
                {
                    "name": "text.normalize_whitespace",
                    "module": "tests.unit.test_pipe_admission_x81h",
                    "factory": "_plugin_pipe_adapter",
                    "version": "1.0",
                }
            ]
        }

        hub = (
            RuntimeRegistryHubBuilder()
            .with_stdlib_pipe_manifest(std_manifest)
            .with_workspace_pipe_manifest(ws_manifest, workspace_id="ws")
            .build()
        )

        adapter = hub.get_pipe("text.normalize_whitespace")
        self.assertEqual(adapter("x"), "plugin:x")
        entry = hub.get_entry("pipes", "text.normalize_whitespace")
        self.assertEqual(entry.metadata_extensions["provenance_contract"]["source_type"], "workspace")


class TestPluginPipeIngestion(unittest.TestCase):
    def test_plugin_pipe_entry_point_registers_pipe_and_metadata(self) -> None:
        ep = _make_ep(
            "plugin.echo",
            {
                "version": "1.0",
                "adapter": _plugin_pipe_adapter,
                "capabilities": {
                    "input_schema": "text/plain",
                    "output_schema": "text/plain",
                    "supports_streaming": True,
                    "side_effects": ["io:network"],
                    "tags": ["plugin", "text"],
                },
            },
            entry_value="plugin.module:pipes",
        )

        with patch("chorais.execution.admission.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.pipes" else []
            hub = RuntimeRegistryHubBuilder().ingest().build()

        adapter = hub.get_pipe("plugin.echo@1.0")
        self.assertEqual(adapter("a"), "plugin:a")

        caps = hub.get_pipe_capabilities("plugin.echo@1.0")
        self.assertTrue(caps.supports_streaming)

        entry = hub.get_entry("pipes", "plugin.echo@1.0")
        meta = entry.metadata_extensions
        self.assertEqual(meta["provenance_contract"]["source_type"], "plugin")
        self.assertIn("layer", meta["precedence_contract"])

    def test_plugin_pipe_failure_records_diagnostic_and_admission_error(self) -> None:
        bad_ep = _make_broken_ep("plugin.bad")

        with patch("chorais.execution.admission.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [bad_ep] if group == "chorus.pipes" else []
            builder = RuntimeRegistryHubBuilder().ingest()

        self.assertEqual(len(builder.admission_errors), 1)
        codes = [d.get("code") for d in builder.boundary_diagnostics]
        self.assertIn("X7B98", codes)


class TestPipeVisibilityAndDiagnostics(unittest.TestCase):
    def test_hub_list_entries_and_list_registries_include_pipes(self) -> None:
        std_manifest = {
            "pipes": [
                {
                    "name": "text.normalize_whitespace",
                    "module": "tests.unit.test_pipe_admission_x81h",
                    "factory": "_manifest_pipe_adapter",
                    "version": "1.0",
                }
            ]
        }
        ws_manifest = {
            "pipes": [
                {
                    "name": "project.clean_markdown",
                    "module": "tests.unit.test_pipe_admission_x81h",
                    "factory": "_manifest_pipe_adapter",
                    "version": "1.0",
                }
            ]
        }
        ep = _make_ep("plugin.echo", {"adapter": _plugin_pipe_adapter, "version": "1.0"})

        with patch("chorais.execution.admission.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: [ep] if group == "chorus.pipes" else []
            hub = (
                RuntimeRegistryHubBuilder()
                .with_stdlib_pipe_manifest(std_manifest)
                .with_workspace_pipe_manifest(ws_manifest)
                .ingest()
                .build()
            )

        self.assertIn("pipes", hub.list_registries())
        names = sorted(e.adapter_config.get("name", "") for e in hub.list_entries("pipes"))
        self.assertIn("plugin.echo@1.0", names)
        self.assertIn("project.clean_markdown", names)
        self.assertIn("text.normalize_whitespace", names)

    def test_collect_boundary_diagnostics_contains_pipe_codes(self) -> None:
        builder = RuntimeRegistryHubBuilder().with_pipe("unqualified", _plugin_pipe_adapter, identity_version="1.0")
        hub = builder.build()

        diags = hub.collect_boundary_diagnostics()
        self.assertTrue(any(d.code.startswith("X7B") for d in diags))


if __name__ == "__main__":
    unittest.main()
