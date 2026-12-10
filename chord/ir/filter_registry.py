"""Pipe function registry for interpolation pipelines.

Provides deterministic registration and lookup for built-in and custom filters.
"""

from __future__ import annotations

from dataclasses import dataclass
import json
import re
from typing import Any, Callable, Mapping


Primitive = str | int | float | bool | None | list[Any] | tuple[Any, ...] | dict[str, Any]
FilterFunction = Callable[..., Primitive]


@dataclass(slots=True)
class FilterNotFoundError(LookupError):
    """Raised when a pipe name cannot be resolved in the registry."""

    filter_name: str
    available_pipes: tuple[str, ...]
    code: str = "pipe.not_found"

    def __str__(self) -> str:
        available = ", ".join(self.available_pipes) if self.available_pipes else "<none>"
        return f"Unknown pipe '{self.filter_name}'. Available filters: {available}"

    @property
    def pipe_name(self) -> str:
        return self.filter_name


@dataclass(slots=True)
class FilterTypeError(TypeError):
    """Raised when a pipe input, argument, or output violates primitive contract."""

    filter_name: str
    stage: str
    code: str = "pipe.invalid_type"

    def __str__(self) -> str:
        return f"Pipe '{self.filter_name}' produced invalid type during {self.stage}"

    @property
    def pipe_name(self) -> str:
        return self.filter_name


@dataclass(slots=True)
class FilterRegexError(ValueError):
    """Raised when a regex pipe receives an invalid pattern or flags."""

    filter_name: str
    pattern: str
    flags: str
    details: str
    code: str = "pipe.invalid_regex"

    def __str__(self) -> str:
        return (
            f"Pipe '{self.filter_name}' failed with invalid regex: {self.details} "
            f"(pattern={self.pattern!r}, flags={self.flags!r})"
        )

    @property
    def pipe_name(self) -> str:
        return self.filter_name


@dataclass(slots=True)
class FilterRegexGroupError(ValueError):
    """Raised when regex_extract receives an invalid or missing capture group."""

    filter_name: str
    pattern: str
    group: str | int
    flags: str
    details: str
    code: str = "pipe.invalid_regex_group"

    def __str__(self) -> str:
        return (
            f"Pipe '{self.filter_name}' failed to resolve group {self.group!r}: {self.details} "
            f"(pattern={self.pattern!r}, flags={self.flags!r})"
        )

    @property
    def pipe_name(self) -> str:
        return self.filter_name


class FilterRegistry:
    """Central registry for built-in and custom pipe functions."""

    def __init__(
        self,
        builtins: Mapping[str, FilterFunction] | None = None,
    ) -> None:
        self._pipes: dict[str, FilterFunction] = {}

        seed_pipes = _default_builtin_filters() if builtins is None else builtins
        for name, fn in sorted(seed_pipes.items()):
            self.register(name, fn)

    def register(self, name: str, fn: FilterFunction) -> None:
        """Register or replace a pipe function by name."""
        normalized_name = self._normalize_name(name)
        if not callable(fn):
            raise TypeError(f"Pipe '{name}' must be callable")
        self._pipes[normalized_name] = fn

    def get(self, name: str) -> FilterFunction:
        """Get a registered pipe function by name."""
        normalized_name = self._normalize_name(name)
        if normalized_name not in self._pipes:
            raise FilterNotFoundError(
                filter_name=name,
                available_pipes=tuple(sorted(self._pipes.keys())),
            )
        return self._pipes[normalized_name]

    def execute(self, name: str, value: Primitive, *args: Primitive) -> Primitive:
        """Execute a pipe by name with primitive input and primitive args."""
        fn = self.get(name)

        if not _is_primitive(value):
            raise FilterTypeError(filter_name=name, stage="input")
        if not all(_is_primitive(arg) for arg in args):
            raise FilterTypeError(filter_name=name, stage="arguments")

        result = fn(value, *args)
        if not _is_primitive(result):
            raise FilterTypeError(filter_name=name, stage="output")
        return result

    def names(self) -> tuple[str, ...]:
        """Return pipe names in deterministic order."""
        return tuple(sorted(self._pipes.keys()))

    def _normalize_name(self, name: str) -> str:
        normalized = name.strip().lower()
        if not normalized:
            raise ValueError("Pipe name must be non-empty")
        return normalized


