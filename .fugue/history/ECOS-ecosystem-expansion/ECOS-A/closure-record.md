# Closure Record — ECOS-A — Stage & Action Semantics Unification

**Programme:** ECOS-ecosystem-expansion (branch ECOS) · **Tranche:** ECOS-A (DECOR anchor DECOR-ECOS.1)
**Closed:** 2026-10-19 · **Closure authority:** figurativelycthulhu — Tech Lead (verbatim grant: `closure-authority-record.md`)
**Executor:** `fugue-tranche-closure` v1.0, Phases 1–14 · **Fundamental rule applied:** this record determines *what ECOS-A meant to the programme*; success was determined by execution, reconciliation, ratification, and the accepted capability assessment, and is not re-litigated here.

---

## 1. Closure Authority

- **Ratification ruling (2026-10-19, figurativelycthulhu, Tech Lead):** ECOS-A determined to have satisfied its commissioned scope; the tranche reconciliation accepted; the capability assessment accepted; the tranche-level ratification act authorised; `ratification-record.md` created under the ruling's own authorisation as the Tier-6 closure input. Verbatim: `ratification-record.md` §Ratification Statement.
- **Closure grant (same ruling, exercisable upon ratification):** "Following successful ratification, immediate tranche closure is authorised. Execute fugue-tranche-closure using the recorded evidence base. Generate the normal closure artefacts, including: closure-record.md, TRANCHE_CLOSURE_REPORT.md, SUCCESSOR_INPUTS.md, DRAFT ECOS-B Charter. Update tranche state markers and tranche map status as part of closure execution."
- **Conditions carried by the ruling:** ECOS-B remains NOT OPENED; XM8 remains programme-close owned; no tranche-level XM8 refreeze is authorised; all E6/G6 residuals, AD-63 findings, and routed concerns retain their recorded destinations unchanged.
- **Recorded chronology:** `session-log.md` twenty-sixth checkpoint (ratification) and twenty-seventh checkpoint (closure execution).

## 2. Closure Readiness

Phase 1 verification at execution time (contract L355–371):

| Condition | Status | Evidence |
|---|---|---|
| Tranche is reconciled | MET | `reconciliation-report.md` §15 — COMPLETE; 44 RECORDED / 15 DEFERRED / 0 unresolved; 14 routed, 0 UNKNOWN; 0 open decisions |
| Tranche is ratified | MET | `ratification-record.md` (2026-10-19) — the Tier-6 record |
| Capability assessment exists and is accepted | MET | `BATCH_ECOS-A_CAPABILITY_ASSESSMENT.md` — 5/5 EVIDENCED, 93 HIGH; accepted by the ratification ruling |
| All mandatory inputs exist (Tiers 1–9) | MET | Close review §3 inventory; Tier 6 satisfied by ratification; all 7 Tier-8 state artefacts preserved verbatim this closure (checksums verified) |
| All mandatory closure questions answerable | MET | Sections 4–12 below answer each; the ratification question is answered by the ratification record |
| Successor inputs identified | MET | `SUCCESSOR_INPUTS.md` (14 routed rows + constraints + baseline inputs) + `SUCCESSOR_TRANCHE_CHARTER.md` (DRAFT/NOT APPROVED) |
| State evidence preservable | MET | Phase 2 completed before any state mutation; SHA-256 verified |

No `CLOSURE BLOCKED` condition existed at execution.

## 3. Historical Context

**Original environment.** ECOS-A opened 2026-10-15 as the foundation tranche of the newly opened ECOS-ecosystem-expansion programme. Predecessor state: HITL-3 closed 2026-10-13 (Batch P CLOSED, RATIFIED; programme AUTHORISED_COMPLETE_WITH_ROUTED_DEBT 2026-10-13/14), leaving a governed cluster capability foundation and an entry-debt register (§A1 CLI Mode B transport wiring; §A2 DP-7 boundary; §A3 P-S4–P-S8 re-adoption; §A4 resolved; §A5 suite-green concern). The repository carried: semantic fragmentation across scena, chord, and runtime execution surfaces (established by WU-1); a dual-pipeline estate in which a dormant v2 family (RuntimeLoopV2, pipeline_v2, sealing_v2, distributed hooks, v2 suites) coexisted with the executed path; the xm8 freeze discipline inherited from Batch P (frozen digest `72586f2b…328c6`); the ADR-RX-01 standing pause; and the HITL-3 five-fixture reference corpus as a parse/IR regression sentinel.

