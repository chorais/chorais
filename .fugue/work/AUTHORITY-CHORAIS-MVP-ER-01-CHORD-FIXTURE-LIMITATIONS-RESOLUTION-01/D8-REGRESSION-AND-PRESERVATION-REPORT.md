# D8 — Regression and Preservation Report

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01
**Raw evidence:** `EVIDENCE-REGRESSION.txt`, `EVIDENCE-PROTECTED-DIGESTS.txt`,
`EVIDENCE-FIXTURE-DIGESTS.txt`, `sanity-post-fixture-fix.json`

## 1. §11.1 Required regression — results

| Suite | Command | Result |
|---|---|---|
| Canonical sanity invocation | `.venv/bin/python scripts/chord-sanity tests --json` | exit 0 · 95/95/0/0 |
| New chord-sanity-all invocation | `.venv/bin/python scripts/chord-sanity-all tests --json` (and bare) | exit 0 · 95/95/0/0; byte-identical to canonical |
| Parser-negative conformance | `tests/unit/test_chord_sanity_negative_conformance.py` | 23 passed |
| IR-negative conformance | within the above (L3-03/04/07c) | PASS |
| Validation-negative conformance | within the above (L3-05/06/07a-b) | PASS |
| Chord round-trip tests | included in full suite (`test_roundtrip_g2b.py` etc.) | PASS |
| Concurrency fixture tests | `test_ws4_parallel_coordinator.py`, `test_ws4_stage_executor_parallel.py`, `test_ws1_semantic_fidelity_x1a.py` | 88 passed, 3 subtests |
| Relevant golden / validator families | scena e2e validator (37), scena validator (6), chorus validator (5), IR validator (130) | all PASS |
| **Full unit regression** | `.venv/bin/python -m pytest tests/unit -q` | **10,196 passed, 12 skipped, 299 subtests, 0 failures** (292.30s) |
| **XM8 lockdown** | `.venv/bin/python -m pytest tests/mvp/test_xm8_lockdown.py -q` | **2 failed, 3 passed, 401 subtests** — see §4 |

## 2. Test-count attribution (§11.2 — no weakening)

Baseline 10,169 → 10,196: +27, fully attributed:

- +23 `test_chord_sanity_negative_conformance.py` (L3-01..L3-12 family)
- +2 parametrize instances (fanout, race) in `test_parse_strategy_rejects_unknown`
- +2 executor refusal tests (`test_legacy_fanout_strategy_fails_loud`,
  `test_legacy_race_strategy_fails_loud`)

No fixture was removed, weakened, reclassified without evidence, or hidden
from discovery. Expected-failure markers were strengthened, never flipped to
success.

## 3. Protected-surface preservation

All eight accepted XM8/R4 digests **unchanged**: Chord.g4 `caf62473…`,
ebnf `ef4d6566…`, ast.py `d466f393…`, ir/builder.py `0a0dc79b…`,
ChordParser `6345a102…`, ChordVisitor `87f3a29e…`, ChordLexer `cfc9c0c6…`,
lockdown manifest `c29c6aeb…` (manifest file itself unmodified).
`chorais/**`, System Probe and generated parser files untouched. Full digest
listing in `EVIDENCE-PROTECTED-DIGESTS.txt`.

## 4. ST-09 stop condition: XM8 manifest entry drift (AUTHORITY DECISION REQUIRED)

The two re-authored fixtures are pinned in the lockdown manifest:

| Manifest entry | Recorded digest (pre-change) | On-disk now | Status |
|---|---|---|---|
| `tests/golden/errors/ir_error.chord` | `15f1e03b…` | `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba` | **DRIFT** |
| `tests/golden/errors/validation_error.chord` | `ac96e0bf…` | `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333` | **DRIFT** |

Lockdown: exactly 2 of 397 entries sub-fail; all others match (baseline
population 403 subtests preserved). The manifest was **not** modified —
per §10 and the RC-WS4-6 precedent, manifest modification is a separate
Authority act.

**Smallest proposed corrective disposition:** a narrow two-entry XM8 re-pin
(authorising `tests/golden/errors/ir_error.chord` and
`tests/golden/errors/validation_error.chord` only), executed on the RC-WS4-6
five-surface re-freeze precedent, followed by a green lockdown verification.
Membership stays 397; no other entry changes.

**Additionally flagged for the same decision:** the paired golden outputs
`tests/golden/errors/ir_error.json` and `validation_error.json` remain
XM8-matching but are semantically stale (they record XM7-era error text; no
consumer exists). The Authority may either (a) leave them as historical
records, or (b) authorise their regeneration + re-pin in the same act. No
action was taken.

## 5. Corpus state after the commission

95 .chord files scanned and passing; 10 carry markers (8 parse + 1 IR + 1
validation), all genuinely enforced. Updated register: D9.