def _default_builtin_filters() -> dict[str, FilterFunction]:
    return {
        "upper": _filter_upper,
        "lower": _filter_lower,
        "trim": _filter_trim,
        "replace": _filter_replace,
        "json": _filter_json,
        "indent": _filter_indent,
        "split": _filter_split,
        "join": _filter_join,
        "regex_match": _filter_regex_match,
        "regex_replace": _filter_regex_replace,
        "regex_extract": _filter_regex_extract,
        "regex_findall": _filter_regex_findall,
        "length": _filter_length,
    }


def _filter_upper(value: Primitive) -> str:
    return str(value).upper()


def _filter_lower(value: Primitive) -> str:
    return str(value).lower()


def _filter_trim(value: Primitive) -> str:
    return str(value).strip()


def _filter_replace(
    value: Primitive,
    old: Primitive,
    new: Primitive,
    count: Primitive | None = None,
) -> str:
    source = str(value)
    old_text = str(old)
    new_text = str(new)

    if count is None:
        return source.replace(old_text, new_text)

    if isinstance(count, bool) or not isinstance(count, (int, float)):
        raise TypeError("replace count must be a number")
    return source.replace(old_text, new_text, int(count))


def _filter_length(value: Primitive) -> int:
    if isinstance(value, (str, list, tuple, dict)):
        return len(value)
    raise TypeError("length pipe expects string, list, tuple, or dict input")


def _filter_json(value: Primitive) -> str:
    # Canonical JSON for deterministic output.
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def _filter_indent(value: Primitive, spaces: Primitive = 2) -> str:
    if isinstance(spaces, bool) or not isinstance(spaces, (int, float)):
        raise TypeError("indent spaces must be a number")

    width = int(spaces)
    if width < 0:
        raise ValueError("indent spaces must be >= 0")

    prefix = " " * width
    lines = str(value).split("\n")
    return "\n".join(prefix + line for line in lines)


def _filter_split(value: Primitive, sep: Primitive | None = None) -> list[str]:
    source = str(value)
    if sep is None:
        return source.split()

    sep_text = str(sep)
    if sep_text == "":
        raise ValueError("split separator cannot be empty")
    return source.split(sep_text)


def _filter_join(value: Primitive, sep: Primitive = "") -> str:
    if not isinstance(value, list):
        raise TypeError("join pipe expects list input")
    sep_text = str(sep)
    return sep_text.join(str(part) for part in value)


def _filter_regex_match(
    value: Primitive,
    pattern: Primitive,
    flags: Primitive = "",
) -> bool:
    compiled = _compile_regex(
        filter_name="regex_match",
        pattern=pattern,
        flags=flags,
    )
    return compiled.search(str(value)) is not None


def _filter_regex_replace(
    value: Primitive,
    pattern: Primitive,
    replacement: Primitive,
    flags: Primitive = "",
) -> str:
    compiled = _compile_regex(
        filter_name="regex_replace",
        pattern=pattern,
        flags=flags,
    )

    text = str(value)
    replacement_text = _normalize_regex_replacement(str(replacement))

    try:
        return compiled.sub(replacement_text, text)
    except re.error as exc:
        raise FilterRegexError(
            filter_name="regex_replace",
            pattern=str(pattern),
            flags=str(flags),
            details=str(exc),
        ) from exc


def _filter_regex_extract(
    value: Primitive,
    pattern: Primitive,
    group: Primitive = 0,
    flags: Primitive = "",
) -> str | None:
    compiled = _compile_regex(
        filter_name="regex_extract",
        pattern=pattern,
        flags=flags,
    )

    text = str(value)
    pattern_text = str(pattern)
    match = compiled.search(text)
    if match is None:
        return None

    group_key = _normalize_regex_group(
        filter_name="regex_extract",
        pattern=pattern_text,
        group=group,
        flags=str(flags),
    )

    try:
        extracted = match.group(group_key)
    except IndexError as exc:
        raise FilterRegexGroupError(
            filter_name="regex_extract",
            pattern=pattern_text,
            group=group_key,
            flags=str(flags),
            details="group index does not exist",
        ) from exc
    except KeyError as exc:
        raise FilterRegexGroupError(
            filter_name="regex_extract",
            pattern=pattern_text,
            group=group_key,
            flags=str(flags),
            details="named group does not exist",
        ) from exc

    return extracted


