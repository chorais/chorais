"""Canonical provenance builder (ECOS-A WU-8 — ADR-0078 C1 / C3).

Builds the :class:`chorais.scena.canonical.CanonicalProvenance` evidence
block attached to a ``CanonicalScena`` at the L1→L2 bridge
(``chord.bootstrap.chord_to_scena.canonical_scena_from_file_ir``).

Authority position (AO-2 — single lowering authority): this is lowering-side
evidence carriage.  The provenance block is NOT part of the canonical
semantic form — it is excluded from ``CanonicalScena.to_dict()`` /
``serialise()`` and therefore from the canonical structure hash.  The
governance-controlled golden surface is unchanged by its existence.

Evidence source: the merged L1 ``ScenaIR`` (post-``ScenaMerger``).  The merge
evidence (``origins``, ``merge_report``, ``conflicts``,
``inheritance_traces``) dies at the ScenaAST hop; L1-only contract fields
(``concurrency_determinism`` SC-1…SC-7, ``replay_metadata`` RPL-1…RPL-8) are
not representable in L2 canonical form.  C1 discharges both as:

* verbatim merge evidence on ``CanonicalProvenance`` (C3 carriage), and
* hashed projection records ``{field, reason, digest_of_l1_form}`` (C1).

The digest is sha256 over the canonical JSON (``sort_keys``, compact
separators — the same convention as ``CanonicalScena.structure_hash``) of
``dataclasses.asdict`` of the L1 form.
"""

from __future__ import annotations

import copy
import dataclasses
import hashlib
import json
from typing import Any

from chord.ir.types import ConcurrencyDeterminismIR, ScenaIR
from chorais.scena.canonical import (
    CanonicalProjectionRecord,
    CanonicalProvenance,
)

PROJECTION_REASON = "not_representable_in_L2_canonical_form"


def _to_jsonable(value: Any) -> Any:
    """Recursively project an L1 form into JSON-encodable structures.

    Dataclass instances (ValueIR family, ConcurrencyDeterminismIR) become
    field-name dicts; dict/list/tuple containers are walked; primitives pass
    through.  Deterministic: field order is normalised by ``sort_keys`` at
    JSON encoding time.
    """
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return {
            f.name: _to_jsonable(getattr(value, f.name))
            for f in dataclasses.fields(value)
        }
    if isinstance(value, dict):
        return {str(k): _to_jsonable(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_to_jsonable(v) for v in value]
    return value


def _l1_form_digest(l1_form: Any) -> str:
    """sha256 over the canonical JSON of an L1 form (ADR-0078 C1)."""
    payload = _to_jsonable(l1_form)
    canonical_json = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical_json.encode("utf-8")).hexdigest()


def _projection_record(field: str, l1_form: Any) -> CanonicalProjectionRecord:
    return CanonicalProjectionRecord(
        field=field,
        reason=PROJECTION_REASON,
        digest_of_l1_form=_l1_form_digest(l1_form),
    )


def build_canonical_provenance(scena_ir: ScenaIR) -> CanonicalProvenance:
    """Build the canonical provenance block from a merged L1 ``ScenaIR``.

    Evidence is deep-copied out of the L1 object so later mutation of the IR
    cannot alter recorded provenance; ``CanonicalProvenance`` freezes the
    copies on construction.
    """
    return CanonicalProvenance(
        origins=copy.deepcopy(scena_ir.origins),
        merge_report=copy.deepcopy(scena_ir.merge_report),
        conflicts=copy.deepcopy(scena_ir.conflicts),
        inheritance_traces=copy.deepcopy(scena_ir.inheritance_traces),
        projection_records=(
            _projection_record(
                "concurrency_determinism",
                scena_ir.concurrency_determinism,
            ),
            _projection_record("replay_metadata", scena_ir.replay_metadata),
        ),
    )


__all__ = ["PROJECTION_REASON", "build_canonical_provenance"]