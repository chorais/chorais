# WU-3B — Canonicality Reconciliation & Authority Assessment

| Field | Value |
|---|---|
| Programme | ECOS-ecosystem-expansion |
| Tranche | ECOS-A — Stage & Action Semantics Unification |
| DECOR Anchor | DECOR-ECOS.1 |
| Work Unit | WU-3B — Canonicality Reconciliation & Authority Assessment |
| Classification | Authority-Preparation Investigation — READ-ONLY. No code changes, no ADR changes, no specification changes, no authority decisions, no design. |
| Date | 2026-10-15 |
| Position | WU-1 Semantic Survey ✓ · WU-3A Pipeline Authority Assessment ✓ · **WU-3B Canonicality Reconciliation ← current** · Authority rulings G1–G6 (recorded, not re-litigated here) · WU-2 Semantic Contract Draft · WU-3 ADR-0078 Ratification Package |
| Purpose | Establish the governance history behind the v1/v2 fork: how canonicality became disputed, whether any authority act granted / activated / superseded it, and whether the repository reflects intentional divergence or incomplete convergence. Findings only — the dispute itself is not resolved here. |

**Mandated scope:** answer C1–C5 and Q1–Q7 from recorded evidence; satisfy AC1–AC8. Every claim carries a locator (path:line, commit hash, or named record). No recommendations are made anywhere in this document; option spaces are enumerated, never ranked.

---

## 1. Executive Summary

The v1/v2 canonicality question has a documentary answer, and it is older and narrower than the current dispute suggests.

**Runtime Loop v2 canonicality was granted exactly once** — on 2026-05-31, by ADR-0074, in the status `Proposed (Path B B1.1 Design)`, under Path B Governance Charter authority (Governance Maintainer + Runtime Maintainer), and **scoped to Path B lane B1 only** (`docs/adr/0074-runtime-loop-v2.md:5,25`). The parallel lane-B2 design baselines (ADR-0076/0077/0078, all `Proposed`) made the same lane-scoped claim for their own lanes. **No act ever granted v2 canonicality over the executed path or the repository as a whole.** The one Accepted v2 ADR — ADR-0075 (error propagation & recovery) — is likewise lane-scoped to B1.

**Canonicality was never activated.** No cutover record, wiring tranche, or executed-path amendment exists anywhere in the record. The executed spine remained v1 end-to-end (WU-3A §5); the executed-path records — the X.11 Runtime Wiring Blueprint (2026-05-30, one day *before* ADR-0074) and ADR-0088's V1 integration plan (2026-08-19, zero v2 mentions) — both proceeded on v1 without ever mentioning v2. Batch M (2026-09-28) later ratified the split explicitly: the v1 runtime plan family is Canonical / Active·RT; the pipeline_v2 family is **"Shadow, Broken, Non-authoritative"** (AF-7) with disposition deferred; the RuntimeLoopV2 family is Test-only; and canonicality reassignments were expressly prohibited ("No canonicality reassignments are authorised", Batch-M session log §14.4).

**Canonicality was never singularly superseded either.** The lane-scoped grant has never been revoked, rejected, or replaced. What happened is layering: different authority acts addressed different *senses* of the word "canonical" — lane design baseline (Path B, 2026-05-31), semantic-model authority (M.2.0 AF-1/AF-7, 2026-09-28), and execution-contract anchor (ECOS G1 + ADR-0094, 2026-10-15) — without any act reconciling them into one system-wide posture. The S2 "conflict" between ADR-0074 and the X.11 blueprint dissolves under this reading: both records are internally consistent; the contradiction exists only when a lane-scoped Proposed ADR is read as system-wide.

**Integration was planned but never scheduled.** Path B produced complete v2 designs and working modules in a single-day burst (2026-05-31) — but its own tranche list (B1.1→B2.4) contains no integration or migration tranche, ADR-0078's implementation follow-on explicitly names runtime integration as *future* work, and Path B's own deactivation criterion was "runtime/compiler semantics reach v1.0 stability", not v2 adoption. The result: v2 modules exist, are unit-tested, are maintained (through 2026-09/10), and are consumed by nothing on the executed path except tooling — with one handoff-surface reuse (2026-10-06) that is scoped reuse, not cutover.

**AC summary:**

| AC | Answer (one line) |
|---|---|
| AC1 | Path B charter authority (Governance Maintainer + Runtime Maintainer) via ADR-0074, 2026-05-31 — lane-scoped, `Proposed`. |
| AC2 | Yes — lane scope + Proposed status + design-first conditions + explicit future-work deferrals. |
| AC3 | No — no cutover/activation record exists; every executed-path record is v1. |
| AC4 | No single supersession — layered re-scopings by acts addressing different senses of "canonical"; lane grant never revoked. |
| AC5 | Evidence supports replace/evolution intent (Path B = "semantic evolution path"), never scheduled, never executed, never abandoned. Coexistence and experiment framings are absent from the record. |
| AC6 | Incomplete migration planning + official parking: designs and modules without an integration tranche, executed-path records proceeding on v1, freeze surfaces accumulating on v1, Batch M ratifying the split with disposition deferred. |
| AC7 | Yes — X.11 (2026-05-30) predates Path B and documents the beta's v1 wiring; ADR-0074 (2026-05-31) is lane-scoped Proposed. Both internally consistent; no act reconciled them. |
| AC8 | Yes — Q1–Q7 each carry cited evidence and a disposition-ready statement (§9); the six-path option space is enumerated (§9 Q6). |

---

## 2. Canonicality Timeline

Every recorded act that changed (or bore on) the canonicality posture of the v2 family, in order. "Act" is used descriptively — what the record did — not as a ruling.

