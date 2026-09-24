"""Shared deterministic snapshot-authority hub mixin (P2-C / K-R1 1a-real-hybrid).

Extracted from the canonical precedent `DeterministicStressHub`
(`tests/mvp/scena/_helpers_large.py:15`) so every scena-mvp test stub can
satisfy the executor's snapshot-authority contract
(`chorais/runtime/scena_executor.py::_capture_snapshot`) without each file
hand-rolling a partial copy — the drift that produced the run-2
`TypedSnapshotAuthorityError` family.

Determinism contract (matches _helpers_large exactly):
- frozen snapshot timestamp (no wall clock),
- counter-based snapshot ids (deterministic given execution order),
- snapshot cache keyed by id (`get_snapshot`).

Usage — mixin into a test hub stub that already implements the executor's
four hub methods (get_scena / get_registry / get_pipe /
evaluate_scena_execution_envelope):

    from tests.mvp.scena._snapshot_hub_stub import SnapshotAuthorityHubMixin

    class _FakeHub(SnapshotAuthorityHubMixin):
        def __init__(self, run_id: str = "run-x115") -> None:
            self._init_snapshot_state(run_id)
            ... existing custom behaviours ...

If the host stub already sets `_run_id` itself, `_init_snapshot_state` still
owns `_counter` / `_snapshots` and is safe to call first.
"""

from __future__ import annotations

from typing import Any

# Frozen anchor: identical to DeterministicStressHub so cross-helper digests agree.
FROZEN_SNAPSHOT_TIMESTAMP = "2026-05-30T00:00:00+00:00"


class SnapshotAuthorityHubMixin:
    def _init_snapshot_state(self, run_id: str) -> None:
        self._run_id = run_id
        self._counter = 0
        self._snapshots: dict[str, dict[str, Any]] = {}

    def _snapshot(self, kind: str) -> dict[str, Any]:
        self._counter += 1
        snap = {
            "snapshot_id": f"snapshot:{kind}:{self._counter:08d}",
            "snapshot_kind": kind,
            "timestamp": FROZEN_SNAPSHOT_TIMESTAMP,
            "run_id": self._run_id,
            "payload": {"source": "runtime_hub_authority", "kind": kind, "seq": self._counter},
        }
        self._snapshots[snap["snapshot_id"]] = dict(snap)
        return dict(snap)

    def get_runtime_snapshot(self) -> dict[str, Any]:
        return self._snapshot("runtime")

    def get_provider_snapshot(self) -> dict[str, Any]:
        return self._snapshot("provider")

    def get_memory_snapshot(self) -> dict[str, Any]:
        return self._snapshot("memory")

    def get_persona_snapshot(self) -> dict[str, Any]:
        return self._snapshot("persona")

    def get_cluster_snapshot(self) -> dict[str, Any]:
        return self._snapshot("cluster")

    def get_scena_snapshot(self, run_id: str) -> dict[str, Any]:
        if run_id != self._run_id:
            raise KeyError(run_id)
        return self._snapshot("scena")

    def get_snapshot(self, snapshot_id: str) -> dict[str, Any]:
        return dict(self._snapshots[snapshot_id])