"""Default profile system for Minor→Full Chord expansion.

Provides deterministic default scena, chorus, governance, memory, and cluster/assembly
profiles for expanding minor chord definitions into full chord specifications.

Defaults are loaded from a 2-tier hierarchy:
1. User home defaults (~/.chorais/config.yaml) - lowest priority
2. Project defaults (./chorais.yaml in CWD) - highest priority

Project defaults override user defaults, allowing per-project customization.
"""

from __future__ import annotations

import json
from typing import Any, Optional
from pathlib import Path

try:
    import yaml
    HAS_YAML = True
except ImportError:
    HAS_YAML = False


class DefaultProfiles:
    """Default profiles for minor chord expansion."""
    
    # Default governance posture for different namespace types
    GOVERNANCE_DEFAULTS = {
        "stdlib": "protected",      # Read-only, requires governance contract
        "workspace": "default",     # Normal governance, mutable
        "plugins": "trusted",       # Assumed trustworthy
        "defaults": "default",      # Default namespace itself
    }
    
    # SF-11 (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6, RECLASSIFIED): the
    # "version": "1.0.0" literals stamped into the default scena/chorus/
    # cluster/assembly scaffolds below are content metadata for generated
    # expansion artifacts — they do not participate in canonical registry
    # identity formation (generated-content metadata).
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


# AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-SUBSYSTEM-INTEGRATION-COMMISSION-01
# (DM-M1): closed field set for defaults.providers.llm[<provider>] entries.
# A literal `key` secret is rejected loudly; only `key_env` (an environment
# variable REFERENCE) may be declared. Unknown or malformed fields are loud
# errors (DP-9..DP-11) — malformed defaults refuse, they are never ignored.
_LLM_PROVIDER_PERMITTED_FIELDS = frozenset(
    {"allowed_models", "max_tokens", "num_ctx", "key_env"}
)
_LLM_PROVIDER_FORBIDDEN_FIELDS = frozenset({"key"})


def _validate_llm_provider_defaults(providers: Any, source: str) -> None:
    """Validate the defaults.providers.llm block (closed field set, loud).

    Args:
        providers: The defaults.providers mapping from a config source.
        source: Human-readable config source for error attribution.

    Raises:
        ValueError: On any schema violation (DP-11 loud-failure discipline;
            malformed defaults are never silently ignored).
    """
    if not isinstance(providers, dict):
        raise ValueError(
            f"defaults.providers in {source} must be a mapping, "
            f"got {type(providers).__name__}"
        )
    llm = providers.get("llm", {})
    if llm is None:
        llm = {}
    if not isinstance(llm, dict):
        raise ValueError(
            f"defaults.providers.llm in {source} must be a mapping of "
            f"provider-name -> defaults (DP-5 mapping-keyed form), "
            f"got {type(llm).__name__}"
        )
    for provider_name, entry in llm.items():
        if not isinstance(provider_name, str) or not provider_name.strip():
            raise ValueError(
                f"defaults.providers.llm provider name in {source} must be a "
                f"non-empty string, got {provider_name!r}"
            )
        if not isinstance(entry, dict):
            raise ValueError(
                f"defaults.providers.llm[{provider_name!r}] in {source} must be "
                f"a mapping, got {type(entry).__name__}"
            )
        forbidden = _LLM_PROVIDER_FORBIDDEN_FIELDS & set(entry)
        if forbidden:
            raise ValueError(
                f"defaults.providers.llm[{provider_name!r}] in {source} contains "
                f"forbidden field(s) {sorted(forbidden)}: literal secret material "
                f"is not permitted in defaults — declare an environment variable "
                f"reference via 'key_env' instead (DP-10)"
            )
        unknown = set(entry) - _LLM_PROVIDER_PERMITTED_FIELDS
        if unknown:
            raise ValueError(
                f"defaults.providers.llm[{provider_name!r}] in {source} contains "
                f"unknown field(s) {sorted(unknown)} — the closed permitted field "
                f"set is {sorted(_LLM_PROVIDER_PERMITTED_FIELDS)} (DP-11)"
            )
        allowed_models = entry.get("allowed_models")
        if allowed_models is not None:
            if (
                not isinstance(allowed_models, list)
                or not allowed_models
                or not all(
                    isinstance(m, str) and m.strip() for m in allowed_models
                )
            ):
                raise ValueError(
                    f"defaults.providers.llm[{provider_name!r}].allowed_models in "
                    f"{source} must be a non-empty list of non-empty strings"
                )
        for field_name in ("max_tokens", "num_ctx"):
            value = entry.get(field_name)
            if value is None:
                continue
            if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
                raise ValueError(
                    f"defaults.providers.llm[{provider_name!r}].{field_name} in "
                    f"{source} must be a positive integer, got {value!r} "
                    f"(the transport budget is never silently defaulted)"
                )
        key_env = entry.get("key_env")
        if key_env is not None and (
            not isinstance(key_env, str) or not key_env.strip()
        ):
            raise ValueError(
                f"defaults.providers.llm[{provider_name!r}].key_env in {source} "
                f"must be a non-empty environment variable name"
            )


