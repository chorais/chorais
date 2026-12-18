# WS6-D D2-L2 — Predicate-Filtered uses and Selection-Policy Carriage Implementation Report

- **Report ID**: WS6D-D2-COMM02-L2-USES-AND-SELECTION-POLICY-IMPLEMENTATION-REPORT-01
- **Phase/Milestone**: WS6-D / D2-L2 (COMMISSION-02 §7)
- **Instrument**: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02; L1 checkpoint disposition (D2-L2 commencement authority)
- **Baseline**: L1 checkpoint commit `6489fb99716fefabf9c9aa78ed4dc7814b776678` (parent `1919440bd33e12280c941a03fe2dde5c38e994ea` preservation anchor, parent `6217047b…`)
- **Execution model**: FM-M7 Fugue-Fast, evidence-based
- **Status**: D2-L2 COMPLETE — STOPPED AT THE D2-L2/D2-L3 BOUNDARY AWAITING AUTHORITY CHECKPOINT ACCEPTANCE

## 1. Implementation summary

D2-L2 delivers the authorised candidate-discovery, typed predicate-filtering and selection-policy carriage contract for `uses` dependencies (IMP-02, IMP-03), preserving the accepted Registry/PPRST/CSP architecture:

- **Registry stewardship untouched** — no Registry code modified; discovery reads `registry.list()` only.
- **Candidate discovery** — deterministic sorted-key discovery through the hub's registry access.
- **Typed predicate filtering** — a new typed evaluator dispatching on Chord's typed-value model with the fixed D2 equality oracle (no coercion of any kind; Python's `True == 1` never leaks).
- **Candidate Selection Process carriage** — versioned policy references are validated and **carried**, never executed (L2-AC06; policy execution remains D3-deferred).
- **Resolution-event provenance** — every resolution returns a frozen, JSON-safe `UsesResolutionRecord` journalled with the hydrated persona context for replay without Registry rediscovery.

### Changed-surface inventory (all reconciled against the drift ledger)

| Surface | Change | XM8 member |
|---|---|---|
| `chord/ir/types.py` | `DependencyIR.predicate` / `DependencyIR.select_policy` carriage fields; `EXPRESSION_OPS` | Yes — D2L2-2 |
| `chord/ir/builder.py` | uses predicate/policy carriage into `DependencyIR` (supersedes the L1 fail-closed lowering boundary for these two constructs only; `let`/`if` and all other deferred constructs remain fail-closed); carriage validation (versioned policy spelling) | Yes — D2L2-1 |
| `chord/emitter/common.py` | predicate-clause and selection-policy emission so `emit_scena` roundtrips filtered uses faithfully | Yes — D2L2-3 (new drift member) |
| `chorais/runtime/uses_resolution.py` | **NEW** — typed predicate evaluator + deterministic fail-closed resolution (`resolve_uses_dependency`) | No (not a manifest member — verified) |
| `chorais/runtime/hydration.py` | additive `resolution_evidence` field on `RuntimePersonaContext` (canonical dict includes it only when set — classic flows byte-identical); filtered deps route through `resolve_uses_dependency`; `UsesResolutionError` wrapped as `PersonaHydrationError` with `uses_error_code`/`uses_error_details` | No (not a manifest member — verified) |
| `tests/unit/test_ws6d_d2l1_grammar.py` | two L1 fail-closed lowering tests superseded with written attribution (predicate/policy now carriage-tested positive at L2; unversioned-policy fail-closed test added); `let`/`if` fail-closed tests untouched | No |
| `tests/unit/test_ws6d_d2l2_uses.py` | **NEW** — 48-test L2 acceptance suite (below) | No |
| `tests/fixtures/ws6d/d2l2_filtered_uses_scena.chord`, `d2l2_classic_uses_scena.chord` | **NEW** — filtered/classic fixture scenas | No |

Not modified: XM8 manifest, Registry stewardship, consensus engine, `chorais/runtime/stage_executor.py` (scheduler — zero delta verified), WS-3 binding machinery, grammar/lexer/parser (no regeneration cycle required — L1 grammar already recognised the constructs).

## 2. Runtime contract (`chorais/runtime/uses_resolution.py`)

`resolve_uses_dependency(hub, dep) -> (payload, UsesResolutionRecord)`:

