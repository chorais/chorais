from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CatalogueSnapshot:
    has_entries: bool
    has_valid_refs: bool
    has_valid_metadata: bool
    has_valid_provider_id: bool
    has_valid_capability_id: bool
    has_valid_mapping_rules: bool
    has_nondeterministic_content: bool


def _validate(snapshot: CatalogueSnapshot) -> list[str]:
    errors: list[str] = []
    if not snapshot.has_entries:
        errors.append("missing-entries")
    if not snapshot.has_valid_refs:
        errors.append("broken-references")
    if not snapshot.has_valid_metadata:
        errors.append("invalid-metadata")
    if not snapshot.has_valid_provider_id:
        errors.append("invalid-provider-id")
    if not snapshot.has_valid_capability_id:
        errors.append("invalid-capability-id")
    if not snapshot.has_valid_mapping_rules:
        errors.append("invalid-mapping-rules")
    if snapshot.has_nondeterministic_content:
        errors.append("non-deterministic-content")
    return errors


def _valid_snapshot() -> CatalogueSnapshot:
    return CatalogueSnapshot(
        has_entries=True,
        has_valid_refs=True,
        has_valid_metadata=True,
        has_valid_provider_id=True,
        has_valid_capability_id=True,
        has_valid_mapping_rules=True,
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


def test_invalid_ids_detected() -> None:
    bad_provider = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_provider_id": False})
    bad_capability = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_capability_id": False})
    assert "invalid-provider-id" in _validate(bad_provider)
    assert "invalid-capability-id" in _validate(bad_capability)


def test_invalid_mapping_rules_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_mapping_rules": False})
    assert "invalid-mapping-rules" in _validate(bad)


def test_nondeterministic_content_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_nondeterministic_content": True})
    assert "non-deterministic-content" in _validate(bad)
