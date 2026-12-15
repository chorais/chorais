# WS3-A-FIXTURE-COMPLETION-REPORT-01

**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS3-A, Binding and Reference Resolution
**Authorising instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-ACCEPTANCE-DISPOSITION-01 (§4, RC-WS3A-5 corrective gate)
**Executor:** Zed
**Date:** 2026-12-14
**Classification:** Fixture-completion evidence, corrective gate RC-WS3A-5

---

## 1. Purpose

This report discharges the mandatory fixture-completion condition of the WS3-A
acceptance disposition §4, correcting residual concern RC-WS3A-5. On its
acceptance, WS3-A becomes eligible for a final-completion recommendation
(Authority-reserved) and C-8a becomes eligible for conditional closure.

## 2. Fixtures delivered (§4.2, FA-01..FA-08)

All fixtures are new, additive files under `tests/fixtures/runtime/ws3a/`
(a new directory; no existing fixture was touched — FA-AC-10).

| ID | Fixture | Authored behaviour | Required coverage |
|---|---|---|---|
| FA-01 | `fa01_inputs_reference.chord` | `tool greet(value: "${inputs.query}", …)` | Composition input → tool (C8A-01/09) |
| FA-02 | `fa02_stage_output_reference.chord` | `stage Echo` produces `delayed_echo`; `stage Greet` consumes `${stages.stage_Echo.delayed_echo.output_text}` | Stage output → later stage (C8A-01) |
| FA-03 | `fa03_probe_authored_input.chord` | Authored literal `"Calum"` passed to `greet` | System Probe authored input (SP-A1 shape) |
| FA-04 | `fa04_chained_execution.chord` | `stage Name` produces `system_name`; `stage Greet` consumes `${stages.stage_Name.system_name.output_text}` | Chained tool→tool carriage (SP-A2 shape) |
| FA-05 | `fa05_typed_reference.chord` | Two `greet` calls consuming `${inputs.count}` (int) and `${inputs.user}` (dict) | Typed reference carriage (C8A-05) |
| FA-06 | `fa06_literal_preservation.chord` | Literal `"Hello $5 and {x} stays"` | Literal preservation (C8A-03) |
| FA-07 | `fa07_governance_metadata.chord` | `stage Greet @policy(strict)` + `${inputs.query}` | Governance-declared binding root (C8A-08 shape) |
| FA-08 | `fa08_error_reference.chord` | `tool greet(value: "${error.message}", …)` | Valid `error.` reference in authorised context (AD-1 error root) |

Every fixture uses currently accepted Chord syntax. No grammar, parser, AST,
EffectiveIR or production-runtime change occurs (FA-AC-08 below).

### §4.3 negative conformance

Runtime-negative scenarios are covered by executable tests in the accepted
WS3-A conformance suite (`tests/unit/test_ws3a_binding_realisation.py`), linked
by `test_fa_ac_06_runtime_negatives_have_executable_tests`:

| Negative scenario | Executable test |
|---|---|
| Unknown reference root | `test_unknown_root_fails_with_supported_vocabulary` |
| Missing reference path | `test_c8a_02_unknown_reference_fails_before_execution` |
| Prohibited binding access | `test_c8a_08_prohibited_reference_refused_by_governance` |
| Missing governance context (fail closed) | `test_gov1_08_malformed_permissions_fail_closed` |
| Reserved internal key access | `test_gov1_03_reserved_keys_not_author_accessible` |
| Reference failure before tool execution | `test_gov1_04_refusal_prevents_dependent_invocation` |

No runtime-negative scenario is marked as a parser-negative fixture: the sanity
marker vocabulary (`// @expect_parse_error`, `// @expect_ir_error`,
`// @expect_validation_error`) has no runtime-failure marker, so runtime
negatives map to executable tests per the disposition's requirement that
"Runtime-negative examples SHALL NOT be incorrectly marked as parser-negative
fixtures."

## 3. Conformance file

`tests/unit/test_ws3a_fixture_corpus_fa.py` — 14 tests + 8 subtests, covering:

- **FA-AC-01** every fixture parses (`parse_chord_file`) — pass.
- **FA-AC-02** every fixture lowers (`IRBuilder().build_file_ir`) — pass.
- **FA-AC-03** authored reference paths survive lowering as structured IR
  (`InterpolatedStringIR` → `InterpolationIR` → `ReferenceIR` under
  `scenas/<name>/stages/<id>/invocations[i]/arguments/<name>/value`);
  the FA-06 literal fixture yields no `ReferenceIR` and carries its literal
  value intact — pass.
- **FA-AC-04** `ChordSanityChecker().check_directory` discovers and passes
  exactly the 8 fixtures — pass.
- **FA-AC-05** exact file-set assertion (no intended fixture silently
  skipped) — pass.
- **FA-AC-06** the six runtime-negative executable tests exist in the WS3-A
  suite (exact `def <name>` presence assertions) — pass.
