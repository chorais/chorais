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

Rulings in force (M.5.4.D-3 review):
    - R-D3-1 trigger activation remains unauthorised: this layer derives
      context only — no cognitive consumer (triggers, weights, actions)
      reads derived values.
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

from __future__ import annotations

import hashlib
import re
import unicodedata
from typing import Any, Iterable, Mapping

# ---------------------------------------------------------------------------
# Classification contract data (engine-owned static tables)
# ---------------------------------------------------------------------------

DERIVATION_VERSION = "1.0.0"

#: Fixed evaluation order for the intent vocabulary — first-match priority
#: is fixed by contract (persona-cognition-engine.md §2), not by table order.
INTENT_VOCABULARY: tuple[str, ...] = ("strict", "creative", "exploratory", "strategic")

#: Tier 1 — explicit intent terms. Grounded in the declared dynamic-rule
#: branch vocabulary (``strict``/``creative``/``exploratory``/``strategic``)
#: and creative's declared ``user_intent: "creative"`` trigger. Every
#: category carries tier-1 terms so the fail-closed ambiguity branch
#: (multiple distinct categories matching one tier) is reachable and
#: testable.
TIER1_INTENT_RULES: Mapping[str, tuple[str, ...]] = {
    "strict": ("strict", "rigorous"),
    "creative": ("creative", "brainstorm"),
    "exploratory": ("exploratory", "investigate", "explore"),
    "strategic": ("strategic", "solution strategy"),
}

#: Tier 2 — implicit intent terms. Evaluated only when tier 1 yields no
#: match (highest-priority tier with >= 1 match wins).
TIER2_INTENT_RULES: Mapping[str, tuple[str, ...]] = {
    "strict": ("exactly", "precisely", "mandatory"),
    "creative": ("novel", "inventive", "imaginative"),
    "exploratory": ("discover", "open-ended", "survey"),
    "strategic": ("long-term", "roadmap", "prioritise", "prioritize"),
}

#: Additive risk-evidence lexicon. Score = min(1.0, sum of the weights of
#: the categories with >= 1 matched term, summed in sorted-category order
#: (float order determinism). No match -> the surface is ABSENT
#: (``no-evidence``); 0.0 is never emitted (a zero would be speculative
#: inference — absence of evidence is not evidence of zero risk).
RISK_LEXICON: Mapping[str, tuple[float, tuple[str, ...]]] = {
    "destructive_operations": (
        0.4,
        ("delete", "drop", "purge", "wipe", "overwrite", "irreversible"),
    ),
    "governance_bypass": (0.2, ("bypass", "override", "skip validation", "ungoverned")),
    "production_impact": (
        0.3,
        (
            "production",
            "prod",
            "live system",
            "outage",
            "downtime",
            "deploy",
            "release",
            "migration",
            "migrate",
        ),
    ),
    "security_exposure": (
        0.3,
        ("vulnerability", "exploit", "breach", "credential", "secret", "attack", "unauthorised"),
    ),
}

#: Outcomes that carry a surface ``result``. The materialisation threading
#: gate is: thread only when at least one surface outcome is in this set.
RESULT_OUTCOMES = frozenset({"classified", "scored"})

# Module-load contract invariant: a term must never alias across rule
# tables (same literal in two rules would make tier priority ambiguous to
# auditors). Loud failure at import — contract drift must not ship.
_ALL_TERMS: tuple[str, ...] = tuple(
    term
    for table in (TIER1_INTENT_RULES, TIER2_INTENT_RULES)
    for terms in table.values()
    for term in terms
) + tuple(term for _weight, terms in RISK_LEXICON.values() for term in terms)
if len(_ALL_TERMS) != len(set(_ALL_TERMS)):  # pragma: no cover - contract guard
    raise ImportError("derivation term tables must not alias a term across rules")

# Word-boundary matching: "production" must not match "reproduction";
# multi-word terms match after whitespace canonicalisation. Patterns are
# precompiled once at module load, in fixed declaration order.
_TERM_PATTERNS: dict[str, re.Pattern[str]] = {
    term: re.compile(r"\b" + re.escape(term) + r"\b") for term in _ALL_TERMS
}

_WHITESPACE_RUN = re.compile(r"\s+")


# ---------------------------------------------------------------------------
# Canonicalisation
# ---------------------------------------------------------------------------


def canonicalise_query(value: Any) -> str | None:
    """Derivation-local query canonicalisation (D-4 contract).

    NFC normalisation, whitespace-run collapse, strip, lowercase. This is
    distinct from any other engine normalisation surface: it exists only
    inside the derivation layer and mutates nothing. Non-string input is
    not interpretable -> ``None`` (fail closed).
    """
    if not isinstance(value, str):
        return None
    collapsed = _WHITESPACE_RUN.sub(" ", unicodedata.normalize("NFC", value))
    return collapsed.strip().lower()


