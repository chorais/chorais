# D2 — chord-sanity-all Behaviour Assessment

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-CORPUS-PRESERVATION-01
Date: 2026-12-14 · Executor: Zed · Command unmodified (Commission §5.3 honoured).

## 1. Command identity

There is **no registered `chord-sanity-all` binary**. The authoritative mechanism is:

- Console script `chord-sanity` → `chord.tools.chord_sanity:main` (`pyproject.toml` line 24), venv shim `.venv/bin/chord-sanity`, wrapper `scripts/chord-sanity`.
- Established "all" invocation precedent (Batch K/M/P evidence: `tests/results/HITL-3/Batch-P/p4-5-chord-sanity-tests-gate.txt`, `.fugue/history/HITL-3/Batch-M/sanity-post-fix.log`):

```
.venv/bin/python scripts/chord-sanity tests
```

i.e. a recursive scan of the whole `tests/` tree. Batch M recorded 77 files; pre-change this commission
recorded 85. **`chord-sanity-all` is therefore an invocation convention, not a distinct command.**
This is recorded as a limitation in D10; the command itself is NOT modified.

## 2. Discovery behaviour (`_find_chord_files`, `check_directory`)

- Recursive walk of the given directory; every `*.chord` file at any depth.
- Skips only `.git`, `__pycache__`, `.pytest_cache`, plus `--ignore`-named dirs.
- Optional `--max-depth`; per-file progress to stderr (`[i/N] rel_path ✓/✗`).
- Empty directory → "No *.chord files found" warning, exit 0 (a vacuous pass — noted; the corpus
  requirement is that intended fixtures be *discovered and counted*, which D7 evidences).

## 3. Validation depth (`check_file` → `_check_scena_file`)

Per file: **parse → AST → FileIR → (scena classification) → EffectiveIR snapshot → raise → re-parse →
re-lower → EffectiveIR snapshot → structural comparison**. Full 8-step round-trip for scena-bearing
files; expansion-only files (no scenas/choruses) are classified and skipped after parse+lower.
The EffectiveIR comparison is a **simplified structural snapshot** (scena name, stage count/name set,
parallel-stage list, aggregate-stage list) — deeper field-level fidelity is covered by the pytest
round-trip family (D6). Level-S timeout carriage is therefore proven by LST-11..16 tests, not by the
sanity snapshot (recorded; no weakening of the tool authorised).

## 4. Failure reporting

Typed errors: `ParseError`, `LoweringError`, `EffectiveIRError`, `RaisingError`, `RoundTripParseError`,
`RoundTripLoweringError`, `RoundTripEffectiveIRError`, `RoundTripMismatch`, `UnexpectedError`,
`UnexpectedSuccess`, `ImportError`. Parser and lowering failures remain distinguishable (§5.2).
Exit codes: 0 pass / 1 failures / 2 bad directory. `--json` machine-readable report; `--output` file.

## 5. Expected-failure classification (F-B mechanism) — the two-way negative guard

First line exactly `// @expect_parse_error` flips the file into expected-failure mode:

- File fails to parse → **passes** (invalid stays invalid).
- File **parses** → `UnexpectedSuccess` failure, exit 1 (invalid became valid → LOUD).

This is exactly the protection the Authority requires against a future parser rebuild loosening the
grammar: a previously-invalid fixture that starts parsing turns the sanity run red.

### Demonstrated (guard-demo logs in this work dir)

| Case | Setup | Result |
|---|---|---|
| Case 1 | marked `parse_error.chord` (genuinely rejected) | exit 0 — invalid stays invalid |
| Case 2 | same file, content replaced with a valid scena (simulating grammar loosening) | exit 1, `UnexpectedSuccess: File parsed successfully but was expected to fail parsing` |

## 6. Discovered structural gaps (recorded, unmodified)

1. `chord-sanity-all` is not a registered command (§1).
2. Semantic negatives at layers beyond sanity depth (`scena/invalid/`, `chorus/invalid/`,
   `expansions/invalid/` except the marked file, `mvp/dark/`) are scanned but their invalidity is
   invisible to sanity; they are not parser-change-sensitive. Protection pointers recorded in D6.
3. `tests/golden/errors/ir_error.chord` and `validation_error.chord` parse and lower successfully;
   their markers are inert to sanity and no enforcing mechanism was found in the sanity scope.
   Recorded as an honest protection gap; NOT "fixed" by weakening or marking (a false
   `@expect_parse_error` marker would fail sanity immediately — the guard working as designed).
