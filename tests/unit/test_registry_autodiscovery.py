"""
Tests for X.4.REGISTRIES.6 — Auto-Discovery Mechanism

Covers:
- RuntimeRegistryHubBuilder fluent API (static wiring only)
- RuntimeRegistryHubBuilder.discover() — entry point scanning via mock
- Static registrations take precedence over discovered adapters with same name
- RegistryExtensionLoader isolated error handling (bad entry points don't abort scan)
- RegistryDiscoveryError attributes
- Empty discovery (no entry points installed) produces valid hub
- discover() can be called without any static registrations
- Builder.build() before discover() still produces a valid hub
- Capabilities are committed correctly for all three categories
"""

from __future__ import annotations

import unittest
from typing import Any
from unittest.mock import MagicMock, patch

from chorais.execution.discovery import (
    RegistryDiscoveryError,
    RegistryExtensionLoader,
    RuntimeRegistryHubBuilder,
)
from chorais.execution.hub import RuntimeRegistryHub
from chorais.memory.adapter import MemoryAdapter
from chorais.memory.registry import MemoryCapabilities
from chorais.providers.adapter import ProviderRequest, ProviderResponse
from chorais.providers.registry import ProviderCapabilities
from chorais.safety.adapter import SafetyAdapter
from chorais.safety.registry import SafetyCapabilities


# ---------------------------------------------------------------------------
# Minimal adapter stubs
# ---------------------------------------------------------------------------


class _StubProvider:
    def invoke(self, request: ProviderRequest, context: Any) -> ProviderResponse:
        return ProviderResponse(
            provider_name="stub",
            model_name=None,
            output_text="stub",
            raw_output={},
            metadata={},
        )


class _StubMemory(MemoryAdapter):
    def retrieve(self, query: str, context: Any) -> list:
        return []

    def embed(self, text: str, context: Any) -> list[float]:
        return []

    def write(self, entry: dict, context: Any) -> None:
        pass


class _StubSafety(SafetyAdapter):
    def check_input(self, input_data: Any, context: Any) -> None:
        pass

    def check_output(self, output_data: Any, context: Any) -> None:
        pass


# ---------------------------------------------------------------------------
# Helpers to construct fake entry point objects
# ---------------------------------------------------------------------------


def _make_ep(name: str, value: Any) -> MagicMock:
    """Return a mock entry point whose .load() returns *value*."""
    ep = MagicMock()
    ep.name = name
    ep.value = f"tests.plugins:{name}"
    ep.version = "1.0.0"
    ep.signature_status = "verified"
    ep.signature_authority = "registry-hub"
    ep.signature_revoked = False
    ep.signature_expired = False
    ep.provenance_chain = [{"source": "entry_point", "entry_name": name}]
    ep.load.return_value = value
    return ep


def _make_ep_class(name: str, cls: type) -> MagicMock:
    """Return a mock entry point whose .load() returns a bare class."""
    return _make_ep(name, cls)


def _make_ep_instance(name: str, instance: Any) -> MagicMock:
    """Return a mock entry point that returns a pre-constructed instance."""
    return _make_ep(name, instance)


def _make_ep_broken(name: str) -> MagicMock:
    """Return a mock entry point whose .load() raises."""
    ep = MagicMock()
    ep.name = name
    ep.value = f"tests.plugins:{name}"
    ep.version = "1.0.0"
    ep.signature_status = "verified"
    ep.signature_authority = "registry-hub"
    ep.signature_revoked = False
    ep.signature_expired = False
    ep.provenance_chain = [{"source": "entry_point", "entry_name": name}]
    ep.load.side_effect = ImportError("simulated missing package")
    return ep


# ---------------------------------------------------------------------------
# X.4.REGISTRIES.6 — RuntimeRegistryHubBuilder (static wiring)
# ---------------------------------------------------------------------------


