"""
Tests for plugin metadata schema and validation (CEIT-2.8.4.6)
"""

import pytest
from chorais.web.plugin_metadata import (
    PluginRole,
    PluginPage,
    PluginPanel,
    PluginWidget,
    PluginUISchema,
    PluginLiveConfig,
    PluginMetadata,
    validate_plugin_yaml,
    PluginMetadataError,
)


class TestPluginRoleEnum:
    """Test PluginRole enum values"""

    def test_valid_roles(self):
        assert PluginRole.VIEWER.value == 'viewer'
        assert PluginRole.OPERATOR.value == 'operator'
        assert PluginRole.ADMIN.value == 'admin'

    def test_all_roles_convertible(self):
        roles = [PluginRole.VIEWER, PluginRole.OPERATOR, PluginRole.ADMIN]
        assert len(roles) == 3


class TestPluginPageSchema:
    """Test PluginPage frozen dataclass"""

    def test_create_valid_page(self):
        page = PluginPage(
            id='dashboard',
            title='Dashboard',
            component='pages/Dashboard.svelte',
            route='/plugins/my_plugin'
        )
        assert page.id == 'dashboard'
        assert page.title == 'Dashboard'
        assert page.component == 'pages/Dashboard.svelte'
        assert page.route == '/plugins/my_plugin'

    def test_page_immutability(self):
        page = PluginPage(
            id='test',
            title='Test',
            component='test.svelte',
            route='/test'
        )
        with pytest.raises(AttributeError):
            page.id = 'modified'

    def test_page_required_fields(self):
        with pytest.raises(TypeError):
            PluginPage(id='test')  # type: ignore


class TestPluginPanelSchema:
    """Test PluginPanel frozen dataclass"""

    def test_create_valid_panel(self):
        panel = PluginPanel(
            id='status',
            title='Status Panel',
            component='panels/Status.svelte'
        )
        assert panel.id == 'status'
        assert panel.title == 'Status Panel'
        assert panel.component == 'panels/Status.svelte'

    def test_panel_immutability(self):
        panel = PluginPanel(id='test', title='Test', component='test.svelte')
        with pytest.raises(AttributeError):
            panel.component = 'modified.svelte'


class TestPluginWidgetSchema:
    """Test PluginWidget frozen dataclass"""

    def test_create_valid_widget(self):
        widget = PluginWidget(
            id='mini_status',
            title='Mini Status',
            component='widgets/MiniStatus.svelte'
        )
        assert widget.id == 'mini_status'
        assert widget.title == 'Mini Status'


class TestPluginUISchema:
    """Test PluginUISchema frozen dataclass"""

    def test_create_ui_schema(self):
        page = PluginPage('p1', 'Page 1', 'pages/P1.svelte', '/plugin')
        panel = PluginPanel('pn1', 'Panel 1', 'panels/P1.svelte')
        widget = PluginWidget('w1', 'Widget 1', 'widgets/W1.svelte')

        schema = PluginUISchema(
            pages=[page],
            panels=[panel],
            widgets=[widget]
        )

        assert len(schema.pages) == 1
        assert len(schema.panels) == 1
        assert len(schema.widgets) == 1

    def test_empty_ui_schema(self):
        schema = PluginUISchema(pages=[], panels=[], widgets=[])
        assert schema.pages == []
        assert schema.panels == []
        assert schema.widgets == []


class TestPluginLiveConfig:
    """Test PluginLiveConfig frozen dataclass"""

    def test_create_live_config(self):
        config = PluginLiveConfig(
            channels=['plugin:my_plugin:events', 'plugin:my_plugin:errors']
        )
        assert len(config.channels) == 2
        assert 'plugin:my_plugin:events' in config.channels

    def test_empty_channels(self):
        config = PluginLiveConfig(channels=[])
        assert config.channels == []


class TestPluginMetadata:
    """Test PluginMetadata frozen dataclass"""

    def test_create_valid_metadata(self):
        ui = PluginUISchema(pages=[], panels=[], widgets=[])
        live = PluginLiveConfig(channels=['plugin:test:events'])

        metadata = PluginMetadata(
            name='test_plugin',
            version='1.0.0',
            description='A test plugin',
            roles=['viewer', 'operator'],
            ui=ui,
            live=live
        )

        assert metadata.name == 'test_plugin'
        assert metadata.version == '1.0.0'
        assert 'viewer' in metadata.roles
        assert 'operator' in metadata.roles

    def test_metadata_immutability(self):
        ui = PluginUISchema(pages=[], panels=[], widgets=[])
        live = PluginLiveConfig(channels=[])
        metadata = PluginMetadata(
            name='test',
            version='1.0.0',
            description='test',
            roles=[],
            ui=ui,
            live=live
        )
        with pytest.raises(AttributeError):
            metadata.name = 'modified'

    def test_metadata_to_dict(self):
        ui = PluginUISchema(pages=[], panels=[], widgets=[])
        live = PluginLiveConfig(channels=['test:events'])

        metadata = PluginMetadata(
            name='test_plugin',
            version='1.0.0',
            description='A test plugin',
            roles=['viewer'],
            ui=ui,
            live=live
        )

        data = metadata.to_dict()
        assert data['name'] == 'test_plugin'
        assert data['version'] == '1.0.0'
        assert data['description'] == 'A test plugin'
        assert 'viewer' in data['roles']
        assert data['ui']['pages'] == []
        assert 'test:events' in data['live']['channels']