**What preceded this tranche.** HITL-3 Batch P (inter-tranche reference: `.fugue/state/prior-tranche.md` as preserved at ECOS-A opening, superseded by this closure per the Batch-O/Batch-P precedent). ECOS programme governance artefacts were created 2026-10-15 by programme-open: charter, completion model (O1–O9, AC1–AC7, CC1–CC8 — all UNSATISFIED at opening), debt register, starting topology ECOS-A…I.

**Risks at opening.** Semantic drift between surfaces; dormant execution machinery obscuring the authoritative path; suite-green exposure (the §A5 concern); freeze discipline over pinned files; the inherited obligation to disposition entry debt without absorbing it.

## 4. Original Intent

The authority mandate (Q8, verbatim structure in the tranche DECOR): **establish a single authoritative Stage & Action semantic model for Chorais execution surfaces — unify stage semantics, action semantics, tool invocation semantics, and orchestration semantics across scena, chord, and runtime execution.** Closure target: **single semantic contract, ratified by ADR, consumed by lowering and runtime without per-surface semantic forks** — with the clause "Existing tests and regression suite remains green - any failures should be raised and surfaced."

Expected outcomes at opening: one ratified stage/action contract (exit expectation 1); consumption without forks (2); suite green or failures raised and surfaced (3); xm8 discipline held — loud breaks, authority-owned re-freeze (4); honest capability boundaries on the truth scale (5); full Fugue tranche governance — reconciliation, ratification, closure records (6).

## 5. Authority Narrative

Authority shaped every phase of ECOS-A; the tranche never acted without a recorded grant, and its exclusions were as deliberate as its inclusions.

- **Opening (A-R1..A-R5, 2026-10-15):** A-R1 opened the tranche; A-R2 re-routed debt-register §A1 (CLI Mode B transport wiring + operator-facing provider invocation) to ECOS-D — "D1 remains inherited debt. It is not ECOS-A's mission"; A-R3 re-affirmed the DP-7 provider-validation boundary unchanged; A-R4 re-adopted P-S4–P-S8 as standing tranche rules; A-R5 carried all standing pauses forward with no lifts.
- **Investigation stream (WU-1..WU-3E, 2026-10-15/16):** the authority commissioned the WU-3 investigation stream and an implementation hold; the WU-3 checkpoint ratified the converged baseline (AO-1 single semantic authority via ADR-0094 and `chord/ir/types.py`; AO-2 single lowering authority `chord/lowering/`; AO-3 single execution authority `run_chord_source` → `DefaultRuntimeLoop`; AO-4 assimilation-not-promotion-not-compatibility as the convergence pattern; AO-5 no hidden compatibility architecture) and held implementation until the ADR-0078 disposition.
- **ADR-0078 checkpoint (2026-10-16):** Posture A — ADR-0078 ratified conditioned on C1–C5; digest posture option (b) (erasure-free carriers, then digest-over-v2; no dual digests); the legacy-merger defect confirmed into the implementation register (not a ratification blocker); fabricated defaults resolved to hashed projection records; providers ruled binding/routing material, not invocation kinds; ADR-0074 recorded as historical design authority, not execution authority. The implementation hold was lifted; WU-4 commissioned.
- **Delivery commissions (AD-1..AD-16, D1–D6, AD-20..AD-25):** WU-5..WU-8 commissioned one at a time with explicit scope boundaries and exclusions (never promote pipeline_v2; never activate RuntimeLoopV2; no compatibility shims; no adapter runtimes; R1–R12 individually governed — no omnibus enactment; retirement ≠ convergence). Post-WU-6 rulings fixed durable postures: S7(a) transport surface = retained, classified, non-authoritative (D1/Option 3); execute_spec = fail-closed governed hub (D2/Option a); envelope evidence = deferred enhancement candidate (D3); `created_at` = registration provenance, not execution time (D4).
- **Retirement governance (E6/G6 checkpoint, Q1–Q8 + matrix; x27 triage AR-1..AR-9):** retirement dispositioned per item with an atomic Wave 3 (no partial retirement), persona re-binding required before pipeline_v2 retirement, CLI debug surfaces moved Retain-Pending → RETIRE on triage evidence, and the archive-move discipline ("MOVE code by copying it to the archive/retired directory preserving directory structure — do not blindly delete"). RET-1 was commissioned as the single dedicated execution vehicle.
- **Final classifications (AD-51..AD-64):** WU-9 accepted with the four orchestrator classes confirmed distinct domains, X.4.8 established production-dormant (no activation, no retirement), O5 determinism evidence accepted; WU-10 accepted with R11 discharged through classification — no duplicate planner/scheduler/RoutePlan authority confirmed; estate findings routed to the distributed/web endpoint estate (AD-63).
- **What authority did not grant — and why that is not failure:** ADR-RX-01 implementation, distributed-substrate/mesh/Sutarti changes, HITL-4 concerns, grammar changes, provider-surface work, envelope-evidence surfacing, T2 classifier expansion, retirement absorption into implementation WUs, and any XM8 action were all withheld deliberately. These boundaries defined the tranche's shape; each excluded stream carries a recorded destination or a recorded candidate status. No absence of authority in ECOS-A is classified as failure.

