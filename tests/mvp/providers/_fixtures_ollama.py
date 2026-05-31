from __future__ import annotations

from typing import Any


def ollama_llm_success_transport(payload: dict[str, Any]) -> dict[str, Any]:
    prompt = str(payload.get("prompt", ""))
    return {
        "model": str(payload.get("model", "llama3.2")),
        "response": f"ollama:{prompt}",
        "done": True,
    }


def ollama_llm_failure_transport(payload: dict[str, Any]) -> dict[str, Any]:
    del payload
    return {"error": "ollama llm fixture failure"}


def ollama_embeddings_success_transport(payload: dict[str, Any]) -> dict[str, Any]:
    prompt = str(payload.get("prompt", ""))
    return {
        "model": str(payload.get("model", "nomic-embed-text")),
        "embedding": [float(len(prompt)), 0.75, 0.125],
    }


def ollama_embeddings_failure_transport(payload: dict[str, Any]) -> dict[str, Any]:
    del payload
    return {"error": "ollama embeddings fixture failure"}
