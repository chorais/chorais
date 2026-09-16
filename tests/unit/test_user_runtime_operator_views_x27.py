"""
Unit tests for user_runtime operator_views and background_status modules.
"""

import pytest
from chorais.runtime.user_runtime.operator_views import (
    OperatorView,
    OperatorViewGenerator,
)
from chorais.runtime.user_runtime.background_status import (
    BackgroundExecutionStatus,
    BackgroundStatusManager,
)


class TestOperatorView:
    """Tests for OperatorView."""
    
    def test_creation(self):
        """Test creating operator view."""
        view = OperatorView(
            operator_name="scena-operator",
            operator_version="1.0.0",
            config={"timeout": 30},
            status="active",
        )
        
        assert view.operator_name == "scena-operator"
        assert view.operator_version == "1.0.0"
        assert view.status == "active"
    
    def test_with_error(self):
        """Test operator view with error."""
        view = OperatorView(
            operator_name="failing-op",
            operator_version="1.0.0",
            config={},
            status="error",
            error_message="Operator crashed",
        )
        
        assert view.error_message == "Operator crashed"
    
    def test_to_dict(self):
        """Test converting to dict."""
        view = OperatorView(
            operator_name="test-op",
            operator_version="2.0.0",
            config={"key": "value"},
            status="active",
        )
        
        data = view.to_dict()
        
        assert data["name"] == "test-op"
        assert data["version"] == "2.0.0"
        assert data["config"]["key"] == "value"


class TestOperatorViewGenerator:
    """Tests for OperatorViewGenerator."""
    
    def test_creation(self):
        """Test creating generator."""
        generator = OperatorViewGenerator()
        assert generator is not None
    
    def test_create_operator_view(self):
        """Test creating operator view."""
        generator = OperatorViewGenerator()
        view = generator.create_operator_view(
            operator_name="my-op",
            operator_version="1.0.0",
            config={"param": "value"},
        )
        
        assert view.operator_name == "my-op"
        assert view.status == "active"
    
    def test_human_readable(self):
        """Test human readable output."""
        generator = OperatorViewGenerator()
        view = generator.create_operator_view(
            operator_name="my-op",
            operator_version="1.0.0",
            config={"timeout": 30, "retries": 3},
        )
        
        human = generator.human_readable_operator_view(view)
        
        assert "my-op@1.0.0" in human
        assert "active" in human
        assert "timeout: 30" in human


class TestBackgroundExecutionStatus:
    """Tests for BackgroundExecutionStatus."""
    
    def test_creation(self):
        """Test creating status."""
        status = BackgroundExecutionStatus(
            job_id="job-123",
            chord_path="test.chord",
            status="running",
            progress_percent=50,
        )
        
        assert status.job_id == "job-123"
        assert status.progress_percent == 50
    
    def test_with_result(self):
        """Test status with result."""
        status = BackgroundExecutionStatus(
            job_id="job-123",
            chord_path="test.chord",
            status="success",
            progress_percent=100,
            result={"output": "Success"},
        )
        
        assert status.result["output"] == "Success"
    
    def test_with_error(self):
        """Test status with error."""
        status = BackgroundExecutionStatus(
            job_id="job-123",
            chord_path="test.chord",
            status="failure",
            progress_percent=50,
            error_message="Job failed",
        )
        
        assert status.error_message == "Job failed"
    
    def test_to_dict(self):
        """Test converting to dict."""
        status = BackgroundExecutionStatus(
            job_id="job-456",
            chord_path="complex.chord",
            status="running",
            progress_percent=75,
            duration_ms=150.0,
            eta_ms=50.0,
        )
        
        data = status.to_dict()
        
        assert data["job_id"] == "job-456"
        assert data["progress_percent"] == 75
        assert data["duration_ms"] == 150.0


class TestBackgroundStatusManager:
    """Tests for BackgroundStatusManager."""
    
    def test_creation(self):
        """Test creating manager."""
        manager = BackgroundStatusManager()
        assert len(manager.statuses) == 0
    
    def test_create_status(self):
        """Test creating status."""
        manager = BackgroundStatusManager()
        status = manager.create_status(
            job_id="job-1",
            chord_path="test.chord",
        )
        
        assert status.job_id == "job-1"
        assert status.status == "pending"
    
    def test_update_status(self):
        """Test updating status."""
        manager = BackgroundStatusManager()
        status = manager.create_status("job-1", "test.chord")
        
        updated = BackgroundExecutionStatus(
            job_id="job-1",
            chord_path="test.chord",
            status="running",
            progress_percent=50,
        )
        manager.update_status("job-1", updated)
        
        assert manager.get_status("job-1").status == "running"
    
    def test_get_status(self):
        """Test getting status."""
        manager = BackgroundStatusManager()
        status = manager.create_status("job-1", "test.chord")
        manager.update_status("job-1", status)
        
        retrieved = manager.get_status("job-1")
        
        assert retrieved is not None
        assert retrieved.job_id == "job-1"
    
    def test_get_nonexistent_status(self):
        """Test getting nonexistent status."""
        manager = BackgroundStatusManager()
        
        status = manager.get_status("nonexistent")
        
        assert status is None
    
    def test_list_statuses(self):
        """Test listing all statuses."""
        manager = BackgroundStatusManager()
        
        for i in range(3):
            status = manager.create_status(f"job-{i}", f"test-{i}.chord")
            manager.update_status(f"job-{i}", status)
        
        all_statuses = manager.list_statuses()
        
        assert len(all_statuses) == 3
    
    def test_human_readable_status(self):
        """Test human readable output."""
        manager = BackgroundStatusManager()
        status = BackgroundExecutionStatus(
            job_id="job-789",
            chord_path="complex.chord",
            status="running",
            progress_percent=60,
            duration_ms=120.0,
            eta_ms=80.0,
        )
        
        human = manager.human_readable_status(status)
        
        assert "job-789" in human
        assert "complex.chord" in human
        assert "running" in human
        assert "60%" in human
