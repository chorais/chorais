"""X.8.1.G — PipeRegistry Definition test suite.

Verifies:
- PipeAdapter protocol surface
- PipeContext dataclass
- PipeNotFoundError hierarchy
- PipeCapabilityContract dataclass
- PipeCapabilityError and PipeMetadataError types
- PipeRegistry registration, lookup, and capability management
- PipeRegistry diagnostics use X7Bxx code space
- Missing-domain warnings emitted for security_contract / provenance_contract
- get_capabilities() fallback chain (cached → entry metadata → None)
- list_pipes() / list() return stable-sorted names
- hub.get_pipe() and hub.get_pipe_capabilities()
- hub.pipes property returns PipeRegistry
- hub.list_registries() includes "pipes"
- hub.collect_boundary_diagnostics() includes pipe diagnostics
- builder with_pipe() / with_pipe_capabilities() fluent API
- builder build() includes pipes in hub
"""

from __future__ import annotations

import unittest

from chorais.execution.admission import RuntimeRegistryHubBuilder
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.registry import MemoryRegistry
from chorais.pipes.adapter import PipeAdapter, PipeContext, PipeNotFoundError
from chorais.pipes.registry import (
    PipeCapabilityContract,
    PipeCapabilityError,
    PipeMetadataError,
    PipeRegistry,
)
from chorais.providers.registry import ProviderRegistry
from chorais.registry_entry_boundary_adapter import BoundaryDiagnostic
from chorais.safety.registry import SafetyRegistry


# ---------------------------------------------------------------------------
# Minimal test adapters
# ---------------------------------------------------------------------------


class _ProviderAdapter:
    pass


class _MemoryAdapter:
    pass


class _SafetyAdapter:
    pass


class _PipeImpl(PipeAdapter):
    """Simple pipe that echoes its input."""

    def __call__(self, input, *, context=None):
        return input


def _make_hub(**kwargs) -> RuntimeRegistryHub:
    return RuntimeRegistryHub(
        providers=ProviderRegistry(),
        memory=MemoryRegistry(),
        safety=SafetyRegistry(),
        **kwargs,
    )


# ---------------------------------------------------------------------------
# 1. PipeAdapter protocol surface
# ---------------------------------------------------------------------------


class TestPipeAdapterProtocol(unittest.TestCase):
    def test_pipe_adapter_is_callable(self) -> None:
        p = _PipeImpl()
        result = p("hello")
        self.assertEqual(result, "hello")

    def test_pipe_adapter_accepts_context(self) -> None:
        p = _PipeImpl()
        ctx = PipeContext(session_id="s1")
        result = p("hello", context=ctx)
        self.assertEqual(result, "hello")

    def test_base_pipe_adapter_raises_not_implemented(self) -> None:
        base = PipeAdapter()
        with self.assertRaises(NotImplementedError):
            base("input")

    def test_pipe_context_defaults(self) -> None:
        ctx = PipeContext()
        self.assertIsNone(ctx.session_id)
        self.assertIsNone(ctx.trace_id)
        self.assertEqual(ctx.metadata, {})

    def test_pipe_context_fields(self) -> None:
        ctx = PipeContext(session_id="abc", trace_id="xyz", metadata={"key": "val"})
        self.assertEqual(ctx.session_id, "abc")
        self.assertEqual(ctx.trace_id, "xyz")
        self.assertEqual(ctx.metadata["key"], "val")


# ---------------------------------------------------------------------------
# 2. PipeNotFoundError hierarchy
# ---------------------------------------------------------------------------


class TestPipeNotFoundError(unittest.TestCase):
    def test_pipe_not_found_is_key_error(self) -> None:
        err = PipeNotFoundError("my_pipe")
        self.assertIsInstance(err, KeyError)

    def test_pipe_not_found_stores_name(self) -> None:
        err = PipeNotFoundError("transform_pipe")
        self.assertEqual(err.pipe, "transform_pipe")

    def test_pipe_not_found_message(self) -> None:
        err = PipeNotFoundError("enrich")
        self.assertIn("enrich", str(err))


