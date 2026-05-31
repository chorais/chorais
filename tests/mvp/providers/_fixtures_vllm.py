from __future__ import annotations

from typing import Any


def vllm_llm_success_transport(payload: dict[str, Any]) -> dict[str, Any]:
    text = str(payload.get("messages", [{}])[0].get("content", ""))
    return {
        "id": "chatcmpl-fixture-vllm-001",
        "model": str(payload.get("model", "meta-llama/Llama-3.1-8B-Instruct")),
        "choices": [{"message": {"role": "assistant", "content": f"vllm:{text}"}}],
        "usage": {"prompt_tokens": 4, "completion_tokens": 4},
    }


def vllm_llm_failure_transport(payload: dict[str, Any]) -> dict[str, Any]:
    del payload
    return {"error": "vllm llm fixture failure"}
