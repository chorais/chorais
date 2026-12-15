# D2 — CHORD LANGUAGE DOCUMENTATION COVERAGE MATRIX 01

| Field | Value |
|---|---|
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 |
| Deliverable | D2 — Chord Language Documentation Coverage Matrix |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Executor | Zed |
| Date | 2026-12-14 |
| Classification | Documentation planning deliverable — no implementation |

Read-only inspection deliverable. Existing-coverage claims are grounded in direct inspection of `docs/` on 2026-12-14 (see D1 for the full inventory and grep evidence). Accepted-capability claims are cited from accepted tranche evidence dated 2026-12-14. Deferred capabilities are labelled EVIDENCE-PENDING throughout — no deferred capability is represented as realised.

Developer journey objective (commission §3) used as the assessment yardstick: a developer progresses **problem → concepts → design → Chord source → capabilities → providers/plugins → execution → outputs → governance → diagnosis → extension/testing**.

---

## 1. Coverage Legend

| Assessment | Meaning |
|---|---|
| EXISTING | Substantive developer-facing documentation exists and is materially accurate for the realised capability. |
| PARTIAL | Some developer-facing documentation exists but is incomplete, pre-MVP-era, design-only, or drift-prone for the realised capability. |
| MISSING | No developer-facing documentation exists for the capability. |

Realisation levels cited: WS-1 (R5 END-USER-REALISED, CLOSED/ACCEPTED, qualifications RC-I11-1, RC-P4-1); WS-4 (CLOSED/ACCEPTED, runtime-realised); WS3-A and WS3-B (ACCEPTED AND COMPLETE, C-8a/C-8b CLOSED, R4 RUNTIME-REALISED). Deferred: WS3-C interpolators, WS3-D memory, WS-5 persona execution, WS-6 cluster cognition, MCP integration, Lattice knowledge integration — none opened/authorised.

## 2. Coverage Matrix — 12 Mandatory Documentation Families

