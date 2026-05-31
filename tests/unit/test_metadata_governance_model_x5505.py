from __future__ import annotations

import unittest

from chord.errors import ChordIRError
from chorais.runtime.orchestration import (
    OrchestrationMetadata,
    build_metadata_canonical,
    build_metadata_runtime,
    merge_metadata_canonical,
    resolve_context_runtime,
    resolve_expansion_runtime,
    resolve_governance_runtime,
    resolve_schedule_runtime,
)


def _base_metadata() -> OrchestrationMetadata:
    return OrchestrationMetadata(
        governance={"profile": "strict", "max_tokens": 4096},
        schedule={"profile": "serial", "order": ["Alpha@1.0", "Beta@1.0"], "fan": "serial"},
        context={"topic": "risk", "language": "en"},
        expansions={"uses": ["base.ext@1.0", "audit.ext@1.0"]},
        meta={"author": "test"},
        annotations={"@reviewed": True},
    )


def _full_registries() -> dict:
    return {
        "governance": {"strict": {"allow_tools": True, "max_retries": 3}},
        "scheduling": {"serial": {"concurrency": 1}},
        "expansion": {"base.ext@1.0": {"inject": "base"}, "audit.ext@1.0": {"inject": "audit"}},
    }


class TestX5505MetadataCanonical(unittest.TestCase):
    def test_metadata_canonical_is_deterministic(self) -> None:
        base = _base_metadata()
        first = build_metadata_canonical("Writer@1.0", "persona", base)
        second = build_metadata_canonical("Writer@1.0", "persona", base)
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.metadata_hash, second.metadata_hash)

    def test_metadata_canonical_captures_all_surfaces(self) -> None:
        base = _base_metadata()
        canonical = build_metadata_canonical("ReviewCluster@1.0", "cluster", base)
        self.assertEqual(canonical.owner_id, "ReviewCluster@1.0")
        self.assertEqual(canonical.owner_kind, "cluster")
        self.assertIn("profile", canonical.governance)
        self.assertIn("profile", canonical.schedule)
        self.assertIn("topic", canonical.context)
        self.assertIn("uses", canonical.expansions)

    def test_metadata_canonical_invalid_kind_raises(self) -> None:
        base = _base_metadata()
        with self.assertRaises(ValueError):
            build_metadata_canonical("X@1.0", "assembly", base)

    def test_metadata_canonical_empty_owner_id_raises(self) -> None:
        base = _base_metadata()
        with self.assertRaises(ValueError):
            build_metadata_canonical("", "persona", base)

    def test_metadata_canonical_keys_are_sorted(self) -> None:
        canonical = build_metadata_canonical(
            "W@1.0",
            "persona",
            OrchestrationMetadata(governance={"z_key": 1, "a_key": 2}),
        )
        keys = list(canonical.governance.keys())
        self.assertEqual(keys, sorted(keys))


class TestX5505MetadataMerge(unittest.TestCase):
    def test_merge_metadata_canonical_is_deterministic(self) -> None:
        base = _base_metadata()
        chorus_meta = build_metadata_canonical("MainChorus@1.0", "chorus", base)
        persona_meta = build_metadata_canonical(
            "Writer@1.0",
            "persona",
            OrchestrationMetadata(
                governance={"profile": "lenient"},
                context={"topic": "finance"},
            ),
        )
        first = merge_metadata_canonical(chorus_meta, persona_meta, merged_owner_id="Writer@1.0")
        second = merge_metadata_canonical(chorus_meta, persona_meta, merged_owner_id="Writer@1.0")
        self.assertEqual(first.to_dict(), second.to_dict())

    def test_merge_metadata_override_takes_precedence(self) -> None:
        base_meta = build_metadata_canonical(
            "Chorus@1.0",
            "chorus",
            OrchestrationMetadata(context={"topic": "risk", "lang": "en"}),
        )
        override_meta = build_metadata_canonical(
            "Writer@1.0",
            "persona",
            OrchestrationMetadata(context={"topic": "finance"}),
        )
        merged = merge_metadata_canonical(base_meta, override_meta)
        # override wins for "topic"
        self.assertEqual(merged.context["topic"], "finance")
        # base key "lang" is preserved
        self.assertEqual(merged.context["lang"], "en")

    def test_merge_metadata_preserves_base_owner_kind(self) -> None:
        base = build_metadata_canonical("Chorus@1.0", "chorus", OrchestrationMetadata())
        override = build_metadata_canonical("Writer@1.0", "persona", OrchestrationMetadata())
        merged = merge_metadata_canonical(base, override, merged_owner_id="Writer@1.0-merged")
        self.assertEqual(merged.owner_kind, "chorus")
        self.assertEqual(merged.owner_id, "Writer@1.0-merged")


class TestX5505GovernanceRuntime(unittest.TestCase):
    def test_governance_runtime_resolves_registry_profile(self) -> None:
        governance = {"profile": "strict", "max_tokens": 4096}
        registries = {"governance": {"strict": {"allow_tools": True, "max_retries": 3}}}
        rt = resolve_governance_runtime(governance, registries=registries)
        self.assertEqual(rt.profile, "strict")
        self.assertEqual(rt.resolved["allow_tools"], True)
        self.assertEqual(rt.resolved["max_retries"], 3)
        self.assertEqual(rt.raw["max_tokens"], 4096)

    def test_governance_runtime_raises_on_missing_profile(self) -> None:
        governance = {"profile": "strict"}
        registries = {"governance": {"lenient": {}}}
        with self.assertRaises(ChordIRError):
            resolve_governance_runtime(governance, registries=registries)

    def test_governance_runtime_allows_empty_profile(self) -> None:
        rt = resolve_governance_runtime({})
        self.assertEqual(rt.profile, "")
        self.assertEqual(rt.resolved, {})

    def test_governance_runtime_is_deterministic(self) -> None:
        governance = {"profile": "strict"}
        registries = {"governance": {"strict": {"k": "v"}}}
        first = resolve_governance_runtime(governance, registries=registries)
        second = resolve_governance_runtime(governance, registries=registries)
        self.assertEqual(first.to_dict(), second.to_dict())


