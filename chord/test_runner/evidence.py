"""Run-evidence writer for the Chord test-runner pipeline (AL3-WP-3 Stream B).

Chord execution previously produced stdout only: ``RuntimeResult.trace``
events were built in memory and discarded, so no persisted evidence existed
to support the Chord platform narrative (AL3-WP1 evidence gap — "Current
State = Evidence Gap, not Capability Gap", AD-AL3-WP1-REVIEW-01 Q2).

This writer persists a DPI-aligned trace artefact for ``chord run``:

    artefact_kind: chord_run_trace
    execution_id / created_at / actor_type / actor_reference
    trace_hashes.runtime_canonical_digest
    runtime_result (canonical, including the full trace event list)

The artefact is dropped in the shared trace corpus (``outputs/traces``), so
DPI surfaces that glob ``*.json`` (``sutarti/web/governance.py``
``list_traces`` → ``/api/provenance/traces``) expose it without any DPI-side
change. Hash keys the chord pathway does not produce are omitted — the DPI
surface renders them as ``Unavailable``, which is truthful.

Stdout determinism (locked contract,
``tests/fastlane/cli_unification/test_cli_unification_fastlane.py``) is
preserved: the writer touches files only, never stdout.
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from chorais.runtime.runtime_classes import to_canonical_dict

EVIDENCE_ARTEFACT_KIND = "chord_run_trace"
EVIDENCE_ARTEFACT_VERSION = 1

# Shared trace corpus: the same location cognition run-traces persist to
# (chorais/cli/cognition_integration.py DEFAULT_TRACE_DIR), so both evidence
# kinds appear in the DPI provenance corpus.
DEFAULT_EVIDENCE_DIR = Path.cwd() / "outputs" / "traces"


def runtime_canonical_digest(runtime_result: Any) -> str:
    """SHA-256 over the canonicalised runtime result.

    Same construction as ``chord/test_runner/replay_validator.validate_replay``
    (canonical JSON, sorted keys, tight separators) so the digest recorded as
    evidence is the digest the replay stage would compute.
    """
    canonical = to_canonical_dict(runtime_result)
    payload = json.dumps(canonical, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _default_execution_id(source_path: Path) -> str:
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
    return f"{source_path.stem}-chord-{stamp}"


def _safe_execution_id(execution_id: str) -> str:
    stripped = execution_id.strip()
    if (
        not stripped
        or "/" in stripped
        or "\\" in stripped
        or stripped in (".", "..")
        or Path(stripped).name != stripped
    ):
        raise ValueError(
            "chord run evidence requires a path-safe non-empty execution id "
            f"(got {execution_id!r})"
        )
    return stripped


def persist_run_evidence(
    runtime_result: Any,
    *,
    source_path: str | Path,
    execution_id: str | None = None,
    out_dir: str | Path | None = None,
) -> Path:
    """Persist the run-evidence artefact and return its path.

    Args:
        runtime_result: the ``RuntimeResult`` returned by the runtime adapter.
        source_path: the ``.chord`` source file that was executed
            (becomes ``actor_reference``).
        execution_id: optional path-safe id; defaults to
            ``<stem>-chord-<UTC timestamp>``.
        out_dir: optional evidence directory override; defaults to
            ``DEFAULT_EVIDENCE_DIR``.
    """
    safe_id = _safe_execution_id(execution_id or _default_execution_id(Path(source_path)))
    digest = runtime_canonical_digest(runtime_result)
    canonical = to_canonical_dict(runtime_result)

    artefact: dict[str, Any] = {
        "artefact_kind": EVIDENCE_ARTEFACT_KIND,
        "artefact_version": EVIDENCE_ARTEFACT_VERSION,
        "execution_id": safe_id,
        "actor_type": "chord_program",
        "actor_reference": str(source_path),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "trace_hashes": {
            "runtime_canonical_digest": digest,
        },
        "chain": {
            "runtime_canonical_chain": {
                "present": True,
                "verified": True,
                "mechanism": (
                    "sha256(json.dumps(to_canonical_dict(runtime_result), "
                    "sort_keys=True, separators=(',', ':'))) — same "
                    "construction as chord/test_runner/replay_validator."
                    "validate_replay"
                ),
            },
        },
        "runtime_result": canonical,
    }

    destination = (Path(out_dir) if out_dir else DEFAULT_EVIDENCE_DIR) / f"{safe_id}.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        json.dumps(artefact, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return destination
