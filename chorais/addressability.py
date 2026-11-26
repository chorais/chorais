"""PC-4 M-C6 — Addressability Layer (ADR-0152 Registry Addressability model).

Implements the ADR-0152 layering **identity → reference → locator** as a
fail-closed classification and validation surface. The fourth tier,
**discovery expression**, is out of scope for PC-4 (commission exclusion): no
discovery capability is built or implied by this layer.

Layering semantics (not redefined — implemented as accepted):

- **Identity tier** — what a thing *is*: the canonical triple
  {namespace, name, version}, fail-closed versioning (ADR-0151). Owned by
  ``chorais.core_identity`` (PC-2, closed) and ``BaseCategoryRegistry``. This
  layer consumes identity surfaces; it never redefines or mutates them.
- **Reference tier** — how a thing is *named* from elsewhere: a string that
  references an identity without being one. ``name``/``name@latest`` shorthands
  are references, never identities (ADR-0101 §6.6); composed namespace-family
  addresses are references (ADR-0101 §7.1).
- **Locator tier** — how a thing is *found* in a runtime registry surface: a
  resolvable address whose target existence is verified through a
  caller-supplied lookup. This layer owns no registry state and performs no
  registry consultation (exclusion honoured); the lookup is injected.

Layering invariant, enforced fail-closed: a locator resolves through a
reference to an identity; each tier names the same thing or the chain fails.
No tier promotion exists — a reference never becomes the identity, a locator
never becomes the entry.

Addressability surfaces are distinct from identity surfaces (RCQ-11): identity
surfaces assert what a thing is; addressability surfaces assert how a thing
may be referenced and located. The only contact point is consumption, with
exact-string comparison of canonical forms — never fuzzy equivalence.

Diagnostic code space: X7500–X7549.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Callable, Optional

from chorais.core_identity import canonical_entry_identity, resolve_identity_version
from chorais.registry_errors import RegistryIdentityVersionError

__all__ = [
    "ADDRESSABILITY_DIAGNOSTIC_CODE_SPACE",
    "DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE",
    "AddressabilityTier",
    "AddressabilityReferenceKind",
    "AddressabilityError",
    "ReferenceResolutionError",
    "LocatorResolutionError",
    "AddressabilityReference",
    "AddressabilityResolution",
    "AddressabilityLocator",
    "LocatorLookup",
    "LocatorResolutionResult",
    "parse_addressability_reference",
    "resolve_addressability_reference",
    "resolve_addressability_locator",
    "validate_addressability_chain",
]


ADDRESSABILITY_DIAGNOSTIC_CODE_SPACE = "X7500-X7549"

# ADR-0152 tiering: identity -> reference -> locator -> discovery expression.
# The discovery-expression tier is deliberately unrealised (PC-4 exclusion).
DISCOVERY_EXPRESSION_TIER_OUT_OF_SCOPE = True


class AddressabilityTier(str, Enum):
    """The realised ADR-0152 tiers (discovery expression out of scope)."""

    IDENTITY = "identity"
    REFERENCE = "reference"
    LOCATOR = "locator"


class AddressabilityReferenceKind(str, Enum):
    """Reference-form classification (D-REAL-CHO-16 §3)."""

    CANONICAL = "canonical"  # category:name@version
    QUALIFIED = "qualified"  # name@version
    COMPOSED = "composed"  # namespace-family composed form @version (ADR-0101 §7.1)
    SHORTHAND = "shorthand"  # name / name@latest — never an identity (ADR-0101 §6.6)
    UNVERSIONED = "unversioned"  # category:name — DSL-style reference, no identity version
    MALFORMED = "malformed"


# ---------------------------------------------------------------------------
# Errors (fail-closed; diagnostic codes in messages)
# ---------------------------------------------------------------------------


class AddressabilityError(RuntimeError):
    """Base error for addressability-layer failures (X7500)."""


class ReferenceResolutionError(AddressabilityError):
    """A reference could not be resolved fail-closed (X7501/X7502)."""


class LocatorResolutionError(AddressabilityError):
    """A locator target was absent from the consulted registry surface (X7503)."""


# ---------------------------------------------------------------------------
# Reference tier
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class AddressabilityReference:
    """A parsed reference: a string that references a thing without being it."""

    raw: str
    kind: AddressabilityReferenceKind
    category: Optional[str] = None
    name: Optional[str] = None
    version: Optional[str] = None
    shorthand: bool = False

    @property
    def tier(self) -> AddressabilityTier:
        """A reference is always reference-tier; it never becomes the identity."""
        return AddressabilityTier.REFERENCE


def parse_addressability_reference(raw: object) -> AddressabilityReference:
    """Classify a reference string into exactly one reference form (fail-closed).

    Detection rules (D-REAL-CHO-16 §3): canonical ``category:name@version``;
    qualified ``name@version``; composed namespace-family form (dotted name
    part with ``@version``, ADR-0101 §7.1); shorthand ``name`` / ``name@latest``
    (ADR-0101 §6.6); unversioned ``category:name`` (DSL-style, no identity
    version). Anything else is malformed → :class:`AddressabilityError` (X7500).
    No normalisation beyond stripping surrounding whitespace; case is
    preserved (no implicit equivalence).
    """
    text = str(raw or "").strip()
    if not text:
        raise AddressabilityError(
            "X7500: addressability reference must be a non-empty string"
        )
    if "@" in text:
        if ":" in text:
            return _parse_canonical(text)
        if text.count("@") != 1:
            raise AddressabilityError(
                f"X7500: reference {text!r} must be exactly one 'name@version' form"
            )
        name_part, _, version = text.rpartition("@")
        if not name_part or not version:
            raise AddressabilityError(
                f"X7500: reference {text!r} declares an empty name or version"
            )
        if version.strip().lower() == "latest":
            return AddressabilityReference(
                raw=text, kind=AddressabilityReferenceKind.SHORTHAND,
                name=name_part, version=None, shorthand=True,
            )
        kind = (
            AddressabilityReferenceKind.COMPOSED if "." in name_part
            else AddressabilityReferenceKind.QUALIFIED
        )
        return AddressabilityReference(
            raw=text, kind=kind, name=name_part, version=version.strip(), shorthand=False,
        )
    if ":" in text:
        category, _, name_part = text.partition(":")
        if not category.strip() or not name_part.strip() or ":" in name_part:
            raise AddressabilityError(
                f"X7500: unversioned reference {text!r} must be 'category:name'"
            )
        return AddressabilityReference(
            raw=text, kind=AddressabilityReferenceKind.UNVERSIONED,
            category=category.strip(), name=name_part.strip(), version=None, shorthand=True,
        )
    # Bare (possibly dotted) name: shorthand reference, never an identity.
    return AddressabilityReference(
        raw=text, kind=AddressabilityReferenceKind.SHORTHAND,
        name=text, version=None, shorthand=True,
    )


def _parse_canonical(text: str) -> AddressabilityReference:
    if text.count("@") != 1:
        raise AddressabilityError(
            f"X7500: canonical reference {text!r} must carry exactly one '@version'"
        )
    category, _, remainder = text.partition(":")
    name_part, _, version = remainder.rpartition("@")
    if (
        not category.strip()
        or not name_part.strip()
        or not version.strip()
        or ":" in name_part
        or ":" in version
    ):
        raise AddressabilityError(
            f"X7500: malformed canonical reference {text!r}; expected 'category:name@version'"
        )
    return AddressabilityReference(
        raw=text, kind=AddressabilityReferenceKind.CANONICAL,
        category=category.strip(), name=name_part.strip(), version=version.strip(),
        shorthand=False,
    )


@dataclass(frozen=True)
class AddressabilityResolution:
    """Fail-closed resolution of a reference toward the identity tier."""

    reference: AddressabilityReference
    name: str
    version: str
    category: Optional[str] = None
    namespace: Optional[str] = None
    # Exact canonical form of the referenced identity, when the category is
    # known (carried by the reference or supplied by the caller).
    canonical_identity: Optional[str] = None

    @property
    def chain_ready(self) -> bool:
        """True when the resolution carries a category-qualified canonical form."""
        return self.canonical_identity is not None


def resolve_addressability_reference(
    reference: object,
    *,
    declared_version: Optional[str] = None,
    category: Optional[str] = None,
    namespace: Optional[str] = None,
) -> AddressabilityResolution:
    """Resolve a reference fail-closed toward the identity tier.

    Fail-closed rules:
    - Shorthand and unversioned references require an explicit
      ``declared_version``; without one, :class:`ReferenceResolutionError`
      (X7501) — ``latest`` is never resolved, no ambient default is applied,
      and no version is fabricated (ADR-0101 §6.6; ADR-0151 fail-closed
      versioning).
    - A name-carried version and a ``declared_version`` must agree exactly;
      disagreement raises (X7502) — same exact-match semantics as
      ``resolve_identity_version``.
    - The canonical identity form, when the category is known, is computed by
      the PC-2 identity surface (``canonical_entry_identity``) — never
      re-derived differently here.
    """
    parsed = (
        reference if isinstance(reference, AddressabilityReference)
        else parse_addressability_reference(reference)
    )
    if parsed.kind == AddressabilityReferenceKind.MALFORMED:
        raise AddressabilityError(f"X7500: malformed reference {parsed.raw!r}")

    declared = str(declared_version or "").strip() or None
    if parsed.shorthand and declared is None:
        raise ReferenceResolutionError(
            f"X7501: shorthand reference {parsed.raw!r} does not declare a version; "
            "expected an explicit declared_version (fail-closed: shorthands never "
            "resolve silently, ADR-0101 §6.6 / ADR-0151)"
        )
    if parsed.version is not None and declared is not None and parsed.version != declared:
        raise ReferenceResolutionError(
            f"X7502: reference {parsed.raw!r} declares inconsistent versions: "
            f"name-carried={parsed.version!r} declared={declared!r}; "
            "versions match exactly (ADR-0151)"
        )
    resolved_version = parsed.version if parsed.version is not None else declared
    assert resolved_version is not None  # guaranteed by the X7501 check above
    resolved_category = parsed.category if parsed.category is not None else (
        str(category).strip() if category and str(category).strip() else None
    )
    canonical: Optional[str] = None
    if resolved_category is not None:
        try:
            canonical = canonical_entry_identity(
                category=resolved_category,
                name=parsed.name or "",
                version=resolved_version,
            )
        except RegistryIdentityVersionError as exc:
            raise ReferenceResolutionError(f"X7502: reference {parsed.raw!r}: {exc}") from exc
    else:
        # Category-less resolution still enforces fail-closed versioning.
        try:
            resolve_identity_version(parsed.name or "", resolved_version)
        except RegistryIdentityVersionError as exc:
            raise ReferenceResolutionError(f"X7502: reference {parsed.raw!r}: {exc}") from exc
    return AddressabilityResolution(
        reference=parsed,
        name=parsed.name or "",
        version=resolved_version,
        category=resolved_category,
        namespace=str(namespace).strip() if namespace and str(namespace).strip() else None,
        canonical_identity=canonical,
    )


# ---------------------------------------------------------------------------
# Locator tier
# ---------------------------------------------------------------------------

# Caller-supplied existence check: ``lookup(category, canonical_id) -> object | None``.
# The addressability layer owns no registry state (no registry consultation
# subsystem; exclusion honoured).
LocatorLookup = Callable[[str, str], Optional[object]]


@dataclass(frozen=True)
class AddressabilityLocator:
    """A resolvable address within a runtime registry surface (locator tier)."""

    category: str
    canonical_id: str

    @property
    def tier(self) -> AddressabilityTier:
        return AddressabilityTier.LOCATOR


@dataclass(frozen=True)
class LocatorResolutionResult:
    """Outcome of a fail-closed locator resolution."""

    locator: AddressabilityLocator
    target: object
    status: str  # "resolved"

    @property
    def tier(self) -> AddressabilityTier:
        return AddressabilityTier.LOCATOR


def resolve_addressability_locator(
    locator: AddressabilityLocator,
    *,
    lookup: LocatorLookup,
) -> LocatorResolutionResult:
    """Resolve a locator through the caller-supplied lookup, fail-closed.

    The canonical id must be a valid canonical form for the locator's category
    (internal chain consistency), and the target must exist on the consulted
    surface. Absence raises :class:`LocatorResolutionError` (X7503) — no
    fallback lookup, no fuzzy match, no closest-key suggestion, and no
    fabricated target.
    """
    category = str(locator.category or "").strip()
    canonical_id = str(locator.canonical_id or "").strip()
    if not category or not canonical_id:
        raise AddressabilityError("X7500: locator requires a non-empty category and canonical id")
    try:
        parsed = parse_addressability_reference(canonical_id)
    except AddressabilityError as exc:
        raise AddressabilityError(f"X7500: locator canonical id invalid: {exc}") from exc
    if (
        parsed.kind != AddressabilityReferenceKind.CANONICAL
        or (parsed.category or "").lower() != category.lower()
    ):
        raise AddressabilityError(
            f"X7500: locator canonical id {canonical_id!r} does not match locator "
            f"category {category!r}; locator and reference tiers must agree"
        )
    target = lookup(category, canonical_id)
    if target is None:
        raise LocatorResolutionError(
            f"X7503: locator target {canonical_id!r} (category {category!r}) is absent "
            "from the consulted registry surface; locators fail closed — no fallback, "
            "no fuzzy match, no fabricated target"
        )
    return LocatorResolutionResult(locator=locator, target=target, status="resolved")


# ---------------------------------------------------------------------------
# Chain validation (identity/addressability distinctness, operationalised)
# ---------------------------------------------------------------------------


def validate_addressability_chain(
    reference: object,
    canonical_id: object,
    *,
    declared_version: Optional[str] = None,
    category: Optional[str] = None,
    namespace: Optional[str] = None,
) -> AddressabilityResolution:
    """Enforce the layering invariant: reference → identity, exact canonical match.

    The reference is resolved fail-closed, its canonical identity form is
    computed by the PC-2 identity surface, and compared with the supplied
    canonical id by **exact string match** of canonical forms. Any
    disagreement raises :class:`AddressabilityError` (X7504) — no implicit
    equivalence, no normalised comparison, no tier promotion.
    """
    resolution = resolve_addressability_reference(
        reference,
        declared_version=declared_version,
        category=category,
        namespace=namespace,
    )
    expected = str(canonical_id or "").strip()
    if not expected:
        raise AddressabilityError("X7504: chain validation requires a non-empty canonical id")
    if resolution.canonical_identity is None:
        raise AddressabilityError(
            f"X7504: chain validation for {resolution.reference.raw!r} requires a "
            "category-qualified canonical form; supply a category (carried by the "
            "reference or as an argument) — chain cannot be validated without one"
        )
    if resolution.canonical_identity != expected:
        raise AddressabilityError(
            f"X7504: addressability chain mismatch: reference {resolution.reference.raw!r} "
            f"resolves to {resolution.canonical_identity!r} but the chain asserts "
            f"{expected!r}; each tier must name the same thing (exact canonical match)"
        )
    return resolution

