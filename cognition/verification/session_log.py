from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Mapping


def _log_path() -> Path:
    return Path(__file__).resolve().parents[2] / "conversation_history" / ".jsonl"


def write_tranche_log(tranche_name: str, metadata: Mapping[str, Any]) -> None:
    entry = {
        "timestamp": datetime.now(UTC).isoformat(),
        "tranche": tranche_name,
        "changed_files": list(metadata.get("changed_files", [])),
        "test_results": dict(metadata.get("test_results", {})),
        "lint_results": dict(metadata.get("lint_results", {})),
        "smoke_results": dict(metadata.get("smoke_results", {})),
        "integration_results": dict(metadata.get("integration_results", {})),
        "verification_results": dict(metadata.get("verification_results", {})),
        "metadata": {k: v for k, v in metadata.items() if k not in {
            "changed_files",
            "test_results",
            "lint_results",
            "smoke_results",
            "integration_results",
            "verification_results",
        }},
    }

    path = _log_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, sort_keys=True) + "\n")
