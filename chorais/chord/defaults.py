"""
Default profile system for Minor→Full Chord expansion.

Provides deterministic default scena, chorus, governance, memory, and cluster/assembly
profiles for expanding minor chord definitions into full chord specifications.
"""

from __future__ import annotations

import json
from typing import Any, Optional
from pathlib import Path


class DefaultProfiles:
    """Default profiles for minor chord expansion."""
    
    # Default governance posture for different namespace types
    GOVERNANCE_DEFAULTS = {
        "stdlib": "protected",      # Read-only, requires governance contract
        "workspace": "default",     # Normal governance, mutable
        "plugins": "trusted",       # Assumed trustworthy
        "defaults": "default",      # Default namespace itself
    }
    
    # Default scena structure
    DEFAULT_SCENA = {
        "name": "default_scena",
        "metadata": {
            "version": "1.0.0",
            "posture": "default",
        },
        "input": {
            "type": "object",
            "properties": {},
        },
        "stages": [],
        "output": {
            "type": "object",
            "properties": {},
        },
    }
    
    # Default chorus structure
    DEFAULT_CHORUS = {
        "name": "default_chorus",
        "metadata": {
            "version": "1.0.0",
            "posture": "default",
        },
        "personas": [],
        "routing": {
            "strategy": "sequential",
        },
    }
    
    # Default memory providers
    DEFAULT_MEMORY_PROVIDERS = {
        "stdlib": {
            "type": "ephemeral",
            "scope": "process",
        },
        "workspace": {
            "type": "ephemeral",
            "scope": "process",
        },
    }
    
    # Default cluster/assembly scaffolding
    DEFAULT_CLUSTER_SCAFFOLD = {
        "name": "default_cluster",
        "metadata": {
            "version": "1.0.0",
            "mode": "embedded",
        },
        "nodes": [],
        "connectivity": {
            "mesh_enabled": False,
        },
    }
    
    # Default assembly structure
    DEFAULT_ASSEMBLY_SCAFFOLD = {
        "name": "default_assembly",
        "metadata": {
            "version": "1.0.0",
        },
        "components": [],
        "orchestration": {
            "strategy": "sequential",
        },
    }
    
    @classmethod
    def get_default_scena(cls, name: str = "default_scena") -> dict[str, Any]:
        """
        Get default scena profile with customizable name.
        
        Args:
            name: Scena name
            
        Returns:
            Default scena structure
        """
        scena = dict(cls.DEFAULT_SCENA)
        scena["name"] = name
        return scena
    
    @classmethod
    def get_default_chorus(cls, name: str = "default_chorus") -> dict[str, Any]:
        """
        Get default chorus profile with customizable name.
        
        Args:
            name: Chorus name
            
        Returns:
            Default chorus structure
        """
        chorus = dict(cls.DEFAULT_CHORUS)
        chorus["name"] = name
        return chorus
    
    @classmethod
    def get_default_governance(cls) -> dict[str, Any]:
        """
        Get default governance profile.
        
        Returns:
            Governance posture dictionary
        """
        return {
            "posture": cls.GOVERNANCE_DEFAULTS["workspace"],
            "immutable": False,
            "requires_governance_contract": False,
        }
    
    @classmethod
    def get_default_memory(cls) -> dict[str, Any]:
        """Get default memory provider configuration."""
        return dict(cls.DEFAULT_MEMORY_PROVIDERS)
    
    @classmethod
    def get_default_cluster(cls, name: str = "default_cluster") -> dict[str, Any]:
        """Get default cluster scaffold."""
        cluster = dict(cls.DEFAULT_CLUSTER_SCAFFOLD)
        cluster["name"] = name
        return cluster
    
    @classmethod
    def get_default_assembly(cls, name: str = "default_assembly") -> dict[str, Any]:
        """Get default assembly scaffold."""
        assembly = dict(cls.DEFAULT_ASSEMBLY_SCAFFOLD)
        assembly["name"] = name
        return assembly
    
    @classmethod
    def get_governance_posture(cls, namespace: str) -> str:
        """
        Get default governance posture for a namespace.
        
        Args:
            namespace: Namespace type (stdlib, workspace, plugins, defaults)
            
        Returns:
            Governance posture for that namespace
        """
        return cls.GOVERNANCE_DEFAULTS.get(namespace, "default")


