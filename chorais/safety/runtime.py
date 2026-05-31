from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chord.ir.types import (
    BooleanIR,
    ListIR,
    MapIR,
    NumberIR,
    PersonaEffectiveIR,
    PersonaIR,
    StringIR,
    ValueIR,
)


@dataclass(slots=True)
class SafetyRuleSet:
    enabled: bool
    forbidden_input_terms: list[str]
    forbidden_output_terms: list[str]


class SafetyViolationError(RuntimeError):
    """Raised when safety policy rejects input or output."""

    def __init__(self, stage: str, violations: list[str]):
        self.stage = stage
        self.violations = violations
        super().__init__(f"Safety {stage} check failed: {', '.join(violations)}")


def safety_pre_check(input_data: Any, persona_ir: PersonaIR | PersonaEffectiveIR, context: Any) -> None:
    rules = _resolve_rules(persona_ir, context)
    if not rules.enabled:
        return

    haystack = _to_text(input_data).lower()
    violations = [term for term in rules.forbidden_input_terms if term.lower() in haystack]
    if violations:
        _record_violation(context, "pre_execution", violations)
        raise SafetyViolationError(stage="pre_execution", violations=violations)

    pipeline = _resolve_safety_pipeline(context)
    if pipeline is not None:
        pipeline.check_input(input_data, context)


def safety_post_check(output_data: Any, persona_ir: PersonaIR | PersonaEffectiveIR, context: Any) -> None:
    rules = _resolve_rules(persona_ir, context)
    if not rules.enabled:
        return

    haystack = _to_text(output_data).lower()
    violations = [term for term in rules.forbidden_output_terms if term.lower() in haystack]
    if violations:
        _record_violation(context, "post_execution", violations)
        raise SafetyViolationError(stage="post_execution", violations=violations)

    pipeline = _resolve_safety_pipeline(context)
    if pipeline is not None:
        pipeline.check_output(output_data, context)


def _resolve_rules(persona_ir: PersonaIR | PersonaEffectiveIR, context: Any) -> SafetyRuleSet:
    defaults = _default_rules(context)
    persona_rules = _persona_rules(persona_ir)
    expansion_rules = _expansion_rules(context)

    enabled = bool(
        expansion_rules.get(
            "enabled",
            persona_rules.get("enabled", defaults.get("enabled", True)),
        )
    )

    forbidden_input_terms = _merge_terms(
        defaults.get("forbidden_input_terms", []),
        persona_rules.get("forbidden_input_terms", []),
        expansion_rules.get("forbidden_input_terms", []),
    )
    forbidden_output_terms = _merge_terms(
        defaults.get("forbidden_output_terms", []),
        persona_rules.get("forbidden_output_terms", []),
        expansion_rules.get("forbidden_output_terms", []),
    )

    return SafetyRuleSet(
        enabled=enabled,
        forbidden_input_terms=forbidden_input_terms,
        forbidden_output_terms=forbidden_output_terms,
    )


def _default_rules(context: Any) -> dict[str, Any]:
    safety_state = _ensure_dict_state(context, "safety_state")
    defaults = safety_state.get("defaults")
    if isinstance(defaults, dict):
        return defaults
    return {
        "enabled": True,
        "forbidden_input_terms": [],
        "forbidden_output_terms": [],
    }


def _persona_rules(persona_ir: PersonaIR | PersonaEffectiveIR) -> dict[str, Any]:
    fields = _persona_fields(persona_ir)

    rules: dict[str, Any] = {}
    safety_value = fields.get("safety")
    if isinstance(safety_value, MapIR):
        converted = _value_ir_to_python(safety_value)
        if isinstance(converted, dict):
            rules.update(converted)

    for key in (
        "enabled",
        "forbidden_input_terms",
        "forbidden_output_terms",
    ):
        prefixed = f"safety_{key}"
        value = fields.get(prefixed)
        if value is not None:
            rules[key] = _value_ir_to_python(value)

    return rules


