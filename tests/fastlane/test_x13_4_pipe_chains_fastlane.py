from __future__ import annotations

import unittest

from chorais.core_identity import compute_identity_hash, serialize_identity
from chorais.execution.evaluators.contract import EvaluatorContext, EvaluatorMetadata
from chorais.execution.evaluators.replay_sealing import ReplaySealingEvaluator
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.pipes.chains.adapters import LinearChainAdapter
from chorais.pipes.chains.registry import PipeChainRegistry
from chorais.pipes.registry import PipeRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry


class TestX134PipeChainsFastlane(unittest.TestCase):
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

    def test_namespace_impersonation_rejection(self) -> None:
        reg = PipeChainRegistry()
        with self.assertRaises(ValueError):
            reg.register(
                "workspace.chain",
                LinearChainAdapter(),
                namespace="stdlib",
                source="runtime_registry",
                metadata_extensions={
                    "chain_contract": {
                        "category": "pipe_chain",
                        "name": "workspace.chain",
                        "version": "1.0",
                        "chain_type": "linear_chain",
                    },
                    "ordered_pipe_list": ["sanitize@1.0"],
                    "protection_contract": {"class": "overrideable"},
                    "compatibility_contract": {"compatibility_level": "stable"},
                    "security_contract": {"trust_level": "authorized"},
                    "provenance_contract": {
                        "source_type": "workspace",
                        "source_id": "workspace",
                        "source_uri": "workspace://local",
                    },
                },
            )

    def test_version_gazumping_rejection(self) -> None:
        reg = PipeChainRegistry()
        reg.register_chains_pack_v1()
        with self.assertRaises(ValueError):
            reg.register(
                "linear_chain@1.1",
                LinearChainAdapter(),
                metadata_extensions={
                    "chain_contract": {
                        "category": "pipe_chain",
                        "name": "linear_chain",
                        "version": "1.0",
                        "chain_type": "linear_chain",
                    },
                    "ordered_pipe_list": ["sanitize@1.0"],
                    "protection_contract": {"class": "overrideable"},
                    "compatibility_contract": {"compatibility_level": "stable"},
                    "security_contract": {"trust_level": "authorized"},
                    "provenance_contract": {
                        "source_type": "runtime",
                        "source_id": "runtime",
                        "source_uri": "runtime://chains",
                    },
                },
            )

    def test_chain_smoke_execution(self) -> None:
        hub = self._hub()
        result = hub.execute_chain(
            chain_name="linear_chain@1.0",
            input_payload="  hello\nworld  ",
            metadata=None,
        )
        self.assertEqual(result["output"], "hello world")
        self.assertEqual(result["chain_type"], "linear_chain")

    def test_branching_chain_smoke_execution(self) -> None:
        hub = self._hub()
        result = hub.execute_chain(
            chain_name="branching_chain@1.0",
            input_payload="  hello world  ",
            metadata={"run_alpha": True, "run_beta": True, "operation": "upper"},
        )
        self.assertEqual(result["chain_type"], "branching")
        self.assertEqual(result["branch_ids"], ["alpha", "beta"])
        self.assertEqual(result["output"], {"alpha": "hello world", "beta": "HELLO WORLD"})
        self.assertEqual(result["merge_strategy"], "map_by_branch")

    def test_branching_chain_identity_determinism(self) -> None:
        reg = PipeChainRegistry()
        reg.register_chains_pack_v1()
        payload = reg.get_entry("branching_chain@1.0").metadata_extensions["identity_contract"]["payload"]
        self.assertEqual(serialize_identity(payload), serialize_identity(payload))
        self.assertEqual(compute_identity_hash(payload), compute_identity_hash(payload))

    def test_replay_sealing_chain_identity_and_hop_trace_mismatch(self) -> None:
        hub = self._hub()
        run_result = hub.execute_chain(
            chain_name="linear_chain@1.0",
            input_payload="  hi ",
            metadata=None,
        )

        sealing_contract = dict(run_result["metadata"].get("replay_sealing_contract") or {})
        sealing_contract["scena_canonical_hash"] = "a" * 64
        sealing_contract["registry_canonical_hash"] = "b" * 64
        sealing_contract["execution_envelope_hash"] = "c" * 64
        sealing_contract["sealing_timestamp"] = "2026-01-01T00:00:00Z"
        sealing_contract["sealing_posture"] = "production"
        sealing_contract["sealing_version"] = "1.0.0"
        sealing_contract["sealing_provenance"] = {
            "source_type": "workspace",
            "source_id": "ws",
            "workspace_id": "ws-1",
        }
        sealing_contract["federated_sealing_metadata"] = {}
        sealing_contract["chain_identity_hash"] = run_result["chain_identity_hash"]
        sealing_contract["pipe_hop_trace"] = [{"hop_index": 0, "pipe_name": "sanitize@1.0", "pipe_identity_hash": "x" * 64}]

        subject = {
            "id": "run-1",
            "category": "scenas",
            "scena_payload": None,
            "registry_payload": None,
            "execution_envelope_payload": None,
            "chain_identity_payload": run_result["chain_identity_payload"],
            "pipe_hop_trace": run_result["pipe_hop_trace"],
        }

        evaluator = ReplaySealingEvaluator()
        metadata = EvaluatorMetadata(
            metadata_extensions={"replay_sealing_contract": sealing_contract},
            provenance_metadata={"source_type": "workspace", "source_id": "ws", "workspace_id": "ws-1"},
        )
        context = EvaluatorContext(workspace_id="ws-1", posture="production", security_level="trusted")
        result = evaluator.evaluate(subject=subject, metadata=metadata, context=context)
        self.assertFalse(result.allowed)
        self.assertTrue(any(diag.code == "X7R64" for diag in result.diagnostics))


if __name__ == "__main__":
    unittest.main()
