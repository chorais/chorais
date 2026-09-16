"""Pydantic schemas for plugin configuration (CEIT-2.8.4.6/7)."""

from pydantic import BaseModel, Field, field_validator
from typing import List, Optional, Dict, Any
from enum import Enum
import re
import warnings


class ComponentType(str, Enum):
    """Component type enum."""
    PAGE = "pages"
    PANEL = "panels"
    WIDGET = "widgets"


class RoleType(str, Enum):
    """Role type enum."""
    VIEWER = "viewer"
    OPERATOR = "operator"
    ADMIN = "admin"


class UILayoutConfig(BaseModel):
    """UI layout configuration."""
    sidebar: bool = Field(default=True, description="Show sidebar")
    header: bool = Field(default=True, description="Show header")


class UIComponent(BaseModel):
    """UI component definition."""
    id: str = Field(..., description="Component ID (identifier)")
    title: str = Field(..., description="Component title")
    component: str = Field(..., description="Component file path (must start with pages/panels/widgets/ and end with .svelte)")
    route: Optional[str] = Field(None, description="Route path (for pages)")
    deprecated: bool = Field(default=False, description="Mark component as deprecated")
    deprecation_message: Optional[str] = Field(None, description="Deprecation message if deprecated=true")

    @field_validator('id')
    def validate_id(cls, v):
        """Validate ID is valid identifier."""
        if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', v):
            raise ValueError("ID must be valid identifier (alphanumeric + underscore)")
        return v

    @field_validator('component')
    def validate_component(cls, v):
        """Validate component path."""
        valid_starts = ('pages/', 'panels/', 'widgets/')
        if not any(v.startswith(start) for start in valid_starts):
            raise ValueError(f"Component must start with {valid_starts}")
        if not v.endswith('.svelte'):
            raise ValueError("Component must end with .svelte")
        return v

    @field_validator('deprecation_message')
    def validate_deprecation(cls, v, info):
        """Validate deprecation message only when deprecated."""
        deprecated = info.data.get('deprecated', False)
        if deprecated and not v:
            raise ValueError("deprecation_message required when deprecated=true")
        return v


class UISection(BaseModel):
    """UI section with components."""
    layout: Optional[UILayoutConfig] = Field(default=None, description="Layout configuration")
    pages: Optional[List[UIComponent]] = Field(default_factory=list)
    panels: Optional[List[UIComponent]] = Field(default_factory=list)
    widgets: Optional[List[UIComponent]] = Field(default_factory=list)

    @field_validator('pages', 'panels', 'widgets', mode='before')
    def ensure_list(cls, v):
        """Ensure empty list if None."""
        return v or []

    def get_deprecated_components(self) -> List[UIComponent]:
        """Get all deprecated components."""
        deprecated = []
        for comp_list in [self.pages, self.panels, self.widgets]:
            deprecated.extend([c for c in comp_list if c.deprecated])
        return deprecated


class LiveChannel(BaseModel):
    """Live channel definition."""
    channels: List[str] = Field(default_factory=list, description="List of plugin channels in format plugin:<name>:<type>")

    @field_validator('channels')
    def validate_channels(cls, v):
        """Validate channel format."""
        if not v:
            raise ValueError("channels must not be empty")
        for channel in v:
            if not isinstance(channel, str):
                raise ValueError("Each channel must be string")
            if not channel.startswith('plugin:'):
                raise ValueError(f"Channel must start with 'plugin:': {channel}")
        return v