# ---------------------------------------------------------------------------
# 3. PipeCapabilityContract dataclass
# ---------------------------------------------------------------------------


class TestPipeCapabilityContract(unittest.TestCase):
    def test_default_contract(self) -> None:
        c = PipeCapabilityContract()
        self.assertIsNone(c.input_schema)
        self.assertIsNone(c.output_schema)
        self.assertFalse(c.supports_streaming)
        self.assertEqual(c.side_effects, [])
        self.assertEqual(c.tags, set())

    def test_contract_with_values(self) -> None:
        c = PipeCapabilityContract(
            input_schema={"type": "string"},
            output_schema={"type": "string"},
            supports_streaming=True,
            side_effects=["io:network"],
            tags={"transform"},
        )
        self.assertEqual(c.input_schema, {"type": "string"})
        self.assertTrue(c.supports_streaming)
        self.assertIn("io:network", c.side_effects)
        self.assertIn("transform", c.tags)


# ---------------------------------------------------------------------------
# 4. PipeRegistry registration
# ---------------------------------------------------------------------------


class TestPipeRegistryRegistration(unittest.TestCase):
    def setUp(self) -> None:
        self.reg = PipeRegistry()
        self.pipe = _PipeImpl()

    def test_register_and_get(self) -> None:
        self.reg.register("my_pipe", self.pipe, identity_version="1.0")
        result = self.reg.get("my_pipe")
        self.assertIs(result, self.pipe)

    def test_get_unknown_raises_pipe_not_found(self) -> None:
        with self.assertRaises(PipeNotFoundError):
            self.reg.get("nonexistent")

    def test_list_pipes_returns_sorted(self) -> None:
        self.reg.register("zzz", _PipeImpl(), identity_version="1.0")
        self.reg.register("aaa", _PipeImpl(), identity_version="1.0")
        names = self.reg.list_pipes()
        self.assertEqual(names, sorted(names))
        self.assertIn("zzz", names)
        self.assertIn("aaa", names)

    def test_list_is_alias_for_list_pipes(self) -> None:
        self.reg.register("p1", _PipeImpl(), identity_version="1.0")
        self.assertEqual(self.reg.list(), self.reg.list_pipes())

    def test_get_entry_returns_registry_entry(self) -> None:
        from chorais.registry_entry_boundary_adapter import RegistryEntry

        self.reg.register("my_pipe", self.pipe, identity_version="1.0")
        entry = self.reg.get_entry("my_pipe")
        self.assertIsInstance(entry, RegistryEntry)

    def test_get_entry_unknown_raises_pipe_not_found(self) -> None:
        with self.assertRaises(PipeNotFoundError):
            self.reg.get_entry("missing")


# ---------------------------------------------------------------------------
# 5. PipeRegistry capability management
# ---------------------------------------------------------------------------


class TestPipeRegistryCapabilities(unittest.TestCase):
    def setUp(self) -> None:
        self.reg = PipeRegistry()
        self.pipe = _PipeImpl()

    def test_get_capabilities_with_none_registered(self) -> None:
        self.reg.register("p1", self.pipe, identity_version="1.0")
        result = self.reg.get_capabilities("p1")
        self.assertIsNone(result)

    def test_register_then_get_capabilities(self) -> None:
        caps = PipeCapabilityContract(supports_streaming=True)
        self.reg.register("p1", self.pipe, capabilities=caps, identity_version="1.0")
        result = self.reg.get_capabilities("p1")
        self.assertIsInstance(result, PipeCapabilityContract)
        self.assertTrue(result.supports_streaming)

    def test_register_capabilities_after_registration(self) -> None:
        self.reg.register("p1", self.pipe, identity_version="1.0")
        caps = PipeCapabilityContract(tags={"enrich"})
        self.reg.register_capabilities("p1", caps)
        result = self.reg.get_capabilities("p1")
        self.assertIsNotNone(result)
        self.assertIn("enrich", result.tags)

    def test_capabilities_alias_matches_get_capabilities(self) -> None:
        caps = PipeCapabilityContract(side_effects=["io:disk"])
        self.reg.register("p1", self.pipe, capabilities=caps, identity_version="1.0")
        self.assertEqual(self.reg.capabilities("p1"), self.reg.get_capabilities("p1"))

    def test_validate_capabilities_wrong_type_raises(self) -> None:
        with self.assertRaises(PipeCapabilityError):
            self.reg.register("p1", self.pipe, capabilities="not_a_contract", identity_version="1.0")  # type: ignore[arg-type]


