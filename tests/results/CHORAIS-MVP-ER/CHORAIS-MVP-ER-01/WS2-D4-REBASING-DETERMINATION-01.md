# WS2-D4 — WS-2 Rebasing Determination

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS2-SCOPE-REBASE-AND-TOOL-PLACEMENT-ASSESSMENT-01
**Executor:** Zed (FM-M7 Fugue-Fast) · **Assessment HEAD:** `e3feade3` · **Date:** 2026-12-22

## 1. Rebased WS-2 purpose

**WS-2 is Cognitive Orchestration Realisation** — the original assessment §0/§D3/§D4 scope, re-rooted against the current tree. The competing "Plugin and Tool Execution Realisation" remit (WS3-C residual/triage instruments) is explicitly retired as a WS-2 remit (D3 §4.2). WS-2's subject is the **Chorais managed-path orchestration stack** (`scena_executor` / `cluster_executor` / `assembly_executor`) and the residual canonical-path semantic gaps, not the tool/provider layer.

The working hypothesis posed by the commission is **confirmed by evidence**: retain WS-2 as cognitive-orchestration realisation; route plugin/tool execution to post-WS-3 triage and the recorded ECOS-J/RC destinations.

## 2. Explicit inclusions (candidate WS-2 scope)

| ID | Inclusion | Basis |
|---|---|---|
| INC-1 | **Cognition preservation on the managed path** — eliminate the four `cognition={}` loss points (`cluster_executor.py:159`, `assembly_executor.py:463`, `:486`, `scena_executor.py:776-796`) so declared cognition/config on persona and cluster references reaches managed-path execution | D1 F1–F4, all STILL LIVE; F4 consequence reproduced (D2 §1.4) |
| INC-2 | **Scena cluster-stage executability** — the scena `cluster` stage route is unexecutable in production (`ClusterRoutingError` reproduced); either make the route resolve declared cluster members (via the cluster declaration, as the canonical carriage does) or fail with an explicit, documented unsupported-stage error rather than a misleading routing error | D2 §1.4 |
| INC-3 | **Strategy/weight evidence on the managed path** — carry declared strategy/weights into arbitration metadata (honest recording; no new consensus machinery; WS6-C M6 canonical agreement remains the governed mechanism where authored) | D1 F6; O-R10; pause #5 binding |
| INC-4 | **Bounded fan-out + deterministic post-join merge on the managed path** — bounded parallel dispatch through the existing WS-4 `ParallelCoordinator` (already accepted machinery) with deterministic sorted-order join, replacing the sequential for-loop; deadline/cancellation semantics inherited unchanged from ParallelCoordinator | D1 F8/F9; no second coordinator |
| INC-5 | **Optional (explicitly gated): cluster communication** — deferred entirely behind CLE AR-02/AR-03; NO CLE `callback`/`event`/`signal`/`hook` grammar or execution semantics may be introduced. Included in scope only as a recorded deferral destination | CLE OPEN / DESIGNED / RATIFIED / NOT STARTED; AR-02 ratified (callbacks respond to internal execution conditions); AR-03 ratified (causal ordering, not deterministic delivery) |

## 3. Explicit exclusions

| ID | Exclusion | Reason |
|---|---|---|
| EXC-1 | Plugin identity collision, admission-refusal carriage, fail-closed gate changes | RC-I11-1 / RC-P4-1 / ADR-0151 destinations (D3) |
| EXC-2 | Persona+tool co-execution composition | RC-WS5A-TOOL-BINDING-01; frozen XM8-pinned provider/tool surfaces; destination-establishing Authority act |
| EXC-3 | Provider/tool stage dispatch, retries, fallbacks, provenance | Accepted WS-4/WS-5/WS-7 contracts |
| EXC-4 | Consensus engine, voting, evidence synthesis, blocking veto | Pause #5; O-R10; WS6-C/D accepted distinctions |
| EXC-5 | Canonical-path identity carriage changes | Already correct (`__authored_persona__`/`__authored_cluster__` deep-copied cognition) |
| EXC-6 | CLE grammar/semantics (callback/event/signal/hook) | CLE NOT STARTED; AR-02/AR-03 govern future design |
| EXC-7 | Grammar, parser, NATOS, blueprint, certified-surface changes without separate authority | Standing restrictions |
| EXC-8 | The WS3-C "tool execution failures → WS-2" triage pointer | Retired as a WS-2 pointer (D3 §4.2) |

## 4. Inherited contracts WS-2 must preserve

- **WS-7**: canonical error identity, typed errors, accepted-output attribution, zero-call recorded replay. Managed-path changes must not weaken WS-7 surfaces touched by managed execution.
- **WS6-C/D**: cluster identity, output, decision/quorum/arbitration distinctions; arbitration honestly recorded as deterministic selection, NOT consensus (O-R10).
- **WS5-A/WS6-A**: the canonical dispatch boundaries remain the accepted single-dispatch path; managed-path work must not fork a second persona/cluster engine (no second evaluator/resolver/scheduler rule).
- **XM8/pins**: all frozen surfaces unchanged without separate re-freeze authority; parser pins `8602cb31`/`ab94d675`/`f1bf628f`; reserved-word pin 118.
- **Pause #12** and all thirteen standing pauses.
- **CLE**: OPEN / DESIGNED / RATIFIED / NOT STARTED; no slice activation through WS-2.

## 5. Dependency graph

```
WS-2 implementation slice
  ├─ requires: separate implementation commission (Authority)  [GATE]
  ├─ requires: post-WS-LE sequencing preference (WS-LE preservation/closure first)  [Authority sequencing]
  ├─ consumes (unchanged): WS-4 ParallelCoordinator, WS-7 canonical_error, WS5-A/WS6-A boundaries
  ├─ must not touch: RC-I11-1/RC-P4-1/RC-WS5A-TOOL-BINDING-01 domains, CLE grammar
  └─ optional INC-5: deferred to CLE AR-02/AR-03 (no activation)
```

No hard technical prerequisite blocks the INC-1..INC-4 slice (consistent with Commission-02's WS-2 readiness finding). The blocking items are governance gates: implementation commission, sequencing, resources.

## 6. Risks

| Risk | Mitigation |
|---|---|
| Managed-path changes regress WS7-M golden/scena populations | Independent golden/dark/integration acceptance population for every slice (D5) |
| Parallelising managed fan-out changes output ordering evidence | Deterministic sorted-order post-join merge; recorded-replay determinism preserved; regression includes replay determinism checks |
| "Fix" blurs managed vs canonical stacks (accidental unification or second engine) | INC slices limited to the managed stack; no new runtime module; boundaries documented per slice |
| Cognition-carriage change alters accepted arbitration evidence shape | Additive metadata only; existing keys preserved verbatim (WS6-B additive-only precedent) |
| Scope creep into tool/provider layer | EXC list binding; placement matrix (D3) recorded as the routing authority |

— WS2-D4 END —
