# WS6D-AP-READINESS-PACKAGE-D01-D17-01

**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Phase:** WS6-D, Advanced Collective and Institutional Intelligence — IMPLEMENTATION-ENTRY READINESS ASSESSMENT
**Governing commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-IMPLEMENTATION-ENTRY-READINESS-FCQR-AND-STANDING-PAUSE-ASSESSMENT-01
**Executor:** Zed
**Execution model:** FM-M7 Fugue-Fast
**Nature:** EVIDENCE-ONLY. No behavioural implementation, no XM8 manifest edit, no standing-pause lift or grant, no FCQR closure/reassignment/renumbering, no consensus-engine wiring, no new `.fugue/work/` population, no remote push.

---

## D01 — Governing Instrument and Baseline Reconciliation

### Governing instruments (AP01)

| Instrument | Location | Role |
|---|---|---|
| AUTHORITY-CHORAIS-MVP-ER-01-WS6CD-TWO-PHASE-SCOPE-RATIFICATION-AND-ARBITER-ASSESSMENT-01 | `.fugue/history/CHORAIS-MVP-ER/programme-history/` | Ratifies the WS6-C/WS6-D two-phase split; frames the Arbiter question |
| AUTHORITY-CHORAIS-MVP-ER-01-WS6CD-SCOPE-ALIGNMENT-ALIAS-BINDING-AND-WS6C-DESIGN-READINESS-01 | `.fugue/history/CHORAIS-MVP-ER/programme-history/` | Aligns WS6-C/WS6-D scope; alias binding ownership |
| AUTHORITY-CHORAIS-MVP-ER-01-WS6C-FINAL-DESIGN-ACCEPTANCE-CANDIDATE-SELECTION-BOUNDARY-AND-IMPLEMENTATION-PROGRESSION-01 | `.fugue/history/CHORAIS-MVP-ER/programme-history/` | Fixes the CSP boundary as WS6-D design territory; Registry stewardship separation |
| AUTHORITY-CHORAIS-MVP-ER-01-WS6C-FINAL-CLOSURE-AND-WS6D-PROGRESSION-01 | `.fugue/history/CHORAIS-MVP-ER/programme-history/` | ACTIVATED 2026-12-17; defines the WS6-D successor scope and WS6-C handover |

Supplementary: the WS6-C closure activation disposition (`…WS6C-FINAL-PRESERVATION-ACCEPTANCE-AND-CLOSURE-ACTIVATION-01`), the M1–M7/M7-FIX checkpoint dispositions, the interim XM8 drift ledger (CLOSED), and the post-WS6-C standing-pause review addendum (`…WS6-POST-C-CERTIFIED-CAPABILITY-AND-STANDING-PAUSE-REVIEW-01`, 2026-12-16 — framework only; NO dispositions recorded).

### Starting baseline verification (AP03)

| Item | Required | Verified |
|---|---|---|
| Repository HEAD | `6217047b1753cb224bf1e887cace9e41903f4dbe` | PASS (re-verified at package assembly) |
| XM8 manifest | `tests/fixtures/mvp/lockdown_manifest.json` | PASS |
| Manifest SHA-256 | `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` | PASS (recomputed) |
| Membership | 399 | PASS |
| Version / status | X.M.8 / `locked` | PASS |

The commission was recorded verbatim in programme-history with a receipt banner and this verified baseline before any inspection.

---

## D02 — WS6-C Accepted Capability and Qualification Handover (AP02)

WS6-C is FORMALLY CLOSED WITH RECORDED QUALIFICATIONS (closure instrument activated 2026-12-17). The following accepted capabilities are the mandatory foundation WS6-D shall build upon, not replace:

| Capability | Contract of record |
|---|---|
| Authored stage-member aliases | Alias-authoritative member references; `authored_alias` carriage |
| Effective IR PPRST | `ws6c-member-registry:1.0`; resolver `persona_registry:1`; Strategy-A stable logical member IDs (SHA-256 over programme scope + stage identity + authored symbol) |
| Typed multiple outputs | R-28 CLOSED: authored cardinality enforced after materialisation; per-document CIET validation; alias-indexed binding `members.<alias>.outputs.<index>.<field>` |
| Deterministic agreement | CLOSED vocabulary `first_non_empty` / `unanimous_agreement` / `majority_agreement`; authored route `consensus_behaviour.agreement`; `runtime.stage.agreement_not_reached` fail-explicit; no silent fallback |
| Governance and refusal | Unauthorised members make zero provider calls; ceilings-before-fan-out |
| Collective provenance / per-document EMR identity | `{member_id, output_index}`; journal record v1 (legacy) / v2 (aliased); collective-result records keyed `(execution_id, stage_id, decision_procedure)` |
| Recorded replay | Zero additional provider calls; tamper and missing-record rejection |
| Governed live LLM conformance | LIVE-G0 discipline; accepted `gemma4:12b` evidence |

### Qualifications carried forward (Q1–Q4; Q5 discharged)

- **Q1** — the accepted EMR journal is in-memory; durable cross-process restart is NOT established.
- **Q2** — actual `gemma4:12b` execution wire-evidenced; the canonical metadata pathway retains the `"default"` representation (R-29/R-30 OPEN).
- **Q3** — cardinality enforced after materialisation, not provider-side.
- **Q4** — truthy dissent-field classification is a bounded implementation convention, not a general semantic interpretation.

### Explicit architectural boundary inherited by WS6-D

WS6-D SHALL NOT assume or quietly acquire: durable cross-process restart; general multi-candidate CSP execution; predicate-filtered uses; mesh recovery; institutional Chairman/Arbiter authority; consensus-engine wiring. Each is either a WS6-D design obligation or a reserved successor territory (see D03/D07/D09).

**Pause #1 note:** the narrow WS6-C exception EXPIRED upon closure and SHALL NOT be reused. Any WS6-D institutional-cognition activity under pause #1 requires a NEW narrow exception (see D11/D12).

---

## D03 — Advanced Collective Capability Inventory (AP13, AP14, AP17, AP18, AP20 partial)

Classifications per commission §3: IMPLEMENTED AND REUSABLE / PARTIALLY IMPLEMENTED / DECLARED BUT UNIMPLEMENTED / DESIGN REQUIRED / SEPARATE AUTHORITY REQUIRED / DEFER OUTSIDE WS6-D.

