# D1 — EXISTING DOCUMENTATION AND EXAMPLE INVENTORY 01

| Field | Value |
|---|---|
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 |
| Deliverable | D1 — Existing Documentation and Example Inventory |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Executor | Zed |
| Date | 2026-12-14 |
| Classification | Documentation planning deliverable — no implementation |

Read-only inspection deliverable. No files under `docs/`, `tests/`, or production code were modified. Every claim below is grounded in direct inspection on 2026-12-14 unless explicitly marked UNVERIFIED.

---

## 1. Top-Level docs/ Map

`docs/` contains 40 entries (directories and loose files), verified by directory listing on 2026-12-14. Purposes are stated from direct inspection of landing/index files and sampled content; where content was not sampled, the purpose is marked **(inferred)**.

### 1.1 Navigation and entry-point documents (loose files)

| Path | Verified purpose |
|---|---|
| `docs/index.md` | Primary documentation navigation index (Start Here / Developer / Contributor / Architecture / Specifications sections). |
| `docs/start-here.md` | Primary onboarding entrypoint; describes Chorais and Chord and links language/runtime overviews. |
| `docs/for-developers.md` | Developer-facing landing document. |
| `docs/for-contributors.md` | Contributor-facing landing document. |
| `docs/for-agents.md` | Agent-facing landing document. |
| `docs/glossary.md` | Project glossary. |
| `docs/registry-contract.md` | Registry contract documentation. |
| `docs/index-organisation.md` | Documents how the index is organised (inferred from filename; not sampled). |
| `docs/documentation needs.md` | Legacy planning note (filename with space; likely stale — UNVERIFIED currency). |
| `docs/README.md` | **DOES NOT EXIST.** Verified: `ls docs/README.md` → "No such file or directory". The commission's premise "docs/README.md appears empty" is corrected by inspection: there is no README at `docs/` level at all. The repository-root `README.md` (7,966 bytes) exists and is distinct. |
| `docs/DOCUMENTATION_GUIDE.md` | Documentation guide (dated 2026-10-13). |
| `docs/DOCUMENTATION_AUDIT_COMPLETE.md`, `docs/DOCUMENTATION_AUDIT_INDEX.md`, `docs/DOCUMENTATION_AUDIT_STATUS.md` | Documentation-audit reports dated 2026-09-18 (legacy audit era). |
| `docs/COMPLETE_CLI_INVENTORY.md` | CLI inventory report dated 2026-09-18 (legacy). |
| `docs/FILE_ORGANIZATION_2026-09-22.md` | File-organisation memo (legacy). |
| `docs/CEIT-2.8.10-IMPLEMENTATION-REPORT.md`, `docs/CEIT-2.8.5.4-IMPLEMENTATION-REPORT.md`, `docs/CEIT_TEST_0_1_FULL_REPORT.md`, `docs/implementation-summary-ceit-2.7.0.md` | Legacy CEIT implementation reports (Sep 2026). |

### 1.2 Directories

