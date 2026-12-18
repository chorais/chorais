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
