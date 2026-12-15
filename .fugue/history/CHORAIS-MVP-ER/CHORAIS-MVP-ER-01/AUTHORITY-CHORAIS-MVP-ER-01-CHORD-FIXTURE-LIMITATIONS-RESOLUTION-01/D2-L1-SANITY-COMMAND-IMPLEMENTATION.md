# D2 — L-1 Sanity Command Implementation

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01 · Work Unit A
**Outcome:** L-1 RESOLVED, CLOSURE RECOMMENDED (subject to validation evidence herein)

## Finding implemented

`chord-sanity-all` is now a supported invocation that delegates to the existing
canonical sanity implementation without duplicating any parser, discovery,
lowering, round-trip, expected-failure or reporting machinery.

## Implementation

| Surface | Change |
|---|---|
| `chord/tools/chord_sanity.py` | New `main_all()` entry point: inserts the canonical corpus root (`<project_root>/tests`) into `sys.argv` when no positional directory is supplied, then calls the existing `main()`. Options, exit codes and expected-failure semantics are unchanged `main()` behaviour. A small `_has_positional_directory()` helper understands the three value-taking options (`--max-depth`, `--ignore`, `--output`) so flag values are never mistaken for a directory. |
| `pyproject.toml` | `[project.scripts]` adds `chord-sanity-all = "chord.tools.chord_sanity:main_all"`. |
| `scripts/chord-sanity-all` | Wrapper mirroring `scripts/chord-sanity` (same `project_root` resolution), delegating to `main_all`. |

No existing command behaviour changed: `chord-sanity` and `main()` are untouched
apart from the L-3 marker enforcement reported separately in D4.

## Acceptance criteria

| ID | Result | Evidence |
|---|---|---|
| L1-AC-01 | PASS | `python -c "from chord.tools.chord_sanity import main_all"` succeeds; `scripts/chord-sanity-all` executes. Note: the `.venv/bin/chord-sanity-all` console script materialises at the next environment install (no `pip install` was performed — out of scope); the wrapper and import evidence establish invocability. |
| L1-AC-02 | PASS | Bare invocation scans the identical corpus (absolute `<root>/tests`); explicit `tests` scan byte-identical to `chord-sanity tests`. |
| L1-AC-03 | PASS | `diff(sanity_old.json, sanity_all_explicit.json)` empty; bare-vs-explicit differs only in absolute vs relative path prefix (same 95 files, same counts, same errors). See `EVIDENCE-L1-EQUIVALENCE.txt`. |
| L1-AC-04 | PASS | Exit codes identical: pre-correction runs all exit 1 (1 UnexpectedSuccess); post-correction runs all exit 0 (95/95). |
| L1-AC-05 | PASS | Expected-failure handling is `main()`'s own; `main_all` adds none. |
| L1-AC-06 | PASS | No duplicated implementation — `main_all` is 3 statements of argv defaulting plus a delegation. |
| L1-AC-07 | PASS | `chord-sanity tests` output unchanged from opening baseline apart from intended L-3 marker effects; wrapper `scripts/chord-sanity` untouched. |

**Outcome: L-1 RESOLVED.**
