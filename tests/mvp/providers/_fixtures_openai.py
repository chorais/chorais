from __future__ import annotations

from typing import Any


def openai_llm_success_transport(payload: dict[str, Any]) -> dict[str, Any]:
    text = str(payload.get("messages", [{}])[0].get("content", ""))
    model = str(payload.get("model", "gpt-4o-mini"))
    return {
        "id": "chatcmpl-fixture-openai-001",
        "model": model,
        "choices": [{"message": {"role": "assistant", "content": f"openai:{text}"}}],
        "usage": {"prompt_tokens": 3, "completion_tokens": 5},
    }


def openai_llm_failure_transport(payload: dict[str, Any]) -> dict[str, Any]:
    del payload
    return {"error": "openai llm fixture failure"}


def openai_embeddings_success_transport(payload: dict[str, Any]) -> dict[str, Any]:
    text = str(payload.get("input", ""))
    vec = [float(len(text)), 0.25, 0.5]
    return {
        "object": "list",
        "data": [{"index": 0, "embedding": vec}],
        "model": str(payload.get("model", "text-embedding-3-small")),
        "usage": {"prompt_tokens": 2, "total_tokens": 2},
    }


def openai_embeddings_failure_transport(payload: dict[str, Any]) -> dict[str, Any]:
    del payload
    return {"error": "openai embeddings fixture failure"}
