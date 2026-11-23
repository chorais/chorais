from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chord.ir.types import (
    ClusterEffectiveIR,
    ClusterIR,
    ListIR,
    PersonaEffectiveIR,
    PersonaIR,
    StringIR,
    ValueIR,
)
from chorais.runtime.errors import (
    ClusterArbitrationError,
    ClusterExecutionError,
    ClusterRoutingError,
    context_snapshot_from_context,
)
from chorais.runtime.persona_executor import (
    PersonaExecutionError,
    PersonaExecutor,
    PersonaResult,
    PersonaSafetyError,
)


@dataclass(slots=True)
class ClusterResult:
    output: str
    persona_results: dict[str, PersonaResult]
    arbitration_metadata: dict
    safety_violations: list
    logs: list[str]


class ClusterExecutor:
    """Orchestrates multi-persona cluster execution with default broadcast routing."""

    def __init__(self, persona_executor: PersonaExecutor) -> None:
        self._persona_executor = persona_executor

    def execute(
        self,
        cluster_ir: ClusterIR | ClusterEffectiveIR,
        input_data: Any,
        context: Any,
    ) -> ClusterResult:
        logs: list[str] = []
        safety_violations: list[str] = []

        self._initialize_context(cluster_ir, context, logs)
        routed_personas = self._route_personas(cluster_ir, context)
        if not routed_personas:
            raise ClusterRoutingError(
                "Cluster routing resolved zero personas",
                context_snapshot=context_snapshot_from_context(context),
            )
        self._emit_log(context, logs, f"cluster.routing.broadcast count={len(routed_personas)}")

        persona_results: dict[str, PersonaResult] = {}
        persona_errors: dict[str, Exception] = {}

        # Deterministic execution order by persona identity.
        for persona_key in sorted(routed_personas.keys()):
            persona_ir = routed_personas[persona_key]
            self._emit_log(context, logs, f"cluster.persona.execute.start persona={persona_key}")
            try:
                result = self._persona_executor.execute(persona_ir, input_data, context)
                persona_results[persona_key] = result
                if result.safety_violations:
                    safety_violations.extend(result.safety_violations)
                self._emit_log(context, logs, f"cluster.persona.execute.ok persona={persona_key}")
            except PersonaSafetyError as exc:
                safety_violations.extend(exc.violations)
                persona_errors[persona_key] = exc
                self._emit_log(context, logs, f"cluster.persona.execute.safety_error persona={persona_key}")
            except PersonaExecutionError as exc:
                persona_errors[persona_key] = exc
                self._emit_log(context, logs, f"cluster.persona.execute.error persona={persona_key}")

        selected_key, selected_output = self._arbitrate(persona_results)
        arbitration_metadata = {
            # Honest label (ALPHA-DEMO:2 Priority 4): the default host
            # arbitration is first non-empty output in sorted persona order —
            # not consensus and not "first success". Consensus-into-
            # arbitration wiring is forbidden without its own discipline
            # (O-R10), so the label is corrected rather than the strategy
            # upgraded.
            "strategy": "first_non_empty",
            "selected_persona": selected_key,
            "attempted_personas": sorted(routed_personas.keys()),
            "successful_personas": sorted(persona_results.keys()),
            "failed_personas": sorted(persona_errors.keys()),
        }

        self._emit_log(context, logs, f"cluster.arbitration.selected persona={selected_key}")

        return ClusterResult(
            output=selected_output,
            persona_results=persona_results,
            arbitration_metadata=arbitration_metadata,
            safety_violations=safety_violations,
            logs=logs,
        )

    def _initialize_context(
        self,
        cluster_ir: ClusterIR | ClusterEffectiveIR,
        context: Any,
        logs: list[str],
    ) -> None:
        metadata = self._ensure_metadata(context)
        metadata["cluster"] = {
            "name": cluster_ir.name,
            "version": cluster_ir.version,
            "profile": getattr(cluster_ir, "profile", None),
        }
        metadata.setdefault("runtime", {})
        self._emit_log(context, logs, "cluster.context.initialized")

    def _route_personas(
        self,
        cluster_ir: ClusterIR | ClusterEffectiveIR,
        context: Any,
    ) -> dict[str, PersonaIR | PersonaEffectiveIR]:
        routed = self._context_persona_bindings(context)
        if routed:
            return routed

        persona_refs = self._extract_persona_refs(cluster_ir)
        if not persona_refs:
            return {}

        routed_from_registry: dict[str, PersonaIR] = {}
        hub = getattr(self._persona_executor, "registry_hub", None)
        registry = getattr(hub, "personas", None) if hub is not None else None
        if registry is None:
            raise ClusterRoutingError(
                "Persona executor does not expose persona registry",
                context_snapshot=context_snapshot_from_context(context),
            )

        for name, version in persona_refs:
            key = f"{name}@{version}"
            try:
                payload = registry.get(key)
            except Exception as exc:
                raise ClusterRoutingError(
                    f"Failed to resolve routed persona {name}@{version}: {exc}",
                    context_snapshot=context_snapshot_from_context(context),
                    underlying=exc,
                ) from exc

            routed_from_registry[key] = PersonaIR(
                name=name,
                version=version,
                cognition={},
                config=self._payload_to_persona_config(payload, registry, key),
                profile="major",
            )

        return routed_from_registry

    def _extract_persona_refs(self, cluster_ir: ClusterIR | ClusterEffectiveIR) -> list[tuple[str, str]]:
        fields: dict[str, ValueIR]
        if isinstance(cluster_ir, ClusterEffectiveIR):
            fields = cluster_ir.fields
        else:
            fields = {}
            fields.update(cluster_ir.cognition)
            fields.update(cluster_ir.config)

        personas_value = fields.get("personas")
        refs: list[tuple[str, str]] = []
        if isinstance(personas_value, ListIR):
            for item in personas_value.items:
                if isinstance(item, StringIR):
                    refs.append(self._parse_persona_ref(item.value))
            return refs

        entry_key = fields.get("key")
        entry_value = fields.get("value")
        if isinstance(entry_key, StringIR) and entry_key.value == "personas" and isinstance(entry_value, StringIR):
            refs.append(self._parse_persona_ref(entry_value.value))

        return refs

    def _parse_persona_ref(self, ref: str) -> tuple[str, str]:
        if "@" not in ref:
            raise ClusterRoutingError(
                f"Invalid persona reference '{ref}'; expected Name@Version",
            )
        name, version = ref.split("@", 1)
        if not name or not version:
            raise ClusterRoutingError(
                f"Invalid persona reference '{ref}'; expected Name@Version",
            )
        return name, version

    def _payload_to_persona_config(
        self,
        payload: dict[str, Any],
        registry: Any,
        key: str,
    ) -> dict[str, ValueIR]:
        config: dict[str, ValueIR] = {}
        mapping = None
        resolver = getattr(registry, "resolve_provider_mapping", None)
        if callable(resolver):
            mapping = resolver(key)

        provider = getattr(mapping, "provider", None)
        model = getattr(mapping, "model", None)

        values = {
            "provider": provider if isinstance(provider, str) else payload.get("provider"),
            "model": model if isinstance(model, str) else payload.get("model"),
        }
        for field, value in values.items():
            if isinstance(value, str):
                config[field] = StringIR(value)
        return config

    def _context_persona_bindings(self, context: Any) -> dict[str, PersonaIR | PersonaEffectiveIR]:
        metadata = self._ensure_metadata(context)
        persona_irs = metadata.get("persona_irs")
        if not isinstance(persona_irs, dict):
            return {}

        routed: dict[str, PersonaIR | PersonaEffectiveIR] = {}
        for key, value in persona_irs.items():
            if isinstance(key, str) and isinstance(value, (PersonaIR, PersonaEffectiveIR)):
                routed[key] = value

        return routed

    def _arbitrate(self, persona_results: dict[str, PersonaResult]) -> tuple[str, str]:
        if not persona_results:
            raise ClusterArbitrationError(
                "No successful persona outputs available for arbitration",
            )

        for persona_key in sorted(persona_results.keys()):
            result = persona_results[persona_key]
            if result.output:
                return persona_key, result.output

        raise ClusterArbitrationError("Arbitration found no non-empty persona output")

    def _ensure_metadata(self, context: Any) -> dict[str, Any]:
        if isinstance(context, dict):
            metadata = context.setdefault("metadata", {})
            if isinstance(metadata, dict):
                return metadata
            raise ClusterExecutionError(
                "Execution context metadata must be a dictionary",
                context_snapshot=context_snapshot_from_context(context),
            )

        metadata = getattr(context, "metadata", None)
        if metadata is None:
            setattr(context, "metadata", {})
            metadata = getattr(context, "metadata")

        if not isinstance(metadata, dict):
            raise ClusterExecutionError(
                "Execution context metadata must be a dictionary",
                context_snapshot=context_snapshot_from_context(context),
            )
        return metadata

    def _emit_log(self, context: Any, logs: list[str], message: str) -> None:
        logs.append(message)
        log_func = getattr(context, "log", None)
        if callable(log_func):
            log_func(level="INFO", message=message, source="ClusterExecutor", category="cluster")


__all__ = [
    "ClusterArbitrationError",
    "ClusterExecutionError",
    "ClusterExecutor",
    "ClusterResult",
    "ClusterRoutingError",
]
