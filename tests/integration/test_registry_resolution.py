from __future__ import annotations

from pathlib import Path

import pytest

from cognition.registry.resolve import InvalidReferenceError, parse_reference, resolve_reference


pytestmark = pytest.mark.integration


ROOT = Path(__file__).resolve().parents[2]


def test_parse_reference_short_and_namespaced_forms() -> None:
    short = parse_reference("analyst@1.0")
    namespaced = parse_reference("core/analyst@1.0.0")

    assert short.scheme == ""
    assert short.name == "analyst"
    assert short.version == "1.0"

    assert namespaced.scheme == ""
    assert namespaced.name == "core/analyst"
    assert namespaced.version == "1.0.0"


def test_parse_reference_rejects_unknown_scheme_and_missing_version() -> None:
    with pytest.raises(InvalidReferenceError):
        parse_reference("unknown:analyst@1.0")
    with pytest.raises(InvalidReferenceError):
        parse_reference("analyst")


def test_resolve_persona_short_form_from_stdlib() -> None:
    persona = resolve_reference(
        kind="persona",
        reference="analyst@1.0",
        repo_root=ROOT,
    )

    assert persona.persona_id == "analyst"
    assert persona.version == "1.0"


def test_resolve_persona_namespaced_stdlib_form() -> None:
    persona = resolve_reference(
        kind="persona",
        reference="stdlib:core/analyst@1.0.0",
        repo_root=ROOT,
    )

    assert persona.persona_id == "analyst"
    assert persona.version == "1.0"
