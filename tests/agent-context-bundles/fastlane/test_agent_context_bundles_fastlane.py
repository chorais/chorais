"""Fastlane-path tests for agent context bundles."""

from __future__ import annotations

import pytest
from dataclasses import dataclass
from pathlib import Path

# Real ensemble imports for integration testing
from ensemble.personas.loader import PersonaBundleLoader
from ensemble.providers.loader import ProviderBundleLoader


@dataclass(frozen=True)
class BundleSnapshot:
    """Snapshot of bundle state."""
    has_bundle_md: bool
    has_readme: bool
    has_curated_artifacts: bool
    has_usage_example: bool
    has_cross_links: bool
    has_determinism_marker: bool
    has_metadata_block: bool
    has_governance_marker: bool
    has_nondeterministic_payload: bool


def _validate(snapshot: BundleSnapshot) -> list[str]:
    """Validate snapshot and return errors."""
    errors: list[str] = []
    if not snapshot.has_bundle_md:
        errors.append("missing-bundle-md")
    if not snapshot.has_readme:
        errors.append("missing-readme")
    if not snapshot.has_curated_artifacts:
        errors.append("missing-curated-artifacts")
    if not snapshot.has_usage_example:
        errors.append("missing-usage-example")
    if not snapshot.has_cross_links:
        errors.append("broken-references")
    if not snapshot.has_determinism_marker:
        errors.append("missing-determinism-marker")
    if not snapshot.has_metadata_block:
        errors.append("invalid-metadata")
    if not snapshot.has_governance_marker:
        errors.append("invalid-governance-marker")
    if snapshot.has_nondeterministic_payload:
        errors.append("non-deterministic-content")
    return errors


def _valid_snapshot() -> BundleSnapshot:
    """Create valid snapshot."""
    return BundleSnapshot(
        has_bundle_md=True,
        has_readme=True,
        has_curated_artifacts=True,
        has_usage_example=True,
        has_cross_links=True,
        has_determinism_marker=True,
        has_metadata_block=True,
        has_governance_marker=True,
        has_nondeterministic_payload=False,
    )


class TestBundleSnapshotValidation:
    """Test bundle snapshot validation logic."""

    def test_missing_bundle_md_detected(self) -> None:
        """Test missing bundle.md detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_bundle_md": False})
        assert "missing-bundle-md" in _validate(bad)

    def test_missing_readme_detected(self) -> None:
        """Test missing README detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_readme": False})
        assert "missing-readme" in _validate(bad)

    def test_missing_artifacts_detected(self) -> None:
        """Test missing curated artifacts detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_curated_artifacts": False})
        assert "missing-curated-artifacts" in _validate(bad)

    def test_broken_references_detected(self) -> None:
        """Test broken cross-links detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_cross_links": False})
        assert "broken-references" in _validate(bad)

    def test_invalid_metadata_detected(self) -> None:
        """Test invalid metadata detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_metadata_block": False})
        assert "invalid-metadata" in _validate(bad)

    def test_invalid_governance_detected(self) -> None:
        """Test invalid governance marker detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_governance_marker": False})
        assert "invalid-governance-marker" in _validate(bad)

    def test_nondeterministic_payload_detected(self) -> None:
        """Test nondeterministic payload detection."""
        bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_nondeterministic_payload": True})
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

    def test_provider_bundle_loader_creates(self) -> None:
        """Test ProviderBundleLoader instantiation."""
        loader = ProviderBundleLoader()
        assert loader is not None

    def test_persona_loader_discover_callable(self) -> None:
        """Test PersonaBundleLoader discover method."""
        loader = PersonaBundleLoader()
        method = getattr(loader, 'discover_metadata_files', None)
        assert callable(method)

    def test_provider_loader_discover_callable(self) -> None:
        """Test ProviderBundleLoader discover method."""
        loader = ProviderBundleLoader()
        method = getattr(loader, 'discover_metadata_files', None)
        assert callable(method)
