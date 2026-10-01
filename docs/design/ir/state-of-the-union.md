# Batch M / M.2.0 — Cognition Engine & IR State-of-the-Union (Deliverable: Unified Output)

- **Phase:** M.2.0 — IR State-of-the-Union, Canonicality & Semantic Ownership Analysis
- **Tranche:** HITL-3 / Batch M
- **Tech lead:** Calum (figurativelycthulhu) · **Executor:** Zed (GC)
- **Date:** 2026-09-28
- **Status:** **M.2.0 CLOSED (ratified 2026-09-28, §0)** — M.2.1 mutations EXECUTED 2026-09-28 (execution ledger: `canonicality-matrix.md` §0.1; session log §14.5–14.14). Authorisation was: P1, P3, P4, P5 (scoped subset), P6, P7, R-A option (c). **M-S9 now in force.** Historical references to `EffectiveAssemblyIR` denote the type renamed `AssemblyEffectiveIR` at M.2.1 (§14.11).
- **Standing rules:** M-S8 · C-Q1 · C-Q6 · M-R3 · M-S1 (user-run full suite) · M-S4 (no commits).
- **Companion documents:** `canonicality-matrix.md` (Deliverable J) · `semantic-ownership-map.md` (Deliverable B) · `round-trip-seams.md` (Deliverable I).
- **Foundation:** M.0 IR surface map (`conversation_history/HITL-3/Batch-M/m0-drafts/C-ir-surface-map.md`); M.0 cognition state-of-the-union (`docs/design/cognition/state-of-the-union.md`); M.1 closure records (session log §13).

---

## 0. Ratification Record (2026-09-28 — Tech Lead)

**M.2.0 ACCEPTED.** The analysis is judged complete and sufficient for mutation authorisation. Full governance record: session log §14.4 (recorded substantially as issued). Summary applied to this document:

**Architectural Findings adopted (AF-1…AF-7):**

| # | Finding | Effect |
|---|---|---|
| AF-1 | `chord/ir/types.py` is the authoritative IR tree; genuinely canonical; not superseded by pipeline_v2 | Primary source of IR truth for M.2+ |
| AF-2 | EffectiveIR = Derived, Load-bearing, Non-canonical | Treated as derived-resolution layer; must NOT be promoted to canonical |
| AF-3 | Runtime split: Chain A / Chain B never rejoin, drop different fields, not contract-compared | Recognised architectural concern |
| AF-4 | on_error → always on Chain B = **correctness defect** (not design, not canonicalisation) | Repair under M.2.1 (R-C) |
| AF-5 | Provider domain most fragmented; ownership findings accepted | No broad provider redesign; scoped rationalisation only |
| AF-6 | Cognition owns no IR; C-Q1 verdict unchanged (No CognitionIR / ProvenanceIR / ProviderIR / RuntimeIR) | Map-and-extend governs |
| AF-7 | pipeline_v2 = Shadow, Broken, Non-authoritative; ADR-0078 remains proposed | Future disposition open |

**New standing rule M-S9 (No Silent Semantic Degradation):** a transition may not accept stronger authored semantics and emit weaker semantics without explicit justification; transitions must preserve, canonicalise, or fail. The on_error defect is the reference example.

**Ruling outcomes on §12 (M.2.1 proposal):**

| Item | Ruling | Outcome |
|---|---|---|
| P1 twin renames | **R-B APPROVED** | `PersonaIR` → `PersonaResolutionRecord`; `AssemblyIR` → `AssemblyLoweringBundle`; no alternative naming |
| P2 V2 wiring | **R-A: Option (c) APPROVED** | Unmask silent exception paths only — failures must surface as failures. NOT authorised: full V2 repair, full V2 retirement, ADR-0078 ratification. Record V2 as Broken / Shadow / Non-authoritative / pending future disposition |
| P3 on_error repair | **R-C APPROVED** | Correctness repair (not redesign); mapping-table approach; contract tests pin it; restore authored semantics through Chain B |
| P4 Effective consolidation | **R-D APPROVED AS BLOCK** | Stop computing discarded `ChorusEffectiveIR` (unless a real consumer is discovered); mirror-family consolidation; retire degraded test-only producer; `EffectiveAssemblyIR` → `AssemblyEffectiveIR`. Constraint: no semantic field changes — structural only |
| P5 provider rationalisation | **R-E SCOPED SUBSET APPROVED** | Merge `ProviderRegistryEntry` ≡ `ProviderRegistryRecordV1`; retire R3; record R1 deprecation; **DELETE** the dead `provider_registry` field (deletion over wiring). NOT authorised: backend authority unification, capability unification, selection-path unification, cognition-provider convergence (future work) |
| P6 IR hygiene | **R-F APPROVED** | Retire `AsBlockIR`; retire `PipeCallIR`; repair `__all__` drift |
| P7 typing amendments | **R-G APPROVED** | `ValueIR.provenance` → Literal typing; document `Mapping[str, Any]` as the ratified cognition-engine boundary contract (do NOT tighten `PersonaModel` typing during M.2.1); re-home `_value_ir_to_primitive` to a non-private ownership surface; derived provenance tagging |
| P8 round-trip contract | **R-H: NOT YET APPROVED — implementation authority withheld** | Authorised: round-trip contract **draft package** (field-survival matrix; chain-join equivalence subset; predicate mapping contract; unknown-resolution notes). Return for C-Q6 review before enforcement work begins |

