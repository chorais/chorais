from __future__ import annotations

import unittest
from dataclasses import replace

from chord.errors import ChordIRError
from chord.ir.types import BooleanIR, ListIR, MapIR, PersonaEffectiveIR, StringIR
from chorais.runtime.orchestration import (
    PersonaRuntimeContractResult,
    build_persona_canonical,
    build_persona_runtime,
    build_persona_runtime_contract,
    detect_persona_metadata_concerns,
    draft_persona_metadata_dc_ticket,
    interpret_persona_declaration,
    lower_persona_to_scena_stage,
    validate_persona_runtime_contract,
)


def _full_persona(
    name: str = "Writer",
    version: str = "1.0",
    provider: str = "openai",
) -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name=name,
        version=version,
        fields={
            "provider": StringIR(provider),
            "tools": ListIR(items=[StringIR("search"), StringIR("browser"), StringIR("code")]),
            "memory": ListIR(items=[StringIR("long_term"), StringIR("short_term")]),
            "governance": MapIR(entries={"profile": StringIR("strict")}),
            "schedule": MapIR(entries={"profile": StringIR("serial")}),
            "context": MapIR(entries={"topic": StringIR("risk"), "region": StringIR("eu")}),
            "expand": MapIR(entries={"uses": ListIR(items=[StringIR("base.persona@1.0")])}),
            "annotations": MapIR(entries={"owner": StringIR("test")}),
        },
    )


def _permissive_persona() -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name="Permissive",
        version="1.0",
        fields={
            "provider": StringIR("openai"),
            "tools": ListIR(items=[StringIR("search")]),
            "memory": ListIR(items=[StringIR("long_term")]),
            "governance": MapIR(entries={"allow_all_tools": BooleanIR(True)}),
            "expand": MapIR(entries={"uses": ListIR(items=[StringIR("base.persona@1.0")])}),
        },
    )


def _registries() -> dict:
    return {
        "provider": {"openai": {"type": "llm"}},
        "tool": {
            "browser": {"type": "browser"},
            "code": {"type": "code"},
            "search": {"type": "search"},
        },
        "memory": {
            "long_term": {"backend": "vector"},
            "short_term": {"backend": "in_memory"},
        },
        "governance": {"strict": {"allow_tools": True}},
        "expansion": {"base.persona@1.0": {"inject": "base"}},
    }


