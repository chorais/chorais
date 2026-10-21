# WU-8 Planning Checkpoint — Delivery Sequencing (ECOS-A)

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR anchor | DECOR-ECOS.1 |
| Work unit | WU-8 Planning Checkpoint (per AD-24) |
| Type | Planning / delivery-sequencing exercise — **no implementation, no commissioning, no retirement, no ADR changes, no code changes** |
| Authority basis | AD-20…AD-25 (session-log 2026-10-16); WU-4 spec §3 register + §6 gates; filed ADR-0078 `docs/adr/0078-effective-ir-v2.md`; programme-debt-register §E |
| Status | COMPLETE — checkpoint to authority: WU-8/WU-9 commissioning + ADR-0078 evidence-vs-retirement decision reserved |

---

## 1. Executive Summary

ECOS-A has crossed the point where **authority ambiguity** is the dominant concern (AD-24). The v1/v2 convergence question is closed; the ratified baseline (AO-1…AO-5, ADR-0094, ADR-0078 C1–C5) is operative. The remaining work is **delivery sequencing**.

This checkpoint inventories everything left, and maps it to four streams:

1. **Implementation stream** — small and bounded. One confirmed defect (X4 merger, ratified into the implementation register), two unevidenced executed-side ADR-0078 obligations (C3 merge-evidence into L2; C1 fabricated-default hashed projection records), and the orchestration family (O1/O4/O5 + naming items S4/A6). Everything else executable in the fork register has landed via WU-5/WU-6/WU-7 or is record-only.
2. **Retirement stream** — the largest remaining mass (runtime v2 spine ×8, `sealing_v2`, `distributed_hooks_v2`, pipeline_v2 remnants, `_canonical_error` consolidation instances, b12/b13 suites, dormant routing/provider/executor-DAG surfaces, plus the R1/R3/R6-class DIS-C enactments). Per AD-25 this is **E6/G6 per-item disposition work, not WU scope**, and is not silently absorbed.
3. **Forward concerns** — E1–E10 unchanged and transferred; FEA items unchanged; SUB items approval-gated. No routing changes proposed.
4. **Authority decisions** — one gating decision (ADR-0078 C1–C4 evidence vs retirement sequencing — §9 D1), plus WU-8 composition and DIS-C enactment pace.

Two sequencing options are proposed (§8). The plan's recommendation — **not a commission** — is Option 1: a bounded contract-completion WU-8 (X4/C3 remediation + fabricated-default projection records), which discharges the last executed-side ADR-0078 obligations before the retirement decision is taken, and strengthens the ratified clause-3 position whichever way that decision goes.

---

## 2. Inputs & Authority Basis

| Input | Role |
|---|---|
| AD-20…AD-25 (session-log, 2026-10-16) | WU-7 acceptance; T2 no-auto-expansion; E3 reaffirmed; post-WU-6/WU-7 architecture = active reference baseline; planning-checkpoint requirement; retirement-stream separation |
| WU-4 spec §3 (Fork Reconciliation Register v2, all 40 forks) | Primary inventory source; post-WU-7 status applied per fork in §3 below |
| WU-4 spec §6 (standing gates) | Binding constraints restated in §10 |
| WU-2 contract §9 (R1–R12 definitions) | DIS-C enactment surface definitions |
| Filed ADR-0078 (`docs/adr/0078-effective-ir-v2.md`) | Operative C1–C5 text + ratified checkpoint rulings (digest terminal posture, legacy-merger defect, fabricated-default option ii, providers dialect, ADR-0074 housekeeping) + clause 3 |
| programme-debt-register §E (E1–E10) | Forward-concern routing (unchanged) |
| WU-5/WU-6/WU-7 completion records | Delivered-obligation evidence |

### Verification notes (performed this session)

