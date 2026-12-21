# WSLE-PRE-M1-PRESERVATION-BASELINE-REPORT-01

Pre-LE-M1 Preservation Anchor — Baseline Verification, Digest Registers, XM8 Reconciliation and Rollback Anchor

Executor: Zed (FM-M7 Fugue-Fast) · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01 · Workstream: WS-LE
Governing instrument: AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M1-PRESERVATION-ANCHOR-AND-FINAL-WORKSTREAM-PRESERVATION-REQUIREMENT-01
Verification date: 2026-12-21 · Baseline HEAD at verification: `339625e168c79bb8507a086affc8a31a8648114b` (branch `main`)

## PRE-M1-D01: Opening Baseline and HEAD Verification

| Check | Result |
|---|---|
| Repository branch | `main` |
| Full HEAD SHA | `339625e168c79bb8507a086affc8a31a8648114b` |
| HEAD subject | WS-LE: LE-M0 ACCEPTANCE GOVERNANCE RECORDS APPENDED ADDITIVELY (commit `339625e1`) |
| Lineage | `339625e1` ← `a14f43d9` (LE-M0 acceptance + recording evidence) ← `bbaf0feb` (WS-LE governance appends) ← `ad5197a9` (WS-LE opening + entry verification + LE-M0 master report) ← `23f399b1` (five WS-LE instruments verbatim) ← WS-7 closure lineage (`60d28071`, `defcf06c`, …) |
| Tracked working tree | CLEAN — zero modified/deleted/staged entries (`git status --short` filtered to non-`??` = 0 lines) |
| Historical references verified live | `a14f43d9` and `339625e1` confirmed as the two most recent commits — treated as references, not substitutes (instrument §2) |

Untracked-file inventory (ALL EXCLUDED from the preservation commit — instrument §2/§7; no scratch silently incorporated):

- `tests/fixtures/breakthrough/sky_blue.chord.txt`
- `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/MVP-R2-FIXTURES/work/`
- `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS7-M6-FIXTURES/{f18-stdout,f21-stdout,fixture-run-stderr,fixture-run-stdout,neg08-stdout}.txt`, `WS7-M6-FIXTURES/verify/`, `WS7-M6-FIXTURES/work/`
- `tmp_r2_probe_[a-i].chord` (9 files)

## PRE-M1-D02: XM8 Manifest and Drift Reconciliation

Live targeted run: `.venv/bin/python -m pytest tests/mvp/test_xm8_lockdown.py -q -p no:warnings` → **19 failed / 3 passed / 392 subtests passed** in 4.17s.

- The 19 failures are the accepted 19-member attributed drift ledger, sub-observed across previously attributed members (including `chorais/scena/canonicalisation/serialisation.py`, `chorais/scena/errors.py`, `chord/bootstrap/run_chord.py`, `chorais/runtime/accepted_output_journal.py`, `chorais/runtime/institutional_provenance.py`, …) — 1:1 with the ledger (14 earlier WS-7 + 2 W7-M5 + 2 W7-M6 + 1 RC-WS5A Option C = 19), **zero additional drift, zero unexplained members**.
- Manifest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, membership 405, version X.M.8, status LOCKED — unchanged.
- **No manifest modification, no re-freeze, no M7 re-pin performed.** This preservation anchor records the current accepted source state; it does NOT redefine the XM8 frozen baseline (instrument §3 important distinction).

## PRE-M1-D03: Grammar/Parser Preservation Register

| Surface | SHA-256 (prefix) |
|---|---|
| `spec/chord.ebnf` | `1e1e3e3e50b302b3` |
| `scripts/generate_chord_g4_from_spec.py` | `dce2ee658cf5f082` |
| `chord/grammar/Chord.g4` | `f18faff6c299141e` |
| `chord/parser/ast.py` (handwritten AST) | `8c32aa37e02f2c16` |
| `chord/ir/builder.py` | `64f965e074d4cfac` |
| `chord/ir/validator.py` | `937e9a69c1eaf4b7` |
| `chord/ir/types.py` | `21d153daaf07393e` |
| `chord/ir/effective_builder.py` | `6caa0aebc7e6c5d9` |

