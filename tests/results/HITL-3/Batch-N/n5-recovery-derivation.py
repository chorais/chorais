"""N5 evidence derivation — parsing-robustness corpus replay.

Read-only provenance for ``n5-parsing-robustness-evidence.json``. Re-derives,
over the accepted Batch M corpus, every oracle N5 replays against:

- the recorded D-6 analysis (``materialisations-d6/output-format-m54d6.json``:
  ``container_d6``, ``machine_readability``, ``container_x_done_reason``);
- the recorded F-2/F oracle (N3 contract §5 container distributions,
  structured-consumption-contract.md L86-99; repair probe 1/9 per
  recovery-matrix-m54f.md);
- the N5 failure-class taxonomy distributions (first derivation, session N.8);
- the user-directed materialised per-cell ``response.txt`` basis (N5 work unit
  §2): byte-identity with ledger output and N4 normalisation identity per cell;
- the full-corpus failure-mode summary (``failure_mode_summary`` over 1012
  reports).

No Batch M artefact is modified; no N5 artefact is written by this script.

Run from repository root:

    .venv/bin/python tests/results/HITL-3/Batch-N/n5-recovery-derivation.py
"""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any

from chorais.runtime import parsing_robustness as pr
from chorais.runtime.output_conformance import normalise_output

RESULTS = Path(__file__).resolve().parent
BATCH_M = RESULTS.parent / "Batch-M"
D6_DIR = BATCH_M / "materialisations-d6"
F_DIR = BATCH_M / "materialisations-f"
D6_LEDGER = D6_DIR / "corpus-m54d6.jsonl"
D6_ORACLE = json.loads((D6_DIR / "output-format-m54d6.json").read_text(encoding="utf-8"))
F_LEDGERS = {tag: F_DIR / f"model-{tag}" / "corpus-m54f.jsonl" for tag in ("a", "b")}

# Recorded F-2/F oracle (N3 contract §5 table, L86-99).
F_CONTAINER_ORACLE = {
    "a": {
        "json": 147,
        "json-malformed": 7,
        "markdown-labelled": 146,
        "markdown-light": 10,
        "prose": 26,
    },
    "b": {
        "json": 165,
        "json-malformed": 2,
        "markdown-labelled": 131,
        "markdown-light": 1,
        "prose": 37,
    },
}
# Recorded repair-probe outcome (recovery-matrix-m54f.md).
F_PROBE_ORACLE = {"a": 1, "b": 0}


def _done_reason(row: dict[str, Any]) -> str | None:
    raw = row.get("raw_summary") or {}
    return raw.get("done_reason") if isinstance(raw, dict) else None


