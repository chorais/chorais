from __future__ import annotations

import unittest
from dataclasses import dataclass
from typing import Any

from chorais.runtime.errors import TypedSnapshotAuthorityError, TypedSnapshotIntegrityError, TypedSnapshotMissingError
from chorais.runtime.scena_executor import ScenaExecutor
from chorais.scena.registry import ScenaConfig


@dataclass
class _Entry:
    metadata_extensions: dict[str, Any]


class _BaseDarkHub:
    def __init__(self, run_id: str) -> None:
        self._run_id = run_id
        self.providers = {"provider.alpha": object()}
        self._entry = _Entry(
            metadata_extensions={
                "governance_contract": {},
                "security_contract": {"trust_level": "trusted", "workspace_id": "ws-x1222-dark"},
                "provenance_contract": {"source_type": "runtime", "source_id": f"scena:{run_id}"},
                "federation_contract": {},
                "precedence_contract": {},
                "scena_lifecycle_contract": {"state": "PENDING", "storage_tier": "HOT"},
            }
        )

    def get_scena(self, run_id: str) -> ScenaConfig:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return ScenaConfig(run_id=run_id, assembly_id="assembly.x1222.dark", parameters_hash="sha256:x1222-dark")

    def get_registry(self, category: str) -> Any:
        if category != "scenas":
            raise KeyError(category)
        return self

    def get_entry(self, run_id: str) -> _Entry:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return self._entry

    def list(self) -> list[str]:
        return [self._run_id]

    def _transition(self, run_id: str, target: Any) -> None:
        del run_id, target

    def evaluate_scena_execution_envelope(self, **kwargs: Any) -> tuple[dict[str, Any], dict[str, Any]]:
        del kwargs
        return ({"allowed": True}, {"trace": []})


class _SnapshotRetrievalFailureHub(_BaseDarkHub):
    def get_runtime_snapshot(self) -> dict[str, Any]:
        return {
            "snapshot_id": "snapshot:runtime:00000001",
            "snapshot_kind": "runtime",
            "timestamp": "2026-05-30T00:00:00+00:00",
            "run_id": self._run_id,
            "payload": {"source": "runtime_hub_authority"},
        }

    def get_snapshot(self, snapshot_id: str) -> dict[str, Any]:
        raise RuntimeError(f"lookup failed for {snapshot_id}")


class _MissingSnapshotIdHub(_BaseDarkHub):
    def get_runtime_snapshot(self) -> dict[str, Any]:
        return {
            "snapshot_id": "",
            "snapshot_kind": "runtime",
            "timestamp": "2026-05-30T00:00:00+00:00",
            "run_id": self._run_id,
            "payload": {"source": "runtime_hub_authority"},
        }


class _CorruptedSnapshotPayloadHub(_BaseDarkHub):
    def get_runtime_snapshot(self) -> dict[str, Any]:
        return {
            "snapshot_id": "snapshot:runtime:00000001",
            "snapshot_kind": "runtime",
            "timestamp": "2026-05-30T00:00:00+00:00",
            "run_id": self._run_id,
            "payload": {"source": "runtime_hub_authority"},
        }

    def get_snapshot(self, snapshot_id: str) -> dict[str, Any]:
        del snapshot_id
        return {"snapshot_id": "snapshot:runtime:does-not-match"}


class _StubPersonaExecutor:
    def execute(self, persona_ir: Any, input_data: Any, context: Any) -> Any:
        del persona_ir, input_data, context
        return type("PersonaResult", (), {"output": "ok", "logs": []})()


class _StubClusterExecutor:
    def execute(self, cluster_ir: Any, input_data: Any, context: Any) -> Any:
        del cluster_ir, input_data, context
        return type("ClusterResult", (), {"output": "ok", "logs": []})()


class TestSnapshotAuthorityDarkX1222(unittest.TestCase):
    def test_hub_snapshot_retrieval_failure_raises_typed_snapshot_authority_error(self) -> None:
        executor = ScenaExecutor(
            _SnapshotRetrievalFailureHub("run-x1222-dark-authority"),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
        )
        with self.assertRaises(TypedSnapshotAuthorityError):
            executor.execute_run_id("run-x1222-dark-authority", initial_context={})

    def test_missing_snapshot_id_raises_typed_snapshot_missing_error(self) -> None:
        executor = ScenaExecutor(
            _MissingSnapshotIdHub("run-x1222-dark-missing"),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
        )
        with self.assertRaises(TypedSnapshotMissingError):
            executor.execute_run_id("run-x1222-dark-missing", initial_context={})

    def test_corrupted_snapshot_payload_raises_typed_snapshot_integrity_error(self) -> None:
        executor = ScenaExecutor(
            _CorruptedSnapshotPayloadHub("run-x1222-dark-integrity"),
            persona_executor=_StubPersonaExecutor(),
            cluster_executor=_StubClusterExecutor(),
        )
        with self.assertRaises(TypedSnapshotIntegrityError):
            executor.execute_run_id("run-x1222-dark-integrity", initial_context={})


if __name__ == "__main__":
    unittest.main()
