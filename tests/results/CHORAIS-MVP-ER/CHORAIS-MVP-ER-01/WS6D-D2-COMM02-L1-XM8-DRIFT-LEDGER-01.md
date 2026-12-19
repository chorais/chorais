# WS6-D D2-L1 — XM8 Interim Drift Ledger (D2-L1 Entry Batch)

- **Ledger ID**: WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01
- **Phase/Milestone**: WS6-D / D2-L1 (Consolidated Grammar and Parser Regeneration)
- **Instrument**: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02 §6, §14, §15
- **Prior ledger state**: D1-1 (`chorais/runtime/stage_executor.py`, authorised D1 post-digest `7567ff5b96b091c685095d5c24d08c786eaad7f1c159b3e1be7c028390c62d0a`) and D1-2. **D1-1 remains the operative entry for `stage_executor.py`**: verified `git diff HEAD` shows ZERO delta for that member vs preservation commit `1919440` — the lockdown subfailure for it is the standing D1-1 drift (current digest exactly matches the recorded D1 post-digest), not a D2-L1 change.
- **Classification**: XM8 LOCKED — manifest UNTOUCHED. All drift entries are authorised D2-L1 modifications recorded interim here; manifest re-freeze remains a separate Authority act (COMMISSION-02 D-17: XM8 remains locked at 399 members).

## Baseline verification (at ledger recording)

| Anchor | Value | Status |
|---|---|---|
| XM8 manifest SHA-256 | `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` | UNCHANGED (pre-authorisation value exact) |
| XM8 membership | 399 (verified via `files` dict) | UNCHANGED |
| XM8 status | locked / X.M.8 | UNCHANGED |
| Working-tree manifest modification | none (`git status` clean for `tests/fixtures/mvp/lockdown_manifest.json`) | CONFIRMED |
| Rollback anchor | `1919440bd33e12280c941a03fe2dde5c38e994ea` (preservation commit, parent `6217047b1753cb224bf1e887cace9e41903f4dbe`) | LOCAL ONLY, NO PUSH |

## Drift entries — D2-L1 (7 members, all authorised by COMMISSION-02 §6)

Evidence: `tests/mvp/test_xm8_lockdown.py::TestXM8Lockdown::test_manifest_matches_frozen_hashes_and_versions` reports exactly 8 member subfailures (final full run `D2L1-full-run-final.txt`: 8 failed / 20,281 passed — every failure is one of these subfailures). Seven are D2-L1 drift; one (`chorais/runtime/stage_executor.py`) is the standing D1-1 entry (zero D2-L1 delta, verified by `git diff HEAD -- chorais/runtime/stage_executor.py` = empty).

### New D2-L1 entries

| # | Member | Frozen digest (pre-D2) | Current digest (post-D2-L1) | Authority basis |
|---|---|---|---|---|
| D2L1-1 | `chord/ir/builder.py` | `d24664f5260527adbebae7ed5c818f4eb194f40e7c898cfcc5caad8a1c901e09` | `6501f46f46a4b7525283f70ec5e196a076599dd8b71e6a332743ec8b8fb63d74` | COMMISSION-02 §6.1 (IR builder carriage for bindings, expressions, conditions, uses predicates/policies; fail-closed staged lowering) |
| D2L1-2 | `chord/ir/types.py` | `435d1825792e56b8f5b25ac45df921cc9c9b59fb4d0e016fd02709bb8fbb6d74` | `f0646c870d2fcc30eeda63d54f5991a2c34f39c3b5216c920f16215eb44081a0` | COMMISSION-02 §6.1 (typed AST/IR node types) |
| D2L1-3 | `chord/ir/validator.py` | `d5e538889707479ebd88fb713ff0e72142e729352df1b409f34dd7154ba37506` | `4b15bf125fbc34e62b3397b376771905d256ce537edb253bb8c09dd64bc6fa26` | COMMISSION-02 §6.1, §6.3 (fail-closed validation; `reference.index_leading_zero` and related negative-path codes) |
| D2L1-4 | `chord/parser/ast.py` | `408d6a907b1b0a393eb934371cc4608a872c2516a83c78d2818604480efc60f5` | `8c32aa37e02f2c16c4cc5f66084b1dd80f4032d02d890f81d58db43672848d03` | COMMISSION-02 §6.1 (AST representation for authorised constructs) |
| D2L1-5 | `chord/parser/generated/ChordLexer.py` | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` | `0d43493ad26f2b099fb6c53e4c8b8b78293fd204b1e8ec9fc9cd3758f9c62ded` | COMMISSION-02 §6.1, D-4 (authorised consolidated parser regeneration via `scripts/rebuild_chord_parser.sh`) |
| D2L1-6 | `chord/parser/generated/ChordParser.py` | `720f11771d061b3709317ccd43bcc3e00ab9fb8a6eb1c1f04beb5a1e1bbaae21` | `e6add18766ff5594db5a1aad47f4d72a25fec5505fb8676539c9a93c966cc2bf` | COMMISSION-02 §6.1, D-4 (as above) |
| D2L1-7 | `chord/parser/generated/ChordVisitor.py` | `d75fff33c7a6294f0f9a8e63da1e38f3fcbe63bcf3da5f3e127d721d9174d7dc` | `63e0300392c4863e1723848e921f549b9e3acabff1932a886246ae7891d06002` | COMMISSION-02 §6.1, D-4 (as above) |

### Standing entry (unchanged by D2-L1, restated for completeness)

| # | Member | Frozen digest (pre-D1) | Current digest (= authorised D1 post-digest) | Authority basis |
|---|---|---|---|---|
| D1-1 (operative) | `chorais/runtime/stage_executor.py` | `765b3518ce15408097451f59fc0c5fb3b372b589993574b451221ec6c33587c6` | `7567ff5b96b091c685095d5c24d08c786eaad7f1c159b3e1be7c028390c62d0a` | D1 implementation commission (WS6D-D1). Zero D2-L1 delta vs preservation commit `1919440`. |

## Non-member changes (no ledger entry required)

The following D2-L1-adjacent files are **not** XM8 manifest members and therefore require no drift entry:

- `chord/ir/raising.py` — roundtrip G-B group fix (outputs-block raising, parallel as-block carriage, invocation alias carriage). Pre-existing raising gaps verified present at clean preservation commit `1919440` (editable-finder override against `/tmp/chorais-baseline-1919440`); **not D2-L1-caused**.
- `chord/grammar/Chord.g4`, `spec/chord.ebnf`, `scripts/generate_chord_g4_from_spec.py`, `spec/grammar-guards-reserved-words.pin` — authoritative grammar surfaces (not manifest members); regeneration performed per the standing grammar-regeneration guidelines.
- `chorais/cli/main.py` (httpx import fix), `cognition/registry/resolve.py` (version equivalence `1.0 ≡ 1.0.0`), `chord/conformance/dispositions.py` (additive ExpressionIR disposition) — pre-D2 authorisation edits carried in the working tree, none of which affects cli_diagnostics dumps (verified via mirror revert).
- Documentation matrices (`docs/examples-matrix.md`, `docs/tutorials-matrix.md`, `docs/walkthrough-matrix.md`) — additive designator updates.
- Test/fixture changes and evidence artifacts — additive.

## Integrity statement

- The XM8 manifest file itself has NOT been edited: pre-authorisation SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` recomputed and exact at ledger recording; membership 399; status locked.
- All 8 lockdown subfailures are accounted for: 7 new D2-L1 entries (above) + 1 standing D1-1 entry. Every drifted member is an exact match to surfaces authorised by COMMISSION-02 §6 / D1, or already ledgered. **Zero unexplained drift.**
- Manifest re-freeze (updating frozen digests) is NOT performed and remains Authority-reserved.

---

# WS6-D D2-L2 Addendum — XM8 Interim Drift Ledger (D2-L2 Entry Batch)

- **Ledger addendum ID**: WS6D-D2-COMM02-L2-XM8-DRIFT-LEDGER-01
- **Phase/Milestone**: WS6-D / D2-L2 (Predicate-Filtered uses and Selection-Policy Carriage)
- **Instrument**: COMMISSION-02 §7, §14, §15; L1 checkpoint disposition §6 (drift reconciliation requirement)
- **Classification**: XM8 LOCKED — manifest UNTOUCHED. Re-freeze remains Authority-reserved.

## Full-run verification (D2-L2 final)

