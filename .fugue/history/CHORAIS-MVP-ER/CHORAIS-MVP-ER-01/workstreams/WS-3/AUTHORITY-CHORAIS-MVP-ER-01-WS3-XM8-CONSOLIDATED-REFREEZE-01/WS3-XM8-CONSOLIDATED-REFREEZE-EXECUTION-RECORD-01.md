# WS3-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01

**Authority act:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01
**Executor:** Zed · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Date of execution:** 2026-12-15
**Classification:** Bounded preservation execution record (act §8)
**Scope:** 18 digest re-pins + one membership addition — manifest only; no runtime, grammar, parser, fixture or test implementation change (act §6)

---

## 1. Authority reference and scope confirmation

The consolidated re-freeze was executed under the recorded Authority act
`AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01` (verbatim record:
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01.md`),
upon the accepted preparation evidence XM8-D1..D8
(`.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01/`).

- Population A: exactly 18 existing manifest entries (act §2).
- Population B: exactly one membership addition, `tests/golden/errors/scena_validation_error.chord` (act §2).
- No runtime, grammar, parser, fixture or test implementation change was performed. No remote push. All thirteen standing pauses remain respected (XM8-AC-11).

## 2. Pre-execution checklist (act §4) — results

| # | Precondition | Result |
|---|---|---|
| 4.1 | Re-freeze Authority act recorded | PASS — verbatim programme-history record present |
| 4.2 | XM8-D1..D8 authoritative | PASS — preparation work dir intact, verdict READY FOR RE-FREEZE |
| 4.3 | Repository HEAD / working-tree recorded | PASS — HEAD `7f66678f` at execution; working tree clean except the manifest change and untracked governance records; one pre-existing uncommitted file move corrected before execution (`ADR-CAND-0162-ALL-DELIVERABLES.md` restored byte-identical to its authoritative work-dir location) |
| 4.4 | Existing manifest digest recomputed | PASS — pre-edit manifest digest `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` (matched accepted baseline exactly) |
| 4.5 | All 18 current file digests match XM8-D5 | PASS — 18/18 on-disk digests equal the XM8-D5 "To" values |
| 4.6 | All original manifest digests match accepted baseline | PASS — 18/18 manifest "From" values equal the XM8-D5 "From" values |
| 4.7 | Membership addition separately justified | PASS — XM8-D4 membership-change assessment (397 → 398; authority WS3-TRANSITION §3 C3) |
| 4.8 | Every change has an originating Authority instrument | PASS — per-row attribution below |
| 4.9 | No unattributed drift | PASS — lockdown failing population at pre-freeze was exactly the 18 XM8-D5 paths, zero unexplained |
| 4.10 | Proposed diff contains exactly the authorised changes | PASS — `refreeze-diff-summary-01.json` mirrors XM8-D5 exactly |
| 4.11 | Thirteen standing pauses respected | PASS — no pause-restricted surface modified |

All preconditions passed; no act §9 stop condition triggered at any point.

## 3. Pre-edit manifest preservation

A recoverable pre-edit copy was preserved before modification:

- `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01/manifest-pre-edit-copy-01.json`
- Pre-edit manifest digest: `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` (397 members)

## 4. Manifest diff (exact, act §6 / XM8-AC-01..03)

Manifest: `tests/fixtures/mvp/lockdown_manifest.json`. The edit was applied in place, preserving
dict insertion order, the manifest schema (five top-level keys: `files`, `locked_surfaces`,
`status`, `version`, `rebaseline`), the JSON formatting convention (2-space indent, trailing
newline, `\u00a7` ASCII escaping for `§`) and all unrelated entries. A new `consolidated_ws3_refreeze`
key was appended to the `rebaseline` block (date / authority / old digest / re-pinned map / added
map / membership / freeze note including the six-entry supersession note); no existing
`rebaseline` key was altered.

### 4.1 Digest re-pins (18 — XM8-AC-01)

| # | Path (manifest key) | From (old manifest value) | To (new manifest value = on-disk SHA-256) | Attribution (full chains: XM8-D2) |
|---|---|---|---|---|
| 1 | `chorais/runtime/runtime_loop.py` | `c8af6cd1…4e0e49b9` | `0b4dacd9…ada10ea7` | Aggregate-strategy realisation; C-7a corrective commission |
| 2 | `chord/ir/builder.py` | `0a0dc79b…6b3e7c25` | `ec025cb0…8bb4cbf4927` | Aggregate-strategy (six-entry act A2); WS3-D output determination (commit `12e9ceee`) |
| 3 | `chord/parser/ast.py` | `d466f393…957ada768` | `33b2fe43…593e224b` | Aggregate-strategy (A3); WS3-D output determination (commit `12e9ceee`) |
| 4 | `chord/parser/generated/ChordParser.py` | `6345a102…8529e825` | `dbaaa60f…513419` | Aggregate-strategy (A4); WS3-D G3 regen under §5 controls |
| 5 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `b87107dc…4a417` | `9f26bc98…78e1f` | WS3-TRANSITION disposition §4 (D5 RE-PIN JUSTIFIED); earlier ECOS-F-8/WS-4 lineage |
| 6 | `tests/golden/errors/ir_error.chord` | `15f1e03b…e6b3605e` | `89c15117…780cacba` | Fixture-corpus corrective commission (B1); six-entry act B1 |
| 7 | `tests/golden/errors/ir_error.json` | `62ba34b3…b4c4314` | `d87032f0…b776fd42` | WS3-TRANSITION §3 C1 (Option C additive split) |
| 8 | `tests/golden/errors/validation_error.chord` | `ac96e0bf…a6591127` | `583ab009…2d9333` | Fixture-corpus corrective commission (B2); six-entry act B2 |
| 9 | `tests/golden/errors/validation_error.json` | `7b38ca10…342735` | `1fb00616…9c9c6e9386` | WS3-TRANSITION §3 C2 |
| 10 | `chorais/runtime/stage_executor.py` | `ad3d9aee…20b84174` | `86f6dd2a…2594` | WS3-A; WS3-C; WS3-D D2/D4 + output determination D5 (`authored_value`) |
| 11 | `chorais/runtime/runtime_classes.py` | `9891005a…2c1643bc` | `050f1b1c…59042f6` | WS3-A commission §4.5 (trace kinds) |
| 12 | `chord/bootstrap/run_chord.py` | `a0c85617…00728178` | `6ebbb09f…1a916` | WS3-A AD-16; WS3-D §7 D3 persistence + output determination |
| 13 | `chorais/runtime/context_builder.py` | `90fc9974…745c9` | `ca172512…449f068` | WS3-C interpolator commission |
| 14 | `chorais/scena/ast.py` | `e18a93a4…9ffa0b331` | `3363393a…a46f104b` | WS3-C commission; WS3-D D5 root-cause fix (G3 pre-impl record) |
| 15 | `chord/bootstrap/chord_to_scena.py` | `1e7863b6…e7e9e1` | `fc3ec616…3176e9e1` | WS3-D output determination (G3 close-out §1) |
| 16 | `chord/cli.py` | `f55215ec…15152725` | `38352650…3af39` | WS3-D addendum WS3-D-OUTPUT-01 §12; H4 disposition Q5 |
| 17 | `chord/ir/types.py` | `e6180c07…4bb107` | `1bf01268…163c81a9` | WS3-D output determination §2 (additive `ScenaIR.outputs`) |
| 18 | `chord/parser/generated/ChordVisitor.py` | `87f3a29e…042ecfe7` | `d75fff33…17d7dc` | WS3-D output determination §2/§5 |

Full 64-character digests for every From/To value are recorded in
`refreeze-diff-summary-01.json` (machine-readable, mirrors XM8-D5 exactly) and in the accepted
preparation evidence XM8-D2/XM8-D5. No abbreviated digest was used to authorise any manifest
value — every applied value was the full on-disk recomputed SHA-256.

### 4.2 Membership addition (1 — XM8-AC-02)

| Path | Digest | Authority |
|---|---|---|
| `tests/golden/errors/scena_validation_error.chord` | `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127` | WS3-TRANSITION §3 C3 (fixture created byte-identical to the historically verified reserved-name fixture); assessed in XM8-D4 |

Membership: **397 → 398** (XM8-AC-04). No other membership addition or removal occurred.

### 4.3 Diff verification

`git diff` on the manifest was verified to contain exactly: 18 re-pinned digest-value lines,
one admission-related trailing-comma line required to insert the new member at the correct
dictionary position, one complete new member entry line, and the appended `rebaseline`
consolidated block (84 lines). Top-level keys unchanged; no entry removed; the
`chord/parser/generated/ChordLexer.py` entry untouched (digest-identical file, never re-pinned).

## 5. Manifest digests (XM8-AC-09)

| State | SHA-256 | Membership |
|---|---|---|
| Pre-edit | `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` | 397 |
| **Post-freeze (final)** | **`0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c`** | **398** |

## 6. Lockdown validation (XM8-AC-06, XM8-AC-12)

| Gate | Result |
|---|---|
| Pre-freeze lockdown | 18 failed / 3 passed / 385 subtests — every failing path exactly one of the 18 XM8-D5 paths; zero unexplained drift |
| **Post-freeze lockdown** | **3 passed / 404 subtests / 0 failed — FULLY GREEN** |

Subtest accounting: pre-freeze 403 total subtests + the newly admitted member's subtest = 404.
The preparation prediction (~400, XM8-D5 note) was an estimate; the actual verified post-freeze
population is 404. This is recorded as a benign deviation (§8).

## 7. Regression and conformance battery (XM8-AC-07, XM8-AC-08)

| Suite | Command | Result | vs D3 baseline |
|---|---|---|---|
| Full unit regression | `.venv/bin/python3 -m pytest tests/unit -q` | **10,541 passed / 12 skipped / 0 failed** (347 subtests) | EXACT match |
| Chord sanity (full corpus) | `python3 scripts/chord-sanity-all` | **141/141** | EXACT match |
| WS3 conformance (WS3-A/B/C/D) | `.venv/bin/python3 -m pytest tests/unit/test_ws3*.py -q` (all 13 modules, one invocation) | **238 passed / 46 subtests / 0 failed** | EXACT match |
| H4 CLI parity (CP-01..CP-12) | `tests/unit/test_cli_output_parity_h3.py` | **18 passed** | EXACT match |
| System Probe H4 evidence (SP-H4) | `tests/unit/test_ws3d_h4_probe_output_evidence.py` | **6 passed** | EXACT match |
| Integrated journey (H2) | `tests/unit/test_ws3d_integrated_journey_h2.py` | **18 passed** (14 DIRECT / 2 COMPOSED) | EXACT match |
| Golden-named module population (supplementary) | all 138 `tests/**/test_*golden*.py` modules, one invocation | 740 passed / 1 failed / 136 subtests — the single failure is `tests/verification/test_registry_golden.py::test_persona_short_and_namespaced_forms_resolve_to_same_identity`, the ledgered RC-WS3C-3 accepted-as-drift population (unchanged; NOT a WS-3 regression) | see §8 note |
| Dark-named module population (supplementary) | all 101 `tests/**/test_*dark*.py` modules, one invocation | **755 passed / 0 failed** — fully green | see §8 note |

## 8. Deviations and observations

1. **Post-freeze subtest count 404 vs ~400 preparation estimate.** XM8-D5 estimated "≈400"
   post-freeze subtests; the verified actual population is 404 (403 pre-freeze + 1 new member).
   The estimate was predictive, not a bound; the verified value is recorded here as authoritative.
2. **Digest-collision observation (benign).** The added member
   `tests/golden/errors/scena_validation_error.chord` (digest `ac96e0bf…`) carries the same digest
   value that `tests/golden/errors/validation_error.chord` held under the OLD manifest baseline —
   the two files were deliberately byte-identical at fixture creation (WS3-TRANSITION §3 C3:
   "created byte-identical to the historically verified reserved-name fixture"). The act requires
   only that the added path was not already a manifest member (satisfied) and forbids duplicate
   membership (satisfied); after re-pinning, no two manifest entries share a digest value. The
   collision is historical, explained, and carries the C3 authority. No violation.
3. **Golden/dark-pipeline D3 invocation not reconstructable.** XM8-D3 recorded "golden modules,
   one invocation → 731/1" and "dark-pipeline modules, one invocation → 766/0" but the exact
   commands were not preserved in the authoritative records. Reconstruction attempts (directory
   scoping, `-k golden`/`-k dark`, module-name-glob populations) did not reproduce the recorded
   counts. The supplementary populations above (§7) were therefore executed as best-effort
   equivalents and are recorded as supplementary only: the dark-named population is fully green
   and the golden-named population's single failure is exactly the ledgered RC-WS3C-3
   accepted-as-drift test — the regression signal D3's golden/dark rows were checking for is
   absent. The primary regression evidence (full unit suite, exact D3 baseline match) subsumes
   both populations' coverage of the accepted implementation. This is a recording gap in the
   preparation evidence, not a drift, regression or authority gap, and is not an act §9 stop
   condition (no unexplained failure, no regression introduced).

## 9. XM8-AC-01..12 individual assessment (act §7)

| ID | Requirement | Assessment |
|---|---|---|
| XM8-AC-01 | Exactly 18 existing digest entries changed | **PASS** — §4.1, verified by `git diff` and by from/to recomputation |
| XM8-AC-02 | Exactly one authorised membership entry added | **PASS** — §4.2 |
| XM8-AC-03 | No unrelated manifest changes | **PASS** — §4.3 (rebaseline block append is part of the recorded preservation convention; no existing key altered) |
| XM8-AC-04 | Membership equals 398 | **PASS** |
| XM8-AC-05 | All resulting digests match the accepted on-disk files | **PASS** — every new manifest value recomputed from disk before and verified after the edit |
| XM8-AC-06 | XM8 lockdown passes with zero failures | **PASS** — 0 failed / 3 passed / 404 subtests |
| XM8-AC-07 | Chord sanity remains green | **PASS** — 141/141 |
| XM8-AC-08 | Relevant regression suites remain green | **PASS** — §7 (unit exact baseline; WS3 conformance, CP, SP-H4, journey exact; dark-named population green; golden-named population green modulo the unchanged ledgered RC-WS3C-3 population) |
| XM8-AC-09 | Final manifest digest recorded | **PASS** — `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c` |
| XM8-AC-10 | Every modification retains its original Authority attribution | **PASS** — §4.1/§4.2 attribution column; full chains in XM8-D2; ledger gate record appended |
| XM8-AC-11 | No standing pause lifted | **PASS** — no pause-restricted surface touched |
| XM8-AC-12 | No unexplained drift remains | **PASS** — post-freeze lockdown fully green; all 18 discrepancies resolved to RE-PINNED/FROZEN in the ledger |

**12/12 PASS.** No acceptance criterion was promoted conditionally or silently.

## 10. Preservation completion recommendation

The consolidated WS-3 XM8 re-freeze was executed within the authorised scope, all §4 preconditions
and §5 regression preconditions were satisfied, no §9 stop condition was triggered, and all twelve
post-execution acceptance criteria pass.

**Recommendation: PRESERVATION COMPLETE — re-freeze READY-CONFIRMED.**

The drift classifications of all 18 paths move from AUTHORISED, PENDING CONSOLIDATED RE-FREEZE to
**RE-PINNED / FROZEN** (recorded in the interim ledger gate record). WS-3 closure remains an
Authority determination (AUTHORITY-CHORAIS-MVP-ER-01-WS3-CLOSURE-DISPOSITION-01 §10): this record
is the §5 XM8 preservation evidence and is submitted for Authority confirmation together with the
FCQR currency evidence. No historical evidence was rewritten; all ledger and register updates are
additive and attributable. No remote push was performed.

---

**End of execution record.**