def _filter_regex_findall(
    value: Primitive,
    pattern: Primitive,
    flags: Primitive = "",
) -> list[Any]:
    compiled = _compile_regex(
        filter_name="regex_findall",
        pattern=pattern,
        flags=flags,
    )

    matches = compiled.findall(str(value))
    if isinstance(matches, list):
        return matches
    return list(matches)


def _compile_regex(filter_name: str, pattern: Primitive, flags: Primitive) -> re.Pattern[str]:
    if not isinstance(flags, str):
        raise FilterRegexError(
            filter_name=filter_name,
            pattern=str(pattern),
            flags=str(flags),
            details="flags must be a string",
        )

    pattern_text = str(pattern)
    try:
        compiled_flags = parse_regex_flags(flags)
    except ValueError as exc:
        raise FilterRegexError(
            filter_name=filter_name,
            pattern=pattern_text,
            flags=flags,
            details=str(exc),
        ) from exc

    try:
        return re.compile(pattern_text, compiled_flags)
    except re.error as exc:
        raise FilterRegexError(
            filter_name=filter_name,
            pattern=pattern_text,
            flags=flags,
            details=str(exc),
        ) from exc


def _normalize_regex_replacement(replacement: str) -> str:
    # Convert $1-style group refs to Python's \g<1> form while preserving \1 refs.
    return re.sub(r"(?<!\\)\$(\d+)", r"\\g<\1>", replacement)


def parse_regex_flags(flags: str) -> int:
    """Normalize regex flag shorthand (e.g. 'ims') into Python re flags."""
    if not isinstance(flags, str):
        raise ValueError("flags must be a string")

    flag_map = {
        "i": re.IGNORECASE,
        "m": re.MULTILINE,
        "s": re.DOTALL,
    }

    parsed = 0
    for flag in flags:
        mapped = flag_map.get(flag)
        if mapped is None:
            raise ValueError(f"unknown flag '{flag}'")
        parsed |= mapped
    return parsed


def _normalize_regex_group(
    filter_name: str,
    pattern: str,
    group: Primitive,
    flags: str,
) -> str | int:
    if isinstance(group, bool):
        raise FilterRegexGroupError(
            filter_name=filter_name,
            pattern=pattern,
            group=int(group),
            flags=flags,
            details="group must be a string or integer",
        )

    if isinstance(group, int):
        return group

    if isinstance(group, str):
        candidate = group.strip()
        if not candidate:
            raise FilterRegexGroupError(
                filter_name=filter_name,
                pattern=pattern,
                group=group,
                flags=flags,
                details="group name cannot be empty",
            )
        if re.fullmatch(r"-?\d+", candidate):
            return int(candidate)
        return candidate

    raise FilterRegexGroupError(
        filter_name=filter_name,
        pattern=pattern,
        group=str(group),
        flags=flags,
        details="group must be a string or integer",
    )


def _is_primitive(value: Any) -> bool:
    if value is None:
        return True
    if isinstance(value, (str, int, float, bool)):
        return True
    if isinstance(value, list):
        return all(_is_primitive(v) for v in value)
    if isinstance(value, tuple):
        return all(_is_primitive(v) for v in value)
    if isinstance(value, dict):
        return all(isinstance(k, str) and _is_primitive(v) for k, v in value.items())
    return False


__all__ = [
    "parse_regex_flags",
    "FilterFunction",
    "FilterRegexGroupError",
    "FilterNotFoundError",
    "FilterRegexError",
    "FilterRegistry",
    "FilterTypeError",
    "Primitive",
    "PipeFunction",
    "PipeRegexGroupError",
    "PipeNotFoundError",
    "PipeRegexError",
    "PipeRegistry",
    "PipeTypeError",
]


# Backward-compatible aliases for legacy imports.
PipeFunction = FilterFunction
PipeRegexGroupError = FilterRegexGroupError
PipeNotFoundError = FilterNotFoundError
PipeRegexError = FilterRegexError
PipeRegistry = FilterRegistry
PipeTypeError = FilterTypeError
