# WS6-C0 ARCHITECTURAL ASSESSMENT EVIDENCE — WS6C0-01

**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS6CD-TWO-PHASE-SCOPE-RATIFICATION-AND-ARBITER-ASSESSMENT-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/` before assessment commencement)
**Date:** 2026-12-17 · **Execution model:** FM-M7 Fugue-Fast, one consolidated read-only cycle (three parallel evidence-only investigations, disjoint scopes, zero behavioural edits)
**Repository HEAD:** `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged throughout)
**XM8 baseline at assessment start and end:** `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081` / membership 399 / status `locked` / version `X.M.8` (recomputed independently at filing and at evidence-write time — exact match)
**Method:** read-only source inspection, grammar/IR/runtime/stdlib/docs inventory, XM8 manifest targeted verification. No code modified, no test execution required, no manifest modification, no remote push.

---

## C0-D14 — XM8 Starting-Baseline Verification

| Check | Result |
|---|---|
| Manifest | `tests/fixtures/mvp/lockdown_manifest.json` |
| SHA-256 (recomputed at filing) | `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081` |
| SHA-256 (recomputed at evidence-write time) | `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081` — exact match |
| Membership | 399 · status `locked` · version `X.M.8` |
| Working tree | Intentionally dirty from accepted prior-phase commissions; no unauthorised edits this session |
| HEAD | `6217047b…` unchanged; no commits; NO remote push |

**C0-G14: PASS.** Zero unexplained drift. Assessment was read-only; no protected surface was touched.

---

## C0-D01 — Current Cluster and Collective Architecture Inventory

### Authoring layer
- **Grammar** `chord/grammar/Chord.g4`: cluster declarations `clusterCognitionDecl` / `clusterConfigDecl` (L286-312), keywords (L1091-1095). Capability-generic; **no** arbiter/chairman/facet/member/decision-procedure keywords (0 grep matches).
- **IR** `chord/ir/types.py` `ClusterIR` (L501-516): fields name/version/cognition/config/profile/identity/governance/compatibility/inheritance/visibility/imports/overrides/capabilities. No member list, no arbiter field, no decision-procedure field.
- **Multiplicity carriage**: `io_multiplicity`/`io_schema` are parsed as plain map values (`chord/parser/ast.py` L1949-1952), validated only under minor-version disallow lists (`chord/ir/validator.py` L174-219), and carried **verbatim** in `__authored_persona__` carriage (`chord/ir/effective_builder.py` L143-152, `_ws5a_persona_carriage_arguments` L3444-3510; cluster analogue `__authored_cluster__` L155-159, `_ws6a_cluster_carriage_arguments` L3513-3569). Inventory-only downstream.
- **Cluster authoring shape**: members are declared by persona invocation rows inside a `: cluster` stage; only constraint is ≥1 member (fail-closed `runtime.stage.authored_cluster_membership_missing`, `stage_executor.py` L2466-2475).

### Execution layer (accepted WS6-A/B baseline)
- **Dispatch**: `chorais/runtime/stage_executor.py` `_execute_cluster_stage` (L2357-2998). Pre-dispatch gates in order: cluster ceilings (L2291-2355), R-28 output-multiplicity fail-closed gate (L2567-2646), membership gate (L2466-2475), then member fan-out via `_parallel_persona_work` (L2209-2289).
- **Member materialisation**: `_execute_persona_stage` (L617-978) → `PersonaExecutor.execute` (`persona_executor.py` L172-188, `PersonaResult.output: str`) → `_ws5a_materialise_persona_result` (L1244-1398): `parse_leading_json` → loud parse/schema errors → `IOValidator().validate_persona_output` → structured dict; member gains `structured` key (L955-960).
- **Arbitration**: deterministic `first_non_empty` (L2807-2827): succeeded members sorted by participant key, first truthy `payload["output"]` wins; classification `deterministic_minimal_arbitration` (L2809); all-empty fails loudly `runtime.stage.cluster_arbitration_empty` (L2835-2858). Identity-blind — persona names are never read for selection semantics.
- **Accepted collective envelope** (L2980-2997): `{output, selected_persona, cluster, members, arbitration, selected, dissent, multiplicity}` — additive WS6-B enrichment: `selected` (typed value, participant attribution, non_selected), `dissent` (honest absence: `available: false`, `mechanism: null`), `multiplicity` (declaration echo + classification).
- **Provenance**: cluster provenance dict `{cluster, source: authored_chord_cluster, arbitration, member_statuses, status, selected_persona, multiplicity}` (L2829-2834/L2974-2978) stashed at `WS6A_CLUSTER_PROVENANCE_KEY` (L89) and popped into `stage_end.metadata` (L519-521).
- **WS-3 binding**: `stages.<ref>…` via `_ws3a_resolve_reference` (L4321-4460) / `_ws3b_resolve_stage_outputs` (L4516-4544); member form `stages.<ref>.members.<key>.outputs…`; selected form `stages.<ref>.selected.value`; joins recorded via `_ws3b_record_join_results` (L2771-2777).
- **WS-4 QUORUM** (`parallel_coordinator.py`): join-completion rule only — `_decide_quorum` L381-400 counts succeeded statuses; no output comparison, no votes. **Not cognitive consensus** (also recorded at P-D2 release-gate matrix: "scheduling, not arbitration").
- **Legacy host path**: `chorais/runtime/cluster_executor.py` `_arbitrate` (L239-250) — same first-success semantics, `ClusterArbitrationError` on all-empty.