| # | Date | Record / act | Effect on v2 canonicality posture | Locator |
|---|---|---|---|---|
| 1 | 2026-05-30 | X.11 Runtime Wiring Blueprint authored | Documents the **v1** hot path (`runtime_loop.py`, `stage_executor.py`, `executable_plan.py`, `context_builder.py`, `execution/hub.py`) as the wiring of record. Zero mentions of Path B or any v2 surface. | `docs/architecture/x11-runtime-wiring-blueprint.md:14–21,32–35` |
| 2 | 2026-05-31 | X.11 committed in `01e6b231` "Initial Chorais Beta" (squashed import) | Executed-path record enters the repository. | commit `01e6b231` |
| 3 | 2026-05-31 | **ADR-0074** recorded — `Proposed (Path B B1.1 Design)` | **The canonicality grant**: "Adopt Runtime Loop v2 as the canonical runtime semantic model **for Path B lane B1**." Design-only; implementation deferred to later tranches "unless superseded by an approved ADR". | `0074:5,25,131–135` |
| 4 | 2026-05-31 | **ADR-0075** recorded — `Accepted (Path B B1.3 design implemented by B1.3.1)` | Lane B1 error/recovery semantics declared "canonical B1.3 semantic contract for Path B lane B1" — the **only Accepted v2 ADR**. | `0075:3–6,23` |
| 5 | 2026-05-31 | **ADR-0076 / 0077 / 0078** recorded — all `Proposed` | Lane B2 design baselines: "canonical Path B B2.1 semantic design baseline" / "canonical B2.2 design baseline" / "canonical B2.3 design baseline". Design-baseline language, not cutover. | `0076:5`; `0077:5`; `0078:5,22` |
| 6 | 2026-05-31 | Path B code burst | pipeline_v2 created (`bf7d4ffa`; refactors `4f586f5a`/`f67534ed`); `runtime_loop_v2.py` created (`053f10e1` "feat(runtime): introduce Runtime Loop v2…"). B1.2/B1.3 and B2.4 implementation notes appended to the ADRs. | commits; `0074:137–200`; `0078` B2.4 records |
| 7 | 2026-06-01 | Path B Governance Charter effective | Establishes the authority behind rows 3–5: approved by "Governance Maintainer + Runtime Maintainer"; "Path B is the **only** path permitted to modify execution semantics". | `docs/governance/path-b-governance-charter.md:5,28` |
| 8 | 2026-05-31/06-01 | Path B overview recorded | "Release v1.0 Path B is the **semantic evolution path** for Chorais"; outputs = v2 specs; tranche list B1.1→B2.4 contains **no integration/migration tranche**; "Path B deactivates when: runtime/compiler semantics reach v1.0 stability; Path C is activated". | `docs/design/tranches/release-v1.0-path-b-overview.md:17,645,687–693` |
| 9 | 2026-08-19 | **ADR-0088** "Integration Completion Plan (V1)" recorded (`Proposed`) | Four-phase plan wiring v1 subsystems for the CEIT-2.8.7 V1 RC. **Zero v2 mentions.** Executed-path integration proceeds entirely on v1. | `docs/adr/0088-integration-completion-plan.md` |
| 10 | 2026-08-27 / 09-16 | `433e8d62` / `3db5c361` | Maintenance touches to `runtime_loop_v2.py` (stress framework; pre-RC user testing). The v2 module is maintained but not integrated. | commits |
| 11 | 2026-09-22 | `7be15129` "Add runtime pipeline and CLI integration" | pipeline_v2 wired into **CLI display paths only** — the first (and only) executed-path-adjacent wiring; later shown broken. | commit `7be15129` |
| 12 | 2026-09-28 | **M.2.0 ratification overlay** | AF-1: `chord/ir/types.py` = primary source of IR truth, "not superseded by pipeline_v2". **AF-7: pipeline_v2 = "Shadow, Broken, Non-authoritative"; ADR-0078 remains proposed; future disposition open.** | `docs/design/ir/canonicality-matrix.md:14–36` (§0) |
| 13 | 2026-09-28 | R-A ruling + governance reminder | Option (c) approved (defer wiring decision, unmask silent failures); "full V2 repair, full V2 retirement, ADR-0078 ratification" explicitly NOT authorised; "No canonicality reassignments are authorised." | Batch-M session log `:1780–1784`, `:1834–1837` |
| 14 | 2026-09-28 | M.2.1 executed | v1 plan family ratified Canonical / Active·RT (matrix §5); RuntimeLoopV2 family Test-only; `_fallback_*` helpers orphaned ("retirement not authorised under R-A"); defer list: "RuntimeLoopV2Request/Result typing — Test-only; revisit when the loop contract is ratified." | matrix §3, §5; session log `:1963–1967`; `state-of-the-union.md:321` |
| 15 | 2026-10-06 | `f57c8ed3` | Batch M persona materialisation + round-trip handoffs consume pipeline_v2 **handoff surfaces** — scoped reuse, not cutover. | commit `f57c8ed3` |
| 16 | 2026-10-15 | ECOS-A WU-1 + rulings G1/G2 | S2 conflict surfaced. G1: "ADR-0074 is authoritative. Runtime Loop v2 is the canonical execution spine" — as **execution-contract anchor** (design authority); blueprint correction approval-gated. G2: pipeline_v2 non-authoritative until ADR-0078 ratifies; `chord/ir/types.py` remains semantic authority. | ECOS-A session log §6 |
| 17 | 2026-10-15 | **ADR-0094** filed — `Accepted (ECOS-A WU-2)` — approved as submission candidate | Execution spine = RuntimeLoopV2 per ADR-0074 + G1; alternatives rejected include "v1 as the spine (X.11 blueprint reading)" and "pipeline_v2 types as the semantic model… **v2 convergence is a precondition, not a starting point**". Preconditions left open: ADR-0078 ratification + X.11 blueprint correction. | `docs/adr/0094-*.md`; WU-2 |
| 18 | 2026-10-15 | WU-3 package + WU-3A | ADR-0078 found conditionally ratifiable (iff C1–C5 bound); WU-3A establishes executed spine = v1 end-to-end. This document completes the governance-history layer. | `WU3-ADR-0078-RATIFICATION-PACKAGE.md`; `WU3A-PIPELINE-AUTHORITY-ASSESSMENT.md` |

---

## 3. Authority Timeline

Who held authority over execution semantics at each stage, and which acts are relevant to the canonicality question. This establishes *which body could have* granted, activated, or superseded v2 canonicality — and that no such act beyond the lane grant is recorded.

| Phase | Window | Authority holder | Canonicality-relevant acts |
|---|---|---|---|
| Path A / beta construction | ≤ 2026-05-30 | Beta build authority (X-lane) | X.11 blueprint authored 2026-05-30 documenting the v1 hot path as the wiring of record (`x11:14–21,32–35`). Committed 2026-05-31 in the squashed beta import `01e6b231`. |
| Path B | 2026-05-31 → deactivation | Path B Governance Charter authority — "Governance Maintainer + Runtime Maintainer" (`charter:5`) | ADR-0074/0075/0076/0077/0078 recorded in one day; charter effective 2026-06-01: "Path B is the **only** path permitted to modify execution semantics" (`charter:28`); Path A consumed, not modifiable except via reopen protocol (`charter:30`). Design-first governance: SIDAS-B audits, "require ADR updates for any invariant relaxation" (`0074:81`), "enforce contract-gate tests before implementation tranches" (`0074:82`). |
| V1 RC consolidation | 2026-08-19 → RC | "Chorais Runtime Architecture Group" (ADR-0088 author) | ADR-0088 plans the V1 RC integration entirely on v1; zero v2 mentions. |
| HITL-3 Batch M | 2026-09-25 → 09-28 | Batch M authority (Tech Lead) | M.2.0 ratification overlay (AF-1…AF-7, M-S9); R-A…R-H rulings; M-S8/M-S9/C-Q6 standing; "No canonicality reassignments are authorised" (`session log:1834–1837`). |
| ECOS programme | 2026-10-15 → | ECOS authority (figurativelycthulhu, Tech Lead) | G1–G6 rulings; W-1…W-4 (implementation hold EXTENDED; governance prep PERMITTED); ADR-0094 filed; WU-3 disposition pending. |

