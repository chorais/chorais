from __future__ import annotations

import unittest

from chorais.core_identity import compute_identity_hash
from chorais.execution.evaluators.contract import EvaluatorContext, EvaluatorMetadata
from chorais.execution.evaluators.replay_sealing import ReplaySealingEvaluator
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.pipes.chains.registry import PipeChainRegistry
from chorais.pipes.optimizer import PipeOptimizerEngine
from chorais.pipes.registry import PipeRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry


class TestX1342PipeOptimizerPack(unittest.TestCase):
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

    def test_dead_hop_elimination_correctness(self) -> None:
        engine = PipeOptimizerEngine()
        chain = {
            "chain_name": "opt",
            "chain_version": "1.0",
            "chain_type": "linear_chain",
            "ordered_pipe_list": ["identity@1.0", "sanitize@1.0", "noop@1.0", "transform@1.0"],
        }
        result = engine.optimize(chain_metadata=chain)
        optimized = result["optimized_chain_metadata"]
        self.assertEqual(optimized["ordered_pipe_list"], ["sanitize@1.0", "transform@1.0"])

    def test_pipe_fusion_correctness(self) -> None:
        engine = PipeOptimizerEngine()
        chain = {
            "chain_name": "fusion",
            "chain_version": "1.0",
            "chain_type": "linear_chain",
            "ordered_pipe_list": ["transform@1.0", "transform@1.0", "route@1.0"],
            "fusion_hints": [
                {
                    "left": "transform@1.0",
                    "right": "transform@1.0",
                    "fused_pipe": "transform@1.0",
                    "schema_compatible": True,
                    "execution_contract_allows_fusion": True,
                }
            ],
        }
        result = engine.optimize(chain_metadata=chain)
        self.assertEqual(result["optimized_chain_metadata"]["ordered_pipe_list"], ["transform@1.0", "route@1.0"])

    def test_metadata_shortcut_correctness(self) -> None:
        engine = PipeOptimizerEngine()
        chain = {
            "chain_name": "shortcut",
            "chain_version": "1.0",
            "chain_type": "linear_chain",
            "ordered_pipe_list": ["transform@1.0", "transform@1.0", "route@1.0"],
            "redundant_pairs": [["transform@1.0", "transform@1.0"]],
        }
        result = engine.optimize(chain_metadata=chain)
        self.assertEqual(result["optimized_chain_metadata"]["ordered_pipe_list"], ["transform@1.0", "route@1.0"])

    def test_branching_chain_optimization_correctness(self) -> None:
        engine = PipeOptimizerEngine()
        chain = {
            "chain_name": "branching",
            "chain_version": "1.0",
            "chain_type": "branching",
            "ordered_pipe_list": ["sanitize@1.0"],
            "branching_map": {
                "alpha": {
                    "ordered_pipe_list": ["sanitize@1.0", "transform@1.0"],
                    "predicate": {"source": "metadata", "key": "run_alpha", "equals": True},
                },
                "beta": {
                    "ordered_pipe_list": ["sanitize@1.0", "transform@1.0"],
                    "predicate": {"source": "metadata", "key": "run_alpha", "equals": True},
                },
                "gamma": {
                    "ordered_pipe_list": ["sanitize@1.0", "extract@1.0"],
                    "predicate": {"source": "metadata", "key": "run_gamma", "equals": True},
                },
            },
        }
        result = engine.optimize(chain_metadata=chain, execution_metadata={"run_alpha": True, "run_gamma": False})
        optimized = result["optimized_chain_metadata"]
        self.assertIn("alpha", optimized["branching_map"])
        self.assertNotIn("gamma", optimized["branching_map"])
        self.assertEqual(optimized.get("optimized_branch_aliases", {}).get("beta"), "alpha")

    def test_optimizer_output_is_deterministic(self) -> None:
        engine = PipeOptimizerEngine()
        chain = {
            "chain_name": "det",
            "chain_version": "1.0",
            "chain_type": "linear_chain",
            "ordered_pipe_list": ["transform@1.0", "transform@1.0"],
            "redundant_pairs": [["transform@1.0", "transform@1.0"]],
        }
        first = engine.optimize(chain_metadata=chain)
        second = engine.optimize(chain_metadata=chain)
        self.assertEqual(first["optimized_chain_metadata"], second["optimized_chain_metadata"])
        self.assertEqual(first["optimizer_identity_hash"], second["optimizer_identity_hash"])
        self.assertEqual(first["optimizer_trace"], second["optimizer_trace"])

    def test_identity_and_compatibility_contract_correctness(self) -> None:
        engine = PipeOptimizerEngine()
        chain = {
            "chain_name": "id",
            "chain_version": "1.0",
            "chain_type": "linear_chain",
            "ordered_pipe_list": ["sanitize@1.0", "transform@1.0"],
        }
        result = engine.optimize(chain_metadata=chain)
        optimized = result["optimized_chain_metadata"]
        contract = optimized["optimizer_contract"]
        payload = {
            "chain_name": chain["chain_name"],
            "chain_version": chain["chain_version"],
            "chain_type": chain["chain_type"],
            "ordered_pipe_list": optimized["ordered_pipe_list"],
            "branching_map": dict(optimized.get("branching_map") or {}),
            "merge_strategy": optimized.get("merge_strategy"),
            "optimizer_trace": contract["optimizer_trace"],
        }
        self.assertEqual(contract["optimizer_identity_hash"], compute_identity_hash(payload))
        self.assertEqual(optimized["optimized_compatibility_contract"]["compatibility_level"], "stable")

    def test_replay_sealing_optimizer_mismatch_detection(self) -> None:
        hub = self._hub()
        run = hub.execute_chain(
            chain_name="linear_chain@1.0",
            input_payload="  hi ",
            metadata={"identity_hops": ["identity@1.0"]},
        )

        sealing_contract = dict(run["metadata"]["replay_sealing_contract"])
        sealing_contract.update(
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
                "optimizer_trace": [{"rule": "dead_hop_elimination", "action": "different"}],
            }
        )

        subject = {
            "id": "run-1",
            "category": "scenas",
            "scena_payload": None,
            "registry_payload": None,
            "execution_envelope_payload": None,
            "optimizer_identity_payload": {
                "chain_name": "linear_chain",
                "chain_version": "1.0",
                "chain_type": "linear_chain",
                "ordered_pipe_list": run["optimized_chain_metadata"]["ordered_pipe_list"],
                "branching_map": {},
                "merge_strategy": None,
                "optimizer_trace": run["optimizer_trace"],
            },
            "optimizer_trace": run["optimizer_trace"],
            "optimized_hop_list": run["optimized_chain_metadata"]["ordered_pipe_list"],
        }

        evaluator = ReplaySealingEvaluator()
        result = evaluator.evaluate(
            subject=subject,
            metadata=EvaluatorMetadata(
                metadata_extensions={"replay_sealing_contract": sealing_contract},
                provenance_metadata={"source_type": "workspace", "source_id": "ws", "workspace_id": "ws-1"},
            ),
            context=EvaluatorContext(workspace_id="ws-1", posture="production", security_level="trusted"),
        )
        self.assertFalse(result.allowed)
        self.assertTrue(any(diag.code == "X7R64" for diag in result.diagnostics))


if __name__ == "__main__":
    unittest.main()
