from __future__ import annotations

import json
from pathlib import Path
import unittest

from chorais.core_identity import compute_identity_hash, serialize_identity
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.pipes.adapter import PipeAdapter
from chorais.pipes.registry import PipeRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry


class _StubPipe(PipeAdapter):
    def __call__(self, input, *, context=None):
        return input


class TestX133PipesFastlane(unittest.TestCase):
    def test_protected_core_registration_rejection(self) -> None:
        reg = PipeRegistry()
        reg.register_pipes_pack_v1()
        with self.assertRaises(ValueError):
            reg.register("sanitize@1.0", _StubPipe())
        with self.assertRaises(ValueError):
            reg.register("extract@1.0", _StubPipe())

    def test_identity_determinism_for_pipes(self) -> None:
        reg = PipeRegistry()
        reg.register_pipes_pack_v1()
        payload = reg.get_entry("sanitize@1.0").metadata_extensions["identity_contract"]["payload"]
        self.assertEqual(serialize_identity(payload), serialize_identity(payload))
        self.assertEqual(compute_identity_hash(payload), compute_identity_hash(payload))

    def test_spec_drift_detection_for_protected_core_pipes(self) -> None:
        spec_path = Path(__file__).resolve().parents[2] / "spec" / "core" / "core-artefact-hashes-v1.json"
        payload = json.loads(spec_path.read_text(encoding="utf-8"))
        artefacts = payload.get("artefacts") or {}
        self.assertIn("pipes/sanitize@1.0", artefacts)
        self.assertIn("pipes/extract@1.0", artefacts)
        for key in ("pipes/sanitize@1.0", "pipes/extract@1.0"):
            identity = artefacts[key]["identity"]
            self.assertEqual(artefacts[key]["sha256"], compute_identity_hash(identity))

    def test_pipe_execution_smoke_single_hop(self) -> None:
        reg = PipeRegistry()
        reg.register_pipes_pack_v1()
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            pipes=reg,
        )
        result = hub.execute_pipe_chain_single_hop(chain=["sanitize@1.0"], value=" hi ")
        self.assertEqual(result["output"], "hi")

    def test_namespace_impersonation_rejection(self) -> None:
        reg = PipeRegistry()
        with self.assertRaises(ValueError):
            reg.register("workspace.pipe", _StubPipe(), namespace="stdlib", source="runtime_registry", identity_version="1.0")

    def test_version_gazumping_rejection(self) -> None:
        reg = PipeRegistry()
        reg.register_pipes_pack_v1()
        with self.assertRaises(ValueError):
            reg.register("sanitize@1.1", _StubPipe())


if __name__ == "__main__":
    unittest.main()
