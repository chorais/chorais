from __future__ import annotations

import argparse
import ast
import importlib
import json
import tempfile
import unittest
from pathlib import Path

import chorais.runtime as runtime
import chorais.runtime.entrypoint as entrypoint
from chorais.cli.main import _build_parser
from chorais.lsp.scena_handlers import ScenaLSPHandlers
from chorais.runtime.intrinsic_tools import IntrinsicToolExecutor
from chorais.runtime.mcp.envelopes import chorais_to_mcp_envelope
from chorais.runtime.mcp.errors import map_mcp_error
from chorais.runtime.provider_backed_tools import ProviderBackedToolExecutor
from chorais.runtime.provider_binding_v1 import DefaultProviderBindingV1, ProviderRegistryRecordV1
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock, ToolInvocationResult


REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = REPO_ROOT / "chorais" / "runtime" / "api_freeze_manifest.json"
SCHEMA_SNAPSHOT_PATH = REPO_ROOT / "chorais" / "runtime" / "cli_lsp_schema_snapshot.json"
LSP_HANDLER_PATH = REPO_ROOT / "chorais" / "lsp" / "scena_handlers.py"


def _build_context() -> PersonaRuntimeContext:
    return PersonaRuntimeContext(
        persona_id="persona.freeze",
        correlation_id="corr.freeze",
        governance_profile_id="gov.freeze",
        capability_profile=CapabilityProfile(tools=("file_search",), providers=("intrinsic.local",)),
        provider_registry_ref="providers:v1",
        randomness_seed="seed.freeze",
        runtime_clock=RuntimeClock(logical_time=0),
        trace_id="trace.freeze",
    )


def _parse_cli_schema() -> dict[str, dict[str, list[str]]]:
    parser = _build_parser()
    subparsers_action = next(
        action for action in parser._actions if isinstance(action, argparse._SubParsersAction)
    )
    commands: dict[str, dict[str, list[str]]] = {}
    for name, subparser in sorted(subparsers_action.choices.items()):
        options: list[str] = []
        positionals: list[str] = []
        for action in subparser._actions:
            if action.dest == "help":
                continue
            if action.option_strings:
                options.extend([opt for opt in action.option_strings if opt.startswith("--")])
            elif action.dest != "command":
                positionals.append(action.dest)
        commands[name] = {
            "options": sorted(set(options)),
            "positionals": sorted(set(positionals)),
        }
    return commands


