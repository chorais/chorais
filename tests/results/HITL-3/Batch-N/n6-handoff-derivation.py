"""N6 evidence derivation — handoff-contract corpus replay (O5).

Read-only verification of the implemented response handoff contract against
the Batch M validated design outputs. Replays the runtime derivation
(``chorais.providers.completion_handoff.derive_completion_metadata``) over
the full F-3 corpus basis and compares every field of the seven-field family
against the validated oracle:

- oracle:  ``materialisations-f/handoff-contract-validation-m54f.json``
  (``rows`` dict keyed by model tag ``a``/``b``; 336 rows each — 672 total;
  per-row validated values; the adopted ``prompt_eval_count`` is recorded as
  ``candidate_prompt_eval_count``);
- corpus:  ``materialisations-f/model-{a,b}/corpus-m54f.jsonl`` (the F-3
  derivation source; every row carries ``raw_summary`` — ``done_reason``,
  ``eval_count``, ``prompt_eval_count`` — ``parameters.max_tokens``, and the
  full ``output`` text).

Input-fidelity note (recorded in N6-work-unit.md §7): the ledger's
``raw_summary`` is the bridge-recorded provider summary captured at the same
crossing as the oracle values; the full raw ollama payload was not persisted
per-row. ``raw_summary`` carries exactly the payload keys the derivation
reads, so it is the faithful recorded stand-in for ``raw_output``. The
derivation itself is the runtime module under test — the same code the
backend invokes (attachment point 1), not a re-implementation (FM-13).

No Batch M artefact is modified; no N6 artefact is written by this script
other than its evidence JSON.

Run from repository root:

    .venv/bin/python tests/results/HITL-3/Batch-N/n6-handoff-derivation.py
"""

from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from chorais.providers.completion_handoff import (
    COMPLETION_METADATA_FIELDS,
    derive_completion_metadata,
)

RESULTS = Path(__file__).resolve().parent
BATCH_M = RESULTS.parent / "Batch-M"
F_DIR = BATCH_M / "materialisations-f"
ORACLE_PATH = F_DIR / "handoff-contract-validation-m54f.json"
LEDGERS = {tag: F_DIR / f"model-{tag}" / "corpus-m54f.jsonl" for tag in ("a", "b")}
EVIDENCE_PATH = RESULTS / "n6-handoff-derivation-evidence.json"