## 6. Lifecycle Summary

```text
2026-10-15  ECOS programme opened (programme-open; O1–O9 all UNSATISFIED)
2026-10-15  ECOS-A opened (fugue-tranche-open; A-R1..A-R5; DECOR-ECOS.1)
2026-10-15  WU-1 Semantic Model Survey (fragmentation established; rulings G1–G6)
2026-10-15  WU-2 Semantic Contract Draft + ADR material; ADR-0094 filed & ratified
2026-10-15  WU-3 ADR-0078 Ratification Package; WU-3A/WU-3B/WU-3C assessments
2026-10-16  WU-3D Assimilation Implementation (digest-chain transitions, helper
            family, error registry, recovery vocabulary converged into the
            executed path; no compatibility layer, no second execution path)
2026-10-16  WU-3E Post-Convergence Validation; WU-3 Authority Re-Evaluation
            (AO-1..AO-5 ratified; converged baseline = ECOS-A baseline)
2026-10-16  ADR-0078 checkpoint: RATIFIED (C1–C5); hold lifted; WU-4 commissioned
2026-10-16  WU-4 Convergence Specification (execution specification; tranche record)
2026-10-16  WU-5 Scena Canonical Convergence (author-intent ordering; canonical
            entry_stage; goto→always; edge-kind legality; ExpandedScena removed)
2026-10-16  WU-6 Runtime Contract Wiring (entry_stage_id consumption; state
            transitions; D2/D3 digests; S7 bypass removal; R9/T5 envelopes)
2026-10-16  WU-7 Tool Invocation Convergence (T-family; registry authority;
            call-kind mapping; MCP homing; dispatch-route convergence)
2026-10-16  WU-8 Contract Completion (X4 merger defect remediated; C1 hashed
            projection records; C3 merge evidence; S3 bridge-half verification)
2026-10-16  E6/G6 Retirement Disposition Checkpoint + x27 triage (Wave 3 cleared)
2026-10-16  RET-1 Retirement Implementation (R1/R2/R3: v2 spine, sealing_v2,
            distributed_hooks_v2, pipeline_v2 via persona rebind, CLI debug
            surfaces, _fallback_* family, compile_scena_ir_v2, b12/b13 suites,
            runtime exports; archive-move discipline; x140/x141 protected;
            single-path verification; ADR-0078 discharge packages; two CLI
            commands restored — validate, governance analyze)
2026-10-16  WU-9 Orchestration Family (S4 OrchestratorPhase enacted; O5
            determinism audit; L9 ownership truthing; X.4.8 dormancy established)
2026-10-16  WU-10 Planner/Scheduler Authority Assessment (R11 discharged by
            classification; no duplicate authority confirmed; AD-63 routing)
2026-10-19  Tranche reconciliation — COMPLETE (90 HIGH; 44/15/0; 14 routed)
2026-10-19  Capability assessment — COMPLETE (5/5 EVIDENCED; 93 HIGH); accepted
2026-10-19  Tranche-close review delivered; evidence package declared complete
2026-10-19  RATIFIED (ratification-record.md) → CLOSED (this record)
```

Session-log chronology: 44 checkpoints (`session-log.md`).

## 7. Execution Summary

