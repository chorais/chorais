from __future__ import annotations

from pathlib import Path

from cognition.registry.resolve import resolve_reference


ROOT = Path(__file__).resolve().parents[2]


def test_persona_short_and_namespaced_forms_resolve_to_same_identity() -> None:
    short = resolve_reference(kind="persona", reference="analyst@1.0", repo_root=ROOT)
    namespaced = resolve_reference(
        kind="persona",
        reference="core/analyst@1.0.0",
        repo_root=ROOT,
    )

    assert short.persona_id == namespaced.persona_id
    assert short.version == namespaced.version


def test_cluster_short_form_is_resolvable() -> None:
    cluster = resolve_reference(kind="cluster", reference="arbiter@1.0", repo_root=ROOT)
    assert cluster.cluster_id == "arbiter"
    assert cluster.version == "1.0"