**Authority-gap observations (descriptive, not rulings):**

- The only body ever to grant v2 canonicality was Path B charter authority, and it granted it **lane-scoped, conditionally, and in Proposed status** (§5).
- No later authority body — ADR-0088's group, Batch M, or ECOS — ever *extended* the lane grant to the executed path, nor *revoked* it at lane scope, nor *corrected* X.11. Each simply proceeded within its own frame: RC wiring on v1 (0088), classification with disposition deferred (Batch M), contract-anchor design authority (ECOS G1).
- ADR-0094's open preconditions (ADR-0078 ratification; X.11 blueprint correction) are the first recorded acknowledgment that the executed-path records themselves need reconciliation — but no such correction has been enacted (and none is authorised under the current hold).

---

## 4. ADR Reconciliation

Every ADR and architectural record that makes or bears on a canonicality claim, reconciled. The pattern is visible in the status column: the v2 family is lane-scoped and (except 0075) unratified, while every executed-path record is silent on v2 entirely.

| Record | Status (verbatim) | Date | Canonicality claim (verbatim where quoted) | Relation to executed path | Locator |
|---|---|---|---|---|---|
| ADR-0074 Runtime Loop v2 | `Proposed (Path B B1.1 Design)` | 2026-05-31 | "Adopt Runtime Loop v2 as the canonical runtime semantic model **for Path B lane B1**" | Design-only. "Implementation is deferred to subsequent Path B tranches (for example B1.2 and B1.3), which must preserve B1.1 invariants unless superseded by an approved ADR." Out of scope: implementation changes, Path A surface modifications, Path C. | `0074:5,25,52–58,131–135` |
| ADR-0075 Error Propagation & Recovery v2 | `Accepted (Path B B1.3 design implemented by B1.3.1)` | 2026-05-31 | "canonical B1.3 semantic contract for Path B lane B1" | Lane-scoped; the only Accepted v2 ADR. Its fallback/retry/compensating semantics were never executed (see Q4). | `0075:3–6,23` |
| ADR-0076 Scena Semantics v2 | `Proposed (Path B B2.1 Design)` | 2026-05-31 | "canonical Path B B2.1 semantic design baseline" | Design baseline for lane B2. | `0076:5` |
| ADR-0077 IR v2 Semantic Contract | `Proposed (Path B B2.2 Design)` | 2026-05-31 | "canonical B2.2 design baseline" | Design baseline; source of "compile-time capability/provider binding" framing (see Q1). | `0077:5` |
| ADR-0078 EffectiveIR v2 | `Proposed (Path B B2.3 Design)` | 2026-05-31 | "canonical B2.3 design baseline"; "ADR-0078 is design-only and within Path B authority" | Implementation follow-on: "deferred to subsequent B2 tranches, including EffectiveIR enforcement and **downstream projection/runtime integration work**" — integration named as future work. B2.4/B2.4.1 records appended are compiler-only. | `0078:5,22,87,114–118` |
| X.11 Runtime Wiring Blueprint | blueprint (not an ADR) | 2026-05-30 | Documents the v1 hot path and dataflow as the wiring of record | **The executed-path record.** Zero mentions of Path B or any v2 surface. Never amended. Committed in the beta squash `01e6b231`. | `x11:14–21,32–35`; commit `01e6b231` |
| ADR-0088 Integration Completion Plan (V1) | `Proposed` | 2026-08-19 | Four-phase V1 wiring for CEIT-2.8.7 RC (performance→routing, chaos→observability, schema→fastlane, certification→distributed substrate, provenance, distributed consistency, governance, Presence UI) | Executed-path integration record, entirely v1. **Zero v2 mentions.** | `0088` |
| ADR-0090…0093 (HITL-3 family) | various | 2026-09 | NATOS envelope transport family. ADR-0093's "V2" references are transport-layer (NATOS), not the runtime fork. | Never addresses the runtime fork. Precedent of note: ADR-0093 R1 — "**extend V1, never V2, no V3**" for NATOS (a later authority consolidating v2-named surfaces in a different subsystem). | `docs/adr/0090–0093` |
| ADR-0094 Execution Spine | `Accepted (ECOS-A WU-2)` — approved as submission candidate | 2026-10-15 | Spine = RuntimeLoopV2 **per ADR-0074 + G1** ("where an ADR and an architecture blueprint disagree, the ADR wins"). Alternatives rejected include "v1 as the spine (X.11 blueprint reading)" and "pipeline_v2 types as the semantic model… v2 convergence is a precondition, not a starting point". | Design authority over the contract anchor. Preconditions recorded as open: ADR-0078 ratification; X.11 blueprint correction. | `docs/adr/0094-*.md` |
| ADR README index | — | current | "Important Documents" lists 0070, 0071, then 0090, 0094 | **ADR-0072–0089 — the entire v2 ADR family plus the debugger/tooling family — are absent from the index.** The record set from which lane canonicality claims derive is not surfaced in the ADR index. | `docs/adr/README.md` |

---

## 5. Canonicality Assessment

### C1 — Was canonicality formally granted?

**Verdict: YES — but lane-scoped and status-limited. Never system-wide; never executed-path.**

| Attribute | Finding | Evidence |
|---|---|---|
| Authority source | Path B Governance Charter authority — "Governance Maintainer + Runtime Maintainer" | `path-b-governance-charter.md:5`; charter effective 2026-06-01 |
| Authority mechanism | ADR recorded within Path B lane governance (design-first regime) | `0074` whole; `charter:28` |
| Authority date | 2026-05-31 | `0074:6` |
| Authority scope | **"for Path B lane B1"** — lane-scoped. The B2 family (0076/0077/0078) claims "design baseline" status for lane B2, not system canonicality. | `0074:25`; `0076:5`; `0077:5`; `0078:22` |
| Authority conditions | Proposed status (4 of 5 ADRs); supersession clause; condition catalogue under C2 below | `0074:5,135` |
| Execution-canonicality grant | **None found.** No record grants v2 authority over the executed path, over `chord/ir/types.py`, or over the repository as a whole. AF-1 (2026-09-28) affirmatively assigns IR truth to `chord/ir/types.py` "not superseded by pipeline_v2". | matrix §0 (`:20–22`); absence across §2–§5 of this document |
| Later re-designation | ECOS G1 (2026-10-15) designates ADR-0074 authoritative as the **execution-contract anchor** — design authority for contract work — not an execution cutover; ADR-0094 encodes the same posture and leaves convergence as an open precondition. | ECOS-A session log §6 (G1); `0094` |

### C2 — Was canonicality conditional?

**Verdict: YES — conditional/future authority within a lane; never elevated beyond lane scope; not merely aspirational (implementation happened and was recorded).**

