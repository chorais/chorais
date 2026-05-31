from __future__ import annotations

from typing import Any


def lmstudio_llm_success_transport(payload: dict[str, Any]) -> dict[str, Any]:
    text = str(payload.get("messages", [{}])[0].get("content", ""))
    return {
        "id": "chatcmpl-fixture-lmstudio-001",
        "model": str(payload.get("model", "lmstudio-community/Meta-Llama-3.1-8B-Instruct-GGUF")),
        "choices": [{"message": {"role": "assistant", "content": f"lmstudio:{text}"}}],
        "usage": {"prompt_tokens": 3, "completion_tokens": 6},
    }


def lmstudio_llm_failure_transport(payload: dict[str, Any]) -> dict[str, Any]:
    del payload
    return {"error": "lmstudio llm fixture failure"}
