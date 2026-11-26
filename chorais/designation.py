"""PC-4 M-C7 — Designation Resolution (ADR-0152 Registry Addressability model).

A designation is a **classification surface**, not an authority-conferring
surface: **designation grants nothing** (ADR-0152). It labels a target
reference; it does not become the target and it confers no trust, admission,
capability, or authority.

Reconciliation of the legacy trusted-authority allowlist (determination
V-C3/U-4): the hard-coded trusted-authority allowlist tokens (tracing to
``registry-hub``) are a legacy runtime bootstrap construct — NOT an Authority
Domain, NOT a trust authority, NOT a designation grant source. Per the
recorded Authority direction, the allowlist's tokens become **DECLARED
DESIGNATIONS** (retirement is impossible without changing trust
classification, which is excluded). ``registry-hub`` is Legacy Bootstrap
Behaviour reconciled under PC-4: its tokens remain in the runtime surfaces
unchanged, but are now declared — and labelled as legacy bootstrap — at this
designation layer.

Scope non-widening is asserted HERE, at the designation layer: the declared
registry is a frozen module constant with no runtime mutation API. No
admission, registry, trust, or runtime surface can widen the designation set
as a side effect. New designations may only enter through an explicit
Authority act recorded outside this layer (origin ``AUTHORITY_DECLARED``);
nothing in the runtime fabricates one.

Classification is **exact-token, fail-closed**: no case folding, no aliasing,
no fuzzy match, no fallback classification. Implicit equivalence is
non-conformant. Diagnostic code space: X7550–X7599.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Iterable, Mapping, Optional, Tuple

from chorais.addressability import DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE

__all__ = [
    "DESIGNATION_NON_WIDENING",
    "DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE",
    "LEGACY_BOOTSTRAP_RECONCILED_DETERMINATION",
    "DesignationOrigin",
    "DesignationStatus",
    "Designation",
    "DesignationClassification",
    "DesignationResolution",
    "DesignationArbitrationOutcome",
    "DesignationArbitration",
    "DesignationError",
    "UndeclaredDesignationError",
    "DesignationConflictError",
    "DesignationExpansionError",
    "DECLARED_DESIGNATION_TOKENS",
    "DECLARED_DESIGNATIONS",
    "LEGACY_BOOTSTRAP_DESIGNATION_TOKENS",
    "LEGACY_BOOTSTRAP_DESIGNATIONS",
    "LEGACY_BOOTSTRAP_RECONCILIATION_NOTE",
    "classify_designation",
    "resolve_designations",
    "require_declared",
    "arbitrate_designations",
    "designation_registry_snapshot",
    "assert_designation_registry",
]


# ---------------------------------------------------------------------------
# Doctrine constants
# ---------------------------------------------------------------------------

# Scope non-widening, asserted at the designation layer (commission constraint).
DESIGNATION_NON_WIDENING = True

# ADR-0152 tiering: identity -> reference -> locator -> discovery expression.
# The discovery-expression tier is out of scope for PC-4 (commission exclusion):
# no discovery capability is built or implied by this layer.
DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE = True

# V-C3/U-4: the trusted-authority allowlist is legacy runtime bootstrap
# behaviour, not an Authority Domain and not a trust authority.
LEGACY_BOOTSTRAP_RECONCILED_DETERMINATION = "V-C3/U-4"


class DesignationOrigin(str, Enum):
    """Why a token is in the declared designation registry (RCQ-10)."""

    # The reconciled legacy trusted-authority allowlist tokens (V-C3/U-4).
    LEGACY_BOOTSTRAP_RECONCILED = "legacy_bootstrap_reconciled"
    # Tokens added by an explicit Authority act recorded outside this layer.
    # Currently unused: no Authority act has added designations beyond the
    # reconciliation, and no runtime surface can create one (non-widening).
    AUTHORITY_DECLARED = "authority_declared"


class DesignationStatus(str, Enum):
    """Classification outcome for a candidate designation token (RCQ-10)."""

    DECLARED = "declared"
    UNDECLARED = "undeclared"


class DesignationArbitrationOutcome(str, Enum):
    """Runtime designation arbitration outcomes (RCQ-12)."""

    RESOLVED = "resolved"
    UNDESIGNATED = "undesignated"
    CONFLICT = "conflict"
    FAIL_CLOSED = "fail_closed"


# ---------------------------------------------------------------------------
# Errors (fail-closed outcomes; never fallback classification)
# ---------------------------------------------------------------------------


class DesignationError(RuntimeError):
    """Base error for designation-layer failures."""


class UndeclaredDesignationError(DesignationError):
    """A token that is not in the declared registry was used as a designation (X7550).

    Exact-token membership is the only classification path; case variants,
    aliases, and "equivalent" tokens are undeclared — implicit equivalence is
    non-conformant (ADR-0152).
    """


class DesignationConflictError(DesignationError):
    """More than one distinct declared designation was attached to one target (X7551).

    Arbitration never selects a silent winner: precedence-based selection
    would be fallback classification and an implicit equivalence claim between
    the conflicting tokens.
    """


class DesignationExpansionError(DesignationError):
    """An attempt was made to widen the declared designation registry (X7553).

    Scope non-widening is asserted at the designation layer: the registry is a
    frozen module constant with no mutation API.
    """


# ---------------------------------------------------------------------------
# Declared designation registry (frozen; non-widening)
# ---------------------------------------------------------------------------

# The reconciled legacy trusted-authority allowlist tokens (V-C3/U-4;
# Authority direction: the allowlist's tokens become DECLARED DESIGNATIONS).
# Declared in their canonical lowercase form — the form the consuming trust
# surfaces compare after their own (unchanged) normalisation.
LEGACY_BOOTSTRAP_DESIGNATION_TOKENS: frozenset[str] = frozenset(
    {"chorus-stdlib", "chorus-runtime", "workspace-root", "registry-hub"}
)


@dataclass(frozen=True)
class Designation:
    """A declared designation (RCQ-9).

    A designation labels a target reference; it grants nothing. The
    ``grants_nothing`` invariant is structural: every designation carries it,
    and no API can construct a designation without it (ADR-0152).
    """

    token: str
    origin: DesignationOrigin
    grants_nothing: bool
    note: Optional[str] = None

    def __post_init__(self) -> None:
        if not isinstance(self.token, str) or not self.token.strip() or self.token != self.token.strip():
            raise DesignationExpansionError(
                f"designation token must be a non-empty, trimmed string (got {self.token!r})"
            )
        if self.grants_nothing is not True:
            raise DesignationExpansionError(
                "designation grants nothing (ADR-0152): grants_nothing must be True"
            )


def _build_legacy_bootstrap_designations() -> tuple[Designation, ...]:
    notes = {
        "registry-hub": (
            "Legacy runtime bootstrap behaviour reconciled under PC-4 (determination "
            "V-C3/U-4): NOT an Authority Domain, NOT a trust authority, NOT a designation "
            "grant source. Token retained in runtime surfaces unchanged (trust semantics "
            "unchanged); declared here as a designation."
        ),
    }
    return tuple(
        Designation(
            token=token,
            origin=DesignationOrigin.LEGACY_BOOTSTRAP_RECONCILED,
            grants_nothing=True,
            note=notes.get(token),
        )
        for token in sorted(LEGACY_BOOTSTRAP_DESIGNATION_TOKENS)
    )


# The frozen declared designation registry. Membership is exactly the
# reconciled legacy bootstrap set; the AUTHORITY_DECLARED origin is currently
# unused and can only be extended by an explicit Authority act recorded outside
# this layer (no mutation API exists — non-widening, X7553).
DECLARED_DESIGNATIONS: tuple[Designation, ...] = _build_legacy_bootstrap_designations()

DECLARED_DESIGNATION_TOKENS: frozenset[str] = frozenset(
    designation.token for designation in DECLARED_DESIGNATIONS
)

LEGACY_BOOTSTRAP_DESIGNATIONS: tuple[Designation, ...] = tuple(
    designation
    for designation in DECLARED_DESIGNATIONS
    if designation.origin == DesignationOrigin.LEGACY_BOOTSTRAP_RECONCILED
)

LEGACY_BOOTSTRAP_RECONCILIATION_NOTE = (
    "Trusted-authority allowlist reconciliation (PC-4, determination V-C3/U-4): the "
    "allowlist tokens are declared legacy-bootstrap designations; designation grants "
    "nothing; trust classification behaviour is unchanged."
)


# ---------------------------------------------------------------------------
# Classification, resolution, and arbitration (RCQ-10 / RCQ-12)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class DesignationClassification:
    """Outcome of classifying one candidate token (exact-match, fail-closed)."""

    token: str
    status: DesignationStatus
    designation: Optional[Designation]

    @property
    def declared(self) -> bool:
        return self.status == DesignationStatus.DECLARED


def classify_designation(token: object) -> DesignationClassification:
    """Classify a candidate designation token against the frozen declared registry.

    Exact-token match only: no case folding, no aliasing, no fuzzy match, no
    fallback classification (implicit equivalence is non-conformant). An
    undeclared token is classified ``UNDECLARED`` — it never resolves to a
    nearest or case-normalised declared designation.
    """
    candidate = token if isinstance(token, str) else ("" if token is None else str(token))
    for designation in DECLARED_DESIGNATIONS:
        if candidate == designation.token:
            return DesignationClassification(
                token=candidate,
                status=DesignationStatus.DECLARED,
                designation=designation,
            )
    return DesignationClassification(
        token=candidate,
        status=DesignationStatus.UNDECLARED,
        designation=None,
    )


def require_declared(token: object) -> Designation:
    """Return the declared designation for *token*, failing closed (X7550).

    The only consumption path for designations: it always classifies first,
    and an undeclared token raises rather than defaulting.
    """
    classification = classify_designation(token)
    if not classification.declared or classification.designation is None:
        raise UndeclaredDesignationError(
            f"{token!r} is not a declared designation (X7550); declared registry is "
            f"frozen and non-widening: {sorted(DECLARED_DESIGNATION_TOKENS)}"
        )
    return classification.designation


@dataclass(frozen=True)
class DesignationResolution:
    """Resolution of a set of candidate tokens (fail-closed on any undeclared)."""

    declared: Tuple[Designation, ...]
    undeclared: Tuple[str, ...]

    @property
    def fail_closed(self) -> bool:
        """True when any candidate token was undeclared (X7550 outcome)."""
        return bool(self.undeclared)


def resolve_designations(tokens: Iterable[object]) -> DesignationResolution:
    """Resolve candidate designation tokens, splitting declared from undeclared.

    No candidate is dropped silently: undeclared tokens are returned verbatim
    and the caller is expected to fail closed on ``resolution.fail_closed``.
    """
    declared: list[Designation] = []
    undeclared: list[str] = []
    seen: set[str] = set()
    for token in tokens:
        candidate = token if isinstance(token, str) else ("" if token is None else str(token))
        if candidate in seen:
            continue
        seen.add(candidate)
        classification = classify_designation(candidate)
        if classification.declared and classification.designation is not None:
            declared.append(classification.designation)
        else:
            undeclared.append(candidate)
    return DesignationResolution(
        declared=tuple(declared),
        undeclared=tuple(undeclared),
    )


@dataclass(frozen=True)
class DesignationArbitration:
    """Runtime designation arbitration for one target (RCQ-12)."""

    target: str
    outcome: DesignationArbitrationOutcome
    designation: Optional[Designation]
    conflicting: Tuple[str, ...]
    undeclared: Tuple[str, ...]

    @property
    def fail_closed(self) -> bool:
        return self.outcome in {
            DesignationArbitrationOutcome.CONFLICT,
            DesignationArbitrationOutcome.FAIL_CLOSED,
        }

    def as_dict(self) -> dict[str, object]:
        """Deterministic diagnostic payload (code space X7550–X7599)."""
        return {
            "target": self.target,
            "outcome": self.outcome.value,
            "designation": self.designation.token if self.designation else None,
            "conflicting": list(self.conflicting),
            "undeclared": list(self.undeclared),
        }


def arbitrate_designations(target: str, tokens: Iterable[object]) -> DesignationArbitration:
    """Arbitrate the designation attached to one target reference.

    Fail-closed outcomes (RCQ-12):
    - any undeclared token presented → ``FAIL_CLOSED`` (X7550);
    - more than one distinct declared designation → ``CONFLICT`` (X7551) — no
      silent precedence-based winner;
    - no tokens presented → ``UNDESIGNATED`` (a target with no designation is
      unlabelled, never defaulted to a token);
    - exactly one declared designation → ``RESOLVED``.
    """
    resolution = resolve_designations(tokens)
    target_name = str(target or "")
    if resolution.undeclared:
        return DesignationArbitration(
            target=target_name,
            outcome=DesignationArbitrationOutcome.FAIL_CLOSED,
            designation=None,
            conflicting=(),
            undeclared=resolution.undeclared,
        )
    if len(resolution.declared) > 1:
        return DesignationArbitration(
            target=target_name,
            outcome=DesignationArbitrationOutcome.CONFLICT,
            designation=None,
            conflicting=tuple(designation.token for designation in resolution.declared),
            undeclared=(),
        )
    if not resolution.declared:
        return DesignationArbitration(
            target=target_name,
            outcome=DesignationArbitrationOutcome.UNDESIGNATED,
            designation=None,
            conflicting=(),
            undeclared=(),
        )
    return DesignationArbitration(
        target=target_name,
        outcome=DesignationArbitrationOutcome.RESOLVED,
        designation=resolution.declared[0],
        conflicting=(),
        undeclared=(),
    )


# ---------------------------------------------------------------------------
# Frozen-registry introspection (guard surface; no mutation API)
# ---------------------------------------------------------------------------


def designation_registry_snapshot() -> dict[str, object]:
    """Deterministic snapshot of the frozen declared designation registry."""
    return {
        "non_widening": DESIGNATION_NON_WIDENING,
        "discovery_expression_tier_out_of_scope": DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE,
        "determination": LEGACY_BOOTSTRAP_RECONCILED_DETERMINATION,
        "declared_tokens": sorted(DECLARED_DESIGNATION_TOKENS),
        "declared": [
            {
                "token": designation.token,
                "origin": designation.origin.value,
                "grants_nothing": designation.grants_nothing,
                "note": designation.note,
            }
            for designation in DECLARED_DESIGNATIONS
        ],
    }


def assert_designation_registry(expected: Mapping[str, object] | None = None) -> None:
    """Assert the declared registry is frozen and matches expectations.

    Guard surface for conformance tests: the registry must equal the
    reconciled legacy-bootstrap set exactly — no widening, no shrinkage, no
    reclassification (X7553 posture).
    """
    if DECLARED_DESIGNATION_TOKENS != LEGACY_BOOTSTRAP_DESIGNATION_TOKENS:
        raise DesignationExpansionError(
            "declared designation registry drifted from the reconciled legacy-bootstrap "
            f"set: registry={sorted(DECLARED_DESIGNATION_TOKENS)} "
            f"expected={sorted(LEGACY_BOOTSTRAP_DESIGNATION_TOKENS)}"
        )
    if expected is not None:
        expected_tokens = expected.get("declared_tokens")
        if isinstance(expected_tokens, (list, tuple, set, frozenset)) and (
            set(DECLARED_DESIGNATION_TOKENS) != {str(token) for token in expected_tokens}
        ):
            raise DesignationExpansionError(
                "declared designation registry does not match the expected token set: "
                f"registry={sorted(DECLARED_DESIGNATION_TOKENS)} "
                f"expected={sorted(str(token) for token in expected_tokens)}"
            )
