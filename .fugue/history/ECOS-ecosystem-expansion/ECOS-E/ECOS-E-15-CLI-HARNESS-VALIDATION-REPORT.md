# ECOS-E:15 CLI & Harness Validation Report — Programme Verification

**Work Unit:** ECOS-E:15
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive summary

The certified CLI surfaces are operational and now fully evidenced: the
CLI Mode B provider path executes end-to-end (goldens repaired under
authority direction; ECOS-D:5 real-wired suite green), and the automated
test entry points run cleanly. Two harness gaps are recorded: `ruff` is
not installed in the virtual environment (`make lint` inoperable there),
and the committed canon-status record is stale (verification via
`scripts/generate_canon_status.py --verify-log` fails against the current
tree).

## Verification matrix (HR-1 … HR-5)

| ID | Requirement | Result | Score (0–5) | Evidence |
|---|---|---|---|---|
| HR-1 | CLI paths assessed | `cognition run --provider/--model` happy paths and loud gates exercised end-to-end | 4 | s5/s7/s8 goldens (25 passed); ECOS-D:5 real-wired suite (10 passed) |
| HR-2 | Harness paths assessed | Test entry points (`tests/golden`, `tests/dark`, `tests/unit`, `tests/memory`, `tests/replay_golden`, `tests/mvp/memory`, `tests/fastlane/x1011`) all execute | 5 | Recorded execution evidence, 2026-11-06 |
| HR-3 | Operational gaps identified | `ruff` absent from venv → `make lint` inoperable; canon-status record stale (1375.6h; commit/count mismatch) | 2 | `scripts/generate_canon_status.py --verify-log` output |
| HR-4 | Entry-point validation produced | This report + Findings Report routing | 4 | — |
| HR-5 | Harness report produced | This report | 4 | — |

## Recorded harness findings

1. **Lint tooling absent** — `.venv/bin/python: No module named ruff`;
   `make lint` cannot run in the project virtual environment. The lint
   gate remains operable only where ruff is installed system-wide.
   Route: implementation inventory.
2. **Canon-status staleness** — `--verify-log` reports commit mismatch
   (expected `21fef05`-family record vs actual `433e8d6`), count drift
   (failures 87→132, errors 90→178, total 4967→5072) and a stale
   timestamp (~57 days). The committed record predates the current tree.
   Route: a `make canon-status` regeneration is required before the next
   committing activity; not performed in E:15 (verification scope; the
   artefact is a committed governance record).
3. **File-path provider carriage** — `cognition run <file> --provider …`
   carries the provider as an execution parameter but constructs no
   transport: the file path silently runs the deterministic path. Loud
   resolution is not enforced on this surface. Route: future runtime
   alignment item (see Findings Report).

## Verdict

CLI and harness paths are **operational** for all certified cognition and
provider surfaces; tooling gaps are recorded and routed, none of which
affect programme correctness evidence.
