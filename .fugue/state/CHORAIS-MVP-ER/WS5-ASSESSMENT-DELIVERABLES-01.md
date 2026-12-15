# WS5-ASSESSMENT-DELIVERABLES-01

## WS-5 Historical Intent Reconstruction, Current Capability Assessment and Implementation Scope Recommendation — Consolidated Deliverables WS5-D1..D12

| Field | Value |
| --- | --- |
| Commission | AUTHORITY-CHORAIS-MVP-ER-01-WS5-HISTORICAL-SCOPE-AND-READINESS-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5-HISTORICAL-SCOPE-AND-READINESS-01.md`) |
| Parent opening | AUTHORITY-CHORAIS-MVP-ER-01-WS5-OPENING-AND-IDENTITY-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5-OPENING-AND-IDENTITY-01.md`) |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 (OPEN AND ACTIVE) |
| Workstream | CHORAIS-MVP-ER-01-WS-5 (WS-5 Persona and Cognitive Execution Realisation) — OPEN FOR ASSESSMENT AND PLANNING |
| Record class | Working-State record (`.fugue/state/CHORAIS-MVP-ER/`) per the WS5 recording determination (C-2); consolidating precedent: FM-M8 consolidated packages |
| Classification | Read-only assessment output; no implementation performed; no `.fugue/work/` population created; no historical record rewritten |
| Executor | Zed |
| Authority | figurativelycthulhu |
| Date | 2026-12-15 |
| Baseline | Chorais main `03d5e6fc`; Fugue distribution `dd847f7` (untouched this commission) |

**Citation rule (recording determination C-3)**: substantial evidence is cited below by exact repository path and stable locator. External evidence is not duplicated here; historical claims that are not currently realised are labelled as such.

**Provenance limitation (declared up front)**: the accepted tranche proposal `CHORAIS-MVP-EXECUTION-REALISATION-TRANCHE-PROPOSAL-01` text itself is NOT promoted as a standalone record anywhere in the repository — it is referenced only by `.fugue/state/CHORAIS-MVP-ER/tranche-map.md` (line 5), `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` (line 25) and the tranche-opening instrument (line 182, explaining no separate charter file was created). WS-5's original intent is therefore reconstructed from secondary authoritative instruments (tranche map, programme charter, tranche opening, sequencing and parallelism determinations) rather than from verbatim proposal text. This is recorded as a provenance limitation, not a governance failure, and is carried to the Authority in D12.

---

## WS5-D1 — Historical WS-5 Intent and Authority Inventory

### 1.1 What WS-5 was originally intended to deliver

WS-5's intended capability is established by four independent authoritative instruments, mutually consistent:

| # | Source and locator | Statement of intent |
| --- | --- | --- |
| H1 | `.fugue/state/CHORAIS-MVP-ER/tranche-map.md:5` | Work unit "WS-5 Persona and Cognitive Execution"; execution sequence C places WS-5 with WS-4 before WS-6 |
| H2 | `.fugue/history/CHORAIS-MVP-ER/programme-charter.md:22-23` | MVP capability "Multi-persona execution" — an authored persona (declared in Chord) can be declared, configured and executed by the runtime |
| H3 | `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-TRANCHE-OPENING-01.md:47` | Tranche objective "Persona execution" |
| H4 | `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WORKSTREAM-SEQUENCING-REALIGNMENT-01.md:109-115` | WS-5 SHALL consume the WS-3 result-binding contract; WS-5 SHALL NOT establish a second binding or interpolation mechanism |
| H5 | `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01.md:413-424` | WS-5 is a foundation consumer of the WS-4 parallel substrate |

### 1.2 Governing Authority inventory for WS-5-relevant subjects