| # | Check | Result |
|---|---|---|
| V1 | ADR-0094 filing status | **Filed/Accepted** — "Accepted (ECOS-A WU-2) — approved as submission candidate 2026-10-15 …; Open Items 1–2 resolved; sequenced before ADR-0078" (`docs/adr/ADR-0094-unified-stage-action-semantic-contract.md:3`) |
| V2 | ADR-0078 filing status | **Filed and RATIFIED (conditioned)** — `docs/adr/0078-effective-ir-v2.md` carries the full C1–C5 text, clause 3, hold-lift record and checkpoint rulings, ratified 2026-10-16. This **supersedes the working assumption that ADR-0078 was package-only**. It remains unindexed in `docs/adr/README.md` — but that gap is exactly the pre-existing E4 row (ADR-0072–0089 family absent from the index), so **E4 is unchanged in substance**, now with one more concrete instance |
| V3 | S9 IMP half (in-scope six state machines) | **Record-only** — the executed stage machine is singular post-convergence (AO-3; WU-3E AC4/AC5); v2 8-phase machine is dormant (E6); orchestrator/assembly machines are carried by the O-cluster items; the cognition `rol_execution_graph` FEA half is unchanged (never in-scope without authority). No standalone executable S9 work remains |
| V4 | A4 residue (planner/executor split) | **Record-only** — spec map §4 records the attestation concepts RE-BOUND to `ProviderSelectionRecord` (`chorais/runtime/admissibility.py:225`) + `chorais/runtime/attestation.py` (module present, canonical home); the v2 planner module is dormant (E6) and the D5 micro-batch deferral stands (SC2). Any attestation *wiring into the executed path* would be new scope (FEA-class), not A4 completion |

---

## 3. Remaining Fork-Cluster Inventory (post-WU-7)

Register gate legend (v2): **IMP-E** implementation work executable now · **DIS-C** disposition proposal recorded, per-item enactment commissionable · **SUB** approval-gated submission · **FEA** future authority event (unchanged).

### 3.1 Landed since the register was written (evidence of record)

| Fork | Landed in | Evidence |
|---|---|---|
| S1 stage vocabularies | WU-5 (scena) + WU-6 (runtime) | Register note "lands across WU-5 and WU-6 per §4"; both delivered and accepted (AD-9, WU-6 record) |
| S5 two ExpandedScena models (R2) | WU-5 | AD-9: ExpandedScena removal accepted; duplication materially resolved |
| S7 IMP-E half (bypass consumption) | WU-6 | AD-13 scope item; D1 ruled the residual transport surface Transport/Binding (Option 3); lowering surface → E6 candidate |
| S8 + X6 authored ordering | WU-5 | AD-9: author-intent ordering accepted |
| A2 transition-kind drift | WU-5 | AD-9: `goto → always` convergence; `target_stage` naming converged (C2 element) |
| A3 edge-kind legality | WU-5 | AD-9: edge-kind legality model accepted |
| A5 state-advance duality (wiring) | WU-6 | AD-13: `state_transition.py` wired; lossless digest chain on the executed spine; mutable accumulation adapter-internal |
| T1–T8 T-family | WU-7 | AD-20 accepted: T1 dispatch route singular + pinned; T2 additive classifier; T3 `bind_target` consolidation; T4/T7 join rule + policy sourcing evidenced; T6 registry identity asserted; T8 call-kind vocabulary pinned |
| T5 (R9 envelope wiring) | WU-6 | AD-13; hub-resolved scena subjects bind through `build_scena_execution_envelope`, fail-closed |
| S3 runtime-half | WU-7 | "Consumed only via T2 (stage executor); no other runtime-half work required" |

### 3.2 Still open — implementation-stream (executable, in-scope)

