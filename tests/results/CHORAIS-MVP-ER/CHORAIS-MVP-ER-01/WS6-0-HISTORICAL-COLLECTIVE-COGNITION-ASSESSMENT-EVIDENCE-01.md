# WS6-0-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-EVIDENCE-01

Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01 · Workstream: WS-6 (Cluster and Collective Cognition) · Phase: WS-6.0
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6-OPENING-AND-HISTORICAL-COLLECTIVE-COGNITION-ASSESSMENT-01 (filed verbatim 2026-12-16 at `.fugue/history/CHORAIS-MVP-ER/programme-history/`)
Authority: figurativelycthulhu · Executor: Zed · Classification: READ-ONLY assessment, implementation authority NONE
Date: 2026-12-16 · HEAD: `6217047b1753cb224bf1e887cace9e41903f4dbe` · XM8 manifest: `e900b64979b1772d4a3208f2be8d00e7894d9aba2073740e47499014f9f72e5b` / 398 (verified, unchanged)
Execution model: FM-M7 Fugue-Fast, one consolidated read-only cycle · Deliverables: WS6-0-D1..D16 · Gates: WS6-0-G01..G16

## Scope and method

Read-only consolidated assessment executed per commission §18: historical source inventory, current architecture audit, collective-authority analysis, minimum-delta assessment, proposed acceptance tests, governance and preservation review. Zero runtime, grammar, parser, certified-surface, XM8 or `.fugue/work/` modification. All locators verified against the working tree at HEAD `6217047b…`. Historical findings carry the commission §3 classification vocabulary; no historical proposal is represented as current authority. No stop condition (§19) was triggered; no material historical-instrument conflict was found (§D1.9).

---

## WS6-0-D1 — Historical Cluster Intent Reconstruction

### D1.1 Original conception (ORIGINAL INTENT)

Clusters were introduced (Branch-0 Task 10, 2026-03-29) as a **runtime multi-persona execution construct**: a named group of persona assets invoked together under one identity, combining outputs through a single arbitration step. Lifecycle: context init → routing → fan-out → arbitration → result construction, with **broadcast routing default** and **first-success arbitration default**. Locators: `.fugue/history/BRANCH-0_core-runtime/X0-initial-tasks/X.1-x2-ebnf-ir/2026-03-29-branch-0-task-10-execution-semantics-runtime-foundations.md:231-234` (lifecycle), `:276` (broadcast default), `:128` (first-success default).

### D1.2 Deliberate deferral at inception (DEFERRED CAPABILITY)

The founding record states **"weighted/voting/scoring arbitration remains intentionally deferred."** The problem clusters solved was *parallel invocation + simple output selection*; richer collective semantics were parked at day zero. Same file `:231-234`. Corroborated: `.fugue/history/CIET-2.10/CIET-2.10.3-technical-blueprint.md:48` (deterministic persona routing, first-success arbitration ratified).

### D1.3 Not teams or institutions (ORIGINAL INTENT)

The founding semantics are **cognitive assemblies of persona actors**, not social organisations: members are persona assets (`Name@Version` refs), routing is cognitive, output is one arbitrated result. No social/organisational vocabulary appears in the founding record. Institutional vocabulary appears late and only as assessment/UX naming: "Governed Congregation" (ALPHA-DEMO AC-4) is a presentation label with "zero code referents today" — `.fugue/history/ALPHA-02/session-log.md:308`; `.fugue/history/ALPHA-01/SUCCESSOR_INPUTS.md:35`.

### D1.4 Three senses of "cluster" (ACCEPTED DESIGN disambiguator)

Batch-N foundations §1 disambiguates three senses: (i) **cognitive-actor cluster** (the relevant sense), (ii) chorus-graph cluster fragment `Cluster ::= "{" { requires } "}"`, (iii) sutarti distributed-runtime cluster (mesh; consensus/replication "deliberately never built" — `.fugue/history/BRANCH-0_core-runtime/X11-X13_misc/2026-05-31-sutarti.engine.registry.contract-suite-definition.md:56-58`). Locators: `Batch-N/cluster-materialisation-foundations.md:24-36` (under `.fugue/history/HITL-3/`). Most apparent historical conflicts dissolve under this disambiguation.

### D1.5 Collective identity, nesting, membership dynamics (UNRESOLVED HISTORICAL QUESTION / IMPLEMENTED minimal form)

- Collective identity exists only as **runtime envelope identity**: `RuntimeIdentityEnvelope.cluster_id` (`chorais/runtime/admissibility.py:190-200`) and `ClusterDefinition` requiring `cluster_id`/`version` (`cognition/cluster/model.py:37-65`). IMPLEMENTED CAPABILITY (bounded); identity-as-cognitive-actor ("who speaks for the cluster") is UNRESOLVED.
- **No nesting**: canonical grammar admits only `cluster > cognition` / `cluster > config` (`spec/chord.ebnf:321-345`); assemblies *reference* clusters via `UsesEntry ::= ("persona"|"cluster") NameWithVersion "as" Identifier` (`spec/chord.ebnf:710-712`) — composition, not containment. IMPLEMENTED CAPABILITY.
- **Static membership**: persona refs fixed at authoring; context-binding is the only runtime override (`chorais/runtime/cluster_executor.py:155-186, :127-130`). IMPLEMENTED CAPABILITY. Authored-membership integrity is a ratified constraint: alpha-personas corpus AP-1 "no fabricated membership" (`clusters/alpha-personas.json`).
- Dynamic/selected/delegated membership, member replacement, nested collectives: posed in this commission, never resolved historically. UNRESOLVED HISTORICAL QUESTION.

### D1.6 Binding architecture that survives (RATIFIED REQUIREMENT)