Recorded conditions and limiters:

1. **Lane scope.** Every v2 canonicality claim is qualified "for Path B lane B1" / "B2.x design baseline" (`0074:25`; `0076:5`; `0077:5`; `0078:22`).
2. **Status.** Four of the five v2 ADRs remain `Proposed` more than four months after recording (`0074:5`; `0076:5`; `0077:5`; `0078:5`). Only ADR-0075 is Accepted, and it is lane-scoped (`0075:3–6`).
3. **Design-first governance.** The Path B regime required contract-gate tests before implementation tranches and ADR updates for any invariant relaxation (`0074:81–82`) — authority was conditioned on the design regime holding.
4. **Supersession clause.** B1.1 invariants bind implementation tranches "unless superseded by an approved ADR" (`0074:135`) — canonicality was drafted as revisable, not self-executing.
5. **Integration explicitly future.** ADR-0078's implementation follow-on defers "downstream projection/runtime integration work" to later tranches (`0078:114–118`); ADR-0074 defers implementation to B1.2/B1.3 (`0074:131–135`). Canonicality was conditioned on work that was never chartered (C5).
6. **Later conditioning by ECOS.** ADR-0094 records "v2 convergence is a precondition, not a starting point" (`0094`), and the WU-3 package finds ADR-0078 ratifiable only conditionally (iff C1–C5 bound). The current ECOS posture preserves conditionality rather than resolving it.
7. **Not aspirational-only.** Implementation did occur and was recorded: B1.2/B1.3 implementation notes in ADR-0074 (`:137–200`), B2.4/B2.4.1 records in ADR-0078, modules created and maintained (`bf7d4ffa`, `053f10e1`, touches through 2026-09/10). The conditionality was never "v2 may never be built" — it was "v2 authority awaits completed, ratified, integrated convergence that was never scheduled".

---

## 6. Activation Assessment

### C3 — Was canonicality activated?

**Verdict: NO.** No authority record indicates that the transition to v2 *occurred* — only that it *should* (or could, later, within a lane).

**Test applied:** an activation act would be one or more of (a) an executed-path record (blueprint/wiring ADR) naming v2 as the executing stack; (b) a cutover/migration record; (c) an integration tranche in any tranche map; (d) amendment of X.11; (e) executed-path freeze surfaces (xm8 pins, x140 API freeze, goldens) pinned to v2 surfaces. Each was checked; none exists.

| Candidate evidence | Classification | Why it is not activation |
|---|---|---|
| X.11 blueprint | Executed-path record — **v1** | Documents the v1 hot path (`x11:14–21,32–35`); zero v2 mentions; never amended. |
| ADR-0088 (2026-08-19) | Executed-path record — **v1** | The V1 RC integration plan, four phases, zero v2 mentions. |
| `7be15129` (2026-09-22) "Add runtime pipeline and CLI integration" | Activation-adjacent — **broken tooling wiring** | Wired pipeline_v2 into CLI display paths only; M.2.0 proved the wiring silently failed **every** `run()` via the blanket except (`chord_runner.py:120–132`; matrix §3 headline). Not a cutover; a display integration that masked failure. |
| `f57c8ed3` (2026-10-06) | Activation-adjacent — **scoped handoff reuse** | Batch M persona materialisation + round-trip handoffs consume pipeline_v2 handoff surfaces. Scoped reuse of specific surfaces, not cutover; no executed-path authority change recorded. |
| ECOS G1 (2026-10-15) | Activation-adjacent — **contract-anchor designation** | Designates ADR-0074 authoritative for *contract design* (WU-2 designs against it). No execution change; blueprint correction explicitly left approval-gated. |
| Batch M classifications (2026-09-28) | Anti-activation — **explicit v1 ratification** | Matrix §5 ratifies the v1 plan family (ExecutablePlan, StagePolicy, PredicateIR, ExecutableTransition, ProviderRef, ProviderBindingV1…) as Canonical / Active·RT and the RuntimeLoopV2 family as Test-only (`matrix:305,309`). "No canonicality reassignments are authorised" (`session log:1834–1837`). |
| xm8 manifest | Anti-activation — **freeze evidence** | Zero pipeline_v2 entries (`matrix:270`). Freeze surfaces accumulated on v1. |
| Tranche maps (Path B overview; ADR-0088; HITL-3; ECOS) | Anti-activation — **no wiring tranche ever chartered** | Path B list B1.1→B2.4 contains no integration/migration tranche (grep-verified); no later programme chartered one. |

**Executed-path corroboration:** WU-3A §5 traced the actual execution flow (`run_chord_source` → v1 runtime) across all callers and goldens: the executed spine is v1 end-to-end. The documented path (X.11), the canonical path (per Batch M classifications), and the executed path all agree on v1. The only divergence from v1 is the broken CLI tooling wiring and the scoped handoff reuse — neither a semantic cutover.

---

## 7. Supersession Assessment

### C4 — Was canonicality superseded?

**Verdict: layered, never singularly revoked.** No record reverses, weakens, replaces, or overrides the ADR-0074 lane grant. What the record shows is a stack of acts, each addressing a different *sense* of the word "canonical", that never reconciled.

**Chronology of layering:**

| Layer | Date | Act | Sense of "canonical" addressed | Effect on the lane grant |
|---|---|---|---|---|
| Grant | 2026-05-31 | ADR-0074 (+0075 Accepted; 0076/0077/0078 baselines) | Lane design baseline | Granted, lane-scoped, Proposed |
| Ignored | 2026-05-30 / 2026-08-19 | X.11; ADR-0088 | Executed-path wiring / integration | Not addressed at all — executed-path records proceed on v1 without mentioning v2 |
| Demoted (partial) | 2026-09-28 | M.2.0 AF-7 + R-A | Semantic-model authority | pipeline_v2 family: "Shadow, Broken, Non-authoritative"; disposition deferred; reassignments prohibited. ADR-0078 "remains proposed". The lane grant is not revoked — its subject matter is reclassified pending "future disposition" (`matrix:22`; `session log:1780–1784`) |
| Re-elevated (different sense) | 2026-10-15 | ECOS G1 + ADR-0094 | Execution-contract anchor (design authority) | ADR-0074 made authoritative *for contract design*; executed path unchanged; convergence recorded as precondition, not accomplished fact (`0094`) |

**The three senses of "canonical" in the record** — the reconciliation key:

1. **Lane design baseline** (Path B, 2026-05-31): "canonical semantic model *for lane B1*" — authority over design work inside a lane, conditional on the lane regime.
2. **Semantic-model authority** (Batch M, 2026-09-28): AF-1 assigns IR truth to `chord/ir/types.py`; AF-7 demotes the pipeline_v2 family. This is authority over *what the types mean*, independent of what executes.
3. **Execution-contract anchor** (ECOS, 2026-10-15): G1/ADR-0094 make RuntimeLoopV2 (per ADR-0074) the *anchor for contract drafting* — "where an ADR and an architecture blueprint disagree, the ADR wins" — while explicitly leaving execution, blueprint correction, and ADR-0078 ratification as open preconditions.

