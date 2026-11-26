from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from cognition.engine.contracts import ExecutionContext, GovernanceContext, PersonaModel
from cognition.engine.runtime import CognitionEngineRuntime
from cognition.persona.model import PersonaDefinition
from cognition.prompt_builder.persona import PersonaPromptBuilder
from cognition.ui.tui import heading, render_table, render_tree
from cognition.cli.resolve import resolve_persona_reference


def _load_json(path: Path) -> dict[str, Any]:
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError("persona payload must be a JSON object")
    return payload


def _normalize(value: str) -> str:
    return "".join(ch for ch in value.lower() if ch.isalnum())


def resolve_persona_path(persona_ref: str, repo_root: Path) -> Path:
    direct = Path(persona_ref)
    if direct.exists():
        return direct

    bundle_candidate = repo_root / "chorais" / "x10" / "personas" / "bundles" / persona_ref / "persona.json"
    if bundle_candidate.exists():
        return bundle_candidate

    target = _normalize(persona_ref)
    bundles_root = repo_root / "chorais" / "x10" / "personas" / "bundles"
    for candidate in sorted(bundles_root.glob("*/persona.json")):
        folder_key = _normalize(candidate.parent.name)
        if folder_key == target:
            return candidate
        try:
            raw = _load_json(candidate)
        except Exception:
            continue
        persona_id = str(raw.get("persona_id", ""))
        if _normalize(persona_id) == target:
            return candidate

    raise FileNotFoundError(f"Persona reference not found: {persona_ref}")


def _adapt_persona(raw: dict[str, Any]) -> dict[str, Any]:
    # SF-13 (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6, RECLASSIFIED): the
    # version fallbacks below are display-only adaptation defaults for viewer
    # surfaces — Operational Metadata, not canonical registry identity.
    return {
        "persona_id": str(raw.get("persona_id") or raw.get("name", "persona")).lower().replace(" ", "-"),
        "version": str(raw.get("version", "1.0.0")),
        "cognition": {
            "capabilities": raw.get("capabilities", {}),
            "provider_compatibility": raw.get("provider_compatibility", {}),
        },
        "config": {"required_output_fields": ["persona_id", "prompt", "input_payload"]},
        "weights": {"base": 1.0},
        "behaviour_config": {
            "active_modes": ["default"],
            "triggers": {"default": {"user_intent": "analysis"}},
        },
        "memory_spec": {
            "scope": "node",
            "retention": "ephemeral",
            "fields": ["working_set"],
        },
        "metadata": raw.get("metadata", {}),
    }


def load_persona_model(persona_ref: str, repo_root: Path) -> PersonaModel:
    """Load persona model using registry resolution with fallback to path resolution."""
    try:
        # Try registry-based resolution first (supports @version format)
        return resolve_persona_reference(reference=persona_ref, repo_root=repo_root)
    except Exception:
        # Fallback to legacy path resolution
        raw = _load_json(resolve_persona_path(persona_ref, repo_root))
        required = {"persona_id", "version", "cognition", "config"}
        if required.issubset(raw.keys()):
            return PersonaDefinition.load_from_dict(raw)
        return PersonaDefinition.load_from_dict(_adapt_persona(raw))


def _build_context(query: str) -> ExecutionContext:
    return ExecutionContext(
        execution_id="ui-persona-view",
        request_id="ui-persona-view",
        input_payload={"query": query},
        user_intent="analysis",
        risk_level="medium",
        cluster_type="default",
        governance=GovernanceContext(
            profile_id="baseline",
            policy_version="1.0",
            rights={"execution_allowed": True},
        ),
        determinism_seed="ui-persona-seed",
        routing_metadata={"route": "ui"},
    )


def build_prompt_preview(model: PersonaModel, query: str) -> dict[str, Any]:
    runtime = CognitionEngineRuntime()
    context = _build_context(query)
    behaviour_state = runtime.behaviour.evaluate_pre_execution_behaviour(model, context)
    effective_weights = runtime.weights.compose_persona_weights(model, context)
    memory_snapshot = runtime.memory.allocate_persona_scope(
        context.execution_id,
        model.persona_id,
        model.memory_spec or {},
    )
    return dict(
        PersonaPromptBuilder().build(
            model=model,
            context=context,
            effective_weights=effective_weights,
            behaviour_state=behaviour_state,
            memory_snapshot=memory_snapshot,
        )
    )


def render_persona_view(
    persona_ref: str,
    query: str,
    repo_root: Path,
    with_prompt_preview: bool = True,
    color: bool = True,
) -> str:
    model = load_persona_model(persona_ref, repo_root)

    sections = [heading(f"Persona: {model.persona_id}", enabled=color)]

    summary_rows = [
        ("persona_id", model.persona_id),
        ("version", model.version),
        ("config_fields", ",".join(sorted(dict(model.config).keys()))),
    ]
    sections.append(render_table(["field", "value"], summary_rows))

    capabilities = dict(model.cognition.get("capabilities", {})) if isinstance(model.cognition, dict) else {}
    sections.append(heading("Capabilities", enabled=color))
    sections.append(render_tree(capabilities if capabilities else {"capabilities": "none"}))

    sections.append(heading("Behaviour Config", enabled=color))
    sections.append(render_tree(dict(model.behaviour_config or {})))

    sections.append(heading("Memory Spec", enabled=color))
    sections.append(render_tree(dict(model.memory_spec or {})))

    sections.append(heading("Weights", enabled=color))
    sections.append(render_tree(dict(model.weights or {})))

    sections.append(heading("Metadata", enabled=color))
    sections.append(render_tree(dict(model.metadata or {})))

    if with_prompt_preview:
        sections.append(heading("Prompt Preview (dry-run)", enabled=color))
        sections.append(render_tree(build_prompt_preview(model, query)))

    return "\n\n".join(section for section in sections if section)
