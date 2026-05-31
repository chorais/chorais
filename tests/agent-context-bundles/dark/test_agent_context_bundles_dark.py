from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class BundleSnapshot:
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


def test_missing_artefacts_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_bundle_md": False})
    errors = _validate(bad)
    assert "missing-bundle-md" in errors


def test_broken_references_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_cross_links": False})
    errors = _validate(bad)
    assert "broken-references" in errors


def test_non_deterministic_content_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_nondeterministic_payload": True})
    errors = _validate(bad)
    assert "non-deterministic-content" in errors


def test_invalid_metadata_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_metadata_block": False})
    errors = _validate(bad)
    assert "invalid-metadata" in errors


def test_invalid_governance_marker_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_governance_marker": False})
    errors = _validate(bad)
    assert "invalid-governance-marker" in errors
