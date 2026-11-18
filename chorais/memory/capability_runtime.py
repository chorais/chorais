"""
Capability Consumption & Runtime Integration (ECOS-E:13).

This module realises capability-aware runtime behaviour: it moves provider
capabilities from *inspectable* (ECOS-E:12) to *consumable*.  It implements
how runtime systems **discover, select, resolve, consume and validate**
capabilities while preserving the ratified ownership model:

* ADR-0093 — the Host owns authority; the registry remains the sole
  registry authority; this module never registers, mutates or replaces
  providers, and makes no admission, approval or certification decisions.
* ADR-0110 — the Memory Boundary remains the ownership surface for
  promotion, persistence orchestration, recovery, replay and translation;
  replay support is **boundary-owned** and is never consumed as a provider
  capability (loud routing error otherwise).
* ADR-0114 — ``capabilities()`` is the single source of truth; the E:12
  projection is consumed as the derivative structured view; derived
  properties (``replay-survivable``) are never required, consumed or
  honoured as capability claims; **fallbacks are declared or they do not
  exist** (ambient fallback prohibited); **silent degradation prohibited**;
  failure is loud.

Surfaces (E13-1 … E13-7)
------------------------

* :class:`CapabilityNegotiator` — the ADR-0114 negotiation lifecycle
  (Discover → Match → Resolve → Fallback → Reject) over requirement sets
  with Required / Preferred / Optional strengths (E13-1).
* :class:`CapabilitySelector` — capability-aware provider selection over an
  explicitly identified candidate snapshot, with per-candidate explanations
  and declared-fallback evaluation (E13-2).  Selection is
  **Name-Primary / Kind-Refined / Capability-Verified** (ECOS-E:9);
  capability-driven discovery remains rejected — candidates always come
  from an explicit provider snapshot, never from capability search.
* :class:`ProviderResolver` — runtime provider resolution honouring
  provider identity, kind, capability requirements and condition
  requirements against the live registry (E13-3).
* :class:`ConditionEvaluator` — deterministic evaluation of capability /
  continuity / durability / deployment / configuration condition
  expressions against caller-supplied facts, using a controlled
  machine-evaluable grammar; anything outside the grammar is surfaced as
  ``UNEVALUABLE`` rather than guessed (E13-5).  Evaluation compares
  expressions to facts; it assigns **no trust** and makes **no compliance,
  admissibility or approval decisions** (explicit non-scope).
* :class:`CapabilityConsumptionPipeline` — capability-gated consumption of
  provider operations (delete, vector search, filtering, embeddings,
  persistence) where provider declarations permit; capability absence is
  expressible, observable and loud (E13-4, E13-7).
* :class:`CapabilityAwareMemoryRuntime` — integration façade wiring the
  above into boundary flows (persist / recover / replay) so capability
  consumption becomes a first-class runtime concern (E13-6).

Explicit failure model (E13-7)
------------------------------

Every failure raises a :class:`CapabilityRuntimeError` subclass carrying
structured, inspectable ``failure_facts``.  Silent degradation and ambient
fallback are prohibited by construction: an operation attempted against an
undeclared capability raises rather than degrades; filters are never
silently discarded; a declared capability without mechanics (or mechanics
without a declaration) is a loud conflict.
"""

from __future__ import annotations

import enum
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any, cast

from chorais.execution.registry_errors import MemoryRegistryError
from chorais.memory.backend import MemoryBackend
from chorais.memory.boundary import (
    REPLAY_SURVIVABLE,
    ExecutionIdentity,
    MemoryBoundary,
    ReplayPlan,
    ReplayValidation,
)
from chorais.memory.governance_surface import (
    CapabilityClass,
    CapabilityCondition,
    CapabilityConditionKind,
    CapabilityProjection,
    GovernanceCatalogue,
    MemoryRegistryProjection,
    ProviderDescriptor,
    describe_provider,
    project_capabilities,
)
from chorais.memory.models import EmbeddingVector, MemoryEntry, MemoryWriteEntry
from chorais.memory.registry import MemoryRegistry
from chorais.memory.write_pipeline import MemoryWriteConfig, MemoryWritePipeline

# ── Errors (E13-7 explicit failure model) ────────────────────────────────────


class CapabilityRuntimeError(MemoryRegistryError):
    """
    Base error for capability-runtime failures (E13-7).

    Every failure carries structured, inspectable ``failure_facts``:
    ``{"code", "severity", "message", "details"}``.  Failure is loud by
    design — silent degradation and ambient fallback are prohibited
    (ADR-0114 Determination 3).
    """

    def __init__(self, message: str, *, failure_facts: Mapping[str, Any] | None = None) -> None:
        super().__init__(message)
        self.failure_facts: dict[str, Any] = dict(failure_facts or {})


class CapabilityNegotiationError(CapabilityRuntimeError):
    """Raised when capability negotiation fails loudly (E13-1, E13-7)."""


class CapabilitySelectionError(CapabilityRuntimeError):
    """Raised when capability-aware provider selection fails loudly (E13-2)."""


class ProviderResolutionError(CapabilityRuntimeError):
    """Raised when runtime provider resolution fails loudly (E13-3)."""


class CapabilityConsumptionError(CapabilityRuntimeError):
    """Raised when capability-gated consumption fails loudly (E13-4, E13-7)."""


class ConditionEvaluationError(CapabilityRuntimeError):
    """Raised when a required condition evaluation fails loudly (E13-5)."""


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _diagnostic(code: str, severity: str, message: str, details: Mapping[str, Any]) -> dict[str, Any]:
    return {
        "code": code,
        "severity": severity,
        "message": message,
        "details": dict(details),
    }


# ── Requirements (E13-1 / E13-3) ─────────────────────────────────────────────


class CapabilityStrength(str, enum.Enum):
    """
    Recognised requirement strengths (ADR-0114 Determination 3; ECOS-E:9).

    * ``REQUIRED`` — negotiation fails loudly when unmet.
    * ``PREFERRED`` — unmet preferred capabilities are recorded as facts,
      never silently dropped, and never fail negotiation.
    * ``OPTIONAL`` — recorded facts only.
    """

    REQUIRED = "required"
    PREFERRED = "preferred"
    OPTIONAL = "optional"


# Derived-property keys (ADR-0114 Determination 6): derived capabilities are
# computed (identity carriage + boundary selection + provider durability) and
# are never provider-advertised.  A requirement naming one is a capability
# conflict — rejected loudly at construction, never honoured.
_DERIVED_CAPABILITY_KEYS: frozenset[str] = frozenset(
    {"replay_survivable", "supports_replay_survivable"}
)


@dataclass(frozen=True)
class CapabilityRequirement:
    """
    One runtime capability requirement (E13-1).

    Parameters
    ----------
    name:
        The capability key required from a provider declaration.
    strength:
        :class:`CapabilityStrength` of this requirement.
    fallback:
        Optional **declared** fallback capability key.  Fallbacks are
        declared or they do not exist (ADR-0114 Determination 3): an
        ambient, undeclared fallback is never applied.  The fallback must
        differ from the primary name.

    Raises
    ------
    CapabilityNegotiationError
        If the name is empty, the fallback equals the name, or the name (or
        fallback) is a derived-property key — derived properties are never
        negotiable capability claims (ADR-0114 Determination 6).
    """

    name: str
    strength: CapabilityStrength = CapabilityStrength.REQUIRED
    fallback: str | None = None

    def __post_init__(self) -> None:
        if not str(self.name).strip():
            raise CapabilityNegotiationError(
                "CapabilityRequirement.name must be non-empty",
                failure_facts=_diagnostic(
                    "E13-NEG-000",
                    "violation",
                    "capability requirement has an empty name",
                    {},
                ),
            )
        if str(self.name).strip() in _DERIVED_CAPABILITY_KEYS:
            raise CapabilityNegotiationError(
                f"capability requirement '{self.name}' names a derived property; "
                "derived properties are never provider-advertised or negotiable "
                "(ADR-0114 Determination 6)",
                failure_facts=_diagnostic(
                    "E13-NEG-002",
                    "violation",
                    "requirement names a derived property (capability conflict)",
                    {"name": self.name},
                ),
            )
        if self.fallback is not None:
            fallback = str(self.fallback).strip()
            if not fallback:
                raise CapabilityNegotiationError(
                    "CapabilityRequirement.fallback must be non-empty when supplied",
                    failure_facts=_diagnostic(
                        "E13-NEG-000",
                        "violation",
                        "declared fallback has an empty name",
                        {"name": self.name},
                    ),
                )
            if fallback == str(self.name).strip():
                raise CapabilityNegotiationError(
                    "CapabilityRequirement.fallback must differ from the primary name",
                    failure_facts=_diagnostic(
                        "E13-NEG-000",
                        "violation",
                        "fallback equals the primary capability name",
                        {"name": self.name},
                    ),
                )
            if fallback in _DERIVED_CAPABILITY_KEYS:
                raise CapabilityNegotiationError(
                    f"capability fallback '{fallback}' names a derived property; "
                    "derived properties are never negotiable (ADR-0114 Determination 6)",
                    failure_facts=_diagnostic(
                        "E13-NEG-002",
                        "violation",
                        "fallback names a derived property (capability conflict)",
                        {"name": self.name, "fallback": fallback},
                    ),
                )
            object.__setattr__(self, "fallback", fallback)