| Directory | Verified / inferred purpose |
|---|---|
| `adr/` | Architecture Decision Records (166 entries verified by listing; e.g. ADR-0092, ADR-0158). |
| `architecture/` | Architecture landing content (3 entries; inferred). |
| `audit/` | Audit records including `rc-reconciliation/ARCHITECTURAL_TRUTHS.md` (38 entries verified). |
| `chord/` | Chord language documentation — 5 files (§3.1). |
| `cli/` | CLI documentation (16 entries; inferred from index references). |
| `contributing/` | Contributor guides (32 entries; landing README verified present). |
| `conversations/` | Conversation records (2 entries; inferred). |
| `deliverables/` | Deliverable records (22 entries; inferred). |
| `design/` | Design corpus (35 entries verified; includes `design/capabilities/{tools,core,memory,providers,rag,pipes,orchestration}` — all seven capability subdirectories verified present). |
| `diagrams/` | Diagram landing (4 entries; inferred). |
| `diffs/` | Diff records (8 entries; inferred). |
| `envelopes/` | Envelope documentation (4 entries; inferred). |
| `examples/` | Examples corpus — 13 files (§2). |
| `foundations/` | Foundations drafts: foundation-concept-graph-draft, audience-translation-matrix-draft, boundary-register-draft, documentation-entry-framework-draft, foundations-narrative-draft, plus `amendments/` and `reviews/` (9 entries verified). |
| `governance/` | Governance documentation (59 entries; inferred). |
| `guides/` | How-to guides — 29 markdown files + `.gitkeep` (§4). |
| `implementation/` | Implementation notes (4 entries; inferred). |
| `installation-and-guides/` | Installation guides (2 entries; inferred). |
| `naming/` | Naming documentation (1 entry; inferred). |
| `other/` | Miscellany (1 entry; inferred — likely a catch-all; UNVERIFIED content). |
| `personas/` | Persona documentation (6 entries; inferred). |
| `phases/` | Phase documentation (7 entries; inferred). |
| `project-structure/` | Project-structure documentation (1 entry; inferred). |
| `providers/` | Provider documentation (13 entries; inferred). |
| `references/` | Reference documentation (6 entries; inferred). |
| `runtime/` | Runtime documentation — 6 files (§3.3). |
| `scena/` | Scena IR/pipeline documentation — 4 files (§3.2). |
| `sdk/` | SDK documentation (1 entry; inferred). |
| `site-automation/` | Docs-site automation tooling docs (14 entries; inferred). |
| `spec/` | Specifications (15 entries verified; includes `spec/chord/` with ≥20 files incl. `chord-language-spec`, `chord-governance-blocks`, `chord-cli`, `chord-ebnf-frozen`, `chord-effective-ir`, `chord-docs-navigation`, `chord-example-gallery`, drift reports XM1/XM5/XM6, etc.). |
| `test_dir/` | Test-directory artefacts (1 entry; inferred — UNVERIFIED purpose). |
| `user/` | User-facing docs incl. `user/chord/`, `user/sutarti/`, `user/debugging.md`, `user/runtime-debugger-cli-guide.md`, `user/runtime-debugger-v1-guide.md` (7 entries verified). |
| `HITL-3-batch-logs/`, `HITL-3-batch-reports/` | HITL-3 batch artefacts (inferred). |
| Loose files: `cognition-debugger-integration.md`, `cognition-engine-architecture.md`, `cognition-engine-runtime.md` | Cognition overview notes (~1 KB each; sampled headers not read — content UNVERIFIED). |

Observation for planning: `docs/` carries substantial legacy/superseded material (CEIT reports, audit reports, XM-era drift reports under `spec/chord/`, HITL artefacts). Any developer-journey effort should be additive and navigated by a restored top-level `docs/README.md`/index rather than by cleaning this corpus.

## 2. docs/examples/ Inventory

13 files verified. One-line capability statements below are from direct reading of each file.

