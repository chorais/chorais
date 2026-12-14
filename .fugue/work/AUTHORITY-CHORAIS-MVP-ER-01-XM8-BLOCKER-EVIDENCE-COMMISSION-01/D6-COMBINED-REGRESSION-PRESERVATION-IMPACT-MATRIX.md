# D6: Combined Regression and Preservation Impact Matrix

Commission: AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01
Executor: Zed. Date: 2026-12-14.
Classification: EVIDENCE ONLY — no implementation performed.

## §1 Combined impact table

Baseline: HEAD 6708b89c, main, 10 commits ahead of origin; unit suite
10,262 passed / 12 skipped; sanity 105/105; manifest `c29c6aeb…`, membership 397.

| # | Surface | Work unit | Current state at HEAD | Proposed change | Regression gate | XM8 impact |
|---|---|---|---|---|---|---|
| 1 | `tests/golden/errors/ir_error.chord` | A | re-authored at 12ae3728; manifest-stale (six-entry B1, `89c15117…`) | none — B1 stands as already authorised | `test_ir_error_matches_golden` (post C1); dark case 2 (currently passing); sanity marker truthful | re-pin to `89c15117…` |
| 2 | `tests/golden/errors/validation_error.chord` | A | re-authored at 12ae3728; manifest-stale (six-entry B2, `583ab009…`) | none — B2 stands as already authorised | `test_validation_error_matches_golden` (post C2); dark case 4 (optional, post C4); sanity marker truthful | re-pin to `583ab009…` |
| 3 | `tests/golden/errors/ir_error.json` | A | stale vs current fixture; manifest-green | **C1** — re-baseline (five-field shape) | `test_ir_error_matches_golden` green | re-pin of entry L332 |
| 4 | `tests/golden/errors/validation_error.json` | A | stale vs current fixture; manifest-green | **C2** — re-baseline (five-field shape) | `test_validation_error_matches_golden` green | re-pin of entry L337 |
| 5 | `tests/golden/errors/scena_validation_error.chord` | A | does not exist | **C3** — add verbatim fd157c67-era content (unmarked, sanity-positive) | sanity positive class; discovery count 105 → 106; dark case 3 (post C4) | **membership 397 → 398** — requires explicit authority |
| 6 | `tests/mvp/test_xm7_full_system_validation.py` | A | dark case 3 RED; cases 1–2 pass | **C4** — repoint case 3; optional new case 4 | dark pipelines green (mandatory precondition — outside recorded unit-regression scope, §3) | none — not pinned (verified absent from manifest) |
| 7 | `tests/test_golden_errors.py` | A | 2 RED (companion-driven) | none — consumes companions dynamically (C5 no-change) | green post C1/C2 | none — not pinned (verified absent from manifest) |
| 8 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | B | manifest-green; three pinned fingerprint values stale | **D5 §3** — three value substitutions | fingerprint-consuming tests green post re-pin; fastlane admission/replay green | re-pin of entry L327 (`b87107dc…` → recomputed, prospective `9f26bc98…`) |
| 9 | `tests/fixtures/mvp/lockdown_manifest.json` | — | 397 entries; two `.chord` pins stale; all other pins green | value-only edits per adopted posture (§4); no membership change unless C3 adopted | lockdown fully green, zero unexplained drift | the act itself |

## §2 Divergence-hypothesis closure note

The inherited pytest-vs-bare-Python divergence hypothesis for `ir_error.chord`
is **REFUTED** (D1 §1.5): identical results across pytest, bare Python from the
repo cwd, and bare Python from `/tmp` cwd; the editable finder maps `chord`
exclusively to the repo's `chord/` directory; no packaging hazard exists. The
investigation line is CLOSED with no finding and must not be reopened. The
earlier observation is attributed to investigation misattribution during the
compacted session (D1 §1.5).

## §3 Scope-integrity note — why the drift went unnoticed

`tests/test_golden_errors.py` (tests/ root), `tests/mvp/` and `tests/fastlane/`
sit **outside the recorded unit-regression scope** of the validation gates of
the commissions in which the drift-causing changes landed (ECOS-F-8, WS-4, and
the fixture-limitations commission's acceptance package). The golden companion
tests and dark/fingerprint pipelines therefore accumulated red and stale pins
without surfacing in any acceptance gate.

Recommendation recorded for future commissions (binding via D3 §5 and D5 §5
preconditions): acceptance gates that touch parser, IR, scena or fixture
surfaces must explicitly execute (a) the dark pipeline tests, (b) the golden
companion tests, and (c) the fingerprint-consuming tests — naming them, not
relying on the recorded unit-regression population.

## §4 Consolidated preservation posture (Authority selects)

The suspended six-entry act (`AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01`,
suspended at §4.3/§8) converts per the Authority's selection:

| Posture | Entry-value re-pins | Membership | Composition |
|---|---|---|---|
| **P1 — seven-entry** | 7 | 397 (unchanged) | 6 (A1–A4, B1, B2) + 1 (pin file, Work Unit B). Work Unit A items C1–C4 deferred to a follow-up commission; golden/dark red remains until then. |
| **P2 — nine-entry + membership** | 9 | 397 → 398 | 6 + 2 companions (C1/C2) + 1 pin file = 9 value changes; +1 membership for `scena_validation_error.chord` (C3); dark test edit (C4) unpinned. All four attribution chains (A/B/C/D of D5 §4) resolved in one sitting. |

Both postures preserve separate attribution per entry in the execution record
(D5 §4). P1 is smaller and keeps this commission's recommendations decoupled
from the suspended act; P2 restores every red surface green in one act. Either
way, the six-entry act's §4/§6 checklists apply plus D5 §5 preconditions.

## §5 Scope integrity

No fixture, companion, dark test, golden test, pin file, manifest, parser,
validation or runtime surface was modified during this commission — verified
by `git status` at D7 §3 (Gate E-3).
