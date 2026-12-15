# D4: Governance, Refusal and Replay Evidence

Commission: AUTHORITY-CHORAIS-MVP-ER-01-C7A-NAMED-AGGREGATE-CORRECTION-01
Executor: Zed. Date: 2026-12-14.

## 1. Refusal attributability

The refusal is a canonical diagnostic in the existing `runtime.join.*` family,
emitted by `chorais/runtime/runtime_loop.py` `_flush_deferred_participants`
(aggregate `else:` branch) at the single authoritative runtime validation
locus (D1 §5):

| Attribute | Value |
|---|---|
| Code | `runtime.join.aggregate_named_strategy_unsupported` |
| Origin | `runtime` |
| Message | Names the stage id and the authored strategy **verbatim as authored** (e.g. `'named'`), and states the reason: the aggregate language provides no authored required-participant set, so NAMED semantics cannot execute |
| Metadata | `stage_id`, `parallel_strategy` (raw authored value), `available_deferred_participants` (deferred stage ids in authored order), `reason` |
| Stage effect | Non-empty `errors` + `join_failed=True` → precomputed error `StageResult`; aggregate body never executes (WS-4 flush contract D2 §3) |

Attribution chain: authored Chord → parse/AST (L-ADMIT pass-through, D1 §4)
→ materialised `parallel_strategy="named"` → runtime join path → canonical
error → stage error → policy-termination checks. Every hop is an existing
surface; the refusal adds one attributable diagnostic, no new pathway.

## 2. Evidence carriage (no new trace surface)

Join evidence rides in the existing `stage_execution_end` ceremony metadata
under `join_flush` — the WS-4 L-FANOUT-S pattern; no new trace event kind is
introduced. The refusal's `base_evidence` carries:

```python
{"stage_id": <join stage id>, "deferred_participants": [<deferred stage ids>]}
```

so the actual ambient deferred-participant population is attributable in every
refusal (C7A-01 flush evidence; C7A-13 lists `["stage_A","stage_B","stage_C"]`
in authored order through the canonical `run_chord_source` pathway).

## 3. No participant starts (prohibited-subprocess evidence)

| Test | Mechanism | Result |
|---|---|---|
| C7A-01b | `executor.calls` assertion — neither `stage_Fan` nor `stage_Alt` ever invoked | PASS |
| C7A-03 | Canonical `run_chord_source` child with the real System Probe wheel and three `delayed_echo` participants; `_sleep_starts(payload) == []` — **zero subprocess starts** | PASS |
| C7A-04 | `timeout 200ms partial strategy named` — refusal fires before `resolve_join_deadlines`; no timeout bypass | PASS |

The refusal return precedes, in order: quorum attainability, timeout
resolution, the participant fork/exec loop, and `ParallelCoordinator.join()`.
The coordinator — including its pinned `_decide_named` — is never reached on
this path (D2 §1; coordinator digest unchanged, D9).

## 4. Determinism (C7A-12)

Two consecutive executions of the invalid composition produce **identical**
canonical-error dicts and **identical** flush-evidence dicts. The branch is
pure config-driven logic on the normalised strategy value: no clocks, no
ordering input, no participant execution, no randomness. Repeated invalid
execution cannot drift (C7A-12 PASS).

## 5. Replay stability

Replay consumes the same canonical evidence infrastructure as every existing
`runtime.join.*` refusal:

- The refusal is recorded through `canonical_error` and the existing
  `stage_execution_end` / `join_flush` metadata — the same surfaces the
  empty-scope refusal (`runtime.join.aggregate_without_participants`, RC-FCP-1
  §7.1) uses, whose replay stability was accepted in the prior commission.
- No governance, provenance, admission, plugin or replay surface was modified
  (digest verification table, D2 §5): the replay machinery replays the refusal
  byte-stably for the same plan and inputs, exactly as it replays every other
  pre-join canonical failure.
- C7A-13 demonstrates the canonical end-to-end pathway (Chord source →
  materialisation → runtime flush → attributable `last_error`), which is the
  replayed pathway.

## 6. Governance preservation

| Surface | Status |
|---|---|
| Plugin admission / governance gates | Untouched — refusal occurs before any participant dispatch, so no admission decision is ever requested for an invalid NAMED aggregate |
| System Probe | Untouched (digest preserved; no operation, argument or contract change) |
| Provenance attachment | Untouched — canonical errors carry provenance through the existing mechanism |
| Coordinator deciders | Untouched (pinned; `_decide_named` never reached on this path) |
| Tool governance | Untouched — no tool invocation occurs in a refused composition (C7A-11: body never executes) |

## 7. Negative-path compliance summary

All §4 mandatory negative-path requirements are evidenced in D3's checklist:
refusal before execution (C7A-01b/03/04), no fallback to ALL (C7A-01 single
named-specific diagnostic), no fabricated required set (coordinator never
dispatched), no synthetic success (C7A-01/11), no aggregate-body invocation
(C7A-03/11), attributable diagnostic (C7A-01/13), participant identity
preserved (C7A-01/13 authored order), deterministic evidence (C7A-12).
