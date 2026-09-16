"""
Replay Validation Pipeline (HITL-3 Batch D)

Implements full validation for replay mode before execution to ensure:
- Scena validation
- Governance validation
- Persona/profile validation
- Registry validation
- EffectiveIR validation

Replay MUST fail if envelope contains invalid data, producing deterministic validation errors.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Literal, Mapping, Optional, Sequence
from enum import Enum


class ValidationPhase(str, Enum):
    """Validation pipeline phases."""
    SCENA = "scena"
    GOVERNANCE = "governance"
    PERSONA = "persona"
    REGISTRY = "registry"
    EFFECTIVE_IR = "effective_ir"


class ValidationErrorCode(str, Enum):
    """Deterministic validation error codes."""
    SCENA_INVALID_STRUCTURE = "E-REPLAY-VAL-SCENA-STRUCTURE"
    SCENA_MISSING_REQUIRED = "E-REPLAY-VAL-SCENA-REQUIRED"
    SCENA_INVALID_TRANSITION = "E-REPLAY-VAL-SCENA-TRANSITION"
    
    GOVERNANCE_INVALID_POSTURE = "E-REPLAY-VAL-GOVERNANCE-POSTURE"
    GOVERNANCE_INVALID_PROFILE = "E-REPLAY-VAL-GOVERNANCE-PROFILE"
    GOVERNANCE_MISSING_REQUIRED = "E-REPLAY-VAL-GOVERNANCE-REQUIRED"
    
    PERSONA_INVALID_PROFILE = "E-REPLAY-VAL-PERSONA-PROFILE"
    PERSONA_MISSING_REQUIRED = "E-REPLAY-VAL-PERSONA-REQUIRED"
    PERSONA_VERSION_MISMATCH = "E-REPLAY-VAL-PERSONA-VERSION"
    
    REGISTRY_INVALID_METADATA = "E-REPLAY-VAL-REGISTRY-METADATA"
    REGISTRY_MISSING_ENTRY = "E-REPLAY-VAL-REGISTRY-ENTRY"
    
    EFFECTIVE_IR_INVALID = "E-REPLAY-VAL-EIR-INVALID"
    EFFECTIVE_IR_MISSING_TOOL = "E-REPLAY-VAL-EIR-TOOL"


@dataclass(frozen=True, slots=True)
class ValidationError:
    """Single validation error with deterministic structure."""
    
    code: str
    phase: str
    message: str
    path: str  # JSONPath-like location (e.g., "scena.transitions[0]")
    details: dict[str, Any]
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to deterministic dictionary."""
        def _sort_dict(obj: Any) -> Any:
            if isinstance(obj, dict):
                return {k: _sort_dict(obj[k]) for k in sorted(obj.keys(), key=str)}
            if isinstance(obj, (list, tuple)):
                return [_sort_dict(item) for item in obj]
            return obj
        
        return _sort_dict({
            "code": self.code,
            "phase": self.phase,
            "message": self.message,
            "path": self.path,
            "details": self._sort_dict(self.details),
        })
    
    @staticmethod
    def _sort_dict(obj: Any) -> Any:
        """Sort all dict keys recursively."""
        if isinstance(obj, dict):
            return {k: ValidationError._sort_dict(obj[k]) for k in sorted(obj.keys(), key=str)}
        if isinstance(obj, (list, tuple)):
            return [ValidationError._sort_dict(item) for item in obj]
        return obj