class TestRuntimeRegistryHubBuilderStaticWiring(unittest.TestCase):
    """Builder fluent API without any discovery."""

    def test_build_with_no_registrations_returns_valid_hub(self) -> None:
        hub = RuntimeRegistryHubBuilder().build()
        self.assertIsInstance(hub, RuntimeRegistryHub)

    def test_with_provider_registers_and_retrievable(self) -> None:
        adapter = _StubProvider()
        hub = RuntimeRegistryHubBuilder().with_provider("test", adapter).build()
        self.assertIs(hub.get_provider("test"), adapter)

    def test_with_memory_registers_and_retrievable(self) -> None:
        backend = _StubMemory()
        hub = RuntimeRegistryHubBuilder().with_memory("vec", backend).build()
        self.assertIs(hub.get_memory_backend("vec"), backend)

    def test_with_safety_registers_and_retrievable(self) -> None:
        pipeline = _StubSafety()
        hub = RuntimeRegistryHubBuilder().with_safety("filter", pipeline).build()
        self.assertIs(hub.get_safety_pipeline("filter"), pipeline)

    def test_provider_capabilities_committed(self) -> None:
        adapter = _StubProvider()
        caps = ProviderCapabilities(supports_streaming=True, supports_tools=True)
        hub = (
            RuntimeRegistryHubBuilder()
            .with_provider("llm", adapter)
            .with_provider_capabilities("llm", caps)
            .build()
        )
        result = hub.providers.get_capabilities("llm")
        self.assertTrue(result.supports_streaming)
        self.assertTrue(result.supports_tools)

    def test_memory_capabilities_committed(self) -> None:
        backend = _StubMemory()
        caps = MemoryCapabilities(supports_embedding=True, supports_persistence=True)
        hub = (
            RuntimeRegistryHubBuilder()
            .with_memory("vec", backend)
            .with_memory_capabilities("vec", caps)
            .build()
        )
        result = hub.memory.get_capabilities("vec")
        self.assertTrue(result.supports_embedding)
        self.assertTrue(result.supports_persistence)

    def test_safety_capabilities_committed(self) -> None:
        pipeline = _StubSafety()
        caps = SafetyCapabilities(supports_streaming=True)
        hub = (
            RuntimeRegistryHubBuilder()
            .with_safety("filter", pipeline)
            .with_safety_capabilities("filter", caps)
            .build()
        )
        result = hub.safety.get_capabilities("filter")
        self.assertTrue(result.supports_streaming)

    def test_multiple_adapters_across_all_categories(self) -> None:
        p1, p2 = _StubProvider(), _StubProvider()
        m1 = _StubMemory()
        s1 = _StubSafety()
        hub = (
            RuntimeRegistryHubBuilder()
            .with_provider("alpha", p1)
            .with_provider("beta", p2)
            .with_memory("store", m1)
            .with_safety("guard", s1)
            .build()
        )
        self.assertIs(hub.get_provider("alpha"), p1)
        self.assertIs(hub.get_provider("beta"), p2)
        self.assertIs(hub.get_memory_backend("store"), m1)
        self.assertIs(hub.get_safety_pipeline("guard"), s1)

    def test_returned_hub_is_immutable(self) -> None:
        hub = RuntimeRegistryHubBuilder().build()
        with self.assertRaises(AttributeError):
            hub.providers = None  # type: ignore[assignment]

    def test_fluent_methods_return_builder(self) -> None:
        builder = RuntimeRegistryHubBuilder()
        self.assertIs(builder.with_provider("x", _StubProvider()), builder)
        self.assertIs(builder.with_memory("x", _StubMemory()), builder)
        self.assertIs(builder.with_safety("x", _StubSafety()), builder)
        self.assertIs(
            builder.with_provider_capabilities("x", ProviderCapabilities()), builder
        )
        self.assertIs(
            builder.with_memory_capabilities("x", MemoryCapabilities()), builder
        )
        self.assertIs(
            builder.with_safety_capabilities("x", SafetyCapabilities()), builder
        )

    def test_build_can_be_called_multiple_times(self) -> None:
        """Each build() call produces a fresh hub."""
        builder = RuntimeRegistryHubBuilder().with_provider("p", _StubProvider())
        hub1 = builder.build()
        hub2 = builder.build()
        self.assertIsNot(hub1, hub2)
        self.assertIsInstance(hub1, RuntimeRegistryHub)
        self.assertIsInstance(hub2, RuntimeRegistryHub)


# ---------------------------------------------------------------------------
# X.4.REGISTRIES.6 — RuntimeRegistryHubBuilder.discover()
# ---------------------------------------------------------------------------


