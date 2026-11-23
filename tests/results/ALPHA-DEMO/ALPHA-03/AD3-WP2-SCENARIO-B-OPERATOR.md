# AD3-WP2 — Scenario B: Operator Journey

**Tranche:** ALPHA-DEMO:3 — Demonstration Readiness and Rehearsal
**Date:** 2026-11-23
**Perspective:** B — Operator · **Audience:** Operator / governance-minded
**Chain:** Observe → Trace → Govern → Verify
**Anchored against:** Denied Before The Model (narrative beat 3, 4:00–6:30)
**Core message (AD3-WP4 Scenario 3 anchor):** *Governance acts before risk occurs.*
**Cross-mapping:** this script is the demonstration asset for both AD3-WP2 Scenario B and AD3-WP4 Scenario 3; it carries the differentiation clause of the spine ("why it is different").
**Governing rulings:** N-R3 · N-R3A · N-R3B · AP-1 · AP-5
**Evidence base:** parallel rehearsal pass (2026-11-23, real captured output) via harness scripts in `/tmp/alpha-demo/`; :2 truthfulness audit dispositions; :1 assessment §3 (operator 24-Hour Recall answer verbatim: "I watched a request get denied before it ever reached a model — and there was a signed record of exactly why").

---

## 1. Preconditions

| # | Precondition | Verified |
|---|---|---|
| P-1 | chorais repository at the preserved ALPHA-D3 baseline (+ the :3 golden correction does not affect this scenario) | YES |
| P-2 | Harness scripts present and runnable: `/tmp/alpha-demo/moment1_x9_block.py`, `moment2_safety_denial.py`, `moment3_govern_verify.py` (venv python) | YES — artefacts present 2026-11-23 |
| P-3 | **No provider endpoint is required.** In all three moments the provider is never invoked (call_count=0) — governance acts before the model | YES |
| P-4 | X.9 session-log redirect target `/tmp/alpha-demo/x9-session-log.md` writable (via `x9rt._X9_SESSION_LOG_PATH`) | YES |

## 2. Staging Disclosures (must be in the runbook AND available if asked)

1. **Identity patch:** the harness uses `coerce_runtime_registry_hub` — the same pattern used by the production test suite. Disclose in the presenter guide; offer it proactively if a technically sophisticated audience asks how personas are bound.
2. **Session-log redirect:** the X.9 session log is redirected to `/tmp/alpha-demo/x9-session-log.md` via `x9rt._X9_SESSION_LOG_PATH` (the :2 X.9 session-log redirect work item). The persistence mechanism is real; only the path is redirected for staging hygiene.
3. **Safety denial persistence boundary (AP-1):** the pre-execution safety denial persists **in the execution context only, not on disk**. The disk-persisted instrument is the X.9 decision record. Never claim otherwise on stage.

## 3. The Script (beat 3 slot, 4:00–6:30)

**Story line:** "Governance is not a policy PDF. It refuses, in advance, in writing, and it costs nothing to prove."

### Step 1 — Govern: unauthorised persona is blocked before the provider

```text
$ .venv/bin/python /tmp/alpha-demo/moment1_x9_block.py
```

Captured behaviour (rehearsal, 2026-11-23):

```text
PersonaProviderError: X.9 enforcement blocked provider invocation:
Persona not authorised for provider (X9.E002)
```

Evidence surfaces produced:

- diagnostic recorded; provider `call_count = 0`;
- decision JSON (`/tmp/alpha-demo/x9-decision.json`) with `replay_context` / `replay_metadata`;
- a session-log line persisted to `/tmp/alpha-demo/x9-session-log.md`.

### Step 2 — Deny: forbidden term refuses pre-execution, zero tokens

```text
$ .venv/bin/python /tmp/alpha-demo/moment2_safety_denial.py
```

Captured behaviour:

```text
PersonaSafetyError: pre_execution: classified-portal-key
```

- authored `safety.forbidden_input_terms` triggered the denial before execution;
- provider `call_count = 0`; `token_usage = {}` — the model was never reached;
- **disclosure 3 applies:** this denial lives in the execution context, not on disk.

### Step 3 — Verify: the denial decision replays deterministically

```text
$ .venv/bin/python /tmp/alpha-demo/moment3_govern_verify.py
```

Captured behaviour:

```text
replay_x9_enforcement_decision + validate_x9_replay_oracle
field-by-field MATCH
REPLAY ORACLE: DETERMINISTIC MATCH
```

The decision record replays field-by-field against the oracle — the operator does not have to trust the refusal; they can re-verify it.

### Step 4 — Trace: correlate refusal to record

Show `x9-decision.json` (decision + `replay_context`) next to the persisted session-log line (`x9-session-log.md`) and the trace snapshot (`x9-trace-snapshot.json`). One refusal → one record → one replayable identity.

## 4. Chain Mapping

| Chain step | Moment |
|---|---|
| Observe | Step 1 — the block and its surfaced diagnostic |
| Govern | Steps 1–2 — X.9 authorisation and pre-execution safety both refuse before the provider |
| Trace | Step 4 — decision JSON, session-log line, trace snapshot |
| Verify | Step 3 — deterministic replay oracle match |

## 5. Timing

Single beat slot (4:00–6:30). Rehearsal estimate ~2.5 minutes for Steps 1–4 — fits with 30 s margin for the disclosure narration.

## 6. Fallbacks

- **Endpoint-independent:** the provider is never invoked (call_count=0 in every moment), so DP-7 reachability is irrelevant to this scenario — it can be shown even during an outage, which is itself the point of the scenario.
- If a harness script fails, the persisted artefacts (`x9-decision.json`, `x9-session-log.md`, `x9-trace-snapshot.json`) can be shown as recorded evidence with the presenter stating plainly when they were captured (AP-1: never present a recorded artefact as a live run).

## 7. AP-1 Annotations (binding)

- "Zero tokens" is backed by `call_count = 0` and `token_usage = {}` — cite the fields.
- X.9 = disk-persisted instrument; safety denial = in-context only (disclosure 3).
- Persona/safety classifications shown are the recorded classifications; do not embellish the reason strings.
- No fabricated metrics: this scenario shows refusals, records and a replay match — nothing else.
