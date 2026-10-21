# ECOS-B:3 — Lowering Path Census

```text
Work unit:      ECOS-B:3 (canonical identifier, FM-M2 / ruling B-R7)
Friendly name:  Lowering Path Census
Tranche:        ECOS-B — Lowering Pipeline Unification (DECOR-ECOS.2, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-19
Session:        ECOS-B-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Authority Classification, and Lowering Assessment
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** read-only survey work unit — no code, test, spec, grammar, or protected-area (`docs/architecture|design|adr`) writes; no work commissioned beyond ECOS-B:1–5; C-1/C-2/C-3 untouched (B-R4); **BQ-1 not answered here** (ECOS-B:5 deliverable); standing pauses unchanged (A1); ECOS-A records protected and cited by `path + locator` only; suite untouched (static survey — nothing executed, suite-green clause not exercised, no failures observed because nothing ran); B-R8 domains observed as boundary evidence only.

---

## 1. Purpose of This Work Unit

ECOS-B:3 answers the second and third B-R3 discovery questions: **"What lowering paths exist? Which paths are executed? Which paths are dormant?"** ECOS-B:2 established *who* lowers (authorities); this census establishes *how many routes exist* into, through, and around the lowering estate, and the wiring evidence for each path's status. Output feeds ECOS-B:4 (ownership) and ECOS-B:5 (O2 interpretation / BQ-1). It classifies; it commissions nothing.

**Path definition used:** a *lowering path* is a wired route from an input surface (Chord source, scena payload, IR) through lowering machinery toward a terminus (IR / EffectiveIR / CanonicalScena / registry). Reverse-direction routes (raising, emission) are censused as round-trip counterparts, marked as such. A path is **EXECUTED** if at least one production entry point wires it; **DORMANT** if present in the live tree without a production consumer; **RETIRED** if archived.

## 2. Method — Survey Performed (read-only, with locators)

1. **Seeds consumed:** ECOS-B:2 findings F1–F9 (authority inventory) — `ECOS-B-2-LOWERING-AUTHORITY-INVENTORY.md` §4.
2. **Consumer searches (repo-wide greps, live tree classified against `archive/`):** `chord_to_scena(`, `run_chord_file|run_chord_source`, `scena.ingestion|ingest_scena_payload|create_scena`, `ir.raising|raise_persona_to_chord|raise_scena_to_chord|raise_chord_file`, `build_pipeline_artifacts`, `add_parser(` in `chord/cli.py`, plus the ECOS-B:2 greps for dormant/retired estates.
3. **Header/role reads:** `chord/cli_helpers/pipeline.py` (artifact wiring), `chorais/scena/persistence.py`, `chord/cli.py` subcommand surface.

## 3. Recorded Baseline Expectation (verbatim basis)

> "single lowering authority `chord/lowering/` … single execution spine (AO-3)" — `ECOS-A/BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` §9.2.
> O2: "One lowering pipeline — deterministic, round-tripable, per-surface provenance preserved" (`programme-completion-model.md` §2) — UNSATISFIED at programme level (`ECOS-A/closure-record.md` §10).

## 4. Path Census

### P-1 — The authoritative Chord→Scena lowering chain — **EXECUTED (two wirings, one chain)**

Seven documented stages (`chord/bootstrap/chord_to_scena.py` L7–16): Chord source → Chord AST → File IR → Scena Effective IR → ScenaAST → Validated Scena → Expanded Scena → Canonical Scena. Stage owners: `chord.parser.ast`, `chord.ir.builder` (IRBuilder, incl. `ScenaMerger` at `chord/ir/builder.py` L473–475), `chord.ir.effective_builder`, `chorais.scena.{validation,expansion,canonicalisation}.api`.

**Two production wirings into the same chain (duality finding):**

| Wiring | Entry | Consumers (production) | Evidence |
|---|---|---|---|
| W-A: bootstrap bridge | `chord_to_scena(source) -> CanonicalScena` (`chord/bootstrap/chord_to_scena.py` L266–276 — "the first-class, non-legacy path") | `chorais/cli/chord_runner.py` L178 (`_parse_ir`, RET-1 re-point); internally `run_chord_source` (`chord/bootstrap/run_chord.py` L~594); `chord/test_runner/scena_adapter.py` L11–15 | greps: `chord_to_scena(` hits in live tree, all listed |
| W-B: artifact builder | `build_pipeline_artifacts(source) -> PipelineArtifacts` (`chord/cli_helpers/pipeline.py` L44–70) — re-assembles the **same stage functions in the same order**, returning all intermediates | `chord/cli.py` L13–22 (graph command at L465–467; explain/inspect families L239–280); `ensemble/lsp/server.py` L4, L74–84, L99–101 (LSP hover/symbols); `ensemble/cli/onboard.py` L9–14, L91–101 | grep `build_pipeline_artifacts`; note `archive/ecosystem-legacy/lsp/server.py` is the RETIRED LSP copy |

**Execution entry (`run_chord_source` / `run_chord_file`, X.5.4.10.C):** consumers — `chorais/cli/main.py` L11 + main L1039–1041 (chorais CLI `run`); `chord/cli.py` L11 + main L502–515 (chord CLI `run`); `chorais/runtime/chord_executor.py` L20, L200–202 (ChordExecutor step 6); `chord/test_runner/runtime_adapter.py` L10, L29–31; `ensemble/cli/onboard.py` L6, L91–101 (determinism double-run); `sutarti/runtime/core.py` L477 (delegation); `_diag_golden.py` L3, L43–50 (diagnostic script). Export surface: `chord/bootstrap/__init__.py` L1–7. Advisory-routing re-derivation note: `chorais/runtime/scena_persona_builder.py` L96–98 — "the execution spine (run_chord_source) re-derives the chain" (S7 bypass-removal posture).

**Test/golden corroboration:** `tests/test_golden_ingestion.py` L63–84 (canonical determinism), `tests/test_golden_runtime.py` L46–70, `tests/fastlane/_fastlane_helpers.py` L71–81, `tests/mvp/test_xm7_full_system_validation.py` L226–234, `tests/unit/test_chord_to_scena_x5410a.py`, `tests/test_hitl_3_batch_m_*.py` contract tests.

**Shared variant stage:** `_generate_default_scena` (default-scena fallback when no scena declared) is shared by all three wirings (`chord_to_scena`, `build_pipeline_artifacts` L52, `chord/tools/chord_sanity.py` L74) — a shared stage variant, not a separate path.

### P-2 — Scena-payload ingestion path (parallel canonical surface) — **EXECUTED (non-Chord-lowering)**

`chorais/scena/ingestion.py` — `create_scena` (L54–64), `ingest_scena_payload` (L117–127): X.8.1.L chain "parse → validate → construct → metadata → register" (L1–5). Consumers: `chorais/execution/discovery.py` L65–69 imports; `RegistryExtensionLoader._resolve_plugin_scena_payload` L660–662; `RuntimeRegistryHubBuilder` manifest ingestion (stdlib L1075–1085, workspace L1091–1101, plugin L1108–1118; payload ingest L1199–1201; build L2673–2683); exports `chorais/scena/__init__.py` L60–62; `ScenaRegistry.ingest_scena` (`chorais/scena/registry.py` L196–198). Distributed manifest ingestion raises `UnsupportedRuntimeSurfaceError` (L1130–1140) — recorded as boundary fact.

**Census significance (B-R2):** scena payloads reach the registry **without passing through Chord lowering** — a second, parallel canonical ingestion surface. Whether "One Lowering Pipeline" under O2 must unify Chord-lowering and scena-ingestion into one boundary is an ECOS-B:5 interpretation question; recorded, not adjudicated.

### P-3 — Raising path (inverse lowering / round-trip) — **EXECUTED (tooling + test corpus)**

`chord/ir/raising.py` — `raise_chord_file` (L75–77), `raise_scena_to_chord`, `raise_persona_to_chord` (L87–97; merged-form emission per Addendum 7 §4). Consumers: `chord/tools/chord_sanity.py` L71–74 and L182–192 (full round-trip: lower → raise → re-lower with EffectiveIR comparison); round-trip test corpus: `tests/test_roundtrip_g2b.py`, `tests/test_roundtrip_validation_g26.py`, `tests/test_g2c_implicit_metadata.py`, `tests/test_g2d_semantic_auditor.py`, `tests/test_g3_parallel_aggregate.py`, `tests/test_g4_with_blocks.py`, `tests/test_g5_timeout_semantics.py`, `tests/test_h3_inheritance.py`, `tests/test_hitl_3_batch_k_runtime_hydration.py`, `tests/unit/test_persona_provenance_k5.py` L352–396 (round-trip determinism).

**Inherited ECOS-scoped note (recorded only, feeding later C-stream classification):** `chord/ir/types.py` L237–243 — `strip_injected_values` is applied "only at the persona exits (`build_effective_persona`, `raise_persona_to_chord` and `RuntimeHydrationLayer`). Assembly, cluster and scena envelopes receive tags but are NOT stripped here (their unification/enforcement is ECOS-scoped, K.5-Q3)." This is the recorded provenance-tag unification gap — directly relevant to the eventual C-2 classification under B-R4, **not** acted on here.

### P-4 — Emission path (IR→text, reverse direction) — **EXECUTED**

`chord/emitter/` (canonical L1–25, developer, interpolated_string); consumers: `chord/cli_helpers/formatter.py` L5, `chord/cli.py` `fmt`/`visualise` commands, `chord/upgrade/minor_to_major.py` L7, tests (`tests/unit/test_chord_emitter.py`, `test_chorus_emitter.py`, `test_scena_emitter.py`, `tests/chord/ergonomics/test_ergonomics_xm5.py`, `tests/mvp/test_xm7_full_system_validation.py` L18–20). Round-trip counterpart of parsing, not a lowering path.

### P-5 — Upgrade path (minor→major) — **LIVE, TEST-EXERCISED; production entry not located**

`chord/upgrade/minor_to_major.py` L195–200 wires `apply_expansions` + `EffectiveIRBuilder` + emitter into an upgrade chain. Consumers found: tests (`tests/unit/test_minor_to_major_upgrade.py` L1–11). `chord/cli.py` subcommand surface (add_parser inventory L92–395: run, test, visualise, fmt, lint, graph, explain, inspect, inheritance, config) contains **no upgrade command**. No other production consumer located. Status recorded as live code with test-only exercise — Unknown U1.

### P-6 — Version-aware lowering stubs — **DORMANT (test-only, passthrough)**

`chorais/execution/versioning.py` L70–146 (PHASE 8B.3): `lower_scena_to_ir` / `lower_ir_to_effective_ir` — placeholders ("return scena as-is (placeholder)", L113–117); consumers: module `__all__` L296–304 + `tests/unit/test_phase8b_runtime_versioning.py` L14–24 only. Carries lowering names on versioning wrappers; performs no lowering.

### P-7 — Retired pipeline_v2 estate — **RETIRED**

`archive/retired/chord/pipeline_v2/` (10 modules incl. `lowering.py`, `assembly_lowering.py`) + `archive/retired/tests/`. No live imports; live-tree references documentary only (`chord/ir/types.py` L124–134 re-home note; `chorais/cli/chord_runner.py` L171–174; `chorais/cli/debug_cli.py` L233–238). Debug CLI today: JSON-payload path only (L233–238).

### P-8 — Minor-chord expansion path — **DORMANT (test-only)**

`chord/expander.py` `MinorChordExpander`/`MinorChordParser` (L16+): consumers `tests/test_hitl_2_batch_e_defaults.py` L20–22 only; no CLI or runtime wiring found.

### P-9 — Canonical-side lifecycle surfaces — **EXECUTED (non-lowering)**

`chorais/scena/persistence.py` (X.8.1.M persistence spine — deterministic serialisation, integrity/sealing, `load_scena` retrieval, promotion; ADR-0058 lifecycle delegation, L1–14): persists/retrieves *already-canonical* scenas — no source lowering. `chorais/scena/registry.py` ingestion (P-2 terminus). `chorais/runtime/admissibility.py` `evaluate_scena_lowering` (L1463+): audit of lowered envelopes. All consume the canonical surface; none lower source.

### P-10 — Sutarti delegation route — **EXECUTED (consumer, B-R8 boundary)**

`sutarti/runtime/core.py` L477 → `run_chord_file`; `sutarti/engine/runtime/engine.py` L1542–1552 builds a delegation-envelope `PersonaIR`. Sutarti's own `sutarti/scena/*` estate is execution-side machinery on Sutarti IR — outside the lowering estate; boundary evidence only.

### Census summary (B-R3 status answers)

| Path | Status | Production wiring |
|---|---|---|
| P-1 Chord→Scena chain (W-A bridge; W-B artifacts) | EXECUTED | CLI (chord + chorais), LSP, onboarding, test-runner, sutarti delegation, golden corpus |
| P-2 Scena-payload ingestion | EXECUTED | Runtime registry hub / discovery |
| P-3 Raising (round-trip) | EXECUTED | Sanity tooling + round-trip test corpus |
| P-4 Emission (reverse) | EXECUTED | CLI fmt/visualise, upgrade, tests |
| P-5 Upgrade chain | LIVE, TEST-EXERCISED | none located (U1) |
| P-6 Versioning stubs | DORMANT | tests only |
| P-7 pipeline_v2 | RETIRED | archived; no live imports |
| P-8 Minor-chord expander | DORMANT | tests only |
| P-9 Canonical lifecycle | EXECUTED (non-lowering) | registry/persistence/admissibility |
| P-10 Sutarti delegation | EXECUTED (consumer) | run_chord_file |

## 5. Census Observations (feeding ECOS-B:4 / ECOS-B:5 — classification only)

1. **One chain, two wirings.** `chord_to_scena` (W-A) and `build_pipeline_artifacts` (W-B) assemble the identical stage sequence with identical stage owners and terminus. No conflict — but the duality is an ownership-census input (ECOS-B:4): the chain and each wiring have potentially distinct ownership surfaces. This is live ECOS-A lesson material: apparent duplication ≠ actual authority conflict.
2. **Two parallel canonical ingestion surfaces.** Chord source enters via P-1; scena payloads enter via P-2 without Chord lowering. Both terminate in the canonical/registry world. Whether O2's "one lowering pipeline" requires a unified boundary across both is an ECOS-B:5 interpretation question (B-R2).
3. **O2 clause mapping (evidence, not interpretation):** "deterministic" — golden determinism tests exist for P-1 (`test_golden_ingestion.py` L77–84, X107/X108 double-run determinism); "round-tripable" — P-3/P-4 with dedicated corpus; "per-surface provenance preserved" — `scena_provenance.py` carriage at the bridge (ECOS-B:2 F2.1) with the K.5-Q3 tag-unification gap recorded at P-3.
4. **Dormant lowering-named code persists in the live tree** (P-6, P-8) and a retired estate is fully archived (P-7) — recorded without action (B-R3 bars retirement assumptions).

## 6. Consistency Verification

| # | Check | Result |
|---|---|---|
| V1 | Census vs ECOS-B:2 authority inventory | AGREE — every path routes through the single authority/chain; no path introduces a lowering implementation outside it |
| V2 | EXECUTED claims vs wiring evidence | AGREE — each EXECUTED path has ≥1 located production consumer (§4 tables); test-only surfaces classified DORMANT/LIVE-TEST-EXERCISED, not EXECUTED |
| V3 | Dormant/retired classifications vs import graph | AGREE — P-6/P-8 test-only; P-7 archived, documentary references only |
| V4 | Two-wiring duality vs chain identity | AGREE — W-A and W-B share stage owners and order (`pipeline.py` L47–61 vs bridge pipeline doc L7–16); one chain |
| V5 | ECOS-A baseline ("single execution spine", §9.2) | AGREE — all execution entries converge on `run_chord_source`/`run_chord_file` |
| V6 | B-R8 boundary discipline | AGREE — Sutarti/mesh/registry surfaces recorded as boundary evidence only; the distributed-manifest refusal (`discovery.py` L1130–1140) noted as recorded behaviour, not absorbed |

## 7. Deliberate Unknowns

| # | Unknown | Resolution path |
|---|---|---|
| U1 | Whether P-5 (upgrade chain) has a production entry point outside the located test wiring (no CLI subcommand found; static search only) | Recorded `Unknown`; ECOS-B:4 ownership census may locate an owner; otherwise carried to ECOS-B:5 |
| U2 | Whether dormant lowering-named code (P-6, P-8) is reachable by dynamic dispatch invisible to static search | Recorded `Unknown` (balance of evidence: dormant) |
| U3 | Functional freshness — this census is static; nothing was executed; execution claims rest on wiring evidence | Any ECOS-B surface touching CLI/execution must re-verify functionally (ECOS-A F-5 freshness rule) |
| U4 | Whether O2's "one lowering pipeline" spans both ingestion surfaces (P-1, P-2) — definitional, not decidable by census | ECOS-B:5 (B-R2 mandatory opening scope) |

## 8. Census Verdict

**CONFIRMED: the lowering estate contains one lowering pipeline with two production wirings, one parallel scena-ingestion surface, and round-trip counterpart paths — with executed/dormant/retired status recorded for every surfaced path.** The authoritative chain is the executed spine end-to-end (CLI, LSP, test-runner, onboarding, sutarti delegation, golden corpus); no competing lowering path exists in the live tree. The census answers B-R3's "what paths exist / executed / dormant" questions on evidence and leaves "what O2 requires" to ECOS-B:5. **BQ-1 is not answered here.**

## 9. Follow-On

- ECOS-B:4 — Lowering Ownership Census: ownership of the chain, its two wirings, the authority directory, the two ingestion surfaces, and the dormant/retired estates; distinct-responsibility boundaries (B-R3 question 5).
- ECOS-B:5 — O2 Interpretation Assessment: consume Observations 1–3 (two wirings; two ingestion surfaces; O2 clause mapping incl. the K.5-Q3 gap) toward BQ-1 and the B-R4 per-stream C-1/C-2/C-3 classification.
- Session-log entry: `session-log.md` §6 records this unit's completion.

*End of ECOS-B:3 record.*