"""X.8.2.C — Governance Evaluator canonicalization.

This module defines the canonical governance evaluator as the first evaluator in
X.8.2.B pipeline ordering.

Responsibilities:
- posture enforcement
- workspace boundary enforcement
- operation/category/asset allow-list enforcement
- lifecycle-state governance checks (ADR-0058-consumptive, not definitional)
- retention/purge/archival/replay governance checks
- provenance completeness and trust-boundary checks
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


class GovernancePosture(str, Enum):
    OPEN = "open"
    RESTRICTED = "restricted"
    LOCKED = "locked"
    AUDIT = "audit"
    PRODUCTION = "production"


@dataclass(frozen=True, slots=True)
class GovernancePolicy:
    """Static policy configuration consumed by GovernanceEvaluator."""

    allowed_operations_by_posture: Mapping[str, frozenset[str]] = field(
        default_factory=lambda: {
            GovernancePosture.OPEN.value: frozenset(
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
                }
            ),
            GovernancePosture.RESTRICTED.value: frozenset(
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
            GovernancePosture.LOCKED.value: frozenset({"registry_resolution", "scena_retrieval"}),
            GovernancePosture.AUDIT.value: frozenset(
                {
                    "registry_resolution",
                    "scena_retrieval",
                    "scena_replay",
                }
            ),
            GovernancePosture.PRODUCTION.value: frozenset(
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
        }
    )


class GovernanceEvaluator(BaseEvaluator):
    """Canonical governance evaluator (X.8.2.C)."""

    evaluator_name: ClassVar[str] = "governance"

    def __init__(self, *, policy: GovernancePolicy | None = None) -> None:
        self._policy = policy or GovernancePolicy()

    def evaluate(
        self,
        *,
        subject: EvaluatorSubject,
        metadata: EvaluatorMetadata,
        context: EvaluatorContext,
    ) -> EvaluatorResult:
        diagnostics: list[EvaluatorDiagnostic] = []

        governance = self._as_map(metadata.metadata_extensions.get("governance_contract"))
        if not governance:
            diagnostics.append(
                self._diag(
                    code="X7G01",
                    severity=EvaluatorSeverity.ERROR,
                    message="Missing governance_contract metadata",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        malformed = self._validate_governance_shape(governance, subject)
        diagnostics.extend(malformed)
        if malformed:
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        operation = self._resolve_operation(subject, governance)
        category = self._resolve_category(subject, governance)
        asset_name = self._resolve_asset_name(subject)
        postura = self._normalize_posture(context.posture)

        # 1) Operation posture enforcement
        allowed_ops = self._policy.allowed_operations_by_posture.get(postura, frozenset())
        if operation not in allowed_ops:
            diagnostics.append(
                self._diag(
                    code="X7G10",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Operation is disallowed in current governance posture",
                    subject=subject,
                    details={"operation": operation, "posture": postura},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 2) Governance contract operation allow-list
        allowed_operations = self._as_str_set(governance.get("allowed_operations"))
        if allowed_operations and operation not in allowed_operations:
            diagnostics.append(
                self._diag(
                    code="X7G11",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Operation is not allowed by governance contract",
                    subject=subject,
                    details={"operation": operation},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 3) Category allow-list
        allowed_categories = self._as_str_set(governance.get("allowed_registry_categories"))
        if allowed_categories and category not in allowed_categories:
            diagnostics.append(
                self._diag(
                    code="X7G12",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Registry category access is disallowed by governance policy",
                    subject=subject,
                    details={"category": category},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 4) Asset allow-list (provider/persona/pipe/scena)
        allowed_assets = self._as_str_set(governance.get("allowed_assets"))
        if allowed_assets and asset_name and asset_name not in allowed_assets:
            diagnostics.append(
                self._diag(
                    code="X7G13",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Asset access is disallowed by governance policy",
                    subject=subject,
                    details={"asset": asset_name},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 5) Workspace boundary enforcement
        governance_workspace = str(governance.get("workspace_id", "")).strip()
        if (
            context.workspace_id is not None
            and governance_workspace
            and governance_workspace != context.workspace_id
            and not bool(governance.get("allow_cross_workspace", False))
        ):
            diagnostics.append(
                self._diag(
                    code="X7G20",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Cross-workspace access blocked by governance boundary",
                    subject=subject,
                    details={
                        "subject_workspace": governance_workspace,
                        "request_workspace": context.workspace_id,
                    },
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 6) Lifecycle-state governance checks (consumes ADR-0058 metadata)
        lifecycle = self._as_map(metadata.lifecycle_metadata)
        state = str(lifecycle.get("state", "")).strip()
        allowed_states = self._as_str_set(governance.get("allowed_scena_states"))
        if state and allowed_states and state not in allowed_states:
            diagnostics.append(
                self._diag(
                    code="X7G30",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Scena lifecycle state is disallowed by governance policy",
                    subject=subject,
                    details={"state": state},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 7) Retention rules
        retention = self._as_map(governance.get("retention_policy"))
        if operation == "scena_archive" and retention.get("allow_archive") is False:
            diagnostics.append(
                self._diag(
                    code="X7G40",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Archival blocked by retention policy",
                    subject=subject,
                    details={"operation": operation},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_purge" and retention.get("allow_purge") is False:
            diagnostics.append(
                self._diag(
                    code="X7G41",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Purge blocked by retention policy",
                    subject=subject,
                    details={"operation": operation},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if operation == "scena_replay" and bool(governance.get("allow_replay", True)) is False:
            diagnostics.append(
                self._diag(
                    code="X7G42",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Replay blocked by governance policy",
                    subject=subject,
                    details={"operation": operation},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 8) Ingestion source checks
        if operation == "scena_ingestion":
            allowed_sources = self._as_str_set(governance.get("allowed_ingestion_sources"))
            source = str(self._as_map(metadata.provenance_metadata).get("source_type", "")).strip()
            if allowed_sources and source and source not in allowed_sources:
                diagnostics.append(
                    self._diag(
                        code="X7G50",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Ingestion source is disallowed by governance policy",
                        subject=subject,
                        details={"source_type": source},
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # 9) Provenance checks
        provenance = self._as_map(metadata.provenance_metadata)
        if not provenance:
            diagnostics.append(
                self._diag(
                    code="X7G60",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Missing provenance metadata for governance enforcement",
                    subject=subject,
                    details={},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if not str(provenance.get("source_type", "")).strip() or not str(provenance.get("source_id", "")).strip():
            diagnostics.append(
                self._diag(
                    code="X7G61",
                    severity=EvaluatorSeverity.BLOCK,
                    message="Malformed provenance metadata for governance enforcement",
                    subject=subject,
                    details={"provenance": dict(provenance)},
                )
            )
            return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        if governance_workspace:
            prov_ws = str(provenance.get("workspace_id", "")).strip()
            if prov_ws and prov_ws != governance_workspace:
                diagnostics.append(
                    self._diag(
                        code="X7G62",
                        severity=EvaluatorSeverity.BLOCK,
                        message="Provenance workspace does not match governance workspace",
                        subject=subject,
                        details={
                            "governance_workspace": governance_workspace,
                            "provenance_workspace": prov_ws,
                        },
                    )
                )
                return EvaluatorResult(allowed=False, diagnostics=tuple(diagnostics))

        # Soft informational posture diagnostic for traceability.
        diagnostics.append(
            self._diag(
                code="X7G90",
                severity=EvaluatorSeverity.INFO,
                message="Governance evaluation passed",
                subject=subject,
                details={"operation": operation, "posture": postura},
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
        return frozenset(str(item).strip() for item in value if str(item).strip())

    @staticmethod
    def _resolve_operation(subject: EvaluatorSubject, governance: Mapping[str, Any]) -> str:
        if isinstance(subject, Mapping):
            candidate = str(subject.get("operation", "")).strip()
            if candidate:
                return candidate
        return str(governance.get("operation", "registry_resolution")).strip() or "registry_resolution"

    @staticmethod
    def _resolve_category(subject: EvaluatorSubject, governance: Mapping[str, Any]) -> str:
        if isinstance(subject, Mapping):
            candidate = str(subject.get("category", "")).strip()
            if candidate:
                return candidate
        return str(governance.get("category", "unknown")).strip() or "unknown"

    @staticmethod
    def _resolve_asset_name(subject: EvaluatorSubject) -> str:
        if isinstance(subject, Mapping):
            for key in ("asset", "name", "id", "run_id"):
                value = str(subject.get(key, "")).strip()
                if value:
                    return value
        return ""

    @staticmethod
    def _normalize_posture(posture: str) -> str:
        p = posture.strip().lower()
        return p if p in {p.value for p in GovernancePosture} else GovernancePosture.RESTRICTED.value

    def _validate_governance_shape(
        self,
        governance: Mapping[str, Any],
        subject: EvaluatorSubject,
    ) -> list[EvaluatorDiagnostic]:
        diagnostics: list[EvaluatorDiagnostic] = []
        required_fields = (
            "allowed_operations",
            "allowed_registry_categories",
            "allowed_assets",
            "allowed_scena_states",
            "allowed_ingestion_sources",
            "workspace_id",
            "retention_policy",
            "allow_replay",
        )
        missing = [field for field in required_fields if field not in governance]
        if missing:
            diagnostics.append(
                self._diag(
                    code="X7G02",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed governance metadata: missing required fields",
                    subject=subject,
                    details={"missing_fields": missing},
                )
            )
        if "retention_policy" in governance and not isinstance(governance.get("retention_policy"), Mapping):
            diagnostics.append(
                self._diag(
                    code="X7G03",
                    severity=EvaluatorSeverity.ERROR,
                    message="Malformed governance metadata: retention_policy must be a mapping",
                    subject=subject,
                    details={"retention_policy_type": type(governance.get("retention_policy")).__name__},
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
            boundary="x82c_governance_evaluator",
            category=category,
            entry_id=entry_id,
            details=dict(details),
        )


__all__ = [
    "GovernanceEvaluator",
    "GovernancePolicy",
    "GovernancePosture",
]