| Fork | Register surface | Post-WU-7 status |
|---|---|---|
| **X4** merge capabilities split/shallow | C3 ratified: merge stays L1-authoritative (`chord/lowering/scena_merge.py` sole path); merge evidence (`merge_report`/`conflicts`/`inheritance_traces`/`origins`) preserved into L2; merger defect confirmed into the implementation register | **The only confirmed-defect implementation item.** Three tracked defects: shallow-copy in-place mutation (`:201, 226–233`), duplicated `merge_report` block (`:211–222`), duplicate-name last-wins re-key (`:195`, undocumented). Remediation held for an implementation WU. C3's evidence-preservation element is **not yet evidenced** |
| **C1 executed-side residue** (fabricated-default provenance) | Ratified checkpoint ruling (option ii): the DA envelope defaults (persona/capability/distributed/determinism) record authored-absence via hashed projection records — same mechanism as C1; `derived: true` alternative **not adopted** | **Not yet evidenced.** Executed-path envelope-construction scope; touches pinned surfaces (E3 drift expected, recorded not remediated) |
| **O1** four orchestration stacks | §6.1 three named concerns + boundary emission duty | Not landed — orchestration scope |
| **O4** route-outcome vocabularies disjoint | §6.1 projection table (PRIMARY/DEGRADED → `EdgeType`) | Not landed — orchestration scope |
| **O5** clock postures per-stack | §6.2 CDC rule (logical tick only hashed time) — enforcement | Not landed — enforcement scope |
| **S4** orchestrator stage types | `OrchestratorPhase` rename + separate ownership | Not landed — naming/orchestration scope |
| **A6** evaluator name collision | §3.3 boundary (admission ≠ dispatch) — naming/docs | Not landed — naming/docs scope |
| **O2 / R11** CEIT-2.7.1 split-brain | One planner, one scheduler | DIS-C, per-item enactment commissionable — overlaps orchestration scope |
| **O6 / R12** sutarti forks scena semantics | Bridge-external convergence; adapt `sutarti/scena_ir` | DIS-C + IMP-E — boundary work executable but **SC5-constrained** (distributed substrate); lower priority; E9 adjacency |
| **S3 bridge-half residue** | §2.1 axes carried on L3 + §2.3 bridge obligation | Runtime-half consumed (WU-7/T2); the lowering/bridge half is **not explicitly dispositioned in the WU-5/WU-6 records** — small verification residual; fold into the next implementation WU's acceptance evidence rather than treating as a new fork |

### 3.3 Gated v2-side residue (decision-dependent)

| Fork | Obligation | Gate |
|---|---|---|
| A1 remainder | v2-side vocabulary convergence: `{tool,memory}` over-strict enforcement (`semantic_enforcement.py:200`), `{tool,memory,provider}` misaligned projection (`semantic_projection.py:43`) | Dormant surface (`chord/pipeline_v2/*`); C2 implementation obligation on the v2 side — **discharged by retirement if the v2 family is retired; live work only if retained** (§9 D1) |
| X1 residual (C1/C2 on the v2 surface) | Lossless v2 type model / hashed projection records within pipeline_v2 types | Same gate — the register's own X1 row notes "nothing in the executed path depends on them"; v2 types remain dormant and are E6 retirement candidates |

### 3.4 Record-only / unchanged (no action proposed)

| Fork | Status |
|---|---|
| A1, X1 (governance level) | Closed at governance — ADR-0078 ratified conditioned; providers-dialect ruling recorded |
| S2 | SUB → E7 (X.11 blueprint correction, approval-gated) — unchanged |
| O3 three router generations | Record — v1 `transition_router` is the executed StageNavigation authority (AO-3); consistent with converged baseline |
| S9 IMP half | Record-only (§2 V3) |
| A4 | Record-only (§2 V4) |
| O7 ensemble consumer | No action — consumer confirmed |
| A7 / A8 / A9 / X3 | FEA — G4 exclusions, re-recorded as ratified condition C5; unchanged |
| X2 | FEA (code half) / recordable design note; unchanged |
| S10 | SUB — design-doc correction approval-gated; `entry_stage` expectation already carried as a WU-5 field obligation |

---

## 4. ADR-0078 C1–C5 Obligation Posture

Filed text: `docs/adr/0078-effective-ir-v2.md:204–228` (operative law, ratified 2026-10-16).