| Authority subject | Instruments | Status |
| --- | --- | --- |
| Persona grammar | ADR-0090, ADR-0091 | Accepted |
| Persona ownership / cognition delegation | ADR-0092 | Ratified |
| Stage contract, resolution domains, identity model, capability/trait | ADR-0094..ADR-0102 | Accepted |
| Registry identity / addressability / resolution | ADR-0101..ADR-0153 (ADR-0151 identity model implicated in the 61-test stdlib persona identity mismatch) | Accepted |
| Memory contracts | ADR-0107..ADR-0113 | Accepted |
| Runtime v2 | ADR-0074..ADR-0079 | Accepted |
| Certified-surface restriction | AD-ECOS-D-5-CS-01 pattern; WS-1 certified-surface determination (CS-B) | Ratified |
| Standing pauses | 13 pauses, authoritative enumeration `P-D2-RELEASE-GATE-ASSESSMENT-MATRIX-01.md` | All RETAIN |
| Workstream sequencing | WORKSTREAM-SEQUENCING-REALIGNMENT-01; WS4-PARALLELISM-AND-COORDINATION-01 §acceptance (:359) | Accepted |
| Historical readiness | DECISION-PACKAGE.md:248 (WS-5 commissioning will require pause #1/#2 adjudications) | Recorded |

All H1..H5 sources are Accepted/Ratified authority. No historical requirement in D1 conflicts with another; the two historical assessment records (WS-1 semantic audit and the assessment package) are reconciled in the historical record itself — see D4 §4.3.

---

## WS5-D2 — Original-to-Current Scope Reconciliation Matrix

One row per historical WS-5 requirement. "Accepted status" is the historical authority posture; "current status" is verified against the repository at baseline `03d5e6fc` (details in D3/D4).

| # | Historical requirement | Source and locator | Governing authority | Accepted status | Current status | Remaining gap | Proposed WS-5 treatment |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | Authored persona declarations become executable runtime actors | WS-1 audit `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/audit/AUDIT-PACKAGE.md:65` (L0 finding) | Tranche opening objective (H3) | Accepted as WS-5 scope | **Component-realised only** — full authoring chain exists; no Chord-IR→runtime persona carriage | Carriage of authored PersonaIR to the dispatch site | Mandatory MVP capability (primary carriage work) |
| R2 | Authored persona identity and version preserved to execution | Audit :69 (L4 finding, six IR-rebuild sites); DECISION-PACKAGE.md:193 (L4 fix is prerequisite for WS-5/WS-6 registry routes) | WS-1 audit D7 disposition :332-361; ADR-0151 | Accepted as WS-5 prerequisite | **Component-realised only** — identity synthesised at dispatch (`scena_executor.py:776-783`), version hard-coded "1.0.0" | Authored identity/version carriage | Mandatory MVP capability |
| R3 | Authored cognition configuration reaches the executing engine | Audit :66 (L1 field discard incl. provider/memory) | Audit A1 :75-89 (CARRIED-NOT-CONSUMED) | Accepted as WS-5 scope | **Carried but not consumed** — no authored provider/model keys in grammar persona-cognition block; `metadata["expansions"]` read (`persona_executor.py:1197`) with no writer | Authored cognition keys + dispatch carriage | Mandatory MVP capability (bounded authored-cognition surface) |
| R4 | Provider selection honoured for persona stages | Audit :67 (L2: `provider_id` discarded; :68 L3 forced "default" at `chord/ast.py:318-319`) | Audit A1 | Accepted as WS-5 scope | **Component-realised** — provider machinery exists (`chorais/providers/`: ollama/openai/lmstudio/vllm/mock) but not reachable from authored Chord personas | Provider binding carriage through persona execution | Mandatory MVP capability; default mock/injectable for conformance |
| R5 | Persona stages dispatched by the canonical stage dispatcher | Audit :66/:67 (L1/L2 loss incl. parallel routing); stage dispatcher handles prompt/tool/decision/composite/terminal/error/custom only (`stage_executor.py:458-480`) | WS-1 audit D7 (REALISE in WS-5 behind pauses); audit EBC-1 rule 3 (stage-kind dispatch) :364-377 | Accepted as WS-5 scope | **Component-realised, disconnected** — persona stages fail loudly (`runtime.stage.unsupported_stage_type` :475; parallel `runtime.stage.invocations_unexecuted` :837/:632) | Persona stage-kind dispatch delegated to existing PersonaExecutor | Mandatory MVP capability (core dispatch work) |
| R6 | Persona governance enforced before execution | Governance machinery present (`admission_runtime.py:160`; persona denial `X9.E002` `persona_executor.py:381-385`; `PersonaRuntimeContextGovernanceError` `runtime/context.py:819-823,882`) | Certified-surface rules; admission exclusions | Accepted | **Component-realised** — invoked from `persona_executor._invoke_provider`; not yet reachable from authored Chord personas | Admission reachable on the new dispatch path | Mandatory MVP capability (admission wiring) |
| R7 | Persona results enter the accepted WS-3 binding model | WS3-C8B-01..10 contract, `workstreams/WS-3/WS3-CLOSURE-ASSESSMENT-01/CL-D8-SUCCESSOR-DEPENDENCY-MATRIX-01.md:12,24` (no second resolver) | WS3-D acceptance :29-51 (all R4); H4 sequencing constraint | Accepted; binding on WS-5 | **Component-realised** — `accumulated_outputs`/`stage_<id>` model real; persona results bind when PersonaExecutor runs via the ScenaExecutor path (:783) | Binding on the new dispatch path only; no new mechanism | Mandatory MVP capability; MUST reuse WS-3 model |
| R8 | Persona work participates in WS-4 coordination | WS4 acceptance :359 "R4 concurrency may serve as substrate for WS-5, subject to its own commissioning"; WS4 non-goals exclude persona/cluster cognition | WS-4 determination | Accepted as WS-5 consumer obligation | **Absent for personas (fail-closed)** — persona rows in parallel stages error, never silently drop | Persona rows dispatched through accepted WS-4 coordination | Mandatory if authored personas appear in parallel stages; smallest viable slice |
| R9 | Persona provenance attributable | Provenance machinery real (`persona_id` nodes `scena_executor.py:970-978,2239`; K.5 ValueIR tags passing) | ADR identity model; K.5 | Accepted | **Component-realised** — but provenance currently attributable only to the dispatch site, not the authored persona | Authored-identity provenance | Mandatory MVP capability (follows R2) |
| R10 | Determinism and replay boundaries preserved for personas | `determinism_contract.py` flags persona fields; `replay_contract.py` ceilings persona_hop_count/spawned_persona_count; CLI `--mode replay` | Deterministic-path pause #7 | Accepted | **Component-realised** | Ensure new dispatch path stays inside determinism/replay contracts | Mandatory MVP capability (regression-protected) |
| R11 | Cluster cognition / multi-persona consensus | Programme charter "Multi-persona execution" (H2); ADR-RX-01; pauses #1, #2, #5 | P-D2 matrix; Batch-M §39 | Deferred to WS-6 behind pauses #1/#2 | Not in WS-5 scope | Out of scope | Excluded; pauses #1/#2 adjudication is about NOT letting WS-5 reopen them |
| R12 | D-7 Runtime Resilience (checkpointing) | ADR-0162 (IMPLEMENTATION PENDING); D-7 successor-tranche boundary | ADR-0162; A-1 → D-7 | SHALL NOT be absorbed into WS3-D, WS-5, WS-6 or ECOS-J | Out of scope | Out of scope | Excluded |

No historical requirement is treated as currently realised without the supporting evidence recorded in D3/D4.

---

## WS5-D3 — Current Persona and Cognition Runtime Audit

Canonical spine (independently verified): `chord/bootstrap/run_chord.py:626` `run_chord_source` → chord_to_scena → plan → `build_runtime_steps_from_plan` (`chorais/runtime/runtime_classes.py:732`) → DefaultRuntimeLoop. Both `chorais run` (`main.py:1303`) and `chord run` (`chord/cli.py:535`) use this spine. All classification below is against this spine.

| Area | Required question (commission §3) | Classification | Evidence |
| --- | --- | --- | --- |
| Persona declarations | Can authored personas become executable runtime actors? | **Component-realised only** | Grammar `spec/chord.ebnf` (9 persona mentions) → `scripts/ebnf_to_g4.py` → `chord/grammar/Chord.g4:18-20,45-67,216-288`; AST `chord/parser/ast.py:970-1051`; `PersonaIR` `chord/ir/types.py:476`; emitter round-trip `chord/emitter/common.py:110-167`. **No Chord-IR→runtime-registry carriage**; only `chord/stdlib/loader.py:1029` loads personas into the StandardLibrary (not the authored-file execution path) |
| Persona identity | Are authored identities and versions preserved? | **Component-realised only** | Identity synthesised at dispatch: `chorais/runtime/scena_executor.py:776-783` builds `PersonaIR(name=target_ref, version="1.0.0", cognition={}, config={})`; identity{} downgraded to provenance metadata by `assembly_lowering.py:189-242` |
| Cognition configuration | Does authored configuration reach the engine? | **Carried but not consumed** | Grammar persona-cognition block has fixed fields, no authored provider/model keys (probe source with them failed to parse); `metadata["expansions"]` read at `persona_executor.py:1197` but no writer exists anywhere |
| Provider selection | Are provider bindings honoured? | **Component-realised** | `chorais/providers/` (ollama/openai/lmstudio/vllm/mock); `_resolve_provider` at `persona_executor.py:1197`; real transport `ollama_runtime_transport.py` opt-in, Default OFF. Not reachable from authored Chord personas |
| Persona execution | Can a Chord stage invoke the accepted persona machinery? | **Component-realised, disconnected** | `persona_executor.py` (1473 lines, complete engine); stage dispatcher `stage_executor.py:458-480` handles prompt/tool/decision/composite/terminal/error/custom only → persona stage kinds hit `runtime.stage.unsupported_stage_type` (:475); persona rows in parallel stages → `runtime.stage.invocations_unexecuted` (:837,:632); scena `with Persona {...}` fails loudly (`chorais/scena/ast.py:520-548`) |
| Governance | Are persona-specific restrictions enforced before execution? | **Component-realised** | `admission_runtime.py:160` invoked from `persona_executor._invoke_provider`; persona denial `X9.E002` (:381-385); `PersonaRuntimeContextGovernanceError` (`runtime/context.py:819-823,882`). Not reachable from authored personas yet |
| Outputs | Do persona results enter the WS-3 binding model? | **Component-realised** | `accumulated_outputs`/`stage_<id>` model real; declared outputs `main.py:76-148`; persona results bind when PersonaExecutor runs via ScenaExecutor path (:783) |
| Parallelism | Can persona work participate in accepted WS-4 coordination? | **Absent for personas (fail-closed)** | Persona rows in parallel stages error loudly — no silent drop; no dispatch path exists |
| Provenance | Are persona identity, execution and results attributable? | **Component-realised (attributed to dispatch site, not authored persona)** | `persona_id` nodes `scena_executor.py:970-978,2239`; K.5 ValueIR tags test passing; canonical persona identity is synthetic, so provenance does not yet name the authored persona |
| Replay | Are determinism and replay boundaries preserved? | **Component-realised** | `determinism_contract.py` flags persona fields; `replay_contract.py` ceilings persona_hop_count/spawned_persona_count; CLI `--mode replay` |

**Supporting verification performed (read-only)**: persona-focused unit/integration tests executed directly against the existing machinery — 33 + 32 passed, confirming the engine itself is healthy; the gap is carriage and dispatch, not engine integrity. Full-suite reference baseline (2026-12-14, untracked log at repo root): 18,523 tests, 18,483 passed, **39 pre-existing failures** (results also in untracked `chord-test-all-failures.json`) — this is the regression comparison baseline for any future WS-5 implementation; not committed to the record by this commission. Acceptance precedents: `chord-sanity-all` 118/118; `tests/mvp/test_xm8_lockdown.py` must remain green.

---

## WS5-D4 — Chord-to-Persona Fidelity Matrix and Historical Contradiction Verdicts

### 4.1 Fidelity matrix (authoring layer → runtime)

| Layer | Original finding (WS-1 audit, layers L0–L4) | Current verdict |
| --- | --- | --- |
| L0 | Standalone persona/cluster declarations never enter ScenaEffectiveIR (`AUDIT-PACKAGE.md:65`) | **Remains true on the canonical path** — no carriage exists; personas reach the StandardLibrary only, not runtime dispatch |
| L1 | Persona field discard incl. provider/memory (:66) | **Remains true at dispatch** — synthesised PersonaIR carries `cognition={}`/`config={}` |
| L2 | Parallel routing loss; `provider_id` discarded (:67) | **Remains true for authored personas** — parallel persona rows fail closed; provider_id has no authored-persona carriage |
| L3 | `provider_id` forced "default" at `chord/ast.py:318-319` (:68) | **Still present in the AST layer** — consequence subsumed by L2 verdict for personas |
| L4 | Six sites rebuild IR with `cognition={}`, version hard-coded "1.0.0" (:69; sites incl. `cluster_executor.py:159`, `assembly_executor.py:463,486`, `scena_executor.py:779,790`, `cognition/engine/runtime.py:141`) | **Still present** — verified for `scena_executor.py:776-783`; the others are cluster/assembly/cognition-engine sites outside the WS-5 persona scope but within the same finding family. Audit EBC-1 rule 5 (identity & configuration integrity) is the corrective frame; DECISION-PACKAGE.md:193 records the L4 fix as prerequisite for WS-5/WS-6 registry routes |

### 4.2 Audit §2.2 A1 table dispositions (`AUDIT-PACKAGE.md:75-89`) — current status

- Persona declaration: **SILENTLY-DISCARDED** historically → today **fail-closed at dispatch** (persona stage kinds unsupported). Improvement: silent loss became loud failure; authored execution still absent.
- Cognition config: **CARRIED-NOT-CONSUMED** → unchanged in substance (fixed-field grammar, no authored keys; expansions read-only with no writer).
- Identity{}: downgraded to provenance metadata (`assembly_lowering.py:189-242`) → unchanged.

### 4.3 Historical contradiction verdicts (commission §4)

| Historical finding | Verdict | Basis |
| --- | --- | --- |
| (1) "Loss of authored declarations before runtime dispatch" | **REMAINS TRUE** | Synthetic PersonaIR at dispatch (`scena_executor.py:776-783`); assembly lowering to prompt stages with persona as carriage metadata only (`assembly_lowering.py:160-228`; fixture `tests/fixtures/breakthrough/sky_blue.chord` — persona is metadata there, not an executed actor) |
| (2) "Cognition configuration loss during registry reconstruction" | **Obsoleted as named defect; underlying loss NOT corrected** | Architecture changed: **no registry reconstruction occurs on the canonical path at all** (verified). The loss persists at a different site — dispatch-node construction (`cognition={}` at `scena_executor.py:776-783`) and assembly-lowering metadata discard. Carrying the original wording forward verbatim would misdescribe the current architecture; the recorded verdict is: named defect obsolete, semantic gap persists under a different mechanism |
| (3) Audit ("personas never execute") vs assessment package ("personas execute") | **NOT a live contradiction — do not reopen** | Reconciled in the historical record itself: `assessment/ASSESSMENT-PACKAGE.md:22-23,604` ("not a contradiction; the disconnection is the finding"). Both are correct: the persona engine executes when invoked; the authoring-to-dispatch connection is the missing piece. WS-5's commission title confirms this reading |
| (4) Audit vs assessment WS-4/WS-5 numbering drift (`assessment/ASSESSMENT-PACKAGE.md:164`) | **Resolved** | Tranche map is the authoritative sequence; numbering drift is superseded |

No obsolete finding is carried forward unverified; verdicts (1) and (2) above are the reconciled positions.

### 4.4 Authoring-surface observation (material to scope)

The grammar already carries persona **stage kinds**: `chord/ir/effective_builder.py:1144` (`kind = "persona"`), `:1344` (`use.kind == "persona"`), `:2081`; stage type union includes `persona` (`chord/parser/ast.py:731`). Authored persona **documents** already exist as fixtures (`tests/fixtures/breakthrough/sky_blue.chord`, `tests/testdata/analyst.chord` with full cognition blocks, `tests/fixtures/persona/` (7 fixtures), `tests/fixtures/hitl_3/reference_corpus/` sentinel, `tests/fixtures/major/reference_persona_major.chord`). **Conclusion: the primary carriage work appears achievable WITHOUT grammar or parser modification** — the gap is dispatch and carriage, not authoring syntax. This is flagged as to-be-confirmed during implementation design (D11); if a grammar change is discovered to be necessary, the grammar/parser standing restriction (#4 sentinel + commission restriction) applies and the implementation commission must return for adjudication.

---

## WS5-D5 — Governance and Standing-Pause Assessment

Authoritative pause enumeration: `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01/P-D2-RELEASE-GATE-ASSESSMENT-MATRIX-01.md` (13 rows; all RETAIN). No pause is lifted by this commission (commission §7). Touch assessment:

| # | Pause (summary) | WS-5 touch | Assessment |
| --- | --- | --- | --- |
| 1 | ADR-RX-01 implementation pause — cluster cognition/handoff (Batch-M §39); lift decision preserved for WS-5/WS-6 commissioning | **TOUCHES** | WS-5 is persona execution, not cluster cognition. WS-5 must NOT touch cluster paths (`cluster_executor.py` L4 site stays untouched). Commissioning-time adjudication required: confirm persona dispatch does not trigger ADR-RX-01 machinery. `DECISION-PACKAGE.md:248` anticipates this adjudication |
| 2 | Post-closure cluster execution / activation / unfencing (Batch-P; separate authority per act) | **TOUCHES** | Same boundary as #1: WS-5 persona work must not activate cluster execution. Adjudication: persona dispatch path stays disjoint from cluster unfencing |
| 3 | XM8 freeze discipline (pinned-file changes break loudly → authority-owned re-freeze; new pins need own ruling) | **TOUCHES** | `persona_executor.py` IS pinned (`tests/fixtures/mvp/lockdown_manifest.json`, 398 members, digest `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c`). Any carriage/dispatch amendment touching pinned files breaks the lockdown test loudly and requires an Authority-owned re-freeze act. Manifest currently NOT pinned: `cognition/engine/runtime.py`; `tests/fixtures/{scena,persona,runtime}/`; `parallel_coordinator.py` (deliberately outside). Interim drift ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` |
| 4 | HITL-3 five-fixture reference-corpus sentinel (`tests/fixtures/hitl_3/reference_corpus/`) | **TOUCHES** | Grammar work must keep the sentinel green. If WS-5 needs no grammar change (D4 §4.4, to-be-confirmed), this is satisfied structurally |
| 5 | O-R10 consensus-before-arbitration (WS-6 domain) | Untouched | WS-5 implements no consensus/arbitration |
| 6 | Certified-surface authority requirement (AD-ECOS-D-5-CS-01 pattern) | **TOUCHES** | CS-B excluded surfaces include persona/cluster dispatch, `provider_runtime.py`, `delegated_provider.py`, `cli/provider_transport.py`, `tool_invoker.py`, `tool_governance.py`, `provider_adapter.py`, `providers/registry.py`, `provider/backend/interface.py`, `admission_security_gate.py`, frozen `_TOOL_CAPABILITY_IDS`/`capability_for_tool_id`, and `chorais/runtime/api_freeze_manifest.json` (7 entries). WS-5 persona dispatch is an **excluded surface** — a certified-surface determination is required before implementation |
| 7 | Deterministic-path byte-identity (releases never) | **TOUCHES** | New dispatch path must stay inside determinism/replay contracts; golden/deterministic outputs change only under existing authority (D-REQ-1 pins are separately open — see D6) |
| 8 | Federated six-peer-root frozen API | Untouched | WS-5 does not touch federation |
| 9 | Protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/` approval-gated) | **TOUCHES (recording only)** | Designator proposals in D10 remain proposals; actual `docs/` matrix updates occur additively at acceptance gates under the documentation designator governance |
| 10 | SD-1 PostgreSQL regression directive | Untouched | No persistence work in WS-5 scope |
| 11 | TA-01 D-7 sharding/relationships | Untouched | D-7 belongs to the Runtime Resilience successor tranche |
| 12 | ADR-0137 snapshot/preservation pause (ADR-0162 architecture-only does NOT satisfy) | Untouched | No snapshot/preservation machinery in WS-5 scope |
| 13 | IA-01 optimistic-concurrency deferral | Untouched | No concurrency-control work in scope |

**Standing-pause verdict**: pauses #1, #2, #3, #4, #6, #7 and #9 touch WS-5 in bounded, identifiable ways; none blocks the read-only assessment; each imposes a named adjudication or control on the future implementation commission (carried in D12 conditions). No pause is lifted here.

---

## WS5-D6 — Incoming and Deferred Concern Register

Nothing is closed, reopened or reassigned by this commission (commission §6). Routing as recorded:

| Concern | Authoritative locator | Current routing | WS-5 treatment |
| --- | --- | --- | --- |
| R-17 Level-S participant work | MVP residual-concerns register, `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md:302-318` | Destination "WS-5 dependency review"; dependency "WS-5 commissioning decision" | **WS-5 must consume** — the WS-5 dependency review is the recorded destination; scope decision required at commissioning (D12 condition). Not closed here |
| C-7b | Register :158-174 | WS-5 dependency review is a **reconsideration trigger**; routing discrepancy corrected 2026-12-14 | **WS-5 must consume** — reconsideration trigger honoured at commissioning. Not closed here |
| RC-FCP-1B | Register :140-157 | OPEN DEFERRED, Stream G | Deferred; not a WS-5 blocker; left untouched |
| RC-WS3D-1 | Register :521-537, :622-633 | HIGH → **Runtime Resilience successor tranche**; explicitly NOT WS-5 | Not WS-5's; D-7 boundary (R12) confirmed. Not reassigned |
| RC-I11-1, RC-P4-1 | `fcqr/INDEX.md:146-147` | **ECOS-J** | Not WS-5's. Not reassigned |
| WS-3 closure qualification C-8a | Register :380 | "C-8a does NOT establish persona-specific value scopes" | WS-5 must NOT treat persona value scopes as established by WS-3; if needed, separate Authority |
| WS-3 closure qualification C-8b | Register :399 | "no persona-specific result bindings" | WS-5 persona bindings must reuse the generic WS-3 model; persona-specific binding mechanisms require separate Authority |
| RC-WS3C-3 legacy triage | `fcqr/INDEX.md:143` | Existing routing | Unchanged; no WS-5 action |
| DOC-WT-006 ("Building a multi-persona assessment") | `docs/walkthrough-matrix.md:188` | EVIDENCE-PENDING placeholder | WS-5 documentation obligation — additive realisation at acceptance only |
| DOC-TUT-009 ("Multi-persona analysis") | `docs/tutorials-matrix.md:278` | EVIDENCE-PENDING placeholder | WS-5 documentation obligation — additive realisation at acceptance only |
| DOC-EX-003 "Provider selection" | `docs/examples-matrix.md` | R5 with legacy file at destination | Unchanged; legacy persona compatibility example `docs/examples/chord-example-persona-compatibility.md` **predates WS-5 and SHALL NOT be cited as WS-5 evidence** (`walkthrough-matrix.md:200`) |
| **D-REQ-1** | `active-tranche.md:168` (OPEN); C7A D7 ledger :22 ("BLOCKING PRESERVATION ITEM"; authorised two-entry re-pin; green lockdown) | **OPEN** | **Flagged for Authority**: D-REQ-1 concerns the B1/B2 golden fixtures (`ir_error.chord` pin `89c15117…`, `validation_error.chord` pin `583ab009…`), blocked by two pre-existing findings (dark-test seam; fingerprint-pin drift since `c725cceb`). WS-3's consolidated re-freeze resolved 18 other pins; the two D-REQ-1 pins appear unresolved. **This commission does not resolve, verify-fix or re-pin anything** — an Authority disposition/verification of D-REQ-1 status is requested in D12 because XM8 re-freeze work in WS-5 will interact with it |

No concern has been silently closed or reassigned. R-17 and C-7b remain open pending their recorded WS-5 dependency-review triggers.

---

## WS5-D7 — Implementation Options and Boundary Comparison

Commission §5 scope bands first:

- **Mandatory MVP capability** (smallest complete persona execution for canonical Chord authoring): authored PersonaIR carriage (R1) → authored identity/version carriage (R2) → bounded authored cognition configuration (R3) → provider selection carriage (R4) → persona stage-kind dispatch delegated to the existing PersonaExecutor (R5) → governance admission on the new path (R6) → WS-3 binding output (R7) → provenance attributable to the authored persona (R9), all inside determinism/replay contracts (R10) and, for personas in parallel stages, through accepted WS-4 coordination (R8).
- **Supporting implementation**: admission wiring, carriage through `effective_builder.py` → scena build, session-log/evidence recording per FM-M8, regression and sentinel protection.
- **Deferred capability**: persona-specific value scopes and bindings (C-8a/C-8b quals), registry-mediated persona addressability (ADR-0101..0153 routes beyond the L4-prerequisite fix), memory-contract persona integration beyond existing carriage.
- **Excluded capability** (belongs to later workstreams unless existing Authority assigns it): cluster cognition, consensus, delegated orchestration, inter-persona communication, multi-persona breadth (WS-6), checkpointing (D-7).

### Option comparison (single recommendation)

| Option | Description | Advantages | Disadvantages / risks | Verdict |
| --- | --- | --- | --- | --- |
| **A — Bounded delegation (RECOMMENDED)** | Carry the authored PersonaIR through the existing build chain; at persona stage-kind dispatch, **delegate to the existing PersonaExecutor** (which already implements admission, providers, outputs, provenance, replay) instead of synthesising a bare PersonaIR; bind outputs through the WS-3 model | Reuses the accepted, tested engine (33+32 persona tests green); honours audit EBC-1 rule 3 (stage-kind dispatch) and rule 5 (identity/configuration integrity); no second resolver (H4/WS3-C8B); matches the historical audit's preferred convergence direction — "retain the canonical bootstrap pathway and connect existing execution machinery through bounded delegation"; smallest certified-surface delta | Touches pinned `persona_executor.py`/`scena_executor.py` (XM8 re-freeze act required); certified-surface determination required for persona dispatch (pause #6); pause #1/#2 adjudication needed to confirm disjointness from cluster paths | **RECOMMENDED** |
| B — Inline extension of `stage_executor.py` persona handling (build execution inline rather than delegating to PersonaExecutor) | Avoids touching PersonaExecutor itself | Duplicates admission/provider/binding/provenance logic already implemented; violates the spirit of "no second resolver" (WS3-C8B-01..10); larger divergence from the accepted engine; higher regression surface | **REJECTED** |
| C — Registry-mediated execution (route authored personas through the StandardLibrary/registry identity model like stdlib personas) | Aligns with ADR-0101..0153 addressability | Recreates the L4-loss-era architecture that the audit identified as the defect source; identity-semantics risk (ADR-0151 mismatch precedent: 61-test stdlib persona identity mismatch); couples WS-5 to registry routes the audit declared a WS-5/WS-6 prerequisite family; larger scope | **REJECTED for MVP scope** (residual registry identity convergence remains a deferred concern) |

Every proposed inclusion above is traceable to D2 rows R1–R10; every exclusion to D2 R11–R12 or a recorded qualification (C-8a/C-8b). The historical audit's preferred convergence direction was reassessed against the current repository per commission §5 of the opening determination: it remains valid — the machinery to connect still exists (`persona_executor.py` intact and tested), and the bootstrap pathway retained is `run_chord_source` (D3).

---

## WS5-D8 — Proposed WS-5 Acceptance Test Matrix

Proposed for the future implementation commission (not executed here — no implementation performed). Test classes and pass criteria:

| # | Test | Class | Pass criterion |
| --- | --- | --- | --- |
| T1 | Authored persona end-to-end: a `.chord` file declaring a persona and a persona stage, executed via `chorais run` through the canonical spine, produces a persona-attributed result | Positive, end-to-end (pytest subprocess — WS-1 SP-A1..A4 pattern) | EXECUTION summary shows the persona stage executed; OUTPUTS block contains the persona result; no `unsupported_stage_type` |
| T2 | Identity carriage: executed persona provenance names the **authored** persona name/version (not the synthetic `1.0.0` dispatch identity) | Positive | `persona_id` provenance nodes (`scena_executor.py:970-978`) carry authored identity |
| T3 | Cognition configuration carriage: authored cognition keys reach the PersonaExecutor context | Positive | Context shows authored configuration; no empty `cognition={}` at dispatch |
| T4 | Provider selection: authored provider binding selects the mock/injectable provider (default); real-transport Default OFF unchanged | Positive + negative | Mock path used by default; Ollama opt-in flag still required (DP-7 posture unchanged) |
| T5 | Governance refusal: a persona whose admission fails is refused with `X9.E002` | Negative | Loud refusal; no execution; deterministic error surface |
| T6 | Fail-closed regression: unimplemented persona situations still fail loudly (no silent drops) | Negative | Parallel persona rows outside the implemented slice error, never silently no-op (`runtime.stage.invocations_unexecuted` semantics preserved) |
| T7 | WS-3 binding conformance: persona result binds via the generic WS-3 model; no second binding mechanism introduced | Conformance | `stage_<id>`/`accumulated_outputs` model used; C-8b respected |
| T8 | Parallel persona row (smallest WS-4 slice): persona in a parallel stage executes through accepted WS-4 coordination, or fails loudly if not in scope-slice | Positive/negative | No silent drop either way |
| T9 | HITL-3 reference-corpus sentinel stays green | Sentinel | `tests/fixtures/hitl_3/reference_corpus/` untouched, sentinel suite green |
| T10 | XM8 lockdown stays green (post re-freeze act) | Sentinel | `tests/mvp/test_xm8_lockdown.py` green against the re-frozen manifest |
| T11 | Determinism/replay: persona execution inside determinism/replay contract ceilings (`persona_hop_count`, `spawned_persona_count`); `--mode replay` reproduces persona results | Conformance | `determinism_contract.py` flags present; replay passes |
| T12 | Full-suite regression: green vs the recorded 39-failure pre-existing baseline (2026-12-14 reference); `chord-sanity-all` 118/118 | Regression | No new failures beyond the recorded pre-existing set |
| T13 | Grammar-invariance check (to-be-confirmed in design): no grammar/parser file changes required; if any is discovered, STOP and return for grammar-restriction adjudication | Gate | Grammar chain digests unchanged (`chord/parser/ast.py`, generated lexer/parser/visitor) or adjudication obtained |

Existing System Probe capabilities were assessed for deterministic supporting tests (commission §8): the probe exposes only 4 operations (`system_name`, `greet`, `read_fixture`, `delayed_echo` in `distributions/chorais-probe/src/chorais_probe/operations.py`) with **no persona relevance** — it cannot support persona conformance without modification, and **no System Probe modification is authorised**. The evidence plan therefore uses the established pytest-subprocess end-to-end precedent (WS-1 SP-A pattern), not the probe. See D9.

---

## WS5-D9 — System Probe and End-to-End Evidence Plan

- **Evidence pattern**: pytest subprocess end-to-end tests following the accepted WS-1 SP-A1..A4 precedent — each test invokes the real CLI (`chorais run`) on a fixture `.chord`, asserts on EXECUTION/OUTPUTS surfaces. Fixtures to be authored under existing unpinned fixture locations (`tests/fixtures/persona/` or `tests/fixtures/scena/` — both deliberately unpinned in the XM8 manifest), or `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` for execution/validation evidence per the C-2 evidence-location determination.
- **System Probe**: no extension performed or proposed for execution by this commission. Any probe persona operation would require a separate Authority act lifting the "no new System Probe operation" restriction (opening §7). Deferred as a successor concern, not silently dropped.
- **Provenance and replay evidence**: T2/T11 outputs recorded to `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` with path+locator citation from the session log (C-3).
- **Repeatable regression evidence**: T12 baseline comparison against the 2026-12-14 full-suite reference; the reference log/failures JSON are currently untracked repo-root strays — the implementation commission should either commit a sanitised baseline record or regenerate one; this commission does not commit untracked strays.

---

## WS5-D10 — Documentation Designator Requirements (PROPOSALS ONLY — no matrix edits performed)

Inspected: `docs/examples-matrix.md`, `docs/walkthrough-matrix.md`, `docs/tutorials-matrix.md`. Designator governance: DOC-MATRIX-01 addendum (2026-12-14, parent ECOS-J documentation concern); additive-only; stable after assignment; EVIDENCE-PENDING placeholders are never presented as content until R5; review owner `ECOS-J-DEVELOPER-DOCUMENTATION-01` (not yet opened). Current highs: DOC-EX-050, DOC-WT-010, DOC-TUT-011.

Proposed additive designators (all EVIDENCE-PENDING at proposal; numbering assigned additively at acceptance under the DOC governance — the numbers below are the next-available conjectures, not assignments):

| Proposed designator | Subject | Maps to |
| --- | --- | --- |
| DOC-EX-051 (conjecture) | First Chord-authored persona executed end-to-end | T1/T2 |
| DOC-EX-052 (conjecture) | Persona identity and cognition configuration carriage | T2/T3 |
| DOC-EX-053 (conjecture) | Persona-to-tool execution | R5/R6 |
| DOC-EX-054 (conjecture) | Persona output consumption (WS-3 bindings) | T7 |
| DOC-EX-055 (conjecture) | Persona governance refusal (`X9.E002`) | T5 |
| DOC-EX-056 (conjecture) | Persona execution troubleshooting | T6 + negative surfaces |
| DOC-WT-006 (existing placeholder) | "Building a multi-persona assessment" — additive realisation **at WS-5 acceptance only** | — |
| DOC-TUT-009 (existing placeholder) | "Multi-persona analysis" — additive realisation **at WS-5 acceptance only** | — |

Constraints honoured: additive-only; no complete tutorial generation authorised (commission §9); no edits to any `docs/` matrix performed by this commission (protected-area pause #9); the legacy `docs/examples/chord-example-persona-compatibility.md` is NOT cited as WS-5 evidence (predates WS-5; `walkthrough-matrix.md:200`).

---

## WS5-D11 — Implementation Surface, XM8 and Regression Assessment

### Implementation surfaces (proposed for Option A)

| Surface | Role | Pinned? |
| --- | --- | --- |
| `chord/ir/effective_builder.py` (persona-kind carriage sites :1144, :1344, :2081) | Authored PersonaIR carriage through the effective IR | Not pinned (to be verified at implementation time) |
| `chorais/runtime/scena_executor.py:776-783` | Replace synthetic PersonaIR construction with authored carriage | Pinned (within manifest population) — re-pin required |
| `chorais/runtime/stage_executor.py:458-480` | Persona stage-kind dispatch → delegate to PersonaExecutor | Not pinned (verify) |
| `chorais/runtime/scena_persona_builder.py` | Persona build integration | Not pinned (verify) |
| Admission wiring on the new dispatch path (`admission_runtime.py` invocation path) | Governance before execution | Partially pinned (excluded-surface list includes `admission_security_gate.py`; the invoked `admission.py` carrier was permitted by CS-B) |
| `chorais/runtime/persona_executor.py` | Delegation target (engine itself — expected minimal/no change) | **Pinned** — re-pin required |
| Parallel path (`parallel_coordinator.py` persona rows) | WS-4 slice | **Deliberately NOT pinned** |
| `tests/fixtures/persona/`, `tests/fixtures/scena/` | New conformance fixtures | Unpinned |

### XM8 posture

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json` — 398 members, digest `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c` (computed live this commission).
- Any amendment to pinned files (notably `scena_executor.py`, `persona_executor.py`) breaks the lockdown test loudly → **Authority-owned re-freeze act required** before implementation (pause #3). New pins introduced by WS-5 need their own ruling per pause #3.
- D-REQ-1 interaction: two golden-fixture pins remain open per `active-tranche.md:168` — see D6/D12; the WS-5 re-freeze act should be coordinated with (not silently supersede) the D-REQ-1 disposition.
- Interim drift ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` remains the working ledger.

### Grammar invariance (to-be-confirmed)

Grammar/parser modification is prohibited by the opening determination §7. Evidence (D4 §4.4) indicates the persona stage-kind authoring path already exists end-to-end (`spec/chord.ebnf` → `Chord.g4` → generated parser → AST → `effective_builder.py` persona kinds), so **primary carriage work appears achievable WITHOUT grammar modification**. T13 makes this an explicit acceptance gate: if implementation discovers a grammar need, STOP and return for adjudication (grammar restriction + HITL-3 sentinel pause #4 + XM8 grammar-chain pins).

### Regression posture

- Regression gate: full suite green vs 39-failure pre-existing baseline; `chord-sanity-all` 118/118; XM8 lockdown green post re-freeze; HITL-3 sentinel green.
- Historical/ADR/FCQR/XM8 protections: untouched by this commission; implementation must preserve specialised-record precedence (FM-M8 P-family).

---

## WS5-D12 — Authority Decision Briefing and Recommended Implementation Commission

### Completion recommendation

> **READY WITH CONDITIONS**

The assessment is complete, no commission stop-condition was triggered for the read-only work itself, and a bounded, evidence-backed implementation scope exists (Option A). WS-5 is ready for a separate implementation commission subject to the conditions below, each of which requires an Authority act or decision at commissioning time. Behavioural implementation remains unauthorised by this deliverable.

### Conditions (each: what / why / required Authority act)

1. **Pause #1/#2 narrow adjudication for persona dispatch** — confirm that persona stage-kind dispatch via delegated PersonaExecutor is disjoint from cluster cognition/activation surfaces (`cluster_executor.py` and friends remain untouched); cluster stays paused. Basis: `P-D2-RELEASE-GATE-ASSESSMENT-MATRIX-01.md` (both pauses), `DECISION-PACKAGE.md:248`.
2. **Certified-surface determination** — persona dispatch is currently an **excluded** CS-B surface (AD-ECOS-D-5-CS-01 pattern, pause #6). A certified-surface authority act must authorise the persona-dispatch boundary (and only it) before implementation.
3. **XM8 re-freeze act** — pinned `scena_executor.py` / `persona_executor.py` (and any other pinned file touched) require an Authority-owned re-freeze (pause #3), coordinated with the **open D-REQ-1** disposition (two unresolved golden pins, `active-tranche.md:168`) so the re-freeze does not silently supersede it.
4. **R-17 Level-S scope decision** — the recorded destination "WS-5 dependency review" (register :302-318) must be executed at commissioning: define what Level-S participant work WS-5 consumes, defers, or routes. C-7b's reconsideration trigger (register :158-174) is honoured in the same review.
5. **Provider governance posture** — conformance via mock/injectable provider; real transport stays opt-in Default OFF; DP-7 pause honoured (live-provider cognition demo limited to remote Ollama `gemma4:12b` only); Claude cognition remains env-keyed (`cognition/provider/claude.py:25`) and is not required for MVP conformance.
6. **D-REQ-1 status verification** — Authority disposition or verification that D-REQ-1's two pins are resolved or deliberately carried, before the WS-5 re-freeze act, to preserve ledger integrity (C7A D7 ledger :22 lists it as a blocking preservation item).
7. **Grammar invariance confirmation** — implementation design must confirm the no-grammar-change path (T13); any discovered grammar need returns for adjudication under the grammar restriction and pause #4.
8. **System Probe boundary** — no probe modification; any future probe persona operation is a separate Authority act.

### Current realised baseline (for the commission's starting position)

Authoring chain complete and tested (grammar → AST → IR → emitter); persona engine complete and tested but disconnected (dispatch unreachable); WS-3 binding model and WS-4 coordination accepted and live; governance admission implemented inside the engine. Remaining gaps are carriage and dispatch only — consistent with the audit's "disconnection is the finding".

### Deferred successor concerns (no closure here)

Persona-specific value scopes/bindings (C-8a/C-8b quals), registry identity convergence beyond the L4 prerequisite, System Probe persona operation, DOC-WT-006/DOC-TUT-009 realisation (at acceptance), cluster/multi-persona breadth (WS-6), D-7 Runtime Resilience (successor tranche).

### Stop-condition review (commission §12)

| Stop condition | Status |
| --- | --- |
| Historical Authority records conflict materially | Not triggered — apparent conflicts resolved in-record (D4 §4.3) |
| Proposed scope requires lifting a standing pause | Not triggered — pauses require adjudication at commissioning, not lifting now |
| Persona execution requires unauthorised certified-surface changes | Not triggered — the change is identified and deferred to the required Authority act (condition 2) |
| Canonical runtime contract must be replaced | Not triggered — Option A reuses the canonical spine and accepted machinery |
| A new governance engine is required | Not triggered |
| Existing identity or version semantics must change | Not triggered — carriage preserves ADR identity semantics |
| Cluster or consensus implementation becomes unavoidable | Not triggered — excluded by scope bands |
| An existing future concern cannot be assigned without changing ownership | Not triggered — nothing reassigned (D6) |
| A new Fugue record class or working surface is required | Not triggered — this record is a Working-State consolidating record per the C-2 determination; no `.fugue/work/` population created |
| An implementation change is necessary to complete the assessment | Not triggered — assessment completed read-only |

### Governance Veto (recording determination §7; opening §9)

Not triggered. No conflict between the commission and existing Fugue governance was found; the eight conditions above are Authority decision inputs, not governance conflicts.

---

## Acceptance-gate mapping (WS5-H1..H12)

| Gate | Requirement | Status | Where |
| --- | --- | --- | --- |
| WS5-H1 | Historical intent reconstructed | PASS (with declared provenance limitation) | D1 |
| WS5-H2 | Current implementation independently verified | PASS | D3 (+ read-only persona test executions 33+32 passed) |
| WS5-H3 | Historical contradictions reconciled | PASS | D4 §4.3 |
| WS5-H4 | Persona scope distinguished from cluster scope | PASS | D7 scope bands; D2 R11/R12 |
| WS5-H5 | Governance and standing pauses respected | PASS | D5; no pause lifted |
| WS5-H6 | Incoming concerns accurately routed | PASS | D6; nothing closed/reassigned |
| WS5-H7 | Canonical runtime path established | PASS | D3 spine; D7 Option A |
| WS5-H8 | End-to-end acceptance tests specified | PASS | D8 T1–T13 |
| WS5-H9 | Documentation obligations identified | PASS | D10 |
| WS5-H10 | Implementation and preservation risks assessed | PASS | D11 (XM8, certified surface, D-REQ-1, grammar invariance) |
| WS5-H11 | No unauthorised implementation | PASS | Read-only throughout; no code, docs or manifest changes by this commission |
| WS5-H12 | Decision-ready commission returned | PASS | D12; recommendation READY WITH CONDITIONS |

---

## Recording

- This record consolidates the commission's deliverables per the WS-5 recording determination (C-2: Working-State records in `.fugue/state/CHORAIS-MVP-ER/`); consolidating precedent: FM-M8 packages.
- Evidence citations above use path+locator form (C-3). The session log records this work unit and cites this record.
- The return of WS5-D1..D12 to the Authority is recorded in the tranche session log; acceptance of the deliverables and of the READY WITH CONDITIONS recommendation remains Authority-reserved.
- WS-5 remains OPEN FOR ASSESSMENT AND PLANNING; the implementation commission remains AUTHORITY-RESERVED; WS-6 is NOT OPENED; all thirteen standing pauses remain in force; no remote push.

**End of WS5-ASSESSMENT-DELIVERABLES-01.**
