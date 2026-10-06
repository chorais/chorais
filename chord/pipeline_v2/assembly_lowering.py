"""
Assembly → Scena → AssemblyLoweringBundle Lowering Pipeline (H.1)

This module implements deterministic lowering from high-level Assembly declarations
to runtime-ready AssemblyLoweringBundle, including:
- Persona resolution (inheritance, metadata merging)
- Scena normalization (metadata attachment, reference validation)
- Default injection point (for registry-based defaults)

Architecture:
- Assumes personas are top-level declarations (persona > cognition / persona > config)
- Assembly references personas via 'uses' block (UsesEntry)
- Lowering is deterministic (same input → same output)
- Backward compatible (all existing Chord files must work)
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, Optional, Set

from chord.errors import ChordParseError


# ============================================================================
# IR Types for Assembly Lowering (H.1)
# ============================================================================

@dataclass(frozen=True, slots=True)
class PersonaResolutionRecord:
    """Normalized persona metadata after inheritance resolution (H.1 + H.2).
    
    Fields:
    - name: Persona name
    - extends: Parent persona name (single inheritance)
    - metadata: Normalized metadata (all VALID_METADATA_KEYS present)
    - injected_keys: Keys that were injected by defaults (not explicit) [H.2]
    """
    name: str
    extends: Optional[str] = None  # parent persona name, if any
    metadata: Dict[str, Any] = field(default_factory=dict)
    injected_keys: Set[str] = field(default_factory=set)  # H.2: track injected defaults
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict for serialization."""
        return {
            "name": self.name,
            "extends": self.extends,
            "metadata": dict(self.metadata),
            "injected_keys": sorted(self.injected_keys),  # H.2: deterministic
        }


@dataclass(frozen=True, slots=True)
class ScenaIRWithPersonaMetadata:
    """Scena with attached persona metadata (intermediate, before EffectiveIR) [H.1+H.2].
    
    Fields:
    - name: Scena name
    - version: Scena version
    - stages: Existing StageIR structure
    - persona_metadata: {persona_name: metadata_dict} for H.3 merging
    - personas: {persona_name: PersonaResolutionRecord} with normalized persona objects [H.2]
    """
    name: str
    version: str
    stages: Dict[str, Any] = field(default_factory=dict)  # existing StageIR structure
    persona_metadata: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    personas: Dict[str, PersonaResolutionRecord] = field(default_factory=dict)  # H.2: normalized objects
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict for serialization."""
        return {
            "name": self.name,
            "version": self.version,
            "stages": dict(self.stages),
            "persona_metadata": {k: dict(v) for k, v in self.persona_metadata.items()},
            "personas": {k: v.to_dict() for k, v in self.personas.items()},  # H.2
        }


@dataclass(frozen=True, slots=True)
class AssemblyLoweringBundle:
    """Lowered Assembly → IR (deterministic, ready for H.2 merging)."""
    name: str
    version: str
    personas: Dict[str, PersonaResolutionRecord] = field(default_factory=dict)
    scenas: Dict[str, ScenaIRWithPersonaMetadata] = field(default_factory=dict)
    # Defaults injection point: registry-based defaults (org policies, default postures, etc.)
    defaults_applied: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dict for serialization."""
        return {
            "name": self.name,
            "version": self.version,
            "personas": {k: v.to_dict() for k, v in self.personas.items()},
            "scenas": {k: v.to_dict() for k, v in self.scenas.items()},
            "defaults_applied": dict(self.defaults_applied),
        }


# ============================================================================
# Error Types
# ============================================================================

class AssemblyLoweringError(ChordParseError):
    """Base error for assembly lowering failures."""
    pass


class PersonaResolutionError(AssemblyLoweringError):
    """Raised when persona inheritance/merging fails."""
    pass


class ScenaNormalizationError(AssemblyLoweringError):
    """Raised when scena normalization fails."""
    pass


# ============================================================================
# H.2 Metadata Validation & Default Injection
# ============================================================================

# Metadata whitelist (H.2 final decision)
VALID_METADATA_KEYS = {
    "model",
    "temperature",
    "max_tokens",
    "top_p",
    "frequency_penalty",
    "presence_penalty",
    "system_prompt",
    "capabilities",
    "governance_tags",
    "provenance_tags",
}

# Default metadata values (H.2 final decision)
DEFAULT_METADATA = {
    "model": "gpt-4.1",
    "temperature": 0.2,
    "max_tokens": 4096,
    "top_p": 1.0,
    "frequency_penalty": 0.0,
    "presence_penalty": 0.0,
    "system_prompt": "",
    "capabilities": [],
    "governance_tags": [],
    "provenance_tags": [],
}


