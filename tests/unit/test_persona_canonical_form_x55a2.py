from __future__ import annotations

import unittest

from chord.ir.types import (
    ListIR,
    MapIR,
    NumberIR,
    PersonaEffectiveIR,
    StringIR,
)
from chorais.runtime.orchestration import (
    PersonaCanonical,
    PersonaValidationResult,
    build_persona_canonical,
    build_persona_canonical_form,
    build_persona_runtime,
    lower_persona_to_scena_stage,
    validate_persona_canonical,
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
            "schedule": MapIR(entries={"profile": StringIR("serial")}),
            "context": MapIR(entries={"topic": StringIR("risk")}),
            "expand": MapIR(
                entries={
                    "uses": ListIR(items=[StringIR("zebra.ext@1.0"), StringIR("alpha.ext@1.0")])
                }
            ),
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
        "governance": {"strict": {"allow_tools": True}},
        "expansion": {
            "alpha.ext@1.0": {"inject": "alpha"},
            "zebra.ext@1.0": {"inject": "zebra"},
        },
    }


# ---------------------------------------------------------------------------
# TestX55A2PersonaCanonicalStructure
# ---------------------------------------------------------------------------


class TestX55A2PersonaCanonicalStructure(unittest.TestCase):
    def test_canonical_has_required_fields(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        self.assertIsInstance(canonical.persona_id, str)
        self.assertIsInstance(canonical.name, str)
        self.assertIsInstance(canonical.version, str)
        self.assertIsInstance(canonical.provider_ref, str)
        self.assertIsInstance(canonical.tool_refs, tuple)
        self.assertIsInstance(canonical.memory_refs, tuple)
        self.assertIsNotNone(canonical.metadata)
        self.assertIsInstance(canonical.canonical_hash, str)

    def test_canonical_is_immutable(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        with self.assertRaises((AttributeError, TypeError)):
            canonical.name = "Mutated"  # type: ignore[misc]
        with self.assertRaises((AttributeError, TypeError)):
            canonical.tool_refs = ()  # type: ignore[misc]

    def test_canonical_persona_id_format(self) -> None:
        canonical = build_persona_canonical(_full_persona("Writer", "2.0"))
        self.assertEqual(canonical.persona_id, "Writer@2.0")
        self.assertEqual(canonical.name, "Writer")
        self.assertEqual(canonical.version, "2.0")

    def test_canonical_hash_is_non_empty(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        self.assertTrue(len(canonical.canonical_hash) > 0)

    def test_canonical_to_dict_has_expected_keys(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        d = canonical.to_dict()
        for key in ("canonical_hash", "name", "persona_id", "provider_ref",
                    "tool_refs", "memory_refs", "metadata", "version"):
            self.assertIn(key, d)


# ---------------------------------------------------------------------------
# TestX55A2CanonicalisationPipeline
# ---------------------------------------------------------------------------


class TestX55A2CanonicalisationPipeline(unittest.TestCase):
    def test_canonical_is_stable_across_runs(self) -> None:
        a = build_persona_canonical(_full_persona())
        b = build_persona_canonical(_full_persona())
        self.assertEqual(a.to_dict(), b.to_dict())
        self.assertEqual(a.canonical_hash, b.canonical_hash)

    def test_canonical_hash_changes_with_different_name(self) -> None:
        a = build_persona_canonical(_full_persona("Writer"))
        b = build_persona_canonical(_full_persona("Analyst"))
        self.assertNotEqual(a.canonical_hash, b.canonical_hash)

    def test_canonical_hash_changes_with_different_provider(self) -> None:
        a = build_persona_canonical(_full_persona(provider="openai"))
        b = build_persona_canonical(_full_persona(provider="anthropic"))
        self.assertNotEqual(a.canonical_hash, b.canonical_hash)

    def test_canonical_hash_changes_with_different_tools(self) -> None:
        persona_a = PersonaEffectiveIR(
            name="A", version="1.0",
            fields={"provider": StringIR("openai"), "tools": ListIR(items=[StringIR("search")])},
        )
        persona_b = PersonaEffectiveIR(
            name="A", version="1.0",
            fields={"provider": StringIR("openai"), "tools": ListIR(items=[StringIR("browser")])},
        )
        a = build_persona_canonical(persona_a)
        b = build_persona_canonical(persona_b)
        self.assertNotEqual(a.canonical_hash, b.canonical_hash)

    def test_canonical_form_expansion_refs_sorted(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        form = build_persona_canonical_form(canonical)
        uses = form.metadata_canonical.expansions.get("uses")
        if isinstance(uses, (list, tuple)):
            self.assertEqual(list(uses), sorted(uses))


# ---------------------------------------------------------------------------
# TestX55A2ProviderCanonicalisationRules
# ---------------------------------------------------------------------------


class TestX55A2ProviderCanonicalisationRules(unittest.TestCase):
    def test_provider_ref_captured(self) -> None:
        canonical = build_persona_canonical(_full_persona(provider="openai"))
        self.assertEqual(canonical.provider_ref, "openai")

    def test_provider_ref_immutable(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        with self.assertRaises((AttributeError, TypeError)):
            canonical.provider_ref = "anthropic"  # type: ignore[misc]

    def test_provider_ref_appears_in_scena_stage(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        stage = lower_persona_to_scena_stage(canonical)
        self.assertEqual(stage["config"]["provider"], "openai")

    def test_provider_ref_appears_in_runtime_adapter(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        runtime = build_persona_runtime(canonical, registries=_full_registries())
        self.assertIn("type", runtime.provider_adapter)


# ---------------------------------------------------------------------------
# TestX55A2CapabilityCanonicalisationRules
# ---------------------------------------------------------------------------


class TestX55A2CapabilityCanonicalisationRules(unittest.TestCase):
    def test_tool_refs_sorted_lexicographically(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        self.assertEqual(list(canonical.tool_refs), sorted(canonical.tool_refs))

    def test_memory_refs_sorted_lexicographically(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        self.assertEqual(list(canonical.memory_refs), sorted(canonical.memory_refs))

    def test_tool_refs_deduplicated(self) -> None:
        persona = PersonaEffectiveIR(
            name="Dup", version="1.0",
            fields={
                "provider": StringIR("openai"),
                "tools": ListIR(items=[StringIR("search"), StringIR("search"), StringIR("browser")]),
            },
        )
        canonical = build_persona_canonical(persona)
        self.assertEqual(len(canonical.tool_refs), 2)
        self.assertIn("search", canonical.tool_refs)
        self.assertIn("browser", canonical.tool_refs)

    def test_memory_refs_deduplicated(self) -> None:
        persona = PersonaEffectiveIR(
            name="Dup", version="1.0",
            fields={
                "provider": StringIR("openai"),
                "memory": ListIR(items=[StringIR("short_term"), StringIR("short_term")]),
            },
        )
        canonical = build_persona_canonical(persona)
        self.assertEqual(canonical.memory_refs, ("short_term",))

    def test_tool_refs_immutable(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        with self.assertRaises((AttributeError, TypeError)):
            canonical.tool_refs = ()  # type: ignore[misc]

    def test_no_tools_is_valid(self) -> None:
        canonical = build_persona_canonical(_minimal_persona())
        self.assertEqual(canonical.tool_refs, ())

    def test_no_memory_is_valid(self) -> None:
        canonical = build_persona_canonical(_minimal_persona())
        self.assertEqual(canonical.memory_refs, ())


# ---------------------------------------------------------------------------
# TestX55A2MetadataCanonicalisationRules
# ---------------------------------------------------------------------------


class TestX55A2MetadataCanonicalisationRules(unittest.TestCase):
    def test_governance_captured(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        self.assertIn("profile", canonical.metadata.governance)

    def test_schedule_captured(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        self.assertIn("profile", canonical.metadata.schedule)

    def test_context_captured(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        self.assertIn("topic", canonical.metadata.context)

    def test_metadata_keys_sorted(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        gov_keys = list(canonical.metadata.governance.keys())
        self.assertEqual(gov_keys, sorted(gov_keys))

    def test_metadata_immutable(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        with self.assertRaises((AttributeError, TypeError)):
            canonical.metadata = None  # type: ignore[misc]

    def test_empty_metadata_valid(self) -> None:
        canonical = build_persona_canonical(_minimal_persona())
        self.assertEqual(canonical.metadata.governance, {})
        self.assertEqual(canonical.metadata.schedule, {})


# ---------------------------------------------------------------------------
# TestX55A2ValidationResult  (engine-level validator)
# ---------------------------------------------------------------------------


class TestX55A2ValidationResult(unittest.TestCase):
    def test_valid_canonical_is_valid(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = validate_persona_canonical(canonical)
        self.assertIsInstance(result, PersonaValidationResult)
        self.assertTrue(result.is_valid)
        self.assertEqual(result.errors, ())

    def test_valid_with_full_registries_passes(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = validate_persona_canonical(canonical, registries=_full_registries())
        self.assertTrue(result.is_valid, result.errors)

    def test_missing_tool_in_registry_collected_as_error(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        regs = {**_full_registries(), "tool": {"browser": {}, "code": {}}}  # "search" missing
        result = validate_persona_canonical(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("search" in e for e in result.errors))

    def test_missing_memory_scope_in_registry_collected_as_error(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        regs = {**_full_registries(), "memory": {"short_term": {}}}  # "long_term" missing
        result = validate_persona_canonical(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("long_term" in e for e in result.errors))

    def test_missing_governance_profile_collected_as_error(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        regs = {**_full_registries(), "governance": {"lenient": {}}}  # "strict" missing
        result = validate_persona_canonical(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("strict" in e for e in result.errors))

    def test_missing_expansion_ref_collected_as_error(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        regs = {**_full_registries(), "expansion": {"alpha.ext@1.0": {}}}  # zebra missing
        result = validate_persona_canonical(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("zebra" in e for e in result.errors))

    def test_missing_provider_in_registry_collected_as_error(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        regs = {**_full_registries(), "provider": {"anthropic": {}}}  # "openai" missing
        result = validate_persona_canonical(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertTrue(any("openai" in e for e in result.errors))

    def test_multiple_errors_all_collected(self) -> None:
        # Both tool and memory missing — must collect both errors, not stop at first.
        canonical = build_persona_canonical(_full_persona())
        regs = {
            "provider": {"openai": {}},
            "tool": {},       # all tools missing
            "memory": {},     # all memory missing
            "governance": {"strict": {}},
            "expansion": {"alpha.ext@1.0": {}, "zebra.ext@1.0": {}},
        }
        result = validate_persona_canonical(canonical, registries=regs)
        self.assertFalse(result.is_valid)
        self.assertGreater(len(result.errors), 1)

    def test_validation_result_carries_canonical(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = validate_persona_canonical(canonical)
        self.assertIs(result.canonical, canonical)

    def test_validation_result_is_deterministic(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        regs = _full_registries()
        r1 = validate_persona_canonical(canonical, registries=regs)
        r2 = validate_persona_canonical(canonical, registries=regs)
        self.assertEqual(r1.is_valid, r2.is_valid)
        self.assertEqual(r1.errors, r2.errors)

    def test_validation_without_registries_passes_registry_rules(self) -> None:
        # No registries supplied — registry checks are skipped; identity rules still apply.
        canonical = build_persona_canonical(_full_persona())
        result = validate_persona_canonical(canonical)
        self.assertTrue(result.is_valid)

    def test_to_dict_has_required_keys(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        result = validate_persona_canonical(canonical)
        d = result.to_dict()
        self.assertIn("canonical", d)
        self.assertIn("errors", d)
        self.assertIn("is_valid", d)


# ---------------------------------------------------------------------------
# TestX55A2ScenaLowering
# ---------------------------------------------------------------------------


class TestX55A2ScenaLowering(unittest.TestCase):
    def test_lowering_is_deterministic(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        stage_a = lower_persona_to_scena_stage(canonical)
        stage_b = lower_persona_to_scena_stage(canonical)
        self.assertEqual(stage_a, stage_b)

    def test_lowering_has_expected_keys(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        stage = lower_persona_to_scena_stage(canonical)
        for key in ("id", "name", "type", "config"):
            self.assertIn(key, stage)

    def test_lowering_config_includes_all_capability_surfaces(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        stage = lower_persona_to_scena_stage(canonical)
        config = stage["config"]
        for surface in ("provider", "tools", "memory", "governance", "context", "expansions"):
            self.assertIn(surface, config)

    def test_identical_canonical_produces_identical_stage(self) -> None:
        canonical_a = build_persona_canonical(_full_persona())
        canonical_b = build_persona_canonical(_full_persona())
        self.assertEqual(
            lower_persona_to_scena_stage(canonical_a),
            lower_persona_to_scena_stage(canonical_b),
        )


# ---------------------------------------------------------------------------
# TestX55A2BackwardCompatibility
# ---------------------------------------------------------------------------


class TestX55A2BackwardCompatibility(unittest.TestCase):
    def test_existing_build_persona_canonical_unchanged(self) -> None:
        a = build_persona_canonical(_full_persona())
        b = build_persona_canonical(_full_persona())
        self.assertEqual(a.canonical_hash, b.canonical_hash)

    def test_validate_does_not_mutate_canonical(self) -> None:
        canonical = build_persona_canonical(_full_persona())
        original_hash = canonical.canonical_hash
        validate_persona_canonical(canonical, registries=_full_registries())
        self.assertEqual(canonical.canonical_hash, original_hash)

    def test_x55a1_interpret_still_works(self) -> None:
        from chorais.runtime.orchestration import interpret_persona_declaration
        result = interpret_persona_declaration(_full_persona())
        self.assertIsNotNone(result.canonical_form)