@dataclass(frozen=True)
class ConditionRequirement:
    """
    One caller-stated condition requirement for resolution (E13-3, E13-5).

    The requirement must be machine-evaluable under the controlled condition
    grammar (:class:`ConditionEvaluator`); uninterpretable requirements fail
    resolution loudly rather than being guessed at.
    """

    kind: CapabilityConditionKind
    expression: str

    def __post_init__(self) -> None:
        if not isinstance(self.kind, CapabilityConditionKind):
            raise ConditionEvaluationError(
                "ConditionRequirement.kind must be a CapabilityConditionKind",
                failure_facts=_diagnostic(
                    "E13-CND-000",
                    "violation",
                    "condition requirement kind is invalid",
                    {},
                ),
            )
        if not str(self.expression).strip():
            raise ConditionEvaluationError(
                "ConditionRequirement.expression must be non-empty",
                failure_facts=_diagnostic(
                    "E13-CND-000",
                    "violation",
                    "condition requirement has an empty expression",
                    {},
                ),
            )


# ── Condition evaluation (E13-5) ─────────────────────────────────────────────


class ConditionState(str, enum.Enum):
    """Outcome states of a condition evaluation (facts, not verdicts)."""

    SATISFIED = "satisfied"
    UNSATISFIED = "unsatisfied"
    UNEVALUABLE = "unevaluable"


@dataclass(frozen=True)
class ConditionFacts:
    """
    Caller-supplied facts against which conditions are evaluated (E13-5).

    One mapping per condition kind.  The evaluator compares condition
    expressions against these facts only — it fetches nothing, probes
    nothing and assigns no trust.
    """

    configuration: Mapping[str, Any] = field(default_factory=dict)
    deployment: Mapping[str, Any] = field(default_factory=dict)
    reachability: Mapping[str, Any] = field(default_factory=dict)
    continuity: Mapping[str, Any] = field(default_factory=dict)
    durability: Mapping[str, Any] = field(default_factory=dict)

    def section(self, kind: CapabilityConditionKind) -> Mapping[str, Any]:
        """Return the facts mapping for *kind*."""
        return {
            CapabilityConditionKind.CONFIGURATION: self.configuration,
            CapabilityConditionKind.DEPLOYMENT: self.deployment,
            CapabilityConditionKind.REACHABILITY: self.reachability,
            CapabilityConditionKind.DURABILITY: self.durability,
            CapabilityConditionKind.CONTINUITY: self.continuity,
        }[kind]


def _normalise(value: Any) -> str:
    """Deterministic normal form for comparison (booleans → true/false)."""
    if isinstance(value, bool):
        return "true" if value else "false"
    return str(value).strip().lower()


@dataclass(frozen=True)
class ConditionOutcome:
    """The evaluation outcome of one condition expression."""

    kind: CapabilityConditionKind
    expression: str
    state: ConditionState
    reason: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "kind": self.kind.value,
            "expression": self.expression,
            "state": self.state.value,
            "reason": self.reason,
        }


@dataclass(frozen=True)
class ConditionEvaluationResult:
    """The full result of evaluating a set of conditions against facts."""

    outcomes: tuple[ConditionOutcome, ...] = ()
    diagnostics: tuple[dict[str, Any], ...] = ()
    evaluated_at: datetime = field(default_factory=_utc_now)

    @property
    def satisfied(self) -> bool:
        """``True`` when every evaluated condition is :attr:`ConditionState.SATISFIED`."""
        return all(o.state is ConditionState.SATISFIED for o in self.outcomes)

    def unsatisfied(self) -> tuple[ConditionOutcome, ...]:
        """All UNSATISFIED outcomes."""
        return tuple(o for o in self.outcomes if o.state is ConditionState.UNSATISFIED)

    def unevaluable(self) -> tuple[ConditionOutcome, ...]:
        """All UNEVALUABLE outcomes (expressions outside the controlled grammar)."""
        return tuple(o for o in self.outcomes if o.state is ConditionState.UNEVALUABLE)

    def to_dict(self) -> dict[str, Any]:
        return {
            "outcomes": [o.to_dict() for o in self.outcomes],
            "diagnostics": [dict(d) for d in self.diagnostics],
            "evaluated_at": self.evaluated_at.isoformat(),
            "fact_class": "evaluation-facts-not-verdicts",
        }