| File | What it demonstrates |
|---|---|
| `README.md` | Examples landing page; links the other examples plus blueprint ecosystem docs. |
| `basic_scena.md` | Intrinsic tool lane (`intrinsic.local`), deterministic invocation envelopes, replay metadata/replay sealing; source `examples/chord/basic.chord`; validated by `tests/examples/test_basic_scena_x142.py`; includes `chord run/test/explain/inspect` usage. |
| `provider_scena.md` | Provider-backed tool lane, capability namespaces, provider binding v1, dark-path on capability mismatch; source `examples/chord/provider.chord`. |
| `mcp_scena.md` | MCP-backed provider lane with dotted provider IDs (`mcp.default`, `mcp.mismatch`), MCP envelope/error mapping. |
| `replay_inspection.md` | Replay metadata inspection, strict replay mode, failure outcomes (`runtime.tool.replay_metadata_missing`, `runtime.tool.schema_error`). |
| `chord-example-cli-workflow.md` | Deterministic CLI extension behaviour (`fmt`, `lint`, `explain`, `inspect`, `graph`); source `ensemble/examples/cli/cli_pipeline_walkthrough/source.chord` (ensemble directory verified present). |
| `chord-example-language-basic-syntax.md` | Profile/posture compatibility, assembly/chorus wiring, two-stage scena with `goto`; source `ensemble/examples/language/basic_syntax/`. |
| `chord-example-language-governance-transitions.md` | `@policy(strict)` governance annotation, `goto`/`when` transition graph; source `ensemble/examples/language/governance_transitions/`. |
| `chord-example-lsp-workflow.md` | Deterministic LSP integration (hover, go-to-definition, completions, symbols). |
| `chord-example-persona-compatibility.md` | Persona bundle discovery/compatibility, deterministic persona selection (X.10.2 registry era — NOT WS-5 persona execution). |
| `chord-example-provider-selection.md` | Deterministic provider registry load order, capability-based selection, lexical tie-breaking (X.10.1 era). |
| `chord-example-scena-macro-strict-guard.md` | Strict policy-guarded single-stage pattern, macro-style expansion (X.10.3 scena library era). |
| `chord-example-scena-template-two-stage.md` | Two-stage deterministic handoff topology, template expansion (X.10.3 era). |

Key finding: **no example demonstrates the MVP-realised execution surfaces** — System Probe, parallel execution (ALL/ANY/QUORUM/NAMED/aggregate), timeouts, composition inputs, stage-output/qualified references (`inputs.`/`stages.`/`joins.`/`memory.`/`error.`), join results, or governance refusal on the canonical plugin path. The examples corpus is dominated by X.14.2A–D and X.10-era content.

**`docs/examples/tutorials/` does not exist** — verified: `find docs/examples/tutorials` → "No such file or directory". This is the proposed destination for D3 tutorials and would be a new directory.

## 3. Chord, Scena, and Runtime Documentation (sampled)

### 3.1 docs/chord/ (5 files verified)

| File | Content (sampled) |
|---|---|
| `language_overview.md` | Top-level Chord declarations (`persona > cognition`, `persona > config`, `cluster > cognition/config`, `assembly`, `chorus`, `scena`). |
| `grammar_reference.md` | Points at `chord/grammar/Chord.g4` and `spec/chord.ebnf`; core lexical rules. |
| `scena_syntax.md` | Scena declaration shape, providers, stage/tool/goto syntax. |
| `references_and_paths.md` | Dotted-path reference semantics; `ReferenceIR` parsing; EffectiveIR roots incl. `inputs.<key>...` (pre-MVP wording; no `joins.`/`error.`/`memory.` root semantics). |
| `dotted_identifier_policy.md` | Dotted vs strict identifier namespaces. |

No file covers parallel blocks, aggregation strategies, timeouts, or qualified MVP-era reference roots.

### 3.2 docs/scena/ (4 files verified)

| File | Content (sampled) |
|---|---|
| `overview.md` | Scena as execution-facing orchestration unit; five-stage pipeline (parse → IR → validate → EffectiveIR → semantic model/runtime). |
| `ir.md` | `ScenaIR` construction and validation highlights (identifier restrictions, path validation). |
| `effective_ir.md` | Reference resolution roots (`inputs.*`, node references, `uses` aliases); `InvalidReferencePathError`. |
| `runtime_pipeline.md` | End-to-end execution path; frozen invocation envelope lifecycle. |

### 3.3 docs/runtime/ (6 files verified)

| File | Content (sampled) |
|---|---|
| `overview.md` | Runtime overview (present; content header not deeply sampled). |
| `api_freeze_contract.md` | X.14.1 API freeze: surface version `1.0.0-beta`, frozen symbols/entrypoints/envelopes/error codes; source `chorais/runtime/api_freeze_manifest.json` + `tests/unit/test_runtime_api_freeze_x141.py`. |
| `entrypoint.md` | Frozen entrypoint module exports. |
| `envelopes.md` | Frozen tool invocation request/response envelope field sets. |
| `errors.md` | Dotted runtime error namespaces (`runtime.binding.*`, `runtime.execution.*`, `runtime.provider.*`, `runtime.replay.*`, `runtime.schema.*`, `runtime.tool.*`). |
| `metadata.md` | Metadata documentation (present; not sampled — content UNVERIFIED). |

