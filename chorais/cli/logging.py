"""
CLI Logging Layer for CEIT‑2.8.0.

Provides enhanced logging with execution timings and substrate layer summaries.
"""

from __future__ import annotations

import logging
import time
from dataclasses import dataclass, field
from typing import Any, Mapping, Optional

from chorais.cli.output import CliFormatter, get_formatter


@dataclass(frozen=False, slots=True)
class ExecutionTiming:
    """Execution timing for a phase."""
    
    phase: str
    """Phase name."""
    
    start_time: float = field(default_factory=time.time)
    """Start time."""
    
    end_time: Optional[float] = None
    """End time."""
    
    def finish(self) -> None:
        """Mark phase as finished."""
        self.end_time = time.time()
    
    @property
    def duration_ms(self) -> float:
        """Get duration in milliseconds."""
        if self.end_time is None:
            return (time.time() - self.start_time) * 1000
        return (self.end_time - self.start_time) * 1000
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "phase": self.phase,
            "duration_ms": self.duration_ms,
        }


@dataclass(frozen=False, slots=True)
class DeterminismSummary:
    """Determinism analysis summary."""
    
    confidence: float = 0.0
    """Determinism confidence (0.0-1.0)."""
    
    gates_passed: int = 0
    """Number of determinism gates passed."""
    
    gates_failed: int = 0
    """Number of determinism gates failed."""
    
    status: str = "unknown"
    """Status: passed, failed, warning."""
    
    details: dict[str, Any] = field(default_factory=dict)
    """Additional details."""
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "confidence": self.confidence,
            "gates_passed": self.gates_passed,
            "gates_failed": self.gates_failed,
            "status": self.status,
            **self.details,
        }


@dataclass(frozen=False, slots=True)
class ReplaySummary:
    """Replay equivalence summary."""
    
    confidence: float = 0.0
    """Replay confidence (0.0-1.0)."""
    
    traces_aligned: int = 0
    """Number of aligned traces."""
    
    traces_mismatched: int = 0
    """Number of mismatched traces."""
    
    status: str = "unknown"
    """Status: aligned, diverged, unknown."""
    
    details: dict[str, Any] = field(default_factory=dict)
    """Additional details."""
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "confidence": self.confidence,
            "traces_aligned": self.traces_aligned,
            "traces_mismatched": self.traces_mismatched,
            "status": self.status,
            **self.details,
        }


@dataclass(frozen=False, slots=True)
class GovernanceSummary:
    """Governance analysis summary."""
    
    confidence: float = 0.0
    """Governance confidence (0.0-1.0)."""
    
    decisions_approved: int = 0
    """Number of approved decisions."""
    
    decisions_rejected: int = 0
    """Number of rejected decisions."""
    
    posture: str = "unknown"
    """Governance posture: strict, permissive, advisory."""
    
    status: str = "unknown"
    """Status: compliant, violated."""
    
    details: dict[str, Any] = field(default_factory=dict)
    """Additional details."""
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "confidence": self.confidence,
            "decisions_approved": self.decisions_approved,
            "decisions_rejected": self.decisions_rejected,
            "posture": self.posture,
            "status": self.status,
            **self.details,
        }


@dataclass(frozen=False, slots=True)
class ProvenanceSummary:
    """Provenance lineage summary."""
    
    confidence: float = 0.0
    """Provenance confidence (0.0-1.0)."""
    
    lineages_sealed: int = 0
    """Number of sealed lineages."""
    
    lineages_drifted: int = 0
    """Number of drifted lineages."""
    
    status: str = "unknown"
    """Status: sealed, drifted."""
    
    details: dict[str, Any] = field(default_factory=dict)
    """Additional details."""
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "confidence": self.confidence,
            "lineages_sealed": self.lineages_sealed,
            "lineages_drifted": self.lineages_drifted,
            "status": self.status,
            **self.details,
        }


@dataclass(frozen=False, slots=True)
class RegistrySummary:
    """Registry consistency summary."""
    
    confidence: float = 0.0
    """Registry confidence (0.0-1.0)."""
    
    partitions_consistent: int = 0
    """Number of consistent partitions."""
    
    partitions_diverged: int = 0
    """Number of diverged partitions."""
    
    status: str = "unknown"
    """Status: consistent, diverged."""
    
    details: dict[str, Any] = field(default_factory=dict)
    """Additional details."""
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "confidence": self.confidence,
            "partitions_consistent": self.partitions_consistent,
            "partitions_diverged": self.partitions_diverged,
            "status": self.status,
            **self.details,
        }


@dataclass(frozen=False, slots=True)
class RoutingSummary:
    """Routing decision summary."""
    
    confidence: float = 0.0
    """Routing confidence (0.0-1.0)."""
    
    routes_approved: int = 0
    """Number of approved routes."""
    
    routes_rejected: int = 0
    """Number of rejected routes."""
    
    envelope_hash: str = ""
    """Envelope hash."""
    
    details: dict[str, Any] = field(default_factory=dict)
    """Additional details."""
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "confidence": self.confidence,
            "routes_approved": self.routes_approved,
            "routes_rejected": self.routes_rejected,
            "envelope_hash": self.envelope_hash,
            **self.details,
        }


