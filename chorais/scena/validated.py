"""Validated scena semantic model contracts (X.5.0.2)."""

from __future__ import annotations

from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Mapping

from chorais.scena.ast import MetadataAST, ScenaAST, VersionAST
from chorais.scena.errors import ScenaValidationError


def _freeze_mapping(value: Mapping[str, Any] | dict[str, Any]) -> Mapping[str, Any]:
    return MappingProxyType(dict(value))


def _to_python_value(value: Any) -> Any:
    """Recursively convert IR values to Python values."""
    if hasattr(value, "value"):
        return _to_python_value(getattr(value, "value"))
    if isinstance(value, dict):
        return {key: _to_python_value(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [_to_python_value(item) for item in value]
    return value


def _authored_source_order(values: Mapping[str, Any] | None, position: int) -> int:
    """Resolve authored source order for a transition (WU-2 §2.2 / S8).

    TransitionIR.source_order is carried in AST metadata; when absent the
    authored position in the AST transition list is the authored intent.
    """
    if values:
        raw = values.get("source_order")
        if isinstance(raw, int) and not isinstance(raw, bool) and raw >= 0:
            return raw
    return position


@dataclass(frozen=True)
class ValidatedMetadata:
    """Represents validated metadata with schema and errors."""
    
    values: Mapping[str, Any] = field(default_factory=dict)
    schema: Mapping[str, Any] | None = None
    errors: tuple[ScenaValidationError, ...] = ()

    def __post_init__(self) -> None:
        if isinstance(self.values, dict):
            object.__setattr__(self, "values", _freeze_mapping(self.values))
        if isinstance(self.errors, list):
            object.__setattr__(self, "errors", tuple(self.errors))

    def to_dict(self) -> dict[str, Any]:
        """Convert ValidatedMetadata to dictionary for debugging."""
        return {
            "values": dict(self.values),
            "schema": dict(self.schema) if self.schema else None,
            "errors": [err.to_dict() for err in self.errors] if self.errors else [],
        }

    @property
    def has_errors(self) -> bool:
        """Check if metadata has validation errors."""
        return len(self.errors) > 0


@dataclass(frozen=True)
class ValidatedStage:
    """Represents a validated stage after semantic validation."""
    
    name: str
    type: str
    index: int = 0
    config: Mapping[str, Any] = field(default_factory=dict)
    metadata: ValidatedMetadata | None = None
    schema: Mapping[str, Any] | None = None
    # Authored ordering intent (WU-2 §2.2 / S8): explicit StageAST.order when
    # authored, else the authored position in the AST stage list. Carried
    # losslessly so downstream ordering keys are (source_order, name).
    source_order: int = 0

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ValidatedStage.name must be non-empty")
        if not self.type:
            raise ValueError("ValidatedStage.type must be non-empty")
        if not isinstance(self.index, int) or self.index < 0:
            raise ValueError("ValidatedStage.index must be a non-negative integer")
        if not isinstance(self.source_order, int) or self.source_order < 0:
            raise ValueError("ValidatedStage.source_order must be a non-negative integer")
        if isinstance(self.config, dict):
            object.__setattr__(self, "config", _freeze_mapping(self.config))
        if isinstance(self.schema, dict):
            object.__setattr__(self, "schema", _freeze_mapping(self.schema))

    def to_dict(self) -> dict[str, Any]:
        """Convert ValidatedStage to dictionary for debugging."""
        return {
            "name": self.name,
            "type": self.type,
            "index": self.index,
            "config": dict(self.config),
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "schema": dict(self.schema) if self.schema else None,
            "source_order": self.source_order,
        }


@dataclass(frozen=True)
class ValidatedTransition:
    """Represents a validated persona/cluster transition."""
    
    from_: str
    to: str
    index: int = 0
    condition: str | None = None
    kind: str = "default"  # authored transition kind (TransitionIR.kind): "goto"|"when"|"on_error"|"default"
    metadata: ValidatedMetadata | None = None
    is_valid: bool = True
    error: ScenaValidationError | None = None
    # Authored ordering intent (WU-2 §2.2 / S8): TransitionIR.source_order when
    # carried in metadata, else the authored position in the AST transition list.
    source_order: int = 0

    def __post_init__(self) -> None:
        if not self.from_ or not self.to:
            raise ValueError("ValidatedTransition from_ and to must be non-empty")
        if not isinstance(self.index, int) or self.index < 0:
            raise ValueError("ValidatedTransition.index must be a non-negative integer")
        if not isinstance(self.source_order, int) or self.source_order < 0:
            raise ValueError("ValidatedTransition.source_order must be a non-negative integer")

    def to_dict(self) -> dict[str, Any]:
        """Convert ValidatedTransition to dictionary for debugging."""
        return {
            "from_": self.from_,
            "to": self.to,
            "index": self.index,
            "condition": self.condition,
            "kind": self.kind,
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "is_valid": self.is_valid,
            "error": self.error.to_dict() if self.error else None,
            "source_order": self.source_order,
        }


@dataclass(frozen=True)
class ValidatedOverlay:
    """Represents a validated scena overlay."""
    
    target: str
    patch: Mapping[str, Any] = field(default_factory=dict)
    metadata: ValidatedMetadata | None = None
    is_valid: bool = True
    error: ScenaValidationError | None = None

    def __post_init__(self) -> None:
        if not self.target:
            raise ValueError("ValidatedOverlay.target must be non-empty")
        if isinstance(self.patch, dict):
            object.__setattr__(self, "patch", _freeze_mapping(self.patch))

    def to_dict(self) -> dict[str, Any]:
        """Convert ValidatedOverlay to dictionary for debugging."""
        return {
            "target": self.target,
            "patch": dict(self.patch),
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "is_valid": self.is_valid,
            "error": self.error.to_dict() if self.error else None,
        }


@dataclass(frozen=True)
class ValidatedExpansion:
    """Represents a validated scena expansion (macro)."""
    
    name: str
    body: Mapping[str, Any] = field(default_factory=dict)
    metadata: ValidatedMetadata | None = None
    is_valid: bool = True
    error: ScenaValidationError | None = None

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ValidatedExpansion.name must be non-empty")
        if isinstance(self.body, dict):
            object.__setattr__(self, "body", _freeze_mapping(self.body))

    def to_dict(self) -> dict[str, Any]:
        """Convert ValidatedExpansion to dictionary for debugging."""
        return {
            "name": self.name,
            "body": dict(self.body),
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "is_valid": self.is_valid,
            "error": self.error.to_dict() if self.error else None,
        }


@dataclass(frozen=True)
class ValidatedScena:
    """Represents a scena after semantic validation (X.5.0.2)."""
    
    name: str
    version: VersionAST | None = None
    extends: str | None = None
    stages: tuple[ValidatedStage, ...] = ()
    transitions: tuple[ValidatedTransition, ...] = ()
    overlays: tuple[ValidatedOverlay, ...] = ()
    expansions: tuple[ValidatedExpansion, ...] = ()
    metadata: ValidatedMetadata | None = None
    errors: tuple[ScenaValidationError, ...] = ()
    origins: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ValidatedScena.name must be non-empty")
        if isinstance(self.stages, list):
            object.__setattr__(self, "stages", tuple(self.stages))
        if isinstance(self.transitions, list):
            object.__setattr__(self, "transitions", tuple(self.transitions))
        if isinstance(self.overlays, list):
            object.__setattr__(self, "overlays", tuple(self.overlays))
        if isinstance(self.expansions, list):
            object.__setattr__(self, "expansions", tuple(self.expansions))
        if isinstance(self.errors, list):
            object.__setattr__(self, "errors", tuple(self.errors))
        if isinstance(self.origins, dict):
            object.__setattr__(self, "origins", _freeze_mapping(self.origins))

    @property
    def has_errors(self) -> bool:
        """Check if validated scena has validation errors."""
        return any(err.severity == "error" for err in self.errors)

    @property
    def has_warnings(self) -> bool:
        """Check if validated scena has warning-level diagnostics."""
        return any(err.severity == "warning" for err in self.errors)

    @property
    def is_valid(self) -> bool:
        """Check if scena passed all validation checks."""
        if self.has_errors:
            return False
        # Check if any contained structures have errors
        for stage in self.stages:
            if stage.metadata and stage.metadata.has_errors:
                return False
        for transition in self.transitions:
            if not transition.is_valid or transition.error:
                return False
            if transition.metadata and transition.metadata.has_errors:
                return False
        for overlay in self.overlays:
            if not overlay.is_valid or overlay.error:
                return False
            if overlay.metadata and overlay.metadata.has_errors:
                return False
        for expansion in self.expansions:
            if not expansion.is_valid or expansion.error:
                return False
            if expansion.metadata and expansion.metadata.has_errors:
                return False
        if self.metadata and self.metadata.has_errors:
            return False
        return True

    def to_dict(self) -> dict[str, Any]:
        """Convert ValidatedScena to dictionary for debugging and serialization."""
        return {
            "name": self.name,
            "version": self.version.raw if self.version else None,
            "extends": self.extends,
            "stages": [stage.to_dict() for stage in self.stages],
            "transitions": [trans.to_dict() for trans in self.transitions],
            "overlays": [overlay.to_dict() for overlay in self.overlays],
            "expansions": [exp.to_dict() for exp in self.expansions],
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "errors": [err.to_dict() for err in self.errors] if self.errors else [],
            "origins": dict(self.origins),
        }

    def validation_summary(self) -> str:
        """Return human-readable summary of validation results."""
        lines = [f"Validation Summary: {self.name}"]
        lines.append(f"  Status: {'✓ Valid' if self.is_valid else '✗ Invalid'}")
        lines.append(f"  Stages: {len(self.stages)}")
        lines.append(f"  Transitions: {len(self.transitions)}")
        lines.append(f"  Overlays: {len(self.overlays)}")
        lines.append(f"  Expansions: {len(self.expansions)}")
        
        if self.has_errors:
            lines.append(f"  Errors: {len(self.errors)}")
            for err in self.errors:
                lines.append(f"    - [{err.code}] {err.message}")
        else:
            lines.append("  Errors: 0")
        
        # Check for nested errors
        invalid_transitions = [t for t in self.transitions if not t.is_valid]
        invalid_overlays = [o for o in self.overlays if not o.is_valid]
        invalid_expansions = [e for e in self.expansions if not e.is_valid]
        
        if invalid_transitions or invalid_overlays or invalid_expansions:
            lines.append("  Nested Issues:")
            if invalid_transitions:
                lines.append(f"    - {len(invalid_transitions)} invalid transition(s)")
            if invalid_overlays:
                lines.append(f"    - {len(invalid_overlays)} invalid overlay(s)")
            if invalid_expansions:
                lines.append(f"    - {len(invalid_expansions)} invalid expansion(s)")
        
        return "\n".join(lines)

    def error_count(self, severity: str | None = None) -> int:
        """Return the number of attached errors, optionally filtered by severity."""
        if severity is None:
            return len(self.errors)
        return sum(1 for err in self.errors if err.severity == severity)

    def error_summary(self) -> str:
        """Return a compact summary of attached diagnostics by severity."""
        return (
            f"errors={self.error_count('error')}, "
            f"warnings={self.error_count('warning')}, "
            f"info={self.error_count('info')}"
        )

    @classmethod
    def from_ast(
        cls,
        ast: ScenaAST,
        *,
        default_rank: int = 100,
    ) -> "ValidatedScena":
        """Construct a ValidatedScena from AST with placeholder values.
        
        This is used by X.5.1 validation engine. It does not perform validation
        logic, only structural mapping from AST to validated form.
        
        Args:
            ast: The semantic AST to convert
            default_rank: Default rank value for stages without explicit rank
            
        Returns:
            ValidatedScena with placeholder validation state
        """
        # Map stages from AST to validated
        stages = tuple(
            ValidatedStage(
                name=stage.name,
                type=stage.type,
                index=index,
                config=dict(stage.config),
                metadata=ValidatedMetadata(
                    values=stage.metadata.values if stage.metadata else {},
                    schema=None,
                    errors=(),
                ) if stage.metadata else None,
                schema=None,
            )
            for index, stage in enumerate(ast.stages)
        )

        # Map transitions from AST to validated
        transitions = tuple(
            ValidatedTransition(
                from_=transition.from_,
                to=transition.to,
                index=index,
                condition=transition.condition,
                kind=transition.kind,
                metadata=ValidatedMetadata(
                    values=transition.metadata.values if transition.metadata else {},
                    schema=None,
                    errors=(),
                ) if transition.metadata else None,
                is_valid=True,
                error=None,
            )
            for index, transition in enumerate(ast.transitions)
        )

        # Map overlays from AST to validated
        overlays = tuple(
            ValidatedOverlay(
                target=overlay.target,
                patch=dict(overlay.values),
                metadata=ValidatedMetadata(
                    values=overlay.metadata.values if overlay.metadata else {},
                    schema=None,
                    errors=(),
                ) if overlay.metadata else None,
                is_valid=True,
                error=None,
            )
            for overlay in ast.overlays
        )

        # Map expansions from AST to validated
        expansions = tuple(
            ValidatedExpansion(
                name=expansion.name,
                body={},  # Placeholder, will be populated by X.5.1
                metadata=ValidatedMetadata(
                    values=expansion.metadata.values if expansion.metadata else {},
                    schema=None,
                    errors=(),
                ) if expansion.metadata else None,
                is_valid=True,
                error=None,
            )
            for expansion in ast.expansions
        )

        # Map root metadata
        root_metadata = ValidatedMetadata(
            values=dict(ast.metadata.values) if ast.metadata else {},
            schema=None,
            errors=(),
        )

        return cls(
            name=ast.name,
            version=ast.version,
            extends=ast.extends.get("name", "") + "@" + ast.extends.get("version", "") if isinstance(ast.extends, dict) and "name" in ast.extends else (ast.extends if isinstance(ast.extends, str) else None),
            stages=stages,
            transitions=transitions,
            overlays=overlays,
            expansions=expansions,
            metadata=root_metadata if ast.metadata else None,
            errors=(),
            origins={},
        )


__all__ = [
    "ValidatedScena",
    "ValidatedStage",
    "ValidatedTransition",
    "ValidatedOverlay",
    "ValidatedExpansion",
    "ValidatedMetadata",
]