| # | Family | Existing coverage (paths) | Assessment | Missing for developer journey | Realised capabilities relevant | Deferred capabilities relevant |
|---|---|---|---|---|---|---|
| 1 | Language reference | `docs/chord/language_overview.md`, `docs/chord/grammar_reference.md`, `docs/chord/scena_syntax.md`, `docs/chord/dotted_identifier_policy.md`, `docs/chord/references_and_paths.md`; `docs/spec/chord/` (frozen EBNF, language spec, governance blocks) | **PARTIAL** | Parallel/aggregation grammar (parallel blocks, ALL/FIRST/ANY, QUORUM, NAMED wait, aggregate strategy, timeouts, empty-scope refusal) documented **nowhere** in `docs/chord/` or `docs/spec/chord/` (grep-verified zero hits). Qualified MVP-era reference roots (`inputs.`/`stages.`/`joins.`/`error.`/`memory.`) absent from `references_and_paths.md` (pre-MVP wording). Stages → capabilities → providers → execution narrative absent. | WS-1/WS-4/WS3-A/WS3-B grammar is realised and frozen in the sanity corpus (118/118) | WS3-C interpolator syntax; WS3-D memory references (syntax must NOT be documented until opened) |
| 2 | Getting started | `docs/start-here.md`, `docs/index.md`, `docs/guides/getting-started.md`, `docs/guides/GENERATION_BLUEPRINT.md`, `docs/examples/basic_scena.md` (contains `chord run/test/explain/inspect` usage for `examples/chord/basic.chord`) | **PARTIAL** | No getting-started path reaches the realised MVP execution surface: no "run a composition with a real plugin, see governed execution, inspect provenance" arc. Guides are CLI-era; `docs/README.md` absent; no developer-journey map from problem → concepts → design → source → execution. | `chord run`/`chord test`/diagnostics commands (demonstrated for basic.scena); deterministic pipeline | Nothing — getting-started is buildable from realised capabilities |
| 3 | Plugin tutorials | `docs/design/capabilities/tools/*` (7 design-era files: intrinsic-tools, provider-backed-tools, provider-binding-contract, tool-execution-contract, tool-governance-contract, tool-metadata-schema, tools-pack-v1); `docs/runtime/entrypoint.md`, `docs/runtime/api_freeze_contract.md` | **MISSING** (as tutorials; design material PARTIAL as background) | No developer-facing tutorial on building, manifesting, registering, and invoking a canonical plugin. Plugin manifests/loaders documented only in `.fugue/` acceptance records and unit tests. Design-era tool contracts predate canonical plugin execution realisation. | WS-1 canonical plugin execution, plugin manifests, loaders, admission (R5) — tests: `test_ws1_plugin_manifest_loader.py`, `test_ws1_probe_manifest_admission.py`, `test_ws1_i11_loader_disposition.py`, `test_ws1_i11_real_distribution.py` | Broader plugin ecosystem/publishing surfaces beyond realised WS-1 scope |
| 4 | System Probe | **None in `docs/`.** Grep for "system probe" across all `docs/*.md`: zero matches | **MISSING** | Everything: what the System Probe is, its four operations, invocation shape, expected outputs, provenance/replay of probe runs, and the two accepted qualifications (plugin identity collision RC-I11-1; registry precedence RC-P4-1) honestly stated. | WS-1 System Probe R5 END-USER-REALISED, four operations; fixtures `tests/fixtures/runtime/ws3a/fa03_probe_authored_input.chord`, `tests/fixtures/runtime/plugins/system_probe_reference.chord`; SP-A1..A4, SP-B1..B5 | None — fully realised |
| 5 | Parallel execution | `docs/adr/ADR-0158-registry-family-governance-model.md` and `docs/audit/rc-reconciliation/ARCHITECTURAL_TRUTHS.md` mention quorum/aggregate (governance/audit context, not user docs) | **MISSING** | Sequential-vs-parallel authoring, join semantics from the author's perspective, timeouts on parallel scopes, empty-scope refusal, participant attribution — no user-facing page. Fixtures exist and are undocumented: `tests/fixtures/concurrency/parallel_fanout.chord`, `parallel_actions.chord`, `parallel_strategy.chord`, `parallel_timeout.chord`, `parallel_join_strategies.chord`; tests `test_ws4_parallel_coordinator.py`, `test_ws4_runtime_loop_parallel.py`, `test_ws4_stage_executor_parallel.py`, `test_g3_parallel_aggregate.py`. | WS-4 CLOSED/ACCEPTED: ALL/FIRST/ANY, QUORUM, NAMED wait, aggregate strategy, timeouts, empty-scope refusal, participant attribution | None — fully realised |
| 6 | Coordination | Same as family 5 (no user-facing separation of parallelism vs coordination exists) | **MISSING** (PARTIAL only in audit/ADR prose) | Aggregate-strategy semantics, QUORUM selection behaviour, join-result hand-off to tools as an authoring concern. Fixtures: `tests/fixtures/concurrency/aggregate_strategy_quorum.chord`; WS3-B join fixtures `fb01_any_winner_reference.chord`, `fb02_quorum_selected_results.chord`, `fb03_participant_qualified_reference.chord`, `fb04_join_to_tool_handoff.chord`; C8B-01..12. | WS-4 coordination + WS3-B join results (R4 RUNTIME-REALISED) | None — fully realised |
| 7 | Data flow (inputs, stage outputs, qualified references, joins) | `docs/chord/references_and_paths.md` (dotted-path parsing, `inputs.<key>` roots — pre-MVP), `docs/scena/effective_ir.md` (`inputs.*`, node refs, `uses` aliases, `InvalidReferencePathError`), `docs/scena/ir.md`, `docs/examples/basic_scena.md` (stage transitions) | **PARTIAL** | No coverage of composition inputs binding, stage-output consumption, qualified references `stages.`/`joins.`/`error.` (grep-verified absent), missing-reference loud failure, literal preservation, binding governance, participant-qualified join results. All realised with fixtures: `tests/fixtures/runtime/ws3a/fa01_inputs_reference.chord`..`fa08_error_reference.chord`; tests `test_ws3a_binding_realisation.py`, `test_ws3b_join_result_binding.py`, `test_ws3b_fixture_corpus_fb.py`; C8A-01..10. | WS3-A (R4): inputs, stage-output consumption, loud failure, literal preservation, binding governance; WS3-B (R4): participant-qualified results, ANY winner, QUORUM-selected results, join-to-tool hand-off, failed/late-result exclusion, stage identity mapping | `memory.` root semantics (WS3-D not opened) |
| 8 | Interpolators | `docs/design/chord/filters.md`, `docs/design/language/*`, `docs/design/x11-scena-execution-and-invocation-design.md`, `docs/design/scena-execution/SCENA-EXECUTION-PIPELINE-ANALYSIS.md` (design-era only); `tests/test_hitl_2_batch_f_interpolation.py` (test artefact) | **MISSING** (user-facing) | Everything: interpolator syntax, typed values, evaluation semantics. Design-era material exists but does not describe a realised runtime capability. | None | WS3-C interpolators — **NOT OPENED. EVIDENCE-PENDING. No tutorial or reference may be generated.** |
| 9 | Memory | `docs/design/capabilities/memory/memory-pack-v1-design.md` (design-era); cognition design corpus (`docs/design/cognition/*`, ADR-0092) | **MISSING** (user-facing) | Everything: memory reference semantics (`memory.` root), persistence/retrieval authoring. Note: `tests/fixtures/scena/memory.chord` exists as a parser-era scena fixture — it is NOT runtime memory evidence and must not be cited as such. | None | WS3-D memory — **NOT OPENED. EVIDENCE-PENDING.** |
| 10 | Governance | `docs/spec/chord/chord-governance-blocks.md`, `docs/examples/chord-example-language-governance-transitions.md` (`@policy(strict)`, `goto`/`when`), `docs/guides/governance.md`, `docs/scena/allow_deny` fixtures (`tests/fixtures/scena/allow_deny.chord` + invalid variants), `docs/runtime/errors.md` (error namespaces), `docs/design/capabilities/tools/tool-governance-contract.md` (design-era) | **PARTIAL** | No user-facing documentation of admission and refusal on the realised canonical plugin execution path (WS-1 governance refusal), how `fa07_governance_metadata.chord` expresses governance, how refusal surfaces to the developer and is diagnosed. Existing governance docs are language-block/spec-era and predate the MVP admission path. | WS-1 governance refusal (realised, R5); WS3-A binding governance; WS-4 empty-scope refusal | Persona/cluster governance beyond realised scope |
| 11 | Troubleshooting | `docs/guides/debugging.md`, `docs/guides/distributed-debugging.md`, `docs/guides/trace-analysis.md`, `docs/user/debugging.md`, `docs/user/runtime-debugger-*-guide.md`, `docs/runtime/errors.md`, `docs/examples/replay_inspection.md` (replay failure outcomes) | **PARTIAL** | No troubleshooting content for realised MVP failure modes: missing-reference loud failure (`fa08_error_reference.chord`), empty-scope refusal, timeout cancellation, join exclusion of failed/late participants, provider identity errors, plugin admission refusal, the two accepted WS-1 qualifications as known issues. Error taxonomy (`docs/runtime/errors.md`) predates MVP-era binding/parallel error surfaces. | WS3-A loud-failure diagnostics; WS-4 timeout/empty-scope diagnostics; WS-1 refusal diagnostics | Diagnostics for WS3-C/WS3-D/WS-5 surfaces (not realised) |
| 12 | Testing (fixtures, chord-sanity-all, conformance, regression) | `docs/guides/testing.md`, `docs/guides/golden-files.md`, `docs/guides/performance-testing.md`, `docs/guides/determinism.md`, `docs/guides/replay-determinism.md`, `scripts/chord-sanity` + `scripts/chord-sanity-all` (wrapper; entry point `chord.tools.chord_sanity:main_all` in `pyproject.toml`), `docs/examples/basic_scena.md` (references `tests/examples/test_basic_scena_x142.py`) | **PARTIAL** | No developer-facing explanation of: the 92-file `.chord` fixture corpus and its organisation (`scena/` positive + `invalid/` negative + snapshots; `runtime/ws3a|ws3b|plugins`; `concurrency/`; `golden/errors/`), conformance identifiers (C8A-01..10, C8B-01..12, SP-A1..A4, SP-B1..B5), what `chord-sanity-all` (118/118) validates, the regression posture (10,351 passed / 12 skipped / 0 failed), or how to add fixtures and validate them. | All realised workstreams' test corpora (WS-1, WS-4, WS3-A, WS3-B) | Testing surfaces for WS3-C/WS3-D/WS-5 (no corpora exist — must not be implied) |

