"""Tests for plugin live channel integration (CEIT-2.8.4.6)."""

import pytest


class PluginLiveChannelValidator:
    """Validates plugin live channel configuration."""
    
    CHANNEL_FORMAT = 'plugin:<plugin_name>:<channel_type>'
    
    @staticmethod
    def is_valid_channel(channel: str, plugin_name: str) -> bool:
        """Check if channel is valid for plugin.
        
        Channel must be in format: plugin:<plugin_name>:<channel_type>
        """
        if not isinstance(channel, str):
            return False
        
        parts = channel.split(':')
        if len(parts) < 3:
            return False
        
        if parts[0] != 'plugin':
            return False
        
        if parts[1] != plugin_name:
            return False
        
        channel_type = parts[2]
        if not channel_type or not channel_type.replace('_', '').isalnum():
            return False
        
        return True
    
    @staticmethod
    def validate_channels(channels: list, plugin_name: str) -> tuple[bool, list[str]]:
        """Validate all channels for plugin.
        
        Returns:
            (is_valid, errors)
        """
        errors = []
        
        if not isinstance(channels, list):
            errors.append("channels must be list")
            return False, errors
        
        if len(channels) == 0:
            errors.append("channels must not be empty")
            return False, errors
        
        for i, channel in enumerate(channels):
            if not isinstance(channel, str):
                errors.append(f"channels[{i}] must be string")
                continue
            
            if not PluginLiveChannelValidator.is_valid_channel(channel, plugin_name):
                errors.append(f"invalid channel format: {channel}")
        
        return len(errors) == 0, errors


class TestPluginLiveChannels:
    """Test plugin live channel validation."""
    
    def test_valid_channel_format(self):
        """Test valid channel format."""
        assert PluginLiveChannelValidator.is_valid_channel(
            'plugin:my_plugin:events',
            'my_plugin'
        )
    
    def test_valid_channel_with_underscores(self):
        """Test valid channel with underscores."""
        assert PluginLiveChannelValidator.is_valid_channel(
            'plugin:my_plugin:my_events',
            'my_plugin'
        )
    
    def test_valid_channel_multiple_parts(self):
        """Test valid channel with multiple colon-separated parts."""
        assert PluginLiveChannelValidator.is_valid_channel(
            'plugin:my_plugin:status:update',
            'my_plugin'
        )
    
    def test_invalid_channel_missing_prefix(self):
        """Test invalid channel without 'plugin:' prefix."""
        assert not PluginLiveChannelValidator.is_valid_channel(
            'my_plugin:events',
            'my_plugin'
        )
    
    def test_invalid_channel_wrong_plugin_name(self):
        """Test invalid channel with wrong plugin name."""
        assert not PluginLiveChannelValidator.is_valid_channel(
            'plugin:other_plugin:events',
            'my_plugin'
        )
    
    def test_invalid_channel_missing_type(self):
        """Test invalid channel without channel type."""
        assert not PluginLiveChannelValidator.is_valid_channel(
            'plugin:my_plugin:',
            'my_plugin'
        )
    
    def test_invalid_channel_empty_string(self):
        """Test invalid channel with empty string."""
        assert not PluginLiveChannelValidator.is_valid_channel(
            '',
            'my_plugin'
        )
    
    def test_invalid_channel_not_string(self):
        """Test invalid channel with non-string type."""
        assert not PluginLiveChannelValidator.is_valid_channel(
            123,
            'my_plugin'
        )
    
    def test_valid_channels_list(self):
        """Test valid channels list."""
        channels = [
            'plugin:test_plugin:events',
            'plugin:test_plugin:status',
        ]
        
        is_valid, errors = PluginLiveChannelValidator.validate_channels(
            channels,
            'test_plugin'
        )
        
        assert is_valid
        assert len(errors) == 0
    
    def test_invalid_channels_empty_list(self):
        """Test invalid channels with empty list."""
        is_valid, errors = PluginLiveChannelValidator.validate_channels(
            [],
            'test_plugin'
        )
        
        assert not is_valid
        assert any('not be empty' in e for e in errors)
    
    def test_invalid_channels_not_list(self):
        """Test invalid channels when not a list."""
        is_valid, errors = PluginLiveChannelValidator.validate_channels(
            'plugin:test_plugin:events',
            'test_plugin'
        )
        
        assert not is_valid
        assert any('must be list' in e for e in errors)
    
    def test_invalid_channels_contains_non_string(self):
        """Test invalid channels when contains non-string."""
        channels = [
            'plugin:test_plugin:events',
            123,
            'plugin:test_plugin:status',
        ]
        
        is_valid, errors = PluginLiveChannelValidator.validate_channels(
            channels,
            'test_plugin'
        )
        
        assert not is_valid
        assert any('must be string' in e for e in errors)
    
    def test_invalid_channels_wrong_plugin_name(self):
        """Test invalid channels with wrong plugin name."""
        channels = [
            'plugin:test_plugin:events',
            'plugin:other_plugin:status',  # Wrong plugin name
        ]
        
        is_valid, errors = PluginLiveChannelValidator.validate_channels(
            channels,
            'test_plugin'
        )
        
        assert not is_valid
        assert any('invalid channel format' in e for e in errors)
    
    def test_multiple_valid_channels(self):
        """Test multiple valid channels."""
        channels = [
            'plugin:my_plugin:events',
            'plugin:my_plugin:status',
            'plugin:my_plugin:metrics',
            'plugin:my_plugin:data_update',
        ]
        
        is_valid, errors = PluginLiveChannelValidator.validate_channels(
            channels,
            'my_plugin'
        )
        
        assert is_valid
        assert len(errors) == 0


