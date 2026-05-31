from __future__ import annotations

from typing import Any

from .positions import prefix_at_position

_KEYWORD_ITEMS: tuple[str, ...] = (
    "profile",
    "posture",
    "assembly",
    "chorus",
    "scena",
    "stage",
    "run",
    "tool",
    "goto",
    "metadata",
)


def build_completion_items(
    source: str,
    *,
    line: int,
    character: int,
    provider_ids: tuple[str, ...],
    persona_ids: tuple[str, ...],
    template_ids: tuple[str, ...],
) -> list[dict[str, Any]]:
    """Build deterministic completion items including X.10 assets."""

    prefix = prefix_at_position(source, line, character).lower()

    items: list[dict[str, Any]] = []
    items.extend(
        {
            "label": keyword,
            "kind": 14,
            "detail": "keyword",
            "sortText": f"0-{keyword}",
        }
        for keyword in _KEYWORD_ITEMS
    )
    items.extend(
        {
            "label": item,
            "kind": 6,
            "detail": "provider (x10.1)",
            "sortText": f"1-{item}",
        }
        for item in provider_ids
    )
    items.extend(
        {
            "label": item,
            "kind": 6,
            "detail": "persona (x10.2)",
            "sortText": f"2-{item}",
        }
        for item in persona_ids
    )
    items.extend(
        {
            "label": item,
            "kind": 15,
            "detail": "scena template (x10.3)",
            "sortText": f"3-{item}",
        }
        for item in template_ids
    )

    if prefix:
        items = [item for item in items if str(item["label"]).lower().startswith(prefix)]

    items.sort(key=lambda item: (str(item["sortText"]), str(item["label"])))
    return items
