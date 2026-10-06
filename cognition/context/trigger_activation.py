"""Family-A Trigger Activation — engine-owned, deterministic, fail-closed.

M.5.4.D-6 (DP-D6-a: config-gated activation, default OFF; OPT-1). Evaluates
the declared context-derived behaviour-mode trigger family (R-D5-2) against
the accepted D-4 derived-context surfaces and emits realised-state activation
records. This module is the single activation authority for Family A:

    - high_risk     risk_score   >= declared threshold   (C-1)
    - low_risk      risk_score   <= declared threshold   (C-1)
    - user_intent   intent_class == declared value       (C-1)

Every other declared trigger type (event-driven / quality / post-execution /
unknown — R-D5-2 Family B and the D-5 out-of-scope classes) is recorded as
``cannot-evaluate`` and NEVER activates: no evaluation phase, signal layer or
quality analyser exists for it, and fabricating one is prohibited (AC-VA-6).

Binding rulings (authoritative):
    - R-D6-0  activation is observational: evaluation may produce traces,
      activation records, directive echoes and realised-state metadata; it
      may NOT alter effective weights, weight composition, reasoning path,
      output requirements, behaviour-mode availability, persona execution
      path or action execution state.
    - C-1     per-type operators exactly as ratified; no other operator
      interpretation.
    - C-3     declared modes remain always-active; a firing never suppresses
      or replaces a mode (the echo carries its own ``triggered_modes``; the
      behaviour engine is untouched).
    - C-5     fired actions are record-only directive echoes; nothing is
      dispatched, no arbiter is invoked, veto/escalate never execute.
    - G-2     fail-closed: surface outcome outside {classified, scored} ->
      no activation; malformed rules/inputs -> no activation; evaluation
      failure -> preserve prior behaviour. No best-effort interpretation.
    - R-D5-1  absence != zero: ``no-evidence`` / ``no-match`` / ``ambiguous``
      are distinct semantic states that never activate and are never coerced.
    - R-D3-4  additive only: ingress and derived surfaces are read, never
      mutated; activation results are new additive surfaces.
    - R-D3-5  no LLM classification anywhere: pure deterministic functions.

Design invariants:
    - Deterministic, explainable, replayable (RG-D6-1/2; AC-VA-13): every
      decision carries a machine-readable reason.
    - No provider dependency (RG-D6-9): evaluation is entirely pre-provider
      and consumes only the derived-context bundle handed to it.
    - No env reads, no I/O, no clock: byte-reproducible decisions.

Carriage contract (AC-VA-2/AC-VA-3 delta confinement):
    The prompt carries :func:`activation_echo_view` ONLY when at least one
    Family-A trigger fired. Personas without firings materialise byte-
    identical to the non-activated baseline (the full evaluation matrix is
    engine/trace-side evidence and never enters the prompt).
"""

from __future__ import annotations

from typing import Any, Mapping

# ---------------------------------------------------------------------------
# Activation contract data (engine-owned static tables)
# ---------------------------------------------------------------------------

ACTIVATION_VERSION = "1.0.0"

#: Family A — context-derived trigger types (R-D5-2). The ONLY trigger types
#: this module may evaluate. Consumes the accepted D-4 derived surfaces.
CONTEXT_DERIVED_TYPES = frozenset({"high_risk", "low_risk", "user_intent"})

#: Per-type operator contract (C-1, ratified D-3 review) and the derived
#: surface each type consumes.
OPERATOR_CONTRACT: Mapping[str, str] = {
    "high_risk": ">=",
    "low_risk": "<=",
    "user_intent": "==",
}

_CONTEXT_SURFACE: Mapping[str, str] = {
    "high_risk": "risk_score",
    "low_risk": "risk_score",
    "user_intent": "intent_class",
}

#: Derived-surface outcomes that carry an evaluable result (R-D5-1: every
#: other outcome is absence/ambiguity and never activates).
_EVALUABLE_OUTCOMES: Mapping[str, frozenset[str]] = {
    "risk_score": frozenset({"scored"}),
    "intent_class": frozenset({"classified"}),
}


# ---------------------------------------------------------------------------
# Instance evaluation (fail-closed, mirrors the ratified D-5 shadow semantics)
# ---------------------------------------------------------------------------