@dataclass(frozen=False, slots=True)
class ExecutionLog:
    """Complete execution log."""
    
    command: str
    """Command name."""
    
    status: str = "unknown"
    """Execution status: success, failure, timeout."""
    
    timings: dict[str, ExecutionTiming] = field(default_factory=dict)
    """Execution timings by phase."""
    
    determinism: DeterminismSummary = field(default_factory=DeterminismSummary)
    """Determinism summary."""
    
    replay: ReplaySummary = field(default_factory=ReplaySummary)
    """Replay summary."""
    
    governance: GovernanceSummary = field(default_factory=GovernanceSummary)
    """Governance summary."""
    
    provenance: ProvenanceSummary = field(default_factory=ProvenanceSummary)
    """Provenance summary."""
    
    registry: RegistrySummary = field(default_factory=RegistrySummary)
    """Registry summary."""
    
    routing: RoutingSummary = field(default_factory=RoutingSummary)
    """Routing summary."""
    
    error_message: Optional[str] = None
    """Error message if failed."""
    
    def add_timing(self, phase: str) -> ExecutionTiming:
        """Add a timing phase."""
        timing = ExecutionTiming(phase=phase)
        self.timings[phase] = timing
        return timing
    
    def total_duration_ms(self) -> float:
        """Get total duration in milliseconds."""
        if not self.timings:
            return 0.0
        start = min(t.start_time for t in self.timings.values())
        end = max(t.end_time or time.time() for t in self.timings.values())
        return (end - start) * 1000
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "command": self.command,
            "status": self.status,
            "total_duration_ms": self.total_duration_ms(),
            "timings": {k: v.to_dict() for k, v in self.timings.items()},
            "determinism": self.determinism.to_dict(),
            "replay": self.replay.to_dict(),
            "governance": self.governance.to_dict(),
            "provenance": self.provenance.to_dict(),
            "registry": self.registry.to_dict(),
            "routing": self.routing.to_dict(),
            "error_message": self.error_message,
        }


class CliLogger:
    """Enhanced CLI logger."""
    
    def __init__(self, formatter: Optional[CliFormatter] = None):
        """
        Initialize logger.
        
        Args:
            formatter: CLI formatter (uses global if not provided)
        """
        self.formatter = formatter or get_formatter()
        self.logger = logging.getLogger("chorais.cli")
    
    def info(self, message: str) -> None:
        """Log info message."""
        formatted = self.formatter.info(message)
        self.logger.info(formatted)
    
    def error(self, message: str) -> None:
        """Log error message."""
        formatted = self.formatter.error(message)
        self.logger.error(formatted)
    
    def warning(self, message: str) -> None:
        """Log warning message."""
        formatted = self.formatter.warning(message)
        self.logger.warning(formatted)
    
    def success(self, message: str) -> None:
        """Log success message."""
        formatted = self.formatter.success(message)
        self.logger.info(formatted)
    
    def debug(self, message: str) -> None:
        """Log debug message."""
        formatted = self.formatter.debug(message)
        self.logger.debug(formatted)
    
    def print_summary(self, log: ExecutionLog) -> None:
        """
        Print execution summary.
        
        Args:
            log: Execution log
        """
        fmt = self.formatter
        
        print("\n" + fmt.bold("=== Execution Summary ==="))
        print(f"Command: {fmt.info(log.command)}")
        print(f"Status: {fmt.success(log.status) if log.status == 'success' else fmt.error(log.status)}")
        print(f"Total Duration: {fmt.info(f'{log.total_duration_ms():.2f}ms')}")
        
        if log.timings:
            print("\n" + fmt.bold("Timings:"))
            for phase, timing in sorted(log.timings.items()):
                print(f"  {phase}: {fmt.dim(f'{timing.duration_ms:.2f}ms')}")
        
        print("\n" + fmt.bold("Determinism:"))
        det = log.determinism
        print(f"  Confidence: {fmt.determinism(f'{det.confidence:.1%}')}")
        print(f"  Status: {fmt.determinism(det.status)}")
        
        print("\n" + fmt.bold("Replay:"))
        rep = log.replay
        print(f"  Confidence: {fmt.replay(f'{rep.confidence:.1%}')}")
        print(f"  Status: {fmt.replay(rep.status)}")
        
        print("\n" + fmt.bold("Governance:"))
        gov = log.governance
        print(f"  Confidence: {fmt.governance(f'{gov.confidence:.1%}')}")
        print(f"  Posture: {fmt.governance(gov.posture)}")
        print(f"  Status: {fmt.governance(gov.status)}")
        
        print("\n" + fmt.bold("Provenance:"))
        prov = log.provenance
        print(f"  Confidence: {fmt.provenance(f'{prov.confidence:.1%}')}")
        print(f"  Status: {fmt.provenance(prov.status)}")
        
        print("\n" + fmt.bold("Registry:"))
        reg = log.registry
        print(f"  Confidence: {fmt.registry(f'{reg.confidence:.1%}')}")
        print(f"  Status: {fmt.registry(reg.status)}")
        
        print("\n" + fmt.bold("Routing:"))
        rout = log.routing
        print(f"  Confidence: {fmt.routing(f'{rout.confidence:.1%}')}")
        print(f"  Envelope Hash: {fmt.routing(rout.envelope_hash[:16] if rout.envelope_hash else 'N/A')}")
        
        if log.error_message:
            print("\n" + fmt.bold("Error:"))
            print(fmt.error(f"  {log.error_message}"))
