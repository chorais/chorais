"""Tests for live data event schemas (CEIT-2.8.4.5)."""

import pytest
from datetime import datetime
from chorais.web.live import (
    RuntimeSummaryEvent,
    ArtifactsEvent,
    BackgroundJobsEvent,
    PluginEvent,
    DeterminismEvent,
    ReplayEvent,
    RoutingEvent,
    serialize_event,
    deserialize_event,
    now_iso,
)


class TestEventSchemas:
    """Test event dataclass schemas."""
    
    def test_runtime_summary_event_creation(self):
        """Test RuntimeSummaryEvent creation."""
        event = RuntimeSummaryEvent(
            status='healthy',
            uptime=3600,
            version='2.8.4',
            mode='production',
            timestamp=now_iso(),
        )
        assert event.status == 'healthy'
        assert event.uptime == 3600
        assert event.version == '2.8.4'
        assert event.mode == 'production'
    
    def test_artifacts_event_creation(self):
        """Test ArtifactsEvent creation."""
        event = ArtifactsEvent(
            artifacts=[
                {'id': '1', 'name': 'artifact1.txt', 'size': 1024},
            ],
            total_size=1024,
            timestamp=now_iso(),
        )
        assert len(event.artifacts) == 1
        assert event.total_size == 1024
    
    def test_background_jobs_event_creation(self):
        """Test BackgroundJobsEvent creation."""
        event = BackgroundJobsEvent(
            jobs=[
                {'id': '1', 'name': 'job1', 'status': 'running'},
            ],
            running_count=1,
            completed_count=0,
            timestamp=now_iso(),
        )
        assert len(event.jobs) == 1
        assert event.running_count == 1
    
    def test_plugin_event_creation(self):
        """Test PluginEvent creation."""
        event = PluginEvent(
            plugins=[
                {'id': '1', 'name': 'plugin1', 'enabled': True},
            ],
            enabled_count=1,
            total_count=1,
            timestamp=now_iso(),
        )
        assert len(event.plugins) == 1
        assert event.enabled_count == 1
    
    def test_determinism_event_creation(self):
        """Test DeterminismEvent creation."""
        event = DeterminismEvent(
            status='verified',
            violations=0,
            timestamp=now_iso(),
        )
        assert event.status == 'verified'
        assert event.violations == 0
    
    def test_replay_event_creation(self):
        """Test ReplayEvent creation."""
        event = ReplayEvent(
            session_id='session-1',
            status='in_progress',
            progress=50,
            timestamp=now_iso(),
        )
        assert event.session_id == 'session-1'
        assert event.status == 'in_progress'
        assert event.progress == 50
    
    def test_routing_event_creation(self):
        """Test RoutingEvent creation."""
        event = RoutingEvent(
            routes_active=5,
            routes_pending=2,
            timestamp=now_iso(),
        )
        assert event.routes_active == 5
        assert event.routes_pending == 2


class TestEventImmutability:
    """Test that events are immutable (frozen)."""
    
    def test_runtime_summary_frozen(self):
        """Test RuntimeSummaryEvent is frozen."""
        event = RuntimeSummaryEvent(
            status='healthy',
            uptime=3600,
            version='2.8.4',
            mode='production',
            timestamp=now_iso(),
        )
        with pytest.raises(AttributeError):
            event.status = 'unhealthy'
    
    def test_artifacts_frozen(self):
        """Test ArtifactsEvent is frozen."""
        event = ArtifactsEvent(
            artifacts=[],
            total_size=0,
            timestamp=now_iso(),
        )
        with pytest.raises(AttributeError):
            event.total_size = 1000
    
    def test_background_jobs_frozen(self):
        """Test BackgroundJobsEvent is frozen."""
        event = BackgroundJobsEvent(
            jobs=[],
            running_count=0,
            completed_count=0,
            timestamp=now_iso(),
        )
        with pytest.raises(AttributeError):
            event.running_count = 5