### 3.4 Related landing trees sampled

- `docs/guides/README.md` — guides landing with audience tables (getting-started, configuration, workspace, testing, performance-testing, …).
- `docs/guides/GENERATION_BLUEPRINT.md` — template + checklist for generating "27 missing guides"; a CLI-era generation plan (Sep 2026), with a guide template (Quick Start / Concepts / Prerequisites / Step-by-Step / Best Practices / Common Issues / Performance / Advanced / See Also).
- `docs/design/capabilities/tools/` — 7 files verified: `intrinsic-tools.md`, `provider-backed-tools.md`, `provider-binding-contract.md`, `tool-execution-contract.md`, `tool-governance-contract.md`, `tool-metadata-schema.md`, `tools-pack-v1.md` (design-era, not tutorials).
- `docs/design/capabilities/memory/` — 1 file (`memory-pack-v1-design.md`, design-era).
- `docs/design/capabilities/providers/` — 6 files (provider registry/policy/federation contracts, design-era).
- `docs/foundations/` — foundations draft corpus (concept graph, audience translation matrix, boundary register, documentation-entry framework, narrative drafts).

## 4. docs/guides/ Inventory

29 markdown files + `.gitkeep` verified. All dated Sep–Nov 2026; most Sep 2026.

| Group | Files |
|---|---|
| Foundation/setup | `getting-started.md`, `configuration.md`, `workspace.md`, `namespace-organization.md`, `mesh-configuration.md`, `versioning.md` |
| Testing/validation | `testing.md`, `golden-files.md`, `performance-testing.md`, `determinism.md`, `replay-determinism.md` |
| Debugging/observability | `debugging.md`, `distributed-debugging.md`, `trace-analysis.md`, `observability.md`, `profiling.md` |
| Governance/security | `governance.md`, `compliance.md`, `security.md` |
| Execution/distribution | `distributed-execution.md`, `ci-cd.md`, `data-lineage.md` |
| Other | `abyss-storage.md`, `mermaid-visualization.md`, `performance-optimization.md`, `publishing.md`, `registry.md`, `web-ui.md` |
| Planning | `GENERATION_BLUEPRINT.md` (27-missing-guides template), `README.md` (landing) |

Note: these guides are CLI/tooling-oriented how-to documents from the pre-MVP-execution era. None covers System Probe, parallel composition, joins, or qualified references (grep-verified below).

## 5. Coverage Gaps Confirmed by Corpus Grep (2026-12-14)