class TestRuntimeRegistryHubBuilderDiscover(unittest.TestCase):
    """Auto-discovery via entry points (mocked importlib.metadata)."""

    def _patch_eps(self, providers=(), memory=(), safety=()):
        """Return a patcher for importlib.metadata.entry_points."""
        def _side_effect(group):
            if group == "chorus.providers":
                return list(providers)
            if group == "chorus.memory":
                return list(memory)
            if group == "chorus.safety":
                return list(safety)
            return []

        return patch(
            "chorais.execution.discovery.RegistryExtensionLoader._scan_group",
            side_effect=lambda grp, bucket: self._apply_eps(grp, bucket, providers, memory, safety),
        )

    # Actually patch entry_points at the importlib level used inside the loader.
    def _patch_importlib_eps(self, providers=(), memory=(), safety=()):
        def _side_effect(group):
            if group.endswith(".providers"):
                return list(providers)
            if group.endswith(".memory"):
                return list(memory)
            if group.endswith(".safety"):
                return list(safety)
            return []

        return patch(
            "chorais.execution.discovery.RegistryExtensionLoader._scan_group",
            wraps=None,
        )

    def test_discover_with_no_entry_points_builds_valid_hub(self) -> None:
        with patch("chorais.execution.discovery.entry_points", return_value=[]):
            hub = RuntimeRegistryHubBuilder().discover().build()
        self.assertIsInstance(hub, RuntimeRegistryHub)

    def test_discover_loads_provider_class_entry_point(self) -> None:
        ep = _make_ep_class("discovered_llm", _StubProvider)
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.providers" else []
            )
            hub = RuntimeRegistryHubBuilder().discover().build()

        found = hub.providers.get("discovered_llm")
        self.assertIsInstance(found, _StubProvider)

    def test_discover_loads_provider_instance_entry_point(self) -> None:
        instance = _StubProvider()
        ep = _make_ep_instance("live_llm", instance)
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.providers" else []
            )
            hub = RuntimeRegistryHubBuilder().discover().build()

        self.assertIs(hub.providers.get("live_llm"), instance)

    def test_discover_loads_memory_entry_point(self) -> None:
        ep = _make_ep_class("ep_mem", _StubMemory)
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.memory" else []
            )
            hub = RuntimeRegistryHubBuilder().discover().build()

        found = hub.memory.get("ep_mem")
        self.assertIsInstance(found, _StubMemory)

    def test_discover_loads_safety_entry_point(self) -> None:
        ep = _make_ep_class("ep_safety", _StubSafety)
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.safety" else []
            )
            hub = RuntimeRegistryHubBuilder().discover().build()

        found = hub.safety.get("ep_safety")
        self.assertIsInstance(found, _StubSafety)

    def test_static_takes_precedence_over_discovered_same_name(self) -> None:
        static_adapter = _StubProvider()
        discovered_adapter = _StubProvider()
        ep = _make_ep_instance("llm", discovered_adapter)

        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.providers" else []
            )
            hub = (
                RuntimeRegistryHubBuilder()
                .with_provider("llm", static_adapter)
                .discover()
                .build()
            )

        # The static registration should win.
        self.assertIs(hub.get_provider("llm"), static_adapter)

    def test_static_and_discovered_different_names_both_registered(self) -> None:
        static_adapter = _StubProvider()
        discovered_adapter = _StubProvider()
        ep = _make_ep_instance("discovered", discovered_adapter)

        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.providers" else []
            )
            hub = (
                RuntimeRegistryHubBuilder()
                .with_provider("manual", static_adapter)
                .discover()
                .build()
            )

        self.assertIs(hub.get_provider("manual"), static_adapter)
        self.assertIs(hub.get_provider("discovered"), discovered_adapter)

    def test_discover_custom_group_prefix(self) -> None:
        ep = _make_ep_class("myp", _StubProvider)
        captured_groups: list[str] = []

        def _fake_eps(group: str):
            captured_groups.append(group)
            return [ep] if group == "mypkg.providers" else []

        with patch("chorais.execution.discovery.entry_points", side_effect=_fake_eps):
            RuntimeRegistryHubBuilder().discover(group_prefix="mypkg").build()

        self.assertIn("mypkg.providers", captured_groups)
        self.assertIn("mypkg.memory", captured_groups)
        self.assertIn("mypkg.safety", captured_groups)

    def test_discover_returns_builder_for_chaining(self) -> None:
        with patch("chorais.execution.discovery.entry_points", return_value=[]):
            builder = RuntimeRegistryHubBuilder()
            result = builder.discover()
        self.assertIs(result, builder)


# ---------------------------------------------------------------------------
# X.4.REGISTRIES.6 — RegistryExtensionLoader
# ---------------------------------------------------------------------------