| # | Instrument | Content | Locators |
|---|---|---|---|
| B1 | M-R2 (Batch M) | Cluster grammar absorbed into canonical grammar — cluster is a grammar citizen | `.fugue/history/HITL-3/Batch-M/session-log.md:47, :148-149, :201, :481` |
| B2 | ADR-0092 §6 | **Arbitration is a capability; arbiters are cognitive actors**; runtime arbitration (Chorais-owned) separated from cognitive arbitration (Cognition-owned); actor types persona/cluster/arbiter | `docs/adr/ADR-0092*:147, :189-210` |
| B3 | ADR-0078 | Cluster as invocation kind `{tool, persona, cluster, memory, custom}` | `docs/adr/ADR-0078*:208, :250` |
| B4 | ADR-0094 | Cluster as stage semantic category; closed invocation-kind vocabulary | `docs/adr/ADR-0094*:24-25, :61` |
| B5 | ADR-0093 | Clusters as registry category; "decide cluster semantics" deferred | `docs/adr/ADR-0093*:65, :120, :451, :464` |
| B6 | CIET-2.10.3 | Deterministic persona routing + first-success arbitration | `CIET-2.10.3-technical-blueprint.md:48` |
| B7 | G-14 / O-R10 | **Consensus-before-arbitration ordering gate**; status note: "satisfaction of the ordering gate is not an activation authority" | `.fugue/history/HITL-3/Batch-O/DECOR.md:21, :27` |
| B8 | Batch-N foundations | Three-senses disambiguation; fence = loud typed refusal; D1/D2/D3/D6 cluster-materialisation architecture | `Batch-N/cluster-materialisation-foundations.md:24-183` |
| B9 | HITL-3 capability floor | "Governed cluster cognition executes end-to-end"; LLM-executing via provider route; **in-process consensus, not networked nodes** | `.fugue/history/HITL-3/HITL_3_PROGRAMME_COMPLETION_DETERMINATION.md:91, :125-126, :152, :231, :328-331, :373, :405` |
| B10 | Runtime ceilings | `RuntimeCeilings.max_cluster_fanout = 50`, `max_spawned_clusters = 50` | `chorais/runtime/admissibility.py:54-60` |

### D1.7 Bounded activation lift history (RATIFIED REQUIREMENT)

Cluster-activation authority was lifted exactly once, bounded: Batch-O O-R4 (activation lift bounded to Batch O) and O-R9 (ChorusExecutor unfencing); successor authorities P-S1 (expired with Batch P) and P-S2 (provider-path certified-surface authority); P-R4 mandates "extend the existing authoritative pipeline, no alternative pipeline". Locators: `Batch-O/DECOR.md:15, :20-23`; `Batch-P/DECOR.md:12-13, :18`. No standing activation authority exists today — pause #2 governs.

### D1.8 Superseded designs (SUPERSEDED DESIGN)

S1: Batch-K Addendum 2 §7 ("cluster grammar unification is ECOS-scoped") — overturned by M-R2 (`Batch-M/session-log.md:47, :148`). S2: L-R4 — superseded by M-R2 (`:149`). S3: "first_success" label — honestly relabelled `first_non_empty` by ALPHA-DEMO:2 Priority 4, **strategy not upgraded** (`.fugue/history/ALPHA-02/session-log.md:268-274`). S4: §16.25.2 cluster deferral ruling — sequentially resolved by the bounded Batch-O lift (`Batch-M/session-log.md:5317-5330`; `Batch-O/DECOR.md:15`). S5: PCE blueprint "Governance & Authority Arbiter" subsystem (2026-09-16, `docs/design/chorais/persona-cognition-engine.md:195-212`) — superseded by the implemented Batch N–P governance surface (`cognition/governance/arbiter.py`; `cognition/delegation/contracts.py:108-117`).

### D1.9 Conflicting instruments (§19 stop check — none live)

All found conflicts are resolved or explicitly disambiguated in the record: the five items in D1.7/D1.8, plus O-R10 gate-vs-activation disambiguation (D1.6 B7). Standing tension: ECOS charter E9/CC8 ("cluster capabilities become consumable, distributable") coexists with pauses #1/#2 — this is **capability-floor (past) vs future-authority (future) separation, not a contradiction**; the ECOS charter belongs to the pre-restart ECOS programme (2026-10-15; restarted per `PROGRAMME-RESTART-ECOS-01.md`), current ECOS state ECOS-F:17. Locators: `.fugue/history/ECOS-ecosystem-expansion/programme-charter.md:114, :117`; `programme-completion-model.md:58`. **No §19 material-conflict stop condition triggered.**

### D1.10 Answer to the Authority's framing question

The historical record supports the following determination: **Chorais clusters were designed as governed cognitive assemblies with delegated, minimal arbitration — not as institutions.** Genuine collective intelligence (panels, assemblies, voting, veto, delegated authority) was never part of the ratified cluster design; it is a *candidate capability space* whose institutional models are assessment candidates only. What exists is the capability floor: a governed cluster can execute members, rank/select through bounded mechanisms, preserve dissent evidence, and produce an attributable result — under pauses #1/#2/#5 for any future activation.

---

## WS6-0-D2 — Authority and ADR Inventory

**Cluster/cognition-governing ADRs:**

| ADR | Subject | Relevance |
|---|---|---|
| ADR-0078 | Effective IR v2 | Cluster as first-class invocation kind |
| ADR-0092 | Ownership boundaries and cognition delegation | **Central**: §6 arbitration-capability / arbiter-actor separation; runtime vs cognitive arbitration |
| ADR-0093 | Engine boundary | Clusters as registry category; cluster-semantics decision deferred |
| ADR-0094 | Unified stage-action semantic contract | Cluster as stage semantic category; closed vocabulary |

Verified NOT cluster-relevant (token hits only): ADR-0096, ADR-0098 (zero mentions); ADR-0124/0141 ("ADR clustering" = unrelated family sense); ADR-0134/0135/0137/0138/0140/0144/0149 (lattice/mesh/DF senses).