Evidence: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/D2L2-full-run.txt` — **20,338 passed, 37 skipped, 9 failed**, every failure being one member subfailure (`SUBFAILED`) of `tests/mvp/test_xm8_lockdown.py::TestXM8Lockdown::test_manifest_matches_frozen_hashes_and_versions`. Zero non-lockdown test failures. All 9 subfailures are attributed below. An independent full-manifest digest sweep confirmed **zero unexpected drift** among the remaining frozen members (390/390 non-drifted members exact).

## New / updated D2-L2 entries (3 members, all authorised by COMMISSION-02 §7)

| # | Member | Digest status pre-D2-L2 | Current digest (post-D2-L2) | Authority basis |
|---|---|---|---|---|
| D2L2-1 | `chord/ir/builder.py` | D2L1-1 post-L1 digest `6501f46f…fb63d74` (superseded) | `01fce7ea3b2000c88da71377a4ff20b8ab1aaf425b349eb086a639e2e7451a83` | COMMISSION-02 §7 (predicate/selection-policy carriage into `DependencyIR`; supersession of the L1 fail-closed lowering boundary for these two constructs only) |
| D2L2-2 | `chord/ir/types.py` | D2L1-2 post-L1 digest `f0646c87…eb44081a` (superseded) | `b8de1f3ec89c8f437d7981b1e3575415eb84f380ff552e36c6fd7ffba8c1ee42` | COMMISSION-02 §7 (`DependencyIR.predicate` / `DependencyIR.select_policy` carriage fields) |
| D2L2-3 | `chord/emitter/common.py` | frozen `97e89a4262553e5900e4b136e709815983d62e924884163d967bb6af4b73a374` (first drifted at D2-L2) | `7af9cf0a61316429d36286c1c15d846b3118a53d33f6fbb6050e3867f4f8954b` | COMMISSION-02 §7 / L2-AC01 emitter roundtrip (predicate-clause and selection-policy emission so `emit_scena` roundtrips filtered uses faithfully) |

## Unchanged entries carried forward (6 members)

- **D1-1 (standing, operative)**: `chorais/runtime/stage_executor.py` — current digest still exactly the D1 post-digest `7567ff5b…c62d0a`; zero D2-L2 delta.
- **Unchanged D2-L1 entries**: `chord/ir/validator.py` (`4b15bf12…`), `chord/parser/ast.py` (`8c32aa37…`), `chord/parser/generated/ChordLexer.py` (`0d43493a…`), `chord/parser/generated/ChordParser.py` (`e6add187…`), `chord/parser/generated/ChordVisitor.py` (`63e03003…`) — each recomputed at D2-L2 and byte-identical to their D2L1 ledger digests.

## Non-member changes at D2-L2 (no ledger entry required)

- `chorais/runtime/hydration.py`, `chorais/runtime/uses_resolution.py` (new) — **not XM8 manifest members** (verified against the 399-member manifest); hydration gains additive `resolution_evidence` carriage and filtered-uses routing.
- Test/fixture/evidence artifacts — additive.

## Integrity statement (D2-L2)

- The XM8 manifest file has NOT been edited: pre-authorisation SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` recomputed exact; membership 399; status locked.
- All 9 lockdown subfailures are accounted for: 1 standing D1-1 entry + 5 unchanged D2-L1 entries + 2 updated D2-L1 entries (D2L2-1, D2L2-2) + 1 new D2-L2 entry (D2L2-3). **Zero unexplained drift.**
- No failure has been relabelled PASS; the 9 subfailures remain visible in all subsequent regression reporting until an authorised re-freeze.

---

# WS6-D D2-L3 Addendum — XM8 Interim Drift Ledger (D2-L3 Entry Batch)

- **Ledger addendum ID**: WS6D-D2-COMM02-L3-XM8-DRIFT-LEDGER-01
- **Phase/Milestone**: WS6-D / D2-L3 (Typed Expressions and Immutable Lexical Bindings)
- **Instrument**: COMMISSION-02 §8, §14, §15; D2-L3 Acceptance Matrix 01 (§11)
- **Classification**: XM8 LOCKED — manifest UNTOUCHED. Re-freeze remains Authority-reserved.

## Full-run verification (D2-L3 final)

Evidence: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/D2L3-full-run.txt` — **20,409 passed, 37 skipped, 12 failed**, every failure being a member subfailure (`SUBFAILED`) of `tests/mvp/test_xm8_lockdown.py::TestXM8Lockdown::test_manifest_matches_frozen_hashes_and_versions`. Zero non-lockdown test failures. All 12 subfailures are attributed below.

## New / updated D2-L3 entries (7 members, all authorised by COMMISSION-02 §8)

| # | Member | Digest status pre-D2-L3 | Current digest (post-D2-L3) | Authority basis |
|---|---|---|---|---|
| D2L3-1 | `chord/ir/builder.py` | D2L2-1 post-L2 digest `01fce7ea…451a83` (superseded) | `721850ffcc654252680be64578cd567671691313d215bb43af031c7ced81be56` | COMMISSION-02 §8 (let lowering via `_build_stage_binding_decls`; fail-closed static contract) |
| D2L3-2 | `chord/ir/types.py` | D2L2-2 post-L2 digest `b8de1f3e…1ee42` (superseded) | `005a5dca3ecf005702e778ee6c358a79e024ee64dde992509c4e5147d0b57a7f` | COMMISSION-02 §8 (`StageIR.binding_decls` + `BindingDeclIR` carriage fields) |
| D2L3-3 | `chord/ir/validator.py` | D2L1-3 post-L1 digest `4b15bf12…6fa26` (superseded) | `6fa9aa56b6fdf968b3d80d9bd574445a7eb3567f46ed9ebcab23e72cb6b55fe7` | COMMISSION-02 §8 (`_validate_stage_binding_decls` mirror semantics) |
| D2L3-4 | `chorais/runtime/stage_executor.py` | D1-1 post-D1 digest `7567ff5b…c62d0a` (superseded by the D2-L3 binding-events splice) | `25e475ffaea370ae54d6bd60e5d75219089ce5d52a5e0869f3ea73d8618d38de` | COMMISSION-02 §8 (binding_resolved/binding_refused evidence events now propagate on the stage SUCCESS path; required by F-L3-45..47; M7 exempt-surfaces test re-anchored with interim attribution comment) |
| D2L3-5 | `chorais/scena/ast.py` | frozen (first drifted at D2-L3) | `457b84f9c4a30f4fd92295432c8960fc51ab1f196d8bdd390c602869a89c9475` | COMMISSION-02 §8 (add-only runtime-consumed `binding_decls` stage-config carriage; binding-free stages keep exact prior config shape) |
| D2L3-6 | `chord/ir/effective_builder.py` | frozen (first drifted at D2-L3) | `c0382c9e0af1b1429aba3436091f8f2cc5fabe270bfda21dc3fbc1c10c5c147b` | COMMISSION-02 §8 (effective-stage deep-copy carriage of `binding_decls` in (source_order, name) order) |
| D2L3-7 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | frozen (first drifted at D2-L3) | `5601ac4de81dbbe221bf220c39bff2a8ead77551e3b32c8915e0984a60a16391` | COMMISSION-02 §8 consequence: additive `binding_decls` in the canonical effective-IR dict moves `effective_ir.fingerprint` `bf5ae096…` → `3d4c176b…`; attribution PROVEN by digest inversion (stripping ONLY binding_decls reproduces the pinned fingerprint exactly); single-line content update, manifest NOT modified |

## Unchanged entries carried forward (5 members)

- **Unchanged D2-L1 entries**: `chord/parser/ast.py` (`8c32aa37…`), `chord/parser/generated/ChordLexer.py` (`0d43493a…`), `chord/parser/generated/ChordParser.py` (`e6add187…`), `chord/parser/generated/ChordVisitor.py` (`63e03003…`) — recomputed at D2-L3, byte-identical to ledger digests.
- **Unchanged D2-L2 entry**: `chord/emitter/common.py` (`7af9cf0a…`) — recomputed at D2-L3, byte-identical.

## Non-member changes at D2-L3 (no ledger entry required)

- `chorais/runtime/expression_evaluator.py` (new file) — **not an XM8 manifest member**; typed scalar expression evaluator + `evaluate_binding_declaration` (single WS-3 resolver chain reuse).
- `chord/conformance/dispositions.py` — not a manifest member; additive WS-1 register entry `stage_ir.binding_decls` (mirror of the `member_resolution_table` precedent; conformance suite 129 passed).
- `tests/ecos_hello/expected/lowered_scena.yaml` + EH-05/EH-06 records — additive `binding_decls` serialization; regenerated pinned artifact (EH-06 digest unchanged, suite 7/7 green).
- `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` — diagnostic fingerprint pins moved `f89c1746…` → `7e71aea0…` (ir) and `ac9e1534…` → `dda8e22a…` (effective-ir); attribution PROVEN by digest inversion (stripping ONLY binding_decls reproduces the previous pins exactly).
- `tests/unit/test_ws6c_m7_fix_native_format_correction.py` — exempt-surfaces baseline re-anchor with interim drift attribution (stage_executor.py D2-L3 splice).
- `tests/unit/test_ws6d_d2l1_grammar.py`, `tests/unit/test_ws6d_d2l3_expressions.py` (new), probe scripts (deleted post-evidence), evidence artifacts — additive/test-only.

## Integrity statement (D2-L3)

- The XM8 manifest file has NOT been edited: pre-authorisation SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` recomputed exact at ledger recording; membership 399; status locked.
- All 12 lockdown subfailures are accounted for: 5 unchanged carried-forward entries + 2 updated (D2L3-1, D2L3-2 superseding D2L2 digests; D2L3-3 superseding D2L1-3) + 1 superseded standing entry (D2L3-4 superseding the D1-1 stage_executor digest) + 3 new members (D2L3-5, D2L3-6, D2L3-7). **Zero unexplained drift.**
- No failure has been relabelled PASS; the 12 subfailures remain visible in all subsequent regression reporting until an authorised re-freeze.

