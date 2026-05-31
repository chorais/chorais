from __future__ import annotations

"""Compatibility forwarding surface for migrated ensemble provider loader."""

from ensemble.providers.loader import ProviderBundleLoader, ProviderBundleRecord

ProviderRegistryX101 = ProviderBundleLoader

__all__ = ["ProviderBundleLoader", "ProviderBundleRecord", "ProviderRegistryX101"]
