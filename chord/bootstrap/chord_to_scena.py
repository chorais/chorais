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

from dataclasses import dataclass, replace
import os
from pathlib import Path

from chord.errors import (
    ChordCanonicalisationError,
    ChordExpansionError,
    ChordIRError,
    ChordParseError,
    ChordScenaValidationError,
)
from chord.stdlib.loader import StandardLibrary, StdlibRegistry
from chorais.scena.ast import ScenaAST
from chorais.scena.canonical import CanonicalScena
from chorais.scena.canonicalisation.api import canonicalise
from chorais.scena.expansion.api import expand_scena
from chorais.scena.validation.api import validate_scena
from chord.ir.builder import IRBuilder
from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import ScalarIR, ScenaIR, RunChorusIR
from chord.bootstrap.assembly_lowering import lower_assembly_stages, lower_cluster_stages
from chord.bootstrap.scena_output_lowering import lower_scena_outputs
from chord.lowering.scena_provenance import build_canonical_provenance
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


def _load_stdlib_registry_for_bootstrap() -> StdlibRegistry | None:
    """Load the StdlibRegistry for governance profile resolution.
    
    Attempts to locate and load the standard library from:
    1. CHORAIS_STD_DIR environment variable
    2. Repository-local standard_library/ directory
    3. Current working directory standard_library/
    
    Returns:
        Populated StdlibRegistry, or None if stdlib cannot be located/loaded
    """
    stdlib_path = None
    
    # Try CHORAIS_STD_DIR environment variable first
    env_path = os.environ.get("CHORAIS_STD_DIR")
    if env_path:
        stdlib_path = Path(env_path)
        if stdlib_path.exists() and stdlib_path.is_dir():
            try:
                registry = StdlibRegistry()
                StandardLibrary.load_all(registry, base_path=stdlib_path)
                return registry
            except Exception:
                pass
    
    # Try cwd/standard_library
    cwd_stdlib = Path.cwd() / "standard_library"
    if cwd_stdlib.exists() and cwd_stdlib.is_dir():
        try:
            registry = StdlibRegistry()
            StandardLibrary.load_all(registry, base_path=cwd_stdlib)
            return registry
        except Exception:
            pass
    
    # Try parent directories (up to 5 levels)
    current = Path.cwd()
    for _ in range(5):
        parent_stdlib = current.parent / "standard_library"
        if parent_stdlib.exists() and parent_stdlib.is_dir():
            try:
                registry = StdlibRegistry()
                StandardLibrary.load_all(registry, base_path=parent_stdlib)
                return registry
            except Exception:
                pass
        current = current.parent
        if current == current.parent:  # Reached filesystem root
            break
    
    return None


def _generate_default_scena(file_ir) -> ScenaIR:
    """Generate a default scena when none is explicitly declared.
    
    This enables backward compatibility with chord files that don't have
    an explicit scena block. The default scena simply runs the first
    chorus declared in the file.
    
    Args:
        file_ir: ChordFileIR containing choruses and other declarations
        
    Returns:
        ScenaIR with minimal configuration to run a chorus
        
    Raises:
        ValueError: If no choruses are present in the file
    """
    if not file_ir.choruses:
        raise ValueError(
            "Cannot generate default scena: no choruses declared in source"
        )
    
    # Use the first chorus as the default target
    chorus_key = next(iter(file_ir.choruses.keys()))
    chorus_ir = file_ir.choruses[chorus_key]
    
    # Extract name and version from the chorus IR (not the key)
    chorus_name = chorus_ir.name
    chorus_version = chorus_ir.version
    
    # Generate a default scena that delegates to the chorus
    # SF-9 (AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §6, RECLASSIFIED):
    # this version literal belongs to a generated bootstrap artifact, not a
    # loaded declaration — it does not participate in canonical registry
    # identity formation (generated-content metadata).
    default_scena = ScenaIR(
        name="DefaultScena",
        version="1.0",
        run=RunChorusIR(
            name=chorus_name,
            version=chorus_version,
        ),
        stages={},  # No explicit stages; all execution happens via chorus
        entry_stage=None,
    )
    
    return default_scena



