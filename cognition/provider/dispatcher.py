from __future__ import annotations

import os
from typing import Any, Mapping

from cognition.provider.azure import AzureClient
from cognition.provider.base import LLMClient
from cognition.provider.claude import ClaudeClient
from cognition.provider.gemini import GeminiClient
from cognition.provider.local import LocalClient
from cognition.provider.ollama import OllamaClient
from cognition.provider.openai import OpenAIClient
from cognition.provider.vllm import VllmClient


def resolve_provider_name(
    cli_provider: str | None,
    config: Mapping[str, Any] | None = None,
) -> str:
    if cli_provider:
        return cli_provider.strip().lower()

    env_provider = os.getenv("COGNITION_LLM_PROVIDER", "").strip().lower()
    if env_provider:
        return env_provider

    if config and isinstance(config.get("provider"), str):
        return str(config["provider"]).strip().lower()

    return "local"


def get_llm_client(provider_name: str) -> LLMClient:
    name = provider_name.strip().lower()

    if name == "openai":
        return OpenAIClient(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        )
    if name == "azure":
        return AzureClient(
            endpoint=os.getenv("AZURE_OPENAI_ENDPOINT", ""),
            deployment=os.getenv("AZURE_OPENAI_DEPLOYMENT", ""),
            api_version=os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview"),
        )
    if name == "gemini":
        return GeminiClient(
            model=os.getenv("GEMINI_MODEL", "gemini-1.5-flash"),
        )
    if name == "claude":
        return ClaudeClient(
            model=os.getenv("ANTHROPIC_MODEL", "claude-3-5-haiku-latest"),
        )
    if name == "local":
        return LocalClient(
            model_name=os.getenv("COGNITION_LOCAL_MODEL", "local-text"),
        )
    if name == "ollama":
        return OllamaClient(
            model=os.getenv("OLLAMA_MODEL", ""),
            endpoint=os.getenv("OLLAMA_ENDPOINT", "http://localhost:11434/api/generate"),
        )
    if name == "vllm":
        return VllmClient(
            model=os.getenv("VLLM_MODEL", ""),
            endpoint=os.getenv("VLLM_ENDPOINT", "http://localhost:8000/v1/completions"),
            api_key=os.getenv("VLLM_API_KEY", ""),
        )

    return LocalClient(model_name="local-text")
