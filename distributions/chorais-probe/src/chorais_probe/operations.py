"""System Probe operations — independent shell-subprocess execution.

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 §8.

Contract (binding):

- Each declared operation executes through an independent shell subprocess.
  The Python adapter never replaces the shell implementation with equivalent
  in-process Python behaviour (§8.1).
- Only the four declared operations exist: ``system_name``, ``greet``,
  ``read_fixture``, ``delayed_echo`` (§8 operation table). Any other
  operation name fails loudly — never a synthetic or silent result (SP-09).
- Argument types are validated fail-closed; unexpected arguments are rejected
  loudly rather than silently dropped (EBC-1A no-silent-disappearance).
- ``delayed_echo`` is bounded and sequentially invocable only; parallel
  fan-out, joins and cancellation belong to WS-4 (§8.3, SP-13/SP-14).
- Subprocess argv is always a fixed command form with caller values passed as
  argument-list entries — never interpolated into a shell string, so no
  arbitrary shell command can be constructed from caller input (§8.2).
- Caller-controlled file paths are rejected: the fixture path is derived from
  the packaged plugin resources (§8.2).
- Subprocess exit status is preserved: a non-zero exit fails loudly carrying
  stdout/stderr evidence (§8.2).
"""

from __future__ import annotations

import subprocess
from importlib.resources import files
from pathlib import Path
from typing import Any, Mapping

__all__ = [
    "MAX_DELAY_SECONDS",
    "OPERATIONS",
    "ProbeExecutionError",
    "ProbeOperationError",
    "execute_operation",
]

# Declared operation vocabulary (§8). Unlisted names fail closed.
OPERATIONS: tuple[str, ...] = ("system_name", "greet", "read_fixture", "delayed_echo")

# Bounded delay for delayed_echo (§8.3). WS-4 may revisit; WS-1 keeps this hard.
MAX_DELAY_SECONDS = 10.0
# Subprocess wall-clock guard: bounded margin above any permitted delay.
_SUBPROCESS_TIMEOUT_MARGIN_SECONDS = 5.0


class ProbeOperationError(RuntimeError):
    """Raised when an invocation fails validation or declared-operation bounds."""


class ProbeExecutionError(ProbeOperationError):
    """Raised when a subprocess fails; carries exit status and stream evidence."""


def _require_operation(operation: Any) -> str:
    if not isinstance(operation, str) or not operation.strip():
        raise ProbeOperationError(
            f"operation must be a non-empty string naming one of {list(OPERATIONS)}; "
            f"got {type(operation).__name__} {operation!r} (fail-closed; SP-09)"
        )
    if operation not in OPERATIONS:
        raise ProbeOperationError(
            f"unknown operation {operation!r}; declared operations are {list(OPERATIONS)} "
            "(explicit failure, never silent success — SP-09)"
        )
    return operation


def _require_no_arguments(arguments: Mapping[str, Any], *, operation: str) -> None:
    if arguments:
        raise ProbeOperationError(
            f"operation {operation!r} takes no arguments; received {sorted(arguments)} "
            "(unexpected arguments fail closed — EBC-1A)"
        )


def _validated_greet_value(arguments: Mapping[str, Any]) -> str:
    unexpected = sorted(set(arguments) - {"value"})
    if unexpected:
        raise ProbeOperationError(
            f"greet received unexpected arguments {unexpected} (fail-closed — EBC-1A)"
        )
    value = arguments.get("value")
    if not isinstance(value, str):
        raise ProbeOperationError(
            f"greet requires exactly one string argument 'value'; got "
            f"{type(value).__name__} {value!r} (typed fail-closed validation — §8.2)"
        )
    return value