- **FA-AC-07** SP-A evidence linkage asserted against
  `test_ws3a_system_probe_sp_a.py` (SP-A1 test name, `greet`, `system_name`,
  `probe@0.1.0`) — pass.
- **FA-AC-08** pinned generated-parser digest equality against the interim
  ledger Row 4 current digest
  `9d5ba6c27bd777b5cd37cfdfe6f242fe4ec99a980692b831952bdc77d35a2c29` — pass.
  (Correction note: an earlier draft of the test asserted the digest of a
  different ledger row by mistake; the assertion now uses Row 4's actual
  recorded value.)
- **FA-AC-09 / FA-AC-10** corpus-green and no-rewrite evidence: §4 below.

Fixture-linked runtime resolution tests (FA-01..FA-08 behaviour) execute each
fixture's lowering through `DefaultStageExecutor` with the proven WS3-A
harness, asserting the resolved value, preserved type, refusal-before-execution
and explicit-absence behaviour reach the tool invoker.

## 4. Mandatory commands (§4.5)

| Command | Result |
|---|---|
| `chord-sanity-all` (invoked as `.venv/bin/python scripts/chord-sanity-all`) | **114/114** passed, 0 errors |
| §4.5 equivalence check | **114/114** — identical result |

**Equivalence disclosure:** the disposition's literal command
`scripts/chord_sanity tests` (underscore form) does not exist in the
repository. The recorded canonical invocation is
`.venv/bin/python scripts/chord-sanity tests` (hyphen form), which scans the
`tests` tree and delegates to the same `chord.tools.chord_sanity` entry point
as `scripts/chord-sanity-all`. Both invocations report **114 files scanned,
114 passed, 0 failed** — the pre-existing accepted baseline of 106 fixtures
plus the 8 new `ws3a` fixtures, with no fixture silently excluded from the
canonical sweep (FA-AC-04, FA-AC-05, FA-AC-09).

**Full regression:** `pytest tests/unit -q` → **10,307 passed, 12 skipped,
309 subtests passed, 0 failed** (accepted WS3-A baseline of 10,293 plus the 14
new fixture-corpus tests; zero failures; no existing test weakened).

## 5. FA-AC-09 / FA-AC-10 evidence

- **FA-AC-09:** both sanity invocations above are green at 114/114; the
  existing 106-fixture corpus is untouched.
- **FA-AC-10:** `git status` shows only new untracked paths for this activity
  (`tests/fixtures/runtime/ws3a/`, `tests/unit/test_ws3a_fixture_corpus_fa.py`)
  and the ledger edit; no existing fixture or pinned surface is modified.
  The interim XM8 ledger records the gate-3 validation posture (§6.3 gate
  record — fixture-completion gate 3): lockdown 12 failed / 391 subtests
  passed, identical population to gates 1–2; manifest digest verified
  unchanged (`c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`).

## 6. Disclosure: FA-07 governance carriage (RC-WS3A-2)

FA-07 demonstrates binding-root governance through the **existing canonical
`metadata["governance"]` runtime channel** (`binding_root_permissions`),
exercised by the fixture-linked test in both directions: a prohibited `inputs`
root refuses with `runtime.policy.binding_reference_prohibited` before any
invocation executes, and the default-open (absent declaration) case resolves.

Authored Chord syntax for `binding_root_permissions` does not exist — the
`@policy(strict)` stage annotation is carried as-is. The authoring contract
for binding-root permissions remains RC-WS3A-2, routed to **MVP-GOV1-01** per
the acceptance disposition §5. No new governance mechanism, syntax or
enforcement surface was created.

## 7. Residual-concern status

| Concern | Status after this report |
|---|---|
| RC-WS3A-5 | **CLOSURE-ELIGIBLE** — FA-01..FA-08 represented; FA-AC-01..10 satisfied; closure requires the Authority act reserved by the acceptance disposition §7 |
| RC-WS3A-1 (stage identity ergonomics) | OPEN, destination WS3-B (unchanged) |
| RC-WS3A-2 (binding-root permission authoring) | OPEN, destination MVP-GOV1-01 (unchanged; §6 disclosure) |
| C-8a | Implementation accepted; final closure CONDITIONAL on Authority acceptance of this report |

## 8. Scope conformance

This activity performed only what §4.6 authorises: additive `.chord` fixtures,
an additive conformance test file, interim-ledger additive rows, and this
evidence record. No production runtime change, no grammar/parser/AST/
EffectiveIR change, no pinned-surface modification, no manifest change, no
remote push.

---

**Executor recommendation:** RC-WS3A-5 corrective gate SATISFIED. WS3-A is
eligible for the final-completion recommendation reserved to the Authority
(acceptance disposition §7). WS3-B opening precondition "WS3-A fixture
completion" is now satisfied; WS3-B itself remains DRAFT FOR ISSUE and
unimplemented.

End of WS3-A-FIXTURE-COMPLETION-REPORT-01.
