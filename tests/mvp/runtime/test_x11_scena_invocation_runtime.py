from __future__ import annotations

import unittest
from datetime import datetime, timezone
from unittest.mock import patch

from chord.ir.types import PersonaIR
from chorais.runtime.context import ExecutionContext, MemoryContext, ProviderContext
from chorais.runtime.errors import ProviderInvocationRuntimeError
from chorais.runtime.scena_invocation import MemoryInvocationEngine, ProviderInvocationEngine


class _FakeMemoryBackend:
    def __init__(self) -> None:
        self.entries: list[object] = []

    def embed(self, text: str):
        del text
        return [0.0]

    def retrieve(self, query: str, top_k: int = 10, filters=None):
        del query, top_k, filters
        return self.entries

    def score(self, query_embedding, entries):
        del query_embedding
        from chorais.memory.models import ScoredEntry

        return [ScoredEntry(entry=item, score=1.0) for item in entries]

    def write(self, entry):
        self.entries.append(entry)

    def capabilities(self):
        return {"supports_write": True}


class _FakeHub:
    def __init__(self) -> None:
        self.backend = _FakeMemoryBackend()

    def get_memory_backend(self, name: str):
        if name != "default":
            raise KeyError(name)
        return self.backend


class TestX11ScenaInvocationRuntime(unittest.TestCase):
    def _context(self) -> ExecutionContext:
        return ExecutionContext(
            request_id="req-x11",
            timestamp=datetime.now(timezone.utc),
            persona_id="Analyst@1.0",
            cluster_id=None,
            assembly_id=None,
            metadata={"runtime": {"provider": "provider.context", "model": "model.context"}},
            provider_context=ProviderContext(provider_registry={"provider.context": object()}, provider_config={}),
            memory_context=MemoryContext(memory_backend="default", active_backend_name="default"),
            provider_info={},
        )

    def test_provider_invocation_precedence_prefers_node_override(self) -> None:
        engine = ProviderInvocationEngine(registry_hub=object())
        context = self._context()

        with patch("chorais.runtime.scena_invocation.select_provider", return_value="provider.node") as mock_select:
            with patch("chorais.runtime.scena_invocation.invoke_provider") as mock_invoke:
                mock_invoke.return_value = type(
                    "ProviderResponse",
                    (),
                    {
                        "output_text": "ok",
                        "provider_name": "provider.node",
                        "model_name": "model.node",
                        "metadata": {"latency_ms": 10},
                    },
                )()

                result = engine.invoke(
                    context,
                    node_descriptor={"id": "node-1", "provider": "provider.node", "model": "model.node"},
                    prompt_payload="hello",
                )

        self.assertEqual(result.provider_name, "provider.node")
        self.assertEqual(result.model_name, "model.node")
        self.assertEqual(result.output_text, "ok")
        self.assertEqual(result.provider_provenance["provider_name"], "provider.node")
        self.assertEqual(result.provider_provenance["model_name"], "model.node")
        request = mock_select.call_args[0][1]
        self.assertEqual(request["provider"], "provider.node")
        self.assertEqual(request["model"], "model.node")

    def test_provider_invocation_does_not_auto_fallback_without_policy(self) -> None:
        engine = ProviderInvocationEngine(registry_hub=object())
        context = self._context()

        with patch("chorais.runtime.scena_invocation.select_provider", return_value="provider.context"):
            with patch(
                "chorais.runtime.scena_invocation.invoke_provider",
                side_effect=ProviderInvocationRuntimeError("boom"),
            ):
                with patch("chorais.runtime.scena_invocation.fallback_to_next_provider") as mock_fallback:
                    with self.assertRaises(ProviderInvocationRuntimeError):
                        engine.invoke(
                            context,
                            node_descriptor={"id": "node-2"},
                            prompt_payload="hello",
                        )

        mock_fallback.assert_not_called()

    def test_provider_invocation_uses_fallback_when_policy_declared(self) -> None:
        engine = ProviderInvocationEngine(registry_hub=object())
        context = self._context()

        with patch("chorais.runtime.scena_invocation.select_provider", return_value="provider.primary"):
            with patch(
                "chorais.runtime.scena_invocation.invoke_provider",
                side_effect=ProviderInvocationRuntimeError("first failed"),
            ):
                with patch("chorais.runtime.scena_invocation.fallback_to_next_provider") as mock_fallback:
                    mock_fallback.return_value = type(
                        "ProviderResponse",
                        (),
                        {
                            "output_text": "fallback-ok",
                            "provider_name": "provider.fallback",
                            "model_name": "model.fallback",
                            "metadata": {},
                        },
                    )()
                    result = engine.invoke(
                        context,
                        node_descriptor={
                            "id": "node-3",
                            "fallback_policy": {"fallback_providers": ["provider.fallback"]},
                        },
                        prompt_payload="hello",
                    )

        self.assertEqual(result.output_text, "fallback-ok")
        self.assertEqual(result.fallbacks_used, ["provider.fallback"])
        self.assertEqual(result.retry_attempts, 1)
        self.assertEqual(result.provider_provenance["fallbacks_used"], ["provider.fallback"])

    def test_memory_invocation_uses_memory_runtime_and_attaches_provenance(self) -> None:
        hub = _FakeHub()
        engine = MemoryInvocationEngine(registry_hub=hub)
        context = self._context()

        write_result = engine.write_from_node(
            context,
            node_descriptor={"id": "node-4", "run_id": "run-4", "memory_backend": "default"},
            value_payload="remember this",
        )
        read_result = engine.read_for_node(
            context,
            node_descriptor={"id": "node-5", "run_id": "run-4", "memory_backend": "default"},
            query_payload="remember",
        )

        self.assertEqual(write_result.operation, "write")
        self.assertEqual(write_result.backend_name, "default")
        self.assertEqual(write_result.provenance["node_id"], "node-4")
        self.assertEqual(write_result.memory_provenance["memory_backend_id"], "default")
        self.assertEqual(write_result.memory_provenance["write_count"], 1)
        self.assertEqual(read_result.operation, "read")
        self.assertEqual(read_result.backend_name, "default")
        self.assertEqual(read_result.provenance["run_id"], "run-4")
        self.assertGreaterEqual(read_result.memory_provenance["read_count"], 0)
        self.assertTrue(isinstance(read_result.payload, list))

    def test_memory_invocation_legacy_hook_path_requires_explicit_marker(self) -> None:
        hub = _FakeHub()
        engine = MemoryInvocationEngine(registry_hub=hub)
        context = self._context()

        persona_ir = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={},
            config={"memory_enabled": True},
            profile="major",
        )

        result = engine.read_for_node(
            context,
            node_descriptor={
                "id": "node-legacy",
                "run_id": "run-legacy",
                "use_legacy_memory_hooks": True,
                "persona_ir": persona_ir,
            },
            query_payload="ignored",
        )

        self.assertEqual(result.operation, "read")
        self.assertEqual(result.backend_name, "default")


if __name__ == "__main__":
    unittest.main()
