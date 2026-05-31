from __future__ import annotations

"""Compatibility shim for renamed provider bundle loader."""

from ensemble.providers.loader import ProviderBundleLoader, ProviderBundleRecord

ProviderRegistryX101 = ProviderBundleLoader

__all__ = ["ProviderBundleLoader", "ProviderBundleRecord", "ProviderRegistryX101"]