# ---------------------------------------------------------------------------
# 6. PipeRegistry diagnostics — X7Bxx code space
# ---------------------------------------------------------------------------


class TestPipeRegistryDiagnostics(unittest.TestCase):
    def test_diagnostic_code_prefix(self) -> None:
        reg = PipeRegistry()
        self.assertTrue(reg._diagnostic_code("01").startswith("X7B"))

    def test_missing_security_contract_emits_warning(self) -> None:
        reg = PipeRegistry()
        reg.register("p1", _PipeImpl(), metadata_extensions={"provenance_contract": {"source": "test"}}, identity_version="1.0")
        codes = [d.code for d in reg.boundary_diagnostics]
        self.assertTrue(any(c.startswith("X7B") for c in codes))

    def test_missing_provenance_contract_emits_warning(self) -> None:
        reg = PipeRegistry()
        reg.register("p1", _PipeImpl(), metadata_extensions={"security_contract": {"trust_level": "authorized"}}, identity_version="1.0")
        codes = [d.code for d in reg.boundary_diagnostics]
        self.assertTrue(any(c.startswith("X7B") for c in codes))

    def test_both_domains_present_no_x7b_missing_domain_warning(self) -> None:
        reg = PipeRegistry()
        reg.register(
            "p1",
            _PipeImpl(),
            metadata_extensions={
                "security_contract": {"trust_level": "authorized"},
                "provenance_contract": {"source": "test"},
            },
         identity_version="1.0")
        x7b_missing_domain = [
            d for d in reg.boundary_diagnostics
            if d.code == "X7B01"
        ]
        self.assertEqual(x7b_missing_domain, [])

    def test_diagnostics_are_boundary_diagnostic_objects(self) -> None:
        reg = PipeRegistry()
        reg.register("p1", _PipeImpl(), identity_version="1.0")
        for d in reg.boundary_diagnostics:
            self.assertIsInstance(d, BoundaryDiagnostic)

    def test_code_space_is_distinct_from_safety(self) -> None:
        # Pipe diagnostics must use X7Bxx, not X79xx (safety's space)
        reg = PipeRegistry()
        reg.register("p1", _PipeImpl(), identity_version="1.0")
        for d in reg.boundary_diagnostics:
            if d.code.startswith("X79"):
                self.fail("Pipe registry emitted a safety (X79) diagnostic code")


# ---------------------------------------------------------------------------
# 7. PipeRegistry metadata validation
# ---------------------------------------------------------------------------


class TestPipeRegistryMetadataValidation(unittest.TestCase):
    def test_invalid_metadata_extensions_not_dict_raises(self) -> None:
        reg = PipeRegistry()
        with self.assertRaises((PipeMetadataError, ValueError, TypeError)):
            reg.register("p1", _PipeImpl(), metadata_extensions="bad", identity_version="1.0")  # type: ignore[arg-type]

    def test_non_string_metadata_key_raises(self) -> None:
        reg = PipeRegistry()
        with self.assertRaises(PipeMetadataError):
            reg.register("p1", _PipeImpl(), metadata_extensions={123: "value"}, identity_version="1.0")  # type: ignore[arg-type]

    def test_security_contract_without_trust_level_raises(self) -> None:
        reg = PipeRegistry()
        with self.assertRaises(PipeMetadataError):
            reg.register(
                "p1",
                _PipeImpl(),
                metadata_extensions={"security_contract": {"no_trust_level": True}},
             identity_version="1.0")

    def test_security_contract_with_trust_level_accepted(self) -> None:
        reg = PipeRegistry()
        # should not raise
        reg.register(
            "p1",
            _PipeImpl(),
            metadata_extensions={"security_contract": {"trust_level": "authorized"}},
         identity_version="1.0")

    def test_metadata_domain_not_mapping_raises(self) -> None:
        reg = PipeRegistry()
        with self.assertRaises(PipeMetadataError):
            reg.register(
                "p1",
                _PipeImpl(),
                metadata_extensions={"my_domain": "flat_string"},
             identity_version="1.0")


