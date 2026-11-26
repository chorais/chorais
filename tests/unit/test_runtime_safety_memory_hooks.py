from __future__ import annotations

import unittest

from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.adapter import MemoryAdapter
from chorais.memory.registry import MemoryRegistry
from chord.ir.types import MapIR, PersonaIR, StringIR
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContextBuilder
from chorais.memory.runtime import MemoryRetrievalError, MemoryWritebackError, memory_retrieve, memory_writeback
from chorais.runtime.persona_executor import PersonaExecutor, PersonaMemoryError, PersonaSafetyError
from chorais.safety.adapter import SafetyAdapter
from chorais.safety.registry import SafetyRegistry
from chorais.safety.runtime import SafetyViolationError, safety_post_check, safety_pre_check


class _MemoryBackend(MemoryAdapter):
    def __init__(self) -> None:
        self.writes: list[dict] = []

    def retrieve(self, query: str, context):
        return [{"value": f"retrieved:{query}"}] if query else []

    def embed(self, text: str, context):
        return [0.1]

    def write(self, entry: dict, context) -> None:
        self.writes.append(dict(entry))


class _SafetyPipeline(SafetyAdapter):
    def __init__(self) -> None:
        self.inputs: list[str] = []
        self.outputs: list[str] = []

    def check_input(self, input_data, context) -> None:
        self.inputs.append(str(input_data))

    def check_output(self, output_data, context) -> None:
        self.outputs.append(str(output_data))


def _hub() -> RuntimeRegistryHub:
    providers = ProviderRegistry()
    memory = MemoryRegistry()
    safety = SafetyRegistry()
    return RuntimeRegistryHub(providers=providers, memory=memory, safety=safety)


def _persona() -> PersonaIR:
    return PersonaIR(
        name="Analyst",
        version="1.0",
        cognition={},
        config={
            "provider": StringIR("openai"),
            "model": StringIR("gpt-4"),
        },
        profile="major",
    )


def _executor(output: str = "safe-output") -> tuple[PersonaExecutor, MockProviderAdapter]:
    registry = ProviderRegistry()
    adapter = MockProviderAdapter(default_output=output)
    registry.register("openai", adapter, identity_version="1.0")
    return PersonaExecutor(registry), adapter


