from __future__ import annotations

from pathlib import Path

import pytest

from cognition.registry.resolve import ArtifactNotFoundError, InvalidReferenceError, resolve_reference


ROOT = Path(__file__).resolve().parents[2]


def test_invalid_reference_scheme_rejected() -> None:
    with pytest.raises(InvalidReferenceError):
        resolve_reference(kind="persona", reference="bad:analyst@1.0", repo_root=ROOT)


def test_missing_version_rejected() -> None:
    with pytest.raises(InvalidReferenceError):
        resolve_reference(kind="persona", reference="analyst", repo_root=ROOT)


def test_missing_workspace_reference_is_scoped_error() -> None:
    with pytest.raises(ArtifactNotFoundError):
        resolve_reference(kind="persona", reference="workspace:team_analyst@0.1", repo_root=ROOT)
