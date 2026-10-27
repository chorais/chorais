# ECOS-D:2 — Dependency-Expression Semantics (1st Pass)

```text
Work unit:      ECOS-D:2 (canonical identifier, FM-M2)
Friendly name:  Dependency-Expression Semantics (1st Pass)
Tranche:        ECOS-D — Plugin Formalisation & Architecture — 1st Pass (DECOR-ECOS.4, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-21
Session:        ECOS-D-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Plugin Formalisation
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** the unit frame's hard boundary is respected — **no query language or resolver creation** (DECOR-ECOS.4 unit frame row ECOS-D:2); no generic Trait→Identity resolver (grant BOUNDARIES; ADR-0100 Amendment A5); ADR-0095 no-collapse rule held (identity/trait/constraint channels recorded distinctly, never merged); ADR-0096 deterministic-selection baseline consumed, not modified; **P-S5/P-S7** validation executes existing suites only; **P-S6** no commits; **D-R6/DP-7** — U-C3-2 recorded with recommendation, closed by nobody here; protected areas untouched; ECOS-C findings consumed (TR-9), not reopened.

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md` §6 item 3 (dependency-expression semantics 1st Pass; consume TR-9), §10 stream R-2; approved under AD-ECOS-D-CHARTER-01. |
| **DECOR** | `DECOR.md` — anchor DECOR-ECOS.4; unit frame row ECOS-D:2 ("consume TR-9's identity/trait/hybrid classification toward plugin dependency semantics; U-C3-2 grammar census; aligned to DESIGN-02/DESIGN-05; **no query language or resolver creation**"); D-R1…D-R6 binding. |
| **Work unit** | This record. FM-M2 canonical ID `ECOS-D:2`. |
| **Evidence** | §4 (TR-9 consumption + grammar census), §6 (gap register), §7 (validation runs). Locators throughout; KNOWN / INFERRED / UNKNOWN labels. |
| **Reconciliation** | **PENDING.** |

## 1. Purpose of This Work Unit

