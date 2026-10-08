"""N4 evidence derivation — F-2 declared-field conformance replay.

Read-only provenance for ``n4-output-conformance-evidence.json``. Re-derives
the Batch M F-2 oracle (``materialisations-f/conformance-m54f.json`` ``models``
counts) over the full accepted corpus using the N4 module's verbatim transpose
of the Batch M derivation (D-6 IO contract -> declared fields -> M.5.4.B
classification), and additionally certifies corpus governance carriage and
normalisation identity per row.

No Batch M artefact is modified; the D-6 script is imported read-only.

Run from repository root:

    .venv/bin/python tests/results/HITL-3/Batch-N/n4-replay-derivation.py
"""

from __future__ import annotations

import importlib.util
import json
from collections import Counter
from pathlib import Path
from typing import Any

import chorais.runtime.output_conformance as oc

RESULTS = Path(__file__).resolve().parent
BATCH_M_F = RESULTS.parent / "Batch-M" / "materialisations-f"
ORACLE = json.loads((BATCH_M_F / "conformance-m54f.json").read_text(encoding="utf-8"))
D6_SCRIPT = BATCH_M_F.parent / "m5s4d6-provider-corpus.py"
LEDGERS = {tag: BATCH_M_F / f"model-{tag}" / "corpus-m54f.jsonl" for tag in ("a", "b")}


def _load_d6() -> Any:
    spec = importlib.util.spec_from_file_location("m5s4d6_provider_corpus_n4_evidence", D6_SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _rows(tag: str) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for line in LEDGERS[tag].read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if row.get("status") == "ok":
            rows.append(row)
    return rows


def main() -> None:
    d6 = _load_d6()
    report: dict[str, Any] = {}
    for tag in ("a", "b"):
        rows = _rows(tag)
        records: list[dict[str, Any]] = []
        envelope_ok = 0
        canonical = 0
        legacy_free = 0
        fields_present: Counter[tuple[str, ...]] = Counter()
        norm_identity = 0
        for row in rows:
            io = d6._d6_io_contract(row["persona"], row["scenario"])
            fields_meta = io.get("fields") or {}
            records.extend(oc.classify_declared_fields(row["output"], fields_meta))
            env = oc.check_governance_envelope(row.get("carriage"))
            envelope_ok += env.ok
            canonical += env.canonical_schema_version
            legacy_free += env.legacy_fields == ()
            fields_present[env.fields_present] += 1
            norm_identity += oc.normalise_output(row["output"]) == row["output"]
        totals = oc.summarise_field_conformance(records)
        expected = ORACLE["models"][tag]
        report[tag] = {
            "rows": len(rows),
            "derived_counts": {
                "present": totals.present,
                "partial": totals.partial,
                "absent": totals.absent,
            },
            "derived_observations": totals.observations,
            "oracle_counts": expected["counts"],
            "oracle_observations": expected["observations"],
            "counts_match": [totals.present, totals.partial, totals.absent]
            == [
                expected["counts"]["present"],
                expected["counts"]["partial"],
                expected["counts"]["absent"],
            ],
            "observations_match": totals.observations == expected["observations"],
            "carriage_conformance": {
                "rows_checked": len(rows),
                "ok": envelope_ok,
                "canonical_schema_version": canonical,
                "legacy_free": legacy_free,
                "fields_present_distribution": {
                    "+".join(keys) if keys else "(none)": count
                    for keys, count in sorted(fields_present.items())
                },
            },
            "normalisation_identity_rows": norm_identity,
        }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()