class DefaultsRegistry:
    """Registry for loaded default profiles from chorais.yaml and ~/.chorais/config.yaml.
    
    Supports 2-tier configuration hierarchy:
    1. User defaults from ~/.chorais/config.yaml (if exists)
    2. Project defaults from ./chorais.yaml (overrides user defaults)
    """
    
    def __init__(self):
        """Initialize empty defaults registry."""
        self._defaults: dict[str, Any] = {}
        self._loaded = False
        self._user_config_path: Optional[Path] = None
        self._project_config_path: Optional[Path] = None
    
    @staticmethod
    def _merge_dicts(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
        """
        Recursively merge override dict into base dict.
        Override values take precedence.
        
        Args:
            base: Base dictionary
            override: Override dictionary
            
        Returns:
            Merged dictionary
        """
        result = dict(base)
        for key, value in override.items():
            if key in result and isinstance(result[key], dict) and isinstance(value, dict):
                result[key] = DefaultsRegistry._merge_dicts(result[key], value)
            else:
                result[key] = value
        return result
    
    def _load_yaml_config(self, config_path: Path) -> dict[str, Any]:
        """
        Load YAML configuration file.
        
        Args:
            config_path: Path to YAML config file
            
        Returns:
            Configuration dictionary, or {} if not found or error
            
        Raises:
            RuntimeError: If YAML parsing fails and PyYAML available
        """
        if not config_path.exists():
            return {}
        
        if not HAS_YAML:
            raise RuntimeError(
                f"Cannot load {config_path}: PyYAML not installed. "
                f"Install with: pip install pyyaml"
            )
        
        try:
            with open(config_path, "r") as f:
                content = yaml.safe_load(f)
                return content if isinstance(content, dict) else {}
        except yaml.YAMLError as e:
            raise RuntimeError(
                f"Malformed YAML in {config_path}: {e}"
            )
        except Exception as e:
            raise RuntimeError(
                f"Error reading {config_path}: {e}"
            )
    
    def load_from_files(self, project_config_path: Optional[Path] = None) -> None:
        """
        Load defaults from 2-tier configuration hierarchy.
        
        1. Load user defaults from ~/.chorais/config.yaml (if exists)
        2. Load project defaults from project_config_path (if exists)
        3. Merge: project defaults override user defaults
        
        Args:
            project_config_path: Path to project chorais.yaml (defaults to cwd)
        """
        if project_config_path is None:
            project_config_path = Path.cwd() / "chorais.yaml"
        
        # Load user defaults from ~/.chorais/config.yaml
        user_config_path = Path.home() / ".chorais" / "config.yaml"
        user_config = {}
        if user_config_path.exists():
            user_config = self._load_yaml_config(user_config_path)
            self._user_config_path = user_config_path
        
        # Load project defaults from chorais.yaml
        project_config = {}
        if project_config_path.exists():
            project_config = self._load_yaml_config(project_config_path)
            self._project_config_path = project_config_path
        
        # Merge: project overrides user
        merged_config = self._merge_dicts(user_config, project_config)
        
        # Extract defaults section and apply to registry
        defaults_section = merged_config.get("defaults", {})
        providers_section = defaults_section.get("providers", {})
        if providers_section:
            _validate_llm_provider_defaults(
                providers_section,
                f"{user_config_path} / {project_config_path}",
            )
        self._defaults = {
            "governance": defaults_section.get("governance", DefaultProfiles.get_default_governance()),
            "scena": defaults_section.get("scena", DefaultProfiles.get_default_scena()),
            "chorus": defaults_section.get("chorus", DefaultProfiles.get_default_chorus()),
            "memory": defaults_section.get("memory", DefaultProfiles.get_default_memory()),
            "cluster": defaults_section.get("cluster", DefaultProfiles.get_default_cluster()),
            "assembly": defaults_section.get("assembly", DefaultProfiles.get_default_assembly()),
            "persona": defaults_section.get("persona", {}),
            "providers": providers_section,
        }
        self._loaded = True
    
    def load_from_config(self, config_data: dict[str, Any]) -> None:
        """
        Load defaults from a configuration dictionary (for backward compatibility).
        
        Args:
            config_data: Full configuration dictionary
        """
        defaults_section = config_data.get("defaults", {})
        providers_section = defaults_section.get("providers", {})
        if providers_section:
            _validate_llm_provider_defaults(providers_section, "config dictionary")
        self._defaults = {
            "governance": defaults_section.get("governance", DefaultProfiles.get_default_governance()),
            "scena": defaults_section.get("scena", DefaultProfiles.get_default_scena()),
            "chorus": defaults_section.get("chorus", DefaultProfiles.get_default_chorus()),
            "memory": defaults_section.get("memory", DefaultProfiles.get_default_memory()),
            "cluster": defaults_section.get("cluster", DefaultProfiles.get_default_cluster()),
            "assembly": defaults_section.get("assembly", DefaultProfiles.get_default_assembly()),
            "persona": defaults_section.get("persona", {}),
            "providers": providers_section,
        }
        self._loaded = True
    
    def get_persona_metadata_defaults(self) -> dict[str, Any]:
        """
        Get persona metadata defaults (H.2 integration).
        
        Returns:
            Persona metadata defaults from registry, or {} if not set
        """
        if not self._loaded:
            return {}
        return dict(self._defaults.get("persona", {}).get("metadata", {}))
    
    def get_llm_provider_defaults(self) -> dict[str, Any]:
        """
        Get LLM provider defaults (mapping-keyed by provider name).

        AUTHORITY-CHORAIS-MVP-ER-01-DEFAULTS-SUBSYSTEM-INTEGRATION-COMMISSION-01
        (DM-M1). Each entry is a closed-field-set mapping validated at load
        time (permitted fields: allowed_models, max_tokens, num_ctx, key_env).

        Returns:
            defaults.providers.llm mapping (possibly {}), or {} if not loaded
        """
        if not self._loaded:
            return {}
        providers = self._defaults.get("providers", {})
        llm = providers.get("llm", {}) if isinstance(providers, dict) else {}
        return {str(k): dict(v) for k, v in llm.items()} if isinstance(llm, dict) else {}
    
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
    
    def get_config_sources(self) -> dict[str, Optional[Path]]:
        """
        Get paths to configuration files that were loaded.
        
        Returns:
            Dictionary with 'user_config' and 'project_config' paths (or None if not loaded)
        """
        return {
            "user_config": self._user_config_path,
            "project_config": self._project_config_path,
        }
    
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
            "persona": self._defaults.get("persona", {}),
            "providers": self._defaults.get("providers", {}),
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


def load_defaults(project_config_path: Optional[Path] = None) -> None:
    """
    Load defaults from 2-tier hierarchy into the global registry.
    
    Args:
        project_config_path: Path to project chorais.yaml (defaults to cwd)
    """
    global _DEFAULT_PROFILES
    _DEFAULT_PROFILES.load_from_files(project_config_path)


def reset_defaults() -> None:
    """Reset defaults to factory defaults."""
    global _DEFAULT_PROFILES
    _DEFAULT_PROFILES = DefaultsRegistry()


# Auto-load defaults on module import (from 2-tier hierarchy)
try:
    _DEFAULT_PROFILES.load_from_files()
except Exception:
    # If YAML loading fails and PyYAML not installed, that's OK
    # Registry will return built-in defaults
    pass
