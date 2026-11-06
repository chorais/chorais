"""ECOS-CORE Stratum 5 — ADR-0106 Query Surface contract.

Implements the ADR-0106 query-surface, operator-semantics and vocabulary
entry contracts (Class A Runtime Only — expression layer):

- Query Surface concept (§6): an architectural entry point through which the
  eight expressible concept families may be expressed, inspected or traversed
  — without owning any of them (§6.2–§6.3, NR-1).
- Runtime-first surface evaluation gate (§6A): every future language
  capability is classified A (Runtime Only) / B (Existing Chord Extension) /
  C (New Chord Syntax) in that evaluation order. ADR-0106 adopts no Chord
  syntax and ratifies no grammar extension.
- Operator semantics (§10): stable operator meanings (NR-5, §10.2) over
  equivalent inputs; no operator redefines Matching, Filtering, Selection,
  Resolution or Trust Evaluation (§10.3, NR-7).
- Vocabulary entry (§14.4, NR-6): Collection, Traversal, Aggregation,
  Operator, Grammar and Query Surface enter the resolution vocabulary through
  ADR-0106 per ADR-0099 binding rule 3; no parallel vocabulary is created.

Normative boundaries honoured:

- NR-1  Architectural concepts remain owned by their governing ADR; this
        module defines expression only.
- NR-5  Operator meanings remain stable; equivalent inputs produce
        equivalent interpretation.
- NR-6  No parallel vocabulary; §14.4 reconciliation terms only.
- NR-7  Query evaluation never redefines Matching, Filtering, Selection,
        Resolution or Trust Evaluation (P-2, P-3, P-4 compose rather than
        bypass).
- P-5   Grammar is not Architecture: the grammar ownership placeholder is a
        boundary (no parser, no syntax tokens), not an artefact.

This module sits outside the RegistryHub (ADR-0097, §19A). Estate §19C
surfaces are consumed, not touched (see CORE-D2-ADR-0106-SURFACE-DISPOSITIONS.md).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Sequence

__all__ = [
    "QUERY_SURFACE_CONCEPT_FAMILIES",
    "CONCEPT_FAMILY_OWNERS",
    "LANGUAGE_CAPABILITY_CLASSES",
    "LANGUAGE_CAPABILITY_EVALUATION_ORDER",
    "QUERY_SYNTAX_ADOPTED",
    "CHORD_GRAMMAR_EXTENSION_ADOPTED",
    "ADR_0106_VOCABULARY_ENTRIES",
    "ADR_0099_PROTECTED_CONCEPT_TERMS",
    "QUERY_SURFACE_OWNERSHIP_NOTE",
    "NO_SYNTAX_ADOPTED_NOTE",
    "QuerySurfaceContractError",
    "QuerySurfaceOwnershipError",
    "QuerySurfaceMutationError",
    "LanguageClassificationError",
    "OperatorSemanticsError",
    "VocabularyReconciliationError",
    "QuerySurface",
    "QueryOperator",
    "OperatorInterpretation",
    "assert_query_surface_is_expression_only",
    "classify_language_capability",
    "assert_no_chord_syntax_adopted",
    "register_query_operator",
    "interpret_operator",
    "operator_interpretation_stable",
    "vocabulary_term_owner",
    "assert_no_parallel_vocabulary",
]


# §6.2: the eight expressible concept families. Expressible ≠ owned.
QUERY_SURFACE_CONCEPT_FAMILIES: tuple[str, ...] = (
    "IDENTITY",
    "CAPABILITY",
    "TRAIT",
    "RESOURCE",
    "CANDIDATE",
    "TRUST",
    "INTEGRITY",
    "GOVERNANCE",
)

# §6.3 / NR-1 / ADDENDUM-A: concept ownership remains with the governing
# ADR regardless of query access. ADR-0106 owns expression only.
CONCEPT_FAMILY_OWNERS: Mapping[str, str] = {
    "IDENTITY": "ADR-0100",
    "CAPABILITY": "ADR-0102",
    "TRAIT": "ADR-0102",
    "RESOURCE": "ADR-0103",
    "CANDIDATE": "ADR-0104",
    "TRUST": "ADR-0105",
    "INTEGRITY": "ADR-0105",
    "GOVERNANCE": "ADR-0105",
}

QUERY_SURFACE_OWNERSHIP_NOTE = (
    "Concept ownership remains unchanged regardless of query access "
    "(ADR-0106 §6.3, NR-1): a query surface exposes concepts owned by "
    "their governing ADRs and owns none of them."
)

# §6A: runtime-first surface evaluation. Every future language capability
# is classified A/B/C before implementation, evaluated in this order.
LANGUAGE_CAPABILITY_CLASSES: tuple[str, ...] = (
    "A_RUNTIME_ONLY",
    "B_EXISTING_CHORD_EXTENSION",
    "C_NEW_CHORD_SYNTAX",
)

LANGUAGE_CAPABILITY_EVALUATION_ORDER: tuple[str, ...] = (
    "Runtime Only",
    "Existing Chord Extension",
    "New Chord Syntax",
)

# §6A: "ADR-0106 adopts no Chord syntax. ADR-0106 ratifies no Chord grammar
# extensions. Future syntax adoption requires separate authority disposition."
QUERY_SYNTAX_ADOPTED = False
CHORD_GRAMMAR_EXTENSION_ADOPTED = False

NO_SYNTAX_ADOPTED_NOTE = (
    "ADR-0106 adopts no Chord syntax and ratifies no grammar extension "
    "(§6A, §3A, §7.4); future syntax adoption requires a separate authority "
    "disposition. Class A Runtime Only is implemented: expression contracts, "
    "no parser, no grammar tokens."
)

# §14.4 vocabulary entry (ADR-0099 binding rule 3): the six terms entering
# the resolution vocabulary through ADR-0106.
ADR_0106_VOCABULARY_ENTRIES: Mapping[str, str] = {
    "Collection": "ADR-0106",
    "Traversal": "ADR-0106",
    "Aggregation": "ADR-0106",
    "Operator": "ADR-0106",
    "Grammar": "ADR-0106",
    "Query Surface": "ADR-0106",
}

# NR-6 / §14.4 / NR-7: ADR-0099/estate concepts ADR-0106 must never
# re-declare. Filtering ownership remains ADR-0103 (expression ownership
# remains ADR-0106); Matching/Selection/Resolution/Trust remain as below.
ADR_0099_PROTECTED_CONCEPT_TERMS: Mapping[str, str] = {
    "Filtering": "ADR-0103",
    "Resource Filtering": "ADR-0103",
    "Matching": "ADR-0102",
    "Selection": "ADR-0104",
    "Resolution": "ADR-0104",
    "Trust Evaluation": "ADR-0105",
    "Discovery": "ADR-0099",
    "Candidate Set": "ADR-0104",
}


class QuerySurfaceContractError(RuntimeError):
    """Raised when query-surface semantics are violated (§6, §10, §14.4)."""


class QuerySurfaceOwnershipError(QuerySurfaceContractError):
    """Raised when a query surface claims ownership of a queried concept (§6.3, NR-1)."""


class QuerySurfaceMutationError(QuerySurfaceContractError):
    """Raised when a query surface attempts mutation or creation (§13.2)."""


class LanguageClassificationError(QuerySurfaceContractError):
    """Raised when §6A classification discipline is violated."""


class OperatorSemanticsError(QuerySurfaceContractError):
    """Raised when operator semantics are violated (§10, NR-5, NR-7)."""


class VocabularyReconciliationError(QuerySurfaceContractError):
    """Raised when a parallel vocabulary term is declared (NR-6, §14.4)."""


@dataclass(frozen=True)
class QuerySurface:
    """A query surface: the architectural entry point for expression (§6.1).

    A surface exposes exactly one concept family (§6.2) without owning it
    (§6.3): ``exposes`` records the family and its governing ADR by
    reference. The surface is expression-only by construction — no mutation
    verb exists on the type (§13.2; the viewer/operator RBAC distinction of
    §19C is honoured because nothing here mutates).
    """

    surface_id: str
    concept_family: str
    purpose: str
    exposes: tuple[tuple[str, str], ...] = field(default=())

    def __post_init__(self) -> None:
        if not isinstance(self.surface_id, str) or not self.surface_id.strip():
            raise QuerySurfaceContractError(
                "query surface id must be a non-empty string (§6.1)"
            )
        if self.concept_family not in QUERY_SURFACE_CONCEPT_FAMILIES:
            raise QuerySurfaceContractError(
                f"concept family {self.concept_family!r} is not one of the "
                f"§6.2 expressible families {list(QUERY_SURFACE_CONCEPT_FAMILIES)}"
            )
        if not isinstance(self.purpose, str) or not self.purpose.strip():
            raise QuerySurfaceContractError(
                "query surface purpose must be a non-empty string (§6.1)"
            )
        if not self.exposes:
            owner = CONCEPT_FAMILY_OWNERS[self.concept_family]
            object.__setattr__(
                self,
                "exposes",
                ((self.concept_family, owner),),
            )
        for family, owner in self.exposes:
            if family not in QUERY_SURFACE_CONCEPT_FAMILIES:
                raise QuerySurfaceContractError(
                    f"exposed family {family!r} is not a §6.2 expressible family"
                )
            if owner != CONCEPT_FAMILY_OWNERS[family]:
                raise QuerySurfaceOwnershipError(
                    f"query surface {self.surface_id!r} records owner {owner!r} "
                    f"for family {family!r}; ownership remains with "
                    f"{CONCEPT_FAMILY_OWNERS[family]!r} (§6.3, NR-1). "
                    f"{QUERY_SURFACE_OWNERSHIP_NOTE}"
                )

    def describe(self) -> Mapping[str, str]:
        """By-reference description of what the surface exposes (§6.2).

        Exposure is not ownership: the description carries the governing
        ADR beside every family (§6.3).
        """
        return {
            "surface_id": self.surface_id,
            "concept_family": self.concept_family,
            "purpose": self.purpose,
            "exposes": ", ".join(f"{f}:{o}" for f, o in self.exposes),
            "ownership_note": QUERY_SURFACE_OWNERSHIP_NOTE,
        }


def assert_query_surface_is_expression_only(surface: QuerySurface) -> None:
    """Guard: a query surface expresses, inspects and traverses — nothing else.

    Mutation, creation and ownership-transfer attempts are refused loudly
    (§6.3, §13.2). This is the structural no-mutation guarantee backing the
    §19C query-vs-mutate RBAC consumption: expression creates no new
    authorisation path because it performs no mutation at all.
    """
    description = surface.describe()
    for forbidden_verb in ("register", "create", "accept", "reject", "promote", "mutate"):
        if forbidden_verb in description["purpose"].lower().split():
            raise QuerySurfaceMutationError(
                f"query surface {surface.surface_id!r} declares mutation verb "
                f"{forbidden_verb!r}; query surfaces express, inspect and "
                "traverse — they never create, mutate or own (§6.3, §13.2)."
            )


def classify_language_capability(
    capability: str,
    classification: str,
    *,
    evaluated_order: Sequence[str] = (),
) -> str:
    """Classify a future language capability per the §6A gate.

    ``classification`` must be one of the A/B/C classes. The capability is
    rejected outright when classified C (New Chord Syntax): ADR-0106 adopts
    no syntax — C-class adoption requires a separate authority disposition
    (§6A). ``evaluated_order``, when supplied, must state the evaluation
    order that was applied and must equal the ratified order.
    """
    if not isinstance(capability, str) or not capability.strip():
        raise LanguageClassificationError("capability name must be non-empty (§6A)")
    if classification not in LANGUAGE_CAPABILITY_CLASSES:
        raise LanguageClassificationError(
            f"classification {classification!r} is not an §6A class "
            f"{list(LANGUAGE_CAPABILITY_CLASSES)}"
        )
    if evaluated_order and tuple(evaluated_order) != LANGUAGE_CAPABILITY_EVALUATION_ORDER:
        raise LanguageClassificationError(
            f"evaluation order {list(evaluated_order)} does not match the "
            f"ratified §6A order {list(LANGUAGE_CAPABILITY_EVALUATION_ORDER)}"
        )
    if classification == "C_NEW_CHORD_SYNTAX":
        raise LanguageClassificationError(
            f"capability {capability!r} classified C (New Chord Syntax): "
            f"ADOPTION REFUSED. {NO_SYNTAX_ADOPTED_NOTE}"
        )
    return classification


def assert_no_chord_syntax_adopted() -> None:
    """Guard: no Chord syntax or grammar extension is adopted (§6A).

    The implementation is Class A Runtime Only; this guard is the §6A
    posture check used by validation (AC-0106-16).
    """
    if QUERY_SYNTAX_ADOPTED or CHORD_GRAMMAR_EXTENSION_ADOPTED:
        raise LanguageClassificationError(NO_SYNTAX_ADOPTED_NOTE)


@dataclass(frozen=True)
class OperatorInterpretation:
    """The deterministic interpretation produced by one operator (§10.2)."""

    operator_name: str
    interpretation: str
    consumed: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if not isinstance(self.operator_name, str) or not self.operator_name.strip():
            raise OperatorSemanticsError("operator name must be non-empty (§10)")
        if not isinstance(self.interpretation, str) or not self.interpretation.strip():
            raise OperatorSemanticsError(
                "operator interpretation must be non-empty (§10.2): equivalent "
                "inputs produce equivalent interpretation"
            )


@dataclass(frozen=True)
class QueryOperator:
    """A query operator with a stable meaning (§10, NR-5).

    ``semantics`` is a pure, deterministic function from an input payload to
    an interpretation string. Operator meanings remain stable: the same
    operator applied to equivalent inputs yields the same interpretation
    (§10.2). Operators never redefine architectural concepts (§10.3, NR-7):
    the registry refuses operator names duplicating protected concept terms.
    """

    name: str
    description: str
    semantics: Callable[[Any], str]

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise OperatorSemanticsError("operator name must be non-empty (§10)")
        if not callable(self.semantics):
            raise OperatorSemanticsError(
                f"operator {self.name!r} semantics must be a deterministic "
                "callable (§10.2)"
            )
        if not isinstance(self.description, str) or not self.description.strip():
            raise OperatorSemanticsError("operator description must be non-empty (§10)")
        if self.name in ADR_0099_PROTECTED_CONCEPT_TERMS:
            raise OperatorSemanticsError(
                f"operator name {self.name!r} duplicates a protected concept "
                f"term owned by {ADR_0099_PROTECTED_CONCEPT_TERMS[self.name]!r}; "
                "operators do not redefine architectural concepts (§10.3, NR-7)"
            )


def register_query_operator(operator: QueryOperator) -> QueryOperator:
    """Admit an operator into the ADR-0106 expression layer (§10.3, NR-7).

    Registration re-runs the protected-term refusal so parallel-vocabulary
    operators can never enter the expression layer.
    """
    if operator.name in ADR_0099_PROTECTED_CONCEPT_TERMS:
        raise OperatorSemanticsError(
            f"operator name {operator.name!r} duplicates a protected concept "
            f"term owned by {ADR_0099_PROTECTED_CONCEPT_TERMS[operator.name]!r}; "
            "operators do not redefine architectural concepts (§10.3, NR-7)"
        )
    return operator


def interpret_operator(operator: QueryOperator, payload: Any) -> OperatorInterpretation:
    """Apply an operator to a payload, producing its interpretation (§10.2).

    The semantics callable must be deterministic: equivalent inputs produce
    equivalent interpretation. Non-string interpretations are refused loudly.
    """
    interpretation = operator.semantics(payload)
    if not isinstance(interpretation, str) or not interpretation.strip():
        raise OperatorSemanticsError(
            f"operator {operator.name!r} produced a non-interpretation for its "
            "payload; operator meanings must remain stable and non-empty (§10.2)"
        )
    return OperatorInterpretation(
        operator_name=operator.name,
        interpretation=interpretation,
    )


def operator_interpretation_stable(
    operator: QueryOperator,
    equivalent_payloads: Sequence[Any],
) -> bool:
    """Verify operator stability across equivalent inputs (§10.2, NR-5).

    Every payload in ``equivalent_payloads`` must produce the same
    interpretation; divergence is an operator-semantics violation.
    """
    if not equivalent_payloads:
        raise OperatorSemanticsError(
            "operator stability requires at least one equivalent payload (§10.2)"
        )
    interpretations = {
        interpret_operator(operator, payload).interpretation
        for payload in equivalent_payloads
    }
    if len(interpretations) != 1:
        raise OperatorSemanticsError(
            f"operator {operator.name!r} produced divergent interpretations "
            f"({len(interpretations)}) over equivalent inputs; operator "
            "meanings must remain stable (§10.2, NR-5)"
        )
    return True


def vocabulary_term_owner(term: str) -> str:
    """Return the owning ADR for a vocabulary term (§14.3, §14.4, NR-6).

    ADR-0106-owned terms return "ADR-0106"; protected concept terms return
    their governing ADR. Unknown terms raise loudly — vocabulary silence is
    not permitted (NR-6: no parallel vocabulary may be created silently).
    """
    if term in ADR_0106_VOCABULARY_ENTRIES:
        return ADR_0106_VOCABULARY_ENTRIES[term]
    if term in ADR_0099_PROTECTED_CONCEPT_TERMS:
        return ADR_0099_PROTECTED_CONCEPT_TERMS[term]
    raise VocabularyReconciliationError(
        f"vocabulary term {term!r} has no recorded owner; introducing a new "
        "language term requires an explicit ADR-0106 vocabulary entry (§14.4) "
        "or the concept's governing ADR (NR-6, ADR-0099 binding rule 3)"
    )


def assert_no_parallel_vocabulary(term: str, claimed_owner: str) -> str:
    """Guard: refuse parallel-vocabulary declarations (NR-6, §14.4).

    A term already owned elsewhere (e.g. Filtering by ADR-0103) cannot be
    re-declared under a new owner. Language-level filtering expressions
    express ADR-0099 Filtering; expression ownership remains ADR-0106,
    Filtering ownership remains ADR-0103 (§14.4).
    """
    recorded = ADR_0106_VOCABULARY_ENTRIES.get(term) or ADR_0099_PROTECTED_CONCEPT_TERMS.get(term)
    if recorded is None:
        raise VocabularyReconciliationError(
            f"term {term!r} has no recorded vocabulary owner; parallel "
            "vocabulary cannot be created from an unrecorded term (NR-6)"
        )
    if claimed_owner != recorded:
        raise VocabularyReconciliationError(
            f"term {term!r} is owned by {recorded!r}; re-declaration under "
            f"{claimed_owner!r} would create a parallel vocabulary term (NR-6, "
            "§14.4)"
        )
    return recorded