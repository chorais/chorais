from __future__ import annotations

import unittest

from chorais.core_identity import compute_identity_hash
from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.evaluators.contract import EvaluatorContext, EvaluatorMetadata
from chorais.execution.evaluators.replay_sealing import ReplaySealingEvaluator
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.pipes.adapter import PipeAdapter
from chorais.pipes.chains.registry import PipeChainRegistry
from chorais.pipes.registry import PipeRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry


class _StubPipe(PipeAdapter):
    def __call__(self, input, *, context=None):
        return input


class TestX134PipeChainsPack(unittest.TestCase):
    def _hub(self) -> RuntimeRegistryHub:
        pipes = PipeRegistry()
        pipes.register_pipes_pack_v1()

        chains = PipeChainRegistry()
        chains.register_chains_pack_v1()

        return RuntimeRegistryHub(
            providers=ProviderRegistry(),
            memory=MemoryRegistry(),
            safety=SafetyRegistry(),
            pipes=pipes,
            pipe_chains=chains,
        )

    def test_chain_pack_registration(self) -> None:
        reg = PipeChainRegistry()
        reg.register_chains_pack_v1()

        expected = {
            "linear_chain@1.0",
            "conditional_chain@1.0",
            "branching_chain@1.0",
        }
        self.assertTrue(expected.issubset(set(reg.list_chains())))

    def test_chain_identity_contract_determinism(self) -> None:
        reg = PipeChainRegistry()
        reg.register_chains_pack_v1()
        entry = reg.get_entry("linear_chain@1.0")

        identity_contract = entry.metadata_extensions["identity_contract"]
        payload = identity_contract["payload"]
        self.assertEqual(identity_contract["hash"], compute_identity_hash(payload))

    def test_execute_chain_linear(self) -> None:
        hub = self._hub()
        result = hub.execute_chain(
            chain_name="linear_chain@1.0",
            input_payload="  hi\nthere ",
            metadata=None,
        )
        self.assertEqual(result["output"], "hi there")
        self.assertEqual(result["chain_type"], "linear_chain")
        self.assertEqual(len(result["pipe_hop_trace"]), 2)
        self.assertTrue(all(item["pipe_identity_hash"] for item in result["pipe_hop_trace"]))

    def test_execute_chain_conditional_is_deterministic(self) -> None:
        hub = self._hub()
        result = hub.execute_chain(
            chain_name="conditional_chain@1.0",
            input_payload="  hi there ",
            metadata={"run_extract": True},
        )
        self.assertEqual(result["chain_type"], "conditional_chain")
        pipe_names = [item["pipe_name"] for item in result["pipe_hop_trace"]]
        self.assertEqual(pipe_names, ["sanitize@1.0", "extract@1.0"])

    def test_execute_chain_branching_fan_out_and_fan_in_deterministic(self) -> None:
        hub = self._hub()
        first = hub.execute_chain(
            chain_name="branching_chain@1.0",
            input_payload="  Hi There  ",
            metadata={"run_alpha": True, "run_beta": True, "operation": "upper"},
        )
        second = hub.execute_chain(
            chain_name="branching_chain@1.0",
            input_payload="  Hi There  ",
            metadata={"run_alpha": True, "run_beta": True, "operation": "upper"},
        )

        self.assertEqual(first["branch_ids"], ["alpha", "beta"])
        self.assertEqual(first["branch_ids"], second["branch_ids"])
        self.assertEqual(first["output"], second["output"])
        self.assertEqual(first["merge_strategy"], "map_by_branch")
        self.assertEqual(first["branch_outputs"]["alpha"], "Hi There")
        self.assertEqual(first["branch_outputs"]["beta"], "HI THERE")
        self.assertEqual(first["branch_hop_traces"], second["branch_hop_traces"])

    def test_branching_manifest_validation_rejects_invalid_branching_map(self) -> None:
        builder = RuntimeRegistryHubBuilder().with_pipe_entry("sanitize@1.0", _StubPipe())
        builder.with_stdlib_pipe_chain_manifest(
            {
                "pipe_chains": [
                    {
                        "name": "bad_branching",
                        "version": "1.0",
                        "chain_type": "branching",
                        "ordered_pipe_list": ["sanitize@1.0"],
                        "branching_map": {},
                        "merge_strategy": "map_by_branch",
                    }
                ]
            }
        )
        self.assertTrue(any(item["code"] == "X7B97" for item in builder.boundary_diagnostics))

    def test_branching_replay_mismatch_detection_branch_trace_and_merge(self) -> None:
        hub = self._hub()
        run = hub.execute_chain(
            chain_name="branching_chain@1.0",
            input_payload="  a b  ",
            metadata={"run_alpha": True, "run_beta": True},
        )

        replay_contract = dict(run["metadata"]["replay_sealing_contract"])
        replay_contract.update(
            {
                "scena_canonical_hash": "a" * 64,
                "registry_canonical_hash": "b" * 64,
                "execution_envelope_hash": "c" * 64,
                "sealing_timestamp": "2026-01-01T00:00:00Z",
                "sealing_posture": "production",
                "sealing_version": "1.0.0",
                "sealing_provenance": {
                    "source_type": "workspace",
                    "source_id": "ws",
                    "workspace_id": "ws-1",
                },
                "federated_sealing_metadata": {},
                "branch_hop_traces": {
                    "alpha": [{"hop_index": 0, "pipe_name": "sanitize@1.0", "pipe_identity_hash": "x" * 64}],
                    "beta": run["branch_hop_traces"]["beta"],
                },
                "merge_strategy": "list_by_branch",
            }
        )

        subject = {
            "id": "run-1",
            "category": "scenas",
            "scena_payload": None,
            "registry_payload": None,
            "execution_envelope_payload": None,
            "chain_identity_payload": run["chain_identity_payload"],
            "branch_ids": run["branch_ids"],
            "branch_hop_traces": run["branch_hop_traces"],
            "merge_strategy": run["merge_strategy"],
        }

        evaluator = ReplaySealingEvaluator()
        result = evaluator.evaluate(
            subject=subject,
            metadata=EvaluatorMetadata(
                metadata_extensions={"replay_sealing_contract": replay_contract},
                provenance_metadata={"source_type": "workspace", "source_id": "ws", "workspace_id": "ws-1"},
            ),
            context=EvaluatorContext(workspace_id="ws-1", posture="production", security_level="trusted"),
        )
        self.assertFalse(result.allowed)
        self.assertTrue(any(diag.code == "X7R64" for diag in result.diagnostics))


if __name__ == "__main__":
    unittest.main()
