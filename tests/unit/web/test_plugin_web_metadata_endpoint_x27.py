"""
Tests for plugin metadata endpoint (CEIT-2.8.4.6)

Modernized in Batch L: ``/api/runtime/plugins`` now requires an authenticated
session with ``plugins.read`` (401 when unauthenticated), so endpoint tests
run against the real app with a logged-in admin. The service is injected via
the real ``plugin_ui_service._service`` global (the retired approach patched
``chorais.web.routes.runtime.get_plugin_ui_service``, which is a function-local
import and not a module attribute).
"""

import bcrypt
import pytest
from fastapi.testclient import TestClient
from pathlib import Path
from chorais.web.config import WebConfig
from chorais.web.app import create_app
from chorais.web.auth import AuthService, PasswordManager, set_auth_service
from chorais.web.plugin_metadata import validate_plugin_yaml
from chorais.web.plugin_ui_service import (
    PluginUIService,
    reset_plugin_ui_service,
)
import chorais.web.plugin_ui_service as plugin_ui_module


@pytest.fixture
def mock_plugin_metadata():
    """Return raw plugin.yaml-shaped metadata"""
    return {
        'plugin_a': {
            'name': 'plugin_a',
            'version': '1.0.0',
            'description': 'Plugin A',
            'roles': ['viewer', 'operator'],
            'ui': {
                'pages': [
                    {
                        'id': 'dashboard',
                        'title': 'Dashboard',
                        'component': 'pages/Dashboard.svelte',
                        'route': '/plugins/plugin_a'
                    }
                ],
                'panels': [],
                'widgets': []
            },
            'live': {
                'channels': ['plugin:plugin_a:events']
            }
        },
        'plugin_b': {
            'name': 'plugin_b',
            'version': '2.0.0',
            'description': 'Plugin B',
            'roles': ['admin'],
            'ui': {
                'pages': [],
                'panels': [
                    {
                        'id': 'status',
                        'title': 'Status',
                        'component': 'panels/Status.svelte'
                    }
                ],
                'widgets': []
            },
            'live': {
                'channels': ['plugin:plugin_b:events', 'plugin:plugin_b:errors']
            }
        }
    }


@pytest.fixture
def auth_client():
    """Test client against the real app, authenticated as admin."""
    config = WebConfig(
        enabled=True,
        mode="embedded",
        port=8080,
        admin_password_file=Path("/tmp/admin.pass"),
        user_file=Path("/tmp/users.yaml"),
        plugin_root=Path("/tmp/plugins"),
        logo_path="/static/logo.png",
    )
    app = create_app(config)

    password_manager = PasswordManager(password_file=Path("/tmp/admin.pass"))
    hashed_password = bcrypt.hashpw(
        b"test_admin_password", bcrypt.gensalt()
    ).decode("utf-8")
    auth_service = AuthService(
        admin_password_hash=hashed_password,
        users=[],
        password_manager=password_manager,
    )
    set_auth_service(auth_service)

    # https base_url so the middleware's Secure session cookies are sent on
    # every request (over http://testserver httpx only carries them once).
    client = TestClient(app, base_url="https://testserver")
    response = client.post(
        "/auth/login",
        json={"username": "admin", "password": "test_admin_password"},
    )
    assert response.status_code == 200
    return client


@pytest.fixture
def plugin_service(mock_plugin_metadata):
    """Install a real PluginUIService (RBAC-filtered metadata) as the global.

    The endpoint resolves the service via the module global, so injecting
    there exercises the real ``PluginUIService.get_plugins_for_user`` path.
    """
    reset_plugin_ui_service()
    service = PluginUIService(Path("/tmp/plugins-nonexistent"))
    service.plugins_cache = {
        name: validate_plugin_yaml(raw)
        for name, raw in mock_plugin_metadata.items()
    }
    plugin_ui_module._service = service
    yield service
    reset_plugin_ui_service()


class TestGetPluginsEndpoint:
    """Test /api/runtime/plugins endpoint"""

    def test_plugins_endpoint_returns_200(self, auth_client, plugin_service):
        """Test endpoint returns 200 OK for an authenticated admin"""
        response = auth_client.get('/api/runtime/plugins')
        assert response.status_code == 200

    def test_plugins_endpoint_returns_plugins_list(self, auth_client, plugin_service):
        """Test endpoint returns plugins list"""
        response = auth_client.get('/api/runtime/plugins')
        assert response.status_code == 200
        data = response.json()
        assert 'plugins' in data
        assert isinstance(data['plugins'], list)

    def test_plugins_endpoint_returns_count(self, auth_client, plugin_service):
        """Test endpoint includes count field"""
        response = auth_client.get('/api/runtime/plugins')
        assert response.status_code == 200
        data = response.json()
        assert 'count' in data
        assert data['count'] == len(data['plugins'])

    def test_plugins_endpoint_includes_ui_schema(self, auth_client, plugin_service):
        """Test that plugins include UI schema"""
        response = auth_client.get('/api/runtime/plugins')
        assert response.status_code == 200
        data = response.json()

        # Admin sees plugin_b (roles=['admin']); its to_dict always carries
        # the full UI schema shape.
        assert len(data['plugins']) == 1
        ui = data['plugins'][0]['ui']
        assert 'pages' in ui
        assert 'panels' in ui
        assert 'widgets' in ui
        assert len(ui['panels']) == 1
        assert ui['panels'][0]['id'] == 'status'

    def test_plugins_endpoint_includes_live_channels(self, auth_client, plugin_service):
        """Test that plugins include live channel configuration"""
        response = auth_client.get('/api/runtime/plugins')
        assert response.status_code == 200
        data = response.json()

        plugin = data['plugins'][0]
        assert plugin['name'] == 'plugin_b'
        assert plugin['live']['channels'] == [
            'plugin:plugin_b:events',
            'plugin:plugin_b:errors',
        ]

    def test_plugins_endpoint_requires_auth(self):
        """Test endpoint requires an authenticated session (plugins.read)."""
        from fastapi import FastAPI

        app = FastAPI()
        from chorais.web.routes.runtime import router
        app.include_router(router, prefix='/api/runtime')
        client = TestClient(app)

        response = client.get('/api/runtime/plugins')
        assert response.status_code == 401


