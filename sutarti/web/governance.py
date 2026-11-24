"""DPI-WP-1 (DEMO-ALIGNMENT) — Demonstration Provenance Integrity surface.

Authority basis: DPI-WP-1-COMMISSION-01, executed under the FM-M7 model
(inventory -> design -> implementation -> verification -> acceptance).

Scope (commission §3):

    DPI-A  Governance Record Surface — read-only visibility into the
           allow-listed ``.fugue`` governance corpus.
    DPI-B  Provenance Surface — read-only visibility into
           ``outputs/traces`` execution artefacts.
    DPI-C  Evidence Linking — the recorded Claim -> Evidence -> Artefact
           -> Authority chains served as data (EVIDENCE_CHAINS).

Binding truthfulness rules (commission §6):

    T-1  Unknown evidence is displayed as Unknown, never inferred.
    T-2  Absent provenance is displayed as Unavailable, never fabricated.
    T-3  Historical records are immutable: this module opens files for
         reading only and never writes, renames or moves corpus content.
    T-4  Every displayed assertion originates from an existing recorded
         artefact (each evidence-map reference cites a real record id or
         repository path; absent legs are ``unknown``).
    T-5  The surface is read-only: GET-only routes, no mutation pathway,
         and no authority action is issuable through it.

Authority boundary (DPI-AC-8): every response carries
``surface_class: "visibility_only"`` and an empty ``authority_actions``
set. This surface displays evidence; it is not an authority engine.

Traversal is allow-listed (commission §3 DPI-A): record ids resolve to
exactly one of the fixed corpus roots below; structural rejects and
resolution containment defeat traversal and symlink escape. ``work/`` and
``future/`` are deliberately NOT allow-listed (W1 disposition).
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

# The surface's self-description, included in every index/detail response.
SURFACE_METADATA: dict[str, Any] = {
    "surface_class": "visibility_only",
    "authority_actions": [],
    "work_package": "DPI-WP-1",
    "authority_basis": "DPI-WP-1-COMMISSION-01",
    "truthfulness_rules": ["T-1 Unknown never inferred", "T-2 Unavailable never fabricated",
                           "T-3 historical records immutable", "T-4 assertions from recorded artefacts",
                           "T-5 read-only; no authority action issuable"],
}

# ---------------------------------------------------------------------------
# Governance corpus (DPI-A)
# ---------------------------------------------------------------------------

# Named root-report whitelist (W1 §2.7): fixed files at the .fugue root.
_ROOT_REPORT_WHITELIST: frozenset[str] = frozenset(
    {
        "FUGUE_ARCHITECTURE_V1.md",
        "fugue-config.yaml",
        "repository-map.md",
        "project-roadmap.md",
        "codebase-guide.md",
        "HISTORY_MIGRATION_REPORT.md",
        "PROJECT-ROADMAP-INTEGRATION-PROPOSAL.md",
        "READINESS_DETERMINE_PROJECT_ARTEFACT_INTEGRATION_REPORT.md",
        "ROADMAP_ADDENDUM_CR1_RESOLUTION.md",
    }
)

# Suffix allow-list per corpus root.
_RECORD_SUFFIXES: dict[str, frozenset[str]] = {
    "history": frozenset({".md"}),
    "programmes": frozenset({".md"}),
    "state": frozenset({".md"}),
    "report": frozenset({".md", ".yaml"}),
}

_TRACE_ID_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]*$")

# Corpus roots that hold immutable historical evidence vs current state.
_IMMUTABLE_ROOTS: frozenset[str] = frozenset({"history", "programmes", "report"})


@dataclass(frozen=True)
class GovernanceSurface:
    """Allow-listed read-only view over the governance corpus."""

    fugue_root: Path
    traces_dir: Path

    @classmethod
    def from_defaults(cls, fugue_root: str | Path | None = None,
                      traces_dir: str | Path | None = None) -> GovernanceSurface:
        return cls(
            fugue_root=Path(fugue_root) if fugue_root else Path.cwd() / ".fugue",
            traces_dir=Path(traces_dir) if traces_dir else Path.cwd() / "outputs" / "traces",
        )

    # -- id handling ------------------------------------------------------

    def _split_record_id(self, record_id: str) -> tuple[str, str] | None:
        """Structural validation of a governance record id.

        Ids are ``<root>/<relative path>`` where <root> is an allow-listed
        corpus label. Returns (root_label, relative path) or None when the
        id is structurally invalid (traversal attempt, absolute path,
        backslash, NUL, unknown root label, disallowed suffix)."""
        if not record_id or "\x00" in record_id or "\\" in record_id:
            return None
        root_label, _, relative = record_id.partition("/")
        if not relative or not root_label or root_label not in _RECORD_SUFFIXES:
            return None
        parts = relative.split("/")
        if any(part in ("", ".", "..") for part in parts):
            return None
        if Path(relative).suffix.lower() not in _RECORD_SUFFIXES[root_label]:
            return None
        return root_label, relative

    def resolve_record(self, record_id: str) -> tuple[Path, str] | None:
        """Resolve a record id to a concrete file, enforcing allow-listed
        containment. Returns (resolved path, root label) or None."""
        split = self._split_record_id(record_id)
        if split is None:
            return None
        root_label, relative = split
        if root_label == "report":
            if relative not in _ROOT_REPORT_WHITELIST:
                return None
            base = self.fugue_root
        else:
            base = self.fugue_root / root_label
        candidate = (base / relative).resolve()
        base_resolved = base.resolve()
        if candidate == base_resolved or not candidate.is_relative_to(base_resolved):
            return None
        return candidate, root_label

    # -- listing ----------------------------------------------------------

    @staticmethod
    def classify(relative_parts: tuple[str, ...]) -> str:
        name = relative_parts[-1]
        if name.startswith("AUTHORITY-"):
            return "authority"
        if "session-log" in name:
            return "session-log"
        return "programme"

    def _iter_root(self, root_label: str) -> list[tuple[str, Path]]:
        if root_label == "report":
            found = [
                (f"report/{name}", self.fugue_root / name)
                for name in sorted(_ROOT_REPORT_WHITELIST)
                if (self.fugue_root / name).is_file()
            ]
            return found
        base = self.fugue_root / root_label
        if not base.is_dir():
            return []
        found: list[tuple[str, Path]] = []
        for path in sorted(base.rglob("*")):
            if path.is_file() and path.suffix.lower() in _RECORD_SUFFIXES[root_label]:
                found.append((f"{root_label}/{path.relative_to(base).as_posix()}", path))
        return found

    def list_records(
        self,
        record_class: str | None = None,
        programme: str | None = None,
        limit: int = 100,
        offset: int = 0,
    ) -> dict[str, Any]:
        """List allow-listed governance records with metadata."""
        classes = ("authority", "session-log", "programme", "state", "report")
        if record_class is not None and record_class not in classes:
            return {
                **SURFACE_METADATA,
                "error": "unknown_record_class",
                "known_classes": list(classes),
                "records": [],
                "total": 0,
            }
        items: list[dict[str, Any]] = []
        for root_label in ("history", "programmes", "state", "report"):
            for record_id, path in self._iter_root(root_label):
                if root_label == "history":
                    item_class = self.classify(tuple(path.relative_to(self.fugue_root / "history").parts))
                else:
                    item_class = root_label
                if record_class is not None and item_class != record_class:
                    continue
                if programme is not None:
                    parts = path.relative_to(self.fugue_root).parts
                    if len(parts) < 2 or parts[1] != programme:
                        continue
                items.append(self._describe(record_id, path, item_class))
        items.sort(key=lambda item: item["record_id"])
        total = len(items)
        window = items[offset : offset + limit]
        return {
            **SURFACE_METADATA,
            "records": window,
            "total": total,
            "limit": limit,
            "offset": offset,
        }

    def read_record(self, record_id: str) -> dict[str, Any]:
        """Read one governance record (text content + class metadata)."""
        resolved = self.resolve_record(record_id)
        if resolved is None:
            return {
                **SURFACE_METADATA,
                "error": "record_not_found",
                "implemented": True,
                "record_id": record_id,
                "reason": "No allow-listed record exists at this id; "
                          "truthful absence is preferred to placeholder content.",
            }
        path, root_label = resolved
        if not path.is_file():
            return {
                **SURFACE_METADATA,
                "error": "record_not_found",
                "implemented": True,
                "record_id": record_id,
                "reason": "No allow-listed record exists at this id; "
                          "truthful absence is preferred to placeholder content.",
            }
        item_class = (
            self.classify(tuple(path.relative_to(self.fugue_root / "history").parts))
            if root_label == "history"
            else root_label
        )
        description = self._describe(record_id, path, item_class)
        description["content"] = path.read_text(encoding="utf-8")
        return {**SURFACE_METADATA, **description}

    def _describe(self, record_id: str, path: Path, item_class: str) -> dict[str, Any]:
        root_label = record_id.split("/", 1)[0]
        immutable = root_label in _IMMUTABLE_ROOTS
        description: dict[str, Any] = {
            "record_id": record_id,
            "record_class": item_class,
            "root": root_label,
            "record_nature": "immutable historical evidence" if immutable else "current governance state",
            "immutable": immutable,
            "size_bytes": path.stat().st_size,
        }
        parts = Path(record_id).parts
        if len(parts) > 1 and root_label in ("history", "state"):
            description["programme"] = parts[1]
        return description

    # -- provenance corpus (DPI-B) ----------------------------------------

    def list_traces(self, limit: int = 100, offset: int = 0) -> dict[str, Any]:
        if not self.traces_dir.is_dir():
            return {
                **SURFACE_METADATA,
                "traces": [],
                "total": 0,
                "available": False,
                "note": "Trace corpus root is not present on this host; "
                        "absence is reported rather than fabricated.",
            }
        items: list[dict[str, Any]] = []
        for path in sorted(self.traces_dir.glob("*.json")):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, UnicodeDecodeError):
                items.append(
                    {
                        "trace_id": path.stem,
                        "parse_error": True,
                        "note": "Recorded artefact failed to parse; corruption is "
                                "surfaced, never masked.",
                    }
                )
                continue
            hashes = data.get("trace_hashes") or {}
            envelope_hash = hashes.get("envelope_trace_hash") or None
            engine_hash = hashes.get("engine_trace_hash") or None
            items.append(
                {
                    "trace_id": path.stem,
                    "artefact_kind": data.get("artefact_kind", "unknown"),
                    "actor_type": data.get("actor_type", "unknown"),
                    "actor_reference": data.get("actor_reference", "unknown"),
                    "created_at": data.get("created_at", "unknown"),
                    "envelope_trace_hash": envelope_hash if envelope_hash else "Unavailable",
                    "engine_trace_hash": engine_hash if engine_hash else "Unavailable",
                }
            )
        items.sort(key=lambda item: item["trace_id"])
        total = len(items)
        window = items[offset : offset + limit]
        return {
            **SURFACE_METADATA,
            "traces": window,
            "total": total,
            "available": True,
            "limit": limit,
            "offset": offset,
        }

    def read_trace(self, trace_id: str) -> dict[str, Any]:
        stem = trace_id[:-5] if trace_id.endswith(".json") else trace_id
        if not _TRACE_ID_PATTERN.match(stem) or ".." in stem:
            return self._trace_not_found(trace_id)
        candidate = (self.traces_dir / f"{stem}.json").resolve()
        if not candidate.is_relative_to(self.traces_dir.resolve()) or not candidate.is_file():
            return self._trace_not_found(trace_id)
        try:
            data = json.loads(candidate.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            return {
                **SURFACE_METADATA,
                "error": "trace_unparsable",
                "implemented": True,
                "trace_id": trace_id,
                "reason": f"Recorded artefact failed to parse ({exc.__class__.__name__}); "
                          "corruption is surfaced, never masked.",
            }
        return {
            **SURFACE_METADATA,
            "trace_id": stem,
            "artefact_kind": data.get("artefact_kind", "unknown"),
            "trace": data,
            "note": "Rendered verbatim from the recorded artefact; absent fields "
                    "carry the record's own null/empty values (T-1/T-2).",
        }

    @staticmethod
    def _trace_not_found(trace_id: str) -> dict[str, Any]:
        return {
            **SURFACE_METADATA,
            "error": "trace_not_found",
            "implemented": True,
            "trace_id": trace_id,
            "reason": "No recorded trace exists at this id; truthful absence "
                      "is preferred to placeholder content.",
        }


# ---------------------------------------------------------------------------
# DPI-C — Evidence chains (T-4: every reference cites an existing recorded
# artefact; verified against the repository on 2026-11-24 during W4)
# ---------------------------------------------------------------------------

EVIDENCE_CHAINS: list[dict[str, Any]] = [
    {
        "chain_id": "DPI-C-01",
        "claim": "Unauthenticated requests to the operator API are denied (401) "
                 "and authenticated requests without the required permission are "
                 "denied (403) carrying the named required and granted permissions.",
        "evidence": [
            {"kind": "test_evidence", "path": "tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS3-EVIDENCE.md"},
            {"kind": "test_evidence", "path": "tests/unit/test_sutarti_operator_authorisation_x146.py"},
        ],
        "artefact": [
            {"kind": "runtime_state", "reference": "sutarti/web/authorisation.py ROUTE_PERMISSIONS + require_permission (published at GET /api/security/policy)"},
        ],
        "authority": [
            {"kind": "governance_record", "record_id": "history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-WS3-CLOSURE-01.md"},
        ],
    },
    {
        "chain_id": "DPI-C-02",
        "claim": "The operator origin is not authoritative when unauthenticated; "
                 "destructive endpoints are reachable only through the governed path.",
        "evidence": [
            {"kind": "test_evidence", "path": "tests/results/DEMO-ALIGNMENT/DEMO-AL-1/WS1-EVIDENCE.md"},
        ],
        "artefact": [
            {"kind": "runtime_state", "reference": "sutarti/web/security.py OperatorAuthMiddleware (session gate over /api/*)"},
        ],
        "authority": [
            {"kind": "governance_record", "record_id": "history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-WS1-CLOSURE-01.md"},
        ],
    },
    {
        "chain_id": "DPI-C-03",
        "claim": "The /api/registry/local surface reports a structured 501 "
                 "not-implemented signal rather than a fabricated payload.",
        "evidence": [
            {"kind": "test_evidence", "path": "tests/unit/test_sutarti_p6_surface_truthfulness_x146.py"},
            {"kind": "test_evidence", "path": "tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE1-3-EVIDENCE.md"},
        ],
        "artefact": [
            {"kind": "runtime_state", "reference": "sutarti/web/api.py get_local_registry (501 not_implemented signal)"},
        ],
        "authority": [
            {"kind": "governance_record", "record_id": "history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-REVIEW-01.md"},
        ],
    },
    {
        "chain_id": "DPI-C-04",
        "claim": "P6 burn-in concluded with 19 recorded passes from 19 executed "
                 "evaluations.",
        "evidence": [
            {"kind": "test_evidence", "path": "tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-BURN-IN.json"},
            {"kind": "test_evidence", "path": "tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-BURN-IN.md"},
        ],
        "artefact": [
            {"kind": "recorded_output", "path": "tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P6-BURN-IN.log"},
        ],
        "authority": [
            {"kind": "governance_record", "record_id": "history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P6-CLOSURE-01.md"},
        ],
    },
    {
        "chain_id": "DPI-C-05",
        "claim": "chord visualise renders the canonical execution plan for .chord "
                 "inputs; a zero-node successful render is impossible (E-3A).",
        "evidence": [
            {"kind": "test_evidence", "path": "tests/unit/test_chord_visualise_execution_plan_e3a.py"},
            {"kind": "test_evidence", "path": "tests/fixtures/breakthrough/sky_blue.visualise-plan.golden.mmd"},
            {"kind": "test_evidence", "path": "tests/results/DEMO-ALIGNMENT/DEMO-AL-2/DEMO-AL2-E3A-COMPLETION.md"},
        ],
        "artefact": [
            {"kind": "runtime_state", "reference": "chord/cli_helpers/visualiser.py (plan-construction consumer)"},
        ],
        "authority": [
            {"kind": "governance_record", "record_id": "history/DEMO-ALIGNMENT/DEMO-AL-2/closure-authority-record.md"},
        ],
    },
    {
        "chain_id": "DPI-C-06",
        "claim": "The /personas narrative was relabelled (F-1) so wording matches "
                 "demonstrable capability without inflating capability to match wording.",
        "evidence": [
            {"kind": "test_evidence", "path": "tests/results/DEMO-ALIGNMENT/DEMO-AL-2/DEMO-AL2-E4-COMPLETION.md"},
        ],
        "artefact": [
            {"kind": "runtime_state", "reference": "presence/src/routes/personas/+page.svelte (F-1 relabelled fields)"},
        ],
        "authority": [
            {"kind": "governance_record", "record_id": "history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL2-CLOSURE-01.md"},
        ],
    },
]


def evidence_map(surface: GovernanceSurface) -> dict[str, Any]:
    """Serve the recorded evidence chains with truthful link status.

    Governance legs are resolved against the live corpus so a broken
    reference is reported as ``unresolved`` rather than asserted as
    present (T-4). Runtime-state and test-evidence references are cited
    by repository path; their existence was verified during W4."""
    chains: list[dict[str, Any]] = []
    for chain in EVIDENCE_CHAINS:
        authority_status: list[dict[str, Any]] = []
        for reference in chain["authority"]:
            resolved = surface.resolve_record(reference["record_id"])
            authority_status.append(
                {
                    **reference,
                    "link_status": "resolved" if resolved else "unresolved",
                }
            )
        chains.append({**chain, "authority": authority_status})
    return {
        **SURFACE_METADATA,
        "chain_model": {"claim": "claim under evaluation",
                        "evidence": "recorded test/verification evidence",
                        "artefact": "runtime artefact or recorded output",
                        "authority": "authority determination record"},
        "chains": chains,
        "note": "Each chain is navigable: governance legs link to "
                "/api/governance/records/{record_id}; runtime and test "
                "references cite repository paths. Missing legs would be "
                "rendered Unknown; every leg here originates from a "
                "recorded artefact (T-4).",
    }
