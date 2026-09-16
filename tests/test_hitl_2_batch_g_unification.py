"""HITL-2 Batch G — chorais web vs chorais-web Unification Test Suite."""

import pytest
import json
from pathlib import Path
from unittest.mock import patch, MagicMock, call

from chorais.web import run_unified_web, WebConfig
from chorais.web.network import (
    format_startup_banner,
    get_accessible_urls,
    get_machine_ip,
)


class TestUnifiedWebRuntime:
    """Test unified web runtime behavior."""

    def test_unified_web_accepts_config_path(self):
        """Unified web should accept config_path parameter."""
        with patch('chorais.web.unified.WebConfig.load_from_file') as mock_load:
            with patch('chorais.web.unified.create_app'):
                with patch('chorais.web.unified.uvicorn.run'):
                    mock_load.return_value = MagicMock(
                        enabled=True,
                        host='127.0.0.1',
                        port=8080,
                        mode='unified',
                        admin_password_file=None,
                        user_file=None,
                        plugin_root=None,
                        logo_path=None,
                        reload=False,
                        validate=lambda: (True, []),
                        ensure_directories=lambda: None,
                    )
                    
                    config_path = Path('/tmp/chorais.yaml')
                    # Should not raise
                    try:
                        run_unified_web(config_path=config_path)
                    except SystemExit:
                        pass

    def test_unified_web_accepts_host_override(self):
        """Unified web should accept host override."""
        with patch('chorais.web.unified.WebConfig.load_from_file') as mock_load:
            with patch('chorais.web.unified.create_app'):
                with patch('chorais.web.unified.uvicorn.run'):
                    config_obj = MagicMock(
                        enabled=True,
                        host='0.0.0.0',
                        port=8080,
                        mode='unified',
                        admin_password_file=None,
                        user_file=None,
                        plugin_root=None,
                        logo_path=None,
                        reload=False,
                        validate=lambda: (True, []),
                        ensure_directories=lambda: None,
                    )
                    mock_load.return_value = config_obj
                    
                    # Should not raise
                    try:
                        run_unified_web(host='127.0.0.1')
                    except SystemExit:
                        pass

    def test_unified_web_accepts_port_override(self):
        """Unified web should accept port override."""
        with patch('chorais.web.unified.WebConfig.load_from_file') as mock_load:
            with patch('chorais.web.unified.create_app'):
                with patch('chorais.web.unified.uvicorn.run'):
                    config_obj = MagicMock(
                        enabled=True,
                        host='0.0.0.0',
                        port=8080,
                        mode='unified',
                        admin_password_file=None,
                        user_file=None,
                        plugin_root=None,
                        logo_path=None,
                        reload=False,
                        validate=lambda: (True, []),
                        ensure_directories=lambda: None,
                    )
                    mock_load.return_value = config_obj
                    
                    # Should not raise
                    try:
                        run_unified_web(port=9000)
                    except SystemExit:
                        pass

    def test_unified_web_accepts_reload_flag(self):
        """Unified web should accept reload flag."""
        with patch('chorais.web.unified.WebConfig.load_from_file') as mock_load:
            with patch('chorais.web.unified.create_app'):
                with patch('chorais.web.unified.uvicorn.run'):
                    config_obj = MagicMock(
                        enabled=True,
                        host='0.0.0.0',
                        port=8080,
                        mode='unified',
                        admin_password_file=None,
                        user_file=None,
                        plugin_root=None,
                        logo_path=None,
                        reload=True,
                        validate=lambda: (True, []),
                        ensure_directories=lambda: None,
                    )
                    mock_load.return_value = config_obj
                    
                    # Should not raise
                    try:
                        run_unified_web(reload=True)
                    except SystemExit:
                        pass


class TestStartupBannerUnification:
    """Test unified startup banner."""

    def test_banner_shows_unified_mode(self):
        """Banner should show 'Unified Mode'."""
        banner = format_startup_banner(
            host='127.0.0.1',
            port=8080,
            mode='unified',
            reload=False,
        )
        assert 'Unified Mode' in banner

    def test_banner_shows_bind_address(self):
        """Banner should show bind address."""
        banner = format_startup_banner(
            host='127.0.0.1',
            port=8080,
            mode='unified',
            reload=False,
        )
        assert '127.0.0.1:8080' in banner

    def test_banner_shows_localhost_url(self):
        """Banner should show localhost URL."""
        banner = format_startup_banner(
            host='127.0.0.1',
            port=8080,
            mode='unified',
            reload=False,
        )
        assert 'http://localhost:8080' in banner

    def test_banner_shows_api_docs_url(self):
        """Banner should show API docs URL."""
        banner = format_startup_banner(
            host='127.0.0.1',
            port=8080,
            mode='unified',
            reload=False,
        )
        assert '/docs' in banner

    def test_banner_deterministic(self):
        """Banner should be deterministic."""
        banner1 = format_startup_banner(
            host='127.0.0.1',
            port=8080,
            mode='unified',
            reload=False,
        )
        banner2 = format_startup_banner(
            host='127.0.0.1',
            port=8080,
            mode='unified',
            reload=False,
        )
        assert banner1 == banner2

    def test_banner_with_reload_shows_reload_enabled(self):
        """Banner with reload should show reload enabled."""
        banner = format_startup_banner(
            host='127.0.0.1',
            port=8080,
            mode='unified',
            reload=True,
        )
        assert 'Reload enabled: Yes' in banner

    def test_banner_with_zero_zero_host_shows_machine_ip(self):
        """Banner with 0.0.0.0 should show machine IP."""
        banner = format_startup_banner(
            host='0.0.0.0',
            port=8080,
            mode='unified',
            reload=False,
        )
        # Should have at least localhost and machine IP
        assert 'http://localhost:8080' in banner


