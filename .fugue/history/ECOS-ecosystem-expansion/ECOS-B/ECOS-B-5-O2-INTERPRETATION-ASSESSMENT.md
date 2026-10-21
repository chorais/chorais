# ECOS-B:5 — O2 Interpretation Assessment

```text
Work unit:      ECOS-B:5 (canonical identifier, FM-M2 / ruling B-R7)
Friendly name:  O2 Interpretation Assessment
Tranche:        ECOS-B — Lowering Pipeline Unification (DECOR-ECOS.2, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-19
Session:        ECOS-B-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Authority Classification, and Lowering Assessment
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** read-only, evidence-first, classification-first assessment — no code changes, no retirement executed, no archiving performed, no work units created, no ADR amendments, no programme-close questions answered, no XM8 ownership change (authority non-goals, §15). Consumes ECOS-B:1–4 as the evidential basis (authority direction verbatim, §3). Separates Facts (§4), Interpretation (§5–§7), and Recommendations (§9–§11, §14). Nothing is commissioned by this record; all classifications and recommendations await authority review. Standing pauses unchanged (A1); ECOS-A records protected, cited by `path + locator` only; B-R8 domains observed as boundaries only; suite untouched (nothing executed, suite-green clause not exercised).

---

## 1. Purpose of This Work Unit

ECOS-B:5 converts the three opening censuses (ECOS-B:2 authorities, ECOS-B:3 paths, ECOS-B:4 ownership) plus supplementary evidence obtained this session into the nine authority-mandated deliverables:

| # | Deliverable | Section |
|---|---|---|
| 1 | O2 interpretation — what "One Lowering Pipeline" actually means | §5 |
| 2 | BQ-1 answer — authority / implementation / ownership-boundary / already-satisfied / combination | §6 |
| 3 | C-1 Round-trip evidence programme — classification | §7.1 |
| 4 | C-2 Provenance-carriage generalisation — classification | §7.2 |
| 5 | C-3 Digest-posture completion — classification | §7.3 |
| 6 | Dormancy assessment — P-5, P-6, P-8, `inheritance_sanity.py` (7 questions each) | §8 |
| 7 | Retirement assessment — KEEP / RETAIN PENDING / RETIRE CANDIDATE / UNKNOWN | §9 |
| 8 | Archive assessment — preservation doctrine and suitability | §10 |
| 9 | Recommended disposition map | §11 |

This unit interprets and classifies only. It decides nothing and executes nothing.

## 2. Method — Evidence Consumed (read-only, with locators)

1. **Seeds:** ECOS-B:1 (mandate), ECOS-B:2 (`ECOS-B-2-LOWERING-AUTHORITY-INVENTORY.md` §4 F1–F9, §5), ECOS-B:3 (`ECOS-B-3-LOWERING-PATH-CENSUS.md` §4 P-1–P-10, §5), ECOS-B:4 (`ECOS-B-4-LOWERING-OWNERSHIP-CENSUS.md` §4 O-1–O-9, §5, §8 deferred agenda).
2. **Supplementary locators obtained this session (fresh reads/greps, 2026-10-19):** the four deferred dormancy surfaces (E-1…E-4); the round-trip corpus and `chord-sanity` tooling (E-5); the provenance-carriage estate, K.5-Q3 enforcement surfaces and test suites (E-6); the digest-posture record chain incl. the located ADR-0078 (E-7); distribution/entry-point facts restated from ECOS-B:4 (E-8). Repo-wide greps for `inheritance_sanity|InheritanceSanityChecker`, `upgrade_minor_to_major|emit_major_chord_canonical`, `MinorChordParser|chord.expander`, `lower_scena_to_ir|lower_ir_to_effective_ir|VersionedExecutionContext|resolve_abyss_ref_version|rewrite_abyss_refs_in_context|create_versioned_execution_context`, `scena_provenance`, `x8c1|x5004`, `persona_provenance|K.5-Q3`.

## 3. Recorded Baseline Expectation (verbatim basis)

> O2: "One lowering pipeline — deterministic, round-tripable, per-surface provenance preserved" — `programme-completion-model.md` §2 (L24). UNSATISFIED at programme level (`ECOS-A/closure-record.md` §10, L141–143).
>
> BQ-1 (B-R5, mandatory): "Does O2 represent an authority problem or an implementation problem?" — extended by authority direction to options A authority / B implementation / C ownership-boundary / D already materially satisfied / E combination.
>
> ECOS-A baseline: "Single lowering authority `chord/lowering/` … Single semantic authority `chord/ir/types.py` (AO-1) and single execution spine (AO-3)" (`ECOS-A/BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` §9.2, L185–186); "single-path (one entry, one lowering authority, one execution spine — re-verified fresh)" (§13, L261).
>
> Authority direction (2026-10-19, verbatim): "ECOS-B:1 through ECOS-B:4 are accepted as the evidential basis for ECOS-B:5." … "No code changes are authorised during the assessment." … "No surface may be classified as retire candidate solely because: it is dormant, it is old, it has zero imports. Ownership and purpose evidence must be considered." … "Retire by preservation not retire by deletion. with the original path structure maintained under archive/retired/ so the ownership, history, and retrieval story remain intact."

## 4. Facts — Supplementary Evidence Obtained (2026-10-19)

### E-1 — `chord/lowering/inheritance_sanity.py` (the deferred authority-directory module)

- **F-E1.1** Module docstring L1–12: "Inheritance Sanity Checks and Validators (H.3.4)"; claims "Runs automatically after ScenaMerger and before EffectiveIRBuilder" (L11). Sole code import is `chord.ir.types` (L18); the module is self-contained apart from that.
- **F-E1.2** Zero live references: repo-wide grep for `inheritance_sanity|InheritanceSanityChecker|InheritanceSanityIssue` across all `.py` files matches **only the module itself** — no import, no test, no CLI consumer anywhere in the live tree. (Corroborates ECOS-B:2 F2.4 and ECOS-B:4 O-8.)
- **F-E1.3** Delivery history: H.3.4 "Inheritance Diagnostics & CLI Integration" recorded **COMPLETE 2026-09-18, 61/61 tests passing** (`.fugue/history/HITL-3/batch-H/HITL-3-BATCH-H.3.4-IMPLEMENTATION-COMPLETE.md` L1–6). H.3.4 deliverables (L59–68): sanity checks implemented at `chord/lowering/inheritance_sanity.py` (L60); **governance inspector** implemented at `chord/lowering/inheritance_inspector.py` (L61); CLI integration deliverable is the **inspect** flag family `chord inspect scena|assembly --origins|--inheritance|--conflicts|--traces` (L18, L64) — wired to the inspector, never to the sanity checker.
- **F-E1.4** Batch I deviation report §2.4 "CLI tests missing" (`.fugue/history/HITL-3/batch-I/HITL-3-BATCH-I-SESSION-LOG.md` L75–80): H.3.4 CLI inheritance tests deferred — "Recorded as a known gap; may be revisited."
- **F-E1.5** The live inheritance feature suite exercises the executed chain, not the sanity module: `tests/test_h3_inheritance.py` L1–5 imports `parse_chord_text`, `IRBuilder`, `EffectiveIRBuilder`, `raise_chord_file` — no `inheritance_sanity` import.

### E-2 — `chorais/execution/versioning.py` (P-6, versioning lowering stubs)

- **F-E2.1** Module docstring L1–9: "Phase 8B.3 Runtime Versioning Integration" — versioned execution context, version-aware node execution/replay. Imports tie it to the NATOS/Abyss domain (`chorais.natos.versioning_enforcement` L14–18, `chorais.natos.abyss` L19–23).
- **F-E2.2** The lowering-named functions are literal passthrough placeholders: `lower_scena_to_ir` (L73–90), `lower_ir_to_effective_ir` (L93–110) dispatch to `_lower_scena_v1` L113–117 ("For now, return scena as-is (placeholder) / In real implementation, would call existing lowering logic"), `_lower_scena_v2` L120–128, `_lower_ir_to_effective_v1` L131–135 (same placeholder comment), `_lower_ir_to_effective_v2` L138–146. They wrap dicts with version metadata; they do not call the canonical chain.
- **F-E2.3** The non-lowering functions: `resolve_abyss_ref_version` L153–163, `rewrite_abyss_refs_in_context` L200–210, `create_versioned_execution_context` L231–247, `negotiate_execution_version` L274–284; `__all__` L296–304.
- **F-E2.4** Sole consumer: `chorais/tests/unit/test_phase8b_runtime_versioning.py` L14–24 imports the entire API; repo-wide grep finds no other consumer. No production caller exists.
- **F-E2.5** Domain status: Batch F "NatosEnvelope Specification & Implementation" (2026-09-08) built "schema, converters, wrapper, versioning, abyss schema and command modules … and present; the handler→converter wiring never landed (audit-time 'Ready' claims contradicted by live plain-dict output). Abyss today = reference grammar + CLI tooling + governance scanning; deep storage/routing test-only." (`.fugue/history/HITL-3/Batch-M/session-log.md` L3752–3756.)

### E-3 — `chord/upgrade/minor_to_major.py` (P-5, upgrade path)

- **F-E3.1** Module purpose L1–20: minor→major Chord source migration — imports `emit_canonical` (chord.emitter L7), `apply_expansions` (chord.expansion.engine L8), `EffectiveIRBuilder` (L9), `IRValidator` (L20); `MinorChordUpgradeError` family L41–50; `upgrade_minor_to_major` L169+, `emit_major_chord_canonical` L162–166; `__all__` L225–230. Package API re-exported by `chord/upgrade/__init__.py` L1–18.
- **F-E3.2** Reachability: test-exercised only — `chorais/tests/unit/test_minor_to_major_upgrade.py` L26–31 and `chorais/tests/unit/test_expansion_regression_suite.py` L30–34 (assertion use L301). Repo-wide grep finds **no production consumer** of `upgrade_minor_to_major`/`emit_major_chord_canonical` outside the package's own re-export. (Matches ECOS-B:3 P-5 "production wiring: none located (U1)" and ECOS-B:4 O-8/U1.)
- **F-E3.3** XM8 pin context: the Batch-M repin script lists `chord/upgrade/minor_to_major.py` among pinned paths (`.fugue/history/HITL-3/Batch-M/xm8-repin-m21.py` L60–64) — retirement of this file would perturb XM8 freeze-manifest pinning. (Examined excerpt only; full-manifest coverage unknown — U4.)

### E-4 — `chord/expander.py` (P-8, minor-chord expander)

- **F-E4.1** Module purpose L1–7: "Minor→Full Chord expansion system … using deterministic defaults." `MinorChordExpander` L16–17; consumes the live defaults subsystem (`from chord.defaults import get_defaults, DefaultProfiles` L13); `MinorChordParser` L238.
- **F-E4.2** Reachability: sole direct consumer is `chorais/tests/test_hitl_2_batch_e_defaults.py` L20 (`MinorChordExpander, MinorChordParser`); repo-wide grep finds no production import of `chord.expander`. The **defaults subsystem it belongs to is live**: `chord/cli_helpers/config_commands.py` L23 imports `get_defaults` for the CLI config commands.
- **F-E4.3** No alternative expander exists (no competing minor→full expansion surface found).

### E-5 — Round-trip corpus and tooling (C-1 basis)

- **F-E5.1** `chord/tools/chord_sanity.py` L1–16: "Validates Chord files through complete round-trip: parse → AST → IR → EffectiveIR → raise → re-parse. Ensures syntax correctness and semantic equivalence before/after round-trip" (L5–6); scena mode does "full scena round-trip with EffectiveIR comparison" (L9). Published as console script `chord-sanity` (`pyproject.toml` L24).
- **F-E5.2** Dedicated round-trip suites in the live tree: `tests/test_roundtrip_g2b.py`, `tests/test_roundtrip_validation_g26.py`. Stage/golden corpus: `tests/test_g2c_implicit_metadata.py`, `tests/test_g2d_semantic_auditor.py`, `tests/test_g3_parallel_aggregate.py`, `tests/test_g4_with_blocks.py`, `tests/test_g5_timeout_semantics.py`; raising/inheritance corpus: `tests/test_h3_inheritance.py` (E-1.5), `tests/test_scena_h3_merge.py`; runtime-hydration corpus `tests/test_hitl_3_batch_k_runtime_hydration.py`; persona-provenance suite `tests/unit/test_persona_provenance_k5.py` (E-6.4).
- **F-E5.3** P-3 (raising) and P-4 (emission) are **EXECUTED** with located production wiring (ECOS-B:3 §4 P-3/P-4, §4 census summary L102–103); the raising module self-describes as "the inverse of lowering (IRBuilder)" (ECOS-B:2 F3, `chord/ir/raising.py` L1–11).
- **F-E5.4** Determinism clause grounding: golden determinism tests exist for P-1 (`test_golden_ingestion.py` L77–84, X107/X108 double-run determinism — ECOS-B:3 §5.3).

### E-6 — Provenance-carriage estate (C-2 basis)

- **F-E6.1** Executed bridge-level carriage: `chord/bootstrap/chord_to_scena.py` L45 imports `from chord.lowering.scena_provenance import build_canonical_provenance` — the ECOS-A WU-8 provenance carriage is wired into the executed lowering bridge (ECOS-B:2 F2.1; AO-2 self-declaration at `scena_provenance.py` L7–8).
- **F-E6.2** Enforcement surfaces are the **three persona exits** (K.5-Q3): `chord/ir/types.py` L64–68 ("enforcement (strip) is applied solely at the three persona exits; assembly/cluster/scena envelopes receive tags but are ECOS-scoped"), L211–215 (helpers), L225–228 (`tag_derived`), L231–233 (`tag_derived_mapping`), L236–244 (`strip_injected_values` docstring: applied at `build_effective_persona`, `raise_persona_to_chord`, `RuntimeHydrationLayer`); `chord/ir/effective_builder.py` L2183–2187 (`_strip_envelope_injected` — "Applied ONLY at the [persona boundary]"), L2247–2251; `chord/ir/raising.py` L100–104; `chorais/runtime/hydration.py` L17–21, L730–734, L775–781 ("defensive — nothing injects today").
- **F-E6.3** The **envelope exits are the open remainder**: assembly/cluster/scena envelopes receive tags but are NOT stripped — "their unification/enforcement is ECOS-scoped, K.5-Q3" (`chord/ir/types.py` L239–242; recorded at ECOS-B:3 §5.3).
- **F-E6.4** Test coverage: persona-exit enforcement is suite-covered (`tests/unit/test_persona_provenance_k5.py` L12–16 — "K.5-Q3 (enforcement surface): injected-strip applies at the three persona exits only"); WU-8 contract evidence suite `tests/unit/test_wu8_contract_completion_x8c1.py` L1–2, L42–46; golden pinning `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` L109–113 ("golden_ingestion/x5004 pin that [the governed canonical form]"; diagnostic fingerprint drift recorded as Expected Pin Drift, AD-10 precedent, reconciliation deferred to programme-close per E3).
- **F-E6.5** Runtime-side provenance-chain surfaces exist and are wired (record, not gap): `chorais/execution/hub.py` L2625–2650 (`record_/get_scena_provenance_chain`), `chorais/lsp/scena_handlers.py` L24–28, L55–63 (`scena/provenance` LSP method), `chorais/execution/runtime_evaluator_invocation.py` L615–625 (`scena_provenance` metadata field), `chorais/runtime/scena_executor.py` L1914–1918 (`_build_provenance_chain`).

### E-7 — Digest posture (C-3 basis)

- **F-E7.1** ADR-0078 located: `docs/adr/0078-effective-ir-v2.md` — "ADR-0078: EffectiveIR v2 Semantic Contract"; **"Status: RATIFIED (conditioned) — ratified 2026-10-16 by figurativelycthulhu (Tech Lead) at the ECOS-A ADR-0078 disposition checkpoint"** (L5). *(Correction to the prior session's working note: the ADR file exists under `docs/adr/`; the earlier "not found" observation was a search artifact.)*
- **F-E7.2** Ratification conditioning detail (recorded in ECOS-A evidence): "ADR-0078 ratified conditioned on C1–C5 with digest posture **option (b)** — erasure-free carriers, then digest-over-v2; dual L1 digests not adopted" (`ECOS-A/BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` §4, L72, citing ECOS-A session-log L313).
- **F-E7.3** Executed-path implementation evidence: WU-6 wired the lossless digest chain into the executed advance — D2 (predicate kind/expression/raw + priority in every executed transition vector) and D3 (ordering digests hash authored-order derivation) verified (assessment §4, L70–71); WU-8 provenance excluded from `to_dict()`/`serialise()`/`structure_hash()`/`compute_hash()`, canonical goldens byte-identical, provenance digests deterministic (§4, L73); WU-9 O5 zero wall-clock leak into hashed identity surfaces (§4, L74).
- **F-E7.4** Tranche-level verdict: "ADR-0078's executed-path obligations are implemented and evidenced … No capability gap was found that evidence ties to the executed path" (assessment §13, L261); capability area 1 Evidenced, fresh-verified 2026-10-19 (§1 table L23; §13 L248).
- **F-E7.5** XM8 refreeze ownership: "no refreeze, no tranche-level action, programme-close owns reconciliation and the manifest drop" (assessment §10 Q1, L199–200) — a programme-close sequencing matter, not an ECOS-B implementation item.

### E-8 — Distribution and entry-point facts (restated from ECOS-B:4 with locators)

- Single distribution `chorus-runtime` (`pyproject.toml` L6–8); chord/chorais are internal packages of one artifact (L33–34); console-script matrix L22–31 (chord, chord-sanity, chord-test-all, chorais, chorais-web, sutarti, ensemble, cognition, cognition-ui); `archive/` excluded from pytest collection, "archive/ holds retired RET-1 estate copies" (L37–38). ECOS-B:4 O-1, O-7; ownership competition: **none** (ECOS-B:4 §5, L128–141); the two ingestion surfaces "meet only in the canonical world" and "Whether O2 requires a unified boundary across both is an ECOS-B:5 question" (O-5, L80–87).

## 5. Deliverable 1 — O2 Interpretation

**Facts basis:** E-1…E-8, ECOS-B:2 §4/§5, ECOS-B:3 §4/§5, ECOS-B:4 §4/§5.

**Interpretation** — the six readings the authority required evaluated against the evidence:

| Reading | Verdict | Evidence |
|---|---|---|
| One authority | **Already holds.** A single lowering authority (`chord/lowering/` + the bootstrap bridge) exists; no competing lowering authority anywhere in the live tree | ECOS-B:2 §5 (L117–127); ECOS-B:4 §5 |
| One implementation | **Already holds for the executed estate.** One 7-stage chain with identical stage owners; both wirings (W-A execution, W-B inspection) assemble the identical sequence. The only other lowering-named code (P-6) is placeholder passthroughs that implement no lowering | ECOS-B:3 §5.1, P-1, P-6; ECOS-B:4 O-4 |
| One canonical route | **Already holds for execution.** Every executed consumer (CLI chord, chorais CLI, chord_executor, LSP, test-runner, ensemble onboarding, sutarti delegation) routes through the bridge/spine. W-B is a read-only inspection projection of the same chain — not a second lowering route | ECOS-B:2 F4; ECOS-B:3 §4 P-1, §4 summary L100; ECOS-B:4 O-4, O-6 |
| One ownership model | **Already holds.** Complete, uncontested ownership map; exactly two documented seam crossings; distinct responsibilities at every seam; zero ownership competition | ECOS-B:4 §5 (L128–141), O-3, O-7, O-9 |
| One ingestion boundary | **Not supported as an O2 requirement.** Two ingestion surfaces exist (P-1 Chord-source compilation; P-2 scena-payload registry lifecycle) meeting only in the canonical world — but P-2 performs **no Chord lowering** (ECOS-B:3 P-2 "non-Chord-lowering"). Under O2's clause text ("One lowering pipeline"), a unified *lowering* ingestion boundary already holds; unifying P-1/P-2 would be a broader canonical-registry architecture matter (ECOS-C territory, O3) | ECOS-B:4 O-5; ECOS-B:3 P-2, §5.2 |
| One distribution-level pipeline | **Already holds.** One distribution artifact (`chorus-runtime`) ships the entire estate; the chord/chorais package split is internal modularity, not a product boundary | E-8; ECOS-B:4 O-1 |

**The most strongly evidence-supported interpretation of O2:**

> **One authoritative lowering chain, inside one authority directory, shipped in one distribution, under one uncontested ownership model — deterministic and round-tripable (both already evidenced), with per-surface provenance preserved (the one clause with a genuine, bounded gap).**

Under this reading, four of O2's constituent properties are already materially satisfied and evidenced; the *deterministic* clause is evidenced (E-5.4); the *round-tripable* clause is evidenced (E-5.1–E-5.3); the *per-surface provenance preserved* clause is **partially evidenced** — bridge-level carriage is executed (E-6.1) and persona exits are enforced and tested (E-6.2, E-6.4), while envelope exits (assembly/cluster/scena) receive tags without stripping (E-6.3). O2 therefore does not require new lowering machinery; its remaining substance is the provenance-envelope remainder plus interpretive recording of the two-surface ingestion model.

## 6. Deliverable 2 — BQ-1 Answer

**Facts:** one lowering authority, no authority competition (ECOS-B:2 §5); one executed chain, two wirings with distinct responsibilities (ECOS-B:3 §5.1; ECOS-B:4 O-4); zero ownership competition, gaps only (ECOS-B:4 §5); two ingestion surfaces with distinct responsibilities meeting in the canonical world (O-5); one distribution (O-1); deterministic/round-trip evidence present (E-5); provenance enforcement present at persona exits, absent at envelope exits (E-6.2/E-6.3); digest posture ratified and implemented on the executed path (E-7).

**Interpretation (the answer):** **BQ-1 = E — a combination, dominated by D.**

| Option | Disposition |
|---|---|
| A. Authority problem | **Affirmatively negated.** No competing lowering authority exists; ECOS-A's lesson (apparent duplication ≠ authority conflict) held under direct census: every apparent duplicate classified non-authority (versioning stubs, expander, sanity module, retired v2) |
| B. Implementation problem | **Only in a small, bounded residue** — the K.5-Q3 envelope-exit provenance remainder (C-2). No other lowering implementation gap is evidenced |
| C. Ownership-boundary problem | **Only as clarification, not conflict.** The P-1/P-2 duality is two distinct responsibilities meeting in the canonical world — a recording/interpretation matter (O-5), not a contested boundary |
| D. Already materially satisfied | **The dominant character.** One authority, one chain, one ownership model, one distribution, deterministic, round-tripable — all evidenced. O2 is closer to satisfied than the completion model's UNSATISFIED row suggests; the row is accurate at programme level only because the provenance clause remains open and the satisfaction claim is an authority act at tranche closure |
| E. Combination | **Selected** — D dominant, C as clarification, B as small residue, A negated |

**Recommendation:** record BQ-1 = E (D-dominant) as the opening answer; let it gate all downstream commissioning (per B-R5, no implementation work may be commissioned until this answer exists — it now does).

## 7. Deliverables 3–5 — C-Stream Classifications

Per B-R4 these are **potential outcomes, not opening assumptions**; classification commissions nothing.

### 7.1 C-1 — Round-trip evidence programme → **Already Satisfied**

- **Facts:** raising (P-3) and emission (P-4) are EXECUTED with located production wiring (E-5.3); `chord-sanity` performs the complete round-trip with EffectiveIR comparison as a published console script (E-5.1); a dedicated live corpus exists (`test_roundtrip_g2b`, `test_roundtrip_validation_g26`, g2c/g2d/g3/g4/g5 stage suites, h3 raising/inheritance suites, batch-K hydration suite — E-5.2); determinism of the executed chain is golden-pinned (E-5.4).
- **Interpretation:** what C-1 hypothesised — "a round-trip evidence programme is needed" — already exists as delivered tooling plus a standing corpus. No new programme is required.
- **Recommendation:** tranche closure should cite the existing corpus and `chord-sanity` as the round-trip evidence posture; commission nothing.

### 7.2 C-2 — Provenance-carriage generalisation → **Partially Required**

- **Facts:** bridge-level per-surface provenance is delivered and executed (WU-8 carriage wired at the bridge — E-6.1); provenance is excluded from canonical identity by design (E-7.3); persona-exit enforcement is wired at all three exits and suite-covered (E-6.2, E-6.4); envelope exits receive tags but do not strip, explicitly deferred as "ECOS-scoped, K.5-Q3" (E-6.3); runtime provenance-chain surfaces exist and are wired (E-6.5).
- **Interpretation:** the generalisation is partially delivered — the carried (executed) surface and the persona exits are done; the assembly/cluster/scena envelope exits are the open remainder. Under the evidence-supported O2 reading (§5), this remainder is the one clause of O2 with genuine open substance.
- **Recommendation:** a **narrowed-scope follow-up** — envelope-exit enforcement (K.5-Q3 unification) — is the sole implementation-sized candidate this assessment supports. Authority decides: commission as an ECOS-B work unit, or route to a successor frame. Nothing is commissioned by this record.

### 7.3 C-3 — Digest-posture completion → **Already Satisfied**

- **Facts:** ADR-0078 is RATIFIED (conditioned) at `docs/adr/0078-effective-ir-v2.md` L5 (E-7.1); the conditioning (C1–C5 with digest posture option (b)) is recorded in ECOS-A evidence (E-7.2); the executed-path obligations are implemented and evidenced — WU-6 D2/D3, WU-8 exclusion, WU-9 O5 (E-7.3); the tranche capability verdict found no executed-path gap (E-7.4).
- **Interpretation:** the digest posture is complete for the executed path. The remaining XM8 freeze-manifest reconciliation is a **programme-close** sequencing matter with a recorded owner (E-7.5) — not a C-3 implementation item, and out of ECOS-B scope under B-R8.
- **Recommendation:** closure cites ADR-0078 + ECOS-A evidence; XM8 refreeze stays with programme-close. Commission nothing.

## 8. Deliverable 6 — Dormancy Assessment

Seven questions per surface, answered from evidence (E-1…E-4 + census records). Dynamic-dispatch reachability is U2 everywhere (static survey).

### 8.1 P-5 — Upgrade chain (`chord/upgrade/minor_to_major.py`)

| Question | Answer | Evidence |
|---|---|---|
| Purpose | Minor→major Chord source migration (emitter + expansion + EffectiveIRBuilder + validator, error family) | E-3.1 |
| Owner | `chord/upgrade` (module + package API); production entry unlocated (U1/U3) | E-3.1–E-3.2; ECOS-B:4 O-8 |
| Reachable | Test-exercised (two unit suites); no production consumer | E-3.2 |
| Strategically retained | Plausibly — migration tooling in an ecosystem-expansion programme; live, maintained code | E-3.1; ECOS-B:3 P-5 |
| Superseded | No — no alternative minor→major migration path exists | E-3 (grep census) |
| Dormancy intentional | Unclear — live code, no recorded production entry (U1 carried) | ECOS-B:2/3/4 U1 |
| Future need | Unknown; XM8 pins the path, so removal would perturb freeze-manifest state | E-3.3 |

### 8.2 P-6 — Versioning lowering stubs (`chorais/execution/versioning.py`)

| Question | Answer | Evidence |
|---|---|---|
| Purpose | Phase 8B.3 runtime versioning integration (versioned execution context, envelope-versioned lowering stubs, Abyss ref handling) | E-2.1 |
| Owner | `chorais/execution` — execution-side versioning responsibility; owns no lowering (naming overlap only) | ECOS-B:4 O-8 |
| Reachable | Test-only; lowering functions are literal placeholders | E-2.2, E-2.4 |
| Strategically retained | Plausibly — tied to the Batch F NatosEnvelope/Abyss domain where handler→converter wiring never landed; roadmap clarity pending | E-2.1, E-2.5 |
| Superseded | Lowering *names* superseded by the canonical chain; the versioning-context machinery is not superseded (no alternative exists) | E-2.2; ECOS-B:2 F6 |
| Dormancy intentional | Effectively yes — recorded Batch F wiring deferral, documented in tranche history | E-2.5 |
| Future need | Unknown; pending Abyss/envelope-versioning roadmap (distributed substrate out of scope, B-R8) | E-2.5 |

### 8.3 P-8 — Minor-chord expander (`chord/expander.py`)

| Question | Answer | Evidence |
|---|---|---|
| Purpose | Minor→full chord expansion with deterministic defaults (defaults ergonomics family) | E-4.1 |
| Owner | `chord` package root module | E-4.1 |
| Reachable | Test-only directly; the defaults subsystem it consumes is live (CLI config commands) | E-4.2 |
| Strategically retained | Plausibly — ergonomics surface of a live subsystem (defaults registry + CLI config) | E-4.2 |
| Superseded | No alternative expander exists | E-4.3 |
| Dormancy intentional | Unclear; no retirement directive recorded | E-4 (grep census) |
| Future need | Unknown; ergonomics plausibly strategic for ecosystem onboarding | E-4.2 |

### 8.4 `chord/lowering/inheritance_sanity.py` (deferred authority-directory module)

| Question | Answer | Evidence |
|---|---|---|
| Purpose | H.3.4 inheritance sanity checks (chain validity, merge completeness, stage/transition/persona consistency) — delivered COMPLETE 2026-09-18, 61/61 batch-H tests | E-1.1, E-1.3 |
| Owner | Inside the authority directory `chord/lowering/` while performing no authority function | E-1.1; ECOS-B:2 F2.4; ECOS-B:4 O-8 |
| Reachable | **No — zero live references of any kind** (no import, no test, no CLI consumer) | E-1.2 |
| Strategically retained | **No evidence of strategy.** The subsystem goal H.3.4 served (inheritance diagnostics CLI integration) was met via the *inspector*, which is executed (ECOS-B:2 F2.3); the CLI integration deliverable was wired to the inspector, never the checker (E-1.3); the batch-I known gap concerns *inspector* CLI tests, not the checker (E-1.4); no recorded future-need statement names the checker | E-1.3, E-1.4 |
| Superseded | Not superseded in the strict sense — nothing else performs its exact check set (ECOS-B:2 F2.4); it is *delivered-but-never-wired*, with the adjacent inspector covering the operational need | E-1.2–E-1.3 |
| Dormancy intentional | **Contradicted by the module's own recorded intent** — its docstring claims automatic invocation (L11), which is false in the live tree (E-1.1 vs E-1.2). The dormancy is an unresolved historical artifact, not a documented posture | E-1.1, E-1.2 |
| Future need | None recorded. Residual risk: whether the executed builders enforce the same H.3.4 invariant set internally is unverified (U1) — retirement removes a callable invariant checker whose exact function nothing else performs | E-1.5; §13 U1 |

## 9. Deliverable 7 — Retirement Assessment

**Rule honored (authority direction, §3):** no surface is classified RETIRE CANDIDATE solely because it is dormant, old, or has zero imports — the single RETIRE CANDIDATE below rests on purpose + ownership evidence.

| Surface | Classification | Basis |
|---|---|---|
| P-1 lowering chain (+ P-2/P-3/P-4 executed paths) | **KEEP** | Executed authority and its round-trip counterparts; O2's living substance |
| P-5 upgrade chain | **RETAIN PENDING** | Live, test-exercised, plausibly strategic migration tooling; retirement would perturb XM8 pinning (E-3.3); U1/U3 entry question open |
| P-6 versioning stubs | **RETAIN PENDING** | Execution-side versioning responsibility; Batch F/Abyss roadmap clarity pending (E-2.5); not lowering despite names |
| P-8 minor-chord expander | **RETAIN PENDING** | Ergonomics surface of a live defaults subsystem; no supersession (E-4) |
| `chord/lowering/inheritance_sanity.py` | **RETIRE CANDIDATE** | Purpose + ownership evidence: delivered for an H.3.4 subsystem goal that was met via the executed inspector (E-1.3); never wired — zero references (E-1.2); dormancy contradicts its own docstring (E-1.1); no recorded future need; sits inside the authority directory generating apparent-duplication noise (ECOS-B:2 §5). **Residual risk note:** its exact H.3.4 invariant set is performed by nothing else (U1); if retired, preservation keeps it retrievable (§10) |
| `archive/inheritance.py`; `archive/ecosystem-legacy/lsp/server.py`; other archive holdings | **KEEP (as archived)** | Already retired/archived estates; no residual action evidenced (ECOS-B:2 F9; ECOS-B:4 O-8) |
| `archive/retired/chord/pipeline_v2/` | **KEEP (as retired)** | RET-1 retirement executed and recorded; archive verified intact (ECOS-A assessment E5; ECOS-B:2 F5) |
| Repo-root `_diag_golden.py` | **UNKNOWN (minor)** | One-off diagnostic script, no package owner (ECOS-B:4 O-7 note); no tranche action warranted; housekeeping at authority's discretion |

## 10. Deliverable 8 — Archive Assessment

**Doctrine (restated verbatim from authority direction and tranche charter):**

> Fugue retirement doctrine remains: **Copy → Verify → Archive → Then retire** — with full directory structure preserved under `archive/retired/`. For example: `chord/lowering/inheritance_sanity.py` → `archive/retired/chord/lowering/inheritance_sanity.py`, **not** `archive/retired/inheritance_sanity.py`. **Path preservation is mandatory.** Authority emphasis: *"Retire by preservation not retire by deletion"* — the original path structure is maintained under `archive/retired/` so the ownership, history, and retrieval story remain intact.

**Precedent:** the RET-1 precedent holds and is evidenced — the retired v2 estate lives at `archive/retired/chord/pipeline_v2/` with its full package structure (10 modules, ECOS-B:2 F5) and its tests at `archive/retired/tests/…` (ECOS-A assessment E5); collection exclusion is enforced at distribution level (`pyproject.toml` L37–38).

**Suitability — `chord/lowering/inheritance_sanity.py` (the sole RETIRE CANDIDATE): HIGH.**

- Copy: a single self-contained file (sole dependency `chord.ir.types`, L18) — one file to copy.
- Verify: repo-wide zero-reference check before and after copy (the check this assessment performed is repeatable; E-1.2).
- Archive: target `archive/retired/chord/lowering/inheritance_sanity.py` — **full directory structure preserved** per doctrine.
- Retire: remove from the live tree only after the archived copy is verified.
- Caveats for the eventual act: (a) verify XM8 freeze-manifest impact at execution time (U4); (b) the batch-H delivery record and this assessment's locators travel with the archive decision as the history/retrieval story; (c) no other RETIRE CANDIDATE exists, so no other archive work is in scope.

No retirement or archiving is executed by this record. Any future act requires authority decision and proceeds under the doctrine above.

## 11. Deliverable 9 — Recommended Disposition Map

| Item | Classification | Recommended authority decision |
|---|---|---|
| BQ-1 | E (D-dominant) | Accept as the tranche's opening answer (§6) |
| O2 interpretation | One chain / one authority directory / one distribution / one ownership model — deterministic + round-tripable evidenced; provenance clause partially evidenced | Accept as the recorded interpretation; record the two-surface ingestion model rather than extending O2 to require P-1/P-2 unification (§5) |
| C-1 round-trip programme | Already Satisfied | No commissioning; cite existing corpus + `chord-sanity` at closure |
| C-2 provenance generalisation | Partially Required | Decide: commission the narrowed K.5-Q3 envelope-exit remainder as an ECOS-B work unit, or route it (successor frame / ECOS-C adjacency) |
| C-3 digest posture | Already Satisfied | No commissioning; XM8 refreeze remains programme-close owned |
| P-1/P-2/P-3/P-4 executed estate | KEEP | No action |
| P-5 upgrade chain | RETAIN PENDING | Retain; optionally direct a small future census of upgrade-path production entry (U3) |
| P-6 versioning stubs | RETAIN PENDING | Retain pending Abyss/envelope-versioning roadmap clarity |
| P-8 minor-chord expander | RETAIN PENDING | Retain; ergonomics surface of live defaults subsystem |
| `chord/lowering/inheritance_sanity.py` | RETIRE CANDIDATE | Decide retirement; if approved, execute only under the preservation doctrine (§10), after manifest-impact verification (U4) |
| Archived estates (v2, inheritance.py, ecosystem-legacy LSP, misc) | KEEP as archived | No action |
| `_diag_golden.py` | UNKNOWN (minor) | No tranche action; authority's discretion |

## 12. Consistency Verification

| # | Check | Result |
|---|---|---|
| V1 | O2 interpretation grounded only in ECOS-B:1–4 + locators verified this session | AGREE — every §5 row cites a census record or an E-item |
| V2 | BQ-1 answer separates Facts / Interpretation / Recommendation | MET (§6 structure) |
| V3 | C-classifications restricted to Required / Partially Required / Already Satisfied / Superseded; nothing commissioned | MET (§7; no work units created) |
| V4 | Retirement rule — no dormancy-only RETIRE CANDIDATE | MET — the single RETIRE CANDIDATE rests on purpose (goal met via inspector; never wired; no future need) + ownership (authority-directory noise) evidence (§8.4, §9) |
| V5 | Archive doctrine restated verbatim; recommended target preserves full directory structure | MET (§10) |
| V6 | All nine deliverables present | MET (§1 index maps 1–9 → §5–§11) |
| V7 | Non-goals — no retirement/archiving/code changes/WUs/ADR amendments/programme-close answers/XM8 ownership change | MET (§15) |
| V8 | All four deferred surfaces assessed on all seven questions | MET (§8.1–§8.4) |
| V9 | Classifications vs census records | AGREE — C-1/P-3/P-4 EXECUTED (ECOS-B:3); C-3/ECOS-A §13 verdict; RETAIN PENDING consistent with U1/U4 carries; RETIRE CANDIDATE consistent with ECOS-B:2 F2.4 + ECOS-B:4 O-8 |

## 13. Deliberate Unknowns

| # | Unknown | Resolution path |
|---|---|---|
| U1 | Whether the executed builders enforce the same H.3.4 invariant set internally (residual risk attached to the RETIRE CANDIDATE) | Targeted pre-retirement verification if authority proceeds with retirement |
| U2 | Dynamic-dispatch reachability of dormant surfaces (carried from ECOS-B:2 U4 / ECOS-B:3 U2 / ECOS-B:4 U2) | Recorded `Unknown` |
| U3 | Production entry/owner of the upgrade chain (carried ECOS-B:2/3/4 U1) | Recorded `Unknown`; optional future census |
| U4 | Full XM8 freeze-manifest pin coverage for any retirement act (examined excerpt only — E-3.3) | Execution-time verification before any retirement act |
| U5 | Functional freshness — read-only assessment; nothing executed | ECOS-A F-5 freshness rule applies to any execution-touching claim |
| U6 | Whether authority extends O2 to require P-1/P-2 ingestion unification | Authority interpretive prerogative; this record recommends against (§5) and records the alternative |

## 14. Verdict

**O2 does not present a tranche-scale implementation problem.** On the evidence of ECOS-B:2–4 and this assessment, O2 resolves into three things:

1. **Ownership clarification** — already delivered by this opening set: one authority, one chain, one ownership model, one distribution, all evidenced and uncontested (§5). What remains is recording the interpretation, not building anything.
2. **Recorded dormancy** — three RETAIN PENDING surfaces (P-5, P-6, P-8) with documented purpose/ownership bases for retention, plus one RETIRE CANDIDATE (`inheritance_sanity.py`) awaiting an authority decision under the preservation doctrine (§9–§10).
3. **Limited targeted follow-up** — exactly one implementation-sized item: the K.5-Q3 envelope-exit provenance remainder (C-2, §7.2).

**BQ-1 = E (combination), dominated by D (already materially satisfied); A affirmatively negated; C as clarification; B as small residue.**

This completes the commissioned opening investigation set ECOS-B:1–5. Per B-R5/B-R3 discipline: no convergence, retirement, consolidation, or ADR-amendment stream is commissioned until the authority reviews these conclusions; the pause gate (A1) remains closed throughout.

## 15. Constraints and Non-Goals Compliance

| Non-goal (authority direction) | Compliance |
|---|---|
| Perform retirement | NOT performed — RETIRE CANDIDATE is a recommendation only (§9) |
| Perform archiving | NOT performed — archive assessment is documentary (§10) |
| Modify code | NONE — read-only throughout; suite untouched |
| Create work units | NONE commissioned — C-2 recommendation awaits authority |
| Amend ADRs | NONE — ADR-0078 cited at its recorded status only |
| Answer programme-close questions | NOT answered — XM8 stays with programme-close (§7.3) |
| Modify XM8 ownership | NOT modified — pin impact recorded as an execution-time caveat (U4) |

Standing pauses (A1) unchanged; ADR-RX-01 in force; O-R10 binding; B-R8 domains untouched; ECOS-A records cited by locator only; FM-M2 canonical identifier used throughout; FM-M1 close summary comes at tranche closure, not here.

## 16. Follow-On

Conclusions presented to the authority for review. Expected authority decisions before the tranche proceeds toward reconciliation: (i) accept/adjust the BQ-1 answer and O2 interpretation; (ii) decide the `inheritance_sanity.py` retirement question (execution, if approved, only under the §10 doctrine after U4 verification); (iii) decide whether the C-2 envelope-exit remainder is commissioned as an ECOS-B work unit or routed to a recorded destination; (iv) confirm the three RETAIN PENDING postures. No further census work units remain; no implementation commissioning occurs without authority direction.

---

## Authority Disposition (2026-10-19)

Ruling received from **figurativelycthulhu** (Tech Lead) on this assessment's findings; recorded verbatim-structured. The classification stands as ruled.

| # | Decision |
|---|---|
| 1 | BQ-1 answer **accepted**. |
| 2 | O2 interpretation **accepted**. |
| 3 | C-1 classified **Already Satisfied**. |
| 4 | C-3 classified **Already Satisfied**. |
| 5 | C-2 classified **Partially Required**. |
| 6 | P-5 Upgrade path — **retained pending**. |
| 7 | P-6 Versioning lowering stubs — **retained pending**. |
| 8 | P-8 Minor-chord expander — **retained pending**. |
| 9 | `inheritance_sanity.py` remains **RETIRE CANDIDATE only**. |
| 10 | **No retirement authority granted at this time.** |
| 11 | One final validation of H.3.4 invariant coverage before any retirement decision is considered → **commissioned as ECOS-B:6** — executed 2026-10-19, COMPLETE: residual risk **U1 resolved** (zero enforcement dependency on the RETIRE CANDIDATE surface; no enforcement gap; drift findings D-1–D-4 recorded). Record: `ECOS-B-6-H34-INVARIANT-COVERAGE-VALIDATION.md`. |
| 12 | **No archive action authorised.** |
| 13 | **No implementation stream authorised beyond the C-2 provenance remainder.** |

**Interpretive observation (recorded verbatim):** ECOS-B evidence suggests that future ECOS architecture may be better described by the principle of **Single Resolution** rather than Single Chain — multiple producer paths, multiple consumer paths, and multiple composition layers do not violate O2 provided they resolve through the same authoritative semantic, lowering, and execution authorities. This observation does not alter this assessment's findings and does not change BQ-1; it is recorded as an interpretive consideration for future ECOS tranches and programme-level architecture evolution. Persistent record: `../SINGLE-RESOLUTION-INTERPRETIVE-OBSERVATION.md`.

**C-2 boundary (executor interpretation, flagged for authority confirmation):** decision 13 is read as *C-2 authorised-when-commissioned* — the sole permissible implementation stream, not a present commissioning. No C-2 work has begun; commissioning requires separate authority direction.

**C-2 boundary (authority confirmation, 2026-10-19):** the executor interpretation is confirmed — no correction required; recorded as *authorisation-in-waiting, not present commissioning*. Recorded position (verbatim):

> C-2 is the sole implementation-capable
> stream currently evidenced by ECOS-B.
>
> This classification authorises no work.
>
> This classification creates no work unit.
>
> This classification commissions nothing.
>
> This classification merely determines
> that if further implementation work is
> commissioned within ECOS-B, C-2 is the
> only stream presently supported by the
> evidence.

Current state: C-1 **Already Satisfied** · C-2 **Partially Required** · C-3 **Already Satisfied** — therefore **no implementation stream currently active; no ECOS-B:7 currently commissioned; no implementation authority currently granted.** Verbatim on eligibility: "If authority later chooses to proceed with implementation work inside ECOS-B, the only implementation stream presently eligible for commissioning is: **C-2 — K.5-Q3 envelope-exit provenance remainder.** That eligibility is not itself a commissioning act."

Session log: §6 (ECOS-B:6 entry) and §7 (ruling record).