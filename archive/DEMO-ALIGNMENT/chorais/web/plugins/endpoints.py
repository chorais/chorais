"""FastAPI endpoints for plugin system (CEIT-2.8.4.6/7)."""

from fastapi import APIRouter, Request, HTTPException, Depends
from typing import List, Dict, Any, Optional

from chorais.web.plugins.metadata import get_plugin_service
from chorais.web.plugins.schema import PluginMetadata, PluginMetadataResponse
from chorais.web.auth.rbac import get_user_roles
from chorais.web.security.audit import get_audit_logger

router = APIRouter(prefix="/api/runtime", tags=["plugins"])
audit_logger = get_audit_logger()


async def get_user_roles_from_request(request: Request) -> List[str]:
    """Extract user roles from request.
    
    Depends on auth middleware to set request.state.user_roles
    """
    if hasattr(request.state, 'user_roles'):
        return request.state.user_roles
    return []


async def check_plugin_access(
    request: Request,
    plugin_name: str,
    user_roles: List[str]
) -> Optional[str]:
    """Check if user has access to plugin. Returns error message or None if allowed."""
    service = get_plugin_service()
    success, manifest, error = service.load_plugin(plugin_name)
    
    if not success:
        return error or "Plugin not found"
    
    # Check RBAC
    accessible = service.filter_by_roles([manifest], user_roles)
    if not accessible:
        return "Access denied to plugin"
    
    return None


@router.get(
    "/plugins",
    response_model=PluginMetadataResponse,
    summary="Get available plugins",
    description="Returns list of plugins accessible to user based on RBAC roles",
)
async def get_plugins(
    request: Request,
    user_roles: List[str] = Depends(get_user_roles_from_request),
) -> PluginMetadataResponse:
    """Get list of available plugins filtered by user roles.
    
    Args:
        request: HTTP request
        user_roles: User's RBAC roles (from dependency)
        
    Returns:
        PluginMetadataResponse with list of accessible plugins
        
    Raises:
        HTTPException: If plugin loading fails
    """
    try:
        # Get plugin service
        service = get_plugin_service()

        # Load all plugins
        manifests, errors = service.load_all_plugins()

        # Log any errors
        for error_dict in errors:
            audit_logger.plugin_load_error(
                plugin_name=error_dict.get('plugin_name'),
                error_code=error_dict.get('code'),
                error_message=error_dict.get('message'),
            )

        # Filter by user roles
        accessible = service.filter_by_roles(manifests, user_roles)

        # Convert to metadata for serialization
        plugins = [
            PluginMetadata.from_manifest(manifest)
            for manifest in accessible
        ]

        # Log access (success for accessible plugins)
        user_id = getattr(request.state, 'user_id', None)
        session_id = getattr(request.state, 'session_id', None)
        client_ip = request.client.host if request.client else "unknown"
        user_agent = request.headers.get("user-agent")

        audit_logger.plugin_access(
            user_id=user_id,
            session_id=session_id,
            ip_address=client_ip,
            user_agent=user_agent,
            plugin_name="*",  # Wildcard for list endpoint
            component="metadata",
            success=True,
        )

        return PluginMetadataResponse(plugins=plugins)

    except Exception as e:
        # Log error
        user_id = getattr(request.state, 'user_id', None)
        session_id = getattr(request.state, 'session_id', None)
        client_ip = request.client.host if request.client else "unknown"

        audit_logger.session_event(
            event_type="plugin_error",
            user_id=user_id,
            session_id=session_id,
            ip_address=client_ip,
            user_agent=request.headers.get("user-agent"),
            details={"error": str(e)},
        )

        raise HTTPException(
            status_code=500,
            detail="Failed to load plugin metadata"
        )


@router.get(
    "/plugins/{plugin_name}",
    response_model=PluginMetadata,
    summary="Get plugin metadata",
    description="Returns metadata for specific plugin if user has access",
)
async def get_plugin(
    request: Request,
    plugin_name: str,
    user_roles: List[str] = Depends(get_user_roles_from_request),
) -> PluginMetadata:
    """Get metadata for specific plugin.
    
    Args:
        request: HTTP request
        plugin_name: Name of plugin
        user_roles: User's RBAC roles (from dependency)
        
    Returns:
        PluginMetadata for requested plugin
        
    Raises:
        HTTPException: If plugin not found or access denied
    """
    # Get plugin service
    service = get_plugin_service()

    # Load plugin
    success, manifest, error = service.load_plugin(plugin_name)
    if not success:
        # Log access denial
        user_id = getattr(request.state, 'user_id', None)
        session_id = getattr(request.state, 'session_id', None)
        client_ip = request.client.host if request.client else "unknown"

        audit_logger.plugin_access(
            user_id=user_id,
            session_id=session_id,
            ip_address=client_ip,
            user_agent=request.headers.get("user-agent"),
            plugin_name=plugin_name,
            component="metadata",
            success=False,
            details={"error": error},
        )

        raise HTTPException(
            status_code=404,
            detail=f"Plugin not found: {plugin_name}"
        )

    # Check RBAC
    accessible = service.filter_by_roles([manifest], user_roles)
    if not accessible:
        # Log RBAC denial
        user_id = getattr(request.state, 'user_id', None)
        session_id = getattr(request.state, 'session_id', None)
        client_ip = request.client.host if request.client else "unknown"

        audit_logger.plugin_access(
            user_id=user_id,
            session_id=session_id,
            ip_address=client_ip,
            user_agent=request.headers.get("user-agent"),
            plugin_name=plugin_name,
            component="metadata",
            success=False,
            details={"reason": "rbac_denied"},
        )

        raise HTTPException(
            status_code=403,
            detail="Access denied to plugin"
        )

    # Log success
    user_id = getattr(request.state, 'user_id', None)
    session_id = getattr(request.state, 'session_id', None)
    client_ip = request.client.host if request.client else "unknown"

    audit_logger.plugin_access(
        user_id=user_id,
        session_id=session_id,
        ip_address=client_ip,
        user_agent=request.headers.get("user-agent"),
        plugin_name=plugin_name,
        component="metadata",
        success=True,
    )

    return PluginMetadata.from_manifest(manifest)