def _expansion_rules(context: Any) -> dict[str, Any]:
    metadata = _metadata(context)
    expansions = metadata.get("expansions")
    if not isinstance(expansions, list):
        return {}

    merged: dict[str, Any] = {}
    for item in expansions:
        if not isinstance(item, dict):
            continue

        safety_value = item.get("safety")
        if isinstance(safety_value, dict):
            merged.update(safety_value)

        for key in (
            "enabled",
            "forbidden_input_terms",
            "forbidden_output_terms",
        ):
            prefixed = f"safety_{key}"
            if prefixed in item:
                merged[key] = item[prefixed]

    return merged


def _record_violation(context: Any, stage: str, violations: list[str]) -> None:
    safety_state = _ensure_dict_state(context, "safety_state")
    safety_state.setdefault("violations", []).append({"stage": stage, "violations": list(violations)})

    log_func = getattr(context, "log", None)
    if callable(log_func):
        log_func(
            level="WARNING",
            message=f"safety.{stage}.violations {violations}",
            source="SafetyHooks",
            category="safety",
        )


def _resolve_safety_pipeline(context: Any) -> Any:
    registry_hub = getattr(context, "registry_hub", None)
    if registry_hub is None:
        return None

    safety_context = getattr(context, "safety_context", None)
    if not isinstance(safety_context, dict):
        return None

    pipeline_name = safety_context.get("pipeline")
    if not isinstance(pipeline_name, str) or not pipeline_name:
        return None

    return registry_hub.get_safety_pipeline(pipeline_name)


def _persona_fields(persona_ir: PersonaIR | PersonaEffectiveIR) -> dict[str, ValueIR]:
    if isinstance(persona_ir, PersonaEffectiveIR):
        return persona_ir.fields
    combined: dict[str, ValueIR] = {}
    combined.update(persona_ir.cognition)
    combined.update(persona_ir.config)
    return combined


def _merge_terms(*sources: Any) -> list[str]:
    terms: list[str] = []
    for source in sources:
        if isinstance(source, list):
            for item in source:
                if isinstance(item, str) and item not in terms:
                    terms.append(item)
    return terms


def _to_text(value: Any) -> str:
    if isinstance(value, str):
        return value
    if isinstance(value, dict):
        return " ".join(_to_text(v) for v in value.values())
    if isinstance(value, list):
        return " ".join(_to_text(v) for v in value)
    if value is None:
        return ""
    return str(value)


def _metadata(context: Any) -> dict[str, Any]:
    if isinstance(context, dict):
        metadata = context.setdefault("metadata", {})
        if isinstance(metadata, dict):
            return metadata
        return {}

    metadata = getattr(context, "metadata", None)
    if isinstance(metadata, dict):
        return metadata
    return {}


def _ensure_dict_state(context: Any, key: str) -> dict[str, Any]:
    if isinstance(context, dict):
        value = context.setdefault(key, {})
        if isinstance(value, dict):
            return value
        context[key] = {}
        return context[key]

    value = getattr(context, key, None)
    if isinstance(value, dict):
        return value

    metadata = getattr(context, "metadata", None)
    if isinstance(metadata, dict):
        fallback_key = f"runtime_{key}"
        fallback = metadata.setdefault(fallback_key, {})
        if isinstance(fallback, dict):
            return fallback
        metadata[fallback_key] = {}
        return metadata[fallback_key]

    return {}


def _value_ir_to_python(value: ValueIR) -> Any:
    if isinstance(value, StringIR):
        return value.value
    if isinstance(value, NumberIR):
        return value.value
    if isinstance(value, BooleanIR):
        return value.value
    if isinstance(value, ListIR):
        return [_value_ir_to_python(item) for item in value.items]
    if isinstance(value, MapIR):
        return {k: _value_ir_to_python(v) for k, v in value.entries.items()}
    return str(value)


__all__ = [
    "SafetyRuleSet",
    "SafetyViolationError",
    "safety_post_check",
    "safety_pre_check",
]