**Major implementation outcomes.** The tranche delivered the unified semantic model its mandate named: ADR-0094 ratified as the single authoritative stage/action contract; semantic authority fixed at `chord/ir/types.py` (AO-1); lowering unified under `chord/lowering/` (AO-2); execution fixed at `run_chord_source` → `DefaultRuntimeLoop` (AO-3). The v1/v2 convergence executed as **assimilation, not adaptation**: WU-3D moved digest-chain state transitions, the canonical helper family, the error-family registry, recovery vocabulary, and diagnostic metadata into the authoritative path with zero compatibility wrappers; WU-5 converged scena semantics (author-intent ordering, canonical `entry_stage`, goto→always, edge-kind legality, ExpandedScena removal); WU-6 wired the ratified contract into the executed runtime; WU-7 converged the T-family (registry authority, call-kind mapping, MCP homing, dispatch routes); WU-8 completed contract obligations (X4 structural fix, C1 hashed projection records, C3 merge evidence) and remediated the sole confirmed implementation defect.

**Major retirement outcomes.** The dormant v2 estate — proved unnecessary by WU-3..WU-8 — was retired through RET-1 under E6/G6 authority: runtime v2 spine, sealing_v2, distributed_hooks_v2, pipeline_v2 (after persona re-binding), CLI v2 debug surfaces, `_fallback_*` family, compile_scena_ir_v2, b12/b13 suites, v2 exports, x27 lanes — moved into the archive with directory structure preserved, collection-excluded, x140/x141 protected, with ADR-0078 discharge packages evidencing obligation-satisfied-by-removal. Two CLI commands (`validate`, `governance analyze`) were restored from v2-induced breakage as recorded in the E discharge statement (adopted by recorded authority acceptance, reconciliation U1).

**Major validation outcomes.** Eight recorded full-suite runs (`tests/results/ECOS/ECOS-A/`) hold a stable known-red baseline: the XM8 freeze-manifest family (ledger trajectory 6→33→44→54→55→61→77, every entry attributed as an Expected Freeze Event — never silently refrozen) and the S7 stale pin (E1→ECOS-D); the fresh 2026-10-19 run: 18,456 executed / 18,454 passed / 2 failed (the known-red pair) / 0 timeouts / 0 errors / 100.0%. Single-path and authority-chain properties were fresh-verified 2026-10-19 (capability assessment §5). The mandate's suite-green clause was satisfied on its own terms: failures were always raised and surfaced.

**Major discoveries.** Canonicality ambiguity was historical, not live (WU-3B); assimilation outperformed both promotion and compatibility as a convergence pattern (AO-4); similarly-named surfaces repeatedly proved non-duplicative on evidence (S7(a) transport surface; the four orchestrator classes; planner/scheduler families — R11 discharged by classification); stale pins are pin drift, not behavioural regressions (AD-10); the dormant estate was honestly documented rather than hidden (X.4.8, L9 monolith with ownership docstring; defect inventories recorded unremediated by commission).

## 8. Reconciliation Summary

Accepted wholesale by the ratification ruling; consumed unchanged by this closure. `reconciliation-report.md` §15: 59 declared rows dispositioned — **44 RECORDED · 0 PARTIAL-RECORDED · 0 UNRECORDED · 0 UNDECLARED (open) · 15 DEFERRED**; **14 items routed to recorded destinations, 0 UNKNOWN**; 0 open decisions; 0 unresolved conflicts; 9 observable risks recorded, none blocking; 6 methodology notes; confidence **90 HIGH** (evidence sufficiency only). Five UNDECLARED candidates (U1–U5) were surfaced and dispositioned by recorded rulings — nothing silently adopted, upgraded, dropped, or closed. The routing table (§7) and the closure-readiness inputs (§13: all YES) carry forward verbatim as `SUCCESSOR_INPUTS.md` §1. This closure modifies no reconciliation finding.

## 9. Capability Summary

Accepted capability assessment (§13 verdict): **5/5 capability areas EVIDENCED** — executed-path determinism & CDC posture (logical-tick-only hashed time; lossless digest chain wired into the executed advance; provenance excluded from canonical identity); single-pipeline/single-authority property (one entry, one lowering authority, one execution spine — fresh-verified 2026-10-19); suite-green posture under the fully-attributed known-red baseline (fresh-verified); converged scena semantics behavioural surface; retirement boundary integrity (archive intact, collection-excluded, manifest-drop files verified absent). Confidence **93 HIGH**.

Truth-scale classification at closure (no silent promotion; per contract L308–334):

