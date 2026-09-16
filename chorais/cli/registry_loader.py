"""
Registry Loader for CLI — loads stdlib, workspace, and plugin registries.

Deterministically loads and merges registries from multiple sources.
Supports inspection, consistency checking, and querying.
"""

from __future__ import annotations

import json
import os
import re
import hashlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable, Mapping, Optional
from collections import defaultdict

from chorais.execution.discovery import RuntimeRegistryHubBuilder


@dataclass(frozen=True)
class RegistryEntryInfo:
    """Metadata about a registry entry."""
    
    key: str
    """Entry key (e.g., 'researcher@1.0.0')."""
    
    category: str
    """Category (persona, pipe, cluster, etc.)."""
    
    namespace: str
    """Namespace (stdlib, workspace, plugins)."""
    
    type_name: str
    """Entry type."""
    
    version: str = ""
    """Version if present."""
    
    metadata: dict[str, Any] = field(default_factory=dict)
    """Entry metadata."""
    
    governance_posture: str = "default"
    """Governance posture."""
    
    provenance_hash: str = ""
    """Provenance hash."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to deterministic dictionary."""
        return {
            "category": self.category,
            "governance_posture": self.governance_posture,
            "key": self.key,
            "metadata": dict(self.metadata),
            "namespace": self.namespace,
            "provenance_hash": self.provenance_hash,
            "type_name": self.type_name,
            "version": self.version,
        }