ECOS-D:2 establishes the 1st-Pass semantics of dependency expression for the plugin ecosystem: it consumes **TR-9** (ECOS-C's identity/trait/hybrid trait-resolution classification), executes the **U-C3-2 chord dependency-grammar census**, and formalises how dependencies may be expressed, carried, and resolved — as contract input for the plugin architecture. It creates no grammar, no resolver, no query language; it records what the grammar already expresses and where the channels live.

## 2. Method — Survey Performed (with locators)

1. **TR-9 consumption:** `ECOS-C/ECOS-C-3-TRAIT-RESOLUTION-IDENTITY-FREEZE-ASSESSMENT.md` §4.9 (L218–228) read; each of its three forms re-verified against the live tree.
2. **Grammar census (U-C3-2):** `chord/grammar/Chord.g4` (uses rules L808–816, L636–641, L687–695, L399–404; persona USES/IMPORTS L256–278; tokens L1117–1127); AST carriers (`chord/ir/ast.py` L765–769, L817–821); IR carrier (`chord/ir/types.py` `DependencyIR` L798–833); builder sites (L649–653, L744–748, L1708–1712); emitter round-trip (`chord/ir/emitter/common.py` L560–567).
3. **Validation-census:** `_required_dependencies_allowed` (`chord/ir/effective_builder.py` L2786–2803); repo-wide search for enforcement of `dependency_type` values outside persona/cluster.
4. **Usage census:** dependency fixtures (`tests/fixtures/breakthrough/sky_blue.chord` L45–47; `tests/fixtures/expansions/valid/general_defaults.chord` L4–6; `tests/fixtures/chorus/full.chord` L45–48); standard_library scan (21 files) for top-level `uses`/`imports`/`depends_on`; version-range search (`chord/stdlib/import_graph.py` `_Spec` L127–147, validator L250–768, L1004–1008).
5. **Runtime-resolution census:** `execution/hub.py` `get_entry` L377–417, `get_provider` L1781–1785, `get_persona` L1821–1825; typed failures `PersonaProviderError` (`persona/persona_executor.py` L439–443), `ScenaPipeResolutionError` (L711–715); scena stage `depends_on` validation (`runtime/scena_executor.py` L562–566; `scena/validation/passes/stage_validation.py` L266–310).
6. **Metadata-carrier census:** `registry_entry_boundary_adapter.py` L59 (`metadata_extensions`); `canonical_registry_contract.py` L346–361 (RegistryMetadata extensions pillars); hub-enforced contract keys (`execution/hub.py` L465–559).
7. **Validation runs (real):** existing dependency-semantics suites executed — §7; evidence `tests/results/ECOS/ECOS-D/ECOS-D-2-dependency-semantics-validation.{log,xml}`.

## 3. Recorded Baseline Expectations (verbatim basis)

> TR-9 (ECOS-C:3 §4.9): dependency resolution classifies into **identity-driven** (references to `namespace.Name@version` identities), **trait-driven** (requirements against capabilities/properties), and **hybrid** forms; chord-grammar coverage was UNKNOWN (U-C3-2) at ECOS-C close.

> ADR-0100 §Identity Categories, category 10: **Dependency Identity** — "Identity-keyed references within the execution graph"; authority: scena validation (`SCENA_STAGE_REFERENCE_UNKNOWN`); participation: execution routing and stage ordering. **Amendment A5:** no generic Trait→Identity resolution mechanism is ratified.

> DESIGN-02 L63 (ECOS-D frame): "future dependency semantics express requirements against capabilities/traits distinctly from identity."

## 4. Evidence

### 4.1 TR-9 three-form classification, re-verified on the live tree (KNOWN)

| Form | Expression | Locators |
|---|---|---|
| **Identity-driven** | chord stdlib `namespace.Name@version` references; `"Analyst@1.0"` accessors; scena stage `depends_on` with `SCENA_STAGE_REFERENCE_UNKNOWN` validation | `runtime/scena_executor.py` L562–566; `scena/validation/passes/stage_validation.py` L266–310; `execution/hub.py` L1821–1825 |
| **Trait-driven** | `capability_id` persona binding; `required_capabilities` envelope; `required_tool_capabilities`; `floor_security_classes`; `ceiling_capabilities_forbidden` | `persona/capability_resolution.py` L393–410; `runtime/orchestration_surface.py` L14712, L15150, L14713 |
| **Hybrid** | `CapabilityIdentity` composite (capability_id + version + family_id + namespace + source); persona routing match_all | `persona/capability_resolution.py` L63–68, L104–128 |

### 4.2 U-C3-2 — the chord dependency grammar census (KNOWN — grammar EXISTS)

**U-C3-2 is answered: YES — chord has a typed dependency grammar.**

- **Grammar:** `usesBlock / usesEntry : (PERSONA | CLUSTER) nameWithVersion AS IDENTIFIER` (`chord/grammar/Chord.g4` L812–816); assembly-level uses (L808–810); chorus-level (L399–404); scena-level (L636–641); expansion-level `uses` (L687–695); persona-level `USES`/`IMPORTS` (L256–278); supporting tokens (L1117–1127).
- **AST:** `ChorusDecl.uses` / `ScenaDecl.uses` (`chord/ir/ast.py` L765–769, L817–821).
- **IR:** `DependencyIR(dependency_type, name, version, alias)` (`chord/ir/types.py` L798–833); builder sites L649–653, L744–748, L1708–1712; **emitter round-trip verified** (`chord/ir/emitter/common.py` L560–567; exercised by `tests/unit/test_chord_emitter.py` round-trip tests, §7).
- **Validation:** only `persona`/`cluster` dependency types are visibly enforced (`_required_dependencies_allowed`, `chord/ir/effective_builder.py` L2786–2803); `assembly`/`chorus`/`expansion` dependency types lack visible enforcement.
- **Usage:** fixture usage exists (`sky_blue.chord` L45–47; `general_defaults.chord` L4–6; `full.chord` L45–48) but the **standard library (21 files) declares no top-level `uses`/`imports`/`depends_on`** — the feature is unused in the shipped library.
- **Semantics:** every grammar form is **identity-referencing** (`name@version`); there are **no trait-requirement clauses** and **no version-range constraints** on `uses` — ranges exist only inside the stdlib import-graph `_Spec` parser (`chord/stdlib/import_graph.py` L127–147; validator L250–768, L1004–1008), a stdlib-scoped, tests-only-invoked mechanism.

### 4.3 Runtime resolution of expressed dependencies (KNOWN)

Dependencies resolve **by identity** — `name` or `name@version` — through hub accessors: `get_entry` (L377–417), `get_provider` (L1781–1785), `get_persona` (canonical `name@version` key, L1821–1825). Typed failures: `PersonaProviderError` (`persona/persona_executor.py` L439–443), `ScenaPipeResolutionError` (L711–715). This is ADR-0098's Lookup = identity-keyed (E) participation, realised.

### 4.4 Dependency carriage in registry metadata (KNOWN — no contract key)

Carriers available: the open `metadata_extensions` dict (boundary adapter L59) and the canonical `RegistryMetadata.extensions` six-pillar structure + compatibility (canonical_registry_contract.py L346–361). The hub enforces contract keys for governance/protection/identity/precedence/shim/provenance/federation (hub.py L465–559). **No dependency contract key exists**; a `dependency_contract`-style key would fit the established enforcement pattern (recorded as DE-3, not created here).

## 5. Formalisation — Dependency-Expression Semantics, 1st Pass (ASSESSED)

**P-1 — Three channels, never collapsed (ADR-0095 alignment).** Dependency expression operates in three distinct channels: **(a) grammar channel** — chord `uses` blocks, exclusively identity-referencing (`(PERSONA|CLUSTER) name@version AS alias`, plus expansion/assembly/scena variants); **(b) constraint channel** — governance-envelope requirement keys (`required_*` siblings; the trait-driven form of TR-9; census in ECOS-D:3 §4.5); **(c) metadata channel** — registry `metadata_extensions`, currently unformalised for dependencies. The four-domain rule forbids merging these: a `uses` clause is an identity reference; a `required_tool_capabilities` entry is a constraint; neither subsumes the other.

**P-2 — Resolution semantics.** All expressed dependencies resolve identity-keyed (`name` / `name@version`) through hub accessors with typed failure modes (§4.3). The `AS alias` clause is a local binding name within the declaring document; it does not participate in hub identity.

**P-3 — Version semantics.** Exact versions only (`name@version`); no ranges in the grammar. Exact-pinning is the deterministic form consistent with ADR-0096 (deterministic winner; re-derivable selection): range-based resolution would require a selection policy that the estate does not evidence outside the stdlib-internal spec parser (stdlib-scoped; not a general dependency-resolution mechanism).

**P-4 — Plugin dependency semantics (the tranche deliverable).** For a plugin author, dependency expression today means: (1) declare identity references in chord `uses` blocks (persona/cluster/expansion targets); (2) rely on runtime constraint keys via governance envelopes for capability/property requirements (`required_plugin_compatibility_classes` is the designated plugin-relevant sibling — ECOS-D:3 §4.5); (3) attach unformalised hints via `metadata_extensions`. There is **no plugin-manifest dependency declaration format**; a plugin's inter-plugin dependencies are not expressible as first-class, validated artefacts on the current surface (DE-2/DE-3).

**P-5 — Explicit non-goals honoured.** No query language; no resolver; no trait-requirement grammar; no version-range semantics; no new metadata contract key. Any of these would be an authority act with its own ADR (ADR-0099 L48 closed term set; DESIGN-05 L57 changes-are-authority-acts rule).

## 6. Contract-Gap Register (DE-1…DE-5)

| # | Gap | Evidence |
|---|---|---|
| DE-1 | **Partial enforcement of dependency types.** Only persona/cluster `uses` types are visibly validated; assembly/chorus/expansion types pass unvalidated. | `chord/ir/effective_builder.py` L2786–2803 |
| DE-2 | **Grammar unused in the shipped library.** Standard library (21 files) declares zero top-level dependency clauses — the grammar's only exercisers are tests and fixtures. | §4.2 usage census |
| DE-3 | **No dependency metadata contract key.** Hub enforces seven contract-key families; dependency carriage has none — plugin dependency metadata would be invisible to contract enforcement. | `execution/hub.py` L465–559 |
| DE-4 | **No range semantics for general dependencies.** Exact-pin only; the sole range parser is stdlib-internal and tests-only-invoked. | `chord/stdlib/import_graph.py` L127–147, L1004–1008 |
| DE-5 | **Trait requirements inexpressible in grammar (by design).** Constraint channel is governance envelopes only; recorded to prevent future misreading of the grammar's identity-only form as a deficiency rather than a domain separation. | §4.2 semantics; ADR-0095/ADR-0099 |

## 7. Validation Runs (real, existing suites — P-S5/P-S7)

Executed (Python 3.12.13, `.venv`): `tests/unit/test_chord_emitter.py` (canonical uses emission + parser round-trip), `tests/unit/test_chorus_canonical_form_x55c2.py`, `tests/scena/test_scena_ast_x5001.py`, `tests/unit/test_expansion_engine.py` (uses-composition merge order + cycle detection). **Result: 82 passed, 0 failed.** Evidence: `tests/results/ECOS/ECOS-D/ECOS-D-2-dependency-semantics-validation.{log,xml}`. The round-trip and canonical-form suites evidence P-1(a)/P-2 against the live tree; no new tests were required (the grammar census is static) and none were added.

## 8. Unknowns & Dispositions (recommendation only — closure is an authority act)

**U-C3-2 (chord dependency-grammar survey).** Evidence status: **KNOWN — RESOLVED BY CENSUS** (§4.2): a typed dependency grammar exists; it is identity-referencing; enforcement is partial (DE-1); the library does not exercise it (DE-2).

**Recommendation (for authority disposition; not closed here):** close U-C3-2 as *resolved-by-evidence* citing this census, with DE-1…DE-5 carried as recorded gaps attached to the plugin-architecture ADR. Rationale: the grammar census is complete (grammar, AST, IR, builder, emitter, validation, usage, resolution); nothing remains unexamined within the unit's no-resolver/no-query-language boundary.

## 9. Exit-Expectation Contribution

- Feeds *Capability Success*: recorded 1st-Pass dependency-expression semantics aligned to ADR-0095/0096/0100 and DESIGN-02/05 (this record); consumed by the plugin-architecture ADR (manifest/dependency-declaration design space is now bounded by P-4) and by ECOS-D:4's intake architecture.
- AC7 posture: identity/trait/constraint channels recorded distinctly; no collapse; non-goals explicit.

## 10. Reconciliation

**PENDING** — to be dispositioned at ECOS-D tranche reconciliation with the evidence listed in §0/§7.

---

*Filed: ECOS-D:2 (ECOS-D — Plugin Formalisation & Architecture — 1st Pass), 2026-10-21. Status COMPLETE as a formalisation record; the §5 semantics model is ASSESSED (not ratified); ADR promotion remains an authority act (interview Q11).*