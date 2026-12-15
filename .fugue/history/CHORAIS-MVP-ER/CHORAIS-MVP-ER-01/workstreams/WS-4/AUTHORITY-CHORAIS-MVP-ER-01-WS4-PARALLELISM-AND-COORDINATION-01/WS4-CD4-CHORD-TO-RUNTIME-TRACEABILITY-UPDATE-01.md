# WS4-CD4 — Chord-to-Runtime Traceability Update

**Parent commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
**Binding instruments:** Addendum WS4-D §4; Addenda WS4-B/C evidence requirements (§7 both); Determination §8 chain
**Authority:** figurativelycthulhu · **Executor:** Zed
**Date:** 2026-12-13
**Status:** COMPLETE — corrective constructs carry the full chain: Chord source → Parse → AST → EffectiveIR → Materialisation → Runtime consumer → Runtime behaviour → Replay evidence → User-visible evidence

The authoritative matrices remain `WS4-D11-CHORD-SCHEDULING-REALISATION-MATRIX-01.md` (Addendum 3) and `WS4-D12-STRATEGY-CAPABILITY-MATRIX-01.md` (addendum). This report records the corrective-phase chain completions explicitly, per WS4-K.

---

## 1. Corrective chain records

### RC-WS4-2 — wait semantics

| Chain stage | Evidence |
|---|---|
| Chord source | W2 fixtures: `> wait B` / `> wait A, B` stages over `> parallel` deferral sets (`tests/unit/test_ws4_wait_semantics_w2.py` fixtures) |
| Parse → AST → EffectiveIR | Existing carriage (unchanged): `wait_for` + `DependencyEdgeIR` (ORD-13); L-ADMIT admission at Locus B |
| Materialisation | `from_effective_ir` qualifier carriage (F4 chain), unchanged by the correction |
| Runtime consumer | `runtime_loop.py` wait-target validation at the join-locus flush (F3c chain) |
| Runtime behaviour | Four-way scope classification (pending / completed-with-evidence / unavailable / empty); loud `runtime.join.wait_without_participants` |
| Replay evidence | W2-10 determinism; flush/executor evidence carries required names, available participants, completion-evidence existence |
| User-visible evidence | W2-11 canonical child-process run (real probe wheel) with last_error / join_evidence |

### RC-WS4-3 — timeout modes

| Chain stage | Evidence |
|---|---|
| Chord source | T3 Level-I fixtures `> parallel timeout 500ms partial\|freeze\|continue` (authorable); Level-S via payload injection (grammar gap recorded, D11 Addendum 3) |
| Parse → AST → EffectiveIR | `timeout_ms` / `timeout_mode` carriage (L-ADMIT admitted set), unchanged |
| Materialisation | F4 chain admission, unchanged |
| Runtime consumer | Coordinator join loop partial/freeze branches + `resolve_join_deadlines` clamp (F3c chain); `parallel_coordinator.py` (new file, §7.3) |
| Runtime behaviour | partial: subset aggregation + warning + stage SUCCESS; freeze: attributed loud failure; host clamp; late-result exclusion |
| Replay evidence | T3-12 (stable decisions), T3-15 (canonical chain, child process, real probe wheel); canonical evidence fingerprints stable |
| User-visible evidence | T3-15 outputs/last_error/join_evidence/termination_reason in child payload |

### Drain-evidence integrity (corrective fix)

`ParallelCoordinator._drain_stragglers` — stragglers completing between join decision and drain pass now always carry post-join drain records; statuses stay undecided so aggregation excludes them (D3 §7). Evidence: T3-04 (both participants drained and attributable), T3-08.

## 2. CONSUMED / REJECTED-LOUD / DEFERRED-AUTHORISED disposition (Addendum WS4-D §3)

| Construct | Disposition |
|---|---|
| `> parallel` (Level-I / Level-S) | CONSUMED |
| `> parallel { … }` fan-out | CONSUMED |
| `> aggregate` | CONSUMED |
| `> wait` (Level-S NAMED) | CONSUMED (corrective: zero-deferral loudness) |
| `> parallel strategy ALL/first/any/named/quorum_<n>` | CONSUMED |
| `timeout Ns continue` | CONSUMED |
| `timeout Ns partial` | CONSUMED (corrective) |
| `timeout Ns freeze` | CONSUMED (corrective) |
| Invalid strategy / invalid timeout mode / impossible quorum / unknown wait target / empty wait scope | REJECTED-LOUD |
| `> barrier` | REJECTED-LOUD — REMAINS (`scena.materialisation.unsupported_barrier_qualifier`) |
| With-blocks, persona/cluster/memory anchors | REJECTED-LOUD — REMAINS (WS-5/WS-6 scope) |
| Level-I NAMED (`strategy named` without resolvable required set) | DEFERRED-AUTHORISED (AI-3; loud refusal `runtime.join.named_required_set_unresolvable`) |
| Barrier/stage-order limitations (AI-5) | DEFERRED-AUTHORISED (retained contract + disposition evidence) |
| `> deterministic` + `> parallel` combination | DEFERRED-AUTHORISED (RC-WS4-1; default deterministic evidence CONSUMED) |
| Level-S timeout authoring | DEFERRED-AUTHORISED gap — grammar cannot author it; runtime consumption CONSUMED via injected config (T3-09/14); grammar-gap record routed to language evolution |

**No construct is silently admitted-and-ignored** (no silent carriage).

## 3. Grammar/AST/EffectiveIR modification count during the corrective phase

**Zero** — verified: `chord/ir/builder.py`, `chord/ir/effective_builder.py`, `chord/parser/*`, `chord/grammar/*` untouched; F4/F4b digest unchanged (`e18a93a4…`); F2 digest unchanged (`ad3d9aee…`). Ledger §7.1.
