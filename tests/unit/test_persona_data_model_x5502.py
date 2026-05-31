from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import (
    BooleanIR,
    ListIR,
    MapIR,
    PersonaEffectiveIR,
    PersonaIR,
    StringIR,
)
from chorais.runtime.orchestration import (
    build_persona_canonical,
    build_persona_runtime,
    lower_persona_to_scena_stage,
)


class TestX5502PersonaCanonical(unittest.TestCase):
    def test_persona_canonical_is_deterministic(self) -> None:
        persona = PersonaEffectiveIR(
            name="Analyst",
            version="1.0",
            fields={
                "provider": StringIR("openai"),
                "tools": ListIR(items=[StringIR("search"), StringIR("search"), StringIR("calc")]),
                "memory": MapIR(entries={"session": BooleanIR(True), "temp": BooleanIR(False)}),
                "governance": MapIR(entries={"profile": StringIR("strict")}),
                "schedule": MapIR(entries={"kind": StringIR("serial")}),
                "context": MapIR(entries={"domain": StringIR("finance")}),
                "expand": MapIR(entries={"uses": ListIR(items=[StringIR("persona.base@1.0")])}),
                "meta": MapIR(entries={"owner": StringIR("platform")}),
            },
        )

        first = build_persona_canonical(persona)
        second = build_persona_canonical(persona)

        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.tool_refs, ("calc", "search"))
        self.assertEqual(first.memory_refs, ("session",))
        self.assertEqual(first.metadata.governance["profile"], "strict")

    def test_persona_ir_merge_is_deterministic(self) -> None:
        persona = PersonaIR(
            name="Analyst",
            version="1.0",
            cognition={
                "provider": StringIR("openai"),
                "context": MapIR(entries={"a": StringIR("left"), "shared": MapIR(entries={"x": StringIR("1")})}),
            },
            config={
                "context": MapIR(entries={"b": StringIR("right"), "shared": MapIR(entries={"y": StringIR("2")})}),
            },
        )

        canonical = build_persona_canonical(persona)
        self.assertEqual(canonical.fields["context"]["a"], "left")
        self.assertEqual(canonical.fields["context"]["b"], "right")
        self.assertEqual(canonical.fields["context"]["shared"]["x"], "1")
        self.assertEqual(canonical.fields["context"]["shared"]["y"], "2")


class TestX5502RegistryIntegration(unittest.TestCase):
    def test_missing_registry_entry_raises_canonical_error(self) -> None:
        persona = PersonaEffectiveIR(
            name="Writer",
            version="1.0",
            fields={"provider": StringIR("missing-provider")},
        )

        with self.assertRaises(ChordIRError):
            build_persona_canonical(
                persona,
                registries={"provider": {"openai": {"adapter": "ok"}}},
                filename="test.chord",
            )


class TestX5502PersonaRuntime(unittest.TestCase):
    def test_runtime_creation_is_deterministic(self) -> None:
        persona = PersonaEffectiveIR(
            name="Analyst",
            version="1.0",
            fields={
                "provider": StringIR("openai"),
                "tools": ListIR(items=[StringIR("search")]),
                "memory_scopes": ListIR(items=[StringIR("session")]),
                "governance": MapIR(entries={"profile": StringIR("strict")}),
            },
        )

        registries = {
            "provider": {"openai": {"adapter": "openai-adapter"}},
            "tool": {"search": {"adapter": "search-adapter"}},
            "memory": {"session": {"adapter": "memory-adapter"}},
        }

        canonical = build_persona_canonical(persona, registries=registries)
        runtime_a = build_persona_runtime(canonical, registries=registries)
        runtime_b = build_persona_runtime(canonical, registries=registries)

        self.assertEqual(runtime_a.to_dict(), runtime_b.to_dict())
        self.assertEqual(runtime_a.provider_adapter["adapter"], "openai-adapter")
        self.assertEqual(runtime_a.tool_adapters[0]["adapter"], "search-adapter")
        self.assertEqual(runtime_a.memory_adapters[0]["adapter"], "memory-adapter")
        self.assertTrue(runtime_a.deterministic_seed)

    def test_lowering_to_scena_stage_is_deterministic(self) -> None:
        persona = PersonaEffectiveIR(
            name="Analyst",
            version="1.0",
            fields={
                "provider": StringIR("openai"),
                "tools": ListIR(items=[StringIR("search"), StringIR("calc")]),
                "memory_scopes": ListIR(items=[StringIR("session")]),
                "context": MapIR(entries={"domain": StringIR("finance")}),
            },
        )

        canonical = build_persona_canonical(persona)
        first = lower_persona_to_scena_stage(canonical)
        second = lower_persona_to_scena_stage(canonical)

        self.assertEqual(first, second)
        self.assertEqual(first["config"]["provider"], "openai")
        self.assertEqual(first["config"]["memory"], ["session"])
        self.assertEqual(first["config"]["tools"], ["calc", "search"])


if __name__ == "__main__":
    unittest.main()