**M.2.1 authorised to commence** for P1, P3, P4, P5 (scoped subset only), P6, P7, and R-A option (c), under the constraints recorded above. Governance: M-S8, M-S9, C-Q6 in force. No new IR types; no canonicality reassignments; no provider-authority redesign; no cognition-IR creation.

**M.2.1 mission focus (tech lead):** the highest-value outcomes of M.2 are not renames — they are removal of semantic degradation, clarification of ownership, reduction of structural duplication, preparation for a formal round-trip contract, and preparation for M.3 cognition integration.

---

## 1. Method

M.2.0 executed five parallel read-only surveys (all `file:line` anchors agent-verified), followed by tech-lead-directed spot checks:

1. **V2 pipeline chain** (chord/pipeline_v2, CLI wiring, emitter/lowering/expansion dispositions)
2. **Provider surface lifecycle** (grammar → hydration → registries → bindings → cognition dispatch)
3. **Effective + round-trip** (EffectiveIRBuilder, seam classification, bridge chain)
4. **Cognition + provenance carriers** (cognition subpackages, provenance representations)
5. **types.py census** (78-class authoritative inventory)

Spot checks re-executed 2026-09-28: `chorais validate` failure reproduced; `AsBlockIR` dead-status confirmed; `ChorusEffectiveIR` discard verified (effective_builder.py:3084–3085); on_error degradation chain verified (transition_normalisation.py:59 + executable_plan.py:130–139); `origins` ×4 verified; `NormalizedGraph` collision verified (assembly_executor imports chord-IR type, scena_executor defines a local class).

**Census correction recorded:** `chord/ir/types.py` defines **78 classes**; `__all__` = 74 classes + `PipeCallIR` alias; **4** classes missing from `__all__` (WithBlockIR :689, AsBlockIR :697, DependencyEdgeIR :716, ConcurrencyDeterminismIR :730) — the M.0 record listed 3.

---

## 2. Executive Verdict (As-Is)

1. **The authoritative IR (`chord/ir/types.py`) is genuinely canonical.** 78 classes; one dead class (`AsBlockIR`), one legacy alias (`PipeCallIR`), 4 `__all__` gaps. Value scalars and the Effective family carry the live pipeline.
2. **`chord/pipeline_v2` is a broken shadow pipeline.** Its top-layer production wiring (`compile_scena_ir_v2`) is typed for `ScenaIR` but fed `CanonicalScena` → `AttributeError`; CLI call sites blanket-mask the failure (`chord_runner.py:120–132`), so **`chorais run`/`validate` error-reporting paths are broken in production** (reproduced). ADR 0078 is "Proposed", not ratified — ratification status of this breakage is **U-1**.
3. **`PersonaIR`/`AssemblyIR` name twins are shadow records with zero production consumers** (3 test files only; no exports, no pins, no goldens). Rename under M-S8 is **low-risk** (M.2.1 P1).
4. **EffectiveIR is derived and load-bearing — not canonical, not a cache.** It is the sole hydration input and Chain-B bridge input, but is never raised to text and contains adapters (11 mirrors), an accidental element (`ChorusEffectiveIR`, computed-then-discarded), and a dual-producer divergence (effective_builder vs inheritance.py, test-only).
5. **Two live, never-joined execution chains fork from `ScenaEffectiveIR`** — Chain A (hydration → `RuntimeScena` → `ExecutionEnvelope`, 7 determinism hashes) and Chain B (`ScenaAST` → `CanonicalScena` → `ExecutablePlan`). They drop **different** fields; entry_stage survives A and dies on B; memory dies on both.
6. **A concrete correctness defect exists on Chain B:** authored `on_error` transitions degrade to `PredicateIR(kind="always")` (canonicalisation hardcodes `type="default"`; `_normalise_predicate` fall-through). Verified. Invisible to the test suite.
7. **Provider semantics are the most fragmented domain** (row-12 confirmed): backend name split across 3 populations, version owner-less, capabilities ≥4 shapes, selection ≥5 sites, `ProviderRegistry` ×3 (one dead), `ProviderResponse` ×2, hydration instances vs binding-v1 records disjoint, D6 dual declaration surface, cognition bypassing all registries.
8. **Cognition owns NO IR** — its carriers are projections/adapters/dict envelopes; typing is lost at a single choke point (`chord_adapter._map_fields` → **private** `_value_ir_to_primitive` import); `weights` is engine-synthetic with no chord counterpart; 35 engine stubs; engine not attached to the chorais runtime; CLI route dead; `runtime_orchestration/` (45 files) orphaned.
9. **Provenance is two clean domains + an orphaned delegation:** compile-time value tags (unread at runtime) and `origins` dicts (feeding hydration) are unreconciled; runtime chains/bundles are a separate concept. A unified `ProvenanceIR` would be the 8th runtime representation → **violates C-Q1/M-R3; do not create.**
10. **Natos envelopes are transport containers, not IR** — they carry identity/versioning and opaque payloads. The one true duplication is the `NatosEnvelopeType` enum re-declaration (v1 ~40 members vs v2 10 members).

