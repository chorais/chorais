"""Trace generation and step-through debugger support for Chord pipeline.

Implements trace collection for all pipeline stages, with support for
interactive step-through debugging and deterministic trace structure.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Optional


@dataclass
class TraceEntry:
    """A single entry in the execution trace."""

    timestamp: str
    stage: str
    event_type: str  # "start", "end", "step", "checkpoint"
    message: str
    data: dict[str, Any] = field(default_factory=dict)
    error: Optional[str] = None


@dataclass
class ExecutionTrace:
    """Complete execution trace for all pipeline stages."""

    source_file: str
    start_time: str
    end_time: Optional[str] = None
    entries: list[TraceEntry] = field(default_factory=list)
    stages: dict[str, dict[str, Any]] = field(default_factory=dict)

    def add_entry(
        self,
        stage: str,
        event_type: str,
        message: str,
        data: Optional[dict[str, Any]] = None,
        error: Optional[str] = None,
    ) -> None:
        """Add an entry to the trace."""
        entry = TraceEntry(
            timestamp=datetime.now().isoformat(),
            stage=stage,
            event_type=event_type,
            message=message,
            data=data or {},
            error=error,
        )
        self.entries.append(entry)

    def mark_stage_start(self, stage: str, **kwargs: Any) -> None:
        """Mark the start of a pipeline stage."""
        self.stages[stage] = {
            "start_time": datetime.now().isoformat(),
            "status": "running",
            "data": kwargs,
        }
        self.add_entry(stage, "start", f"Stage '{stage}' started")

    def mark_stage_end(self, stage: str, success: bool = True, **kwargs: Any) -> None:
        """Mark the end of a pipeline stage."""
        if stage in self.stages:
            self.stages[stage]["end_time"] = datetime.now().isoformat()
            self.stages[stage]["status"] = "completed" if success else "failed"
            self.stages[stage]["result"] = kwargs

        event_type = "end"
        message = f"Stage '{stage}' completed" if success else f"Stage '{stage}' failed"
        self.add_entry(stage, event_type, message, data=kwargs)

    def add_checkpoint(self, stage: str, checkpoint_name: str, data: dict[str, Any]) -> None:
        """Add a checkpoint within a stage."""
        self.add_entry(
            stage,
            "checkpoint",
            f"Checkpoint: {checkpoint_name}",
            data=data,
        )

    def add_diagnostic(self, stage: str, diagnostic: dict[str, Any]) -> None:
        """Add diagnostic information for a stage."""
        self.add_entry(
            stage,
            "diagnostic",
            f"Diagnostic data for {stage}",
            data=diagnostic,
        )

    def to_dict(self) -> dict[str, Any]:
        """Convert trace to a dictionary."""
        return {
            "source_file": self.source_file,
            "start_time": self.start_time,
            "end_time": self.end_time,
            "entries": [asdict(entry) for entry in self.entries],
            "stages": self.stages,
        }

    def to_json(self) -> str:
        """Convert trace to JSON string (deterministic)."""
        return json.dumps(self.to_dict(), sort_keys=True, indent=2)

    def save(self, output_path: Path) -> None:
        """Save trace to a JSON file."""
        self.end_time = datetime.now().isoformat()
        output_path.write_text(self.to_json(), encoding="utf-8")


class TraceCollector:
    """Collect trace information during pipeline execution."""

    def __init__(self, source_file: str) -> None:
        """Initialize the trace collector.
        
        Args:
            source_file: Path to the source file being traced.
        """
        self.trace = ExecutionTrace(
            source_file=source_file,
            start_time=datetime.now().isoformat(),
        )

    def get_trace(self) -> ExecutionTrace:
        """Get the current trace."""
        return self.trace

    def save_trace(self, output_path: Path) -> None:
        """Save the trace to a file."""
        self.trace.save(output_path)


class StepThroughDebugger:
    """Interactive step-through debugger for pipeline stages.
    
    Allows pausing execution at checkpoints and inspecting intermediate state.
    """

    def __init__(self, trace: ExecutionTrace, interactive: bool = False) -> None:
        """Initialize the debugger.
        
        Args:
            trace: The execution trace to debug.
            interactive: If True, prompt user at each checkpoint.
        """
        self.trace = trace
        self.interactive = interactive
        self.current_index = 0
        self.breakpoints: set[str] = set()

    def set_breakpoint(self, stage: str) -> None:
        """Set a breakpoint on a specific stage."""
        self.breakpoints.add(stage)

    def run(self) -> None:
        """Run the debugger (interactive or automated)."""
        for idx, entry in enumerate(self.trace.entries):
            self.current_index = idx

            # Check if we should break here
            if entry.stage in self.breakpoints or (
                self.interactive and entry.event_type == "checkpoint"
            ):
                self._print_state(entry)
                if self.interactive:
                    self._interactive_prompt()

    def _print_state(self, entry: TraceEntry) -> None:
        """Print the current execution state."""
        print(f"\n[DEBUG] {entry.stage} @ {entry.timestamp}")
        print(f"  Event: {entry.event_type}")
        print(f"  Message: {entry.message}")
        if entry.data:
            print(f"  Data: {json.dumps(entry.data, indent=4)}")
        if entry.error:
            print(f"  Error: {entry.error}")

    def _interactive_prompt(self) -> None:
        """Show an interactive prompt."""
        print("\n[DEBUG] Paused at checkpoint. Options: (c)ontinue, (n)ext, (s)tack, (q)uit")
        while True:
            try:
                command = input("debug> ").strip().lower()
                if command in ("c", "continue"):
                    break
                elif command in ("n", "next"):
                    break
                elif command in ("s", "stack"):
                    self._print_stack()
                elif command in ("q", "quit"):
                    raise KeyboardInterrupt("User exited debugger")
                else:
                    print("Unknown command. Try: c, n, s, q")
            except (EOFError, KeyboardInterrupt):
                raise

    def _print_stack(self) -> None:
        """Print the trace stack (previous entries)."""
        if self.current_index == 0:
            print("[DEBUG] At start of trace")
            return

        print(f"\n[DEBUG] Trace stack (showing last 5 entries):")
        start_idx = max(0, self.current_index - 5)
        for idx in range(start_idx, self.current_index + 1):
            entry = self.trace.entries[idx]
            marker = ">>>" if idx == self.current_index else "   "
            print(
                f"{marker} [{entry.stage}] {entry.event_type}: {entry.message}"
            )