# Oracle row key → derived family key (the adopted prompt_eval_count is
# recorded in the oracle as candidate_prompt_eval_count).
ORACLE_TO_FAMILY = {
    "completion_status": "completion_status",
    "done_reason": "done_reason",
    "truncated": "truncated",
    "completion_tokens": "completion_tokens",
    "completion_budget": "completion_budget",
    "candidate_prompt_eval_count": "prompt_eval_count",
    "container_type": "container_type",
}


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    oracle = json.loads(ORACLE_PATH.read_text(encoding="utf-8"))
    ledgers: dict[str, list[dict[str, Any]]] = {
        tag: [json.loads(ln) for ln in path.open(encoding="utf-8") if ln.strip()]
        for tag, path in LEDGERS.items()
    }

    replay: dict[str, Any] = {}
    total_rows = 0
    total_rows_all_match = 0
    total_field_checks = 0
    total_field_mismatches = 0

    for tag in ("a", "b"):
        ledger_rows = ledgers[tag]
        ledger_index = {(r["persona"], r["scenario"]): r for r in ledger_rows}
        validated_rows = oracle["rows"][tag]
        rows_all_match = 0
        field_checks = 0
        field_mismatches = 0
        mismatch_records: list[dict[str, Any]] = []

        for row in validated_rows:
            key = (row["persona"], row["scenario"])
            ledger = ledger_index.get(key)
            if ledger is None:
                field_mismatches += len(ORACLE_TO_FAMILY)
                mismatch_records.append(
                    {"model": tag, "key": list(key), "error": "no ledger row for validated key"}
                )
                continue
            raw_summary = ledger.get("raw_summary") or {}
            budget = (ledger.get("parameters") or {}).get("max_tokens")
            derived = derive_completion_metadata(
                raw_output=raw_summary,
                output_text=ledger.get("output"),
                budget_sent=budget,
            )
            row_mismatches: list[dict[str, Any]] = []
            for oracle_key, family_key in ORACLE_TO_FAMILY.items():
                expected = row.get(oracle_key)
                actual = derived.get(family_key)
                field_checks += 1
                if expected != actual:
                    field_mismatches += 1
                    row_mismatches.append(
                        {"field": family_key, "expected": expected, "actual": actual}
                    )
            if not row_mismatches:
                rows_all_match += 1
            else:
                mismatch_records.append(
                    {"model": tag, "key": list(key), "mismatches": row_mismatches}
                )

        replay[tag] = {
            "validated_rows": len(validated_rows),
            "ledger_rows": len(ledger_rows),
            "rows_all_fields_match": rows_all_match,
            "field_checks": field_checks,
            "field_mismatches": field_mismatches,
            "mismatches": mismatch_records,
        }
        total_rows += len(validated_rows)
        total_rows_all_match += rows_all_match
        total_field_checks += field_checks
        total_field_mismatches += field_mismatches

    evidence = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "unit": "N6 — Handoff Contract Materialisation",
        "purpose": "O5 verification against Batch M design outputs: runtime derivation replayed over the F-3 corpus basis",
        "inputs": {
            "oracle": {
                "path": str(ORACLE_PATH),
                "sha256": _sha256(ORACLE_PATH),
                "rows_shape": "dict keyed by model tag (a/b); 336 rows each",
            },
            "ledgers": {
                tag: {"path": str(path), "sha256": _sha256(path), "rows": len(ledgers[tag])}
                for tag, path in LEDGERS.items()
            },
            "raw_output_stand_in": (
                "ledger raw_summary (bridge-recorded provider summary at the same crossing; "
                "carries done_reason/eval_count/prompt_eval_count — the payload keys the "
                "derivation reads; full raw payload not persisted per-row)"
            ),
        },
        "derivation": {
            "module": "chorais/providers/completion_handoff.py",
            "function": "derive_completion_metadata",
            "field_family": list(COMPLETION_METADATA_FIELDS),
            "budget_source": "ledger parameters.max_tokens (resolved budget, F-3 §4 L62–66)",
        },
        "replay": replay,
        "totals": {
            "rows": total_rows,
            "rows_all_fields_match": total_rows_all_match,
            "field_checks": total_field_checks,
            "field_mismatches": total_field_mismatches,
            "coverage_rate": round(total_rows_all_match / total_rows, 4) if total_rows else None,
        },
        "verdict": (
            "PASS — every field of the seven-field family matches the validated "
            "oracle on all rows of both models"
            if total_field_mismatches == 0
            else "FAIL — mismatches recorded above"
        ),
    }

    EVIDENCE_PATH.write_text(
        json.dumps(evidence, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print("N6 HANDOFF-CONTRACT DERIVATION REPLAY")
    print(f"oracle: {ORACLE_PATH} (sha256 {evidence['inputs']['oracle']['sha256'][:16]}...)")
    for tag in ("a", "b"):
        r = replay[tag]
        print(
            f"model-{tag}: rows {r['validated_rows']} (ledger {r['ledger_rows']}) | "
            f"rows_all_fields_match {r['rows_all_fields_match']} | "
            f"field_checks {r['field_checks']} | field_mismatches {r['field_mismatches']}"
        )
        for m in r["mismatches"][:10]:
            print(f"  MISMATCH {m}")
    t = evidence["totals"]
    print(
        f"totals: rows {t['rows']} | rows_all_fields_match {t['rows_all_fields_match']} | "
        f"field_checks {t['field_checks']} | field_mismatches {t['field_mismatches']} | "
        f"coverage {t['coverage_rate']}"
    )
    print(f"verdict: {evidence['verdict']}")
    print(f"evidence: {EVIDENCE_PATH}")
    return 0 if total_field_mismatches == 0 else 1


if __name__ == "__main__":
    sys.exit(main())