class PluginManifest(BaseModel):
    """Plugin manifest (plugin.yaml)."""
    schema: Optional[str] = Field(None, description="JSON Schema URI for validation")
    name: str = Field(..., description="Plugin name (identifier)")
    version: str = Field(..., description="Plugin version (semver X.Y.Z)")
    description: str = Field(..., description="Plugin description")
    roles: List[str] = Field(default_factory=list, description="Allowed roles: viewer, operator, admin")
    ui: UISection = Field(default_factory=UISection, description="UI components")
    live: Optional[LiveChannel] = Field(default=None, description="Live channels")
    deprecated: bool = Field(default=False, description="Mark plugin as deprecated")
    deprecation_message: Optional[str] = Field(None, description="Deprecation message")

    @field_validator('name')
    def validate_name(cls, v):
        """Validate plugin name is valid identifier."""
        if not re.match(r'^[a-z_][a-z0-9_]*$', v):
            raise ValueError("Plugin name must be valid identifier (lowercase + underscore)")
        return v

    @field_validator('version')
    def validate_version(cls, v):
        """Validate version is semantic versioning (X.Y.Z or X.Y.Z-alpha.1+build)."""
        # More comprehensive semver validation
        semver_pattern = r'^\d+\.\d+\.\d+(?:-[a-zA-Z0-9.-]+)?(?:\+[a-zA-Z0-9.-]+)?$'
        if not re.match(semver_pattern, v):
            raise ValueError("Version must be valid semver format: X.Y.Z[-pre][+build]")
        return v

    @field_validator('roles')
    def validate_roles(cls, v):
        """Validate roles are valid."""
        valid_roles = {RoleType.VIEWER.value, RoleType.OPERATOR.value, RoleType.ADMIN.value}
        for role in v:
            if role.lower() not in valid_roles:
                raise ValueError(f"Invalid role: {role}. Must be one of {valid_roles}")
        return v

    @field_validator('description')
    def validate_description(cls, v):
        """Validate description is non-empty string."""
        if not isinstance(v, str) or not v.strip():
            raise ValueError("Description must be non-empty string")
        return v

    @field_validator('deprecation_message')
    def validate_deprecation(cls, v, info):
        """Validate deprecation message only when deprecated."""
        deprecated = info.data.get('deprecated', False)
        if deprecated and not v:
            raise ValueError("deprecation_message required when deprecated=true")
        return v

    def check_deprecations(self) -> List[str]:
        """Check for deprecations and return warnings."""
        warnings_list = []
        
        if self.deprecated:
            warnings_list.append(f"DEPRECATION: Plugin {self.name} is deprecated. {self.deprecation_message}")
        
        deprecated_ui = self.ui.get_deprecated_components()
        for comp in deprecated_ui:
            warnings_list.append(f"DEPRECATION: Component {comp.id} is deprecated. {comp.deprecation_message}")
        
        return warnings_list


class PluginMetadata(BaseModel):
    """Plugin metadata response (filtered, serialized)."""
    name: str
    version: str
    description: str
    roles: List[str]
    ui: Dict[str, Any]  # Can contain layout + pages/panels/widgets
    live: Optional[Dict[str, List[str]]]

    @classmethod
    def from_manifest(cls, manifest: PluginManifest) -> 'PluginMetadata':
        """Convert manifest to metadata (for serialization)."""
        ui_dict = {
            'pages': [c.model_dump() for c in manifest.ui.pages],
            'panels': [c.model_dump() for c in manifest.ui.panels],
            'widgets': [c.model_dump() for c in manifest.ui.widgets],
        }
        
        if manifest.ui.layout:
            ui_dict['layout'] = manifest.ui.layout.model_dump()
        
        return cls(
            name=manifest.name,
            version=manifest.version,
            description=manifest.description,
            roles=manifest.roles,
            ui=ui_dict,
            live={
                'channels': manifest.live.channels
            } if manifest.live else None,
        )


class PluginMetadataResponse(BaseModel):
    """API response for plugin metadata."""
    plugins: List[PluginMetadata] = Field(default_factory=list)


class RateLimitInfo(BaseModel):
    """Rate limit information."""
    limit: int = Field(..., description="Request limit")
    remaining: int = Field(..., description="Remaining requests")
    reset_after: int = Field(..., description="Seconds until limit resets")
    limit_type: Optional[str] = Field(None, description="Type of limit: ip, session, user, plugin, websocket")


class ErrorResponse(BaseModel):
    """Error response."""
    error: str = Field(..., description="Error code")
    message: Optional[str] = Field(None, description="Error message")
    retry_after: Optional[int] = Field(None, description="Retry after seconds (for rate limit)")
    details: Optional[Dict[str, Any]] = None
