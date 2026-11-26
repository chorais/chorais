from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from cognition.cluster.model import ClusterDefinition
from cognition.engine.contracts import ClusterModel, ExecutionContext, GovernanceContext
from cognition.prompt_builder.cluster import ClusterPromptBuilder
from cognition.ui.tui import heading, render_table, render_tree
from cognition.cli.resolve import resolve_cluster_reference


def _load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("cluster payload must be a JSON object")
    return payload


def _normalize(value: str) -> str:
    return "".join(ch for ch in value.lower() if ch.isalnum())


def resolve_cluster_path(cluster_ref: str, repo_root: Path) -> Path:
    direct = Path(cluster_ref)
    if direct.exists():
        return direct

    fixture_root = repo_root / "tests" / "fixtures" / "execution"
    direct_fixture = fixture_root / f"{cluster_ref}.json"
    if direct_fixture.exists():
        return direct_fixture

    target = _normalize(cluster_ref)
    for candidate in sorted(fixture_root.glob("*.json")):
        raw = _load_json(candidate)
        keys = [candidate.stem, str(raw.get("cluster_id", "")), str(raw.get("name", ""))]
        if any(_normalize(key) == target for key in keys if key):
            return candidate

    raise FileNotFoundError(f"Cluster reference not found: {cluster_ref}")


def _adapt_cluster(raw: dict[str, Any]) -> dict[str, Any]:
    # SF-13 (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6, RECLASSIFIED): the
    # version fallback below is a display-only adaptation default for this
    # viewer surface — Operational Metadata, not canonical registry identity.
    personas = raw.get("personas", [])
    persona_ids: list[str] = []
    if isinstance(personas, list):
        for persona in personas:
            if isinstance(persona, dict):
                persona_ids.append(str(persona.get("persona_id") or persona.get("name", "persona")).lower())

    return {
        "cluster_id": str(raw.get("cluster_id") or raw.get("name", "default_cognition_cluster")).lower(),
        "version": str(raw.get("version", "1.0.0")),
        "cognition": {"mode": "ui"},
        "config": {"output_type": "cluster_result"},
        "persona_ids": persona_ids,
        "weights": {"base": 1.0},
        "memory_spec": {
            "scope": "cluster",
            "retention": "ephemeral",
            "fields": ["cluster_state"],
        },
        "metadata": raw.get("metadata", {}),
    }


def load_cluster_model(cluster_ref: str, repo_root: Path) -> ClusterModel:
    """Load cluster model using registry resolution with fallback to path resolution."""
    try:
        # Try registry-based resolution first (supports @version format)
        return resolve_cluster_reference(reference=cluster_ref, repo_root=repo_root)
    except Exception:
        # Fallback to legacy path resolution
        raw = _load_json(resolve_cluster_path(cluster_ref, repo_root))
        required = {"cluster_id", "version", "cognition", "config"}
        if required.issubset(raw.keys()):
            return ClusterDefinition.load_from_dict(raw)
        return ClusterDefinition.load_from_dict(_adapt_cluster(raw))


def _build_context(query: str) -> ExecutionContext:
    return ExecutionContext(
        execution_id="ui-cluster-view",
        request_id="ui-cluster-view",
        input_payload={"query": query},
        user_intent="analysis",
        risk_level="medium",
        cluster_type="default",
        governance=GovernanceContext(
            profile_id="baseline",
            policy_version="1.0",
            rights={"execution_allowed": True},
        ),
        determinism_seed="ui-cluster-seed",
        routing_metadata={"route": "ui"},
    )


def build_cluster_prompt_preview(model: ClusterModel, query: str) -> dict[str, Any]:
    context = _build_context(query)
    return dict(
        ClusterPromptBuilder().build(
            model=model,
            context=context,
            candidates=[],
            propagated_metadata={"dry_run": True},
        )
    )


def render_cluster_view(
    cluster_ref: str,
    query: str,
    repo_root: Path,
    with_prompt_preview: bool = True,
    color: bool = True,
) -> str:
    model = load_cluster_model(cluster_ref, repo_root)

    sections = [heading(f"Cluster: {model.cluster_id}", enabled=color)]
    summary_rows = [
        ("cluster_id", model.cluster_id),
        ("version", model.version),
        ("persona_count", len(model.persona_ids or [])),
    ]
    sections.append(render_table(["field", "value"], summary_rows))

    sections.append(heading("Cluster Config", enabled=color))
    sections.append(render_tree(dict(model.config)))

    sections.append(heading("Persona IDs", enabled=color))
    sections.append(render_tree(list(model.persona_ids or [])))

    sections.append(heading("Weights", enabled=color))
    sections.append(render_tree(dict(model.weights or {})))

    sections.append(heading("Metadata", enabled=color))
    sections.append(render_tree(dict(model.metadata or {})))

    if with_prompt_preview:
        sections.append(heading("Cluster Prompt Preview (dry-run)", enabled=color))
        sections.append(render_tree(build_cluster_prompt_preview(model, query)))

    return "\n\n".join(section for section in sections if section)