---

# WS6-D D2-L4 Addendum — XM8 Interim Drift Ledger (D2-L4 Entry Batch)

- **Ledger addendum ID**: WS6D-D2-COMM02-L4-XM8-DRIFT-LEDGER-01
- **Phase/Milestone**: WS6-D / D2-L4 (Deterministic Conditional Execution)
- **Instrument**: COMMISSION-02 §§9–11, §14, §15
- **Classification**: XM8 LOCKED — manifest UNTOUCHED. Re-freeze remains Authority-reserved.

## Full-run verification (D2-L4 final)

Evidence: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/D2L4-full-run.txt` — **20,441 passed, 37 skipped, 13 failed**, every failure being a member subfailure (`SUBFAILED`) of `tests/mvp/test_xm8_lockdown.py::TestXM8Lockdown::test_manifest_matches_frozen_hashes_and_versions`. Zero non-lockdown test failures. All 13 subfailures are attributed below.

Intermediate remediation (failure-corpus approach, targeted re-runs only): the first D2-L4 full run recorded 16 failed (3 real + 13 subfailures). The 3 real failures were the accepted fingerprint-re-anchoring class, each remediated and re-run in isolation:

- `tests/ecos_hello/test_ecos_hello_consumer.py::test_eh06_deterministic_replay` — pinned `tests/ecos_hello/expected/lowered_scena.yaml` regenerated; unified diff against the prior pin verified purely additive (one `if_statements: []` per stage, zero removals/modifications); replay digest unmoved. Test PASS.
- `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py::test_snapshot_scena_ir_and_effective_ir_dumps_are_stable` — ir pin `7e71aea0…183ee` → `946b8a40…e570c`; effective-ir pin `dda8e22a…bd4c5` → `e397671b…6a78b`; scena pin UNCHANGED (`d40faff6…`). Attribution PROVEN by digest inversion: stripping ONLY `if_statements` from the pytest-context payloads reproduces both previous pins exactly. Module 5/5 PASS.
- `tests/mvp/test_xm7_full_system_validation.py::TestXM7GoldenFixtures::test_mvp_golden_fingerprints_match` — `effective_ir.fingerprint` `3d4c176b…61bdc` → `accc54eb…95c61f`; all other projection fingerprints UNCHANGED. Attribution PROVEN by digest inversion: stripping ONLY `if_statements` from the effective-IR payload reproduces the previous fingerprint exactly. Test PASS.

## New / updated D2-L4 entries (8 members, all authorised by COMMISSION-02 §§9–11)

| # | Member | Digest status pre-D2-L4 | Current digest (post-D2-L4) | Authority basis |
|---|---|---|---|---|
| D2L4-1 | `chorais/runtime/runtime_classes.py` | frozen (first drifted at D2-L4) | `a18713dec7e1ed623dabfe6fd31e0b3d8b0e0007dce656d958d2e6f663f2ec63` | COMMISSION-02 §9 (deep-tuple `_freeze_value` for frozen branch payloads; D2-L4 comment) |
| D2L4-2 | `chorais/runtime/stage_executor.py` | D2L3-4 post-L3 digest `25e475ff…d38de` (superseded) | `2d4385db99c81c095ce2a8668bfa19173f263f399699722317fb6786a8265477` | COMMISSION-02 §9 (tuple-return `_evaluate_stage_bindings`; `_evaluate_stage_conditionals`; `_walk_conditional_statement` with Boolean-only gate and condition evidence events; branch child scopes; strict all-branch EBC-1A scan `_scan_conditional_branch_invocation_kinds`; M7 exempt-surfaces test re-anchored with written D2-L4 attribution) |
| D2L4-3 | `chorais/scena/ast.py` | D2L3-5 post-L3 digest `457b84f9…c9475` (superseded) | `47fe7b6c3845897ac97ae0012fe07e76b87e8aa6a9bc3f6ab1b9d531dd00cf8c` | COMMISSION-02 §9 (`if_statements` stage-config carriage + `_conditional_statement_payload` materialisation; branch targets added to `tool_ids`) |
| D2L4-4 | `chord/ir/builder.py` | D2L3-1 post-L3 digest `721850ff…81be56` (superseded) | `64f965e074d4cfacdc4ea3770084b3904da0835a85141bb2abc198939eace7e9` | COMMISSION-02 §9 (ConditionalIR lowering from `if_statements`; fail-closed readiness boundary) |
| D2L4-5 | `chord/ir/types.py` | D2L3-2 post-L3 digest `005a5dca…b57a7f` (superseded) | `21d153daaf07393eafbbf2750563ce28f9ddc3738a5458e35ba36c31a5a1b887` | COMMISSION-02 §9 (`ConditionalIR` carriage type) |
| D2L4-6 | `chord/ir/validator.py` | D2L3-3 post-L3 digest `6fa9aa56…6b55fe7` (superseded) | `937e9a69c1eaf4b711bd0da8b02ef3e4d75ea80060281e093778c9edb9589f88` | COMMISSION-02 §9 (conditional validation; branch tool_ids/rows consistency) |
| D2L4-7 | `chord/ir/effective_builder.py` | D2L3-6 post-L3 digest `c0382c9e…5c147b` (superseded) | `6caa0aebc7e6c5d929f9957027ff89f92880fcedd2c8e80b7729a6552d7d947a` | COMMISSION-02 §9 (effective-stage conditional carriage) |
| D2L4-8 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | D2L3-7 post-L3 digest `5601ac4d…a16391` (superseded) | `81af2b5eb30538e620d50523bfa51ca4eb4e5cf27187d2d64e59bacc2998578c` | COMMISSION-02 §9 consequence: additive `if_statements` in the canonical effective-IR dict moves `effective_ir.fingerprint` `3d4c176b…` → `accc54eb…`; attribution PROVEN by digest inversion (stripping ONLY if_statements reproduces the pinned fingerprint exactly); single-line content update, manifest NOT modified |

## Unchanged entries carried forward (5 members)

- **Unchanged D2-L1 entries**: `chord/parser/ast.py` (`8c32aa37…`), `chord/parser/generated/ChordLexer.py` (`0d43493a…`), `chord/parser/generated/ChordParser.py` (`e6add187…`), `chord/parser/generated/ChordVisitor.py` (`63e03003…`) — recomputed at D2-L4, byte-identical to ledger digests.
- **Unchanged D2-L2 entry**: `chord/emitter/common.py` (`7af9cf0a…`) — recomputed at D2-L4, byte-identical.

## Non-member changes at D2-L4 (no ledger entry required)

- `tests/unit/test_ws6d_d2l4_conditionals.py` (new, 37 tests) — additive F-C01..F-C32 + L4-AC01..AC14 fixture suite; not a manifest member.
- `tests/unit/test_ws6d_d2l1_grammar.py` — rewritten `test_if_else_carriages_at_l4` (supersession attribution written in-file) and updated `test_successful_parse_is_not_execution_authorisation`; test-only.
- `tests/unit/test_ws6c_m7_fix_native_format_correction.py` — exempt-surfaces baseline re-anchor: stage_executor digest `25e475ff…` → `2d4385db99c81c095ce2a8668bfa19173f263f399699722317fb6786a8265477` with written D2-L4 attribution; digest-inversion proof available via `git diff 820f2b5f -- chorais/runtime/stage_executor.py` (changes confined to additive conditional pre-pass code).
- `tests/ecos_hello/expected/lowered_scena.yaml` — regenerated pin; diff purely additive `if_statements: []` per stage.
- `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` — ir/effective-ir diagnostic pins moved with digest-inversion proof (see remediation record above).
- Evidence artifacts under `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` — additive.

## Integrity statement (D2-L4)

- The XM8 manifest file has NOT been edited: pre-authorisation SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` recomputed exact at ledger recording; membership 399 (`files` map); status locked.
- All 13 lockdown subfailures are accounted for: 5 unchanged carried-forward entries + 7 superseded D2-L3/D2-L2 digests (D2L4-2..D2L4-8) + 1 new member (D2L4-1). **Zero unexplained drift.**
- No failure has been relabelled PASS; the 13 subfailures remain visible in all subsequent regression reporting until an authorised re-freeze.
- Collection-surface verification: `pytest tests/ --co -q` collects 20,477 tests at the D2-L4 working tree vs 20,439 at the L3 checkpoint commit (`820f2b5f`, verified in a temporary worktree) — +38 additive (37 new D2-L4 fixture tests + 1); zero tests removed.