class TestValidatePluginYAML:
    """Test plugin YAML validation"""

    def test_valid_yaml_minimal(self):
        yaml_data = {
            'name': 'my_plugin',
            'version': '1.0.0',
            'description': 'Test plugin',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': []}
        }
        metadata = validate_plugin_yaml(yaml_data)
        assert metadata.name == 'my_plugin'

    def test_missing_required_field_name(self):
        yaml_data = {
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': []}
        }
        with pytest.raises(PluginMetadataError) as exc:
            validate_plugin_yaml(yaml_data)
        assert 'name' in str(exc.value).lower()

    def test_missing_required_field_version(self):
        yaml_data = {
            'name': 'test',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': []}
        }
        with pytest.raises(PluginMetadataError):
            validate_plugin_yaml(yaml_data)

    def test_missing_required_field_description(self):
        yaml_data = {
            'name': 'test',
            'version': '1.0.0',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': []}
        }
        with pytest.raises(PluginMetadataError):
            validate_plugin_yaml(yaml_data)

    def test_missing_required_field_roles(self):
        yaml_data = {
            'name': 'test',
            'version': '1.0.0',
            'description': 'Test',
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': []}
        }
        with pytest.raises(PluginMetadataError):
            validate_plugin_yaml(yaml_data)

    def test_missing_required_field_ui(self):
        yaml_data = {
            'name': 'test',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'live': {'channels': []}
        }
        with pytest.raises(PluginMetadataError):
            validate_plugin_yaml(yaml_data)

    def test_missing_required_field_live(self):
        yaml_data = {
            'name': 'test',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []}
        }
        with pytest.raises(PluginMetadataError):
            validate_plugin_yaml(yaml_data)

    def test_invalid_roles_not_list(self):
        yaml_data = {
            'name': 'test',
            'version': '1.0.0',
            'description': 'Test',
            'roles': 'viewer',  # Should be list
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': []}
        }
        with pytest.raises(PluginMetadataError) as exc:
            validate_plugin_yaml(yaml_data)
        assert 'roles' in str(exc.value).lower()

    def test_invalid_role_value(self):
        yaml_data = {
            'name': 'test',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['invalid_role'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': []}
        }
        with pytest.raises(PluginMetadataError) as exc:
            validate_plugin_yaml(yaml_data)
        assert 'role' in str(exc.value).lower()

    def test_multiple_valid_roles(self):
        yaml_data = {
            'name': 'test',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer', 'operator', 'admin'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': []}
        }
        metadata = validate_plugin_yaml(yaml_data)
        assert len(metadata.roles) == 3

    def test_invalid_ui_not_object(self):
        yaml_data = {
            'name': 'test',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': 'invalid',  # Should be object
            'live': {'channels': []}
        }
        with pytest.raises(PluginMetadataError) as exc:
            validate_plugin_yaml(yaml_data)
        assert 'ui' in str(exc.value).lower()

    def test_invalid_live_not_object(self):
        yaml_data = {
            'name': 'test',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': 'invalid'  # Should be object
        }
        with pytest.raises(PluginMetadataError) as exc:
            validate_plugin_yaml(yaml_data)
        assert 'live' in str(exc.value).lower()

    def test_invalid_channels_not_list(self):
        yaml_data = {
            'name': 'test',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {'pages': [], 'panels': [], 'widgets': []},
            'live': {'channels': 'invalid'}  # Should be list
        }
        with pytest.raises(PluginMetadataError) as exc:
            validate_plugin_yaml(yaml_data)
        assert 'channels' in str(exc.value).lower()

    def test_valid_ui_with_pages(self):
        yaml_data = {
            'name': 'test',
            'version': '1.0.0',
            'description': 'Test',
            'roles': ['viewer'],
            'ui': {
                'pages': [
                    {
                        'id': 'page1',
                        'title': 'Page 1',
                        'component': 'pages/Page1.svelte',
                        'route': '/plugins/test'
                    }
                ],
                'panels': [],
                'widgets': []
            },
            'live': {'channels': ['plugin:test:events']}
        }
        metadata = validate_plugin_yaml(yaml_data)
        assert len(metadata.ui.pages) == 1
        assert metadata.ui.pages[0].id == 'page1'
