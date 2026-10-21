"""
Scena and Persona IR Builders for CEIT‑2.8.1.

Converts chord file IR to scena and persona IR for execution.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping, Optional

from chord.ir.types import ChordFileIR, ScenaIR, PersonaIR


@dataclass(frozen=True, slots=True)
class ScenaExecutionContext:
    """Context for scena execution."""
    
    scena_ir: ScenaIR
    """Scena IR to execute."""
    
    file_ir: ChordFileIR
    """Complete file IR for reference."""
    
    orchestration_config: Mapping[str, Any]
    """Orchestration configuration."""
    
    observability_config: Mapping[str, Any]
    """Observability configuration."""

    canonical_scena: Any | None = None
    """L2 canonical artefact (ECOS-A WU-6 S7 bypass removal).

    Built through the single authoritative chain
    (``chord.bootstrap.chord_to_scena.canonical_scena_from_file_ir``) so the
    execution context consumes the contract chain instead of stopping at L1.
    ``None`` when the chain could not canonicalise the scena; the failure is
    recorded in ``canonical_scena_error`` rather than swallowed.
    """

    canonical_scena_error: str | None = None
    """Reason ``canonical_scena`` is absent (chain failure evidence)."""


@dataclass(frozen=True, slots=True)
class PersonaExecutionContext:
    """Context for persona execution."""
    
    persona_ir: PersonaIR
    """Persona IR to execute."""
    
    file_ir: ChordFileIR
    """Complete file IR for reference."""
    
    operator_config: Mapping[str, Any]
    """Operator configuration."""
    
    observability_config: Mapping[str, Any]
    """Observability configuration."""


class ScenaBuilder:
    """Builder for ScenaExecutionContext."""
    
    def build_context(
        self,
        file_ir: ChordFileIR,
        scena_key: str,
        orchestration_config: Optional[Mapping[str, Any]] = None,
        observability_config: Optional[Mapping[str, Any]] = None,
    ) -> ScenaExecutionContext:
        """
        Build scena execution context.
        
        Args:
            file_ir: Complete file IR
            scena_key: Key of scena to execute (e.g., "HostA@1.0")
            orchestration_config: Optional orchestration configuration
            observability_config: Optional observability configuration
            
        Returns:
            Scena execution context
            
        Raises:
            KeyError: If scena_key not found in file IR
        """
        if scena_key not in file_ir.scenas:
            raise KeyError(f"Scena not found: {scena_key}")
        
        scena_ir = file_ir.scenas[scena_key]
        
        # WU-6 (S7): derive the L2 canonical artefact through the single
        # authoritative chain so the context no longer bypasses
        # ast→validated→expanded→canonical. Best-effort: a chain failure is
        # recorded as explicit evidence (``canonical_scena_error``) instead of
        # failing context construction — the routing surface is advisory and
        # the execution spine (run_chord_source) re-derives the chain and
        # surfaces the same failure class at its own step.
        canonical_scena: Any | None = None
        canonical_scena_error: str | None = None
        try:
            from chord.bootstrap.chord_to_scena import canonical_scena_from_file_ir

            canonical_scena = canonical_scena_from_file_ir(file_ir, scena_ir)
        except Exception as exc:
            canonical_scena_error = f"{type(exc).__name__}: {exc}"
        
        return ScenaExecutionContext(
            scena_ir=scena_ir,
            file_ir=file_ir,
            orchestration_config=orchestration_config or {},
            observability_config=observability_config or {
                "determinism": True,
                "replay": True,
                "governance": True,
                "provenance": True,
                "registry": True,
                "routing": True,
            },
            canonical_scena=canonical_scena,
            canonical_scena_error=canonical_scena_error,
        )
    
    def extract_scena_metadata(
        self,
        context: ScenaExecutionContext,
    ) -> Mapping[str, Any]:
        """
        Extract scena metadata for routing.
        
        Args:
            context: Scena execution context
            
        Returns:
            Metadata dictionary
        """
        scena_ir = context.scena_ir
        
        metadata = {
            "scena_name": getattr(scena_ir, "name", "unknown"),
            "scena_version": getattr(scena_ir, "version", "unknown"),
            "has_resources": hasattr(scena_ir, "resources") and scena_ir.resources is not None,
            "has_registry": hasattr(scena_ir, "registry") and scena_ir.registry is not None,
            "has_governance": hasattr(scena_ir, "governance") and scena_ir.governance is not None,
            "observability_enabled": context.observability_config,
        }
        
        # Extract resource categories if present
        if hasattr(scena_ir, "resources") and scena_ir.resources:
            metadata["resource_categories"] = list(
                scena_ir.resources.keys()
                if isinstance(scena_ir.resources, dict)
                else []
            )
        
        # Extract registry entries if present
        if hasattr(scena_ir, "registry") and scena_ir.registry:
            if hasattr(scena_ir.registry, "entries"):
                metadata["registry_entries"] = list(
                    scena_ir.registry.entries.keys()
                    if isinstance(scena_ir.registry.entries, dict)
                    else []
                )
        
        return metadata


class PersonaBuilder:
    """Builder for PersonaExecutionContext."""
    
    def build_context(
        self,
        file_ir: ChordFileIR,
        persona_key: str,
        operator_config: Optional[Mapping[str, Any]] = None,
        observability_config: Optional[Mapping[str, Any]] = None,
    ) -> PersonaExecutionContext:
        """
        Build persona execution context.
        
        Args:
            file_ir: Complete file IR
            persona_key: Key of persona to execute (e.g., "Agent@1.0")
            operator_config: Optional operator configuration
            observability_config: Optional observability configuration
            
        Returns:
            Persona execution context
            
        Raises:
            KeyError: If persona_key not found in file IR
        """
        if persona_key not in file_ir.personas:
            raise KeyError(f"Persona not found: {persona_key}")
        
        persona_ir = file_ir.personas[persona_key]
        
        return PersonaExecutionContext(
            persona_ir=persona_ir,
            file_ir=file_ir,
            operator_config=operator_config or {},
            observability_config=observability_config or {
                "determinism": True,
                "replay": True,
                "governance": True,
                "provenance": True,
                "registry": True,
                "routing": True,
            },
        )
    
    def extract_persona_metadata(
        self,
        context: PersonaExecutionContext,
    ) -> Mapping[str, Any]:
        """
        Extract persona metadata for routing.
        
        Args:
            context: Persona execution context
            
        Returns:
            Metadata dictionary
        """
        persona_ir = context.persona_ir
        
        metadata = {
            "persona_name": getattr(persona_ir, "name", "unknown"),
            "persona_version": getattr(persona_ir, "version", "unknown"),
            "has_cognition": hasattr(persona_ir, "cognition") and persona_ir.cognition is not None,
            "has_config": hasattr(persona_ir, "config") and persona_ir.config is not None,
            "observability_enabled": context.observability_config,
        }
        
        # Extract capability profile if present
        if hasattr(persona_ir, "capabilities"):
            metadata["capabilities"] = list(
                persona_ir.capabilities
                if isinstance(persona_ir.capabilities, (list, set))
                else []
            )
        
        # Extract config keys if present
        if hasattr(persona_ir, "config") and persona_ir.config:
            metadata["config_keys"] = list(
                persona_ir.config.keys()
                if isinstance(persona_ir.config, dict)
                else []
            )
        
        return metadata
    
    def get_default_persona(
        self,
        file_ir: ChordFileIR,
    ) -> Optional[str]:
        """
        Get the default persona key (first persona if available).
        
        Args:
            file_ir: Complete file IR
            
        Returns:
            Persona key or None if no personas defined
        """
        if file_ir.personas:
            return next(iter(file_ir.personas.keys()))
        return None
