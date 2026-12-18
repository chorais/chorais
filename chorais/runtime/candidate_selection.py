"""WS6-D D3 (AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D3-CSP-COMMISSION-01): the
consumer-side Candidate Selection Process (CSP).

The CSP is one of four separated responsibilities (WS6-C §3.2/§3.3, D3
commission §2): Registry stewardship, candidate discovery, predicate
filtering and CSP execution remain distinct. This module implements ONLY the
last of them: it consumes an eligible Candidate Set (already produced by the
accepted D2-L2 discovery + typed predicate-filtering machinery in
``chorais/runtime/uses_resolution.py``) plus an explicitly referenced,
versioned selection policy, and produces one attributable selected identity
or an explicit, machine-readable non-success result.

Binding invariants honoured here (D3 commission §2/§4/§5/§6):

- Registry stewardship is preserved: policy definitions are Registry-stewarded
  objects looked up by the caller through the existing generic
  ``hub.get_registry(category)`` interface (``selection_policies`` category
  supplied via the existing ``extra_registries`` constructor parameter). No
  Registry API or implementation is touched, and this module never mutates
  Registry state.
- No invented policies: a policy must be an explicitly referenced definition
  whose declared ordering/tie semantics come from closed, fail-closed
  vocabularies. There is no embedded arbitrary ranking algorithm, no random
  selection and no silent first-match: where the declared ordering cannot
  distinguish multiple candidates and the declared tie rule is ``ambiguous``,
  the outcome is AMBIGUOUS, never a quiet winner.
- No second reference resolver: this module performs no discovery, no
  predicate evaluation and no WS-3/PPRST resolution of its own. It never
  rewrites candidate identity; the selected key is validated to be a member
  of the eligible Candidate Set it was given.
- Filtering and ranking remain separate: ranking orders the eligible set and
  never changes its membership; governance exclusions are applied BEFORE
  ranking and are recorded in the evidence, never silently folded into
  ranking.
- Determinism and provenance: given the same eligible set, policy identity/
  version/parameters and governance context, the outcome, the applied
  ordering and both integrity digests are reproducible. Candidate-set and
  selection-result digests use the single accepted digest authority
  (``chorais/runtime/canonical.py``).
- Replay compatibility: evidence is JSON-safe and canonical; the selected
  identity plus digests are sufficient to reconstruct the selection
  historically with zero Registry rediscovery and zero provider calls.

Typed outcome classification (D3 commission §4.2, reconciled with the frozen
error contract in ``chorais/runtime/uses_resolution.py``):

===================  ======================================================
CSP outcome          Frozen-contract reconciliation
===================  ======================================================
``selected``         success record (``resolution_basis="policy_selected"``)
``no_candidate``     existing ``uses_candidate_not_found`` (stage ``selection``)
``ambiguous``        existing ``uses_ambiguous_candidate``
``policy_unavailable``  new ``uses_policy_unavailable``
``policy_invalid``   new ``uses_policy_invalid``
``refused``          new ``uses_governance_refused`` (admission-gate refusal)
===================  ======================================================

``uses_policy_unavailable``, ``uses_policy_invalid`` and
``uses_governance_refused`` are the only new runtime codes; they carry
semantics absent from the frozen codes (policy lifecycle and governance
refusal) and live in the unpinned D2/D3 runtime surfaces scheduled for the
D7 certified-surface assessment.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Any

from chorais.runtime.canonical import canonical_digest

__all__ = [
    "RESOLVER_IDENTITY",
    "POLICY_REGISTRY_CATEGORY",
    "SUPPORTED_OBJECT_TYPES",
    "SUPPORTED_ORDERINGS",
    "SUPPORTED_TIE_RULES",
    "SUPPORTED_ORDERING_DIRECTIONS",
    "CSP_OUTCOMES",
    "CandidateSelectionOutcome",
    "apply_candidate_selection",
]

#: Identity of the authorised resolution machinery whose consumer boundary
#: invokes the CSP (D3 commission §4.1 ``resolver_identity``). The module
#: path is used verbatim so the evidence names a verifiable surface rather
#: than an invented version label.
RESOLVER_IDENTITY = "chorais.runtime.uses_resolution"

#: Registry-stewarded selection-policy definitions are consumed through the
#: existing generic registry interface under this category name. The hub
#: accepts it via its existing ``extra_registries`` parameter; no Registry
#: implementation or API change is made or required.
POLICY_REGISTRY_CATEGORY = "selection_policies"

SUPPORTED_OBJECT_TYPES = ("persona", "cluster")

SUPPORTED_ORDERINGS = ("canonical_identity", "payload_attribute")
SUPPORTED_ORDERING_DIRECTIONS = ("ascending", "descending")
SUPPORTED_TIE_RULES = ("ambiguous", "lowest_canonical_identity")

#: Machine-readable non-success classifications (D3 commission §4.2).
CSP_OUTCOMES = (
    "selected",
    "no_candidate",
    "ambiguous",
    "policy_unavailable",
    "policy_invalid",
    "refused",
)


@dataclass(frozen=True, slots=True)
class CandidateSelectionOutcome:
    """One CSP operation's machine-readable result and evidence.

    ``outcome`` is one of :data:`CSP_OUTCOMES`. ``selected_key`` is non-None
    only for ``selected``. ``evidence`` is the canonical JSON-safe record
    (D3 commission §8) suitable for journalling and replay.
    """

    outcome: str
    selected_key: str | None
    evidence: dict[str, Any]

    @property
    def selected(self) -> bool:
        return self.outcome == "selected"


def _policy_unavailable(evidence: dict[str, Any], reason: str) -> CandidateSelectionOutcome:
    evidence["outcome"] = "policy_unavailable"
    evidence["non_success_classification"] = "policy_unavailable"
    evidence["policy_failure_reason"] = reason
    return CandidateSelectionOutcome("policy_unavailable", None, evidence)


def _policy_invalid(evidence: dict[str, Any], reason: str, **details: Any) -> CandidateSelectionOutcome:
    evidence["outcome"] = "policy_invalid"
    evidence["non_success_classification"] = "policy_invalid"
    evidence["policy_failure_reason"] = reason
    if details:
        evidence["policy_failure_details"] = details
    return CandidateSelectionOutcome("policy_invalid", None, evidence)


def _validate_policy_definition(
    definition: Mapping[str, Any],
    *,
    object_type: str,
    eligible_keys: list[str],
    evidence: dict[str, Any],
) -> CandidateSelectionOutcome | None:
    """Fail-closed validation of a Registry-stewarded policy definition.

    Returns a non-None outcome exactly when the definition cannot support the
    request; ``None`` means the definition is applicable and the declared
    ordering/tie semantics may be applied. Every rejection names the failed
    requirement machine-readably; nothing is repaired or defaulted.
    """
    if not isinstance(definition, Mapping):
        return _policy_invalid(
            evidence,
            "policy_definition_not_a_mapping",
            actual_type=type(definition).__name__,
        )
    object_types = definition.get("object_types")
    if (
        not isinstance(object_types, (list, tuple))
        or not object_types
        or not all(isinstance(item, str) for item in object_types)
    ):
        return _policy_invalid(
            evidence, "policy_object_types_missing_or_malformed", object_types=object_types
        )
    unknown_types = sorted(set(object_types) - set(SUPPORTED_OBJECT_TYPES))
    if unknown_types:
        return _policy_invalid(
            evidence, "policy_object_type_unsupported", unsupported=unknown_types
        )
    if object_type not in object_types:
        return _policy_invalid(
            evidence,
            "policy_object_type_mismatch",
            requested=object_type,
            supported=sorted(object_types),
        )
    ordering = definition.get("ordering")
    if ordering not in SUPPORTED_ORDERINGS:
        return _policy_invalid(evidence, "policy_ordering_unsupported", ordering=ordering)
    direction = definition.get("ordering_direction")
    if direction is not None and direction not in SUPPORTED_ORDERING_DIRECTIONS:
        return _policy_invalid(
            evidence, "policy_ordering_direction_unsupported", ordering_direction=direction
        )
    if definition.get("tie_rule") not in SUPPORTED_TIE_RULES:
        return _policy_invalid(evidence, "policy_tie_rule_unsupported", tie_rule=definition.get("tie_rule"))
    if definition.get("deterministic") is not True:
        return _policy_invalid(
            evidence, "policy_not_deterministic", deterministic=definition.get("deterministic")
        )
    provenance = definition.get("provenance")
    if isinstance(provenance, str):
        provenance_ok = bool(provenance.strip())
    else:
        provenance_ok = isinstance(provenance, Mapping) and bool(provenance)
    if not provenance_ok:
        return _policy_invalid(evidence, "policy_provenance_missing")
    if ordering == "payload_attribute":
        attribute = definition.get("ordering_attribute")
        if not isinstance(attribute, str) or not attribute.strip():
            return _policy_invalid(
                evidence, "policy_ordering_attribute_missing", ordering_attribute=attribute
            )
        if direction is None:
            return _policy_invalid(
                evidence, "policy_ordering_direction_missing", ordering_attribute=attribute
            )
        # Candidate-side attribute presence/type/finiteness is validated by
        # _rank_candidates, which fails closed per candidate.
    return None


def _rank_candidates(
    definition: Mapping[str, Any],
    *,
    eligible_keys: list[str],
    payloads: Mapping[str, Mapping[str, Any]],
    evidence: dict[str, Any],
) -> list[list[str]] | CandidateSelectionOutcome:
    """Apply the declared ordering and return rank groups in applied order.

    Each inner list is one equally-ranked group; groups are returned in the
    declared ordering. Returns a non-None outcome on any fail-closed
    rejection (unsupported attribute values, mixed categories, non-finite
    numbers). ``canonical_identity`` ordering yields one candidate per group
    by construction, so it never produces a tie.
    """
    ordering = definition["ordering"]
    if ordering == "canonical_identity":
        # One candidate per rank group by construction — the canonical key
        # sort can never tie, so the declared tie rule is never exercised.
        # The declared direction still applies (recorded in the evidence).
        ordered = sorted(eligible_keys)
        if definition.get("ordering_direction") == "descending":
            ordered = list(reversed(ordered))
        return [[key] for key in ordered]
    attribute = definition["ordering_attribute"]
    direction = definition["ordering_direction"]
    values: dict[str, Any] = {}
    for key in eligible_keys:
        payload = payloads[key]
        if attribute not in payload:
            return _policy_invalid(
                evidence,
                "policy_ordering_attribute_missing_on_candidate",
                ordering_attribute=attribute,
                candidate=key,
            )
        value = payload[attribute]
        if isinstance(value, bool) or not isinstance(value, (int, float, str)):
            return _policy_invalid(
                evidence,
                "policy_ordering_attribute_type_unsupported",
                ordering_attribute=attribute,
                candidate=key,
                value_category=(
                    "boolean"
                    if isinstance(value, bool)
                    else type(value).__name__
                ),
            )
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            import math

            if not math.isfinite(float(value)):
                return _policy_invalid(
                    evidence,
                    "policy_ordering_attribute_not_finite",
                    ordering_attribute=attribute,
                    candidate=key,
                )
        values[key] = value
    categories = sorted(
        {"number" if isinstance(values[key], (int, float)) else "string" for key in eligible_keys}
    )
    if len(categories) > 1:
        return _policy_invalid(
            evidence,
            "policy_ordering_attribute_mixed_categories",
            ordering_attribute=attribute,
            categories=categories,
        )
    # Uniform category (number or string) is already established; a stable
    # sort over the raw values orders both. Numeric ties (3 vs 3.0) collapse
    # into one rank group via _values_equal below, so intra-tie sort position
    # never decides the winner.
    ordered = sorted(eligible_keys, key=lambda key: values[key])
    if direction == "descending":
        ordered = list(reversed(ordered))
    groups: list[list[str]] = []
    for key in ordered:
        if groups and _values_equal(values[groups[-1][0]], values[key]):
            groups[-1].append(key)
        else:
            groups.append([key])
    return groups


def _values_equal(left: Any, right: Any) -> bool:
    # Rank-equality follows the accepted typed equality oracle: 3 == 3.0 is a
    # tie; strings compare exactly; categories were already verified uniform.
    return left == right


def apply_candidate_selection(
    *,
    resolution_symbol: str,
    object_type: str,
    eligible_candidates: Mapping[str, Mapping[str, Any]],
    selection_policy: str,
    policy_definition: Mapping[str, Any] | None,
    predicates: Mapping[str, Any] | None = None,
    query: Mapping[str, Any] | None = None,
    governance_context: Mapping[str, Any] | None = None,
    execution_scope: Mapping[str, Any] | None = None,
    policy_lookup_error: str | None = None,
    resolver_identity: str = RESOLVER_IDENTITY,
) -> CandidateSelectionOutcome:
    """Execute one Candidate Selection Process operation (pure, deterministic).

    Parameters (D3 commission §4.1 logical contract; existing accepted
    representations are reused wherever they exist):

    - ``resolution_symbol``: the authored symbol or alias.
    - ``object_type``: the registered object category (``persona``/``cluster``).
    - ``eligible_candidates``: the eligible Candidate Set as ``key -> payload``;
      keys are ``name@version`` Registry identities. Insertion order is
      irrelevant — every ordering inside the CSP is derived from canonical
      key sort or declared policy ordering.
    - ``selection_policy``: the carried versioned policy reference
      (``name@version``).
    - ``policy_definition``: the Registry-stewarded definition resolved by
      the caller (``None`` when it could not be resolved).
    - ``policy_lookup_error``: caller-recorded lookup failure reason
      (registry category absent, reference unresolved). Any non-None value
      forces the ``policy_unavailable`` outcome.
    - ``predicates`` / ``query`` / ``governance_context`` /
      ``execution_scope``: evidence passthrough of the accepted request
      context; ``governance_context`` may carry ``refused_candidates``
      (candidate keys governance refused) which are excluded from
      eligibility BEFORE ranking and recorded as exclusions.

    Raises nothing; every non-success returns a typed outcome classification
    with full evidence.
    """
    if object_type not in SUPPORTED_OBJECT_TYPES:
        # Unreachable through resolve_uses_dependency (validated upstream);
        # fail closed here too so the component contract stands alone.
        evidence = _base_evidence(
            resolution_symbol=resolution_symbol,
            resolver_identity=resolver_identity,
            object_type=object_type,
            selection_policy=selection_policy,
            predicates=predicates,
            query=query,
            execution_scope=execution_scope,
            eligible_keys=[],
            governance_exclusions=[],
        )
        return _policy_invalid(evidence, "object_type_unsupported", requested=object_type)

    refused: list[str] = []
    if governance_context:
        raw_refused = governance_context.get("refused_candidates") or []
        refused = sorted(str(key) for key in raw_refused)
    eligible_keys = sorted(str(key) for key in eligible_candidates if str(key) not in refused)

    evidence = _base_evidence(
        resolution_symbol=resolution_symbol,
        resolver_identity=resolver_identity,
        object_type=object_type,
        selection_policy=selection_policy,
        predicates=predicates,
        query=query,
        execution_scope=execution_scope,
        eligible_keys=eligible_keys,
        governance_exclusions=refused,
    )

    if not eligible_keys:
        evidence["outcome"] = "no_candidate"
        evidence["non_success_classification"] = "no_candidate"
        if refused and governance_context and governance_context.get("all_refused_is_refusal"):
            # Governance emptied the set and the caller declared that this is
            # a governed refusal surface, not an empty discovery surface.
            evidence["outcome"] = "refused"
            evidence["non_success_classification"] = "refused"
        evidence["selection_result_digest"] = _selection_digest(
            selection_policy, None, "no_candidate", evidence
        )
        return CandidateSelectionOutcome(evidence["outcome"], None, evidence)

    if policy_lookup_error:
        evidence["selection_result_digest"] = _selection_digest(
            selection_policy, None, "policy_unavailable", evidence
        )
        return _policy_unavailable(evidence, policy_lookup_error)
    if policy_definition is None:
        evidence["selection_result_digest"] = _selection_digest(
            selection_policy, None, "policy_unavailable", evidence
        )
        return _policy_unavailable(evidence, "policy_definition_absent")

    rejection = _validate_policy_definition(
        dict(policy_definition),
        object_type=object_type,
        eligible_keys=eligible_keys,
        evidence=evidence,
    )
    # The definition itself is recorded before validation so a rejected
    # policy's evidence still carries what was declared.
    evidence["policy_definition"] = _canonical_mapping(policy_definition)
    if rejection is not None:
        evidence["selection_result_digest"] = _selection_digest(
            selection_policy, None, "policy_invalid", evidence
        )
        return rejection

    ranked = _rank_candidates(
        policy_definition,
        eligible_keys=eligible_keys,
        payloads=eligible_candidates,
        evidence=evidence,
    )
    if isinstance(ranked, CandidateSelectionOutcome):
        evidence["selection_result_digest"] = _selection_digest(
            selection_policy, None, "policy_invalid", evidence
        )
        return ranked

    ordered = [key for group in ranked for key in group]
    evidence["ordering_applied"] = {
        "ordering": policy_definition["ordering"],
        "ordering_direction": policy_definition.get("ordering_direction"),
        "ordering_attribute": (
            policy_definition.get("ordering_attribute")
            if policy_definition["ordering"] == "payload_attribute"
            else None
        ),
    }
    evidence["ordered_candidates"] = ordered

    best_group = ranked[0]
    tie_rule = policy_definition["tie_rule"]
    if len(best_group) > 1:
        if tie_rule == "ambiguous":
            evidence["outcome"] = "ambiguous"
            evidence["non_success_classification"] = "ambiguous"
            evidence["tied_candidates"] = sorted(best_group)
            evidence["selection_result_digest"] = _selection_digest(
                selection_policy, None, "ambiguous", evidence
            )
            return CandidateSelectionOutcome("ambiguous", None, evidence)
        # Explicitly declared, deterministic tie rule: lowest canonical key
        # among the equally-ranked top group. Not a silent first-match — the
        # rule, its scope and its effect are recorded in the evidence.
        selected_key = min(best_group)
        evidence["tie_rule_applied"] = tie_rule
        evidence["tied_candidates"] = sorted(best_group)
    else:
        selected_key = best_group[0]

    if selected_key not in eligible_candidates:
        # Defensive: the CSP can only select from the set it was given.
        evidence["outcome"] = "policy_invalid"
        evidence["non_success_classification"] = "policy_invalid"
        evidence["policy_failure_reason"] = "selected_key_outside_candidate_set"
        evidence["selection_result_digest"] = _selection_digest(
            selection_policy, None, "policy_invalid", evidence
        )
        return CandidateSelectionOutcome("policy_invalid", None, evidence)

    evidence["outcome"] = "selected"
    evidence["selected_candidate"] = selected_key
    evidence["selection_basis"] = (
        "policy_tie_rule" if len(best_group) > 1 else "policy_ordering"
    )
    evidence["non_success_classification"] = None
    evidence["selection_result_digest"] = _selection_digest(
        selection_policy, selected_key, "selected", evidence
    )
    return CandidateSelectionOutcome("selected", selected_key, evidence)


def _canonical_mapping(value: Mapping[str, Any] | None) -> dict[str, Any] | None:
    if value is None:
        return None
    from chorais.runtime.canonical import canonicalize

    return canonicalize(dict(value))


def _base_evidence(
    *,
    resolution_symbol: str,
    resolver_identity: str,
    object_type: str,
    selection_policy: str,
    predicates: Mapping[str, Any] | None,
    query: Mapping[str, Any] | None,
    execution_scope: Mapping[str, Any] | None,
    eligible_keys: list[str],
    governance_exclusions: list[str],
) -> dict[str, Any]:
    evidence: dict[str, Any] = {
        "resolution_symbol": str(resolution_symbol),
        "resolver_identity": str(resolver_identity),
        "object_type": str(object_type),
        "query": _canonical_mapping(query),
        "predicates": _canonical_mapping(predicates),
        "selection_policy": str(selection_policy),
        "candidate_set": list(eligible_keys),
        "governance_exclusions": list(governance_exclusions),
        "candidate_set_digest": canonical_digest(
            {
                "object_type": str(object_type),
                "candidates": list(eligible_keys),
                "governance_exclusions": list(governance_exclusions),
            }
        ),
    }
    if execution_scope is not None:
        evidence["execution_scope"] = _canonical_mapping(execution_scope)
    return evidence


def _selection_digest(
    selection_policy: str,
    selected_key: str | None,
    outcome: str,
    evidence: Mapping[str, Any],
) -> str:
    return canonical_digest(
        {
            "selection_policy": selection_policy,
            "policy_definition": evidence.get("policy_definition"),
            "ordering_applied": evidence.get("ordering_applied"),
            "ordered_candidates": evidence.get("ordered_candidates"),
            "tied_candidates": evidence.get("tied_candidates"),
            "tie_rule_applied": evidence.get("tie_rule_applied"),
            "selected_candidate": selected_key,
            "outcome": outcome,
            "candidate_set_digest": evidence.get("candidate_set_digest"),
        }
    )
