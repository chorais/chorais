from __future__ import annotations

import unittest

from chorais.runtime.memory_adapter import DefaultMemoryAdapter, InMemoryBackend
from chorais.runtime.memory_governance import DefaultMemoryGovernanceEnforcer
from chorais.runtime.runtime_classes import CapabilityProfile, PersonaRuntimeContext, RuntimeClock, RuntimeState


class TestMemoryAdapterX545A(unittest.TestCase):
    def _context(self, governance_metadata: dict | None = None) -> PersonaRuntimeContext:
        return PersonaRuntimeContext(
            persona_id="Persona@Test",
            correlation_id="corr-1",
            governance_profile_id="gov-default",
            capability_profile=CapabilityProfile(memory_scopes=("short_term", "session", "persona", "long_term")),
            provider_registry_ref="providers:v1",
            randomness_seed="seed-1",
            runtime_clock=RuntimeClock(logical_time=0),
            trace_id="trace-1",
            governance_metadata=governance_metadata or {},
        )

    def test_read_write_search_delete_happy_path(self) -> None:
        adapter = DefaultMemoryAdapter(backend=InMemoryBackend(), governance_enforcer=DefaultMemoryGovernanceEnforcer())
        context = self._context()

        write = adapter.write("short_term", {"key": "k1", "value": {"topic": "music"}}, context=context)
        read = adapter.read("short_term", {"key": "k1"}, context=context)
        search = adapter.search("short_term", {"key_contains": "k"}, context=context)
        delete = adapter.delete("short_term", "k1", context=context)

        self.assertTrue(write.success)
        self.assertTrue(read.success)
        self.assertEqual(read.value["topic"], "music")
        self.assertTrue(search.success)
        self.assertEqual(len(search.results), 1)
        self.assertTrue(delete.success)

    def test_unknown_scope_maps_canonical_error(self) -> None:
        adapter = DefaultMemoryAdapter(backend=InMemoryBackend(), governance_enforcer=DefaultMemoryGovernanceEnforcer())
        result = adapter.read("ghost_scope", {"key": "x"}, context=self._context())

        self.assertFalse(result.success)
        self.assertEqual(result.canonical_errors[0]["code"], "runtime.memory.unknown_scope")

    def test_backend_error_mapping(self) -> None:
        adapter = DefaultMemoryAdapter(backend=InMemoryBackend(), governance_enforcer=DefaultMemoryGovernanceEnforcer())
        result = adapter.read("short_term", {"key": "missing"}, context=self._context())

        self.assertFalse(result.success)
        self.assertEqual(result.canonical_errors[0]["code"], "runtime.memory.not_found")

    def test_deterministic_search_ordering(self) -> None:
        backend = InMemoryBackend()
        adapter = DefaultMemoryAdapter(backend=backend, governance_enforcer=DefaultMemoryGovernanceEnforcer())
        context = self._context()
        adapter.write("short_term", {"key": "k2", "value": {"v": 2}}, context=context)
        adapter.write("short_term", {"key": "k1", "value": {"v": 1}}, context=context)

        first = adapter.search("short_term", {}, context=context)
        second = adapter.search("short_term", {}, context=context)

        self.assertEqual(first, second)
        self.assertEqual(first.results[0]["key"], "k1")

    def test_no_runtime_state_mutation(self) -> None:
        adapter = DefaultMemoryAdapter(backend=InMemoryBackend(), governance_enforcer=DefaultMemoryGovernanceEnforcer())
        context = self._context()
        state = RuntimeState(current_stage_id="stage-1", stage_locals={"a": 1})
        before = state.stage_locals.copy()

        adapter.write("short_term", {"key": "k1", "value": {"x": 1}}, context=context, state=state, stage_id="stage-1")
        adapter.read("short_term", {"key": "k1"}, context=context, state=state, stage_id="stage-1")

        self.assertEqual(before, state.stage_locals)


if __name__ == "__main__":
    unittest.main()
