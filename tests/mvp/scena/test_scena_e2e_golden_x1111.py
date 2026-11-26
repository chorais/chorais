from __future__ import annotations

import io
import json
import tempfile
import time
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from typing import Any

from chorais.cli.exec_scena import build_integration_hub, execute_scena_transport, format_scena_execution_payload
from chorais.cli.main import main
from chorais.execution.hub import RuntimeRegistryHub
from chorais.lsp.scena_handlers import ScenaLSPHandlers
from chorais.runtime.scena_executor import ScenaExecutor
from chorais.scena.registry import ScenaConfig


class _HubProxy:
    def __init__(self, inner: Any) -> None:
        self._inner = inner

    def __getattr__(self, name: str) -> Any:
        return getattr(self._inner, name)


class _PermissiveHub(_HubProxy):
    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[dict[str, Any], dict[str, Any]]:
        del kwargs
        return ({"allowed": True}, {"trace": []})


class _E2EProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, resolved_target
        provider = str(node_descriptor.get("provider") or "provider.integration")
        model = str(node_descriptor.get("model") or "model.integration")
        text = f"provider:{prompt_payload}"
        return type(
            "ProviderResult",
            (),
            {
                "output_text": text,
                "provider_name": provider,
                "model_name": model,
                "retry_attempts": 1,
                "fallbacks_used": ["provider.fallback"],
                "fallback_chain": ["provider.fallback"],
                "retry_metadata": {"max_attempts": 2},
                "provider_provenance": {
                    "provider_name": provider,
                    "model_name": model,
                    "retry_attempts": 1,
                    "fallbacks_used": ["provider.fallback"],
                    "latency_ms": 5,
                    "retry_metadata": {"max_attempts": 2},
                },
                "diagnostics": [],
            },
        )()


class _E2EMemoryEngine:
    def read_for_node(self, context: Any, node_descriptor: dict[str, Any], query_payload: Any) -> Any:
        del context
        backend = str(node_descriptor.get("memory_backend") or "default")
        payload = [{"text": f"mem:{query_payload}"}]
        return type(
            "MemoryRead",
            (),
            {
                "operation": "read",
                "backend_name": backend,
                "payload": payload,
                "memory_provenance": {
                    "memory_backend_id": backend,
                    "operation": "read",
                    "read_count": len(payload),
                    "write_count": 0,
                    "latency_ms": 3,
                    "policy": {"limit": 1, "sort": "timestamp_desc"},
                },
                "provenance": {},
                "diagnostics": [],
            },
        )()

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context
        backend = str(node_descriptor.get("memory_backend") or "default")
        return type(
            "MemoryWrite",
            (),
            {
                "operation": "write",
                "backend_name": backend,
                "payload": {"stored": str(value_payload)},
                "memory_provenance": {
                    "memory_backend_id": backend,
                    "operation": "write",
                    "read_count": 0,
                    "write_count": 1,
                    "latency_ms": 4,
                    "policy": {"merge_strategy": "append", "write_visibility": "local"},
                },
                "provenance": {},
                "diagnostics": [],
            },
        )()


class _E2EPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, context
        return type("PersonaResult", (), {"output": f"persona:{input_data}", "logs": []})()


class _E2EClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, context
        return type("ClusterResult", (), {"output": f"cluster:{input_data}", "logs": []})()


class _TimedScenaExecutor(ScenaExecutor):
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.last_chain_ms = 0.0
        self.last_diag_ms = 0.0

    def _build_provenance_chain(self, state: dict[str, Any]) -> dict[str, Any]:
        start = time.monotonic()
        result = super()._build_provenance_chain(state)
        self.last_chain_ms = (time.monotonic() - start) * 1000.0
        return result

    def _derive_and_attach_diagnostics(self, state: dict[str, Any], provenance_chain: dict[str, Any]) -> None:
        start = time.monotonic()
        super()._derive_and_attach_diagnostics(state, provenance_chain)
        self.last_diag_ms = (time.monotonic() - start) * 1000.0


