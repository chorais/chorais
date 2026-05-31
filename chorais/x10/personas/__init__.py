"""X.10.2 persona bundle ecosystem surfaces."""

from .adapter_interface import PersonaExecutionAdapter, PersonaInvocationContext
from .registry import PersonaBundleLoader, PersonaBundleRecord, PersonaRegistryX102
from .schema import (
    AdapterReference,
    GovernanceCompatibility,
    PersonaBundleValidationError,
    PersonaCapabilityDeclaration,
    PersonaMetadata,
    ProviderCompatibility,
)

__all__ = [
    "AdapterReference",
    "GovernanceCompatibility",
    "PersonaBundleLoader",
    "PersonaBundleRecord",
    "PersonaBundleValidationError",
    "PersonaCapabilityDeclaration",
    "PersonaExecutionAdapter",
    "PersonaInvocationContext",
    "PersonaMetadata",
    "PersonaRegistryX102",
    "ProviderCompatibility",
]
