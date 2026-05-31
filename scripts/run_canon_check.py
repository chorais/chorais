#!/usr/bin/env python3
"""
Canon Confidence Check — Standalone verification of the canonical branch health.

Runs the three core canon test groups (fixtures, full-pipeline, critical units)
and reports a single, machine- and human-readable Canon Confidence status.

This is the authoritative CI target for branch health verification.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

# Import the status generator to reuse its infrastructure
sys.path.insert(0, str(Path(__file__).parent))
from generate_canon_status import generate_canon_status


def main() -> int:
    """Run canon check and report status."""
    try:
        status = generate_canon_status()
    except Exception as e:
        print(f"Error: Failed to generate canon status: {e}", file=sys.stderr)
        return 1

    # Print human-readable header
    print("\n" + "=" * 80)
    print("CANON CONFIDENCE CHECK")
    print("=" * 80)
    print()

    # Print the main confidence message
    print(status.canon_confidence_message)
    print()

    # Print per-group status
    print("Test Suite Status:")
    print(f"  - Canon Fixtures:     {status.fixtures.total:3d} tests, {'PASS ✓' if status.fixtures.passing else 'FAIL ✗'}")
    print(f"  - Full-Pipeline:      {status.full_pipeline.total:3d} tests, {'PASS ✓' if status.full_pipeline.passing else 'FAIL ✗'}")
    print(f"  - Critical Units:     {status.critical_units.total:3d} tests, {'PASS ✓' if status.critical_units.passing else 'FAIL ✗'}")
    print(f"  - Overall Discovery:  {status.overall.total:3d} tests, {'PASS ✓' if status.overall.passing else 'FAIL ✗'}")
    print()
    print(f"Timestamp: {status.timestamp_local}")
    print()

    # If failures, print details
    if not status.canon_confidence == "PASS":
        print("❌ CANON CONFIDENCE FAILED")
        print()
        for suite in (status.fixtures, status.full_pipeline, status.critical_units):
            if not suite.passing:
                print(f"Failed suite: {suite.name}")
                if suite.failing_tests:
                    print(f"  Failing tests: {', '.join(suite.failing_tests[:5])}")
                    if len(suite.failing_tests) > 5:
                        print(f"  ... and {len(suite.failing_tests) - 5} more")
                print()

    print("=" * 80)
    print()

    # Return appropriate exit code
    return 0 if status.canon_confidence == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
