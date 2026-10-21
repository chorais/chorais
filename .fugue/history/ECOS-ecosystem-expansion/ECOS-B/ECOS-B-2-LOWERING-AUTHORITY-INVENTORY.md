# ECOS-B:2 — Lowering Authority Inventory

```text
Work unit:      ECOS-B:2 (canonical identifier, FM-M2 / ruling B-R7)
Friendly name:  Lowering Authority Inventory
Tranche:        ECOS-B — Lowering Pipeline Unification (DECOR-ECOS.2, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-19
Session:        ECOS-B-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Authority Classification, and Lowering Assessment
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** read-only survey work unit — no code, test, spec, grammar, or protected-area (`docs/architecture|design|adr`) writes; no work commissioned beyond ECOS-B:1–5; C-1/C-2/C-3 untouched (B-R4); **BQ-1 not answered here** (ECOS-B:5 deliverable); standing pauses unchanged (A1); ECOS-A records protected and cited by `path + locator` only; suite untouched (static survey — nothing executed, suite-green clause not exercised, no failures observed because nothing ran); B-R8 domains (Sutarti, provider-path, registry) observed **only as boundary evidence** — no work absorbed.

---

## 1. Purpose of This Work Unit

ECOS-B:2 answers the first B-R3 discovery question: **"What lowering authorities exist?"** It inventories every code surface in the repository that performs, claims, names, or is retired from Chord→Scena lowering, classifies each as **executed / dormant / retired / non-authority**, and records the evidence for (or against) authority competition. Its output feeds ECOS-B:3 (path census), ECOS-B:4 (ownership census), and ECOS-B:5 (O2 interpretation / BQ-1). It classifies; it does **not** commission, converge, retire, or amend.

## 2. Method — Survey Performed (read-only, with locators)

1. **Recorded baseline consumed first:** `ECOS-A/BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` §9.2 — "single lowering authority `chord/lowering/` including the `scena_provenance.py` per-surface-provenance precedent" (fresh-verified in ECOS-A 2026-10-19).
2. **Directory enumeration:** `chord/lowering/`, `chord/bootstrap/`, `chord/ir/`, `chord/emitter/`, `chord/expansion/`, `chorais/scena/`, `chorais/execution/`, `chorais/runtime/`, `chorais/cli/`, `sutarti/`, `archive/` (incl. `archive/retired/chord/pipeline_v2/`), `ensemble/scena_library/`.
3. **Reference searches (repo-wide greps):** lowering function/name patterns (`def lower_`, `lower_to_`, `lowering`); import patterns (`from chord.lowering`, `pipeline_v2`, `inheritance_sanity`, `InheritanceSanityChecker`, `apply_expansions`, `MinorChordExpander`, `lower_scena_to_ir`, `lower_ir_to_effective_ir`, `from chord.` in sutarti); each hit classified by location (live tree vs `archive/`) and consumer.
4. **Header reads** of every authority-candidate module to establish role and self-declared authority position.

Classification labels: **EXECUTED** (referenced from a production entry path), **DORMANT** (present in live tree, no production consumer / placeholder), **RETIRED** (archived under `archive/`), **NON-AUTHORITY** (names lowering but performs audit/metadata/ingestion of another kind).

## 3. Recorded Baseline Expectation (verbatim basis)

> "single lowering authority `chord/lowering/` including the `scena_provenance.py` per-surface-provenance precedent inside the lowering authority" — `ECOS-A/BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` §9.2.

> "Authority position (AO-2 — single lowering authority): this is lowering-side evidence carriage." — `chord/lowering/scena_provenance.py` L7–8 (module self-declaration).

O2 verbatim: "One lowering pipeline — deterministic, round-tripable, per-surface provenance preserved" (`programme-completion-model.md` §2) — UNSATISFIED at programme level (`ECOS-A/closure-record.md` §10).

## 4. Inventory Findings

### F1 — The authoritative lowering chain (EXECUTED, single)

`chord/bootstrap/chord_to_scena.py` L1–21 declares the Chord → Scena semantic bridge: **Chord source → Chord AST (`chord.parser.ast.parse_chord_text`) → File IR (`chord.ir.builder.IRBuilder`) → Scena Effective IR (`chord.ir.effective_builder.EffectiveIRBuilder`) → ScenaAST → Validated Scena (`chorais.scena.validation.api.validate_scena`) → Expanded Scena (`chorais.scena.expansion.api.expand_scena`) → Canonical Scena (`chorais.scena.canonicalisation.api.canonicalise`)**, with all internal exceptions wrapped into the canonical error family (`chord.errors`, X.5.4.10.A.2). Public API: `chord_to_scena(source) -> CanonicalScena`. The bridge imports the authority directory's provenance carriage: `from chord.lowering.scena_provenance import build_canonical_provenance` (L45).

**Observation (feeds B-R2, classification only):** the chain spans two packages — source-side stages live in `chord.*`, canonical-side stages live in `chorais.scena.*` (`chorais/scena/{validation,expansion,canonicalisation}/` confirmed on disk). The single chain is real; its *ownership boundary* (one package vs two) is an ECOS-B:4/ECOS-B:5 question, not assumed here.

### F2 — `chord/lowering/` authority directory (the recorded single authority)

Four modules, classified individually:

| Module | Classification | Evidence (path + locator) |
|---|---|---|
| `scena_provenance.py` | **EXECUTED** — lowering-side provenance carriage at the L1→L2 bridge (ECOS-A WU-8, ADR-0078 C1/C3) | Consumer: `chord/bootstrap/chord_to_scena.py` L45; self-declared authority position L7–8 ("Authority position (AO-2 — single lowering authority)"); provenance block excluded from canonical form/hash (L9–11) |
| `scena_merge.py` | **EXECUTED** — ScenaMerger, run inside File-IR construction | Consumers: `chord/ir/builder.py` L473–475 ("Run Scena Merger" inside `IRBuilder.build_file_ir`); `chord/cli_helpers/pipeline.py` L30–32; tests `tests/test_scena_h3_merge.py` L4, `tests/unit/test_wu8_contract_completion_x8c1.py` L43, `tests/scena/validation/test_validation_regression_x5109.py` L216 |
| `inheritance_inspector.py` | **EXECUTED** — inspection surface (`InheritanceInspectionResult`, `GovernanceInspector`) over Scena/Assembly Effective IR | Consumers: `chord/cli_helpers/inheritance_formatter.py` L17; `chord/cli_helpers/inspector.py` L4 |
| `inheritance_sanity.py` | **DORMANT (unreferenced)** — `InheritanceSanityChecker` (H.3.4 sanity checks); its docstring claims it "Runs automatically after ScenaMerger and before EffectiveIRBuilder" (L11), but **no import of `inheritance_sanity` or `InheritanceSanityChecker` exists anywhere in the repository** (repo-wide grep: only the definition itself matches) | `chord/lowering/inheritance_sanity.py` L1–12, L32; zero imports found repo-wide |

The docstring-vs-import-graph discrepancy on `inheritance_sanity.py` is recorded as finding F2.4 with Unknown U1 — it is **apparent duplication evidence, not an authority conflict**: nothing else performs its function, and nothing invokes it.

### F3 — Reverse-direction estate (raising / emission — same authority spine, opposite direction)

- `chord/ir/raising.py` L1–11: "the inverse of lowering (IRBuilder)" — IR → Chord reconstruction for round-trip. **EXECUTED** (round-trip counterpart of the chain).
- `chord/emitter/` (`canonical.py`, `developer.py`, `common.py`, `interpolated_string.py`): IR → text emission, canonical + developer forms. Consumers: `chord/cli_helpers/formatter.py` L5, `chord/upgrade/minor_to_major.py` L7, tests. **EXECUTED** in CLI/upgrade paths. Not lowering; recorded to bound the estate.

### F4 — Executed-path evidence (the chain is the live path)

| Entry path | Evidence |
|---|---|
| CLI chord ingestion | `chorais/cli/chord_runner.py` L168–184 — `_parse_ir` calls `chord_to_scena(chord_source)` → `to_canonical_dict`; docstring L171–174: "Re-pointed in RET-1 (item E/G): the dormant pipeline_v2 compile step … replaced by the authoritative lowering output" |
| Execution entry | `chord/bootstrap/run_chord.py` L1–14 — "source → canonical scena → runtime context → executable plan → runtime loop"; official source-to-runtime API (`run_chord_file`, `run_chord_source`) |
| Sutarti delegation | `sutarti/runtime/core.py` L477 — `from chord.bootstrap.run_chord import run_chord_file` (delegates to the authoritative chain; does **not** lower Chord itself); `sutarti/engine/runtime/engine.py` L1542–1552 constructs a delegation-envelope `PersonaIR` (annotation data, not lowering) |

**Boundary finding:** Sutarti is a **consumer/delegator** of the lowering authority, not a competing authority. Its own `sutarti/scena/*` estate (graph_builder, transition_engine, etc.) is execution-side machinery on Sutarti's own IR — a B-R8 domain, observed as boundary evidence only.

### F5 — Retired estate: `chord/pipeline_v2` (RETIRED, fully archived)

`archive/retired/chord/pipeline_v2/` — 10 modules enumerated: `__init__.py`, `lowering.py`, `assembly_lowering.py`, `pipeline.py`, `projection.py`, `semantic_projection.py`, `semantic_enforcement.py`, `handoff.py`, `errors.py`, `types.py`. Its retired tests live under `archive/retired/tests/` (`test_assembly_h1_lowering.py`, `test_assembly_h2_persona_semantics.py`, `unit/test_compiler_pipeline_v2_b24.py`, `unit/test_semantic_enforcement_csafety.py`, `test_defaults_registry_h2_integration.py`).

**Live-tree references are documentary only — no live imports exist:**

- `chord/ir/types.py` L124–134: `value_ir_to_primitive` — "Batch M R-G re-home from the private `chord.pipeline_v2.lowering` helper" (ownership note; the helper now lives in the semantic authority).
- `chorais/cli/chord_runner.py` L171–174 and `chorais/cli/debug_cli.py` L233–238: RET-1 retirement comments (the dormant compile step was replaced/retired).

**Classification: RETIRED.** The estate performs no lowering in the live tree. No retrospective action is taken or assumed (B-R3: no retirement assumption).

### F6 — Dormant placeholder path in the live tree (DORMANT — naming overlap, not an authority)

`chorais/execution/versioning.py` L70–146 — "PHASE 8B.3: VERSION-AWARE SCENA → IR → EFFECTIVEIR LOWERING": `lower_scena_to_ir`, `lower_ir_to_effective_ir`, `_lower_scena_v1/v2`, `_lower_ir_to_effective_v1/v2`. **These are passthrough stubs** — e.g. L113–117: "For now, return scena as-is (placeholder) / In real implementation, would call existing lowering logic" — wrapping dicts with version metadata. Consumers: the module's own `__all__` (L296–304) and `tests/unit/test_phase8b_runtime_versioning.py` L14–24 only. **No production caller found** (repo-wide grep).

**Classification: DORMANT — placeholder.** It does not lower anything and does not compete for authority; it carries lowering *names* on versioning stubs. Recorded as apparent-duplication material for ECOS-B:5 (the ECOS-A lesson: apparent duplication ≠ actual authority conflict).

### F7 — Non-authority surfaces that name lowering (NON-AUTHORITY)

| Surface | Role | Evidence |
|---|---|---|
| `chorais/runtime/admissibility.py` `evaluate_scena_lowering` (L1463+) | Runtime **admissibility audit** of lowered envelopes (events `scena_lowering_detected`, diagnostic `runtime_failure.scena_lowering_incompatible`) | `chorais/runtime/admissibility.py` L1472–1513 |
| `chorais/execution/canonical_registry_contract.py` `lowering_chain` (L149–159); `chorais/cli/runtime_cli.py` `LoweringEventChain` (L77, L744–753); `chorais/runtime/canon_confidence.py` L238–239 | **Provenance/audit carriage** — evidence-chain fields, not lowering implementations | as listed |
| `chorais/execution/registry_contract_test_matrix.py` `effective_ir_lowering` coverage surface (L368–375, L443–450) | Test-matrix **coverage naming** | as listed |
| `ensemble/scena_library/schema.py` `deterministic_lowering_guarantees` (L50–60, L79–89) | Template **metadata field** declaring lowering guarantees | as listed |
| `chorais/scena/ingestion.py` L1–5 | Scena-source creation/ingestion chain (X.8.1.L: "parse → validate → construct → metadata → register") — a **parallel canonical-surface ingestion path**, not Chord lowering | as listed — seeds ECOS-B:3 |

### F8 — Source-side expansion / upgrade machinery (adjacent, not lowering)

- `chord/expansion/engine.py` `apply_expansions` (L477+): Effective-IR expansion. Production consumer: **`chord/upgrade/minor_to_major.py` L195–200 only**; otherwise tests. The bootstrap chain's expansion stage is the canonical-side `chorais.scena.expansion.api.expand_scena` (F1) — two expansion estates exist (source-side upgrade, canonical-side chain). Census material for ECOS-B:3.
- `chord/expander.py` `MinorChordExpander` (L16+): minor→full chord expansion with defaults. Consumers: **tests only** (`tests/test_hitl_2_batch_e_defaults.py` L20–22). No production consumer found. **DORMANT (test-exercised)**, Unknown U4.
- `chord/upgrade/minor_to_major.py`: upgrade chain (emitter + expansion + EffectiveIRBuilder). EXECUTED in the upgrade path; not a lowering authority.

### F9 — Archive remnants (RETIRED)

- `archive/inheritance.py` (archive root): retired inheritance-merge implementation importing `chord.ir.types` (L1–30). RETIRED; no lowering role.
- No lowering or `pipeline_v2` content found in `archive/{consolidated,pre_x144,ecosystem-legacy,tools-v1,governance_docs,fugue_docs,move,snapshots,build-artifacts}` (repo-wide grep: zero matches).

## 5. Authority-Competition Assessment (inventory-level; full competition census is ECOS-B:4)

**No competing lowering authority exists in the live tree.** Every Chord→Scena lowering route found converges on the single bootstrap chain (F1) via `chord_to_scena` / `run_chord` (F4), including Sutarti delegation. The estate's one directory (`chord/lowering/`) holds three executed modules and one unreferenced module. Candidates that *look* like duplication are classified as:

| Candidate | Why it is not an authority conflict |
|---|---|
| `chord/pipeline_v2` estate | RETIRED — fully archived; no live imports (F5) |
| `chorais/execution/versioning.py` stubs | Placeholder passthroughs; perform no lowering; test-only consumers (F6) |
| `chord/lowering/inheritance_sanity.py` | Unreferenced; nothing else performs its checks; docstring stale (F2.4, U1) |
| `chord/expander.py` / `chord/expansion/engine.py` | Expansion (defaults/upgrade), not lowering; expansion stage of the chain is canonical-side (F8) |
| Sutarti scena estate | Different IR/execution domain; delegates Chord execution via `run_chord` (F4); B-R8 boundary |

This inventory therefore finds the recorded ECOS-A baseline (§3) **confirmed by direct code evidence**: one lowering authority, one chain. It does not pre-judge what "one lowering pipeline" must mean for O2 (B-R2) — the chain's two-package span (F1 observation), the parallel scena ingestion surface (F7), and the dormant naming overlaps are carried as evidence for ECOS-B:3–5.

## 6. Consistency Verification

| # | Check | Result |
|---|---|---|
| V1 | Inventory vs recorded ECOS-A baseline (`§9.2`: single lowering authority `chord/lowering/` incl. `scena_provenance.py`) | AGREE — directory exists with exactly the recorded character; provenance carriage confirmed at the bridge (F2.1, F1) |
| V2 | Inventory vs AO-2 self-declaration (`scena_provenance.py` L7–8) | AGREE — module and consumers treat it as lowering-side evidence carriage within the single authority |
| V3 | Executed-path claim — "the chain is the live path" | AGREE — CLI (`chord_runner._parse_ir` L176), execution entry (`run_chord.py` L8), and Sutarti delegation (`sutarti/runtime/core.py` L477) all route through the authoritative chain; the CLI re-point is documented RET-1 evidence (L171–174) |
| V4 | Retired estate isolation — no live `chord.pipeline_v2` imports | AGREE — all live-tree hits are comments/ownership notes in `chord/ir/types.py` L124–134, `chorais/cli/chord_runner.py` L171–174, `chorais/cli/debug_cli.py` L233–238 |
| V5 | No new lowering authority introduced by ECOS work | AGREE — no lowering code outside the recorded authority/chain; dormant/retired candidates classified above |
| V6 | B-R8 boundary discipline | AGREE — Sutarti/provider/registry surfaces recorded as boundary evidence only; no work absorbed, no assessment made of those domains |

## 7. Deliberate Unknowns

| # | Unknown | Resolution path |
|---|---|---|
| U1 | Why `chord/lowering/inheritance_sanity.py` is unreferenced while its docstring claims automatic invocation (stale docstring vs removed call site) — Recorded `Unknown`; classified dormant by direct evidence (F2.4) | ECOS-B:3/ECOS-B:4 census may clarify history; otherwise carried as an observation for ECOS-B:5 |
| U2 | Whether the canonical-side chain stages (`chorais.scena.*`) count as part of "the lowering pipeline" for O2 purposes — a definitional question, not decidable by inventory alone | ECOS-B:5 (B-R2 mandatory opening scope) |
| U3 | Functional freshness of the executed chain — this survey is **static**; no code was executed, so execution claims rest on wiring evidence (imports/call sites), not fresh runs | Any ECOS-B surface touching CLI/execution must re-verify functionally (ECOS-A F-5 freshness rule) |
| U4 | Whether `chord/expander.py` (`MinorChordExpander`) or the `versioning.py` stubs are reachable via dynamic dispatch not visible to static reference search — no static evidence found | Recorded `Unknown`; classified dormant on the balance of evidence (F6, F8) |

## 8. Inventory Verdict

**CONFIRMED: a single lowering authority exists in the live tree.** One authoritative chain (`chord/bootstrap/chord_to_scena.py`, seven documented stages, canonical error family), one authority directory (`chord/lowering/` — three executed modules, one dormant), one executed CLI/execution path through it, one retired estate fully archived with documentary-only live references, and no competing authority. Apparent-duplication candidates are recorded and classified without adjudicating BQ-1. The recorded ECOS-A baseline survives direct code inspection.

**BQ-1 is not answered here.** This record supplies evidence to ECOS-B:3 (paths: chain, scena ingestion surface, upgrade path, emission path, dormant stubs), ECOS-B:4 (ownership: the chain's two-package span; authority-directory vs chain-owner distinction), and ECOS-B:5 (O2 interpretation / BQ-1).

## 9. Follow-On

- ECOS-B:3 — Lowering-Path Census: census the paths surfaced here (authoritative chain; scena-source ingestion X.8.1.L; minor→major upgrade path; emitter emission path; dormant versioning stubs; retired pipeline_v2) for executed/dormant status.
- ECOS-B:4 — Lowering Ownership Census: ownership boundaries — `chord.*` vs `chorais.scena.*` chain span; `chord/lowering/` directory vs chain stage owners; CLI/execution ownership.
- ECOS-B:5 — O2 Interpretation Assessment: consume F1 observation (two-package single chain), F6/F2.4 (naming overlaps), F7 (parallel ingestion surface) toward BQ-1 and the B-R4 per-stream classification.
- Session-log entry: `session-log.md` §6 records this unit's completion.

*End of ECOS-B:2 record.*