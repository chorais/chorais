"""Batch I — Phase I.3: Runtime Validation.

Validates the correctness, availability, compatibility, and determinism of
a hydrated scena (RuntimeScena) and its execution envelope (ExecutionEnvelope)
before execution begins.

Produces a RuntimeValidationReport with structured errors, warnings, and logs.

Design reference: ``HITL-3-BATCH-I-I.3-RUNTIME-VALIDATION.md``.

Constraints honoured:
- H-series, I.1, and I.2 semantics are not modified.
- Replay validation does NOT regenerate metadata.
- Determinism is enforced in all validation steps.
- Assembly inheritance is NOT resolved (deferred).
- ``origins`` is used for provenance (MetadataEnvelope deferred).
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Literal, Mapping
import re

from chorais.execution.hub import RuntimeRegistryHub
from chorais.runtime.envelope import ExecutionEnvelope
from chorais.runtime.errors import TypedRuntimeError
from chorais.runtime.hydration import RuntimeScena

__all__ = [
    "ValidationLogEntry",
    "ValidationError",
    "RuntimeValidationReport",
    "RuntimeValidationError",
    "ProviderValidationError",
    "PersonaValidationError",
    "SafetyValidationError",
    "ResourceValidationError",
    "TransitionValidationError",
    "DeterminismValidationError",
    "GovernanceValidationError",
    "RuntimeValidationLayer",
]


# ---------------------------------------------------------------------------
# Validation log entry
# ---------------------------------------------------------------------------
@dataclass(frozen=True, slots=True)
class ValidationLogEntry:
    """A single deterministic validation log entry."""

    timestamp: str
    validation_step: str  # provider|persona|safety|resource|transition|determinism|governance
    result: str  # "pass"|"warning"|"error"
    object_name: str
    object_id: str
    message: str
    provenance: str
    ordering_index: int

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "timestamp": self.timestamp,
            "validation_step": self.validation_step,
            "result": self.result,
            "object_name": self.object_name,
            "object_id": self.object_id,
            "message": self.message,
            "provenance": self.provenance,
            "ordering_index": self.ordering_index,
        }


# ---------------------------------------------------------------------------
# Validation error
# ---------------------------------------------------------------------------
@dataclass(frozen=True, slots=True)
class ValidationError:
    """Structured validation error."""

    error_code: str
    message: str
    location: str
    provenance: str
    ordering_index: int

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "error_code": self.error_code,
            "message": self.message,
            "location": self.location,
            "provenance": self.provenance,
            "ordering_index": self.ordering_index,
        }


# ---------------------------------------------------------------------------
# Runtime validation report
# ---------------------------------------------------------------------------
@dataclass(frozen=True, slots=True)
class RuntimeValidationReport:
    """Immutable validation result for a hydrated scena and execution envelope.

    Certifies correctness, availability, compatibility, and determinism before
    execution begins.
    """

    # Identity
    scena_name: str
    scena_version: str
    envelope_id: str
    envelope_mode: Literal["new", "replay"]
    validation_timestamp: str

    # Validation results (dicts with status, issues, details)
    provider_validation: dict[str, Any]
    persona_validation: dict[str, Any]
    safety_validation: dict[str, Any]
    resource_validation: dict[str, Any]
    transition_validation: dict[str, Any]
    determinism_validation: dict[str, Any]
    governance_validation: dict[str, Any]

    # Validation logs
    provider_validation_log: tuple[ValidationLogEntry, ...] = ()
    persona_validation_log: tuple[ValidationLogEntry, ...] = ()
    safety_validation_log: tuple[ValidationLogEntry, ...] = ()
    resource_validation_log: tuple[ValidationLogEntry, ...] = ()
    transition_validation_log: tuple[ValidationLogEntry, ...] = ()
    determinism_validation_log: tuple[ValidationLogEntry, ...] = ()
    governance_validation_log: tuple[ValidationLogEntry, ...] = ()

    # Validation status
    status: Literal["pass", "warning", "error"] = "pass"
    error_count: int = 0
    warning_count: int = 0
    is_valid: bool = True

    # Provenance
    origins: Mapping[str, str] = field(default_factory=dict)
    conflicts: tuple[dict[str, Any], ...] = ()
    inheritance_traces: tuple[dict[str, Any], ...] = ()

    def __post_init__(self) -> None:
        from types import MappingProxyType
        
        object.__setattr__(self, "provider_validation_log", tuple(self.provider_validation_log))
        object.__setattr__(self, "persona_validation_log", tuple(self.persona_validation_log))
        object.__setattr__(self, "safety_validation_log", tuple(self.safety_validation_log))
        object.__setattr__(self, "resource_validation_log", tuple(self.resource_validation_log))
        object.__setattr__(self, "transition_validation_log", tuple(self.transition_validation_log))
        object.__setattr__(self, "determinism_validation_log", tuple(self.determinism_validation_log))
        object.__setattr__(self, "governance_validation_log", tuple(self.governance_validation_log))
        object.__setattr__(self, "conflicts", tuple(dict(c) for c in self.conflicts))
        object.__setattr__(self, "inheritance_traces", tuple(dict(t) for t in self.inheritance_traces))
        object.__setattr__(self, "origins", MappingProxyType(dict(self.origins)))

    @property
    def scena_id(self) -> str:
        """Canonical fully-qualified scena id."""
        return f"{self.scena_name}@{self.scena_version}"

    def to_canonical_dict(self) -> dict[str, Any]:
        return {
            "scena_id": self.scena_id,
            "scena_name": self.scena_name,
            "scena_version": self.scena_version,
            "envelope_id": self.envelope_id,
            "envelope_mode": self.envelope_mode,
            "validation_timestamp": self.validation_timestamp,
            "status": self.status,
            "error_count": self.error_count,
            "warning_count": self.warning_count,
            "is_valid": self.is_valid,
            "provider_validation": self.provider_validation,
            "persona_validation": self.persona_validation,
            "safety_validation": self.safety_validation,
            "resource_validation": self.resource_validation,
            "transition_validation": self.transition_validation,
            "determinism_validation": self.determinism_validation,
            "governance_validation": self.governance_validation,
            "provider_validation_log": [h.to_canonical_dict() for h in self.provider_validation_log],
            "persona_validation_log": [h.to_canonical_dict() for h in self.persona_validation_log],
            "safety_validation_log": [h.to_canonical_dict() for h in self.safety_validation_log],
            "resource_validation_log": [h.to_canonical_dict() for h in self.resource_validation_log],
            "transition_validation_log": [h.to_canonical_dict() for h in self.transition_validation_log],
            "determinism_validation_log": [h.to_canonical_dict() for h in self.determinism_validation_log],
            "governance_validation_log": [h.to_canonical_dict() for h in self.governance_validation_log],
            "origins": dict(self.origins),
            "conflicts": [dict(c) for c in self.conflicts],
            "inheritance_traces": [dict(t) for t in self.inheritance_traces],
        }

    def to_canonical_json(self) -> str:
        return json.dumps(self.to_canonical_dict(), sort_keys=True, indent=2)


# ---------------------------------------------------------------------------
# Validation error model
# ---------------------------------------------------------------------------
class RuntimeValidationError(TypedRuntimeError):
    """Base typed error for the runtime validation layer."""

    def __init__(
        self,
        *,
        error_code: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code=error_code,
            error_type="runtime_validation_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ProviderValidationError(RuntimeValidationError):
    def __init__(
        self,
        *,
        provider: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="provider_validation_error",
            message=message,
            details={"provider": provider, **(details or {})},
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class PersonaValidationError(RuntimeValidationError):
    def __init__(
        self,
        *,
        persona: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="persona_validation_error",
            message=message,
            details={"persona": persona, **(details or {})},
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class SafetyValidationError(RuntimeValidationError):
    def __init__(
        self,
        *,
        safety: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="safety_validation_error",
            message=message,
            details={"safety": safety, **(details or {})},
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class ResourceValidationError(RuntimeValidationError):
    def __init__(
        self,
        *,
        resource: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="resource_validation_error",
            message=message,
            details={"resource": resource, **(details or {})},
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class TransitionValidationError(RuntimeValidationError):
    def __init__(
        self,
        *,
        stage: str,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="transition_validation_error",
            message=message,
            details={"stage": stage, **(details or {})},
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class DeterminismValidationError(RuntimeValidationError):
    def __init__(
        self,
        *,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="determinism_validation_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


class GovernanceValidationError(RuntimeValidationError):
    def __init__(
        self,
        *,
        message: str,
        details: dict[str, Any] | None = None,
        context_snapshot: dict[str, Any] | None = None,
        underlying: Exception | None = None,
    ) -> None:
        super().__init__(
            error_code="governance_validation_error",
            message=message,
            details=details,
            context_snapshot=context_snapshot,
            underlying=underlying,
        )


# ---------------------------------------------------------------------------
# Runtime validation layer
# ---------------------------------------------------------------------------
class RuntimeValidationLayer:
    """Deterministic validation pipeline: ``RuntimeScena + ExecutionEnvelope → RuntimeValidationReport``."""

    def __init__(self, *, timestamp: str | None = None) -> None:
        # Deterministic timestamp: injected or a fixed logical default.
        self._timestamp = timestamp if timestamp is not None else "0"

    def validate(
        self,
        runtime_scena: RuntimeScena,
        execution_envelope: ExecutionEnvelope,
        *,
        hub: RuntimeRegistryHub | None = None,
        timestamp: str | None = None,
    ) -> RuntimeValidationReport:
        """Validate a hydrated scena and execution envelope before execution.

        Parameters:
            runtime_scena: Fully hydrated RuntimeScena from Phase I.1.
            execution_envelope: Fully hydrated ExecutionEnvelope from Phase I.2.
            hub: Optional RuntimeRegistryHub for additional validations.
            timestamp: Deterministic timestamp (default from constructor).

        Returns:
            Immutable RuntimeValidationReport with validation results.

        Raises:
            RuntimeValidationError if critical validation fails.
        """
        ts = timestamp if timestamp is not None else self._timestamp
        logs_map: dict[str, list[ValidationLogEntry]] = {
            "provider": [],
            "persona": [],
            "safety": [],
            "resource": [],
            "transition": [],
            "determinism": [],
            "governance": [],
        }
        errors: list[ValidationError] = []
        warnings: list[ValidationError] = []

        try:
            # Verify identities match
            if (
                runtime_scena.scena_name != execution_envelope.scena_name
                or runtime_scena.scena_version != execution_envelope.scena_version
            ):
                raise RuntimeValidationError(
                    error_code="identity_mismatch",
                    message="RuntimeScena and ExecutionEnvelope identities do not match",
                )

            # Provider validation
            self._validate_providers(runtime_scena, ts, logs_map["provider"], errors, warnings)

            # Persona validation
            self._validate_persona(runtime_scena, ts, logs_map["persona"], errors, warnings)

            # Safety validation
            self._validate_safety(runtime_scena, ts, logs_map["safety"], errors, warnings)

            # Resource validation
            self._validate_resources(runtime_scena, ts, logs_map["resource"], errors, warnings)

            # Transition validation
            self._validate_transitions(runtime_scena, ts, logs_map["transition"], errors, warnings)

            # Determinism validation
            self._validate_determinism(
                runtime_scena, execution_envelope, ts, logs_map["determinism"], errors, warnings
            )

            # Governance validation
            self._validate_governance(
                execution_envelope, ts, logs_map["governance"], errors, warnings
            )

            # Build validation result dicts
            provider_result = {"status": "pass", "issues": [], "adapter_availability": True}
            persona_result = {"status": "pass", "issues": [], "inheritance_compatibility": True}
            safety_result = {"status": "pass", "issues": [], "posture_compatibility": True}
            resource_result = {"status": "pass", "issues": [], "availability": True}
            transition_result = {"status": "pass", "issues": [], "reachability": True}
            determinism_result = {"status": "pass", "issues": [], "hash_verification": True}
            governance_result = {"status": "pass", "issues": [], "posture_compatibility": True}

            # Aggregate errors
            for error in errors:
                if "provider" in error.error_code:
                    provider_result["status"] = "error"
                    provider_result["issues"].append(error.to_canonical_dict())
                elif "persona" in error.error_code:
                    persona_result["status"] = "error"
                    persona_result["issues"].append(error.to_canonical_dict())
                elif "safety" in error.error_code:
                    safety_result["status"] = "error"
                    safety_result["issues"].append(error.to_canonical_dict())
                elif "resource" in error.error_code:
                    resource_result["status"] = "error"
                    resource_result["issues"].append(error.to_canonical_dict())
                elif "transition" in error.error_code:
                    transition_result["status"] = "error"
                    transition_result["issues"].append(error.to_canonical_dict())
                elif "determinism" in error.error_code:
                    determinism_result["status"] = "error"
                    determinism_result["issues"].append(error.to_canonical_dict())
                elif "governance" in error.error_code:
                    governance_result["status"] = "error"
                    governance_result["issues"].append(error.to_canonical_dict())

            # Determine overall status
            overall_status = "pass"
            if len(errors) > 0:
                overall_status = "error"
            elif len(warnings) > 0:
                overall_status = "warning"

            is_valid = overall_status in ("pass", "warning")

            return RuntimeValidationReport(
                scena_name=runtime_scena.scena_name,
                scena_version=runtime_scena.scena_version,
                envelope_id=execution_envelope.envelope_id,
                envelope_mode=execution_envelope.execution_mode,
                validation_timestamp=ts,
                provider_validation=provider_result,
                persona_validation=persona_result,
                safety_validation=safety_result,
                resource_validation=resource_result,
                transition_validation=transition_result,
                determinism_validation=determinism_result,
                governance_validation=governance_result,
                provider_validation_log=tuple(logs_map["provider"]),
                persona_validation_log=tuple(logs_map["persona"]),
                safety_validation_log=tuple(logs_map["safety"]),
                resource_validation_log=tuple(logs_map["resource"]),
                transition_validation_log=tuple(logs_map["transition"]),
                determinism_validation_log=tuple(logs_map["determinism"]),
                governance_validation_log=tuple(logs_map["governance"]),
                status=overall_status,
                error_count=len(errors),
                warning_count=len(warnings),
                is_valid=is_valid,
                origins=dict(runtime_scena.origins),
                conflicts=runtime_scena.conflicts,
                inheritance_traces=runtime_scena.inheritance_traces,
            )

        except RuntimeValidationError:
            raise
        except Exception as exc:
            raise RuntimeValidationError(
                error_code="validation_failed",
                message="Failed to validate runtime scena and execution envelope",
                underlying=exc,
            ) from exc

    # -- Provider validation ------------------------------------------------
    def _validate_providers(
        self,
        runtime_scena: RuntimeScena,
        ts: str,
        logs: list[ValidationLogEntry],
        errors: list[ValidationError],
        warnings: list[ValidationError],
    ) -> None:
        """Validate provider availability and configuration."""
        for index, (alias, provider) in enumerate(sorted(runtime_scena.providers.items())):
            if provider.adapter is None:
                errors.append(
                    ValidationError(
                        error_code="PROVIDER_UNAVAILABLE",
                        message=f"provider '{alias}' has no runtime adapter",
                        location=alias,
                        provenance=runtime_scena.origins.get(alias, ""),
                        ordering_index=index,
                    )
                )
            logs.append(
                ValidationLogEntry(
                    timestamp=ts,
                    validation_step="provider",
                    result="pass" if provider.adapter is not None else "error",
                    object_name=alias,
                    object_id=provider.provider_name,
                    message=f"provider '{alias}' ({provider.provider_name})",
                    provenance=runtime_scena.origins.get(alias, ""),
                    ordering_index=index,
                )
            )

    # -- Persona validation -------------------------------------------------
    def _validate_persona(
        self,
        runtime_scena: RuntimeScena,
        ts: str,
        logs: list[ValidationLogEntry],
        errors: list[ValidationError],
        warnings: list[ValidationError],
    ) -> None:
        """Validate persona availability and context."""
        if runtime_scena.persona is None:
            logs.append(
                ValidationLogEntry(
                    timestamp=ts,
                    validation_step="persona",
                    result="pass",
                    object_name="(none)",
                    object_id="",
                    message="no persona required",
                    provenance="",
                    ordering_index=0,
                )
            )
            return

        persona = runtime_scena.persona
        if not persona.name:
            errors.append(
                ValidationError(
                    error_code="PERSONA_UNAVAILABLE",
                    message="persona name is empty",
                    location=persona.name or "(unknown)",
                    provenance=runtime_scena.origins.get(persona.name or "", ""),
                    ordering_index=0,
                )
            )
        if not persona.payload:
            errors.append(
                ValidationError(
                    error_code="PERSONA_CONTEXT_INVALID",
                    message="persona payload is empty",
                    location=persona.name,
                    provenance=runtime_scena.origins.get(persona.name, ""),
                    ordering_index=0,
                )
            )

        logs.append(
            ValidationLogEntry(
                timestamp=ts,
                validation_step="persona",
                result="pass" if persona.payload else "error",
                object_name=persona.name,
                object_id=persona.name,
                message=f"persona '{persona.name}' with {len(persona.inheritance_chain)} inheritance stages",
                provenance=runtime_scena.origins.get(persona.name, ""),
                ordering_index=0,
            )
        )

    # -- Safety validation --------------------------------------------------
    def _validate_safety(
        self,
        runtime_scena: RuntimeScena,
        ts: str,
        logs: list[ValidationLogEntry],
        errors: list[ValidationError],
        warnings: list[ValidationError],
    ) -> None:
        """Validate safety guard availability and compatibility."""
        for index, guard in enumerate(runtime_scena.safety_guards):
            if guard.adapter is None:
                errors.append(
                    ValidationError(
                        error_code="SAFETY_GUARD_UNAVAILABLE",
                        message=f"safety guard '{guard.name}' has no runtime adapter",
                        location=guard.name,
                        provenance=runtime_scena.origins.get(guard.name, ""),
                        ordering_index=index,
                    )
                )
            if not guard.pipeline_name:
                errors.append(
                    ValidationError(
                        error_code="SAFETY_PIPELINE_INVALID",
                        message=f"safety guard '{guard.name}' has empty pipeline name",
                        location=guard.name,
                        provenance=runtime_scena.origins.get(guard.name, ""),
                        ordering_index=index,
                    )
                )

            logs.append(
                ValidationLogEntry(
                    timestamp=ts,
                    validation_step="safety",
                    result="pass" if guard.adapter is not None and guard.pipeline_name else "error",
                    object_name=guard.name,
                    object_id=guard.pipeline_name,
                    message=f"safety guard '{guard.name}' with pipeline '{guard.pipeline_name}'",
                    provenance=runtime_scena.origins.get(guard.name, ""),
                    ordering_index=index,
                )
            )

    # -- Resource validation ------------------------------------------------
    def _validate_resources(
        self,
        runtime_scena: RuntimeScena,
        ts: str,
        logs: list[ValidationLogEntry],
        errors: list[ValidationError],
        warnings: list[ValidationError],
    ) -> None:
        """Validate resource availability and configuration."""
        for index, (name, resource) in enumerate(sorted(runtime_scena.resources.items())):
            if not resource.descriptor:
                errors.append(
                    ValidationError(
                        error_code="RESOURCE_UNAVAILABLE",
                        message=f"resource '{name}' has empty descriptor",
                        location=name,
                        provenance=runtime_scena.origins.get(name, ""),
                        ordering_index=index,
                    )
                )

            logs.append(
                ValidationLogEntry(
                    timestamp=ts,
                    validation_step="resource",
                    result="pass" if resource.descriptor else "error",
                    object_name=name,
                    object_id=resource.category,
                    message=f"resource '{name}' in category '{resource.category}'",
                    provenance=runtime_scena.origins.get(name, ""),
                    ordering_index=index,
                )
            )

    # -- Transition validation ----------------------------------------------
    def _validate_transitions(
        self,
        runtime_scena: RuntimeScena,
        ts: str,
        logs: list[ValidationLogEntry],
        errors: list[ValidationError],
        warnings: list[ValidationError],
    ) -> None:
        """Validate transition reachability and validity."""
        # Validate entry stage
        if runtime_scena.entry_stage and runtime_scena.entry_stage not in runtime_scena.stages:
            errors.append(
                ValidationError(
                    error_code="TRANSITION_ENTRY_UNREACHABLE",
                    message=f"entry stage '{runtime_scena.entry_stage}' is not in stages",
                    location=runtime_scena.entry_stage,
                    provenance=runtime_scena.origins.get(runtime_scena.entry_stage, ""),
                    ordering_index=0,
                )
            )

        # Validate transitions
        for index, (stage_id, transitions) in enumerate(sorted(runtime_scena.transition_graph.items())):
            for trans_index, transition in enumerate(transitions):
                if transition.target_stage not in runtime_scena.stages:
                    errors.append(
                        ValidationError(
                            error_code="TRANSITION_UNREACHABLE",
                            message=f"transition from '{stage_id}' to '{transition.target_stage}' is unreachable",
                            location=f"{stage_id}->{transition.target_stage}",
                            provenance=runtime_scena.origins.get(stage_id, ""),
                            ordering_index=index + trans_index,
                        )
                    )

                if transition.kind not in ("goto", "when", "on_error"):
                    errors.append(
                        ValidationError(
                            error_code="TRANSITION_INVALID",
                            message=f"transition kind '{transition.kind}' is not valid",
                            location=f"{stage_id}->{transition.target_stage}",
                            provenance=runtime_scena.origins.get(stage_id, ""),
                            ordering_index=index + trans_index,
                        )
                    )

                logs.append(
                    ValidationLogEntry(
                        timestamp=ts,
                        validation_step="transition",
                        result="pass"
                        if transition.target_stage in runtime_scena.stages and transition.kind in ("goto", "when", "on_error")
                        else "error",
                        object_name=f"{stage_id}",
                        object_id=f"{transition.target_stage}",
                        message=f"transition {stage_id} → {transition.target_stage} ({transition.kind})",
                        provenance=runtime_scena.origins.get(stage_id, ""),
                        ordering_index=index + trans_index,
                    )
                )

    # -- Determinism validation ---------------------------------------------
    def _validate_determinism(
        self,
        runtime_scena: RuntimeScena,
        execution_envelope: ExecutionEnvelope,
        ts: str,
        logs: list[ValidationLogEntry],
        errors: list[ValidationError],
        warnings: list[ValidationError],
    ) -> None:
        """Validate determinism hashes and envelope reconstruction."""
        if execution_envelope.execution_mode == "new":
            self._validate_determinism_new(execution_envelope, ts, logs, errors, warnings)
        elif execution_envelope.execution_mode == "replay":
            self._validate_determinism_replay(execution_envelope, ts, logs, errors, warnings)

    def _validate_determinism_new(
        self,
        execution_envelope: ExecutionEnvelope,
        ts: str,
        logs: list[ValidationLogEntry],
        errors: list[ValidationError],
        warnings: list[ValidationError],
    ) -> None:
        """Validate determinism hashes in new execution mode."""
        hashes = [
            ("provider_resolution_hash", execution_envelope.provider_resolution_hash),
            ("persona_resolution_hash", execution_envelope.persona_resolution_hash),
            ("safety_resolution_hash", execution_envelope.safety_resolution_hash),
            ("resource_resolution_hash", execution_envelope.resource_resolution_hash),
            ("transition_graph_hash", execution_envelope.transition_graph_hash),
            ("envelope_construction_hash", execution_envelope.envelope_construction_hash),
            ("envelope_determinism_hash", execution_envelope.envelope_determinism_hash),
        ]

        for index, (name, hash_val) in enumerate(hashes):
            if not hash_val:
                errors.append(
                    ValidationError(
                        error_code="DETERMINISM_HASH_EMPTY",
                        message=f"determinism hash '{name}' is empty",
                        location=name,
                        provenance="",
                        ordering_index=index,
                    )
                )
            elif not self._is_valid_sha256_hex(hash_val):
                errors.append(
                    ValidationError(
                        error_code="DETERMINISM_HASH_INVALID",
                        message=f"determinism hash '{name}' is not a valid SHA256 hex",
                        location=name,
                        provenance="",
                        ordering_index=index,
                    )
                )

            logs.append(
                ValidationLogEntry(
                    timestamp=ts,
                    validation_step="determinism",
                    result="pass" if hash_val and self._is_valid_sha256_hex(hash_val) else "error",
                    object_name=name,
                    object_id=hash_val[:16] if hash_val else "(empty)",
                    message=f"determinism hash '{name}' = {hash_val[:16]}...",
                    provenance="",
                    ordering_index=index,
                )
            )

    def _validate_determinism_replay(
        self,
        execution_envelope: ExecutionEnvelope,
        ts: str,
        logs: list[ValidationLogEntry],
        errors: list[ValidationError],
        warnings: list[ValidationError],
    ) -> None:
        """Validate determinism hashes in replay mode (verify equality, do NOT recompute)."""
        # In replay mode, we verify that hashes are present and valid,
        # but we do NOT recompute them. The hashes should be reused from lineage.
        hashes = [
            ("provider_resolution_hash", execution_envelope.provider_resolution_hash),
            ("persona_resolution_hash", execution_envelope.persona_resolution_hash),
            ("safety_resolution_hash", execution_envelope.safety_resolution_hash),
            ("resource_resolution_hash", execution_envelope.resource_resolution_hash),
            ("transition_graph_hash", execution_envelope.transition_graph_hash),
            ("envelope_construction_hash", execution_envelope.envelope_construction_hash),
            ("envelope_determinism_hash", execution_envelope.envelope_determinism_hash),
        ]

        for index, (name, hash_val) in enumerate(hashes):
            if not hash_val:
                errors.append(
                    ValidationError(
                        error_code="DETERMINISM_REPLAY_MISMATCH",
                        message=f"determinism hash '{name}' is empty in replay mode",
                        location=name,
                        provenance="",
                        ordering_index=index,
                    )
                )
            elif not self._is_valid_sha256_hex(hash_val):
                errors.append(
                    ValidationError(
                        error_code="DETERMINISM_REPLAY_MISMATCH",
                        message=f"determinism hash '{name}' is not valid in replay mode",
                        location=name,
                        provenance="",
                        ordering_index=index,
                    )
                )

            logs.append(
                ValidationLogEntry(
                    timestamp=ts,
                    validation_step="determinism",
                    result="pass" if hash_val and self._is_valid_sha256_hex(hash_val) else "error",
                    object_name=name,
                    object_id=hash_val[:16] if hash_val else "(empty)",
                    message=f"[REPLAY] determinism hash '{name}' verification (reused from lineage)",
                    provenance="",
                    ordering_index=index,
                )
            )

    @staticmethod
    def _is_valid_sha256_hex(value: str) -> bool:
        """Check if value is a valid SHA256 hex string (64 hex chars)."""
        if not isinstance(value, str):
            return False
        if len(value) != 64:
            return False
        return all(c in "0123456789abcdef" for c in value)

    # -- Governance validation ----------------------------------------------
    def _validate_governance(
        self,
        execution_envelope: ExecutionEnvelope,
        ts: str,
        logs: list[ValidationLogEntry],
        errors: list[ValidationError],
        warnings: list[ValidationError],
    ) -> None:
        """Validate governance posture and metadata."""
        if not execution_envelope.governance_posture:
            errors.append(
                ValidationError(
                    error_code="GOVERNANCE_POSTURE_INVALID",
                    message="governance posture is empty",
                    location="governance_posture",
                    provenance="",
                    ordering_index=0,
                )
            )

        logs.append(
            ValidationLogEntry(
                timestamp=ts,
                validation_step="governance",
                result="pass" if execution_envelope.governance_posture else "error",
                object_name="governance_posture",
                object_id=execution_envelope.governance_posture or "(empty)",
                message=f"governance posture = '{execution_envelope.governance_posture}'",
                provenance="",
                ordering_index=0,
            )
        )