class ConditionEvaluator:
    """
    Deterministic condition evaluation against caller-supplied facts (E13-5).

    Controlled machine-evaluable grammar (everything else is ``UNEVALUABLE``
    and surfaced loudly, never guessed):

    * ``key=value`` — the facts value for *key* equals *value*.
    * ``key!=value`` — the facts value for *key* differs from *value*.
    * ``key`` — *key* is present in the facts section and non-``None``.
    * ``!key`` — *key* is absent from the facts section.

    Comparison uses a deterministic normal form (booleans map to
    ``true``/``false``; strings are stripped and lower-cased).

    The evaluator performs **evaluation only**: comparing expressions to
    caller-supplied facts.  It assigns no trust, no verification state and
    no compliance outcome (ECOS-E:13 explicit non-scope).
    """

    def evaluate(
        self,
        conditions: Iterable[tuple[CapabilityConditionKind, str]],
        facts: ConditionFacts,
    ) -> ConditionEvaluationResult:
        """Evaluate *conditions* against *facts*; return per-condition outcomes."""
        outcomes: list[ConditionOutcome] = []
        diagnostics: list[dict[str, Any]] = []
        for kind, expression in conditions:
            outcome, diagnostic = self._evaluate_one(kind, str(expression), facts)
            outcomes.append(outcome)
            if diagnostic is not None:
                diagnostics.append(diagnostic)
        return ConditionEvaluationResult(outcomes=tuple(outcomes), diagnostics=tuple(diagnostics))

    def require(
        self,
        requirements: Iterable[ConditionRequirement],
        facts: ConditionFacts,
    ) -> ConditionEvaluationResult:
        """
        Evaluate caller-stated *requirements* and fail loudly when unmet.

        Raises
        ------
        ConditionEvaluationError
            If any requirement is UNSATISFIED (``E13-CND-001``) or
            UNEVALUABLE (``E13-CND-002``) — required conditions are never
            silently waived.
        """
        result = self.evaluate(((r.kind, r.expression) for r in requirements), facts)
        failures: list[str] = []
        for outcome in result.unsatisfied():
            failures.append(f"{outcome.kind.value}:{outcome.expression}")
        for outcome in result.unevaluable():
            failures.append(f"{outcome.kind.value}:{outcome.expression} (unevaluable)")
        if failures:
            raise ConditionEvaluationError(
                "condition requirements unsatisfied: " + ", ".join(sorted(failures)),
                failure_facts=_diagnostic(
                    "E13-CND-001",
                    "violation",
                    "condition requirements unsatisfied",
                    {
                        "unsatisfied": [o.to_dict() for o in result.unsatisfied()],
                        "unevaluable": [o.to_dict() for o in result.unevaluable()],
                    },
                ),
            )
        return result

    # ------------------------------------------------------------------
    # Grammar
    # ------------------------------------------------------------------

    def _evaluate_one(
        self,
        kind: CapabilityConditionKind,
        expression: str,
        facts: ConditionFacts,
    ) -> tuple[ConditionOutcome, dict[str, Any] | None]:
        section = facts.section(kind)
        expr = expression.strip()
        if not expr:
            outcome = ConditionOutcome(
                kind=kind, expression=expression, state=ConditionState.UNEVALUABLE,
                reason="empty expression",
            )
            return outcome, self._unevaluable_diagnostic(kind, expression, "empty expression")

        # key!=value
        if "!=" in expr:
            key, _, expected = expr.partition("!=")
            key = key.strip()
            expected = expected.strip()
            if not key or not expected or " " in key or " " in expected:
                return self._unevaluable(kind, expression, "malformed inequality expression")
            if key not in section:
                return (
                    ConditionOutcome(
                        kind=kind, expression=expression, state=ConditionState.SATISFIED,
                        reason=f"key '{key}' absent; inequality holds",
                    ),
                    None,
                )
            if _normalise(section[key]) != _normalise(expected):
                return (
                    ConditionOutcome(
                        kind=kind, expression=expression, state=ConditionState.SATISFIED,
                        reason=f"'{key}' != '{expected}'",
                    ),
                    None,
                )
            return (
                ConditionOutcome(
                    kind=kind, expression=expression, state=ConditionState.UNSATISFIED,
                    reason=f"'{key}' equals '{expected}'",
                ),
                None,
            )

        # key=value
        if "=" in expr:
            key, _, expected = expr.partition("=")
            key = key.strip()
            expected = expected.strip()
            if not key or not expected or " " in key or " " in expected:
                return self._unevaluable(kind, expression, "malformed equality expression")
            if key not in section:
                return (
                    ConditionOutcome(
                        kind=kind, expression=expression, state=ConditionState.UNSATISFIED,
                        reason=f"key '{key}' absent from {kind.value} facts",
                    ),
                    None,
                )
            if _normalise(section[key]) == _normalise(expected):
                return (
                    ConditionOutcome(
                        kind=kind, expression=expression, state=ConditionState.SATISFIED,
                        reason=f"'{key}' == '{expected}'",
                    ),
                    None,
                )
            return (
                ConditionOutcome(
                    kind=kind, expression=expression, state=ConditionState.UNSATISFIED,
                    reason=f"'{key}' is {_normalise(section[key])!r}, expected {expected!r}",
                ),
                None,
            )

        # !key — absence
        if expr.startswith("!"):
            key = expr[1:].strip()
            if not key or " " in key:
                return self._unevaluable(kind, expression, "malformed absence expression")
            if key not in section:
                return (
                    ConditionOutcome(
                        kind=kind, expression=expression, state=ConditionState.SATISFIED,
                        reason=f"key '{key}' absent as required",
                    ),
                    None,
                )
            return (
                ConditionOutcome(
                    kind=kind, expression=expression, state=ConditionState.UNSATISFIED,
                    reason=f"key '{key}' present; absence required",
                ),
                None,
            )

        # bare key — presence
        if " " not in expr:
            if expr in section and section[expr] is not None:
                return (
                    ConditionOutcome(
                        kind=kind, expression=expression, state=ConditionState.SATISFIED,
                        reason=f"key '{expr}' present",
                    ),
                    None,
                )
            return (
                ConditionOutcome(
                    kind=kind, expression=expression, state=ConditionState.UNSATISFIED,
                    reason=f"key '{expr}' absent from {kind.value} facts",
                ),
                None,
            )

        return self._unevaluable(
            kind,
            expression,
            "expression outside the controlled machine-evaluable grammar",
        )

    def _unevaluable(
        self,
        kind: CapabilityConditionKind,
        expression: str,
        reason: str,
    ) -> tuple[ConditionOutcome, dict[str, Any] | None]:
        outcome = ConditionOutcome(
            kind=kind, expression=expression, state=ConditionState.UNEVALUABLE, reason=reason
        )
        return outcome, self._unevaluable_diagnostic(kind, expression, reason)

    @staticmethod
    def _unevaluable_diagnostic(
        kind: CapabilityConditionKind, expression: str, reason: str
    ) -> dict[str, Any]:
        return _diagnostic(
            "E13-CND-002",
            "warning",
            f"{kind.value} condition unevaluable: {reason}; "
            "surfaced loudly, never guessed (ECOS-E:13 E13-5)",
            {"kind": kind.value, "expression": expression, "reason": reason},
        )


# ── Negotiation (E13-1) ──────────────────────────────────────────────────────


@dataclass(frozen=True)
class NegotiationOutcome:
    """Per-requirement negotiation outcome (deterministic, inspectable)."""

    requirement: CapabilityRequirement
    satisfied: bool
    satisfied_by: str | None = None
    via_fallback: bool = False
    reason: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.requirement.name,
            "strength": self.requirement.strength.value,
            "declared_fallback": self.requirement.fallback,
            "satisfied": self.satisfied,
            "satisfied_by": self.satisfied_by,
            "via_fallback": self.via_fallback,
            "reason": self.reason,
        }


@dataclass(frozen=True)
class NegotiationResult:
    """
    The full result of one negotiation (E13-1).

    Records the ADR-0114 lifecycle phases
    (Discover → Match → Resolve → Fallback → Reject) as facts.  The result
    is deterministic and inspectable via :meth:`explain`.
    """

    provider_id: str
    outcomes: tuple[NegotiationOutcome, ...] = ()
    diagnostics: tuple[dict[str, Any], ...] = ()
    phases: tuple[str, ...] = ("discover", "match", "resolve", "fallback", "reject")
    negotiated_at: datetime = field(default_factory=_utc_now)

    @property
    def rejected(self) -> bool:
        """``True`` when any REQUIRED requirement is unmet (phase REJECT)."""
        return any(
            o.requirement.strength is CapabilityStrength.REQUIRED and not o.satisfied
            for o in self.outcomes
        )

    @property
    def satisfied(self) -> bool:
        """``True`` when negotiation succeeds (no REQUIRED requirement unmet)."""
        return not self.rejected

    def required_unmet(self) -> tuple[NegotiationOutcome, ...]:
        """All unmet REQUIRED outcomes."""
        return tuple(
            o for o in self.outcomes
            if o.requirement.strength is CapabilityStrength.REQUIRED and not o.satisfied
        )

    def fallbacks_used(self) -> tuple[NegotiationOutcome, ...]:
        """All outcomes satisfied via a **declared** fallback."""
        return tuple(o for o in self.outcomes if o.via_fallback)

    def explain(self) -> dict[str, Any]:
        """Deterministic, inspectable negotiation explanation."""
        return {
            "provider_id": self.provider_id,
            "phases": list(self.phases),
            "outcomes": [o.to_dict() for o in self.outcomes],
            "rejected": self.rejected,
            "required_unmet": [o.to_dict() for o in self.required_unmet()],
            "fallbacks_used": [o.to_dict() for o in self.fallbacks_used()],
            "diagnostics": [dict(d) for d in self.diagnostics],
            "negotiated_at": self.negotiated_at.isoformat(),
        }