| Condition | Filed obligation | Post-WU-7 posture | Remaining evidence path |
|---|---|---|---|
| **C1** Lossless v2 type model | Every L1 field carried, or explicit hashed projection record per dropped field; no silent dropping (X1) | **Partially evidenced.** Executed spine is lossless by authority construction (AO-1, `chord/ir/types.py` semantic authority; WU-3E single-pipeline verification). Fabricated-default hashed projection records for the DA envelope defaults (persona/capability/distributed/determinism) — **not yet evidenced** (§3.2). v2-surface C1 obligations — dormant-gated (§3.3) | Implementation WU (fabricated-default projection records) and/or discharge-by-retirement for the v2 surface |
| **C2** Vocabulary convergence | Invocation kinds `{tool, persona, cluster, memory, custom}`; transition mapping at L2 exactly once; predicates closed to `{always, conditional, error}` at L3; `target_stage` naming converges | **Substantially evidenced.** L2 mapping once + `target_stage` convergence = WU-5; closed kind set + call-kind mapping + provider→binding material = WU-7 (+ providers-dialect ruling). Residual = v2-side sets only (§3.3) | Discharge-by-retirement or v2-side implementation (gated) |
| **C3** Merge reliance recorded | Fragment merge remains L1-authoritative (`chord/lowering/scena_merge.py`); merge evidence (`merge_report`, `conflicts`, `inheritance_traces`, `origins`) preserved into L2 | **Declaration satisfied** (ratified text names the sole path and the documented reliance). **Evidence element not yet satisfied** — pairs exactly with the X4 defect remediation | Implementation WU: X4 remediation + merge-evidence preservation into L2 |
| **C4** Digest posture | Digests over L1-authoritative forms; transition vector carries predicate + priority; ordering digest hashes the authored-order derivation | **Evidenced on the executed spine** — WU-6 D2 (predicate kind/expression/raw + priority in every executed transition vector) and D3 (authored-order derivation digests, verified conformant) | None on the executed path; dormant v2 digesters are E6 candidates (untouched, record-only) |
| **C5** Exclusions + pins | Raising-fidelity fixes excluded per G4 (A7/A8/X3); XM-8 pins and HITL-3 sentinel untouched | **Held continuously.** All WUs honoured it; XM8 drift trajectory (6 → 33 → 44 → 54 → 55) classified Expected Freeze Event (AD-11/AD-22, E3) | None — ongoing constraint |

**Clause 3 (operative):** until C1–C4 are evidenced by implementation, pipeline_v2 remains non-authoritative for contract purposes (G2 posture continues) and `chord/ir/types.py` remains the semantic authority.

**The gating tension:** the same v2 family that clause 3 waits on is simultaneously the largest E6 retirement candidate. If authority retires the v2 family, the v2-side C1/C2 obligations are **discharged by removal** — the evidence is never required, and clause 3's condition becomes moot for a surface that no longer exists. If authority retains the family, the v2-side obligations become live implementation work. **This decision determines the obligation set, and therefore the retirement sequencing — it is authority's to take (§9 D1), and this plan does not resolve it.**

---

## 5. Implementation-Stream Candidates

Ordered by evidentiary weight; all are proposals for authority commissioning.

| # | Candidate | Content | Blast radius | Why it matters |
|---|---|---|---|---|
| I-1 | **X4 merger defect remediation** | Fix the three tracked defects in `chord/lowering/scena_merge.py` (shallow-copy in-place mutation `:201, 226–233`; duplicated `merge_report` block `:211–222`; last-wins re-key `:195` — document or make explicit) | Single module in `chord/lowering/`; not on the xm8 pinned list (verify pin status via the xm8 test, not the manifest walk); characterisation tests before/after | The only **confirmed defect** carried into the implementation register by a ratified authority act (decision-form item 3); ratifying C3 while leaving a known merge defect unremediated is the weakest point in the current evidence posture |
| I-2 | **C3 merge-evidence preservation into L2** | Preserve `merge_report` / `conflicts` / `inheritance_traces` / `origins` into L2 artefacts per the ratified C3 text | Lowering → L2 artefact surface; additive; golden-impact assessment required before implementation | Converts C3 from declaration to evidence; completes the merge story alongside I-1 |
| I-3 | **Fabricated-default hashed projection records** (C1 executed-side) | DA envelope defaults (persona/capability/distributed/determinism) record authored-absence via hashed projection records, per the ratified option-ii ruling | Envelope-construction surfaces — **pinned** (`scena/execution_envelope.py` and builder chain); E3 drift expected and recorded, never refrozen | The last unevidenced executed-side ADR-0078 obligation; makes C1 evidence complete for the authoritative path |
| I-4 | **Orchestration family (O-cluster)** | O1 three-named-concerns + boundary emission duty; O4 PRIMARY/DEGRADED → `EdgeType` projection table; O5 CDC clock enforcement (logical tick only hashed time); S4 `OrchestratorPhase` rename; A6 evaluator naming/docs | Cross-surface (`execution/orchestrator/`, runtime evidence surfaces); moderate; needs its own golden-impact pass | Clears the survey's largest remaining named family; O5 has determinism relevance (CDC) |
| I-5 | **O2/R11 one planner, one scheduler** | DIS-C enactment of the R11 merge | Larger; planner/scheduler surfaces | Per-item enactment — commissionable, but equally routable through the retirement/G6 path if the v2 planner is retired first (sequence-dependent on §9 D1) |
| I-6 | **S3 bridge-half verification** | Small: evidence the RuntimeStage-vs-ExecutableStage axes on L3 / bridge obligation are fully consumed by the WU-5/WU-6 bridge scope, or record the precise residue | Verification-only | Closes the one fork whose post-WU-7 disposition is not explicit in the records |

