"""X.10.1 provider and registry expansion (ecosystem-only)."""

from .adapter_interface import AdapterInvocationContext, ProviderExecutionAdapter
from .loader import ProviderBundleLoader, ProviderBundleRecord
from .schema import (
    AdapterReference,
    CapabilityDeclaration,
    GovernanceCompatibility,
    PersonaCompatibility,
    ProviderBundleValidationError,
    ProviderMetadata,
)

__all__ = [
    "AdapterInvocationContext",
    "AdapterReference",
    "CapabilityDeclaration",
    "GovernanceCompatibility",
    "PersonaCompatibility",
    "ProviderBundleLoader",
    "ProviderBundleRecord",
    "ProviderExecutionAdapter",
    "ProviderBundleValidationError",
    "ProviderMetadata",
]
