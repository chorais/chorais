# ECOS-B:4 — Lowering Ownership Census

```text
Work unit:      ECOS-B:4 (canonical identifier, FM-M2 / ruling B-R7)
Friendly name:  Lowering Ownership Census
Tranche:        ECOS-B — Lowering Pipeline Unification (DECOR-ECOS.2, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-19
Session:        ECOS-B-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Authority Classification, and Lowering Assessment
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** read-only survey work unit — no code, test, spec, grammar, or protected-area (`docs/architecture|design|adr`) writes; no work commissioned beyond ECOS-B:1–5; C-1/C-2/C-3 untouched (B-R4); **BQ-1 not answered here** (ECOS-B:5 deliverable); standing pauses unchanged (A1); ECOS-A records protected and cited by `path + locator` only; suite untouched (static survey — nothing executed, suite-green clause not exercised, no failures observed because nothing ran); B-R8 domains observed as boundary evidence only. **Authority direction recorded and honored (2026-10-19):** *"Do not begin retirement analysis yet. Do not begin archive-candidate analysis yet. Carry those questions into ECOS-B:5 after ownership has been established."* — no retirement or archive-candidate analysis appears in this record; deferred surfaces are listed record-only (§8).

---

## 1. Purpose of This Work Unit

ECOS-B:4 answers the remaining B-R3 discovery questions at the ownership level: **"Which paths are owned by distinct responsibilities? Which paths compete for authority?"** ECOS-B:2 established *who lowers* (authorities); ECOS-B:3 established *which routes exist* (paths); this census establishes *who owns each route, stage, seam, and estate*, and whether any ownership boundary is contested. Output feeds ECOS-B:5 (O2 interpretation / BQ-1), which now also carries the Authority-deferred retirement and archive-candidate questions. This census classifies ownership; it commissions, retires, and archives nothing.

## 2. Method — Survey Performed (read-only, with locators)

1. **Seeds consumed:** ECOS-B:2 (`ECOS-B-2-LOWERING-AUTHORITY-INVENTORY.md` §4 F1–F9) and ECOS-B:3 (`ECOS-B-3-LOWERING-PATH-CENSUS.md` §4 P-1–P-10).
2. **Distribution/entry-point topology:** `pyproject.toml` L6–8 (distribution identity), L22–31 (console-script map), L33–38 (package discovery; archive exclusion from pytest collection).
3. **Package self-declarations:** `chorais/__init__.py` L1–12; `chord/` has **no package-root `__init__.py`** (read attempt: not found — no package-level self-declaration).
4. **AO-anchor search:** `AO-1|AO-2|AO-3|AO-5` across `chord/`, `chorais/`, `sutarti/` — only `chord/lowering/scena_provenance.py` L7–8 self-declares (AO-2); the AO-1 (semantic authority `chord/ir/types.py`) and AO-3 (single execution spine) labels are recorded in `ECOS-A/BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` §9.2, not in code comments.
5. **Import-direction evidence:** already captured in ECOS-B:2/3 (bridge imports canonical-side stages; runtime/CLIs import the bootstrap spine) — reused as ownership-seam evidence.

## 3. Recorded Baseline Expectation (verbatim basis)

> "single lowering authority `chord/lowering/` … single semantic authority `chord/ir/types.py` (AO-1) and single execution spine (AO-3)" — `ECOS-A/BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` §9.2.
> "Authority position (AO-2 — single lowering authority): this is lowering-side evidence carriage." — `chord/lowering/scena_provenance.py` L7–8 (the sole code-level AO self-declaration found).
> O2: "One lowering pipeline — deterministic, round-tripable, per-surface provenance preserved" (`programme-completion-model.md` §2) — UNSATISFIED at programme level (`ECOS-A/closure-record.md` §10).

## 4. Ownership Findings

### O-1 — Distribution and package topology (the container ownership fact)

`pyproject.toml` L6–8: a **single distribution** — `chorus-runtime` 0.1.0, "Chorus and Scena runtime, parser, and execution stack". L33–34: packages `chord*`, `chorais*`, `cognition*`, `sutarti*`, `ensemble*` ship together. L37–38: `archive/` is excluded from pytest collection — "archive/ holds retired RET-1 estate copies" (retired-estate status corroborated at distribution level).

**Ownership significance (evidence for ECOS-B:5, not interpretation):** the lowering estate's two package families (`chord.*`, `chorais.*`) are internal to one distribution — the *artifact* boundary is already unified; the package split is an internal modular boundary, not a product boundary.

### O-2 — Package responsibility map

| Package | Declared/evidenced responsibility | Evidence |
|---|---|---|
| `chord.*` | Source-side compiler: parse, IR, bootstrap bridge + execution entries, lowering support, emission, expansion, upgrade, CLI/tooling, test-runner, stdlib loader | `chord/bootstrap/chord_to_scena.py` L1–21; `chord/bootstrap/run_chord.py` L1–14; `chord/__init__.py` absent (no self-declaration); roles evidenced throughout ECOS-B:2/3 |
| `chorais.*` | Canonical/runtime side: `chorais/__init__.py` L1 ("Chorais runtime package") — scena canonical machinery (`chorais/scena/*`), runtime loop/context (`chorais/runtime/*`), execution/registry (`chorais/execution/*`), CLIs (`chorais/cli/*`) | package listing; ECOS-B:2/3 evidence |
| `sutarti` | Separate runtime; **delegates** Chord execution to the spine (`sutarti/runtime/core.py` L477) | B-R8 boundary consumer |
| `ensemble` | Ecosystem tooling: LSP server + onboarding CLI consuming the artifact wiring and spine | `ensemble/lsp/server.py` L4, L74–101; `ensemble/cli/onboard.py` L9–14, L91–101 |
| `cognition` | Cognition-engine domain — outside the lowering estate; its boundary is the ratified codec contract at `chord/ir/types.py` L124–134 (Batch M R-G: primitive-mapping payloads only) | recorded boundary |

### O-3 — Chain stage ownership (P-1, stage by stage)

| Stage | Owner module | Package side | Authority label |
|---|---|---|---|
| 1. Chord source → Chord AST | `chord/parser/ast.py` (`parse_chord_text`) | chord | — |
| 2. → File IR | `chord/ir/builder.py` (`IRBuilder`, runs `ScenaMerger` L473–475) | chord | semantic authority `chord/ir/types.py` (AO-1, ECOS-A §9.2) |
| 3. → Scena Effective IR | `chord/ir/effective_builder.py` (`EffectiveIRBuilder`) | chord | — |
| 4. → ScenaAST | `chorais/scena/ast.py` (`ScenaAST.from_effective_ir`) | chorais | — |
| 5. → Validated Scena | `chorais/scena/validation/api.py` (`validate_scena`) | chorais | — |
| 6. → Expanded Scena | `chorais/scena/expansion/api.py` (`expand_scena`) | chorais | — |
| 7. → Canonical Scena | `chorais/scena/canonicalisation/api.py` (`canonicalise`) | chorais | canonical form `chorais/scena/canonical.py` |
| Bridge + provenance carriage | `chord/bootstrap/chord_to_scena.py` (X.5.4.10.A); `chord/lowering/scena_provenance.py` (AO-2 self-declaration L7–8) | chord | lowering authority directory `chord/lowering/` |

**The seam:** ownership changes hands exactly once per direction of travel — chord owns source→Effective-IR (L1 side), `chorais.scena` owns ScenaAST→CanonicalScena (L2 side), and `chord.bootstrap` owns the bridge that composes both. The dependency graph crosses the package boundary at exactly two documented points: **lowering** (chord → `chorais.scena.*`, bridge imports L37–45) and **execution** (chorais → `chord.bootstrap`, `chorais/cli/main.py` L11, `chorais/cli/chord_runner.py` L14–15, `chorais/runtime/chord_executor.py` L19–21). Both crossings are import-verified; no third crossing located in the estate.

### O-4 — Wiring ownership (the two wirings have distinct responsibilities — no competition)

| Wiring | Owner | Responsibility | Evidence |
|---|---|---|---|
| W-A `chord_to_scena` | `chord/bootstrap` (X.5.4.10.A) | First-class **execution-path** lowering — "the first-class, non-legacy path from Chord source to a canonical scena" (L266–276); deterministic, error-family-wrapped | ECOS-B:3 P-1 W-A |
| W-B `build_pipeline_artifacts` | `chord/cli_helpers` (pipeline.py L44–70) | Read-only **inspection/diagnostics** — "Build deterministic read-only pipeline artifacts from source text" (L45), returning all intermediates for CLI/LSP/onboarding consumption | ECOS-B:3 P-1 W-B |

Both wirings call the identical stage owners in the identical order (ECOS-B:3 V4). **Ownership verdict: distinct responsibilities (execution vs inspection), one shared chain — no authority competition.** The W-B owner deliberately re-uses rather than re-implements the stage owners.

### O-5 — Ingestion-surface ownership (two surfaces, distinct responsibilities — no competition)

| Surface | Owner | Responsibility | Terminus |
|---|---|---|---|
| P-1 Chord-source surface | `chord.bootstrap` bridge + stage owners (O-3) | Compilation: Chord source → CanonicalScena | `CanonicalScena` |
| P-2 Scena-payload surface | `chorais/execution/discovery.py` (`RuntimeRegistryHubBuilder` L1037–1201, build L2673–2683; `RegistryExtensionLoader` L660–662) + `chorais/scena/ingestion.py` (`create_scena` L54–64, `ingest_scena_payload` L117–127) + `chorais/scena/registry.py` (`ingest_scena` L196–198) | Registry lifecycle: scena payloads (stdlib/workspace/plugin/runtime) → registry (X.8.1.L chain) | `ScenaRegistry` entries |

The surfaces have **no shared stage and no shared owner**; they meet only in the canonical world. Ownership verdict: distinct responsibilities (compilation vs registry lifecycle), no competition. Whether O2 requires a unified boundary across both is an ECOS-B:5 question.

### O-6 — Execution-spine ownership (AO-3)

`chord/bootstrap/run_chord.py` (X.5.4.10.C, L1–14) owns the official source-to-runtime entries (`run_chord_file`/`run_chord_source`); `chorais/runtime/*` owns the runtime loop, context, and plan machinery the spine composes (`build_runtime_context`, `ExecutablePlanBuilder`, `StageExecutor` — imports at run_chord.py L26–60). Consumers per ECOS-B:3 (CLIs, chord_executor, test-runner, onboarding, sutarti delegation). Single owner; the advisory routing surface explicitly defers to it (`chorais/runtime/scena_persona_builder.py` L96–98 — "the execution spine (run_chord_source) re-derives the chain").

### O-7 — Entry-point ownership map (distribution console scripts, `pyproject.toml` L22–31)

| Script | Owner module | Lowering-estate role |
|---|---|---|
| `chord` | `chord.cli:main` | Source-side CLI: run/visualise/fmt/lint/graph/explain/inspect/inheritance/config — W-B and stage-owner consumer |
| `chord-sanity` | `chord.tools.chord_sanity:main` | Round-trip checker — P-3 executed tooling |
| `chord-test-all` | `chord.tools.chord_test_runner:main` | Test-runner scaffold — spine/bridge consumer |
| `chorais` | `chorais.cli.main:main` | Runtime CLI — spine + bridge consumer (`run_chord_file`, `chord_to_scena`) |
| `chorais-web` | `chorais.web.standalone_cli:main` | Web CLI — outside the lowering estate (boundary) |
| `sutarti` | `sutarti.cli.main:main` | Delegation consumer (B-R8 boundary) |
| `ensemble` | `ensemble.cli.main:main` | Onboarding/LSP tooling — W-B + spine consumer |
| `cognition`, `cognition-ui` | `cognition.*` | Cognition domain — outside the lowering estate (R-G codec boundary) |

Also observed: repo-root `_diag_golden.py` — a one-off diagnostic script (spine consumer) with no package owner; recorded as an observation only.

### O-8 — Dormant/retired estate ownership (record-only; no analysis per authority direction)

| Estate | Location | Recorded owner-of-record | Note |
|---|---|---|---|
| Versioning lowering stubs (P-6) | `chorais/execution/versioning.py` L70–146 | `chorais/execution` — execution-side **versioning** responsibility | Carries lowering names; owns no lowering; naming-overlap only |
| Upgrade chain (P-5) | `chord/upgrade/minor_to_major.py` | `chord/upgrade` owns the module | Production entry/owner unlocated (U1) |
| Minor-chord expander (P-8) | `chord/expander.py` | `chord` package root module | Test-exercised only |
| Unreferenced sanity module (ECOS-B:2 F2.4) | `chord/lowering/inheritance_sanity.py` | Inside the authority directory | Docstring claims auto-invocation; zero imports — recorded, unresolved (U-carry) |
| pipeline_v2 (P-7) | `archive/retired/chord/pipeline_v2/` | None live — archived estate | RET-1 retirement already executed and recorded; **no further analysis here** |
| Misc archive remnants | `archive/inheritance.py`; `archive/ecosystem-legacy/lsp/server.py` (retired LSP copy consuming W-B); `archive/{pre_x144,consolidated,move,snapshots,…}` | None live | Record-only |

### O-9 — The two expansion estates (distinct responsibilities)

| Estate | Owner | Responsibility |
|---|---|---|
| `chord/expansion/engine.py` (`apply_expansions`, L477+) | `chord/expansion` — source-side | Expansion directives over Effective IR; production consumer = upgrade chain only (`chord/upgrade/minor_to_major.py` L195–200) |
| `chorais/scena/expansion/` (`expand_scena`) | `chorais/scena` — canonical-side | Chain stage 6 of the lowering pipeline (P-1) |

Different stages, different owners, no shared machinery — no competition.

## 5. Ownership-Competition Assessment (census-level; BQ-1 remains ECOS-B:5)

**No ownership competition exists in the lowering estate.** Every route, stage, seam, and estate enumerated by ECOS-B:2/3 has exactly one owner of record, and every seam separates distinct responsibilities:

| Seam | Sides | Verdict |
|---|---|---|
| Package boundary chord ↔ chorais | source-side compiler ↔ canonical/runtime | One direction of ownership handoff per travel direction; two import crossings only (O-3) |
| W-A ↔ W-B | execution-path lowering ↔ read-only inspection | Distinct responsibilities, shared chain (O-4) |
| P-1 ↔ P-2 | compilation ↔ registry lifecycle | Distinct responsibilities, meet only in the canonical world (O-5) |
| Lowering ↔ raising/emission | forward ↔ reverse direction | Same package side (chord), distinct modules (O-3, P-3/P-4) |
| Lowering estate ↔ consumers (CLI/LSP/test-runner/sutarti/ensemble) | owner ↔ consumer | All consumers route through owner entry points (O-7; ECOS-B:3 P-10) |
| Lowering-named non-owners (versioning stubs, expander) | naming ↔ authority | Names overlap; ownership does not (O-8) |

The single ambiguities found are ownership *gaps*, not competitions: the upgrade chain's production entry (U1) and the unreferenced `inheritance_sanity.py` inside the authority directory (ECOS-B:2 U1). Both are carried, not adjudicated.

## 6. Consistency Verification

| # | Check | Result |
|---|---|---|
| V1 | Ownership map vs ECOS-B:2 authority inventory | AGREE — the authority directory, chain, and spine each have the owners ECOS-B:2's evidence implied; AO-2 self-declaration is the sole code-level AO anchor, AO-1/AO-3 come from the ECOS-A baseline record (§3) |
| V2 | Ownership map vs ECOS-B:3 path census | AGREE — every path P-1…P-10 maps to exactly one owner of record (§4 O-3…O-9) |
| V3 | Seam claims vs import evidence | AGREE — two documented crossings (bridge→chorais.scena; chorais→bootstrap spine), both import-verified in ECOS-B:2/3 |
| V4 | Entry-point map vs distribution config | AGREE — console scripts (pyproject L22–31) match the consumer map of ECOS-B:3 |
| V5 | Authority-direction compliance | MET — no retirement analysis and no archive-candidate analysis performed; deferred surfaces listed record-only (§8) |
| V6 | B-R8 boundary discipline | AGREE — sutarti/cognition/web recorded as boundaries; no domain absorbed |

## 7. Deliberate Unknowns

| # | Unknown | Resolution path |
|---|---|---|
| U1 | Production owner/entry of the upgrade chain (P-5): module owner is `chord/upgrade`, but no production caller located — owner of the *operational* path unknown | Carried to ECOS-B:5 as census context |
| U2 | Dynamic-dispatch reachability of dormant paths (carried from ECOS-B:2 U4 / ECOS-B:3 U2) | Recorded `Unknown` |
| U3 | Functional freshness — static survey; ownership claims rest on import/wiring evidence, not runs | ECOS-A F-5 freshness rule applies to any execution-touching surface |
| U4 | Whether the chord/chorais internal package split is the intended ownership boundary for "one lowering pipeline" under O2 — the distribution itself is unified (O-1), but O2's meaning is definitional | ECOS-B:5 (B-R2 mandatory opening scope) |

## 8. Deferred to ECOS-B:5 (recorded verbatim authority direction, 2026-10-19)

> "Do not begin retirement analysis yet. Do not begin archive-candidate analysis yet. Carry those questions into ECOS-B:5 after ownership has been established."

Surfaces **identified but deliberately not analysed, classified, or recommended** in this record — handed to ECOS-B:5 as its post-ownership agenda:

1. **Retirement-candidate surfaces:** dormant paths P-5 (upgrade chain), P-6 (versioning stubs), P-8 (minor-chord expander); the unreferenced authority-directory module `chord/lowering/inheritance_sanity.py` (ECOS-B:2 F2.4).
2. **Archive-candidate surfaces:** `archive/inheritance.py`; `archive/ecosystem-legacy/lsp/server.py`; the already-retired `archive/retired/chord/pipeline_v2/` estate (any residual action question); other `archive/` holdings (`pre_x144`, `consolidated`, `move`, `snapshots`, `tools-v1`, …).
3. **Related ownership questions ECOS-B:5 may take up:** the repo-root `_diag_golden.py` script; the W-A/W-B wiring duality (single wiring vs two, from an ownership-simplification standpoint — analysis, not assumption, deferred).

No retirement or archive action is recommended, assumed, or authorised by this record (B-R3 bars retirement assumptions; the Authority direction above bars the analysis itself until ECOS-B:5).

## 9. Census Verdict

**CONFIRMED: the lowering estate has a complete, uncontested ownership map.** One distribution (O-1); two internal package sides with exactly two documented seam crossings (O-3); distinct responsibilities at every seam — execution vs inspection (O-4), compilation vs registry lifecycle (O-5), forward vs reverse direction, owner vs consumers (O-7); execution spine single-owned (O-6); dormant/retired estates record-only (O-8); no authority competition anywhere in the estate. Ownership gaps (not competitions) are recorded as U1 and the `inheritance_sanity.py` carry-over. **BQ-1 is not answered here** — ECOS-B:5 now owns: the O2 interpretation (B-R2), BQ-1 (B-R5), the B-R4 per-stream C-1/C-2/C-3 classification, and the Authority-deferred retirement/archive-candidate agenda (§8).

## 10. Follow-On

- ECOS-B:5 — O2 Interpretation Assessment: consume O-1/O-3/O-4/O-5 (unified distribution; two-package chain; wiring duality; dual ingestion surfaces), §5 (no competition), §8 (deferred retirement/archive agenda), and the O2 clause mapping from ECOS-B:3 §5.3 — deliver BQ-1 and the per-stream classifications.
- Session-log entry: `session-log.md` §6 records this unit's completion.

*End of ECOS-B:4 record.*