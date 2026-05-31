"""Expanded scena semantic model contracts (X.5.0.3 — Macro Expansion Layer)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal, Mapping

from chorais.scena.errors import ScenaExpansionError
from chorais.scena.validated import ValidatedScena, VersionAST


def _freeze_mapping(value: Mapping[str, Any] | dict[str, Any]) -> Mapping[str, Any]:
    """Convert dict to immutable MappingProxyType."""
    from types import MappingProxyType
    return MappingProxyType(dict(value))


@dataclass(frozen=True)
class ExpansionOrigin:
    """Represents where an expanded element came from."""
    
    source_type: Literal["ast", "overlay", "expansion", "inheritance"]
    source_name: str | None = None
    path: str | None = None

    def __post_init__(self) -> None:
        if not self.source_type:
            raise ValueError("ExpansionOrigin.source_type must be non-empty")

    def to_dict(self) -> dict[str, Any]:
        """Convert ExpansionOrigin to dictionary for debugging."""
        return {
            "source_type": self.source_type,
            "source_name": self.source_name,
            "path": self.path,
        }


@dataclass(frozen=True)
class ExpandedMetadata:
    """Represents metadata after expansion."""
    
    values: Mapping[str, Any] = field(default_factory=dict)
    schema: Mapping[str, Any] | None = None
    errors: tuple[ScenaExpansionError, ...] = ()

    def __post_init__(self) -> None:
        if isinstance(self.values, dict):
            object.__setattr__(self, "values", _freeze_mapping(self.values))
        if isinstance(self.schema, dict):
            object.__setattr__(self, "schema", _freeze_mapping(self.schema))
        if isinstance(self.errors, list):
            object.__setattr__(self, "errors", tuple(self.errors))

    def to_dict(self) -> dict[str, Any]:
        """Convert ExpandedMetadata to dictionary for debugging."""
        return {
            "values": dict(self.values),
            "schema": dict(self.schema) if self.schema else None,
            "errors": [err.to_dict() for err in self.errors] if self.errors else [],
        }

    @property
    def has_errors(self) -> bool:
        """Check if metadata has expansion errors."""
        return len(self.errors) > 0



@dataclass(frozen=True)
class ExpansionTraceEntry:
    """Single entry in expansion trace."""
    
    operation: Literal["overlay", "expansion", "inheritance"]
    target: str
    source: str
    details: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.operation:
            raise ValueError("ExpansionTraceEntry.operation must be non-empty")
        if not self.target:
            raise ValueError("ExpansionTraceEntry.target must be non-empty")
        if not self.source:
            raise ValueError("ExpansionTraceEntry.source must be non-empty")
        if isinstance(self.details, dict):
            object.__setattr__(self, "details", _freeze_mapping(self.details))

    def to_dict(self) -> dict[str, Any]:
        """Convert ExpansionTraceEntry to dictionary for debugging."""
        return {
            "operation": self.operation,
            "target": self.target,
            "source": self.source,
            "details": dict(self.details),
        }


@dataclass(frozen=True)
class ExpandedStage:
    """Represents a stage after macro expansion and resolution."""
    
    name: str
    type: str
    config: Mapping[str, Any] = field(default_factory=dict)
    metadata: ExpandedMetadata | None = None
    origin: ExpansionOrigin = field(default_factory=lambda: ExpansionOrigin("ast"))

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ExpandedStage.name must be non-empty")
        if not self.type:
            raise ValueError("ExpandedStage.type must be non-empty")
        if isinstance(self.config, dict):
            object.__setattr__(self, "config", _freeze_mapping(self.config))

    def to_dict(self) -> dict[str, Any]:
        """Convert ExpandedStage to dictionary for debugging."""
        return {
            "name": self.name,
            "type": self.type,
            "config": dict(self.config),
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "origin": self.origin.to_dict(),
        }


@dataclass(frozen=True)
class ExpandedTransition:
    """Represents a transition after macro expansion and resolution."""
    
    from_: str
    to: str
    condition: str | None = None
    metadata: ExpandedMetadata | None = None
    origin: ExpansionOrigin = field(default_factory=lambda: ExpansionOrigin("ast"))
    is_valid: bool = True
    error: ScenaExpansionError | None = None

    def __post_init__(self) -> None:
        if not self.from_:
            raise ValueError("ExpandedTransition.from_ must be non-empty")
        if not self.to:
            raise ValueError("ExpandedTransition.to must be non-empty")

    def to_dict(self) -> dict[str, Any]:
        """Convert ExpandedTransition to dictionary for debugging."""
        return {
            "from": self.from_,
            "to": self.to,
            "condition": self.condition,
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "origin": self.origin.to_dict(),
            "is_valid": self.is_valid,
            "error": self.error.to_dict() if self.error else None,
        }


@dataclass(frozen=True)
class ExpandedScena:
    """Represents a scena after macro expansion and resolution."""
    
    name: str
    version: VersionAST | None = None
    stages: tuple[ExpandedStage, ...] = ()
    transitions: tuple[ExpandedTransition, ...] = ()
    metadata: ExpandedMetadata | None = None
    expansion_trace: tuple[ExpansionTraceEntry, ...] = ()
    errors: tuple[ScenaExpansionError, ...] = ()

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ExpandedScena.name must be non-empty")
        if isinstance(self.stages, list):
            object.__setattr__(self, "stages", tuple(self.stages))
        if isinstance(self.transitions, list):
            object.__setattr__(self, "transitions", tuple(self.transitions))
        if isinstance(self.expansion_trace, list):
            object.__setattr__(self, "expansion_trace", tuple(self.expansion_trace))
        if isinstance(self.errors, list):
            object.__setattr__(self, "errors", tuple(self.errors))

    def to_dict(self) -> dict[str, Any]:
        """Convert ExpandedScena to dictionary for debugging."""
        return {
            "name": self.name,
            "version": self.version.to_dict() if self.version else None,
            "stages": [stage.to_dict() for stage in self.stages],
            "transitions": [trans.to_dict() for trans in self.transitions],
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "expansion_trace": [entry.to_dict() for entry in self.expansion_trace],
            "errors": [err.to_dict() for err in self.errors],
        }

    @property
    def has_errors(self) -> bool:
        """Check if scena has expansion errors."""
        return len(self.errors) > 0

    def expansion_summary(self) -> dict[str, Any]:
        """Get summary of expansion (trace, errors, stage/transition counts)."""
        return {
            "total_stages": len(self.stages),
            "total_transitions": len(self.transitions),
            "total_expansion_steps": len(self.expansion_trace),
            "has_errors": self.has_errors,
            "error_count": len(self.errors),
            "expansion_operations": [entry.operation for entry in self.expansion_trace],
        }

    @classmethod
    def from_validated(cls, validated: ValidatedScena) -> "ExpandedScena":
        """Create ExpandedScena from ValidatedScena (no expansion logic, placeholder mapping)."""
        stages = tuple(
            ExpandedStage(
                name=stage.name,
                type=stage.type,
                config=stage.config,
                metadata=ExpandedMetadata(
                    values=stage.metadata.values if stage.metadata else {},
                    schema=stage.metadata.schema if stage.metadata else None,
                    errors=stage.metadata.errors if stage.metadata else (),
                ) if stage.metadata else None,
                origin=ExpansionOrigin(
                    source_type="ast",
                    source_name=stage.name,
                    path=f"stages.{stage.name}",
                ),
            )
            for stage in validated.stages
        )
        
        transitions = tuple(
            ExpandedTransition(
                from_=transition.from_,
                to=transition.to,
                condition=transition.condition,
                metadata=ExpandedMetadata(
                    values=transition.metadata.values if transition.metadata else {},
                    schema=transition.metadata.schema if transition.metadata else None,
                    errors=transition.metadata.errors if transition.metadata else (),
                ) if transition.metadata else None,
                origin=ExpansionOrigin(
                    source_type="ast",
                    source_name=f"{transition.from_}→{transition.to}",
                    path=f"transitions.{transition.from_}→{transition.to}",
                ),
                is_valid=transition.is_valid,
                error=transition.error,
            )
            for transition in validated.transitions
        )
        
        # Create initial expansion trace showing we came from validated
        expansion_trace = (
            ExpansionTraceEntry(
                operation="inheritance",
                target="scena",
                source="validated",
                details={"stages_inherited": len(validated.stages)},
            ),
        )
        
        # Extract metadata from validated
        metadata = None
        if validated.metadata:
            metadata = ExpandedMetadata(
                values=validated.metadata.values,
                schema=validated.metadata.schema,
                errors=validated.metadata.errors,
            )
        
        return cls(
            name=validated.name,
            version=validated.version,
            stages=stages,
            transitions=transitions,
            metadata=metadata,
            expansion_trace=expansion_trace,
            errors=(),
        )


__all__ = [
    "ExpandedScena",
    "ExpandedStage",
    "ExpandedTransition",
    "ExpandedMetadata",
    "ExpansionOrigin",
    "ExpansionTraceEntry",
]
