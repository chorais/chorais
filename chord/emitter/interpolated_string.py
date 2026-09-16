"""Canonical emitter support for InterpolatedStringIR with deterministic serialization."""

from __future__ import annotations

import json
from typing import Any

from chord.ir.types import (
    FilterCallIR,
    InterpolatedStringIR,
    InterpolationIR,
)


class InterpolatedStringEmitter:
    """Emits InterpolatedStringIR to canonical JSON format with determinism guarantees."""

    @staticmethod
    def emit_to_string(value: InterpolatedStringIR) -> str:
        """
        Emit InterpolatedStringIR to canonical string representation.

        Returns string like: "${input.query}" or "${memory.key | default:\"N/A\" | upper}"

        Args:
            value: InterpolatedStringIR to emit

        Returns:
            Canonical string representation (not JSON-quoted)
        """
        parts: list[str] = []

        for part in value.parts:
            if isinstance(part, str):
                parts.append(part)
            elif isinstance(part, InterpolationIR):
                parts.append(InterpolatedStringEmitter._emit_interpolation(part))
            else:
                raise ValueError(f"Invalid part type in InterpolatedStringIR: {type(part)}")

        return "".join(parts)

    @staticmethod
    def emit_to_json(value: InterpolatedStringIR) -> str:
        """
        Emit InterpolatedStringIR to JSON-quoted canonical form.

        Returns string like: "\"${input.query}\""

        Args:
            value: InterpolatedStringIR to emit

        Returns:
            JSON-quoted canonical string (with surrounding quotes)
        """
        canonical_str = InterpolatedStringEmitter.emit_to_string(value)
        return json.dumps(canonical_str, ensure_ascii=False, separators=(",", ":"))

    @staticmethod
    def _emit_interpolation(interp: InterpolationIR) -> str:
        """Emit single interpolation to canonical string form."""
        path = ".".join(interp.reference.path)

        # Determine which style to use: format, filters, or plain
        if interp.filters:
            # Filter chain style: ${path | filter1 | filter2}
            filter_parts = [InterpolatedStringEmitter._emit_filter(f) for f in interp.filters]
            return "${" + path + " | " + " | ".join(filter_parts) + "}"
        elif interp.format:
            # Format style: ${path:format}
            return "${" + path + ":" + interp.format + "}"
        else:
            # Plain style: ${path}
            return "${" + path + "}"

    @staticmethod
    def _emit_filter(filter_call: FilterCallIR) -> str:
        """Emit single filter call to canonical string form."""
        if not filter_call.args:
            return filter_call.name

        # Render arguments deterministically
        arg_strs = []
        for arg in filter_call.args:
            arg_strs.append(InterpolatedStringEmitter._emit_filter_arg(arg))

        return f"{filter_call.name}({', '.join(arg_strs)})"

    @staticmethod
    def _emit_filter_arg(arg: Any) -> str:
        """Emit filter argument to canonical string form."""
        from chord.ir.types import (
            StringIR,
            NumberIR,
            BooleanIR,
            NullIR,
            ListIR,
            MapIR,
            ReferenceIR,
        )

        if isinstance(arg, StringIR):
            # String arguments are JSON-quoted
            return json.dumps(arg.value, ensure_ascii=False)
        elif isinstance(arg, NumberIR):
            return str(arg.value)
        elif isinstance(arg, BooleanIR):
            return "true" if arg.value else "false"
        elif isinstance(arg, NullIR):
            return "null"
        elif isinstance(arg, ReferenceIR):
            return ".".join(arg.path)
        elif isinstance(arg, ListIR):
            items = [InterpolatedStringEmitter._emit_filter_arg(item) for item in arg.items]
            return "[" + ", ".join(items) + "]"
        elif isinstance(arg, MapIR):
            pairs = []
            for key in sorted(arg.entries.keys()):
                val_str = InterpolatedStringEmitter._emit_filter_arg(arg.entries[key])
                pairs.append(f"{key}: {val_str}")
            return "{" + ", ".join(pairs) + "}"
        else:
            # Fallback for unknown types
            return json.dumps(str(arg), ensure_ascii=False)

    @staticmethod
    def emit_to_dict(value: InterpolatedStringIR) -> dict[str, Any]:
        """
        Emit InterpolatedStringIR to canonical dict representation.

        Structure:
        {
            "__ir_type": "InterpolatedStringIR",
            "canonical_form": "${input.query}",
            "parts": [
                {"type": "string", "value": "prefix "},
                {"type": "interpolation", "reference": ["input", "query"], "filters": [...]},
                ...
            ]
        }

        Args:
            value: InterpolatedStringIR to emit

        Returns:
            Dictionary with canonical representation
        """
        parts_list: list[dict[str, Any]] = []

        for part in value.parts:
            if isinstance(part, str):
                parts_list.append({"type": "string", "value": part})
            elif isinstance(part, InterpolationIR):
                parts_list.append(
                    InterpolatedStringEmitter._interpolation_to_dict(part)
                )

        return {
            "__ir_type": "InterpolatedStringIR",
            "canonical_form": InterpolatedStringEmitter.emit_to_string(value),
            "parts": parts_list,
        }

    @staticmethod
    def _interpolation_to_dict(interp: InterpolationIR) -> dict[str, Any]:
        """Convert single interpolation to dict."""
        result: dict[str, Any] = {
            "type": "interpolation",
            "reference": interp.reference.path,
        }

        if interp.format:
            result["format"] = interp.format

        if interp.filters:
            result["filters"] = [
                InterpolatedStringEmitter._filter_to_dict(f) for f in interp.filters
            ]

        return result

    @staticmethod
    def _filter_to_dict(filter_call: FilterCallIR) -> dict[str, Any]:
        """Convert single filter to dict."""
        result: dict[str, Any] = {"name": filter_call.name}

        if filter_call.args:
            result["args"] = [
                InterpolatedStringEmitter._filter_arg_to_dict(arg) for arg in filter_call.args
            ]

        return result

    @staticmethod
    def _filter_arg_to_dict(arg: Any) -> Any:
        """Convert filter argument to dict/primitive."""
        from chord.ir.types import (
            StringIR,
            NumberIR,
            BooleanIR,
            NullIR,
            ListIR,
            MapIR,
            ReferenceIR,
        )

        if isinstance(arg, StringIR):
            return arg.value
        elif isinstance(arg, NumberIR):
            return arg.value
        elif isinstance(arg, BooleanIR):
            return arg.value
        elif isinstance(arg, NullIR):
            return None
        elif isinstance(arg, ReferenceIR):
            return {"__ref": arg.path}
        elif isinstance(arg, ListIR):
            return [InterpolatedStringEmitter._filter_arg_to_dict(item) for item in arg.items]
        elif isinstance(arg, MapIR):
            return {
                k: InterpolatedStringEmitter._filter_arg_to_dict(v)
                for k, v in sorted(arg.entries.items())
            }
        else:
            return str(arg)