Generated-artifact inventory (`chord/parser/generated/`): `Chord.interp`, `Chord.tokens`, `ChordLexer.interp`, `ChordLexer.py`, `ChordLexer.tokens`, `ChordParser.py`, `ChordVisitor.py`, `ast_model_v2.json`, `ast_model_v2.py` (plus `__pycache__/`, excluded from registers).

Grammar reconciliation status: `python scripts/reconcile_grammar.py --check` → **RESULT: PASS — all guards green (1 warnings)**; G6 reports G4: 206 parser / 137 lexer rules, EBNF: 233 productions (read-only verification; NO regeneration executed during preservation).

Grammar epoch (verified mechanism): the epoch/provenance record is the `spec_sha256` header in `chord/grammar/Chord.g4` — currently `spec_sha256: 1e1e3e3e50b302b3445697f3f3a52abdcc5e6eb8ebe60ca63d6e398921f635aa`, which **equals the live computed digest of `spec/chord.ebnf`** → grammar, generator provenance and EBNF are mutually consistent. No separately locked epoch constant exists in the reconciliation/generation tooling; the epoch advances only through the authoritative generation pipeline recording the new EBNF hash. For LE-M1 (instrument §12): regeneration through the accepted pipeline updates this provenance header as part of reconciled generation — if the Authority intends a separately controlled epoch transition, that remains a stop-and-return condition under the LE-M1 commission.

Parser-generation version: generator records the source EBNF hash in the generated header (`scripts/generate_chord_g4_from_spec.py` line 5); regeneration tooling `scripts/rebuild_chord_parser.sh` resolves ANTLR via `ANTLR_BIN` / `antlr` / `antlr4` on PATH — pinned ANTLR 4.13.2 verification is an LE-M1-GEN05 obligation at regeneration time, not a preservation-time execution.

Locked-surface pins: XM8 protected-surface membership covering the parser/AST/IR chain (reconciled in D02); M7 pins preserved (D05).

Existing literal-indexing test baseline (executed live, targeted): `tests/unit/test_ws6d_d2l5_indexing.py` + `tests/unit/test_ws6d_d2l1_grammar.py` → **93 passed, 10 subtests passed** in 0.37s. These are the D2-L1 grammar and D2-L5 literal-indexing populations that LE-M1-GEN10/AC10 must preserve.

## PRE-M1-D04: Certified Runtime Digest Register

| Surface | Recomputed SHA-256 (prefix) | Previously accepted | Match |
|---|---|---|---|
| `chord/bootstrap/run_chord.py` | `55aba185eb4630dc` | `55aba185…` | ✓ |
| `chorais/runtime/context_builder.py` | `ca1725124b239ae7` | `ca172512…` | ✓ |
| `chorais/runtime/replay_contract.py` | `4ed52378d0fad8ef` | `4ed52378…` | ✓ |
| `chorais/runtime/replay_harness.py` | `0a38fbc49a962fb5` | `0a38fbc4…` | ✓ |
| `chorais/runtime/stage_executor.py` | `46c21b2e48df73bd` | — | recorded |
| `chorais/runtime/expression_evaluator.py` | `abd9c23cf045fb4c` | — | recorded |
| `chorais/runtime/accepted_output_journal.py` | `0f26bf1599761104` | — | recorded |

WS-3 reference-resolution surface: the accepted WS-3 resolver is the marker machinery inside `chorais/runtime/stage_executor.py` (LE-M0 finding, `_resolve_binding_reference_operand` region) — recorded via the `stage_executor.py` digest above; no separate resolver module exists, consistent with the single-resolver contract. All values independently recomputed via `shasum -a 256`; **no source modification performed**.

## PRE-M1-D05: M7/FCQR/Standing-Pause Preservation

M7 pins — the three accepted preservation qualifications reconfirmed failing at the exact accepted node IDs (targeted run, 3 failed in 0.37s):