def _validated_delayed_echo_arguments(arguments: Mapping[str, Any]) -> tuple[str, float]:
    unexpected = sorted(set(arguments) - {"identifier", "delay"})
    if unexpected:
        raise ProbeOperationError(
            f"delayed_echo received unexpected arguments {unexpected} (fail-closed — EBC-1A)"
        )
    missing = sorted({"identifier", "delay"} - set(arguments))
    if missing:
        raise ProbeOperationError(
            f"delayed_echo requires 'identifier' and 'delay'; missing {missing} (fail-closed — EBC-1A)"
        )
    identifier = arguments["identifier"]
    if not isinstance(identifier, str):
        raise ProbeOperationError(
            f"delayed_echo 'identifier' must be a string; got {type(identifier).__name__} "
            f"{identifier!r} (typed fail-closed validation — §8.2)"
        )
    delay = arguments["delay"]
    # bool is an int subclass; a boolean delay is a type error, not a 0/1 delay.
    if isinstance(delay, bool) or not isinstance(delay, (int, float)):
        raise ProbeOperationError(
            f"delayed_echo 'delay' must be a number; got {type(delay).__name__} {delay!r} "
            "(typed fail-closed validation — §8.2)"
        )
    if not 0.0 <= float(delay) <= MAX_DELAY_SECONDS:
        raise ProbeOperationError(
            f"delayed_echo 'delay' {delay!r} is outside the bounded range "
            f"[0, {MAX_DELAY_SECONDS}] (bounded delayed execution — §8.3, SP-12)"
        )
    return identifier, float(delay)


def _fixture_path() -> Path:
    """Derive the fixed fixture path from packaged resources.

    The path is package-derived and never caller-controlled (§8.2).
    """
    return Path(str(files("chorais_probe").joinpath("data/probe_fixture.txt")))


def _run(argv: list[str], *, timeout_seconds: float) -> str:
    """Run one independent shell subprocess with a fixed argv form.

    ``shell`` is never set: caller values travel as argv entries, so no
    caller input can change the executed command (§8.2).
    """
    try:
        completed = subprocess.run(
            argv,
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
            shell=False,
            check=False,
        )
    except subprocess.TimeoutExpired as exc:
        raise ProbeExecutionError(
            f"subprocess timed out after {timeout_seconds}s: {argv[0]!r} "
            "(failure evidence preserved — §8.2)"
        ) from exc
    except OSError as exc:
        raise ProbeExecutionError(
            f"subprocess could not be started for {argv[0]!r}: {exc} "
            "(failure evidence preserved — §8.2)"
        ) from exc
    if completed.returncode != 0:
        raise ProbeExecutionError(
            f"subprocess {argv[0]!r} exited with status {completed.returncode}; "
            f"stdout={completed.stdout!r} stderr={completed.stderr!r} "
            "(exit status preserved — §8.2)"
        )
    return completed.stdout


def execute_operation(operation: Any, arguments: Mapping[str, Any] | None) -> str:
    """Execute one declared operation through an independent shell subprocess.

    Returns the subprocess stdout. Argument validation is fail-closed and
    typed; unknown operations fail loudly (SP-09). Caller values are passed
    as argv entries against fixed command forms.
    """
    op = _require_operation(operation)
    if arguments is not None and not isinstance(arguments, Mapping):
        raise ProbeOperationError(
            f"operation {op!r} arguments must be a mapping; got {type(arguments).__name__} "
            "(fail-closed; EBC-1A)"
        )
    args: Mapping[str, Any] = dict(arguments or {})

    if op == "system_name":
        _require_no_arguments(args, operation=op)
        # Fixed form: `uname -s` derives the system name (§8 operation table).
        return _run(["uname", "-s"], timeout_seconds=_SUBPROCESS_TIMEOUT_MARGIN_SECONDS).strip()

    if op == "greet":
        value = _validated_greet_value(args)
        # Fixed form: `printf 'Hello %s' <value>` — the exact authored string
        # reaches the subprocess as an argv entry (SP-03 argument fidelity).
        return _run(["printf", "Hello %s", value], timeout_seconds=_SUBPROCESS_TIMEOUT_MARGIN_SECONDS)

    if op == "read_fixture":
        _require_no_arguments(args, operation=op)
        # Fixed form: `cat <packaged-fixture-path>`. The path is derived from
        # packaged plugin resources, never from caller input (§8.2, SP-04).
        return _run(["cat", str(_fixture_path())], timeout_seconds=_SUBPROCESS_TIMEOUT_MARGIN_SECONDS)

    # op == "delayed_echo"
    identifier, delay = _validated_delayed_echo_arguments(args)
    # Sequential bounded wait, then emit the exact identifier. Two fixed-form
    # subprocesses (`sleep <delay>`, `printf %s <identifier>`); no shell
    # interpolation of caller values (§8.2, §8.3, SP-12).
    _run(["sleep", str(delay)], timeout_seconds=delay + _SUBPROCESS_TIMEOUT_MARGIN_SECONDS)
    return _run(["printf", "%s", identifier], timeout_seconds=_SUBPROCESS_TIMEOUT_MARGIN_SECONDS)