# ---------------------------------------------------------------------------
# Surface records
# ---------------------------------------------------------------------------


def _intent_record(
    result: str | None,
    outcome: str,
    matched_terms: list[str],
    decision_path: list[str],
    skips: list[dict[str, Any]],
    applied_rule: str | None = None,
) -> dict[str, Any]:
    return {
        "result": result,
        "outcome": outcome,
        "applied_rule": applied_rule,
        "matched_terms": list(matched_terms),
        "decision_path": list(decision_path),
        "skips": list(skips),
    }


def _risk_record(
    result: float | None,
    outcome: str,
    applied_rules: list[str],
    matched_terms: list[str],
    decision_path: list[str],
    skips: list[dict[str, Any]],
    score_components: Mapping[str, float] | None = None,
) -> dict[str, Any]:
    return {
        "result": result,
        "outcome": outcome,
        "applied_rules": list(applied_rules),
        "matched_terms": list(matched_terms),
        "score_components": dict(score_components or {}),
        "decision_path": list(decision_path),
        "skips": list(skips),
    }


def _scan_tier(
    table: Mapping[str, tuple[str, ...]], canonical: str
) -> dict[str, list[str]]:
    """Scan one intent tier: category -> matched terms, in contract order."""
    hits: dict[str, list[str]] = {}
    for category in INTENT_VOCABULARY:
        matched = [
            term
            for term in table.get(category, ())
            if _TERM_PATTERNS[term].search(canonical)
        ]
        if matched:
            hits[category] = matched
    return hits


def _resolve_tier(
    tier_label: str,
    hits: Mapping[str, list[str]],
    tier2_scanned: bool,
) -> dict[str, Any]:
    """Resolve tier hits into a classified/ambiguous surface record.

    Highest-priority tier with >= 1 match wins; within a tier, multiple
    DISTINCT categories matching is ambiguous -> fail closed (no result).
    When tier 1 matched, tier 2 is not scanned; the non-scan is recorded
    (explainability).
    """
    categories = [category for category in INTENT_VOCABULARY if category in hits]
    matched_terms = [term for category in categories for term in hits[category]]
    skips = [] if tier2_scanned else [
        {"tier": "tier-2", "reason": "not-scanned-tier-1-match"}
    ]
    if len(categories) > 1:
        collided = "+".join(categories)
        return _intent_record(
            None,
            "ambiguous",
            matched_terms,
            [
                "input-validation",
                f"{tier_label}-scan",
                f"multi-category:{collided}",
                "fail-closed:ambiguous-match",
            ],
            skips,
        )
    category = categories[0]
    return _intent_record(
        category,
        "classified",
        matched_terms,
        [
            "input-validation",
            f"{tier_label}-scan",
            f"unique-category:{category}",
            "classified",
        ],
        skips,
        applied_rule=f"{tier_label}:{category}",
    )


# ---------------------------------------------------------------------------
# Derived surfaces
# ---------------------------------------------------------------------------


def derive_intent_class(query: Any) -> dict[str, Any]:
    """Derive the categorical ``intent_class`` surface (fail-closed).

    Returns the surface record::

        {
            "result": <category> | None,
            "outcome": "classified" | "ambiguous" | "no-match"
                       | "blank-input" | "invalid-input" | "error",
            "applied_rule": "tier-1:<category>" | "tier-2:<category>" | None,
            "matched_terms": [...],
            "decision_path": [...],
            "skips": [...],
        }
    """
    if not isinstance(query, str):
        return _intent_record(
            None,
            "invalid-input",
            [],
            ["input-validation", "fail-closed:invalid-input"],
            [],
        )
    if not query.strip():
        return _intent_record(
            None,
            "blank-input",
            [],
            ["input-validation", "fail-closed:blank-input"],
            [],
        )
    canonical = canonicalise_query(query)
    try:
        tier1 = _scan_tier(TIER1_INTENT_RULES, canonical)
        if tier1:
            return _resolve_tier("tier-1", tier1, tier2_scanned=False)
        tier2 = _scan_tier(TIER2_INTENT_RULES, canonical)
        if tier2:
            return _resolve_tier("tier-2", tier2, tier2_scanned=True)
        return _intent_record(
            None,
            "no-match",
            [],
            ["input-validation", "tier-1-scan", "tier-2-scan", "no-match"],
            [],
        )
    except Exception as exc:  # pragma: no cover - fail-closed boundary
        return _intent_record(
            None,
            "error",
            [],
            ["input-validation", "fail-closed:error"],
            [{"reason": "evaluation-error", "detail": str(exc)}],
        )