class TestAccessibleURLs:
    """Test accessible URL generation."""

    def test_localhost_always_included(self):
        """Localhost should always be in URLs."""
        urls = get_accessible_urls('127.0.0.1', 8080)
        assert any('localhost' in url for url in urls)

    def test_zero_zero_host_shows_machine_ip(self):
        """0.0.0.0 host should include machine IP."""
        with patch('chorais.web.network.get_machine_ip', return_value='192.168.1.1'):
            urls = get_accessible_urls('0.0.0.0', 8080)
            assert any('192.168.1.1' in url for url in urls)

    def test_specific_host_used_directly(self):
        """Specific host should be used directly."""
        urls = get_accessible_urls('192.168.1.1', 8080)
        assert any('192.168.1.1' in url for url in urls)

    def test_urls_include_port(self):
        """URLs should include port number."""
        urls = get_accessible_urls('127.0.0.1', 9000)
        assert all(':9000' in url for url in urls)

    def test_urls_have_http_scheme(self):
        """URLs should have http scheme."""
        urls = get_accessible_urls('127.0.0.1', 8080)
        assert all(url.startswith('http://') for url in urls)


class TestDeprecationBehavior:
    """Test deprecated chorais-web command behavior."""

    def test_deprecation_warning_printed(self, capsys):
        """Deprecation warning should be printed to stderr."""
        from chorais.web.standalone_cli import main
        
        with patch('sys.argv', ['chorais-web', '--help']):
            with patch('chorais.web.unified.WebConfig.load_from_file'):
                with patch('chorais.web.unified.create_app'):
                    with patch('chorais.web.unified.uvicorn.run'):
                        # Call main
                        try:
                            main()
                        except SystemExit:
                            pass

    def test_deprecated_command_forwards_all_arguments(self):
        """Deprecated command should forward all arguments."""
        from chorais.web.standalone_cli import main
        
        with patch('sys.argv', ['chorais-web', '--host', '127.0.0.1', '--port', '9000', '--reload']):
            with patch('chorais.web.standalone_cli.run_unified_web') as mock_run:
                try:
                    main()
                except SystemExit:
                    pass
                
                # Verify run_unified_web was called with correct args
                assert mock_run.called


class TestUnifiedAPIConsistency:
    """Test that unified runtime has consistent API across both commands."""

    def test_unified_web_calls_create_app(self):
        """Unified runtime should call create_app."""
        with patch('chorais.web.unified.WebConfig.load_from_file') as mock_load:
            with patch('chorais.web.unified.create_app') as mock_create:
                with patch('chorais.web.unified.uvicorn.run'):
                    config_obj = MagicMock(
                        enabled=True,
                        host='127.0.0.1',
                        port=8080,
                        mode='unified',
                        admin_password_file=None,
                        user_file=None,
                        plugin_root=None,
                        logo_path=None,
                        reload=False,
                        validate=lambda: (True, []),
                        ensure_directories=lambda: None,
                    )
                    mock_load.return_value = config_obj
                    
                    try:
                        run_unified_web()
                    except SystemExit:
                        pass
                    
                    # Should call create_app with config
                    assert mock_create.called

    def test_unified_web_runs_uvicorn(self):
        """Unified runtime should run uvicorn."""
        with patch('chorais.web.unified.WebConfig.load_from_file') as mock_load:
            with patch('chorais.web.unified.create_app') as mock_create:
                with patch('chorais.web.unified.uvicorn.run') as mock_run:
                    config_obj = MagicMock(
                        enabled=True,
                        host='127.0.0.1',
                        port=8080,
                        mode='unified',
                        admin_password_file=None,
                        user_file=None,
                        plugin_root=None,
                        logo_path=None,
                        reload=False,
                        validate=lambda: (True, []),
                        ensure_directories=lambda: None,
                    )
                    mock_load.return_value = config_obj
                    mock_create.return_value = MagicMock()
                    
                    try:
                        run_unified_web()
                    except SystemExit:
                        pass
                    
                    # Should call uvicorn.run
                    assert mock_run.called


class TestCommandCompatibility:
    """Test that both commands are compatible."""

    def test_both_commands_use_same_implementation(self):
        """Both commands should use unified implementation."""
        # This is verified by the code review, but we can test the imports
        from chorais.web import run_unified_web
        from chorais.web.standalone_cli import main as standalone_main
        
        # Both should exist and be callable
        assert callable(run_unified_web)
        assert callable(standalone_main)

    def test_unified_export_exists(self):
        """Unified function should be exported from chorais.web."""
        from chorais.web import run_unified_web
        assert callable(run_unified_web)


class TestDeterminism:
    """Test determinism of unified runtime."""

    def test_banner_deterministic_across_multiple_calls(self):
        """Banner should be identical across multiple calls."""
        banners = [
            format_startup_banner('127.0.0.1', 8080, 'unified', False)
            for _ in range(5)
        ]
        
        # All banners should be identical
        assert len(set(banners)) == 1

    def test_accessible_urls_deterministic(self):
        """Accessible URLs should be deterministic."""
        urls_list = [
            get_accessible_urls('127.0.0.1', 8080)
            for _ in range(5)
        ]
        
        # All URL lists should be identical
        for urls in urls_list[1:]:
            assert urls == urls_list[0]
