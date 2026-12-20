"""X.5.0.6 — Scena Error Model — Unified, typed, structured error definitions.

Provides the authoritative error model for all scena semantic passes:
- Validation (X.5.1)
- Expansion (X.5.2)
- Canonicalisation (X.5.3)
- Compilation (X.5.4)
- Versioning

All errors are immutable (frozen dataclasses), typed, structured, and traceable.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Literal, Mapping

ScenaErrorSeverity = Literal["error", "warning", "info"]
ScenaErrorSource = Literal["ast", "validated", "expanded", "canonical", "compiled"]


@dataclass(frozen=True)
class ErrorOrigin:
    """Represents where an error originated in the semantic pipeline.
    
    Enables tracing errors back through validation → expansion → canonicalisation → compilation.
    """

    source_type: ScenaErrorSource
    source_name: str | None = None
    path: str | None = None

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "source_type": self.source_type,
            "source_name": self.source_name,
            "path": self.path,
        }


@dataclass(frozen=True)
class ScenaError(Exception):
    """Base class for all scena semantic errors (X.5.0.6).
    
    All error classes must inherit from this and be frozen (immutable).
    
    Fields:
        code: Machine-readable error code (e.g., "X5-VAL-001")
        message: Human-readable error description
        severity: Error level (error, warning, info)
        ast_path: Tuple of path components leading to error location
        semantic_path: Semantic path in document (dot notation)
        origin: Metadata about where error originated
        suggested_fix: Developer-friendly remediation hint
    """

    code: str
    message: str
    severity: ScenaErrorSeverity = "error"
    ast_path: tuple[str, ...] = ()
    semantic_path: str | None = None
    origin: ErrorOrigin | None = None
    suggested_fix: str | None = None

    def __post_init__(self) -> None:
        """Validate error fields."""
        if not self.code or not isinstance(self.code, str):
            raise ValueError("ScenaError.code must be a non-empty string")
        if not self.message or not isinstance(self.message, str):
            raise ValueError("ScenaError.message must be a non-empty string")
        if self.severity not in ("error", "warning", "info"):
            raise ValueError("ScenaError.severity must be error, warning, or info")
        if not isinstance(self.ast_path, tuple) or not all(
            isinstance(part, str) and part for part in self.ast_path
        ):
            raise ValueError(
                "ScenaError.ast_path must be a tuple of non-empty strings"
            )
        # Set exception args for proper Exception behavior
        object.__setattr__(self, "args", (self.message,))

    def to_dict(self) -> dict[str, Any]:
        """Convert error to dictionary for serialization and debugging."""
        return {
            "code": self.code,
            "message": self.message,
            "severity": self.severity,
            "ast_path": list(self.ast_path),
            "semantic_path": self.semantic_path,
            "origin": self.origin.to_dict() if self.origin else None,
            "suggested_fix": self.suggested_fix,
        }

    def pretty(self) -> str:
        """Return developer-friendly formatted error message.
        
        Example:
            X5-VAL-001 [error]: Missing required field 'name' in stage
            Location: scena.stages.0
            Suggested fix: Add required field
        """
        lines = [f"{self.code} [{self.severity}]: {self.message}"]
        if self.ast_path:
            path_str = ".".join(self.ast_path)
            lines.append(f"  Location (AST): {path_str}")
        if self.semantic_path:
            lines.append(f"  Location (semantic): {self.semantic_path}")
        if self.origin:
            lines.append(
                f"  Origin: {self.origin.source_type}"
                + (f" ({self.origin.source_name})" if self.origin.source_name else "")
            )
        if self.suggested_fix:
            lines.append(f"  Suggested fix: {self.suggested_fix}")
        return "\n".join(lines)

    def with_path(self, ast_path: tuple[str, ...] | str) -> ScenaError:
        """Return new error instance with updated AST path.
        
        Enables error enrichment as it propagates through semantic passes.
        
        Args:
            ast_path: Tuple of path components or dot-separated string
            
        Returns:
            New immutable error instance with updated path
        """
        if isinstance(ast_path, str):
            path_tuple = tuple(ast_path.split(".")) if ast_path else ()
        else:
            path_tuple = ast_path
        return self.__class__(
            code=self.code,
            message=self.message,
            severity=self.severity,
            ast_path=path_tuple,
            semantic_path=self.semantic_path,
            origin=self.origin,
            suggested_fix=self.suggested_fix,
        )

    def with_fix(self, suggested_fix: str) -> ScenaError:
        """Return new error instance with suggested fix.
        
        Enables DX improvements by enriching errors with remediation hints.
        
        Args:
            suggested_fix: Human-readable fix suggestion
            
        Returns:
            New immutable error instance with updated fix
        """
        return self.__class__(
            code=self.code,
            message=self.message,
            severity=self.severity,
            ast_path=self.ast_path,
            semantic_path=self.semantic_path,
            origin=self.origin,
            suggested_fix=suggested_fix,
        )


@dataclass(frozen=True)
class ScenaValidationError(ScenaError):
    """Semantic validation error (X.5.1).
    
    Raised when:
    - Invalid stage type
    - Invalid transition
    - Missing required field
    - Metadata schema mismatch
    """

    pass


@dataclass(frozen=True)
class ScenaExpansionError(ScenaError):
    """Macro expansion error (X.5.2).
    
    Raised when:
    - Unresolved expansion reference
    - Overlay target not found
    - Expansion cycle detected
    
    Additional field:
        cycle_trace: List of stage names forming a cycle (if applicable)
    """

    cycle_trace: list[str] | None = None

    def to_dict(self) -> dict[str, Any]:
        """Convert error to dictionary, including cycle trace."""
        base_dict = super().to_dict()
        base_dict["cycle_trace"] = self.cycle_trace
        return base_dict

    def pretty(self) -> str:
        """Override pretty() to include cycle information."""
        base_pretty = super().pretty()
        if self.cycle_trace:
            cycle_str = " → ".join(self.cycle_trace)
            return base_pretty + f"\n  Cycle: {cycle_str}"
        return base_pretty

    def with_path(self, ast_path: tuple[str, ...] | str) -> ScenaExpansionError:
        """Return new error instance with updated AST path."""
        if isinstance(ast_path, str):
            path_tuple = tuple(ast_path.split(".")) if ast_path else ()
        else:
            path_tuple = ast_path
        return ScenaExpansionError(
            code=self.code,
            message=self.message,
            severity=self.severity,
            ast_path=path_tuple,
            semantic_path=self.semantic_path,
            origin=self.origin,
            suggested_fix=self.suggested_fix,
            cycle_trace=self.cycle_trace,
        )

    def with_fix(self, suggested_fix: str) -> ScenaExpansionError:
        """Return new error instance with suggested fix."""
        return ScenaExpansionError(
            code=self.code,
            message=self.message,
            severity=self.severity,
            ast_path=self.ast_path,
            semantic_path=self.semantic_path,
            origin=self.origin,
            suggested_fix=suggested_fix,
            cycle_trace=self.cycle_trace,
        )


@dataclass(frozen=True)
class ScenaCanonicalisationError(ScenaError):
    """Canonicalisation error (X.5.3).
    
    Raised when:
    - Non-deterministic ordering detected
    - Ambiguous metadata
    - Conflicting stage definitions
    """

    pass


@dataclass(frozen=True)
class ScenaCompilationError(ScenaError):
    """Execution plan compilation error (X.5.4).
    
    Raised when:
    - Unresolved provider
    - Invalid persona/cluster mapping
    - Invalid halting rule
    - Metadata contract mismatch
    
    Additional field:
        runtime_context: Runtime context information for debugging
    """

    runtime_context: Mapping[str, Any] | None = None

    def to_dict(self) -> dict[str, Any]:
        """Convert error to dictionary, including runtime context."""
        base_dict = super().to_dict()
        if self.runtime_context:
            base_dict["runtime_context"] = dict(self.runtime_context)
        else:
            base_dict["runtime_context"] = None
        return base_dict

    def pretty(self) -> str:
        """Override pretty() to include runtime context."""
        base_pretty = super().pretty()
        if self.runtime_context:
            context_str = json.dumps(dict(self.runtime_context), indent=2)
            return base_pretty + f"\n  Context:\n{context_str}"
        return base_pretty

    def with_path(self, ast_path: tuple[str, ...] | str) -> ScenaCompilationError:
        """Return new error instance with updated AST path."""
        if isinstance(ast_path, str):
            path_tuple = tuple(ast_path.split(".")) if ast_path else ()
        else:
            path_tuple = ast_path
        return ScenaCompilationError(
            code=self.code,
            message=self.message,
            severity=self.severity,
            ast_path=path_tuple,
            semantic_path=self.semantic_path,
            origin=self.origin,
            suggested_fix=self.suggested_fix,
            runtime_context=self.runtime_context,
        )

    def with_fix(self, suggested_fix: str) -> ScenaCompilationError:
        """Return new error instance with suggested fix."""
        return ScenaCompilationError(
            code=self.code,
            message=self.message,
            severity=self.severity,
            ast_path=self.ast_path,
            semantic_path=self.semantic_path,
            origin=self.origin,
            suggested_fix=suggested_fix,
            runtime_context=self.runtime_context,
        )


@dataclass(frozen=True)
class ScenaVersionError(ScenaError):
    """Version compatibility error.
    
    Raised when:
    - Incompatible scena version
    - Deprecated scena feature
    - Invalid version metadata
    """

    pass


# Legacy compatibility: ScenaSemanticError is now an alias for ScenaError
ScenaSemanticError = ScenaError


# ---------------------------------------------------------------------------
# WS-7 W7-M2 V4<->V5 severity conversion (AD-2).
# Additive compatibility-only vocabulary: deterministic bidirectional mapping
# between the runtime execution-time severity vocabulary (V5, ``critical``
# top tier) and the Scena canonical-output severity vocabulary (V4, ``fatal``
# top tier). ``fatal`` and ``critical`` are the same top tier under different
# names. Unsupported values fail explicitly; severity is never silently
# downgraded or fabricated. Original severity evidence remains with the
# carrying record; this mapping never rewrites it.
# ---------------------------------------------------------------------------

WS7_SEVERITY_CONVERSION_SCHEMA_VERSION = "ws7-severity-conversion:1.0"

SEVERITY_V5_TO_V4: dict[str, str] = {
    "info": "info",
    "warning": "warning",
    "error": "error",
    "critical": "fatal",
}

SEVERITY_V4_TO_V5: dict[str, str] = {
    "info": "info",
    "warning": "warning",
    "error": "error",
    "fatal": "critical",
}


def severity_v5_to_v4(severity: str) -> str:
    """Convert a V5 (runtime) severity into its V4 (Scena) equivalent.

    ``critical`` and ``fatal`` are the explicitly mapped top-tier pair.
    Unsupported severities raise ``ValueError``; no silent downgrade.
    """
    converted = SEVERITY_V5_TO_V4.get(str(severity))
    if converted is None:
        raise ValueError(
            f"unsupported V5 severity {severity!r}: expected one of "
            f"{sorted(SEVERITY_V5_TO_V4)!r}"
        )
    return converted


def severity_v4_to_v5(severity: str) -> str:
    """Convert a V4 (Scena) severity into its V5 (runtime) equivalent.

    ``fatal`` and ``critical`` are the explicitly mapped top-tier pair.
    Unsupported severities raise ``ValueError``; no silent downgrade.
    """
    converted = SEVERITY_V4_TO_V5.get(str(severity))
    if converted is None:
        raise ValueError(
            f"unsupported V4 severity {severity!r}: expected one of "
            f"{sorted(SEVERITY_V4_TO_V5)!r}"
        )
    return converted


__all__ = [
    "ScenaErrorSeverity",
    "ScenaErrorSource",
    "ErrorOrigin",
    "ScenaError",
    "ScenaSemanticError",  # Legacy compatibility
    "ScenaValidationError",
    "ScenaExpansionError",
    "ScenaCanonicalisationError",
    "ScenaCompilationError",
    "ScenaVersionError",
    "WS7_SEVERITY_CONVERSION_SCHEMA_VERSION",
    "SEVERITY_V5_TO_V4",
    "SEVERITY_V4_TO_V5",
    "severity_v5_to_v4",
    "severity_v4_to_v5",
]
