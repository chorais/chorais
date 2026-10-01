# HITL-3 / Batch M — Phase M.1 Closure Report (Unified Grammar Model)

**Session:** HITL-3 / Batch-M · **Phase:** M.1 · **Date:** 2026-09-28
**Tech Lead:** Calum (figurativelycthulhu) · **Executor:** Zed (GC)
**Status:** **M.1 CLOSED** (2026-09-28). All closure gates passed,
including the user-run full suite (C-Q7, §7.4: 17,443 executed / 17,443
passed, 100.0%). XM8 disposition ruled and executed (§7.3/§8.1).
**M.2 AUTHORISED TO COMMENCE.** No commits (M-S4).

---

## 1. Executive summary

M.1 unified the Chord grammar under the single canonical surface
(`scripts/generate_chord_g4_from_spec.py` inline `grammar_text` — ratified
authoritative point of truth), reconciled `spec/chord.ebnf` to it under the
M.1A classified-drift regime, and regenerated the parser stack. All 23
non-benign drift rows were classified, ruled, and executed. The
reconcile-lint guard set (G1–G7) was expanded, hardened, and ratified as
permanent regression-prevention infrastructure. Post-mutation verification
is green across every governed surface.

- Reconcile `--check`: **PASS — all guards green** (G1 104≡104 · G2 47≡47 ·
  G3 104 · G4 92≡92 · G5 79≡79 zero mismatches · G6 190/122 vs 217 · G7
  PASS; 1 informational WARN: G4 backslash-escape literal not in EBNF).
- Regeneration: `rebuild_chord_parser.sh` PASS (reconcile gate green);
  chord-sanity **77/77**; backup `.generated-backup/2026-09-28/104842`.
- Contract/targeted tests: provider contract **8/8**; targeted 10-suite
  batch **158 passed + 14 subtests** — exact pre-session baseline.
- U1 (latest-literal verification): 40/40 case **statuses** identical to the
  ratified state; one message-rendering-only delta, recorded (§7.2).
- XM8 lockdown: pre-repin **405 pinned — 401 matching, 4 stale, 0
  missing** (stale = exactly the ratified M.1 mutation surfaces); ruled
  RETAIN/RE-PIN/ADVANCE EPOCH and executed → post-repin **405 pinned —
  405 matching, 0 stale, 0 missing**; epoch `X.M.2` → `HITL-3-BATCH-M`
  (§7.3).

---

## 2. Governance register (all binding, recorded)

| Ruling group | Disposition |
|---|---|
| M.1A | Every non-benign drift classified Spec Wins / Runtime Wins / Historical Artifact; no mechanical EBNF≡G4. 23 rows executed (classification doc §4). |
| R-1…R-7 | identity Map-shape (G4→EBNF); CEIT/CIET glossary split; stale-status corrections deferred to M.2 doc truthing; **no envelope grammar created (R-4, in force)**; cluster-scope correction; ledger reconciliation opportunistic; round-trip authority: Zed proposes, tech lead approves. |
| C-1…C-7 | OverrideEntry optional-colon both forms; interpolation officially lexical (dead grammar constructs removed); number literals superset (+5, 5.0, 5e3, 5.0e3); heredoc tag rules = runtime shape; true/false/null literal-only; 41 G4-only reserved words ratified + growth guard; C-7 charter "four parsers" satisfied by unified stack (no envelope parser family). |
| F-1…F-3 | KeyWord (92) / ReferencePart / MapEntry key semantics (EBNF-only, Runtime Wins); SEMICOLON retired; Newline/ANY_CHAR defined. |
| F-4 / F-5 | LT retired; six-field optional-colon EBNF catch-up; **G5 graduated to HARD FAIL** (evidence-led: zero unexpected warnings). |
| Row-12 | R-C Hybrid: Map form canonical authored; legacy string = hydration-boundary compat; recorded outcome = intentional canonicalisation to single internal form. |
| U1 / U4 | latest-literal verification complete; providers + identity-field corpus + graph-edge @version surveys closed pre-mutation. |
| Pins | `spec/grammar-guards-persona.pin` (47/47) · `spec/grammar-guards-reserved-words.pin` (104) — permanent; change ⇒ classification + review + ratification. |
| Tooling corrections | G6/G7 failure printing, EBNF sq-first masking, G7 anchor re-point — **tooling-integrity corrections, not grammar changes**. |

