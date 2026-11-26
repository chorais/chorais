"""Governed implementation constants for registry identity surfaces.

This module holds named, governed implementation constructs that represent
ratified registry behaviour. Constants here are classification-bearing: each
declares which identity class it belongs to under ADR-0151 (Registry Identity
Model) and the governing authority determination that ratified it.

Do not introduce silent defaults outside this module; a default that is part
of the registry identity contract must be named, annotated, and governed here
or in a ratifying determination.
"""

from __future__ import annotations

# CLASSIFICATION: EXECUTION CONTEXT (not canonical identity creation).
#
# Ratified by AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 §4 (A2, CODIFIED): the
# workspace namespace default functions as ambient execution context — the
# local, mutable, runtime-registry scope — and does not fabricate distinct
# registry identities. Absence of a namespace at a registration surface
# declares workspace scope by surface contract; it is not canonical identity
# creation. Note the two fallback sites flagged in the same determination
# (`_coerce_namespace` unrecognized-value fallback and the stdlib loader's
# `_infer_namespace` path-failure fallback) are NOT covered by this default:
# per the determination's direction they fail closed rather than coercing to
# workspace, because silent coercion would fabricate a namespace.
DEFAULT_WORKSPACE_NAMESPACE = "workspace"

__all__ = ["DEFAULT_WORKSPACE_NAMESPACE"]
