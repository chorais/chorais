"""Canonical ingestion error family for the Chord → Scena pipeline (X.5.4.10.A.2).

All errors raised by the ingestion pipeline (``chord_to_scena``) are instances
of these classes.  No internal exception type leaks past the bridge boundary.

Error family:

    ChordIngestionError               base class (never raised directly)
    ├── ChordParseError               code = "chord.parse_error"
    ├── ChordIRError                  code = "chord.ir_error"
    ├── ChordScenaValidationError     code = "chord.scena_validation_error"
    ├── ChordExpansionError           code = "chord.expansion_error"
    └── ChordCanonicalisationError    code = "chord.canonicalisation_error"

Runtime error:

    ChordRuntimeError                 code = "chord.runtime_error"

Canonical string format::

    [{code}] {message}
    [{code}] {message} in "{filename}"
    [{code}] {message} at line {line}:{column} in "{filename}"
"""

from __future__ import annotations

from typing import ClassVar


class ChordIngestionError(Exception):
    """Base class for all Chord ingestion pipeline errors.

    Never raised directly; use one of the specific subclasses.

    Attributes:
        code: Machine-readable error code, e.g. ``"chord.parse_error"``.
        message: Human-readable description.
        filename: Source filename, if available.
        line: 1-based source line number, if available.
        column: 0-based source column number, if available.
        underlying: Original exception that triggered this error, if any.
    """

    code: ClassVar[str] = "chord.ingestion_error"

    def __init__(
        self,
        message: str,
        *,
        filename: str | None = None,
        line: int | None = None,
        column: int | None = None,
        underlying: BaseException | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.filename = filename
        self.line = line
        self.column = column
        self.underlying = underlying

    def format(self) -> str:
        """Return the canonical deterministic string representation.

        Format:

            [{code}] {message}
            [{code}] {message} in "{filename}"
            [{code}] {message} at line {line}:{column}
            [{code}] {message} at line {line}:{column} in "{filename}"
        """
        location = _format_location(self.line, self.column)
        origin = _format_origin(self.filename)

        parts = [f"[{self.code}] {self.message}"]
        if location:
            parts.append(f" at {location}")
        if origin:
            parts.append(f" in {origin}")
        return "".join(parts)

    def __str__(self) -> str:
        return self.format()

    def __repr__(self) -> str:
        cls = type(self).__name__
        return (
            f"{cls}("
            f"code={self.code!r}, "
            f"message={self.message!r}, "
            f"filename={self.filename!r}, "
            f"line={self.line!r}, "
            f"column={self.column!r}"
            f")"
        )


class ChordParseError(ChordIngestionError):
    """Raised when the Chord source cannot be parsed.

    Error domain: ``chord.parse_error``
    """

    code: ClassVar[str] = "chord.parse_error"

    def __init__(
        self,
        message: str,
        *,
        filename: str | None = None,
        line: int | None = None,
        column: int | None = None,
        underlying: BaseException | None = None,
        error_kind: str | None = None,
        offending_token: str | None = None,
        expected_tokens: list[str] | None = None,
        snippet: str | None = None,
    ) -> None:
        super().__init__(
            message,
            filename=filename,
            line=line,
            column=column,
            underlying=underlying,
        )
        self.error_kind = error_kind
        self.offending_token = offending_token
        self.expected_tokens = sorted(str(token) for token in (expected_tokens or []))
        self.snippet = snippet

    def format(self) -> str:
        base = super().format()
        extras: list[str] = []

        if self.error_kind:
            extras.append(f"kind={self.error_kind}")
        if self.offending_token:
            extras.append(f"offending_token={self.offending_token}")
        if self.expected_tokens:
            extras.append("expected_tokens=[" + ", ".join(self.expected_tokens) + "]")
        if self.snippet:
            extras.append(f"snippet={self.snippet.replace(chr(10), '\\n')}")

        if not extras:
            return base
        return base + " | " + "; ".join(extras)


class ChordIRError(ChordIngestionError):
    """Raised when the Chord AST cannot be converted to File IR or Scena IR.

    Covers:
    - ``IRBuilder.build_file_ir`` failures
    - ``EffectiveIRBuilder.build_scena_effective_ir`` failures
    - ``ScenaAST.from_effective_ir`` failures
    - source with neither a scena nor a chorus declaration (default-scena
      back-compat: a chorus with no scena lowers via the generated default
      scena instead — see ``chord.bootstrap.chord_to_scena``)

    Error domain: ``chord.ir_error``
    """

    code: ClassVar[str] = "chord.ir_error"


class ChordScenaValidationError(ChordIngestionError):
    """Raised when the ScenaAST contains hard validation errors.

    The embedded ``validation_errors`` list preserves the original structured
    error objects from the validation pass for downstream consumers.

    Error domain: ``chord.scena_validation_error``
    """

    code: ClassVar[str] = "chord.scena_validation_error"

    def __init__(
        self,
        message: str,
        *,
        filename: str | None = None,
        line: int | None = None,
        column: int | None = None,
        underlying: BaseException | None = None,
        validation_errors: list | None = None,
    ) -> None:
        super().__init__(
            message,
            filename=filename,
            line=line,
            column=column,
            underlying=underlying,
        )
        self.validation_errors: list = list(validation_errors or [])


class ChordExpansionError(ChordIngestionError):
    """Raised when the scena expansion pass accumulates hard errors.

    Error domain: ``chord.expansion_error``
    """

    code: ClassVar[str] = "chord.expansion_error"


class ChordCanonicalisationError(ChordIngestionError):
    """Raised when scena canonicalisation fails.

    Error domain: ``chord.canonicalisation_error``
    """

    code: ClassVar[str] = "chord.canonicalisation_error"


class ChordRuntimeError(Exception):
    """Raised when runtime execution fails after ingestion completed.

    Distinct from the ingestion error family; runtime failures occur during
    plan execution / runtime loop execution.
    """

    code: ClassVar[str] = "chord.runtime_error"

    def __init__(
        self,
        message: str,
        *,
        filename: str | None = None,
        underlying: BaseException | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.filename = filename
        self.underlying = underlying

    def format(self) -> str:
        origin = _format_origin(self.filename)
        parts = [f"[{self.code}] {self.message}"]
        if origin:
            parts.append(f" in {origin}")
        return "".join(parts)

    def __str__(self) -> str:
        return self.format()


# ── Private helpers ───────────────────────────────────────────────────────────


def _format_location(line: int | None, column: int | None) -> str:
    if line is None:
        return ""
    if column is None:
        return f"line {line}"
    return f"line {line}:{column}"


def _format_origin(filename: str | None) -> str:
    if not filename:
        return ""
    return f'"{filename}"'


__all__ = [
    "ChordIngestionError",
    "ChordParseError",
    "ChordIRError",
    "ChordScenaValidationError",
    "ChordExpansionError",
    "ChordCanonicalisationError",
    "ChordRuntimeError",
]