- `tests/unit/test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_exempt_surfaces_byte_identical_to_post_m7_baseline` (M7 exempt-surface digest)
- `tests/unit/test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_persona_executor_amendment_recorded` (persona M7 pin, W7-M5-attributed)
- `tests/unit/test_ws6d_d5_multiround_deliberation.py::TestWs6dD5MultiroundDeliberation::test_ds18_xm8_manifest_unchanged` (DS18 stale-manifest constant)

Population exactly matches the accepted expected failure set — no new qualification, no pin change, no re-pin.

FCQR: register present and unchanged at `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (R-17 OPEN split obligations at `:302-318`; R-27/R-29/R-30 OPEN, R-28 CLOSED — independently verified this session in the LE-M0 entry verification and cross-checked here; no mutation performed).

Standing pauses: inventory present at `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D1-STANDING-PAUSE-INVENTORY-01.md` (thirteen pauses; Pause #12 — ADR-0137 snapshot/preservation pause — at `:143-152`). All thirteen binding; Pause #6 untriggered; no release performed.

## PRE-M1-D06: WS-7 and LE-M0 Acceptance Verification

- **WS-7 closure**: AUTHORITY-CHORAIS-MVP-ER-01-WS7-FINAL-WORKSTREAM-CLOSURE-AND-SUCCESSOR-HANDOVER-01 recorded verbatim at `60d28071` + closure recording `WS7-FINAL-CLOSURE-RECORDING-01.md` at `defcf06c` — WS-7 CLOSED WITH ACCEPTED SUCCESSOR OBLIGATIONS; on disk and verified.
- **LE-M0 acceptance**: AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M0-ACCEPTANCE-MILESTONE-RATIFICATION-AND-WITH-REALISATION-DETERMINATION-01 recorded verbatim at `a14f43d9` + acceptance-recording `WSLE-M0-ACCEPTANCE-RECORDING-01.md` (same commit) — LE-M0 ACCEPTED GREEN, revised D15 allocation ratified (LE-M3 amended to `for each` + `with`); on disk and verified; acceptance population 1:1 matches the master report (`ad5197a9`).
- **LE-M1 commission recorded**: AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-COMPUTED-INDEXING-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-01 recorded verbatim in this preservation commit (AC06 satisfied). **LE-M1 implementation remains HELD until the preservation return is accepted** (instrument §13 sign-off).

## PRE-M1-D07: Local Preservation Commit and Rollback Anchor

One dedicated local preservation commit created per instrument §7, containing ONLY: this governing instrument (verbatim), the LE-M1 commission (verbatim), this preservation baseline report, the certified-surface and grammar/parser digest registers, XM8 drift reconciliation, rollback-anchor reference, and additive session-log/active-tranche updates. Zero product-source, grammar, generated-artifact, test/fixture, XM8, M7, FCQR, standing-pause or scratch content.

**Rollback anchor**: the full SHA of the preservation commit itself. Because a commit cannot contain its own SHA, the anchor is recorded per instrument §12 sequence — created first, its full SHA recorded immediately afterwards (in the additive governance append commit and in this report's return section D10). The anchor is unambiguous: it is the commit whose subject line begins `PRESERVATION: PRE-LE-M1 ACCEPTED BASELINE AND ROLLBACK ANCHOR` on `main`, whose parent is `339625e1…`.

Any later rollback must preserve additive governance and historical evidence; no destructive reset is authorised (instrument §7).

## PRE-M1-D08: Future Pre-Closure Preservation Requirement Register

- Expected future commission: **AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-CLOSURE-FULL-REGRESSION-AND-PRESERVATION-RECONCILIATION-COMMISSION-01 — RESERVED, NOT YET ISSUED** (instrument §8).
- Binding rule: WS-LE SHALL NOT be recommended for closure until the post-implementation preservation reconciliation completes after the final mandatory full-unit regression sweep; suite-once discipline applies — the LE-M5 sweep's evidence MAY be reused on the same verified source baseline; no duplicate sweep without a material reason.
- Comparison contract (instrument §9) registered: pre-M1 anchor → accepted LE-M1..M4 → final LE-M5 baseline across the ten dimensions (HEAD, grammar epoch, parser artifacts, XM8 manifest/drift, M7 pins, WS-7 contracts, FM-M9, FCQR, standing pauses).
- The requirement is recorded in the active-tranche addendum and session log as part of the WS-LE milestone checklist posture (additive registration; the provisional checklist instrument file remains verbatim-unchanged).

## PRE-M1-D09: PRE-M1-AC01..AC16 Matrix

| Gate | Required result | Evidence | Result |
|---|---|---|---|
| AC01 | Current HEAD and branch verified | `main` @ `339625e168c79bb8507a086affc8a31a8648114b` (D01) | **PASS** |
| AC02 | Tracked tree clean | 0 tracked modifications (D01) | **PASS** |
| AC03 | Untracked scratch excluded | 20 scratch items inventoried, none committed (D01, D07) | **PASS** |
| AC04 | WS-7 closure record verified | `60d28071`/`defcf06c` on disk (D06) | **PASS** |
| AC05 | LE-M0 acceptance record verified | `a14f43d9`/`339625e1` + recording evidence (D06) | **PASS** |
| AC06 | LE-M1 commission recorded | recorded verbatim in the preservation commit (D06) | **PASS** |
| AC07 | XM8 manifest SHA verified | `43060214…` live (D02) | **PASS** |
| AC08 | XM8 membership verified | 405 members live (D02) | **PASS** |
| AC09 | Nineteen attributed drift members reconciled | lockdown 19/3/392 1:1 with ledger (D02) | **PASS** |
| AC10 | Zero unexplained protected drift | zero additional drift observed (D02) | **PASS** |
| AC11 | M7 pins preserved | 3 known failures reconfirmed, no pin change (D05) | **PASS** |
| AC12 | Grammar/parser baseline recorded | D03 register + reconcile PASS + epoch mechanism + literal-indexing baseline | **PASS** |
| AC13 | Certified runtime digests recorded | D04 register, 7 surfaces, 4 previously accepted values match | **PASS** |
| AC14 | FCQR and thirteen standing pauses preserved | register + inventory present unchanged, no mutation (D05) | **PASS** |
| AC15 | Preservation commit created locally | dedicated commit, preservation content only (D07) | **PASS** |
| AC16 | Rollback anchor and evidence reference recorded | full SHA recorded in governance appends + return (D07, D10) | **PASS** |

**PRE-M1-AC01..AC16: 16/16 PASS.** No stop condition (instrument §11) was triggered: HEAD attributed, tree clean, scratch excluded, XM8 integrity verified, no unexplained discrepancy, pins unchanged, grammar artifacts consistent, epoch mechanism verified, predecessor acceptances present, FCQR/pauses as expected, preservation commit product-free, anchor recorded unambiguously.

## PRE-M1-D10: Final Preservation Checkpoint Return

- Preservation anchor established immediately before LE-M1 behavioural implementation, per D-1..D-8.
- Mandatory pre-closure preservation commission registered as RESERVED (D-9..D-11).
- No behavioural implementation performed; LE-M1 commission recorded but **implementation HELD** (D-12, D-13; instrument sign-off "LE-M1 implementation: HELD UNTIL PRESERVATION ACCEPTANCE").
- XM8 LOCKED untouched (D-3, D-4, D-14); M7 pins, FCQR and thirteen standing pauses unchanged (D-6, D-14).
- Preservation commit = pre-LE-M1 rollback anchor (D-8); full SHA recorded in the additive governance append commit and restated in the executor return.
- No remote push (D-15).

**DISPOSITION: GREEN — PRESERVATION ANCHOR ESTABLISHED. REQUEST: CONTINUE (Authority acceptance of this preservation return releases LE-M1 implementation under AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M1-COMPUTED-INDEXING-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-01). STOPPED before LE-M1 behavioural implementation.**

Rollback anchor SHA: recorded in the session log and active-tranche appends immediately following this commit (see governance append commit and executor return).
