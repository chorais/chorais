from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PublishingSnapshot:
    has_entries: bool
    has_valid_refs: bool
    has_valid_metadata: bool
    has_valid_versioning: bool
    has_valid_lifecycle_rules: bool
    has_nondeterministic_content: bool


def _validate(snapshot: PublishingSnapshot) -> list[str]:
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
    return PublishingSnapshot(
        has_entries=True,
        has_valid_refs=True,
        has_valid_metadata=True,
        has_valid_versioning=True,
        has_valid_lifecycle_rules=True,
        has_nondeterministic_content=False,
    )


def test_missing_entries_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_entries": False})
    assert "missing-entries" in _validate(bad)


def test_broken_references_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_refs": False})
    assert "broken-references" in _validate(bad)


def test_invalid_metadata_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_metadata": False})
    assert "invalid-metadata" in _validate(bad)


def test_invalid_versioning_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_versioning": False})
    assert "invalid-versioning" in _validate(bad)


def test_invalid_lifecycle_rules_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_lifecycle_rules": False})
    assert "invalid-lifecycle-rules" in _validate(bad)


def test_nondeterministic_content_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_nondeterministic_content": True})
    assert "non-deterministic-content" in _validate(bad)
