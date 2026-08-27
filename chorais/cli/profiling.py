"""
CLI Profiling Layer for CEIT‑2.8.0.

Provides execution profiling, timing analysis, and performance reporting.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any, Callable, Mapping, Optional


@dataclass(frozen=False, slots=True)
class ProfileEntry:
    """Profile entry for a function/operation."""
    
    name: str
    """Operation name."""
    
    count: int = 0
    """Number of invocations."""
    
    total_ms: float = 0.0
    """Total time in milliseconds."""
    
    min_ms: float = float('inf')
    """Minimum time in milliseconds."""
    
    max_ms: float = 0.0
    """Maximum time in milliseconds."""
    
    def add_timing(self, duration_ms: float) -> None:
        """Add a timing measurement."""
        self.count += 1
        self.total_ms += duration_ms
        self.min_ms = min(self.min_ms, duration_ms)
        self.max_ms = max(self.max_ms, duration_ms)
    
    @property
    def avg_ms(self) -> float:
        """Average time in milliseconds."""
        if self.count == 0:
            return 0.0
        return self.total_ms / self.count
    
    def to_dict(self) -> Mapping[str, Any]:
        """Convert to dictionary."""
        return {
            "name": self.name,
            "count": self.count,
            "total_ms": self.total_ms,
            "avg_ms": self.avg_ms,
            "min_ms": self.min_ms if self.min_ms != float('inf') else 0.0,
            "max_ms": self.max_ms,
        }


class ProfileContext:
    """Context manager for profiling."""
    
    def __init__(self, profiler: Profiler, name: str):
        """
        Initialize context.
        
        Args:
            profiler: Profiler instance
            name: Operation name
        """
        self.profiler = profiler
        self.name = name
        self.start_time = 0.0
    
    def __enter__(self) -> ProfileContext:
        """Enter context."""
        self.start_time = time.time()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """Exit context."""
        duration_ms = (time.time() - self.start_time) * 1000
        self.profiler.record(self.name, duration_ms)


class Profiler:
    """Execution profiler."""
    
    def __init__(self):
        """Initialize profiler."""
        self.entries: dict[str, ProfileEntry] = {}
    
    def profile(self, name: str) -> ProfileContext:
        """
        Create profiling context.
        
        Args:
            name: Operation name
            
        Returns:
            Profile context
        """
        return ProfileContext(self, name)
    
    def record(self, name: str, duration_ms: float) -> None:
        """
        Record a timing.
        
        Args:
            name: Operation name
            duration_ms: Duration in milliseconds
        """
        if name not in self.entries:
            self.entries[name] = ProfileEntry(name=name)
        self.entries[name].add_timing(duration_ms)
    
    def get_report(self) -> Mapping[str, Any]:
        """
        Get profiling report.
        
        Returns:
            Report dictionary
        """
        entries = sorted(
            self.entries.values(),
            key=lambda e: e.total_ms,
            reverse=True,
        )
        
        total_ms = sum(e.total_ms for e in entries)
        
        return {
            "total_ms": total_ms,
            "entries": [e.to_dict() for e in entries],
        }
    
    def print_report(self) -> None:
        """Print profiling report."""
        report = self.get_report()
        total_ms = report["total_ms"]
        
        print("\n=== Profiling Report ===")
        print(f"Total Time: {total_ms:.2f}ms\n")
        
        if not report["entries"]:
            print("No profiling data")
            return
        
        print(f"{'Operation':<40} {'Count':>6} {'Total':>10} {'Avg':>10} {'Min':>10} {'Max':>10}")
        print("-" * 90)
        
        for entry in report["entries"]:
            name = entry["name"][:40].ljust(40)
            count = str(entry["count"]).rjust(6)
            total = f"{entry['total_ms']:>9.2f}ms"
            avg = f"{entry['avg_ms']:>9.2f}ms"
            min_ms = f"{entry['min_ms']:>9.2f}ms"
            max_ms = f"{entry['max_ms']:>9.2f}ms"
            
            print(f"{name} {count} {total} {avg} {min_ms} {max_ms}")


class RoutingProfiler:
    """Profiler for routing layer operations."""
    
    def __init__(self):
        """Initialize routing profiler."""
        self.profiler = Profiler()
    
    def profile_route_planner(self) -> ProfileContext:
        """Profile route planner."""
        return self.profiler.profile("route_planner")
    
    def profile_route_scorer(self) -> ProfileContext:
        """Profile route scorer."""
        return self.profiler.profile("route_scorer")
    
    def profile_governance_validator(self) -> ProfileContext:
        """Profile governance validator."""
        return self.profiler.profile("governance_validator")
    
    def profile_provenance_sealer(self) -> ProfileContext:
        """Profile provenance sealer."""
        return self.profiler.profile("provenance_sealer")
    
    def profile_registry_bridge(self) -> ProfileContext:
        """Profile registry bridge."""
        return self.profiler.profile("registry_bridge")
    
    def profile_execution_plan(self) -> ProfileContext:
        """Profile execution plan."""
        return self.profiler.profile("execution_plan")
    
    def get_report(self) -> Mapping[str, Any]:
        """Get profiling report."""
        return self.profiler.get_report()
    
    def print_report(self) -> None:
        """Print profiling report."""
        self.profiler.print_report()


class ExecutionProfiler:
    """Profiler for full execution operations."""
    
    def __init__(self):
        """Initialize execution profiler."""
        self.profiler = Profiler()
    
    def profile_load_chord(self) -> ProfileContext:
        """Profile chord loading."""
        return self.profiler.profile("load_chord")
    
    def profile_parse_ir(self) -> ProfileContext:
        """Profile IR parsing."""
        return self.profiler.profile("parse_ir")
    
    def profile_route_execution(self) -> ProfileContext:
        """Profile route execution."""
        return self.profiler.profile("route_execution")
    
    def profile_unified_runtime(self) -> ProfileContext:
        """Profile unified runtime."""
        return self.profiler.profile("unified_runtime")
    
    def profile_governance_check(self) -> ProfileContext:
        """Profile governance check."""
        return self.profiler.profile("governance_check")
    
    def profile_provenance_collection(self) -> ProfileContext:
        """Profile provenance collection."""
        return self.profiler.profile("provenance_collection")
    
    def profile_registry_update(self) -> ProfileContext:
        """Profile registry update."""
        return self.profiler.profile("registry_update")
    
    def get_report(self) -> Mapping[str, Any]:
        """Get profiling report."""
        return self.profiler.get_report()
    
    def print_report(self) -> None:
        """Print profiling report."""
        self.profiler.print_report()
