"""ECOS-CORE Stratum 4 — ADR-0105 Provenance evaluation surface.

Implements provenance *evaluation* (ADR-0105 §6, §6B, §6A). ADR-0105 owns
provenance evaluation; it does not own provenance storage, identity,
capability, observation, trust or integrity (§4). Evaluation reads existing
estate provenance machinery (ADR-0005/0010/0011/0012/0013 lineage and the
Stratum 1 ``PluginOrigin`` carriage) and creates no provenance records.

Normative boundaries honoured:

- NR-1  Provenance is representable; **unknown provenance is representable**
        as a distinct ``UNKNOWN`` value — never fabricated, never silent.
- §6.2  Known origin provides evidence; it does not establish trust. This
        module emits no trust findings (P-3).
- §6B   A meaningful provenance chain is capable of answering seven
        questions (User/Account/Role, Assembly, Scena, Registry Object,
        Plugin Distribution, Plugin Version, Namespace). Plugin-of-Origin is
        an architectural fact. Publisher identity, when known, is
        historically preserved. No ordering of chain links is mandated and
        no provenance storage model or serialization format is adopted
        (OQ-3): evaluation consumes ADR-0012-format records unchanged.
- §6A.1 Historical provenance is immutable; trust, integrity and governance
        outcomes never rewrite it (NR-10).
- §6A.2 Trust revocation is expressible without mutating history: existing
        traces, logs and historical provenance remain byte-identical.
- §6A.3 Replay is a new execution request evaluated under current trust and
        governance; a previously valid execution may become non-replayable.
        Replay ownership (Deterministic Replay Inputs) remains ADR-0104 —
        this module records participation posture only.
- NR-5  Provenance evaluation is auditable (``EvaluationAuditRecord``).
- NR-9  Provenance findings are consumed by governance; governance never
        produces them.

This module sits outside the RegistryHub (§18A, ADR-0097). See
CORE-D2-ADR-0105-SURFACE-DISPOSITIONS.md for the §18C estate inventory.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from chorais.execution.evaluation_records import (
    AUDIT_FLOW_PROVENANCE_EVALUATION,
    EvaluationAuditRecord,
    EvaluationRecordsError,
)
from chorais.execution.plugin_admission import PluginOrigin, plugin_origin_from_metadata

__all__ = [
    "PROVENANCE_UNKNOWN",
    "CHAIN_QUESTION_USER_ACCOUNT_ROLE",
    "CHAIN_QUESTION_ASSEMBLY",
    "CHAIN_QUESTION_SCENA",
    "CHAIN_QUESTION_REGISTRY_OBJECT",
    "CHAIN_QUESTION_PLUGIN_DISTRIBUTION",
    "CHAIN_QUESTION_PLUGIN_VERSION",
    "CHAIN_QUESTION_NAMESPACE",
    "CHAIN_QUESTION_ORDER",
    "ProvenanceLink",
    "ProvenanceChainEvaluation",
    "ProvenanceFinding",
    "PublisherIdentityRecord",
    "TrustRevocationRecord",
    "TrustRevocationOutcome",
    "ReplayEligibility",
    "ProvenanceEvaluationError",
    "ProvenanceImmutabilityError",
    "evaluate_provenance_chain",
    "evaluate_plugin_of_origin",
    "record_publisher_identity",
    "assert_publisher_identity_preserved",
    "assert_history_unmodified",
    "apply_trust_revocation",
    "evaluate_replay_under_current_trust",
]


# NR-1: unknown provenance is a distinct, representable value — never a
# fabricated value, never an empty-silent absence.
PROVENANCE_UNKNOWN = "UNKNOWN"

# §6B chain-question capability set. Ordering of the links is not mandated
# (OQ-3): the questions are enumerated as a capability, not a sequence.
CHAIN_QUESTION_USER_ACCOUNT_ROLE = "user_account_role"
CHAIN_QUESTION_ASSEMBLY = "assembly"
CHAIN_QUESTION_SCENA = "scena"
CHAIN_QUESTION_REGISTRY_OBJECT = "registry_object"
CHAIN_QUESTION_PLUGIN_DISTRIBUTION = "plugin_distribution"
CHAIN_QUESTION_PLUGIN_VERSION = "plugin_version"
CHAIN_QUESTION_NAMESPACE = "namespace"

CHAIN_QUESTION_ORDER: tuple[str, ...] = (
    CHAIN_QUESTION_USER_ACCOUNT_ROLE,
    CHAIN_QUESTION_ASSEMBLY,
    CHAIN_QUESTION_SCENA,
    CHAIN_QUESTION_REGISTRY_OBJECT,
    CHAIN_QUESTION_PLUGIN_DISTRIBUTION,
    CHAIN_QUESTION_PLUGIN_VERSION,
    CHAIN_QUESTION_NAMESPACE,
)


class ProvenanceEvaluationError(RuntimeError):
    """Raised when provenance evaluation semantics are violated (§6, §6B)."""


class ProvenanceImmutabilityError(RuntimeError):
    """Raised when historical provenance would be rewritten (§6A.1, NR-10)."""


@dataclass(frozen=True)
class ProvenanceLink:
    """One §6B chain question answered, or explicitly unknown (NR-1)."""

    question: str
    value: str | None
    known: bool

    def __post_init__(self) -> None:
        if self.question not in CHAIN_QUESTION_ORDER:
            raise ProvenanceEvaluationError(
                f"Unknown provenance chain question {self.question!r}; the §6B "
                f"capability set is {list(CHAIN_QUESTION_ORDER)}."
            )
        if self.known and not (isinstance(self.value, str) and self.value):
            raise ProvenanceEvaluationError(
                f"chain question {self.question!r} is marked known but carries "
                "no value; a known link carries its value"
            )
        if not self.known and self.value is not None:
            raise ProvenanceEvaluationError(
                f"chain question {self.question!r} is unknown but carries a "
                f"value {self.value!r}; unknown provenance is represented as "
                f"the distinct {PROVENANCE_UNKNOWN!r} value (NR-1), never as a "
                "guessed value"
            )

    @property
    def represented_value(self) -> str:
        """The representable value: the link value, or the UNKNOWN marker."""
        return self.value if self.value is not None else PROVENANCE_UNKNOWN


@dataclass(frozen=True)
class ProvenanceChainEvaluation:
    """Evaluation of a provenance chain against the §6B capability set."""

    subject: str
    links: tuple[ProvenanceLink, ...]
    audit_record: EvaluationAuditRecord

    def __post_init__(self) -> None:
        questions = [link.question for link in self.links]
        if questions != list(CHAIN_QUESTION_ORDER):
            raise ProvenanceEvaluationError(
                "a provenance chain evaluation answers every §6B question "
                f"in canonical enumeration order; got {questions}"
            )

    def link(self, question: str) -> ProvenanceLink:
        for link in self.links:
            if link.question == question:
                return link
        raise ProvenanceEvaluationError(f"chain question {question!r} is not part of this evaluation")

    @property
    def complete(self) -> bool:
        return all(link.known for link in self.links)


@dataclass(frozen=True)
class ProvenanceFinding:
    """A provenance finding consumable by governance (§9.2, NR-9)."""

    subject: str
    completeness: str  # illustrative: "complete" | "incomplete" | "unknown"
    plugin_of_origin: str  # distribution identity or PROVENANCE_UNKNOWN
    basis: tuple[str, ...]

    def __post_init__(self) -> None:
        if self.completeness not in ("complete", "incomplete", "unknown"):
            raise ProvenanceEvaluationError(
                f"provenance finding completeness {self.completeness!r} is not "
                "an illustrative outcome (complete | incomplete | unknown)"
            )


@dataclass(frozen=True)
class PublisherIdentityRecord:
    """A historically preserved publisher-identity record (§6B).

    Immutable on creation (frozen dataclass): subsequent changes to current
    state never rewrite the recorded identity.
    """

    subject: str
    publisher_identity: str
    recorded_context: str


@dataclass(frozen=True)
class TrustRevocationRecord:
    """A trust revocation recorded as a future-facing decision input (§6A.2).

    Revocation is a record about the future; it does not mutate Existing
    Traces, Existing Logs or Historical Provenance.
    """

    subject: str
    reason: str
    revocation_context: str


@dataclass(frozen=True)
class TrustRevocationOutcome:
    """The outcome of applying a trust revocation (§6A.2).

    ``post_revocation_history`` is byte-identical to the pre-revocation
    history (asserted at construction); ``affects_future_decisions`` records
    that revocation operates forward through governance decisions only.
    """

    revocation: TrustRevocationRecord
    pre_revocation_history: str
    post_revocation_history: str
    affects_future_decisions: bool = True

    def __post_init__(self) -> None:
        if self.pre_revocation_history != self.post_revocation_history:
            raise ProvenanceImmutabilityError(
                "trust revocation rewrote historical provenance: pre- and "
                "post-revocation history differ (§6A.1, §6A.2, NR-10). "
                "Revocation affects future behaviour through governance "
                "decisions; it never modifies Existing Traces, Existing Logs "
                "or Historical Provenance."
            )


@dataclass(frozen=True)
class ReplayEligibility:
    """Replay evaluated under current trust and governance (§6A.3).

    Participation posture only: replay ownership, including Deterministic
    Replay Inputs, remains ADR-0104.
    """

    replayable: bool
    reason: str
    evaluated_under: str  # description of the current-trust input consumed


def evaluate_provenance_chain(
    subject: str,
    provided: Mapping[str, str],
) -> ProvenanceChainEvaluation:
    """Evaluate a provenance chain against the §6B question set (NR-1).

    ``provided`` maps chain questions to their known values. Every §6B
    question is answered; questions without supplied data are represented as
    the distinct ``UNKNOWN`` value — unknown provenance is representable
    (NR-1) and is never fabricated. No storage model or serialization format
    is adopted (OQ-3): ``provided`` values are read from existing records.
    """
    if not isinstance(subject, str) or not subject:
        raise ProvenanceEvaluationError("provenance chain subject must be a non-empty string")
    unknown_questions = sorted(set(provided) - set(CHAIN_QUESTION_ORDER))
    if unknown_questions:
        raise ProvenanceEvaluationError(
            f"supplied provenance contains non-§6B questions {unknown_questions}; "
            f"the capability set is {list(CHAIN_QUESTION_ORDER)}."
        )

    links: list[ProvenanceLink] = []
    for question in CHAIN_QUESTION_ORDER:
        value = provided.get(question)
        if isinstance(value, str) and value:
            links.append(ProvenanceLink(question=question, value=value, known=True))
        else:
            links.append(ProvenanceLink(question=question, value=None, known=False))

    known_count = sum(1 for link in links if link.known)
    audit = EvaluationAuditRecord(
        flow=AUDIT_FLOW_PROVENANCE_EVALUATION,
        subject=subject,
        consumed_inputs=tuple(f"chain question {q}" for q in CHAIN_QUESTION_ORDER),
        emitted=(
            f"provenance chain evaluation ({known_count} known / "
            f"{len(links) - known_count} unknown links; NR-1 unknown "
            "representable)",
        ),
        notes=("§6B capability evaluation; no provenance format adopted (OQ-3)",),
    )
    return ProvenanceChainEvaluation(subject=subject, links=tuple(links), audit_record=audit)


def evaluate_plugin_of_origin(
    is_plugin_originated: bool,
    origin: PluginOrigin | None,
    metadata_extensions: Mapping[str, Any] | None = None,
) -> ProvenanceLink:
    """Determine Plugin-of-Origin for a registry object (§6B).

    Plugin-of-Origin is an architectural fact: the platform determines which
    plugin distribution caused a registry object to exist.

    - A Plugin-originated object carries its origin (``origin``, or read from
      ``metadata_extensions`` via the Stratum 1 carriage). A Plugin-originated
      object whose origin record is absent is architecturally invalid (§9):
      loud error, never a guessed origin.
    - A non-Plugin-originated object resolves to the distinct ``UNKNOWN``
      value (NR-1) — unknown, not fabricated.
    """
    if is_plugin_originated:
        if origin is None:
            if metadata_extensions is None:
                raise ProvenanceEvaluationError(
                    "Plugin-originated registry object carries no PluginOrigin "
                    "and no metadata to read it from: loss of plugin origin "
                    "information is architecturally invalid (§9)"
                )
            origin = plugin_origin_from_metadata(metadata_extensions)
        return ProvenanceLink(
            question=CHAIN_QUESTION_PLUGIN_DISTRIBUTION,
            value=origin.distribution,
            known=True,
        )
    if origin is not None:
        raise ProvenanceEvaluationError(
            "a non-Plugin-originated object carries a PluginOrigin record; "
            "origin carriage and origination flag contradict each other (§9)"
        )
    return ProvenanceLink(question=CHAIN_QUESTION_PLUGIN_DISTRIBUTION, value=None, known=False)


def record_publisher_identity(subject: str, publisher_identity: str, context: str) -> PublisherIdentityRecord:
    """Record publisher identity as historically preserved evidence (§6B).

    Publisher identity is governance-relevant; once recorded it is
    historically preserved and subsequent changes never rewrite the record.
    """
    if not (isinstance(publisher_identity, str) and publisher_identity):
        raise ProvenanceEvaluationError(
            "publisher identity must be a non-empty value; an absent publisher "
            f"identity is represented as {PROVENANCE_UNKNOWN!r} (NR-1), not as "
            "an empty record"
        )
    return PublisherIdentityRecord(
        subject=subject, publisher_identity=publisher_identity, recorded_context=context
    )


def assert_publisher_identity_preserved(
    record: PublisherIdentityRecord,
    subsequent_current_state: Mapping[str, str],
) -> None:
    """Guard: later changes never rewrite the recorded publisher identity (§6B).

    ``subsequent_current_state`` may evolve freely except for the recorded
    publisher identity: any change raises :class:`ProvenanceImmutabilityError`.
    """
    current = subsequent_current_state.get("publisher_identity")
    if current is not None and current != record.publisher_identity:
        raise ProvenanceImmutabilityError(
            f"subsequent state carries publisher identity {current!r} for "
            f"subject {record.subject!r}, but the historically preserved "
            f"record holds {record.publisher_identity!r}: publisher identity, "
            "once recorded, is historically preserved and later changes do "
            "not rewrite historical records (§6B)"
        )


def assert_history_unmodified(pre_serialised: str, post_serialised: str) -> None:
    """Guard: historical provenance is immutable (§6A.1, NR-10).

    Any difference between the pre- and post-serialisation of historical
    provenance raises :class:`ProvenanceImmutabilityError`. This is the NR-10
    enforcement point for trust, integrity and governance outcomes: none of
    them may rewrite provenance records, traces or logs.
    """
    if pre_serialised != post_serialised:
        raise ProvenanceImmutabilityError(
            "historical provenance changed across an operation: trust, "
            "integrity and governance outcomes SHALL NOT rewrite provenance "
            "(§6A.1, NR-10)"
        )


def apply_trust_revocation(
    pre_revocation_history: str,
    revocation: TrustRevocationRecord,
) -> TrustRevocationOutcome:
    """Apply a trust revocation without mutating history (§6A.2, NR-10).

    The revocation is recorded as a future-facing decision input; the
    post-revocation history is byte-identical to the pre-revocation history
    (verified at construction). Revocation may affect future behaviour only
    through governance decisions.
    """
    if not isinstance(revocation, TrustRevocationRecord):
        raise EvaluationRecordsError(
            "apply_trust_revocation requires a TrustRevocationRecord; other "
            "objects are not revocation records"
        )
    return TrustRevocationOutcome(
        revocation=revocation,
        pre_revocation_history=pre_revocation_history,
        post_revocation_history=pre_revocation_history,
    )


def evaluate_replay_under_current_trust(
    replay_request: str,
    current_trust_description: str,
    current_trust_admits: bool,
) -> ReplayEligibility:
    """Evaluate replay as a new execution request under current trust (§6A.3).

    A previously valid execution may become non-replayable following trust
    revocation; historical records remain unaffected. This is participation
    posture only: replay ownership, including Deterministic Replay Inputs,
    remains ADR-0104. The evaluation neither re-executes nor modifies any
    record.
    """
    if not (isinstance(current_trust_description, str) and current_trust_description):
        raise ProvenanceEvaluationError(
            "replay evaluation requires a description of the current-trust "
            "input consumed (§6A.3: replay is evaluated under current trust)"
        )
    if current_trust_admits:
        reason = "current trust and governance admit the replay request"
    else:
        reason = (
            "current trust does not admit the replay request: a previously "
            "valid execution may become non-replayable following trust "
            "revocation (§6A.3); historical records remain unaffected"
        )
    return ReplayEligibility(
        replayable=current_trust_admits,
        reason=reason,
        evaluated_under=current_trust_description,
    )