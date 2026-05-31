from __future__ import annotations


class RegistryError(RuntimeError):
    """Base error for all runtime registry failures."""


class ProviderRegistryError(RegistryError):
    """Provider registry category failure."""


class MemoryRegistryError(RegistryError):
    """Memory registry category failure."""


class SafetyRegistryError(RegistryError):
    """Safety registry category failure."""


class IngressRegistryError(RegistryError):
    """Ingress registry category failure."""


class GovernorRegistryError(RegistryError):
    """Governor registry category failure."""


class PersonaRegistryError(RegistryError):
    """Persona registry category failure."""


class ClusterRegistryError(RegistryError):
    """Cluster registry category failure."""


__all__ = [
    "ClusterRegistryError",
    "MemoryRegistryError",
    "PersonaRegistryError",
    "ProviderRegistryError",
    "RegistryError",
    "GovernorRegistryError",
    "IngressRegistryError",
    "SafetyRegistryError",
]
