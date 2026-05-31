"""X.8.2.A — Canonical evaluator interface contract.

Defines the shared evaluator protocol and immutable input/output models used by
all X.8.2 evaluators.

This module is intentionally policy-agnostic. It defines framework contracts,
not evaluator-specific decision logic.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
import hashlib
import json
import re
from types import MappingProxyType
from typing import Any, ClassVar, Mapping, Protocol, runtime_checkable


class EvaluatorSeverity(str, Enum):
    """Canonical evaluator diagnostic severities."""

    INFO = "INFO"
    WARN = "WARN"
    ERROR = "ERROR"
    BLOCK = "BLOCK"


EvaluatorSubject = Any


class EvaluatorDiagnosticDomain(str, Enum):
    """Canonical evaluator diagnostic namespaces (X.8.2.J)."""

    GOVERNANCE = "X7G"
    SECURITY = "X7S"
    PRECEDENCE = "X7P"
    FEDERATION = "X7F"
    COMPATIBILITY = "X7CP"
    REPLAY_SEALING = "X7R"


EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR: Mapping[str, EvaluatorDiagnosticDomain] = {
    "governance": EvaluatorDiagnosticDomain.GOVERNANCE,
    "security": EvaluatorDiagnosticDomain.SECURITY,
    "precedence": EvaluatorDiagnosticDomain.PRECEDENCE,
    "federation": EvaluatorDiagnosticDomain.FEDERATION,
    "compatibility": EvaluatorDiagnosticDomain.COMPATIBILITY,
    "replay_sealing": EvaluatorDiagnosticDomain.REPLAY_SEALING,
}

_DIAGNOSTIC_CODE_PATTERN = re.compile(r"^X7(?:G|S|P|F|CP|R)[0-9]{2}$")


@dataclass(frozen=True, slots=True)
class DiagnosticProvenance:
    """Canonical diagnostic provenance payload (X.8.2.J §3.5)."""

    workspace_id: str | None = None
    scena_id: str | None = None
    registry_entry_id: str | None = None
    federated_node_id: str | None = None
    posture: str | None = None
    trust_level: str | None = None

    def canonical_payload(self) -> dict[str, Any]:
        return {
            "workspace_id": self.workspace_id,
            "scena_id": self.scena_id,
            "registry_entry_id": self.registry_entry_id,
            "federated_node_id": self.federated_node_id,
            "posture": self.posture,
            "trust_level": self.trust_level,
        }


@dataclass(frozen=True, slots=True)
class EvaluatorDiagnostic:
    """Structured evaluator diagnostic payload (X.8.2.A §7)."""

    code: str
    severity: EvaluatorSeverity
    evaluator_name: str
    message: str
    boundary: str
    category: str
    entry_id: str
    details: Mapping[str, Any] = field(default_factory=dict)
    provenance: DiagnosticProvenance = field(default_factory=DiagnosticProvenance)

    def __post_init__(self) -> None:
        normalized_code = self.code.strip().upper()
        if not _DIAGNOSTIC_CODE_PATTERN.fullmatch(normalized_code):
            raise ValueError(
                "Diagnostic code must match canonical evaluator family pattern "
                "X7<Domain><NN>"
            )

        evaluator_name = self.evaluator_name.strip().lower()
        expected_domain = EVALUATOR_DIAGNOSTIC_DOMAIN_BY_EVALUATOR.get(evaluator_name)
        if expected_domain is not None and not normalized_code.startswith(expected_domain.value):
            raise ValueError(
                "Diagnostic code prefix does not match evaluator namespace: "
                f"evaluator={evaluator_name}, code={normalized_code}"
            )

        normalized_details = dict(self.details)
        if not self.message.strip():
            raise ValueError("Diagnostic message must be non-empty")

        provenance = self.provenance
        if isinstance(provenance, Mapping):
            provenance = DiagnosticProvenance(
                workspace_id=_to_str_or_none(provenance.get("workspace_id")),
                scena_id=_to_str_or_none(provenance.get("scena_id")),
                registry_entry_id=_to_str_or_none(provenance.get("registry_entry_id")),
                federated_node_id=_to_str_or_none(provenance.get("federated_node_id")),
                posture=_to_str_or_none(provenance.get("posture")),
                trust_level=_to_str_or_none(provenance.get("trust_level")),
            )
        if provenance == DiagnosticProvenance():
            provenance = DiagnosticProvenance(
                workspace_id=_to_str_or_none(
                    normalized_details.get("workspace_id")
                    or normalized_details.get("request_workspace")
                    or normalized_details.get("current_workspace")
                ),
                scena_id=self.entry_id if self.category == "scenas" else _to_str_or_none(normalized_details.get("scena_id")),
                registry_entry_id=self.entry_id,
                federated_node_id=_to_str_or_none(
                    normalized_details.get("federated_node_id")
                    or normalized_details.get("remote_node_id")
                ),
                posture=_to_str_or_none(normalized_details.get("posture")),
                trust_level=_to_str_or_none(
                    normalized_details.get("trust_level")
                    or normalized_details.get("minimum_trust")
                ),
            )

        object.__setattr__(self, "code", normalized_code)
        object.__setattr__(self, "evaluator_name", evaluator_name)
        object.__setattr__(self, "details", MappingProxyType(normalized_details))
        object.__setattr__(self, "provenance", provenance)


@dataclass(frozen=True, slots=True)
class EvaluatorMetadata:
    """Read-only metadata model passed to evaluators (X.8.2.A §4.2)."""

    metadata_extensions: Mapping[str, Any] = field(default_factory=dict)
    capability_contracts: Mapping[str, Any] = field(default_factory=dict)
    lifecycle_metadata: Mapping[str, Any] = field(default_factory=dict)
    provenance_metadata: Mapping[str, Any] = field(default_factory=dict)
    posture_metadata: Mapping[str, Any] = field(default_factory=dict)
    workspace_metadata: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "metadata_extensions",
            MappingProxyType(dict(self.metadata_extensions)),
        )
        object.__setattr__(
            self,
            "capability_contracts",
            MappingProxyType(dict(self.capability_contracts)),
        )
        object.__setattr__(
            self,
            "lifecycle_metadata",
            MappingProxyType(dict(self.lifecycle_metadata)),
        )
        object.__setattr__(
            self,
            "provenance_metadata",
            MappingProxyType(dict(self.provenance_metadata)),
        )
        object.__setattr__(
            self,
            "posture_metadata",
            MappingProxyType(dict(self.posture_metadata)),
        )
        object.__setattr__(
            self,
            "workspace_metadata",
            MappingProxyType(dict(self.workspace_metadata)),
        )


@dataclass(frozen=True, slots=True)
class EvaluatorContext:
    """Immutable evaluator invocation context (X.8.2.A §4.3)."""

    workspace_id: str | None
    posture: str
    security_level: str
    federated_context: Mapping[str, Any] = field(default_factory=dict)
    timestamp: datetime | None = None
    registry_canonical_hash: str | None = None
    scena_canonical_hash: str | None = None

    def __post_init__(self) -> None:
        object.__setattr__(
            self,
            "federated_context",
            MappingProxyType(dict(self.federated_context)),
        )


@dataclass(frozen=True, slots=True)
class EvaluatorResult:
    """Canonical evaluator output model (X.8.2.A §5)."""

    allowed: bool
    diagnostics: tuple[EvaluatorDiagnostic, ...] = ()
    transformed_subject: EvaluatorSubject | None = None

    def __post_init__(self) -> None:
        object.__setattr__(self, "diagnostics", tuple(self.diagnostics))

    @property
    def blocked(self) -> bool:
        return not self.allowed

    def canonical_payload(self) -> dict[str, Any]:
        """Replay-safe serialization payload for deterministic hashing."""
        return {
            "allowed": self.allowed,
            "diagnostics": [
                {
                    "code": d.code,
                    "severity": d.severity.value,
                    "evaluator": d.evaluator_name,
                    "evaluator_name": d.evaluator_name,
                    "message": d.message,
                    "boundary": d.boundary,
                    "category": d.category,
                    "entry_id": d.entry_id,
                    "details": dict(d.details),
                    "provenance": d.provenance.canonical_payload(),
                }
                for d in self.diagnostics
            ],
            "transformed_subject": self.transformed_subject,
        }

    def canonical_hash(self) -> str:
        """Deterministic result hash for replay surfaces (X.8.2.A §6.4)."""
        return _canonical_hash(self.canonical_payload())


@runtime_checkable
class BaseEvaluator(Protocol):
    """Canonical evaluator protocol required by all X.8.2 evaluators."""

    evaluator_name: ClassVar[str]

    def evaluate(
        self,
        *,
        subject: EvaluatorSubject,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        ...


def ensure_evaluator_contract(evaluator: BaseEvaluator) -> None:
    """Validate an evaluator instance satisfies the canonical protocol."""
    if not isinstance(evaluator, BaseEvaluator):
        raise TypeError(
            "Evaluator must satisfy BaseEvaluator protocol "
            f"(got {type(evaluator).__name__})"
        )


def _to_str_or_none(value: Any) -> str | None:
    text = str(value).strip() if value is not None else ""
    return text or None


def _canonical_hash(payload: object) -> str:
    normalized = json.dumps(payload, sort_keys=True, separators=(",", ":"), default=str)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()