class CapabilityNegotiator:
    """
    Runtime capability negotiation (E13-1; ADR-0114 Determination 3).

    Implements the lifecycle **Discover → Match → Resolve → Fallback →
    Reject** over a provider's :class:`CapabilityProjection` (the E:12
    derivative view of ``capabilities()`` — the single source of truth):

    * **Discover** — the declared capability keys of the provider.
    * **Match** — each requirement is matched against declarations.
    * **Resolve** — Class B behavioural capabilities are satisfied by a
      truthy declared value; Class C declarative facts and unclassified
      keys are satisfied by declaration presence (facts, never
      re-interpreted).  A falsy declaration (e.g.
      ``supports_vector_search: False``) is an explicit, observable
      declaration of absence — it does not satisfy.
    * **Fallback** — only **declared** fallbacks are evaluated; ambient
      fallback behaviour does not exist.
    * **Reject** — an unmet REQUIRED requirement rejects the negotiation;
      with ``loud=True`` (the default) this raises
      :class:`CapabilityNegotiationError` (``E13-NEG-001``).

    Negotiation is loud, deterministic and inspectable.  Unclassified
    requirement keys are surfaced as warning diagnostics (controlled
    vocabulary review), never silently accepted or dropped.
    """

    def negotiate(
        self,
        provider: ProviderDescriptor | CapabilityProjection,
        requirements: Sequence[CapabilityRequirement],
        *,
        loud: bool = True,
    ) -> NegotiationResult:
        """
        Negotiate *requirements* against *provider*'s declarations.

        Parameters
        ----------
        provider:
            A :class:`ProviderDescriptor` or :class:`CapabilityProjection`
            (E:12 derivative metadata).
        requirements:
            The requirement set.  An empty set trivially succeeds.
        loud:
            When ``True`` (default), an unmet REQUIRED requirement raises
            :class:`CapabilityNegotiationError` instead of returning a
            rejected result.

        Returns
        -------
        NegotiationResult

        Raises
        ------
        CapabilityNegotiationError
            If *loud* and a REQUIRED requirement is unmet (``E13-NEG-001``),
            or if *provider* carries no projection to negotiate against.
        """
        projection = self._projection(provider)
        if projection is None:
            raise CapabilityNegotiationError(
                "negotiation requires a capability projection; "
                "the supplied provider carries none",
                failure_facts=_diagnostic(
                    "E13-NEG-000",
                    "violation",
                    "no capability projection available for negotiation",
                    {"provider": type(provider).__name__},
                ),
            )

        declared: dict[str, CapabilityClass] = {
            d.name: d.capability_class for d in projection.descriptors
        }
        declared_values: dict[str, Any] = {
            d.name: d.declared_value for d in projection.descriptors
        }

        diagnostics: list[dict[str, Any]] = list(projection.diagnostics)
        outcomes: list[NegotiationOutcome] = []

        for requirement in requirements:
            if requirement.name not in declared:
                diagnostics.append(
                    _diagnostic(
                        "E13-NEG-003",
                        "warning",
                        f"requirement '{requirement.name}' is outside the provider's "
                        "declared vocabulary; surfaced for controlled-vocabulary "
                        "review (loud, not dropped)",
                        {"name": requirement.name},
                    )
                )
            outcome = self._match(requirement, declared, declared_values, projection.provider_id)
            if not outcome.satisfied and requirement.fallback is not None:
                fallback_outcome = self._match(
                    CapabilityRequirement(
                        name=requirement.fallback, strength=CapabilityStrength.REQUIRED
                    ),
                    declared,
                    declared_values,
                    projection.provider_id,
                )
                if fallback_outcome.satisfied:
                    outcome = NegotiationOutcome(
                        requirement=requirement,
                        satisfied=True,
                        satisfied_by=fallback_outcome.satisfied_by,
                        via_fallback=True,
                        reason=(
                            f"primary '{requirement.name}' unmet; declared fallback "
                            f"'{requirement.fallback}' satisfied"
                        ),
                    )
            outcomes.append(outcome)

        result = NegotiationResult(
            provider_id=projection.provider_id,
            outcomes=tuple(outcomes),
            diagnostics=tuple(diagnostics),
        )
        if loud and result.rejected:
            unmet = result.required_unmet()
            raise CapabilityNegotiationError(
                "capability negotiation rejected for provider "
                f"'{projection.provider_id}': required capabilities unmet: "
                + ", ".join(o.requirement.name for o in unmet),
                failure_facts=_diagnostic(
                    "E13-NEG-001",
                    "violation",
                    "required capabilities unmet (negotiation phase: reject)",
                    {
                        "provider_id": projection.provider_id,
                        "required_unmet": [o.to_dict() for o in unmet],
                    },
                ),
            )
        return result

    def _match(
        self,
        requirement: CapabilityRequirement,
        declared: Mapping[str, CapabilityClass],
        declared_values: Mapping[str, Any],
        provider_id: str,
    ) -> NegotiationOutcome:
        name = requirement.name
        if name not in declared:
            return NegotiationOutcome(
                requirement=requirement,
                satisfied=False,
                reason=f"capability '{name}' not declared by provider '{provider_id}'",
            )
        capability_class = declared[name]
        value = declared_values.get(name)
        if capability_class is CapabilityClass.BEHAVIOURAL:
            if value:
                return NegotiationOutcome(
                    requirement=requirement,
                    satisfied=True,
                    satisfied_by=name,
                    reason=f"declared truthy ({name}={value!r})",
                )
            return NegotiationOutcome(
                requirement=requirement,
                satisfied=False,
                reason=f"declared falsy ({name}={value!r}); absence is explicit",
            )
        # Class C declarative facts and unclassified keys: satisfied by
        # declaration presence — the declaration is a fact, never
        # re-interpreted here.
        return NegotiationOutcome(
            requirement=requirement,
            satisfied=True,
            satisfied_by=name,
            reason=f"declared (class {capability_class.letter or 'unclassified'} fact present)",
        )

    @staticmethod
    def _projection(provider: ProviderDescriptor | CapabilityProjection) -> CapabilityProjection | None:
        if isinstance(provider, CapabilityProjection):
            return provider
        if isinstance(provider, ProviderDescriptor):
            return provider.capabilities
        return None


# ── Selection (E13-2) ────────────────────────────────────────────────────────


@dataclass(frozen=True)
class SelectionExplanation:
    """Per-candidate selection explanation (E13-2, SEL-4)."""

    provider_id: str
    selected: bool
    eligible: bool
    reason: str
    negotiation: NegotiationResult | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "provider_id": self.provider_id,
            "selected": self.selected,
            "eligible": self.eligible,
            "reason": self.reason,
            "negotiation": self.negotiation.explain() if self.negotiation is not None else None,
        }


@dataclass(frozen=True)
class SelectionResult:
    """The outcome of capability-aware selection over an explicit candidate set."""

    selected: ProviderDescriptor | None
    explanations: tuple[SelectionExplanation, ...] = ()
    selected_at: datetime = field(default_factory=_utc_now)

    def explain(self) -> dict[str, Any]:
        """Deterministic, inspectable selection explanation over all candidates."""
        return {
            "selected": self.selected.provider_id if self.selected is not None else None,
            "explanations": [e.to_dict() for e in self.explanations],
            "selected_at": self.selected_at.isoformat(),
            "selection_model": "name-primary/kind-refined/capability-verified",
        }


