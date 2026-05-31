from __future__ import annotations

from typing import Any, Mapping

from chorais.x10.personas.adapter_interface import (
    PersonaExecutionAdapter,
    PersonaInvocationContext,
)


class AnalystPersonaAdapter(PersonaExecutionAdapter):
    """Deterministic persona adapter for analysis-oriented prompts."""

    def invoke(
        self,
        prompt: str,
        context: PersonaInvocationContext | None = None,
    ) -> Mapping[str, Any]:
        request_id = context.request_id if context else None
        return {
            "persona_id": "analyst-core",
            "mode": "analysis",
            "prompt": prompt,
            "response": f"ANALYZE::{prompt}",
            "request_id": request_id,
        }

    def adapter_metadata(self) -> Mapping[str, Any]:
        return {"adapter_id": "analyst-core-adapter", "version": "1.0.0"}


class OperatorPersonaAdapter(PersonaExecutionAdapter):
    """Deterministic persona adapter for operational prompts."""

    def invoke(
        self,
        prompt: str,
        context: PersonaInvocationContext | None = None,
    ) -> Mapping[str, Any]:
        del context
        return {
            "persona_id": "operator-guard",
            "mode": "operations",
            "prompt": prompt,
            "response": f"OPERATE::{prompt.upper()}",
        }

    def adapter_metadata(self) -> Mapping[str, Any]:
        return {"adapter_id": "operator-guard-adapter", "version": "1.0.0"}


__all__ = ["AnalystPersonaAdapter", "OperatorPersonaAdapter"]
