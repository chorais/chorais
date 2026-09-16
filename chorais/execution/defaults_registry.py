"""
Registry type for defaults.

Provides registry entries for default profiles loaded from chorais.yaml.
Defaults are loaded before workspace but after stdlib, with governance
posture "default" and immutability enforced by governance rules.
"""

from __future__ import annotations

from typing import Any, Optional
from dataclasses import dataclass


@dataclass
class DefaultsRegistryEntry:
    """Registry entry for a default profile."""
    
    key: str
    category: str  # "governance", "scena", "chorus", "memory", "cluster", "assembly"
    namespace: str = "defaults"
    type_name: str = "default_profile"
    version: str = "1.0.0"
    metadata: dict[str, Any] = None
    governance_posture: str = "default"
    provenance_hash: str = "defaults:system"
    
    def __post_init__(self):
        """Initialize with defaults."""
        if self.metadata is None:
            self.metadata = {}
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for serialization."""
        return {
            "key": self.key,
            "category": self.category,
            "namespace": self.namespace,
            "type_name": self.type_name,
            "version": self.version,
            "metadata": self.metadata,
            "governance_posture": self.governance_posture,
            "provenance_hash": self.provenance_hash,
        }


class DefaultsRegistryLoader:
    """Loader for defaults registry from configuration."""
    
    def __init__(self):
        """Initialize defaults registry loader."""
        self._entries: list[DefaultsRegistryEntry] = []
    
    def load_from_config(self, config_data: dict[str, Any]) -> None:
        """
        Load defaults from chorais.yaml configuration.
        
        Args:
            config_data: Full configuration dictionary
        """
        self._entries = []
        defaults_section = config_data.get("defaults", {})
        
        # Create registry entries for each default category
        categories = ["governance", "scena", "chorus", "memory", "cluster", "assembly"]
        
        for category in categories:
            if category in defaults_section:
                entry = DefaultsRegistryEntry(
                    key=f"defaults::{category}",
                    category=category,
                    namespace="defaults",
                    type_name=f"default_{category}",
                    version="1.0.0",
                    metadata={
                        "source": "chorais.yaml",
                        "category": category,
                        "loaded": True,
                    },
                    governance_posture="default",
                    provenance_hash="defaults:system",
                )
                self._entries.append(entry)
    
    def get_entries(self) -> list[DefaultsRegistryEntry]:
        """Get all loaded defaults entries."""
        return list(self._entries)
    
    def get_entry(self, key: str) -> Optional[DefaultsRegistryEntry]:
        """Get specific defaults entry by key."""
        for entry in self._entries:
            if entry.key == key:
                return entry
        return None
    
    def get_entries_by_category(self, category: str) -> list[DefaultsRegistryEntry]:
        """Get defaults entries by category."""
        return [e for e in self._entries if e.category == category]
    
    def to_dict(self) -> dict[str, list[dict[str, Any]]]:
        """
        Convert all entries to deterministic dictionary.
        
        Returns:
            Dictionary with sorted entries
        """
        entries_by_category = {}
        for entry in self._entries:
            category = entry.category
            if category not in entries_by_category:
                entries_by_category[category] = []
            entries_by_category[category].append(entry.to_dict())
        
        # Sort entries within each category by key
        for category in entries_by_category:
            entries_by_category[category].sort(key=lambda e: e["key"])
        
        return {"defaults": entries_by_category}


class DefaultsRegistryValidator:
    """Validator for defaults registry consistency."""
    
    @staticmethod
    def validate_defaults(defaults_entries: list[DefaultsRegistryEntry]) -> tuple[bool, list[str]]:
        """
        Validate defaults registry entries.
        
        Args:
            defaults_entries: Entries to validate
            
        Returns:
            (is_valid, list_of_errors)
        """
        errors = []
        seen_keys = set()
        
        for entry in defaults_entries:
            # Check for duplicates
            if entry.key in seen_keys:
                errors.append(f"Duplicate defaults entry: {entry.key}")
            seen_keys.add(entry.key)
            
            # Verify governance posture
            valid_postures = {"default", "protected", "restricted", "audit", "untrusted"}
            if entry.governance_posture not in valid_postures:
                errors.append(
                    f"Invalid governance posture for {entry.key}: "
                    f"{entry.governance_posture} (must be one of {valid_postures})"
                )
            
            # Verify namespace is "defaults"
            if entry.namespace != "defaults":
                errors.append(f"Defaults entry {entry.key} has wrong namespace: {entry.namespace}")
            
            # Verify provenance
            if not entry.provenance_hash:
                errors.append(f"Defaults entry {entry.key} missing provenance_hash")
        
        return len(errors) == 0, errors
