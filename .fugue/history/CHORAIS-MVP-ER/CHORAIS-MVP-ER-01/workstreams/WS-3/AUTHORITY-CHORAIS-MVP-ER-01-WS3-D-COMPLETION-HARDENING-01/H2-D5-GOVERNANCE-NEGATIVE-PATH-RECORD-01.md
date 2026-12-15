# H2-D5 — Governance Negative-Path Record

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Addendum: WS3-D-H2 §3 Execution C, §8 gates H2-G4
Executor: Zed
Date: 2026-12-15
Status: RECORDED — DIRECT evidence

## 1. Negative-path scenario

Fixture `fd17_journey_refusal.chord`: the scena declares memory slot `note`
in scope `session` (which populates the runtime memory-scope allowlist with
`session` only), while the declared output references
`memory.private.stored_secret` — an undeclared scope. The declared
transformation chain ends in `default('fallback')`.

## 2. Observed behaviour (journey Execution C)

| Step | Observed | Gate |
|---|---|---|
| Memory governance evaluation | Read of scope `private` refused at `stage_ScenaOutputs`; error `runtime.policy.memory_scope_disallowed`, origin `memory_governance`, `scope: "private"`, `operation: "read"` | H2-G4 |
| Value disclosure | `outputs == {}`; no value (stored or otherwise) in stdout | H2-G4 |
| Default conversion | `default('fallback')` did not fire; `fallback` absent from stdout | WS3-D4 safety rule; H2-G4 |
| Failure presentation | `outputs_failures.leaked.last_error_code == "runtime.policy.memory_scope_disallowed"` with attributable reason | OB-5, IE-16 |
| Exit behaviour | Exit 0 with attributable failure entry — matches accepted CLI-PARITY-07 posture for terminated compositions with failed declared outputs | CLI-13 preserved |

## 3. Refusal vs absence distinction

Executable witnesses (both green):

- `test_ws3d4_default_never_converts_refusal` and `test_ie11_refusal_distinct_from_absence`
  (journey module): refusal produces `{}` + attributable policy error; absence
  (fd08 lineage) produces the accepted fallback value. The two conditions are
  never conflated.
- Existing `tests/unit/test_ws3d_memory_absence_realisation.py` continues to
  pin the ABS-05 refusal-preserving behaviour of `default` at the filter
  layer.

## 4. No governance bypass via output

The refusal was enforced **inside the canonical resolution chain** — the
terminal output stage resolved the reference through the WS3-A resolver and
the memory-governance enforcer refused before any value existed on the
output surface. No output formatter, CLI mode or transformation step can
restore or reveal a prohibited value (commission §18; OB-G4). Evidence:
the refusal appears in `canonical_errors` with `origin: memory_governance`
and the output stage published no bindings.

## 5. Boundaries honoured

- No governance configuration was authored in Chord
  (`binding_root_permissions` / `memory_scope_denylist` untouched —
  RC-WS3A-2 remains deferred); the declared-slot-vs-referenced-scope mismatch
  is the authorised refusal vehicle.
- No governance engine, memory backend or probe change.
