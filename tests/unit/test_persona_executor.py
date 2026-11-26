from __future__ import annotations

import unittest

from chorais.execution.mock_engine import MockProviderBackend, MockProviderRegistry
from chorais.execution.types import ExecutionContext
from chord.ir.types import PersonaIR, StringIR
from chorais.runtime.execution_engine import ExecutionEngine
from chorais.runtime.persona_executor import (
    PersonaExecutor,
    PersonaMemoryError,
    PersonaProviderError,
    PersonaSafetyError,
)


def _persona(provider: str = "openai", model: str = "gpt-4") -> PersonaIR:
    return PersonaIR(
        name="Analyst",
        version="1.0",
        cognition={},
        config={
            "provider": StringIR(provider),
            "model": StringIR(model),
        },
        profile="major",
    )


class _AllowAllSafety:
    def __init__(self) -> None:
        self.pre_calls = 0
        self.post_calls = 0

    def pre_execute(self, persona_ir, input_data, context) -> list[str]:
        self.pre_calls += 1
        return []

    def post_execute(self, persona_ir, output, context) -> list[str]:
        self.post_calls += 1
        return []


class _RejectInputSafety:
    def pre_execute(self, persona_ir, input_data, context) -> list[str]:
        return ["unsafe input"]

    def post_execute(self, persona_ir, output, context) -> list[str]:
        return []


class _RejectOutputSafety:
    def pre_execute(self, persona_ir, input_data, context) -> list[str]:
        return []

    def post_execute(self, persona_ir, output, context) -> list[str]:
        return ["unsafe output"]


class _MemoryHook:
    def __init__(self) -> None:
        self.read_calls = 0
        self.write_calls = 0

    def retrieve(self, persona_ir, input_data, context) -> list[dict[str, str]]:
        self.read_calls += 1
        return [{"slot": "context", "value": "known-fact"}]

    def writeback(self, persona_ir, input_data, output, context) -> list[dict[str, str]]:
        self.write_calls += 1
        return [{"slot": "latest_output", "value": output}]


class _BrokenMemoryReadHook:
    def retrieve(self, persona_ir, input_data, context) -> list:
        raise RuntimeError("read failed")

    def writeback(self, persona_ir, input_data, output, context) -> list:
        return []


class TestPersonaExecutor(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = MockProviderRegistry()
        self.context = ExecutionContext()

    def test_safe_execution_end_to_end(self):
        backend = MockProviderBackend(response={"text": "hello world"})
        self.registry.register_backend("openai", backend, identity_version="1.0")
        safety = _AllowAllSafety()
        memory = _MemoryHook()

        executor = PersonaExecutor(self.registry, safety_hook=safety, memory_hook=memory)
        result = executor.execute(_persona(), {"prompt": "hi"}, self.context)

        self.assertEqual(result.output, "hello world")
        self.assertEqual(result.safety_violations, [])
        self.assertEqual(result.provider_metadata["provider"], "openai")
        self.assertEqual(result.provider_metadata["model"], "gpt-4")
        self.assertEqual(memory.read_calls, 1)
        self.assertEqual(memory.write_calls, 1)
        self.assertEqual(safety.pre_calls, 1)
        self.assertEqual(safety.post_calls, 1)
        self.assertEqual(backend.execution_count, 1)
        self.assertIn("persona.context.initialized", result.logs)

    def test_unsafe_input_raises_typed_safety_error(self):
        backend = MockProviderBackend(response={"text": "should not run"})
        self.registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(self.registry, safety_hook=_RejectInputSafety())

        with self.assertRaises(PersonaSafetyError) as ctx:
            executor.execute(_persona(), {"prompt": "bad"}, self.context)

        self.assertEqual(ctx.exception.stage, "pre_execution")
        self.assertEqual(backend.execution_count, 0)

    def test_unsafe_output_raises_typed_safety_error(self):
        backend = MockProviderBackend(response={"text": "unsafe response"})
        self.registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(self.registry, safety_hook=_RejectOutputSafety())

        with self.assertRaises(PersonaSafetyError) as ctx:
            executor.execute(_persona(), {"prompt": "ok"}, self.context)

        self.assertEqual(ctx.exception.stage, "post_execution")
        self.assertEqual(backend.execution_count, 1)

    def test_memory_read_write_hooks_invoked(self):
        backend = MockProviderBackend(response={"text": "with memory"})
        self.registry.register_backend("openai", backend, identity_version="1.0")
        memory = _MemoryHook()
        executor = PersonaExecutor(self.registry, memory_hook=memory)

        result = executor.execute(_persona(), {"prompt": "use memory"}, self.context)

        self.assertEqual(memory.read_calls, 1)
        self.assertEqual(memory.write_calls, 1)
        self.assertEqual(result.memory_written[0]["slot"], "latest_output")
        self.assertIn("memory", backend.last_args)
        self.assertEqual(len(backend.last_args["memory"]), 1)

    def test_provider_failure_raises_typed_provider_error(self):
        backend = MockProviderBackend(should_fail=True, failure_message="provider unavailable")
        self.registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(self.registry)

        with self.assertRaises(PersonaProviderError):
            executor.execute(_persona(), {"prompt": "hello"}, self.context)

    def test_memory_failure_raises_typed_memory_error(self):
        backend = MockProviderBackend(response={"text": "not reached"})
        self.registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(self.registry, memory_hook=_BrokenMemoryReadHook())

        with self.assertRaises(PersonaMemoryError):
            executor.execute(_persona(), {"prompt": "hello"}, self.context)

    def test_deterministic_output(self):
        backend = MockProviderBackend(response={"result": "deterministic"})
        self.registry.register_backend("openai", backend, identity_version="1.0")
        executor = PersonaExecutor(self.registry)

        result_a = executor.execute(_persona(), {"prompt": "same"}, ExecutionContext())
        result_b = executor.execute(_persona(), {"prompt": "same"}, ExecutionContext())

        self.assertEqual(result_a.output, result_b.output)
        self.assertEqual(result_a.provider_metadata, result_b.provider_metadata)

    def test_execution_engine_persona_entrypoint(self):
        backend = MockProviderBackend(response={"text": "engine persona"})
        self.registry.register_backend("openai", backend, identity_version="1.0")
        engine = ExecutionEngine(self.registry)

        result = engine.execute_persona(_persona(), {"prompt": "hello"})

        self.assertEqual(result.output, "engine persona")
        self.assertTrue(any(log == "engine.dispatch.selected executor=persona" for log in result.logs))


if __name__ == "__main__":
    unittest.main()