## D2-L5 addendum (literal ordinal indexing and D2 integration)

**Zero new drift entries.** D2-L5 made no product-source modification: the
milestone's literal bracket-indexing contract was verified as delivered by
construction across the D2-L1 grammar regeneration, the D2-L3 typed-expression
evaluator, the D2-L4 conditional executor and the standing WS6-C
`_lookup_path` sequence indexing (`WS6C_SEQUENCE_INDEX_RE`).

Verification performed at D2-L5:

- XM8 manifest recomputed: SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` (exact), membership 399, status locked, file untouched.
- Working tree contains zero modifications to tracked files (`git status`); the only change is the new untracked fixture file `tests/unit/test_ws6d_d2l5_indexing.py` (non-member). All 13 drifted member digests are therefore byte-identical to the D2-L4 ledger values; spot-checked `D2L4-1` (`a18713de…`) and `D2L4-2` (`2d4385db…`) full digests — exact matches.
- Final D2 full unit regression (`D2L5-full-run-final.txt`): 13 failed, 20,469 passed, 37 skipped, 1,630 subtests passed. The 13 failures are exactly the 13 previously attributed XM8 lockdown subfailures (1 × D2L4-1, 7 × superseded D2-L3/L2 digests, 5 × unchanged carried-forward). **Zero unexplained drift; zero new failures.**

Non-member changes at D2-L5 (no ledger entry required):

- `tests/unit/test_ws6d_d2l5_indexing.py` (new, 28 tests + 6 subtests) — additive F-L5-01..F-L5-28 fixture suite evidencing L5-AC01..AC10; not a manifest member.
- Evidence artifacts under `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` — additive.

## Integrity statement (D2-L5, final D2)

- The XM8 manifest file has NOT been edited at any point during COMMISSION-02: SHA-256 and membership verified exact at Stage 0, D2-L1, D2-L2, D2-L3, D2-L4 and D2-L5.
- All 13 lockdown subfailures remain accounted for by the ledger entries above. **Zero unexplained drift across the whole commission.**
- No failure has been relabelled PASS; the 13 subfailures remain recorded failures pending the Authority-reserved (D7) re-freeze disposition.

## L5 ALIGNMENT ADDENDUM — CHECKLIST-01 (2026-12-18)

- CHECKLIST-01 (AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-L5-ORDINAL-INDEXING-IMPLEMENTATION-AND-ACCEPTANCE-CHECKLIST-01) recorded verbatim; fixture suite realigned to its F-L5-01..F-L5-32 numbering.
- **Zero new drift entries.** The alignment made ZERO product-source changes (test file + additive records only). XM8 manifest recomputed post-alignment: SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, membership 399, LOCKED, unchanged.
- Targeted regression only (Authority override for this commission): 458 passed, 0 failed across D2-L1..L5, WS6D-D1, WS6C (alias, R28, EMR replay, governed agreement, member-resolution, M7 native-format) and chord-sanity suites.
- New-file inventory recommendation recorded (addendum §8): `chorais/runtime/expression_evaluator.py` and `chorais/runtime/uses_resolution.py` PROPOSED for XM8 membership at the D7 re-freeze assessment. No membership actioned.
- The 13 attributed subfailures remain recorded failures; zero unexplained drift stands.

## D3 ADDENDUM — WS6-D D3 CANDIDATE SELECTION PROCESS (2026-12-18)

**Zero new drift entries.** D3 modified two non-member product surfaces
(`chorais/runtime/uses_resolution.py` — D3 CSP wiring in the existing single
WS-3 resolver; NEW `chorais/runtime/candidate_selection.py` — the pure CSP
core) and two non-member test suites. Both product surfaces were already
recorded as D7 certified-surface candidates (`uses_resolution.py` at final
D2; `candidate_selection.py` hereby added). No XM8 member was touched.

Verification performed at D3 close:

- XM8 manifest recomputed: SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` (exact), membership 399, status locked, file untouched — verified at BOTH D3 open (IMP04) and D3 close.
- Targeted regression (commission §14 population): 887 passed / 13 failed / 446 subtests. The 13 failures re-verified 1:1 against the drifted members recorded above (`D2L4-1` `runtime_classes.py` `a18713de…`; `stage_executor.py` `2d4385db…`; `scena/ast.py`; `emitter/common.py`; `ir/builder.py`; `ir/effective_builder.py` `6caa0aec…`; `ir/types.py`; `ir/validator.py`; `parser/ast.py`; generated Lexer/Parser/Visitor; `golden_artifact_fingerprints.json`) — no new member drifted, no attributed member reconciled. **Zero unexplained drift.**
- Protected-surface digest verification: `cognition/consensus/engine.py` `e0ce4ec9…` equals the ledger pre-D1 starting value (CCE engine UNTOUCHED by D3); no stop-condition surface modified.
- The 13 attributed lockdown subfailures remain recorded FAILURES pending the Authority-reserved (D7) re-freeze disposition; no failure relabelled PASS; no manifest modification performed.

D7 certified-surface candidates after D3 (no membership actioned):
`chorais/runtime/expression_evaluator.py`, `chorais/runtime/uses_resolution.py`,
`chorais/runtime/candidate_selection.py`.

## D4A ADDENDUM — WS6-D D4a WEIGHTED AGREEMENT AND GOVERNED VETO (2026-12-19)

**One superseded digest entry.** D4a modified the pinned member
`chorais/runtime/stage_executor.py` under the authorised Instrument 2 commission
(AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4A-WEIGHTED-AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-COMMISSION-01).

| Entry | Member | Prior recorded digest | Working-tree digest at D4a close | Attribution |
| --- | --- | --- | --- | --- |
| D4A-1 | `chorais/runtime/stage_executor.py` | `2d4385db99c81c095ce2a8668bfa19173f263f399699722317fb6786a8265477` (D2L4-2 post-L4 value, superseded) | `5a4258ba083de6b157cba100aa09b8bb70b3463a7e0cdfe1300264b1219be2e2` | Instrument 2 §§3–7: additive validator `_ws6d_validate_weighted_agreement`, evaluator `_ws6d_evaluate_weighted_agreement`, weighted gate site, weighted agreement evidence in `_ws6d_collective_outcome`; D1-era `collective_decision_not_active` gate amended so `equal_voice` mode is activated under D4a while `cce_only`/`both` remain fail-closed (D4b). Existing Equal-Voice procedure path untouched; digest-inversion proof via `git diff 5bf7a203 -- chorais/runtime/stage_executor.py` (changes confined to additive weighted-agreement code and the equal_voice activation). |

Verification performed at D4a close:

- XM8 manifest recomputed: SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` (exact), membership 399, status locked, file untouched (verified at D4a open IMP03 and D4a close).
- Targeted regression (Instrument 2 §12 population): D4a suite 29 passed + 4 subtests; nine-suite WS6-B/C/D batch 317 passed; dispatch baselines 72 passed + 4 subtests; XM8 lockdown 13 failed / 3 passed / 392 subtests — the 13 re-verified 1:1 against the ledger-attributed members above (with `stage_executor.py` now held at the D4A-1 superseded digest `5a4258ba…`). **Zero new failures; zero unexplained drift.**
- Protected-surface digest verification: `cognition/consensus/engine.py` `e0ce4ec9…` equals the ledger pre-D1 starting value (CCE engine UNTOUCHED and UNWIRED by D4a); no stop-condition surface modified. Grammar, generated parser, Registry, WS-4 coordinator and journal schema unmodified.
- The 13 attributed lockdown subfailures remain recorded FAILURES pending the Authority-reserved (D7) re-freeze disposition; no failure relabelled PASS; no manifest modification performed.

No new XM8 membership is actioned by D4a. The D7 candidate list is unchanged from D3:
`chorais/runtime/expression_evaluator.py`, `chorais/runtime/uses_resolution.py`,
`chorais/runtime/candidate_selection.py`.

## D4B ADDENDUM — WS6-D D4b CCE INTEGRATION AND THREE-MODE COLLECTIVE DECISIONS (2026-12-19)

**Two superseded-digest entries (one XM8 member, one non-member), one new non-member
implementation surface.** D4b executed under the authorised commission
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4B-CCE-INTEGRATION-AND-THREE-MODE-ACCEPTANCE-COMMISSION-01
(recorded verbatim at
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4B-CCE-INTEGRATION-AND-THREE-MODE-ACCEPTANCE-COMMISSION-01.md`).

| Entry | Member | Prior recorded digest | Working-tree digest at D4b close | Attribution |
| --- | --- | --- | --- | --- |
| D4B-1 | `chorais/runtime/stage_executor.py` (XM8 member, PINNED-AND-DRIFTED) | `5a4258ba083de6b157cba100aa09b8bb70b3463a7e0cdfe1300264b1219be2e2` (D4A-1 value, superseded) | `c8885e13832a18597dfe09e9251f59779475b58b15414ff33352a024b1b187cd` | Commission §§3–9: the D1-era interim `collective_decision_not_active` gate is RETIRED for the two authorised modes and replaced by three-mode dispatch (`cce_only`/`equal_voice`/`both`); additive evaluator `_ws6d_evaluate_cce_mode` (~L5319), CCE-mode collective-outcome constructor `_ws6d_collective_outcome_cce` (~L5765), fail-closed ranking-policy authorisation `WS6D_CCE_RANKING_POLICIES = {"highest_rank_to_typed_decision"}` (~L227) enforced BEFORE engine invocation, pre-dispatch CCE contract validation (~L3869), cce/both dispatch site (~L6652), DECIDED cce/both publication (~L7102), and EMR collective-outcome journalling on ALL decision paths under identity `(execution_id, stage_id, decision_mode)` via `_emr_journal_collective_outcome` (~L1615). Existing Equal-Voice procedure path and legacy mode-absent clusters untouched; engine invocation is adapter-only. Digest-inversion proof via `git diff a9391ba3 -- chorais/runtime/stage_executor.py` (changes confined to additive three-mode code and the gate retirement). |
| D4B-2 | `chorais/runtime/cce_adapter.py` (NEW — NOT an XM8 member) | n/a (file did not exist) | `17bb0f12453bb4f78804ea7c039ab04b479041223bd172f71ea9c3e888dcdae3` | Commission §4.2: narrowly scoped bounded adapter within the approved runtime integration boundary. `build_cce_candidates` (identity-preserving candidate construction by `(participant_key, output_index)`), `invoke_cce` (lazy engine import; `AdapterContractError` on contract violation; zero engine modification), `detect_top_group`, `reproduce_ranking` (deterministic stable sort `(-effective_score, dissent, persona_id)` — the engine's incidental ordering never becomes an unapproved tie-break), `project_decision`, `typed_compare` (`equal` / `value_mismatch` / `type_incompatible`; 1 ≠ 1.0, bool ≠ int). Candidate for D7 certified-surface membership. |
| D4B-3 | `chorais/runtime/accepted_output_journal.py` (NOT an XM8 member) | `d3f6394adc89530bc991815216a1a3ccbedd5a546a38c7d0a40c451a84bdebe2` (= pre-D1 baseline value, unchanged through D4a) | `f20b64a2ca4a63b0a76db991021a42cecbebc1553faf0491f261915a81841baa` | Commission §§9/15 (D4B-D11): additive `CollectiveOutcomeRecord` dataclass (`record_version=1`, integrity field `outcome_digest`, `decision_mode` carriage, `round_provenance`), lookup/record helpers with idempotent identical re-record and loud `JournalConflictError` on digest change. Existing `AcceptedOutputRecord` shapes and legacy record-version semantics untouched. Candidate for D7 certified-surface membership. |

Verification performed at D4b close:

- XM8 manifest recomputed: SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` (exact), membership 399, status locked, file untouched (verified at D4b open IMP03/IMP05 and at close).
- Targeted regression (commission §14 population): D4b suite 36 passed; thirteen-suite WS6-B/C/D/WS5A batch 364 passed + 8 subtests; D2 L1–L5 + D3 CSP batch 277 passed + 10 subtests; WS-3 binding/replay batch 249 passed + 46 subtests; XM8 lockdown 13 failed / 3 passed / 392 subtests — the 13 re-verified 1:1 against the ledger-attributed members above (with `stage_executor.py` now held at the D4B-1 superseded digest `c8885e13…`). One M7-exempt-surface static test fails on a stale post-M7 digest pin for `stage_executor.py` (`test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_exempt_surfaces_byte_identical_to_post_m7_baseline`) — attributed to D4B-1 as an expected stale-pin consequence of the authorised supersession, not a product regression. **Zero new non-lockdown failures; zero unexplained drift.**
- Protected-surface digest verification: `cognition/consensus/engine.py` `e0ce4ec9…` equals the ledger pre-D1 starting value (CCE engine BYTE-IDENTICAL and behaviourally unchanged; D4B/AC01, asserted by an executable digest pin in the D4b suite); grammar and generated parser, Registry, WS-4 coordinator and `parallel_coordinator.py` unmodified. No stop-condition surface modified.
- The 13 attributed lockdown subfailures remain recorded FAILURES pending the Authority-reserved (D7) re-freeze disposition; no failure relabelled PASS; no manifest modification performed.

No new XM8 membership is actioned by D4b. The D7 candidate list grows to five:
`chorais/runtime/expression_evaluator.py`, `chorais/runtime/uses_resolution.py`,
`chorais/runtime/candidate_selection.py`, `chorais/runtime/cce_adapter.py`,
`chorais/runtime/accepted_output_journal.py`.

## D5 ADDENDUM — WS6-D D5 MULTI-ROUND DELIBERATION, CHAIRMAN PROCEDURE AND APPOINTED ARBITER (2026-12-19)

**One superseded-digest entry (the same XM8 member carried since D4A-1); no new
implementation surfaces; no membership change.** D5 executed under the adopted plan
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D5-MULTIROUND-DELIBERATION-IMPLEMENTATION-PLAN-AND-ACCEPTANCE-01
(recorded verbatim at
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D5-MULTIROUND-DELIBERATION-IMPLEMENTATION-PLAN-AND-ACCEPTANCE-01.md`).