class CapabilitySelector:
    """
    Capability-aware provider selection (E13-2).

    Selection is **Name-Primary / Kind-Refined / Capability-Verified**
    (ECOS-E:9): candidates come from an *explicitly identified* provider
    snapshot (an E:12 :class:`GovernanceCatalogue` or an explicit sequence
    of :class:`ProviderDescriptor` objects).  Capabilities verify
    suitability — they never replace explicit provider identity, and this
    selector performs no capability-driven discovery (ECOS-E:9 Determination:
    capability-driven provider discovery rejected).

    Fallback evaluation is delegated to the negotiator and therefore
    honours **declared fallbacks only**.  Deterministic ordering: the
    preferred provider (if named) is attempted first, then candidates in
    sorted provider-id order.  Every candidate receives an explanation.
    """

    def __init__(self, negotiator: CapabilityNegotiator | None = None) -> None:
        self._negotiator = negotiator if negotiator is not None else CapabilityNegotiator()

    def select(
        self,
        candidates: GovernanceCatalogue | Sequence[ProviderDescriptor],
        requirements: Sequence[CapabilityRequirement],
        *,
        preferred_provider: str | None = None,
        kind: str | None = None,
        loud: bool = True,
    ) -> SelectionResult:
        """
        Select the first candidate satisfying *requirements*.

        Parameters
        ----------
        candidates:
            An explicit candidate snapshot (:class:`GovernanceCatalogue` or
            a sequence of :class:`ProviderDescriptor`).
        requirements:
            The capability requirements (negotiated per candidate).
        preferred_provider:
            Optional name-primary hint: this candidate is attempted first.
            Unknown names are recorded in the explanations (loud, not
            silently ignored).
        kind:
            Optional kind refinement; candidates of another kind are
            ineligible (recorded, not silently skipped).
        loud:
            When ``True`` (default), no satisfying candidate raises
            :class:`CapabilitySelectionError` (``E13-SEL-001``) with the
            full explanation set attached.

        Returns
        -------
        SelectionResult

        Raises
        ------
        CapabilitySelectionError
            If *loud* and no candidate satisfies the requirements.
        """
        if isinstance(candidates, GovernanceCatalogue):
            descriptors: tuple[ProviderDescriptor, ...] = candidates.descriptors
        else:
            descriptors = tuple(candidates)
        ordered = sorted(descriptors, key=lambda d: d.provider_id)
        if preferred_provider is not None:
            preferred = [d for d in ordered if d.provider_id == preferred_provider]
            rest = [d for d in ordered if d.provider_id != preferred_provider]
            ordered = tuple(preferred) + tuple(rest)

        explanations: list[SelectionExplanation] = []
        selected: ProviderDescriptor | None = None

        if preferred_provider is not None and all(
            d.provider_id != preferred_provider for d in ordered
        ):
            explanations.append(
                SelectionExplanation(
                    provider_id=preferred_provider,
                    selected=False,
                    eligible=False,
                    reason=(
                        "preferred provider named but not present in the candidate "
                        "snapshot (name-primary: surfaced loudly, never ignored)"
                    ),
                )
            )

        for descriptor in ordered:
            if kind is not None and descriptor.provider_kind.strip().lower() != kind.strip().lower():
                explanations.append(
                    SelectionExplanation(
                        provider_id=descriptor.provider_id,
                        selected=False,
                        eligible=False,
                        reason=(
                            f"kind mismatch: expected {kind!r}, provider kind is "
                            f"{descriptor.provider_kind!r}"
                        ),
                    )
                )
                continue
            try:
                negotiation = self._negotiator.negotiate(descriptor, requirements, loud=False)
                rejected = negotiation.rejected
            except CapabilityNegotiationError:
                rejected = True
                negotiation = None
            if rejected:
                reason = (
                    "capability requirements unmet: "
                    + (
                        ", ".join(o.requirement.name for o in negotiation.required_unmet())
                        if negotiation is not None
                        else "negotiation failed"
                    )
                )
                explanations.append(
                    SelectionExplanation(
                        provider_id=descriptor.provider_id,
                        selected=False,
                        eligible=True,
                        reason=reason,
                        negotiation=negotiation,
                    )
                )
                continue
            explanations.append(
                SelectionExplanation(
                    provider_id=descriptor.provider_id,
                    selected=selected is None,
                    eligible=True,
                    reason=(
                        "selected: capability requirements satisfied"
                        if selected is None
                        else "eligible but not selected (a prior candidate was selected)"
                    ),
                    negotiation=negotiation,
                )
            )
            if selected is None:
                selected = descriptor

        result = SelectionResult(selected=selected, explanations=tuple(explanations))
        if loud and selected is None:
            raise CapabilitySelectionError(
                "capability-aware selection found no satisfying candidate"
                + (f" for kind {kind!r}" if kind is not None else ""),
                failure_facts=_diagnostic(
                    "E13-SEL-001",
                    "violation",
                    "no candidate satisfied the capability requirements",
                    {"explanations": [e.to_dict() for e in explanations]},
                ),
            )
        return result


# ── Provider resolution (E13-3) ──────────────────────────────────────────────


@dataclass(frozen=True)
class ProviderResolution:
    """The outcome of runtime provider resolution (E13-3)."""

    provider_id: str
    adapter: Any
    descriptor: ProviderDescriptor
    negotiation: NegotiationResult | None = None
    conditions: ConditionEvaluationResult | None = None
    diagnostics: tuple[dict[str, Any], ...] = ()
    resolved_at: datetime = field(default_factory=_utc_now)

    def explain(self) -> dict[str, Any]:
        """Deterministic, inspectable resolution explanation (RES-4)."""
        return {
            "provider_id": self.provider_id,
            "provider_kind": self.descriptor.provider_kind,
            "provider_version": self.descriptor.provider_version,
            "negotiation": self.negotiation.explain() if self.negotiation is not None else None,
            "conditions": self.conditions.to_dict() if self.conditions is not None else None,
            "diagnostics": [dict(d) for d in self.diagnostics],
            "resolved_at": self.resolved_at.isoformat(),
            "resolution_model": "name-primary/kind-refined/capability-verified",
        }


class ProviderResolver:
    """
    Runtime provider resolution against the live registry (E13-3).

    Resolution order — **Name-Primary / Kind-Refined / Capability-Verified**:

    1. **Identity** — the provider is looked up by explicit registry name;
       an unknown name fails loudly (``E13-RES-001``, provider mismatch).
       There is no capability-driven lookup.
    2. **Kind** — when *kind* is supplied, the registry-recorded kind must
       match exactly; mismatch fails loudly (``E13-RES-002``).
    3. **Capability verification** — *requirements* are negotiated against
       the E:12 descriptor projected from the provider (loud on unmet
       REQUIRED requirements).
    4. **Condition evaluation** — caller *condition_requirements* must
       evaluate SATISFIED against the supplied :class:`ConditionFacts`
       (loud otherwise).  Provider-declared conditions are evaluated and
       surfaced as **facts**; an unsatisfied or unevaluable
       provider-declared condition produces a loud diagnostic but does not
       by itself reject resolution — deciding rejection on a provider's own
       declared conditions would be a compliance/admissibility act, which
       this tranche does not own (explicit non-scope).

    The resolver reads the registry only (via the E:12 read-only projection
    surface); it never registers, mutates or admits providers (ADR-0093).
    """

    def __init__(
        self,
        registry: MemoryRegistry,
        *,
        negotiator: CapabilityNegotiator | None = None,
        evaluator: ConditionEvaluator | None = None,
    ) -> None:
        self._registry = registry
        self._negotiator = negotiator if negotiator is not None else CapabilityNegotiator()
        self._evaluator = evaluator if evaluator is not None else ConditionEvaluator()

    def resolve(
        self,
        provider_id: str,
        *,
        kind: str | None = None,
        requirements: Sequence[CapabilityRequirement] = (),
        condition_requirements: Sequence[ConditionRequirement] = (),
        condition_facts: ConditionFacts | None = None,
    ) -> ProviderResolution:
        """
        Resolve *provider_id* against identity, kind, capability and
        condition requirements.

        Returns
        -------
        ProviderResolution

        Raises
        ------
        ProviderResolutionError
            On unknown provider (``E13-RES-001``), kind mismatch
            (``E13-RES-002``), unmet capability requirements
            (``E13-NEG-001`` via negotiation), or unsatisfied /
            unevaluable condition requirements (``E13-RES-003`` /
            ``E13-RES-004``).
        """
        diagnostics: list[dict[str, Any]] = []
        descriptor = self._descriptor(provider_id)

        if kind is not None:
            actual = descriptor.provider_kind.strip().lower()
            expected = kind.strip().lower()
            if actual != expected:
                raise ProviderResolutionError(
                    f"provider '{provider_id}' kind mismatch: expected {expected!r}, "
                    f"registry kind is {descriptor.provider_kind!r}",
                    failure_facts=_diagnostic(
                        "E13-RES-002",
                        "violation",
                        "provider kind mismatch (resolution phase: kind refinement)",
                        {"provider_id": provider_id, "expected": expected, "actual": actual},
                    ),
                )

        negotiation: NegotiationResult | None = None
        if requirements:
            negotiation = self._negotiator.negotiate(descriptor, requirements, loud=True)
            diagnostics.extend(negotiation.diagnostics)

        facts = condition_facts if condition_facts is not None else ConditionFacts()
        if descriptor.continuity is not None and descriptor.continuity.continuity_class is not None:
            facts = self._with_continuity_facts(facts, descriptor)

        conditions: ConditionEvaluationResult | None = None
        if condition_requirements:
            conditions = self._evaluator.require(condition_requirements, facts)

        declared_conditions: list[tuple[CapabilityConditionKind, str]] = [
            (c.kind, c.expression) for c in descriptor.conditions
        ]
        if declared_conditions:
            declared_result = self._evaluator.evaluate(declared_conditions, facts)
            conditions = (
                declared_result
                if conditions is None
                else ConditionEvaluationResult(
                    outcomes=conditions.outcomes + declared_result.outcomes,
                    diagnostics=conditions.diagnostics + declared_result.diagnostics,
                )
            )
            for outcome in declared_result.unsatisfied():
                diagnostics.append(
                    _diagnostic(
                        "E13-RES-005",
                        "warning",
                        (
                            f"provider-declared condition unsatisfied under supplied "
                            f"facts; surfaced as a fact for governance evaluation — "
                            "resolution does not adjudicate provider-declared conditions"
                        ),
                        {"provider_id": provider_id, "outcome": outcome.to_dict()},
                    )
                )

        adapter = self._registry.get(provider_id)
        return ProviderResolution(
            provider_id=provider_id,
            adapter=adapter,
            descriptor=descriptor,
            negotiation=negotiation,
            conditions=conditions,
            diagnostics=tuple(diagnostics),
        )

    def _descriptor(self, provider_id: str) -> ProviderDescriptor:
        projection = MemoryRegistryProjection(self._registry)
        catalogue = projection.project()
        for descriptor in catalogue.descriptors:
            if descriptor.provider_id == provider_id:
                return descriptor
        raise ProviderResolutionError(
            f"provider '{provider_id}' is not registered; resolution cannot proceed",
            failure_facts=_diagnostic(
                "E13-RES-001",
                "violation",
                "provider mismatch: unknown provider id (resolution phase: identity)",
                {"provider_id": provider_id},
            ),
        )

    @staticmethod
    def _with_continuity_facts(
        facts: ConditionFacts, descriptor: ProviderDescriptor
    ) -> ConditionFacts:
        continuity = descriptor.continuity
        assert continuity is not None
        continuity_map = dict(facts.continuity)
        if "continuity_class" not in continuity_map and continuity.continuity_class is not None:
            continuity_map["continuity_class"] = continuity.continuity_class.value
        durability_map = dict(facts.durability)
        if (
            "durability_conditions" not in durability_map
            and descriptor.durability is not None
        ):
            durability_map["durability_conditions"] = list(descriptor.durability.conditions)
        return ConditionFacts(
            configuration=facts.configuration,
            deployment=facts.deployment,
            reachability=facts.reachability,
            continuity=continuity_map,
            durability=durability_map,
        )


