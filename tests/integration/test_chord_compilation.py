from __future__ import annotations

from pathlib import Path

import pytest

from cognition.registry.resolve import resolve_reference


pytestmark = pytest.mark.integration


ROOT = Path(__file__).resolve().parents[2]


def test_path_persona_chord_compiles_to_persona_model() -> None:
    persona = resolve_reference(
        kind="persona",
        reference="path:standard_library/personas/core/analyst/1.0.0/analyst.chord",
        repo_root=ROOT,
    )

    assert persona.persona_id == "analyst"
    assert persona.version == "1.0"
    assert isinstance(dict(persona.cognition), dict)


def test_path_cluster_chord_compiles_to_cluster_model() -> None:
    cluster = resolve_reference(
        kind="cluster",
        reference="path:standard_library/clusters/arbiter/1.0.0/arbiter.chord",
        repo_root=ROOT,
    )

    assert cluster.cluster_id == "arbiter"
    assert cluster.version == "1.0"
    assert isinstance(dict(cluster.cognition), dict)
