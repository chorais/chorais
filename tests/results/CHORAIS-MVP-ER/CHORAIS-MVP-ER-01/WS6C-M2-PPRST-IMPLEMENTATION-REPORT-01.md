# WS6-C Milestone M2 Implementation Report

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 (§9). M1 checkpoint disposition: CONTINUE TO M2 (Authority, 2026-12-17). Design contract: WS6C-SCOPED-DESIGN-EVIDENCE-01, WS6C-DES-D02/D03/D17/D19/D20 as ratified.

## 1. Scope completed

- **Implemented PPRST schema** (per-stage, immutable Effective IR resolution contract): new additive `StageIR.member_resolution_table` field, populated at `build_scena_effective_ir` for every stage carrying persona member rows:
  - `schema_version: "ws6c-member-registry:1.0"` (registry contract versioned).
  - `symbols` keyed by the authoritative WS-3 member reference key: authored alias (`Rev`, `identity_origin: "authored_alias"`) or the existing runtime key (`target` when unique in the stage, `target#index` when repeated — the stage_executor participant-key rule; `identity_origin: "positional_legacy"`).
  - Each symbol entry: `symbol {name, scope, kind: member}`; `resolution_contract {resolver persona_registry@1, target object_types [persona], query canonical_ref, predicates {schema_version 1, expression null, status reserved}, cardinality {candidates one, selected exactly_one}, selection {policy authored_exact_ref, policy_version 1}}`; `candidates` exactly one (`persona:<name.lower()>@<version>` via `canonical_entry_identity`); `binding {logical_member_id, selected_registry_object_id, execution_binding_id: null}`; `reference_key`; `source_order`; `canonical_persona {name, version}`; `stage_identity`; `recovery {rediscovery_permitted: false, recovery_policy: null}`.
- **Stable-ID derivation (Strategy A, ratified):** `logical_member_id = "member:" + sha256(canonical_json({programme_scope, stage_identity, authored_symbol}))` using the `accepted_output_journal` digest convention (sorted keys, compact separators, non-ASCII preserved). Derivation excludes ordering, selected registry object, persona version, provider, executor, network.
- **Alias carriage (D05 step 3):** `authored_alias` rides the existing reserved `__authored_persona__` carriage map additively — zero new carriage structure. `alias` is now also carried into rebuilt `InvocationIR` rows in `_copy_scena_stages` (member rows and WS5-B parallel actions) — previously the effective-IR rebuild silently dropped the M1 alias field; this closes that gap fail-safe (no silent loss).
- **Fail-closed construction:** `MemberRegistryError` on duplicate stage-scoped reference key, logical-ID collision across distinct symbols, and unsupported non-empty predicate (reserved-field guard, D19). No silent canonical-name fallback (structural: only exact reference keys populate `symbols`).
- **Files modified:** `chord/ir/types.py`, `chord/ir/effective_builder.py` (both Group A authorised); new `tests/unit/test_ws6c_member_resolution_table.py`.
- **Certified-surface compliance:** 100% — only the two authorised Group A surfaces changed. Excluded surfaces verified byte-identical post-change: consensus engine `e0ce4ec9`, parallel_coordinator `59cb23b7`, persona_executor `ad752a54`, assembly_lowering `26187b5d`, chorais/scena/ast.py `3363393a`. Registry surfaces untouched. No general CSP execution; no predicate evaluation; no Registry modification.

### Implementation determinations (recorded for Authority visibility)

| Question | Determination |
|---|---|
| `programme_scope` definition | `f"{scena_ir.name}@{scena_ir.version}"` — the resolved scena identity is the executed programme unit (design evidence left this abstract; scoped here) |
| `stage_identity` | Authored `stage.name`, NOT the lowered positional stage id (`deliberate__0`) — preserves ordering-independence and rename sensitivity per D03 |
| `output_identity` location | NOT in the registry entry — per D06/D08 it lives on runtime output documents as `{member_id, output_index}` (M3/M4). This resolves commission §3.2's "Zed SHALL assess this distinction" |
| Parallel-action persona rows | Alias carried in rebuild + carriage attribution; NOT PPRST symbols — collective membership is stage member rows only (WS6-C scope) |
| Selection policy value | `authored_exact_ref@1` per ratified D02 — dormant (single authored candidate; never evaluated) |

