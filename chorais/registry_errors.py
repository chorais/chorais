from __future__ import annotations


class RegistryError(RuntimeError):
    """Base error for all runtime registry failures."""


class RegistryIdentityVersionError(RegistryError):
    """Raised when an identity reference does not declare a usable version.

    PC-2 fail-closed versioning (ADR-0151): identity is the canonical triple
    {namespace, name, version}; absent or inconsistent versions fail closed
    rather than silently defaulting.
    """


class RegistryIdentityNamespaceError(RegistryError):
    """Raised when a namespace reference cannot be resolved to the closed
    namespace vocabulary.

    Fail-closed namespace resolution (ADR-0151; AD-REAL-CHO-02-IDENTITY-
    EXCEPTIONS-01 §4): namespace is a component of the canonical identity
    triple {namespace, name, version}; an absent or unrecognized namespace at
    a fallback site fails closed rather than silently coercing to the
    workspace execution context.
    """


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
    "RegistryIdentityNamespaceError",
    "SafetyRegistryError",
]
