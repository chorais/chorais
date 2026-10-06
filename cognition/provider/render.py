from __future__ import annotations

import json
from typing import Any, Mapping


def render_text_prompt(prompt: Mapping[str, Any]) -> str:
    """Project the built prompt into the provider-facing text.

    M.5.4.A-2 (materialisation maturation): the renderer projects the
    builder's realised cognition state, not only the declared specification:

    - PERSONA SPECIFICATION: the declared persona cognition plus non-IO
      config, verbatim; the declared IO surfaces are represented exactly
      once by the derived IO CONTRACT below — their verbatim duplicates no
      longer re-carried in the specification (M.5.4.D-1, F-8 dedup).
    - REALISED EXECUTION STATE: the computed pre-execution state — evaluated
      behaviour (declared active_modes vs engine-evaluated triggered_modes),
      effective weights, the allocated memory snapshot, and — when declared
      dynamic rules actually executed (M.5.4.D-2) — the engine-evaluated
      dynamic-rule trace, and — when engine-derived context produced a
      classification/score (M.5.4.D-4) — the derived-context carriage view
      (Area: cognition realisation of derived intent/risk surfaces).
    - IO CONTRACT: the builder-derived expression contract from the persona's
      declared io_schema/io_multiplicity/metadata_requirements surfaces
      (Areas D/E/F/G). Advisory conformance framing only (C-2 ruling).
    - TASK CONTEXT: cognition-relevant execution context only —
      infrastructure surfaces (execution_id, request_id, routing metadata)
      remain in the request artefact metadata and are excluded from the
      prompt body (Area C, AC-A2-6).

    Fixed anchors are preserved (M-S8): ``SYSTEM:`` scaffold, ``USER:`` section
    carrying the canonical query verbatim and nothing else (DR-S6-5), and
    ``ASSISTANT:``. Sections derived from absent builder keys are omitted;
    minimal prompt dicts render as before.
    """
    sections: list[str] = []

    persona = prompt.get("persona") or {}
    if persona:
        sections.append(
            "PERSONA SPECIFICATION:\n" + _json_block({"persona": persona})
        )

    realisation = _realisation_json(prompt)
    if realisation is not None:
        # M.5.4.D-6: the trigger_activation narration is conditional — added
        # only when the realised payload actually carries an activation echo
        # (firing pairs). Non-firing prompts keep the pre-D-6 narration and
        # payload byte-for-byte (AC-VA-2 delta confinement).
        narration = (
            "REALISED EXECUTION STATE:\n"
            "behaviour_state.active_modes are the persona's declared modes; "
            "behaviour_state.triggered_modes are the modes the behaviour "
            "engine evaluated as triggered for this execution."
        )
        if prompt.get("trigger_activation"):
            narration += (
                " trigger_activation records the context-derived triggers "
                "the engine evaluated as activated for this execution; "
                "listed action directives are record-only."
            )
        sections.append(narration + "\n" + realisation)

    io_contract = prompt.get("io_contract")
    if io_contract:
        sections.append(
            "IO CONTRACT:\n"
            "The declared IO contract describes the persona's expected input "
            "shape and response expectations. Response conformance is "
            "advisory: shape responses towards the declared output fields "
            "where the task allows; conformance is annotated, not "
            "deterministically enforced.\n"
            + _json_block(io_contract)
        )

    task_context = _task_context_json(prompt)
    if task_context is not None:
        sections.append("TASK CONTEXT:\n" + task_context)

    rendered = (
        "SYSTEM:\n"
        "You are the persona described below. Use this configuration to shape your reasoning, "
        "but do not describe the configuration itself.\n"
    )
    if sections:
        rendered += "\n" + "\n\n".join(sections) + "\n"
    rendered += f"\nUSER:\n{prompt.get('query', '')}\n\nASSISTANT:\n"
    return rendered


def _json_block(value: Any) -> str:
    return json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True)


def _realisation_json(prompt: Mapping[str, Any]) -> str | None:
    """Realised pre-execution state: evaluated behaviour, effective weights,
    allocated memory (Areas A/B), the engine-evaluated dynamic-rule trace
    when declared rules executed (M.5.4.D-2), the engine-derived context
    carriage view when derivation surfaced a result (M.5.4.D-4), and the
    engine-evaluated Family-A trigger-activation echo when a trigger fired
    (M.5.4.D-6, config-gated). Omitted when none are present."""
    payload: dict[str, Any] = {}
    behaviour_state = prompt.get("behaviour_state")
    if behaviour_state:
        payload["behaviour_state"] = behaviour_state
    effective_weights = prompt.get("weights")
    if effective_weights:
        payload["effective_weights"] = effective_weights
    memory_snapshot = prompt.get("memory_snapshot")
    if memory_snapshot:
        payload["memory_snapshot"] = memory_snapshot
    dynamic_rule_trace = prompt.get("dynamic_rule_trace")
    if dynamic_rule_trace:
        payload["dynamic_rule_trace"] = dynamic_rule_trace
    derived_context = prompt.get("derived_context")
    if derived_context:
        payload["derived_context"] = derived_context
    trigger_activation = prompt.get("trigger_activation")
    if trigger_activation:
        payload["trigger_activation"] = trigger_activation
    if not payload:
        return None
    return _json_block(payload)


def _task_context_json(prompt: Mapping[str, Any]) -> str | None:
    """Cognition-relevant task context only (Area C). Infrastructure surfaces
    (execution_id, request_id, routing_metadata) are never projected; the
    canonical query is the USER section and is not duplicated here."""
    context = prompt.get("context")
    if not isinstance(context, Mapping):
        return None
    payload: dict[str, Any] = {}
    for key in ("input_payload", "risk_level", "cluster_type"):
        if key in context and context[key] is not None:
            payload[key] = context[key]
    if not payload:
        return None
    return _json_block(payload)


def _canonicalize(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(k): _canonicalize(value[k]) for k in sorted(value.keys(), key=str)}
    if isinstance(value, list):
        return [_canonicalize(v) for v in value]
    if isinstance(value, tuple):
        return [_canonicalize(v) for v in value]
    return value