class TestSafetyHooks(unittest.TestCase):
    def test_safety_pre_check_safe(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        safety_pre_check("hello world", persona, context)

    def test_safety_pre_check_unsafe_input(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [{"safety": {"forbidden_input_terms": ["forbidden"]}}]

        with self.assertRaises(SafetyViolationError) as cm:
            safety_pre_check("this is forbidden content", persona, context)

        self.assertEqual(cm.exception.stage, "pre_execution")
        self.assertIn("forbidden", cm.exception.violations)

    def test_safety_post_check_unsafe_output(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [{"safety": {"forbidden_output_terms": ["leak"]}}]

        with self.assertRaises(SafetyViolationError) as cm:
            safety_post_check("output with leak marker", persona, context)

        self.assertEqual(cm.exception.stage, "post_execution")
        self.assertIn("leak", cm.exception.violations)

    def test_persona_executor_rejects_unsafe_input(self):
        executor, _ = _executor()
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [{"safety": {"forbidden_input_terms": ["banword"]}}]

        with self.assertRaises(PersonaSafetyError) as cm:
            executor.execute(persona, {"prompt": "contains banword"}, context)

        self.assertEqual(cm.exception.stage, "pre_execution")
        self.assertIn("banword", cm.exception.violations)

    def test_persona_executor_rejects_unsafe_output(self):
        executor, _ = _executor(output="this output has secret")
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [{"safety": {"forbidden_output_terms": ["secret"]}}]

        with self.assertRaises(PersonaSafetyError) as cm:
            executor.execute(persona, {"prompt": "hi"}, context)

        self.assertEqual(cm.exception.stage, "post_execution")
        self.assertIn("secret", cm.exception.violations)


class TestMemoryHooks(unittest.TestCase):
    def test_memory_retrieve_returns_entries(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.memory_state["entries"] = [{"value": "fact-a"}, {"value": "fact-b"}]

        entries = memory_retrieve(persona, context)
        self.assertEqual(len(entries), 2)

    def test_memory_retrieve_typed_error_for_invalid_state(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.memory_state["entries"] = "not-a-list"

        with self.assertRaises(MemoryRetrievalError):
            memory_retrieve(persona, context)

    def test_memory_writeback_ephemeral_stores_entry(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [{"memory": {"writeback_enabled": True, "mode": "ephemeral"}}]

        memory_writeback("final response", persona, context)
        entries = context.memory_state.get("entries", [])
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["value"], "final response")

    def test_memory_writeback_persistent_stub_queue(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [{"memory": {"writeback_enabled": True, "mode": "persistent"}}]

        memory_writeback("persist me", persona, context)

        self.assertEqual(context.memory_state.get("entries", []), [])
        queue = context.memory_state.get("persistent_queue", [])
        self.assertEqual(len(queue), 1)
        self.assertEqual(queue[0]["value"], "persist me")

    def test_memory_writeback_typed_error_for_invalid_state(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [{"memory": {"writeback_enabled": True, "mode": "ephemeral"}}]
        context.memory_state["entries"] = "broken"

        with self.assertRaises(MemoryWritebackError):
            memory_writeback("x", persona, context)

    def test_memory_retrieve_uses_hub_memory_backend(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        hub = _hub()
        backend = _MemoryBackend()
        hub.memory.register("memory-backend", backend, identity_version="1.0")
        context.registry_hub = hub
        context.memory_context.memory_backend = "memory-backend"
        context.metadata["runtime"] = {"memory_query": "hello"}

        entries = memory_retrieve(persona, context)

        self.assertTrue(any(entry["value"] == "retrieved:hello" for entry in entries))

    def test_memory_writeback_uses_hub_memory_backend(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        hub = _hub()
        backend = _MemoryBackend()
        hub.memory.register("memory-backend", backend, identity_version="1.0")
        context.registry_hub = hub
        context.memory_context.memory_backend = "memory-backend"
        context.metadata["expansions"] = [{"memory": {"writeback_enabled": True, "mode": "ephemeral"}}]

        memory_writeback("hub-write", persona, context)

        self.assertEqual(backend.writes[0]["value"], "hub-write")


class TestSafetyPipelineHooks(unittest.TestCase):
    def test_safety_pre_check_uses_hub_pipeline(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        hub = _hub()
        pipeline = _SafetyPipeline()
        hub.safety.register("pipeline", pipeline, identity_version="1.0")
        context.registry_hub = hub
        context.safety_context["pipeline"] = "pipeline"

        safety_pre_check("hello world", persona, context)

        self.assertEqual(pipeline.inputs, ["hello world"])

    def test_safety_post_check_uses_hub_pipeline(self):
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        hub = _hub()
        pipeline = _SafetyPipeline()
        hub.safety.register("pipeline", pipeline, identity_version="1.0")
        context.registry_hub = hub
        context.safety_context["pipeline"] = "pipeline"

        safety_post_check("safe output", persona, context)

        self.assertEqual(pipeline.outputs, ["safe output"])


class TestPersonaMemoryIntegration(unittest.TestCase):
    def test_memory_retrieval_injected_into_prompt(self):
        executor, adapter = _executor(output="ok")
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.memory_state["entries"] = [{"value": "important prior memory"}]

        executor.execute(persona, {"prompt": "user asks question"}, context)

        self.assertEqual(adapter.invocation_count, 1)
        prompt = adapter.calls[0]["prompt"]
        self.assertIn("important prior memory", prompt)
        self.assertIn("user asks question", prompt)

    def test_memory_writeback_stores_new_entry_via_persona_executor(self):
        executor, _ = _executor(output="new memory payload")
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [{"memory": {"writeback_enabled": True, "mode": "ephemeral"}}]

        result = executor.execute(persona, {"prompt": "go"}, context)

        entries = context.memory_state.get("entries", [])
        self.assertGreaterEqual(len(entries), 1)
        self.assertEqual(entries[-1]["value"], "new memory payload")
        self.assertGreaterEqual(len(result.memory_written), 1)

    def test_expansion_derived_safety_and_memory_rules(self):
        executor, _ = _executor(output="approved output")
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [
            {
                "safety": {
                    "forbidden_input_terms": ["blocked"],
                    "forbidden_output_terms": ["forbidden-out"],
                },
                "memory": {
                    "writeback_enabled": True,
                    "mode": "ephemeral",
                    "max_entries": 3,
                },
            }
        ]

        with self.assertRaises(PersonaSafetyError):
            executor.execute(persona, {"prompt": "this is blocked"}, context)

        safe_result = executor.execute(persona, {"prompt": "allowed"}, context)
        self.assertEqual(safe_result.output, "approved output")
        self.assertLessEqual(len(context.memory_state.get("entries", [])), 3)

    def test_persona_memory_error_surface(self):
        executor, _ = _executor(output="x")
        persona = _persona()
        context = ExecutionContextBuilder().from_ir(persona)
        context.memory_state["entries"] = "broken"

        with self.assertRaises(PersonaMemoryError) as cm:
            executor.execute(persona, {"prompt": "hello"}, context)

        self.assertIn("retrieve", cm.exception.operation)


if __name__ == "__main__":
    unittest.main()