class TestX5505ScheduleRuntime(unittest.TestCase):
    def test_schedule_runtime_extracts_order(self) -> None:
        schedule = {"profile": "serial", "order": ["Beta@1.0", "Alpha@1.0"], "fan": "serial"}
        registries = {"scheduling": {"serial": {"concurrency": 1}}}
        rt = resolve_schedule_runtime(schedule, registries=registries)
        self.assertEqual(rt.profile, "serial")
        self.assertEqual(rt.order, ("Beta@1.0", "Alpha@1.0"))
        self.assertEqual(rt.resolved["concurrency"], 1)

    def test_schedule_runtime_raises_on_missing_profile(self) -> None:
        schedule = {"profile": "parallel"}
        registries = {"scheduling": {"serial": {}}}
        with self.assertRaises(ChordIRError):
            resolve_schedule_runtime(schedule, registries=registries)

    def test_schedule_runtime_is_deterministic(self) -> None:
        schedule = {"order": ["A@1.0", "B@1.0"]}
        first = resolve_schedule_runtime(schedule)
        second = resolve_schedule_runtime(schedule)
        self.assertEqual(first.to_dict(), second.to_dict())


class TestX5505ContextRuntime(unittest.TestCase):
    def test_context_runtime_tracks_propagation_level(self) -> None:
        context = {"topic": "risk", "lang": "en"}
        rt = resolve_context_runtime(context, "cluster")
        self.assertEqual(rt.propagation_level, "cluster")
        self.assertEqual(rt.resolved["topic"], "risk")

    def test_context_runtime_invalid_level_raises(self) -> None:
        with self.assertRaises(ValueError):
            resolve_context_runtime({}, "stage")

    def test_context_runtime_is_deterministic(self) -> None:
        context = {"a": 1, "b": 2}
        first = resolve_context_runtime(context, "persona")
        second = resolve_context_runtime(context, "persona")
        self.assertEqual(first.to_dict(), second.to_dict())


class TestX5505ExpansionRuntime(unittest.TestCase):
    def test_expansion_runtime_resolves_refs(self) -> None:
        expansions = {"uses": ["base.ext@1.0", "audit.ext@1.0"]}
        registries = {
            "expansion": {
                "base.ext@1.0": {"inject": "base"},
                "audit.ext@1.0": {"inject": "audit"},
            }
        }
        rt = resolve_expansion_runtime(expansions, registries=registries)
        self.assertIn("base.ext@1.0", rt.expansion_refs)
        self.assertIn("audit.ext@1.0", rt.expansion_refs)
        self.assertEqual(rt.resolved["inject"], "audit")  # last writer wins per merge order

    def test_expansion_runtime_raises_on_missing_ref(self) -> None:
        expansions = {"uses": ["missing.ext@1.0"]}
        registries = {"expansion": {"other.ext@1.0": {}}}
        with self.assertRaises(ChordIRError):
            resolve_expansion_runtime(expansions, registries=registries)

    def test_expansion_runtime_deduplicates_refs(self) -> None:
        expansions = {"uses": ["a@1.0", "a@1.0", "b@1.0"]}
        registries = {"expansion": {"a@1.0": {}, "b@1.0": {}}}
        rt = resolve_expansion_runtime(expansions, registries=registries)
        self.assertEqual(len(rt.expansion_refs), 2)


class TestX5505MetadataRuntime(unittest.TestCase):
    def test_metadata_runtime_is_deterministic(self) -> None:
        canonical = build_metadata_canonical("Writer@1.0", "persona", _base_metadata())
        registries = _full_registries()
        first = build_metadata_runtime(canonical, propagation_level="persona", registries=registries)
        second = build_metadata_runtime(canonical, propagation_level="persona", registries=registries)
        self.assertEqual(first.to_dict(), second.to_dict())
        self.assertEqual(first.runtime_hash, second.runtime_hash)

    def test_metadata_runtime_resolves_all_surfaces(self) -> None:
        canonical = build_metadata_canonical("Writer@1.0", "persona", _base_metadata())
        registries = _full_registries()
        rt = build_metadata_runtime(canonical, propagation_level="persona", registries=registries)
        self.assertEqual(rt.governance.profile, "strict")
        self.assertEqual(rt.schedule.profile, "serial")
        self.assertEqual(rt.context.propagation_level, "persona")
        self.assertIn("base.ext@1.0", rt.expansions.expansion_refs)

    def test_metadata_runtime_propagation_level_passed_through(self) -> None:
        canonical = build_metadata_canonical("ReviewCluster@1.0", "cluster", OrchestrationMetadata())
        rt = build_metadata_runtime(canonical, propagation_level="cluster")
        self.assertEqual(rt.context.propagation_level, "cluster")

    def test_metadata_runtime_missing_governance_profile_raises(self) -> None:
        canonical = build_metadata_canonical(
            "W@1.0",
            "persona",
            OrchestrationMetadata(governance={"profile": "nonexistent"}),
        )
        with self.assertRaises(ChordIRError):
            build_metadata_runtime(
                canonical,
                registries={"governance": {"strict": {}}},
            )


if __name__ == "__main__":
    unittest.main()