# ---------------------------------------------------------------------------
# 8. Hub integration — get_pipe, get_pipe_capabilities, pipes property
# ---------------------------------------------------------------------------


class TestHubPipeIntegration(unittest.TestCase):
    def _make_pipe_registry(self) -> PipeRegistry:
        reg = PipeRegistry()
        reg.register("echo", _PipeImpl(), identity_version="1.0")
        return reg

    def test_hub_pipes_property_returns_registry(self) -> None:
        hub = _make_hub()
        from chorais.execution.runtime_registry import RuntimeRegistry

        self.assertIsInstance(hub.pipes, RuntimeRegistry)

    def test_hub_list_registries_includes_pipes(self) -> None:
        hub = _make_hub()
        self.assertIn("pipes", hub.list_registries())

    def test_hub_get_pipe_returns_adapter(self) -> None:
        pipe = _PipeImpl()
        reg = PipeRegistry()
        reg.register("echo", pipe, identity_version="1.0")
        hub = _make_hub(pipes=reg)
        result = hub.get_pipe("echo")
        self.assertIs(result, pipe)

    def test_hub_get_pipe_missing_raises_pipe_not_found(self) -> None:
        hub = _make_hub()
        with self.assertRaises(PipeNotFoundError):
            hub.get_pipe("nonexistent")

    def test_hub_get_pipe_capabilities_returns_contract(self) -> None:
        pipe = _PipeImpl()
        caps = PipeCapabilityContract(supports_streaming=True)
        reg = PipeRegistry()
        reg.register("echo", pipe, capabilities=caps, identity_version="1.0")
        hub = _make_hub(pipes=reg)
        result = hub.get_pipe_capabilities("echo")
        self.assertIsInstance(result, PipeCapabilityContract)
        self.assertTrue(result.supports_streaming)

    def test_hub_get_pipe_capabilities_no_caps_returns_none(self) -> None:
        reg = PipeRegistry()
        reg.register("echo", _PipeImpl(), identity_version="1.0")
        hub = _make_hub(pipes=reg)
        result = hub.get_pipe_capabilities("echo")
        self.assertIsNone(result)

    def test_hub_collect_boundary_diagnostics_includes_pipe_diags(self) -> None:
        reg = PipeRegistry()
        reg.register("p1", _PipeImpl(), identity_version="1.0")  # will emit X7B01 warnings
        hub = _make_hub(pipes=reg)
        all_diags = hub.collect_boundary_diagnostics()
        pipe_diags = [d for d in all_diags if d.code.startswith("X7B")]
        self.assertGreater(len(pipe_diags), 0)

    def test_hub_list_entries_for_pipes(self) -> None:
        reg = PipeRegistry()
        reg.register("alpha", _PipeImpl(), identity_version="1.0")
        reg.register("beta", _PipeImpl(), identity_version="1.0")
        hub = _make_hub(pipes=reg)
        entries = hub.list_entries("pipes")
        names = [e.adapter_config.get("name") for e in entries]
        self.assertIn("alpha", names)
        self.assertIn("beta", names)


# ---------------------------------------------------------------------------
# 9. Builder integration — with_pipe, with_pipe_capabilities
# ---------------------------------------------------------------------------