def _evaluate_instance(
    trigger_type: Any, threshold: Any, bundle: Mapping[str, Any]
) -> dict[str, Any]:
    """Evaluate one declared trigger instance against one derived-context bundle.

    Returns a decision record::

        {
            "trigger_type": <declared type verbatim>,
            "threshold": <declared threshold verbatim>,
            "operator": ">=" | "<=" | "==" | None,
            "state": "fired" | "no-fire" | "cannot-evaluate",
            "reason": "<machine-readable>",
            "context_surface": "risk_score" | "intent_class" | None,
            "context_value": <float | str | None>,
        }

    Reason strings for Family-A states mirror the ratified D-5 shadow
    semantics verbatim so D-6 evidence is directly comparable with the
    accepted D-5 pinned expectations.
    """
    record: dict[str, Any] = {
        "trigger_type": trigger_type,
        "threshold": threshold,
        "operator": None,
        "state": "no-fire",
        "reason": "",
        "context_surface": None,
        "context_value": None,
    }
    if not isinstance(trigger_type, str) or trigger_type not in CONTEXT_DERIVED_TYPES:
        # Family B / quality / post-execution / unknown: no evaluation phase
        # exists; never activates (AC-VA-6 no fabrication).
        record["state"] = "cannot-evaluate"
        record["reason"] = (
            f"cannot-evaluate:{trigger_type!r}:non-context-derived-family"
        )
        return record
    try:
        record["operator"] = OPERATOR_CONTRACT[trigger_type]
        record["context_surface"] = _CONTEXT_SURFACE[trigger_type]
        surfaces = bundle.get("surfaces")
        surface = surfaces.get(record["context_surface"]) if isinstance(surfaces, Mapping) else None
        if not isinstance(surface, Mapping):
            record["reason"] = (
                f"fail-closed:{record['context_surface']}.absent"
            )
            return record
        outcome = surface.get("outcome")
        if outcome not in _EVALUABLE_OUTCOMES[record["context_surface"]]:
            # R-D5-1: absence/ambiguity is not zero and never activates.
            record["reason"] = (
                f"fail-closed:{record['context_surface']}.{outcome}"
            )
            return record
        record["context_value"] = surface.get("result")
        if trigger_type == "user_intent":
            result = surface.get("result")
            if result == threshold:
                record["state"] = "fired"
                record["reason"] = f"intent_class {result!r} == {threshold!r}"
            else:
                record["reason"] = (
                    f"vocabulary-unmatched:intent_class {result!r} != {threshold!r}"
                )
            return record
        value = float(surface["result"])
        thr = float(threshold)
        record["context_value"] = value
        if trigger_type == "high_risk":
            if value >= thr:
                record["state"] = "fired"
                record["reason"] = f"risk_score {value} >= {thr}"
            else:
                record["reason"] = f"threshold-unmet:risk_score {value} < {thr}"
        else:  # low_risk
            if value <= thr:
                record["state"] = "fired"
                record["reason"] = f"risk_score {value} <= {thr}"
            else:
                record["reason"] = f"threshold-unmet:risk_score {value} > {thr}"
        return record
    except Exception as exc:  # noqa: BLE001 — fail-closed boundary (G-2)
        record["state"] = "no-fire"
        record["operator"] = (
            OPERATOR_CONTRACT.get(trigger_type) if isinstance(trigger_type, str) else None
        )
        record["reason"] = f"fail-closed:evaluation-error:{type(exc).__name__}"
        return record


# ---------------------------------------------------------------------------
# Persona-level evaluation
# ---------------------------------------------------------------------------


