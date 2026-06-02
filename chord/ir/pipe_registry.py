"""Backward-compatible shim for legacy interpolation pipe imports.

Canonical compile-time interpolation helpers now live in chord.ir.filter_registry
as Filter* symbols.
"""

from __future__ import annotations

from chord.ir.filter_registry import (
    FilterFunction,
    FilterNotFoundError,
    FilterRegexError,
    FilterRegexGroupError,
    FilterRegistry,
    FilterTypeError,
    PipeFunction,
    PipeNotFoundError,
    PipeRegexError,
    PipeRegexGroupError,
    PipeRegistry,
    PipeTypeError,
    Primitive,
    parse_regex_flags,
)

__all__ = [
    "parse_regex_flags",
    "FilterFunction",
    "FilterRegexGroupError",
    "FilterNotFoundError",
    "FilterRegexError",
    "FilterRegistry",
    "FilterTypeError",
    "PipeFunction",
    "PipeRegexGroupError",
    "PipeNotFoundError",
    "PipeRegexError",
    "PipeRegistry",
    "PipeTypeError",
    "Primitive",
]