class TestEventSerialization:
    """Test event serialization and deserialization."""
    
    def test_serialize_runtime_summary_event(self):
        """Test serializing RuntimeSummaryEvent."""
        event = RuntimeSummaryEvent(
            status='healthy',
            uptime=3600,
            version='2.8.4',
            mode='production',
            timestamp='2024-03-27T10:00:00Z',
        )
        serialized = serialize_event(event)
        data = serialized  # Already JSON string
        assert 'runtime_summary' in data
        assert 'healthy' in data
    
    def test_serialize_artifacts_event(self):
        """Test serializing ArtifactsEvent."""
        event = ArtifactsEvent(
            artifacts=[{'id': '1', 'name': 'file.txt', 'size': 1024}],
            total_size=1024,
            timestamp='2024-03-27T10:00:00Z',
        )
        serialized = serialize_event(event)
        assert 'artifacts' in serialized
        assert 'file.txt' in serialized
    
    def test_deserialize_runtime_summary_event(self):
        """Test deserializing RuntimeSummaryEvent."""
        event_dict = {
            'type': 'runtime_summary',
            'data': {
                'status': 'healthy',
                'uptime': 3600,
                'version': '2.8.4',
                'mode': 'production',
                'timestamp': '2024-03-27T10:00:00Z',
            }
        }
        deserialized = deserialize_event(event_dict)
        assert deserialized.status == 'healthy'
        assert deserialized.uptime == 3600
    
    def test_deserialize_artifacts_event(self):
        """Test deserializing ArtifactsEvent."""
        event_dict = {
            'type': 'artifacts',
            'data': {
                'artifacts': [{'id': '1', 'name': 'file.txt', 'size': 1024}],
                'total_size': 1024,
                'timestamp': '2024-03-27T10:00:00Z',
            }
        }
        deserialized = deserialize_event(event_dict)
        assert len(deserialized.artifacts) == 1
        assert deserialized.total_size == 1024


class TestTimestampGeneration:
    """Test ISO 8601 timestamp generation."""
    
    def test_now_iso_format(self):
        """Test now_iso() produces ISO 8601 format."""
        ts = now_iso()
        # Should match ISO 8601: YYYY-MM-DDTHH:MM:SSZ
        assert isinstance(ts, str)
        assert 'T' in ts
        assert 'Z' in ts
        # Verify it can be parsed
        datetime.fromisoformat(ts.replace('Z', '+00:00'))
    
    def test_now_iso_timezone(self):
        """Test now_iso() produces UTC timestamps."""
        ts = now_iso()
        assert ts.endswith('Z')  # UTC marker
    
    def test_event_timestamp_consistency(self):
        """Test all events accept timestamp parameter."""
        ts = now_iso()
        
        events = [
            RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', ts),
            ArtifactsEvent([], 0, ts),
            BackgroundJobsEvent([], 0, 0, ts),
            PluginEvent([], 0, 0, ts),
            DeterminismEvent('ok', 0, ts),
            ReplayEvent('sess', 'ok', 0, ts),
            RoutingEvent(0, 0, ts),
        ]
        
        for event in events:
            assert event.timestamp == ts


class TestEventToDictConversion:
    """Test event to_dict() method."""
    
    def test_runtime_summary_to_dict(self):
        """Test RuntimeSummaryEvent.to_dict()."""
        event = RuntimeSummaryEvent(
            status='healthy',
            uptime=3600,
            version='2.8.4',
            mode='production',
            timestamp='2024-03-27T10:00:00Z',
        )
        result = event.to_dict()
        assert result['type'] == 'runtime_summary'
        assert result['data']['status'] == 'healthy'
    
    def test_artifacts_to_dict(self):
        """Test ArtifactsEvent.to_dict()."""
        event = ArtifactsEvent(
            artifacts=[],
            total_size=0,
            timestamp='2024-03-27T10:00:00Z',
        )
        result = event.to_dict()
        assert result['type'] == 'artifacts'
        assert result['data']['artifacts'] == []
    
    def test_all_events_have_type_in_dict(self):
        """Test all events include type in to_dict()."""
        ts = now_iso()
        events = [
            (RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', ts), 'runtime_summary'),
            (ArtifactsEvent([], 0, ts), 'artifacts'),
            (BackgroundJobsEvent([], 0, 0, ts), 'background_jobs'),
            (PluginEvent([], 0, 0, ts), 'plugins'),
            (DeterminismEvent('ok', 0, ts), 'determinism'),
            (ReplayEvent('s', 'ok', 0, ts), 'replay'),
            (RoutingEvent(0, 0, ts), 'routing'),
        ]
        
        for event, expected_type in events:
            result = event.to_dict()
            assert result['type'] == expected_type
