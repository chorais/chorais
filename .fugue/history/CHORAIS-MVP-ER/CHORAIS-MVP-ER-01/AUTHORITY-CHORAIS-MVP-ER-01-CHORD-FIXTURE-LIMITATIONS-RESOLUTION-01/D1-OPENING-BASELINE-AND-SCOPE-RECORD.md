# D1 — Opening Baseline and Scope Record

Commission: AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01
Date: 2026-12-14 · Executor: Zed

Raw evidence: `D1-EVIDENCE-baseline.txt`, `sanity-opening.json` / `sanity-opening.log` (this directory).

## 1. Repository state

- HEAD: `07f98492` — *fixtures(chord-corpus): canonical WS-1/WS-4 fixture corpus with sanity integration and marked parser negatives (commission D1-D10)* (original fixture-corpus commission commit; local only, never pushed).
- Working tree at opening: only the newly recorded commission receipt (programme history) and this commission's work directory — no code drift.
- Corpus: **95 `.chord` files** under `tests/`; **8 marked parser negatives** (`// @expect_parse_error`) — matches the original accepted baseline exactly.

## 2. Protected-surface digests (verified at opening — all match the RC-WS4-6 acceptance / five-surface re-freeze state)

| # | Surface | Digest (SHA-256) |
|---|---|---|
| 1 | `chord/grammar/Chord.g4` | `caf62473f0275960d6069c7063b7485afa427d7fc378826dfeb08e19ccbdeb1d` |
| 2 | `spec/chord.ebnf` | `ef4d6566e27d5654043922c20cf7034af85a720f21a81e6a384c0ba11b6c92cf` |
| 3 | `chord/parser/ast.py` | `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768` |
| 4 | `chord/ir/builder.py` | `0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25` |
| 5 | `chord/parser/generated/ChordParser.py` | `6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825` |
| 6 | `chord/parser/generated/ChordVisitor.py` | `87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf2f9042ecfe7` |
| 7 | `chord/parser/generated/ChordLexer.py` | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` |
| 8 | `tests/fixtures/mvp/lockdown_manifest.json` | `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` |

## 3. Opening sanity result

Canonical invocation `.venv/bin/python scripts/chord-sanity tests --json`: **95/95 pass, exit 0** (`sanity-opening.json`). Exit code shown as `0` in `D1-EVIDENCE-baseline.txt` context.

## 4. Affected surfaces (Commission §9) — exact files identified before modification

| Surface | Role | Pinned? |
|---|---|---|
| `chord/tools/chord_sanity.py` | L-1 (`main_all` entry point), L-3 (marker enforcement) | **No** — verified absent from the 397-entry XM8 lockdown manifest (ST-09 clear) |
| `pyproject.toml` `[project.scripts]` | L-1 (`chord-sanity-all` entry-point declaration — explicitly permitted: "entry-point declarations") | **No** — verified absent from lockdown manifest |
| `scripts/chord-sanity-all` (new) | L-1 wrapper, mirrors existing `scripts/chord-sanity` precedent | New file |
| `tests/golden/errors/ir_error.chord`, `validation_error.chord` | L-3 §6.4 fixture-integrity assessment (see D4) | Not pinned; modifications (if any) fully attributed and evidenced |
| `tests/unit/test_ws4_parallel_coordinator.py`, `tests/unit/test_ws4_stage_executor_parallel.py` | L-5 additive refusal cases (`fanout`, `race`) | Not pinned |
| `tests/unit/test_chord_sanity_negative_conformance.py` (new) | L-3 L3-01..L3-12 conformance matrix | New file |
| `tests/fixtures/concurrency/parallel_strategy.chord` | L-5 — **preserved unmodified** | Not pinned |
| `.fugue/future/fcqr/{INDEX.md, FCQR-CURRENT-STATE.md}` | L-4 Stream G entry (authority-act precedent, change rule 2) | Additive only |
| `.fugue/work/…-LIMITATIONS-RESOLUTION-01/` | All deliverables D1–D11 + evidence | New |

## 5. Test baseline at opening

- Full unit suite: 10,145 passed / 12 skipped / 0 failures; WS-4 conformance 24 passed — total **10,169 = 10,136 (WS-4 closure) + 33 (LST)**, fully attributed (original commission D8).
- Sanity: 95/95 (above). All opening values re-verified fresh in this commission's evidence files.

## 6. Stop-condition pre-clearance

- ST-09 (XM8 manifest / frozen API): neither `chord/tools/chord_sanity.py` nor `pyproject.toml` is manifest-pinned — verified by search over the 397 entries. **No pinned surface is affected by the planned work.**
- ST-03 (protected/excluded surface): grammar, parser, generated parser files, `chord/ir/*`, `chorais/**`, System Probe, lockdown manifest — none will be modified.
