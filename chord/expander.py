"""
Minor→Full Chord expansion system.

Expands minimal chord definitions into complete, valid chord specifications using
deterministic defaults. Supports persona-only, cluster-only, and assembly-only
minor chord definitions.
"""

from __future__ import annotations

import json
from typing import Any, Optional
from chord.defaults import get_defaults, DefaultProfiles


class MinorChordExpander:
    """Expands minor chord definitions to full chord using deterministic defaults."""
    
    def __init__(self):
        """Initialize expander with default profiles."""
        self._defaults = get_defaults()
    
    def expand(
        self,
        minor_chord: dict[str, Any],
        apply_governance: bool = True,
    ) -> dict[str, Any]:
        """
        Expand minor chord to full chord with defaults.
        
        Args:
            minor_chord: Minor chord definition (may be missing sections)
            apply_governance: Apply governance posture to expanded sections
            
        Returns:
            Expanded full chord definition
        """
        expanded = dict(minor_chord)
        
        # Ensure top-level structure
        if "metadata" not in expanded:
            # SF-11 (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6, RECLASSIFIED):
            # generated-expansion content metadata, not canonical registry
            # identity.
            expanded["metadata"] = {"version": "1.0.0", "posture": "default"}
        
        # Expand scena if missing or incomplete
        if "scena" not in expanded:
            expanded["scena"] = self._defaults.get_scena_default()
        else:
            # Merge user scena with defaults if incomplete
            user_scena = expanded["scena"]
            if isinstance(user_scena, str):
                # If scena is just a name, create full structure
                expanded["scena"] = self._create_named_scena(user_scena)
            elif isinstance(user_scena, dict):
                # Merge with defaults if missing required fields
                default_scena = self._defaults.get_scena_default()
                # Preserve user values but fill in missing fields from defaults
                for key, value in default_scena.items():
                    if key not in user_scena:
                        user_scena[key] = value
                    elif isinstance(value, dict) and isinstance(user_scena.get(key), dict):
                        # Merge nested dicts (e.g., metadata)
                        merged = dict(value)
                        merged.update(user_scena[key])
                        user_scena[key] = merged
                expanded["scena"] = user_scena
        
        # Expand chorus if missing or incomplete
        if "chorus" not in expanded:
            expanded["chorus"] = self._defaults.get_chorus_default()
        else:
            # Merge user chorus with defaults if incomplete
            user_chorus = expanded["chorus"]
            if isinstance(user_chorus, str):
                # If chorus is just a name, create full structure
                expanded["chorus"] = self._create_named_chorus(user_chorus)
            elif isinstance(user_chorus, dict):
                # Merge with defaults if missing required fields
                default_chorus = self._defaults.get_chorus_default()
                for key, value in default_chorus.items():
                    if key not in user_chorus:
                        user_chorus[key] = value
                    elif isinstance(value, dict) and isinstance(user_chorus.get(key), dict):
                        # Merge nested dicts
                        merged = dict(value)
                        merged.update(user_chorus[key])
                        user_chorus[key] = merged
                expanded["chorus"] = user_chorus
        
        # Expand governance if missing
        if "governance" not in expanded:
            expanded["governance"] = self._defaults.get_governance_default()
        
        # Expand memory if missing
        if "memory" not in expanded:
            expanded["memory"] = self._defaults.get_memory_default()
        
        # Expand cluster if missing (optional)
        if "cluster" not in expanded:
            expanded["cluster"] = self._defaults.get_cluster_default()
        
        # Expand assembly if missing (optional)
        if "assembly" not in expanded:
            expanded["assembly"] = self._defaults.get_assembly_default()
        
        # Apply governance to expanded sections if requested
        if apply_governance:
            self._apply_governance(expanded)
        
        return expanded
    
    def expand_to_json(
        self,
        minor_chord: dict[str, Any],
        apply_governance: bool = True,
        pretty: bool = True,
    ) -> str:
        """
        Expand minor chord and return as deterministic JSON.
        
        Args:
            minor_chord: Minor chord definition
            apply_governance: Apply governance posture
            pretty: Pretty-print with indentation
            
        Returns:
            JSON string with sorted keys
        """
        expanded = self.expand(minor_chord, apply_governance=apply_governance)
        if pretty:
            return json.dumps(expanded, sort_keys=True, indent=2)
        else:
            return json.dumps(expanded, sort_keys=True)
    
    def _create_named_scena(self, name: str) -> dict[str, Any]:
        """Create scena structure with given name."""
        scena = self._defaults.get_scena_default()
        scena["name"] = name
        return scena
    
    def _create_named_chorus(self, name: str) -> dict[str, Any]:
        """Create chorus structure with given name."""
        chorus = self._defaults.get_chorus_default()
        chorus["name"] = name
        return chorus
    
    def _apply_governance(self, expanded_chord: dict[str, Any]) -> None:
        """
        Apply governance posture to expanded sections.
        
        Args:
            expanded_chord: Expanded chord to modify in-place
        """
        # Ensure governance structure
        if "governance" not in expanded_chord:
            expanded_chord["governance"] = {}
        
        governance = expanded_chord["governance"]
        
        # Apply default posture if missing
        if "posture" not in governance:
            governance["posture"] = DefaultProfiles.get_governance_posture("workspace")
        
        # Get the posture to apply
        posture = governance.get("posture", "default")
        
        # Apply to scena if missing
        if "scena" in expanded_chord:
            scena = expanded_chord["scena"]
            if "metadata" not in scena:
                scena["metadata"] = {}
            if "posture" not in scena.get("metadata", {}):
                scena["metadata"]["posture"] = posture
        
        # Apply to chorus if missing
        if "chorus" in expanded_chord:
            chorus = expanded_chord["chorus"]
            if "metadata" not in chorus:
                chorus["metadata"] = {}
            if "posture" not in chorus.get("metadata", {}):
                chorus["metadata"]["posture"] = posture
    
    def validate_expanded_chord(self, expanded_chord: dict[str, Any]) -> tuple[bool, list[str]]:
        """
        Validate expanded chord structure.
        
        Args:
            expanded_chord: Expanded chord to validate
            
        Returns:
            (is_valid, list_of_errors)
        """
        errors = []
        
        # Check required top-level fields
        required_fields = ["metadata", "scena", "governance"]
        for field in required_fields:
            if field not in expanded_chord:
                errors.append(f"Missing required field: {field}")
        
        # Validate scena structure
        if "scena" in expanded_chord:
            scena = expanded_chord["scena"]
            if not isinstance(scena, dict):
                errors.append("scena must be a dictionary")
            else:
                if "name" not in scena:
                    errors.append("scena must have 'name' field")
                if "metadata" not in scena:
                    errors.append("scena must have 'metadata' field")
                if "input" not in scena:
                    errors.append("scena must have 'input' field")
                if "output" not in scena:
                    errors.append("scena must have 'output' field")
        
        # Validate chorus structure
        if "chorus" in expanded_chord:
            chorus = expanded_chord["chorus"]
            if not isinstance(chorus, dict):
                errors.append("chorus must be a dictionary")
            else:
                if "name" not in chorus:
                    errors.append("chorus must have 'name' field")
                if "metadata" not in chorus:
                    errors.append("chorus must have 'metadata' field")
        
        # Validate governance structure
        if "governance" in expanded_chord:
            governance = expanded_chord["governance"]
            if not isinstance(governance, dict):
                errors.append("governance must be a dictionary")
            else:
                if "posture" not in governance:
                    errors.append("governance must have 'posture' field")
        
        return len(errors) == 0, errors


class MinorChordParser:
    """Parse minor chord from YAML/JSON files."""
    
    @staticmethod
    def parse_file(path: str | Path) -> dict[str, Any]:
        """
        Parse minor chord from file.
        
        Args:
            path: Path to chord file (YAML or JSON)
            
        Returns:
            Parsed chord dictionary
            
        Raises:
            FileNotFoundError: If file not found
            ValueError: If file format is invalid
        """
        from pathlib import Path
        import yaml
        
        path = Path(path)
        
        if not path.exists():
            raise FileNotFoundError(f"Chord file not found: {path}")
        
        content = path.read_text()
        
        # Try YAML first (works for JSON too)
        try:
            if path.suffix in {".yaml", ".yml"}:
                return yaml.safe_load(content) or {}
            else:
                # Try JSON
                return json.loads(content)
        except Exception as exc:
            raise ValueError(f"Failed to parse chord file {path}: {exc}")