The S2 dispute (WU-1) arises from reading sense-1 language ("canonical runtime semantic model") as if it were sense-3 ("the executing spine"). No act in the record made that reading official — and no act contradicted it either. The record is layered, not contradictory, once the senses are separated.

**Consolidation precedent (chronologically relevant, different subsystem):** ADR-0093 R1 recorded "**extend V1, never V2, no V3**" for the NATOS envelope family — a later authority consolidating v2-named surfaces in the transport domain. It neither addresses nor governs the runtime fork, but it is the nearest recorded instance of ECOS-precursor authority resolving a v2-naming fork by consolidation.

---

## 8. Integration Assessment

### C5 — Was integration planned but never completed?

**Verdict: YES — designed → implemented → planned-but-never-scheduled → never integrated.**

**Trajectory (each step evidenced):**

| Stage | Status | Evidence |
|---|---|---|
| Designed | ✓ | B1.1 design document is the normative spec for ADR-0074 (`0074:38`); B2.1/B2.2/B2.3 design baselines (0076/0077/0078); B2.4 handoff envelopes explicitly built to connect compiler v2 to the runtime boundary |
| Implemented | ✓ (modules; unit-tested) | B1.2/B1.3 implementation notes recorded in ADR-0074 (`:137–200`); B2.4/B2.4.1 records in ADR-0078 (compiler-only); pipeline_v2 created `bf7d4ffa`; `runtime_loop_v2.py` created `053f10e1`; maintained through 2026-09/10 (`433e8d62`, `3db5c361`) |
| Planned for integration | **Named, never scheduled** | ADR-0078 follow-on names "downstream projection/runtime integration work" as future tranche work (`0078:114–118`) — but the Path B tranche list (B1.1→B2.4) **contains no integration/migration tranche** (grep-verified, `overview` tranche list); no later programme chartered one (ADR-0088 = V1 wiring; HITL-3 = governance; ECOS = expansion) |
| Integrated | ✗ | Executed spine v1 end-to-end (WU-3A §5); RuntimeLoopV2 consumed only by its unit test (WU-3A F3); pipeline_v2 consumed only by broken CLI tooling + scoped handoff reuse; xm8 zero pipeline_v2 pins (`matrix:270`) |

**Explicit blockers:** none recorded. No record states why integration never happened, and no record abandons it.

**Implicit blockers (evidence-supported, descriptive):**

1. **No integration tranche was ever chartered** — in Path B, or by any later programme. The single most decisive fact (§2 rows 8–9).
2. **Model-level input mismatch.** v2 lowering expects a scena dialect bearing `providers` (`lowering.py:104` per WU-3A empirical; `:121` as cited by the M.2.0 matrix — line drift post-M.2.1, same `_scena_surfaces` call site); `CanonicalScena` has no `providers` block (matrix §4). The v2 compiler could not consume the canonical model — integration was blocked at the type level, independent of will.
3. **Path B's own deactivation criterion was v1-based.** "Path B deactivates when: runtime/compiler semantics reach v1.0 stability" (`overview:687–693`) — the lane's success condition was stability of the executed (v1) semantics, not completion of v2 adoption.
4. **Freeze surfaces accumulated on v1.** xm8 pins, x140 API freeze, hub snapshot, guard tests, goldens — all v1-side (matrix §2–§5; WU-3A F6). Each day of v1 operation raised the re-baseline cost of integration.
5. **Later wiring attempts were tooling-scoped.** `7be15129` (CLI display) and `f57c8ed3` (handoff reuse) never touched the execution spine.

**Abandoned elements (locally, within the family):** empty `scena_merge.py` (0 bytes); dead V2 functions `compile_scena_ast_v2`, `lower_scena_ast_to_ir_v2`, `deterministic_error_vector`; dead `inheritance_sanity.py`; orphaned `_fallback_scena_envelope` / `_fallback_runtime_envelope` (Q4). Abandonment is local and partial — the family as a whole was maintained, not abandoned (WU-3A classification).

---

## 9. Seven Checkpoint Questions

Each question is answered with historical intent vs implementation reality, evidenced. Dispositions are readiness statements, not rulings.

### Q1 — Provider dialect question

**Historical intent:** provider material was consistently framed as **binding / routing / capability metadata** — deployment concern — never first-class invocation semantics:
- ADR-0074 separates "capability and provider routing semantics" with a route-plan freeze per run (`0074:16,31`).
- ADR-0077 frames "compile-time capability/provider binding" (`0077`, B2.2 design).
- `CapabilityMetadataV2` is classified "Provider-binding concept" (`matrix:255`).
- The canonical runtime treats `ProviderBindingV1` as "binding authority" (`matrix:311`).
- ECOS G3 (2026-10-15) is consistent: provider invocation = out-of-band binding material; "a provider is *where execution happens*, not *what semantic action occurs*".
- Batch M M.1 row-12 R-C hybrid ruling mapped provider kinds canonical / string-legacy-at-hydration, with "Future ownership: M.2 provider-surface unification" (Batch-M session log, M.1 rulings).

**Implementation reality:** intra-Path-B divergence. `CanonicalScena` has no `providers` block (matrix §4), while v2 lowering expects `scena_ir.providers` (`lowering.py:104`/`:121`, line-drift noted) — the divergence that breaks `compile_scena_ir_v2` at the input boundary (WU-3A F4). Independently, v2 `semantic_projection.py:43` expects a `provider` invocation kind matching no canonical vocabulary (`{tool,persona,cluster,memory,custom}` — WU-3 §vocabulary).

**Disposition-ready statement:** intent and authority rulings align on binding-metadata (not invocation-kind); the implemented v2 surfaces diverge from both the canonical model and the intent. Provider-dialect disposition is evidence-ready for an authority ruling (and intersects the re-routed ECOS-D provider-surface scope).

### Q2 — Debug plan question

**Historical intent:** diagnostic/observability enrichment — the B3 lane and the debugger/tooling ADR family (ADR-0079/0080) frame v2 envelopes as debugger-pane enrichment; no record frames debug plans as migration or execution tooling.

**Implementation reality:** the only executed-path use of pipeline_v2 was the CLI display wiring (`7be15129`, 2026-09-22), which — via the blanket except — silently failed every `run()` (`chord_runner.py:120–132`; matrix §3 headline) and whose debugger fallback envelopes proved to be pure D-6 masking ("the fallback fired for **3/3 examples**, proving it was pure D-6 masking, not a compatibility path… the fallback's code comment was false" — Batch-M session log `:1955–1957`). After M.2.1's unmask (R-A option c), the run path is fail-closed and the helpers are orphaned (`:1963–1967`). `chorais validate` restoration was offered in P2 and not authorised (`state-of-the-union.md:253–261`).

