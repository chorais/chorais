from __future__ import annotations

import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from typing import Any

from chorais.cli.exec_scena import (
    ChordValidationTransportError,
    ScenaIntegrationError,
    build_integration_hub,
    validate_chord_transport,
)
from chorais.cli.main import main
from chorais.runtime.errors import TypedScenaNormalizationError, TypedSnapshotMissingError
from chorais.lsp.scena_handlers import ScenaIntegrationNotFoundError, ScenaLSPHandlers
from chorais.runtime.scena_executor import (
    ScenaExecutionContractError,
    ScenaExecutor,
    ScenaGraphNormalizationError,
    ScenaRuntimeDiagnosticsError,
    ScenaRuntimeProvenanceError,
)


class _FailingProviderEngine:
    def invoke(self, context: Any, node_descriptor: dict[str, Any], prompt_payload: Any, resolved_target: dict[str, Any] | None = None) -> Any:
        del context, node_descriptor, prompt_payload, resolved_target
        raise RuntimeError("provider exploded")


class _FailingMemoryEngine:
    def read_for_node(self, context: Any, node_descriptor: dict[str, Any], query_payload: Any) -> Any:
        del context, node_descriptor, query_payload
        raise RuntimeError("memory read exploded")

    def write_from_node(self, context: Any, node_descriptor: dict[str, Any], value_payload: Any) -> Any:
        del context, node_descriptor, value_payload
        raise RuntimeError("memory write exploded")


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, input_data, context
        return type("PersonaResult", (), {"output": "ok", "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, input_data, context
        return type("ClusterResult", (), {"output": "ok", "logs": []})()


class _HubProxy:
    def __init__(self, inner: Any) -> None:
        self._inner = inner

    def __getattr__(self, name: str) -> Any:
        return getattr(self._inner, name)


class _GovernanceBlockedHub(_HubProxy):
    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[dict[str, Any], dict[str, Any]]:
        del kwargs
        raise RuntimeError("envelope construction blocked")


class _PermissiveHub(_HubProxy):
    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[dict[str, Any], dict[str, Any]]:
        del kwargs
        return ({"allowed": True}, {"trace": []})


class _BrokenProvenanceExecutor(ScenaExecutor):
    def _build_provenance_chain(self, state: dict[str, Any]) -> dict[str, Any]:
        del state
        return {
            "run_id": "broken",
            "scena_provenance": {"run_id": "broken", "status": "failed"},
            "node_provenance": {},
            "snapshot_index": {},
            "bad": lambda: None,
        }


class _BrokenSnapshotHub(_HubProxy):
    def get_runtime_snapshot(self) -> dict[str, Any]:
        payload = self._inner.get_runtime_snapshot()
        payload.pop("snapshot_id", None)
        return payload


class _BrokenDiagnosticsExecutor(ScenaExecutor):
    def _build_node_diagnostics(
        self,
        *,
        node_id: str,
        node_provenance: dict[str, Any],
        snapshot_index: dict[str, Any],
        p95_duration: int,
    ) -> dict[str, Any]:
        payload = super()._build_node_diagnostics(
            node_id=node_id,
            node_provenance=node_provenance,
            snapshot_index=snapshot_index,
            p95_duration=p95_duration,
        )
        payload["non_serializable"] = lambda: None
        return payload


class TestScenaE2EDarkX1111(unittest.TestCase):
    def _has_execution_failure(self, diagnostics: list[dict[str, Any]]) -> bool:
        return any(item.get("code") in {"execution_failed", "node_execution_failed"} for item in diagnostics)

    def test_malformed_spec_raises_typed_contract_error(self) -> None:
        with self.assertRaises(ScenaExecutionContractError):
            ScenaExecutor(_PermissiveHub(build_integration_hub())).execute_spec(["not-a-dict"], initial_context={})

    def test_graph_normalization_failure_is_typed(self) -> None:
        spec = {
            "run_id": "run-x1111-dup-nodes",
            "steps": [
                {"id": "dup", "kind": "provider", "provider": "provider.integration", "model": "model.integration", "prompt": "a", "output_name": "o1"},
                {"id": "dup", "kind": "provider", "provider": "provider.integration", "model": "model.integration", "prompt": "b", "output_name": "o2"},
            ],
        }
        with self.assertRaises(TypedScenaNormalizationError) as normalization_ctx:
            ScenaExecutor(_PermissiveHub(build_integration_hub())).execute_spec(spec, initial_context={"variables": {}})
        self.assertIsInstance(normalization_ctx.exception.underlying, ScenaGraphNormalizationError)
        self.assertIn("duplicate node id 'dup'", str(normalization_ctx.exception.underlying))

    def test_governance_blocked_yields_blocked_status_and_minimal_provenance(self) -> None:
        spec = {
            "run_id": "run-x1111-gov-blocked",
            "steps": [
                {"id": "n1", "kind": "provider", "provider": "provider.integration", "model": "model.integration", "prompt": "x", "output_name": "out"}
            ],
        }
        result = ScenaExecutor(
            _GovernanceBlockedHub(build_integration_hub()),
            provider_engine=_FailingProviderEngine(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
        ).execute_spec(spec, initial_context={"variables": {}})

        self.assertEqual(result.status, "blocked")
        self.assertIn("scena_provenance", result.provenance_chain)
        self.assertEqual(result.provenance_chain["scena_provenance"]["status"], "blocked")
        self.assertTrue(any(item.get("code") == "governance_blocked" for item in result.diagnostics))

    def test_provider_and_memory_failures_surface_in_diagnostics_and_provenance(self) -> None:
        provider_spec = {
            "run_id": "run-x1111-provider-fail",
            "steps": [{"id": "n1", "kind": "provider", "prompt": "boom", "output_name": "out"}],
        }
        memory_spec = {
            "run_id": "run-x1111-memory-fail",
            "steps": [{"id": "n1", "kind": "memory", "operation": "read", "query": "q", "output_name": "out"}],
        }

        provider_result = ScenaExecutor(
            _PermissiveHub(build_integration_hub()),
            provider_engine=_FailingProviderEngine(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
        ).execute_spec(provider_spec, initial_context={"variables": {}})
        self.assertEqual(provider_result.status, "failed")
        self.assertEqual(provider_result.provenance_chain["scena_provenance"]["status"], "failed")
        self.assertTrue(self._has_execution_failure(provider_result.diagnostics))

        memory_result = ScenaExecutor(
            _PermissiveHub(build_integration_hub()),
            memory_engine=_FailingMemoryEngine(),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
        ).execute_spec(memory_spec, initial_context={"variables": {}})
        self.assertEqual(memory_result.status, "failed")
        self.assertTrue(self._has_execution_failure(memory_result.diagnostics))
        self.assertIn("n1", memory_result.provenance_chain["node_provenance"])

    def test_pipe_and_binding_failures_are_captured(self) -> None:
        pipe_spec = {
            "run_id": "run-x1111-pipe-fail",
            "steps": [
                {
                    "id": "n1",
                    "kind": "provider",
                    "provider": "provider.integration",
                    "model": "model.integration",
                    "prompt": ["not-a-string"],
                    "pre_pipes": ["string.upper"],
                    "output_name": "out",
                }
            ],
        }
        binding_spec = {
            "run_id": "run-x1111-binding-fail",
            "steps": [
                {"id": "n1", "kind": "provider", "provider": "provider.integration", "model": "model.integration", "prompt": "a", "output_name": "dup"},
                {"id": "n2", "kind": "provider", "provider": "provider.integration", "model": "model.integration", "prompt": "b", "output_name": "dup"},
            ],
        }

        pipe_result = ScenaExecutor(_PermissiveHub(build_integration_hub())).execute_spec(pipe_spec, initial_context={"variables": {}})
        self.assertEqual(pipe_result.status, "failed")
        self.assertTrue(self._has_execution_failure(pipe_result.diagnostics))

        binding_result = ScenaExecutor(_PermissiveHub(build_integration_hub())).execute_spec(binding_spec, initial_context={"variables": {}})
        self.assertEqual(binding_result.status, "failed")
        self.assertTrue(self._has_execution_failure(binding_result.diagnostics))

    def test_provenance_snapshot_and_diagnostics_integrity_failures_raise_typed_errors(self) -> None:
        spec = {
            "run_id": "run-x1111-integrity",
            "steps": [{"id": "n1", "kind": "provider", "prompt": "x", "output_name": "out"}],
        }

        with self.assertRaises(ScenaRuntimeProvenanceError):
            _BrokenProvenanceExecutor(
                _PermissiveHub(build_integration_hub()),
                provider_engine=_FailingProviderEngine(),
                persona_executor=_StubPersonaExecutor(),
                cluster_executor=_StubClusterExecutor(),
            ).execute_spec(spec, initial_context={"variables": {}})

        with self.assertRaises(TypedSnapshotMissingError) as snapshot_ctx:
            ScenaExecutor(_BrokenSnapshotHub(_PermissiveHub(build_integration_hub()))).execute_spec(spec, initial_context={"variables": {}})
        self.assertEqual(snapshot_ctx.exception.details["missing_fields"], ["snapshot_id"])

        with self.assertRaises(ScenaRuntimeDiagnosticsError):
            _BrokenDiagnosticsExecutor(
                _PermissiveHub(build_integration_hub()),
                provider_engine=_FailingProviderEngine(),
                persona_executor=_StubPersonaExecutor(),
                cluster_executor=_StubClusterExecutor(),
            ).execute_spec(spec, initial_context={"variables": {}})

    def test_cli_lsp_and_chord_transport_malformed_inputs_are_typed_and_no_crash(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            spec_path = Path(td) / "bad-spec.json"
            spec_path.write_text("[]", encoding="utf-8")

            out = io.StringIO()
            err = io.StringIO()
            with redirect_stdout(out), redirect_stderr(err):
                code = main(["exec-scena", str(spec_path), "--json"])
            self.assertEqual(code, 1)
            payload = json.loads(out.getvalue())
            self.assertEqual(payload["error_code"], "runtime.execution.invocation_failed")
            self.assertEqual(payload["stage_id"], "cli.scena_validation")
            self.assertEqual(payload["metadata"]["exception_type"], "ScenaIntegrationError")

        handlers = ScenaLSPHandlers()
        with self.assertRaises(ScenaIntegrationError):
            handlers.handle_request("scena/execute", {"scena_spec": ["bad"]})
        with self.assertRaises(ScenaIntegrationNotFoundError):
            handlers.handle_request("scena/snapshot", {"snapshot_id": "snapshot:runtime:missing"})

        malformed = "scena > Broken@1.0.0 { stage Start { tool bootstrap(mode: \"safe\") }"
        with self.assertRaises(ChordValidationTransportError):
            validate_chord_transport(surface="persona", uri="file:///workspace/broken.chord", text=malformed)

        with self.assertRaises(ChordValidationTransportError):
            validate_chord_transport(surface="unsupported", uri="file:///workspace/broken.chord", text=malformed)


if __name__ == "__main__":
    unittest.main()
