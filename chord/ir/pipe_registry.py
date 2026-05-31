"""Pipe function registry for interpolation pipelines.

Provides deterministic registration and lookup for built-in and custom pipes.
"""

from __future__ import annotations

from dataclasses import dataclass
import json
import re
from typing import Any, Callable, Mapping


Primitive = str | int | float | bool | None | list[Any] | tuple[Any, ...] | dict[str, Any]
PipeFunction = Callable[..., Primitive]


@dataclass(slots=True)
class PipeNotFoundError(LookupError):
    """Raised when a pipe name cannot be resolved in the registry."""

    pipe_name: str
    available_pipes: tuple[str, ...]
    code: str = "pipe.not_found"

    def __str__(self) -> str:
        available = ", ".join(self.available_pipes) if self.available_pipes else "<none>"
        return f"Unknown pipe '{self.pipe_name}'. Available pipes: {available}"


@dataclass(slots=True)
class PipeTypeError(TypeError):
    """Raised when a pipe input, argument, or output violates primitive contract."""

    pipe_name: str
    stage: str
    code: str = "pipe.invalid_type"

    def __str__(self) -> str:
        return f"Pipe '{self.pipe_name}' produced invalid type during {self.stage}"


@dataclass(slots=True)
class PipeRegexError(ValueError):
    """Raised when a regex pipe receives an invalid pattern or flags."""

    pipe_name: str
    pattern: str
    flags: str
    details: str
    code: str = "pipe.invalid_regex"

    def __str__(self) -> str:
        return (
            f"Pipe '{self.pipe_name}' failed with invalid regex: {self.details} "
            f"(pattern={self.pattern!r}, flags={self.flags!r})"
        )


@dataclass(slots=True)
class PipeRegexGroupError(ValueError):
    """Raised when regex_extract receives an invalid or missing capture group."""

    pipe_name: str
    pattern: str
    group: str | int
    flags: str
    details: str
    code: str = "pipe.invalid_regex_group"

    def __str__(self) -> str:
        return (
            f"Pipe '{self.pipe_name}' failed to resolve group {self.group!r}: {self.details} "
            f"(pattern={self.pattern!r}, flags={self.flags!r})"
        )


class PipeRegistry:
    """Central registry for built-in and custom pipe functions."""

    def __init__(
        self,
        builtins: Mapping[str, PipeFunction] | None = None,
    ) -> None:
        self._pipes: dict[str, PipeFunction] = {}

        seed_pipes = _default_builtin_pipes() if builtins is None else builtins
        for name, fn in sorted(seed_pipes.items()):
            self.register(name, fn)

    def register(self, name: str, fn: PipeFunction) -> None:
        """Register or replace a pipe function by name."""
        normalized_name = self._normalize_name(name)
        if not callable(fn):
            raise TypeError(f"Pipe '{name}' must be callable")
        self._pipes[normalized_name] = fn

    def get(self, name: str) -> PipeFunction:
        """Get a registered pipe function by name."""
        normalized_name = self._normalize_name(name)
        if normalized_name not in self._pipes:
            raise PipeNotFoundError(
                pipe_name=name,
                available_pipes=tuple(sorted(self._pipes.keys())),
            )
        return self._pipes[normalized_name]

    def execute(self, name: str, value: Primitive, *args: Primitive) -> Primitive:
        """Execute a pipe by name with primitive input and primitive args."""
        fn = self.get(name)

        if not _is_primitive(value):
            raise PipeTypeError(pipe_name=name, stage="input")
        if not all(_is_primitive(arg) for arg in args):
            raise PipeTypeError(pipe_name=name, stage="arguments")

        result = fn(value, *args)
        if not _is_primitive(result):
            raise PipeTypeError(pipe_name=name, stage="output")
        return result

    def names(self) -> tuple[str, ...]:
        """Return pipe names in deterministic order."""
        return tuple(sorted(self._pipes.keys()))

    def _normalize_name(self, name: str) -> str:
        normalized = name.strip().lower()
        if not normalized:
            raise ValueError("Pipe name must be non-empty")
        return normalized


def _default_builtin_pipes() -> dict[str, PipeFunction]:
    return {
        "upper": _pipe_upper,
        "lower": _pipe_lower,
        "trim": _pipe_trim,
        "replace": _pipe_replace,
        "json": _pipe_json,
        "indent": _pipe_indent,
        "split": _pipe_split,
        "join": _pipe_join,
        "regex_match": _pipe_regex_match,
        "regex_replace": _pipe_regex_replace,
        "regex_extract": _pipe_regex_extract,
        "regex_findall": _pipe_regex_findall,
    }


def _pipe_upper(value: Primitive) -> str:
    return str(value).upper()


def _pipe_lower(value: Primitive) -> str:
    return str(value).lower()


def _pipe_trim(value: Primitive) -> str:
    return str(value).strip()


