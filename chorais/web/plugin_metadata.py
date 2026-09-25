"""Plugin metadata schema and validation (CEIT-2.8.4.6)."""

from dataclasses import dataclass, asdict
from typing import List, Dict, Optional, Any
from enum import Enum
import yaml
from pathlib import Path


class PluginRole(str, Enum):
    """Plugin roles (subset of RBAC roles)."""
    VIEWER = "viewer"
    OPERATOR = "operator"
    ADMIN = "admin"


@dataclass(frozen=True)
class PluginPage:
    """Plugin page definition."""
    id: str
    title: str
    component: str  # e.g., "pages/MyPage.svelte"
    route: str      # e.g., "/plugins/my_plugin"
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class PluginPanel:
    """Plugin panel definition."""
    id: str
    title: str
    component: str  # e.g., "panels/MyPanel.svelte"
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class PluginWidget:
    """Plugin widget definition."""
    id: str
    title: str
    component: str  # e.g., "widgets/MyWidget.svelte"
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class PluginUISchema:
    """Plugin UI schema."""
    pages: List[PluginPage]
    panels: List[PluginPanel]
    widgets: List[PluginWidget]
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'pages': [p.to_dict() for p in self.pages],
            'panels': [p.to_dict() for p in self.panels],
            'widgets': [w.to_dict() for w in self.widgets],
        }


@dataclass(frozen=True)
class PluginLiveConfig:
    """Plugin live data configuration."""
    channels: List[str]  # e.g., ["plugin:my_plugin:events"]
    
    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class PluginMetadata:
    """Complete plugin metadata."""
    name: str
    version: str
    description: str
    roles: List[str]  # Allowed roles: ["viewer", "operator", "admin"]
    ui: PluginUISchema
    live: PluginLiveConfig
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            'name': self.name,
            'version': self.version,
            'description': self.description,
            'roles': self.roles,
            'ui': self.ui.to_dict(),
            'live': self.live.to_dict(),
        }


class PluginMetadataError(Exception):
    """Plugin metadata validation error."""
    pass


def validate_plugin_yaml(yaml_data: Dict[str, Any]) -> PluginMetadata:
    """Validate and parse plugin.yaml.
    
    Args:
        yaml_data: Parsed YAML data
        
    Returns:
        PluginMetadata object
        
    Raises:
        PluginMetadataError: If validation fails
    """
    # Required fields
    required = ['name', 'version', 'description', 'roles', 'ui', 'live']
    for field in required:
        if field not in yaml_data:
            raise PluginMetadataError(f"Missing required field: {field}")
    
    # Validate roles
    valid_roles = {'viewer', 'operator', 'admin'}
    roles = yaml_data.get('roles', [])
    if not isinstance(roles, list):
        raise PluginMetadataError("'roles' must be a list")
    for role in roles:
        if role not in valid_roles:
            raise PluginMetadataError(f"Invalid role: {role}")
    
    # Parse UI schema
    ui_data = yaml_data.get('ui', {})
    if not isinstance(ui_data, dict):
        raise PluginMetadataError("'ui' must be an object")
    try:
        pages = [
            PluginPage(
                id=p['id'],
                title=p['title'],
                component=p['component'],
                route=p['route'],
            )
            for p in ui_data.get('pages', [])
        ]
        panels = [
            PluginPanel(
                id=p['id'],
                title=p['title'],
                component=p['component'],
            )
            for p in ui_data.get('panels', [])
        ]
        widgets = [
            PluginWidget(
                id=w['id'],
                title=w['title'],
                component=w['component'],
            )
            for w in ui_data.get('widgets', [])
        ]
        
        ui_schema = PluginUISchema(
            pages=pages,
            panels=panels,
            widgets=widgets,
        )
    except (KeyError, TypeError) as e:
        raise PluginMetadataError(f"Invalid UI schema: {e}")
    
    # Parse live config
    live_data = yaml_data.get('live', {})
    if not isinstance(live_data, dict):
        raise PluginMetadataError("'live' must be an object")
    try:
        channels = live_data.get('channels', [])
        if not isinstance(channels, list):
            raise PluginMetadataError("'live.channels' must be a list")
        
        live_config = PluginLiveConfig(channels=channels)
    except (KeyError, TypeError) as e:
        raise PluginMetadataError(f"Invalid live config: {e}")
    
    return PluginMetadata(
        name=yaml_data['name'],
        version=yaml_data['version'],
        description=yaml_data['description'],
        roles=roles,
        ui=ui_schema,
        live=live_config,
    )


def load_plugin_metadata(plugin_root: Path) -> Optional[PluginMetadata]:
    """Load plugin metadata from plugin.yaml.
    
    Args:
        plugin_root: Root directory of plugin
        
    Returns:
        PluginMetadata or None if not found
        
    Raises:
        PluginMetadataError: If validation fails
    """
    yaml_path = plugin_root / 'plugin.yaml'
    if not yaml_path.exists():
        return None
    
    try:
        with open(yaml_path, 'r') as f:
            yaml_data = yaml.safe_load(f)
        
        if not yaml_data:
            raise PluginMetadataError("plugin.yaml is empty")
        
        return validate_plugin_yaml(yaml_data)
    except yaml.YAMLError as e:
        raise PluginMetadataError(f"Failed to parse plugin.yaml: {e}")


def load_all_plugins(plugins_root: Path) -> Dict[str, PluginMetadata]:
    """Load metadata for all plugins.
    
    Args:
        plugins_root: Root directory containing all plugins
        
    Returns:
        Dict mapping plugin names to metadata
    """
    plugins = {}
    
    if not plugins_root.exists():
        return plugins
    
    for plugin_dir in plugins_root.iterdir():
        if not plugin_dir.is_dir():
            continue
        
        try:
            metadata = load_plugin_metadata(plugin_dir)
            if metadata:
                plugins[metadata.name] = metadata
        except PluginMetadataError as e:
            # Log error but continue
            import logging
            logging.error(f"Failed to load plugin {plugin_dir.name}: {e}")
    
    return plugins