def _directive_records(mode: str, actions: Any) -> list[dict[str, Any]]:
    """Flatten a mode's declared actions into record-only directive echoes (C-5).

    Declared shape: ``[{"on_trigger": {"action": ..., "actor": ...}}, ...]``.
    Malformed entries are omitted (fail-closed, no fabrication): a malformed
    directive could never execute, and echoing it would fabricate state.
    Deduplicated by (action, actor) — actions are mode-level, so multiple
    firing triggers of one mode must not duplicate a directive.
    """
    if not isinstance(actions, list):
        return []
    seen: set[tuple[str, str]] = set()
    records: list[dict[str, Any]] = []
    for entry in actions:
        on_trigger = entry.get("on_trigger") if isinstance(entry, Mapping) else None
        if not isinstance(on_trigger, Mapping):
            continue
        action = on_trigger.get("action")
        actor = on_trigger.get("actor")
        if not isinstance(action, str) or not action.strip():
            continue
        actor_key = actor if isinstance(actor, str) else str(actor)
        key = (action, actor_key)
        if key in seen:
            continue
        seen.add(key)
        records.append(
            {
                "action": action,
                "actor": actor,
                "mode": mode,
                "disposition": "record-only",
            }
        )
    return records


def evaluate_persona_triggers(
    cognition: Mapping[str, Any], bundle: Mapping[str, Any]
) -> dict[str, Any]:
    """Evaluate every declared trigger of one persona against one derived bundle.

    The returned record is the full machine-readable evaluation matrix for
    the persona (AC-VA-13 traceability)::

        {
            "activation_version": "1.0.0",
            "triggered_modes": [<mode names with >= 1 firing, sorted>],
            "firings": [<fired instance decisions>],
            "actions_record_only": [<record-only directive echoes>],
            "decisions": [<per-instance decisions, declaration order>],
        }

    Iteration order is the declared ``behaviour_modes`` order (deterministic
    for identical inputs); ``triggered_modes`` is sorted. A mode fires when
    ANY of its declared triggers fires (instance-level evaluation per the
    ratified D-5 semantics); its declared actions are echoed record-only.
    """
    firings: list[dict[str, Any]] = []
    decisions: list[dict[str, Any]] = []
    directives: list[dict[str, Any]] = []
    fired_modes: set[str] = set()
    modes = cognition.get("behaviour_modes") if isinstance(cognition, Mapping) else None
    if isinstance(modes, Mapping):
        for mode_name, mode in modes.items():
            if not isinstance(mode, Mapping):
                continue
            triggers = mode.get("triggers")
            mode_fired = False
            if isinstance(triggers, list):
                for trigger in triggers:
                    trigger_type = trigger.get("type") if isinstance(trigger, Mapping) else None
                    threshold = trigger.get("threshold") if isinstance(trigger, Mapping) else None
                    if trigger_type is None or threshold is None:
                        decisions.append(
                            {
                                "mode": mode_name,
                                "trigger_type": trigger_type,
                                "threshold": threshold,
                                "operator": None,
                                "state": "no-fire",
                                "reason": "fail-closed:malformed-trigger-declaration",
                                "context_surface": None,
                                "context_value": None,
                            }
                        )
                        continue
                    decision = _evaluate_instance(trigger_type, threshold, bundle)
                    decision = {"mode": mode_name, **decision}
                    decisions.append(decision)
                    if decision["state"] == "fired":
                        mode_fired = True
                        firings.append(decision)
            if mode_fired:
                fired_modes.add(str(mode_name))
                directives.extend(_directive_records(str(mode_name), mode.get("actions")))
    return {
        "activation_version": ACTIVATION_VERSION,
        "triggered_modes": sorted(fired_modes),
        "firings": firings,
        "actions_record_only": directives,
        "decisions": decisions,
    }


# ---------------------------------------------------------------------------
# Prompt-carriage view
# ---------------------------------------------------------------------------


def activation_echo_view(record: Mapping[str, Any]) -> dict[str, Any] | None:
    """Prompt-carriage view of an activation record (delta confinement).

    Present ONLY when at least one Family-A trigger fired (AC-VA-2):
    personas without firings carry no activation surface and materialise
    byte-identical to the non-activated baseline. The full evaluation matrix
    (``decisions``) is engine/trace-side evidence and is never carried into
    the prompt. Directive echoes carry the C-5 ``record-only`` disposition.
    """
    if not isinstance(record, Mapping) or not record.get("firings"):
        return None
    return {
        "activation_version": record["activation_version"],
        "triggered_modes": list(record["triggered_modes"]),
        "firings": [dict(firing) for firing in record["firings"]],
        "actions_record_only": [
            dict(directive) for directive in record["actions_record_only"]
        ],
    }