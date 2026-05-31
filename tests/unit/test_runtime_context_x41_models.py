from __future__ import annotations

import unittest
from datetime import datetime, timezone
from types import MappingProxyType

from chorais.runtime.context import (
    ExecutionContext,
    ExecutionContextError,
    MemoryContext,
    ProviderContext,
    ScenaRuntimeContext,
    TokenBudgetContext,
)


class _MemoryBackendStub:
    def retrieve(self, query, retrieval_config=None):
        return {"query": query, "k": (retrieval_config or {}).get("k", 0)}

    def embed(self, text):
        return [len(text)]

    def write(self, entry):
        return {"written": entry}

    def score(self, results):
        return sorted(results)


class TestX41ExecutionContextModel(unittest.TestCase):
    def _context(self) -> ExecutionContext:
        return ExecutionContext(
            request_id="req-1",
            timestamp=datetime.now(tz=timezone.utc),
            persona_id="Analyst@1.0",
            cluster_id=None,
            assembly_id=None,
            scena_context=ScenaRuntimeContext(resources_effective_ir={}),
            provider_context=ProviderContext(
                provider_registry={"anthropic": object(), "openai": object()},
                active_provider="openai",
                fallback_providers=["anthropic"],
            ),
            memory_context=MemoryContext(memory_backend=_MemoryBackendStub()),
            safety_context={"mode": "strict"},
            token_budget_context=TokenBudgetContext(token_ceiling=1000),
            metadata={"trace": {"id": "t1"}},
            runtime_state=MappingProxyType({"phase": "init"}),
        )

    def test_construction_attaches_all_subcontexts(self):
        ctx = self._context()
        self.assertIsNotNone(ctx.scena_context)
        self.assertIsNotNone(ctx.provider_context)
        self.assertIsNotNone(ctx.memory_context)
        self.assertIsNotNone(ctx.safety_context)
        self.assertIsNotNone(ctx.token_budget_context)
        self.assertEqual(dict(ctx.runtime_state)["phase"], "init")

    def test_clone_is_immutable_copy(self):
        ctx = self._context()
        cloned = ctx.clone()

        self.assertEqual(cloned.request_id, ctx.request_id)
        self.assertEqual(cloned.persona_id, ctx.persona_id)

        cloned.metadata["trace"]["id"] = "changed"
        self.assertEqual(ctx.metadata["trace"]["id"], "t1")

    def test_shallow_update_returns_new_context(self):
        ctx = self._context()
        updated = ctx.shallow_update(metadata={"k": "v"})

        self.assertIsNot(updated, ctx)
        self.assertEqual(updated.metadata, {"k": "v"})
        self.assertEqual(ctx.metadata["trace"]["id"], "t1")

    def test_deep_update_merges_nested_dicts(self):
        ctx = self._context()
        updated = ctx.deep_update(metadata={"trace": {"span": "s1"}})

        self.assertEqual(updated.metadata["trace"]["id"], "t1")
        self.assertEqual(updated.metadata["trace"]["span"], "s1")

    def test_context_layering_uses_deep_update(self):
        ctx = self._context()
        layered = ctx.layer(metadata={"runtime": {"attempt": 1}})

        self.assertEqual(layered.metadata["trace"]["id"], "t1")
        self.assertEqual(layered.metadata["runtime"]["attempt"], 1)

    def test_no_circular_references_allowed(self):
        ctx = self._context()
        with self.assertRaises(ExecutionContextError):
            ctx.shallow_update(safety_context=ctx)


class TestX412ScenaRuntimeContext(unittest.TestCase):
    def test_check_timeout(self):
        scena = ScenaRuntimeContext(
            resources_effective_ir={},
            timeout_limits={"max_seconds": 5},
        )
        self.assertTrue(scena.check_timeout(5))
        self.assertFalse(scena.check_timeout(6))

    def test_check_concurrency(self):
        scena = ScenaRuntimeContext(
            resources_effective_ir={},
            concurrency_limits={"max_parallel": 3},
        )
        self.assertTrue(scena.check_concurrency(3))
        self.assertFalse(scena.check_concurrency(4))

    def test_check_token_budget(self):
        scena = ScenaRuntimeContext(
            resources_effective_ir={},
            token_ceiling=100,
        )
        self.assertTrue(scena.check_token_budget(100))
        self.assertFalse(scena.check_token_budget(101))


class TestX413ProviderContext(unittest.TestCase):
    def _provider_context(self) -> ProviderContext:
        return ProviderContext(
            provider_registry={"zeta": object(), "alpha": object(), "beta": object()},
            active_provider=None,
            fallback_providers=["zeta", "beta"],
            provider_config={"temperature": 0.2},
            provider_token_usage={},
        )

    def test_select_provider_is_deterministic(self):
        ctx = self._provider_context()
        selected = ctx.select_provider()
        self.assertEqual(selected, "alpha")

    def test_select_provider_with_preferred(self):
        ctx = self._provider_context()
        selected = ctx.select_provider(preferred="beta")
        self.assertEqual(selected, "beta")

    def test_record_token_usage(self):
        ctx = self._provider_context()
        ctx.select_provider(preferred="beta")
        ctx.record_token_usage(12)
        ctx.record_token_usage(8)
        self.assertEqual(ctx.provider_token_usage["beta"], 20)

    def test_fallback_to_next_provider(self):
        ctx = self._provider_context()
        ctx.select_provider(preferred="alpha")
        next_provider = ctx.fallback_to_next_provider()
        self.assertEqual(next_provider, "beta")
        self.assertEqual(ctx.active_provider, "beta")


class TestX414MemoryContext(unittest.TestCase):
    def _memory_context(self, write_policy: str = "append") -> MemoryContext:
        return MemoryContext(
            memory_backend=_MemoryBackendStub(),
            retrieval_config={"k": 5},
            write_policy=write_policy,
            memory_stats={"reads": 0, "writes": 0, "embeds": 0, "scores": 0},
        )

    def test_retrieve_embed_score_write(self):
        ctx = self._memory_context()

        retrieved = ctx.retrieve("hello")
        embedding = ctx.embed("abc")
        scored = ctx.score([3, 1, 2])
        written = ctx.write({"id": "e1"})

        self.assertEqual(retrieved["k"], 5)
        self.assertEqual(embedding, [3])
        self.assertEqual(scored, [1, 2, 3])
        self.assertEqual(written["written"]["id"], "e1")

        self.assertEqual(ctx.memory_stats["reads"], 1)
        self.assertEqual(ctx.memory_stats["embeds"], 1)
        self.assertEqual(ctx.memory_stats["scores"], 1)
        self.assertEqual(ctx.memory_stats["writes"], 1)

    def test_write_policy_deny_blocks_writes(self):
        ctx = self._memory_context(write_policy="deny")
        with self.assertRaises(ExecutionContextError):
            ctx.write({"id": "denied"})


if __name__ == "__main__":
    unittest.main()
