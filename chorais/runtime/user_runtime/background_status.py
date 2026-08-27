"""
Background execution status for Sutarti jobs.

Shows status of background chord executions.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Optional


@dataclass(frozen=True, slots=True)
class BackgroundExecutionStatus:
    """Status of a background chord execution."""
    
    job_id: str
    """Job ID."""
    
    chord_path: str
    """Path to chord file."""
    
    status: str
    """Status: pending|running|success|failure."""
    
    progress_percent: int
    """Progress percentage (0-100)."""
    
    duration_ms: Optional[float] = None
    """Duration so far."""
    
    eta_ms: Optional[float] = None
    """Estimated time remaining."""
    
    error_message: Optional[str] = None
    """Error message if failed."""
    
    result: Optional[dict[str, Any]] = None
    """Result if completed."""
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dict."""
        return {
            "job_id": self.job_id,
            "chord_path": self.chord_path,
            "status": self.status,
            "progress_percent": self.progress_percent,
            "duration_ms": self.duration_ms,
            "eta_ms": self.eta_ms,
            "error": self.error_message,
            "result": self.result,
        }


class BackgroundStatusManager:
    """Manage background execution status."""
    
    def __init__(self):
        """Initialize status manager."""
        self.statuses: dict[str, BackgroundExecutionStatus] = {}
    
    def create_status(
        self,
        job_id: str,
        chord_path: str,
        status: str = "pending",
    ) -> BackgroundExecutionStatus:
        """Create background status."""
        return BackgroundExecutionStatus(
            job_id=job_id,
            chord_path=chord_path,
            status=status,
            progress_percent=0,
        )
    
    def update_status(
        self,
        job_id: str,
        status: BackgroundExecutionStatus,
    ) -> None:
        """Update status."""
        self.statuses[job_id] = status
    
    def get_status(self, job_id: str) -> Optional[BackgroundExecutionStatus]:
        """Get status by job ID."""
        return self.statuses.get(job_id)
    
    def list_statuses(self) -> list[BackgroundExecutionStatus]:
        """List all statuses."""
        return list(self.statuses.values())
    
    def human_readable_status(self, status: BackgroundExecutionStatus) -> str:
        """Format status as human-readable text."""
        lines = []
        
        lines.append(f"Background Job: {status.job_id}")
        lines.append(f"Chord: {status.chord_path}")
        lines.append(f"Status: {status.status}")
        lines.append(f"Progress: {status.progress_percent}%")
        
        if status.duration_ms:
            lines.append(f"Duration: {status.duration_ms:.2f}ms")
        
        if status.eta_ms:
            lines.append(f"ETA: {status.eta_ms:.2f}ms")
        
        if status.error_message:
            lines.append(f"Error: {status.error_message}")
        
        return "\n".join(lines)
