"""
Unit tests for X.4.5.1 — IngressBackend protocol interface.

Verifies canonical backend contract, deterministic routing behavior,
capability reporting, typed error propagation, lifecycle hooks, and
registry integration.
"""

from __future__ import annotations

import unittest
from datetime import datetime, timezone

from chorais.execution.registry_errors import IngressRegistryError
from chorais.ingress.backend import (
    IngressBackend,
    IngressBackendConformanceError,
    IngressBackendLifecycle,
    assert_ingress_backend_conformance,
    maybe_load_model,
    maybe_shutdown,
)
from chorais.ingress.models import (
    IngressBackendCapabilities,
    IngressRoute,
    IngressSignal,
    IngressSignalError,
)
from chorais.ingress.registry import IngressBackendNotFoundError, IngressRegistry


# ── Helpers ───────────────────────────────────────────────────────────────────


def _utc() -> datetime:
    return datetime(2026, 1, 1, tzinfo=timezone.utc)


def _signal(text: str = "test input") -> IngressSignal:
    return IngressSignal(text=text, source="user", timestamp=_utc())


# ── Mock backends ─────────────────────────────────────────────────────────────


class _DeterministicMockIngressBackend:
    """
    Mock ingress backend with deterministic routing based on signal text.

    Routes to:
    - "persona_a" if text contains "persona"
    - "cluster_x" if text contains "cluster"
    - fallback route otherwise

    Confidence scores are fixed for determinism.
    """

    def __init__(self, name: str = "mock_ingress") -> None:
        self.name = name
        self._loaded = False
        self._shutdown_called = False

    def route(self, signal: IngressSignal) -> list[IngressRoute]:
        if not signal.text:
            raise IngressSignalError(
                "signal text required",
                backend_name=self.name,
            )

        routes: list[IngressRoute] = []
        lower = signal.text.lower()

        if "persona" in lower:
            routes.append(
                IngressRoute(
                    target_persona="persona_a",
                    confidence=0.9,
                    metadata={"source": self.name},
                )
            )

        if "cluster" in lower:
            routes.append(
                IngressRoute(
                    target_cluster="cluster_x",
                    confidence=0.8,
                    metadata={"source": self.name},
                )
            )

        if "provider" in lower:
            routes.append(
                IngressRoute(
                    target_provider="gpt-4",
                    confidence=0.7,
                    metadata={"source": self.name},
                )
            )

        if not routes:
            routes.append(
                IngressRoute(
                    target_persona="default_persona",
                    confidence=0.5,
                    metadata={"source": self.name, "fallback": True},
                )
            )

        # Sort deterministically (confidence desc via IngressRoute.__lt__ inversion)
        return sorted(routes)

    def capabilities(self) -> IngressBackendCapabilities:
        return IngressBackendCapabilities(
            supports_multi_route=True,
            supports_confidence_scores=True,
            metadata={"model": "deterministic-mock"},
        )

    def load_model(self) -> None:
        self._loaded = True

    def shutdown(self) -> None:
        self._shutdown_called = True


class _BackendMissingRoute:
    """Incomplete backend — missing route() method."""

    def capabilities(self) -> IngressBackendCapabilities:
        return IngressBackendCapabilities()


class _MinimalBackendNoLifecycle:
    """Minimal conformant backend with no lifecycle methods."""

    def route(self, signal: IngressSignal) -> list[IngressRoute]:
        return [
            IngressRoute(
                target_persona="default",
                confidence=1.0,
                metadata={},
            )
        ]

    def capabilities(self) -> IngressBackendCapabilities:
        return IngressBackendCapabilities()


# ── Protocol conformance ──────────────────────────────────────────────────────


class TestIngressBackendConformance(unittest.TestCase):
    def test_mock_backend_conforms(self) -> None:
        backend = _DeterministicMockIngressBackend()
        assert_ingress_backend_conformance(backend)
        self.assertTrue(isinstance(backend, IngressBackend))

    def test_missing_route_method_fails_conformance(self) -> None:
        with self.assertRaises(IngressBackendConformanceError):
            assert_ingress_backend_conformance(_BackendMissingRoute())

    def test_minimal_backend_conforms(self) -> None:
        backend = _MinimalBackendNoLifecycle()
        assert_ingress_backend_conformance(backend)
        self.assertTrue(isinstance(backend, IngressBackend))

    def test_conformance_error_inherits_ingress_registry_error(self) -> None:
        self.assertTrue(
            issubclass(IngressBackendConformanceError, IngressRegistryError)
        )


# ── Deterministic routing ─────────────────────────────────────────────────────


class TestIngressBackendDeterminism(unittest.TestCase):
    def test_identical_signals_produce_identical_routes(self) -> None:
        backend = _DeterministicMockIngressBackend()
        s1 = _signal("route to persona")
        s2 = _signal("route to persona")

        routes1 = backend.route(s1)
        routes2 = backend.route(s2)

        self.assertEqual(len(routes1), len(routes2))
        for r1, r2 in zip(routes1, routes2):
            self.assertEqual(r1.target_persona, r2.target_persona)
            self.assertAlmostEqual(r1.confidence, r2.confidence)

    def test_routes_sorted_by_confidence_descending(self) -> None:
        backend = _DeterministicMockIngressBackend()
        routes = backend.route(_signal("persona cluster provider"))

        self.assertEqual(len(routes), 3)
        confidences = [r.confidence for r in routes]
        self.assertEqual(confidences, sorted(confidences, reverse=True))

    def test_fallback_route_returned_when_no_keywords(self) -> None:
        backend = _DeterministicMockIngressBackend()
        routes = backend.route(_signal("no matching keywords here"))

        self.assertEqual(len(routes), 1)
        self.assertEqual(routes[0].target_persona, "default_persona")
        self.assertEqual(routes[0].metadata["fallback"], True)