# ── Capability consumption (E13-4 / E13-7) ───────────────────────────────────


@dataclass(frozen=True)
class ConsumptionFacts:
    """
    Governance-facing facts about one capability-gated consumption (E13-4).

    Facts, not verdicts: consumption records what was declared, what
    mechanics ran and what the observable outcome was.
    """

    provider_id: str
    operation: str
    capability: str
    capability_class: str
    mechanics: str
    outcome: str
    diagnostics: tuple[dict[str, Any], ...] = ()
    consumed_at: datetime = field(default_factory=_utc_now)
    result: Any = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "provider_id": self.provider_id,
            "operation": self.operation,
            "capability": self.capability,
            "capability_class": self.capability_class,
            "mechanics": self.mechanics,
            "outcome": self.outcome,
            "diagnostics": [dict(d) for d in self.diagnostics],
            "consumed_at": self.consumed_at.isoformat(),
            "result_present": self.result is not None,
            "fact_class": "facts-not-verdicts",
        }


class CapabilityConsumptionPipeline:
    """
    Capability-gated consumption of provider operations (E13-4, E13-7).

    Every operation is gated on the provider's **declaration** (via the E:12
    projection of ``capabilities()`` — single source of truth):

    * an operation attempted against an **absent** declaration raises
      :class:`CapabilityConsumptionError` (``E13-CON-001``) — capability
      absence is expressible, observable and loud; nothing degrades
      silently;
    * a **falsy** declaration (e.g. ``supports_vector_search: False``) is an
      explicit declaration of absence and fails the same way;
    * a truthy declaration without matching mechanics (or mechanics without
      a declaration) is a loud capability conflict (``E13-CON-002``);
    * passing retrieval **filters** to a provider that does not declare
      ``supports_filters`` raises loudly (``E13-CON-003``) — filters are
      never silently discarded (ECOS-E:9 INV-9-10 discipline);
    * **replay support is boundary-owned** (ADR-0110): it is never consumed
      as a provider capability; a provider-consumption attempt raises
      loudly (``E13-CON-004``) and directs the caller to the
      :class:`MemoryBoundary`.

    Every successful consumption returns :class:`ConsumptionFacts`.
    """

    def __init__(
        self,
        backend: MemoryBackend,
        *,
        provider_id: str | None = None,
        descriptor: ProviderDescriptor | None = None,
    ) -> None:
        self._backend = backend
        if descriptor is not None:
            self._descriptor = descriptor
        else:
            self._descriptor = describe_provider(
                backend,
                provider_id=provider_id or getattr(backend, "__class__").__name__,
                provider_kind="unknown",
                provider_version="1.0.0",
            )

    @property
    def descriptor(self) -> ProviderDescriptor:
        """The provider descriptor this pipeline consumes against."""
        return self._descriptor

    # ------------------------------------------------------------------
    # Gated operations
    # ------------------------------------------------------------------

    def consume_retrieval(
        self,
        query: str,
        *,
        top_k: int = 10,
        filters: Mapping[str, Any] | None = None,
    ) -> ConsumptionFacts:
        """
        Consume retrieval; **filters are capability-gated**.

        Non-empty *filters* require a truthy ``supports_filters``
        declaration; otherwise the call fails loudly rather than silently
        discarding the filters.
        """
        if filters:
            present, _capability_class, value = self._declared("supports_filters")
            if not present or not value:
                declaration = (
                    "absent from the provider declaration"
                    if not present
                    else f"declared as unsupported ({value!r})"
                )
                raise CapabilityConsumptionError(
                    f"retrieval filters cannot be consumed: provider "
                    f"'{self._descriptor.provider_id}' does not honour "
                    f"'supports_filters' ({declaration}); filters are never "
                    "silently discarded (INV-9-10 discipline, E13-7)",
                    failure_facts=_diagnostic(
                        "E13-CON-003",
                        "violation",
                        "retrieval filters cannot be silently discarded (loud failure)",
                        {
                            "provider_id": self._descriptor.provider_id,
                            "operation": "retrieval(filters)",
                            "capability": "supports_filters",
                            "declaration": declaration,
                        },
                    ),
                )
        entries = self._backend.retrieve(query, top_k=top_k, filters=filters)
        return self._facts(
            operation="retrieval",
            capability="supports_filters" if filters else "supports_retrieval",
            mechanics="MemoryBackend.retrieve",
            outcome=f"retrieved {len(entries)} entries",
            result=tuple(entries),
        )

    def consume_embedding(self, text: str) -> ConsumptionFacts:
        """Consume embedding — gated on a truthy ``supports_embedding`` declaration."""
        self._require_declared("supports_embedding", "embedding")
        vector = self._backend.embed(text)
        return self._facts(
            operation="embedding",
            capability="supports_embedding",
            mechanics="MemoryBackend.embed",
            outcome=f"embedded text into a {len(vector.values)}-dimensional vector",
            result=vector,
        )

    def consume_write(self, entry: MemoryEntry) -> ConsumptionFacts:
        """
        Consume persistence (write) — gated on a truthy ``supports_write``
        declaration.
        """
        self._require_declared("supports_write", "persistence")
        self._backend.write(entry)
        return self._facts(
            operation="persistence",
            capability="supports_write",
            mechanics="MemoryBackend.write",
            outcome=f"entry {entry.id!r} written",
            result=entry.id,
        )

    def consume_delete(self, *, namespace: str, key: str) -> ConsumptionFacts:
        """
        Consume delete — gated on a truthy ``supports_delete`` declaration.

        Deletion *meaning* remains boundary-owned (ADR-0114 Determination
        5); this consumes only the capability-gated **mechanics**.  A
        missing declaration fails loudly — silent delete success is
        prohibited (ECOS-E:9; ADR-0114).
        """
        self._require_declared("supports_delete", "delete")
        mechanics = getattr(self._backend, "delete_json", None)
        if not callable(mechanics):
            raise self._conflict(
                "delete",
                "supports_delete",
                "provider declares supports_delete but exposes no delete mechanics "
                "(no callable delete_json)",
            )
        deleted = bool(mechanics(namespace=namespace, key=key))
        return self._facts(
            operation="delete",
            capability="supports_delete",
            mechanics="MemoryBackend.delete_json",
            outcome=f"deleted={deleted} (explicit, observable outcome)",
            result=deleted,
        )

    def consume_vector_search(self, *, namespace: str, query: str, top_k: int = 3) -> ConsumptionFacts:
        """
        Consume vector search — gated on a truthy ``supports_vector_search``
        declaration.
        """
        self._require_declared("supports_vector_search", "vector_search")
        mechanics = getattr(self._backend, "search_json", None)
        if not callable(mechanics):
            raise self._conflict(
                "vector_search",
                "supports_vector_search",
                "provider declares supports_vector_search but exposes no search "
                "mechanics (no callable search_json)",
            )
        raw_results: Any = mechanics(namespace=namespace, query=query, top_k=max(1, int(top_k)))
        return self._facts(
            operation="vector_search",
            capability="supports_vector_search",
            mechanics="MemoryBackend.search_json",
            outcome=f"vector search returned {len(raw_results)} results",
            result=tuple(raw_results),
        )

    def consume_operation(
        self,
        capability: str,
        method: str,
        *args: Any,
        **kwargs: Any,
    ) -> ConsumptionFacts:
        """
        Consume a **future capability**: gate on the declared *capability*
        key and invoke the named provider *method*.

        Both the declaration and the mechanics must exist; either missing is
        a loud failure (``E13-CON-001`` / ``E13-CON-002``).
        """
        self._require_declared(capability, f"operation:{method}")
        mechanics = getattr(self._backend, method, None)
        if not callable(mechanics):
            raise self._conflict(
                f"operation:{method}",
                capability,
                f"provider declares {capability!r} but exposes no callable "
                f"{method!r} mechanics",
            )
        result = mechanics(*args, **kwargs)
        return self._facts(
            operation=f"operation:{method}",
            capability=capability,
            mechanics=method,
            outcome="operation executed",
            result=result,
        )

    def consume_replay_support(self) -> None:
        """
        Consuming replay support as a provider capability is **prohibited**.

        Replay support is boundary-owned (ADR-0110): replay is deterministic
        reconstruction by boundary selection, and replay-survivability is a
        derived property (ADR-0114 Determination 6) — never a provider
        capability.  This always raises loudly and directs the caller to
        :class:`MemoryBoundary`.

        Raises
        ------
        CapabilityConsumptionError
            Always (``E13-CON-004``).
        """
        raise CapabilityConsumptionError(
            "replay support is boundary-owned (ADR-0110) and replay-survivability "
            "is a derived property (ADR-0114 Determination 6); replay support is "
            "never consumed as a provider capability — route replay through "
            "MemoryBoundary (CapabilityAwareMemoryRuntime.replay)",
            failure_facts=_diagnostic(
                "E13-CON-004",
                "violation",
                "provider-consumption of replay support is prohibited (boundary-owned)",
                {"derived_property": REPLAY_SURVIVABLE},
            ),
        )

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _declared(self, capability: str) -> tuple[bool, CapabilityClass | None, Any]:
        for descriptor in self._descriptor.capabilities.descriptors:
            if descriptor.name == capability:
                return True, descriptor.capability_class, descriptor.declared_value
        return False, None, None

    def _require_declared(self, capability: str, operation: str) -> tuple[CapabilityClass, Any]:
        present, capability_class, value = self._declared(capability)
        if not present:
            raise CapabilityConsumptionError(
                f"operation {operation!r} requires capability {capability!r}, which "
                f"provider '{self._descriptor.provider_id}' does not declare; "
                "capability absence is explicit and observable — no silent "
                "degradation (E13-7)",
                failure_facts=_diagnostic(
                    "E13-CON-001",
                    "violation",
                    "capability absent from provider declaration (loud failure)",
                    {
                        "provider_id": self._descriptor.provider_id,
                        "operation": operation,
                        "capability": capability,
                    },
                ),
            )
        if not value:
            raise CapabilityConsumptionError(
                f"operation {operation!r} requires capability {capability!r}, which "
                f"provider '{self._descriptor.provider_id}' declares as unsupported "
                f"({capability}={value!r}); the declaration of absence is explicit",
                failure_facts=_diagnostic(
                    "E13-CON-001",
                    "violation",
                    "capability declared as unsupported (loud failure, no degradation)",
                    {
                        "provider_id": self._descriptor.provider_id,
                        "operation": operation,
                        "capability": capability,
                        "declared_value": value,
                    },
                ),
            )
        assert capability_class is not None
        return capability_class, value

    def _conflict(
        self, operation: str, capability: str, reason: str
    ) -> CapabilityConsumptionError:
        return CapabilityConsumptionError(
            f"capability conflict during {operation!r}: {reason}",
            failure_facts=_diagnostic(
                "E13-CON-002",
                "violation",
                "capability/mechanics conflict (loud failure)",
                {
                    "provider_id": self._descriptor.provider_id,
                    "operation": operation,
                    "capability": capability,
                    "reason": reason,
                },
            ),
        )

    def _facts(
        self,
        *,
        operation: str,
        capability: str,
        mechanics: str,
        outcome: str,
        result: Any = None,
    ) -> ConsumptionFacts:
        present, capability_class, _ = self._declared(capability)
        return ConsumptionFacts(
            provider_id=self._descriptor.provider_id,
            operation=operation,
            capability=capability,
            capability_class=(
                capability_class.value
                if capability_class is not None
                else ("behavioural" if present else "undeclared")
            ),
            mechanics=mechanics,
            outcome=outcome,
            result=result,
        )