## 3. Coverage Against the Developer Journey (commission §3)

| Journey step | Best current coverage | Gap severity |
|---|---|---|
| Problem | `docs/guides/` (CLI-era), `docs/start-here.md` | High — no problem-first MVP narrative |
| Concepts | `docs/start-here.md`, `docs/chord/language_overview.md`, `docs/scena/overview.md` | Medium — language concepts present; runtime/capability concepts absent |
| Design | `docs/design/*` (design-era corpus) | Medium — extensive but stale relative to MVP realisation |
| Chord source | `docs/chord/`, `docs/scena/` | High — no parallel/joins/binding source documentation |
| Capabilities | `docs/design/capabilities/*` | High — design-only; no realised-capability tutorials |
| Providers/plugins | `docs/providers/`, `docs/design/capabilities/providers/`, `docs/examples/provider_scena.md` | High — provider examples are X.14-era; canonical plugin path undocumented |
| Execution | `docs/runtime/`, `docs/examples/basic_scena.md` | Medium — frozen API documented; MVP execution experience undocumented |
| Outputs | `docs/examples/replay_inspection.md`, `docs/runtime/envelopes.md` | Medium — replay mechanics documented; MVP join/aggregate outputs undocumented |
| Governance | `docs/spec/chord/chord-governance-blocks.md`, `docs/guides/governance.md` | High — refusal/admission on realised path undocumented |
| Diagnosis | `docs/guides/debugging.md`, `docs/runtime/errors.md` | High — MVP-era failure modes undocumented |
| Extension/testing | `docs/guides/testing.md`, `docs/guides/golden-files.md`, `scripts/chord-sanity*` | High — fixture/conformance/sanity corpus undocumented |