| Entry | Member | Prior recorded digest | Working-tree digest at D5 close | Attribution |
| --- | --- | --- | --- | --- |
| D5-1 | `chorais/runtime/stage_executor.py` (XM8 member, PINNED-AND-DRIFTED) | `c8885e13832a18597dfe09e9251f59779475b58b15414ff33352a024b1b187cd` (D4B-1 value, superseded) | `bb13090fc6ca38c4b7bbc1e240a56ef211243361ef495ff4e91a004bf89309b9` | Plan §§3–9 (D5-I1..I4): additive bounded multi-round deliberation over the accepted D4b three-mode foundation. Closed institutional permission vocabularies `WS6D_CHAIRMAN_PERMISSIONS = {"manage_rounds"}` (~L238) and `WS6D_ARBITER_PERMISSIONS` (~L239) with the conflict-class → permission map `WS6D_DELIBERATION_ARBITER_PERMISSION_BY_CLASS` (~L251) and appointment-key guard `WS6D_INSTITUTIONAL_APPOINTMENT_KEYS` (~L242); pre-dispatch institutional validation inside `_ws6d_validate_collective_decision` (~L4148 — dual-form Chairman/Arbiter appointments, closed permission vocabulary, duplicate/unknown/missing-permission and unresolvable-alias failure BEFORE any dispatch) plus `_ws6d_validate_authority_permissions` (~L4685); deliberation contract/evidence/round-provenance helpers `_ws6d_deliberation_contract`/`_ws6d_deliberation_evidence`/`_ws6d_deliberation_round_provenance` (~L1641–1714); round-steppable executor `_ws6d_deliberation_step` (~L1773) wrapping the accepted single-evaluation pathway — the wrap is re-indentation only (zero removed `def`/contract lines in the diff) and preserves round-0 byte-identity (`__tool_call_count__` seed `index + 1` and journal invocation seed `index + 1 + round*len(persona_rows)` degenerating to the accepted D4b value at round 0); appointed-Arbiter adjudication with governance admission, closed-class authorisation, typed adjudicated value and recorded rationale (`_ws6d_arbiter_adjudicated_value` ~L1715); terminal classifications CEILING_EXCEEDED (authored round ceiling, zero-based round indices), AUTHORITY_UNAVAILABLE (missing/refused Arbiter, no implicit substitute) and ESCALATED (`escalation` strategy) as valid completed collective outcomes; per-round EMR provenance and journal carriage. Existing D4b three-mode dispatch, D4a weighted agreement/governed veto and legacy mode-absent clusters unchanged (DS-16 byte-compatible). Digest-inversion proof via `git diff b189cc1f -- chorais/runtime/stage_executor.py` (changes confined to additive deliberation code and the re-indented single-evaluation wrap). |

Non-member surfaces touched at D5 (no ledger entry required): the D5 acceptance suite
`tests/unit/test_ws6d_d5_multiround_deliberation.py` (NEW, 35 tests) and the additive
governance records (this addendum, the D5 report, session log, Working State).
`chorais/runtime/cce_adapter.py` re-verified at its D4B-2 value `17bb0f12…` and
`chorais/runtime/accepted_output_journal.py` at its D4B-3 value `f20b64a2…` — both
UNCHANGED at D5.

Verification performed at D5 close:

- XM8 manifest recomputed: SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` (exact), membership 399, status locked, file untouched (verified at D5 open RISK03/RISK06 and at close DS-18).
- Targeted regression (plan §16 population): D5 suite 35 passed; thirteen-suite WS6-B/C/D/WS5A batch 399 passed + 8 subtests (incl. the D5 suite); D2 L1–L5 + D3 CSP batch 277 passed + 10 subtests; WS-3 binding/replay batch 249 passed + 46 subtests; EMR replay-reuse 17 passed; XM8 lockdown 13 failed / 3 passed / 392 subtests — the 13 re-verified 1:1 against the ledger-attributed members (with `stage_executor.py` now held at the D5-1 superseded digest `bb13090f…`). The single M7-exempt stale-digest failure (`test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_exempt_surfaces_byte_identical_to_post_m7_baseline`) carries forward attributed to the same member's supersession chain (D4B-1 → D5-1), not a product regression. **Zero new non-lockdown failures; zero unexplained drift.**
- Protected-surface digest verification: `cognition/consensus/engine.py` `e0ce4ec9…` BYTE-IDENTICAL (D5-17 executable pin); grammar and generated parser, Registry, WS-4 coordinator and `parallel_coordinator.py` unmodified. No stop-condition surface modified; rollback anchor `5fd43c4d` verified intact at open (RISK14).
- The 13 attributed lockdown subfailures remain recorded FAILURES pending the Authority-reserved (D7) re-freeze disposition; no failure relabelled PASS; no manifest modification performed.

No new XM8 membership is actioned by D5. The D7 candidate list is unchanged at five:
`chorais/runtime/expression_evaluator.py`, `chorais/runtime/uses_resolution.py`,
`chorais/runtime/candidate_selection.py`, `chorais/runtime/cce_adapter.py`,
`chorais/runtime/accepted_output_journal.py`.

## D6 ADDENDUM — WS6-D D6 INSTITUTIONAL PROVENANCE, SOURCE-OF-ORIGIN CHAINS AND COLLECTIVE REPLAY-HARNESS INTEGRATION (2026-12-19)

**One superseded-digest entry carried since D4A-1, TWO NEWLY DRIFTED XM8 MEMBERS
(`replay_contract.py`, `replay_harness.py` — both manifest-conformant through D5,
both modified by the mandatory D6-09 replay-harness integration), one NEW
non-member implementation surface, and one non-member supersession.** D6 executed
under the plan
AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D6-INSTITUTIONAL-PROVENANCE-AND-REPLAY-IMPLEMENTATION-PLAN-01
(recorded verbatim at
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D6-INSTITUTIONAL-PROVENANCE-AND-REPLAY-IMPLEMENTATION-PLAN-01.md`).

| Entry | Member | Prior recorded digest | Working-tree digest at D6 close | Attribution |
| --- | --- | --- | --- | --- |
| D6-1 | `chorais/runtime/stage_executor.py` (XM8 member, PINNED-AND-DRIFTED) | `bb13090fc6ca38c4b7bbc1e240a56ef211243361ef495ff4e91a004bf89309b9` (D5-1 value, superseded) | `a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65` | Plan §3.1/§8/D6-I2: provenance carriage at the collective journalling boundary only. `_emr_journal_collective_outcome` (~L2062) gains keyword `provenance`/`stage_events`; when stage-cluster provenance is carried it builds the institutional source-of-origin chain via `build_institutional_provenance_chain`/`chain_digest` (from the NEW D6-4 surface) and journalls it additively on the `CollectiveOutcomeRecord` with its canonical-JSON integrity digest. The chain lives ONLY in the journalled record: the published `ws6d-collective-outcome` payload is unchanged (byte-identical calling-Scena compatibility, D6-16). Four collective-publication call sites (~L7510, ~L7681, ~L8034, ~L8059) pass `provenance=provenance, stage_events=merged_events`; no decision logic, evaluation, weighting, deliberation or institutional-authority code touched. Digest-inversion proof via `git diff 24241391 -- chorais/runtime/stage_executor.py` (48 lines added, 4 removed — provenance carriage and docstring only). |
| D6-2 | `chorais/runtime/replay_contract.py` (XM8 member, PINNED-AND-DRIFTED — NEWLY DRIFTED at D6) | `6ae005a01321a6a42b212925323b72e3db009db979a398f3c9690bb1118c7c9e` (manifest pin, conformant through D5) | `7dfacc7d9b260a4a15e814542d8b1f9981fbe5bd142e8d49a51f6b45deb5ba17` | Plan §9.1/D6-I3 (mandatory D6-09): additive frozen dataclass `CollectiveOutcomeSelection` (stage_id, decision_mode, optional `expected_round_count` replay assertion) and additive optional `collective_outcome_selection` field on `AcceptedOutputCarriage`; `selection` becomes OPTIONAL with an explicit `__post_init__` guard requiring AT LEAST ONE of the two selections (fail-explicit, no silent reinterpretation). Every existing `AcceptedOutputCarriage(selection=...)` construction remains valid; existing replay-selection semantics unchanged. Digest-inversion proof via `git diff 24241391 -- chorais/runtime/replay_contract.py` (39 lines added, 5 changed). |
| D6-3 | `chorais/runtime/replay_harness.py` (XM8 member, PINNED-AND-DRIFTED — NEWLY DRIFTED at D6) | `a73b397d4ecd5404cd9e647a100840ba312390d7b17bace1e1d9cc5ec8838a46` (manifest pin, conformant through D5) | `20583ffe61de055196ce760aee4a533dba64632eda82c4b285222799a7896578` | Plan §9.1/D6-I3 (mandatory D6-09 — the Q-D5-7 resolution): `ReplayOrchestrator._run_collective_outcome_replay` (~L849, 483 added lines) — the replay harness ACTUALLY CONSUMES the journalled `CollectiveOutcomeRecord` through the carriage handle: governance refusal short-circuit (recorded outcome not consumed/published, C-4), `(stage_id, decision_mode)` selection with explicit missing/mode/stage-mismatch classifications (never substituted), execution-isolation + outcome- and provenance-digest integrity verification + provenance-chain validation + outcome-schema checks, optional round-count assertion, structural-token reuse evidence (decision STATUS tokens, digests, counts — no raw decision values leak into governance diagnostics), unchanged `ReplayResult`/`ProvenanceBundle`/report shapes, and ZERO provider/tool calls and ZERO Registry/CSP rediscovery calls (D6-10/D6-11). Dispatch point (~L344) routes collective-outcome carriages to the new pathway; legacy journal-backed replay pathway untouched. Digest-inversion proof via `git diff 24241391 -- chorais/runtime/replay_harness.py` (493 lines added, 4 changed). |
| D6-4 | `chorais/runtime/institutional_provenance.py` (NEW — NOT an XM8 member) | n/a (file did not exist) | `1a6f7c5412f39073ddd487f12fa9e49b9242ccd8328ec7d5d97dc27a0faac48c` | Plan §§3–7/D6-I2: the source-of-origin provenance contract — `build_institutional_provenance_chain` constructs the append-only directed chain (origin/member/contribution/evaluation/outcome nodes; explicit `produced`/`evaluated`/`contributed_to`-class relations) from EVIDENCED surfaces only: cluster provenance, the execution journal's accepted-output records for the stage, the outcome/round evidence and stage trace events. Origin categories cover authored input, calling-Scena input, prior-stage output, persona-generated output, tool result, provider response, Registry-resolved object, collective-derived result; absent origin evidence is EXPLICITLY classified, never fabricated (ORIGIN12); Registry nodes are downstream DEFINITION identity only (`resolved_from` edges point contribution→registry); `chain_digest` digests the chain payload WITHOUT its self-describing `integrity` block (the convention `accepted_output_journal._provenance_chain_digest` mirrors); cyclic/invalid references fail integrity validation. Candidate for D7 certified-surface membership. |
| D6-5 | `chorais/runtime/accepted_output_journal.py` (NOT an XM8 member; M7-pinned stale) | `f20b64a2ca4a63b0a76db991021a42cecbebc1553faf0491f261915a81841baa` (D4B-3 value) | `0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b` | Plan §§8/9.2/D6-I1/I3 (D4B-3 continuation): (a) additive `CollectiveOutcomeRecord.provenance`/`provenance_digest` carriage (defaulted; legacy constructions byte-identical in shape) with write-time provenance-digest verification and conflict-rule extension (same identity + differing provenance digest = `JournalConflictError`); (b) `_provenance_chain_digest` helper (the chain-without-integrity-block convention, identical to D6-4 `chain_digest`); (c) `verify_collective_outcome_integrity` (recomputes outcome digest AND provenance digest; missing records fail `False`); (d) FOUND-AND-CORRECTED DEFECT at the write boundary (D6 gate A06, EMJ-S05): `record_collective_outcome` previously returned the stored frozen record itself (or bare `existing`) — it now returns `self._isolated_outcome(...)` on BOTH new and duplicate paths so no caller ever holds a reference into journal storage; (e) stale `lookup_collective_outcome` docstring corrected to record that D6-09 wired replay-harness consumption (the lookup remains the write-side evidence API). Existing `AcceptedOutputRecord`/`CollectiveResultRecord` shapes and methods untouched. D7 membership candidate (already on list). |

