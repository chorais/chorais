# WS3-A D5: Reserved-Key Protection Report (B-G-1)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01
Executor: Zed · Date: 2026-12-14 · Part of Row 10 (`stage_executor.py`)

## 1. Protected population

`WS3A_RESERVED_KEYS` in `chorais/runtime/stage_executor.py`:

| Key | Internal function |
|---|---|
| `_policy_state` | Policy/observability scratch state |
| `__last_error__` | Error-control channel (`error.` root source) |
| `__memory_ops__` | Memory-operation accumulator |
| `__binding_error__` | WS3-A binding-error channel |
| `__tool_call_count__` | Tool-invocation counter |
| `__ws4_join_evidence__` | WS-4 join evidence |

## 2. Enforcement point and ordering

Refusal is applied **before** governance validation and **before** value lookup in
`_ws3a_resolve_reference`. Consequences:

- Reserved keys are inaccessible through author-facing bindings **regardless of
  governance posture** — including default-open ungoverned contexts.
- A reserved-key attempt yields `runtime.policy.binding_reserved_key`, emits a
  `binding_refused` trace event plus `policy_violation` and `error_raised`, and
  prevents the dependent operation.
- Internal runtime and governance functionality is unimpaired: the keys continue to
  exist in runtime state and are consumed by their internal readers; only the
  author-facing resolution path refuses them.

## 3. Activation condition

B-G-1 correction is a ratification §11.1 precondition for the `stages.` root becoming
operational. It is implemented within the same resolution locus and is exercised by
GOV1-03 (reserved keys not author-accessible) in the acceptance suite.

## 4. Evidence

- `test_gov1_03_reserved_keys_not_author_accessible` — all six keys refused.
- Refusal ordering verified: governance is not consulted for reserved keys
  (`binding_refused` provenance records `governance_outcome: not_consulted`).
- Existing policy/observability behaviour unchanged (full regression green).
