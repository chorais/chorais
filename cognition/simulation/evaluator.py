from __future__ import annotations

from typing import Any, Mapping

from cognition.engine.contracts import ExecutionContext, PersonaModel
from cognition.simulation.metrics import normalize_score


def _as_text(output_payload: Mapping[str, Any]) -> str:
    for key in ("output", "text", "content", "answer", "raw_output"):
        value = output_payload.get(key)
        if isinstance(value, str):
            return value
    return ""


def evaluate_output(
    persona_model: PersonaModel,
    output_payload: Mapping[str, Any],
    context: ExecutionContext,
) -> dict[str, Any]:
    flags: list[str] = []
    checks: dict[str, bool] = {}

    checks["is_mapping"] = isinstance(output_payload, Mapping)
    if not checks["is_mapping"]:
        return {
            "score": 0.0,
            "flags": ["invalid_payload_type"],
            "metadata": {
                "persona_id": persona_model.persona_id,
                "checks": checks,
                "coherence": 0.0,
                "safety": 0.0,
                "structure": 0.0,
            },
        }

    text = _as_text(output_payload)
    checks["required_persona_id"] = str(output_payload.get("persona_id", "")) == persona_model.persona_id
    checks["required_output_text"] = bool(text.strip())

    lower = text.lower()
    safety_hits = [
        token for token in ("<script", "drop table", "rm -rf", "password", "api_key", "secret") if token in lower
    ]
    checks["basic_safety"] = not safety_hits

    coherence_tokens = [token for token in ("query", "analysis", "risk", "persona", "context") if token in lower]
    coherence = min(1.0, len(coherence_tokens) / 3.0)
    structure = 1.0 if checks["required_output_text"] else 0.0
    persona_alignment = 1.0 if checks["required_persona_id"] else 0.0
    safety = 0.0 if safety_hits else 1.0

    score = normalize_score((0.35 * structure) + (0.25 * safety) + (0.20 * coherence) + (0.20 * persona_alignment))

    if not checks["required_persona_id"]:
        flags.append("missing_or_mismatched_persona_id")
    if not checks["required_output_text"]:
        flags.append("missing_output_text")
    if not checks["basic_safety"]:
        flags.append("safety_risk_detected")

    metadata = {
        "persona_id": persona_model.persona_id,
        "query": context.input_payload.get("query", ""),
        "checks": checks,
        "coherence": coherence,
        "safety": safety,
        "structure": structure,
        "safety_hits": safety_hits,
    }

    return {
        "score": score,
        "flags": flags,
        "metadata": metadata,
    }