**Adjacent binding ADRs**: ADR-0113 (EMR replay-determinism conditions C-1..C-4; P9 Execution-Only continuity; P10 Replay-Deterministic Identity) and ADR-0162 (recovery excluded, architecture-only) remain binding on any collective replay ambition. **Governing instruments**: this commission; MVP standing-pauses review P-D2 matrix; future-concern registration instrument (R-28); EMR final closure confirmation (L230-236, L270-280 — WS-6 opening subjects incl. R-28, pauses #1/#2, consensus semantics, certified-surface requirements, XM8 preservation). Gate G02: PASS.

---

## WS6-0-D3 — Current Cluster Definition and Role Inventory

**The actual population is 13 distinct cluster identities over 15 `cluster > cognition` declarations (8 with `cluster > config` bodies)** — determined by exact count per commission §4, not assumed. Working tree excluding `archive/ build/ .venv*`:

| Identity | Source | Config |
|---|---|---|
| `Arbiter@1.0` | `standard_library/clusters/arbiter/1.0.0/arbiter.chord:1` | `:207` |
| `DivergentExplorer@1.0` | `standard_library/clusters/divergent_explorer/1.0.0/divergent_explorer.chord:1` | `:203` |
| `Mediator@1.0` | `standard_library/clusters/mediator/1.0.0/mediator.chord:1` | `:204` |
| `OutcomeReviewer@1.0` | `standard_library/clusters/outcome_reviewer/1.0.0/outcome_reviewer.chord:1` | `:204` |
| `Synthesiser@1.0` | `standard_library/clusters/synthesiser/1.0.0/synthesiser.chord:1` | `:205` |
| `BasicCluster@1.0.0` | `examples/chord/basic.chord:11` (+ two demo typo fixtures at `examples/demo/typo/typo_kw.chord:11`, `typo_stage.chord:11`) | — |
| `MCPCluster@1.0.0` | `examples/chord/mcp.chord:11` | — |
| `ProviderCluster@1.0.0` | `examples/chord/provider.chord:11` | — |
| `ReplayCluster@1.0.0` | `examples/chord/replay_inspection.chord:11` | — |
| `PipelineValidator@1.0` | `tests/fixtures/hitl_3/reference_corpus/batch_m/grammar_unification_ir_pipeline.chord:289` | `:495` |
| `DeliberationCouncil@1.0` | `tests/fixtures/hitl_3/reference_corpus/batch_o/cluster_materialisation_consensus.chord:524` | `:738` |
| `GovernedDeliberation@1.0` | `tests/fixtures/hitl_3/reference_corpus/batch_p/governed_cluster_capability_completion.chord:290` | `:504` |
| `LiteCluster@1.0` | `tests/fixtures/minor/minimal_cluster.chord:1` | — |

Non-executable definitions: 5 doc-only snippets (`docs/spec/chord/chord-language-spec.md:155` `ReviewCluster@1.0`; `docs/user/chord/03-choruses-assemblies-clusters.md:280, :284, :301, :442` — `ReviewTeam`, `ValidationCluster`, `DecisionCluster`, `ModelReviewBoard`); dangling references `tests/testdata/assembly_full_test.chord:18-19` (`DebateCluster@1.0`, `ArbiterCluster@1.0`, undefined in-file).

Runtime status: all clusters are **canonical declarations that parse and load to L1/L1-effective IR but never lower to stages and never execute on the authored path** (see D8). Stdlib cluster role fields (arbiter authority dial: `can_veto:"never"`, `can_cast_vote:false`, `can_cast_dissent:false` — `arbiter.chord:82-85, :94, :109-117, :149-152`) show voting structurally present but operationally inactive in all clusters (`docs/personas/cluster-field-taxonomy.md:80-86, :158-159`). Gate G03: PASS.

---

## WS6-0-D4 — Collective Authority and Role Matrix (WS6-H02)

| Role | Historical/ratified status | Current implementation | Distinction preserved? |
|---|---|---|---|
| Expert persona (member) | Epistemic contributor; persona assets under WS-5 canonical execution | `PersonaExecutor` (`chorais/runtime/persona_executor.py:134`) — full canonical persona path exists | Yes — member outputs never confer authority |
| Cluster | Invocation kind + grammar citizen; collective identity = runtime envelope only | `ClusterIR` (`chord/ir/types.py:502-516`); `RuntimeIdentityEnvelope.cluster_id` (`admissibility.py:190-200`) | Yes — no collective cognitive-actor identity |
| Arbiter | **Arbitration is a capability; arbiters are actors** (ADR-0092 §6); `Arbiter@1.0` is one implementation | `ClusterExecutor._arbitrate` (`cluster_executor.py:239-250`) = runtime arbitration, hard-coded `first_non_empty`; `ConsensusEngine` = cognitive arbitration component | Yes — capability/actor split ratified and implemented |
| Chair / presiding role | **No historical instrument defines a chair** | No chair construct in grammar, IR, or runtime | Distinction trivially preserved by absence; introducing one is R4/R5 and Authority-reserved |
| External governance authority | Governance admission is Chorais-owned; O-R10 ordering gate | `RuntimeAdmissibilityEngine` ceilings (`admissibility.py:807, :935-956`); cognition-pipeline engine-native fan-out ceiling (`cognition/engine/orchestrator.py:295-381`, precedence rights > governance_spec > default 50) | Yes — expert judgement ≠ governance authority |

Mandatory-distinction audit (§5): voting power is not provider admission — verified (voting inactive; admission is `RuntimeAdmissibilityEngine`). Arbitration ≠ consensus — verified (two separate machineries, deliberately unwired, O-R10). Chair ≠ final decision-maker — preserved by absence. Veto ≠ negative weight — verified (veto is a hard dissent-ratio flag in consensus, never a weighted term). Collective recommendation ≠ executable instruction — verified (no cluster output is consumed by any downstream stage today; nothing can execute on it). Gate G04: PASS.

---

## WS6-0-D5 — Institutional and Community Model Assessment (WS6-H03)

Candidate models assessed against existing Chord syntax (grammar: `chord/grammar/Chord.g4:288-310, :1093`; IR: `effective_builder.py:2312`) and runtime machinery. **All are assessment candidates, none authorised.**

| Model | Expressible in existing Chord syntax? | Existing machinery support? | Classification |
|---|---|---|---|
| Expert panel | Yes — `cluster > cognition` with member personas list | Partial — fan-out + `first_non_empty` arbitration exists (R2); synthesis beyond selection does not | Bounded integration; requires an accepted synthesis/decision-procedure contract (R4) |
| Senate (membership, deliberation, voting) | Cluster declaration expressible; **voting procedure is not** | No — voting structurally inactive everywhere (D3; `arbiter.chord:109-117`) | Requires new semantic contract (R4) + pause #5/#1 adjudication; **outside current MVP capability floor** |
| Republic (delegated representation) | Not expressible | No delegation semantics exist | Requires new semantic contract; defer beyond MVP (Option D candidate) |
| Veto council (blocking rights) | Not expressible | Veto exists only as informational dissent-ratio flag (`consensus/engine.py:88-91`, threshold 0.66, never blocks) | Requires new semantic contract (blocking veto ≠ flag); Authority-reserved |
| Chair-led committee | Not expressible | No chair construct | R5; defer beyond MVP |
| Consensus assembly | Cluster syntax yes; consensus-over-outputs machinery exists but unwired | `ConsensusEngine.aggregate` (`cognition/consensus/engine.py:31-111`) — weighted persona ranking with dissent/veto record; **consumed only by the cognition orchestrator, never authored execution**; O-R10 forbids consensus-into-arbitration wiring without its own discipline (`cluster_executor.py:85-91`) | Achievable through bounded integration **only after explicit O-R10 authority**; otherwise governance-blocked (R6 for wiring) |
| Adversarial panel | Not expressible | No structured-challenge machinery | R5; defer beyond MVP |
| Nested collective | **Grammar forbids nesting** (only `cluster > cognition/config`; assemblies reference clusters via `uses`) | No containment semantics | Requires new grammar — grammar/parser modification is prohibited by this commission's opening restrictions; **governance-blocked for MVP** |

**Answer to §6's central framing**: existing clusters can express a governed expert-panel-with-arbitration after a bounded integration; they cannot express senates, republics, veto councils, chaired committees, or nested collectives without new semantic contracts (and for nesting, new grammar). Gate G05: PASS.

---

## WS6-0-D6 — Consensus, Arbitration, Dissent and Veto Audit (WS6-H04)

| Mechanism | Existing implementation | Governing contract | Threshold/semantics | Failure semantics | Provenance/Replay |
|---|---|---|---|---|---|
| First-success selection | Historical default (Branch-0 Task 10 `:128`) | Superseded label (D1.8 S3) | — | — | Historical only |
| First-non-empty arbitration | **Implemented**: `ClusterExecutor._arbitrate` (`cluster_executor.py:239-250`), sorted persona-key order, `ClusterArbitrationError` on all-empty | CIET-2.10.3 + ALPHA relabel; metadata honestly records `"first_non_empty"` (`:91`) | First non-empty output wins | Explicit error, no member fallback beyond error | `arbitration_metadata` on `ClusterResult` (`:30-35`) |
| Weighted aggregation | **Implemented (component)**: `WeightCompositionEngine` (`cognition/weights/engine.py:25, :116-156`) — deterministic composition, dynamic rules fail-closed; consumed only by orchestrator | Batch-N D6 | `weighted_score = base × cluster × persona` | Fail-closed on rule errors | Recorded in result metadata `cognition.weights` (`:147-151`) |
| Majority/supermajority/unanimity voting | **Not implemented anywhere** | None | — | — | — |
| Consensus | **Implemented (component)**: `ConsensusEngine.aggregate` (`consensus/engine.py:31-111`) — per-member score (result.score else confidence else 0.0), deterministic sort `(-score, dissent, persona_id)`, `aggregation_mode="weighted_persona"` (`:98`) | O-R10 ordering gate (separate discipline required for wiring) | Ranking, not voting; selected output = top-ranked member payload | Deterministic tie-break by persona_id | First-class consensus record in `ClusterExecutionResult` metadata (`orchestrator.py:763-773` — ranked ids, selected id, dissent ratio, veto, aggregation mode) |
| Dissent preservation | **Implemented (evidence-level)**: `dissent_ratio = dissent_count/total` (`consensus/engine.py:88`) | Batch-N D3 | — | — | Ratio carried in consensus record |
| Minority reporting | **Not implemented** (dissent ratio only, no minority-position record) | — | — | — | — |
| Veto | **Implemented as informational flag only**: `dissent_ratio > 0.66` → veto flag, top-ranked still selected (`consensus/engine.py:90-91`); stdlib arbiter `can_veto:"never"` (`arbiter.chord:94`) | Cluster field taxonomy (`docs/personas/cluster-field-taxonomy.md:80-86`) | 0.66 hard-coded | Never blocks | Flag in consensus record |
| Abstention | **Not implemented** (no abstention status) | — | — | — | — |
| Deadlock | **Not implemented** (no deadlock detection in either machinery) | — | — | — | — |
| Failed collective decision | Partially: `ClusterArbitrationError` when no member produced output (`cluster_executor.py:247-250`) | `chorais/runtime/errors.py` | — | Explicit error | Error path provenance |
| WS-4 quorum | **Implemented as a completion gate only**: `_decide_quorum` (`parallel_coordinator.py:381-406`) counts successful participant statuses; never reads or aggregates outputs; `quorum_unattainable` fail-fast (`:396-405`); admission refusal `assert_quorum_attainable` (`:155-166`) | WS-4 join strategy vocabulary `all|first|any|named|quorum|quorum_<n>` (`:69-79, :112-152`) | n successes required | Fail-fast | `join_evidence` (`WS4_JOIN_EVIDENCE_KEY`, `stage_executor.py:77`) |

**Critical restriction upheld**: WS-4 quorum is a *join-completion gate over statuses*; it never inspects or aggregates content and never selects among outputs. No `quorum` token appears anywhere in `cognition/`. Quorum ≠ cognitive consensus — verified, no semantic determination conflates them. Consensus and the simpler cluster arbitration pathway are independently assessed above and are deliberately unwired (O-R10, `cluster_executor.py:85-91` metadata comment). Gate G06: PASS.

---

## WS6-0-D7 — Membership and Identity Contract (WS6-H05)

- **Fixed membership (implemented)**: authored `personas` list resolved through the registry hub (`cluster_executor.py:123-164`, `_extract_persona_refs :166-188`, `Name@Version` parsing `:190-200`); context-binding override first (`:127-130`). `ClusterDefinition.persona_ids`/`weights` optional (`cognition/cluster/model.py:37-65`).
- **Dynamic / delegated / role-based / weighted membership / member replacement / member refusal / member absence**: no implementation; absent historically (D1.5). Weighted *contribution* exists in the cognition pipeline (D6) but membership weighting does not exist in `ClusterExecutor` (members unweighted at arbitration).
- **Nested clusters**: not expressible (D1.5, D5).
- **Identity boundary distinctions** (§8 required boundary): authored membership (declared `Name@Version` refs) ≠ runtime participant identity (resolved `PersonaIR` instances) ≠ provider identity (transport-level; R-30 open) ≠ governance identity (`RuntimeIdentityEnvelope`, admissibility subject) ≠ collective identity (`cluster_id`/version envelope only). **No synthetic identity satisfies authored identity requirements** — the EMR R-B finding (identity chain carries the constant `effective_execution_identity="runtime.service.default"`, disqualified as replay identity) independently confirms that synthetic/runtime-derived identity must not be treated as authored identity. Gate G07: PASS.

---

## WS6-0-D8 — Existing Cluster Runtime and Cognition Machinery Audit (WS6-H06)

Reuse map with capability classification (R1 canonical-realised / R2 component-realised / R3 integration-only / R4 contract gap / R5 new implementation / R6 governance-blocked):

| Component | Real surface | Classification | Basis |
|---|---|---|---|
| `ClusterExecutor` | `chorais/runtime/cluster_executor.py:38` | **R2** | Full fan-out + first-non-empty arbitration; only reachable via host-constructed IR paths (`execution_engine.py:141` host `exec_scena`; `assembly_executor.py:397`; `scena_executor.py:794`); **never** via authored `.chord` execution |
| Cognition orchestrator | `cognition/engine/orchestrator.py:73` (12-stage pipeline `:128-190`) | **R2** | Complete, but entered only via delegation bridge (`chorais/cli/cognition_integration.py:151` → `cognition/engine/runtime.py:210`) / CLI / `ChorusExecutor` (`chorais/runtime/chorus_executor.py:44`, itself R3 — no runtime wiring) |
| Consensus engine | `cognition/consensus/engine.py:20` | **R2** | Sole consumer = orchestrator `:680-700` |
| Weighting machinery | `cognition/weights/engine.py:25`, `dynamic_rules.py` | **R2** | Orchestrator-only consumer |
| PersonaExecutor + WS5-A/C materialisation | `persona_executor.py:134`; `stage_executor.py:1225` | **R1** for persona stages | Members already execute, materialise, and journal on the canonical path |
| WS-4 parallel coordinator | `parallel_coordinator.py:436` | **R1** (persona fan-out) | Runs inside `DefaultRuntimeLoop` via `_execute_parallel_block_stage` (`stage_executor.py:1664`) |
| WS-3 binding | `stage_executor.py:2453-2540, :3133-3480` | **R1** for executed stages; **R3** for cluster outputs | Binding is generic over stage outputs; no cluster stage exists to produce one |
| EMR journal / replay | `accepted_output_journal.py` (`AcceptedOutputRecord :113`); `replay_contract.py:208, :227`; `replay_harness.py:165, :535` | **R1** persona-only; **R4** for collective outputs | Record identity tuple is persona-scoped; no cluster shape; write boundary is `_execute_persona_stage` only |
| Cluster governance/admission | `admissibility.py:54-60, :807, :935-956`; `RuntimeContext.cluster_fanout` `:241`, `spawned_clusters` `:247` | **R2** ceilings + **R3** carriage | Ceiling machinery real; counters never fed from an authored path (no cluster stage exists) |
| Chord cluster grammar → IR | `Chord.g4:288-310, :1093`; `ClusterIR` `chord/ir/types.py:502-516`; `EffectiveIRBuilder.build_effective_cluster` (`effective_builder.py:2312`) | **R1** parse/IR-level only | Declarations load to IR, then are ignored by stage synthesis |
| **Cluster lowering to canonical stages** | **Does not exist** (no analogue of `chord/bootstrap/assembly_lowering.py`) | **R5** | `canonical_scena_from_file_ir` (`chord_to_scena.py:172-286`) lowers assemblies and outputs only |
| **Authored cluster stage dispatch** | **Does not exist** — `DefaultStageExecutor._execute_stage` (`stage_executor.py:518-561`) has no `cluster` branch; `runtime_loop.py:118, :188, :216` pins clusters declarative-only | **R5** | A `stage X : cluster` anchor fails loudly with `runtime.stage.unsupported_stage_type` (`:559-566`) |
| Consensus→authored-arbitration wiring | Forbidden without own discipline (O-R10) | **R6** as currently labelled | Requires separate Authority determination |

**Reachability verdict**: no cluster executor path runs under the canonical authored execution loop (`run_chord_source` `run_chord.py:650` → `chord_to_scena` → `DefaultRuntimeLoop` `:845` → `DefaultStageExecutor`). Chorus lowering emits `type:"cluster"` stages (`orchestration/chorus_core.py:532-560`) but those stages are never executed by `DefaultRuntimeLoop`; `build_chorus_runtime` (`:451`) is a plan-derived validation surface. Unrelated `sutarti/cluster/*` subsystem is a separate distributed-mesh sense (D1.4). Gate G08: PASS.

---

## WS6-0-D9 — Collective Materialisation and Result Binding Assessment (WS6-H07)

- **Current collective outputs are unstructured**: `ClusterResult.output` is a bare `str` (`cluster_executor.py:30-35`); the cognition pipeline's `ClusterExecutionResult.output_payload` is a reference dict `{cluster_prompt, selected_persona_id, selected_output, ranked_persona_ids}` (`orchestrator.py:736-741`) with a first-class consensus record in metadata (`:763-773`). Neither is a materialised structured collective document.
- **The proposed collective-result fields** (collective identity, member contributions, aggregated evidence, decision procedure, outcome, dissent, voting/weighting evidence, veto status, minority position, governance status, provenance, replay attribution) are assessed as **partially derivable from existing structures**: member contributions from per-member WS5-A materialisation; decision procedure + dissent + veto + weighting from the consensus record template (`orchestrator.py:763-773`); governance status from admissibility; provenance from the existing provenance chain. Minority position and voting evidence have no existing source (D6). **Investigation fields only — no new schema authorised.**
- **WS-5 reuse determination (§10)**: a collective output can be supported **without** a second materialisation engine, second WS-3 resolver, cluster-specific binding namespace, or new provider transport semantics — by (i) per-member WS5-A materialisation reuse (`_ws5a_materialise_persona_result`, `stage_executor.py:1225`), (ii) a thin collective envelope carrying the consensus/arbiter record, and (iii) generic WS-3 stage-output binding once a cluster stage emits a `StageResult` (`stage_executor.py:2453-2540`; declared-output terminals `scena_output_lowering.py`). The collective envelope itself is R4 (contract shape) / R5 (small builder).
- **R-28 inclusion (§10)**: recorded and reconciled in D11. Gate G09: PASS.

---

## WS6-0-D10 — EMR and Collective Replay Compatibility (WS6-H08)

- **Member outputs**: yes — each member executed as a persona stage journals normally under the accepted EMR-I contract (`_emr_journal_accepted_output`, `stage_executor.py:961-1023`; `AcceptedOutputRecord` identity tuple `accepted_output_journal.py:113`). Replay reuse of member outputs works within EMR-II-A's accepted contract (`replay_harness.py:535`, deterministic identity lookup `:593-641`).
- **Collective outputs / aggregation / decision procedure / dissent/veto evidence / selected collective outcome**: **no** — the record contract has no cluster/collective shape and `_execute_persona_stage` is the only write boundary. Extending the record shape or write boundary is a **journal-storage expansion** (R4 contract gap). Per the EMR final closure confirmation (D-11: "EMR implementation authority CEASES; any future durable replay, journal-storage expansion or recovery implementation requires a separate Authority commission"), **collective-output journalling requires a separate EMR commission — it is not authorised within WS-6 and not assessable as a WS-6.0 implementation item.**
- **Boundary preserved**: EMR-I/II-A provide same-process accepted-output journalling and replay within their accepted contracts only; no durable cross-restart replay, checkpointing or recovery may be inferred. ADR-0113 (C-1..C-4; P9; P10) and ADR-0162 remain binding; S-2 RESERVED. Gate G10: PASS.

---

## WS6-0-D11 — R-28 and Future-Concern Reconciliation

- **R-28 / RC-WS5C-CLUSTER-MULTIPLICITY-01** (`.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md:768-784`): cluster persona `multiplicity: multiple` materialisation and downstream consumption conformance — OPEN, DEFERRED, owner CHORAIS-MVP-ER-01, destination WS-6 prospective. The assessment finds R-28's subject (single vs multiple object outputs per cluster persona stage and `${stages.<StageName>.structured.content.<FieldName>}` consumption) is **directly subsumed by the WS6-C collective-materialisation phase**: once cluster member stages materialise on the canonical path, multiplicity conformance is the natural acceptance surface. **Ownership and OPEN status unchanged** (registration instrument `AUTHORITY-CHORAIS-MVP-ER-01-FUTURE-CONCERN-OWNERSHIP-AND-REGISTRATION-01.md` §5/§6.1); no reassignment. Namespace note: CB-28/CB-29 in `docs/audit/reference-implementation-readiness-review-2026/` is a distinct identifier domain.
- **Adjacent concerns**: R-17 OPEN (Level-S tool-work outstanding), R-27 OPEN (tool-binding frozen-contract boundary — constrains any WS6 option that composes persona+tool stages), R-29 OPEN (stage model provenance, prospective WS-7), R-30 OPEN (provider-identity representation — relevant to member attribution fidelity). None closed, merged, reassigned or renumbered. Gate G11: PASS.

---

## WS6-0-D12 — Standing-Pause and Certified-Surface Assessment (WS6-H09)

All thirteen standing pauses reviewed (authoritative enumeration: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D2-RELEASE-GATE-ASSESSMENT-MATRIX-01.md:18-210`; current status "13 RETAIN · 0 LIFT", `.fugue/state/CHORAIS-MVP-ER/active-tranche.md:368-369`). **None is lifted by WS-6.0.**

| Pause | Restriction relevant to WS-6 | Adjudication requirement |
|---|---|---|
| #1 Cluster cognition and handoff (ADR-RX-01) | "no ADR-RX-01 implementation, no cluster cognition work, no handoff-contract implementation" (Batch-M §39; P-D2 L18-34) | **Explicit Authority adjudication required before any cluster behavioural implementation** |
| #2 Cluster execution/activation/unfencing | "each requires separate recorded authority" (Batch-P SUCCESSOR_INPUTS §5; P-D2 L34-50) | **Explicit Authority adjudication required before activation** |
| #3 XM8 freeze discipline | Manifest pinned | Any cluster implementation touching pinned files requires an authorised re-freeze |
| #5 Consensus-before-arbitration (O-R10) | "Arbitration implementation/activation before consensus requires its own authority" (P-D2 L78-92; `Batch-O/DECOR.md:21, :27`) | **Explicit Authority determination required if consensus wiring is ever proposed**; first-non-empty baseline arbitration is the already-accepted minimal form |
| #6 Certified-surface authority | Provider-path/transport work only through a certified-surface authority event (P-D2 L92-108) | Required for any provider-transport surface WS-6 implementation touches |
| #7 Deterministic-path byte-identity | Deterministic executions reproduce byte-identical outputs | Must be preserved in any collective decision procedure (deterministic sort/thresholds — existing machinery already complies) |
| #4, #8..#13 | Not cluster-specific | Unaffected; remain in force |

**Certified-surface impact (§12)**: cluster implementation would directly touch XM8-pinned files — verified in `tests/fixtures/mvp/lockdown_manifest.json`: `cluster_executor.py` (`353c27f3…`), `cluster/__init__.py` (`999b0d41…`), `cluster/registry.py` (`68d653d0…`), `orchestration/cluster.py` (`64b3acb5…`), `parallel_coordinator.py` (`59cb23b7…`), `run_chord.py` (`1280925b…`), `persona_executor.py` (`f0588c91…`), `stage_executor.py`/`runtime_loop.py`/`scena/ast.py`/`chord/ir/builder.py` per the WS5-B schedule — plus pause-#6-excluded provider/transport surfaces for any provider-route member execution (`WS5-ASSESSMENT-DELIVERABLES-01.md:141-151`). **Existing cluster machinery can be audited and exercised read-only without activation; behavioural reuse requires the pause adjudications above.** No implementation would be lawful today without: pause #1/#2 (+#5 if consensus) Authority determinations, a certified-surface schedule, and an XM8 re-freeze. Gate G12: PASS.

---

## WS6-0-D13 — Minimum Implementation Delta and Options Comparison (WS6-H10)

### D13.1 The five genuine gaps (dependency order)

1. **Cluster stage lowering (R5)** — a `lower_cluster_stages` analogue of `chord/bootstrap/assembly_lowering.py`, wired into `canonical_scena_from_file_ir` (`chord_to_scena.py:172-286`), turning an effective cluster declaration (`EffectiveIRBuilder.build_effective_cluster`, `effective_builder.py:2312`) into a canonical stage. IR already materialised; only the L1→L2 hop is missing.
2. **Authored cluster stage dispatch (R5)** — a `cluster` branch in `DefaultStageExecutor._execute_stage` (`stage_executor.py:537-557`), feeding `cluster_fanout`/`spawned_clusters` into `RuntimeAdmissibilityEngine.evaluate_ceilings` **before** fan-out (R3 carriage of existing R2 ceilings, `admissibility.py:935-956`), fanning members through the existing `PersonaExecutor` (optionally via `ParallelCoordinator` with an authored `quorum_<n>` join gate for *completion* only), then aggregating.
3. **Decision-procedure contract (R4)** — arbitration today is hard-coded `first_non_empty` (`cluster_executor.py:91, :239`) with O-R10 forbidding consensus-into-arbitration without its own discipline. A minimal MVP procedure is the already-accepted deterministic `first_non_empty` baseline; richer procedures (consensus ranking, weights) require the O-R10 Authority determination.
4. **Collective materialisation envelope (R4/R5)** — per-member WS5-A materialisation reuse + a collective envelope carrying the consensus/arbiter record (template: `orchestrator.py:763-773`). No second materialisation engine or resolver (D9).
5. **Collective EMR record shape (R4, separately commissioned)** — only if collective outputs are to be journalled/replayed; requires a separate EMR commission per EMR closure D-11 (D10).

Everything downstream (WS-3 binding of the collective output, declared-output terminals, provenance, trace) binds generically once a cluster stage produces a `StageResult` with an output.

### D13.2 Options comparison (§14)

| Option | Scope | Governance impact | Acceptance evidence | Regression risk |
|---|---|---|---|---|
| **A: Bounded delegation to existing cluster/cognition machinery** | New cluster dispatch branch calling `ClusterExecutor` (and optionally the cognition orchestrator) | Lowest new-code risk; machinery is XM8-pinned (re-freeze required); `ClusterExecutor` output is a flat `str` so collective materialisation still needed; cognition-orchestrator route is a separate subsystem (ChorusExecutor surface, R3) — invoking it from the canonical loop is a new integration seam | EMR-precedent conformance battery feasible | Moderate: `cluster_executor.py` pinned; delegation bridge never canonical-tested |
| **B: Composition over existing parallel-persona execution** | Lowering + dispatch branch composing `ParallelCoordinator` fan-out + `PersonaExecutor` members + per-member WS5-A materialisation + `first_non_empty` aggregation + collective envelope | Reuses R1 canonical machinery (coordinator, persona, WS5-A, WS-3); aggregation logic is small and deterministic; still touches pinned `stage_executor.py`/`parallel_coordinator.py` and needs an XM8 re-freeze; pause #1/#2 adjudication still mandatory | Same battery; strongest canonical-path alignment (WS-3/4/5A/5C/EMR foundations exercised end-to-end) | Moderate: canonical-path change, but join/fan-out machinery already canonical-proven |
| **C: New collective runtime integration** | New collective runtime subsystem | Largest surface; contradicts P-R4 "extend the existing authoritative pipeline, no alternative pipeline" | — | High; not recommended |
| **D: Defer unsupported collective models beyond MVP** | Voting, delegated authority, chair, nesting, adversarial challenge deferred | None now; preserves all pauses unadjudicated | None | None |

### D13.3 Minimum-delta determination

**The smallest coherent implementation is Option B (composition), with bounded reuse of the existing `first_non_empty` arbitration semantics as the accepted decision-procedure baseline.** It demonstrates the §14 target — a Chord-authored cluster executes its declared members, preserves individual contributions, applies an accepted collective decision procedure, and produces one attributable collective result — using: PersonaExecutor (R1), WS-4 coordination (R1), WS-3 binding (R1), WS5-C structured materialisation (R1), and EMR recording for member outputs (R1), while preserving governance admission, dissent/refusal (arbitration-failure error path), authored identity, and avoiding duplication of the consensus machinery (which remains unwired under O-R10 until separately adjudicated). Estimated delta: one lowering function, one dispatch branch, one collective envelope builder, additive tests, plus a certified-surface schedule and XM8 re-freeze. **No implementation is performed by WS-6.0.** Gate G14: PASS.

---

## WS6-0-D14 — Proposed WS6-A/B/C Implementation Scope (proposed, NOT ratified — §13)

The proposed three-phase structure is **retained, narrowed, and preconditioned**:

| Phase | Proposed scope (narrowed) | Preconditions |
|---|---|---|
| WS6-A — Authored cluster canonical execution | Lowering (gap 1), dispatch branch (gap 2), ceilings carriage (R3), member fan-out via PersonaExecutor/ParallelCoordinator, `first_non_empty` decision baseline (gap 3, minimal form), per-member WS5-A materialisation, WS-3 consumption of member and collective outputs | **Pause #1 and #2 Authority adjudications**; certified-surface schedule; XM8 re-freeze plan; Chord-authored E2E acceptance tests |
| WS6-B — Collective decision semantics | Collective envelope (gap 4); dissent preservation, abstention/deadlock/failed-decision semantics; **optional** consensus/weights wiring **only after an explicit O-R10 (#5) determination**; R-28 multiplicity conformance | O-R10 determination if consensus wiring proposed; XM8 re-freeze |
| WS6-C — Collective governance, replay and end-to-end conformance | Governance admission/refusal evidence; collective provenance; replay of collective outcomes — **requires a separate EMR commission for the collective record shape** (gap 5, EMR closure D-11); end-to-end Chord-authored acceptance incl. R-28 consumption | Separate EMR commission; XM8 re-freeze if pinned EMR surfaces change |

Determination on structure (§13): phases **remain separate** (each has a distinct Authority precondition), **reordered slightly** (collective envelope into WS6-B; replay deferred to WS6-C pending the EMR commission), **narrowed** (WS6-B excludes voting/senate semantics; institutional models other than the expert panel are Option-D deferred), and **preconditioned** on pause adjudications. Gate G15: PASS.

---

## WS6-0-D15 — Proposed Acceptance-Test Matrix (proposed populations, NOT implementation authorisation — §16)

| Population | Coverage | Notes |
|---|---|---|
| CLU-01..CLU-06 (cluster execution) | Authored cluster carriage (lowering); member identity (authored `Name@Version` — no synthetic identity, D7); member execution; governance admission (ceilings-before-fan-out); failure handling (routing/arbitration errors); collective result publication | Anchor to the WS-5/EMR E2E precedent (Chord-authored writes actual records before replay) |
| COL-01..COL-08 (collective cognition) | Contribution aggregation; consensus evaluation (only if O-R10 adjudicated); dissent preservation; veto enforcement (or its informational-flag semantics, per Authority determination); voting/weighting semantics (deferred or flag-only); abstention; deadlock; collective provenance | Several items are determination-dependent, not code-dependent |
| MAT-01..MAT-06 (collective materialisation) | Typed collective output; member contribution references; structured dissent; decision evidence; WS-3 downstream consumption `${stages.<Stage>...}`; CLI output | Reuses WS5-A/C machinery (D9) |
| REP-01..REP-06 (replay) | Member output recording; collective decision recording; replay selection; governance revalidation; no unnecessary provider reinvocation; deterministic collective-result reconstruction | Collective record shape requires the separate EMR commission (D10); member-level replay works under accepted EMR-II-A today |

Gate G16 prerequisite: the matrix is decision-ready but gated on the WS6-A/B/C phase ratification and the pause adjudications.

---

## WS6-0-D16 — Authority Decision Briefing and Completion Recommendation

### Answer to the central question (Authority's framing)

**Can Chorais represent genuine collective intelligence — expert panels, deliberative assemblies, voting, arbitration, veto and delegated authority — using existing cluster machinery and the accepted WS-1/3/4/5/EMR foundations?**

- **Expert panel + arbitration: YES, after a bounded integration.** The grammar can declare clusters; members, fan-out, deterministic arbitration (`first_non_empty`), dissent evidence, governance ceilings, provenance, and member-level EMR replay all exist; the missing delta is one lowering function, one dispatch branch, a collective envelope, and an accepted decision-procedure contract (D13.1).
- **Deliberative assemblies with voting, veto-blocking, delegated authority, chaired procedure, nesting: NO — not without new semantic contracts.** Voting is structurally inactive everywhere; veto is an informational flag; no chair/delegation/abstention/deadlock machinery exists; nesting is grammar-prohibited (D5, D6). These require Authority-ratified semantic contracts and, for some, grammar extension.
- **Consensus: machinery exists (weighted persona ranking with dissent/veto record) but is deliberately unwired from authored arbitration under O-R10; any wiring requires its own Authority determination** (pause #5).
- **Nothing collective is executable on the authored path today** — clusters are grammar citizens (M-R2) that lower to IR but not to stages; `ClusterExecutor` is R2 component-realised. Pause #2 means even the bounded Option-B integration cannot lawfully proceed without recorded Authority adjudication.

### Recommendation

**READY FOR IMPLEMENTATION COMMISSION WITH CONDITIONS** (advisory — final determination Authority-reserved):

1. **Ratify a narrowed WS6-A commission** for authored cluster canonical execution on the Option-B composition design, with the `first_non_empty` deterministic baseline as the accepted decision procedure — preconditioned on **explicit pauses #1 and #2 adjudication** (each requires "separate recorded authority"; no such authority exists today).
2. **Defer institutional models** (senate/voting, republic/delegation, veto council, chair-led committee, consensus assembly, adversarial panel, nested collective) beyond MVP as Option-D, unless the Authority directs otherwise; if the Authority wants collective *authority* (voting/veto/delegation) rather than collective *cognition*, that is a new semantic-contract determination, not an implementation delta.
3. **Reserve O-R10 (#5) determination** for any consensus/arbitration wiring; do not bundle it into WS6-A.
4. **Sequence the separate EMR commission** (collective record shape) before or with WS6-C, per EMR closure D-11.
5. **Reconcile R-28 within WS6-B/C** as planned; ownership unchanged.
6. Prepare the certified-surface schedule and XM8 re-freeze plan with the WS6-A commission (pinned surfaces listed in D12).

### Gates WS6-0-G01..G16

| Gate | Outcome | Basis |
|---|---|---|
| WS6-0-G01 Historical cluster intent reconstructed | **PASS** | D1 (no speculation; silence stated where present) |
| WS6-0-G02 Governing Authority and ADR inventory complete | **PASS** | D2 |
| WS6-0-G03 Existing cluster definitions inventoried | **PASS** | D3 (13 identities / 15 declarations / 8 configs, exact count) |
| WS6-0-G04 Persona/cluster/arbiter/chair/governance authority distinguished | **PASS** | D4 |
| WS6-0-G05 Congregation and community models assessed | **PASS** | D5 |
| WS6-0-G06 Arbitration, consensus, dissent and veto semantics reconciled | **PASS** | D6 (quorum ≠ consensus verified) |
| WS6-0-G07 Membership and identity contracts assessed | **PASS** | D7 |
| WS6-0-G08 Existing runtime machinery audited | **PASS** | D8 |
| WS6-0-G09 Collective materialisation assessed | **PASS** | D9 |
| WS6-0-G10 EMR and replay compatibility assessed | **PASS** | D10 |
| WS6-0-G11 R-28 and future concerns reconciled | **PASS** | D11 |
| WS6-0-G12 All thirteen standing pauses reviewed | **PASS** | D12 (13 RETAIN · 0 LIFT) |
| WS6-0-G13 Certified-surface schedule prepared | **PASS** | D12/D13 (pinned-surface inventory + required authority events) |
| WS6-0-G14 Minimum implementation delta established | **PASS** | D13 (5 gaps, Option B recommended) |
| WS6-0-G15 Proposed WS6-A/B/C scope returned | **PASS** | D14 (proposed, not ratified) |
| WS6-0-G16 Decision-ready Authority recommendation returned | **PASS** | D16 |

**16/16 PASS.** A PASS confirms completion of the assessment requirement, not implementation of any collective capability (§15).

## Stop-condition declaration (§19)

No stop condition triggered: no material historical-instrument conflict exists (D1.9); original intent reconstructed from the record without speculation (D1); no governance incompatibility found; no pause prohibited the read-only assessment; no cluster implementation, record class, working surface, protected-surface modification, concern reassignment or retrospective rewriting was required; WS6-A/B/C remain unopened.

## Posture

WS-6: OPEN FOR HISTORICAL ASSESSMENT AND PLANNING ONLY · WS-6.0 COMPLETE · WS6-A/B/C NOT OPENED · Implementation authority NONE (none exercised) · All thirteen standing pauses IN FORCE · R-28 and all concerns unchanged · WS-5 and EMR CLOSED · WS-7 NOT OPENED · XM8 manifest `e900b649…`/398 unchanged · HEAD `6217047b…`, no commits, NO remote push.
