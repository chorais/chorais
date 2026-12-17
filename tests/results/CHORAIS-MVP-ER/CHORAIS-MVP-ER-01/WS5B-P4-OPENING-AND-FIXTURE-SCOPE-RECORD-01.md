# WS5-B P4-D1 — Opening and Fixture Scope Record (P4-0)

**Commission**: AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P4-AUTHORED-END-TO-END-CONFORMANCE-01
**Predecessor**: WS5-B P3, ACCEPTED (AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P3-ACCEPTANCE-AND-P4-DIRECTION-01)
**Executor**: Zed. **Authority**: figurativelycthulhu. **Date**: 2026-12-16.

## 1. P4-0 gate checklist (commission §2)

| # | Requirement | Evidence | Result |
|---|---|---|---|
| P4-0-1 | P3 acceptance disposition recorded | `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5B-P3-ACCEPTANCE-AND-P4-DIRECTION-01.md` (verbatim) | PASS |
| P4-0-2 | Repository HEAD and working-tree state | HEAD `9e6bdbb7` (user-made P1 commit); working tree: P2/P3 uncommitted edits on certified surfaces 2–3 (`stage_executor.py`, `runtime_loop.py`), `tests/unit/test_ws4_runtime_loop_parallel.py`, fugue records; `chorais/web/static/**` / `index.html` / `version.json` changes are unrelated noise, never staged | PASS |
| P4-0-3 | WS5-A baseline verified | Certified-surface exception live; SF-3(b) bootstrap persona executor live at `run_chord.py` L842 (`_build_persona_executor` L555) | PASS |
| P4-0-4 | P3 corrections and resulting digests | Surface 1 `chord/ir/effective_builder.py` `67c8a4d7…` (P1, committed); surface 2 `chorais/runtime/stage_executor.py` `64f047e6…`; surface 3 `chorais/runtime/runtime_loop.py` `f6aabb15…` — all MATCH ledger Addendum 3 | PASS |
| P4-0-5 | WS-4 coordinator unchanged | `chorais/runtime/parallel_coordinator.py` `59cb23b7…` — unpinned, byte-identical since B0 | PASS |
| P4-0-6 | Current XM8 manifest | `tests/fixtures/mvp/lockdown_manifest.json` digest `761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab`, 398 members | PASS |
| P4-0-7 | Three drift rows attributable | Ledger rows 1–3 individually attributed (rows 1–2 P1/P3 surface-1/2 corrections; row 3 surface-3 recording + refusal classification), zero unexplained | PASS |
| P4-0-8 | Fixture conventions inspected | `tests/fixtures/persona/ws5a_*` persona fixture preamble/authoring; `tests/fixtures/concurrency/aggregate_strategy_*.chord` Level-S aggregate authoring (strategy clause after timeout clause, grammar-fixed order; `quorum_<n>` identifier form) | PASS |
| P4-0-9 | CLI execution route identified | Literal in-process route `chord.cli.main(["run", path])` (SF-3(b) mock persona executor live — no injection seam needed); `chorais run` via `chorais/cli/main.py` (`run` subcommand, `path` positional, `--output {text,json,yaml}` → `run_output`) importing `chord.bootstrap.run_chord.run_chord_file` | PASS |
| P4-0-10 | Permitted evidence locations | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`; fixtures in `tests/fixtures/persona/` (existing hierarchy, no new hierarchy) | PASS |
| P4-0-11 | Thirteen standing pauses binding | Confirmed; disposition §3 narrow parallel-persona exception operative; XM8 re-freeze NOT authorised; no remote push | PASS |

**P4-0: PASS.**

## 2. Fixture scope (P4-D2 plan)

Six authored `.chord` families in `tests/fixtures/persona/` (`ws5b_` prefix), all using accepted Chord syntax only — deferred persona stages (`stage <Name> : persona > parallel { … goto J }`), aggregate loci (`stage J > aggregate [timeout …] strategy <s> { … }`), natural dotted join references, declared scena `outputs`.

| Fixture | Scenario | Primary route | Notes |
|---|---|---|---|
| `ws5b_parallel_all.chord` | E2E-B1 (ALL) | Literal CLI | Ana+Bob deferred persona participants → `aggregate strategy ALL` |
| `ws5b_parallel_any.chord` | E2E-B2 (ANY) | Literal CLI + canonical mirror (stub delays) | Winner determinism: CLI route asserts winner-consistency; mirror route asserts specific winner with deterministic delays |
| `ws5b_parallel_quorum.chord` | E2E-B3 (quorum_2) | Literal CLI + canonical mirror (stub delays) | Threshold-2 selected population; decision-time straggler excluded (mirror route gives deterministic identities) |
| `ws5b_parallel_governance_refusal.chord` | E2E-B4 (refusal) | Canonical mirror (context allowlist narrowing) | Refusal is a runtime governance outcome (NOT authored vocabulary); X9.E002 before provider execution; excluded from selected/eligible/merge_order |
| `ws5b_parallel_timeout.chord` | E2E-B5 (partial timeout + late exclusion) | Canonical mirror (stub delays) | `aggregate timeout <t> partial strategy ALL`; straggler abandoned; `runtime.join.timeout_partial` warning |
| `ws5b_parallel_field_consumption.chord` | E2E-B6 / PP16-F09 | Literal CLI | Downstream persona stage consumes `${joins.J.participants.Ana.output}`; OUTPUTS publishes `${stages.Consume.output}` (+ the join field) |

**Route partition rationale**: the pinned `run_chord.py` `_build_persona_executor` registers plain success `MockProviderAdapter`s (no delay/failure configuration — protected file, unmodifiable). Scenarios requiring deterministic completion differences, refusal or stragglers use the accepted WS5-A canonical mirror pipeline (chord_to_scena → build_runtime_context → ExecutablePlanBuilder → governed bootstrap wrappers → DefaultRuntimeLoop) with persona-executor injection or governance-context narrowing — the same route accepted as canonical conformance execution in WS5-A (E2E-P7 precedent). Literal-CLI scenarios need no injection.

**Downstream-stage form (E2E-B6)**: a downstream PERSONA stage consuming the join reference inside its authored persona arguments, resolved through the SF-3(b) persona-argument marker resolution (`_ws3a_resolve_authored_container` → canonical WS-3 marker contract → `_ws3b_resolve_join_reference` with the accepted P3 projection). This mirrors the accepted WS5-A sequential-consumption pattern (`ws5a_persona_cli_downstream.chord`) and avoids tool-stage plugin apparatus (EBC-1B), which remains outside WS5-B scope.

## 3. Negatives (commission §10)

Unknown participant (`binding.reference.unknown_participant`), missing participant field (`binding.reference.unresolved_path`), colon-bearing internal identity form (existing filter-expression failure `binding.interpolation.invalid_filter_expression`), governance-refused participant (no successful downstream consumption). All failures occur before prohibited provider execution. Literal-None limitation preserved (accepted, no correction authorised).

## 4. Boundaries

No runtime surface edit is authorised or anticipated in P4 (P3 corrections final). Grammar/parser unchanged. Coordinator unchanged. Full unit suite deferred to WS5-B11. XM8 re-freeze Authority-reserved. No remote push.