---

## 3. M.2.0-A — Canonical IR Inventory (summary)

Full inventory: `canonicality-matrix.md` (§2: types.py 78+1; §3: pipeline_v2; §4: scena; §5: runtime/hydration; §6: natos; §7: cognition; §8: providers; §9 name-collision index; §10 unknown register).

Headline counts:

| Family | Surfaces | Key statuses |
|---|---|---|
| `chord/ir/types.py` | 78 classes + 1 alias | 63 active (12 with runtime consumers) · 11 adapters · 1 legacy alias · 1 dead · 1 accidental · 4 missing from `__all__` |
| `chord/pipeline_v2` | 24 types + dead functions | 19 shadow · 3 active error types · test-only validator/diagnostics · dead: `compile_scena_ast_v2`, `lower_scena_ast_to_ir_v2`, `deterministic_error_vector`, empty `scena_merge.py`, dead `inheritance_sanity.py` |
| `chorais/scena` | 20+ | CanonicalScena = semantic normal form (Chain B) · `ExecutionPlan` docstring false (zero production callers) |
| `chorais/runtime` | 30+ | RuntimeScena/ExecutablePlan = live carriers · RuntimeTransition = field-identical re-declaration · RuntimeLoopV2 = test-only, untyped |
| `chorais/natos` | 9 | Transport containers, not IR · enum duplication |
| `cognition` | 10 | Boundary contracts + dict envelopes · zero IR ownership |
| providers/execution | 10 | SPLIT ownership (§5) · R3 dead · twins |

---

## 4. M.2.0-B — Semantic Ownership (summary)

Full map with Owner / Copied By / Consumed By per domain: `semantic-ownership-map.md`.

| Domain | Verdict | Headline finding |
|---|---|---|
| Persona | OWNED | types.py PersonaIR + effective_builder; shadow twin consumerless |
| Assembly | OWNED (with hazard) | NormalizedGraph ×2 name collision — isinstance mismatch potential |
| Provider | **SPLIT** | Most fragmented domain; name/version/capabilities/selection fragmented (row-12) |
| Runtime | SPLIT BY DESIGN | Two never-joined chains; triple predicate vocabulary; on_error defect |
| Hydration | OWNED | RuntimeHydrationLayer; widest seam (S5); Chain B bypasses hydration |
| Effective | DERIVED-LOAD-BEARING | Never raised to text; accidental ChorusEffectiveIR; dual producers |
| Provenance | SPLIT (2 clean domains) | Value-tags unread at runtime; origins unreconciled; do NOT create ProvenanceIR |
| Cognition | OWNED chord-side / AMBIGUOUS engine-side | Typing choke point; synthetic weights; stubs; dead CLI route |

---

## 5. M.2.0-C — Semantic Duplication Register (summary)

Duplication classes distinguished (name / semantic / structural / behaviour) — full tables in `canonicality-matrix.md` §9 (name-collision index) and `semantic-ownership-map.md` §10 (consolidated ambiguity register).

| Class | Examples | Disposition proposal |
|---|---|---|
| **Duplicate NAME, distinct semantics** (worst) | `PersonaIR` ×2, `AssemblyIR` ×2, `GovernanceContext` ×2, `ExecutionContext` ×2, `NormalizedGraph` ×2, `ExecutionPlan` ×2, `ProvenanceBundle` ×2 | Rename the shadow; retain semantic owners (P1; defer-list for cognition/scena pairs) |
| **Duplicate NAME, same semantics, different type system** | `CanonicalError` ×2 (dataclass vs TypedDict), `ProviderResponse` ×2, `GovernanceValidationError` ×2 | Merge or single-source (P5 subset; defer-list) |
| **Field-identical twins** | `TransitionIR` ≡ `RuntimeTransition`, `ProviderRegistryEntry` ≡ `ProviderRegistryRecordV1`, 11 Effective mirrors, Effective*V2 ≡ base V2 (intra-file) | Import/collapse — adapters add nothing (P4, P5, P6) |
| **Same-name registry, three roles** | `ProviderRegistry` ×3 (R3 dead) | Retire R3; document R1 deprecation; R2 canonical (P5) |
| **Spec-only / documentation-only** | conceptual `CognitionIR`/`RuntimeIR`/`ProviderIR`/`ProvenanceIR` (charter names); `ExecutionPlan` runtime role (false docstring); engine stub-count (35 vs 34) | Map-and-extend (C-Q1 verdicts stand); documentation truthing (R-3) |
| **Behaviour duplication** | Two Effective producers (degraded inheritance.py producer); chain-A/B field-handling | Consolidate or retire test-only producer (P4) |