**Disposition-ready statement:** debug-plan surfaces were diagnostic intent, broken tooling reality, now decorative/fail-closed on the run path. Their disposition (restore, retire, or park) is evidence-ready and falls under the G6 dead-surface catalogue.

### Q3 — Merge intent question

**Historical intent:** the record contains **no coexistence or experiment framing anywhere**. Path B is "the **semantic evolution path** for Chorais" (`overview:17`), the "only path permitted to modify execution semantics" (`charter:28`), with outputs = v2 specs; its deactivation criterion is v1.0 stability, not coexistence (`overview:687–693`). ADR-0078 names runtime integration as future work (`:114–118`). Batch M's option (b) framed the family as "library-only until Path B is ratified" (`state-of-the-union.md:258`).

**Evidence-supported reading (history, not a ruling):** **replace/evolution intent, never scheduled and never executed.** The v2 modules are spec-complete against B1.1 (WU-3A: "not experimental"), which is inconsistent with a validation-experiment framing; the sole-permitted-modifier charter is inconsistent with coexistence framing. What the record lacks is any scheduling, execution, or abandonment of the replacement — which is precisely why the fork reads as a dispute today.

**Disposition-ready statement:** the option space in Q6 subsumes every disposition consistent with this history; the historical intent is established and cited for whichever option authority selects.

### Q4 — Fallback surface question

**Surfaces:** `_fallback_scena_envelope` / `_fallback_runtime_envelope` (debug_cli).

**Historical intent:** none recorded as deliberate architecture. Evidence: the fallback fired for 3/3 examples with `profile_id: debug.cli.fallback`, "proving it was pure D-6 masking, not a compatibility path for metadata-less inputs (the fallback's code comment was false)" (Batch-M session log `:1955–1957`).

**Reality:** silent-failure scaffolding for the broken CLI wiring → unmasked at M.2.1 → "retained but now uncalled (retirement not authorised under R-A; recorded as orphaned helpers)" (`:1963–1967`).

**Separate sense:** ADR-0075's fallback/retry/compensating semantics are v2 *design* semantics for error propagation (lane B1, Accepted) — never executed; a different meaning of "fallback" that should not be conflated with the orphaned helpers.

**Disposition-ready statement:** the `_fallback_*` helpers are abandoned implementation scaffolding, disposition pending — a named G6 candidate with an explicit prior authority boundary (retirement was withheld under R-A, which reserved the disposition).

### Q5 — Naming hazard question

Surfaces whose names misrepresent their authority posture, with the evidence:

| Name | Hazard | Evidence |
|---|---|---|
| `distributed_hooks_v2`, `drift_detection_framework` | v2-NAMED but **wired into the executed stack** — the name implies the dormant v2 family while the code is live v1-stack infrastructure | WU-3A F9 |
| `runtime_loop_v2` / `RuntimeLoopV2Request/Result/Error` | Implies successor spine; is Test-only with untyped `Mapping[str, Any]` contracts | `matrix:309`; WU-3A F3; defer list `state-of-the-union.md:321` ("revisit when the loop contract is ratified") |
| `pipeline_v2` package | Package name implies canonicality; ratified status is Shadow/Broken/Non-authoritative (AF-7) | `matrix:22`; twins already de-shadowed by R-B rename (`PersonaResolutionRecord` / `AssemblyLoweringBundle`) |
| `ExecutionPlan` (scena/compiled) | False docstring ("only structure consumed by runtime" — zero production callers) + ×2 name collision with `route_execution_plan.py` | D-5; `matrix:282`; renames deferred (`state-of-the-union.md:318`) |
| `planner` O-series | Split-brain naming across routing surfaces | WU-3A O-series |

**Correction precedent:** `EffectiveAssemblyIR` → `AssemblyEffectiveIR` (M.2.1 R-D) — renaming to restore truth of authority posture is established practice.

**Disposition-ready statement:** naming hazards are catalogued with evidence and precedent; renames were expressly deferred by Batch M (`matrix:34`, defer list) and remain available to authority without re-analysis.

### Q6 — Remediation enumeration question

Every significant path implied by the evidence, enumerated without recommendation. Paths 1–4 extend WU-3A's strategic options; 5–6 are additional paths the governance history surfaces:

