"""X.10.2 persona bundle ecosystem surfaces."""

from .adapter_interface import PersonaExecutionAdapter, PersonaInvocationContext
from .loader import PersonaBundleLoader, PersonaBundleRecord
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
    "ProviderCompatibility",
]
