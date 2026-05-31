"""Orchestrator finalization layer for user-facing response assembly (X.4.8.5)."""

from __future__ import annotations

from typing import Any, Mapping

from chorais.execution.orchestrator.clock import Clock, SystemClock
from chorais.orchestrator.models import OrchestratorDecision, OrchestratorStageResult
from chorais.providers.models import ProviderResponse


class OrchestratorFinalizationRuntime:
    """Single source of final orchestrator output assembly semantics."""

    __slots__ = ("clock",)

    def __init__(self, clock: Clock | None = None) -> None:
        # Clock dependency is injected for consistent runtime construction,
        # even though finalization currently only serializes decision timestamps.
        self.clock = clock if clock is not None else SystemClock()

    def finalize(self, context: Any, decision: OrchestratorDecision) -> str | Mapping[str, Any]:
        """Assemble final response in text-only or structured mode."""
        primary_output = self.extract_primary_output(decision)
        payload = self.build_response_payload(context, decision, primary_output)

        orchestrator_meta = self._orchestrator_metadata(context)
        if orchestrator_meta is not None:
            orchestrator_meta["final"] = {
                "allowed": decision.is_allowed,
                "output_present": primary_output is not None,
                "blocked_at_stage": payload.get("blocked_at_stage"),
                "error_summary": payload.get("error_summary"),
                "timestamp": decision.timestamp.isoformat(),
            }

        mode = self._response_mode(context)
        if mode == "text":
            if isinstance(primary_output, str):
                return primary_output
            blocked = payload.get("blocked_at_stage")
            error_summary = payload.get("error_summary")
            if isinstance(error_summary, Mapping):
                message = error_summary.get("message")
                if isinstance(message, str) and message:
                    if isinstance(blocked, str) and blocked:
                        return f"Request blocked at {blocked}: {message}"
                    return f"Request blocked: {message}"
            return "Request blocked by orchestrator policy"

        return payload

    def extract_primary_output(self, decision: OrchestratorDecision) -> str | None:
        """Deterministically extract primary output from successful terminal stages."""
        if not isinstance(decision, OrchestratorDecision):
            return None
        if not decision.is_allowed:
            return None

        # 1) Last successful finalize stage output.
        for result in reversed(decision.stage_results):
            if result.stage.stage_type == "finalize" and result.is_success:
                if isinstance(result.output, str):
                    return result.output

        # 2) Last successful provider output.
        for result in reversed(decision.stage_results):
            if result.stage.stage_type != "provider" or not result.is_success:
                continue
            output = result.output
            if isinstance(output, ProviderResponse):
                return output.output_text
            if isinstance(output, str):
                return output
            maybe_text = getattr(output, "output_text", None)
            if isinstance(maybe_text, str):
                return maybe_text
            maybe_output = getattr(output, "output", None)
            if isinstance(maybe_output, str):
                return maybe_output
            if isinstance(output, Mapping):
                mapped = output.get("output_text")
                if isinstance(mapped, str):
                    return mapped

        # 3) Memory-backed final content.
        for result in reversed(decision.stage_results):
            if result.stage.stage_type != "memory" or not result.is_success:
                continue
            content = self._memory_content(result)
            if isinstance(content, str):
                return content

        return None

    def build_response_payload(
        self,
        context: Any,
        decision: OrchestratorDecision,
        primary_output: str | None,
    ) -> Mapping[str, Any]:
        """Build deterministic, serializable structured response payload."""
        allow_internal = self._allow_internal_details(context)
        blocked_at_stage = self._blocked_stage(decision)
        error_summary = self._error_summary(decision)

        stages: list[dict[str, Any]] = []
        errors: list[dict[str, Any]] = []
        for result in decision.stage_results:
            stages.append(
                {
                    "name": result.stage.name,
                    "type": result.stage.stage_type,
                    "order": result.stage.order,
                    "success": result.is_success,
                    "output_present": result.output is not None,
                    "error_count": len(result.errors),
                    "timestamp": result.timestamp.isoformat(),
                }
            )
            for err in result.errors:
                item: dict[str, Any] = {
                    "type": err.error_type,
                    "message": err.message,
                    "stage": err.stage,
                    "timestamp": err.timestamp.isoformat(),
                }
                if allow_internal:
                    item["metadata"] = self._sanitize(err.metadata)
                errors.append(item)

        payload: dict[str, Any] = {
            "allowed": decision.is_allowed,
            "output": primary_output,
            "persona_transition": decision.persona_transition,
            "cluster_transition": decision.cluster_transition,
            "persona": decision.persona_transition,
            "cluster": decision.cluster_transition,
            "blocked_at_stage": blocked_at_stage,
            "error_summary": error_summary,
            "stages": stages,
            "errors": errors,
            "metadata": {
                "scena": self._resolve_scena_name(context, decision),
                "timestamp": decision.timestamp.isoformat(),
                "governance": {
                    "stage_count": len(stages),
                    "error_count": len(errors),
                },
            },
        }
        return payload

    def _memory_content(self, result: OrchestratorStageResult) -> str | None:
        output = result.output
        if output is None:
            return None
        text = getattr(output, "text", None)
        if isinstance(text, str):
            return text
        if isinstance(output, Mapping):
            mapped = output.get("content")
            if isinstance(mapped, str):
                return mapped
            mapped = output.get("text")
            if isinstance(mapped, str):
                return mapped
        results = getattr(output, "results", None)
        if isinstance(results, tuple) and results:
            top = results[0]
            entry = getattr(top, "entry", None)
            entry_text = getattr(entry, "text", None)
            if isinstance(entry_text, str):
                return entry_text
        return None

    def _blocked_stage(self, decision: OrchestratorDecision) -> str | None:
        blocked = decision.metadata.get("blocked_at_stage")
        if isinstance(blocked, str) and blocked:
            return blocked
        for result in decision.stage_results:
            if not result.is_success:
                return result.stage.name
        return None

    def _error_summary(self, decision: OrchestratorDecision) -> Mapping[str, Any] | None:
        summary = decision.metadata.get("error_summary")
        if isinstance(summary, Mapping):
            return self._sanitize(summary)
        for result in decision.stage_results:
            if result.errors:
                first = result.errors[0]
                return {
                    "stage": result.stage.name,
                    "type": first.error_type,
                    "message": first.message,
                }
        return None

    def _response_mode(self, context: Any) -> str:
        scena_context = getattr(context, "scena_context", None)
        mode = getattr(scena_context, "orchestrator_response_mode", None)
        if isinstance(mode, str) and mode.lower() in {"text", "structured"}:
            return mode.lower()

        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, Mapping):
            orchestrator = metadata.get("orchestrator")
            if isinstance(orchestrator, Mapping):
                mode = orchestrator.get("response_mode")
                if isinstance(mode, str) and mode.lower() in {"text", "structured"}:
                    return mode.lower()
        return "structured"

    def _allow_internal_details(self, context: Any) -> bool:
        scena_context = getattr(context, "scena_context", None)
        raw = getattr(scena_context, "orchestrator_expose_internal", None)
        if isinstance(raw, bool):
            return raw

        metadata = getattr(context, "metadata", None)
        if isinstance(metadata, Mapping):
            orchestrator = metadata.get("orchestrator")
            if isinstance(orchestrator, Mapping):
                raw = orchestrator.get("expose_internal")
                if isinstance(raw, bool):
                    return raw
        return False

    def _orchestrator_metadata(self, context: Any) -> dict[str, Any] | None:
        metadata = getattr(context, "metadata", None)
        if not isinstance(metadata, dict):
            return None
        orchestrator = metadata.setdefault("orchestrator", {})
        if not isinstance(orchestrator, dict):
            orchestrator = {}
            metadata["orchestrator"] = orchestrator
        return orchestrator

    def _resolve_scena_name(self, context: Any, decision: OrchestratorDecision) -> str | None:
        scena = decision.metadata.get("scena_name")
        if isinstance(scena, str) and scena:
            return scena

        scena_context = getattr(context, "scena_context", None)
        resources_ir = getattr(scena_context, "resources_effective_ir", None)
        name = getattr(resources_ir, "name", None)
        if isinstance(name, str) and name:
            return name
        return None

    def _sanitize(self, value: Any) -> Any:
        if value is None or isinstance(value, (str, int, float, bool)):
            return value
        if isinstance(value, Mapping):
            out: dict[str, Any] = {}
            for key in sorted(value.keys()):
                if isinstance(key, str):
                    out[key] = self._sanitize(value[key])
            return out
        if isinstance(value, (list, tuple)):
            return [self._sanitize(item) for item in value]
        if hasattr(value, "to_dict") and callable(value.to_dict):
            try:
                return self._sanitize(value.to_dict())
            except Exception:
                return str(value)
        return str(value)


__all__ = ["OrchestratorFinalizationRuntime"]
