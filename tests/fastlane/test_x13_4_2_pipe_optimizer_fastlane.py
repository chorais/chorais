from __future__ import annotations

import unittest

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.pipes.chains.registry import PipeChainRegistry
from chorais.pipes.optimizer import PipeOptimizerEngine
from chorais.pipes.registry import PipeRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry


class TestX1342PipeOptimizerFastlane(unittest.TestCase):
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

    def test_identity_determinism(self) -> None:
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
        self.assertEqual(first["optimizer_identity_hash"], second["optimizer_identity_hash"])

    def test_optimization_smoke(self) -> None:
        hub = self._hub()
        result = hub.execute_chain(
            chain_name="linear_chain@1.0",
            input_payload="  hello world  ",
            metadata={"redundant_pairs": [["transform@1.0", "transform@1.0"]]},
        )
        self.assertEqual(result["output"], "hello world")
        self.assertTrue(result["optimizer_identity_hash"])
        self.assertIsInstance(result["optimizer_trace"], list)

    def test_fusion_determinism(self) -> None:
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
                }
            ],
        }
        first = engine.optimize(chain_metadata=chain)
        second = engine.optimize(chain_metadata=chain)
        self.assertEqual(first["optimized_chain_metadata"]["ordered_pipe_list"], second["optimized_chain_metadata"]["ordered_pipe_list"])

    def test_dead_hop_elimination(self) -> None:
        engine = PipeOptimizerEngine()
        chain = {
            "chain_name": "dead",
            "chain_version": "1.0",
            "chain_type": "linear_chain",
            "ordered_pipe_list": ["identity@1.0", "transform@1.0", "noop@1.0"],
        }
        result = engine.optimize(chain_metadata=chain)
        self.assertEqual(result["optimized_chain_metadata"]["ordered_pipe_list"], ["transform@1.0"])

    def test_branching_optimization(self) -> None:
        engine = PipeOptimizerEngine()
        chain = {
            "chain_name": "branch",
            "chain_version": "1.0",
            "chain_type": "branching",
            "ordered_pipe_list": ["sanitize@1.0"],
            "branching_map": {
                "a": {
                    "ordered_pipe_list": ["sanitize@1.0", "transform@1.0"],
                    "predicate": {"source": "metadata", "key": "run_a", "equals": True},
                },
                "b": {
                    "ordered_pipe_list": ["sanitize@1.0", "transform@1.0"],
                    "predicate": {"source": "metadata", "key": "run_a", "equals": True},
                },
                "c": {
                    "ordered_pipe_list": ["sanitize@1.0", "extract@1.0"],
                    "predicate": {"source": "metadata", "key": "run_c", "equals": True},
                },
            },
        }
        result = engine.optimize(chain_metadata=chain, execution_metadata={"run_a": True, "run_c": False})
        self.assertIn("a", result["optimized_chain_metadata"]["branching_map"])
        self.assertNotIn("c", result["optimized_chain_metadata"]["branching_map"])

    def test_protected_core_boundary_enforcement(self) -> None:
        hub = self._hub()
        result = hub.optimize_chain(
            {
                "chain_name": "boundary",
                "chain_version": "1.0",
                "chain_type": "linear_chain",
                "ordered_pipe_list": ["sanitize@1.0", "extract@1.0"],
                "identity_hops": ["sanitize@1.0", "extract@1.0"],
            }
        )
        optimized = result["optimized_chain_metadata"]["ordered_pipe_list"]
        self.assertIn("sanitize@1.0", optimized)
        self.assertIn("extract@1.0", optimized)


if __name__ == "__main__":
    unittest.main()