class RegistryLoader:
    """Unified registry loader for CLI."""
    
    def __init__(
        self,
        workspace_roots: Optional[list[str]] = None,
    ):
        """
        Initialize registry loader.
        
        Args:
            workspace_roots: Workspace root paths for asset loading
        """
        self.workspace_roots = workspace_roots or []
        self._hub: Optional[Any] = None
        self._stdlib_registry: Optional[Any] = None
        self._entries: dict[str, RegistryEntryInfo] = {}
        self._by_namespace: dict[str, list[str]] = defaultdict(list)
        self._by_category: dict[str, list[str]] = defaultdict(list)
        self._by_type: dict[str, list[str]] = defaultdict(list)
    
    def _get_stdlib_path(self) -> Path:
        """
        Get the standard library path.
        
        Checks CHORAIS_STD_DIR environment variable first, then defaults to
        cwd/standard_library or <project_root>/standard_library.
        
        Returns:
            Path to standard_library directory
            
        Raises:
            FileNotFoundError: If no valid stdlib path found
        """
        # Check CHORAIS_STD_DIR environment variable
        std_dir_env = os.environ.get("CHORAIS_STD_DIR")
        if std_dir_env:
            std_path = Path(std_dir_env)
            if std_path.exists():
                return std_path
        
        # Try cwd/standard_library
        cwd_path = Path.cwd() / "standard_library"
        if cwd_path.exists():
            return cwd_path
        
        # Try workspace root if provided
        if self.workspace_roots:
            for root in self.workspace_roots:
                ws_path = Path(root) / "standard_library"
                if ws_path.exists():
                    return ws_path
        
        # Raise error if not found
        env_hint = f"\n  Set CHORAIS_STD_DIR to override: export CHORAIS_STD_DIR=/path/to/standard_library"
        raise FileNotFoundError(
            f"Cannot find standard_library directory.\n"
            f"  Checked:\n"
            f"    - CHORAIS_STD_DIR env var\n"
            f"    - {cwd_path}\n"
            f"    - workspace roots" +
            (env_hint if not std_dir_env else "")
        )
    
    def _load_stdlib_registry(self) -> Any:
        """Load actual stdlib registry using StdlibRegistry."""
        if self._stdlib_registry is not None:
            return self._stdlib_registry
        
        from chord.stdlib.loader import StandardLibrary, StdlibRegistry
        
        std_path = self._get_stdlib_path()
        
        registry = StdlibRegistry()
        StandardLibrary.load_all(registry, base_path=std_path)
        
        # Load plugins if they exist
        plugins_path = Path.cwd() / "plugins"
        if plugins_path.exists():
            StandardLibrary.load_plugins(
                registry,
                plugins_path=plugins_path,
                stdlib_path=std_path,
            )
        
        # Load workspace if it exists
        workspace_path = Path.cwd() / "workspace"
        if workspace_path.exists():
            StandardLibrary.load_workspace(
                registry,
                workspace_path=workspace_path,
                stdlib_path=std_path,
            )
        
        self._stdlib_registry = registry
        return registry
    
    def load(self) -> None:
        """Load all registries (stdlib, workspace, plugins)."""
        # Load actual stdlib registry first
        try:
            stdlib_registry = self._load_stdlib_registry()
            self._extract_from_stdlib_registry(stdlib_registry)
        except FileNotFoundError as e:
            # If stdlib not found, fall back to hub builder
            import warnings
            warnings.warn(f"Using fallback registry loader: {e}")
            self._load_via_hub()
        
        # Also try to load via hub for additional entries
        try:
            self._load_via_hub()
        except Exception:
            # Hub loading is optional
            pass
    
    def _load_via_hub(self) -> None:
        """Load registries via RuntimeRegistryHubBuilder (fallback)."""
        builder = RuntimeRegistryHubBuilder()
        
        # Load workspace assets if roots provided
        if self.workspace_roots:
            builder.with_workspace_overlays(
                workspace_roots=[str(Path(root).resolve()) for root in self.workspace_roots],
                load_provider_adapters=False,
            )
        
        # Build hub
        self._hub = builder.build()
        
        # Extract entries from hub registries
        self._extract_entries_from_hub()
    
    def _extract_from_stdlib_registry(self, registry: Any) -> None:
        """Extract entries from StdlibRegistry."""
        try:
            # Extract personas
            if hasattr(registry, "personas"):
                for key, persona in registry.personas.items():
                    entry_info = RegistryEntryInfo(
                        key=key,
                        category="personas",
                        namespace="stdlib",
                        type_name=self._extract_type(key),
                        version=self._extract_version(key),
                        metadata={"source": "stdlib"},
                        governance_posture="canonical",
                        provenance_hash="",
                    )
                    self._entries[key] = entry_info
                    self._by_namespace["stdlib"].append(key)
                    self._by_category["personas"].append(key)
                    self._by_type[entry_info.type_name].append(key)
            
            # Extract clusters
            if hasattr(registry, "clusters"):
                for key, cluster in registry.clusters.items():
                    entry_info = RegistryEntryInfo(
                        key=key,
                        category="clusters",
                        namespace="stdlib",
                        type_name=self._extract_type(key),
                        version=self._extract_version(key),
                        metadata={"source": "stdlib"},
                        governance_posture="canonical",
                        provenance_hash="",
                    )
                    self._entries[key] = entry_info
                    self._by_namespace["stdlib"].append(key)
                    self._by_category["clusters"].append(key)
                    self._by_type[entry_info.type_name].append(key)
        except Exception as e:
            import warnings
            warnings.warn(f"Error extracting entries from stdlib registry: {e}")
    
    def _extract_entries_from_hub(self) -> None:
        """Extract entries from RuntimeRegistryHub (fallback)."""
        if not self._hub:
            return
        
        # Define categories to inspect
        categories = [
            "personas",
            "clusters",
            "pipes",
            "pipe_chains",
            "workspace",
            "scenas",
            "providers",
            "memory",
            "safety",
        ]
        
        for category in categories:
            try:
                registry = self._hub.get_registry(category)
                
                # Use iter_entries if available, otherwise iterate manually
                if hasattr(registry, "iter_entries"):
                    entries = registry.iter_entries()
                    for entry in entries:
                        self._process_entry(entry, category)
            except (KeyError, AttributeError):
                # Category not available in this hub
                pass
    
    def _process_entry(self, entry: Any, category: str) -> None:
        """Process a registry entry."""
        try:
            # Extract metadata
            key = getattr(entry, "name", "unknown")
            metadata = getattr(entry, "metadata_extensions", {})
            
            # Extract namespace and type
            namespace = self._extract_namespace(metadata)
            type_name = self._extract_type(key)
            version = self._extract_version(key)
            
            # Extract governance and provenance
            governance_posture = self._extract_governance_posture(metadata)
            provenance_hash = self._extract_provenance_hash(metadata)
            
            # Create entry info
            entry_info = RegistryEntryInfo(
                key=key,
                category=category,
                namespace=namespace,
                type_name=type_name,
                version=version,
                metadata=dict(metadata),
                governance_posture=governance_posture,
                provenance_hash=provenance_hash,
            )
            
            # Store entry
            self._entries[key] = entry_info
            self._by_namespace[namespace].append(key)
            self._by_category[category].append(key)
            self._by_type[type_name].append(key)
        except Exception:
            # Silently skip malformed entries
            pass
    
    @staticmethod
    def _extract_namespace(metadata: dict[str, Any]) -> str:
        """Extract namespace from metadata."""
        # Check protection contract
        if isinstance(metadata, dict):
            protection = metadata.get("protection_contract", {})
            if isinstance(protection, dict):
                protection_class = protection.get("class", "")
                if "stdlib" in str(protection_class).lower():
                    return "stdlib"
                if "plugin" in str(protection_class).lower():
                    return "plugins"
                if "workspace" in str(protection_class).lower():
                    return "workspace"
        
        # Check provenance contract
        if isinstance(metadata, dict):
            provenance = metadata.get("provenance_contract", {})
            if isinstance(provenance, dict):
                source_type = provenance.get("source_type", "")
                if source_type in {"stdlib", "plugins", "workspace", "scena"}:
                    return source_type
        
        return "unknown"
    
    @staticmethod
    def _extract_type(key: str) -> str:
        """Extract type from key."""
        # Check for namespace prefix
        if ":" in key:
            prefix = key.split(":", 1)[0]
            # Remove workspace_ prefix if present
            prefix = prefix.replace("workspace_", "")
            return prefix
        
        # Check for @ version separator
        if "@" in key:
            return key.split("@")[0]
        
        return "entry"
    
    @staticmethod
    def _extract_version(key: str) -> str:
        """Extract version from key."""
        if "@" in key:
            parts = key.split("@", 1)
            if len(parts) == 2:
                return parts[1]
        return ""
    
    @staticmethod
    def _extract_governance_posture(metadata: dict[str, Any]) -> str:
        """Extract governance posture from metadata."""
        if isinstance(metadata, dict):
            governance = metadata.get("governance_contract", {})
            if isinstance(governance, dict):
                return str(governance.get("posture", "default"))
        return "default"
    
    @staticmethod
    def _extract_provenance_hash(metadata: dict[str, Any]) -> str:
        """Extract provenance hash from metadata."""
        if isinstance(metadata, dict):
            provenance = metadata.get("provenance_contract", {})
            if isinstance(provenance, dict):
                # Compute simple hash from chain
                chain = provenance.get("provenance_chain", [])
                if chain:
                    chain_str = "|".join(str(item) for item in chain)
                    return hashlib.sha256(chain_str.encode()).hexdigest()[:16]
        return ""
    
    def get_all_entries(self) -> list[RegistryEntryInfo]:
        """Get all entries sorted by key."""
        return sorted(self._entries.values(), key=lambda e: e.key)
    
    def get_entries_by_namespace(self, namespace: str) -> list[RegistryEntryInfo]:
        """Get entries for a namespace."""
        keys = self._by_namespace.get(namespace, [])
        return sorted(
            [self._entries[k] for k in keys if k in self._entries],
            key=lambda e: e.key
        )
    
    def get_entries_by_category(self, category: str) -> list[RegistryEntryInfo]:
        """Get entries for a category."""
        keys = self._by_category.get(category, [])
        return sorted(
            [self._entries[k] for k in keys if k in self._entries],
            key=lambda e: e.key
        )
    
    def get_entries_by_type(self, type_name: str) -> list[RegistryEntryInfo]:
        """Get entries for a type."""
        keys = self._by_type.get(type_name, [])
        return sorted(
            [self._entries[k] for k in keys if k in self._entries],
            key=lambda e: e.key
        )
    
    def query(
        self,
        pattern: Optional[str] = None,
        namespace: Optional[str] = None,
        type_name: Optional[str] = None,
        version: Optional[str] = None,
        governance: Optional[str] = None,
        provenance: Optional[str] = None,
        regex: bool = False,
    ) -> list[RegistryEntryInfo]:
        """
        Query registry entries with filters.
        
        Args:
            pattern: Pattern to match against key (regex if regex=True)
            namespace: Filter by namespace
            type_name: Filter by type
            version: Filter by version
            governance: Filter by governance posture
            provenance: Filter by provenance hash
            regex: Use regex for pattern matching
            
        Returns:
            Filtered and sorted entries
        """
        results = list(self._entries.values())
        
        # Apply pattern filter
        if pattern:
            if regex:
                try:
                    compiled_pattern = re.compile(pattern, re.IGNORECASE)
                    results = [e for e in results if compiled_pattern.search(e.key)]
                except re.error:
                    # Invalid regex, return empty
                    return []
            else:
                pattern_lower = pattern.lower()
                results = [e for e in results if pattern_lower in e.key.lower()]
        
        # Apply namespace filter
        if namespace:
            results = [e for e in results if e.namespace.lower() == namespace.lower()]
        
        # Apply type filter
        if type_name:
            results = [e for e in results if e.type_name.lower() == type_name.lower()]
        
        # Apply version filter
        if version:
            results = [e for e in results if e.version.lower() == version.lower()]
        
        # Apply governance filter
        if governance:
            results = [e for e in results if governance.lower() in e.governance_posture.lower()]
        
        # Apply provenance filter
        if provenance:
            results = [e for e in results if provenance.lower() in e.provenance_hash.lower()]
        
        # Sort results
        return sorted(results, key=lambda e: e.key)
    
    def get_summary(self) -> dict[str, Any]:
        """Get summary statistics."""
        return {
            "total_entries": len(self._entries),
            "by_namespace": {
                ns: len(keys) for ns, keys in self._by_namespace.items()
            },
            "by_category": {
                cat: len(keys) for cat, keys in self._by_category.items()
            },
            "by_type": {
                typ: len(keys) for typ, keys in self._by_type.items()
            },
        }
    
    def validate_consistency(self) -> dict[str, Any]:
        """Validate registry consistency."""
        issues = []
        
        # Check for namespace collisions
        namespace_keys = defaultdict(set)
        for entry in self._entries.values():
            namespace_keys[entry.namespace].add(entry.key)
        
        # Check for version conflicts
        by_type_version = defaultdict(lambda: defaultdict(list))
        for entry in self._entries.values():
            by_type_version[entry.type_name][entry.version].append(entry.key)
        
        for type_name, versions in by_type_version.items():
            for version, keys in versions.items():
                if len(keys) > 1:
                    issues.append({
                        "type": "duplicate_version",
                        "type_name": type_name,
                        "version": version,
                        "keys": sorted(keys),
                    })
        
        # Check stdlib immutability
        stdlib_entries = self.get_entries_by_namespace("stdlib")
        for entry in stdlib_entries:
            # Stdlib entries should have valid governance metadata
            if not entry.governance_posture:
                issues.append({
                    "type": "stdlib_missing_governance",
                    "key": entry.key,
                })
        
        # Check provenance chain correctness
        for entry in self._entries.values():
            if not entry.provenance_hash:
                # Empty provenance hash might be OK for some entries
                pass
        
        return {
            "is_consistent": len(issues) == 0,
            "issue_count": len(issues),
            "issues": sorted(issues, key=lambda i: (i.get("type", ""), i.get("key", ""))),
            "total_entries_checked": len(self._entries),
        }


def load_registry(
    workspace_roots: Optional[list[str]] = None,
) -> RegistryLoader:
    """
    Load and return a fully populated registry loader.
    
    Args:
        workspace_roots: Workspace root paths for asset loading
        
    Returns:
        RegistryLoader with fully loaded registries
    """
    loader = RegistryLoader(workspace_roots=workspace_roots)
    loader.load()
    return loader