class TestX55A3RuntimeDeterminism(unittest.TestCase):
    def test_runtime_contract_is_deterministic(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        first = build_persona_runtime_contract(canonical)
        second = build_persona_runtime_contract(canonical)
        self.assertEqual(first.to_dict(), second.to_dict())

    def test_runtime_contract_hash_is_stable(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        first = build_persona_runtime_contract(canonical)
        second = build_persona_runtime_contract(canonical)
        self.assertEqual(first.contract_hash, second.contract_hash)

    def test_runtime_contract_hash_changes_for_different_persona(self) -> None:
        a = build_persona_runtime_contract(build_persona_canonical(_full_persona("Writer")))
        b = build_persona_runtime_contract(build_persona_canonical(_full_persona("Analyst")))
        self.assertNotEqual(a.contract_hash, b.contract_hash)

    def test_capability_invocation_order_is_stable(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        first = build_persona_runtime_contract(canonical)
        second = build_persona_runtime_contract(canonical)
        self.assertEqual(first.capability_invocation_order, second.capability_invocation_order)


class TestX55A3LifecycleSemantics(unittest.TestCase):
    def test_lifecycle_is_fixed_sequence(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = build_persona_runtime_contract(canonical)
        self.assertEqual(
            result.lifecycle,
            ("instantiated", "initialized", "executed", "finalized"),
        )

    def test_runtime_contract_result_type(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = build_persona_runtime_contract(canonical)
        self.assertIsInstance(result, PersonaRuntimeContractResult)

    def test_runtime_is_ephemeral_snapshot(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        a = build_persona_runtime_contract(canonical)
        b = build_persona_runtime_contract(canonical)
        self.assertEqual(a.state["execution_state"], "finalized")
        self.assertEqual(a.state, b.state)


class TestX55A3CapabilityInvocationSemantics(unittest.TestCase):
    def test_invocation_order_starts_with_provider(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = build_persona_runtime_contract(canonical)
        self.assertTrue(result.capability_invocation_order[0].startswith("provider:"))

    def test_invocation_order_contains_sorted_tools(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = build_persona_runtime_contract(canonical)
        tool_items = [item for item in result.capability_invocation_order if item.startswith("tool:")]
        self.assertEqual(tool_items, sorted(tool_items))

    def test_invocation_order_contains_sorted_memory(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = build_persona_runtime_contract(canonical)
        memory_items = [item for item in result.capability_invocation_order if item.startswith("memory:")]
        self.assertEqual(memory_items, sorted(memory_items))

    def test_governance_forbid_tools_causes_validation_error(self) -> None:
        persona = PersonaEffectiveIR(
            name="NoTools",
            version="1.0",
            fields={
                "provider": StringIR("openai"),
                "tools": ListIR(items=[StringIR("search")]),
                "governance": MapIR(entries={"forbid_tools": BooleanIR(True)}),
            },
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_runtime_contract(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("forbids tool invocation" in e for e in result.errors))

    def test_governance_forbid_memory_causes_validation_error(self) -> None:
        persona = PersonaEffectiveIR(
            name="NoMemory",
            version="1.0",
            fields={
                "provider": StringIR("openai"),
                "memory": ListIR(items=[StringIR("long_term")]),
                "governance": MapIR(entries={"forbid_memory": BooleanIR(True)}),
            },
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_runtime_contract(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("forbids memory invocation" in e for e in result.errors))

    def test_governance_forbid_provider_causes_validation_error(self) -> None:
        persona = PersonaEffectiveIR(
            name="NoProvider",
            version="1.0",
            fields={
                "provider": StringIR("openai"),
                "governance": MapIR(entries={"forbid_provider": BooleanIR(True)}),
            },
        )
        canonical = build_persona_canonical(persona)
        result = validate_persona_runtime_contract(canonical)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("forbids provider invocation" in e for e in result.errors))


class TestX55A3MetadataEnforcementSemantics(unittest.TestCase):
    def test_metadata_enforcement_carries_all_surfaces(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = build_persona_runtime_contract(canonical)
        self.assertIn("governance", result.metadata_enforcement)
        self.assertIn("schedule", result.metadata_enforcement)
        self.assertIn("context", result.metadata_enforcement)
        self.assertIn("expansions", result.metadata_enforcement)
        self.assertIn("annotations", result.metadata_enforcement)

    def test_schedule_order_must_be_list_or_tuple(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        bad = replace(
            canonical,
            metadata=replace(canonical.metadata, schedule={"order": "not-a-list"}),
        )
        result = validate_persona_runtime_contract(bad)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("schedule.order must be a list or tuple" in e for e in result.errors))

    def test_schedule_order_entries_must_be_strings(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        bad = replace(
            canonical,
            metadata=replace(canonical.metadata, schedule={"order": ["first", 2]}),
        )
        result = validate_persona_runtime_contract(bad)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("schedule.order entries must be strings" in e for e in result.errors))

    def test_expansion_uses_type_must_be_valid(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        bad = replace(
            canonical,
            metadata=replace(canonical.metadata, expansions={"uses": {"x": 1}}),
        )
        result = validate_persona_runtime_contract(bad)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("expansions.uses must be a string or list/tuple" in e for e in result.errors))


class TestX55A3StateModelSemantics(unittest.TestCase):
    def test_state_contains_deterministic_seed(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = build_persona_runtime_contract(canonical)
        self.assertEqual(result.state["deterministic_seed"], result.runtime.deterministic_seed)

    def test_state_has_context_and_capability_surfaces(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = build_persona_runtime_contract(canonical)
        self.assertIn("context_state", result.state)
        self.assertIn("capability_state", result.state)

    def test_state_does_not_mutate_canonical(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        before = canonical.to_dict()
        _ = build_persona_runtime_contract(canonical)
        after = canonical.to_dict()
        self.assertEqual(before, after)

    def test_state_does_not_leak_across_runs(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        a = build_persona_runtime_contract(canonical)
        b = build_persona_runtime_contract(canonical)
        self.assertEqual(a.state, b.state)


class TestX55A3ScenaLoweringSemantics(unittest.TestCase):
    def test_scena_stage_matches_existing_lowering(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = build_persona_runtime_contract(canonical)
        actual = result.to_dict()["scena_stage"]
        expected = lower_persona_to_scena_stage(canonical)
        self.assertEqual(actual["id"], expected["id"])
        self.assertEqual(actual["name"], expected["name"])
        self.assertEqual(actual["type"], expected["type"])
        self.assertEqual(actual["config"]["provider"], expected["config"]["provider"])
        self.assertEqual(actual["config"]["tools"], expected["config"]["tools"])
        self.assertEqual(actual["config"]["memory"], expected["config"]["memory"])
        self.assertEqual(
            list(actual["config"]["expansions"].get("uses", [])),
            list(expected["config"]["expansions"].get("uses", [])),
        )

    def test_scena_stage_has_provider_tools_memory(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = build_persona_runtime_contract(canonical)
        config = result.scena_stage.get("config", {})
        self.assertIn("provider", config)
        self.assertIn("tools", config)
        self.assertIn("memory", config)

    def test_scena_lowering_is_deterministic(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        first = build_persona_runtime_contract(canonical)
        second = build_persona_runtime_contract(canonical)
        self.assertEqual(first.scena_stage, second.scena_stage)


class TestX55A3ErrorModelSemantics(unittest.TestCase):
    def test_build_contract_raises_on_runtime_validation_violation(self) -> None:
        persona = PersonaEffectiveIR(
            name="BadRuntime",
            version="1.0",
            fields={
                "provider": StringIR("openai"),
                "tools": ListIR(items=[StringIR("search")]),
                "governance": MapIR(entries={"forbid_tools": BooleanIR(True)}),
            },
        )
        canonical = build_persona_canonical(persona)
        with self.assertRaises(ChordIRError):
            build_persona_runtime_contract(canonical)

    def test_registry_errors_are_deterministic(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        regs = {**_registries(), "tool": {"browser": {}, "code": {}}}
        first = validate_persona_runtime_contract(canonical, registries=regs)
        second = validate_persona_runtime_contract(canonical, registries=regs)
        self.assertEqual(first.errors, second.errors)

    def test_missing_registry_entries_reported(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        regs = {"provider": {"anthropic": {}}}
        result = validate_persona_runtime_contract(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("provider" in e for e in result.errors))


class TestX55A3MetadataAbuseDetection(unittest.TestCase):
    def test_detects_permissive_metadata_concerns(self) -> None:
        canonical = build_persona_canonical(_permissive_persona())
        concerns = detect_persona_metadata_concerns(canonical)
        self.assertGreater(len(concerns), 0)

    def test_generates_dc_ticket_draft_for_concerns(self) -> None:
        canonical = build_persona_canonical(_permissive_persona())
        concerns = detect_persona_metadata_concerns(canonical)
        draft = draft_persona_metadata_dc_ticket(canonical, concerns)
        self.assertIn("DC-DRAFT Persona Metadata Permissiveness", draft)
        self.assertIn(canonical.persona_id, draft)

    def test_no_dc_draft_when_no_concerns(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        concerns = detect_persona_metadata_concerns(canonical)
        draft = draft_persona_metadata_dc_ticket(canonical, concerns)
        self.assertEqual(concerns, ())
        self.assertEqual(draft, "")

    def test_contract_includes_concerns_and_draft(self) -> None:
        canonical = build_persona_canonical(_permissive_persona())
        result = build_persona_runtime_contract(canonical)
        self.assertGreater(len(result.concerns), 0)
        self.assertTrue(result.dc_ticket_draft)


class TestX55A3BackwardCompatibility(unittest.TestCase):
    def test_existing_build_persona_runtime_unchanged(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        runtime = build_persona_runtime(canonical)
        self.assertEqual(runtime.id, canonical.persona_id)

    def test_existing_interpret_persona_declaration_still_works(self) -> None:
        semantics = interpret_persona_declaration(_full_persona())
        self.assertEqual(semantics.runtime.id, semantics.canonical_form.canonical.persona_id)

    def test_contract_runtime_matches_existing_runtime_builder(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        expected = build_persona_runtime(canonical, registries=_registries())
        actual = build_persona_runtime_contract(canonical, registries=_registries())
        self.assertEqual(expected.to_dict(), actual.runtime.to_dict())


if __name__ == "__main__":
    unittest.main()