class TestBuilderPipeIntegration(unittest.TestCase):
    def _base_builder(self) -> RuntimeRegistryHubBuilder:
        from chorais.memory.adapter import MemoryAdapter
        from chorais.providers.adapter import ProviderAdapter
        from chorais.safety.adapter import SafetyAdapter

        # Minimal adapters required by the builder
        builder = RuntimeRegistryHubBuilder()
        builder._providers["p1"] = _ProviderAdapter()  # type: ignore[assignment]
        builder._provider_versions["p1"] = "1.0"
        builder._memory["m1"] = _MemoryAdapter()  # type: ignore[assignment]
        builder._memory_versions["m1"] = "1.0"
        builder._safety["s1"] = _SafetyAdapter()  # type: ignore[assignment]
        builder._safety_versions["s1"] = "1.0"
        return builder

    def test_with_pipe_returns_builder(self) -> None:
        b = RuntimeRegistryHubBuilder()
        result = b.with_pipe("echo", _PipeImpl(), identity_version="1.0")
        self.assertIs(result, b)

    def test_with_pipe_capabilities_returns_builder(self) -> None:
        b = RuntimeRegistryHubBuilder()
        result = b.with_pipe_capabilities("echo", PipeCapabilityContract())
        self.assertIs(result, b)

    def test_build_includes_registered_pipe(self) -> None:
        pipe = _PipeImpl()
        builder = self._base_builder()
        builder.with_pipe("transform", pipe, identity_version="1.0")
        hub = builder.build()
        result = hub.get_pipe("transform")
        self.assertIs(result, pipe)

    def test_build_includes_pipe_capabilities(self) -> None:
        pipe = _PipeImpl()
        caps = PipeCapabilityContract(supports_streaming=True)
        builder = self._base_builder()
        builder.with_pipe("transform", pipe, identity_version="1.0").with_pipe_capabilities("transform", caps)
        hub = builder.build()
        result = hub.get_pipe_capabilities("transform")
        self.assertIsNotNone(result)
        self.assertTrue(result.supports_streaming)

    def test_build_pipe_diagnostics_merged_into_builder(self) -> None:
        # A pipe with no recommended metadata domains triggers X7B01 warnings
        # Those should appear in builder.boundary_diagnostics after build()
        builder = self._base_builder()
        builder.with_pipe("noisy_pipe", _PipeImpl(), identity_version="1.0")
        builder.build()
        codes = [d.get("code", "") for d in builder.boundary_diagnostics]
        self.assertTrue(any(c.startswith("X7B") for c in codes))

    def test_build_with_no_pipes_succeeds(self) -> None:
        builder = self._base_builder()
        hub = builder.build()
        self.assertIn("pipes", hub.list_registries())


# ---------------------------------------------------------------------------
# 10. Posture preservation — X7Bxx is distinct from other code spaces
# ---------------------------------------------------------------------------


class TestPipeCodeSpacePosture(unittest.TestCase):
    def test_pipe_code_space_does_not_overlap_provider(self) -> None:
        from chorais.providers.registry import ProviderRegistry

        pipe_reg = PipeRegistry()
        pipe_reg.register("p1", _PipeImpl(), identity_version="1.0")
        prov_reg = ProviderRegistry()
        prov_reg.register("prov1", _ProviderAdapter(), identity_version="1.0")  # type: ignore[arg-type]

        pipe_codes = {d.code for d in pipe_reg.boundary_diagnostics}
        prov_codes = {d.code for d in prov_reg.boundary_diagnostics}
        # Code prefixes must be distinct
        pipe_prefixes = {c[:3] for c in pipe_codes}
        prov_prefixes = {c[:3] for c in prov_codes}
        self.assertEqual(pipe_prefixes & prov_prefixes, set())

    def test_pipe_category_name_is_pipes(self) -> None:
        reg = PipeRegistry()
        self.assertEqual(reg.category_name, "pipes")

    def test_pipe_entry_category_is_pipe(self) -> None:
        reg = PipeRegistry()
        self.assertEqual(reg._entry_category, "pipe")


if __name__ == "__main__":
    unittest.main()