class TestPluginMetadataFormat:
    """Test plugin metadata response format"""

    def test_metadata_has_required_fields(self, mock_plugin_metadata):
        """Test metadata includes all required fields"""
        for name, metadata in mock_plugin_metadata.items():
            assert 'name' in metadata
            assert 'version' in metadata
            assert 'description' in metadata
            assert 'roles' in metadata
            assert 'ui' in metadata
            assert 'live' in metadata

    def test_metadata_ui_has_required_fields(self, mock_plugin_metadata):
        """Test UI schema includes required fields"""
        for name, metadata in mock_plugin_metadata.items():
            ui = metadata['ui']
            assert 'pages' in ui
            assert 'panels' in ui
            assert 'widgets' in ui
            assert isinstance(ui['pages'], list)
            assert isinstance(ui['panels'], list)
            assert isinstance(ui['widgets'], list)

    def test_metadata_live_has_required_fields(self, mock_plugin_metadata):
        """Test live config includes required fields"""
        for name, metadata in mock_plugin_metadata.items():
            live = metadata['live']
            assert 'channels' in live
            assert isinstance(live['channels'], list)

    def test_page_has_required_fields(self, mock_plugin_metadata):
        """Test page schema has required fields"""
        plugin_a = mock_plugin_metadata['plugin_a']
        page = plugin_a['ui']['pages'][0]
        assert 'id' in page
        assert 'title' in page
        assert 'component' in page
        assert 'route' in page

    def test_panel_has_required_fields(self, mock_plugin_metadata):
        """Test panel schema has required fields"""
        plugin_b = mock_plugin_metadata['plugin_b']
        panel = plugin_b['ui']['panels'][0]
        assert 'id' in panel
        assert 'title' in panel
        assert 'component' in panel


class TestRBACFiltering:
    """Test RBAC filtering of plugins.

    Production uses exact role-set intersection (no admin wildcard), so an
    admin whose only role is 'admin' sees operator/admin/all-roles plugins
    but not viewer-only ones.
    """

    @pytest.fixture
    def sample_plugins(self, mock_plugin_metadata):
        """Real metadata objects validated from the raw fixture."""
        return {
            name: validate_plugin_yaml(raw)
            for name, raw in mock_plugin_metadata.items()
        }

    def test_viewer_can_access_viewer_plugins(self, plugin_service, sample_plugins):
        """Test viewer role can access viewer plugins"""
        plugin_service.plugins_cache = sample_plugins

        result = plugin_service.get_plugins_for_user(['viewer'])

        assert 'plugin_a' in {p['name'] for p in result}

    def test_operator_cannot_access_admin_only_plugins(self, plugin_service, sample_plugins):
        """Test operator role cannot access admin-only plugins"""
        plugin_service.plugins_cache = sample_plugins

        result = plugin_service.get_plugins_for_user(['operator'])

        assert 'plugin_b' not in {p['name'] for p in result}

    def test_admin_can_access_all_plugins(self, plugin_service, sample_plugins):
        """Test admin role can access all admin-permitted plugins"""
        plugin_service.plugins_cache = sample_plugins

        result = plugin_service.get_plugins_for_user(['admin'])

        names = {p['name'] for p in result}
        # plugin_a allows only viewer/operator -- not visible to a bare admin
        assert names == {'plugin_b'}

    def test_multiple_roles_provide_access(self, plugin_service, sample_plugins):
        """Test user with multiple roles has union of access"""
        plugin_service.plugins_cache = sample_plugins

        result = plugin_service.get_plugins_for_user(['viewer', 'operator', 'admin'])

        names = {p['name'] for p in result}
        assert names == {'plugin_a', 'plugin_b'}


class TestPluginMetadataEndpointIntegration:
    """Integration tests for plugin metadata endpoint"""

    def test_endpoint_with_no_plugins(self, auth_client):
        """Test endpoint when no plugins available"""
        # plugin_service fixture not requested: cache starts empty
        reset_plugin_ui_service()
        service = PluginUIService(Path("/tmp/plugins-nonexistent"))
        plugin_ui_module._service = service
        try:
            response = auth_client.get('/api/runtime/plugins')
            assert response.status_code == 200
            data = response.json()
            assert data['status'] == 'ok'
            assert data['plugins'] == []
            assert data['count'] == 0
        finally:
            reset_plugin_ui_service()

    def test_endpoint_response_is_json(self, auth_client, plugin_service):
        """Test endpoint returns valid JSON"""
        response = auth_client.get('/api/runtime/plugins')
        assert response.status_code == 200
        data = response.json()
        assert data['status'] == 'ok'