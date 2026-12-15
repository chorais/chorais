# H2-D4 — Integrated Journey Execution Record

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Addendum: WS3-D-H2 §3, §7 (H2-D4)
Executor: Zed
Date: 2026-12-15
Status: RECORDED — DIRECT evidence unless marked otherwise

Executable home: `tests/unit/test_ws3d_integrated_journey_h2.py`
(18 tests, passed 2026-12-15). Fixtures: `fd15/fd16/fd17` under
`tests/fixtures/runtime/ws3d/`. One isolated temporary SQLite store is shared
by all three executions; each execution is a separate CLI subprocess.

## Execution A — produce and persist

Command (shape): `chord run fd15_journey_write.chord --output json`
Environment: `PYTHONPATH=<isolated wheel target>`,
`CHORAIS_LOCAL_DEVELOPMENT_PLUGINS={probe@0.1.0 policy record}`,
`CHORAIS_MEMORY_BACKEND=sqlite`, `CHORAIS_MEMORY_DB_PATH=<journey store>`.

Observed (from the parsed stdout payload):

- Exit code 0; `status == "terminated"`; final stage `stage_ScenaOutputs`.
- Declared output: `outputs == {"note": "Hello Calum"}`.
- Real System Probe execution (IE-02, DIRECT): greet ran as
  `independent-shell-subprocess`, `raw_output.exit_status == 0`,
  `provider_name == "probe@0.1.0"`, `output_text == "Hello Calum"`.
- Governed write (IE-03, DIRECT): `memory_deltas.stage_ScenaOutputs` contains
  one write, scope `session`, request value `{"value": "Hello Calum"}`,
  result `acknowledged: true`; synthesised binding `_note_memory_write`
  carries `scope: "session"`, `key: "note"`.
- Post-A store snapshot (read-only): exactly one KV row,
  `("session","note")` with value JSON `{"value": "Hello Calum"}`.
- Provenance at source (IE-12 partial, DIRECT): invocation_id,
  `probe_provenance.plugin_identity/distribution`, output_metadata.invocation_id
  all present and attributable.

## Execution B — retrieve and publish (independent processes)

Two fresh CLI subprocesses against the same store; A's process is terminated
by the time B runs, so the retrieved value can only originate from durable
storage (IE-04).

1. `chord run fd16_journey_read.chord --output text` — exit 0; stdout is the
   dedicated OUTPUTS block (IE-08, DIRECT):

   ```
   OUTPUTS
   =======

   restored:
     HELLO CALUM
   ```

2. `chorais --output-format json run fd16_journey_read.chord` — exit 0;
   envelope (`envelope_type == "runtime.success"`) carries
   `outputs == {"restored": "HELLO CALUM"}` (str preserved — IE-09, DIRECT),
   `outputs_failures` absent, `execution_id`/`trace_id` present.

Value fidelity: the declared WS3-C chain `memory.session.note | upper` was
applied to the rehydrated value; `restored == stored.upper()` and the raw
stored value is `{"value": "Hello Calum"}` (IE-05, IE-06, DIRECT).

## MEM-13 — retrieval without write

Read-only snapshots of the `memory_kv` table taken before A, after A, and
after both B executions: `snapshot(after A) == snapshot(after B)` — the KV
population is unchanged by retrieval; no `restored` slot was created
(IE-14 isolation inherent: per-run temporary store; OB-19/OUT-14 parity).

## Execution C — negative governance control

Command (shape): `chord run fd17_journey_refusal.chord --output json`.

Observed (parsed payload):

- `outputs == {}` — nothing was published (no restricted value, no fallback).
- `outputs_failures.leaked` attributable:
  `last_error_code == "runtime.policy.memory_scope_disallowed"`, reason
  `terminal output stage 'stage_ScenaOutputs' published no bindings`.
- `canonical_errors` contains the refusal: `origin == "memory_governance"`,
  `metadata.scope == "private"`, `metadata.operation == "read"`, severity
  error. IE-10 DIRECT.
- WS3-D4 safety rule (DIRECT): the declared `default('fallback')` did not
  fire — the strings `fallback`, `Hello Calum`, `HELLO CALUM` are absent from
  the entire stdout. Refusal remains distinct from absence (IE-11): absence
  would have produced the accepted fallback (`{"leaked": "fallback"}`).
- Exit code 0 with attributable failure entry — consistent with the accepted
  CLI-PARITY-07 posture (terminated composition, attributable output
  failure); failure integrity holds because `outputs_failures` + canonical
  error are reported rather than an empty successful output (IE-16, OB-5).