# ── Signal immutability ───────────────────────────────────────────────────────


class TestSignalNotMutated(unittest.TestCase):
    def test_signal_unchanged_after_route(self) -> None:
        backend = _DeterministicMockIngressBackend()
        signal = _signal("test persona route")
        original_dict = signal.to_dict()

        backend.route(signal)

        self.assertEqual(signal.to_dict(), original_dict)


# ── Route construction ────────────────────────────────────────────────────────


class TestIngressRouteConstruction(unittest.TestCase):
    def test_route_with_persona_target(self) -> None:
        route = IngressRoute(
            target_persona="persona_a",
            confidence=0.9,
            metadata={"backend": "mock"},
        )
        self.assertEqual(route.target_persona, "persona_a")
        self.assertAlmostEqual(route.confidence, 0.9)

    def test_route_with_cluster_target(self) -> None:
        route = IngressRoute(
            target_cluster="cluster_x",
            confidence=0.8,
            metadata={},
        )
        self.assertEqual(route.target_cluster, "cluster_x")

    def test_route_with_provider_target(self) -> None:
        route = IngressRoute(
            target_provider="gpt-4",
            confidence=0.7,
            metadata={},
        )
        self.assertEqual(route.target_provider, "gpt-4")

    def test_route_invalid_confidence_raises(self) -> None:
        from chorais.ingress.models import IngressRouteError

        with self.assertRaises(IngressRouteError):
            IngressRoute(
                target_persona="p",
                confidence=1.5,  # > 1.0 is invalid
                metadata={},
            )


# ── Capabilities ──────────────────────────────────────────────────────────────


class TestIngressBackendCapabilities(unittest.TestCase):
    def test_capabilities_returned(self) -> None:
        backend = _DeterministicMockIngressBackend()
        caps = backend.capabilities()
        self.assertTrue(caps.supports_multi_route)
        self.assertTrue(caps.supports_confidence_scores)
        self.assertEqual(caps.metadata["model"], "deterministic-mock")

    def test_default_capabilities(self) -> None:
        backend = _MinimalBackendNoLifecycle()
        caps = backend.capabilities()
        self.assertIsInstance(caps, IngressBackendCapabilities)


# ── Lifecycle hooks ───────────────────────────────────────────────────────────


class TestIngressBackendLifecycle(unittest.TestCase):
    def test_lifecycle_methods_detected(self) -> None:
        backend = _DeterministicMockIngressBackend()
        self.assertTrue(isinstance(backend, IngressBackendLifecycle))

    def test_maybe_load_and_shutdown_invoked_when_present(self) -> None:
        backend = _DeterministicMockIngressBackend()
        maybe_load_model(backend)
        maybe_shutdown(backend)
        self.assertTrue(backend._loaded)
        self.assertTrue(backend._shutdown_called)

    def test_maybe_load_and_shutdown_noop_when_absent(self) -> None:
        backend = _MinimalBackendNoLifecycle()
        # Must not raise
        maybe_load_model(backend)
        maybe_shutdown(backend)


# ── Registry integration ──────────────────────────────────────────────────────


class TestIngressRegistryIntegration(unittest.TestCase):
    def test_register_and_get_backend(self) -> None:
        registry = IngressRegistry()
        backend = _DeterministicMockIngressBackend()
        registry.register_backend("mock", backend, identity_version="1.0")
        retrieved = registry.get("mock")
        self.assertIs(retrieved, backend)

    def test_get_unknown_raises(self) -> None:
        registry = IngressRegistry()
        with self.assertRaises(IngressBackendNotFoundError):
            registry.get("nonexistent")

    def test_list_registered_backends(self) -> None:
        registry = IngressRegistry()
        registry.register_backend("b", _DeterministicMockIngressBackend(), identity_version="1.0")
        registry.register_backend("a", _MinimalBackendNoLifecycle(), identity_version="1.0")
        self.assertEqual(registry.list(), ["a", "b"])

    def test_capabilities_derived_from_backend(self) -> None:
        registry = IngressRegistry()
        backend = _DeterministicMockIngressBackend()
        registry.register_backend("mock", backend, identity_version="1.0")
        caps = registry.capabilities("mock")
        self.assertTrue(caps.supports_multi_route)

    def test_capabilities_explicit_override(self) -> None:
        registry = IngressRegistry()
        backend = _MinimalBackendNoLifecycle()
        registry.register_backend("m", backend, identity_version="1.0")
        override = IngressBackendCapabilities(
            supports_multi_route=True,
            supports_confidence_scores=True,
        )
        registry.register_capabilities("m", override)
        caps = registry.capabilities("m")
        self.assertTrue(caps.supports_multi_route)

    def test_route_through_registered_backend(self) -> None:
        registry = IngressRegistry()
        backend = _DeterministicMockIngressBackend()
        registry.register_backend("router", backend, identity_version="1.0")

        retrieved = registry.get("router")
        routes = retrieved.route(_signal("persona test"))

        self.assertGreater(len(routes), 0)
        self.assertIsInstance(routes[0], IngressRoute)

    def test_error_inherits_ingress_registry_error(self) -> None:
        self.assertTrue(
            issubclass(IngressBackendNotFoundError, IngressRegistryError)
        )


# ── Error propagation ─────────────────────────────────────────────────────────


class TestIngressBackendErrorPropagation(unittest.TestCase):
    def test_signal_error_on_empty_text(self) -> None:
        """IngressSignalError raised for empty text (before backend is called)."""
        with self.assertRaises(IngressSignalError):
            _signal("")

    def test_signal_error_inherits_ingress_registry_error(self) -> None:
        self.assertTrue(issubclass(IngressSignalError, IngressRegistryError))


if __name__ == "__main__":
    unittest.main()
