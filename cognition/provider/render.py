from __future__ import annotations

import json
from typing import Any, Mapping


def render_text_prompt(prompt: Mapping[str, Any]) -> str:
    persona = prompt.get("persona", {})
    query = prompt.get("query", "")
    behaviour = prompt.get("behaviour_state", {})
    context = prompt.get("context", {})

    persona_json = json.dumps(
        {
            "persona": persona,
            "behaviour_state": behaviour,
            "context": context,
        },
        sort_keys=True,
        indent=2,
        ensure_ascii=True,
    )

    return (
        "SYSTEM:\n"
        "You are the persona described below. Use this configuration to shape your reasoning, "
        "but do not describe the configuration itself.\n\n"
        f"{persona_json}\n\n"
        "USER:\n"
        f"{query}\n\n"
        "ASSISTANT:\n"
    )


def _canonicalize(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(k): _canonicalize(value[k]) for k in sorted(value.keys(), key=str)}
    if isinstance(value, list):
        return [_canonicalize(v) for v in value]
    if isinstance(value, tuple):
        return [_canonicalize(v) for v in value]
    return value
