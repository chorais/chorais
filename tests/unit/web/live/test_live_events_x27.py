"""Tests for live data event schemas (CEIT-2.8.4.5)."""

import json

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
        """Test ArtifactsEvent creation (single-artifact change event)."""
        created_at = now_iso()
        event = ArtifactsEvent(
            id='1',
            name='artifact1.txt',
            created_at=created_at,
            size=1024,
            action='added',
            timestamp=now_iso(),
        )
        assert event.id == '1'
        assert event.name == 'artifact1.txt'
        assert event.created_at == created_at
        assert event.size == 1024
        assert event.action == 'added'

    def test_background_jobs_event_creation(self):
        """Test BackgroundJobsEvent creation (single-job status event)."""
        started_at = now_iso()
        event = BackgroundJobsEvent(
            id='1',
            name='job1',
            status='running',
            started_at=started_at,
            completed_at=None,
            progress=50,
            error=None,
            timestamp=now_iso(),
        )
        assert event.id == '1'
        assert event.name == 'job1'
        assert event.status == 'running'
        assert event.started_at == started_at
        assert event.completed_at is None
        assert event.progress == 50
        assert event.error is None

    def test_plugin_event_creation(self):
        """Test PluginEvent creation."""
        event = PluginEvent(
            id='1',
            name='plugin1',
            version='1.0.0',
            enabled=True,
            action='added',
            timestamp=now_iso(),
        )
        assert event.enabled is True
        assert event.action == 'added'

    def test_determinism_event_creation(self):
        """Test DeterminismEvent creation."""
        event = DeterminismEvent(
            event_type='invariant_check',
            status='passed',
            component='runtime',
            timestamp=now_iso(),
        )
        assert event.status == 'passed'
        assert event.component == 'runtime'
        assert event.details is None

    def test_replay_event_creation(self):
        """Test ReplayEvent creation."""
        event = ReplayEvent(
            event_type='replay_started',
            status='in_progress',
            component='runtime',
            progress=50,
            timestamp=now_iso(),
        )
        assert event.event_type == 'replay_started'
        assert event.status == 'in_progress'
        assert event.progress == 50

    def test_routing_event_creation(self):
        """Test RoutingEvent creation."""
        event = RoutingEvent(
            event_type='route_selected',
            target='route_1',
            provider='provider_a',
            timestamp=now_iso(),
        )
        assert event.target == 'route_1'
        assert event.provider == 'provider_a'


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
            id='1',
            name='artifact1.txt',
            created_at=now_iso(),
            size=0,
            action='added',
            timestamp=now_iso(),
        )
        with pytest.raises(AttributeError):
            event.size = 1000

    def test_background_jobs_frozen(self):
        """Test BackgroundJobsEvent is frozen."""
        event = BackgroundJobsEvent(
            id='1',
            name='job1',
            status='running',
            started_at=now_iso(),
            completed_at=None,
            progress=0,
            error=None,
            timestamp=now_iso(),
        )
        with pytest.raises(AttributeError):
            event.progress = 5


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
            id='1',
            name='file.txt',
            created_at='2024-03-27T10:00:00Z',
            size=1024,
            action='added',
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
        deserialized = deserialize_event(json.dumps(event_dict))
        assert deserialized['type'] == 'runtime_summary'
        assert deserialized['data']['status'] == 'healthy'
        assert deserialized['data']['uptime'] == 3600

    def test_deserialize_artifacts_event(self):
        """Test deserializing ArtifactsEvent."""
        event_dict = {
            'type': 'artifacts',
            'data': {
                'id': '1',
                'name': 'file.txt',
                'created_at': '2024-03-27T10:00:00Z',
                'size': 1024,
                'action': 'added',
                'timestamp': '2024-03-27T10:00:00Z',
            }
        }
        deserialized = deserialize_event(json.dumps(event_dict))
        assert deserialized['type'] == 'artifacts'
        assert deserialized['data']['name'] == 'file.txt'
        assert deserialized['data']['size'] == 1024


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
            ArtifactsEvent('1', 'artifact.txt', ts, 0, 'added', ts),
            BackgroundJobsEvent('1', 'job1', 'running', ts, None, None, None, ts),
            PluginEvent('1', 'plugin1', '1.0.0', True, 'added', ts),
            DeterminismEvent('invariant_check', 'passed', 'runtime', ts),
            ReplayEvent('replay_started', 'in_progress', 'runtime', 0, ts),
            RoutingEvent('route_selected', 'route_1', None, ts),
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
            id='1',
            name='artifact1.txt',
            created_at='2024-03-27T10:00:00Z',
            size=1024,
            action='added',
            timestamp='2024-03-27T10:00:00Z',
        )
        result = event.to_dict()
        assert result['type'] == 'artifacts'
        assert result['data']['name'] == 'artifact1.txt'
        assert result['data']['action'] == 'added'

    def test_all_events_have_type_in_dict(self):
        """Test all events include type in to_dict()."""
        ts = now_iso()
        events = [
            (RuntimeSummaryEvent('healthy', 0, '1.0', 'prod', ts), 'runtime_summary'),
            (ArtifactsEvent('1', 'artifact.txt', ts, 0, 'added', ts), 'artifacts'),
            (BackgroundJobsEvent('1', 'job1', 'running', ts, None, None, None, ts), 'background_jobs'),
            (PluginEvent('1', 'plugin1', '1.0.0', True, 'added', ts), 'plugin'),
            (DeterminismEvent('invariant_check', 'passed', 'runtime', ts), 'determinism'),
            (ReplayEvent('replay_started', 'in_progress', 'runtime', 0, ts), 'replay'),
            (RoutingEvent('route_selected', 'route_1', None, ts), 'routing'),
        ]

        for event, expected_type in events:
            result = event.to_dict()
            assert result['type'] == expected_type


if __name__ == "__main__":
    pytest.main([__file__, "-v"])