class DefaultsRegistry:
    """Registry for loaded default profiles from chorais.yaml."""
    
    def __init__(self):
        """Initialize empty defaults registry."""
        self._defaults: dict[str, Any] = {}
        self._loaded = False
    
    def load_from_config(self, config_data: dict[str, Any]) -> None:
        """
        Load defaults from chorais.yaml configuration.
        
        Args:
            config_data: Full configuration dictionary
        """
        defaults_section = config_data.get("defaults", {})
        self._defaults = {
            "governance": defaults_section.get("governance", DefaultProfiles.get_default_governance()),
            "scena": defaults_section.get("scena", DefaultProfiles.get_default_scena()),
            "chorus": defaults_section.get("chorus", DefaultProfiles.get_default_chorus()),
            "memory": defaults_section.get("memory", DefaultProfiles.get_default_memory()),
            "cluster": defaults_section.get("cluster", DefaultProfiles.get_default_cluster()),
            "assembly": defaults_section.get("assembly", DefaultProfiles.get_default_assembly()),
        }
        self._loaded = True
    
    def get_governance_default(self) -> dict[str, Any]:
        """Get governance default."""
        if not self._loaded:
            return DefaultProfiles.get_default_governance()
        return dict(self._defaults.get("governance", {}))
    
    def get_scena_default(self) -> dict[str, Any]:
        """Get scena default."""
        if not self._loaded:
            return DefaultProfiles.get_default_scena()
        return dict(self._defaults.get("scena", {}))
    
    def get_chorus_default(self) -> dict[str, Any]:
        """Get chorus default."""
        if not self._loaded:
            return DefaultProfiles.get_default_chorus()
        return dict(self._defaults.get("chorus", {}))
    
    def get_memory_default(self) -> dict[str, Any]:
        """Get memory providers default."""
        if not self._loaded:
            return DefaultProfiles.get_default_memory()
        return dict(self._defaults.get("memory", {}))
    
    def get_cluster_default(self) -> dict[str, Any]:
        """Get cluster scaffold default."""
        if not self._loaded:
            return DefaultProfiles.get_default_cluster()
        return dict(self._defaults.get("cluster", {}))
    
    def get_assembly_default(self) -> dict[str, Any]:
        """Get assembly scaffold default."""
        if not self._loaded:
            return DefaultProfiles.get_default_assembly()
        return dict(self._defaults.get("assembly", {}))
    
    def to_dict(self) -> dict[str, Any]:
        """
        Serialize to dictionary with deterministic ordering.
        
        Returns:
            Defaults dictionary
        """
        return {
            "governance": self.get_governance_default(),
            "scena": self.get_scena_default(),
            "chorus": self.get_chorus_default(),
            "memory": self.get_memory_default(),
            "cluster": self.get_cluster_default(),
            "assembly": self.get_assembly_default(),
        }
    
    def to_json(self, pretty: bool = True) -> str:
        """
        Serialize to JSON string with deterministic ordering.
        
        Args:
            pretty: Pretty-print with indentation
            
        Returns:
            JSON string with sorted keys
        """
        data = self.to_dict()
        if pretty:
            return json.dumps(data, sort_keys=True, indent=2)
        else:
            return json.dumps(data, sort_keys=True)


# Global singleton for default profiles
_DEFAULT_PROFILES = DefaultsRegistry()


def get_defaults() -> DefaultsRegistry:
    """Get global defaults registry singleton."""
    return _DEFAULT_PROFILES


def reset_defaults() -> None:
    """Reset defaults to factory defaults."""
    global _DEFAULT_PROFILES
    _DEFAULT_PROFILES = DefaultsRegistry()