Full text: session log §13.1–13.10; classification doc §1–§9.

---

## 3. Canonical grammar state (single source of truth)

| Surface | sha256 (current) |
|---|---|
| `scripts/generate_chord_g4_from_spec.py` (authoritative `grammar_text`) | `c9cda8422025940bca33e323f8869b00bccca0802ec88b204f50f8aacb6b49ea` |
| `spec/chord.ebnf` (reconciled specification) | `c764579865e5eef259ae85ad18d83e2d3c33a85794fe4fbc56efb5f73d67029a` |
| `chord/grammar/Chord.g4` (generated; embeds spec sha) | `e61c737d7d55882744f7b1b2064dd75d5c6560c989527666a3b938be3d7cf260` |
| `chord/parser/generated/ChordLexer.py` | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` |
| `chord/parser/generated/ChordParser.py` | `cfb3fbf6317d6b197e8c01ddac34a438f1e580880ea38ed81371c912a25ecfd1` |
| `chord/parser/generated/ChordVisitor.py` | `87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf2f9042ecfe7` |

One canonical grammar, one parser-generation chain, one rebuild stack
(C-7). G4 is never hand-edited; all G4 mutations flow through
`grammar_text` → `rebuild_chord_parser.sh` (whose step-1 reconcile gate is a
hard precondition). Chord.g4 embeds the reconciled spec sha — G4/EBNF
provenance is self-attesting.

Keyword doc record (F-1): **92** key/reference-capable words · **7**
field-only reserved (`extends, entry_stage, custom, strategy, barrier,
deterministic, all`) · **3** literals (`true`/`false`/`null`, C-5).

---

## 4. M.1A classification — final state

23 non-benign rows (classification doc §4): **Spec Wins 11 · Runtime Wins 6
· Historical Artifact 6** (row 12 Spec Wins with the R-C Hybrid sub-ruling).
Dominant clusters: key/keyword surface (8 rows, F-1 resolution), colon
cluster (rows 13/14/18/19 Historical Artifact + six-field F-5(c) catch-up),
interpolation (rows 20–22, lexical story per C-2). All executed; gates
G1–G7 green post-execution.

---

## 5. Mutation execution summary

**G4 (via `grammar_text`, Spec Wins / Historical Artifact rows):** row 1
IDENTIFIER `[a-zA-Z][a-zA-Z0-9_-]*`; row 2 version decoupled from
NUMBER_LITERAL; row 4 `mapKey` += 13 Table-B words; row 6 unified number
literal + WIDE_NUMBER; row 9 `identityField : IDENTITY (COLON)? mapValue`
(R-1); row 12 `scenaProviderEntry : mapKey COLON mapValue` (R-C); rows
13/14/18/19 `(COLON)?` optional-colon; row 21 four interpolation orphan
rules deleted.

**EBNF (Runtime Wins / catch-up rows):** rows 3+4 key/keyword semantics —
superseded and finalised by F-1 (`KeyWord`, `ReferencePart ::= Identifier |
KeyWord`, `MapEntry` keys → `KeyWord`, `ReservedKeyword` deleted); row 8
heredoc `TerminatorId` structural form; row 15 `EdgeEndpoint` extension;
rows 13/14/18/19 + F-5(c) six fields `[":" _]`; rows 20/22 interpolation +
RawPrefix productions deleted; row 23 non-greedy block-comment prose; F-3
`Newline ::= "\r"? "\n" ;` + `ANY_CHAR` prose production.

**Retirements register:** `SEMICOLON` (F-2), `LT` (F-4), interpolation
orphans ×4 (row 21), `RawPrefix` (row 22), `ReservedKeyword` (superseded by
`KeyWord`, F-1), `chorais/chord/{defaults,expander}.py` (stale duplicate,
ratified §13.8), dead emitters `scripts/ebnf_to_g4.py` +
`generate_chord_g4_from_spec_dynamic.py` + `.backup` (banner-guarded,
`CHORD_ALLOW_LEGACY_EMITTER=1` archaeology opt-in).

---

## 6. Guard infrastructure (permanent)

Classification doc §9 is the durable guard register. Highlights:

- **G2 `--pin-persona`** — expected 47/47, families pair 1:1.
- **G3 `--pin-reserved-words`** — expected 104; explicit failure mode:
  classification required, update `m1-drift-classification.md` before
  ratification. No silent reserved-word growth.
- **G5 colon policy — HARD FAIL** post F-5(c). No allowlist. Future colon
  mismatch = classification + governance review + ratification.
- G4 `mapKey ⊇ ReferencePart` consistency (92≡92 via `['KeyWord']`); G6
  orphan/dead-token detector; G7 heredoc span/TagStart/TagChar parity.
- Pins stayed valid through all five F-ruling mutations (persona families
  and G4 word literals untouched; G1 counts unique word sets).

---

## 7. Verification evidence

### 7.1 Test execution (this session)

| Suite | Result |
|---|---|
| `tests/test_hitl_3_batch_m_provider_contract.py` | 8/8 — R-C pair pinned; outcome recorded: intentional canonicalisation to single internal form (`provider_config` alias→backend-name; residual map keys → instance config) |
| Targeted 10-suite batch (Batch-I ×4, Batch-K hydration, h3-inheritance, golden-ingestion, unit/ast, g5-timeout, xm2 diagnostics) | **158 passed + 14 subtests** — exact pre-session baseline; xm2 `<<bad` rejection pins intact |
| chord-sanity (post-rebuild) | 77/77 (`sanity-post-fix.log`) |
| `reconcile_grammar.py --check` | PASS — all guards green (1 informational WARN) — artifact `check-post-f1-f5.txt` |

Golden ingestion green → no golden drift; x2021 golden pins untouched; no
xm8 golden protocol triggered.

### 7.2 U1 re-run — one recorded delta (message-only)

Artifact `u1-post-m1-mutations.txt` vs ratified `u1-post-rc.txt`: **exactly
one line differs** — `heredoc_1char` remains **FAIL** (ratified-FAIL,
status unchanged) with changed error rendering: `no viable alternative near
'<' …` → `syntax error near '<unknown>' at line 3:26`. Attribution: F-4 LT
retirement changed the lexer token set / ANTLR error-recovery rendering. No
accepted-language change; rejection identical across all 40 cases;
`providers_str`/`providers_list` ratified-FAIL, `providers_map` OK,
`version_latest` AST shape unchanged. Recorded as evidence, not masked.

### 7.3 XM8 lockdown — ruled RETAIN / RE-PIN / ADVANCE EPOCH; executed

`xm8-hash-audit.py` → `xm8-hash-audit.txt`: manifest (version X.M.8,
status locked) pins **405 files — 401 matching, 4 stale, 0 missing**.
`tests/mvp/test_xm8_lockdown.py`: 3 passed + 4 subtest failures / 407
subtests passed. Stale pins are exactly the ratified M.1 mutation surfaces:

| File | Pinned | Current |
|---|---|---|
| `chord/parser/ast.py` | `0f6dafc4…` | `3a77b2f6…` |
| `chord/parser/generated/ChordLexer.py` | `48b73bd…` | `cfc9c0c6…` |
| `chord/parser/generated/ChordParser.py` | `d6db567…` | `cfb3fbf6…` |
| `chord/parser/generated/ChordVisitor.py` | `9ca12b9…` | `87f3a29e…` |

Root cause: ratified M.1 regeneration + row-12/AST changes. The manifest is
functioning guard infrastructure and is otherwise intact.

**Ruling (tech lead, 2026-09-28): XM8 RETAIN · RE-PIN · ADVANCE EPOCH.**
Retire/supersede rejected. Executed via `xm8-repin.py`: the test's
`locked_surfaces` assertion advanced first (`X.M.2` → `HITL-3-BATCH-M`,
executor-chosen epoch label, disclosed), then five hashes re-pinned — the
four above plus the consequential fifth, `tests/mvp/test_xm8_lockdown.py`
(`236f2602…` → `be279992…`; advancing the assertion stales the test's own
pin). All five pre-edit pins were asserted before mutation. The manifest
gained a `rebaseline` object (authority, epoch source/target, closure
note, five old→new pairs); `version: X.M.8` / `status: locked` and all
other locked surfaces unchanged.

**Required closure note (verbatim):**

> XM8 remains authoritative. The four stale entries are the direct result
> of ratified M.1 grammar reconciliation work. No unexpected surface drift
> was detected. The manifest was updated rather than replaced.

**Post-repin verification:** `pytest tests/mvp/test_xm8_lockdown.py -q` →
**3 passed, 411 subtests passed**; post-repin audit →
`xm8-hash-audit-post-repin.txt`: **405 pinned — 405 matching, 0 stale,
0 missing**.

### 7.4 User-run full suite (C-Q7) — PASS; closure gate satisfied

Artifact: `tests/results/HITL-3/Batch-M/testsuite-M1.json`
(user-executed, 2026-09-28, standing HITL-3 full-suite protocol):

- Discovered 1,192 test files; **17,443 executed — 17,443 passed,
  0 failed, 0 timed out, 0 errored**; 17 skipped; pass rate **100.0%**;
  246.99s.
- Reconciliation vs Batch-L baseline (session log §13.1: 17,435 passed /
  0 failed): **+8 passed** — exactly the 8 provider-contract tests added
  this tranche (`tests/test_hitl_3_batch_m_provider_contract.py`). No
  regressions, no golden drift, no pin failures. (Skip count not recorded
  in the Batch-L baseline excerpt; 17 skips observed, treated as
  pre-existing standing skips.)

Closure determination: all §9 charter closure items satisfied; C-Q7 gate
green ⇒ **M.1 CLOSED**, **M.2 AUTHORISED TO COMMENCE**.

---

## 8. Open items & requested rulings

### 8.1 XM8 lockdown disposition — RESOLVED (2026-09-28)

**Proposal (as made):** xm8 re-pin protocol at M.1 closure — refresh the
four hashes in `tests/fixtures/mvp/lockdown_manifest.json` and bump
`locked_surfaces.grammar_version`/`ebnf_version` from `X.M.2` to the
Batch M epoch, recording the re-pin in Batch M closure artefacts.
Alternative (retire/supersede the manifest as MVP-epoch artefact) was not
recommended.

**Ruling (tech lead): XM8 RETAIN · RE-PIN · ADVANCE EPOCH.** Proposal
approved as ruled; retire/supersede explicitly rejected. Executed and
verified green — execution record at §7.3, session log §13.11.

### 8.2 Recorded, no action

- U1 `heredoc_1char` message-rendering delta (§7.2) — F-4 attribution,
  evidence-recorded.
- G1 informational WARN (G4 backslash-escape literal not in EBNF) —
  pre-existing, informational only.

### 8.3 Carried forward

- **x8133 parked rider** — opportunistic resolution during Batch M;
  disposition recorded at Batch M closure (C-Q4), not M.1.
- **User full-suite run (C-Q7)** — **EXECUTED & PASSED** (§7.4);
  17,443/17,443, 100.0%. Closure gate satisfied.
- **M.2 handoff** — provider-surface rationalisation (row-12 future
  ownership), IR unification per C-Q1 (extend/amend, never duplicate),
  documentation truthing incl. stale status markers (R-3).

---

## 9. M.1 charter closure mapping

| Charter item (M.1) | Evidence |
|---|---|
| Reconcile EBNF ↔ ANTLR4 | 23-row classified table executed; G1–G7 green |
| Produce the single canonical grammar | `grammar_text` authoritative (C-7/R-4); EBNF reconciled; hashes §3 |
| Regenerate canonical parser | `rebuild_chord_parser.sh` PASS; sanity 77/77 |
| Regenerate hydration / runtime-envelope / cluster parsers | Satisfied by the unified parser stack + validation gates per C-7 ruling; cluster grammar unified within the canonical grammar per R-5 correction |
| Update grammar contract tests | Provider contract 8/8; pins recorded; xm2 diagnostics suite at baseline |
| No drift remains | `--check` PASS — all guards green; drift vectors converted to permanent guards |
| No duplicate IR or grammar entities | F-1 (extend-not-duplicate), §13.8 duplicate retirement, dead-emitter retirement |

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead) — closure approval requested.