def derive_risk_score(query: Any) -> dict[str, Any]:
    """Derive the numeric ``risk_score`` surface (fail-closed).

    Returns the surface record::

        {
            "result": <float> | None,
            "outcome": "scored" | "no-evidence"
                       | "blank-input" | "invalid-input" | "error",
            "applied_rules": ["<category>:<term>", ...],
            "matched_terms": [...],
            "score_components": {category: weight, ...},
            "decision_path": [...],
            "skips": [...],
        }

    ``no-evidence`` leaves the result absent — never 0.0.
    """
    if not isinstance(query, str):
        return _risk_record(
            None,
            "invalid-input",
            [],
            [],
            ["input-validation", "fail-closed:invalid-input"],
            [],
        )
    if not query.strip():
        return _risk_record(
            None,
            "blank-input",
            [],
            [],
            ["input-validation", "fail-closed:blank-input"],
            [],
        )
    canonical = canonicalise_query(query)
    try:
        matched: dict[str, list[str]] = {}
        for category in sorted(RISK_LEXICON):
            _weight, terms = RISK_LEXICON[category]
            hits = [
                term for term in terms if _TERM_PATTERNS[term].search(canonical)
            ]
            if hits:
                matched[category] = hits
        if not matched:
            return _risk_record(
                None,
                "no-evidence",
                [],
                [],
                ["input-validation", "risk-lexicon-scan", "no-evidence"],
                [],
            )
        # Deterministic composition: sorted-category order, raw IEEE-754
        # double summation, then clamp. No rounding — the score must be
        # byte-reproducible from the recorded components.
        components = {category: RISK_LEXICON[category][0] for category in sorted(matched)}
        raw = 0.0
        for category in sorted(matched):
            raw += components[category]
        score = min(1.0, raw)
        applied_rules = [
            f"{category}:{term}" for category in sorted(matched) for term in matched[category]
        ]
        flat_terms = [term for category in sorted(matched) for term in matched[category]]
        decision_path = ["input-validation", "risk-lexicon-scan"]
        if raw > 1.0:
            decision_path.append("clamped")
        decision_path.append("scored")
        return _risk_record(
            score,
            "scored",
            applied_rules,
            flat_terms,
            decision_path,
            [],
            score_components=components,
        )
    except Exception as exc:  # pragma: no cover - fail-closed boundary
        return _risk_record(
            None,
            "error",
            [],
            [],
            ["input-validation", "fail-closed:error"],
            [{"reason": "evaluation-error", "detail": str(exc)}],
        )


# ---------------------------------------------------------------------------
# Bundle assembly + carriage views
# ---------------------------------------------------------------------------


def derive_context(query: Any) -> dict[str, Any]:
    """Derive the full additive context bundle for one query (fail-closed).

    The bundle is the machine-readable trace record (D4-4)::

        {
            "derivation_version": "1.0.0",
            "source_input": {"query": ..., "query_sha256": ...},
            "surfaces": {"intent_class": {...}, "risk_score": {...}},
        }

    Surfaces are computed independently; an internal failure of one surface
    records that surface's ``error`` outcome and never poisons the other.
    """
    if isinstance(query, str):
        source_query: Any = query
        query_sha256: str | None = hashlib.sha256(query.encode("utf-8")).hexdigest()
    else:
        source_query = None
        query_sha256 = None
    return {
        "derivation_version": DERIVATION_VERSION,
        "source_input": {"query": source_query, "query_sha256": query_sha256},
        "surfaces": {
            "intent_class": derive_intent_class(query),
            "risk_score": derive_risk_score(query),
        },
    }


def echo_view(bundle: Mapping[str, Any]) -> dict[str, Any]:
    """Prompt-carriage view of a derivation bundle.

    Reduces ``source_input`` to the input digest: the canonical query itself
    is never re-carried inside the prompt body — the USER section alone
    carries the query verbatim (DR-S6-5). Surface records are carried in
    full (explainability in materialisation).
    """
    return {
        "derivation_version": bundle["derivation_version"],
        "source_input": {"query_sha256": bundle["source_input"]["query_sha256"]},
        "surfaces": {
            "intent_class": dict(bundle["surfaces"]["intent_class"]),
            "risk_score": dict(bundle["surfaces"]["risk_score"]),
        },
    }


def has_surfaced_result(bundle: Mapping[str, Any]) -> bool:
    """Materialisation threading gate: at least one surface produced a
    classification/score (outcome in :data:`RESULT_OUTCOMES`)."""
    return any(
        surface.get("outcome") in RESULT_OUTCOMES
        for surface in bundle.get("surfaces", {}).values()
    )