# D11 — Interim XM8 and Regression Assessment

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
**Executor:** Zed
**Date of record:** 2026-12-15
**Classification:** Preservation and regression evidence record. No XM8 manifest modification, re-freeze or ledger rewrite performed.

## 1. Interim XM8 posture (re-verified at the hardening gate)

Lockdown run at the closing gate (post-documentation updates; documentation `.md` files are not pinned surfaces):

```
.venv/bin/python -m pytest tests/mvp/test_xm8_lockdown.py -q
→ 18 failed, 3 passed, 385 subtests passed
```

- **18 subfailures / 3 passed / 385 subtests** — exactly the accepted interim baseline carried from the WS3-D implementation gates.
- Every subfailure path matches the individually attributed WS3-A/B/C population (zero unexplained drift):

| Drift path (grouped) | Attribution |
|---|---|
| `chorais/runtime/context_builder.py`, `runtime_classes.py`, `runtime_loop.py`, `stage_executor.py` | Accepted WS3-A/B/C/D runtime realisation |
| `chorais/scena/ast.py` | Accepted WS3-D Option B grammar carriage |
| `chord/bootstrap/chord_to_scena.py`, `run_chord.py` | Accepted WS3-D lowering + governance carriage |
| `chord/cli.py` | Accepted bounded CLI output presentation |
| `chord/ir/builder.py`, `chord/ir/types.py` | Accepted WS3-D IR carriage |
| `chord/parser/ast.py`, `ChordParser.py`, `ChordVisitor.py` | Accepted Option B Scena-level grammar production |
| `tests/fixtures/mvp/golden_artifact_fingerprints.json` | Accepted golden-fingerprint refresh (attributed) |
| `tests/golden/errors/ir_error.chord/.json`, `validation_error.chord/.json` | Accepted golden error refresh (attributed) |

- The lockdown manifest is unchanged; no re-freeze is authorised; the consolidated re-freeze remains deferred until WS-3 completion (acceptance disposition §8; hardening §5/XM8 continuation).
- New hardening surfaces (journey test, fd15–fd17 fixtures, matrix updates) are unpinned additive evidence; none entered the manifest.

## 2. Regression assessment (captured at the hardening gate)

| Suite | Result | Notes |
|---|---|---|
| Full unit regression | **10,525 passed / 12 skipped / 0 failed** (364.07 s) | Log: `/tmp/ws3d-hardening-regression.log`; includes the new `test_ws3d_integrated_journey_h2.py` (18 tests) and updated `test_ws3d_fixture_corpus_fd.py` |
| WS3-D family suite (corpus fd + journey + memory/absence + scena output + CLI parity H3 + SQLite backend D3) | **127 passed, 28 subtests** (26.36 s) | Per-addendum H2/H3/D3 families green |
| `scripts/chord-sanity-all` | **141/141** | fd15–fd17 discovered (was 138 at the WS3-D gate) |
| CLI parity (H3) | 8 passed | `tests/unit/test_cli_output_parity_h3.py`; recommendation not ratified — plan-only |
| XM8 lockdown | 18/3/385 = accepted baseline | Re-verified post-documentation updates (§1) |

## 3. Documentation-matrix impact on preservation surfaces

- `docs/examples-matrix.md`, `docs/walkthrough-matrix.md`, `docs/tutorials-matrix.md` are additive documentation catalogues — not pinned XM8 surfaces.
- All edits are additive or attributable corrections (DOC-WT-007 stale EVIDENCE-PENDING note; DOC-EX-049 missing-refusal-fixture note); identifiers stable; no renumbering; historical corpus figures preserved verbatim alongside the new hardening-gate figures.

## 4. Determination

PRESERVATION POSTURE: INTACT. Regression posture: GREEN at the hardening gate. No unexplained drift. The interim ledger continues unchanged except attributable additions already recorded during WS3-D implementation.

End of D11 record.
