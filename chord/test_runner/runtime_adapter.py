"""Runtime adapter for the Chord test-runner scaffold."""

from __future__ import annotations

from chorais.runtime.context_builder import build_runtime_context
from chorais.runtime.runtime_loop import RuntimeResult

from chord.bootstrap.run_chord import run_chord_source


def execute_runtime(
    source: str,
    *,
    canonical_scena: object,
    filename: str | None = None,
    mode: str = "test",
) -> RuntimeResult:
    """Execute runtime using existing Chorais runtime and Chord bootstrap APIs.

    TODO: Replace bootstrap delegation with direct runtime-loop wiring once
    test-runner-specific runtime policy controls are defined.
    """
    # TODO: Use ``mode`` for runtime policy variants when introduced.
    _ = mode

    # Early-stage runtime surface check via canonical runtime context build.
    build_runtime_context(canonical_scena, filename=filename)

    # Delegate full runtime execution to existing bootstrap entrypoint.
    return run_chord_source(source, filename=filename)
