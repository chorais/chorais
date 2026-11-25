# AL5-WP2 COMPLETION RECORD
## Demonstration Readiness Corrections

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP2 Demonstration Readiness Corrections
**Commission:** AL5-WP2-COMMISSION-01
**Authority Model:** FM-M7 (delegated completion)
**Status:** COMPLETE — submitted for AL5-WP2 Completion Review

---

# 1. Completion Statement

AL5-WP2 was commissioned to resolve the minimum set of findings
required to move the programme from `READY WITH RISKS` toward
`READY` for Alpha Demonstration.

The work package is complete. Every commissioned correction was
implemented, proven by test, and verified by live journey rerun.

```text
AL5-WP-2 = COMPLETE (under FM-M7 delegated authority)
```

This record exercises delegated completion authority only. The
Completion Review, the readiness determination and any tranche-level
decision remain Authority acts.

---

# 2. Commission Criteria Check

## Completion Criteria (Commission §7)

| Criterion | Result |
|------------|--------|
| All acceptance criteria pass | YES — `AL5-WP2-ACCEPTANCE.md` |
| Shutdown journey passes | YES — J-7, two lifetimes |
| Runtime evidence parity passes | YES — J-3 |
| State-truthfulness corrections verified | YES — J-4, J-5, J-6 |
| Documentation aligned | YES — C-A3, C-C5, C-C6 |
| Validation evidence recorded | YES — `AL5-WP2-EVIDENCE.md` |

## §8 Commit Restriction

No commit of the AL5-WP1 validation estate or the AL5-WP2
correction estate has been made. The full corrected estate remains
in the working tree, uncommitted, awaiting explicit Authority
instruction. Push authority remains reserved.

---

# 3. Estate Summary

## 3.1 Code corrections

| File | Correction |
|--------|------------|
| `sutarti/cli/client.py` | `shutdown()` direct authority-path shutdown client |
| `sutarti/cli/main.py` | `_cmd_stop` direct shutdown; `_cmd_registry` truthful exit codes; `_cmd_start` explicit uvicorn server handle |
| `sutarti/web/api.py` | shutdown handler terminates uvicorn server; presence live health (no mutation-on-read); diagnostics/summary/presence-node use `active_execution_count()` |
| `sutarti/runtime/core.py` | `active_execution_count()` helper; `get_health()` truthful count; `_execute_via_chorais()` persists chord run evidence truthfully |
| `sutarti/web/telemetry.py` | `_execution_state()` active count from runtime helper |

## 3.2 Documentation corrections

| File | Correction |
|--------|------------|
| `docs/cli/sutarti/stop.md` | graceful-exit semantics; `--endpoint` placement |
| `docs/cli/sutarti/registry.md` | truthful-absence annotations; Runtime Status Summary |
| `docs/cli/sutarti/index.md` | registry subcommand annotations; export example removed |
| `docs/user/sutarti/01-getting-started.md` | stop process-exit note; workflow truthful-absence notes |
| `docs/guides/distributed-execution.md` | inspected — no false claim; no edit required |

## 3.3 Tests

| File | Purpose |
|--------|---------|
| `tests/unit/test_al5wp2_corrections.py` | 20 proving tests, one set per finding |

---

# 4. Readiness Posture (Executor Assessment)

The WP-1 confidence posture was:

```text
Technical      HIGH
Operator       MEDIUM
Demonstration  MEDIUM
Governance     HIGH
Readiness      READY WITH RISKS
```

With the WP-2 evidence:

```text
Technical      HIGH      (unchanged — suites green, no regressions)
Operator       HIGH      (upgraded — shutdown, registry and presence
                           journeys now complete and truthful)
Demonstration  HIGH      (upgraded — runtime evidence parity proven
                           end-to-end, state surfaces truthful)
Governance     HIGH      (unchanged — authority enforcement verified,
                           truthful absence preserved)
```

Executor assessment:

```text
The four HIGH validation findings that produced READY WITH RISKS
are corrected with captured evidence and proving tests. No new
HIGH-severity finding was introduced. The executor assessment is
that the estate now supports an ALPHA READINESS determination of
READY, with the residual risk register items (R-11..R-16, excluding
corrected scope) remaining recorded, bounded and out of scope.
```

The formal readiness determination is an Authority act and is not
made here.

---

# 5. Residual Items Routed to Authority

```text
R-11..R-16  remain recorded in the WP-1 risk register, out of
            scope, untouched. R-15 (the _error_payload recursion
            defect at sutarti/cli/client.py:35) remains live code;
            the new shutdown() error paths deliberately avoid it.
```

No successor capability candidates were opened by this work package.

---

# 6. Provenance Chain

```text
AD-AL5-WP1-REVIEW-01        -> findings validated
AL5-WP2-COMMISSION-01       -> this work package commissioned
AL5-WP2-CORRECTIONS.md      -> correction record (this bundle)
AL5-WP2-EVIDENCE.md         -> evidence bundle (this bundle)
AL5-WP2-CAPABILITY-LEDGER.md-> non-regression ledger (this bundle)
AL5-WP2-ACCEPTANCE.md       -> acceptance record (this bundle)
AL5-WP2-COMPLETION.md       -> this record
NEXT AUTHORITY EVENT        -> AL5-WP2 Completion Review
```

---
END OF COMPLETION RECORD