1. **Input validation** — requires predicate or carried policy (classic uses entries keep the direct typed accessors); policy carriage re-validated belt-and-braces (`name@version`, exactly one `@`).
2. **Category routing** — `persona` → `hub.get_persona`, `cluster` → `hub.get_cluster` (typed accessors run the accepted `hub.get_entry` enforcement hooks — L2-AC07).
3. **Discovery** — `registry.list()` sorted; name matching via `rpartition("@")`; version matching via `cognition.registry.resolve._version_equivalents` (single source of truth; `1.0 ≡ 1.0.0`, `1.2.3` never ≡ `1.2`).
4. **Typed predicate evaluation** — single verdict pass over version matches; every operand typed: literals (`boolean`/`integer`/`number`/`string`/`null` with non-finite rejection), candidate-payload references (field segments only; index segments are typed errors), comparison ops (`== != < <= > >=`) and Boolean folds (`and or not`, all operands evaluated, no short-circuit, no truthiness).
5. **Survivor rule** — exactly one survivor resolves; zero survivors → `uses_candidate_not_found` (with `stage` ∈ discovery/name/version/predicate); multiple survivors → `uses_ambiguous_candidate_error` **even when a policy is carried**.

Typed error model (all `TypedRuntimeError`, `error_type="uses_resolution_error"`): `UsesCandidateNotFoundError`, `UsesAmbiguousCandidateError`, `UsesPredicateTypeError`, `UsesMissingAttributeError`, `UsesResolutionInputError` — each machine-readable with structured `details`.

Fixed typed-equality oracle: int/float numeric comparison exact (`3 == 3.0` true, `-0.0 == 0.0` true, IEEE semantics, no epsilon); cross-category equality (bool==num, string==num, null==non-null) is a typed error, never coercion; ordering operators numeric-only; non-Boolean predicate verdicts are typed errors.

## 3. L2-AC01..AC08 acceptance matrix

Evidence suite: `tests/unit/test_ws6d_d2l2_uses.py` — **48 passed**, mapped 1:1 onto the gates.

| Gate | Requirement | Class | Result |
|---|---|---|---|
| L2-AC01 | Predicate syntax lowers correctly | `TestL2AC01PredicateLowering` (4 tests: fixture carriage, classic shape unchanged, effective-IR carriage through merge, emitter roundtrip by alias) | PASS |
| L2-AC02 | Typed filtering is deterministic | `TestL2AC02DeterministicFiltering` (6 tests: single survivor, `1.0≡1.0.0` both directions, run-to-run record identity, compound Boolean, numeric comparison, sorted candidate evidence) | PASS |
| L2-AC03 | Candidate identity is preserved | `TestL2AC03CandidateIdentity` (3 tests: payload identity, no payload mutation, identity never rewritten by predicate/policy) | PASS |
| L2-AC04 | Selection-policy reference is versioned | `TestL2AC04PolicyCarriage` (5 tests: record carriage, policy-only basis `unique_version_match`, carriage-not-execution, unversioned rejection, malformed rejection) | PASS |
| L2-AC05 | Missing/invalid policies and candidates fail explicitly | `TestL2AC05ExplicitFailures` (11 tests: zero-predicate-survivors with stage+version_matches evidence, version mismatch, name mismatch, empty-registry discovery stage, missing attribute (flat + nested), string/number ordering, bool/num and string/num equality, non-Boolean fold operands, non-Boolean verdict, index-segment rejection, unknown value_type fail-closed) | PASS |
| L2-AC06 | Ambiguity is not silently resolved | `TestL2AC06Ambiguity` (3 tests: multiple survivors ambiguous with matching_candidates evidence, carried policy does not break ambiguity, no silent first-match when the sorted-first candidate matches) | PASS |
| L2-AC07 | PPRST and Registry contracts remain preserved | `TestL2AC07HubContracts` (6 tests: persona/cluster routing through typed accessors (counting-hub proof), mutation impossibility, unknown dependency type fail-closed, listed-but-unretrievable fail-closed, registry-category absence fail-closed) | PASS |
| L2-AC08 | Resolution evidence and targeted regression | `TestL2AC08ReplayEvidence` (5 tests: canonical JSON determinism + JSON-safety, evidence identifies identity without rediscovery, filtered hydration carries evidence in canonical shape, classic hydration canonical shape unchanged, filtered hydration failures typed with `uses_error_code`/`uses_error_details`) + `TestTypedErrorModel` | PASS |

**L2-AC01..AC08: 8/8 PASS.**

### Mandated negative-path coverage (L2 disposition §4)

Matching candidates ✔ (AC02/AC03) · zero matches ✔ (AC05, all four stages) · multiple matches ✔ (AC06) · invalid predicate types ✔ (AC05, six typed-error cases) · missing candidate attributes ✔ (AC05 flat+nested) · invalid policy references ✔ (AC04 unversioned/malformed) · version mismatch ✔ (AC05 + `1.0≡1.0.0` equivalence both directions AC02) · ambiguous selection ✔ (AC06 ×3) · deterministic candidate ordering ✔ (AC02 sorted evidence + run-to-run identity) · replay without Registry rediscovery ✔ (AC08 evidence-identity + hydration canonical shape).