@router.get(
    "/plugins/{plugin_name}/ui",
    summary="Get plugin UI configuration",
    description="Returns UI components (pages, panels, widgets) for specific plugin",
)
async def get_plugin_ui(
    request: Request,
    plugin_name: str,
    user_roles: List[str] = Depends(get_user_roles_from_request),
) -> Dict[str, Any]:
    """Get UI configuration for specific plugin.
    
    Args:
        request: HTTP request
        plugin_name: Name of plugin
        user_roles: User's RBAC roles (from dependency)
        
    Returns:
        Dict with pages, panels, widgets, and layout
        
    Raises:
        HTTPException: If plugin not found or access denied
    """
    service = get_plugin_service()
    
    # Load plugin
    success, manifest, error = service.load_plugin(plugin_name)
    if not success:
        user_id = getattr(request.state, 'user_id', None)
        audit_logger.plugin_access(
            user_id=user_id,
            session_id=getattr(request.state, 'session_id', None),
            ip_address=request.client.host if request.client else "unknown",
            user_agent=request.headers.get("user-agent"),
            plugin_name=plugin_name,
            component="ui",
            success=False,
            details={"error": error},
        )
        raise HTTPException(status_code=404, detail="Plugin not found")
    
    # Check RBAC
    if not service.filter_by_roles([manifest], user_roles):
        user_id = getattr(request.state, 'user_id', None)
        audit_logger.plugin_access(
            user_id=user_id,
            session_id=getattr(request.state, 'session_id', None),
            ip_address=request.client.host if request.client else "unknown",
            user_agent=request.headers.get("user-agent"),
            plugin_name=plugin_name,
            component="ui",
            success=False,
            details={"reason": "rbac_denied"},
        )
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Build UI response
    ui_response = {
        'pages': [c.model_dump() for c in manifest.ui.pages],
        'panels': [c.model_dump() for c in manifest.ui.panels],
        'widgets': [c.model_dump() for c in manifest.ui.widgets],
    }
    
    if manifest.ui.layout:
        ui_response['layout'] = manifest.ui.layout.model_dump()
    
    # Audit log success
    user_id = getattr(request.state, 'user_id', None)
    audit_logger.plugin_access(
        user_id=user_id,
        session_id=getattr(request.state, 'session_id', None),
        ip_address=request.client.host if request.client else "unknown",
        user_agent=request.headers.get("user-agent"),
        plugin_name=plugin_name,
        component="ui",
        success=True,
    )
    
    return ui_response


@router.get(
    "/plugins/{plugin_name}/live",
    summary="Get plugin live channels",
    description="Returns live channel configuration for specific plugin",
)
async def get_plugin_live_channels(
    request: Request,
    plugin_name: str,
    user_roles: List[str] = Depends(get_user_roles_from_request),
) -> Dict[str, Any]:
    """Get live channel configuration for specific plugin.
    
    Args:
        request: HTTP request
        plugin_name: Name of plugin
        user_roles: User's RBAC roles (from dependency)
        
    Returns:
        Dict with channels list
        
    Raises:
        HTTPException: If plugin not found or access denied
    """
    service = get_plugin_service()
    
    # Load plugin
    success, manifest, error = service.load_plugin(plugin_name)
    if not success:
        user_id = getattr(request.state, 'user_id', None)
        audit_logger.plugin_access(
            user_id=user_id,
            session_id=getattr(request.state, 'session_id', None),
            ip_address=request.client.host if request.client else "unknown",
            user_agent=request.headers.get("user-agent"),
            plugin_name=plugin_name,
            component="live",
            success=False,
            details={"error": error},
        )
        raise HTTPException(status_code=404, detail="Plugin not found")
    
    # Check RBAC
    if not service.filter_by_roles([manifest], user_roles):
        user_id = getattr(request.state, 'user_id', None)
        audit_logger.plugin_access(
            user_id=user_id,
            session_id=getattr(request.state, 'session_id', None),
            ip_address=request.client.host if request.client else "unknown",
            user_agent=request.headers.get("user-agent"),
            plugin_name=plugin_name,
            component="live",
            success=False,
            details={"reason": "rbac_denied"},
        )
        raise HTTPException(status_code=403, detail="Access denied")
    
    # Return live channels
    live_response = {
        'channels': manifest.live.channels if manifest.live else []
    }
    
    # Audit log success
    user_id = getattr(request.state, 'user_id', None)
    audit_logger.plugin_access(
        user_id=user_id,
        session_id=getattr(request.state, 'session_id', None),
        ip_address=request.client.host if request.client else "unknown",
        user_agent=request.headers.get("user-agent"),
        plugin_name=plugin_name,
        component="live",
        success=True,
    )
    
    return live_response
