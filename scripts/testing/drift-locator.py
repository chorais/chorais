#!/usr/bin/env python3
import os
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "tests"

# Patterns indicating HIGH drift
HIGH_PATTERNS = [
    r"ExecutionManifestV25",
    r"from\s+chord\.legacy",
    r"runtime\.manifests",
    r"LegacyExecution",
]

# Patterns indicating MEDIUM drift
MEDIUM_PATTERNS = [
    r"import\s+.*legacy",
    r"from\s+.*legacy",
    r"deterministic_json\s*=\s*False",
    r"assert\s+.*json.dumps",
    r"missing_fixture",
]

# Tranche inference patterns
TRANCHE_PATTERNS = {
    "CEIT-2.7.1": r"distributed.routing|RoutePlan|RouteGraph",
    "CEIT-2.7.2": r"distributed.schema|SchemaValidator",
    "CEIT-2.7.3": r"distributed.endpoints|DistributedRequestEnvelope",
    "CEIT-2.8.4": r"presence|fastlane|runtime_live",
    "Persona-X.2": r"persona|identity",
    "Chorus-X.5": r"retry|replay|chorus",
    "Cognition": r"cognition|analysis",
    "MVP-X.1": r"mvp|bootstrap",
}

def scan_file(path: Path):
    text = path.read_text(errors="ignore")

    high_hits = [p for p in HIGH_PATTERNS if re.search(p, text)]
    medium_hits = [p for p in MEDIUM_PATTERNS if re.search(p, text)]

    tranche = "Unclassified"
    for name, pattern in TRANCHE_PATTERNS.items():
        if re.search(pattern, text):
            tranche = name
            break

    return {
        "path": str(path),
        "high": high_hits,
        "medium": medium_hits,
        "tranche": tranche,
    }

def main():
    results = []
    for path in ROOT.rglob("test_*.py"):
        results.append(scan_file(path))

    high = [r for r in results if r["high"]]
    medium = [r for r in results if (not r["high"] and r["medium"])]
    unclassified = [r for r in results if r["tranche"] == "Unclassified"]

    output = {
        "summary": {
            "total": len(results),
            "high": len(high),
            "medium": len(medium),
            "unclassified": len(unclassified),
        },
        "high_drift_files": high,
        "medium_drift_files": medium,
        "unclassified_files": unclassified,
    }

    out_path = Path("/tmp/ceit_test_mod_0_2_report.json")
    out_path.write_text(json.dumps(output, indent=2, sort_keys=True))
    print(f"Report written to {out_path}")

    print("\n=== SUMMARY ===")
    print(f"Total test files: {len(results)}")
    print(f"HIGH drift: {len(high)}")
    print(f"MEDIUM drift: {len(medium)}")
    print(f"Unclassified: {len(unclassified)}")

    print("\nNext step: feed this JSON into Copilot using CEIT‑TEST‑MOD‑0.2 prompt.")

if __name__ == "__main__":
    main()