def _ledger(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def _report(row: dict[str, Any]) -> pr.RobustnessReport:
    return pr.robustness_report(row.get("output", ""), done_reason=_done_reason(row))


def _dist(reports: list[pr.RobustnessReport]) -> dict[str, int]:
    return dict(sorted(Counter(rep.container for rep in reports).items()))


def _failure_classes(reports: list[pr.RobustnessReport]) -> dict[str, int]:
    return dict(
        sorted(
            Counter(
                rep.parse_failure.failure_class
                for rep in reports
                if rep.parse_failure
            ).items()
        )
    )


def main() -> None:
    report: dict[str, Any] = {}

    # ---- D-6 -------------------------------------------------------------
    d6_rows = _ledger(D6_LEDGER)
    d6_ok = [row for row in d6_rows if row.get("status") == "ok"]
    d6_reports = [_report(row) for row in d6_ok]
    mismatches = 0
    for row, rep in zip(d6_ok, d6_reports):
        if rep.recovery is not None:
            if (
                rep.recovery.probe_ok != rep.projection.json_repair_probe_ok
                or rep.recovery.recovered != rep.recovery.probe_ok
                or pr.recover_json(row["output"])[0] != rep.recovery.recovered
            ):
                mismatches += 1
    done_all = Counter(_done_reason(row) for row in d6_rows)
    report["d6"] = {
        "total_rows": len(d6_rows),
        "ok_rows": len(d6_ok),
        "done_reason_all_rows": {
            "length": done_all["length"],
            "stop": done_all["stop"],
            "none": done_all[None],
        },
        "container": {
            "derived": _dist(d6_reports),
            "oracle": D6_ORACLE["container_d6"],
            "match": _dist(d6_reports) == D6_ORACLE["container_d6"],
        },
        "machine_readability": {
            "derived": {
                "strict_whole_body": sum(
                    1 for rep in d6_reports if rep.projection.json_strict_parse_ok
                ),
                "prefix_parseable": sum(
                    1 for rep in d6_reports if rep.projection.json_prefix_parse_ok
                ),
                "prefix_with_trailing_prose": sum(
                    1 for rep in d6_reports if rep.projection.json_trailing_prose
                ),
                "prefix_parseable_complete": sum(
                    1
                    for row, rep in zip(d6_ok, d6_reports)
                    if rep.projection.json_prefix_parse_ok and _done_reason(row) == "stop"
                ),
                "prefix_parseable_truncated": sum(
                    1
                    for row, rep in zip(d6_ok, d6_reports)
                    if rep.projection.json_prefix_parse_ok
                    and _done_reason(row) == "length"
                ),
                "json_truncated": sum(
                    1 for rep in d6_reports if rep.container == "json-truncated"
                ),
                "json_truncated_repair_probe_ok": sum(
                    1 for rep in d6_reports if rep.recovery and rep.recovery.probe_ok
                ),
            },
            "oracle": D6_ORACLE["machine_readability"],
            "match": None,  # filled below
        },
        "container_x_done_reason": {
            "derived": dict(
                sorted(
                    Counter(
                        f"{rep.container}|{_done_reason(row)}"
                        for row, rep in zip(d6_ok, d6_reports)
                    ).items()
                )
            ),
            "oracle": D6_ORACLE["container_x_done_reason"],
            "match": None,  # filled below
        },
        "failure_classes": _failure_classes(d6_reports),
        "probe_recovery_parity_mismatches": mismatches,
    }
    report["d6"]["machine_readability"]["match"] = (
        report["d6"]["machine_readability"]["derived"]
        == report["d6"]["machine_readability"]["oracle"]
    )
    report["d6"]["container_x_done_reason"]["match"] = (
        report["d6"]["container_x_done_reason"]["derived"]
        == report["d6"]["container_x_done_reason"]["oracle"]
    )
    report["d6"]["failed_rows_edge_inputs"] = [
        {
            "combo": [row["scenario"], row["persona"]],
            "container": rep.container,
            "edge_flags": {k: v for k, v in rep.edge_flags.items() if v},
        }
        for row, rep in ((row, _report(row)) for row in d6_rows if row.get("status") != "ok")
    ]

    # ---- F corpus ---------------------------------------------------------
    report["f"] = {}
    for tag in ("a", "b"):
        rows = [row for row in _ledger(F_LEDGERS[tag]) if row.get("status") == "ok"]
        reports = [_report(row) for row in rows]
        dist = _dist(reports)
        probe_ok = sum(1 for rep in reports if rep.recovery and rep.recovery.probe_ok)
        mal_stop = all(
            _done_reason(row) == "stop"
            for row, rep in zip(rows, reports)
            if rep.container == "json-malformed"
        )
        report["f"][tag] = {
            "rows": len(rows),
            "container": {
                "derived": dist,
                "oracle": F_CONTAINER_ORACLE[tag],
                "match": dist == F_CONTAINER_ORACLE[tag],
            },
            "json_truncated_rows": sum(
                1 for rep in reports if rep.container == "json-truncated"
            ),
            "probe_ok": probe_ok,
            "probe_oracle": F_PROBE_ORACLE[tag],
            "probe_match": probe_ok == F_PROBE_ORACLE[tag],
            "all_malformed_done_reason_stop": mal_stop,
            "failure_classes": _failure_classes(reports),
        }

    # ---- Materialised cells (user-directed basis, work unit §2) -----------
    report["materialised_cells"] = {}
    for corpus, ledger, corpus_dir in (
        ("d6", D6_LEDGER, D6_DIR),
        ("a", F_LEDGERS["a"], F_DIR / "model-a"),
        ("b", F_LEDGERS["b"], F_DIR / "model-b"),
    ):
        cells: dict[tuple[str, str], str] = {}
        for cell in sorted(corpus_dir.glob("outputs.*/*/response.txt")):
            scenario = cell.parent.parent.name[len("outputs."):]
            cells[(scenario, cell.parent.name)] = cell.read_text(encoding="utf-8")
        ok_by_key = {
            (row["scenario"], row["persona"]): row
            for row in _ledger(ledger)
            if row.get("status") == "ok"
        }
        byte_identical = 0
        norm_identity = 0
        for key, text in cells.items():
            row = ok_by_key[key]
            if text == row["output"]:
                byte_identical += 1
            if normalise_output(text) == text:
                norm_identity += 1
        report["materialised_cells"][corpus] = {
            "cells": len(cells),
            "ok_rows_keyed": len(ok_by_key),
            "byte_identical": byte_identical,
            "normalisation_identity": norm_identity,
        }

    # ---- Full-corpus failure-mode summary ---------------------------------
    all_reports = [_report(row) for row in d6_rows]
    for tag in ("a", "b"):
        all_reports.extend(
            _report(row)
            for row in _ledger(F_LEDGERS[tag])
            if row.get("status") == "ok"
        )
    summary = pr.failure_mode_summary(all_reports)
    report["full_summary"] = summary.to_dict()
    report["full_summary_match"] = {
        "reports": summary.reports == 1012,
        "malformed": summary.malformed == 52,
        "truncated": summary.truncated == 39,
        "recovery": summary.recovery_probe_ok == 30 and summary.recovery_recovered == 30,
        "failures_sum_equals_malformed": sum(summary.failures.values()) == summary.malformed,
    }

    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()