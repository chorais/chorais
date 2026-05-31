from __future__ import annotations

import unittest

from chorais.cluster.registry import ClusterNotFoundError, ClusterRegistry
from chorais.execution.registry_errors import (
    ClusterRegistryError,
    IngressRegistryError,
    MemoryRegistryError,
    PersonaRegistryError,
    ProviderRegistryError,
    RegistryError,
    SafetyRegistryError,
)
from chorais.memory.registry import MemoryRegistry
from chorais.persona.registry import PersonaNotFoundError, PersonaRegistry
from chorais.providers.registry import ProviderRegistry
from chorais.safety.registry import SafetyRegistry


class TestRegistryErrorHierarchy(unittest.TestCase):
    def test_category_errors_inherit_registry_error(self) -> None:
        self.assertTrue(issubclass(ProviderRegistryError, RegistryError))
        self.assertTrue(issubclass(MemoryRegistryError, RegistryError))
        self.assertTrue(issubclass(SafetyRegistryError, RegistryError))
        self.assertTrue(issubclass(IngressRegistryError, RegistryError))
        self.assertTrue(issubclass(PersonaRegistryError, RegistryError))
        self.assertTrue(issubclass(ClusterRegistryError, RegistryError))


class TestRegistryErrorRaising(unittest.TestCase):
    def test_provider_registry_missing_raises_provider_registry_error(self) -> None:
        with self.assertRaises(ProviderRegistryError):
            ProviderRegistry().get("missing")

    def test_memory_registry_missing_raises_memory_registry_error(self) -> None:
        with self.assertRaises(MemoryRegistryError):
            MemoryRegistry().get("missing")

    def test_safety_registry_missing_raises_safety_registry_error(self) -> None:
        with self.assertRaises(SafetyRegistryError):
            SafetyRegistry().get("missing")

    def test_persona_registry_missing_raises_persona_registry_error(self) -> None:
        with self.assertRaises(PersonaRegistryError):
            PersonaRegistry().get("missing")

    def test_cluster_registry_missing_raises_cluster_registry_error(self) -> None:
        with self.assertRaises(ClusterRegistryError):
            ClusterRegistry().get("missing")

    def test_runtime_can_catch_all_registry_errors_generically(self) -> None:
        errors = []
        for fn in (
            lambda: ProviderRegistry().get("missing"),
            lambda: MemoryRegistry().get("missing"),
            lambda: SafetyRegistry().get("missing"),
            lambda: PersonaRegistry().get("missing"),
            lambda: ClusterRegistry().get("missing"),
        ):
            try:
                fn()
            except RegistryError as exc:
                errors.append(exc)

        self.assertEqual(len(errors), 5)

    def test_specific_not_found_errors_preserved(self) -> None:
        self.assertTrue(issubclass(PersonaNotFoundError, PersonaRegistryError))
        self.assertTrue(issubclass(ClusterNotFoundError, ClusterRegistryError))


if __name__ == "__main__":
    unittest.main()