def _pipe_replace(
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


def _pipe_json(value: Primitive) -> str:
    # Canonical JSON for deterministic output.
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def _pipe_indent(value: Primitive, spaces: Primitive = 2) -> str:
    if isinstance(spaces, bool) or not isinstance(spaces, (int, float)):
        raise TypeError("indent spaces must be a number")

    width = int(spaces)
    if width < 0:
        raise ValueError("indent spaces must be >= 0")

    prefix = " " * width
    lines = str(value).split("\n")
    return "\n".join(prefix + line for line in lines)


def _pipe_split(value: Primitive, sep: Primitive | None = None) -> list[str]:
    source = str(value)
    if sep is None:
        return source.split()

    sep_text = str(sep)
    if sep_text == "":
        raise ValueError("split separator cannot be empty")
    return source.split(sep_text)


def _pipe_join(value: Primitive, sep: Primitive = "") -> str:
    if not isinstance(value, list):
        raise TypeError("join pipe expects list input")
    sep_text = str(sep)
    return sep_text.join(str(part) for part in value)


def _pipe_regex_match(
    value: Primitive,
    pattern: Primitive,
    flags: Primitive = "",
) -> bool:
    compiled = _compile_regex(
        pipe_name="regex_match",
        pattern=pattern,
        flags=flags,
    )
    return compiled.search(str(value)) is not None


def _pipe_regex_replace(
    value: Primitive,
    pattern: Primitive,
    replacement: Primitive,
    flags: Primitive = "",
) -> str:
    compiled = _compile_regex(
        pipe_name="regex_replace",
        pattern=pattern,
        flags=flags,
    )

    text = str(value)
    replacement_text = _normalize_regex_replacement(str(replacement))

    try:
        return compiled.sub(replacement_text, text)
    except re.error as exc:
        raise PipeRegexError(
            pipe_name="regex_replace",
            pattern=str(pattern),
            flags=str(flags),
            details=str(exc),
        ) from exc


def _pipe_regex_extract(
    value: Primitive,
    pattern: Primitive,
    group: Primitive = 0,
    flags: Primitive = "",
) -> str | None:
    compiled = _compile_regex(
        pipe_name="regex_extract",
        pattern=pattern,
        flags=flags,
    )

    text = str(value)
    pattern_text = str(pattern)
    match = compiled.search(text)
    if match is None:
        return None

    group_key = _normalize_regex_group(
        pipe_name="regex_extract",
        pattern=pattern_text,
        group=group,
        flags=str(flags),
    )

    try:
        extracted = match.group(group_key)
    except IndexError as exc:
        raise PipeRegexGroupError(
            pipe_name="regex_extract",
            pattern=pattern_text,
            group=group_key,
            flags=str(flags),
            details="group index does not exist",
        ) from exc
    except KeyError as exc:
        raise PipeRegexGroupError(
            pipe_name="regex_extract",
            pattern=pattern_text,
            group=group_key,
            flags=str(flags),
            details="named group does not exist",
        ) from exc

    return extracted


def _pipe_regex_findall(
    value: Primitive,
    pattern: Primitive,
    flags: Primitive = "",
) -> list[Any]:
    compiled = _compile_regex(
        pipe_name="regex_findall",
        pattern=pattern,
        flags=flags,
    )

    matches = compiled.findall(str(value))
    if isinstance(matches, list):
        return matches
    return list(matches)


def _compile_regex(pipe_name: str, pattern: Primitive, flags: Primitive) -> re.Pattern[str]:
    if not isinstance(flags, str):
        raise PipeRegexError(
            pipe_name=pipe_name,
            pattern=str(pattern),
            flags=str(flags),
            details="flags must be a string",
        )

    pattern_text = str(pattern)
    try:
        compiled_flags = parse_regex_flags(flags)
    except ValueError as exc:
        raise PipeRegexError(
            pipe_name=pipe_name,
            pattern=pattern_text,
            flags=flags,
            details=str(exc),
        ) from exc

    try:
        return re.compile(pattern_text, compiled_flags)
    except re.error as exc:
        raise PipeRegexError(
            pipe_name=pipe_name,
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
    pipe_name: str,
    pattern: str,
    group: Primitive,
    flags: str,
) -> str | int:
    if isinstance(group, bool):
        raise PipeRegexGroupError(
            pipe_name=pipe_name,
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
            raise PipeRegexGroupError(
                pipe_name=pipe_name,
                pattern=pattern,
                group=group,
                flags=flags,
                details="group name cannot be empty",
            )
        if re.fullmatch(r"-?\d+", candidate):
            return int(candidate)
        return candidate

    raise PipeRegexGroupError(
        pipe_name=pipe_name,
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
    "PipeFunction",
    "PipeRegexGroupError",
    "PipeNotFoundError",
    "PipeRegexError",
    "PipeRegistry",
    "PipeTypeError",
    "Primitive",
]