Non-member surfaces touched at D6 (no ledger entry required): the D6 acceptance suite
`tests/unit/test_ws6d_d6_institutional_provenance_and_replay.py` (NEW, 34 tests,
8 subtests) and the additive governance records (this addendum, the D6 report,
session log, Working State).
`chorais/runtime/cce_adapter.py` re-verified at its D4B-2 value `17bb0f12…` —
UNCHANGED at D6.

Verification performed at D6 close:

- XM8 manifest recomputed: SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` (exact), membership 399, status locked, file untouched (verified at D6 open IMP03 and at close D6-18; `git diff HEAD` on the manifest and on `golden_artifact_fingerprints.json` is empty).
- Targeted regression (plan §17 population): D6 suite 34 passed + 8 subtests; D5 suite 35 passed; D4b suite 36 passed; D4a suite 29 passed + 4 subtests; WS6 legacy batch (dispatch/collective/governed/EMR-collective/alias) 144 passed; EMR journal + EMR replay-reuse + WS-3 binding + WS5A batch 108 passed (incl. journal 24 passed after the A06 write-boundary correction and D6-5 re-verification); M7 exempt-surface 22 passed / 1 attributed stale-pin failure; XM8 lockdown 15 failed / 3 passed / 390 subtests — the 15 subfailures are the 13 previously ledger-attributed members PLUS the two NEWLY DRIFTED members D6-2 (`replay_contract.py`, manifest pin `6ae005a0…` → `7dfacc7d…`) and D6-3 (`replay_harness.py`, manifest pin `a73b397d…` → `20583ffe…`), both attributable 1:1 to the mandatory D6-09 replay-harness integration; 390 remaining subtests pass. The single M7-exempt stale-digest failure (`test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_exempt_surfaces_byte_identical_to_post_m7_baseline`) aborts at its FIRST assertEqual (the `stage_executor.py` pin `2d4385db…`) and therefore masks the other stale pins — reconciled exhaustively in the D6 report as: `stage_executor.py` `2d4385db…` (D4A-1 chain), `accepted_output_journal.py` `d3f6394a…` (D4B-3/D6-5), `replay_contract.py` `6ae005a0…` (D6-2), `replay_harness.py` `a73b397d…` (D6-3). **Zero new non-lockdown failures; zero unexplained drift.**
- Protected-surface digest verification: `cognition/consensus/engine.py` `e0ce4ec9…` BYTE-IDENTICAL (CCE engine unchanged; D6-17 executable pin); grammar and generated parser, Registry, `parallel_coordinator.py`, `provenance_chain.py`, `provenance_lifecycle.py`, `replay_observability.py` unmodified. No stop-condition surface modified; rollback anchor `5fd43c4d` verified intact.
- The 15 attributed lockdown subfailures (13 carried + 2 new) remain recorded FAILURES pending the Authority-reserved (D7) re-freeze disposition; no failure relabelled PASS; no manifest modification performed; no XM8 re-freeze.

No new XM8 membership is actioned by D6. The D7 candidate list grows to six:
`chorais/runtime/expression_evaluator.py`, `chorais/runtime/uses_resolution.py`,
`chorais/runtime/candidate_selection.py`, `chorais/runtime/cce_adapter.py`,
`chorais/runtime/accepted_output_journal.py`, `chorais/runtime/institutional_provenance.py`.

---

## CLOSING ENTRY — WS6-D Consolidated XM8 Re-freeze (additive, 2026-12-19)

**Authority instrument:** `AUTHORITY-CHORAIS-MVP-ER-01-WS6D-XM8-CONSOLIDATED-REFREEZE-AND-STALE-PIN-PRESERVATION-AUTHORITY-01` (DEC-1..DEC-5; §6 one controlled preservation cycle), executed under the WS6-D D7 Final Authority Checkpoint Disposition (GREEN, accepted with recorded qualifications). Recorded verbatim at `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS6D-XM8-CONSOLIDATED-REFREEZE-AND-STALE-PIN-PRESERVATION-AUTHORITY-01.md`. This entry CLOSES the WS6-D interim drift ledger additively; every prior row (D1-1..D6-5) is preserved unchanged and is superseded by citation, never historical edit.

**Pre-re-freeze manifest SHA-256:** `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` (399 members, locked, independently verified at preservation open).
**Final manifest SHA-256:** `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` (405 members, locked, independently recomputed post-freeze; also recorded in the manifest's additive `rebaseline.ws6d_xm8_consolidated_refreeze_01` block).

**Fifteen re-pins (DEC-1, manifest entries only; every target independently recomputed before modification and matched to the accepted proposal §3):**

| # | Surface | From (pinned) | To (re-pinned) | Ledger chain |
| --- | --- | --- | --- | --- |
| P-01 | `chorais/runtime/stage_executor.py` | `765b3518ce15408097451f59fc0c5fb3b372b589993574b451221ec6c33587c6` | `a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65` | D1-1 → D2L3-4 → D2L4-2 → D4A-1 → D4B-1 → D5-1 → D6-1 |
| P-02 | `chorais/runtime/replay_contract.py` | `6ae005a01321a6a42b212925323b72e3db009db979a398f3c9690bb1118c7c9e` | `7dfacc7d9b260a4a15e814542d8b1f9981fbe5bd142e8d49a51f6b45deb5ba17` | D6-2 |
| P-03 | `chorais/runtime/replay_harness.py` | `a73b397d4ecd5404cd9e647a100840ba312390d7b17bace1e1d9cc5ec8838a46` | `20583ffe61de055196ce760aee4a533dba64632eda82c4b285222799a7896578` | D6-3 |
| P-04 | `chorais/runtime/runtime_classes.py` | `050f1b1c64d2ca554fff16e9272fa0f45b94a5be18c47e89a6d8398d559042f6` | `a18713dec7e1ed623dabfe6fd31e0b3d8b0e0007dce656d958d2e6f663f2ec63` | D2L4-1 |
| P-05 | `chorais/scena/ast.py` | `3363393ab7cf421f7e437513acaabb4132d0dfd94bf093348d99b3e4a46f104b` | `47fe7b6c3845897ac97ae0012fe07e76b87e8aa6a9bc3f6ab1b9d531dd00cf8c` | D2L3-5 → D2L4-3 |
| P-06 | `chord/emitter/common.py` | `97e89a4262553e5900e4b136e709815983d62e924884163d967bb6af4b73a374` | `7af9cf0a61316429d36286c1c15d846b3118a53d33f6fbb6050e3867f4f8954b` | D2L2-3 |
| P-07 | `chord/ir/builder.py` | `d24664f5260527adbebae7ed5c818f4eb194f40e7c898cfcc5caad8a1c901e09` | `64f965e074d4cfacdc4ea3770084b3904da0835a85141bb2abc198939eace7e9` | D2L1-1 → D2L2-1 → D2L3-1 → D2L4-4 |
| P-08 | `chord/ir/effective_builder.py` | `65b7096ed064a3fe18070f74bacb1a1289cf4fbc48bbb14dd200e64b915f4c81` | `6caa0aebc7e6c5d929f9957027ff89f92880fcedd2c8e80b7729a6552d7d947a` | D2L3-6 → D2L4-7 |
| P-09 | `chord/ir/types.py` | `435d1825792e56b8f5b25ac45df921cc9c9b59fb4d0e016fd02709bb8fbb6d74` | `21d153daaf07393eafbbf2750563ce28f9ddc3738a5458e35ba36c31a5a1b887` | D2L1-2 → D2L2-2 → D2L3-2 → D2L4-5 |
| P-10 | `chord/ir/validator.py` | `d5e538889707479ebd88fb713ff0e72142e729352df1b409f34dd7154ba37506` | `937e9a69c1eaf4b711bd0da8b02ef3e4d75ea80060281e093778c9edb9589f88` | D2L1-3 → D2L3-3 → D2L4-6 |
| P-11 | `chord/parser/ast.py` | `408d6a907b1b0a393eb934371cc4608a872c2516a83c78d2818604480efc60f5` | `8c32aa37e02f2c16c4cc5f66084b1dd80f4032d02d890f81d58db43672848d03` | D2L1-4 |
| P-12 | `chord/parser/generated/ChordLexer.py` | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` | `0d43493ad26f2b099fb6c53e4c8b8b78293fd204b1e8ec9fc9cd3758f9c62ded` | D2L1-5 (authorised consolidated parser regeneration) |
| P-13 | `chord/parser/generated/ChordParser.py` | `720f11771d061b3709317ccd43bcc3e00ab9fb8a6eb1c1f04beb5a1e1bbaae21` | `e6add18766ff5594db5a1aad47f4d72a25fec5505fb8676539c9a93c966cc2bf` | D2L1-6 (as above) |
| P-14 | `chord/parser/generated/ChordVisitor.py` | `d75fff33c7a6294f0f9a8e63da1e38f3fcbe63bcf3da5f3e127d721d9174d7dc` | `63e0300392c4863e1723848e921f549b9e3acabff1932a886246ae7891d06002` | D2L1-7 (as above) |
| P-15 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `77b577ef94c10618543ae875ba038d4854fe2c5e7f13ef626f105d1df483bf7d` | `81af2b5eb30538e620d50523bfa51ca4eb4e5cf27187d2d64e59bacc2998578c` | D2L3-7 → D2L4-8 (golden fixture itself NOT modified) |