## 2. Acceptance

- **Gates passed (M2 checklist):** schema version recorded ✓; stage-scoped aliases resolve uniquely ✓; stable IDs deterministic ✓; member reordering does not change aliased IDs ✓; persona-version change does not change logical IDs (selected object `persona:reviewer@1.0`→`persona:reviewer@1.1`, logical ID unchanged) ✓; alias rename / stage rename / programme-scope change each create a new identity ✓; exactly one candidate per executable WS6-C symbol ✓; no general CSP execution ✓; no Registry modification ✓; no silent fallback (exact-keys-only assertion) ✓; unsupported non-empty predicate fails explicitly (demonstrated by doctored-constant test) ✓.
- **Targeted tests:** M2 suite **17 passed** (`tests/unit/test_ws6c_member_resolution_table.py`); targeted battery (tests/chord + tests/scena + scena validator/integration + 4 effective-IR suites) **1267 passed, 38 subtests**; WS5A/WS5B/WS5C/WS6A/WS6B runtime + WS1 semantic fidelity + governance-merge batteries **212 passed, 7 subtests**.
- **Negative paths:** duplicate-target legacy keys (`Reviewer#0`/`Reviewer#1`, distinct IDs); doctored-predicate `MemberRegistryError`; deep-copy isolation (mutation of one build's table cannot affect another); source-scena table untouched by the copy.
- **Compatibility:** legacy unaliased members receive `positional_legacy` entries keyed by the existing runtime rule — existing WS-3 behaviour untouched (targeted battery green across the full WS5/WS6 runtime population). Tool-only stages get empty `symbols`. Two aliased instances of one canonical persona carry distinct logical IDs, one shared canonical persona (no collapse).
- **Identity mapping (alias/canonical):** alias → logical member ID (stable) and → selected registry object (persona-version-sensitive) kept as separate binding fields; canonical persona name/version preserved verbatim in every entry.

## 3. Preservation

- **XM8 authorised drift:** 3 ledger entries (M2-1..M2-3) in `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS6C-IMPLEMENTATION-01.md` §M2 — types.py `f94a40b6`→`435d1825`, effective_builder.py `30c55efe`→`28e75967`, new test `78638de4`. All within §4.1 Group A permissions.
- **Unexplained drift:** none.
- **Frozen contracts:** manifest `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `7d4c4093…` / 399 members — **ZERO manifest drift** (independently recomputed post-M2). No re-freeze (deferred to implementation completion per §16). Excluded surfaces byte-identical. `chorais/scena/ast.py` verified to copy named fields only — the table cannot leak into serialised scena output.

## 4. Concerns

- **New concerns:** none blocking.
- **Existing concerns affected:** none. R-17/R-27/R-28/R-29/R-30 remain OPEN unchanged.
- **Deviations:** none from commission scope. One fail-safe improvement recorded in the ledger (M2-2): `alias` carriage into rebuilt InvocationIR rows — additive; without it the M1 alias field would have been silently dropped at the effective-IR boundary, which would have surfaced as a hard failure at M3. No behavioural change for zero-alias programmes (all M1-era tests green unchanged).
- **Authority decisions required:** none at this checkpoint.

## 5. Recommendation

- **Status: GREEN**
- **Ready for next milestone: YES** — M3 (Runtime Alias and Indexed Binding, `stage_executor.py` Group B) awaits explicit Authority CONTINUE.
- **Requested Authority action: CONTINUE**

Evidence paths:
- Tests: `tests/unit/test_ws6c_member_resolution_table.py` (17 passed)
- Ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS6C-IMPLEMENTATION-01.md` (§M2)
- Design contract: `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6C-SCOPED-DESIGN-EVIDENCE-01.md` (D02/D03/D17/D19/D20)