**Not implementation-stream:** R1/R3/R6/R7/R8/R10/T3-remainder enactments (→ §6), T7 compile-input repair (already routed ECOS-D), O6/R12 sutarti boundary work (executable but SC5/E9-constrained and lower priority — commissionable only with an explicit SC5-bounded scope), envelope-evidence surfacing (D3 → Future Enhancement Candidate, not required for C1–C5).

---

## 6. Retirement-Stream Candidates (E6/G6 — per-item disposition, not commissioned here)

Per AD-25 these are **Disposition Candidates, not Commissioned Work**. Catalogued per-item so that nothing is silently absorbed; each requires its own G6 authority disposition.

| Cluster | Items | Notes / gates |
|---|---|---|
| Runtime v2 spine | `runtime_loop_v2` family ×8 modules | Dormant since WU-3B; no production callers (WU-3A) |
| Sealing | `sealing_v2` (cross-tier; x27 distributed suites touch it) | Cross-tier — disposition must assess x27 coupling before any act |
| Distributed hooks | `distributed_hooks_v2` | SC5-adjacent; E9 substrate boundary |
| pipeline_v2 remnants | Broken compile entry `compile_scena_ir_v2`; `_fallback_*` family; CLI `debug_plan` views | Q2/Q4 evidence: debug_plan = diagnostic/migration tooling, dormant; fallbacks = partial/abandoned scaffolding |
| Digest/consolidation residue | D1-extension `_canonical_error` instances: `tool_invoker` ×19 sites, `provider_adapter`, `predicate_evaluator`, `runtime_loop_observability`, `run_chord:282` | Assimilation completed conceptually (error-family registry unified, WU-3D); instances remain |
| Suites | b12/b13 duplicate suites | Consolidation per WU-3D test rules |
| Exports | `runtime/__init__.py` v2 import lines | **x140/x141-gated** — export-surface changes require evidence-first Zone C handling |
| Executor surfaces | Transport-spec lowering surface (D1); executor DAG surface; `_build_execution_graph` shim (zero test hits) | D1/D6 rulings recorded them as candidates; no retirement commissioned |
| Dormant routing/provider paths | Routing constructs and provider paths identified dormant by WU-3C/§5 evidence | Per-item |
| DIS-C enactments | R1 retire `scena/compiled.ExecutionPlan`; R3 retire `ExecutionPlan` name collision (→ `RouteExecutionPlan`/`RoutePlan`); R6 formal `never`-edge retirement (semantics landed WU-6, enactment not executed per AD-3); R7/R8 enactment residue; R10 rt/mcp consolidation residue; R11/O2 planner/scheduler merge | Per-item G6 dispositions; **no omnibus enactment authority** (AD-3/AD-15); R11 sequencing interacts with §9 D1 (if the v2 planner retires, R11 collapses to a record) |

**Sequencing interaction:** if authority takes §9 D1 Option (i) (retire first), the retirement stream discharges A1-remainder and X1-residual obligations and collapses R11; the implementation stream then shrinks to I-1/I-2/I-3 + I-4. If authority takes Option (ii) (implement v2-side first), the retirement stream waits and WU-8/9 grow v2-side implementation items. Option (iii) hybrid — retire what is dead, retain only a module with a evidenced retention case — currently has **no evidenced candidate** for retention (nothing in the executed path depends on the v2 family).