# ── Runtime integration (E13-6) ──────────────────────────────────────────────


class CapabilityAwareMemoryRuntime:
    """
    Capability-aware memory runtime façade (E13-6).

    Wires the E:12 capability surfaces, the E:13 negotiation / selection /
    resolution / condition / consumption machinery and the E:11
    :class:`MemoryBoundary` into a single coherent runtime chain:

        Capability Declaration (provider capabilities())
          → Capability Projection (E:12)
          → Capability Selection (E13-2)
          → Provider Resolution (E13-3)
          → Condition Evaluation (E13-5)
          → Capability Consumption (E13-4)
          → Runtime Behaviour (boundary flows: persist / recover / replay)

    The runtime reads the registry through the read-only projection surface
    and never registers, admits or certifies providers (ADR-0093).  Replay
    and recovery always route through the :class:`MemoryBoundary`.
    """

    def __init__(
        self,
        registry: MemoryRegistry,
        *,
        boundary: MemoryBoundary | None = None,
    ) -> None:
        self._registry = registry
        self._boundary = boundary if boundary is not None else MemoryBoundary()
        self._negotiator = CapabilityNegotiator()
        self._selector = CapabilitySelector(self._negotiator)
        self._evaluator = ConditionEvaluator()
        self._resolver = ProviderResolver(
            registry, negotiator=self._negotiator, evaluator=self._evaluator
        )

    # ------------------------------------------------------------------
    # Surfaces
    # ------------------------------------------------------------------

    @property
    def boundary(self) -> MemoryBoundary:
        """The boundary this runtime routes provider flows through."""
        return self._boundary

    def project_catalogue(self) -> GovernanceCatalogue:
        """Project the current registry state into an E:12 catalogue (read-only)."""
        return MemoryRegistryProjection(self._registry).project()

    def descriptor_for(self, provider_id: str) -> ProviderDescriptor:
        """Return the E:12 descriptor for *provider_id* (loud when unknown)."""
        for descriptor in self.project_catalogue().descriptors:
            if descriptor.provider_id == provider_id:
                return descriptor
        raise ProviderResolutionError(
            f"provider '{provider_id}' is not registered",
            failure_facts=_diagnostic(
                "E13-RES-001",
                "violation",
                "provider mismatch: unknown provider id",
                {"provider_id": provider_id},
            ),
        )

    def select(
        self,
        requirements: Sequence[CapabilityRequirement],
        *,
        candidates: GovernanceCatalogue | Sequence[ProviderDescriptor] | None = None,
        preferred_provider: str | None = None,
        kind: str | None = None,
    ) -> SelectionResult:
        """Capability-aware selection over an explicit candidate snapshot."""
        snapshot = candidates if candidates is not None else self.project_catalogue()
        return self._selector.select(
            snapshot,
            requirements,
            preferred_provider=preferred_provider,
            kind=kind,
            loud=True,
        )

    def resolve(
        self,
        provider_id: str,
        *,
        kind: str | None = None,
        requirements: Sequence[CapabilityRequirement] = (),
        condition_requirements: Sequence[ConditionRequirement] = (),
        condition_facts: ConditionFacts | None = None,
    ) -> ProviderResolution:
        """Resolve a provider against identity, kind, capability and condition requirements."""
        return self._resolver.resolve(
            provider_id,
            kind=kind,
            requirements=requirements,
            condition_requirements=condition_requirements,
            condition_facts=condition_facts,
        )

    def consumption_pipeline(self, provider_id: str) -> CapabilityConsumptionPipeline:
        """Build a :class:`CapabilityConsumptionPipeline` for *provider_id*."""
        resolution = self.resolve(provider_id)
        adapter = resolution.adapter
        if not hasattr(adapter, "capabilities"):
            raise CapabilityConsumptionError(
                f"resolved provider '{provider_id}' exposes no capabilities(); "
                "capability-gated consumption cannot proceed loudly",
                failure_facts=_diagnostic(
                    "E13-CON-000",
                    "violation",
                    "provider exposes no capability declaration surface",
                    {"provider_id": provider_id},
                ),
            )
        return CapabilityConsumptionPipeline(
            adapter, provider_id=provider_id, descriptor=resolution.descriptor
        )

    # ------------------------------------------------------------------
    # Boundary flows under capability-aware selection (E13-6)
    # ------------------------------------------------------------------

    def persist(
        self,
        provider_id: str,
        write: MemoryWriteEntry,
        identity: ExecutionIdentity,
        *,
        entry_id: str,
        requirements: Sequence[CapabilityRequirement] = (),
        source: str = "execution",
        replay_sequence: int | None = None,
        continuity_class: Any = None,
    ) -> dict[str, Any]:
        """
        Persist *write* through the boundary into *provider_id*, after
        capability-aware resolution.

        The provider is resolved (identity → kind → capabilities →
        conditions), a consumption pipeline verifies the ``supports_write``
        declaration, and the boundary performs promotion (identity carriage)
        and persistence orchestration through the write pipeline — the sole
        runtime caller of ``backend.write``.
        """
        resolution = self.resolve(provider_id, requirements=requirements)
        pipeline = self.consumption_pipeline(provider_id)
        consumption = pipeline.consume_write(
            self._boundary.promote(
                write,
                identity,
                entry_id=entry_id,
                source=source,
                replay_sequence=replay_sequence,
                continuity_class=continuity_class,
                embedding=None,
            )
        )
        write_pipeline = MemoryWritePipeline(
            resolution.adapter,
            MemoryWriteConfig(backend_name=provider_id),
        )
        entry = self._boundary.promote(
            write,
            identity,
            entry_id=entry_id,
            source=source,
            replay_sequence=replay_sequence,
            continuity_class=continuity_class,
        )
        facts = self._boundary.persist(entry, write_pipeline)
        return {
            "resolution": resolution.explain(),
            "consumption": consumption.to_dict(),
            "persistence": facts.to_dict(),
        }

    def recover(
        self,
        provider_id: str,
        *,
        query: str = "memory",
        top_k: int = 100,
        filters: Mapping[str, Any] | None = None,
        initiated_by: str = "capability-aware-runtime",
    ) -> dict[str, Any]:
        """
        Recover provider records through the boundary, consuming retrieval
        capability-gated (filters included).
        """
        pipeline = self.consumption_pipeline(provider_id)
        consumption = pipeline.consume_retrieval(query, top_k=top_k, filters=filters)
        entries = [item for item in (consumption.result or ())]  # type: ignore[union-attr]
        records, facts = self._boundary.recover(entries, initiated_by=initiated_by)
        return {
            "provider_id": provider_id,
            "consumption": consumption.to_dict(),
            "recovery": facts,
            "records": [record.to_entry() for record in records],
        }

    def replay(
        self,
        provider_id: str,
        *,
        correlation_id: str,
        query: str = "memory",
        top_k: int = 100,
        filters: Mapping[str, Any] | None = None,
    ) -> dict[str, Any]:
        """
        Execute a boundary-owned replay for *correlation_id* under
        capability-aware retrieval.

        Replay support is **never** consumed as a provider capability
        (``E13-CON-004``): selection, capture, validation and identity
        continuity remain MemoryBoundary responsibilities (ADR-0110,
        ADR-0111, ADR-0113).
        """
        pipeline = self.consumption_pipeline(provider_id)
        consumption = pipeline.consume_retrieval(query, top_k=top_k, filters=filters)
        entries = [item for item in (consumption.result or ())]  # type: ignore[union-attr]
        plan: ReplayPlan = self._boundary.capture_replay_inputs(entries, correlation_id=correlation_id)
        selected = self._boundary.select_for_replay(entries, correlation_id=correlation_id)
        validation: ReplayValidation = self._boundary.validate_replay(plan, selected)
        return {
            "provider_id": provider_id,
            "consumption": consumption.to_dict(),
            "plan": plan.to_dict(),
            "validation": validation.to_dict(),
            "identity_continuous": validation.identity_continuous,
        }

    def capability_chain(
        self,
        provider_id: str,
        requirements: Sequence[CapabilityRequirement] = (),
        *,
        condition_requirements: Sequence[ConditionRequirement] = (),
        condition_facts: ConditionFacts | None = None,
    ) -> dict[str, Any]:
        """
        Demonstrate the full architectural chain as a coherent, inspectable
        executable sequence:

        Declaration → Projection → Selection → Resolution → Condition
        Evaluation → Consumption → Runtime behaviour.
        """
        declaration: dict[str, Any] | None = None
        adapter = self._registry.get(provider_id)
        capabilities_fn: Any = getattr(adapter, "capabilities", None)
        if callable(capabilities_fn):
            raw_declaration: Any = capabilities_fn()
            declaration = cast(dict[str, Any], dict(raw_declaration))
        projection = self.descriptor_for(provider_id)
        selection = self.select(
            requirements,
            candidates=self.project_catalogue(),
            preferred_provider=provider_id,
        )
        resolution = self.resolve(
            provider_id,
            requirements=requirements,
            condition_requirements=condition_requirements,
            condition_facts=condition_facts,
        )
        return {
            "chain": [
                "capability-declaration",
                "capability-projection",
                "capability-selection",
                "provider-resolution",
                "condition-evaluation",
                "capability-consumption",
                "runtime-behaviour",
            ],
            "declaration": declaration,
            "projection": projection.capabilities.to_dict(),
            "selection": selection.explain(),
            "resolution": resolution.explain(),
            "runtime": {
                "provider_id": provider_id,
                "boundary_version": self._boundary.boundary_version,
                "note": (
                    "consumption and boundary flows execute through "
                    "persist()/recover()/replay(); this summary is the "
                    "inspectable chain view"
                ),
            },
            "consumption_surface": (
                "CapabilityConsumptionPipeline available through "
                "consumption_pipeline(); gating flows execute in "
                "persist()/recover()/replay()"
            ),
        }


__all__ = [
    # Errors (E13-7)
    "CapabilityRuntimeError",
    "CapabilityNegotiationError",
    "CapabilitySelectionError",
    "ProviderResolutionError",
    "CapabilityConsumptionError",
    "ConditionEvaluationError",
    # Requirements (E13-1 / E13-3)
    "CapabilityStrength",
    "CapabilityRequirement",
    "ConditionRequirement",
    # Conditions (E13-5)
    "ConditionState",
    "ConditionFacts",
    "ConditionOutcome",
    "ConditionEvaluationResult",
    "ConditionEvaluator",
    # Negotiation (E13-1)
    "NegotiationOutcome",
    "NegotiationResult",
    "CapabilityNegotiator",
    # Selection (E13-2)
    "SelectionExplanation",
    "SelectionResult",
    "CapabilitySelector",
    # Resolution (E13-3)
    "ProviderResolution",
    "ProviderResolver",
    # Consumption (E13-4 / E13-7)
    "ConsumptionFacts",
    "CapabilityConsumptionPipeline",
    # Integration (E13-6)
    "CapabilityAwareMemoryRuntime",
]