| Capability | Class |
|---|---|
| Single authoritative stage/action semantic contract (ADR-0094) | Demonstrated |
| Single lowering authority `chord/lowering/` | Demonstrated |
| Single execution authority `run_chord_source` → `DefaultRuntimeLoop` | Demonstrated |
| Converged scena semantics (ordering, entry_stage, goto→always, edge legality, ExpandedScena removal) | Demonstrated |
| Executed-path ADR-0078 C1–C5 evidence | Demonstrated |
| Determinism/CDC posture (logical-tick-only hashed time) | Demonstrated |
| Dormant v2 estate retirement (RET-1) | Demonstrated |
| Restored CLI surfaces (`validate`, `governance analyze`, `debug` JSON) | Operational — not Production Proven (no production-facing deployment evidence in tranche scope) |
| Documented-dormant estate honesty (X.4.8; L9 monolith; planner/scheduler shells) | Implemented (classification records; defects recorded unremediated by design) |
| Envelope-evidence surfacing | Planned (never commissioned; Future Enhancement Candidate) |
| T2 recoverability-classifier expansion | Planned (never commissioned; AD-21 unchanged) |
| §A1 CLI Mode B transport wiring + operator provider invocation | Not an ECOS-A capability (re-routed to ECOS-D by A-R2) |
| Multi-node/networked execution validation | Non-goal (HITL-4 territory; never attempted) |

Programme-locus posture: O1 ("One semantic model") evidence posture present and fresh-verified; per completion-model AC1 the formal O1 satisfaction claim attaches to ECOS-A's ratified closure — i.e., this record. O7 progressed (A-R2/A-R3 dispositions recorded). O2–O9 remain open for successor tranches.

## 10. Strategic Outcome

- **Authorised objective — YES.** The mandate's closure target was achieved on its recorded terms: one semantic contract ratified by ADR (ADR-0094; plus ADR-0078 conditioned), consumed by lowering and runtime without per-surface semantic forks (WU-5/6/7/8; fresh authority-chain verification), with the suite green except failures raised and surfaced on every run (exit expectations 1–5 MET — close review §5). The convergence and retirement objectives the authority commissioned along the way (WU-4..WU-10, RET-1) were delivered and accepted.
- **Programme vision — PARTIAL, by recorded design.** ECOS-A is the primary locus of O1 only; the ECOS programme's completion model holds O2–O9 open (all UNSATISFIED at programme level), and the tranche map's remaining topology (ECOS-B…I) is NOT OPENED. The vision advance is real and bounded: the programme moves from a fragmented, dual-pipeline estate to a converged, single-path, ratified semantic foundation — the precondition the ECOS-D provider/plugin formalisation and ECOS-C registry consolidation depend on. ECOS-B inherits a verified baseline (capability assessment §9.2: no blocking residue visible at capability level — forward-looking observation).

## 11. Deferred Work

Fifteen DEFERRED reconciliation rows → fourteen routing rows, 0 UNKNOWN (`reconciliation-report.md` §7; itemised with source/explanation/destination/rationale in `SUCCESSOR_INPUTS.md` §1). Headline destinations: ECOS-D (§A1 CLI Mode B family + E1 stale pin); verification-suite owner (E2); **ECOS programme closure (E3 XM8 — ledger 77 + manifest drops; reaffirmed by the ratification ruling)**; governance/records paths (E4, E5, rows 12–14); authority approval-gated items (E7, E10, E6 residuals per item); distributed/web endpoint estate (AD-63 five items); programme-close stream (DependencyGraphBuilder). Two uncommissioned enhancement candidates (envelope evidence; T2 expansion) are recorded as candidates only. Nothing deferred was silently dropped: every row carries evidence and an owner.

## 12. Successor Inputs

Generated at this closure: **`SUCCESSOR_INPUTS.md`** (routed remainders; standing pauses and constraints; inherited baseline inputs from capability assessment §9.2; unresolved capability questions with recorded owners; capability boundaries carried; consumption notes) and **`SUCCESSOR_TRANCHE_CHARTER.md`** — the draft ECOS-B (Lowering Pipeline Unification) charter, **Status: DRAFT, Authority: NOT APPROVED**; it creates, opens, and approves nothing. ECOS-B remains NOT OPENED per the ratification ruling; opening ECOS-B is a separate `fugue-tranche-open` authority event whose charter evaluation consumes these artefacts.

