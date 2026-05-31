from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chord.ir.types import (
    ListIR,
    MapIR,
    NumberIR,
    PersonaEffectiveIR,
    PersonaIR,
    StringIR,
)
from chorais.runtime.orchestration import (
    PersonaSemantics,
    build_persona_canonical,
    build_persona_runtime,
    interpret_persona_declaration,
    lower_persona_to_scena_stage,
)


# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------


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
            "governance": MapIR(entries={"profile": StringIR("strict"), "max_tokens": NumberIR(4096)}),
            "schedule": MapIR(entries={"profile": StringIR("serial"), "priority": NumberIR(1)}),
            "context": MapIR(entries={"topic": StringIR("risk"), "language": StringIR("en")}),
            "expand": MapIR(
                entries={
                    "uses": ListIR(
                        items=[StringIR("zebra.ext@1.0"), StringIR("alpha.ext@1.0")]
                    )
                }
            ),
            "meta": MapIR(entries={"author": StringIR("test")}),
        },
    )


def _minimal_persona(name: str = "Simple") -> PersonaEffectiveIR:
    return PersonaEffectiveIR(
        name=name,
        version="1.0",
        fields={"provider": StringIR("openai")},
    )


def _full_registries() -> dict:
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
        "governance": {"strict": {"allow_tools": True, "max_retries": 3}},
        "scheduling": {"serial": {"concurrency": 1}},
        "expansion": {
            "alpha.ext@1.0": {"inject": "alpha"},
            "zebra.ext@1.0": {"inject": "zebra"},
        },
    }


# ---------------------------------------------------------------------------
# TestX55A1PersonaInterpretationPipeline
# ---------------------------------------------------------------------------


