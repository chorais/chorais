"""AST and semantic path utilities for scena validation (X.5.1.8).

All path functions are deterministic and pure — same inputs always produce
the same outputs. Used by error helpers and all validation passes.
"""

from __future__ import annotations


def ast_path_for(node_type: str, *identifiers: str) -> tuple[str, ...]:
    """Build a deterministic AST path tuple for a node type and identifiers.

    The root is always "scena". node_type is the second segment, followed
    by any positional identifiers. Empty identifier strings are excluded.

    Examples::

        ast_path_for("stages", "0")            → ("scena", "stages", "0")
        ast_path_for("stages", "my_stage")     → ("scena", "stages", "my_stage")
        ast_path_for("transitions")            → ("scena", "transitions")
        ast_path_for("metadata", "author")     → ("scena", "metadata", "author")

    Args:
        node_type: The AST node category (e.g. "stages", "transitions", "metadata").
        *identifiers: Optional positional identifiers (stage name, index, field name).

    Returns:
        Immutable tuple of non-empty path segments.
    """
    parts: list[str] = ["scena", node_type]
    parts.extend(str(i) for i in identifiers if str(i))
    return tuple(parts)


def semantic_path_for(node_type: str, *identifiers: str) -> str:
    """Build a dot-notation semantic path string.

    Mirrors ast_path_for() but returns a dot-separated string rather than
    a tuple, suitable for ScenaError.semantic_path.

    Examples::

        semantic_path_for("stages", "my_stage")     → "scena.stages.my_stage"
        semantic_path_for("metadata")               → "scena.metadata"
        semantic_path_for("transitions", "a", "b")  → "scena.transitions.a.b"

    Args:
        node_type: The semantic node category.
        *identifiers: Optional positional identifiers.

    Returns:
        Dot-separated path string.
    """
    parts: list[str] = ["scena", node_type]
    parts.extend(str(i) for i in identifiers if str(i))
    return ".".join(parts)


def path_join(*segments: str | tuple[str, ...]) -> tuple[str, ...]:
    """Join path segments (strings or path tuples) into a single path tuple.

    Empty strings are excluded from the result. Tuple segments are unpacked.

    Examples::

        path_join("scena", "stages")               → ("scena", "stages")
        path_join(("scena", "stages"), "my_stage") → ("scena", "stages", "my_stage")
        path_join("a", "", "b")                    → ("a", "b")

    Args:
        *segments: Any mix of path strings and path tuples.

    Returns:
        Flat tuple of non-empty path strings.
    """
    result: list[str] = []
    for seg in segments:
        if isinstance(seg, tuple):
            result.extend(s for s in seg if s)
        else:
            s = str(seg)
            if s:
                result.append(s)
    return tuple(result)


__all__ = ["ast_path_for", "semantic_path_for", "path_join"]