## 4. Targeted regression results

| Suite | Result |
|---|---|
| `tests/unit/test_ws6d_d2l2_uses.py` | 48 passed |
| `tests/unit/test_ws6d_d2l1_grammar.py` (incl. superseded L1 lowering tests + unversioned-policy fail-closed) | 49 passed |
| `test_ws6c_member_resolution_table.py` + `test_ws6c_alias_binding.py` + `test_scena_emitter.py` + `test_chord_emitter.py` + `test_ws6d_d1_institutional_identity.py` | 129 passed |
| `test_ws6b_collective_results.py` + `test_ws6c_emr_collective_replay.py` + `test_ws6c_governed_agreement.py` + `test_ws6c_member_resolution_table.py` | 113 passed |
| Hydration-adjacent: `test_cli_hydration_x5b.py` + `test_persona_provenance_k5.py` + `test_cli_output_parity_h3.py` | 68 passed |

## 5. Full unit regression (final)

Command: `.venv/bin/python -m pytest -q` from repo root. Evidence: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/D2L2-full-run.txt`.

**Result: 20,338 passed, 37 skipped, 9 failed — every failure a member-digest subfailure (`SUBFAILED`) of `tests/mvp/test_xm8_lockdown.py::TestXM8Lockdown::test_manifest_matches_frozen_hashes_and_versions`. Zero non-lockdown test failures.**

## 6. XM8 drift reconciliation

Full reconciliation in the D2-L2 addendum to `WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md` (additive section `WS6D-D2-COMM02-L2-XM8-DRIFT-LEDGER-01`). Summary:

- XM8 manifest UNTOUCHED: SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` recomputed exact; membership 399; locked.
- All 9 subfailures attributed: 1 standing D1-1 (`chorais/runtime/stage_executor.py`, digest byte-identical to the authorised D1 post-digest, zero D2-L2 delta) + 5 unchanged D2-L1 entries + 2 updated D2-L1 entries (`chord/ir/builder.py` → `01fce7ea…`, `chord/ir/types.py` → `b8de1f3e…`, L2 carriage changes) + 1 new D2-L2 entry (`chord/emitter/common.py` → `7af9cf0a…`, predicate/policy emission, basis COMMISSION-02 §7 / L2-AC01 roundtrip).
- Independent full-manifest sweep: the remaining 390 frozen members match exactly — **zero unexplained drift**.
- Re-freeze NOT performed; Authority-reserved. No subfailure relabelled PASS.

Pre-existing working-tree M files `.fugue/history/.../session-log.md` and `.fugue/state/.../active-tranche.md` are additive Executor records (accounted, not drift).

## 7. Restrictions honoured

No XM8 modification · no Registry-stewardship change · no consensus-engine change · no silent first-match · no random selection · no policy execution (carriage only; execution D3-deferred) · no second resolver or scheduler (`stage_executor.py` zero delta) · no `define`/`for each`/`on error`/computed-indexing/arithmetic/mutable-assignment/unbounded-loop constructs · no pause lift · no historical rewrite · **no commit and no remote push** (changes remain uncommitted on the `6489fb99` lineage pending Authority direction).

## 8. Residual risks and Authority-relevant notes

1. **Policy execution remains D3-deferred by design**: a carried policy never narrows a candidate set; ambiguity is raised even with a policy present. D3 must introduce the governed CSP selection contract separately.
2. **Hydration routing scope**: `_hydrate_persona` routes a persona uses dependency through `resolve_uses_dependency` only when `predicate`/`select_policy` is present; classic entries keep the direct typed accessor. Multi-persona-dep scenas route the first persona dep (current WS6-D scope).
3. **Emitter drift**: `chord/emitter/common.py` becomes a new interim drift member (D2L2-3). It is within the LANG-D13 certified-surface schedule (emission required for faithful roundtrip of the authorised carriage).
4. **`persona_effective_ir` key-match**: filtered resolution uses the resolved key's spelling for downstream persona-context naming (`Reviewer@1.0.0` in the fixture evidence); version-equivalent spellings resolve deterministically via the shared equivalence contract.
5. **XM8 re-freeze backlog**: interim drift ledger now holds D1-1 + D2L1-1..7 + D2L2-1..3 (11 attributed members). Consolidated re-freeze remains Authority-reserved (D7 checkpoint).

## 9. Checkpoint disposition

D2-L2 is complete. The Executor has **STOPPED at the D2-L2/D2-L3 boundary**; no D2-L3 work has commenced. Session log and active-tranche state have been updated additively.