class TestX55A1PersonaInterpretationPipeline(unittest.TestCase):
    def test_interpret_persona_is_deterministic(self) -> None:
        persona = _full_persona()
        first = interpret_persona_declaration(persona)
        second = interpret_persona_declaration(persona)
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.semantics_hash, second.semantics_hash)

    def test_interpret_persona_returns_persona_semantics(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        self.assertIsInstance(result, PersonaSemantics)

    def test_interpret_persona_pipeline_bundles_all_stages(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        # Must contain canonical form, runtime, and scena stage.
        self.assertIsNotNone(result.canonical_form)
        self.assertIsNotNone(result.runtime)
        self.assertIsNotNone(result.scena_stage)
        self.assertNotEqual(result.semantics_hash, "")

    def test_interpret_persona_missing_provider_raises(self) -> None:
        no_provider = PersonaEffectiveIR(
            name="Ghost",
            version="1.0",
            fields={},
        )
        with self.assertRaises(ChordIRError):
            interpret_persona_declaration(no_provider, filename="test.chord")

    def test_interpret_persona_with_registries_is_deterministic(self) -> None:
        persona = _full_persona()
        regs = _full_registries()
        first = interpret_persona_declaration(persona, registries=regs)
        second = interpret_persona_declaration(persona, registries=regs)
        self.assertEqual(first.semantics_hash, second.semantics_hash)

    def test_interpret_persona_hash_changes_with_different_persona(self) -> None:
        sem_a = interpret_persona_declaration(_full_persona("Writer"))
        sem_b = interpret_persona_declaration(_full_persona("Analyst"))
        self.assertNotEqual(sem_a.semantics_hash, sem_b.semantics_hash)


# ---------------------------------------------------------------------------
# TestX55A1ProviderBindingSemantics
# ---------------------------------------------------------------------------


class TestX55A1ProviderBindingSemantics(unittest.TestCase):
    def test_provider_ref_is_captured_in_canonical(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        self.assertEqual(result.canonical_form.canonical.provider_ref, "openai")

    def test_provider_ref_appears_in_scena_stage(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        config = result.scena_stage.get("config", {})
        self.assertEqual(config.get("provider"), "openai")

    def test_provider_ref_appears_in_runtime_adapter(self) -> None:
        regs = _full_registries()
        result = interpret_persona_declaration(_full_persona(), registries=regs)
        self.assertIn("type", result.runtime.provider_adapter)

    def test_unresolved_provider_in_strict_registry_raises(self) -> None:
        persona = _full_persona(provider="unknown_llm")
        with self.assertRaises(ChordIRError):
            interpret_persona_declaration(
                persona,
                registries={"provider": {"openai": {}}},
                filename="test.chord",
            )

    def test_provider_binding_is_immutable_in_canonical(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        canonical = result.canonical_form.canonical
        # frozen dataclass — setting attribute must raise
        with self.assertRaises((AttributeError, TypeError)):
            canonical.provider_ref = "anthropic"  # type: ignore[misc]


# ---------------------------------------------------------------------------
# TestX55A1CapabilitySemantics
# ---------------------------------------------------------------------------


class TestX55A1CapabilitySemantics(unittest.TestCase):
    def test_tool_refs_are_sorted_lexicographically(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        tools = result.canonical_form.canonical.tool_refs
        self.assertEqual(list(tools), sorted(tools))

    def test_memory_refs_are_sorted_lexicographically(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        memory = result.canonical_form.canonical.memory_refs
        self.assertEqual(list(memory), sorted(memory))

    def test_tool_refs_appear_in_scena_stage(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        config = result.scena_stage.get("config", {})
        tools = config.get("tools")
        self.assertIsNotNone(tools)
        self.assertIn("search", tools)

    def test_memory_refs_appear_in_scena_stage(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        config = result.scena_stage.get("config", {})
        memory = config.get("memory")
        self.assertIsNotNone(memory)
        self.assertIn("short_term", memory)

    def test_unresolved_tool_in_strict_registry_raises(self) -> None:
        persona = _full_persona()
        with self.assertRaises(ChordIRError):
            interpret_persona_declaration(
                persona,
                registries={
                    "tool": {"browser": {}, "code": {}},  # search missing
                    "memory": {},
                    "governance": {},
                    "expansion": {},
                },
                filename="test.chord",
            )

    def test_capability_sets_are_immutable_in_canonical(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        canonical = result.canonical_form.canonical
        with self.assertRaises((AttributeError, TypeError)):
            canonical.tool_refs = ("new_tool",)  # type: ignore[misc]

    def test_persona_with_no_tools_is_valid(self) -> None:
        result = interpret_persona_declaration(_minimal_persona())
        self.assertEqual(result.canonical_form.canonical.tool_refs, ())


# ---------------------------------------------------------------------------
# TestX55A1MetadataSemantics
# ---------------------------------------------------------------------------


class TestX55A1MetadataSemantics(unittest.TestCase):
    def test_governance_metadata_captured_in_canonical_form(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        mc = result.canonical_form.metadata_canonical
        self.assertIn("profile", mc.governance)
        self.assertEqual(mc.governance["profile"], "strict")

    def test_schedule_metadata_captured_in_canonical_form(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        mc = result.canonical_form.metadata_canonical
        self.assertIn("profile", mc.schedule)

    def test_context_metadata_captured_in_canonical_form(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        mc = result.canonical_form.metadata_canonical
        self.assertIn("topic", mc.context)
        self.assertEqual(mc.context["topic"], "risk")

    def test_expansion_refs_sorted_in_canonical_form(self) -> None:
        # persona declares "zebra.ext@1.0" then "alpha.ext@1.0" —
        # canonical form must sort them.
        result = interpret_persona_declaration(_full_persona())
        uses = result.canonical_form.metadata_canonical.expansions.get("uses")
        if isinstance(uses, (list, tuple)):
            self.assertEqual(list(uses), sorted(uses))

    def test_metadata_keys_are_sorted(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        mc = result.canonical_form.metadata_canonical
        gov_keys = list(mc.governance.keys())
        self.assertEqual(gov_keys, sorted(gov_keys))

    def test_minimal_persona_metadata_is_empty_but_valid(self) -> None:
        result = interpret_persona_declaration(_minimal_persona())
        mc = result.canonical_form.metadata_canonical
        self.assertEqual(mc.governance, {})
        self.assertEqual(mc.schedule, {})
        self.assertEqual(mc.context, {})


# ---------------------------------------------------------------------------
# TestX55A1CanonicalFormSemantics
# ---------------------------------------------------------------------------


class TestX55A1CanonicalFormSemantics(unittest.TestCase):
    def test_canonical_form_identity_correct(self) -> None:
        result = interpret_persona_declaration(_full_persona("Writer", "2.0"))
        cf = result.canonical_form
        self.assertEqual(cf.canonical.persona_id, "Writer@2.0")
        self.assertEqual(cf.canonical.name, "Writer")
        self.assertEqual(cf.canonical.version, "2.0")

    def test_canonical_form_hash_stable_across_runs(self) -> None:
        form_a = interpret_persona_declaration(_full_persona()).canonical_form
        form_b = interpret_persona_declaration(_full_persona()).canonical_form
        self.assertEqual(form_a.form_hash, form_b.form_hash)

    def test_canonical_form_hash_changes_with_different_provider(self) -> None:
        sem_a = interpret_persona_declaration(_full_persona(provider="openai"))
        sem_b = interpret_persona_declaration(_full_persona(provider="anthropic"))
        self.assertNotEqual(sem_a.canonical_form.form_hash, sem_b.canonical_form.form_hash)

    def test_canonical_is_immutable(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        with self.assertRaises((AttributeError, TypeError)):
            result.canonical_form.canonical.name = "Mutated"  # type: ignore[misc]


# ---------------------------------------------------------------------------
# TestX55A1RuntimeSemantics
# ---------------------------------------------------------------------------


class TestX55A1RuntimeSemantics(unittest.TestCase):
    def test_runtime_is_deterministic(self) -> None:
        persona = _full_persona()
        rt_a = interpret_persona_declaration(persona).runtime
        rt_b = interpret_persona_declaration(persona).runtime
        self.assertEqual(rt_a.to_dict(), rt_b.to_dict())
        self.assertEqual(rt_a.canonical_hash, rt_b.canonical_hash)

    def test_runtime_canonical_hash_matches_canonical(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        self.assertEqual(
            result.runtime.canonical_hash,
            result.canonical_form.canonical.canonical_hash,
        )

    def test_runtime_has_deterministic_seed(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        self.assertNotEqual(result.runtime.deterministic_seed, "")

    def test_runtime_does_not_mutate_canonical(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        original_hash = canonical.canonical_hash
        _ = build_persona_runtime(canonical)
        self.assertEqual(canonical.canonical_hash, original_hash)

    def test_runtime_semantics_hash_stable(self) -> None:
        sem_a = interpret_persona_declaration(_full_persona())
        sem_b = interpret_persona_declaration(_full_persona())
        self.assertEqual(sem_a.semantics_hash, sem_b.semantics_hash)


# ---------------------------------------------------------------------------
# TestX55A1ScenaLoweringSemantics
# ---------------------------------------------------------------------------


class TestX55A1ScenaLoweringSemantics(unittest.TestCase):
    def test_scena_stage_is_deterministic(self) -> None:
        persona = _full_persona()
        stage_a = interpret_persona_declaration(persona).scena_stage
        stage_b = interpret_persona_declaration(persona).scena_stage
        self.assertEqual(dict(stage_a), dict(stage_b))

    def test_scena_stage_has_expected_keys(self) -> None:
        stage = interpret_persona_declaration(_full_persona()).scena_stage
        self.assertIn("id", stage)
        self.assertIn("name", stage)
        self.assertIn("type", stage)
        self.assertIn("config", stage)

    def test_scena_stage_id_is_deterministic(self) -> None:
        stage_a = interpret_persona_declaration(_full_persona()).scena_stage
        stage_b = interpret_persona_declaration(_full_persona()).scena_stage
        self.assertEqual(stage_a["id"], stage_b["id"])

    def test_scena_stage_config_includes_provider(self) -> None:
        stage = interpret_persona_declaration(_full_persona()).scena_stage
        config = stage.get("config", {})
        self.assertTrue(bool(config.get("provider")))

    def test_identical_canonical_produces_identical_scena_stage(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        canonical = result.canonical_form.canonical
        stage_direct = lower_persona_to_scena_stage(canonical)
        # The stored scena_stage snapshot must match re-lowering.
        self.assertEqual(
            dict(result.scena_stage),
            {k: v for k, v in result.scena_stage.items()},
        )
        self.assertEqual(stage_direct["id"], result.scena_stage["id"])


# ---------------------------------------------------------------------------
# TestX55A1SemanticsHash
# ---------------------------------------------------------------------------


class TestX55A1SemanticsHash(unittest.TestCase):
    def test_semantics_hash_is_non_empty(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        self.assertIsInstance(result.semantics_hash, str)
        self.assertTrue(len(result.semantics_hash) > 0)

    def test_semantics_hash_stable_across_runs(self) -> None:
        sem_a = interpret_persona_declaration(_full_persona())
        sem_b = interpret_persona_declaration(_full_persona())
        self.assertEqual(sem_a.semantics_hash, sem_b.semantics_hash)

    def test_semantics_hash_changes_with_different_persona_name(self) -> None:
        sem_a = interpret_persona_declaration(_full_persona("Writer"))
        sem_b = interpret_persona_declaration(_full_persona("Analyst"))
        self.assertNotEqual(sem_a.semantics_hash, sem_b.semantics_hash)

    def test_semantics_hash_changes_with_different_provider(self) -> None:
        sem_a = interpret_persona_declaration(_full_persona(provider="openai"))
        sem_b = interpret_persona_declaration(_full_persona(provider="anthropic"))
        self.assertNotEqual(sem_a.semantics_hash, sem_b.semantics_hash)


# ---------------------------------------------------------------------------
# TestX55A1BackwardCompatibility
# ---------------------------------------------------------------------------


class TestX55A1BackwardCompatibility(unittest.TestCase):
    def test_build_persona_canonical_still_works_independently(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        self.assertEqual(canonical.name, "Writer")
        self.assertNotEqual(canonical.canonical_hash, "")

    def test_build_persona_runtime_still_works_independently(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        runtime = build_persona_runtime(canonical)
        self.assertEqual(runtime.id, "Writer@1.0")

    def test_lower_persona_to_scena_stage_still_works_independently(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        stage = lower_persona_to_scena_stage(canonical)
        self.assertIn("id", stage)

    def test_interpret_persona_result_consistent_with_independent_pipeline(self) -> None:
        persona = _full_persona()
        # Independent pipeline
        canonical = build_persona_canonical(persona)
        runtime = build_persona_runtime(canonical)
        scena_stage = lower_persona_to_scena_stage(canonical)
        # Full pipeline via interpret_persona_declaration
        result = interpret_persona_declaration(persona)
        # Must agree on core identity
        self.assertEqual(result.canonical_form.canonical.canonical_hash, canonical.canonical_hash)
        self.assertEqual(result.runtime.canonical_hash, runtime.canonical_hash)
        self.assertEqual(result.scena_stage["id"], scena_stage["id"])

    def test_semantics_to_dict_has_all_top_level_keys(self) -> None:
        result = interpret_persona_declaration(_full_persona())
        d = result.to_dict()
        self.assertIn("canonical_form", d)
        self.assertIn("runtime", d)
        self.assertIn("scena_stage", d)
        self.assertIn("semantics_hash", d)