| Search | Result |
|---|---|
| `quorum|aggregate strategy|NAMED wait` in docs/*.md | Only `docs/adr/ADR-0158-registry-family-governance-model.md` and `docs/audit/rc-reconciliation/ARCHITECTURAL_TRUTHS.md`. **No user-facing parallel/coordination documentation.** |
| `system probe` (any case) in docs/*.md | **Zero matches.** System Probe is entirely undocumented in `docs/`. |
| `interpolat` in docs/*.md | Only design-era files (`docs/design/chord/filters.md`, `docs/design/language/*`, `docs/design/x11-*`, `docs/design/scena-execution/*`, `docs/design/cognition/*`). No reference or user doc. |
| `memory.` runtime-reference semantics in docs/*.md | Only cognition design/ADR files. No user-facing memory-reference documentation. |
| `parallel|aggregate` in `docs/chord/` and `docs/spec/chord/` | **Zero matches.** Language docs do not describe the WS-4 parallel/aggregation grammar as realised. |

## 6. Future-Concern Records and Their Relationship to This Concern

### 6.1 `.fugue/future/ecos/FUTURE-DOC-wsg-documentation-concerns.md`

Verified present (16 KB). Records ten concerns (FUTURE-DOC-DP-1..DP-10) from AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01, programme **ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations**, workstream WS-G. Its concerns concern the **Lattice knowledge/documentation corpus** (generated lens/MPV pages, conditioning node, truth taxonomy, generated corpus regeneration of 2,663 pages, Iceberg documentation, historical-access disclosure, WS-S/federation wording).

**Scope statement:** FUTURE-DOC-wsg is Lattice-scope documentation-preservation concerns under ECOS-F:17. It is **not equivalent** to this concern (Chorais MVP developer-facing Chord documentation, ECOS-J destination). No concern transfer, ownership change, or status change is recorded or implied. Its DOC-DP-1..DP-10 designator namespace is separate from this commission's DOC- namespace.

### 6.2 `.fugue/future/ecos/future-concerns.md`

Verified present: an ECOS future-consumption reader for ED-concerns (ED-14, ED-15 primary; ED-01/02/03/05/07/10/20/21/23/24/28 cross-consumption). Explicitly "suggested ecosystem/participation reader, not assigned owner or accepted handoff". Relevant only as background; no documentation-family content.

### 6.3 Parent instrument and addendum of record

- `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01.md` — parent future-concern record for this commission; defines acceptance criteria **DOC-01..DOC-14** (inventory, coverage mapping, real-world problem first, complete Chord source, verified prerequisites/execution instructions, demonstrated expected results, negative-path documentation, governance/provenance explanation, chord-sanity-all passing, execution-evidence support, accurate deferred labelling, terminology consistency, contract-evolution maintainability, skill-consumable corpus).
- `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01-ADDENDUM-DOC-MATRIX-01.md` — ADDENDUM DOC-MATRIX-01 (DRAFT FOR INCORPORATION, recorded 2026-12-14). Establishes three additive matrices (`docs/examples-matrix.md`, `docs/walkthrough-matrix.md`, `docs/tutorials-matrix.md`) as instruction sources for a **future docs-examples skill that does not yet exist**; defines designator patterns DOC-EX / DOC-WT / DOC-TUT with the 14 mandatory fields, generation-readiness classes (DESIGNATED → EVIDENCE-PENDING → READY-FOR-GENERATION → GENERATED → VALIDATED → PUBLISHED), the R5-preferred rule for end-user walkthroughs, the additive recording rule, and initial WS-1/WS-4/WS3-A/WS3-B coverage population duty.

## 7. Designator Identifier Check

Grep performed across `docs/` and `.fugue/` on 2026-12-14 for `DOC-EX`, `DOC-WT`, `DOC-TUT`, `DOC-GEN`, and the general pattern `DOC-[A-Z0-9]+(-[A-Z0-9]+)*`.

**Findings:**

| Designator | Occurrences found | Location |
|---|---|---|
| `DOC-EX-001` | 1 | ADDENDUM-DOC-MATRIX-01.md §3 (proposed convention table) only |
| `DOC-WT-001` | 1 | ADDENDUM-DOC-MATRIX-01.md §3 only |
| `DOC-TUT-001` | 1 | ADDENDUM-DOC-MATRIX-01.md §3 only |
| `DOC-01`..`DOC-14` | Parent future-concern record §10 (acceptance criteria) only |
| `DOC-DP-1`..`DOC-DP-10` | FUTURE-DOC-wsg-documentation-concerns.md (ECOS-F WS-G namespace, separate scope) |
| `DOC-MATRIX-01` | Addendum's own identity |
| In `docs/` itself | **Zero matches for any DOC- designator.** |

**Concurrent-artefact observation (recorded at completion, 2026-12-14 ~20:55):** during verification of this deliverable, a new untracked file `docs/examples-matrix.md` (52,558 bytes) appeared in the repository, timestamped within the same execution window as this commission's deliverables and self-identifying as an "Examples Matrix — Documentation Designator Catalogue (DOC-EX)" under this commission and ADDENDUM DOC-MATRIX-01. **This session did not create or modify that file** (write scope: three work-dir deliverables only). Its provenance, authorship session, and acceptance status are **UNVERIFIED** and are flagged to the Authority for disposition; the designator-collision conclusion below stands as of this deliverable's inspection time, and DOC-EX designators now additionally appear in `docs/examples-matrix.md` per that file's self-description.

**Conclusion (as of this deliverable's inspection time):** the DOC-EX/DOC-WT/DOC-TUT patterns are **pre-existing in the repository record** (addendum, already in programme history) but have **never been applied to any file or content in `docs/`**. No designator collision exists. The addendum itself instructs: "The Executor SHALL verify these conventions against existing documentation identifiers before adopting them" — this verification is now done: no conflicting identifiers exist in `docs/`; the DOC-DP and DOC-01..14 namespaces are distinct series and must not be conflated with DOC-EX/WT/TUT series.

## 8. .fugue/ Planning-Record Conventions (work-dir deliverable naming)

Inspection of `.fugue/work/` verified conventions:

- Work directories carry the full commission identifier: `AUTHORITY-CHORAIS-MVP-ER-01-<SUBJECT>-01` (e.g. `...-WS4-PARALLELISM-AND-COORDINATION-01`). This commission's directory `AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01` exists and was **empty** before this commission's deliverables — D1/D2/D3 are the first files written into it.
- Deliverable files inside a work directory use two styles:
  1. **Short-prefix style** (when subject is carried by the directory): `<WORKSTREAM>-D<n>-<TITLE>-01.md`, e.g. `WS3-B-D2-BINDING-IMPLEMENTATION-REPORT-01.md`, `WS4-D11-CHORD-SCHEDULING-REALISATION-MATRIX-01.md`.
  2. **Full-identifier style** (for cross-cutting or externally transmitted records): `<FULL-COMMISSION-ID>-<RECORD-TYPE>-01.md`, e.g. `AUTHORITY-CHORAIS-MVP-ER-01-WS4-CORRECTIVE-ACCEPTANCE-DISPOSITION-01.md`.
- Numeric suffix `-01` marks the record's generation/version within its name.
- This commission's mandated filenames follow style 2 with deliverable-letter prefixes: `D1-EXISTING-DOCUMENTATION-AND-EXAMPLE-INVENTORY-01.md`, `D2-CHORD-LANGUAGE-DOCUMENTATION-COVERAGE-MATRIX-01.md`, `D3-DEVELOPER-TUTORIAL-SCENARIO-CATALOGUE-01.md` — consistent with repo conventions.

## 9. Fixtures and Sanity Tooling (referenced by D2/D3)

Verified by listing:

- **Chord fixture corpus:** 92 `.chord` files under `tests/fixtures/` (verified count), including `tests/fixtures/scena/` (positive parser fixtures: `full.chord`, `minimal.chord`, `ingress.chord`, `providers.chord`, `registry.chord`, `resources.chord`, `run.chord`, `safety.chord`, `memory.chord`, `allow_deny.chord`; negative fixtures under `tests/fixtures/scena/invalid/` ×10; snapshot JSON under `canonicalisation/` and `validated/`) and `tests/fixtures/runtime/` (WS3-A `fa01`–`fa08`, WS3-B `fb01`–`fb04`, plugins `system_probe_reference.chord`) plus `tests/fixtures/concurrency/` (parallel fixtures: `parallel_actions.chord`, `parallel_fanout.chord`, `parallel_strategy.chord`, `parallel_join_strategies.chord`, `parallel_timeout.chord`, `aggregate_strategy_quorum.chord`) and `tests/golden/errors/` (e.g. `aggregate_parenthesised_quorum.chord`, `parallel_parenthesised_quorum.chord`, `parallel_lowercase_strategy_all.chord`).
- **Sanity command:** `chord-sanity-all` is registered in `pyproject.toml` (entry point `chord.tools.chord_sanity:main_all`) with wrapper `scripts/chord-sanity-all`; `scripts/chord-sanity` exists as an executable (356 bytes).
- **Conformance/test anchors verified present:** `tests/unit/test_ws1_*` (probe manifest admission, plugin manifest loader, probe adapter, runtime fidelity, semantic fidelity, I11 loader/distribution, phase4/5 entrypoint parity, version carrier), `tests/unit/test_ws3a_binding_realisation.py`, `tests/unit/test_ws3a_system_probe_sp_a.py`, `tests/unit/test_ws3b_join_result_binding.py`, `tests/unit/test_ws3b_fixture_corpus_fb.py`, `tests/unit/test_ws3b_system_probe_sp_b.py`, `tests/unit/test_ws4_parallel_coordinator.py`, `tests/unit/test_ws4_runtime_loop_parallel.py`, `tests/unit/test_ws4_stage_executor_parallel.py`, `tests/test_g3_parallel_aggregate.py`.
- **Accepted evidence posture (cited from accepted tranche facts, 2026-12-14):** WS-1 CLOSED/ACCEPTED (R5 END-USER-REALISED, two recorded qualifications: plugin identity collision RC-I11-1, registry precedence RC-P4-1); WS-4 CLOSED/ACCEPTED; WS3-A ACCEPTED AND COMPLETE (C-8a CLOSED, R4 RUNTIME-REALISED, C8A-01..10 + SP-A1..A4); WS3-B ACCEPTED AND COMPLETE (C-8b CLOSED, R4 RUNTIME-REALISED, C8B-01..12 + SP-B1..B5); chord-sanity-all 118/118; unit regression 10,351 passed / 12 skipped / 0 failed. **Deferred/unrealised:** WS3-C interpolators (not opened), WS3-D memory (not opened), WS-5 persona execution (not opened), WS-6 cluster cognition, MCP integration, Lattice knowledge integration (not authorised).

## 10. UNVERIFIED / Unknowns Register

| Item | Status |
|---|---|
| Deep content of ~20 `docs/` subdirectories (naming, other, test_dir, diffs, conversations, sdk, envelopes, phases, personas, references, implementation, deliverables, installation-and-guides, cli, providers, user/chord) | UNVERIFIED — existence verified, one-line purposes inferred from names/landings only. |
| Currency of `docs/guides/` content vs realised MVP execution | UNVERIFIED beyond grep evidence — guides predate WS-1/WS-3/WS-4 acceptance; treat as potentially drift-prone. |
| Whether any doc site build consumes `docs/examples/` | UNVERIFIED — `docs/site-automation/` exists but its pipeline was not traced. |
| `docs/runtime/overview.md` and `docs/runtime/metadata.md` full content | UNVERIFIED (presence verified only). |
| Existence of a published docs site / hosted output | Not inspected; out of scope. |

## 11. Key Findings Summary (for completion recommendation)

1. **The MVP-realised capabilities (WS-1 System Probe, WS-4 parallelism, WS3-A/B data flow) have zero user-facing documentation in `docs/`** — confirmed by targeted grep across the corpus. Coverage is confined to fixtures, unit tests, and `.fugue/` records.
2. `docs/examples/` is X.14/X.10-era: 13 files, none demonstrating realised MVP execution surfaces. `docs/examples/tutorials/` does not exist.
3. `docs/README.md` **does not exist** (commission premise corrected by inspection).
4. DOC-EX-001 / DOC-WT-001 / DOC-TUT-001 designator patterns are pre-recorded in ADDENDUM-DOC-MATRIX-01 (programme history) with no collisions anywhere in `docs/`; DOC-DP (WS-G/Lattice) and DOC-01..14 (parent criteria) are separate namespaces.
5. `docs/guides/GENERATION_BLUEPRINT.md` provides a reusable guide-template precedent but targets CLI-era content.
6. The repository's work-record conventions support the three mandated filenames as written.

End of D1.
