"""Execution Plan Model — Fully Compiled Scena (X.5.0.5)."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from types import MappingProxyType
from typing import Any, Literal, Mapping

from chorais.scena.canonical import CanonicalScena
from chorais.scena.errors import ScenaCompilationError


def _freeze_mapping(value: Mapping[str, Any] | dict[str, Any]) -> Mapping[str, Any]:
    """Convert dict to immutable MappingProxyType."""
    return MappingProxyType(dict(value))


def _normalize_value(value: Any) -> Any:
    """Recursively normalize value for stable representation."""
    if isinstance(value, dict):
        return {k: _normalize_value(value[k]) for k in sorted(value.keys())}
    if isinstance(value, (list, tuple)):
        return tuple(_normalize_value(item) for item in value)
    return value


@dataclass(frozen=True)
class ExecutionVersion:
    """Represents execution version metadata."""
    
    major: int
    minor: int
    patch: int

    def __post_init__(self) -> None:
        if not isinstance(self.major, int) or self.major < 0:
            raise ValueError("ExecutionVersion.major must be non-negative int")
        if not isinstance(self.minor, int) or self.minor < 0:
            raise ValueError("ExecutionVersion.minor must be non-negative int")
        if not isinstance(self.patch, int) or self.patch < 0:
            raise ValueError("ExecutionVersion.patch must be non-negative int")

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "major": self.major,
            "minor": self.minor,
            "patch": self.patch,
        }

    def to_string(self) -> str:
        """Convert to semantic version string."""
        return f"{self.major}.{self.minor}.{self.patch}"


@dataclass(frozen=True)
class ExecutionOrigin:
    """Represents where a compiled element came from (provenance tracking)."""
    
    source_type: Literal["canonical", "expansion", "overlay", "inheritance"]
    source_name: str | None = None
    path: str | None = None

    def __post_init__(self) -> None:
        if not self.source_type:
            raise ValueError("ExecutionOrigin.source_type must be non-empty")

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "source_type": self.source_type,
            "source_name": self.source_name,
            "path": self.path,
        }


@dataclass(frozen=True)
class ExecutionMetadata:
    """Represents metadata after compilation (normalized, runtime-safe)."""
    
    values: Mapping[str, Any] = field(default_factory=dict)
    schema: Mapping[str, Any] | None = None
    errors: tuple[ScenaCompilationError, ...] = ()

    def __post_init__(self) -> None:
        if isinstance(self.values, dict):
            # Normalize and freeze values dict
            normalized = {k: _normalize_value(self.values[k]) for k in sorted(self.values.keys())}
            object.__setattr__(self, "values", _freeze_mapping(normalized))
        if isinstance(self.schema, dict):
            # Normalize and freeze schema dict
            normalized_schema = {k: _normalize_value(self.schema[k]) for k in sorted(self.schema.keys())}
            object.__setattr__(self, "schema", _freeze_mapping(normalized_schema))
        if isinstance(self.errors, list):
            object.__setattr__(self, "errors", tuple(self.errors))

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "values": dict(self.values),
            "schema": dict(self.schema) if self.schema else None,
            "errors": [err.to_dict() for err in self.errors] if self.errors else [],
        }

    @property
    def has_errors(self) -> bool:
        """Check if metadata has compilation errors."""
        return len(self.errors) > 0


@dataclass(frozen=True)
class ExecutionMetadataContract:
    """Represents the metadata contract enforced at runtime."""
    
    input_schema: Mapping[str, Any] = field(default_factory=dict)
    output_schema: Mapping[str, Any] = field(default_factory=dict)
    stage_schemas: Mapping[str, Mapping[str, Any]] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if isinstance(self.input_schema, dict):
            normalized = {k: _normalize_value(self.input_schema[k]) for k in sorted(self.input_schema.keys())}
            object.__setattr__(self, "input_schema", _freeze_mapping(normalized))
        if isinstance(self.output_schema, dict):
            normalized = {k: _normalize_value(self.output_schema[k]) for k in sorted(self.output_schema.keys())}
            object.__setattr__(self, "output_schema", _freeze_mapping(normalized))
        if isinstance(self.stage_schemas, dict):
            normalized_stages = {
                stage_id: {k: _normalize_value(schema[k]) for k in sorted(schema.keys())}
                for stage_id, schema in self.stage_schemas.items()
            }
            object.__setattr__(self, "stage_schemas", _freeze_mapping(normalized_stages))

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "input_schema": dict(self.input_schema),
            "output_schema": dict(self.output_schema),
            "stage_schemas": {k: dict(v) for k, v in self.stage_schemas.items()},
        }


@dataclass(frozen=True)
class HaltingRule:
    """Represents a halting condition."""
    
    stage_id: str
    condition: str
    priority: int = 0

    def __post_init__(self) -> None:
        if not self.stage_id:
            raise ValueError("HaltingRule.stage_id must be non-empty")
        if not self.condition:
            raise ValueError("HaltingRule.condition must be non-empty")
        if self.priority < 0:
            raise ValueError("HaltingRule.priority must be non-negative")

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "stage_id": self.stage_id,
            "condition": self.condition,
            "priority": self.priority,
        }


@dataclass(frozen=True)
class ExecutionStage:
    """Represents a stage ready for runtime execution."""
    
    id: str  # canonical, stable identifier
    name: str
    type: str
    provider: str | None = None
    memory_scope: str | None = None
    persona: str | None = None
    cluster: str | None = None
    config: Mapping[str, Any] = field(default_factory=dict)
    metadata: ExecutionMetadata | None = None
    index: int = 0  # execution order
    origin: ExecutionOrigin = field(default_factory=lambda: ExecutionOrigin("canonical"))

    def __post_init__(self) -> None:
        if not self.id:
            raise ValueError("ExecutionStage.id must be non-empty")
        if not self.name:
            raise ValueError("ExecutionStage.name must be non-empty")
        if not self.type:
            raise ValueError("ExecutionStage.type must be non-empty")
        if self.index < 0:
            raise ValueError("ExecutionStage.index must be non-negative")
        if isinstance(self.config, dict):
            # Normalize and freeze config
            normalized = {k: _normalize_value(self.config[k]) for k in sorted(self.config.keys())}
            object.__setattr__(self, "config", _freeze_mapping(normalized))

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type,
            "provider": self.provider,
            "memory_scope": self.memory_scope,
            "persona": self.persona,
            "cluster": self.cluster,
            "config": dict(self.config),
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "index": self.index,
            "origin": self.origin.to_dict(),
        }


@dataclass(frozen=True)
class ExecutionTransition:
    """Represents a transition ready for runtime execution."""
    
    from_: str
    to: str
    condition: str | None = None
    metadata: ExecutionMetadata | None = None
    index: int = 0  # execution order
    origin: ExecutionOrigin = field(default_factory=lambda: ExecutionOrigin("canonical"))

    def __post_init__(self) -> None:
        if not self.from_:
            raise ValueError("ExecutionTransition.from_ must be non-empty")
        if not self.to:
            raise ValueError("ExecutionTransition.to must be non-empty")
        if self.index < 0:
            raise ValueError("ExecutionTransition.index must be non-negative")

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "from": self.from_,
            "to": self.to,
            "condition": self.condition,
            "metadata": self.metadata.to_dict() if self.metadata else None,
            "index": self.index,
            "origin": self.origin.to_dict(),
        }


@dataclass(frozen=True)
class ExecutionPlan:
    """Fully compiled scena — the only scena structure consumed by the runtime."""
    
    name: str
    version: ExecutionVersion | None = None
    stages: tuple[ExecutionStage, ...] = ()
    transitions: tuple[ExecutionTransition, ...] = ()
    metadata_contract: ExecutionMetadataContract | None = None
    halting_rules: tuple[HaltingRule, ...] = ()
    runtime_fingerprint: str = ""
    errors: tuple[ScenaCompilationError, ...] = ()

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ExecutionPlan.name must be non-empty")
        if isinstance(self.stages, list):
            object.__setattr__(self, "stages", tuple(self.stages))
        if isinstance(self.transitions, list):
            object.__setattr__(self, "transitions", tuple(self.transitions))
        if isinstance(self.halting_rules, list):
            object.__setattr__(self, "halting_rules", tuple(self.halting_rules))
        if isinstance(self.errors, list):
            object.__setattr__(self, "errors", tuple(self.errors))

    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "name": self.name,
            "version": self.version.to_dict() if self.version else None,
            "stages": [stage.to_dict() for stage in self.stages],
            "transitions": [trans.to_dict() for trans in self.transitions],
            "metadata_contract": self.metadata_contract.to_dict() if self.metadata_contract else None,
            "halting_rules": [rule.to_dict() for rule in self.halting_rules],
            "runtime_fingerprint": self.runtime_fingerprint,
            "errors": [err.to_dict() for err in self.errors],
        }

    def runtime_hash(self) -> str:
        """Compute stable hash of execution plan for runtime reproducibility."""
        plan_data = self.to_dict()
        # Remove the fingerprint itself to avoid circular dependency
        plan_data.pop("runtime_fingerprint", None)
        payload = json.dumps(plan_data, sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(payload.encode("utf-8")).hexdigest()

    @property
    def has_errors(self) -> bool:
        """Check if execution plan has compilation errors."""
        return len(self.errors) > 0

    @classmethod
    def from_canonical(cls, canonical: CanonicalScena) -> "ExecutionPlan":
        """Create ExecutionPlan from CanonicalScena (placeholder mapping, no compilation logic)."""
        # Create execution stages with indices
        stages = tuple(
            ExecutionStage(
                id=stage.id,
                name=stage.name,
                type=stage.type,
                provider=None,  # To be resolved by compilation logic in X.5.4
                memory_scope=None,  # To be resolved by compilation logic
                persona=None,  # To be resolved by compilation logic
                cluster=None,  # To be resolved by compilation logic
                config=stage.config,
                metadata=ExecutionMetadata(
                    values=stage.metadata.values if stage.metadata else {},
                    schema=stage.metadata.schema if stage.metadata else None,
                    errors=stage.metadata.errors if stage.metadata else (),
                ) if stage.metadata else None,
                index=stage.index,
                origin=ExecutionOrigin(
                    source_type=stage.origin.source_type,
                    source_name=stage.origin.source_name,
                    path=stage.origin.path,
                ),
            )
            for stage in canonical.stages
        )
        
        # Create execution transitions with indices
        transitions = tuple(
            ExecutionTransition(
                from_=trans.from_,
                to=trans.to,
                condition=trans.condition,
                metadata=ExecutionMetadata(
                    values=trans.metadata.values if trans.metadata else {},
                    schema=trans.metadata.schema if trans.metadata else None,
                    errors=trans.metadata.errors if trans.metadata else (),
                ) if trans.metadata else None,
                index=trans.index,
                origin=ExecutionOrigin(
                    source_type=trans.origin.source_type,
                    source_name=trans.origin.source_name,
                    path=trans.origin.path,
                ),
            )
            for trans in canonical.transitions
        )
        
        # Parse version if present
        version = None
        if canonical.version:
            version = ExecutionVersion(
                major=canonical.version.major,
                minor=canonical.version.minor,
                patch=canonical.version.patch,
            )
        
        # Create empty metadata contract (to be populated by compilation logic)
        metadata_contract = ExecutionMetadataContract()
        
        # Create empty halting rules (to be populated by compilation logic)
        halting_rules = ()
        
        return cls(
            name=canonical.name,
            version=version,
            stages=stages,
            transitions=transitions,
            metadata_contract=metadata_contract,
            halting_rules=halting_rules,
            runtime_fingerprint="",  # To be computed by compilation logic in X.5.4
            errors=(),
        )


__all__ = [
    "ExecutionPlan",
    "ExecutionStage",
    "ExecutionTransition",
    "ExecutionMetadata",
    "ExecutionMetadataContract",
    "ExecutionOrigin",
    "ExecutionVersion",
    "HaltingRule",
]