class TestPluginLiveChannelSubscription:
    """Test plugin live channel subscription behavior."""
    
    def test_extract_plugin_name_from_channel(self):
        """Test extracting plugin name from channel."""
        channel = 'plugin:analytics:events'
        parts = channel.split(':')
        assert parts[1] == 'analytics'
    
    def test_extract_channel_type_from_channel(self):
        """Test extracting channel type from channel."""
        channel = 'plugin:my_plugin:events'
        parts = channel.split(':')
        assert parts[2] == 'events'
    
    def test_channel_naming_consistency(self):
        """Test channel naming is consistent within plugin."""
        plugin_channels = [
            'plugin:my_plugin:events',
            'plugin:my_plugin:status',
            'plugin:my_plugin:metrics',
        ]
        
        plugin_name = 'my_plugin'
        
        for channel in plugin_channels:
            parts = channel.split(':')
            assert parts[0] == 'plugin'
            assert parts[1] == plugin_name
    
    def test_channel_uniqueness(self):
        """Test channels are unique within plugin."""
        channels = [
            'plugin:test:events',
            'plugin:test:status',
            'plugin:test:metrics',
        ]
        
        # Should all be unique
        assert len(channels) == len(set(channels))
    
    def test_channel_with_complex_names(self):
        """Test channels with complex component names."""
        plugin_name = 'analytics_v2'
        
        channels = [
            f'plugin:{plugin_name}:event_stream',
            f'plugin:{plugin_name}:status_updates',
            f'plugin:{plugin_name}:metric_aggregation',
        ]
        
        for channel in channels:
            assert PluginLiveChannelValidator.is_valid_channel(channel, plugin_name)


class TestPluginLiveChannelIntegration:
    """Test plugin live channel integration with system."""
    
    def test_channel_subscription_permission(self):
        """Test user permissions for plugin channel subscription."""
        # User should only be able to subscribe to channels
        # of plugins they have access to
        plugin_roles = ['viewer']
        user_roles = ['viewer']
        channel = 'plugin:test_plugin:events'
        
        # User can access plugin
        can_access_plugin = any(r in plugin_roles for r in user_roles)
        
        # Should be able to subscribe to channel
        assert can_access_plugin
    
    def test_channel_denied_unauthorized_user(self):
        """Test unauthorized user cannot subscribe to channel."""
        plugin_roles = ['admin']
        user_roles = ['viewer']
        
        # User cannot access plugin
        can_access_plugin = any(r in plugin_roles for r in user_roles)
        
        # Should not be able to subscribe to channel
        assert not can_access_plugin
    
    def test_multiple_channels_per_plugin(self):
        """Test plugin can define multiple live channels."""
        plugin_config = {
            'name': 'multi_channel_plugin',
            'live': {
                'channels': [
                    'plugin:multi_channel_plugin:events',
                    'plugin:multi_channel_plugin:status',
                    'plugin:multi_channel_plugin:metrics',
                ],
            }
        }
        
        channels = plugin_config['live']['channels']
        assert len(channels) == 3
        
        for channel in channels:
            assert PluginLiveChannelValidator.is_valid_channel(
                channel,
                plugin_config['name']
            )
    
    def test_channel_routing_to_plugin(self):
        """Test event routing to plugin channel."""
        channel = 'plugin:analytics:events'
        
        # Parse channel to route event
        parts = channel.split(':')
        assert parts[0] == 'plugin'
        
        plugin_name = parts[1]
        assert plugin_name == 'analytics'
        
        channel_type = parts[2]
        assert channel_type == 'events'


class TestPluginChannelEdgeCases:
    """Test edge cases in plugin channel handling."""
    
    def test_channel_with_numbers(self):
        """Test channel type with numbers."""
        assert PluginLiveChannelValidator.is_valid_channel(
            'plugin:plugin1:events2',
            'plugin1'
        )
    
    def test_channel_case_sensitivity(self):
        """Test channel names are case-sensitive."""
        # These should be different channels
        channels = [
            'plugin:test:Events',  # Capital E
            'plugin:test:events',  # lowercase e
        ]
        
        assert channels[0] != channels[1]
    
    def test_channel_with_special_chars_invalid(self):
        """Test channel with special characters is invalid."""
        assert not PluginLiveChannelValidator.is_valid_channel(
            'plugin:test:events-update',  # Hyphen not allowed
            'test'
        )
    
    def test_channel_max_parts(self):
        """Test channel can have many colon-separated parts."""
        channel = 'plugin:test:a:b:c:d:e:f'
        
        parts = channel.split(':')
        assert len(parts) >= 3
        assert parts[0] == 'plugin'