class TestScenaE2EGoldenX1111(unittest.TestCase):
    def _register_scena(self, hub: RuntimeRegistryHub, run_id: str) -> None:
        scena_registry = hub.get_registry("scenas")
        scena_registry.register(
            run_id,
            ScenaConfig(run_id=run_id, assembly_id="asm.x1111", parameters_hash="sha256:x1111", version="1.0.0"),
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-x1111"},
                "provenance_contract": {"source_type": "runtime", "source_id": f"scena:{run_id}"},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "PENDING", "storage_tier": "HOT"},
            },
        )

    def test_simple_scena_e2e_and_transport_parity(self) -> None:
        run_id = "run-x1111-simple"
        hub = _PermissiveHub(build_integration_hub())

        spec = {
            "run_id": run_id,
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "provider": "provider.integration",
                    "model": "model.integration",
                    "prompt": "hello",
                    "output_name": "out",
                }
            ],
        }

        start = time.monotonic()
        direct_result = ScenaExecutor(hub).execute_spec(spec, initial_context={"variables": {}})
        exec_ms = (time.monotonic() - start) * 1000.0
        self.assertLess(exec_ms, 2000.0)

        direct_payload = format_scena_execution_payload(direct_result)
        cli_payload = execute_scena_transport(spec, hub=hub, initial_context={"variables": {}})
        lsp_payload = ScenaLSPHandlers(hub=hub).handle_request(
            "scena/execute",
            {"scena_spec": spec, "initial_context": {"variables": {}}},
        )

        self.assertEqual(cli_payload["scena_result"]["run_id"], lsp_payload["scena_result"]["run_id"])
        self.assertEqual(cli_payload["scena_result"]["status"], lsp_payload["scena_result"]["status"])
        self.assertEqual(
            cli_payload["provenance_chain"]["scena_provenance"]["status"],
            lsp_payload["provenance_chain"]["scena_provenance"]["status"],
        )
        self.assertIn("provenance_chain", direct_payload)
        self.assertIn("diagnostics", direct_payload)
        self.assertTrue(direct_payload["snapshot_ids"])
        json.dumps(direct_payload, sort_keys=True)
        json.dumps(cli_payload, sort_keys=True)
        json.dumps(lsp_payload, sort_keys=True)

    def test_multi_node_provider_memory_pipe_binding_retry_policy_and_persona_cluster_targets(self) -> None:
        run_id = "run-x1111-multi"
        hub = _PermissiveHub(build_integration_hub())

        executor = _TimedScenaExecutor(
            hub,
            persona_executor=_E2EPersonaExecutor(),
            cluster_executor=_E2EClusterExecutor(),
            provider_engine=_E2EProviderEngine(),
            memory_engine=_E2EMemoryEngine(),
        )
        spec = {
            "run_id": run_id,
            "steps": [
                {"id": "persona1", "kind": "persona", "persona": "Analyst", "prompt": "seed", "output_name": "persona_out"},
                {"id": "cluster1", "kind": "cluster", "cluster": "Router", "depends_on": ["persona1"], "output_name": "cluster_out"},
                {
                    "id": "provider1",
                    "kind": "provider",
                    "depends_on": ["cluster1"],
                    "provider": "provider.integration",
                    "model": "model.integration",
                    "retry_policy": {"max_attempts": 2, "backoff_strategy": "constant", "retry_on": ["timeout"]},
                    "fallback_policy": {"fallback_providers": ["provider.fallback"]},
                    "pre_pipes": ["string.upper"],
                    "post_pipes": ["string.concat"],
                    "output_name": "provider_out",
                },
                {
                    "id": "memory_write1",
                    "kind": "memory",
                    "operation": "write",
                    "depends_on": ["provider1"],
                    "memory_backend": "default",
                    "memory_write_policy": {"merge_strategy": "append", "retention_hint": "short", "write_visibility": "local"},
                    "output_name": "memory_write_out",
                },
                {
                    "id": "memory_read1",
                    "kind": "memory",
                    "operation": "read",
                    "depends_on": ["memory_write1"],
                    "memory_backend": "default",
                    "memory_read_policy": {"filter": {}, "limit": 1, "sort": "timestamp_desc"},
                    "post_memory_pipes": ["list.length"],
                    "output_name": "memory_read_out",
                },
            ],
        }

        start = time.monotonic()
        result = executor.execute_spec(spec, initial_context={"variables": {}})
        elapsed_ms = (time.monotonic() - start) * 1000.0

        self.assertEqual(result.status, "success")
        self.assertLess(elapsed_ms, 2000.0)
        self.assertLess(executor.last_chain_ms, 2000.0)
        self.assertLess(executor.last_diag_ms, 2000.0)

        self.assertEqual(result.provenance_summary["counts"]["executed"], 5)
        self.assertEqual(result.provenance_chain["diagnostics"]["executed_nodes"], 5)
        self.assertEqual(result.provenance_chain["diagnostics"]["failed_nodes"], 0)
        self.assertEqual(result.provenance_chain["diagnostics"]["blocked_nodes"], 0)

        for node_id in ["persona1", "cluster1", "provider1", "memory_write1", "memory_read1"]:
            self.assertIn(node_id, result.node_results)
            self.assertIn(node_id, result.provenance_chain["node_provenance"])
            self.assertIn(node_id, result.provenance_chain["node_diagnostics"])

        provider_diag = result.provenance_chain["node_diagnostics"]["provider1"]
        self.assertEqual(provider_diag["provider"]["retry_attempts"], 1)
        self.assertEqual(provider_diag["provider"]["fallbacks_used"], ["provider.fallback"])
        self.assertGreaterEqual(provider_diag["pipes"]["pipe_chain_length"], 2)

        memory_diag = result.provenance_chain["node_diagnostics"]["memory_read1"]
        self.assertEqual(memory_diag["memory"]["read_count"], 1)

        # Snapshot surface validation across all kinds.
        runtime_snapshot = hub.get_runtime_snapshot()
        provider_snapshot = hub.get_provider_snapshot()
        memory_snapshot = hub.get_memory_snapshot()
        persona_snapshot = hub.get_persona_snapshot()
        cluster_snapshot = hub.get_cluster_snapshot()
        self._register_scena(hub, run_id)
        scena_snapshot = hub.get_scena_snapshot(run_id)
        for snap in [runtime_snapshot, provider_snapshot, memory_snapshot, persona_snapshot, cluster_snapshot, scena_snapshot]:
            self.assertIn("snapshot_id", snap)
            self.assertIn("snapshot_kind", snap)
            json.dumps(snap, sort_keys=True)

    def test_cli_main_json_matches_transport_shape(self) -> None:
        spec = {
            "run_id": "run-x1111-cli-main",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "provider": "provider.integration",
                    "model": "model.integration",
                    "prompt": "hello",
                    "output_name": "out",
                }
            ],
        }
        with tempfile.TemporaryDirectory() as td:
            spec_path = Path(td) / "spec.json"
            spec_path.write_text(json.dumps(spec), encoding="utf-8")

            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["exec-scena", str(spec_path), "--json"])

        self.assertEqual(code, 0)
        self.assertEqual(err.getvalue(), "")
        payload = json.loads(out.getvalue())
        self.assertIn("provenance_chain", payload)
        self.assertIn("diagnostics", payload)
        self.assertIn("snapshot_ids", payload)


if __name__ == "__main__":
    unittest.main()
