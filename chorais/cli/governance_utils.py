"""
Governance utilities for CLI — summary, defaults, and inspection.

Provides governance posture inspection, default profile loading, and metadata analysis.
"""

from __future__ import annotations

import json
from typing import Any, Optional
from chorais.execution.discovery import RuntimeRegistryHubBuilder


class GovernanceInspector:
    """Inspector for governance posture and metadata."""
    
    def __init__(self):
        """Initialize inspector."""
        self._hub = None
    
    def load_hub(self) -> None:
        """Load runtime hub with all registries."""
        if not self._hub:
            builder = RuntimeRegistryHubBuilder()
            # Add workspace assets if available
            try:
                from pathlib import Path
                builder.with_workspace_overlays(
                    workspace_roots=[str(Path.cwd())],
                    load_provider_adapters=False,
                )
            except Exception:
                # Workspace loading is optional
                pass
            
            self._hub = builder.build()
    
    def get_governance_summary(self) -> dict[str, Any]:
        """
        Get current governance posture summary.
        
        Returns:
            Governance summary with active settings and policies
        """
        self.load_hub()
        
        summary = {
            "active_posture": "default",
            "policies": [],
            "provenance_chain": [],
            "metadata": {},
        }
        
        # Extract from hub governance metadata if available
        if self._hub:
            if hasattr(self._hub, 'governance_metadata'):
                summary["metadata"] = dict(self._hub.governance_metadata)
            if hasattr(self._hub, 'governance_diagnostics'):
                summary["diagnostics"] = self._hub.governance_diagnostics
        
        return summary
    
    def get_governance_defaults(self) -> dict[str, Any]:
        """
        Get default governance profiles.
        
        Returns:
            Default profiles and their configurations
        """
        self.load_hub()
        
        defaults = {
            "default_profile": "workspace_default",
            "stdlib_profiles": [],
            "workspace_profiles": [],
            "plugin_profiles": [],
            "registry_defaults": {},
        }
        
        # Try to extract defaults from various registries
        if self._hub:
            # Check for governance registry if available
            try:
                governors_reg = self._hub.get_registry("governors")
                if hasattr(governors_reg, 'iter_entries'):
                    for entry in governors_reg.iter_entries():
                        defaults["stdlib_profiles"].append({
                            "name": getattr(entry, 'name', 'unknown'),
                            "metadata": getattr(entry, 'metadata_extensions', {}),
                        })
            except (KeyError, AttributeError):
                pass
            
            # Extract from governance metadata
            if hasattr(self._hub, 'governance_metadata'):
                defaults["registry_defaults"] = {
                    k: v for k, v in self._hub.governance_metadata.items()
                    if 'default' in str(k).lower()
                }
        
        return defaults
    
    def get_governance_profile(self, path: str) -> dict[str, Any]:
        """
        Load and inspect governance profile from file.
        
        Args:
            path: Path to governance profile (YAML/JSON)
            
        Returns:
            Parsed governance profile with metadata
        """
        import yaml
        from pathlib import Path
        
        profile_path = Path(path)
        
        if not profile_path.exists():
            return {
                "error": f"Governance profile not found: {path}",
                "status": "not_found",
            }
        
        try:
            # Try YAML first
            with open(profile_path, 'r') as f:
                content = f.read()
            
            if profile_path.suffix in {'.yaml', '.yml'}:
                profile = yaml.safe_load(content)
            else:
                # Try JSON
                profile = json.loads(content)
            
            if not isinstance(profile, dict):
                return {
                    "error": "Profile must be a dictionary",
                    "status": "invalid",
                }
            
            return {
                "status": "loaded",
                "path": str(profile_path),
                "profile": profile,
                "keys": list(profile.keys()),
                "governance_posture": profile.get("posture", "unknown"),
            }
        except Exception as exc:
            return {
                "error": str(exc),
                "status": "error",
                "path": str(profile_path),
            }
    
    def validate_governance_metadata(self, metadata: dict[str, Any]) -> tuple[bool, list[str]]:
        """
        Validate governance metadata structure.
        
        Args:
            metadata: Governance metadata dictionary
            
        Returns:
            (is_valid, list_of_errors)
        """
        errors = []
        
        # Check required fields
        required_fields = ["posture"]
        for field in required_fields:
            if field not in metadata:
                errors.append(f"Missing required field: {field}")
        
        # Validate posture value
        valid_postures = {"default", "protected", "restricted", "audit", "untrusted"}
        posture = metadata.get("posture", "unknown")
        if posture not in valid_postures:
            errors.append(f"Invalid posture '{posture}'. Must be one of: {', '.join(valid_postures)}")
        
        # Check metadata extensions if present
        if "metadata" in metadata and not isinstance(metadata["metadata"], dict):
            errors.append("metadata field must be a dictionary")
        
        # Check provenance chain if present
        if "provenance_chain" in metadata and not isinstance(metadata["provenance_chain"], list):
            errors.append("provenance_chain field must be a list")
        
        return len(errors) == 0, errors


class GovernanceDefaults:
    """Governance defaults from registry."""
    
    STDLIB_DEFAULTS = {
        "posture": "protected",
        "immutable": True,
        "requires_governance_contract": True,
    }
    
    WORKSPACE_DEFAULTS = {
        "posture": "default",
        "immutable": False,
        "requires_governance_contract": False,
    }
    
    PLUGIN_DEFAULTS = {
        "posture": "trusted",
        "immutable": False,
        "requires_governance_contract": False,
    }
    
    DEFAULTS_NAMESPACE_DEFAULTS = {
        "posture": "default",
        "immutable": False,
        "requires_governance_contract": False,
    }
    
    @classmethod
    def get_defaults(cls) -> dict[str, Any]:
        """Get all default governance settings."""
        return {
            "stdlib": cls.STDLIB_DEFAULTS,
            "workspace": cls.WORKSPACE_DEFAULTS,
            "plugins": cls.PLUGIN_DEFAULTS,
            "defaults": cls.DEFAULTS_NAMESPACE_DEFAULTS,
            "active_profile": "workspace_default",
        }
    
    @classmethod
    def get_posture_for_namespace(cls, namespace: str) -> str:
        """Get default posture for a namespace."""
        defaults = {
            "stdlib": "protected",
            "workspace": "default",
            "plugins": "trusted",
            "defaults": "default",
        }
        return defaults.get(namespace, "default")
