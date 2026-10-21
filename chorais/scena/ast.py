"""Scena semantic AST contracts (X.5.0.1)."""

from __future__ import annotations

from dataclasses import dataclass, field
import json
from types import MappingProxyType
from typing import Any, Mapping

from chord.ir.types import ScenaEffectiveIR


def _freeze_mapping(value: Mapping[str, Any] | dict[str, Any]) -> Mapping[str, Any]:
    return MappingProxyType(dict(value))


def _to_python_value(value: Any) -> Any:
    if hasattr(value, "value"):
        return _to_python_value(getattr(value, "value"))
    if hasattr(value, "entries") and isinstance(getattr(value, "entries"), dict):
        return {
            key: _to_python_value(item)
            for key, item in getattr(value, "entries").items()
        }
    if hasattr(value, "items") and isinstance(getattr(value, "items"), list):
        return [_to_python_value(item) for item in getattr(value, "items")]
    if isinstance(value, dict):
        return {key: _to_python_value(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_to_python_value(item) for item in value]
    if isinstance(value, tuple):
        return tuple(_to_python_value(item) for item in value)
    return value


@dataclass(frozen=True)
class StageAST:
    name: str
    type: str
    order: int | None = None
    rank: int | None = None
    config: Mapping[str, Any] = field(default_factory=dict)
    metadata: MetadataAST | None = None

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("StageAST.name must be non-empty")
        if not self.type:
            raise ValueError("StageAST.type must be non-empty")
        if self.order is not None and not isinstance(self.order, int):
            raise ValueError("StageAST.order must be an integer when provided")
        if self.rank is not None and not isinstance(self.rank, int):
            raise ValueError("StageAST.rank must be an integer when provided")
        if isinstance(self.config, dict):
            object.__setattr__(self, "config", _freeze_mapping(self.config))

    def to_dict(self) -> dict[str, Any]:
        """Convert StageAST to dictionary for debugging and serialisation."""
        return {
            "name": self.name,
            "type": self.type,
            "order": self.order,
            "rank": self.rank,
            "config": dict(self.config),
            "metadata": self.metadata.to_dict() if self.metadata else None,
        }


@dataclass(frozen=True)
class TransitionAST:
    from_: str
    to: str
    condition: str | None = None
    kind: str = "default"  # authored transition kind (TransitionIR.kind): "goto"|"when"|"on_error"|"default"
    metadata: MetadataAST | None = None

    def __post_init__(self) -> None:
        if not self.from_ or not self.to:
            raise ValueError("TransitionAST from_ and to must be non-empty")

    def to_dict(self) -> dict[str, Any]:
        """Convert TransitionAST to dictionary for debugging and serialisation."""
        return {
            "from_": self.from_,
            "to": self.to,
            "condition": self.condition,
            "kind": self.kind,
            "metadata": self.metadata.to_dict() if self.metadata else None,
        }


# Closed authored transition-kind vocabulary (WU-2 §4.1; frozen posture per
# G4). "never" is reserved-but-unused: legal but error-precedence unreachable
# and never scheduled. Edge-kind legality (A3/R5) validates against this set —
# NOT against stage categories.
AUTHORED_TRANSITION_KINDS = frozenset({"goto", "when", "on_error", "default", "never"})


@dataclass(frozen=True)
class OverlayAST:
    target: str
    values: Mapping[str, Any] = field(default_factory=dict)
    metadata: MetadataAST | None = None

    def __post_init__(self) -> None:
        if not self.target:
            raise ValueError("OverlayAST.target must be non-empty")
        if isinstance(self.values, dict):
            object.__setattr__(self, "values", _freeze_mapping(self.values))

    def to_dict(self) -> dict[str, Any]:
        """Convert OverlayAST to dictionary for debugging and serialisation."""
        return {
            "target": self.target,
            "values": dict(self.values),
            "metadata": self.metadata.to_dict() if self.metadata else None,
        }


@dataclass(frozen=True)
class ExpansionAST:
    name: str
    source: str | None = None
    stages: tuple[StageAST, ...] = ()
    metadata: MetadataAST | None = None

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ExpansionAST.name must be non-empty")
        if isinstance(self.stages, list):
            object.__setattr__(self, "stages", tuple(self.stages))

    def to_dict(self) -> dict[str, Any]:
        """Convert ExpansionAST to dictionary for debugging and serialisation."""
        return {
            "name": self.name,
            "source": self.source,
            "stages": [stage.to_dict() for stage in self.stages],
            "metadata": self.metadata.to_dict() if self.metadata else None,
        }



@dataclass(frozen=True)
class MetadataAST:
    values: Mapping[str, Any] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if isinstance(self.values, dict):
            object.__setattr__(self, "values", _freeze_mapping(self.values))

    def to_dict(self) -> dict[str, Any]:
        """Convert MetadataAST to dictionary for debugging and serialisation."""
        return {"values": dict(self.values)}



@dataclass(frozen=True)
class VersionAST:
    raw: str
    major: int = 0
    minor: int = 0
    patch: int = 0

    @classmethod
    def from_string(cls, raw: str) -> "VersionAST":
        parts = [p for p in raw.split(".") if p]
        numbers = [int(part) if part.isdigit() else 0 for part in parts]
        while len(numbers) < 3:
            numbers.append(0)
        return cls(raw=raw, major=numbers[0], minor=numbers[1], patch=numbers[2])


@dataclass(frozen=True)
class ScenaAST:
    name: str
    version: VersionAST
    extends: str | None = None
    stages: tuple[StageAST, ...] = ()
    transitions: tuple[TransitionAST, ...] = ()
    overlays: tuple[OverlayAST, ...] = ()
    expansions: tuple[ExpansionAST, ...] = ()
    metadata: MetadataAST = field(default_factory=MetadataAST)
    source_order: tuple[str, ...] = ()
    origins: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("ScenaAST.name must be non-empty")
        if isinstance(self.stages, list):
            object.__setattr__(self, "stages", tuple(self.stages))
        if isinstance(self.transitions, list):
            object.__setattr__(self, "transitions", tuple(self.transitions))
        if isinstance(self.overlays, list):
            object.__setattr__(self, "overlays", tuple(self.overlays))
        if isinstance(self.expansions, list):
            object.__setattr__(self, "expansions", tuple(self.expansions))
        if isinstance(self.source_order, list):
            object.__setattr__(self, "source_order", tuple(self.source_order))
        if isinstance(self.origins, dict):
            object.__setattr__(self, "origins", _freeze_mapping(self.origins))

    def to_dict(self) -> dict[str, Any]:
        """Convert ScenaAST to dictionary for debugging and serialisation."""
        return {
            "name": self.name,
            "version": self.version.raw,
            "stages": [stage.to_dict() for stage in self.stages],
            "transitions": [trans.to_dict() for trans in self.transitions],
            "overlays": [overlay.to_dict() for overlay in self.overlays],
            "expansions": [exp.to_dict() for exp in self.expansions],
            "metadata": self.metadata.to_dict(),
            "source_order": list(self.source_order),
            "origins": dict(self.origins),
        }

    @classmethod
    def from_effective_ir(cls, effective_ir: ScenaEffectiveIR) -> "ScenaAST":
        stage_rows = sorted(
            effective_ir.stages.values(),
            key=lambda stage: (stage.source_order, stage.name, stage.id),
        )

        stage_names_seen: set[str] = set()
        stage_name_by_id: dict[str, str] = {}
        for stage in stage_rows:
            if stage.name in stage_names_seen:
                raise ValueError(f"Duplicate stage name in effective IR: {stage.name}")
            stage_names_seen.add(stage.name)
            stage_name_by_id[stage.id] = stage.name

        stages: list[StageAST] = []
        transitions: list[TransitionAST] = []

        for stage in stage_rows:
            invocations = [
                {
                    "kind": invocation.kind,
                    "target": invocation.target,
                    "arguments": {
                        key: _to_python_value(invocation.arguments[key])
                        for key in sorted(invocation.arguments)
                    },
                    "source_order": invocation.source_order,
                }
                for invocation in sorted(
                    stage.invocations,
                    key=lambda inv: (inv.source_order, inv.kind, inv.target),
                )
            ]

            stage_transitions = sorted(
                stage.transitions,
                key=lambda transition: (transition.source_order, transition.target_stage),
            )
            transition_payloads = []
            for transition in stage_transitions:
                target_stage_name = stage_name_by_id.get(transition.target_stage, transition.target_stage)
                if target_stage_name not in stage_names_seen:
                    raise ValueError(
                        f"Stage '{stage.name}' transition references unknown stage: {transition.target_stage}"
                    )

                predicate = _to_python_value(transition.predicate)
                if predicate is not None and not isinstance(predicate, str):
                    predicate = json.dumps(predicate, sort_keys=True, separators=(",", ":"))

                transition_payloads.append(
                    {
                        "kind": transition.kind,
                        "target_stage": target_stage_name,
                        "predicate": predicate,
                        "source_order": transition.source_order,
                    }
                )

                transitions.append(
                    TransitionAST(
                        from_=stage.name,
                        to=target_stage_name,
                        condition=predicate if transition.kind == "when" else None,
                        kind=transition.kind,
                        metadata=MetadataAST(
                            values={
                                "kind": transition.kind,
                                "source_order": transition.source_order,
                            }
                        ),
                    )
                )

            # J.3 (4B.4): stage kind comes from the explicit StageIR.stage_type
            # (populated from explicit typing anchors at lowering), never inferred
            # from invocation kinds or names.
            stage_kind = getattr(stage, "stage_type", None) or "custom"

            stage_metadata_values: dict[str, Any] = {}
            if stage.governance is not None:
                stage_metadata_values["governance"] = {
                    key: _to_python_value(stage.governance.metadata[key])
                    for key in sorted(stage.governance.metadata)
                }

            stage_config = {
                "kind": stage_kind,
                "stage_id": stage.id,
                "source_order": stage.source_order,
                "invocations": invocations,
                "transitions": transition_payloads,
            }
            
            # For tool stages, add tool_ids from invocations
            if stage_kind == "tool":
                tool_ids = [inv["target"] for inv in invocations if inv.get("kind") == "tool"]
                if tool_ids:
                    stage_config["tool_ids"] = tool_ids
                    # Set defaults for tool stage configuration
                    if "provider_id" not in stage_config:
                        stage_config["provider_id"] = "default"
                    if "sequential_only" not in stage_config:
                        stage_config["sequential_only"] = True
            
            stages.append(
                StageAST(
                    name=stage.name,
                    type=stage_kind,
                    order=stage.source_order,
                    config=stage_config,
                    metadata=MetadataAST(values=stage_metadata_values) if stage_metadata_values else None,
                )
            )

        overlays = tuple(
            OverlayAST(
                target=name,
                values={"value": _to_python_value(value)},
            )
            for name, value in effective_ir.registry.entries.items()
        )

        expansions = tuple(
            ExpansionAST(
                name=dependency.name,
                source=dependency.dependency_type,
                stages=(),
            )
            for dependency in effective_ir.uses
        )

        source_order: list[str] = []
        source_order.extend(stage.name for stage in stages)
        source_order.extend(overlay.target for overlay in overlays)
        source_order.extend(expansion.name for expansion in expansions)

        metadata = MetadataAST(
            values={
                key: _to_python_value(value)
                for key, value in effective_ir.metadata.items()
            }
        )

        return cls(
            name=effective_ir.name,
            version=VersionAST.from_string(effective_ir.version),
            stages=tuple(stages),
            transitions=tuple(transitions),
            overlays=overlays,
            expansions=expansions,
            metadata=metadata,
            source_order=tuple(source_order),
        )


def ast_path(*path_components: str) -> tuple[str, ...]:
    """Construct an AST path tuple for identifying node locations in the tree.
    
    Usage: ast_path("scena", "stages", "0") → ("scena", "stages", "0")
    """
    return tuple(str(component) for component in path_components)


def pretty_print(node: Any, indent: int = 0) -> str:
    """Generate human-readable string representation of an AST node.
    
    Recursively formats the node with indentation for readability.
    """
    indent_str = "  " * indent
    
    if isinstance(node, ScenaAST):
        lines = [f"{indent_str}ScenaAST:"]
        lines.append(f"{indent_str}  name: {node.name}")
        lines.append(f"{indent_str}  version: {node.version.raw}")
        if node.stages:
            lines.append(f"{indent_str}  stages:")
            for stage in node.stages:
                lines.append(pretty_print(stage, indent + 2))
        if node.transitions:
            lines.append(f"{indent_str}  transitions:")
            for trans in node.transitions:
                lines.append(pretty_print(trans, indent + 2))
        if node.overlays:
            lines.append(f"{indent_str}  overlays:")
            for overlay in node.overlays:
                lines.append(pretty_print(overlay, indent + 2))
        if node.expansions:
            lines.append(f"{indent_str}  expansions:")
            for exp in node.expansions:
                lines.append(pretty_print(exp, indent + 2))
        return "\n".join(lines)
    
    elif isinstance(node, StageAST):
        lines = [f"{indent_str}StageAST: {node.name} ({node.type})"]
        if node.order is not None:
            lines.append(f"{indent_str}  order: {node.order}")
        if node.rank is not None:
            lines.append(f"{indent_str}  rank: {node.rank}")
        if node.config:
            lines.append(f"{indent_str}  config: {dict(node.config)}")
        if node.metadata:
            lines.append(f"{indent_str}  metadata: {dict(node.metadata.values)}")
        return "\n".join(lines)
    
    elif isinstance(node, TransitionAST):
        lines = [f"{indent_str}TransitionAST: {node.from_} → {node.to}"]
        if node.condition:
            lines.append(f"{indent_str}  condition: {node.condition}")
        if node.metadata:
            lines.append(f"{indent_str}  metadata: {dict(node.metadata.values)}")
        return "\n".join(lines)
    
    elif isinstance(node, OverlayAST):
        lines = [f"{indent_str}OverlayAST: target={node.target}"]
        if node.values:
            lines.append(f"{indent_str}  values: {dict(node.values)}")
        if node.metadata:
            lines.append(f"{indent_str}  metadata: {dict(node.metadata.values)}")
        return "\n".join(lines)
    
    elif isinstance(node, ExpansionAST):
        lines = [f"{indent_str}ExpansionAST: {node.name}"]
        if node.source:
            lines.append(f"{indent_str}  source: {node.source}")
        if node.stages:
            lines.append(f"{indent_str}  stages:")
            for stage in node.stages:
                lines.append(pretty_print(stage, indent + 2))
        if node.metadata:
            lines.append(f"{indent_str}  metadata: {dict(node.metadata.values)}")
        return "\n".join(lines)
    
    elif isinstance(node, MetadataAST):
        return f"{indent_str}MetadataAST: {dict(node.values)}"
    
    else:
        return f"{indent_str}{str(node)}"


__all__ = [
    "ScenaAST",
    "StageAST",
    "TransitionAST",
    "OverlayAST",
    "ExpansionAST",
    "MetadataAST",
    "VersionAST",
    "ast_path",
    "pretty_print",
]
