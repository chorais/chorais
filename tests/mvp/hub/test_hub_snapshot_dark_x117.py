from __future__ import annotations

import unittest

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry
from chorais.scena.registry import ScenaRegistry


class TestHubSnapshotDarkX117(unittest.TestCase):
    def _build_hub(self) -> RuntimeRegistryHub:
        return RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            scenas=ScenaRegistry(),
        )

    def test_unknown_run_id_raises_typed_snapshot_error(self) -> None:
        hub = self._build_hub()
        with self.assertRaises(RuntimeRegistryHub.RuntimeSnapshotError):
            hub.get_scena_snapshot("missing-run")

    def test_empty_run_id_raises_typed_snapshot_error(self) -> None:
        hub = self._build_hub()
        with self.assertRaises(RuntimeRegistryHub.RuntimeSnapshotError):
            hub.get_scena_snapshot("   ")

    def test_mutated_internal_registry_state_raises_typed_snapshot_error(self) -> None:
        hub = self._build_hub()
        object.__setattr__(hub, "_registries", [])
        with self.assertRaises(RuntimeRegistryHub.RuntimeSnapshotError):
            hub.get_runtime_snapshot()

    def test_snapshot_rejects_non_serializable_live_objects(self) -> None:
        hub = self._build_hub()
        hub.boundary_diagnostics.append({"code": "X", "live": lambda: None})
        with self.assertRaises(RuntimeRegistryHub.RuntimeSnapshotError):
            hub.get_runtime_snapshot()


if __name__ == "__main__":
    unittest.main()