---

## 7. Forward-Concern Mapping (unchanged)

| Item | Route | Change |
|---|---|---|
| E1 S7 stale fabricated-surface pin | ECOS-D (CLI Mode B family) | Unchanged — Known-Red Test Debt |
| E2 x4914 timeout | Verification-suite owner | Unchanged — environment-sensitive, did not reproduce in WU-6/WU-7 runs |
| E3 XM8 re-freeze | Programme-close | Unchanged — trajectory 6 → 33 → 44 → 54 → 55 consistent with authorised convergence; provider_adapter.py entry extends recorded reconciliation scope (AD-22) |
| E4 ADR index maintenance | Governance/records maintenance | Unchanged — now includes the filed `0078-effective-ir-v2.md` instance within the existing 0072–0089 family gap (V2); approval-gated protected area |
| E5 ADR-0074 status housekeeping | Governance/records maintenance | Unchanged — operative ruling recorded; status-line amendment pending via normal governance path |
| E6 retirement stream candidates | Authority, per item (G6) | Unchanged in routing; catalogued per-item in §6 above |
| E7 X.11 blueprint correction | Authority, approval-gated | Unchanged |
| E8 naming normalisation of v2-named surfaces | Authority (may combine with E6 acts) | Unchanged |
| E9 (substrate/HITL-4 boundary) | Per §E record | Unchanged — binds O6/R12 sequencing |
| E10 ADR-DRAFT-PIPELINE-CANONICALISATION-CONVERGENCE filing | Authority (ADR-0094 precedent) | Unchanged — note this is the WU-3C draft ADR, distinct from ADR-0078 (which is now filed and ratified) |
| FEA set (A7/A8/A9, X3, S9-cognition half, X2-code half, O7) | Future authority events | Unchanged |
| SUB set (S2→E7, S10) | Approval-gated | Unchanged |

No re-routes are proposed. Nothing in §3/§5/§6 may be absorbed into WU scope where it belongs to a §E row (AD-25).

---

## 8. Proposed WU-8/WU-9 Sequencing Options

**Proposals only — commissioning is authority's act.**

### Option 1 — Contract completion first (recommended)

| Stage | Scope |
|---|---|
| **WU-8** (bounded) | I-1 X4 merger defect remediation · I-2 C3 merge-evidence preservation into L2 · I-3 fabricated-default hashed projection records · I-6 S3 bridge-half verification (evidence-only companion) |
| **WU-9** | I-4 orchestration family (O1/O4/O5/S4/A6) — with O5 CDC enforcement as the determinism-sensitive core |
| **Throughout** | Retirement stream stays separate (E6/G6 per-item); DIS-C enactments commissioned individually if at all |

Rationale: WU-8 becomes the smallest, defect-anchored, evidence-producing unit. It discharges the **last executed-side ADR-0078 obligations** (C3 evidence; C1 executed-side evidence), which strengthens the clause-3 posture **before** the retirement decision is taken — whichever way D1 goes. Blast radius is narrow (one lowering module + additive L2 evidence + pinned envelope surfaces with expected E3 drift). It also avoids the failure mode of leaving a ratified known-defect unremediated while the programme broadens scope.

Risk notes: I-3 touches pinned envelope surfaces (E3 drift grows, expected); I-2 must pass a golden-impact assessment before landing; both fit the existing gates.

### Option 2 — Family completion first

| Stage | Scope |
|---|---|
| **WU-8** | I-4 orchestration family (O-cluster) |
| **WU-9** | I-1/I-2/I-3 contract completion + I-6 |

Rationale: clears the survey's largest remaining named family first and keeps WU-8's scope on a single subsystem (orchestration). Cost: the only confirmed defect and the unevidenced C1/C3 obligations stay open longer; the ADR-0078 evidence ledger stays incomplete across two more WUs; and the D1 retirement decision is taken against a weaker evidence posture.

### Option 3 — Retirement-first (D1-coupled)