**Six additions (DEC-2, individually approved; appended to the manifest's `files` dict matching prior-admission precedent; all digests independently recomputed and matched to the accepted proposal §5):**

| # | Surface | Admitted digest |
| --- | --- | --- |
| C-1 | `chorais/runtime/expression_evaluator.py` | `abd9c23cf045fb4c083172de249433e3a8a71926f4cc924f9d9f2e34d00b2f41` |
| C-2 | `chorais/runtime/uses_resolution.py` | `387b563e89ff533df0f97fadb872593fbe0b9ae3dfddf2cb32e123a68dde7a09` |
| C-3 | `chorais/runtime/candidate_selection.py` | `28228fcafe2ebb705f28c06f4389bd6831a4bc044269a86dd6606f5104f56d81` |
| C-4 | `chorais/runtime/cce_adapter.py` | `17bb0f12453bb4f78804ea7c039ab04b479041223bd172f71ea9c3e888dcdae3` (unchanged since D4B-2) |
| C-5 | `chorais/runtime/accepted_output_journal.py` | `0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b` (M7 pin layer RETAINED per DEC-5) |
| C-6 | `chorais/runtime/institutional_provenance.py` | `1a6f7c5412f39073ddd487f12fa9e49b9242ccd8328ec7d5d97dc27a0faac48c` (NEW at D6-4) |

**Four stale M7 test-pin corrections (DEC-3, in `tests/unit/test_ws6c_m7_fix_native_format_correction.py::_BASELINE_DIGESTS`, each with a concise dated attribution comment; no assertion removed, no digest equality weakened, no other test content changed):**

| # | Surface | From (stale pin) | To (corrected) | Ledger chain |
| --- | --- | --- | --- | --- |
| S-1 | `chorais/runtime/stage_executor.py` | `2d4385db99c81c095ce2a8668bfa19173f263f399699722317fb6786a8265477` (D2-L4 close) | `a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65` | D4A-1 → D4B-1 → D5-1 → D6-1 |
| S-2 | `chorais/runtime/accepted_output_journal.py` | `d3f6394adc89530bc991815216a1a3ccbedd5a546a38c7d0a40c451a84bdebe2` (pre-D1 baseline) | `0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b` | D4B-3 → D6-5 |
| S-3 | `chorais/runtime/replay_contract.py` | `6ae005a01321a6a42b212925323b72e3db009db979a398f3c9690bb1118c7c9e` (post-M7 baseline) | `7dfacc7d9b260a4a15e814542d8b1f9981fbe5bd142e8d49a51f6b45deb5ba17` | D6-2 |
| S-4 | `chorais/runtime/replay_harness.py` | `a73b397d4ecd5404cd9e647a100840ba312390d7b17bace1e1d9cc5ec8838a46` (post-M7 baseline) | `20583ffe61de055196ce760aee4a533dba64632eda82c4b285222799a7896578` | D6-3 |

**Final membership:** 399 + 6 = **405**. Manifest schema unchanged (version X.M.8, status locked, locked_surfaces/epochs unchanged; one additive `rebaseline.ws6d_xm8_consolidated_refreeze_01` block recording this freeze, matching the `ws4_xm8_consolidated_refreeze_01`/`consolidated_ws3_refreeze` precedent).

**Validation results (preservation execution, §10 mandatory targeted population):** XM8 lockdown + M7 exempt-surface + XM7 full-system validation + XM7 documentation examples + Chord sanity + EMR accepted-output journal + EMR replay-reuse — **107 passed / 429 subtests passed / 0 failed** (14.95 s). Independent full-membership recompute post-freeze: 405 members, 405 byte-identical, 0 drifted, 0 missing — **zero unexplained drift**. CCE engine `cognition/consensus/engine.py` `e0ce4ec9…` BYTE-IDENTICAL. Full unit suite NOT rerun (preservation-only commission; §10). The previously recorded 15 XM8 lockdown subfailures and the stale M7 pin failure are hereby RESOLVED BY EXECUTION of this freeze — they are closed as recorded-failure dispositions, not relabelled; the historical rows recording them remain unchanged above.

**Remaining qualifications (preservation scope):** RQ-1..RQ-7 of the D7 report remain as recorded; RQ-6 (preservation pending) is discharged by this closing entry subject to final Authority preservation acceptance. No remote push; WS6-D/WS-6 closure remains Authority-reserved.
