"""Console reporting utilities for the Chord test-runner scaffold."""

from __future__ import annotations

import json
from typing import Any, Mapping, TextIO

from chord.cli_helpers import CliOutputFormatter


class Reporter:
    """Small terminal reporter with optional ANSI coloring."""

    def __init__(self, *, no_color: bool = False, stream: TextIO | None = None) -> None:
        self._formatter = CliOutputFormatter(no_color=no_color, stream=stream)

    def stage(self, name: str) -> None:
        self._formatter.stage(name)

    def info(self, message: str) -> None:
        self._formatter.info(message)

    def success(self, message: str) -> None:
        self._formatter.success(message)

    def warn(self, message: str) -> None:
        self._formatter.warn(message)

    def error(self, message: str) -> None:
        self._formatter.error(message)

    def report_run_result(
        self,
        payload: dict[str, object],
        *,
        scena_outputs: Mapping[str, Any] | None = None,
        output_format: str | None = None,
    ) -> None:
        """Render run-mode output payload.

        WS3-D D5 (addendum WS3-D-OUTPUT-01): when the executed composition
        declares scena-level outputs, the printed presentation carries the
        declared outputs resolved from the canonical runtime result:

        - default / ``--output json`` / ``--output yaml``: additive
          top-level ``outputs`` key on the PRINTED payload only (the
          canonical payload used for exit decisions is never modified),
          plus ``outputs_failures`` when any declared output did not
          resolve. ``--output yaml`` serialises the same payload as YAML.
        - ``--output text``: a dedicated human-readable OUTPUTS block.

        The presentation never re-resolves references: values come only
        from the canonical resolved runtime result. Compositions without
        declared outputs render exactly as before (byte-identical; OB-15).
        """
        if not scena_outputs:
            self._formatter.json(payload)
            return

        runtime_payload = payload.get("runtime_result")
        if not isinstance(runtime_payload, Mapping):
            runtime_payload = payload
        presentation = _declared_output_presentation(runtime_payload, scena_outputs)

        if str(output_format or "") == "text":
            self._print_outputs_text_block(presentation)
            return

        printed = dict(payload)
        printed["outputs"] = presentation["resolved"]
        if presentation["failures"]:
            printed["outputs_failures"] = presentation["failures"]
        if str(output_format or "") == "yaml":
            try:
                import yaml
            except ImportError as exc:
                # Fail-explicit (WS3-D-H4 gate H4-5 / H3-D5): no silent JSON
                # substitution. Dead-code hardening — pyyaml>=6.0 is a
                # declared dependency.
                raise RuntimeError(
                    "YAML output requested but PyYAML is not installed; "
                    "install pyyaml or select a supported output format"
                ) from exc
            print(
                yaml.dump(printed, default_flow_style=False, sort_keys=True),
                file=self._formatter.stream,
            )
            return
        self._formatter.json(printed)

    def _print_outputs_text_block(self, presentation: Mapping[str, Any]) -> None:
        """Human-readable OUTPUTS block (addendum WS3-D-OUTPUT-01 §3).

        Illustrative format, not a byte-prescribed contract: declared names
        in authored order, resolved values indented, failures marked
        explicitly with the attributable diagnostic code — never a resolved
        value and never a disclosed refused value (OUT-BLOCK-5/6).
        """
        lines = ["OUTPUTS", "======="]
        for name in presentation["names"]:
            lines.append("")
            lines.append(f"{name}:")
            if name in presentation["resolved"]:
                lines.extend(_render_text_value(presentation["resolved"][name]))
            else:
                failure = presentation["failures"][name]
                detail = str(failure.get("reason") or "not resolved")
                code = failure.get("last_error_code")
                if code:
                    detail = f"{detail} (last_error: {code})"
                lines.append(f"  [not resolved] {detail}")
        print("\n".join(lines), file=self._formatter.stream)


