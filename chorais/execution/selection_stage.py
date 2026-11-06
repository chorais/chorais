"""ECOS-CORE Stratum 3 — ADR-0104 Selection stage.

Implements Selection over a realised Candidate Set (ADR-0104 §8, §9; digest
NR-1–NR-6), participating in the authority-approved OQ-7 policy model via the
Resolution Policy Contract (AD-ECOS-CORE-OQ7-01 Decision B):

    Governance   produces   Admissible Candidate Set
    Intent       selects    within that set
    Defaults     assist     when intent is unavailable
    Fallback     recovers    when execution cannot continue

Selection performs the Governance → Intent → Node Defaults layers. Fallback
is **recovery behaviour owned by the resolution stage** (§11.4): selection
records whether fallback is eligible, and never performs it.

Normative boundaries honoured:

- NR-2  Selection consumes candidate sets; it never redefines candidate
        production. Upstream producers remain Matching (ADR-0102) and
        Resource Filtering (ADR-0103).
- NR-3  This stage does not resolve. Resolution consumes the Selection
        Result (``resolution_stage``).
- NR-6  Selection is deterministic: equivalent inputs produce equivalent
        outcomes (§8.4 — determinism begins at Selection). No randomness,
        no wall-clock, no ambient state.
- NR-8  Trust is external and Governance is received as evidence: this stage
        never evaluates governance or trust itself. The admissible set is a
        caller-supplied evidence carrier produced by governance surfaces
        consumed by reference (§21 surfaces 2–4).
- OQ-7  Node Defaults activate only when no intent exists, the intent is
        silent, or the intent cannot produce a deterministic result; defaults
        never override, narrow or replace an explicit intent policy.
        Mandatory constraints remain binding at every layer (the admissible
        set is the binding boundary); preferred constraints may degrade.
- §15A  Selection is not hub-owned; this module sits outside the RegistryHub
        (ADR-0097).

This module sits outside the RegistryHub (ADR-0097, §15A). See
CORE-D2-ADR-0104-SURFACE-DISPOSITIONS.md for the §21 estate inventory.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping

from chorais.execution.candidate_set_contract import (
    CandidateSet,
    CandidateSetLifecycle,
    CandidateSetContractError,
)
from chorais.execution.resolution_policy_contract import (
    DEFAULT_RESOLUTION_POLICY_CONTRACT,
    ResolutionPolicyContract,
    ResolutionPolicyError,
    assert_node_defaults_activation,
)

__all__ = [
    "SELECTION_LAYER_GOVERNANCE",
    "SELECTION_LAYER_INTENT",
    "SELECTION_LAYER_NODE_DEFAULTS",
    "SELECTION_LAYER_NONE",
    "INTENT_MODE_ABSENT",
    "INTENT_MODE_SILENT",
    "INTENT_MODE_EXPRESSED",
    "GovernanceAdmissibility",
    "IntentDirective",
    "SelectionStageError",
    "IntentAmbiguityError",
    "SelectionResult",
    "select_candidate",
]


SELECTION_LAYER_GOVERNANCE = "governance"
SELECTION_LAYER_INTENT = "intent"
SELECTION_LAYER_NODE_DEFAULTS = "node_defaults"
SELECTION_LAYER_NONE = "none"

INTENT_MODE_ABSENT = "absent"
INTENT_MODE_SILENT = "silent"
INTENT_MODE_EXPRESSED = "expressed"

_VALID_INTENT_MODES = (INTENT_MODE_ABSENT, INTENT_MODE_SILENT, INTENT_MODE_EXPRESSED)


class SelectionStageError(RuntimeError):
    """Raised when selection semantics are violated (§8, NR-2/NR-3/NR-6)."""


class IntentAmbiguityError(SelectionStageError):
    """Raised when an expressed intent cannot be interpreted deterministically."""


@dataclass(frozen=True)
class GovernanceAdmissibility:
    """Evidence carrier for the governance-produced admissible candidate set.

    Received, never computed: the pipeline performs no governance evaluation
    (NR-8; §21 surfaces consumed by reference). Every candidate excluded from
    the admissible set must carry a recorded reason — evidence discipline.
    """

    admissible_refs: frozenset[str]
    exclusion_reasons: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        invalid = set(self.exclusion_reasons) & set(self.admissible_refs)
        if invalid:
            raise SelectionStageError(
                "Governance exclusion reasons may only be recorded for "
                f"non-admissible candidates; got reasons for {sorted(invalid)!r}."
            )


@dataclass(frozen=True)
class IntentDirective:
    """An intent expression: what is desired (OQ-7 Decision B).

    Modes:

    - ``absent``:    no intent expressed — node defaults eligible.
    - ``silent``:    intent present but silent — node defaults eligible.
    - ``expressed``: an explicit policy. With ``ranked_refs`` the intent is
      deterministic (highest-ranked admissible candidate). With an empty
      ``ranked_refs`` the intent cannot produce a deterministic result —
      node defaults eligible under that ratified condition.
    """

    mode: str
    policy: str = ""
    ranked_refs: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if self.mode not in _VALID_INTENT_MODES:
            raise SelectionStageError(
                f"Unknown intent mode {self.mode!r}; valid modes: "
                f"{list(_VALID_INTENT_MODES)}."
            )
        if self.mode == INTENT_MODE_EXPRESSED and self.ranked_refs:
            if len(set(self.ranked_refs)) != len(self.ranked_refs):
                raise IntentAmbiguityError(
                    "Expressed intent carries duplicate ranked references "
                    f"{list(self.ranked_refs)!r}: an ambiguous intent cannot "
                    "be interpreted deterministically (NR-6, §8.4)."
                )


@dataclass(frozen=True)
class SelectionResult:
    """The output of Selection (§9: Selected Candidate + Selection Evidence).

    ``selection_layer`` records which layer produced the outcome:
    ``governance`` (no admissible candidate), ``intent``, ``node_defaults`` or
    ``none`` (selection incomplete with fallback eligibility recorded).
    """

    frozen_ordering: tuple[str, ...]
    admissible_set: tuple[str, ...]
    governance_exclusions: tuple[str, ...]
    selected_ref: str | None
    selection_layer: str
    fallback_eligible: bool
    evidence: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        if self.selection_layer not in (
            SELECTION_LAYER_GOVERNANCE,
            SELECTION_LAYER_INTENT,
            SELECTION_LAYER_NODE_DEFAULTS,
            SELECTION_LAYER_NONE,
        ):
            raise SelectionStageError(f"Unknown selection layer {self.selection_layer!r}.")
        if self.selected_ref is not None:
            if self.selection_layer not in (SELECTION_LAYER_INTENT, SELECTION_LAYER_NODE_DEFAULTS):
                raise SelectionStageError(
                    f"A selected candidate requires the intent or node-defaults "
                    f"layer; layer {self.selection_layer!r} cannot select."
                )
            if self.selected_ref not in self.admissible_set:
                raise SelectionStageError(
                    f"Selected candidate {self.selected_ref!r} is not in the "
                    "governance-admissible set: selection operates only "
                    "within the governance-approved candidate space "
                    "(Governance Preservation Rule, AD-ECOS-CORE-OQ7-01)."
                )
        else:
            if self.selection_layer in (SELECTION_LAYER_INTENT, SELECTION_LAYER_NODE_DEFAULTS):
                raise SelectionStageError(
                    f"Selection layer {self.selection_layer!r} recorded with "
                    "no selected candidate."
                )


def select_candidate(
    candidate_set: CandidateSet,
    *,
    governance: GovernanceAdmissibility,
    intent: IntentDirective,
    node_default_ref: str | None = None,
    policy_contract: ResolutionPolicyContract = DEFAULT_RESOLUTION_POLICY_CONTRACT,
) -> SelectionResult:
    """Select within the governance-approved candidate space (§8, OQ-7).

    Layer behaviour (in adopted precedence order):

    1. **Governance** filters the frozen ordering down to the admissible
       candidate set. An empty admissible set is terminal: no fallback can
       recover it, because fallback operates only within the
       governance-approved candidate space — ``NO_VALID_CANDIDATE`` is then
       the correct outcome (recorded for the resolution stage).
    2. **Intent** selects the highest-ranked admissible candidate from an
       expressed, deterministic intent. If the intent's ranking does not
       intersect the admissible set, the intent fails and fallback becomes
       eligible (fallback may relax intent requirements, never governance).
    3. **Node Defaults** activate only when no intent exists, the intent is
       silent, or the intent cannot produce a deterministic result. The
       default candidate must itself be admissible: mandatory constraints
       remain binding at the defaults layer.
    """
    if policy_contract is not DEFAULT_RESOLUTION_POLICY_CONTRACT:
        # The contract is a frozen decision input; per-instance variants are
        # rejected: the layer precedence and vocabularies are authority-fixed.
        raise ResolutionPolicyError(
            "Selection requires the authority-fixed Resolution Policy "
            "Contract (DEFAULT_RESOLUTION_POLICY_CONTRACT); caller-supplied "
            "variants would rewrite ratified OQ-7 policy."
        )
    if candidate_set.lifecycle is CandidateSetLifecycle.UNREALISED:
        raise CandidateSetContractError(
            "Selection over an unrealised candidate set is invalid (§7.3): "
            "realise the set from upstream producer output first (NR-2)."
        )
    if candidate_set.lifecycle is CandidateSetLifecycle.REALISED_EMPTY:
        return SelectionResult(
            frozen_ordering=(),
            admissible_set=(),
            governance_exclusions=(),
            selected_ref=None,
            selection_layer=SELECTION_LAYER_GOVERNANCE,
            fallback_eligible=False,
            evidence=(
                "candidate set realised empty (§7.3, NR-5): no candidates "
                "were produced upstream; fallback is not eligible because "
                "fallback operates only within the governance-approved "
                "candidate space",
            ),
        )

    ordering = candidate_set.frozen_ordering
    evidence: list[str] = []

    # 1. Governance produces the admissible candidate set (filter/constrain/
    #    eliminate — it does not select a winner).
    unresolved_exclusions = [
        ref
        for ref in ordering
        if ref not in governance.admissible_refs and ref not in governance.exclusion_reasons
    ]
    if unresolved_exclusions:
        raise SelectionStageError(
            "Every governance-excluded candidate must carry a recorded "
            f"exclusion reason; missing reasons for {unresolved_exclusions!r} "
            "(evidence discipline, NR-7)."
        )
    admissible = tuple(ref for ref in ordering if ref in governance.admissible_refs)
    exclusions = tuple(
        f"{ref}: {governance.exclusion_reasons.get(ref, 'governance-excluded')}"
        for ref in ordering
        if ref not in governance.admissible_refs
    )
    evidence.append(
        f"governance layer: admissible set {list(admissible)!r} from frozen "
        f"ordering {list(ordering)!r} (governance produces the admissible "
        "candidate set; it does not select a winner)"
    )
    if not admissible:
        return SelectionResult(
            frozen_ordering=ordering,
            admissible_set=(),
            governance_exclusions=exclusions,
            selected_ref=None,
            selection_layer=SELECTION_LAYER_GOVERNANCE,
            fallback_eligible=False,
            evidence=tuple(
                evidence
                + [
                    "governance layer eliminated every candidate: the "
                    "governance-approved candidate space is empty; NO_VALID_"
                    "CANDIDATE is the correct outcome and fallback is not "
                    "eligible (fallback MUST NOT, CANNOT and SHALL NOT admit "
                    "a previously governance-excluded candidate)",
                ]
            ),
        )

    # 2. Intent performs selection within the admissible set.
    if intent.mode == INTENT_MODE_EXPRESSED and intent.ranked_refs:
        for ranked_ref in intent.ranked_refs:
            if ranked_ref in admissible:
                evidence.append(
                    f"intent layer: selected {ranked_ref!r} (highest-ranked "
                    "admissible candidate from the expressed intent ranking "
                    f"{list(intent.ranked_refs)!r})"
                )
                return SelectionResult(
                    frozen_ordering=ordering,
                    admissible_set=admissible,
                    governance_exclusions=exclusions,
                    selected_ref=ranked_ref,
                    selection_layer=SELECTION_LAYER_INTENT,
                    fallback_eligible=False,
                    evidence=tuple(evidence),
                )
        evidence.append(
            "intent layer: expressed intent ranking "
            f"{list(intent.ranked_refs)!r} does not intersect the admissible "
            "set; intent failed — fallback eligible (fallback may relax "
            "intent requirements within the governance-approved candidate "
            "space)"
        )
        return SelectionResult(
            frozen_ordering=ordering,
            admissible_set=admissible,
            governance_exclusions=exclusions,
            selected_ref=None,
            selection_layer=SELECTION_LAYER_NONE,
            fallback_eligible=True,
            evidence=tuple(evidence),
        )

    # 3. Node Defaults: activation conditions enforced by the policy contract.
    if node_default_ref is not None:
        conditions = {
            INTENT_MODE_ABSENT: "no_intent_expressed",
            INTENT_MODE_SILENT: "intent_is_silent",
        }
        activation_condition = conditions.get(intent.mode)
        if activation_condition is None:
            # Expressed intent without a usable ranking: the intent cannot
            # produce a deterministic result (ratified defaults condition).
            activation_condition = "intent_cannot_produce_deterministic_result"
        assert_node_defaults_activation(
            intent_present=intent.mode == INTENT_MODE_EXPRESSED,
            intent_deterministic=(
                True if (intent.mode == INTENT_MODE_EXPRESSED and intent.ranked_refs) else None
            ),
        )
        if node_default_ref not in admissible:
            evidence.append(
                f"node defaults layer: default {node_default_ref!r} is not in "
                "the admissible set; defaults assist but cannot breach "
                "governance — fallback eligible (fallback may choose an "
                "alternate governance-compliant candidate)"
            )
            return SelectionResult(
                frozen_ordering=ordering,
                admissible_set=admissible,
                governance_exclusions=exclusions,
                selected_ref=None,
                selection_layer=SELECTION_LAYER_NONE,
                fallback_eligible=True,
                evidence=tuple(evidence),
            )
        evidence.append(
            f"node defaults layer: selected default {node_default_ref!r} "
            f"(activation condition {activation_condition!r}; defaults "
            "activate only when no intent exists, the intent is silent, or "
            "the intent cannot produce a deterministic result)"
        )
        return SelectionResult(
            frozen_ordering=ordering,
            admissible_set=admissible,
            governance_exclusions=exclusions,
            selected_ref=node_default_ref,
            selection_layer=SELECTION_LAYER_NODE_DEFAULTS,
            fallback_eligible=False,
            evidence=tuple(evidence),
        )

    # No intent, no default: selection incomplete; fallback eligible —
    # recovery behaviour owned by the resolution stage (§11.4).
    evidence.append(
        f"selection incomplete (intent mode {intent.mode!r}, no node "
        "default supplied); fallback eligible — recovery is performed by "
        "the resolution stage (§11.4)"
    )
    return SelectionResult(
        frozen_ordering=ordering,
        admissible_set=admissible,
        governance_exclusions=exclusions,
        selected_ref=None,
        selection_layer=SELECTION_LAYER_NONE,
        fallback_eligible=True,
        evidence=tuple(evidence),
    )