class TestRegistryExtensionLoader(unittest.TestCase):
    """Low-level entry point loader."""

    def test_scan_with_no_entry_points_is_empty(self) -> None:
        with patch("chorais.execution.discovery.entry_points", return_value=[]):
            loader = RegistryExtensionLoader()
            loader.scan_entry_points()
        self.assertEqual(loader.providers, {})
        self.assertEqual(loader.memory, {})
        self.assertEqual(loader.safety, {})

    def test_scan_loads_class_and_instantiates_it(self) -> None:
        ep = _make_ep_class("my_provider", _StubProvider)
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.providers" else []
            )
            loader = RegistryExtensionLoader()
            loader.scan_entry_points()

        self.assertIn("my_provider", loader.providers)
        self.assertIsInstance(loader.providers["my_provider"], _StubProvider)

    def test_scan_uses_instance_directly_when_not_a_type(self) -> None:
        instance = _StubMemory()
        ep = _make_ep_instance("my_mem", instance)
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.memory" else []
            )
            loader = RegistryExtensionLoader()
            loader.scan_entry_points()

        self.assertIs(loader.memory["my_mem"], instance)

    def test_broken_entry_point_accumulates_error_and_continues(self) -> None:
        good_ep = _make_ep_class("good", _StubProvider)
        bad_ep = _make_ep_broken("bad")

        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [bad_ep, good_ep] if group == "chorus.providers" else []
            )
            loader = RegistryExtensionLoader()
            loader.scan_entry_points()

        # Good one loaded; bad one produced an error.
        self.assertIn("good", loader.providers)
        self.assertNotIn("bad", loader.providers)
        self.assertEqual(len(loader.load_errors), 1)

    def test_load_error_has_correct_attributes(self) -> None:
        bad_ep = _make_ep_broken("broken_pkg")
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [bad_ep] if group == "chorus.providers" else []
            )
            loader = RegistryExtensionLoader()
            loader.scan_entry_points()

        err = loader.load_errors[0]
        self.assertIsInstance(err, RegistryDiscoveryError)
        self.assertEqual(err.entry_point, "broken_pkg")
        self.assertEqual(err.category, "providers")
        self.assertIsInstance(err.cause, ImportError)
        self.assertIn("broken_pkg", str(err))

    def test_load_errors_cleared_on_each_scan(self) -> None:
        bad_ep = _make_ep_broken("bad")
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [bad_ep] if group == "chorus.providers" else []
            )
            loader = RegistryExtensionLoader()
            loader.scan_entry_points()
            self.assertEqual(len(loader.load_errors), 1)

            # Second scan with no errors should clear previous ones.
            mock_eps.side_effect = lambda group: []
            loader.scan_entry_points()
            self.assertEqual(len(loader.load_errors), 0)

    def test_custom_group_prefix_scans_correct_groups(self) -> None:
        captured: list[str] = []

        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (captured.append(group), [])[1]
            loader = RegistryExtensionLoader(group_prefix="corp")
            loader.scan_entry_points()

        self.assertIn("corp.providers", captured)
        self.assertIn("corp.memory", captured)
        self.assertIn("corp.safety", captured)

    def test_providers_property_returns_defensive_copy(self) -> None:
        ep = _make_ep_class("p", _StubProvider)
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.providers" else []
            )
            loader = RegistryExtensionLoader()
            loader.scan_entry_points()

        copy1 = loader.providers
        copy2 = loader.providers
        self.assertIsNot(copy1, copy2)


# ---------------------------------------------------------------------------
# X.4.REGISTRIES.6 — RegistryDiscoveryError
# ---------------------------------------------------------------------------


class TestRegistryDiscoveryError(unittest.TestCase):
    """RegistryDiscoveryError attributes and message."""

    def test_attributes_accessible(self) -> None:
        cause = ValueError("boom")
        err = RegistryDiscoveryError("ep_name", "providers", cause)
        self.assertEqual(err.entry_point, "ep_name")
        self.assertEqual(err.category, "providers")
        self.assertIs(err.cause, cause)

    def test_str_contains_name_and_category(self) -> None:
        cause = RuntimeError("no module")
        err = RegistryDiscoveryError("bad_ep", "memory", cause)
        msg = str(err)
        self.assertIn("bad_ep", msg)
        self.assertIn("memory", msg)

    def test_is_subclass_of_exception(self) -> None:
        self.assertTrue(issubclass(RegistryDiscoveryError, Exception))


# ---------------------------------------------------------------------------
# X.4.REGISTRIES.6 — Builder discovery_errors property
# ---------------------------------------------------------------------------


class TestBuilderDiscoveryErrors(unittest.TestCase):
    """discovery_errors surface on the builder after discover()."""

    def test_no_errors_when_all_entry_points_load(self) -> None:
        ep = _make_ep_class("fine", _StubProvider)
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [ep] if group == "chorus.providers" else []
            )
            builder = RuntimeRegistryHubBuilder().discover()

        self.assertEqual(builder.discovery_errors, [])

    def test_errors_exposed_after_discover(self) -> None:
        bad_ep = _make_ep_broken("bad_one")
        with patch("chorais.execution.discovery.entry_points") as mock_eps:
            mock_eps.side_effect = lambda group: (
                [bad_ep] if group == "chorus.memory" else []
            )
            builder = RuntimeRegistryHubBuilder().discover()

        self.assertEqual(len(builder.discovery_errors), 1)
        self.assertEqual(builder.discovery_errors[0].entry_point, "bad_one")

    def test_discovery_errors_empty_before_discover_called(self) -> None:
        builder = RuntimeRegistryHubBuilder()
        self.assertEqual(builder.discovery_errors, [])


if __name__ == "__main__":
    unittest.main()
