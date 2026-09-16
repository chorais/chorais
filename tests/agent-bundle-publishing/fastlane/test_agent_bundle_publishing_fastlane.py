"""Fastlane-path tests for agent bundle publishing."""

from __future__ import annotations

import pytest
from dataclasses import dataclass
from pathlib import Path

# Real ensemble imports for integration testing
from ensemble.personas.loader import PersonaBundleLoader
from ensemble.providers.loader import ProviderBundleLoader


@dataclass(frozen=True)
class PublishingSnapshot:
    """Snapshot of publishing state."""
    has_entries: bool
    has_valid_refs: bool
    has_valid_metadata: bool
    has_valid_versioning: bool
    has_valid_lifecycle_rules: bool
    has_nondeterministic_content: bool


def _validate(snapshot: PublishingSnapshot) -> list[str]:
    """Validate snapshot and return errors."""
    errors: list[str] = []
    if not snapshot.has_entries:
        errors.append("missing-entries")
    if not snapshot.has_valid_refs:
        errors.append("broken-references")
    if not snapshot.has_valid_metadata:
        errors.append("invalid-metadata")
    if not snapshot.has_valid_versioning:
        errors.append("invalid-versioning")
    if not snapshot.has_valid_lifecycle_rules:
        errors.append("invalid-lifecycle-rules")
    if snapshot.has_nondeterministic_content:
        errors.append("non-deterministic-content")
    return errors


def _valid_snapshot() -> PublishingSnapshot:
    """Create valid snapshot."""
    return PublishingSnapshot(
        has_entries=True,
        has_valid_refs=True,
        has_valid_metadata=True,
        has_valid_versioning=True,
        has_valid_lifecycle_rules=True,
        has_nondeterministic_content=False,
    )


class TestPublishingSnapshotValidation:
    """Test snapshot validation logic."""

    def test_missing_entries_detected(self) -> None:
        """Test missing entries detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_entries": False})
        assert "missing-entries" in _validate(bad)

    def test_broken_references_detected(self) -> None:
        """Test broken references detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_refs": False})
        assert "broken-references" in _validate(bad)

    def test_invalid_metadata_detected(self) -> None:
        """Test invalid metadata detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_metadata": False})
        assert "invalid-metadata" in _validate(bad)

    def test_invalid_versioning_detected(self) -> None:
        """Test invalid versioning detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_versioning": False})
        assert "invalid-versioning" in _validate(bad)

    def test_invalid_lifecycle_rules_detected(self) -> None:
        """Test invalid lifecycle rules detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_lifecycle_rules": False})
        assert "invalid-lifecycle-rules" in _validate(bad)

    def test_nondeterministic_content_detected(self) -> None:
        """Test nondeterministic content detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_nondeterministic_content": True})
        assert "non-deterministic-content" in _validate(bad)

    def test_valid_snapshot_passes(self) -> None:
        """Test valid snapshot validation."""
        valid = _valid_snapshot()
        errors = _validate(valid)
        assert len(errors) == 0


class TestBundleLoaderIntegration:
    """Integration tests with real bundle loaders."""

    def test_persona_bundle_loader_creates(self) -> None:
        """Test PersonaBundleLoader instantiation."""
        loader = PersonaBundleLoader()
        assert loader is not None

    def test_persona_loader_has_discover_method(self) -> None:
        """Test PersonaBundleLoader has required methods."""
        loader = PersonaBundleLoader()
        assert hasattr(loader, 'discover_metadata_files')
        assert callable(getattr(loader, 'discover_metadata_files'))

    def test_provider_bundle_loader_creates(self) -> None:
        """Test ProviderBundleLoader instantiation."""
        loader = ProviderBundleLoader()
        assert loader is not None

    def test_provider_loader_has_discover_method(self) -> None:
        """Test ProviderBundleLoader has required methods."""
        loader = ProviderBundleLoader()
        assert hasattr(loader, 'discover_metadata_files')
        assert callable(getattr(loader, 'discover_metadata_files'))
