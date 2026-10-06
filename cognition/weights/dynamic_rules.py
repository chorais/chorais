"""Dynamic Rule Evaluation — engine-composed effective-weight modifications.

M.5.4.D-2 (DP-C5-P1, G-1 ruling Option A: Engine-Composed). Declared
``cognition.weights.dynamic_rules`` are evaluated by the engine inside the
weight-composition pipeline. The engine is the authority; the LLM is not.

Authoritative inputs:
    - docs/design/cognition/m5s4d2-rule-evaluation-design.md
    - docs/design/cognition/m5s4c-decision-package.md (DP-C5-P1)

Design invariants (D-2 directive; G-2 fail-closed alignment):
    - Only engine-known deterministic context keys participate:
      ``user_intent``, ``cluster_type``, ``risk_level``. A rule depending on
      information the engine does not possess must not execute.
    - Match is exact string equality. No classification, no case folding, no
      best-effort interpretation.
    - Malformed rules do not execute; every non-execution is recorded with a
      machine-readable reason (explainability, RG-4).
    - Rule evaluation is deterministic and declaration-order independent
      (RG-1) and never depends on provider state (RG-6) or materialisation
      tiers (RG-7).
"""

from __future__ import annotations

from typing import Any, Mapping

# Fixed engine evaluation order — mirrors the pre-existing deterministic
# dynamic-adjustment ordering in WeightCompositionEngine._compose_weights.
KNOWN_CONTEXT_KEYS: tuple[str, ...] = ("user_intent", "cluster_type", "risk_level")


def evaluate_dynamic_rules(
    rules: Mapping[str, Any] | None,
    context: Any,
) -> tuple[dict[str, float], dict[str, Any]]:
    """Evaluate declared dynamic rules against the engine-known runtime context.

    Args:
        rules: Declared ``cognition.weights.dynamic_rules`` mapping (or None
            when the persona declares none). A non-mapping value is accepted
            and recorded as a fail-closed skip.
        context: Engine-native ExecutionContext providing ``user_intent``,
            ``cluster_type`` and ``risk_level`` attributes.

    Returns:
        ``(modifications, trace)`` where ``modifications`` maps weight_key to
        the cumulative additive delta to apply to the composed weights, and
        ``trace`` is the JSON-able explainability record::

            {
                "declared": bool,
                "executed": [
                    {
                        "context_key": ...,
                        "match_value": ...,
                        "context_value": ...,
                        "modifications": {weight_key: delta, ...},
                    },
                ],
                "skipped": [
                    {"context_key": ..., "reason": ..., ...},
                ],
            }
    """
    trace: dict[str, Any] = {"declared": rules is not None, "executed": [], "skipped": []}
    modifications: dict[str, float] = {}
    if rules is None:
        return modifications, trace

    if not isinstance(rules, Mapping):
        trace["skipped"].append({"reason": "dynamic-rules-not-mapping"})
        return modifications, trace

    declared_keys = sorted(str(key) for key in rules.keys())
    known = [key for key in KNOWN_CONTEXT_KEYS if key in declared_keys]
    unknown = [key for key in declared_keys if key not in KNOWN_CONTEXT_KEYS]

    # Known keys first, in the fixed engine order; unknown keys are recorded
    # (fail-closed: the engine does not possess that context) in sorted order.
    for key in known:
        _evaluate_group(rules, key, context, modifications, trace)
    for key in unknown:
        trace["skipped"].append({"context_key": key, "reason": "context-key-not-engine-known"})

    return modifications, trace


def _evaluate_group(
    rules: Mapping[str, Any],
    key: str,
    context: Any,
    modifications: dict[str, float],
    trace: dict[str, Any],
) -> None:
    """Evaluate one declared context-key group against the runtime context."""
    group = rules[key]
    if not isinstance(group, Mapping):
        trace["skipped"].append({"context_key": key, "reason": "malformed-rule-group"})
        return

    context_value = getattr(context, key, None)
    if context_value is None or (isinstance(context_value, str) and not context_value.strip()):
        trace["skipped"].append({"context_key": key, "reason": "context-value-absent"})
        return
    if not isinstance(context_value, str):
        # Fail closed: the engine-native contract types these keys as strings;
        # anything else is not interpretable and must not execute.
        trace["skipped"].append({"context_key": key, "reason": "context-value-not-string"})
        return

    branch = group.get(context_value)
    if branch is None:
        trace["skipped"].append(
            {"context_key": key, "reason": "no-matching-branch", "context_value": context_value}
        )
        return
    if not isinstance(branch, Mapping):
        trace["skipped"].append(
            {"context_key": key, "reason": "malformed-rule-branch", "context_value": context_value}
        )
        return

    applied: dict[str, float] = {}
    for weight_key in sorted(str(k) for k in branch.keys()):
        delta = branch[weight_key]
        if isinstance(delta, bool) or not isinstance(delta, (int, float)):
            trace["skipped"].append(
                {
                    "context_key": key,
                    "reason": "non-numeric-delta",
                    "context_value": context_value,
                    "weight_key": weight_key,
                }
            )
            continue
        value = float(delta)
        applied[weight_key] = value
        modifications[weight_key] = modifications.get(weight_key, 0.0) + value

    if applied:
        trace["executed"].append(
            {
                "context_key": key,
                "match_value": context_value,
                "context_value": context_value,
                "modifications": applied,
            }
        )


def apply_rule_modifications(
    composed: Mapping[str, float],
    modifications: Mapping[str, float],
    trace: dict[str, Any],
) -> dict[str, float]:
    """Apply accumulated rule deltas to the composed weights.

    Applies into a copy so an unexpected failure preserves the pre-rule
    composed weights exactly (directive: execution failure preserves existing
    composed weights; no partial guessing). New keys are created at
    ``0.0 + delta`` — dynamic rules conditionally extend the weight space.
    """
    if not modifications:
        return dict(composed)
    applied = dict(composed)
    try:
        for key in sorted(modifications):
            applied[key] = applied.get(key, 0.0) + float(modifications[key])
    except Exception as exc:  # pragma: no cover - defensive boundary
        trace["skipped"].append({"reason": "rule-application-error", "detail": str(exc)})
        return dict(composed)
    return applied