def _parse_lsp_method_names() -> list[str]:
    tree = ast.parse(LSP_HANDLER_PATH.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and node.name == "handle_request":
            for statement in node.body:
                if isinstance(statement, ast.Assign) and len(statement.targets) == 1:
                    if isinstance(statement.targets[0], ast.Name) and statement.targets[0].id == "method_map":
                        if isinstance(statement.value, ast.Dict):
                            keys: list[str] = []
                            for key in statement.value.keys:
                                if isinstance(key, ast.Constant) and isinstance(key.value, str):
                                    keys.append(key.value)
                            return sorted(keys)
    raise AssertionError("Unable to parse LSP method map")


class TestRuntimeAPIFreezeX141(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        cls.schema_snapshot = json.loads(SCHEMA_SNAPSHOT_PATH.read_text(encoding="utf-8"))

    def test_manifest_shape_is_valid(self) -> None:
        required_keys = {
            "api_surface_version",
            "frozen_modules",
            "frozen_symbols",
            "entrypoint_symbols",
            "frozen_error_codes",
            "frozen_envelope_fields",
            "frozen_metadata_fields",
        }
        self.assertTrue(required_keys.issubset(self.manifest.keys()))

    def test_frozen_import_paths_exist(self) -> None:
        for module_name in self.manifest["frozen_modules"]:
            imported = importlib.import_module(module_name)
            self.assertIsNotNone(imported)

    def test_runtime_symbols_exact_match_manifest(self) -> None:
        self.assertEqual(list(runtime.__all__), self.manifest["frozen_symbols"])
        for symbol in self.manifest["frozen_symbols"]:
            self.assertTrue(hasattr(runtime, symbol), msg=f"Missing runtime symbol: {symbol}")

    def test_entrypoint_symbols_exact_match_manifest(self) -> None:
        self.assertEqual(list(entrypoint.__all__), self.manifest["entrypoint_symbols"])
        for symbol in self.manifest["entrypoint_symbols"]:
            self.assertTrue(hasattr(entrypoint, symbol), msg=f"Missing entrypoint symbol: {symbol}")

    def test_api_surface_version_frozen(self) -> None:
        self.assertEqual(runtime.API_SURFACE_VERSION, "1.0.0-beta")
        self.assertEqual(entrypoint.API_SURFACE_VERSION, "1.0.0-beta")
        self.assertEqual(self.manifest["api_surface_version"], "1.0.0-beta")

    def test_envelope_shapes_match_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            intrinsic = IntrinsicToolExecutor()
            intrinsic_success = intrinsic.execute(
                tool_id="file_search",
                arguments={"root_path": tmp_dir, "pattern": "*", "recursive": False},
                context=_build_context(),
            )

        provider_backed = ProviderBackedToolExecutor()
        provider_error = provider_backed.execute(
            tool_id="llm_generate",
            provider_id="provider.default",
            arguments={"prompt": "x"},
            context=_build_context(),
            provider_entry=None,
        )

        mcp_success = chorais_to_mcp_envelope(
            ToolInvocationResult(
                tool_id="llm_generate",
                status="success",
                payload={"replay_metadata": {"tool_output": {"text": "ok"}}},
            )
        )
        mcp_error = chorais_to_mcp_envelope(
            ToolInvocationResult(
                tool_id="llm_generate",
                status="error",
                payload={},
                error={
                    "code": "runtime.execution.invocation_failed",
                    "message": "boom",
                    "error_type": "execution_error",
                },
            )
        )

        self.assertEqual(
            set(intrinsic_success.keys()),
            set(self.manifest["frozen_envelope_fields"]["tool_success_envelope"]),
        )
        self.assertEqual(
            set(provider_error.keys()),
            set(self.manifest["frozen_envelope_fields"]["tool_error_envelope"]),
        )
        self.assertEqual(
            set(mcp_success.keys()),
            set(self.manifest["frozen_envelope_fields"]["mcp_success_envelope"]),
        )
        self.assertEqual(
            set(mcp_error.keys()),
            set(self.manifest["frozen_envelope_fields"]["mcp_error_envelope"]),
        )

    def test_error_codes_match_manifest(self) -> None:
        binding = DefaultProviderBindingV1()
        observed = set()

        for code in (
            "invalid_envelope",
            "invalid_arguments",
            "tool_not_found",
            "provider_not_found",
            "provider_disabled",
            "server_unreachable",
            "replay_malformed",
            "execution_failed",
        ):
            mapped_code, _ = map_mcp_error(code)
            observed.add(mapped_code)

        with self.assertRaises(Exception) as bad_schema:
            binding.bind_provider(capability="", providers=())
        observed.add(bad_schema.exception.error_code)

        with self.assertRaises(Exception) as not_found:
            binding.bind_provider(capability="llm.generate", provider_hint="provider.none", providers=())
        observed.add(not_found.exception.error_code)

        with self.assertRaises(Exception) as mismatch:
            binding.bind_provider(
                capability="llm.generate",
                provider_hint="provider.embedding-only",
                providers=(
                    ProviderRegistryRecordV1(
                        provider_id="provider.embedding-only",
                        provider_name="Provider Embedding",
                        provider_version="1.0.0",
                        capabilities=("embed",),
                        enabled=True,
                    ),
                ),
            )
        observed.add(mismatch.exception.error_code)

        with self.assertRaises(Exception) as disabled:
            binding.bind_provider(
                capability="llm.generate",
                provider_hint="provider.disabled",
                providers=(
                    ProviderRegistryRecordV1(
                        provider_id="provider.disabled",
                        provider_name="Provider Disabled",
                        provider_version="1.0.0",
                        capabilities=("llm.generate",),
                        enabled=False,
                    ),
                ),
            )
        observed.add(disabled.exception.error_code)

        self.assertTrue(observed.issubset(set(self.manifest["frozen_error_codes"])))

    def test_metadata_fields_match_manifest(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            intrinsic = IntrinsicToolExecutor()
            intrinsic_success = intrinsic.execute(
                tool_id="file_search",
                arguments={"root_path": tmp_dir, "pattern": "*", "recursive": False},
                context=_build_context(),
            )

        metadata = intrinsic_success["output_metadata"]
        replay = intrinsic_success["replay_metadata"]
        required_metadata = set(self.manifest["frozen_metadata_fields"]["output_metadata"])
        required_replay = set(self.manifest["frozen_metadata_fields"]["replay_metadata"])

        self.assertTrue(required_metadata.issubset(set(metadata.keys())))
        self.assertTrue(required_replay.issubset(set(replay.keys())))

    def test_cli_schema_snapshot_frozen(self) -> None:
        observed = _parse_cli_schema()
        expected = self.schema_snapshot["cli"]["commands"]
        self.assertEqual(observed, expected)

    def test_lsp_schema_snapshot_frozen(self) -> None:
        observed_methods = _parse_lsp_method_names()
        expected_methods = sorted(self.schema_snapshot["lsp"]["methods"])
        self.assertEqual(observed_methods, expected_methods)

    def test_lsp_handler_exports_are_callable(self) -> None:
        handler = ScenaLSPHandlers()
        with self.assertRaises(Exception) as raised:
            handler.handle_request("scena/execute", {})
        self.assertIn("requires run_id or scena_spec", str(raised.exception))


if __name__ == "__main__":
    unittest.main()
