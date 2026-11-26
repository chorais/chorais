from __future__ import annotations

import json
import unittest
from pathlib import Path

from chord.ir.types import PersonaIR, StringIR
from chorais.providers.mock_provider import MockProviderAdapter
from chorais.providers.registry import ProviderRegistry
from chorais.runtime.context import ExecutionContextBuilder
from chorais.runtime.persona_executor import PersonaExecutor
from chorais.runtime.errors import PersonaProviderError, PersonaSafetyError


_FIXTURE_DIR = Path(__file__).resolve().parent.parent / "fixtures" / "execution"


def _load_json(name: str) -> dict:
    return json.loads((_FIXTURE_DIR / name).read_text(encoding="utf-8"))


def _persona_from_fixture(data: dict) -> PersonaIR:
    return PersonaIR(
        name=data["name"],
        version=data["version"],
        cognition={},
        config={
            "provider": StringIR(data["provider"]),
            "model": StringIR(data["model"]),
        },
        profile="major",
    )


class TestExecutionPersonaRegression(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.persona_fixture = _load_json("minimal_persona.json")
        cls.expansions_fixture = _load_json("expansions.json")
        cls.expected_outputs = _load_json("expected_outputs.json")
        cls.expected_errors = _load_json("expected_errors.json")

    def _make_executor(self, adapter: MockProviderAdapter) -> PersonaExecutor:
        registry = ProviderRegistry()
        registry.register("openai", adapter, identity_version="1.0")
        registry.register("azure", adapter, identity_version="1.0")
        return PersonaExecutor(registry)

    def test_safe_execution(self):
        adapter = MockProviderAdapter(default_output=self.expected_outputs["persona_safe_output"])
        executor = self._make_executor(adapter)
        persona = _persona_from_fixture(self.persona_fixture)
        context = ExecutionContextBuilder().from_ir(persona)

        result = executor.execute(persona, {"prompt": self.persona_fixture["input_prompt"]}, context)

        self.assertEqual(result.output, self.expected_outputs["persona_safe_output"])

    def test_unsafe_input(self):
        adapter = MockProviderAdapter(default_output=self.persona_fixture["default_output"])
        executor = self._make_executor(adapter)
        persona = _persona_from_fixture(self.persona_fixture)
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [{"safety": self.expansions_fixture["safety"]}]

        with self.assertRaises(PersonaSafetyError) as cm:
            executor.execute(persona, {"prompt": self.persona_fixture["unsafe_input_prompt"]}, context)

        self.assertIn(self.expected_errors["persona_unsafe_input"], str(cm.exception))

    def test_unsafe_output(self):
        adapter = MockProviderAdapter(default_output=self.persona_fixture["unsafe_output"])
        executor = self._make_executor(adapter)
        persona = _persona_from_fixture(self.persona_fixture)
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [{"safety": self.expansions_fixture["safety"]}]

        with self.assertRaises(PersonaSafetyError) as cm:
            executor.execute(persona, {"prompt": self.persona_fixture["input_prompt"]}, context)

        self.assertIn(self.expected_errors["persona_unsafe_output"], str(cm.exception))

    def test_memory_retrieval(self):
        adapter = MockProviderAdapter(default_output=self.persona_fixture["default_output"])
        executor = self._make_executor(adapter)
        persona = _persona_from_fixture(self.persona_fixture)
        context = ExecutionContextBuilder().from_ir(persona)
        context.memory_state["entries"] = [{"value": "historic memory"}]

        executor.execute(persona, {"prompt": self.persona_fixture["input_prompt"]}, context)

        self.assertEqual(adapter.invocation_count, 1)
        self.assertIn("historic memory", adapter.calls[0]["prompt"])

    def test_memory_writeback(self):
        adapter = MockProviderAdapter(default_output="new-memory-output")
        executor = self._make_executor(adapter)
        persona = _persona_from_fixture(self.persona_fixture)
        context = ExecutionContextBuilder().from_ir(persona)
        context.metadata["expansions"] = [{"memory": self.expansions_fixture["memory"]}]

        result = executor.execute(persona, {"prompt": self.persona_fixture["input_prompt"]}, context)

        self.assertEqual(result.output, "new-memory-output")
        self.assertGreaterEqual(len(context.memory_state.get("entries", [])), 1)
        self.assertEqual(context.memory_state["entries"][-1]["value"], "new-memory-output")

    def test_provider_failure(self):
        adapter = MockProviderAdapter(should_fail=True, failure_message="provider failed")
        executor = self._make_executor(adapter)
        persona = _persona_from_fixture(self.persona_fixture)
        context = ExecutionContextBuilder().from_ir(persona)

        with self.assertRaises(PersonaProviderError) as cm:
            executor.execute(persona, {"prompt": self.persona_fixture["input_prompt"]}, context)

        self.assertIn(self.expected_errors["persona_provider_failure"], str(cm.exception))

    def test_deterministic_logs(self):
        adapter = MockProviderAdapter(default_output=self.persona_fixture["default_output"])
        executor = self._make_executor(adapter)
        persona = _persona_from_fixture(self.persona_fixture)

        ctx_a = ExecutionContextBuilder().from_ir(persona)
        ctx_b = ExecutionContextBuilder().from_ir(persona)
        r1 = executor.execute(persona, {"prompt": "same-input"}, ctx_a)
        r2 = executor.execute(persona, {"prompt": "same-input"}, ctx_b)

        self.assertEqual(r1.logs, r2.logs)


if __name__ == "__main__":
    unittest.main()
