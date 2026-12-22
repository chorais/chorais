from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chord.ir.types import (
    BooleanIR,
    ClusterEffectiveIR,
    ClusterIR,
    ListIR,
    MapIR,
    NullIR,
    NumberIR,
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


# W2-M1 (WS-2 Cognitive Orchestration Realisation, commission §2 M1-A):
# declared cognition/config carriage from registry payloads. Registry payloads
# are plain declarations; only JSON-able values are converted, and
# non-convertible values are skipped — never fabricated (commission AC-01).
# Consumers merge cognition then config, so config overrides cognition on
# collision; the carriage itself applies no override logic.
def _declared_payload_fields(payload: Any, key: str) -> dict[str, ValueIR]:
    """Convert a declared plain-mapping payload field into ValueIR fields."""
    if not isinstance(payload, dict):
        return {}
    declared = payload.get(key)
    if not isinstance(declared, dict):
        return {}
    fields: dict[str, ValueIR] = {}
    for field_name, value in declared.items():
        converted = _plain_value_to_value_ir(value)
        if converted is not None:
            fields[str(field_name)] = converted
    return fields


def _plain_value_to_value_ir(value: Any) -> ValueIR | None:
    """Convert a plain declaration value to ValueIR, or None when not convertible."""
    if isinstance(value, str):
        return StringIR(value)
    if isinstance(value, bool):
        return BooleanIR(value)
    if isinstance(value, (int, float)):
        return NumberIR(value)
    if value is None:
        return NullIR()
    if isinstance(value, list):
        items: list[ValueIR] = []
        for item in value:
            converted = _plain_value_to_value_ir(item)
            if converted is not None:
                items.append(converted)
        return ListIR(items)
    if isinstance(value, dict):
        entries: dict[str, ValueIR] = {}
        for entry_name, entry_value in value.items():
            converted = _plain_value_to_value_ir(entry_value)
            if converted is not None:
                entries[str(entry_name)] = converted
        return MapIR(entries)
    return None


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

            # W2-M1 M1-A: declared cognition from the registry payload is
            # carried into the routed PersonaIR (was `{}`). Provider/model
            # config carriage below is unchanged; the consumer merges config
            # over cognition, so collision semantics are preserved.
            routed_from_registry[key] = PersonaIR(
                name=name,
                version=version,
                cognition=_declared_payload_fields(payload, "cognition"),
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

        # W2-M1 M1-B: the managed cluster registry payload vocabulary declares
        # its member list under `persona_ids` (e.g. clusters/*.json). Harvest
        # that declared list additively alongside the authored `personas`
        # vocabulary — the declared key is carried verbatim, never renamed.
        # Both vocabularies contribute; routing collapses duplicates by key.
        member_ids_value = fields.get("persona_ids")
        if isinstance(member_ids_value, ListIR):
            for item in member_ids_value.items:
                if isinstance(item, StringIR):
                    refs.append(self._parse_persona_ref(item.value))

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
