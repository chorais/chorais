from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PatternSnapshot:
    has_pattern_md: bool
    has_readme: bool
    has_templates: bool
    has_examples: bool
    has_valid_cross_links: bool
    has_valid_scena_syntax: bool
    has_valid_metadata: bool
    has_valid_role_refs: bool
    has_nondeterministic_content: bool


def _validate(snapshot: PatternSnapshot) -> list[str]:
    errors: list[str] = []
    if not snapshot.has_pattern_md:
        errors.append("missing-pattern-md")
    if not snapshot.has_readme:
        errors.append("missing-readme")
    if not snapshot.has_templates:
        errors.append("missing-templates")
    if not snapshot.has_examples:
        errors.append("missing-examples")
    if not snapshot.has_valid_cross_links:
        errors.append("broken-references")
    if not snapshot.has_valid_scena_syntax:
        errors.append("invalid-scena-syntax")
    if not snapshot.has_valid_metadata:
        errors.append("invalid-metadata")
    if not snapshot.has_valid_role_refs:
        errors.append("invalid-persona-capability-provider-references")
    if snapshot.has_nondeterministic_content:
        errors.append("non-deterministic-content")
    return errors


def _valid_snapshot() -> PatternSnapshot:
    return PatternSnapshot(
        has_pattern_md=True,
        has_readme=True,
        has_templates=True,
        has_examples=True,
        has_valid_cross_links=True,
        has_valid_scena_syntax=True,
        has_valid_metadata=True,
        has_valid_role_refs=True,
        has_nondeterministic_content=False,
    )


def test_missing_artefacts_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_templates": False})
    errors = _validate(bad)
    assert "missing-templates" in errors


def test_broken_references_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_cross_links": False})
    errors = _validate(bad)
    assert "broken-references" in errors


def test_invalid_scena_syntax_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_scena_syntax": False})
    errors = _validate(bad)
    assert "invalid-scena-syntax" in errors


def test_invalid_metadata_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_metadata": False})
    errors = _validate(bad)
    assert "invalid-metadata" in errors


def test_invalid_role_references_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_valid_role_refs": False})
    errors = _validate(bad)
    assert "invalid-persona-capability-provider-references" in errors


def test_non_deterministic_content_detected() -> None:
    bad = _valid_snapshot().__class__(**{**_valid_snapshot().__dict__, "has_nondeterministic_content": True})
    errors = _validate(bad)
    assert "non-deterministic-content" in errors
