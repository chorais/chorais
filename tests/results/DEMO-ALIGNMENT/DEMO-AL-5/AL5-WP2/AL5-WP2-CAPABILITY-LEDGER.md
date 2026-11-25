# AL5-WP2 CAPABILITY LEDGER
## Demonstration Readiness Corrections

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP2 Demonstration Readiness Corrections
**Control:** AL3-P12 Capability Non-Regression Gate
**Status:** COMPLETE — 7 IMPROVED / 3 UNCHANGED / 0 REDUCED

---

# 1. Gate Statement

AL3-P12 requires, for every correction, archive, classification or
retirement action:

```text
Capability Before
Capability After
Net Capability Change   (IMPROVED | UNCHANGED | REDUCED)
```

A finding of `REDUCED` suspends delegated completion authority and
returns the matter to Authority review.

**No `REDUCED` entry exists in this ledger. Delegated authority was
never suspended.**

---

# 2. Ledger Entries

## L-1 — R-01 stop route correction (C-A1)

```text
Capability Before : operator stop command failed (404 proxy misroute)
Capability After  : operator stop command completes with truthful
                    structured payload and exit codes
Net Change        : IMPROVED
Basis             : evidence/stop.out, stop2.out; proving tests R-01
```

## L-2 — R-02 shutdown termination (C-A2)

```text
Capability Before : shutdown request accepted but server process
                    survived; node could not be stopped via CLI
Capability After  : server exits gracefully on shutdown; port closes
Net Change        : IMPROVED
Basis             : process-exit verification across two server
                    lifetimes; proving tests R-02
```

## L-3 — R-03 runtime evidence parity (C-B1)

```text
Capability Before : runtime-mediated chord execution persisted no
                    evidence artefact (CLI path only)
Capability After  : runtime path persists chord_run_trace artefact
                    with runtime_canonical_digest, served by
                    /api/provenance/traces
Net Change        : IMPROVED
Basis             : evidence/execute-response.json, trace artefact,
                    provenance-traces.json; proving tests R-03
```

## L-4 — R-04 execution-count truthfulness (C-C1)

```text
Capability Before : health/diagnostics/telemetry/presence-node
                    overstated activity (counter accumulated
                    completed executions)
Capability After  : all four surfaces report genuinely-running
                    count; completed records retained as
                    performance evidence
Net Change        : IMPROVED
Basis             : evidence/diagnostics.json, telemetry.json;
                    proving tests R-04; performance-surface suite
                    still green (evidence preserved)
```

## L-5 — R-05 registry exit codes (C-C2)

```text
Capability Before : registry CLI exited 0 on error payloads;
                    scripts could not detect failure
Capability After  : exit 1 on structured error payloads; success
                    paths unchanged (snapshot exit 0)
Net Change        : IMPROVED
Basis             : evidence/registry-export.out,
                    registry-snapshot.out, registry-merge.out;
                    proving tests R-05
```

## L-6 — R-06 cognition personas inspection (C-C3)

```text
Capability Before : inspect personas showed 0 entries while
                    cognition run executed analyst@1.0.0
Capability After  : inspection resolves and displays stdlib_scope
                    entries (major.minor mapping), truthful
                    resolution_note for hub-registered entries,
                    truthful error when stdlib missing
Net Change        : IMPROVED
Basis             : live verification 2026-11-24; proving tests R-06
```

## L-7 — R-07 presence health truthfulness (C-C4)

```text
Capability Before : presence reported stale initializing state;
                    GET mutated stored snapshot on read
Capability After  : presence reports live runtime health_status;
                    stored snapshot never mutated on read
Net Change        : IMPROVED
Basis             : evidence/presence.json; proving tests R-07
```

## L-8 — R-08 shutdown documentation (C-A3)

```text
Capability Before : docs claimed semantics the runtime did not
                    perform (R-02 gap)
Capability After  : docs match corrected runtime behaviour;
                    capability itself unchanged by this entry
Net Change        : UNCHANGED
Basis             : docs/cli/sutarti/stop.md; J-7 journey match
```

## L-9 — R-09 registry documentation (C-C5)

```text
Capability Before : docs implied export/merge worked; runtime
                    truthfully reports 501 absence
Capability After  : docs state truthful absence with authority
                    citation; capability unchanged (absence is the
                    ratified truthful state)
Net Change        : UNCHANGED
Basis             : docs/cli/sutarti/registry.md,
                    docs/cli/sutarti/index.md,
                    docs/user/sutarti/01-getting-started.md; J-5
```

## L-10 — R-10 `--endpoint` placement documentation (C-C6)

```text
Capability Before : documented example used a placement that
                    argparse rejects
Capability After  : documented placement matches parser semantics;
                    capability unchanged
Net Change        : UNCHANGED
Basis             : docs/cli/sutarti/stop.md; placement used in all
                    live journeys
```

---

# 3. Non-Regression Verification

```text
Proving suite        : 20 passed
Operator suites      : 147 passed (alpha-demo operator-live,
                       security, authorisation, token mechanism,
                       performance surface, telemetry surface,
                       fabric surface)
HITL suites          : 247 passed
REDUCED findings     : 0
Deletions            : 0 (AL3-P6)
Archive actions      : 0 (AL3-P7 n/a)
```

Gate result:

```text
Post-WP2 Capability >= Pre-WP2 Capability   — SUPPORTED BY EVIDENCE
```

---
END OF CAPABILITY LEDGER
