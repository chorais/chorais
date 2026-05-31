"""Chord → Scena semantic bridge (X.5.4.10.A / X.5.4.10.A.2).

Public API:

    chord_to_scena(source, *, filename=None) -> CanonicalScena

Pipeline:

    Chord source
    → Chord AST          (ChordParseError)
    → File IR            (ChordIRError)
    → Scena Effective IR (ChordIRError)
    → ScenaAST           (ChordIRError)
    → Validated Scena    (ChordScenaValidationError)
    → Expanded Scena     (ChordExpansionError)
    → Canonical Scena    (ChordCanonicalisationError)

All internal exceptions are wrapped into the canonical error family defined in
``chord.errors`` (X.5.4.10.A.2).  No internal exception type leaks past the
bridge boundary.
"""

from __future__ import annotations

from dataclasses import dataclass

from chord.errors import (
    ChordCanonicalisationError,
    ChordExpansionError,
    ChordIRError,
    ChordParseError,
    ChordScenaValidationError,
)
from chorais.scena.ast import ScenaAST
from chorais.scena.canonical import CanonicalScena
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.expansion.api import expand_scena
from chorais.scena.validation.api import validate_scena
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ScalarIR
from chord.parser.ast import parse_chord_text


@dataclass
class _BootstrapRegistry:
    """Minimal registry derived from ChordFileIR for bootstrap-pipeline use.

    Satisfies the ScenaRegistry protocol using only the declarations present
    in the parsed source file.  Tool/memory/provider existence checks are out
    of scope for this stage (X.5.4.10.A scope); validate_scena is called with
    ``registry=None`` to skip registry-backed reference resolution.
    """

    choruses: dict[str, object]

    def get_chorus(self, key: str) -> object | None:
        return self.choruses.get(key)

    def merged_registry_entries(self) -> dict[str, ScalarIR]:
        return {}


def chord_to_scena(
    source: str,
    *,
    filename: str | None = None,
) -> CanonicalScena:
    """Parse Chord source and produce a canonical, runtime-ready CanonicalScena.

    This is the first-class, non-legacy path from Chord source to a canonical
    scena.  The pipeline is deterministic: same ``source`` and ``filename``
    always produce the same ``CanonicalScena``.

    All errors raised are instances of the canonical error family from
    ``chord.errors`` (X.5.4.10.A.2).  No internal exception type leaks.

    Pipeline stages and their canonical error types:
        1. Parse Chord source       → ChordParseError
        2. Build File IR            → ChordIRError
        3. Build Scena Effective IR → ChordIRError
        4. Build ScenaAST           → ChordIRError
        5. Validate ScenaAST        → ChordScenaValidationError
        6. Expand scena             → ChordExpansionError
        7. Canonicalise scena       → ChordCanonicalisationError

    Args:
        source: Chord source text.
        filename: Optional source filename — attached to raised errors for
                  line/column attribution (X.5.4.10.A.2).

    Returns:
        CanonicalScena — deterministic, immutable canonical representation.

    Raises:
        ChordParseError: Source cannot be parsed.
        ChordIRError: IR build or mapping failed, or source has no scena.
        ChordScenaValidationError: ScenaAST failed validation.
        ChordExpansionError: Expansion pass accumulated hard errors.
        ChordCanonicalisationError: Canonicalisation pass failed.
    """
    # ── 1. ChordParseError ──────────────────────────────────────────────────
    try:
        ast = parse_chord_text(source, filename=filename)
    except ChordParseError:
        raise
    except Exception as exc:
        raise ChordParseError(
            str(exc),
            filename=filename,
            underlying=exc,
        ) from exc

    # ── 2. ChordIRError — file IR ───────────────────────────────────────────
    try:
        file_ir = IRBuilder().build_file_ir(ast)
    except Exception as exc:
        raise ChordIRError(
            str(exc),
            filename=filename,
            underlying=exc,
        ) from exc

    if not file_ir.scenas:
        raise ChordIRError(
            "source contains no scena declaration",
            filename=filename,
        )

    scena_ir = next(iter(file_ir.scenas.values()))

    # ── 3. ChordIRError — effective IR ──────────────────────────────────────
    try:
        registry = _BootstrapRegistry(choruses=dict(file_ir.choruses))
        effective_ir = EffectiveIRBuilder(file_ir).build_scena_effective_ir(
            scena_ir, registry
        )
    except Exception as exc:
        raise ChordIRError(
            str(exc),
            filename=filename,
            underlying=exc,
        ) from exc

    # ── 4. ChordIRError — ScenaAST mapping ──────────────────────────────────
    try:
        scena_ast = ScenaAST.from_effective_ir(effective_ir)
    except Exception as exc:
        raise ChordIRError(
            str(exc),
            filename=filename,
            underlying=exc,
        ) from exc

    # ── 5. ChordScenaValidationError ────────────────────────────────────────
    # registry=None: tool/memory/provider existence checks are out of scope
    # for this stage (X.5.4.10.A).  Graph integrity is checked in step 4.
    try:
        validated = validate_scena(scena_ast, registry=None)
    except Exception as exc:
        raise ChordScenaValidationError(
            str(exc),
            filename=filename,
            underlying=exc,
        ) from exc

    if validated.has_errors:
        hard_errors = sorted(
            (err for err in validated.errors if err.severity == "error"),
            key=lambda e: (e.code, e.message),
        )
        messages = "; ".join(
            f"[{err.code}] {err.message}" for err in hard_errors
        )
        raise ChordScenaValidationError(
            messages,
            filename=filename,
            validation_errors=list(hard_errors),
        )

    # ── 6. ChordExpansionError ───────────────────────────────────────────────
    try:
        expanded = expand_scena(validated, registry=None)
    except Exception as exc:
        raise ChordExpansionError(
            str(exc),
            filename=filename,
            underlying=exc,
        ) from exc

    # ── 7. ChordCanonicalisationError ───────────────────────────────────────
    try:
        canonical = canonicalise(expanded)
    except Exception as exc:
        raise ChordCanonicalisationError(
            str(exc),
            filename=filename,
            underlying=exc,
        ) from exc

    return canonical


__all__ = ["chord_to_scena"]
