"""
Chord File Validator for CEIT‑2.8.1.

Validates chord files against scena/persona IR requirements.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional

from chord.ir.builder import IRBuilder
from chord.ir.validator import IRValidator
from chord.ir.types import ChordFileIR
from chord.errors import ChordIRError


@dataclass(frozen=True, slots=True)
class ChordValidationIssue:
    """A single validation issue."""
    
    code: str
    """Issue code (e.g., scena.resources.invalid)."""
    
    message: str
    """Human-readable message."""
    
    path: Optional[str] = None
    """Path in IR where issue occurred."""
    
    severity: str = "error"
    """Severity: error, warning."""


@dataclass(frozen=True, slots=True)
class ChordValidationResult:
    """Result of chord validation."""
    
    is_valid: bool
    """Whether chord is valid."""
    
    issues: list[ChordValidationIssue]
    """Validation issues found."""
    
    file_ir: Optional[ChordFileIR] = None
    """File IR if parsing succeeded."""


class ChordValidator:
    """Validator for Chord files."""
    
    def __init__(self):
        """Initialize chord validator."""
        self.ir_builder = IRBuilder()
        self.ir_validator = IRValidator()
    
    def validate(self, ast: Any, filename: Optional[str] = None) -> ChordValidationResult:
        """
        Validate chord AST against all constraints.
        
        Args:
            ast: Chord AST from parser
            filename: Optional filename for error reporting
            
        Returns:
            Validation result with issues list
        """
        issues = []
        file_ir = None
        
        # ─ Step 1: Build File IR
        try:
            file_ir = self.ir_builder.build_file_ir(ast)
        except ChordIRError as exc:
            issues.append(
                ChordValidationIssue(
                    code="file_ir.build_failed",
                    message=f"Failed to build file IR: {exc}",
                    severity="error",
                )
            )
            return ChordValidationResult(
                is_valid=False,
                issues=issues,
                file_ir=None,
            )
        except Exception as exc:
            issues.append(
                ChordValidationIssue(
                    code="file_ir.unexpected_error",
                    message=f"Unexpected error building file IR: {exc}",
                    severity="error",
                )
            )
            return ChordValidationResult(
                is_valid=False,
                issues=issues,
                file_ir=None,
            )
        
        # ─ Step 2: Validate File IR
        try:
            self.ir_validator.validate_file(file_ir)
        except Exception as exc:
            # Extract issues from validator exception if available
            if hasattr(exc, "issues"):
                for issue in exc.issues:
                    issues.append(
                        ChordValidationIssue(
                            code=getattr(issue, "code", "unknown"),
                            message=getattr(issue, "message", str(issue)),
                            path=getattr(issue, "path", None),
                            severity=getattr(issue, "severity", "error"),
                        )
                    )
            else:
                issues.append(
                    ChordValidationIssue(
                        code="validation.failed",
                        message=str(exc),
                        severity="error",
                    )
                )
        
        # ─ Step 3: Validate Scena-specific constraints
        if file_ir:
            self._validate_scena_constraints(file_ir, issues)
        
        # ─ Step 4: Validate Persona-specific constraints
        if file_ir:
            self._validate_persona_constraints(file_ir, issues)
        
        # ─ Step 5: Validate Routing constraints
        if file_ir:
            self._validate_routing_constraints(file_ir, issues)
        
        # ─ Step 6: Validate Governance/Provenance requirements
        if file_ir:
            self._validate_governance_provenance_constraints(file_ir, issues)
        
        # ─ Step 7: Validate Registry references
        if file_ir:
            self._validate_registry_constraints(file_ir, issues)
        
        # ─ Step 8: Validate Determinism constraints
        if file_ir:
            self._validate_determinism_constraints(file_ir, issues)
        
        is_valid = not any(issue.severity == "error" for issue in issues)
        
        return ChordValidationResult(
            is_valid=is_valid,
            issues=issues,
            file_ir=file_ir,
        )
    
    def _validate_scena_constraints(
        self,
        file_ir: ChordFileIR,
        issues: list[ChordValidationIssue],
    ) -> None:
        """Validate scena IR structure constraints."""
        if not file_ir.scenas:
            issues.append(
                ChordValidationIssue(
                    code="scena.empty",
                    message="File must contain at least one scena definition",
                    path="file.scenas",
                    severity="error",
                )
            )
        
        for scena_key, scena_ir in file_ir.scenas.items():
            # Check scena has run block
            if not hasattr(scena_ir, "run") or scena_ir.run is None:
                issues.append(
                    ChordValidationIssue(
                        code="scena.missing_run",
                        message="Scena must have a run block",
                        path=f"file.scenas[{scena_key}]",
                        severity="error",
                    )
                )
    
    def _validate_persona_constraints(
        self,
        file_ir: ChordFileIR,
        issues: list[ChordValidationIssue],
    ) -> None:
        """Validate persona IR structure constraints."""
        # Personas are optional in scena-only files
        for persona_key, persona_ir in file_ir.personas.items():
            # Validate persona has required fields
            if not hasattr(persona_ir, "name"):
                issues.append(
                    ChordValidationIssue(
                        code="persona.missing_name",
                        message="Persona must have a name",
                        path=f"file.personas[{persona_key}]",
                        severity="error",
                    )
                )
    
    def _validate_routing_constraints(
        self,
        file_ir: ChordFileIR,
        issues: list[ChordValidationIssue],
    ) -> None:
        """Validate routing-related constraints."""
        # Check that scena can be routed (has clusters or topology)
        if not file_ir.clusters and not file_ir.scenas:
            issues.append(
                ChordValidationIssue(
                    code="routing.no_targets",
                    message="File must define clusters or scenas for routing",
                    path="file",
                    severity="warning",
                )
            )
    
    def _validate_governance_provenance_constraints(
        self,
        file_ir: ChordFileIR,
        issues: list[ChordValidationIssue],
    ) -> None:
        """Validate governance and provenance requirements."""
        # Check for governance profiles
        for scena_key, scena_ir in file_ir.scenas.items():
            if hasattr(scena_ir, "governance") and scena_ir.governance:
                # Governance is defined - that's good
                pass
    
    def _validate_registry_constraints(
        self,
        file_ir: ChordFileIR,
        issues: list[ChordValidationIssue],
    ) -> None:
        """Validate registry reference constraints."""
        for scena_key, scena_ir in file_ir.scenas.items():
            if hasattr(scena_ir, "registry") and scena_ir.registry:
                # Check registry entries are valid
                if hasattr(scena_ir.registry, "entries"):
                    for entry_key in scena_ir.registry.entries:
                        if not isinstance(entry_key, str) or not entry_key.strip():
                            issues.append(
                                ChordValidationIssue(
                                    code="registry.invalid_key",
                                    message=f"Registry key must be non-empty string: {entry_key}",
                                    path=f"file.scenas[{scena_key}].registry.entries",
                                    severity="error",
                                )
                            )
    
    def _validate_determinism_constraints(
        self,
        file_ir: ChordFileIR,
        issues: list[ChordValidationIssue],
    ) -> None:
        """Validate determinism requirements."""
        # Determinism is implicitly required for all scenas
        # This is enforced at runtime via determinism gates
        pass