| ID | Capability | Classification | Evidence and basis |
|---|---|---|---|
| D-CAP01 | Institutional Arbiter | DESIGN REQUIRED | Authored persona `standard_library/clusters/arbiter/1.0.0/arbiter.chord` carries a rich authority vocabulary (`authority_model {default:"adjudication"}`, `behaviour_modes.adjudication_mode`, triggers, weights) with ZERO privileged runtime — the persona is authority-inert. Appointment semantics, decision authority, and Effective-IR/PPRST carriage of an institutional role are undefined. See D04. |
| D-CAP02 | Chairman facet | DESIGN REQUIRED | NO authored surface exists anywhere (only a prohibition comment in `stage_executor.py` L121–129). Representation as facet/role/governance designation is an open design question. See D04. |
| D-CAP03 | Policy-triggered adjudication | DESIGN REQUIRED | Authored-side triggers (`{type:"multi_input",threshold:2}`, signals, hooks) exist declaratively; no runtime trigger-evaluation path exists. Runtime adjudication invocation under authored policy is new design. |
| D-CAP04 | Arbiter override and escalation | DESIGN REQUIRED | The authored persona explicitly declares `interaction_rights.can_veto:"never"`, `can_escalate_to_arbiter:false`, `can_override_arbiter:false`. Any override/escalation capability requires authored-contract revision plus runtime design plus Authority ratification. |
| D-CAP05 | Advanced consensus | PARTIALLY IMPLEMENTED | `cognition/consensus/engine.py` (111 lines, XM8-pinned `e0ce4ec9…`) — docstring declares a skeleton, but `ConsensusEngine.aggregate()` IS implemented (weighted persona-score ranking; `dissent_ratio` veto >0.66; returns `ConsensusResult` matching the CCE API spec). UNWIRED: zero runtime imports. Model mismatch vs WS6-C agreement: the engine is a persona-RANKING consensus, not collective agreement over typed decision values. Integration requires an O-R10 activation-authority act (D05). |
| D-CAP06 | Weighted agreement | DESIGN REQUIRED | WS6-C agreement vocabulary is CLOSED and unweighted. The CCE design defines `VoteWeightFactors` and the arbiter persona authors dynamic weight rules — both currently decorative. Contract for weights, eligibility and thresholds must be authored before implementation. |
| D-CAP07 | Blocking veto | DESIGN REQUIRED | Explicitly prohibited region in `stage_executor.py` ("No consensus-engine wiring, weighted voting, blocking veto or privileged Arbiter/Chairman authority is authorised"). The engine's `veto_triggered` concept exists but is inert. Requires governance design (who may veto, on what evidence, with what record). |
| D-CAP08 | Multi-round deliberation | DESIGN REQUIRED | No round/iteration/repeat construct exists in the Chord grammar (`Chord.g4`, pinned `8d3d3ea3…`) or the cluster runtime. Bounded rounds, explicit termination, and round-state carriage are new grammar + runtime + IR design. |
| D-CAP09 | Advanced dissent resolution | DESIGN REQUIRED | WS6-C provides explicit per-stage dissent/abstention distinction (bounded truthy-dissent convention, Q4). Cross-round objection attribution and revision provenance is new design building on that foundation. |
| D-CAP10 | Predicate-filtered uses | DESIGN REQUIRED | Grammar `usesEntry : (PERSONA | CLUSTER) nameWithVersion AS IDENTIFIER` — exact-name@version only; NO predicate syntax exists. PPRST reserves the predicate contract (`MEMBER_RESOLUTION_RESERVED_PREDICATES {schema_version:1, expression, status:"reserved"}`) — dormant by design, ready to receive. |
| D-CAP11 | Candidate Selection Process | PARTIALLY IMPLEMENTED | PPRST carries `MEMBER_RESOLUTION_SELECTION {"policy":"authored_exact_ref","policy_version":1}` and cardinality `exactly_one` — the selection-record skeleton and policy-identity contract exist reserved. Multi-candidate resolution, referenced selection-policy application, and explicit ambiguous-selection failure are dormant design work. CSP boundary per the Final Design Acceptance instrument preserved in D07. |
| D-CAP12 | Multi-object symbol resolution | PARTIALLY IMPLEMENTED | PPRST targets `object_types:["persona"]` with candidates `"one"`; the multi-candidate data model is reserved in schema but unexercised. Extending to several candidate Registry objects is bounded design on the existing schema. |
| D-CAP13 | Advanced provenance | PARTIALLY IMPLEMENTED | Collective provenance, governance-decision carriage, per-document EMR identity and PPRST identity chains exist (WS6-C). Institutional decision events, resolution events and multi-round attribution are new record types on the existing EMR/replay foundation. |
| D-CAP14 | Advanced EMR replay | PARTIALLY IMPLEMENTED | `replay_contract.py` (pinned `6ae005a0…`) is a rich canonical model: identity/governance/operational/lowering/provider-selection chains, ceiling and Scena snapshots, simulation plans, equivalence reports, distributed bundle comparison and confidence scoring. Multi-round and institutional outcomes are new serialisations; replay remains within-process (Q1). |
| D-CAP15 | Governed re-resolution | DEFER OUTSIDE WS6-D | PPRST reserves recovery (`MEMBER_RESOLUTION_RECOVERY {"rediscovery_permitted":False,"recovery_policy":None}`) but recovery/rebinding is owned by RC-WS3D-1 → the Runtime Resilience successor (ADOPTED, NOT OPENED), which is under an explicit SHALL-NOT-BE-ABSORBED-INTO-WS-6 protection. WS6-D must not absorb it. |
| D-CAP16 | Execution rebinding | DEFER OUTSIDE WS6-D | Technically feasible on the reserved recovery fields, but bounded replacement execution touches frozen execution contracts and ADR-0137 (pause #12) territory. Same ownership as D-CAP15; separate authority required before any design adoption. |
| D-CAP17 | Dynamic membership | DEFER OUTSIDE WS6-D | Strategy-A member identity is deterministic over the authored symbol + stage identity — accepted WS6-C contract and part of the frozen behavioural baseline. Dynamic membership would destabilise accepted identity/replay contracts; deferred pending a separate identity-evolution commission. |
| D-CAP18 | Distributed/mesh execution | DEFER OUTSIDE WS6-D | DA-FC-03 records the distributed cluster commission → Future Distributed Runtime Programme. Pause #8 (federated six-peer-root shape) binds. Mesh propagation presence-recovery is DA-FC-04/05. Not WS6-D territory. |

**Population summary:** DESIGN REQUIRED 9 · PARTIALLY IMPLEMENTED 5 · DEFER OUTSIDE WS6-D 4 (total 18). No capability is classified IMPLEMENTED AND REUSABLE in full, because every WS6-D capability extends beyond the accepted WS6-C contracts; the PARTIALLY IMPLEMENTED rows identify substantial reusable skeletons.

---

## D04 — Arbiter/Chairman Architectural Readiness (AP12, AP18)

The WS6-C0 investigation established the accepted runtime is deliberately Arbiter-free. WS6-D must reconcile that separation explicitly. ARB-D01..ARB-D10 determinations:

| ID | Determination | Basis |
|---|---|---|
| ARB-D01 | Arbiter SHALL be an explicitly appointed institutional decision authority — not merely an authored participant by persona name. The authored `arbiter.chord` persona is a persona; an institutional Arbiter is a governed role that a member may be appointed to. The two must be distinguished in Effective IR. | Authorised persona is authority-inert (`can_veto:"never"`); no runtime grants privilege by name (prohibited region in `stage_executor.py`). |
| ARB-D02 | Chairman is recommended to be designed as a procedural FACET/ROLE designation (convener of rounds, enforcer of procedure) without decision authority distinct from authored governance — NOT an implicit privileged actor. Final classification (facet vs role vs capability vs governance designation) is an Authority decision. | No authored surface exists; commission §4 binding boundary forbids implicit Chairman introduction. |
| ARB-D03 | Both roles SHOULD be optional. A cluster without an appointed Arbiter/Chairman must execute identically to the accepted WS6-C baseline. | Compatibility with the accepted behavioural baseline; absence must not change agreement semantics. |
| ARB-D04 | Appointment SHOULD be authored (declared on the cluster/member with an explicit role reference), validated at lowering/validation time, and carried in Effective IR/PPRST — never inferred from naming, ordering or weights. | Identity/attribution determinism requirements; alias-authoritative member references. |
| ARB-D05 | A default adjudication mechanism is NOT recommended for initial WS6-D. Adjudication should require explicit authored appointment; an unappointed adjudication requirement fails explicitly. | Avoids implicit authority; consistent with fail-explicit WS6-C conventions. |
| ARB-D06 | Escalation/override rights require executable contracts authored per-cluster (who may escalate, to whom, under which trigger, with what record) — the current authored persona explicitly NEGATES them (`can_escalate_to_arbiter:false`), so any capability requires authored revision plus Authority ratification. | Authored governance_boundaries; frozen-contract care. |
| ARB-D07 | Refusal, absence or failure of an appointed authority MUST fail explicitly (`runtime.stage.*` canonical error), never silently degrade to another member or to first_non_empty. | WS6-C agreement precedent; no silent fallback rule. |
| ARB-D08 | Authority representation in Effective IR/PPRST is recommended as an extension of the existing reserved-field pattern: a role/appointment carriage map alongside `__authored_persona__`, with schema-versioned reserved fields, mirroring `MEMBER_RESOLUTION_RESERVED_PREDICATES`. | Proven reusable pattern (predicate/recovery reservation). |
| ARB-D09 | Decisions SHALL be journalled as institutional decision records with the same per-document `{member_id, output_index}` identity and collective-result keying, and replayable with zero provider calls. | Accepted WS6-C journalling/replay contracts. |
| ARB-D10 | Any Arbiter/Chairman implementation touches pause #1 (cluster cognition — exception EXPIRED, new narrow exception required) and must not violate O-R10 (no consensus-engine wiring without its own act). No pause is lifted by readiness; exceptions are Authority-granted only. | D11/D12. |

**Binding boundary restated:** no member gains privileged authority merely because its persona name is Arbiter; no implicit Chairman is introduced without explicit Authority approval.

---

## D05 — Consensus Engine and O-R10 Assessment (AP08, AP13)

### Engine inventory

`cognition/consensus/engine.py` (111 lines, XM8-pinned `e0ce4ec9…`):

- **Declared**: the module docstring describes a skeleton that "must raise NotImplementedError".
- **Actual**: `ConsensusEngine.aggregate()` IS implemented — weighted persona-score ranking, `dissent_ratio` veto threshold (>0.66), returning a `ConsensusResult`. The docstring/behaviour divergence is reported as an inventory finding, NOT remediated (evidence-only cycle).
- **Wiring**: ZERO runtime imports of the engine — the engine is UNWIRED (O-R10 respected throughout WS6-C). ChorusExecutor routes cluster execution through the shared delegation bridge and the authoritative orchestrator pipeline, where consensus aggregation exists as a pipeline stage concept with the arbiter evaluation path INERT.
- **Design contract**: the engine matches the authoritative CCE design (`docs/design/chorais/cognition-engine-api.md`, `persona-cognition-engine.md`): `ConsensusResult {ranked_persona_ids, ranked_candidates, veto_triggered, dissent_ratio, aggregation_mode, rationale}`; MVP = persona-only weighted consensus; `VoteRecord`/`VoteWeightFactors`/`ThresholdOutcome` structures defined; pipeline Stage 3 (Persona Consensus) precedes Stage 4 (Cluster Execution) — the O-R10 ordering gate, already satisfied as a design ordering (2026-10-09).

### Two decision models — the critical WS6-D design reconciliation

| Model | Where | Semantics |
|---|---|---|
| WS6-C collective agreement | `stage_executor.py` runtime-local, CLOSED vocabulary | Deterministic agreement over TYPED DECISION VALUES among eligible non-abstaining members; fail-explicit `agreement_not_reached`; no ranking, no weights, no veto |
| CCE consensus engine | `cognition/consensus/engine.py`, unwired | PERSONA RANKING by weighted score with dissent-ratio veto — candidate ordering, not decision agreement |

These are complementary, not competing: the engine's `ranked_candidates` output is structurally close to a Candidate Selection input (D-CAP11), while WS6-C agreement answers a different question. WS6-D's D-CAP05/06/07 design must decide explicitly:

- **Option 1 — runtime-local extension**: extend the WS6-C agreement model with weights/veto/rounds without touching the engine. No pause #5 exception or O-R10 act for wiring, but duplicates engine concepts and leaves the engine permanently unwired debt.
- **Option 2 — CCE engine integration**: make the engine the authoritative consensus stage per its own design contract. Requires (a) a narrow pause #5 exception and (b) a separate explicit O-R10 activation-authority act, and an integration design reconciling persona-ranking with the accepted agreement semantics.

**This is an Authority decision (AD-3, D16). No recommendation is executed here.**

### O-R10 assessment (AP08) — two separate requirements

1. **Wiring prohibition**: any import/wiring of `cognition/consensus/engine.py` into the runtime requires its own authority event. A pause #5 exception alone is NOT sufficient — O-R10 additionally requires an explicit activation-authority act. WS6-C's runtime-local agreement authority does NOT carry over.
2. **Ordering**: the consensus-before-arbitration ordering is satisfied at design level (CCE pipeline Stage 3 before Stage 4; arbiter path inert). Any WS6-D change that lets arbitration evaluation precede consensus would require fresh authority.

---

## D06 — Predicate-Filtered uses and PPRST Assessment (AP14, AP16)

### Current state

- Grammar (`Chord.g4`, pinned `8d3d3ea3…`): `usesEntry : (PERSONA | CLUSTER) nameWithVersion AS IDENTIFIER` — exact-name@version binding only; applies to PERSONA and CLUSTER (no Registry-object generality); no predicate grammar.
- PPRST (`ir/effective_builder.py`, pinned `65b7096e…`): schema `ws6c-member-registry:1.0`; resolver `persona_registry:1`; target `object_types:["persona"]`; cardinality candidates `"one"` / selected `exactly_one`; **reserved predicate contract** `{"schema_version":1,"expression":None,"status":"reserved"}`; selection `{"policy":"authored_exact_ref","policy_version":1}`; recovery reserved (D-CAP15). Alias/member-ID carriage under `__authored_persona__`.

### Required design for D-CAP10 (predicate-filtered uses)

1. Predicate grammar extension to `usesEntry` (new rule elements; certified-surface: `Chord.g4` + generated parser).
2. Predicate type checking against authored field types (validator surface).
3. Registry resolver compatibility — WITHOUT Registry modification (registry remains stewardship-only; filtering is consumer-side over resolver results).
4. Multi-object candidate representation in PPRST (schema extension of the reserved candidate model).
5. Candidate ordering — must be explicitly deterministic and authored/contract-driven; **no inline arbitrary ranking, no silent random, no implicit first-match** (commission §5.2 restrictions).
6. Predicate filtering vs candidate ranking distinction preserved in both IR carriage and evidence.
7. Resolution-event integrity: candidate set, filter result and selection recorded as provenance.
8. Historical replay: existing exact-reference resolutions must replay byte-identically (no baseline regression).

### PPRST compatibility (AP16)

The reserved predicate/selection/recovery fields were designed dormant exactly for this progression. Schema versioning (`ws6c-member-registry:1.0`) must be either extended in-place compatibly or bumped with an explicit compatibility rule. Strategy-A member IDs are keyed to authored symbols + stage identity — predicate resolution changes HOW a symbol resolves, not the identity derivation, so stable member IDs can be preserved across D2/D3 milestones if the authored symbol remains the identity key. This compatibility property SHOULD be a D0 contract gate.

---

## D07 — Candidate Selection Process Boundary and Design Options (AP15)

### Preserved four-operation separation (commission §5.1)

| Operation | Owner today | WS6-D obligation |
|---|---|---|
| Registry stewardship | Registry (frozen; no modification authorised) | None — consume only |
| Candidate discovery | Resolver path (single resolver path, authoritative) | Candidate Set production from authored queries |
| Predicate filtering | None (reserved in PPRST) | Authored filter contract application |
| Candidate Selection Process | None (policy skeleton reserved) | Referenced selection policy applied to an eligible Candidate Set |

### Design options assessed

- **Option A — policy-object references**: selection policies authored as referenced, versioned policy objects (`policy:"authored_exact_ref"` precedent generalised to named policy identities). Deterministic, replayable, auditable. RECOMMENDED direction for D0 contract design.
- **Option B — inline policy expressions**: rejected — collides with the no-inline-ranking restriction and weakens replay determinism.
- **Ambiguity handling**: ambiguous selection SHALL fail explicitly (canonical error), never silently choose; consistent with WS6-C fail-explicit precedent.

### Restrictions preserved

No Registry modification; no inline ranking; no silent random; no implicit first-match; filtering ≠ ranking; no general CSP activation by this assessment.

---

## D08 — Multi-Round Deliberation and Institutional Governance (AP17, AP18)

### Feasibility assessment (D-CAP08/09)

- No round construct exists in grammar, IR or runtime — multi-round deliberation is a three-surface design: grammar (bounded round declaration), Effective IR (round-state carriage), runtime (round loop with explicit termination).
- Termination: authored round ceilings + explicit termination conditions (consensus reached / veto / ceiling) — ceilings-before-execution governance pattern reused.
- Round state: positions, revisions, objections attributable per member per round via the existing `{member_id, output_index}`-style identity extended with a round index.
- WS6-C dissent/abstention distinction (Q4-bounded) is the per-round foundation; cross-round attribution is new semantics.

### Governance, veto and escalation boundaries

- Blocking veto (D-CAP07) and escalation (D-CAP04) require authored rights contracts + governance evaluation + journalled institutional records.
- Privilege cannot arise implicitly (ARB-D01/D02 boundary).
- All multi-round execution remains within the accepted cluster activation pathway (pause #2 continuing-use sufficiency assessed in D11 — no new activation mechanism proposed).

---

## D09 — Advanced EMR, Replay and Recovery Assessment (AP19)

| Area | State | WS6-D implication |
|---|---|---|
| Accepted output journal | `accepted_output_journal.py` (pinned `d3f6394a…`): in-memory registry keyed by `execution_id`; per-document `{member_id, output_index}` identity (v1 legacy / v2 aliased records); collective-result records keyed `(execution_id, stage_id, decision_procedure)`; integrity verification; `release_execution` lifecycle. **Q1: durable cross-process restart NOT established.** | Multi-round/institutional records are new record types on this journal; DURABLE RESTART remains outside accepted contracts — if WS6-D requires it, it is a new acceptance obligation requiring design + authority (RC-WS3D-1 territory overlap must be respected). |
| Replay contract | `replay_contract.py` (pinned `6ae005a0…`): canonical identity/governance/operational/lowering/provider-selection chains; ceiling/Scena snapshots; simulation plans; equivalence reports; distributed bundle comparison. | Institutional decision chains and round state need new serialisation; `is_replay_schema_compatible` versioning must be extended carefully (v1/v2 precedent). |
| Replay harness | `replay_harness.py` (pinned `a73b397d…`) — recorded replay, zero additional provider calls, tamper/missing-record rejection (accepted M7 evidence). | Must replay multi-round outcomes with identical zero-provider-call guarantees. |
| Recovery | PPRST recovery fields reserved (`rediscovery_permitted:False`); RC-WS3D-1 → Runtime Resilience successor; ADR-0137/pause #12 bind. | Governed re-resolution/rebinding (D-CAP15/16) DEFERRED OUTSIDE WS6-D — SHALL NOT be absorbed. |

**Assessment:** advanced EMR/replay is feasible as additive record types + serialisations on the existing pinned foundation; no foundational replay redesign is required. Durable restart is the one capability where WS6-D scope must make an explicit in/out decision early (recommendation: OUT, preserve Q1 as a recorded qualification; any change is a separate acceptance obligation).

---

## D10 — Complete FCQR Concern Reconciliation (AP09, AP10, AP11)

**Review principle executed:** the ENTIRE authoritative FCQR register was reviewed — Streams A–H, the forwarded FCQR-8 (8 items) and FCQR-9 (4 items) families, non-stream records, and the current-state register — approximately 63 catalogue positions, 7 closed. No concern is omitted, closed, reassigned or renumbered. This matrix is a RECOMMENDATION only; every reassignment requires a separate Authority act.

### 10.1 Commission-named concerns — full evidence records

| Field | R-17 | R-27 | R-28 | R-29 | R-30 |
|---|---|---|---|---|---|
| Identifier | RC-WS4-6 / R-06 family, Level-S timeout authoring | R-27 persona/tool co-execution | R-28 (WS5-C→WS6-C cluster multiplicity) | R-29 stage model provenance | R-30 provider identity representation |
| Original definition | Level-S deterministic timeout authoring; implementation accepted R4 | Persona+tool co-execution impossibility under frozen contracts (EBC-1B) | Cluster member output multiplicity honoured + invalid cardinality fails explicitly | Stage-level model provenance (`model:null`) | Provider identity `@` representation in frozen contracts |
| Current status | OPEN (PRIORITISED; implementation accepted; closure authority-reserved) | OPEN, DEFERRED (owner CHORAIS-MVP-ER-01 as frozen-contract governance owner) | CLOSED 2026-12-17 | OPEN, DEFERRED → prospective WS-7 | OPEN, DEFERRED → provider-binding/frozen-contract governance successor (not yet commissioned) |
| Existing destination | WS-6 language evolution | Frozen-contract governance closure act | — | WS-7 | Successor commission |
| Relevant WS6-D capability | None directly | Potential round tooling (D-CAP08/09) | Foundation (reusable, closed) | D-CAP13 advanced provenance | D-CAP13; live conformance Q2 |
| Implementation dependency | Language evolution (RC-WS4-1 adjacent) | Frozen-contract composition act | None | Provenance enhancement (R-30 adjacent) | Frozen-contract change |
| Proposed acceptance criteria | (unchanged — not WS6-D) | Canonical composition executing persona+tool stage without weakening EBC-1B | (satisfied) | Authorised provenance enhancement recording real model identity | Authorised provider-identity representation |
| Required certified surfaces | Grammar/validator (not WS6-D) | Execution composition surfaces (not WS6-D) | — | EMR/provenance surfaces | Provider/contract surfaces |
| Standing-pause implications | None new | None new | None | Q2 continues to bound | Q2 continues to bound |
| Recommended disposition | **RETAIN OPEN** | **DEPENDENCY ONLY** (WS6-D depends on it only if multi-round design requires tool co-execution; implementation stays with the frozen-contract owner) | **ALREADY CLOSED** (closure verified valid — instrument + reconciliation evidence of record; no reopening evidence) | **DEPENDENCY ONLY** (WS6-D provenance design defines required interfaces; implementation remains WS-7) | **DEFER TO SUCCESSOR** (unchanged destination; WS6-D live conformance continues under Q2) |
| Reassignment requires separate Authority act? | No action proposed | YES if moved | No action | YES if destination confirmed as WS-7 interface owner | No action proposed |

### 10.2 Full-population allocation matrix (remaining reviewed positions)

| Concern / family | Classification for WS6-D | Basis (one line) |
|---|---|---|
| RC-WS3D-1 / R-24 (checkpointing/rehydration/recovery) | DEFER TO SUCCESSOR | Runtime Resilience successor (ADOPTED NOT OPENED); explicit SHALL-NOT-BE-ABSORBED-INTO-WS-6 protection |
| RC-WS4-1 (deterministic qualifier authoring) | RETAIN OPEN | Language evolution; not a WS6-D acceptance obligation |
| RC-WS4-4 / RC-WS4-5 (concurrency parity + replay goldens) | DEPENDENCY ONLY | If WS6-D adds concurrent/multi-round surfaces, these gates apply; implementation not WS6-D's |
| RC-FCP-1 1A / R-19 1A (aggregate-strategy authorability) | RETAIN OPEN | Closure-eligible but authority-reserved; not WS6-D |
| RC-FCP-1 1B / R-19 1B (named-subset relaxed joins) | DEFER TO SUCCESSOR | Explicitly deferred; not WS6-D |
| C-8b/R-11, C-7b/R-09, C-8a/R-10, C-7a, D-REQ-1 | ALREADY CLOSED (rows verified) | Existing closures authoritative |
| RC-WS3C-2 / R-22 (quoted filter args) | DEPENDENCY ONLY | Predicate-filter syntax design (D-CAP10) must not collide; authoring fix belongs to language evolution |
| RC-WS3C-3 / R-23 (legacy test triage) | RETAIN OPEN | Not WS6-D |
| RC-SUTARTI-1 / R-25; RC-CLI-A16-1 / R-26 | RETAIN OPEN | CLI surfaces; not WS6-D |
| RC-I11-1 / R-01 (plugin identity collision → ECOS-J) | DEPENDENCY ONLY | Governance admission/refusal interfaces consumed by institutional execution; implementation ECOS-J |
| RC-P4-1 / R-02 (admission-refusal carriage → ECOS-J) | DEPENDENCY ONLY | Same basis |
| DA-FC-03 (distributed cluster commission) | DEFER OUTSIDE WS6-D | Future Distributed Runtime Programme; D-CAP18 |
| DA-FC-04 (MeshPropagation), DA-FC-05 (presence recovery) | DEFER OUTSIDE WS6-D | Runtime Architecture Review; mesh/presence is D-CAP18 territory |
| DA-FC-06 / DA-FC-07 (telemetry wiring; node-detail producer) | RETAIN OPEN | Observability; no WS6-D acceptance obligation |
| DA-FC-09..12 (→ Governance Decision Board GOV-DEBT-1) | DEPENDENCY ONLY | Institutional authority design consumes governance-decision interfaces; implementation with GOV-DEBT-1 |
| DA-FC-13, DA-FC-17, DA-FC-18, DA-FC-13-era closures | ALREADY CLOSED / RETAIN OPEN as recorded | Statuses authoritative |
| DA-FC-14 (`_error_payload` recursion) | RETAIN OPEN | Tech-debt; not WS6-D |
| DA-FC-08 (DV-07 removal); DA-FC-16 (narrative/citation drift) | RETAIN OPEN | Not WS6-D |
| R-11 (browser E2E), R-12 (external Ollama validation), DA-FC-15 | RETAIN OPEN | Demo/validation streams; WS6-D live conformance adds its own evidence but does not own these |
| AD-FC-01/02 (chaos/stress recovery → DX Recovery) | DEFER TO SUCCESSOR | Recovery successor territory |
| E-stream A2/A3 stubs+suite; §B-1..9 constraints | RETAIN OPEN | External constraints; unaffected |
| FC-1..FC-9 (ALPHA-DEMO successors) | RETAIN OPEN; FC replay-adjacent rows (FC-6/7-era) DEPENDENCY ONLY | Demo successors; replay gates apply if WS6-D extends replay evidence |
| FCQR-8-01 (replay nil resolver) | DEPENDENCY ONLY | D-CAP14 replay extension must reconcile |
| FCQR-8-02 / FCQR-9-01 (digest depth) | DEPENDENCY ONLY | Institutional record digests inherit the depth rule |
| FCQR-8-03 (provider variance) | RETAIN OPEN | Provider-surface programme |
| FCQR-8-04 (external replay baselines) | DEPENDENCY ONLY | If WS6-D extends replay baselines |
| FCQR-8-05 (refusal path) | DEPENDENCY ONLY | Institutional refusal records extend the path |
| FCQR-8-06 (tautological evidence) | RETAIN OPEN | Evidence discipline; applies but not WS6-D-owned |
| FCQR-8-07 (coverage); FCQR-8-08 (evidence builder) | RETAIN OPEN / DEPENDENCY ONLY | 08-08 evidence builder is consumed by WS6-D evidence production |
| FCQR-9-02 (monotonic reconstruction) | DEPENDENCY ONLY | Multi-round replay reconstruction must preserve monotonicity |
| FCQR-9-03 / FCQR-9-04 (doc observation; replay digest reference) | RETAIN OPEN / DEPENDENCY ONLY | Documentation; replay digests consumed by D-CAP14 |

**Assimilation-prohibition compliance:** RC-WS3D-1, R-17 and R-27/R-30 protections all respected — no absorption proposed.

---

## D11 — Thirteen-Pause Inventory and Temporary Exception Schedule (AP04, AP05, AP07 partial)

Full inventory preserving P-D1/P-D2 identifiers and wording; statuses per P-D2/P-D4 (13 RETAIN · 0 LIFT standing baseline; no dispositions yet recorded under the post-WS6-C review addendum).

| # | Identifier (as inventoried) | Governing restriction (precisely referenced) | Current status | WS6-D relevance | Affected capability | Required during implementation? | Temporary exception needed? | Proposed scope (if YES) | Proposed expiry | Post-WS6 release candidate? | Evidence required for release | Residual protection |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ADR-RX-01 pause | "no Batch N, no ADR-RX-01 implementation, no cluster cognition work, no handoff-contract implementation" | RETAINED; WS6-C narrow exception EXPIRED at WS6-C closure (NOT reusable) | DIRECT (institutional cognition, multi-round, Arbiter/Chairman) | D-CAP01–04, 06–09 | YES | **YES — new narrow exception required** | Authored institutional-role carriage + bounded institutional adjudication/deliberation execution within the accepted cluster pathway only | WS6-D formal closure | PARTIAL (see D12) | Accepted WS6-D live conformance + closure evidence | ADR-RX-01 implementation and handoff contracts remain prohibited; no implicit authority |
| 2 | Cluster execution/activation/unfencing | "each requires separate recorded authority" | RETAINED with bounded continuing-use permission (accepted WS6-A canonical pathway) | DIRECT (all cluster execution) | D-CAP01–09 | YES (uses continuing use) | **NO — assessed sufficient** if WS6-D operates strictly within the accepted canonical pathway; new activation mechanisms would each need separate authority | — (continuing-use permission) | — | PARTIAL (see D12) | Evidence that canonical pathway remained sole route | New activation mechanisms, nesting, distributed routes remain gated |
| 3 | XM8 freeze discipline | Pinned changes break loudly; re-freeze authority-owned | RETAINED (final `88747390…`/399) | INDIRECT (any pinned-surface change) | D-CAP10, 05, 13, 14 surfaces | YES (as discipline) | NO — per-surface authority events, not a pause exception | — | — | NO | — | Re-freeze always authority-owned |
| 4 | HITL-3 five-fixture sentinel | Grammar/parser breakage = loud authority signal, never patched around | RETAINED ("releases never") | DIRECT if grammar extends (D-CAP10, rounds) | D-CAP08, 10 | YES (as discipline) | NO — fixture authority disposition, not exception | — | — | NO | — | Sentinel remains |
| 5 | O-R10 consensus-before-arbitration | "Arbitration implementation/activation before consensus requires its own authority"; ordering gate satisfied 2026-10-09 ≠ activation authority | RETAINED/BINDING | DIRECT if consensus engine integrated | D-CAP05, 06, 07 | CONDITIONAL | **CONDITIONAL — YES only under integration Option 2** | Narrow access/wiring exception for `cognition/consensus/engine.py` into the cluster decision path | D4 acceptance (or WS6-D closure) | PARTIAL (see D12) | Accepted advanced-consensus conformance | Engine re-wiring still requires authority; ordering rule retained |
| 6 | Certified-surface requirement | Provider-path/transport work only through certified-surface authority event | RETAINED | INDIRECT | Any surface change | YES (as discipline) | NO — per-surface events | — | — | NO | — | Per-surface pattern persists |
| 7 | Deterministic-path byte-identity | Deterministic path unchanged byte-identically | RETAINED (satisfied-as-discipline) | DIRECT for all WS6-D runtime work | All | YES (as discipline) | NO | — | — | NO | — | Byte-identity remains |
| 8 | Federated six-peer-root shape + frozen API | Federated shape/frozen API preserved | RETAINED (never tested by drift) | NONE (D-CAP18 deferred) | D-CAP18 | NO | NO | — | — | NO | — | Federation untouched |
| 9 | Protected-area rules | docs/adr|design|architecture approval-gated | RETAINED | INDIRECT (design docs) | D0 contracts | YES (as discipline) | NO | — | — | NO | — | Approval gating persists |
| 10 | SD-1 PostgreSQL directive | "obeyed not lifted" | RETAINED | NONE | — | NO | NO | — | — | NO | — | Directive persists |
| 11 | TA-01 D-7 exclusions | Discovery/Understanding/Collections/Relationships/Governance Runtime/Federation excluded | RETAINED (conditionality never triggered) | NONE | — | NO | NO | — | — | NO | — | Exclusions persist |
| 12 | ADR-0137 snapshot/preservation | Runtime preservation/snapshot/recovery prohibited absent authorisation | RETAINED (ADR-0162 arch-only; RC-WS3D-1 → Runtime Resilience) | INDIRECT (D-CAP15/16 deferred out) | D-CAP15/16 | NO | NO | — | — | NO | — | Recovery work stays with successor |
| 13 | IA-01 optimistic-concurrency deferral | Deferred | RETAINED (never activated) | NONE | — | NO | NO | — | — | NO | — | Deferral persists |

### Temporary exception summary (AP05)

- **T (mandatory): pause #1** — one new narrow WS6-D institutional-cognition exception is unavoidable for any Arbiter/Chairman/multi-round implementation; the expired WS6-C exception SHALL NOT be reused.
- **T (conditional): pause #5** — required ONLY if the Authority selects consensus-engine integration (D05 Option 2); runtime-local extension (Option 1) needs no exception. Note: even with a pause #5 exception, a separate explicit O-R10 activation-authority act is additionally required.
- **Pause #2:** assessed as NOT requiring a new exception — the continuing-use permission over the accepted canonical pathway suffices; any new activation mechanism is a separate authority question.
- All other pauses operate as disciplines, not blockers.

**T = 1 mandatory + 1 conditional.**

---

## D12 — Post-WS6 Pause Release Forecast, T/F/P/R (AP06, AP07)

**This is a CONDITIONAL FUTURE-STATE FORECAST (commission §9.1). It is NOT an Authority decision and lifts nothing.**

### Reconciliation

**F + P + R = 0 + 3 + 10 = 13 ✓**

| Group | Count | Pause IDs | Justification |
|---|---|---|---|
| **F — ELIGIBLE FOR FULL RELEASE** | **0** | — | No pause's underlying restriction would be fully discharged by WS6-D alone: #3/#4/#6/#7/#9 are permanent disciplines; #8/#10/#11 guard federation/storage/scope boundaries WS6-D does not touch; #12 belongs to the Runtime Resilience successor; #13 is never-triggered deferral; and #1/#2/#5 each retain a governance principle (new-activation gating, handoff contracts, re-wiring authority) that outlives WS-6 evidence. |
| **P — ELIGIBLE FOR PARTIAL RELEASE** | **3** | #1, #2, #5 | **#1**: accepted WS6-D institutional-cognition evidence could discharge the "no cluster cognition work" clause, leaving ADR-RX-01 implementation and handoff-contract prohibition retained. **#2**: the canonical pathway could be unfenced as accepted continuing capability, leaving new-activation-mechanism gating retained. **#5**: accepted advanced-consensus integration would discharge the consensus-before-arbitration ordering precondition for the integrated path, leaving the re-wiring/activation-authority rule retained. Each partial release still requires its own recorded Authority act with the evidence listed in D11. |
| **R — RETAIN** | **10** | #3, #4, #6, #7, #8, #9, #10, #11, #12, #13 | Disciplines and boundaries whose protections are independent of WS-6 completion (XM8, sentinel, certified surfaces, byte-identity, federation shape, protected areas, SD-1, D-7 exclusions, ADR-0137/RC-WS3D-1 ownership, IA-01). |

### Smallest future Authority acts

- #1 partial release: one recorded disposition citing WS6-D closure evidence, carving out cognition work only.
- #2 partial release: one recorded disposition converting the continuing-use permission into an accepted-capability unfencing of the canonical pathway.
- #5 partial release: one recorded disposition tied to the O-R10 activation act for the integrated consensus path.
- All others: none required; remain RETAIN without action.

**Risks of release (P group):** loss of the loud-signal gate for future cognitive-surface drift; normalisation of cluster execution without per-act authority; precedent creep from consensus integration into unauthorised arbitration paths. Mitigation: each release disposition must restate residual protections explicitly.

---

## D13 — Certified-Surface and XM8 Impact Schedule (AP20)

**PROPOSAL ONLY — no schedule is approved; no manifest edit authorised.** All digests independently recomputed this cycle; all listed files are XM8-pinned at these values (verified against the manifest).

| Surface | Current SHA-256 (abbrev) | XM8-pinned | Exact permitted region PROPOSED | Required behavioural change | Frozen-contract implication | Pause dependency | Test obligation | Alternative avoiding modification |
|---|---|---|---|---|---|---|---|---|
| `chord/grammar/Chord.g4` | `8d3d3ea3…` | YES | `usesEntry` predicate elements; round declaration elements | Grammar extension (D-CAP10, D-CAP08) | Grammar is frozen-by-sentinel (#4) — changes are loud | #4 discipline | HITL-3 sentinel + full parser suite | None for predicate syntax; rounds could be config-only (weaker) |
| generated parser (`ChordParser.py` etc.) | `720f1177…` | YES | Regeneration from grammar | Derived | Same as grammar | — | Parser suite | None |
| `chord/parser/ast.py` | `408d6a90…` | YES | Predicate/round AST nodes | Additive nodes | Additive | — | AST tests | None |
| `chord/ir/builder.py` | `d24664f5…` | YES | Predicate/round lowering | Additive lowering | Additive | — | Builder tests | None |
| `chord/ir/effective_builder.py` | `65b7096e…` | YES | Activate reserved predicate/selection/recovery-adjacent fields; role/appointment carriage | Schema evolution `ws6c-member-registry:1.0` → next | Versioned; compatibility rule required (D06) | #1 (roles) | PPRST suite + golden impact | Role carriage could be config-side initially |
| `chord/ir/types.py` / `validator.py` | `435d1825…` / `d5e53888…` | YES | Predicate type-check; role validation | Additive validation | Additive | — | Validator suite | None |
| `chorais/runtime/stage_executor.py` | `765b3518…` | YES | Institutional role evaluation; multi-round loop; advanced agreement procedures (new CLOSED vocabulary entries); veto/escalation evaluation — the current prohibition comment region requires its own authority event | Substantial; extends the M6 agreement block | Extends accepted agreement contract (additive vocabulary) | #1 exception; #5 conditional | Full agreement/round/veto suites + negative paths | Runtime-local advanced agreement avoids engine surfaces but still touches this file |
| `cognition/consensus/engine.py` | `e0ce4ec9…` | YES | NONE unless Option 2 selected — then wiring integration per its own design contract | Option 2 only | O-R10 activation act mandatory | #5 conditional + O-R10 | Engine integration suite | Option 1 runtime-local leaves this file UNTOUCHED (preferred alternative) |
| `chorais/runtime/persona_executor.py` | `12490bbe…` | YES | Only if institutional personas require output-shape changes (multiple-output precedent exists) | Conditional | WS5-C native-format precedent applies | #6 per-surface event | Materialisation suites | Likely avoidable |
| `chorais/runtime/accepted_output_journal.py` | `d3f6394a…` | YES | New record types (institutional decision, round state) | Additive record types | Additive; schema versioning | — | Journal/replay suites | None if journalling institutional outcomes |
| `chorais/runtime/replay_contract.py` / `replay_harness.py` | `6ae005a0…` / `a73b397d…` | YES | Institutional/round serialisations; versioned schema extension | Additive serialisation | v1/v2 versioning precedent | — | Replay suites incl. zero-provider-call replay | None |
| `chorais/runtime/chorus_executor.py` | `3867767d…` | YES | Expected UNTOUCHED — thin delegation surface; any change signals a new execution route | None proposed | — | #2 relevance | Delegation tests | Keep untouched (preferred) |
| Registry interfaces | — | YES | NONE — Registry modification prohibited | None | Frozen | — | — | All consumer-side design (D07) avoids Registry change |

**XM8 impact forecast:** any approved WS6-D implementation will produce NEW pinned-surface drift requiring an interim ledger and a future authority-owned re-freeze (pause #3 discipline). Estimated new-drift population: the surfaces above marked with required change. No membership additions proposed.

---

## D14 — Deterministic, Negative-Path and Live Acceptance Plan (AP21)

Per-milestone acceptance shape (proposed for the runbook in D15):

1. **Deterministic evidence** — every capability milestone carries unit + targeted regression proving deterministic behaviour (agreement outcomes, selection results, round termination) and byte-identity of the deterministic path (pause #7 discipline).
2. **Negative paths** — fail-explicit is the WS6-C inheritance: unsupported procedure/policy/role configurations fail before dispatch; unappointed adjudication fails; ambiguous selection fails; veto-without-rights fails; round-ceiling exhaustion fails; cardinality violations fail. Each negative path is a mandatory test, not incidental coverage.
3. **Live acceptance** — WS6-D live conformance mirrors the WS6-C M7 pattern: LIVE-G0 safeguards before every batch; authorised remote Ollama + `gemma4:12b`; smallest bounded batch; strict parsing + CIET validation; no repair/retry/mock substitution; evidence classified as live / canonical-mock / component / static with no weaker class substituting for a stronger gate; recorded replay with zero provider calls.
4. **Preservation** — interim XM8 ledger from first pinned change; reconciliation + proposal-only at closure; no re-freeze without separate authority.
5. **Governance evidence** — every institutional decision, veto, escalation and selection journalled, attributable and replayable.

---

## D15 — Proposed Milestone-Based Implementation Runbook (AP22)

Commission §11 milestones D0–D7 assessed:

| Milestone | Assessment | Recommendation |
|---|---|---|
| **D0 Architectural and Contract Readiness** | Correctly first: role/appointment contracts, consensus model choice (D05 Option 1 vs 2), CSP/predicate contracts, PPRST schema evolution rule, durable-restart in/out decision | KEEP first; add explicit decision gates (see below) |
| **D1 Authored Institutional Identity** | Depends on D0 role contracts; authored persona revision likely (`arbiter.chord` governance_boundaries) | KEEP; requires pause #1 exception effective |
| **D2 Predicate-Ready Discovery** | Grammar + PPRST activation; must precede CSP | KEEP before D3 |
| **D3 Candidate Selection Process** | Referenced policies, deterministic selection, explicit ambiguity failure | KEEP; depends on D2 |
| **D4 Advanced Collective Decision Procedures** | Consensus integration is decision-gated (AD-3); weighted agreement and veto are runtime-local-able independent of engine choice | **SPLIT: D4a weighted agreement + veto (runtime-local, independent of engine decision); D4b consensus-engine integration (only under Option 2, requires pause #5 exception + O-R10 act)** |
| **D5 Multi-Round Deliberation** | Grammar + runtime + IR; largest single behavioural surface | KEEP after D4a; depends on role contracts (D1) for Chairman procedure |
| **D6 Institutional Provenance and Replay** | Additive record types + replay serialisation | KEEP after D5 (round records needed); journal/replay work for D4b/D5 outcomes may run alongside D5 |
| **D7 Live Conformance and Preservation** | LIVE-G0 pattern, full regression ONCE at final baseline, XM8 reconciliation, closure readiness | KEEP last; unchanged from WS6-C precedent |

**Proposed decision gates within the runbook:** G1 (end of D0) — Authority decisions AD-1..AD-5 ratified; G2 (before D1) — pause #1 exception granted; G3 (before D4b, conditional) — pause #5 exception + O-R10 activation act; G4 (before D7) — preservation boundary acknowledgement.

---

## D16 — Residual Risks, Dependencies and Authority Decision Register (AP24 partial)

### Authority decisions required (none granted by this assessment)

| ID | Decision | Why it is Authority-reserved |
|---|---|---|
| AD-1 | O-R10 activation-authority act for any consensus-engine activation | O-R10 requires its own explicit act; no existing instrument grants it |
| AD-2 | New narrow pause #1 WS6-D exception (institutional cognition) | WS6-C exception expired; lifts require separate recorded acts |
| AD-3 | Consensus integration model: runtime-local extension (Option 1) vs CCE engine integration (Option 2) | Determines engine wiring, pause #5 need, and architectural ownership |
| AD-4 | Arbiter authority contract ratification (appointment, adjudication semantics, escalation/override rights, authored persona revision) | Privileged authority is pause #1/O-R10-adjacent; authored frozen contracts require revision authority |
| AD-5 | Chairman representation (facet/role/capability/governance designation) | No authored surface exists; commission forbids implicit introduction |
| AD-6 | CSP and predicate-contract ratification (uses predicate syntax shape, selection-policy identity model, ordering rules) | Grammar is sentinel-protected; CSP boundary is authority-fixed |
| AD-7 | Confirmation that pause #2 continuing-use permission suffices for WS6-D execution within the canonical pathway | Permission scope is authority-owned |
| AD-8 | Multi-round termination/ceilings policy | Governance ceilings are authority-set |
| AD-9 | Durable-restart in/out for WS6-D scope (recommend OUT, preserving Q1) | New acceptance obligations are authority-owned; RC-WS3D-1 overlap |

### Residual risks

- **Docstring/behaviour divergence** in `engine.py` must be reconciled before any integration decision (inventory finding; not remediated here).
- **Engine model mismatch** — treating persona-ranking as collective agreement would silently change decision semantics; AD-3 must explicitly reconcile the two models.
- **Identity stability** — predicate/multi-candidate resolution must not alter Strategy-A identity derivation or the accepted baseline replays regress.
- **Grammar sentinel** — any grammar extension trips HITL-3 loudly; budget for the fixture disposition.
- **Qualification drag** — Q2/R-29/R-30 (model attribution) will surface again in institutional provenance; the WS6-D provenance design must consume the R-29 interface without absorbing its implementation.

### Dependencies

WS6-C accepted contracts (foundation); Runtime Resilience successor (recovery — deferred out); ECOS-J (plugin identity/refusal carriage — dependency only); GOV-DEBT-1 (governance decision interfaces — dependency only); WS-7 (R-29 destination — dependency only).

---

## D17 — Final WS6-D Readiness Recommendation (AP24)

### Classification: **PASS WITH CONDITIONS**

The proposed WS6-D scope is implementable on the accepted WS6-C foundation, subject to identified Authority decisions (AD-1..AD-9), certified-surface permissions (D13), and pause exceptions (D11). No foundational contract conflict requiring architectural adjudication was found: the reserved PPRST fields, the unwired-but-designed consensus engine, the authored-but-inert Arbiter persona and the rich replay contract all constitute deliberate dormant scaffolding aligned with the WS6-D objective.

### Separate readiness determinations (commission §14)

| Determination | Answer |
|---|---|
| Ready for detailed scoped design? | **YES** — conditional on D0 contract work and AD-3/AD-4/AD-5/AD-6 decisions being taken during D0 (design can begin now; contracts finalise with those decisions). |
| Ready for implementation-entry approval? | **CONDITIONALLY** — after the Authority acts on AD-1, AD-2, AD-3, AD-7 (minimum); AD-4/5/6 may run through D0. |
| Behavioural implementation authorised? | **NO** — not by this commission; requires a scoped implementation commission. |

### Headline findings

1. The consensus engine is PARTIALLY IMPLEMENTED and UNWIRED, matches its authoritative CCE design contract, and embodies a persona-RANKING model distinct from WS6-C collective agreement — integration is an Authority decision with a mandatory separate O-R10 activation act.
2. PPRST predicate/selection/recovery fields are dormant by design and ready to receive D-CAP10/11/12.
3. The Arbiter persona is authored but authority-inert; Chairman has no surface at all; both require explicit contract design (D04) and a NEW pause #1 exception.
4. No round construct exists anywhere — multi-round deliberation is full three-surface design.
5. Recovery/rebinding/mesh/dynamic membership are deferred outside WS6-D under recorded ownership protections (RC-WS3D-1, DA-FC-03, ADR-0137).
6. Temporary exceptions: T = 1 mandatory (pause #1) + 1 conditional (pause #5). Post-WS-6 forecast: F = 0, P = 3 (#1, #2, #5), R = 10; F + P + R = 13.

### AP01..AP24 gate matrix

| Gate | Required evidence | Result | Where |
|---|---|---|---|
| AP01 | Governing instruments identified | PASS | D01 |
| AP02 | WS6-C closure and qualifications reconciled | PASS | D02 |
| AP03 | Starting HEAD and XM8 verified | PASS | D01 (recomputed at assembly) |
| AP04 | All thirteen pauses inventoried | PASS | D11 |
| AP05 | Temporary-exception candidates identified | PASS | D11 (T = 1 mandatory + 1 conditional) |
| AP06 | Post-WS6 release candidates classified | PASS | D12 |
| AP07 | F + P + R = 13 reconciled | PASS | D12 (0+3+10=13) |
| AP08 | O-R10 wiring and activation assessed separately | PASS | D05 (two distinct requirements) |
| AP09 | Full FCQR population reviewed | PASS | D10 (~63 positions, Streams A–H + families) |
| AP10 | WS6-D concern candidates identified | PASS | D10 |
| AP11 | Concern ownership / reassignment requirements identified | PASS | D10.1 table (reassignment = separate act) |
| AP12 | Arbiter/Chairman contracts assessed | PASS | D04 (ARB-D01..D10) |
| AP13 | Existing consensus-engine capabilities inventoried | PASS | D03 (D-CAP05), D05 |
| AP14 | Predicate-filtered uses design gaps identified | PASS | D03 (D-CAP10), D06 |
| AP15 | CSP boundary preserved | PASS | D07 |
| AP16 | PPRST / stable-identity compatibility assessed | PASS | D06 |
| AP17 | Multi-round deliberation feasibility assessed | PASS | D03 (D-CAP08/09), D08 |
| AP18 | Governance, veto and escalation boundaries identified | PASS | D04, D08 |
| AP19 | EMR/replay and durable-restart limitations assessed | PASS | D09 (Q1 remains) |
| AP20 | Certified-surface schedule prepared | PASS | D13 (proposal only) |
| AP21 | Deterministic, negative-path and live acceptance plan prepared | PASS | D14 |
| AP22 | Milestone runbook proposed | PASS | D15 |
| AP23 | No behavioural implementation or prohibited modification | PASS | Evidence-only throughout; no XM8 edit; no pause lift; no FCQR mutation; no `.fugue/work/` population |
| AP24 | Consolidated readiness recommendation returned | PASS | D16/D17 |

**24/24 PASS.** Per commission §12, several PASS results establish documented limitations and Authority decision requirements rather than implemented capability — this is stated explicitly per gate where applicable (AP12, AP13, AP14, AP17, AP18, AP19).

---

*End of WS6D-AP-READINESS-PACKAGE-D01-D17-01. Evidence-only assessment return; awaiting the next Authority commission. No behavioural implementation, no preservation edit, no pause disposition, no concern mutation, no remote push performed or recommended for self-execution.*