## 4. Realised vs Deferred Capability Register (matrix-wide)

**Realised and citable in future documentation generation:**
- WS-1: canonical plugin execution; System Probe (four operations); provider identity and arguments; governance refusal; provenance/replay — CLOSED/ACCEPTED, R5 END-USER-REALISED, with recorded qualifications RC-I11-1 (plugin identity collision) and RC-P4-1 (registry precedence). Qualifications must accompany any generated content.
- WS-4: sequential vs parallel; ALL/FIRST/ANY; QUORUM; NAMED wait; aggregate strategy; timeouts; empty-scope refusal; participant attribution — CLOSED/ACCEPTED.
- WS3-A: composition inputs; qualified references (`inputs.`/`stages.`/`joins.`/`memory.`/`error.` grammar; `memory.` realisation pending WS3-D); stage-output consumption; missing-reference loud failure; literal preservation; binding governance — ACCEPTED AND COMPLETE, C-8a CLOSED, R4 RUNTIME-REALISED; fixtures fa01–fa08; conformance C8A-01..10, SP-A1..A4.
- WS3-B: participant-qualified results; ANY winner; QUORUM-selected results; join-to-tool hand-off; failed/late-result exclusion; stage identity mapping — ACCEPTED AND COMPLETE, C-8b CLOSED, R4 RUNTIME-REALISED; fixtures fb01–fb04 + `system_probe_reference.chord`; conformance C8B-01..12, SP-B1..B5.
- Corpus posture: chord-sanity-all 118/118; unit regression 10,351 passed / 12 skipped / 0 failed.

**Deferred — EVIDENCE-PENDING (must be labelled, never implied realised):**
- WS3-C interpolators — not opened.
- WS3-D memory — not opened (the `memory.` qualified-reference grammar is ratified but not runtime-realised).
- WS-5 persona execution — not opened (X.10-era persona-registry examples in `docs/examples/chord-example-persona-compatibility.md` are deterministic-selection era content, NOT persona execution evidence).
- WS-6 cluster cognition — not realised.
- MCP integration — not realised (`docs/examples/mcp_scena.md` is X.14.2C-era envelope mapping content, not MVP MCP integration evidence).
- Lattice knowledge integration — not authorised.

## 5. Family-Level Feasibility Signal (feeds D3)

| Family | Ready to document from realised evidence? |
|---|---|
| Language reference (realised subset) | Yes — after authoring passes over fixtures/sanity corpus |
| Getting started | Yes |
| Plugin tutorials | Yes, WS-1 scope only, with qualifications stated |
| System Probe | Yes |
| Parallel execution | Yes |
| Coordination | Yes |
| Data flow | Yes, minus `memory.` (WS3-D pending) |
| Interpolators | No — EVIDENCE-PENDING |
| Memory | No — EVIDENCE-PENDING |
| Governance | Yes, realised scope |
| Troubleshooting | Yes, realised failure modes |
| Testing | Yes |

**Net matrix finding:** of the 12 mandatory families, 0 are EXISTING, 7 are PARTIAL, 5 are MISSING. All MISSING families except Interpolators and Memory become documentation-ready purely from accepted evidence already in the repository (fixtures, conformance tests, `.fugue/` records). Interpolators and Memory are EVIDENCE-PENDING and must remain DESIGNATED-only until their workstreams open and accept.

End of D2.
