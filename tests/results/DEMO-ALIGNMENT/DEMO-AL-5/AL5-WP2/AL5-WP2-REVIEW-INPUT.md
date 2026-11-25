# AL5-WP2 REVIEW INPUT PACKAGE
## Supporting Evidence for AD-AL5-WP2-REVIEW-01

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP2 Demonstration Readiness Corrections
**Prepared by:** Executor (ZED) — evidence assembly only
**Purpose:** Provide the Authority with the evidence-backed record
required by the AD-5-WP2 review commission (§1–§9). No determination
is made here; every determination remains an Authority act.

**Evidence sources:**

```text
AL5-WP2-CORRECTIONS.md         correction record
AL5-WP2-EVIDENCE.md            evidence bundle (J-1..J-7)
AL5-WP2-CAPABILITY-LEDGER.md   AL3-P12 ledger
AL5-WP2-ACCEPTANCE.md          AC-1..AC-8 record
AL5-WP2-COMPLETION.md          completion record
AL5-WP2/evidence/              13 captured payloads
tests/unit/test_al5wp2_corrections.py   20 proving tests
../AL5-WP1/AL5-WP1-RISK-REGISTER.md     before-state findings
```

---

# 1. Review Questions — Evidence-Backed Answers

## Q-1 — Was the operator shutdown journey corrected?

```text
YES — evidenced
```

Before: `sutarti stop` misrouted through the cluster proxy and
failed with `404 Peer node local not found`; operator could not
stop the estate via the documented command
(../AL5-WP1/AL5-WP1-RISK-REGISTER.md R-01).

After (captured twice, two server lifetimes):

```text
sutarti stop -> exit 0
{'status': 'shutting_down', 'node_id': 'sutarti-local',
 'timestamp': '2026-11-24T23:58:14.116785'}   (evidence/stop.out)
{'status': 'shutting_down', 'node_id': 'sutarti-local',
 'timestamp': '2026-11-24T23:58:43.658021'}   (evidence/stop2.out)
```

Proving tests: test_r01_stop_posts_direct_shutdown,
test_r01_stop_error_payload_exits_1,
test_r01_stop_connection_error_is_truthful.

## Q-2 — Does the runtime terminate when shutdown is requested?

```text
YES — evidenced
```

```text
lifetime 1 (pid 40989): stop exit 0 -> process exited (verified 2s later)
                         GET /api/health -> curl exit 7 (refused)
lifetime 2 (pid 41115): stop exit 0 -> process exited
                         GET /api/health -> curl exit 7 (refused)
```

TestClient-hosted apps (no uvicorn handle) verified unaffected
(test_r02_shutdown_without_server_handle_is_noop).

## Q-3 — Does runtime-mediated execution produce persistent evidence?

```text
YES — evidenced
```

Runtime `/api/execute` over a real chord programme (HTTP 200,
status `terminated / normal_no_transitions`) produced:

```text
trace_artefact = outputs/traces/al5wp2-evidence-journey-chord-20261124T235744611481.json
artefact_kind  = chord_run_trace
trace_hashes   = [runtime_canonical_digest]
actor_reference = (the executed chord path)
```

and the artefact is served by the provenance surface:

```text
GET /api/provenance/traces -> HTTP 200
trace_id      = al5wp2-evidence-journey-chord-20261124T235744611481
artefact_kind = chord_run_trace
actor_type    = chord_program
```

Persistence failure is truthful (`trace_artefact: None` +
observability warning; test_r03_evidence_persistence_failure_is_truthful).
Evidence: evidence/execute-response.json, the artefact file (copied
into evidence/), evidence/provenance-traces.json.

## Q-4 — Does the demonstration story contain a complete evidence chain?

```text
YES — evidenced
```

A single continuous operator journey was executed and captured
end-to-end:

```text
start (health: healthy) -> login (token 0600)
  -> execute chord via runtime (200)
  -> chord_run_trace artefact persisted
  -> served by /api/provenance/traces
  -> health/diagnostics/telemetry/performance surfaces consistent
  -> presence live (healthy)
  -> registry truthful exit codes (export/merge 501 -> exit 1;
     snapshot -> exit 0)
  -> stop (exit 0) -> process exit -> port closed
```

Every displayed value in the journey traces to a captured runtime
response. No undocumented intervention was required at any step.

## Q-5 — Were state-truthfulness discrepancies corrected without capability loss?

```text
YES — evidenced
```

| Defect | Correction | Capability effect |
|----------|-------------|-------------------|
| R-04 activity counter overstated | `active_execution_count()` across health/diagnostics/telemetry/presence-node | IMPROVED — completed records retained as performance evidence (`performance.py` untouched) |
| R-05 registry exit-0-on-error | exit 1 on structured error payloads | IMPROVED — snapshot success path unchanged |
| R-06 inspect vs execution mismatch | stdlib resolution scope surfaced with truthful `resolution_note` | IMPROVED — nothing folded or invented |
| R-07 stale presence + mutation-on-read | live health_status; stored snapshot never mutated | IMPROVED |
| R-09/R-10 narrative defects | truthful-absence annotations; corrected `--endpoint` placement | UNCHANGED |

