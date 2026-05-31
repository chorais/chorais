"""X.8.2.D — Security Evaluator canonicalization.

Defines the canonical security evaluator as the second evaluator in the
X.8.2.B pipeline ordering.

Responsibilities:
- trust boundary enforcement
- immutability enforcement
- cross-workspace isolation checks
- remote execution safety checks
- provenance trust checks
- unsafe lifecycle-state security checks (ADR-0058-consumptive)
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, ClassVar, Mapping

from chorais.execution.evaluators.contract import (
    BaseEvaluator,
    EvaluatorContext,
    EvaluatorDiagnostic,
    EvaluatorMetadata,
    EvaluatorResult,
    EvaluatorSeverity,
    EvaluatorSubject,
)


class SecurityPosture(str, Enum):
    OPEN = "open"
    RESTRICTED = "restricted"
    HARDENED = "hardened"
    ISOLATED = "isolated"
    AUDIT = "audit"
    PRODUCTION = "production"


_TRUST_RANK: dict[str, int] = {
    "untrusted": 0,
    "guest": 1,
    "external": 2,
    "partner": 3,
    "authorized": 4,
    "trusted": 5,
    "high_trust": 6,
}


@dataclass(frozen=True, slots=True)
class SecurityPolicy:
    """Static security posture configuration consumed by SecurityEvaluator."""

    allowed_operations_by_posture: Mapping[str, frozenset[str]] = field(
        default_factory=lambda: {
            SecurityPosture.OPEN.value: frozenset(
                {
                    "registry_resolution",
                    "scena_creation",
                    "scena_ingestion",
                    "scena_materialization",
                    "scena_persistence",
                    "scena_retrieval",
                    "scena_execution",
                    "scena_replay",
                    "scena_archive",
                    "scena_purge",
                    "scena_promotion",
                }
            ),
            SecurityPosture.RESTRICTED.value: frozenset(
                {
                    "registry_resolution",
                    "scena_creation",
                    "scena_ingestion",
                    "scena_materialization",
                    "scena_persistence",
                    "scena_retrieval",
                    "scena_execution",
                    "scena_replay",
                    "scena_archive",
                    "scena_promotion",
                }
            ),
            SecurityPosture.HARDENED.value: frozenset(
                {
                    "registry_resolution",
                    "scena_ingestion",
                    "scena_materialization",
                    "scena_persistence",
                    "scena_retrieval",
                    "scena_execution",
                    "scena_archive",
                    "scena_replay",
                }
            ),
            SecurityPosture.ISOLATED.value: frozenset(
                {
                    "registry_resolution",
                    "scena_ingestion",
                    "scena_materialization",
                    "scena_persistence",
                    "scena_retrieval",
                    "scena_execution",
                    "scena_archive",
                }
            ),
            SecurityPosture.AUDIT.value: frozenset(
                {
                    "registry_resolution",
                    "scena_retrieval",
                    "scena_replay",
                }
            ),
            SecurityPosture.PRODUCTION.value: frozenset(
                {
                    "registry_resolution",
                    "scena_ingestion",
                    "scena_materialization",
                    "scena_persistence",
                    "scena_retrieval",
                    "scena_execution",
                    "scena_archive",
                    "scena_replay",
                }
            ),
        }
    )

    minimum_trust_by_posture: Mapping[str, str] = field(
        default_factory=lambda: {
            SecurityPosture.OPEN.value: "external",
            SecurityPosture.RESTRICTED.value: "authorized",
            SecurityPosture.HARDENED.value: "trusted",
            SecurityPosture.ISOLATED.value: "trusted",
            SecurityPosture.AUDIT.value: "authorized",
            SecurityPosture.PRODUCTION.value: "trusted",
        }
    )


class SecurityEvaluator(BaseEvaluator):
    """Canonical security evaluator (X.8.2.D)."""

    evaluator_name: ClassVar[str] = "security"

    def __init__(self, *, policy: SecurityPolicy | None = None) -> None:
        self._policy = policy or SecurityPolicy()

    def evaluate(
        self,
        *,
        subject: EvaluatorSubject,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        diagnostics: list[EvaluatorDiagnostic] = []

        security = self._as_map(metadata.metadata_extensions.get("security_contract"))
        if not security:
            diagnostics.append(
                self._diag(
                    code="X7S01",
                    severity=EvaluatorSeverity.ERROR,
                    message="Missing security_contract metadata",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        malformed = self._validate_security_shape(security, subject)
        diagnostics.extend(malformed)
        if malformed:
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        operation = self._resolve_operation(subject, security)
        posture = self._normalize_posture(context.posture)

        allowed_postures = self._as_str_set(security.get("allowed_postures"))
        if allowed_postures and posture not in allowed_postures:
            diagnostics.append(
                self._diag(
                    code="X7S05",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Security contract does not allow current posture",
                    subject=subject,
                    details={"posture": posture, "allowed_postures": sorted(allowed_postures)},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        authoritative_security_posture = self._as_map(
            metadata.metadata_extensions.get("authoritative_security_posture")
        )
        posture_level = str(authoritative_security_posture.get("security_level", "")).strip().lower()
        if posture_level == "untrusted":
            diagnostics.append(
                self._diag(
                    code="X7S06",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Authoritative security posture is untrusted",
                    subject=subject,
                    details={"security_level": posture_level},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))
        if posture_level == "guest":
            diagnostics.append(
                self._diag(
                    code="X7S07",
                    severity=EvaluatorSeverity.WARN,
                    message="Authoritative security posture is guest",
                    subject=subject,
                    details={"security_level": posture_level},
                )
            )

        loader_trust = self._as_int(authoritative_security_posture.get("loader_trust"), default=2)
        provider_trust = self._as_int(authoritative_security_posture.get("provider_trust"), default=2)
        persona_trust = self._as_int(authoritative_security_posture.get("persona_trust"), default=2)
        pipe_trust = self._as_int(authoritative_security_posture.get("pipe_trust"), default=2)
        if not (loader_trust >= provider_trust >= persona_trust >= pipe_trust):
            diagnostics.append(
                self._diag(
                    code="X7S08",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Authoritative security posture trust chain is non-monotonic",
                    subject=subject,
                    details={
                        "loader_trust": loader_trust,
                        "provider_trust": provider_trust,
                        "persona_trust": persona_trust,
                        "pipe_trust": pipe_trust,
                    },
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 1) Posture operation gate.
        allowed_ops = self._policy.allowed_operations_by_posture.get(posture, frozenset())
        if operation not in allowed_ops:
            diagnostics.append(
                self._diag(
                    code="X7S10",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Operation is disallowed in current security posture",
                    subject=subject,
                    details={"operation": operation, "posture": posture},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 2) trust boundary checks.
        subject_trust = str(security.get("trust_level", "")).strip().lower()
        minimum_trust = str(self._policy.minimum_trust_by_posture.get(posture, "authorized")).lower()
        if self._trust_rank(subject_trust) < self._trust_rank(minimum_trust):
            diagnostics.append(
                self._diag(
                    code="X7S11",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Subject trust level is below posture minimum",
                    subject=subject,
                    details={"trust_level": subject_trust, "minimum_trust": minimum_trust},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        asset_trust_levels = self._as_map(security.get("asset_trust_levels"))
        subject_assets = self._as_str_list(self._extract_subject_assets(subject))
        for asset in subject_assets:
            asset_trust = str(asset_trust_levels.get(asset, subject_trust)).strip().lower()
            if self._trust_rank(asset_trust) < self._trust_rank(minimum_trust):
                diagnostics.append(
                    self._diag(
                        code="X7S12",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Asset trust level is below posture minimum",
                        subject=subject,
                        details={"asset": asset, "asset_trust": asset_trust, "minimum_trust": minimum_trust},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 3) immutability checks.
        if bool(security.get("immutable_subject", True)):
            if bool(self._as_map(subject).get("mutated", False)):
                diagnostics.append(
                    self._diag(
                        code="X7S20",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Subject immutability violation detected",
                        subject=subject,
                        details={},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        subject_map = self._as_map(subject)
        subject_hash = str(subject_map.get("subject_hash", "")).strip()
        expected_hash = str(subject_map.get("expected_subject_hash", "")).strip()
        if subject_hash and expected_hash and subject_hash != expected_hash:
            diagnostics.append(
                self._diag(
                    code="X7S21",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Subject hash mismatch indicates mutation",
                    subject=subject,
                    details={"subject_hash": subject_hash, "expected_subject_hash": expected_hash},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 4) workspace isolation checks.
        security_workspace = str(security.get("workspace_id", "")).strip()
        subject_workspace = str(subject_map.get("workspace_id", "")).strip()
        allow_cross_workspace = bool(security.get("allow_cross_workspace", False))
        if context.workspace_id is not None:
            if security_workspace and security_workspace != context.workspace_id and not allow_cross_workspace:
                diagnostics.append(
                    self._diag(
                        code="X7S30",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Cross-workspace access blocked by security boundary",
                        subject=subject,
                        details={
                            "subject_workspace": security_workspace,
                            "request_workspace": context.workspace_id,
                        },
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

            if subject_workspace and subject_workspace != context.workspace_id and not allow_cross_workspace:
                diagnostics.append(
                    self._diag(
                        code="X7S31",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Subject workspace mismatches request workspace",
                        subject=subject,
                        details={
                            "subject_workspace": subject_workspace,
                            "request_workspace": context.workspace_id,
                        },
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 5) remote execution checks.
        remote_requested = bool(subject_map.get("remote_execution", False))
        allow_remote_execution = bool(security.get("allow_remote_execution", False))
        require_remote_execution = bool(security.get("require_remote_execution", False))

        if remote_requested and not allow_remote_execution:
            diagnostics.append(
                self._diag(
                    code="X7S40",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Remote execution is disallowed by security policy",
                    subject=subject,
                    details={"operation": operation},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_execution" and require_remote_execution and not remote_requested:
            diagnostics.append(
                self._diag(
                    code="X7S41",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Remote execution is required but not requested",
                    subject=subject,
                    details={"operation": operation},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if posture == SecurityPosture.ISOLATED.value and remote_requested:
            diagnostics.append(
                self._diag(
                    code="X7S42",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Remote execution is blocked in isolated posture",
                    subject=subject,
                    details={"posture": posture},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 6) provenance trust checks.
        provenance = self._as_map(metadata.provenance_metadata)
        if not provenance:
            diagnostics.append(
                self._diag(
                    code="X7S50",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Missing provenance metadata for security enforcement",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        provenance_source = str(provenance.get("source_type", "")).strip().lower()
        provenance_id = str(provenance.get("source_id", "")).strip()
        if not provenance_source or not provenance_id:
            diagnostics.append(
                self._diag(
                    code="X7S51",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Malformed provenance metadata for security enforcement",
                    subject=subject,
                    details={"provenance": dict(provenance)},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        trusted_sources = self._as_str_set(security.get("trusted_sources"))
        if trusted_sources and provenance_source not in trusted_sources:
            diagnostics.append(
                self._diag(
                    code="X7S52",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Provenance source violates trust boundary rules",
                    subject=subject,
                    details={"source_type": provenance_source},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        provenance_trust_level = str(provenance.get("trust_level", subject_trust)).strip().lower()
        minimum_provenance_trust = str(security.get("provenance_trust_minimum", minimum_trust)).strip().lower()
        if self._trust_rank(provenance_trust_level) < self._trust_rank(minimum_provenance_trust):
            diagnostics.append(
                self._diag(
                    code="X7S53",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Provenance trust level is too low for security posture",
                    subject=subject,
                    details={
                        "provenance_trust": provenance_trust_level,
                        "minimum_trust": minimum_provenance_trust,
                    },
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 7) unsafe state checks.
        lifecycle = self._as_map(metadata.lifecycle_metadata)
        state = str(lifecycle.get("state", "")).strip().upper()
        storage_tier = str(lifecycle.get("storage_tier", "")).strip().upper()

        if state == "PURGED":
            diagnostics.append(
                self._diag(
                    code="X7S60",
                    severity=EvaluatorSeverity.BLOCK,
                    message="PURGED scena cannot be accessed",
                    subject=subject,
                    details={"state": state},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_execution" and state in {"FAILED", "ARCHIVED"} and posture in {
            SecurityPosture.HARDENED.value,
            SecurityPosture.ISOLATED.value,
            SecurityPosture.PRODUCTION.value,
        }:
            diagnostics.append(
                self._diag(
                    code="X7S61",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Unsafe scena state for execution in current posture",
                    subject=subject,
                    details={"state": state, "posture": posture},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_promotion" and state == "ACTIVE":
            diagnostics.append(
                self._diag(
                    code="X7S62",
                    severity=EvaluatorSeverity.BLOCK,
                    message="ACTIVE scena cannot be promoted",
                    subject=subject,
                    details={"state": state},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_retrieval" and not bool(security.get("allow_retrieval", True)):
            diagnostics.append(
                self._diag(
                    code="X7S63",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Scena retrieval blocked by security policy",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_promotion" and not bool(security.get("allow_promotion", True)):
            diagnostics.append(
                self._diag(
                    code="X7S64",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Scena promotion blocked by security policy",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_replay" and not bool(security.get("allow_replay", True)):
            diagnostics.append(
                self._diag(
                    code="X7S65",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Scena replay blocked by security policy",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_promotion" and storage_tier == "COLD":
            if not bool(security.get("allow_cold_promotion", False)):
                diagnostics.append(
                    self._diag(
                        code="X7S66",
                        severity=EvaluatorSeverity.BLOCK,
                        message="COLD-tier promotion blocked by security policy",
                        subject=subject,
                        details={"storage_tier": storage_tier},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        diagnostics.append(
            self._diag(
                code="X7S90",
                severity=EvaluatorSeverity.INFO,
                message="Security evaluation passed",
                subject=subject,
                details={"operation": operation, "posture": posture},
            )
        )
        return EvaluatorResult(allowed=True, diagnostics=tuple(diagnostics))

    @staticmethod
    def _as_map(value: Any) -> Mapping[str, Any]:
        return value if isinstance(value, Mapping) else {}

    @staticmethod
    def _as_str_set(value: Any) -> frozenset[str]:
        if not isinstance(value, (list, tuple, set, frozenset)):
            return frozenset()
        return frozenset(str(item).strip().lower() for item in value if str(item).strip())

    @staticmethod
    def _as_str_list(value: Any) -> list[str]:
        if not isinstance(value, (list, tuple, set, frozenset)):
            return []
        return [str(item).strip() for item in value if str(item).strip()]

    @staticmethod
    def _as_int(value: Any, *, default: int) -> int:
        try:
            parsed = int(value)
        except (TypeError, ValueError):
            return default
        if parsed < 0:
            return 0
        if parsed > 2:
            return 2
        return parsed

    @staticmethod
    def _extract_subject_assets(subject: EvaluatorSubject) -> Any:
        subject_map = subject if isinstance(subject, Mapping) else {}
        assets = subject_map.get("assets")
        if assets is not None:
            return assets
        out: list[str] = []
        for key in ("provider", "persona", "pipe", "asset", "name"):
            value = str(subject_map.get(key, "")).strip()
            if value:
                out.append(value)
        return out

    @staticmethod
    def _resolve_operation(subject: EvaluatorSubject, security: Mapping[str, Any]) -> str:
        if isinstance(subject, Mapping):
            candidate = str(subject.get("operation", "")).strip()
            if candidate:
                return candidate
        return str(security.get("operation", "registry_resolution")).strip() or "registry_resolution"

    @staticmethod
    def _resolve_category(subject: EvaluatorSubject, security: Mapping[str, Any]) -> str:
        if isinstance(subject, Mapping):
            candidate = str(subject.get("category", "")).strip()
            if candidate:
                return candidate
        return str(security.get("category", "unknown")).strip() or "unknown"

    @staticmethod
    def _normalize_posture(posture: str) -> str:
        p = posture.strip().lower()
        return p if p in {item.value for item in SecurityPosture} else SecurityPosture.RESTRICTED.value

    @staticmethod
    def _trust_rank(level: str) -> int:
        return _TRUST_RANK.get(level.strip().lower(), -1)

    def _validate_security_shape(
        self,
        security: Mapping[str, Any],
        subject: EvaluatorSubject,
    ) -> list[EvaluatorDiagnostic]:
        diagnostics: list[EvaluatorDiagnostic] = []
        required_fields = (
            "trust_level",
            "asset_trust_levels",
            "workspace_id",
            "provenance_trust_minimum",
            "immutable_subject",
            "allow_promotion",
            "allow_retrieval",
            "allow_replay",
            "allow_cross_workspace",
            "allow_remote_execution",
            "allowed_postures",
        )
        missing = [field for field in required_fields if field not in security]
        if missing:
            diagnostics.append(
                self._diag(
                    code="X7S02",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed security metadata: missing required fields",
                    subject=subject,
                    details={"missing_fields": missing},
                )
            )

        if "asset_trust_levels" in security and not isinstance(security.get("asset_trust_levels"), Mapping):
            diagnostics.append(
                self._diag(
                    code="X7S03",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed security metadata: asset_trust_levels must be a mapping",
                    subject=subject,
                    details={"asset_trust_levels_type": type(security.get("asset_trust_levels")).__name__},
                )
            )

        allowed_postures = security.get("allowed_postures")
        if allowed_postures is not None and not isinstance(allowed_postures, (list, tuple, set, frozenset)):
            diagnostics.append(
                self._diag(
                    code="X7S04",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed security metadata: allowed_postures must be a sequence",
                    subject=subject,
                    details={"allowed_postures_type": type(allowed_postures).__name__},
                )
            )
        return diagnostics

    def _diag(
        self,
        *,
        code: str,
        severity: EvaluatorSeverity,
        message: str,
        subject: EvaluatorSubject,
        details: Mapping[str, Any],
    ) -> EvaluatorDiagnostic:
        entry_id = "*"
        category = "scenas"
        if isinstance(subject, Mapping):
            entry_id = str(subject.get("id") or subject.get("run_id") or subject.get("name") or "*")
            category = str(subject.get("category") or "scenas")
        return EvaluatorDiagnostic(
            code=code,
            severity=severity,
            evaluator_name=self.evaluator_name,
            message=message,
            boundary="x82d_security_evaluator",
            category=category,
            entry_id=entry_id,
            details=dict(details),
        )


__all__ = [
    "SecurityEvaluator",
    "SecurityPolicy",
    "SecurityPosture",
]
