from __future__ import annotations

import unittest

from chorais.core_identity import compute_identity_hash
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.pipes.adapter import PipeAdapter
from chorais.pipes.registry import PipeRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry


class _StubPipe(PipeAdapter):
    def __call__(self, input, *, context=None):
        return input


class TestX133PipesPack(unittest.TestCase):
    def test_pipe_registration_pack_v1(self) -> None:
        reg = PipeRegistry()
        reg.register_pipes_pack_v1()

        expected = {
            "sanitize@1.0",
            "extract@1.0",
            "transform@1.0",
            "route@1.0",
            "aggregate@1.0",
            "emit@1.0",
        }
        self.assertTrue(expected.issubset(set(reg.list_pipes())))

    def test_metadata_schema_validation_and_contract_refs(self) -> None:
        reg = PipeRegistry()
        reg.register_pipes_pack_v1()
        entry = reg.get_entry("sanitize@1.0")
        pipe_contract = entry.metadata_extensions["pipe_contract"]
        self.assertEqual(pipe_contract["category"], "pipe")
        self.assertEqual(pipe_contract["version"], "1.0")
        self.assertIn("pipe-metadata-schema.md", pipe_contract["metadata_schema_ref"])
        self.assertIn("pipe-execution-contract.md", pipe_contract["execution_contract_ref"])
        self.assertIn("pipe-governance-contract.md", pipe_contract["governance_contract_ref"])

    def test_identity_contract_correctness(self) -> None:
        reg = PipeRegistry()
        reg.register_pipes_pack_v1()
        entry = reg.get_entry("extract@1.0")
        identity_contract = entry.metadata_extensions["identity_contract"]
        payload = identity_contract["payload"]
        self.assertEqual(identity_contract["hash"], compute_identity_hash(payload))

    def test_compatibility_contract_present(self) -> None:
        reg = PipeRegistry()
        reg.register_pipes_pack_v1()
        entry = reg.get_entry("transform@1.0")
        compatibility = entry.metadata_extensions["compatibility_contract"]
        self.assertEqual(compatibility["compatibility_level"], "stable")
        self.assertIn("compatibility_evaluator_inputs", compatibility)

    def test_protected_core_enforcement_for_sanitize_extract(self) -> None:
        reg = PipeRegistry()
        reg.register_pipes_pack_v1()

        with self.assertRaises(ValueError):
            reg.register("sanitize@1.0", _StubPipe())

        with self.assertRaises(ValueError):
            reg.register("extract@1.0", _StubPipe())

    def test_hub_execution_semantics_and_replay_metadata_injection(self) -> None:
        reg = PipeRegistry()
        reg.register_pipes_pack_v1()
        hub = RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            pipes=reg,
        )

        result = hub.execute_pipe(name="sanitize@1.0", value="  a\n b  ")
        self.assertEqual(result["output"], "a b")
        replay = result["metadata"]["replay_sealing_contract"]
        self.assertEqual(replay["pipe_category"], "pipe")
        self.assertEqual(replay["pipe_version"], "1.0")
        self.assertEqual(replay["pipe_name"], "sanitize@1.0")
        self.assertTrue(len(str(replay["pipe_identity_hash"])) == 64)


if __name__ == "__main__":
    unittest.main()