def _last_error_code(runtime_payload: Mapping[str, Any]) -> str | None:
    """Attributable diagnostic code for unresolved declared outputs.

    The canonical runtime result records execution failures in several
    shapes: a top-level ``last_error`` mapping, an ``__last_error__`` entry
    inside ``accumulated_outputs`` (present when the terminal output stage
    itself failed resolution), and ``canonical_errors`` entries. Permitted
    diagnostics only — never the prohibited value itself (OUT-BLOCK-6).
    """
    last_error = runtime_payload.get("last_error")
    if isinstance(last_error, Mapping) and last_error.get("code"):
        return str(last_error["code"])
    accumulated = runtime_payload.get("accumulated_outputs")
    if isinstance(accumulated, Mapping):
        stage_last_error = accumulated.get("__last_error__")
        if isinstance(stage_last_error, Mapping) and stage_last_error.get("code"):
            return str(stage_last_error["code"])
    canonical_errors = runtime_payload.get("canonical_errors")
    if isinstance(canonical_errors, list):
        for entry in reversed(canonical_errors):
            if isinstance(entry, Mapping) and entry.get("code"):
                return str(entry["code"])
            if isinstance(entry, dict):
                continue
            code = getattr(entry, "code", None)
            if code:
                return str(code)
    return None


def _declared_output_presentation(
    runtime_payload: Mapping[str, Any],
    scena_outputs: Mapping[str, Any],
) -> dict[str, Any]:
    """Derive the declared-output presentation from the canonical result.

    Declared names and authored order come from the ``scena_outputs``
    lowering metadata; values come only from the terminal output stage's
    entry in ``accumulated_outputs``. Synthesized memory-write bindings
    (``_<name>_memory_write``) are never presented as outputs (D-2/D-3).
    """
    names = [str(name) for name in (scena_outputs.get("names") or [])]
    terminal = str(scena_outputs.get("terminal_stage") or "stage_ScenaOutputs")
    accumulated = runtime_payload.get("accumulated_outputs")
    stage_outputs = (
        accumulated.get(terminal) if isinstance(accumulated, Mapping) else None
    )

    resolved: dict[str, Any] = {}
    for name in names:
        if isinstance(stage_outputs, Mapping) and name in stage_outputs:
            resolved[name] = stage_outputs[name]

    last_error_code = _last_error_code(runtime_payload)
    failures: dict[str, Any] = {}
    for name in names:
        if name in resolved:
            continue
        if stage_outputs is None:
            reason = f"terminal output stage '{terminal}' published no bindings"
        else:
            reason = "output not resolved by the terminal output stage"
        failures[name] = {"reason": reason, "last_error_code": last_error_code}

    return {
        "names": names,
        "terminal_stage": terminal,
        "resolved": resolved,
        "failures": failures,
    }


def _render_text_value(value: Any, indent: int = 2) -> list[str]:
    """Render one resolved output value for the text block.

    Strings render as-is; null/booleans render literally (explicit absence
    stays distinguishable from a missing output); lists render as ``-`` items;
    mappings render as canonical JSON (type- and structure-preserving).
    """
    pad = " " * indent
    if isinstance(value, str):
        return [f"{pad}{value}"]
    if value is None:
        return [f"{pad}null"]
    if isinstance(value, bool):
        return [f"{pad}{'true' if value else 'false'}"]
    if isinstance(value, list):
        if not value:
            return [f"{pad}[]"]
        lines = []
        for item in value:
            if isinstance(item, str):
                lines.append(f"{pad}- {item}")
            elif isinstance(item, (list, dict)):
                nested = _render_text_value(item, indent + 2)
                lines.append(f"{pad}-")
                lines.extend(nested)
            else:
                lines.append(f"{pad}- {json.dumps(item)}")
        return lines
    if isinstance(value, dict):
        return [f"{pad}{json.dumps(value, sort_keys=True)}"]
    return [f"{pad}{json.dumps(value)}"]