---

## 6. M.2.0-D — PersonaIR / AssemblyIR Investigation (mandatory focus)

**Question:** same names, different semantics — rename? retain? merge? prohibited?

**Evidence (M-S8 fields):**

| Proof | `PersonaIR` (types.py:443–466) | `PersonaIR` twin (assembly_lowering.py:31–53) |
|---|---|---|
| Semantic owner | chord language IR — Batch K 7-surface persona contract | H.1-era assembly-lowering metadata record (name/extends/metadata/injected_keys) |
| Active consumers | builder → hydration → cognition adapter (production) | **Zero production consumers** — 3 test files only |
| Lifecycle position | Authored IR root | Lowering intermediate (bundle input) |
| Round-trip impact | None (twin never serialised/pinned/golden'd) | None (same) |
| Runtime impact | None expected — rename of the twin touches only 3 test files + 1 doc-string file (`docs/conversation-history/fixes-and-patches/fix_scenas.py:18`, string only) | Same |

**Answer:**

- **Merge: PROHIBITED** — the two types share only `name`; semantics are disjoint (distinct-semantics-same-name). Merging would either bloat the authored IR or falsify the lowering record.
- **Retain: YES** — the types.py twins are the authoritative owned truth.
- **Rename: PROPOSED** — rename the pipeline_v2 twins to reflect their true semantics: `PersonaIR` → **`PersonaResolutionRecord`**, `AssemblyIR` → **`AssemblyLoweringBundle`** (and `ScenaIRWithPersonaMetadata` optionally renamed for clarity). Touch-list verified: 4 files + 1 doc-string file. No `__init__` exports, no xm8 pins, no goldens — **lowest-risk rename available in the tree**.
- Names recorded as *proposed* — tech lead rules (M-S7).

---

## 7. M.2.0-E — Provider Surface Lifecycle (summary)

Full lifecycle map: `semantic-ownership-map.md` §4.

```
Authoring (map-form, grammar-locked: Chord.g4:567–569)
  → Parse (ProviderConfigIR values map)
  → Lower (IRBuilder / ScenaMerger)
  → Effective (ProviderConfigEffectiveIR; hydration reads values)
  → Hydration (_hydrate_providers: hydration.py:821–897 — string compat per row-12 R-C;
       canonicalised internal form provider_config[alias]=backend_name :887, config dropped)
  → Runtime (RuntimeProviderInstance :177–188   ⫥  DISJOINT
             binding-v1 records built call-time from workspace metadata :223–255
             ProviderRegistryRecordV1 / ProviderBindingEnvelopeV1 / ProviderRef
             ProviderRegistry R2 hub-backed; R1 deprecated-by-contract; R3 DEAD)
  → Cognition (dispatcher.py:16–70 — BYPASSES all registries)
```

**Fragmented facets (row-12 confirmed):** backend name ×3 populations · version owner-less · capabilities ≥4 shapes · `provider_config` collision ×3 shapes · selection ≥5 sites · `ProviderResponse` ×2 · D6 dual declaration surface (providers block vs `metadata["providers"]`; `executable_plan.provider_registry` never read — dead) · digest-bearing surfaces requiring M.2.1 re-baseline inventory (`provider_resolution_hash`, X.8.1.N sealing, chorus canon hash, API freeze x140, hub snapshot x117, guard tests x464/x454).

**Verdict:** provider rationalisation is the highest-value M.2.1 consolidation target but is also the **highest-risk** (digest re-baselines + row-12 contract pins). Proposal P5 is scoped to evidence-backed, pin-compatible steps only; the full name-authority unification is flagged for explicit ruling.

---

## 8. M.2.0-F — EffectiveIR Canonicality (verdict with evidence)

**Finding: EffectiveIR is DERIVED and LOAD-BEARING.** It is not canonical (owned truth = authored IR + file declarations + stdlib registry), not a cache (it carries resolution semantics: defaults, governance envelopes, provenance tagging), and not transitional-only (it is the sole hydration input and Chain-B bridge input).

Evidence:

- Never raised to text — `raising.py` imports authored types only (:39–57).
- Sole hydration input (hydration.py:821+) and bridge input (`ScenaAST.from_effective_ir`, ast.py:208–218).
- `EffectiveIRBuilder` = single production resolution authority (defaults live here, not `chord/defaults.py`).
- 11 mirrors = pure adapter re-typings (5 semantic domains / 6 classes runtime-orphaned).
- `ChorusEffectiveIR` = Accidental (computed-then-discarded, effective_builder.py:3084–3085; drops `concurrency_determinism`).
- Second producer `build_effective_persona_with_inheritance` (inheritance.py:154–254) = test-only, degraded shape (no profile_refs).
- Naming: suffix family + `EffectiveAssemblyIR` prefix + `SafetyEffectiveIR` inconsistency + V2 family — three conventions.

**Consequence for M.2:** consolidation must treat Effective as a derived-resolution **layer** (not a cache to eliminate, not a canonical root to promote). Proposed actions: P4.

---

## 9. M.2.0-G/H — Provenance & Cognition (summary)

**Provenance** (`semantic-ownership-map.md` §9): two clean compile-time domains — `ValueIR.provenance` tags (unread at runtime; INJECTED never written in production) and `origins: dict[str, str]` ×4 types (feeds hydration; unreconciled with tags) — plus runtime chains/bundles (`ProvenanceBundle` ×2 name collision, certification family, X.8 sealing). Orphans/dead-ends: `last_provenance_bundle` built-then-dropped; `ProvenanceEnricher` test-only; natos `"deterministic": True` hardcoded :196; wall-clock/uuid4 nondeterminism inside provenance surfaces. `merge_cognition_and_config` (hydration.py:1292–1323) **silently re-authors** derived entries. **Verdict: do NOT create ProvenanceIR (would be the 8th runtime representation — violates C-Q1/M-R3). Legitimate seam: `origins` + `HydrationLogEntry.provenance`.**

**Cognition** (`semantic-ownership-map.md` §10): cognition owns **no IR** — carriers are `PersonaIR.cognition`/`ClusterIR.cognition` (authored, `dict[str, ValueIR]`) → Effective fields → `PersonaModel`/`ClusterModel` (`Mapping[str, Any]`, typing lost at `chord_adapter._map_fields` via **private** `_value_ir_to_primitive` import) → engine contracts. `weights` hardcoded `{"base": 1.0}` — no chord IR counterpart (ownership gap). 35 `NotImplementedError` stubs (docs say 34 — drift). Engine not attached to the chorais runtime; only live path = `registry/resolve.py` model materialisation (:281/:285); debugger bridge live; `cognition_commands.py` CLI route dead; `runtime_orchestration/` (45 files) orphaned. **Verdict: map-and-extend (C-Q1) — carrier confirmed: PersonaIR.cognition / ClusterIR.cognition + PersonaModel/ClusterModel boundary. Do NOT create CognitionIR.**

---

## 10. M.2.0-I/J — Round-Trip Seams & Canonicality Matrix (summaries)

**Seams (S1–S8)** — full table with dropped-field justification: `round-trip-seams.md`.

| Seam | Transition | Classification |
|---|---|---|
| S1 | Parse → AST | Lossy (comments, source locs) |
| S2 | AST → IR | Lossy-with-augmentation (implicit constructs, block_presence, `_conflicts`) |
| S3 | IR → Lowering | Lossy (shallow extends merge) |
| S4 | IR → Effective | Lossy-asymmetric |
| S5 | Effective → Hydration | **Lossy — WIDEST** |
| S6 | Hydration → Envelope | Lossless+additive (hashes cover RuntimeScena only — S5 drops invisible to replay) |
| S7 | Effective → text | Lossy (filters/heredoc raw; assemblies unsupported) |
| S8 | Bridge chain (Effective → AST → expand → canonicalise) | **Lossy — HEAVIEST** |

**Defect register (12 items)** — headline: on_error→always degradation (D-1), stage-name key collapse (D-2), broken V2 wiring (D-6), `ExecutionPlan` false docstring (D-5). Full register: `round-trip-seams.md` §4.

**Canonicality matrix** — 130+ surfaces classified across 7 families with legend, name-collision index (13 entries), and unknown register: `canonicality-matrix.md`.

---

## 11. M.2.0 Evidence Requirements — Answered

| Requirement | Answer (pointer) |
|---|---|
| Which IRs are canonical? | `canonicality-matrix.md` — types.py authored roots + value family; `CanonicalScena` (semantic); `ExecutablePlan`/`RuntimeScena` (runtime carriers); binding-v1 (provider binding) |
| Which IRs are adapters? | 11 Effective mirrors (types.py:865–920); V2 projection family; `Effective*V2` ≡ base V2 |
| Which IRs are transitional? | `NameVersionRef`, `ExpansionDependencyIR`, `ExpansionIR`, PersonaEffective/ClusterEffective/EffectiveAssembly (derived carriers consumed onward) |
| Which IRs are duplicated? | Name-collision index NC-1…NC-13; field-identical twins (RuntimeTransition, ProviderRegistryEntry, Effective-mirror family) |
| Which IRs are merely aliases? | `PipeCallIR` = `FilterCallIR` (types.py:129) |
| Which IRs have runtime consumers? | Runtime-flagged rows in the matrix (`Active·RT`): value scalars, PersonaIR, ScenaEffectiveIR, CanonicalScena, RuntimeScena family, ExecutablePlan family, binding-v1, envelopes, trace schema |
| Which IRs exist only in documentation? | Conceptual `CognitionIR`/`RuntimeIR`/`ProviderIR`/`ProvenanceIR` (charter names — mapped to existing classes per C-Q1); `ExecutionPlan` "runtime consumption" claim (false docstring); engine stub-count 34-vs-35; ADR 0078 "Proposed" vs broken reality |
| Which semantic domains lack a clear owner? | Provider (name/version/capabilities/selection split); Runtime (two chains); Provenance (unreconciled duals) — ownership map §4/§5/§9 |
| Which lifecycle transitions are lossy? | S1–S5, S7, S8 (all but S6) — seam table |
| Which proposed M.2.1 actions are evidence-backed? | §12 below — every item carries M-S8 evidence or is flagged U |

---

## 12. M.2.1 Proposal (RULINGS ISSUED 2026-09-28 — outcomes recorded in §0; P1/P3/P4/P5-subset/P6/P7 + R-A(c) authorised; P8 withheld)

Ranked by (risk-adjusted value). All actions are extend/amend/rename/retire of **existing** entities — **no new IR types** (C-Q1 verdicts: 0 gaps). Each item lists M-S8 evidence or the ruling needed to proceed. **Ruling outcomes (R-A…R-H, 2026-09-28) are annotated below and consolidated in §0.**

### P1 — Rename pipeline_v2 shadow twins ✅ *evidence-complete, lowest risk*

- **Action:** `PersonaIR` → `PersonaResolutionRecord`; `AssemblyIR` → `AssemblyLoweringBundle`; (optional) `ScenaIRWithPersonaMetadata` → `PersonaMetadataScenaRecord`. Names are proposals — alternative names acceptable to the tech lead.
- **M-S8:** owner = pipeline_v2 lowering (H.1-era); consumers = **3 test files only** (test_assembly_h1_lowering.py:7–17, test_assembly_h2_persona_semantics.py:26–35, test_defaults_registry_h2_integration.py:424–434/451–461) + string mention fix_scenas.py:18; lifecycle = lowering intermediate; round-trip = none (no pins/goldens/exports; xm8 manifest has zero pipeline_v2 entries); runtime = none.
- **Removes:** NC-1/NC-2 (the worst duplication class) with zero runtime risk.

### P2 — Repair or retire the broken V2 production wiring ⚠️ *needs ruling (U-1)*

- **Facts:** `compile_scena_ir_v2` (pipeline.py:11–27) is typed `scena_ir: ScenaIR` but its only production call sites (`chorais/cli/chord_runner.py:198`, `chorais/cli/debug_cli.py:255`) feed `CanonicalScena` → `AttributeError` (lowering.py:121); blanket except (chord_runner.py:120–132) converts this into silent failure of **every** `run()`; `chorais validate` reproduced broken. ADR 0078 = "Proposed (Path B B2.3 Design)".
- **Options:**
  - **(a) Repair:** make the CLI paths pass authored `ScenaIR` into `compile_scena_ir_v2` (plumb from `IRBuilder` output) and unmask the except — V2 becomes a working diagnostic/validation path; ADR 0078 proceeds toward ratification separately.
  - **(b) Retire:** remove the V2 calls from `chord_runner`/`debug_cli` (and the dead V2 functions: `compile_scena_ast_v2`, `lower_scena_ast_to_ir_v2`, `deterministic_error_vector`, empty `scena_merge.py`, dead `inheritance_sanity.py`), keeping the V2 projection family as library-only until Path B is ratified.
  - **(c) Defer** wiring decision to a post-M.2 tranche but still unmask the silent-failure excepts (minimum correctness repair).
- **Tech lead rules: which option, and whether `chorais validate` restoration is in-scope for M.2.1.**
- **RULING (R-A, 2026-09-28): Option (c) APPROVED.** Unmask silent exception paths — failures must surface as failures. NOT authorised during M.2.1: full V2 repair, full V2 retirement, ADR-0078 ratification. Record V2 as: Broken, Shadow, Non-authoritative, pending future disposition. *Execution note: after unmasking, the previously-masked V2 failure on the run path will surface visibly — that is the ruling's intent (AF-7 disposition remains open for a future tranche).*

### P3 — Transition/predicate vocabulary unification + on_error defect fix ✅ *evidence-backed; semantic repair*

- **Facts:** D-1 — canonicalisation hardcodes `type="default"` (transition_normalisation.py:59); `_normalise_predicate` falls through to `always` (executable_plan.py:130–139). Authored `on_error` silently degrades on Chain B. Vocabulary triple: `TransitionIR.kind` (goto/when/on_error) / `CanonicalTransition.type` (default/conditional/error/always) / `PredicateIR.kind` (always/conditional/error/never).
- **Proposed:** thread `TransitionIR.kind` through `ScenaAST.from_effective_ir` → `ExpandedTransition` → `CanonicalTransition` (add the missing field on Expanded/Canonical transition records — **amend existing classes**, no new types); define an explicit lossless mapping table goto→goto, when→conditional, on_error→error, default→always; add contract tests pinning the mapping (incl. an on_error survival test).
- **M-S8:** owner = transition lifecycle (authored TransitionIR → CanonicalTransition → PredicateIR); consumers = ExecutablePlanBuilder + canonicalisation; lifecycle = Chain B; round-trip = repair of a lossy seam (contract change → **C-Q6: this is part of the P8 approval**); runtime = Chain B error routing correctness restored.

### P4 — Effective family consolidation ✅ *evidence-backed*

- **Actions (all amendments of existing classes):**
  1. Resolve the `ChorusEffectiveIR` discard (effective_builder.py:3084–3085): either stop computing it on the scena path (efficiency + honesty) or capture and consume it — **proposal: stop computing; record rationale**.
  2. Collapse the 11 field-identical Effective mirrors (types.py:865–920) **or** re-type them as explicit aliases of their authored twins — proposal: single-source via alias/type-alias, keeping value-level hydration behaviour unchanged.
  3. Retire or adopt the test-only second producer `build_effective_persona_with_inheritance` (inheritance.py:154–254) — proposal: retire the producer (merge machinery stays; explicit-remove semantics preserved), reconcile its 2 test consumers.
  4. Naming unification: `EffectiveAssemblyIR` → `AssemblyEffectiveIR` (M.0 R4 direction, suffix family) — touches effective_builder/normalizer/emitter call sites; xm8 re-pin expected.
- **M-S8:** owners named above; consumers verified via grep during M.2.1 execution; lifecycle = Effective layer; round-trip = S4 unchanged (no field-semantics change) except naming; runtime = none (value-level shapes preserved).

### P5 — Provider rationalisation (scoped) ✅ *evidence-backed subset; full unification needs ruling*

- **Proposed (pin-compatible subset):**
  1. Merge `ProviderRegistryEntry` (provider_backed_tools.py:46–52) into `ProviderRegistryRecordV1` (field-identical twin — NC-11).
  2. Retire dead R3 `ProviderRegistry` (version_negotiation.py:205; sole importer = tests/phase8b9_integration_tests.py:30–33) and its test.
  3. Record R1 (execution/registry.py:125) deprecated status in code + docs (migration contract :270–277 already declares it).
  4. D6 documentation: declare the providers block the canonical authored surface; `metadata["providers"]` documented as X.5 bootstrap-only; delete or wire the dead `executable_plan.provider_registry` field (never read) — **ruling requested on delete-vs-wire**.
- **Deferred (needs ruling + re-baseline inventory):** backend-name authority unification across the 3 populations; capabilities-shape convergence; selection-site consolidation; cognition dispatcher registry alignment. These are the row-12 full-unification items — they touch `provider_resolution_hash`, X.8.1.N sealing hashes, chorus canon hash, API freeze x140, hub snapshot x117, guard tests x464/x454 → a **re-baseline inventory must precede any mutation** (M-S8 round-trip/runtime proofs).
- **M-S8:** per-item evidence cited; deferred items explicitly not proposed.

### P6 — Authoritative-IR hygiene ✅ *evidence-backed, minimal*

- Retire `AsBlockIR` (types.py:697–707) — **dead** (sole reference = own definition; verified).
- Retire `PipeCallIR` alias (types.py:129) — legacy; update sole prod consumer `node_executor.py:23,331` to `FilterCallIR`.
- Fix `__all__` drift: add `WithBlockIR`, `DependencyEdgeIR`, `ConcurrencyDeterminismIR` (AsBlockIR removed instead).
- **M-S8:** consumers enumerated; runtime impact = none (alias/import change); round-trip = none (no pins on these names).

### P7 — Typing amendments ✅ *evidence-backed, no structural change*

- `ValueIR.provenance: str` → `Literal["authored", "derived", "injected"]` (types.py:76–78; constants already exist :69–71).
- Document/fix the cognition boundary typing loss: tighten `PersonaModel.cognition`/`ClusterModel.cognition` typing **or** (proposal) document the `Mapping[str, Any]` boundary as the ratified engine contract and re-home `chord_adapter.py:17`'s **private** `_value_ir_to_primitive` import (public helper or duplicate-free re-export) — **ruling requested on which boundary treatment**.
- `merge_cognition_and_config` re-authoring (hydration.py:1292–1323): tag re-authored entries as `derived` instead of silently re-authoring (provenance discipline).
- **M-S8:** owners/consumers unchanged; typing-only.

### P8 — Round-trip contract proposal (C-Q6: Zed proposes, tech lead approves) 🟡 *proposal only*

Draft contract for tech-lead review (no changes enacted in M.2.0):

1. **Field-survival contract per seam** — a table declaring, for each seam S1–S8, which surfaces/fields MUST survive (e.g., `on_error` kind must survive S2→S8; `entry_stage` must survive both chains; safety posture must not be hardcoded), pinned by contract tests.
2. **Chain-join equivalence** — for a canonical fixture set, Chain A (`RuntimeScena`) and Chain B (`ExecutablePlan`) must agree on a defined equivalence subset (stages, invocations, transitions, providers); recorded outcome: identical-runtime-semantics vs intentional-canonicalisation (row-12 precedent).
3. **Predicate mapping table** — the P3 mapping table ratified as the contract between the three vocabularies.
4. **Unknowns resolved first** — RS-U1…RS-U4 (round-trip-seams §7) answered before the contract is finalised.
- **This item cannot proceed without explicit tech-lead sign-off** (C-Q6).
- **RULING (R-H, 2026-09-28): implementation authority WITHHELD.** Authorised: creation of the round-trip contract **draft package** (field-survival matrix; chain-join equivalence subset; predicate mapping contract; unknown-resolution notes). Return for C-Q6 review before enforcement work begins.

### Defer list (explicitly NOT proposed for M.2.1)

| Item | Reason |
|---|---|
| Determinism hygiene (natos `"deterministic": True` :196; attacher wall-clock; uuid4s in crc/ece/replay) | Belongs with Batch O determinism work; not IR-structural |
| Routing name-collision renames (`ExecutionPlan` ×2, `ProvenanceBundle` ×2) | Name-only overlaps, no semantic break observed; churn risk in digest-bearing routing surfaces |
| `GovernanceContext` / `ExecutionContext` / `CanonicalError` / `ProviderResponse` renames | Same rationale; batch with a dedicated naming-resolution tranche item |
| Cognition engine stub deletion (35 `NotImplementedError`) | M.3 (Cognition Engine Integration) scope — stubs are the M.3 work plan, not M.2 debris |
| `RuntimeLoopV2Request/Result` typing | Test-only; revisit when the loop contract is ratified |
| `UseIR`/`DependencyIR`/`ExpansionDependencyIR`/`NameVersionRef`/`AssemblyRefIR` convergence (M.0 O10) | Touches grammar-adjacent authored surfaces; needs grammar-gate analysis beyond M.2 |
| ProvenanceIR creation | **Prohibited** (C-Q1 verdict — 0 gap; would be 8th representation) |

---

## 13. Closure Status (M.2.0) & M-S7 Resolution

**M.2.0 closure condition check:**

| Condition | Status |
|---|---|
| All deliverables completed | ✅ `state-of-the-union.md` (this doc) · `canonicality-matrix.md` · `semantic-ownership-map.md` · `round-trip-seams.md` · session log §14 updated |
| Ownership map complete | ✅ 8 domains + consolidated ambiguity register |
| Canonicality matrix complete | ✅ 7 families, 130+ surfaces, NC-1…NC-13, legend + totals |
| Duplication register complete | ✅ name/semantic/structural/behaviour distinguished (§5 + matrix) |
| Provider lifecycle mapping complete | ✅ authoring→parse→lower→effective→hydration→runtime(+cognition) with owners per transition |
| Provenance mapping complete | ✅ entry/transform/copy/loss mapped; do-not-create verdict recorded |
| Round-trip seam map complete | ✅ S1–S8 classified; defect register (12); two-chain divergence mapped |
| M.2.1 proposal produced | ✅ §12 (P1–P8 + defer list) |
| **M-S7 pause — approval requested before any IR mutation** | ✅ **RESOLVED** — rulings R-A…R-H issued 2026-09-28 (§0; session log §14.4). **M.2.0 CLOSED; M.2.1 OPEN.** |

**Prohibited actions honoured during M.2.0:** no IR renames/merges/deletions/creation/consolidation; no provider redesign; no round-trip contract changes; no canonicality declarations. All classifications above are evidence-based proposals.

---

## 14. Unknown Register (consolidated)

| # | Unknown | Blocking | Resolution |
|---|---|---|---|
| U-1 / RS-U1 | V2 wiring breakage ratification status (ADR 0078 "Proposed") | **P2 ruling** | Tech lead decides repair/retire/defer (§12 P2) |
| U-2 | HookIR/SignalIR runtime consumption beyond lowering | P6-adjacent (none proposed for them) | M.2.1 grep |
| U-3 | ClusterEffectiveIR value-level hydration breadth | P4 shape | M.2.1 grep |
| U-4 | GovernanceEnvelopeIR consumer file anchors | P4 envelope handling | M.2.1 grep |
| U-5 | filter/pipe registry modules IR-adjacent entities | Matrix completeness | M.2.1 sweep |
| RS-U2 | Duplicate-stage-name collapse reliance | P3 | Tech lead / fixture test |
| RS-U3 | Chain-B first-scena-only limitation ratification | P8 scope | Tech lead |
| RS-U4 | `execution/` router seam behaviour (sync/event/error routers) | P8 equivalence subset | M.2.1 trace |

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead) — ratification recorded 2026-09-28 (§0); **M.2.1 in execution**