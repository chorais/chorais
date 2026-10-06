"""Deterministic Context Derivation — engine-owned derived cognition context.

M.5.4.D-4 (DP-D4-1 Option A: Context Derivation Only, as ratified by the
M.5.4.D-3 review). Implements an engine-owned deterministic context
derivation layer producing two additive derived surfaces from the existing
canonical query input:

    - intent_class   categorical derived intent
    - risk_score     numeric derived risk

Authoritative contracts:
    - docs/design/cognition/m5s4d4-context-derivation-design.md
    - docs/design/cognition/m5s4d3-context-trigger-readiness.md (D-3 findings)

Rulings in force (M.5.4.D-3 review; D-6 amendment):
    - R-D3-1 trigger activation remains unauthorised EXCEPT for the
      config-gated Family-A validation path (M.5.4.D-6, DP-D6-a, default
      OFF): this layer derives context; :mod:`cognition.context.trigger_activation`
      is the single Family-A consumer, and only when the runtime gate is
      explicitly enabled for the authorised validation run.
    - R-D3-2 modes remain always-active; triggers are additive modifiers.
    - R-D3-4 derived context is additive: ingress surfaces are read, never
      mutated (the canonical ``query -> user_intent`` path is untouched).
    - R-D3-5 LLM-based classification is prohibited; derivation is entirely
      deterministic engine computation.

Design invariants (D-4 directive):
    - Deterministic, explainable, replayable, stable (D4-1/D4-3).
    - FAIL CLOSED: unknown classification -> no classification; malformed
      rules -> no classification; ambiguous classifications -> no
      classification; execution failure -> preserve prior behaviour. No
      speculative inference, no best-effort classification.
    - No provider dependency (RG-7): pure functions over the query string.
    - No grammar change (RG-8): derived surfaces are engine-internal names,
      not Chord productions.

Surface carriage (D-2 gating precedent):
    The orchestrator threads the bundle to the prompt builder only when at
    least one surface produced a classification/score; the prompt carries
    the :func:`echo_view` reduction (derivation version, input binding by
    digest, full surface records). The canonical query itself is never
    re-carried inside the prompt body: the USER section alone carries the
    query verbatim (DR-S6-5).
"""

from cognition.context.derivation import (
    DERIVATION_VERSION,
    INTENT_VOCABULARY,
    RESULT_OUTCOMES,
    RISK_LEXICON,
    TIER1_INTENT_RULES,
    TIER2_INTENT_RULES,
    canonicalise_query,
    derive_context,
    derive_intent_class,
    derive_risk_score,
    echo_view,
    has_surfaced_result,
)
from cognition.context.trigger_activation import (
    ACTIVATION_VERSION,
    CONTEXT_DERIVED_TYPES,
    OPERATOR_CONTRACT,
    activation_echo_view,
    evaluate_persona_triggers,
)

__all__ = [
    "ACTIVATION_VERSION",
    "CONTEXT_DERIVED_TYPES",
    "DERIVATION_VERSION",
    "INTENT_VOCABULARY",
    "OPERATOR_CONTRACT",
    "RESULT_OUTCOMES",
    "RISK_LEXICON",
    "TIER1_INTENT_RULES",
    "TIER2_INTENT_RULES",
    "activation_echo_view",
    "canonicalise_query",
    "derive_context",
    "derive_intent_class",
    "derive_risk_score",
    "echo_view",
    "evaluate_persona_triggers",
    "has_surfaced_result",
]