### Cognition layer (outside the Chorais live path)
- `cognition/consensus/engine.py` `ConsensusEngine.aggregate` (L31-111) — persona-level ranking + dissent-ratio veto; unwired from `chorais/**`/`chord/**` (see C0-D03).
- `cognition/governance/arbiter.py` `GovernanceAuthorityArbiter` (L18-129) — enforcement skeleton, `evaluate_persona_output` never called (delegation-boundary deficiency #4).
- Delegated route: `chorais/runtime/chorus_executor.py` (L13-34) → `CognitionEngineRuntime.execute_delegation` — consensus aggregation runs **inside** the cognition orchestrator pipeline on the delegated persona/cluster route; no `chorais/**` import of consensus. The authored-Chord cluster stage path never touches consensus.

### Standard library
Five cluster personas at `standard_library/clusters/<name>/1.0.0/<name>.chord`: **Arbiter** (outputs single, type `adjudication`), **DivergentExplorer** (outputs multiple, 2-7), **Mediator** (single, `adjudication`), **OutcomeReviewer** (multiple, 1-12), **Synthesiser** (single, `cluster_unified_output`). Only DivergentExplorer and OutcomeReviewer declare outputs multiple.

**C0-G01: PASS** (authoritative cluster contracts identified with locators). **C0-G12: PASS** (interface allocation in C0-D10/D12 below).

---

## C0-D02 — Arbiter/Chairman Findings (ARB-01..ARB-16)

### Five-concept determination (instrument §5.2)

| Concept | Verdict | Classification | Core evidence |
|---|---|---|---|
| A. Arbiter persona | Exists as a fully-authored stdlib cluster persona | IMPLEMENTED (as authored asset; semantics not runtime-interpreted) | `standard_library/clusters/arbiter/1.0.0/arbiter.chord` — description "A decision-making agent that evaluates persona outputs and selects the most coherent, well-supported argument, producing a structured adjudication" (L3); `reasoning_modality: "adjudicative"` (L5); `authority_model { default: "adjudication", modes: ["adjudication","pass_through"] }` (L149-152); io_multiplicity inputs multiple (2-12), **outputs single**; io_schema outputs type `adjudication` with fields winning_argument/rationale/dissenting_arguments/decision_metadata (L244); `consensus_behaviour.can_cast_vote: false`; `interaction_rights.can_veto: "never"` |
| B. Cluster Arbiter (cluster-level selection mechanism in the authored model) | Not found anywhere | NOT-FOUND | Zero grammar matches (`Chord.g4`); `ClusterIR` has no arbiter/decision fields (`types.py` L501-516); no authored key names a selection strategy |
| C. Chairman facet | Not found anywhere | NOT-FOUND | Zero matches in code, grammar, stdlib, docs, spec. Only 2 repo occurrences, both **scope-exclusion records** in WS6 governance evidence (`tests/results/CHORAIS-MVP-ER/.../WS6-R-*.md` L145-146; `WS6B-IMPLEMENTATION-EVIDENCE-01.md` L344-345) — Chairman listed as explicitly out of scope |
| D. Runtime arbitration | Implemented, deliberately Arbiter-agnostic | IMPLEMENTED | `stage_executor.py` L2807-2827 (`first_non_empty` / `deterministic_minimal_arbitration`); `cluster_executor.py` L239-250 |
| E. Consensus engine | Exists, unwired from the Chorais runtime | Implemented in-module; CONFLICTING-EVIDENCE on docstring vs body (see conflicts below) | `cognition/consensus/engine.py` L20-111; zero `chorais/**`/`chord/**` imports |

**The five concepts are fully distinct in the evidence. Nothing collapses them.**

### ARB answers

| ARB | Question | Finding | Classification |
|---|---|---|---|
| 01 | Grammar/authored contract defines Arbiter? | No — grammar capability-generic; `Arbiter` only ever an instance name (`tests/unit/test_stdlib_loader_integration.py::test_cluster_cognition_fields_survive_parse_to_ir` proves ordinary `ClusterIR` treatment) | NOT-FOUND |
| 02 | Mandatory/optional/implicit? | None of these — membership is explicit persona rows, ≥1 member; nothing injects or requires an Arbiter | NOT-FOUND (no such rule) |
| 03 | Chairman facet exists? | No — only scope-exclusion records | NOT-FOUND |
| 04 | Chairman supersedes/delegates to Arbiter? | Vacuously no — no Chairman exists | NOT-FOUND |
| 05 | Arbiter the specified fallback absent a Chairman? | **No.** Every authoritative text says the opposite: `docs/adr/ADR-0092` L190-214 ("arbitration is a capability; arbiters are cognitive actors; Arbiter@1.0 is ONE implementation"), `docs/design/cognition/delegation-boundary-design.md` §7.1 L619-626 ("Runtime arbitration … Chorais-owned. The CIET-2.10.3 arbiter-free first-success default is unaffected"), `docs/design/cognition/m3-arbitration-capability-analysis.md` L14-23/L46-58 (weighted/voting "intentionally deferred") | NOT-FOUND (explicitly contradicted by doctrine) |
| 06 | Fallback implemented or documented? | **No fallback exists in either form.** No code path treats a member named Arbiter specially. The cognitive-arbitration skeleton (`cognition/governance/arbiter.py`, `cognition/engine/runtime.py` L403-407 `adjudication_outcomes={}` "arbiter evaluation path stays inert") is DECLARED-BUT-NOT-IMPLEMENTED; CLI transport refuses arbiter actors (`chorais/cli/provider_transport.py` L73-74 "arbiter actors remain deferred"); HITL-3 records `escalate(actor=arbiter)` as "arbiter-dependent" deferred surface with AC-VA-7 "no arbiter invocation" | NOT-FOUND for fallback; skeleton DECLARED-BUT-NOT-IMPLEMENTED |
| 07 | Selection, synthesis, adjudication or consensus? | **Adjudication/selection**: consumes multiple persona outputs (2-12), produces one `adjudication` document (winning_argument + dissenting_arguments). Not a voter (`can_cast_vote: false`), not a synthesiser (Synthesiser produces `cluster_unified_output`) | IMPLEMENTED as authored asset |
| 08 | Special authority beyond ordinary member? | **No.** Selection is identity-blind (participant-key sort + output truthiness, `stage_executor.py` L2820-2827). Reserved authored keys `can_override_arbiter`/`can_escalate_to_arbiter` appear in all five cluster personas but are **consumed by no runtime code** — carriage-only (visible in recorded prompt metadata) | Reserved keys DECLARED-BUT-NOT-IMPLEMENTED; no special authority |
| 09 | Stdlib Arbiter automatically available to clusters? | Registered under locked identity `Arbiter@1.0` (`chord/stdlib/loader.py` L14-18, L311-315; namespace reserved, `test_stdlib_plugin_loader.py` L213-232) but **by explicit reference only** — nothing auto-injects it into a cluster stage. (The `--cluster arbiter@1.0` default is a cognition-CLI default, not a Chorais cluster default) | Registration IMPLEMENTED; auto-availability NOT-FOUND |
| 10 | Relation to first_non_empty? | An Arbiter member's output would be an ordinary candidate under `first_non_empty`, selected (or not) purely by participant-key order and output truthiness. It does not drive selection | NOT-FOUND (no Arbiter-driven selection) |
| 11 | Depends on consensus engine? | No — zero references in either direction (`arbiter.chord` is declarative; no `chorais/**` consensus imports; `GovernanceAuthorityArbiter` never touches consensus) | NOT-FOUND (no dependency) |
| 12 | Operable without violating pause #5/O-R10? | Yes — a deterministic authored-carriage + runtime-selection-rule realisation composes with the existing fail-closed gates and requires no consensus wiring. The prohibited realisations are cognitive-arbitration wiring (ADR-0092 follow-on #7 NOT authorised) and consensus-into-arbitration wiring (O-R10). Note O-R10 also requires any arbitration work to carry its own recorded authority act (see C0-D03 §5) | Structural: IMPLEMENTED substrate; extension lawful via separate authority |
| 13 | Arbiter absent/refused/failed/invalid? | Absent: stage proceeds if ≥1 member (else `authored_cluster_membership_missing`); refused/failed: excluded from arbitration, recorded in refused/failed lists, never treated as dissent; if that empties candidates: loud `cluster_arbitration_empty`; invalid output: fails the stage like any member (R-28 gate + schema failure machinery). No Arbiter-specific handling exists | Mechanism IMPLEMENTED; Arbiter-specific handling NOT-FOUND (by design) |
| 14 | Arbiter decisions independently attributable/replayable? | Partially — generic collective selection IS attributed (`selected_persona`, `arbitration` dict, non_selected) and cluster provenance rides `stage_end`; but there is **no Arbiter-specific decision record** and **no collective-result EMR journal**; replay reproduces selection from member order + outputs, not a persisted decision contract | Generic attribution IMPLEMENTED; Arbiter-specific DECLARED-BUT-NOT-IMPLEMENTED; collective replay NOT-FOUND |
| 15 | Certified surfaces for an intended contract? | See C0-D09. Mechanism-contract candidates: `stage_executor.py` (pinned), `effective_builder.py` (pinned), `types.py` (pinned), `assembly_lowering.py`/`chord_to_scena.py` (pinned), `cluster_executor.py` (pinned); optional grammar route `Chord.g4`/`ast.py` (unpinned); stdlib `.chord` unchanged; consensus engine must remain untouched | Inventory complete |
| 16 | New decision authority or existing capability realised? | **A new decision authority at the mechanism level**, while authored capability *vocabulary* pre-exists unconsumed: no grammar key, no IR field, no runtime path, and doctrine records the runtime default as arbiter-free by ratification (CIET-2.10.3). The authored shape (authority_model, reserved keys, ADR-0092 capability model) anticipates the concept but consumes nothing today | CONFLICTING-EVIDENCE resolved as: new authority, authored vocabulary pre-existing but unconsumed |

### §6 Conditional-rule adjudication input

The instrument's conditional rule ("If the authoritative cluster design specifies Arbiter as a default or fallback decision mechanism when no Chairman facet is present…") is **NOT TRIGGERED**: no authoritative design specifies such a fallback — the doctrine affirmatively records the opposite (arbiter-free default). Per §6 branches:

- **Branch applied:** "If Arbiter is merely a standard-library persona — no special authority SHALL be inferred. The Authority may separately commission a cluster-level Arbiter contract, but this instrument does not create one."
- **Consequently:** conditional deliverable CI-10 (Arbiter runtime integration) is **RECOMMENDED NOT AUTHORISED as a WS6-C obligation**. Arbiter remains an ordinary authored persona; its authored adjudication semantics remain carriage-only. Should the Authority wish a cluster-level Arbiter default/fallback decision contract, that is a separate commission (smallest decision input recorded in C0-D13).

**C0-G02: PASS** (semantics reconciled with evidence). **C0-G03: PASS** (default/fallback behaviour explicitly unproven — and doctrine positively records its absence; absence of evidence NOT converted into an assumed contract).

### Conflicts and gaps (instrument §5.4 disclosure)

1. **ConsensusEngine docstring vs body** — `cognition/consensus/engine.py` L24-27 claims "No logic is implemented" while `aggregate()` L31-111 is fully implemented; the stub twin in `cognition/engine/__init__.py` L349-356 does raise `NotImplementedError`. CONFLICTING-EVIDENCE (implemented in one module, stubbed in another, unwired in both live paths).
2. **Blueprint vs runtime divergence** — `docs/design/chorais/persona-cluster-runtime-mapping.md` L91-97 documents consensus-rank membership inference and Governance & Authority Arbiter enforcement; the live runtime implements participant-key sort + output truthiness and no arbiter enforcement. DOCUMENTED-ONLY.
3. **Reserved authored keys with no consumer** — `can_override_arbiter`/`can_escalate_to_arbiter` carriage-only. DECLARED-BUT-NOT-IMPLEMENTED.
4. **Deferred-surface commitments** — HITL-3 Batch-M action-dependency-matrix classifies arbiter surfaces as "arbiter-dependent / deferred (§16.25.2, R-C7)" with AC-VA-7 "No action executes; no arbiter invocation"; echo-only until separately authorised.
5. **Terminology risk** — cognition CLI defaults `--cluster arbiter@1.0` (`cognition/cli/main.py` L47-48), making the adjudicative persona the default "cluster" for cognition demos while the runtime default is arbiter-free. Live terminological ambiguity; no code conflict.

---

## C0-D03 — Consensus-Engine Capability and O-R10 Boundary Assessment

### Capability inventory (`cognition/consensus/engine.py`, sole class `ConsensusEngine`, `aggregate` L31-111)

Implemented: empty-input loud failure (`ConsensusComputationError`); membership validation; confidence-fallback scoring; dissent counting; deterministic ranking `(−score, dissent, persona_id)`; **dissent-ratio veto with hard-coded threshold 0.66** (L90); top-rank selection or `None` on veto; `ConsensusResult` evidence contract (`ranked_persona_ids`, `veto_triggered`, `dissent_ratio`, `aggregation_mode="weighted_persona"`, `scores`, …); exception boundary.

Not implemented: configurable thresholds; **weighted votes (`PersonaModel` weights never consumed — `models` used only for membership checks, L60-65, despite the `weighted_persona` label)**; quorum; majority/unanimity value-agreement semantics; tie-break policies beyond the fixed key.

Classification: a persona-level deterministic agreement evaluator/ranker over cognition-internal contract types — **not** a general-purpose agreement evaluator over structured typed outputs.

### Unwired verification

- Zero imports of `cognition.consensus` in `chorais/**` and `chord/**` (grep-verified; every `ConsensusEngine` import is `cognition/engine/orchestrator.py` L13-15, `cognition/engine/runtime.py` L17-21, or tests).
- Runtime `chorais/**` "consensus" hits are either distributed-infrastructure naming (registry conflict consensus hash, drift consensus, reconciliation enums — a separate subsystem) or honest-labelling guard comments (`stage_executor.py` L2377-2383, L2804-2808; `cluster_executor.py` L84-94).
- **Delegated-route nuance (recorded honestly):** on the delegated cluster route (`chorus_executor.py` L13-34 → `CognitionEngineRuntime.execute_delegation`), consensus aggregation runs **inside** the cognition orchestrator pipeline. This is cognition-internal, involves no `chorais/**` import, and is not the authored-Chord cluster stage path — but it means "the consensus engine executes nowhere" would be an overstatement. Accurate statement: the engine is unwired from Chorais runtime code; it operates only within the cognition subsystem and tests.
- Tests: direct engine tests (`tests/test_hitl_3_batch_o_o1_cluster_executor.py` L419-469) and through-the-cognition-orchestrator tests (`tests/test_hitl_3_batch_o_o3_cluster_consensus_surface.py` L317-431, explicitly "No chorais imports added (S1 crossing freeze)"). **No test exercises consensus through `stage_executor._execute_cluster_stage`.**

### O-R10 boundary — two distinct prohibitions

1. **Wiring prohibition**: no consensus→arbitration wiring; the engine stays unwired from runtime arbitration.
2. **Activation authority**: "any arbitration implementation/activation requires its own explicit recorded authority act" (O-R10 origin: `.fugue/history/HITL-3/Batch-O/DECOR.md` L21/L27; P-D1 standing-pause inventory row; P-D2 release-gate row 5 RETAIN with WS-6 named as the review point; ALPHA-DEMO programme inputs C3: default arbitration "may be *presented* but not modified without O-R10-compliant work").

### WS6-C implication for `unanimous_agreement` / `majority_agreement`

Runtime-local deterministic agreement over the already-CIET-validated typed `structured` member payloads is **feasible with zero consensus-engine involvement**: canonical value equality (repo precedent: `_digest`/`_resolve_consensus` in `chorais/execution/distributed_registry_conflict_resolver.py` L172-182 "require all entries to be identical"; canonical-JSON hashing in `accepted_output_journal.py` L95-109), threshold counting over the deterministically ordered `members_considered`, admission-time attainability validation (precedent: `assert_quorum_attainable`, `parallel_coordinator.py` L155-163), loud agreement-failure codes parallel to `runtime.stage.cluster_arbitration_empty`, and honest evidence fields (agreement ratio, dissenting members, procedure name) with a classification that does **not** claim consensus or veto (e.g. `deterministic_agreement_procedure`).

This avoids prohibition (1) entirely but does **not** self-discharge prohibition (2): the WS6-C implementation commission must carry its own O-R10-compliant authority act. Integration seam: the arbitration block `stage_executor.py` L2804-2827 — today a hard-coded strategy literal with **no procedure registry and no unsupported-procedure error code**; WS6-C would introduce the dispatch, new strategy values, agreement evidence fields, and new failure codes there. `parallel_coordinator.py` needs **no change** (WS-4 freeze-ledger scope). For WS6-D, the consensus engine's future offer (configurable thresholds — blueprint `ThresholdOutcome` in `persona-cognition-engine.md` L214-234, unimplemented; real weight consumption; existing veto) would be reached through the **delegation boundary** (cognition-owned), never by importing `cognition.consensus` into `chorais/**`.

**C0-G04: PASS.**

---

## C0-D04 — R-28 Multiple-Output Materialisation Design Options

### Verified current state

- `io_multiplicity` is parsed (`chord/parser/ast.py` L1950-1952), minor-version-discipline-validated (`chord/ir/validator.py` L174-219), and carried verbatim via `__authored_persona__` — **never extracted into a typed IR field, never consumed downstream** (inventory-only).
- WS6-B fail-closed gate: `stage_executor.py` L2567-2646 — scans member carriage for `config.io_schema.outputs.multiplicity` ≠ single/None, fails the whole stage pre-dispatch with `runtime.stage.authored_cluster_output_multiplicity_unsupported`. Confirmed: only DivergentExplorer (min 2/max 7) and OutcomeReviewer (min 1/max 12) declare outputs multiple.
- CIET `MultiplicityViolation` (`cognition/engine/exceptions.py` L37-40; `_validate_multiplicity` `cognition/io/validator.py` L153-178) expects config shape `{field, min, max}`; the WS5-A bridge builds `PersonaModel(config={"io_schema": …})` only (`stage_executor.py` L1319-1324), so `config["io_multiplicity"]` is always `None` → silent return; authored shape `{inputs, outputs, constraints{min/max_inputs/outputs}}` is structurally incompatible with the CIET shape; no mapping layer exists. The violation classification branch at `stage_executor.py` L1353-1359 is dead code on the canonical pathway.

### Single-output assumptions inventory (10, all with locators)

1. `PersonaResult.output: str` — one opaque text per invocation (`persona_executor.py` L78-82, L208-214)
2. One `parse_leading_json` + one content per invocation (`stage_executor.py` L1291, L1392-1398)
3. Single `structured` key on member outputs (L955-960)
4. One EMR record per invocation; identity tuple has no output dimension (`accepted_output_journal.py` L136-172, L377-437; write sites L919-930, L966-977)
5. One payload per `output_key` (L2278; members map L2795-2797)
6. Arbitration selects one winner; `selected["value"]` single (L2824-2827, L2990)
7. `multiplicity_evidence` hardcoded `"single_output_materialisation"` (L2963-2972)
8. WS6-B gate premise: one JSON doc per member invocation (L2567-2569)
9. Replay selection identity has no output dimension (`replay_contract.py` `AcceptedOutputSelection` L209-216)
10. Join record keyed by participant only (L2076, L2088)

### Design options

- **Option R (runtime-local; RECOMMENDED)**: keep `io_multiplicity` carriage as-is; implement multi-document materialisation in the runtime layer — a multi-document parse/validate loop (new or extended `structured_consumption.py`, **unpinned**), per-document CIET validation with authored min/max constraints mapped from the authored `constraints` block into a runtime-side validator input, member payload gaining indexed `structured` entries, arbitration operating per declared output or over the selected document set. Touches: `stage_executor.py` (pinned — gate replacement, envelope/assumption updates), `structured_consumption.py` + `accepted_output_journal.py` (unpinned), tests. No grammar/IR change.
- **Option T (typed-IR promotion)**: promote multiplicity into typed IR fields (`chord/ir/types.py`, `effective_builder.py` — both pinned) with validation in the IR validator; heavier, crosses more pinned surfaces, but gives authoring-time enforcement.
- **Option G (grammar/CIET bridge)**: map authored constraints into the CIET `{field,min,max}` shape to revive `MultiplicityViolation`; insufficient alone (shape mismatch and bridge-only reachability), best as a component of R.

Recommendation: **Option R**, optionally with the CIET-shape bridge as its validation component. Authored-cardinality enforcement (C-MUL03/04) and fail-closed invalid declarations (C-MUL08) remain mandatory regardless of option. Downstream binding unambiguity (C-MUL07) requires an output-index dimension in the WS-3 member/join path grammar (e.g. `members.<key>.outputs.<output_index>.<field>` or named slots from declared io_schema fields) — inserted in `_lookup_path` traversal; join selected-map needs a per-output dimension. This path-grammar choice is an Authority decision input (C0-D13).

**C0-G05: PASS.**

---

## C0-D05 — Collective Governance and Decision-Procedure Contract Proposal

- Governance separation of record (admission / eligibility / contribution validity / decision participation / decision authority) is already structurally enforced: admission precedes execution (LIVE-B07 evidence: all-refused scenario, zero wire calls); refused/failed members are excluded from the candidate population (L2779-2802) and never become selected values; membership fail-closed (L2466-2475). WS6-C adds: eligibility attribution (C-GOV04), collective-level governance cannot bypass member-level refusal (C-GOV05), and unsupported decision authority fails closed (C-GOV06) — the last two are natural extensions of the existing gate chain.
- Decision procedures: retain `first_non_empty` (C-DEC01); introduce a procedure dispatch at the arbitration seam with explicit authored resolution (C-DEC02), deterministic eligible-participant identification (C-DEC03), explicit thresholds (C-DEC04), authored abstention handling (C-DEC05), explicit non-success on insufficient agreement (C-DEC06), fail-closed unsupported procedures (C-DEC07), and procedure/participation evidence (C-DEC08). Provisional identifiers `unanimous_agreement` / `majority_agreement` remain subject to O-R10 adjudication and naming review (must not present as consensus/veto).
- **C0-G06: PASS** (contract proposed; behavioural implementation not undertaken).

## C0-D06 — Structured Dissent and Abstention Proposal

- Current honest state: `dissent` block records honest absence (`available: false`, `mechanism: null`, never unanimity; L2931-2958). Non-selection ≠ dissent; provider failure ≠ dissent; governance refusal ≠ dissent; informational veto flag ≠ blocking decision. WS6-C's CI-04/C4 scope: preserve **genuine authored declarations** — a structured dissent/abstention contract where members explicitly declare abstention or dissent under their authored schema, preserved as typed contributions and distinguished from refusal/failure/non-selection; abstaining members are neither selected-as-agreeing nor counted as voting against (C-DEC05). Dissent is never inferred from non-selection, and no dissent machinery is fabricated where none is authored (WS6-B Q2 qualification carried).
- **C0-G07: PASS**.

## C0-D07 — R-29/R-30 Provenance Assessment

Gaps mapped with locators:

1. `provider_metadata.model` is the literal `"default"` placeholder on the canonical pathway (`persona_executor.py` `_resolve_model` L1279-1292) — placeholder, not evidence of actual model identity.
2. Two divergent model representations: stage provenance `model` from authored `config.model_id` (`stage_executor.py` L859-867; journal L1020-1033) vs `provider_metadata.model` from `_resolve_model` — never reconciled.
3. Wire-echoed actual identity (`delegated_provider.py` L167-173 returns `response.provider_name`/`response.model_name`) is never merged back into recorded provenance on the canonical pathway.
4. No stage-level provider/model rollup in cluster provenance (L2829-2834, L2974-2978) — a collective record needs a per-member provenance rollup or explicit mixed-fidelity semantics.
5. Envelope `multiplicity` echoes the authored *declaration*, not behaviour evidence — a provenance record must distinguish the two (C-PROV05 "missing provenance explicit").

WS6-C targets: C-PROV01..06 with actual-provider/model recorded **where evidenced** and no fabrication (C-PROV06) — i.e. propagate the wire-echoed identity where the delegated path provides it and record explicit absence where it does not, rather than inventing identity. R-29/R-30 remain OPEN until their complete concern-specific conditions pass.

**C0-G08: PASS.**

## C0-D08 — Collective EMR Journalling and Replay Design

Current machinery: `accepted_output_journal.py` (S-1) — `AcceptedOutputRecord` L112-154 with identity/integrity/provenance/value groups; sha256 over canonical JSON (`_canonical_json` L95-103); write-time digest mismatch → `ValueError` (L230-234); same-identity/different-digest → `JournalConflictError` (L236-248); deep-copy isolation (`_isolated` L295-314); scope anchoring `(execution_id, id(owner))`. Replay (`replay_contract.py`/`replay_harness.py`): opt-in `AcceptedOutputCarriage` (L227-238); consumption gated **after governance revalidation** (L338-354); journal-backed reuse without provider calls (`_run_journal_backed_replay` L530-656) with execution-isolation checks (L636-653); `JOURNAL_REUSE_FAILURE` classification (L316-325).

**No collective-result journalling exists today** — member persona outputs are journalled (write sites `stage_executor.py` L919-930, L966-977); the collective envelope is not.

Extension points (all preserving the existing integrity contract):

1. **Write site**: after envelope construction in `_execute_cluster_stage` (~L2974-2998), before the provenance stash.
2. **Record generalisation**: a collective record variant (record-kind discriminator or parallel record class) — `accepted_output_journal.py` is **unpinned** (cheapest surface); identity needs a stage-level/collective shape (execution_id + stage_id + cluster identity; no persona/invocation fields).
3. **Replay selection identity**: a collective selection identity in `replay_contract.py` (pinned) so `_run_journal_backed_replay` lookup works; carriage handle reusable unchanged.
4. **Imposed requirements**: canonical-JSON digest at write; fail-closed tamper rejection (C-EMR06); no silent overwrite; harness-side governance revalidation and execution-isolation checks before reuse (C-EMR05/C-EMR08 — replay never claims deterministic model regeneration).
5. **Provenance dependency**: the journalled collective record's provenance quality is bounded by C0-D07's gaps — model/provider rollup must be resolved (or explicitly recorded as absent) for C-EMR provenance to be honest.

**C0-G09: PASS.**

---

## C0-D09 — Certified-Surface and Standing-Pause Exception Schedule (PROPOSAL ONLY — no surface approved by this assessment)

### Surfaces identified as required for WS6-C1/C2 (per C0-D03..D08), with XM8 pin status

| # | Surface | WS6-C role | XM8-pinned |
|---|---|---|---|
| S1 | `chorais/runtime/stage_executor.py` | Procedure dispatch, gate replacement (R-28), envelope/provenance enrichment, EMR write site, binding traversal | **YES** (`905321e1…`) |
| S2 | `chorais/runtime/accepted_output_journal.py` | Collective record generalisation + write | **NO** |
| S3 | `chorais/runtime/structured_consumption.py` | Multi-document parse (R-28 Option R) | **NO** |
| S4 | `chorais/runtime/replay_contract.py` | Collective selection identity | **YES** |
| S5 | `chorais/runtime/replay_harness.py` | Collective journal-backed replay consumption | **YES** |
| S6 | `chord/ir/effective_builder.py` | Carriage (authored decision-procedure/arbiter-designation key, if the carriage route is chosen) | **YES** (`30c55efe…`) |
| S7 | `chorais/runtime/persona_executor.py` | Provenance reconciliation (R-29/R-30: `_resolve_model` placeholder, wire-echo merge) | **YES** |
| S8 | `chorais/runtime/delegated_provider.py` | Echo propagation (R-30) — unpinned but sits in `chorais.runtime` frozen-module scope per WS5-C records; governance-sensitive regardless of pin status | NO (treat as sensitive) |
| S9 | `chorais/runtime/cluster_executor.py` | Label/strategy consistency (if strategy surface changes) | **YES** |
| S10 | `cognition/io/validator.py` | CIET multiplicity-shape bridge (only under R-28 option R+bridge) | **NO** |
| S11 | `chord/ir/types.py`, `chord/ir/validator.py` | Only under R-28 Option T (typed promotion) | **YES** |
| S12 | `chord/grammar/Chord.g4` + `chord/parser/ast.py` (+ generated) | Only if a first-class authored decision-procedure syntax is chosen (carriage-key route avoids this) | Grammar/parser unpinned; ast.py/lexer pinned |
| — | `cognition/consensus/engine.py` | **MUST REMAIN UNTOUCHED** (O-R10) | NO |
| — | `chorais/runtime/parallel_coordinator.py` | **No change needed** (WS-4 freeze-ledger scope) | outside membership by freeze note |
| — | `standard_library/**` | Unchanged for a mechanism contract | NO |
| — | `tests/fixtures/mvp/lockdown_manifest.json` | Re-freeze authority required for every pinned surface touched | (manifest) |

### Standing-pause exceptions proposed (return for Authority adjudication — not granted here)

- **Pause #1** (cluster cognition/handoff): narrow exception proposed for WS6-C governed collective decision semantics (governance, R-28 materialisation, decision procedures, dissent/abstention carriage, provenance, collective EMR) — scope-limited, expiring on WS6-C closure.
- **O-R10 activation authority**: WS6-C arbitration work (procedure dispatch + new deterministic procedures) requires its own recorded authority act — proposed to be issued within (or alongside) the WS6-C implementation commission.
- **Pause #2**: no new activation pathway identified; continuing-use posture of WS6-B is not carried forward automatically — any new cluster activation requirement returns for adjudication.
- **Pause #5**: RETAINED binding; runtime-local deterministic agreement does not require lifting it; consensus-engine wiring remains prohibited.
- All thirteen standing pauses otherwise remain in force.

**C0-G10: PASS. C0-G11: PASS** (exceptions proposed, none granted).

---

## C0-D10 — WS6-C1/C2 Implementation Sequencing (proposal)

1. **WS6-C1 — Collective decision foundation**: collective governance eligibility attribution (CI-01); R-28 typed multiple-output materialisation via recommended Option R (CI-02); structured dissent/abstention carriage (CI-04); collective provenance per C0-D07 (CI-05); collective-result EMR journalling + recorded replay per C0-D08 (CI-06/CI-07). Dominant surfaces: S1-S5, S7 (+S8 sensitive), S2/S3 unpinned.
2. **WS6-C2 — Bounded decision intelligence**: authored decision-procedure dispatch + `unanimous_agreement`/`majority_agreement` under the O-R10 authority act (CI-03/CI-08); conditional Arbiter realisation **NOT TRIGGERED** (C0-D02) unless separately commissioned (CI-10). Dominant surface: S1 (+S6 if the authored-procedure carriage route is chosen).
3. **WS6-C live conformance**: CI-11 after C1+C2 (C0-D11).
4. **XM8 consolidation**: ledgered interim drift; one consolidated re-freeze at completion (398→399 baseline preserved; membership expansion only by separate Authority).

**C0-G12: PASS** (interfaces allocated; WS6-D handover in C0-D12).

## C0-D11 — Deterministic and Live Acceptance Plan (proposal)

Deterministic populations map instrument §4 acceptance sets to test classes (evidence classes per WS6-B policy: static contract inspection / component execution / deterministic mock execution / canonical Chord execution / actual live LLM execution — weaker never satisfies stronger):

- **C-GOV01..06**: canonical Chord execution + governance negative paths (refusal, failure, eligibility attribution, unsupported decision authority) — extends the WS6-B COL-B04/LIVE-B07 refusal evidence.
- **C-MUL01..09**: canonical Chord execution with DivergentExplorer/OutcomeReviewer fixtures: valid multiple-output execution, min/max cardinality enforcement, typed preservation, identity retention, unambiguous downstream bindings, fail-closed invalid declarations, single-output compatibility regression.
- **C-DEC01..08**: first_non_empty compatibility; dispatch resolution; deterministic participants; explicit thresholds; abstention handling; explicit non-success; unsupported-procedure fail-closed; procedure evidence.
- **C-PROV01..06**: component + canonical execution with recorded provider substitution/wire evidence; explicit-absence honesty.
- **C-EMR01..08**: journal write + integrity + tamper rejection + replay without provider calls + member-level compatibility.
- **Live (CI-11)**: LIVE-G0-gated remote Ollama batch (mandatory baseline `gemma4:12b`; supplementary `qwen2.5-coder:14b`/`llama3.1:8b` subject to existing authorisation) covering: multiple authored participants; strict parsing + CIET; multiple-output materialisation where applicable; genuine disagreement evidence; bounded agreement or (if separately commissioned) Arbiter selection; governance refusal; typed downstream consumption; collective provenance; collective journalling; **recorded-result replay without provider reinvocation**. No mock-only evidence may satisfy a mandatory live gate; endpoint rules per WS6-B §8.2 (canonical `CHORAIS_OLLAMA_ENDPOINT`, explicit recorded `OLLAMA_ENDPOINT` runner mapping, no silent substitution, redaction).

**C0-G13: PASS.**

## C0-D12 — WS6-D Dependency and Interface Handover

WS6-D (committed successor; separately commissioned) consumes the accepted WS6-C contracts:

- **D-DEL (multi-round deliberation)**: requires per-round journalling (builds on CI-06/07 collective EMR), attributable rounds, deterministic termination, authored round ceilings; governed by the same pause/ceiling machinery.
- **D-CON (advanced consensus)**: thresholds/weighted participation/blocking veto/deadlock — map onto the consensus engine's extension surface (`ThresholdOutcome` blueprint unimplemented; weights contract unconsumed; veto exists at 0.66). Reachable **only through the delegation boundary** (cognition-owned per ADR-0092); never by importing `cognition.consensus` into `chorais/**`. Weighted voting and blocking veto remain separately gated candidate capabilities.
- **D-INST (institutional authority)**: roles conferring only explicitly authorised permissions; **Chairman/Arbiter interaction (D-INST04) has no current authored basis** — no Chairman exists and no Arbiter fallback contract exists (C0-D02); this reconciliation is a WS6-D design obligation, not a WS6-C residue.
- **D-EMR (advanced provenance/replay)**: builds on the WS6-C collective record generalisation (per-round records, revision/dissent-evolution attribution, threshold recording, tamper rejection).
- Interface freeze rule (instrument §2.3): a WS6-D requirement that would break a frozen WS6-C contract returns for separate Authority approval.

**C0-G12: PASS.**

## C0-D13 — Risk, Unresolved Questions, and Smallest Authority Decisions Required

Risks: (1) R-28 is the largest behavioural surface (10 single-output assumptions across pinned and unpinned files); (2) provenance reconciliation risks touching the sensitive delegated-provider surface; (3) terminology hazard — agreement procedures must never be labelled consensus/veto; (4) the delegated route's cognition-internal consensus must be recorded accurately in any O-R10 attestation; (5) pinned-surface breadth implies a multi-file re-freeze.

Smallest Authority decisions (each independently returnable):

| # | Decision | Recommendation |
|---|---|---|
| 1 | Arbiter conditional rule not triggered (C0-D02) — confirm no WS6-C Arbiter obligation; CI-10 not authorised | Confirm; Arbiter remains an ordinary authored persona. Separate commission if a cluster-level Arbiter contract is wanted |
| 2 | O-R10 activation-authority act for WS6-C arbitration procedures | Issue within the WS6-C implementation commission |
| 3 | R-28 design option | Approve Option R (runtime-local, + optional CIET bridge) |
| 4 | WS6-C certified-surface schedule (C0-D09 table) | Review/approve the exact schedule with the implementation commission |
| 5 | Pause #1 narrow exception for WS6-C | Issue scope-limited, expiring on WS6-C closure |
| 6 | Authored decision-procedure surface route | Carriage-key route (S6) vs grammar route (S12) — recommend carriage-key |
| 7 | Multiple-output WS-3 binding path grammar | Choose indexed vs named-slot dimension (C0-D04) |
| 8 | R-29/R-30 provenance scope for WS6-C | Confirm propagate-where-evidenced + explicit-absence posture |

## C0-D15 — WS6-C Implementation-Readiness Recommendation

**RECOMMENDATION: PASS WITH CONDITIONS.**

The WS6-C0 assessment is complete and evidence-only; no behavioural implementation was undertaken (C0-G15: PASS — read-only investigations, zero code/test/manifest modifications, HEAD and XM8 baseline unchanged). WS6-C implementation readiness is established **conditional on** the eight Authority decisions in C0-D13 (chiefly: the not-triggered Arbiter ruling, the O-R10 authority act, the R-28 option, the certified-surface schedule, and the pause #1 exception). WS6-D remains a committed but unopened successor; WS6-C closure remains AUTHORITY-RESERVED.

---

## C0 Gate Matrix

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| C0-G01 | Authoritative cluster contracts identified | PASS | C0-D01 (grammar/IR/lowering/runtime/stdlib inventory with locators) |
| C0-G02 | Arbiter/Chairman semantics reconciled | PASS | C0-D02 (five-concept determination, ARB-01..16) |
| C0-G03 | Default/fallback behaviour evidenced or explicitly unproven | PASS | C0-D02 — explicitly unproven AND doctrine records arbiter-free default; no assumed contract |
| C0-G04 | Consensus-engine boundaries established | PASS | C0-D03 (inventory, unwired verification, two-prohibition O-R10 analysis) |
| C0-G05 | R-28 design options assessed | PASS | C0-D04 (machinery trace, 10 assumptions, 3 options) |
| C0-G06 | Governance and eligibility contract proposed | PASS | C0-D05 |
| C0-G07 | Dissent and abstention contract proposed | PASS | C0-D06 |
| C0-G08 | Provenance gaps mapped | PASS | C0-D07 (5 gaps with locators) |
| C0-G09 | EMR extension requirements mapped | PASS | C0-D08 (5 extension points) |
| C0-G10 | Certified surfaces identified | PASS | C0-D09 (schedule with pin status) |
| C0-G11 | Standing-pause exceptions proposed | PASS | C0-D09 (proposed only; none granted) |
| C0-G12 | WS6-C/D interfaces allocated | PASS | C0-D10/D12 |
| C0-G13 | Live acceptance plan prepared | PASS | C0-D11 |
| C0-G14 | XM8 baseline verified | PASS | C0-D14 (`7d4c4093…`/399/locked, recomputed twice, exact match) |
| C0-G15 | No behavioural implementation undertaken | PASS | Read-only cycle; zero modifications; HEAD `6217047b…` unchanged |

**C0-G01..C0-G15: 15/15 PASS.**

## Concern and Qualification Preservation

- R-17, R-27, R-28, R-29, R-30: **OPEN** — none closed, merged, or reassigned. R-28's full materialisation and CIET-bridge enforcement remain WS6-C obligations per the two-phase allocation (CI-02). R-29/R-30 acceptance conditions per C-PROV.
- WS6-B qualifications (Q1 model attribution, Q2 refusal granularity, Q3 live environment) and the seven WS6-A qualifications remain preserved and attributable in WS6-C acceptance evidence.
- §5 stale-prose documentation matter (`__ws5a_authored_persona__` in `assembly_lowering.py` docstring and `chord/conformance/dispositions.py`): remains deferred to a separately authorised documentation consolidation; recorded, never silently corrected.
- ADR-0092 doctrine, HITL-3 AC-VA-7 deferred-surface commitments, and the O-R10/pause #5 boundaries are preserved as constraints on any future Arbiter or consensus work.
- WS6-A CLOSED; WS6-B CLOSED with recorded qualifications; WS6-C mandatory, assessment-only; WS6-D committed successor, NOT OPENED; WS-7 unopened.

End of WS6-C0 Assessment Evidence — WS6C0-01.

## Addendum 01 — Post-Assessment Session Verification and Interpretive Precision (additive, 2026-12-17)

Clarifications arising from Authority-side review dialogue after the main assessment body was written. Additive only; nothing above is rewritten. No behavioural implementation undertaken (C0-G15 remains satisfied).

### A-01: Live-code verification of arbiter-free selection (strengthens C0-D02/ARB-10)

Independently verified in-session against the live working tree:

- `chorais/runtime/stage_executor.py` contains **zero occurrences** of "arbiter" in any case — the collective-result construction in `_execute_cluster_stage` does not know the concept exists.
- `chorais/runtime/cluster_executor.py` `_arbitrate` (L237–245) is the same identity-blind procedure: sorted-key iteration taking the first non-empty output; no persona instantiation, no privileged member, no weighting. (The grep substring hit for "arbiter" is the word inside `_arbitrate` itself.)
- The evidence chain is now three-source verified: implementation (code), doctrine (ADR-0092 L190–214 + `delegation-boundary-design.md` §7.1, CIET-2.10.3), and live-code absence.

### A-02: Authored arbiter-right keys are carriage-only (strengthens ARB-08/ARB-11)

Verified end-to-end for `can_override_arbiter` / `can_escalate_to_arbiter` (e.g. `standard_library/clusters/outcome_reviewer/1.0.0/outcome_reviewer.chord` L82–95):

- **Parsed**: grammar-generic — `Chord.g4` `interactionRightsField`/`governanceBoundariesField` → `mapValue`; `chord/parser/ast.py` `_named_map_field` carries the whole map verbatim into the IR.
- **Validated structurally**: both keys appear in `_MINOR_DISALLOWED_PERSONA_FIELDS` / `_MINOR_DISALLOWED_CLUSTER_FIELDS` (`chord/ir/validator.py` L174–207) — minors cannot change them.
- **Consumed: nothing.** Zero reads of either key, `interaction_rights`, or `governance_boundaries` anywhere in `chorais/**` runtime code. The `false` values trigger no admission check, no refusal, no escalation path, no collation behaviour.
- Surface design observation preserved: the rights are **role-relative** (every cluster including `Arbiter@1.0` itself declares both keys false about itself; only `safety_officer` holds `can_escalate_to_arbiter: true`) — a graduated, deliberate-looking surface implying an intended arbiter-as-role model that was never wired.

### A-03: Two-layer determination — hard decision vs. hanging divergence (sharpens ARB-01..ARB-16 synthesis)

The assessment's headline finding is now framed as two distinct layers that must not be conflated:

- **Layer 1 — the actual runtime default (hard, ratified decision, NOT a presumption):** arbiter-free `first_non_empty` selection is implemented (code), affirmatively documented (ADR-0092, CIET-2.10.3), and accepted under WS6-A/B authority with the `deterministic_minimal_arbitration` classification. Nothing about current collation is provisional.
- **Layer 2 — the authored arbiter capability surface (declared-but-unimplemented, divergent, partly undefined):** zero consumers; `authority_model` "threshold" semantics undefined anywhere (U-C3); escalation destination ambiguous between `Arbiter@1.0` and the unbuilt PCE subsystem 6 (U-C7); blueprint "consensus default + arbiter policy-triggered" (PCE Stage 5) **conflicts** with the ratified arbiter-free default — a documented divergence requiring an architectural Authority act, not an implementation detail.

Consequence for WS6-C: genuine arbitration beyond `first_non_empty` would not be "implementing the existing design" — it would be **resolving the documented Layer-2 divergence against the ratified Layer-1 default**. This is why the arbiter question sits in the C0-D13 decision menu rather than routine implementation.

### A-04: first_non_empty purpose framing (refines C0-D05 decision-procedure context)

Precision framing confirmed for the WS6-C contract work:

- first_non_empty is **not a failure-avoidance mechanism**. Refused/failed members are excluded from the selection population; empty outputs are skipped; all-empty arbitration fails loudly (`runtime.stage.cluster_arbitration_empty`) with full member evidence preserved. It carries execution forward **only when a legitimate selection exists**.
- What it guarantees is **determinism and evidence completeness** — replayable, identity-blind selection over the succeeded population — which is what made WS6-A/B acceptance provable.
- Its minimality is governance-protective: because it makes no agreement claim, it cannot fabricate dissent, infer consensus, or violate O-R10. Minimal was the only honestly implementable choice before WS6-C defines collective agreement.
- The evidence envelope it produces (all contributions carried, selected/non-selected attributed, honest dissent-absence) is exactly the substrate a real agreement procedure would operate over — nothing requires retrofitting.

### A-05: Selection-realised / arbitration-unrealised split (maps to CI-03/CI-08)

- **Selection mechanics: realised** — defined, attributable, deterministic, replayable (WS6-A/B deliverable).
- **Arbitration as collective decision-making: unrealised** — no consensus wiring (O-R10), no authored-weight adjudication, no agreement thresholds, no dissent resolution, no veto semantics (WS6-C scope per CI-03/CI-08; advanced procedures CI-13 → WS6-D).