## Q-6 — Does the corrected estate satisfy AL3-P12 non-regression?

```text
YES — evidenced
```

```text
IMPROVED    7
UNCHANGED   3
REDUCED     0
```

No escalation trigger fired. Non-regression suites: 147
operator/security/authorisation/token/performance/telemetry/fabric
tests + 247 HITL tests, all passing post-correction. Zero deletions
(AL3-P6); no archive actions arose (AL3-P7/P13 n/a).

## Q-7 — Can Alpha Readiness be upgraded from READY WITH RISKS to READY?

The executor presents the evidence; the upgrade is an Authority
determination. The evidence position:

```text
The four HIGH findings that produced READY WITH RISKS
(R-01, R-02, R-03, R-08 per AD-AL5-WP1-REVIEW-01 §5)
are each corrected with Before/Correction/Verification/Outcome
evidence and a proving test.

No new HIGH-severity finding was introduced during WP-2.

The §7 demonstration-readiness gate items are each evidenced
(see §2 below).
```

Residual recorded findings (R-11..R-16, out of scope, untouched)
remain bounded and dispositioned in the WP-1 risk register; the
R-15 `_error_payload` recursion defect remains live code, avoided
by the new shutdown error paths but not corrected.

---

# 2. Demonstration Readiness Gate (Commission §7)

| Gate item | Evidence |
|------------|----------|
| Operator can start the estate | J-1: hermetic start, health healthy, no intervention |
| Operator can authenticate | J-2: login exit 0, token 0600; unauthenticated probe -> 401 enforced |
| Operator can execute workloads | J-3: runtime `/api/execute` -> 200, terminated, evidence persisted |
| Operator can observe evidence | J-3/J-4: trace artefact served by provenance; telemetry/performance/diagnostics consistent and truthful |
| Operator can stop the estate | J-7 ×2: stop exit 0, process exits, port closes |

```text
GATE: no failed item. All five evidenced.
```

---

# 3. Formal Findings — Executor Evidence Mapping

| Finding | Question | Evidence basis |
|----------|----------|----------------|
| F-29 | Q-1 | stop.out, stop2.out; R-01 proving tests |
| F-30 | Q-2 | process-exit + connection-refused ×2; R-02 proving tests |
| F-31 | Q-3 | execute-response.json, trace artefact, provenance-traces.json; R-03 proving tests |
| F-32 | Q-5 | diagnostics/telemetry/presence/registry captures; R-04..R-07 proving tests |
| F-33 | Q-4/Q-5 | corrected docs verified in place; live behaviour matches docs (J-5, J-7) |
| F-34 | Q-6 | Capability Ledger 7/3/0; 391 non-regression tests green |
| F-35 | Q-4 | complete evidence chain, 13 captures |
| F-36 | Q-7 | Authority determination; evidence presented above |

---

# 4. Commit Control Input (Commission §9)

The §8 restriction (AD-AL5-WP1-REVIEW-01) is still honoured: nothing
committed. The Authority's COMMIT AUTHORISED / COMMIT DEFERRED
decision is presented with the following working-tree picture
(54 entries total):

## Candidate commit content

```text
Code corrections (10 modified):
  sutarti/cli/client.py            R-01 shutdown client
  sutarti/cli/main.py              R-01/R-02/R-05 start-stop-registry
  sutarti/runtime/core.py          R-03/R-04
  sutarti/web/api.py               R-02/R-04/R-07
  sutarti/web/telemetry.py         R-04
  chorais/cli/cognition_integration.py  R-06
  docs/cli/sutarti/stop.md         R-02/R-10
  docs/cli/sutarti/registry.md     R-09
  docs/cli/sutarti/index.md        R-09
  docs/user/sutarti/01-getting-started.md  R-08/R-09

Proving tests (1 new):
  tests/unit/test_al5wp2_corrections.py

Evidence estates (new, untracked):
  .fugue/history/DEMO-ALIGNMENT/DEMO-AL-5/     session log + authority record
  tests/results/DEMO-ALIGNMENT/DEMO-AL-5/      WP-1 + WP-2 bundles
```

## Items requiring an Authority ruling at commit time

```text
1. chorais/web/static/ — 28 tracked files of SvelteKit build
   churn from the WP-1 E-BUILD gate (12 deletions of old hashed
   bundles + regenerated assets). Legitimate build output; include
   or exclude at Authority discretion. Never reverted.
2. Known untracked noise — AUDIT_SUMMARY.txt, FINAL_VERIFICATION.txt,
   _diag_golden.py, activate.sh, artefacts.txt, audit.jsonl,
   cognition-existing.txt, doc-files.txt, documentation-files.txt,
   sky_blue.json, uv.lock, vis.json — recommended exclusion
   (per standing practice).
3. outputs/traces/ journey artefact — git-ignored location; a copy
   is preserved in the evidence bundle, so no git action needed.
```

No push authority is assumed. The user pushes manually.

---

# 5. Executor Statement

```text
The corrective work package is complete, proven and evidenced.
The estate is more truthful, more aligned, and no less capable
than when AL5-WP2 opened.

The readiness upgrade, the tranche decision, and the commit
decision are Authority determinations and are not made here.
```

---
END OF REVIEW INPUT PACKAGE