def canonical_scena_from_file_ir(
    file_ir: Any,
    scena_ir: ScenaIR,
    *,
    filename: str | None = None,
) -> CanonicalScena:
    """Canonicalise a held ScenaIR through the single authoritative chain.

    Shared L1→L2 lowering used by :func:`chord_to_scena` (source entry) and by
    execution-side context builders that hold a parsed ``ChordFileIR``
    (ECOS-A WU-6 S7 bypass removal — the routing context consumes the contract
    chain rather than stopping at L1).

    Pipeline stages and canonical error types (steps 3–7 of ``chord_to_scena``):
        3. Build Scena Effective IR → ChordIRError
        4. Build ScenaAST           → ChordIRError
        5. Validate ScenaAST        → ChordScenaValidationError
        6. Expand scena             → ChordExpansionError
        7. Canonicalise scena       → ChordCanonicalisationError
    """
    # ── 3. ChordIRError — effective IR ───────────────────────────────────
    try:
        registry = _BootstrapRegistry(choruses=dict(file_ir.choruses))
        stdlib_registry = _load_stdlib_registry_for_bootstrap()
        effective_ir = EffectiveIRBuilder(file_ir, stdlib_registry=stdlib_registry).build_scena_effective_ir(
            scena_ir, registry
        )
    except Exception as exc:
        raise ChordIRError(
            str(exc),
            filename=filename,
            underlying=exc,
        ) from exc

    # ── 4. ChordIRError — ScenaAST mapping ───────────────────────────────
    try:
        scena_ast = ScenaAST.from_effective_ir(effective_ir)
    except Exception as exc:
        raise ChordIRError(
            str(exc),
            filename=filename,
            underlying=exc,
        ) from exc

    # ── 5. ChordScenaValidationError ─────────────────────────────────────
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

    # ── 6. ChordExpansionError ───────────────────────────────────────────
    try:
        expanded = expand_scena(validated, registry=None)
    except Exception as exc:
        raise ChordExpansionError(
            str(exc),
            filename=filename,
            underlying=exc,
        ) from exc

    # ── 7. ChordCanonicalisationError ────────────────────────────────────
    try:
        canonical = canonicalise(expanded)
    except Exception as exc:
        raise ChordCanonicalisationError(
            str(exc),
            filename=filename,
            underlying=exc,
        ) from exc

    # ── Merge provenance + projection evidence (WU-8 I-2/I-3) ────────────
    # Attached at the L1→L2 boundary: the merged ScenaIR carries H.3.3 merge
    # evidence and L1-only contract fields that die at the ScenaAST hop.
    # Provenance is evidence carriage, not canonical form — it never enters
    # to_dict()/serialise() or the canonical structure hash.
    canonical = replace(canonical, provenance=build_canonical_provenance(scena_ir))

    # ── Assembly-graph lowering (ALPHA-DEMO:4 WP1/WP2/WP3) ────────────────
    # Conservative trigger: only when canonicalisation produced no stages AND
    # the scena's run directive resolves to an assembly graph with nodes.
    # Golden fixtures (empty-node assemblies) and host-style scenas are
    # untouched; the _synthesize_default_stages fallback remains authoritative
    # for anything lowering does not apply to.
    canonical = lower_assembly_stages(canonical, file_ir, scena_ir, filename=filename)

    # ── Cluster-stage lowering (WS6-A) ───────────────────────────────────
    # Conservative trigger: only canonical stages typed ``cluster`` are
    # attested and annotated; scenas without authored cluster stages are
    # returned unchanged. Loud at the L1→L2 boundary for malformed cluster
    # authoring (wrong row count, absent carriage, memberless clusters);
    # evidence is carried in metadata only (canonical hash preserved).
    canonical = lower_cluster_stages(canonical, file_ir, scena_ir, filename=filename)

    # ── Scena-level declared-output lowering (WS3-D D5, Option B) ────────
    # Strictly additive: no outputs declared → unchanged (golden byte-identity
    # preserved). Declared outputs lower into a synthesized terminal stage
    # consuming the existing canonical output_bindings pathway.
    canonical = lower_scena_outputs(canonical, file_ir, scena_ir, filename=filename)

    return canonical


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
        # Backward compatibility: generate a default scena if none declared
        try:
            default_scena = _generate_default_scena(file_ir)
            scena_ir = default_scena
        except ValueError as exc:
            raise ChordIRError(
                str(exc),
                filename=filename,
            ) from exc
    else:
        scena_ir = next(iter(file_ir.scenas.values()))

    # ── 3-7. Effective IR → ScenaAST → validate → expand → canonicalise ──
    # (single authoritative chain, shared with canonical_scena_from_file_ir)
    return canonical_scena_from_file_ir(file_ir, scena_ir, filename=filename)


__all__ = ["canonical_scena_from_file_ir", "chord_to_scena"]