1. **Repair-and-integrate v2** — M.2.0 option (a) extended: fix the providers-dialect input mismatch, activate lane canonicality into executed-path canonicality, ratify ADR-0078 (per WU-3 conditions C1–C5), correct X.11. ≈ WU-3A Option A. Consistent with: ADR-0074 lane intent, ADR-0094 spine choice. Reverses: AF-7's Shadow/Broken classification only via the explicitly-reserved "future disposition".
2. **Retire v2 / formalise v1** — M.2.0 option (b) extended: remove v2 from executed-adjacent surfaces, keep library-only or delete; ratify v1 as the semantic authority. ≈ WU-3A Option B. Consistent with: AF-7, ADR-0088, X.11, freeze surfaces, ADR-0093 R1 precedent pattern. Reverses: ADR-0074 lane grant and ADR-0094's spine selection (requires explicit supersession).
3. **Merge/converge** — WU-3's C1–C5 lossless-convergence design; G5 bridge-boundary convergence; the ADR-0094 precondition path (converge, then ratify). ≈ WU-3A Option C. Consistent with: all recorded ECOS-A rulings (noted by WU-3A §11).
4. **Maintain parallel** — formalise the split. ≈ WU-3A Option D. Consistent with: today's de facto state; leaves S2 permanently open (WU-3A §11).
5. **Partial convergence** — diagnostic-layer adoption without cutover: the scope M.2.0 option (a) described ("V2 becomes a working diagnostic/validation path", `state-of-the-union.md:257`), decoupled from execution-canonicality. Implied by the record; never separately ruled.
6. **Authority reset** — explicit disposition of the *record* itself: Accept / Reject / Supersede ADR-0074 (still `Proposed` 4+ months on), correct the X.11 blueprint (ADR-0094's open precondition), index or annotate the unindexed ADR-0072–0089 family (`docs/adr/README.md` gap), and issue a single system-wide canonicality statement. Implied by AF-7's "future disposition open", the README gap, and the X.11 correction item; no act has ever done this for the runtime fork.

### Q7 — Integration intent question

**pipeline_v2: unfinished migration intent → intentional non-adoption.**
- Deliberate compiler-only boundary at B2.4 (B2.4/B2.4.1 records are compiler-only; `0078` appended records).
- No integration tranche ever chartered (C5) — the migration was designed around but never scheduled.
- The only executed-adjacent wiring was tooling (Q2), and the official parking is AF-7 with disposition deferred (`matrix:22`; `state-of-the-union.md:261`).
- Therefore: not intentional coexistence (no coexistence framing anywhere — Q3), not purely accidental divergence (the boundary was deliberate). **Intentional non-adoption within an unfinished migration plan.**

**runtime_v2: completed specification → never-planned integration.**
- B1.1 deferred *implementation* to B1.2/B1.3 (`0074:131–135`) — modules, not wiring; the modules exist and are unit-tested.
- No wiring tranche in the Path B list or anywhere else; X.11 is silent on v2.
- Batch M's defer list: "RuntimeLoopV2Request/Result typing — Test-only; revisit when the loop contract is ratified" (`state-of-the-union.md:321`) — the loop's own contracts await a ratification event that was never scheduled.
- Therefore: **architectural fork by incomplete planning** — intentional-by-omission. The specification work was finished and recorded; the integration step was never planned by anyone, and no record either schedules or cancels it.

---

## 10. Evidence Matrix

| Claim | Evidence class | Locator |
|---|---|---|
| v2 canonicality granted 2026-05-31, lane-scoped, Proposed | Record (ADR) | `0074:5,25` |
| Only Accepted v2 ADR is lane-scoped (0075) | Record (ADR) | `0075:3–6,23` |
| B2 family = design baselines, Proposed | Record (ADRs) | `0076:5`; `0077:5`; `0078:5,22` |
| Granting authority = Governance Maintainer + Runtime Maintainer | Record (charter) | `path-b-governance-charter.md:5,28` |
| No integration tranche in Path B | Record (overview; grep) | `release-v1.0-path-b-overview.md` tranche list; §7 `:687–693` |
| Integration named as future work | Record (ADR) | `0078:114–118` |
| X.11 documents v1; zero v2 mentions | Record (blueprint; grep) | `x11:14–21,32–35` |
| ADR-0088 = V1 wiring; zero v2 mentions | Record (ADR; grep) | `0088` |
| Executed spine = v1 end-to-end | Empirical (WU-3A) | `WU3A §5`; callers `chord_runner.py:242–252`, `debug_cli.py:250–259`, `chord_executor.py:199–203`, `runtime_adapter.py:28–31` |
| pipeline_v2 broken at input boundary | Empirical (WU-3A) + record (M.2.0) | `lowering.py:104` (WU-3A empirical) / `lowering.py:121` (matrix §3 — line drift post-M.2.1, same `_scena_surfaces` site) |
| Silent failure of every run() via blanket except | Record + empirical (M.2.1) | `chord_runner.py:120–132`; matrix §3 headline; session log `:1955–1957` |
| AF-7: Shadow, Broken, Non-authoritative; disposition open | Record (ratification overlay) | `matrix:22` (§0) |
| AF-1: types.py = IR truth, not superseded by pipeline_v2 | Record (overlay) | `matrix:20` |
| v1 plan family Canonical / Active·RT; RuntimeLoopV2 Test-only | Record (matrix §5) | `matrix:305,309` |
| "No canonicality reassignments are authorised" | Record (session log) | Batch-M session log `:1834–1837` |
| R-A option (c); repair/retirement/ratification withheld | Record (ruling) | `session log:1780–1784`; `state-of-the-union.md:261` |
| `_fallback_*` orphaned; retirement not authorised under R-A | Record (session log) | `:1963–1967` |
| RuntimeLoopV2 defer: "revisit when the loop contract is ratified" | Record (defer list) | `state-of-the-union.md:321` |
| Dead V2 functions; empty scena_merge.py; dead inheritance_sanity.py | Record (matrix, verified) | `matrix:268` |
| xm8 zero pipeline_v2 entries | Record (matrix) | `matrix:270` |
| CLI display wiring 2026-09-22; handoff reuse 2026-10-06 | Commits | `7be15129`; `f57c8ed3` |
| G1 contract-anchor; G2 non-authoritative-until-0078 | Record (ECOS-A session log §6) | ECOS-A session log |
| ADR-0094: spine per 0074+G1; convergence = precondition; preconditions open | Record (ADR) | `0094` |
| ADR-0074…0078 absent from ADR README index | Record (README; grep) | `docs/adr/README.md` (lists 0070, 0071, 0090, 0094 only) |
| v2 modules maintained through 2026-09/10 | Commits | `433e8d62` (08-27); `3db5c361` (09-16) |
| ECOS readiness determination silent on the fork | Record (grep) | `.fugue/state/ecos-readiness/` — zero mentions of pipeline_v2/runtime_v2/shadow |
| ADR-0093 R1 "extend V1, never V2, no V3" (NATOS) | Record (ADR) | `docs/adr/0093` |

---

## 11. Findings

**F1 — The canonicality grant exists, is singular, and is narrow.** One act (ADR-0074, Proposed, lane B1) plus lane-B2 design baselines. Nothing system-wide, nothing executed-path. (§5 C1)

**F2 — The grant was conditional in five recorded ways**: lane scope, Proposed status, design-first regime, supersession clause, and explicitly-future integration. (§5 C2)

**F3 — Canonicality was never activated.** No cutover, no wiring tranche, no X.11 amendment, no freeze surfaces on v2. All activation-adjacent acts are tooling or design-authority in nature. (§6 C3)

**F4 — Canonicality was never superseded; it was layered.** Three different senses of "canonical" (lane baseline / semantic-model authority / contract anchor) were acted on by three different authorities without reconciliation. The lane grant has never been revoked. (§7 C4)

**F5 — Integration was designed, implemented as modules, named as future work, never scheduled, and never executed.** No explicit blocker is recorded; the decisive implicit blocker is the absent integration tranche, compounded by the providers-dialect input mismatch. (§8 C5)

**F6 — The S2 contradiction is fully explained by chronology and scope.** X.11 (2026-05-30, executed-path, v1) and ADR-0074 (2026-05-31, lane-scoped Proposed) are individually consistent; the conflict exists only when 0074 is read system-wide — a reading no act ever made official and no act ever corrected. (AC7; §2 rows 1–3; §7)

**F7 — Batch M's 2026-09-28 classification is the most recent authoritative *system-wide* statement of v2 posture** (AF-7: Shadow, Broken, Non-authoritative; disposition open) — and it was made with canonicality reassignments expressly prohibited. (§2 rows 12–14)

**F8 — The ECOS posture (G1/ADR-0094) re-elevated ADR-0074 as design authority while preserving every open condition** — ADR-0078 ratification, X.11 correction, v2 convergence — making ECOS the first authority to record the preconditions explicitly rather than proceed around them. (§2 rows 16–17)

**F9 — The fork entered Fugue governance only at ECOS-A WU-1.** The ECOS readiness determination (the programme's authoritative entry context) contains zero mentions of pipeline_v2, runtime_v2, or the shadow classification — the fork was consumed by no readiness, roadmap, or closure record before WU-1 surfaced it.

**F10 — The v2 ADR family is invisible in the ADR index.** `docs/adr/README.md` jumps from 0071 to 0090 — the record set in which the canonicality grant lives is not surfaced for future readers, which is itself part of how the dispute stayed latent for four months.

**F11 — Q1–Q7 are each evidenced and disposition-ready** (§9): provider dialect (intent/reality divergence mapped), debug plan (diagnostic intent, broken tooling), merge intent (replace/evolution intent, never scheduled), fallback surfaces (masking scaffolding, orphaned), naming hazards (catalogued with precedent), option space (six paths enumerated), integration intent (intentional non-adoption / intentional-by-omission respectively for pipeline_v2 and runtime_v2).

---

## 12. Authority Implications

Descriptive implications of the history for pending decisions. **No recommendation is made; each item states what the history establishes, not what should be chosen.**

1. **For the S2 / G1 frame (ADR-0074 vs X.11):** the contradiction is historical, not substantive — lane-scoped Proposed language read against a predating executed-path blueprint. G1's "ADR wins" resolution and the X.11 correction item (ADR-0094 precondition) both remain coherent under this history; the history additionally shows no act has ever extended or withdrawn the lane grant, so any system-wide disposition of 0074 is a *new* authority act, not the correction of an old one.
2. **For G2 (pipeline_v2 non-authoritative until ADR-0078 ratifies):** G2 is consistent with the entire recorded lineage — AF-7 demotion, R-A withholdings, and the never-activated grant. The WU-3 finding that ADR-0078 is conditionally ratifiable (iff C1–C5) is the mechanism through which the lane grant could first bind system-wide.
3. **For the option-space disposition (WU-3A §11 + Q6):** all four WU-3A options and both additional paths are supported by evidence; the history establishes their *preconditions* — path 1 requires an activation act + dialect repair + 0078 + X.11 correction; path 2 requires explicit supersession of 0074 and 0094; path 3 matches the ADR-0094 precondition structure; path 6 requires a record-level reset (0074 disposition, X.11 correction, ADR index repair). No path is blocked by missing evidence.
4. **For ADR-0074's status:** it remains `Proposed` more than four months after recording, yet is now load-bearing twice (G1 contract anchor; ADR-0094 spine authority). The history shows Proposed-status v2 ADRs were routinely treated as operative within Path B, but ADR-0074 is the first to be load-bearing *outside* its lane. Its status disposition is an open authority fact, surfaced here for the record.
5. **For the ADR index gap:** ADR-0072–0089 — the family containing the canonicality grant and the debugger/tooling family — is unindexed. Any authority statement about the fork will cite records a future reader cannot find via the index; index repair is a candidate follow-on within whichever path authority selects.
6. **For the implementation hold (W-3):** nothing in the governance history authorises or requires implementation work; every path in Q6 begins with record-level acts (ratification, supersession, correction, or disposition), consistent with the current hold. The W-3 exit condition (ADR-0094 filed + ADR-0078 package prepared + reviewed/dispositioned) remains the gating sequence; WU-3B adds the history layer beneath that decision without altering it.
7. **For contract finalisation (WU-2 lineage):** the semantic contract draft's authority stack (ADR-0094 spine; G2 types.py authority; G5 bridge boundary) is historically stable — no act ever contradicted any element of it. The open items (0078 ratification, X.11 correction, 0074 disposition) are all upstream of the contract, which is why the contract was correctly designed as conditional (WU-2/WU-3).

---

## 13. Questions Remaining

Genuinely open — not answerable from the record, and not assumed here:

1. **Why was the integration tranche never chartered?** No record states the reason (resource, sequencing decision, implicit deferral, or oversight). The answer would inform path selection but is not recoverable from the record.
2. **What was the intended fate of `scena_merge.py`** (0 bytes) — placeholder for planned merge work, or abandoned scaffold? No record addresses it (carried from WU-3A §13 Q3).
3. **Which path within Q6 does authority select** — and if path 6 (authority reset), what does the single system-wide canonicality statement say? This is the pending ruling itself.
4. **Does ADR-0074's Proposed status require resolution before or alongside ADR-0078 ratification?** The record shows both orders are possible (0075 was Accepted while downstream ADRs stayed Proposed); no rule fixes the sequence for 0074.
5. **Should the X.11 correction be a blueprint amendment or a superseding record?** ADR-0094 names the correction as a precondition but not its mechanism (approval-gated either way, per G1).
6. **Whether the debugger/tooling family (ADR-0079/0080, B3 lane) inherits the same never-scheduled-integration history** — out of WU-3B's mandated scope (runtime fork), flagged for completeness since the family shares the unindexed status and the debug-plan disposition question (Q2).

---

## Acceptance Criteria Closure

| AC | Verdict | Where established |
|---|---|---|
| AC1 — Who declared v2 canonical? | Path B charter authority (Governance Maintainer + Runtime Maintainer), via ADR-0074 (Proposed, 2026-05-31), lane-scoped to B1; B2 baselines via 0076/0077/0078 | §5 C1; §4 |
| AC2 — Was the declaration conditional? | Yes — five recorded conditions/limiters; never elevated beyond lane scope; not aspirational-only | §5 C2 |
| AC3 — Was canonicality ever activated? | No — no cutover/activation record; every executed-path record is v1; activation-adjacent acts are tooling/design only | §6 C3 |
| AC4 — Did any later record supersede it? | No single supersession — layered acts across three senses of "canonical"; lane grant never revoked | §7 C4 |
| AC5 — Replace, merge, or coexist? | Evidence supports replace/evolution intent, never scheduled/executed/abandoned; coexistence and experiment framings absent | §9 Q3 |
| AC6 — How did the repo arrive at today's split? | Designs+modules without an integration tranche; executed-path records on v1; freeze surfaces on v1; dialect mismatch; Batch M ratifying the split with disposition deferred | §8 C5; §2 |
| AC7 — Can the 0074/X.11 contradiction be explained by evidence? | Yes — chronology (X.11 predates Path B by one day) + lane scope; both records internally consistent; no act reconciled them | §7; §11 F6 |
| AC8 — Are the seven checkpoint questions disposition-ready? | Yes — Q1–Q7 evidenced in §9; six-path option space enumerated in Q6; no recommendations made | §9 |

## Empirical Check Note

None required for WU-3B. This work unit is documentary evidence only: every claim is cited to a record (path:line), a commit hash, or an already-executed and recorded empirical result (WU-3A F4 lowering-boundary reproduction; M.2.1 D-6 unmask). No code was executed, no files outside ECOS-A's own records were modified, and no authority act was performed.

---

*WU-3B complete. Checkpoint back to authority. Open checkpoints: (a) WU-3 disposition (Posture A/B + package §12 items); (b) W-3 Lift-Hold / Extend-Hold following that disposition; (c) option-space / G-series rulings fed by WU-3A + WU-3B evidence (six-path option space; ADR-0074 Proposed status; ADR index gap — newly surfaced authority facts).*