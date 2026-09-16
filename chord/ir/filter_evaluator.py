"""Runtime evaluation of interpolation filter chains."""

from __future__ import annotations

import json
from typing import Any

from chord.ir.types import FilterCallIR, InterpolatedStringIR, InterpolationIR


class FilterEvaluationError(Exception):
    """Error during filter evaluation."""

    pass


class FilterChainEvaluator:
    """Evaluates filter chains for interpolation resolution at runtime."""

    @staticmethod
    def evaluate_filter_chain(
        value: Any,
        filters: list[FilterCallIR],
    ) -> Any:
        """
        Evaluate a filter chain sequentially.

        Each filter transforms the value from the previous filter.
        First filter receives the interpolation target value.

        Args:
            value: Initial value (from interpolation target)
            filters: List of filters to apply in order

        Returns:
            Final value after all filters applied

        Raises:
            FilterEvaluationError: If any filter fails
        """
        result = value

        for filter_call in filters:
            result = FilterChainEvaluator.evaluate_filter(result, filter_call)

        return result

    @staticmethod
    def evaluate_filter(value: Any, filter_call: FilterCallIR) -> Any:
        """
        Evaluate a single filter.

        Args:
            value: Value to filter
            filter_call: Filter to apply

        Returns:
            Filtered value

        Raises:
            FilterEvaluationError: If filter fails
        """
        filter_name = filter_call.name

        if filter_name == "default":
            return FilterChainEvaluator._filter_default(value, filter_call)
        elif filter_name == "upper":
            return FilterChainEvaluator._filter_upper(value, filter_call)
        elif filter_name == "lower":
            return FilterChainEvaluator._filter_lower(value, filter_call)
        elif filter_name == "trim":
            return FilterChainEvaluator._filter_trim(value, filter_call)
        elif filter_name == "json":
            return FilterChainEvaluator._filter_json(value, filter_call)
        elif filter_name == "length":
            return FilterChainEvaluator._filter_length(value, filter_call)
        elif filter_name == "exists":
            return FilterChainEvaluator._filter_exists(value, filter_call)
        else:
            raise FilterEvaluationError(f"Unknown filter: {filter_name}")

    @staticmethod
    def _filter_default(value: Any, filter_call: FilterCallIR) -> Any:
        """
        Default filter: Return default value if input is missing/None/empty.

        Usage: ${memory.key | default:"N/A"}
        """
        if not filter_call.args or len(filter_call.args) != 1:
            raise FilterEvaluationError("default filter requires exactly 1 argument")

        # Evaluate the default value argument
        default_value = FilterChainEvaluator._evaluate_arg(filter_call.args[0])

        # If value is None, empty string, empty list, or empty dict, use default
        if value is None or value == "" or value == [] or value == {}:
            return default_value

        return value

    @staticmethod
    def _filter_upper(value: Any, filter_call: FilterCallIR) -> Any:
        """
        Upper filter: Convert string to uppercase.

        Usage: ${prev.message | upper}
        """
        if not isinstance(value, str):
            raise FilterEvaluationError(
                f"upper filter requires string input, got {type(value).__name__}"
            )

        return value.upper()

    @staticmethod
    def _filter_lower(value: Any, filter_call: FilterCallIR) -> Any:
        """
        Lower filter: Convert string to lowercase.

        Usage: ${input.query | lower}
        """
        if not isinstance(value, str):
            raise FilterEvaluationError(
                f"lower filter requires string input, got {type(value).__name__}"
            )

        return value.lower()

    @staticmethod
    def _filter_trim(value: Any, filter_call: FilterCallIR) -> Any:
        """
        Trim filter: Remove leading/trailing whitespace.

        Usage: ${config.value | trim}
        """
        if not isinstance(value, str):
            raise FilterEvaluationError(
                f"trim filter requires string input, got {type(value).__name__}"
            )

        return value.strip()

    @staticmethod
    def _filter_json(value: Any, filter_call: FilterCallIR) -> str:
        """
        JSON filter: Serialize value to JSON string.

        Usage: ${execution.context | json}
        """
        try:
            return json.dumps(value, ensure_ascii=False, separators=(",", ":"))
        except (TypeError, ValueError) as e:
            raise FilterEvaluationError(f"Failed to serialize to JSON: {e}")

    @staticmethod
    def _filter_length(value: Any, filter_call: FilterCallIR) -> int:
        """
        Length filter: Get length of string, list, dict, or object.

        Usage: ${input.items | length}
        """
        try:
            return len(value)
        except TypeError:
            raise FilterEvaluationError(
                f"length filter requires sequence or mapping, got {type(value).__name__}"
            )

    @staticmethod
    def _filter_exists(value: Any, filter_call: FilterCallIR) -> bool:
        """
        Exists filter: Check if value exists (not None, not empty).

        Usage: ${memory.optional_key | exists}
        """
        # Value is treated as "not existing" if it's None or empty
        return value is not None and value != "" and value != [] and value != {}

    @staticmethod
    def _evaluate_arg(arg: Any) -> Any:
        """Evaluate a filter argument to its runtime value."""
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
        elif isinstance(arg, ListIR):
            return [FilterChainEvaluator._evaluate_arg(item) for item in arg.items]
        elif isinstance(arg, MapIR):
            return {
                k: FilterChainEvaluator._evaluate_arg(v) for k, v in arg.entries.items()
            }
        elif isinstance(arg, ReferenceIR):
            # References are kept as-is for later resolution
            return {"__ref": arg.path}
        else:
            return arg
