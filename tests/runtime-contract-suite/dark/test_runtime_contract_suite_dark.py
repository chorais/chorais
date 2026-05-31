from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ContractSnapshot:
    has_entries: bool
    has_valid_refs: bool
    has_valid_metadata: bool
    has_valid_persona_rules: bool
    has_valid_invocation_rules: bool
    has_nondeterministic_content: bool


def _validate(snapshot: ContractSnapshot) -> list[str]:
    errors: list[str] = []
    if not snapshot.has_entries:
        errors.append("missing-entries")
    if not snapshot.has_valid_refs:
        errors.append("broken-references")
    if not snapshot.has_valid_metadata:
        errors.append("invalid-metadata")
    if not snapshot.has_valid_persona_rules:
        errors.append("invalid-persona-enforcement-rules")
    if not snapshot.has_valid_invocation_rules:
        errors.append("invalid-provider-capability-invocation-rules")
    if snapshot.has_nondeterministic_content:
        errors.append("non-deterministic-content")
    return errors


def _valid_snapshot() -> ContractSnapshot:
    return ContractSnapshot(
        has_entries=True,
        has_valid_refs=True,
        has_valid_metadata=True,
        has_valid_persona_rules=True,
        has_valid_invocation_rules=True,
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


def test_invalid_persona_enforcement_rules_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_persona_rules": False})
    assert "invalid-persona-enforcement-rules" in _validate(bad)


def test_invalid_provider_capability_invocation_rules_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_invocation_rules": False})
    assert "invalid-provider-capability-invocation-rules" in _validate(bad)


def test_nondeterministic_content_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_nondeterministic_content": True})
    assert "non-deterministic-content" in _validate(bad)
