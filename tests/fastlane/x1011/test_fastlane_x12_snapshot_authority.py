from __future__ import annotations

import time
import unittest
from typing import Any

from chorais.runtime.errors import TypedSnapshotAuthorityError
from tests.fastlane.x1011._helpers import build_executor, build_registered_hub


class _BrokenSnapshotHub:
    def __init__(self, inner: Any) -> None:
        self._inner = inner

    def __getattr__(self, name: str) -> Any:
        return getattr(self._inner, name)

    def get_snapshot(self, snapshot_id: str) -> dict[str, Any]:
        raise RuntimeError(f"forced snapshot retrieval failure for {snapshot_id}")


class TestFastlaneX12SnapshotAuthority(unittest.TestCase):
    def test_minimal_scena_with_forced_snapshot_failure_returns_typed_error_under_2s(self) -> None:
        broken_hub = _BrokenSnapshotHub(build_registered_hub("run-fastlane-x12-snap-fail"))
        executor, _ = build_executor(broken_hub)

        started = time.perf_counter()
        with self.assertRaises(TypedSnapshotAuthorityError):
            executor.execute_run_id(
                "run-fastlane-x12-snap-fail",
                {"steps": [{"id": "n1", "kind": "provider", "prompt": "x", "output_name": "out"}]},
            )
        elapsed = time.perf_counter() - started

        self.assertLess(elapsed, 2.0)

    def test_minimal_scena_with_authoritative_snapshot_path_succeeds_under_2s(self) -> None:
        hub = build_registered_hub("run-fastlane-x12-snap-ok")
        executor, _ = build_executor(hub)

        started = time.perf_counter()
        result = executor.execute_run_id(
            "run-fastlane-x12-snap-ok",
            {"steps": [{"id": "n1", "kind": "provider", "prompt": "ok", "output_name": "out"}]},
        )
        elapsed = time.perf_counter() - started

        self.assertEqual(result.status, "success")
        self.assertTrue(result.provenance_summary["scena_start_snapshot_id"])
        self.assertTrue(result.provenance_summary["scena_end_snapshot_id"])
        self.assertLess(elapsed, 2.0)


if __name__ == "__main__":
    unittest.main()