Not a WU sequence but a stream order: authority takes §9 D1 Option (i) and runs E6/G6 dispositions (starting with the unambiguous clusters: b12/b13 suites, `compile_scena_ir_v2` entry, `_fallback_*`, `_build_execution_graph`) before or alongside WU-8. Interacts with I-5 (R11 collapses) and shrinks the gated residue. Requires per-item dispositions and therefore more authority acts; ECOS-A WU capacity is not consumed.

---

## 9. Open Authority Decisions

| # | Decision | Options | Plan position |
|---|---|---|---|
| **D1** | **ADR-0078 C1–C4 evidence vs retirement sequencing** (the gating tension, §4) | (i) Retire the v2 family first — v2-side C1/C2 obligations discharged by removal; (ii) implement v2-side C1/C2 first — obligations discharged by evidence; (iii) hybrid — retire dead surfaces, retain only evidenced-case modules (no evidenced candidate currently exists) | **Not resolved here.** Surfaces the interaction with R11/O2 and the A1-remainder/X1-residual obligation set. Note the register's X1 row already records: v2 types dormant, E6 candidates, nothing in the executed path depends on them |
| **D2** | WU-8 composition | Option 1 (contract completion) vs Option 2 (orchestration family) vs Option 3 (retirement-first ordering) | Recommendation recorded: Option 1 |
| **D3** | DIS-C enactment pace | Commission R1/R3/R6 (and others) as per-item enactments inside WU-8/9, or route through E6/G6 dispositions | Plan leans per-item E6/G6 (AD-3/AD-15: no omnibus authority); bundling into WU-8 would need explicit per-item commissioning language |
| **D4** | O6/R12 sutarti boundary work | Commission now (SC5-bounded scope) or defer behind E9 | Deferred priority per register note; requires explicit SC5-bounded scope if commissioned |
| **D5** | Envelope-evidence surfacing (D3 ruling) | Future Enhancement Candidate — WU-8+ candidate or independent bounded item | Stays uncommissioned; not required for C1–C5 |
| **D6** | T2 classifier further propagation (AD-21) | Only on specific consumer value / authority need / contract requirement | Stays uncommissioned; Future Enhancement Candidate |

---

## 10. Standing Gates Restated (binding on any commissioned successor WU)

From WU-4 spec §6 and the ratified baseline; unchanged:

1. **Suite-green clause** — full suite green except the documented known-red baseline (xm8 lockdown; CLI Mode B S7 pin; environment-sensitive m5s4a/x4914 timeouts). Run with `--only-failures` output to avoid result-file bloat.
2. **Golden-pinned surfaces** — untouched except with structural proof (leaf-path diffs, sanctioned-only deltas); pins regenerated only with evidence of conformant change.
3. **x140/x141 export gates** — no export-surface change without evidence-first handling.
4. **SC1–SC8 stop conditions + R0–R2 rollback discipline** (WU-3D appendix) — uncertainty ⇒ stop → record → escalate. SC5 (distributed substrate) binds any O6/R12-adjacent work.
5. **C1–C5 binding** on all implementation WUs (filed ADR-0078).
6. **No new entry points, no compatibility layers, no dual authorities** — assimilation, not adaptation (AO-2/AO-3/AO-5; post-WU-6/WU-7 architecture is the active reference baseline, AD-23).
7. **E-series non-absorption** — retirement stream, forward concerns, and XM8 remain outside WU scope without recorded re-route (AD-25).
8. **Pinned-file drift protocol** — expected E3 drift is recorded, never refrozen at tranche level; verify pin status via `tests/mvp/test_xm8_lockdown.py -v`, not the manifest walk.

---

## Closing Position

The fork register is materially spent: of 40 forks, the executed-path obligations have landed (WU-5/WU-6/WU-7), the governance-level closures hold (A1, X1, ADR-0078 ratified conditioned), and what remains is one confirmed defect, two unevidenced executed-side obligations, one family (orchestration), a decision-gated v2-side residue, and a large but well-separated retirement stream. ECOS-A's remaining risk is **sequencing**, not ambiguity — and the sequencing turns on the single D1 decision recorded above.

*Prepared as the AD-24 planning checkpoint. No commissioning, implementation, retirement, or record-mutation acts are taken by this document.*