class PersonaMetadataValidator:
    """
    Centralized metadata validation for H.2 persona semantics.
    
    Responsibilities:
    - Validate metadata keys against whitelist
    - Detect type conflicts in inheritance chains
    - Apply defaults for missing keys
    - Provide human-readable error messages with recovery hints
    
    Philosophy:
    - Permissive on types (accept any type in H.2)
    - Strict on keys (only VALID_METADATA_KEYS)
    - Default injection for Minor Chord support
    - Type conflict detection for inheritance validation
    """
    
    @staticmethod
    def validate(metadata: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate and normalize metadata.
        
        Algorithm:
        1. Load registry defaults (from ~/.chorais/defaults.json, if exists)
        2. Start with DEFAULT_METADATA (built-in)
        3. Apply registry defaults (override built-in)
        4. Apply explicit metadata (override registry and built-in)
        5. Validate all keys are in VALID_METADATA_KEYS
        6. Return normalized metadata with all keys present
        
        Args:
            metadata: User-provided metadata dict
        
        Returns:
            Normalized metadata dict with all VALID_METADATA_KEYS present
        
        Raises:
            PersonaResolutionError: If invalid keys found
        """
        # Start with built-in defaults
        normalized = dict(DEFAULT_METADATA)
        
        # Load and apply registry defaults
        registry_defaults = PersonaMetadataValidator._load_registry_defaults()
        normalized.update(registry_defaults)
        
        # Apply explicit metadata (override all)
        normalized.update(metadata)
        
        # Validate keys
        invalid_keys = set(normalized.keys()) - VALID_METADATA_KEYS
        if invalid_keys:
            sorted_keys = sorted(VALID_METADATA_KEYS)
            raise PersonaResolutionError(
                f"Invalid metadata keys: {sorted(invalid_keys)}. "
                f"Valid keys: {sorted_keys}"
            )
        
        return normalized
    
    @staticmethod
    def detect_type_conflict(key: str, parent_val: Any, child_val: Any) -> bool:
        """
        Detect type conflicts in inheritance chains.
        
        A type conflict occurs when parent and child have different Python types.
        This is permissive by design (we accept any type), but detect conflicts
        for debugging and error reporting.
        
        Examples:
        - parent: 0.2 (float), child: 0.5 (float) → No conflict (same type)
        - parent: 0.2 (float), child: "high" (str) → Conflict (type mismatch)
        - parent: ["a"] (list), child: ["a", "b"] (list) → No conflict (same type)
        - parent: ["a"] (list), child: "a" (str) → Conflict (type mismatch)
        
        Args:
            key: Metadata key being checked
            parent_val: Parent persona's value
            child_val: Child persona's value
        
        Returns:
            True if types differ, False otherwise
        """
        parent_type = type(parent_val).__name__
        child_type = type(child_val).__name__
        return parent_type != child_type
    
    @staticmethod
    def _load_registry_defaults() -> Dict[str, Any]:
        """
        Load defaults from DefaultsRegistry (unified system).
        
        Three-Tier Default Hierarchy:
        1. Explicit in persona metadata (highest priority)
        2. Registry defaults (from ~/.chorais/config.yaml or ./chorais.yaml) (medium priority)
        3. Built-in DEFAULT_METADATA (lowest priority)
        
        This supports:
        - Organization policies (define defaults once in ~/.chorais/config.yaml)
        - Project overrides (define defaults in project chorais.yaml)
        - Minor Chord (reduced syntax, auto-filled with sensible defaults)
        - Local development (different defaults for dev vs prod)
        
        Returns:
            Dict of defaults from registry, or {} if not set
        """
        from chord.defaults import get_defaults
        
        # Get defaults from unified registry (loads 2-tier: user home + project)
        return get_defaults().get_persona_metadata_defaults()


# ============================================================================
# Persona Resolution (Inheritance + Merging)
# ============================================================================

def _detect_circular_inheritance(
    persona_name: str,
    personas_dict: Dict[str, Dict[str, Any]],
    visited: Optional[Set[str]] = None
) -> None:
    """Detect circular persona inheritance."""
    if visited is None:
        visited = set()
    
    if persona_name in visited:
        # Circular inheritance detected
        cycle = " → ".join(list(visited) + [persona_name])
        raise PersonaResolutionError(
            f"Circular persona inheritance detected: {cycle}",
            kind="circular_inheritance",
        )
    
    if persona_name not in personas_dict:
        return  # Will be caught elsewhere
    
    visited.add(persona_name)
    parent = personas_dict[persona_name].get("extends")
    
    if parent:
        _detect_circular_inheritance(parent, personas_dict, visited.copy())


def resolve_personas(
    personas_dict: Dict[str, Dict[str, Any]],
) -> Dict[str, PersonaResolutionRecord]:
    """
    Resolve persona inheritance + H.2 metadata semantics.
    
    H.1 Algorithm:
    1. For each persona, detect circular inheritance
    2. If persona has 'extends', resolve parent first
    3. Merge metadata: parent + child (child overrides)
    
    H.2 Extensions:
    4. Detect type conflicts in inheritance chains
    5. Validate metadata keys against whitelist
    6. Apply defaults for missing keys
    7. Track injected_keys for audit trail
    
    Args:
        personas_dict: {persona_name: {extends, metadata, ...}}
    
    Returns:
        {persona_name: PersonaResolutionRecord}
    
    Raises:
        PersonaResolutionError: If inheritance, validation, or conflict detection fails
    """
    resolved: Dict[str, PersonaResolutionRecord] = {}
    in_progress: Set[str] = set()
    
    def _resolve_recursive(name: str) -> PersonaResolutionRecord:
        if name in resolved:
            return resolved[name]
        
        if name in in_progress:
            # Circular inheritance
            raise PersonaResolutionError(
                f"Circular persona inheritance: {name}"
            )
        
        if name not in personas_dict:
            raise PersonaResolutionError(
                f"Persona '{name}' not found in assembly"
            )
        
        in_progress.add(name)
        persona_def = personas_dict[name]
        
        parent_name = persona_def.get("extends")
        if parent_name:
            parent_ir = _resolve_recursive(parent_name)
            # H.1: Child overrides parent metadata
            merged_metadata = {**parent_ir.metadata}
            explicit_metadata = persona_def.get("metadata", {})
            
            # H.2: Detect type conflicts before merging
            for key, child_val in explicit_metadata.items():
                if key in merged_metadata:
                    parent_val = merged_metadata[key]
                    if PersonaMetadataValidator.detect_type_conflict(key, parent_val, child_val):
                        raise PersonaResolutionError(
                            f"Type conflict in persona '{name}' at key '{key}': "
                            f"parent has {type(parent_val).__name__}, "
                            f"child has {type(child_val).__name__}"
                        )
            
            # Apply child overrides
            merged_metadata.update(explicit_metadata)
        else:
            merged_metadata = persona_def.get("metadata", {})
        
        # H.2: Validate metadata keys and apply defaults
        normalized_metadata = PersonaMetadataValidator.validate(merged_metadata)
        
        # H.2: Track injected keys (defaults added by validator)
        injected_keys = set(normalized_metadata.keys()) - set(merged_metadata.keys())
        
        persona_ir = PersonaResolutionRecord(
            name=name,
            extends=parent_name,
            metadata=normalized_metadata,
            injected_keys=injected_keys,
        )
        
        resolved[name] = persona_ir
        in_progress.discard(name)
        return persona_ir
    
    # Resolve all personas (order-independent due to recursion)
    for persona_name in sorted(personas_dict.keys()):  # Deterministic ordering
        if persona_name not in resolved:
            _resolve_recursive(persona_name)
    
    return resolved


# ============================================================================
# Scena Normalization
# ============================================================================

def normalize_scenas(
    scenas_dict: Dict[str, Dict[str, Any]],
    personas_ir: Dict[str, PersonaResolutionRecord],
) -> Dict[str, ScenaIRWithPersonaMetadata]:
    """
    Normalize scenas: attach persona metadata, validate references.
    
    Algorithm:
    1. For each scena, validate name + version
    2. For each persona referenced in scena, check it exists in personas_ir
    3. Attach persona metadata to scena
    4. Return normalized ScenaIRWithPersonaMetadata
    
    Args:
        scenas_dict: {scena_name: {name, version, stages, personas_used, ...}}
        personas_ir: {persona_name: PersonaResolutionRecord}
    
    Returns:
        {scena_name: ScenaIRWithPersonaMetadata}
    
    Raises:
        ScenaNormalizationError: If scena references missing persona
    """
    normalized: Dict[str, ScenaIRWithPersonaMetadata] = {}
    
    for scena_name in sorted(scenas_dict.keys()):  # Deterministic ordering
        scena_def = scenas_dict[scena_name]
        
        # Validate scena basic structure
        if "name" not in scena_def:
            raise ScenaNormalizationError(
                f"Scena missing 'name' field"
            )
        
        if "version" not in scena_def:
            raise ScenaNormalizationError(
                f"Scena '{scena_def.get('name')}' missing 'version' field"
            )
        
        # Extract personas used by this scena
        personas_used = scena_def.get("personas_used", [])
        
        # Validate all referenced personas exist
        for persona_name in personas_used:
            if persona_name not in personas_ir:
                raise ScenaNormalizationError(
                    f"Scena '{scena_name}' references undefined persona '{persona_name}'"
                )
        
        # Attach persona metadata
        persona_metadata = {
            persona_name: personas_ir[persona_name].metadata
            for persona_name in personas_used
        }
        
        scena_ir = ScenaIRWithPersonaMetadata(
            name=scena_def.get("name"),
            version=scena_def.get("version"),
            stages=scena_def.get("stages", {}),
            persona_metadata=persona_metadata,
        )
        
        normalized[scena_name] = scena_ir
    
    return normalized


# ============================================================================
# Default Injection Point (For H.4/H.5 & Minor Chord Support)
# ============================================================================

def inject_defaults(
    assembly_ir: AssemblyLoweringBundle,
    defaults_registry: Optional[Dict[str, Any]] = None,
) -> AssemblyLoweringBundle:
    """
    Inject defaults from registry (for Minor Chord support, org policies, etc.).
    
    This is the injection point for:
    - Minor Chord: fill in default persona metadata, default providers, etc.
    - Organization policies: default governance, default memory settings, etc.
    - Default postures: apply org-level security postures
    
    Algorithm:
    1. If defaults_registry provided, merge defaults into personas/scenas
    2. Track what defaults were applied (for audit trail)
    3. Return updated AssemblyLoweringBundle with defaults_applied metadata
    
    This function is designed to be called by H.4 (EffectiveIR envelope)
    or by Minor Chord expansion logic.
    
    Args:
        assembly_ir: Input AssemblyLoweringBundle (from resolve_personas + normalize_scenas)
        defaults_registry: Registry of defaults (org policies, default postures, etc.)
    
    Returns:
        AssemblyLoweringBundle with defaults injected
    """
    if not defaults_registry:
        # No defaults to apply
        return assembly_ir
    
    # TODO: Implement default merging logic here
    # For now, pass through unchanged (will be implemented in H.4)
    defaults_applied: Dict[str, Any] = {}
    
    # Record what defaults could have been applied (for audit)
    if "persona_defaults" in defaults_registry:
        defaults_applied["persona_defaults"] = True
    if "scena_defaults" in defaults_registry:
        defaults_applied["scena_defaults"] = True
    if "provider_defaults" in defaults_registry:
        defaults_applied["provider_defaults"] = True
    
    return AssemblyLoweringBundle(
        name=assembly_ir.name,
        version=assembly_ir.version,
        personas=assembly_ir.personas,
        scenas=assembly_ir.scenas,
        defaults_applied=defaults_applied,
    )


# ============================================================================
# Main Lowering Entry Point
# ============================================================================

def lower_assembly(
    assembly_name: str,
    assembly_version: str,
    personas_dict: Dict[str, Dict[str, Any]],
    scenas_dict: Dict[str, Dict[str, Any]],
    defaults_registry: Optional[Dict[str, Any]] = None,
) -> AssemblyLoweringBundle:
    """
    Main entry point: Lower Assembly → AssemblyLoweringBundle (deterministic).
    
    Full lowering pipeline:
    1. Resolve persona inheritance (detect circular, merge metadata)
    2. Normalize scenas (validate references, attach metadata)
    3. Inject defaults (from registry, for minor chord support)
    4. Return deterministic AssemblyLoweringBundle
    
    Args:
        assembly_name: Assembly name (e.g., "Main")
        assembly_version: Assembly version (e.g., "1.0")
        personas_dict: {persona_name: {extends, metadata, ...}}
        scenas_dict: {scena_name: {name, version, stages, personas_used, ...}}
        defaults_registry: Optional registry of defaults to inject
    
    Returns:
        AssemblyLoweringBundle (deterministic, can be serialized/hashed)
    
    Raises:
        PersonaResolutionError: If persona inheritance is invalid
        ScenaNormalizationError: If scena references are invalid
    """
    # Step 1: Resolve personas
    personas_ir = resolve_personas(personas_dict)
    
    # Step 2: Normalize scenas
    scenas_ir = normalize_scenas(scenas_dict, personas_ir)
    
    # Step 3: Create AssemblyLoweringBundle
    assembly_ir = AssemblyLoweringBundle(
        name=assembly_name,
        version=assembly_version,
        personas=personas_ir,
        scenas=scenas_ir,
    )
    
    # Step 4: Inject defaults (optional, for minor chord / org policies)
    assembly_ir = inject_defaults(assembly_ir, defaults_registry)
    
    return assembly_ir
