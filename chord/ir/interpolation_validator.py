"""Comprehensive interpolation validation for filter chains and namespace expansion."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chord.ir.types import (
    FilterCallIR,
    InterpolatedStringIR,
    InterpolationIR,
    ListIR,
    MapIR,
    ReferenceIR,
    StringIR,
    ValueIR,
)


# Valid interpolation namespaces and their allowed sub-keys
VALID_NAMESPACES = {
    "input": "Input parameters passed to chord/scena execution",
    "prev": "Previous stage output",
    "memory": "Memory provider store",
    "execution": "Execution metadata and context",
    "config": "Configuration values",
    "env": "Environment variables",
}

# Valid built-in filters for interpolation evaluation
VALID_FILTERS = {
    "default": {
        "description": "Provide default value if interpolation target is missing",
        "args_required": 1,
        "example": '${memory.key | default("N/A")}',
    },
    "upper": {
        "description": "Convert to uppercase",
        "args_required": 0,
        "example": "${prev.message | upper}",
    },
    "lower": {
        "description": "Convert to lowercase",
        "args_required": 0,
        "example": "${input.query | lower}",
    },
    "trim": {
        "description": "Remove leading/trailing whitespace",
        "args_required": 0,
        "example": "${config.value | trim}",
    },
    "json": {
        "description": "Serialize to JSON string",
        "args_required": 0,
        "example": "${execution.context | json}",
    },
    "length": {
        "description": "Get length of string or array",
        "args_required": 0,
        "example": "${input.items | length}",
    },
    "exists": {
        "description": "Check if value exists (returns true/false)",
        "args_required": 0,
        "example": "${memory.optional_key | exists}",
    },
}


@dataclass(frozen=True)
class InterpolationValidationError:
    """Error result from interpolation validation."""

    code: str
    message: str
    path: str
    severity: str = "error"  # "error", "warning", "info"

    def __str__(self) -> str:
        return f"[{self.code}] {self.message} (at {self.path})"


class InterpolationValidator:
    """Validates interpolations for namespace, filters, and format specifiers."""

    def validate_interpolation(
        self,
        interpolation: InterpolationIR,
        path: str,
    ) -> list[InterpolationValidationError]:
        """
        Validate a single interpolation IR.

        Args:
            interpolation: InterpolationIR to validate
            path: Path for error reporting (e.g., "assembly.nodes[n1].args[prompt]")

        Returns:
            List of validation errors (empty if valid)
        """
        errors: list[InterpolationValidationError] = []

        # Validate reference namespace
        if interpolation.reference.path:
            namespace = interpolation.reference.path[0]
            if namespace not in VALID_NAMESPACES:
                errors.append(
                    InterpolationValidationError(
                        code="interpolation.invalid_namespace",
                        message=f"Invalid namespace '{namespace}'. Valid: {', '.join(VALID_NAMESPACES.keys())}",
                        path=f"{path}.reference.path[0]",
                        severity="error",
                    )
                )

        # Validate format and filters conflict
        if interpolation.format and interpolation.filters:
            errors.append(
                InterpolationValidationError(
                    code="interpolation.format_and_filters_conflict",
                    message="Cannot specify both format and filters; use one style per interpolation",
                    path=f"{path}",
                    severity="error",
                )
            )

        # Validate filters
        for filter_idx, filter_call in enumerate(interpolation.filters):
            filter_errors = self.validate_filter(filter_call, f"{path}.filters[{filter_idx}]")
            errors.extend(filter_errors)

        return errors

    def validate_filter(
        self,
        filter_call: FilterCallIR,
        path: str,
    ) -> list[InterpolationValidationError]:
        """
        Validate a single filter call IR.

        Args:
            filter_call: FilterCallIR to validate
            path: Path for error reporting

        Returns:
            List of validation errors
        """
        errors: list[InterpolationValidationError] = []

        # Validate filter name
        if filter_call.name not in VALID_FILTERS:
            errors.append(
                InterpolationValidationError(
                    code="interpolation.invalid_filter",
                    message=f"Invalid filter '{filter_call.name}'. Valid: {', '.join(VALID_FILTERS.keys())}",
                    path=f"{path}.name",
                    severity="error",
                )
            )
            return errors

        # Validate filter arguments
        filter_spec = VALID_FILTERS[filter_call.name]
        args_required = filter_spec["args_required"]

        if args_required == 0 and filter_call.args:
            errors.append(
                InterpolationValidationError(
                    code="interpolation.filter_unexpected_args",
                    message=f"Filter '{filter_call.name}' takes no arguments, but {len(filter_call.args)} provided",
                    path=f"{path}.args",
                    severity="error",
                )
            )
        elif args_required > 0 and len(filter_call.args) != args_required:
            errors.append(
                InterpolationValidationError(
                    code="interpolation.filter_missing_args",
                    message=f"Filter '{filter_call.name}' requires {args_required} argument(s), but {len(filter_call.args)} provided",
                    path=f"{path}.args",
                    severity="error",
                )
            )

        return errors

    def validate_interpolated_string(
        self,
        value: InterpolatedStringIR,
        path: str,
    ) -> list[InterpolationValidationError]:
        """
        Validate an entire InterpolatedStringIR.

        Args:
            value: InterpolatedStringIR to validate
            path: Path for error reporting

        Returns:
            List of validation errors (empty if valid)
        """
        errors: list[InterpolationValidationError] = []

        for part_idx, part in enumerate(value.parts):
            if isinstance(part, InterpolationIR):
                part_errors = self.validate_interpolation(
                    part, f"{path}.parts[{part_idx}]"
                )
                errors.extend(part_errors)

        return errors

    def collect_interpolations(self, value: ValueIR) -> list[tuple[str, InterpolationIR]]:
        """
        Recursively collect all interpolations from a ValueIR.

        Args:
            value: ValueIR to collect from

        Returns:
            List of (path, interpolation) tuples
        """
        result: list[tuple[str, InterpolationIR]] = []

        def collect_recursive(v: ValueIR, path: str) -> None:
            if isinstance(v, InterpolatedStringIR):
                for idx, part in enumerate(v.parts):
                    if isinstance(part, InterpolationIR):
                        result.append((f"{path}.parts[{idx}]", part))
            elif isinstance(v, ListIR):
                for idx, item in enumerate(v.items):
                    collect_recursive(item, f"{path}.items[{idx}]")
            elif isinstance(v, MapIR):
                for key, item in v.entries.items():
                    collect_recursive(item, f"{path}.entries[{key}]")

        collect_recursive(value, "value")
        return result

    def validate_value_interpolations(
        self,
        value: ValueIR,
        path: str = "value",
    ) -> list[InterpolationValidationError]:
        """
        Recursively validate all interpolations in a ValueIR.

        Args:
            value: ValueIR to validate
            path: Path for error reporting

        Returns:
            List of validation errors
        """
        errors: list[InterpolationValidationError] = []
        interpolations = self.collect_interpolations(value)

        for interp_path, interp in interpolations:
            full_path = f"{path}.{interp_path}" if path else interp_path
            interp_errors = self.validate_interpolation(interp, full_path)
            errors.extend(interp_errors)

        return errors


def get_interpolation_validator() -> InterpolationValidator:
    """Get singleton interpolation validator instance."""
    return _VALIDATOR_INSTANCE


# Singleton instance
_VALIDATOR_INSTANCE = InterpolationValidator()
