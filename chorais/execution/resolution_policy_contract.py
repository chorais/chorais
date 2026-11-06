"""ECOS-CORE Stratum 3 — ADR-0104 Resolution Policy Contract (OQ-7 adopted outcome).

Elevated to a first-class deliverable by the ECOS-CORE authority (Stratum 3
commission): created and persisted **before** broader ADR-0104 implementation.
It records the authority-approved OQ-7 resolution policy model
(AD-ECOS-CORE-OQ7-01 Decision B) as an explicit, executable artefact so the
adopted resolution behaviour can be unit-, integration-, golden- and dark-
tested under the ECOS-CORE validation model (CORE-R3/CORE-R5).

## Adopted resolution layering (verbatim authority policy)

    Governance
        ↓
    Intent
    Node Defaults
    ↓
    Fallback

This ordering describes Constraint, Selection, Default Selection and Failure
Recovery respectively. It does not imply that every layer performs final
candidate selection.

    Governance   defines   what is permitted
    Intent       defines   what is desired
    Node Defaults define  what happens when no desire has been expressed
    Fallback     defines   what happens when execution cannot continue

Resolution semantics (adopted interpretation):

    Governance   produces   Admissible Candidate Set
    Intent       selects    within that set
    Defaults     assist     when intent is unavailable
    Fallback     recovers    when execution cannot continue

    Governance constrains.
    Intent chooses.
    Defaults assist.
    Fallback recovers.

## Governance Preservation Rule (verbatim authority formulation)

Fallback behaviour:

    MUST NOT
    CANNOT
    SHALL NOT

override, weaken, bypass or supersede governance constraints. Fallback
operates only within the governance-approved candidate space. Governance
remains the ultimate constraint boundary throughout candidate resolution. At
no point may fallback behaviour admit a candidate previously excluded by
governance.

Permissible fallback behaviour: fallback may relax preferences, relax
defaults, relax intent requirements and choose alternate candidates —
provided the resulting candidate remains governance-compliant. Example:
governance conditions "Trusted Providers Only" (mandatory) and "Local
Preferred" (preferred); intent "Lowest Cost" finds no local candidate —
fallback may select a trusted non-local candidate. Governance is preserved;
only the operational preference degraded.

## Constraint classification (verbatim authority examples)

Mandatory constraints remain binding through Selection, Defaults, Fallback
and Execution:

    Trusted Provider
    Approved Capability
    Integrity Requirements
    Admission Rules

Preferred constraints may degrade during resolution if required to preserve
execution:

    Local Preferred
    Cheapest Preferred
    Fastest Preferred
    Lowest Latency Preferred

## Terminal resolution outcomes (verbatim authority position)

A valid terminal outcome of candidate selection is:

    NO VALID CANDIDATE
    EXECUTION STOPPED
    SCENA FROZEN

where no governance-compliant candidate can be produced. The resolution
engine is not required to produce a candidate. The resolution engine is
required to produce a Correct Outcome. If the only governance-compliant
result is No Execution, then No Execution is the correct result.

## Normative boundaries honoured

- NR-1  Candidate Sets are architectural concepts, not implementation details.
- NR-2  Selection consumes candidate sets; it never redefines candidate
        production (that remains Matching / Resource Filtering, ADR-0102/0103).
- NR-3  Resolution consumes Selection; Admission follows Resolution.
- NR-5  Failure outcomes are first-class; this contract makes No Valid
        Candidate / Execution Stopped / Scena Frozen explicit vocabulary.
- NR-6  Equivalent inputs produce equivalent outcomes; every rule here is
        deterministic.
- NR-7  Replayability: the layer precedence and constraint classifications
        recorded here are decision inputs, frozen into resolution records.
- NR-8  Trust is external; this contract performs no trust evaluation.
- §15A  Selection / Resolution / Admission are not hub-owned; this module
        sits outside the RegistryHub (ADR-0097).

Dark-test hooks DT-0104-01..03 (authority-mandated) exercise this contract's
enforcement functions; behavioural validation is AS-T2-D7-equivalent work
under CORE-D6/CORE-D7 (see tests/unit/test_ecoscore_resolution_pipeline.py
and tests/dark/test_ecoscore_resolution_pipeline_dark.py).
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Mapping

__all__ = [
    "POLICY_LAYER_PRECEDENCE",
    "GOVERNANCE_PRESERVATION_RULE",
    "MANDATORY_CONSTRAINT_KINDS",
    "PREFERRED_CONSTRAINT_KINDS",
    "NODE_DEFAULTS_ACTIVATION_CONDITIONS",
    "FALLBACK_ACTIVATION_CONDITIONS",
    "TERMINAL_OUTCOME_CANDIDATE_SELECTED",
    "TERMINAL_OUTCOME_NO_VALID_CANDIDATE",
    "TERMINAL_OUTCOME_EXECUTION_STOPPED",
    "TERMINAL_OUTCOME_SCENA_FROZEN",
    "VALID_TERMINAL_OUTCOMES",
    "PolicyLayer",
    "ConstraintClassification",
    "ResolutionPolicyError",
    "GovernancePreservationBreach",
    "LayerActivationViolation",
    "ConstraintVocabularyError",
    "ResolutionConstraint",
    "ResolutionPolicyContract",
    "DEFAULT_RESOLUTION_POLICY_CONTRACT",
    "classify_constraint",
    "assert_fallback_within_governance",
    "assert_mandatory_constraints_binding",
    "assert_node_defaults_activation",
    "assert_defaults_do_not_override_intent",
    "assert_fallback_activation",
    "assert_valid_terminal_outcome",
]


# ---------------------------------------------------------------------------
# Layer precedence (OQ-7 adopted ordering)
# ---------------------------------------------------------------------------

POLICY_LAYER_PRECEDENCE: tuple[str, ...] = (
    "governance",
    "intent",
    "node_defaults",
    "fallback",
)


class PolicyLayer(str, Enum):
    """The four resolution policy layers in adopted precedence order."""

    GOVERNANCE = "governance"
    INTENT = "intent"
    NODE_DEFAULTS = "node_defaults"
    FALLBACK = "fallback"


# ---------------------------------------------------------------------------
# Governance Preservation Rule — verbatim authority formulation
# ---------------------------------------------------------------------------

GOVERNANCE_PRESERVATION_RULE = (
    "Fallback behaviour MUST NOT, CANNOT and SHALL NOT override, weaken, "
    "bypass or supersede governance constraints. Fallback operates only "
    "within the governance-approved candidate space. Governance remains the "
    "ultimate constraint boundary throughout candidate resolution. At no "
    "point may fallback behaviour admit a candidate previously excluded by "
    "governance."
)


# ---------------------------------------------------------------------------
# Constraint classification — authority-named controlled vocabulary
# ---------------------------------------------------------------------------

class ConstraintClassification(str, Enum):
    """Mandatory constraints bind through all layers; preferred may degrade."""

    MANDATORY = "MANDATORY"
    PREFERRED = "PREFERRED"


MANDATORY_CONSTRAINT_KINDS: frozenset[str] = frozenset(
    {
        "trusted_provider",
        "approved_capability",
        "integrity_requirements",
        "admission_rules",
    }
)

PREFERRED_CONSTRAINT_KINDS: frozenset[str] = frozenset(
    {
        "local_preferred",
        "cheapest_preferred",
        "fastest_preferred",
        "lowest_latency_preferred",
    }
)


# ---------------------------------------------------------------------------
# Layer activation conditions
# ---------------------------------------------------------------------------

NODE_DEFAULTS_ACTIVATION_CONDITIONS: frozenset[str] = frozenset(
    {
        "no_intent_expressed",
        "intent_is_silent",
        "intent_cannot_produce_deterministic_result",
    }
)

FALLBACK_ACTIVATION_CONDITIONS: frozenset[str] = frozenset(
    {
        "execution_cannot_continue",
        "no_valid_deterministic_outcome_reachable",
    }
)


# ---------------------------------------------------------------------------
# Terminal resolution outcomes — all equally valid
# ---------------------------------------------------------------------------

TERMINAL_OUTCOME_CANDIDATE_SELECTED = "CANDIDATE_SELECTED"
TERMINAL_OUTCOME_NO_VALID_CANDIDATE = "NO_VALID_CANDIDATE"
TERMINAL_OUTCOME_EXECUTION_STOPPED = "EXECUTION_STOPPED"
TERMINAL_OUTCOME_SCENA_FROZEN = "SCENA_FROZEN"

VALID_TERMINAL_OUTCOMES: frozenset[str] = frozenset(
    {
        TERMINAL_OUTCOME_CANDIDATE_SELECTED,
        TERMINAL_OUTCOME_NO_VALID_CANDIDATE,
        TERMINAL_OUTCOME_EXECUTION_STOPPED,
        TERMINAL_OUTCOME_SCENA_FROZEN,
    }
)


# ---------------------------------------------------------------------------
# Errors (loud failure posture, §11.3 / surface 7 style)
# ---------------------------------------------------------------------------

class ResolutionPolicyError(RuntimeError):
    """Raised when resolution policy semantics are violated."""


class GovernancePreservationBreach(ResolutionPolicyError):
    """Raised when fallback would admit a governance-excluded candidate.

    This is the enforcement boundary of the Governance Preservation Rule:
    the breach never occurs — it is loudly refused before it can occur.
    """


class LayerActivationViolation(ResolutionPolicyError):
    """Raised when a policy layer activates outside its authority conditions."""


class ConstraintVocabularyError(ResolutionPolicyError):
    """Raised when a constraint kind is outside the authority-controlled vocabulary."""


# ---------------------------------------------------------------------------
# Contract carriers
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ResolutionConstraint:
    """A classified resolution constraint.

    ``kind`` must be a member of the authority-controlled vocabulary
    (mandatory or preferred). ``classification`` is derived, never asserted:
    a constraint cannot reclassify itself out of its kind.
    """

    kind: str
    description: str = ""

    def __post_init__(self) -> None:
        classify_constraint(self.kind)


@dataclass(frozen=True)
class ResolutionPolicyContract:
    """Executable record of the authority-approved OQ-7 resolution policy.

    Carried as a decision input by the selection/resolution stages and frozen
    into resolution records so replay is reconstructable offline (NR-7).
    """

    policy_layer_precedence: tuple[str, ...] = POLICY_LAYER_PRECEDENCE
    governance_preservation_rule: str = GOVERNANCE_PRESERVATION_RULE
    mandatory_constraint_kinds: frozenset[str] = MANDATORY_CONSTRAINT_KINDS
    preferred_constraint_kinds: frozenset[str] = PREFERRED_CONSTRAINT_KINDS
    node_defaults_activation_conditions: frozenset[str] = NODE_DEFAULTS_ACTIVATION_CONDITIONS
    fallback_activation_conditions: frozenset[str] = FALLBACK_ACTIVATION_CONDITIONS
    valid_terminal_outcomes: frozenset[str] = VALID_TERMINAL_OUTCOMES
    source: str = "AD-ECOS-CORE-OQ7-01 Decision B (ECOS-CORE Stratum 3 authority direction)"

    def __post_init__(self) -> None:
        if self.policy_layer_precedence != POLICY_LAYER_PRECEDENCE:
            raise ResolutionPolicyError(
                "Resolution policy layer precedence is authority-fixed "
                f"{POLICY_LAYER_PRECEDENCE!r}; got "
                f"{self.policy_layer_precedence!r}. The ordering is not "
                "caller-configurable (AD-ECOS-CORE-OQ7-01)."
            )
        unknown_mandatory = self.mandatory_constraint_kinds - MANDATORY_CONSTRAINT_KINDS
        unknown_preferred = self.preferred_constraint_kinds - PREFERRED_CONSTRAINT_KINDS
        if unknown_mandatory or unknown_preferred:
            raise ConstraintVocabularyError(
                "Resolution policy constraint vocabulary is authority-controlled; "
                f"unknown kinds: mandatory={sorted(unknown_mandatory)!r}, "
                f"preferred={sorted(unknown_preferred)!r}"
            )


DEFAULT_RESOLUTION_POLICY_CONTRACT = ResolutionPolicyContract()


# ---------------------------------------------------------------------------
# Enforcement functions
# ---------------------------------------------------------------------------

def classify_constraint(kind: str) -> ConstraintClassification:
    """Return the authority classification for a constraint kind.

    Unknown kinds are loudly rejected: the vocabulary is controlled, not a
    free-form string surface (NR-1 posture; CORE_CAPABILITY_VOCABULARY style).
    """
    if kind in MANDATORY_CONSTRAINT_KINDS:
        return ConstraintClassification.MANDATORY
    if kind in PREFERRED_CONSTRAINT_KINDS:
        return ConstraintClassification.PREFERRED
    raise ConstraintVocabularyError(
        f"Unknown resolution constraint kind {kind!r}. Mandatory kinds: "
        f"{sorted(MANDATORY_CONSTRAINT_KINDS)}. Preferred kinds: "
        f"{sorted(PREFERRED_CONSTRAINT_KINDS)}."
    )


def assert_fallback_within_governance(
    *,
    governance_admissible: bool,
    candidate_ref: str,
    fallback_reason: str,
) -> None:
    """Enforce the Governance Preservation Rule on a fallback candidate.

    ``governance_admissible`` is the caller's evaluation of the candidate
    against the governance-approved candidate space (the admissible-set
    predicate). If the candidate is not admissible, fallback is loudly
    refused: a previously governance-excluded candidate can never be admitted
    by fallback. The caller is expected to record the loud refusal as the
    resolution outcome (e.g. EXECUTION_STOPPED with a replayable reason).
    """
    if not governance_admissible:
        raise GovernancePreservationBreach(
            "Governance Preservation Rule breach refused: fallback candidate "
            f"{candidate_ref!r} is not within the governance-approved candidate "
            "space (governance_admissible=False). Fallback MUST NOT, CANNOT and "
            "SHALL NOT admit a candidate previously excluded by governance "
            f"(fallback_reason={fallback_reason!r}). Record EXECUTION_STOPPED "
            "with a replayable reason instead."
        )


def assert_mandatory_constraints_binding(
    *,
    candidate_ref: str,
    satisfied: Mapping[str, bool],
) -> None:
    """Assert every mandatory constraint holds for a candidate at any layer.

    ``satisfied`` maps mandatory constraint kinds to booleans. Mandatory
    constraints remain binding through Selection, Defaults, Fallback and
    Execution; preferred constraints are never accepted here.
    """
    for kind, ok in dict(satisfied).items():
        classification = classify_constraint(kind)
        if classification is not ConstraintClassification.MANDATORY:
            raise ResolutionPolicyError(
                f"Constraint kind {kind!r} is {classification.value}; only "
                "MANDATORY constraints participate in binding checks. "
                "Preferred constraints may degrade to preserve execution."
            )
        if not ok:
            raise GovernancePreservationBreach(
                f"Mandatory constraint {kind!r} unsatisfied for candidate "
                f"{candidate_ref!r}. Mandatory constraints remain binding "
                "through Selection, Defaults, Fallback and Execution; no "
                "layer may waive them."
            )


def assert_node_defaults_activation(
    *,
    intent_present: bool,
    intent_deterministic: bool | None,
) -> None:
    """Node Defaults activate only when intent is absent or non-deterministic."""
    if intent_present and intent_deterministic is True:
        raise LayerActivationViolation(
            "Node Defaults may not activate when an explicit, deterministic "
            "Intent exists. Node Defaults may not override, narrow or replace "
            "an explicit intent policy (AD-ECOS-CORE-OQ7-01)."
        )


def assert_defaults_do_not_override_intent(
    *,
    intent_expressed: str | None,
    defaults_candidate_ref: str,
) -> None:
    """Explicit intent must win over node-default selection."""
    if intent_expressed is not None and intent_expressed != "":
        raise LayerActivationViolation(
            "Node Defaults may not override explicit Intent: an intent "
            f"({intent_expressed!r}) is expressed, so default selection of "
            f"{defaults_candidate_ref!r} is forbidden. Defaults activate only "
            "when no intent exists, the intent is silent, or the intent cannot "
            "produce a deterministic result."
        )


def assert_fallback_activation(*, condition: str) -> None:
    """Fallback is recovery behaviour, not selection behaviour."""
    if condition not in FALLBACK_ACTIVATION_CONDITIONS:
        raise LayerActivationViolation(
            f"Unknown fallback activation condition {condition!r}. Fallback "
            "activates only when execution cannot continue or no valid "
            "deterministic outcome can be reached from the preceding layers "
            f"({sorted(FALLBACK_ACTIVATION_CONDITIONS)})."
        )


def assert_valid_terminal_outcome(*, outcome: str) -> None:
    """Candidate Selected and the three non-execution outcomes are equally valid."""
    if outcome not in VALID_TERMINAL_OUTCOMES:
        raise ResolutionPolicyError(
            f"Unknown terminal resolution outcome {outcome!r}. Valid outcomes: "
            f"{sorted(VALID_TERMINAL_OUTCOMES)}. A non-execution outcome "
            "(NO_VALID_CANDIDATE / EXECUTION_STOPPED / SCENA_FROZEN) is an "
            "equally valid terminal result where no governance-compliant "
            "candidate can be produced; No Execution is then the correct "
            "outcome."
        )