@dataclass(frozen=True, slots=True)
class ValidationResult:
    """Result of validation pipeline execution."""
    
    is_valid: bool
    errors: tuple[ValidationError, ...]
    warnings: tuple[ValidationError, ...]
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to deterministic dictionary."""
        def _sort_dict(obj: Any) -> Any:
            if isinstance(obj, dict):
                return {k: _sort_dict(obj[k]) for k in sorted(obj.keys(), key=str)}
            if isinstance(obj, (list, tuple)):
                return [_sort_dict(item) for item in obj]
            return obj
        
        return _sort_dict({
            "is_valid": self.is_valid,
            "error_count": len(self.errors),
            "warning_count": len(self.warnings),
            "errors": [e.to_dict() for e in sorted(self.errors, key=lambda x: (x.phase, x.code))],
            "warnings": [w.to_dict() for w in sorted(self.warnings, key=lambda x: (x.phase, x.code))],
        })
    
    def to_json(self) -> str:
        """Convert to canonical deterministic JSON."""
        return json.dumps(self.to_dict(), sort_keys=True, separators=(",", ":"), ensure_ascii=True)


class ReplayValidationPipeline:
    """Validates replay envelope before execution."""
    
    def __init__(self) -> None:
        self._errors: list[ValidationError] = []
        self._warnings: list[ValidationError] = []
    
    def validate(self, replay_envelope: Mapping[str, Any]) -> ValidationResult:
        """
        Run full validation pipeline on replay envelope.
        
        Validates:
        1. Scena structure and transitions
        2. Governance posture and profiles
        3. Persona profiles and versions
        4. Registry metadata
        5. EffectiveIR tool references
        
        Returns:
            ValidationResult with all errors (deterministic)
        """
        self._errors.clear()
        self._warnings.clear()
        
        # Extract envelope components
        scena = replay_envelope.get("scena") or {}
        governance = replay_envelope.get("governance") or {}
        persona = replay_envelope.get("persona") or {}
        registry = replay_envelope.get("registry") or {}
        effective_ir = replay_envelope.get("effective_ir") or {}
        
        # Run validation phases
        self._validate_scena(scena, replay_envelope)
        self._validate_governance(governance, replay_envelope)
        self._validate_persona(persona, replay_envelope)
        self._validate_registry(registry, replay_envelope)
        self._validate_effective_ir(effective_ir, replay_envelope)
        
        is_valid = len(self._errors) == 0
        
        return ValidationResult(
            is_valid=is_valid,
            errors=tuple(sorted(self._errors, key=lambda x: (x.phase, x.code))),
            warnings=tuple(sorted(self._warnings, key=lambda x: (x.phase, x.code))),
        )
    
    def _validate_scena(self, scena: Mapping[str, Any], envelope: Mapping[str, Any]) -> None:
        """Validate scena structure and transitions."""
        if not scena:
            self._errors.append(ValidationError(
                code=ValidationErrorCode.SCENA_MISSING_REQUIRED,
                phase=ValidationPhase.SCENA,
                message="Scena is missing from envelope",
                path="$.scena",
                details={},
            ))
            return
        
        # Check required scena fields
        required_fields = ["scena_id", "version", "transitions"]
        for field in required_fields:
            if field not in scena:
                self._errors.append(ValidationError(
                    code=ValidationErrorCode.SCENA_MISSING_REQUIRED,
                    phase=ValidationPhase.SCENA,
                    message=f"Scena missing required field: {field}",
                    path=f"$.scena.{field}",
                    details={"missing_field": field},
                ))
        
        # Validate transitions structure
        transitions = scena.get("transitions") or []
        if not isinstance(transitions, (list, tuple)):
            self._errors.append(ValidationError(
                code=ValidationErrorCode.SCENA_INVALID_STRUCTURE,
                phase=ValidationPhase.SCENA,
                message="Scena transitions must be a list",
                path="$.scena.transitions",
                details={"type": type(transitions).__name__},
            ))
            return
        
        # Validate each transition
        for idx, transition in enumerate(transitions):
            if not isinstance(transition, dict):
                self._errors.append(ValidationError(
                    code=ValidationErrorCode.SCENA_INVALID_TRANSITION,
                    phase=ValidationPhase.SCENA,
                    message=f"Transition {idx} is not a dictionary",
                    path=f"$.scena.transitions[{idx}]",
                    details={"index": idx, "type": type(transition).__name__},
                ))
                continue
            
            # Check transition required fields
            required_transition_fields = ["transition_id", "from_state", "to_state"]
            for field in required_transition_fields:
                if field not in transition:
                    self._errors.append(ValidationError(
                        code=ValidationErrorCode.SCENA_INVALID_TRANSITION,
                        phase=ValidationPhase.SCENA,
                        message=f"Transition {idx} missing field: {field}",
                        path=f"$.scena.transitions[{idx}].{field}",
                        details={"transition_index": idx, "missing_field": field},
                    ))
    
    def _validate_governance(self, governance: Mapping[str, Any], envelope: Mapping[str, Any]) -> None:
        """Validate governance posture and profiles."""
        if not governance:
            self._warnings.append(ValidationError(
                code=ValidationErrorCode.GOVERNANCE_MISSING_REQUIRED,
                phase=ValidationPhase.GOVERNANCE,
                message="Governance is missing (optional)",
                path="$.governance",
                details={},
            ))
            return
        
        # Check required governance fields
        if "posture" not in governance:
            self._errors.append(ValidationError(
                code=ValidationErrorCode.GOVERNANCE_INVALID_POSTURE,
                phase=ValidationPhase.GOVERNANCE,
                message="Governance posture is missing",
                path="$.governance.posture",
                details={},
            ))
        
        # Validate posture structure
        posture = governance.get("posture") or {}
        if posture and not isinstance(posture, dict):
            self._errors.append(ValidationError(
                code=ValidationErrorCode.GOVERNANCE_INVALID_POSTURE,
                phase=ValidationPhase.GOVERNANCE,
                message="Governance posture must be a dictionary",
                path="$.governance.posture",
                details={"type": type(posture).__name__},
            ))
        
        # Validate profiles
        profiles = governance.get("profiles") or {}
        if profiles and not isinstance(profiles, dict):
            self._errors.append(ValidationError(
                code=ValidationErrorCode.GOVERNANCE_INVALID_PROFILE,
                phase=ValidationPhase.GOVERNANCE,
                message="Governance profiles must be a dictionary",
                path="$.governance.profiles",
                details={"type": type(profiles).__name__},
            ))
    
    def _validate_persona(self, persona: Mapping[str, Any], envelope: Mapping[str, Any]) -> None:
        """Validate persona profiles and versions."""
        if not persona:
            self._warnings.append(ValidationError(
                code=ValidationErrorCode.PERSONA_MISSING_REQUIRED,
                phase=ValidationPhase.PERSONA,
                message="Persona is missing (optional)",
                path="$.persona",
                details={},
            ))
            return
        
        # Check required persona fields
        required_fields = ["persona_id"]
        for field in required_fields:
            if field not in persona:
                self._errors.append(ValidationError(
                    code=ValidationErrorCode.PERSONA_MISSING_REQUIRED,
                    phase=ValidationPhase.PERSONA,
                    message=f"Persona missing required field: {field}",
                    path=f"$.persona.{field}",
                    details={"missing_field": field},
                ))
        
        # Validate version format
        version = persona.get("version")
        if version:
            version_str = str(version).strip()
            # Basic SemVer-like validation
            parts = version_str.split(".")
            if len(parts) < 2:
                self._errors.append(ValidationError(
                    code=ValidationErrorCode.PERSONA_VERSION_MISMATCH,
                    phase=ValidationPhase.PERSONA,
                    message=f"Persona version has invalid format: {version_str}",
                    path="$.persona.version",
                    details={"version": version_str},
                ))
        
        # Validate profile structure
        profile = persona.get("profile") or {}
        if profile and not isinstance(profile, dict):
            self._errors.append(ValidationError(
                code=ValidationErrorCode.PERSONA_INVALID_PROFILE,
                phase=ValidationPhase.PERSONA,
                message="Persona profile must be a dictionary",
                path="$.persona.profile",
                details={"type": type(profile).__name__},
            ))
    
    def _validate_registry(self, registry: Mapping[str, Any], envelope: Mapping[str, Any]) -> None:
        """Validate registry metadata."""
        if not registry:
            self._warnings.append(ValidationError(
                code=ValidationErrorCode.REGISTRY_MISSING_ENTRY,
                phase=ValidationPhase.REGISTRY,
                message="Registry is missing (optional)",
                path="$.registry",
                details={},
            ))
            return
        
        # Check registry entries structure
        entries = registry.get("entries") or {}
        if entries and not isinstance(entries, dict):
            self._errors.append(ValidationError(
                code=ValidationErrorCode.REGISTRY_INVALID_METADATA,
                phase=ValidationPhase.REGISTRY,
                message="Registry entries must be a dictionary",
                path="$.registry.entries",
                details={"type": type(entries).__name__},
            ))
            return
        
        # Validate each entry
        for entry_id, entry_data in (entries or {}).items():
            if not isinstance(entry_data, dict):
                self._errors.append(ValidationError(
                    code=ValidationErrorCode.REGISTRY_INVALID_METADATA,
                    phase=ValidationPhase.REGISTRY,
                    message=f"Registry entry '{entry_id}' is not a dictionary",
                    path=f"$.registry.entries[{entry_id}]",
                    details={"entry_id": entry_id, "type": type(entry_data).__name__},
                ))
                continue
            
            # Check required entry fields
            if "name" not in entry_data:
                self._warnings.append(ValidationError(
                    code=ValidationErrorCode.REGISTRY_MISSING_ENTRY,
                    phase=ValidationPhase.REGISTRY,
                    message=f"Registry entry '{entry_id}' missing name",
                    path=f"$.registry.entries[{entry_id}].name",
                    details={"entry_id": entry_id},
                ))
    
    def _validate_effective_ir(self, effective_ir: Mapping[str, Any], envelope: Mapping[str, Any]) -> None:
        """Validate EffectiveIR structure and tool references."""
        if not effective_ir:
            self._errors.append(ValidationError(
                code=ValidationErrorCode.EFFECTIVE_IR_INVALID,
                phase=ValidationPhase.EFFECTIVE_IR,
                message="EffectiveIR is missing from envelope",
                path="$.effective_ir",
                details={},
            ))
            return
        
        # Check required EffectiveIR fields
        if "ir_id" not in effective_ir:
            self._errors.append(ValidationError(
                code=ValidationErrorCode.EFFECTIVE_IR_INVALID,
                phase=ValidationPhase.EFFECTIVE_IR,
                message="EffectiveIR missing ir_id",
                path="$.effective_ir.ir_id",
                details={},
            ))
        
        # Validate tool map
        tool_map = effective_ir.get("tool_map") or {}
        if tool_map and not isinstance(tool_map, dict):
            self._errors.append(ValidationError(
                code=ValidationErrorCode.EFFECTIVE_IR_INVALID,
                phase=ValidationPhase.EFFECTIVE_IR,
                message="EffectiveIR tool_map must be a dictionary",
                path="$.effective_ir.tool_map",
                details={"type": type(tool_map).__name__},
            ))
            return
        
        # Validate each tool reference
        for tool_id, tool_data in (tool_map or {}).items():
            if not isinstance(tool_data, dict):
                self._errors.append(ValidationError(
                    code=ValidationErrorCode.EFFECTIVE_IR_MISSING_TOOL,
                    phase=ValidationPhase.EFFECTIVE_IR,
                    message=f"EffectiveIR tool '{tool_id}' data is not a dictionary",
                    path=f"$.effective_ir.tool_map[{tool_id}]",
                    details={"tool_id": tool_id, "type": type(tool_data).__name__},
                ))
                continue
            
            # Check tool required fields
            if "name" not in tool_data:
                self._errors.append(ValidationError(
                    code=ValidationErrorCode.EFFECTIVE_IR_MISSING_TOOL,
                    phase=ValidationPhase.EFFECTIVE_IR,
                    message=f"EffectiveIR tool '{tool_id}' missing name",
                    path=f"$.effective_ir.tool_map[{tool_id}].name",
                    details={"tool_id": tool_id},
                ))


__all__ = [
    "ReplayValidationPipeline",
    "ValidationResult",
    "ValidationError",
    "ValidationPhase",
    "ValidationErrorCode",
]