## 13. Standing Pauses

Carried forward unchanged — no pause was lifted, narrowed, or reclassified by ratification or closure:

1. **"No ADR-RX-01 implementation"** — IN FORCE (Batch-M §39; AD-4; A-R5). Any lift is its own separate recorded authority decision.
2. **Post-closure cluster execution/activation/unfencing authority** — ungranted (P-S1/P-S2 expired with Batch P; A-R5); exercise requires separate recorded authority.
3. **P-R2 docstring first-contact grant** — expired with Batch P, unexercised (A-R5).
4. **O-R10 consensus-before-arbitration** — BINDING on any arbitration work (A-R5).

Inherited operating constraints also carried: xm8 freeze discipline (frozen digest `72586f2b8f29d366dfcd8aa7b3124073ee8faaf4d2ca0a16b8642acaada328c6`; XM8 reconciliation programme-close owned; no tranche-level refreeze); HITL-3 five-fixture reference corpus sentinel; federated six-peer-root shape and frozen API surface; certified-surface authority requirement for provider-path/transport work; protected-area rules.

## 14. Lessons Preserved

Recorded by the tranche's own records and rulings; closure preserves them as recorded history and promotes no methodology finding:

1. **Assimilation, not adaptation or promotion** — the convergence pattern ratified as AO-4: move concepts into the authoritative path and retire duplicates; compatibility wrappers, bridges, and alias entry points were prohibited throughout and none was created.
2. **Classification before convergence** — similarly-named surfaces repeatedly proved non-duplicative on evidence (S7(a); the four orchestrator classes; planner/scheduler/RoutePlan families). Evidence-first dispositions prevented destructive merges of distinct domains.
3. **Retirement ≠ convergence** — the dormant estate was dispositioned in a separate governed stream (E6/G6 → RET-1) with per-item rulings, an atomic Wave 3, archive-move discipline, and discharge packages; it was never silently absorbed into implementation work.
4. **Fail-closed beats fail-open** — the execute_spec synthetic-subject gate was ratified as intended behaviour (D2) rather than patched with synthetic defaults; governance boundaries belong in the transport layer, not contract construction.
5. **Loud-break freeze discipline works** — the XM8 ledger grew 6→77, every entry attributed per run, never silently refrozen; drift was made an explicit, owned governance artefact rather than a hidden test failure.
6. **Stale pins are pin drift, not regressions** — serial leaf-path verification distinguished artefact drift from behavioural change (AD-10), preventing false-alarm remediation.
7. **Per-surface provenance has an authoritative precedent** — `scena_provenance.py` (WU-8) anchors the O2 pattern successors should generalise rather than reinvent.
8. **Governance corpus pointers need resolution discipline** — the closure-input contract pointer ambiguity was resolved by verification and recorded (close review §3), a small but repeatable pattern for multi-document skill corpora.

## 15. Final Closure Decision

- **Recommendation (this skill): CLOSE.** Every readiness condition was met at execution; the evidence package was declared complete by authority (twenty-fourth checkpoint) and accepted by ratification.
- **Decision (authority, verbatim):** "Following successful ratification, immediate tranche closure is authorised. Execute fugue-tranche-closure using the recorded evidence base." (ratification ruling, 2026-10-19; formal record: `closure-authority-record.md`.)
- **Disposition: CLOSED** — not CLOSED WITH RECORDED VARIANCE. Every residual that could constitute variance was explicitly dispositioned by the accepted reconciliation record and accepted by the ratification ruling (XM8 programme-close owned / Expected Freeze Event; E-series and AD-63 destinations unchanged; known-red baseline accepted under the mandate's raise-and-surface clause; enhancement candidates recorded as never-commissioned). Closure therefore carries no variance beyond what the ratified record already accepts.
- **Post-closure sequence (per the ruling):** XM8 reconciliation at ECOS programme close (programme-close owned). No implementation authority is created by this closure; no new workstreams are authorised; ECOS-B remains NOT OPENED.

---

*This record is the permanent historical interpretation of ECOS-A. Raw evidence remains authoritative: state evidence at `state/` (verbatim, checksum-verified), programme evidence in this directory, validation corpus in `tests/results/ECOS/ECOS-A/`. Closure generated artefacts only; it implemented nothing, validated nothing, reconciled nothing, ratified nothing, and created no authority.*