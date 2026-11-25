# AL5-WP1-RISK-REGISTER — Runtime Alignment Risk Register

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP1 Demonstration Validation
**Commission:** AL5-WP1-COMMISSION-01
**Structure:** AD-DEMO-AL3-OPEN-01-A2 (risk categories RTA-1..RTA-9, severity and disposition scales)
**Controls:** DA-P1 · AL3-P6 · AL3-P7 · AL3-P12 · AL3-P13
**Status:** COMPLETE — all findings dispositioned, none resolved by mutation

Per the commission (§11 Record First, Fix Second) no finding was fixed during
validation. Every finding below carries an explicit disposition for successor
authority consideration.

---

## 1. Register

### R-01 — Shutdown CLI misroute

```text
ID:            R-01
Capability:    Runtime shutdown (sutarti stop)
Risk Category: RTA-1 Runtime Misalignment / RTA-5 Narrative Misalignment
Description:   sutarti stop proxies POST /api/shutdown through the mesh peer
               proxy (peer_node_id="local"); standalone mode has no peer
               registry entry, so the command fails with 404 "Peer node local
               not found" and the runtime keeps running.
Evidence:      evidence/e-live-2-stop-output.txt; sutarti/cli/main.py:679-701
Runtime Path:  CLI stop → _authed_client → proxy_request("local") → 404
Severity:      HIGH
Likelihood:    CERTAIN (every standalone invocation)
Disposition:   CORRECT (deferred to successor correction authority)
Owner:         Programme Authority
Destination:   Successor correction work package
```

### R-02 — Shutdown endpoint is state-only

```text
ID:            R-02
Capability:    Runtime shutdown (POST /api/shutdown)
Risk Category: RTA-3 Evidence Misalignment / RTA-1
Description:   The governed shutdown endpoint flips health_status to
               "shutting_down" but never terminates the server process; the
               code comment acknowledges the background-task shutdown is
               unimplemented. Health remains served indefinitely.
Evidence:      evidence/e-live-2-direct-shutdown.txt;
               evidence/e-live-2-after-shutdown.txt; sutarti/web/api.py:937-950
Severity:      HIGH
Likelihood:    CERTAIN
Disposition:   CORRECT (deferred to successor correction authority)
Owner:         Programme Authority
Destination:   Successor correction work package (paired with R-01)
```

### R-03 — Runtime-mediated execution leaves no persistent evidence

```text
ID:            R-03
Capability:    Governed execution evidence (sutarti exec)
Risk Category: RTA-3 Evidence Misalignment
Description:   A composition executed through the live runtime completes
               successfully (3 stages, full in-response observability trace,
               0 policy violations) but persists NO trace artefact: the
               provenance corpus was unchanged before and after two
               executions. Contrast: CLI-direct chord run persists a
               11.7 KB chord_run_trace by default. The "demonstrated path =
               executed path = recorded evidence" chain breaks for the
               runtime-mediated path.
Evidence:      evidence/e-live-exec-basic-chord.txt;
               evidence/e-live-provenance-traces-post-exec.json (151 traces,
               newest pre-exec); e-cli-run-basic.txt (artefact persisted)
Severity:      HIGH
Likelihood:    CERTAIN
Disposition:   CORRECT / CAPABILITY COMPLETION (deferred — this is the
               AL:3 Q2 Chord evidence-parity concern resurfacing at the
               runtime-exec path, not a new capability gap)
Owner:         Programme Authority
Destination:   Successor capability-completion authority
```

### R-04 — Health active_executions accumulates across completed runs

```text
ID:            R-04
Capability:    Runtime health surface
Risk Category: RTA-3 Evidence Misalignment
Description:   /api/health active_executions increments per execution but
               never decrements: 0 → 1 → 2 across two COMPLETED executions,
               while /api/performance/summary correctly reports active: 0.
               Two governed surfaces disagree on the same runtime fact.
Evidence:      evidence/e-live-health-post-exec.json;
               evidence/e-live-health-post-exec-2.json;
               evidence/e-live-performance-post-exec.json
Severity:      MEDIUM
Likelihood:    CERTAIN
Disposition:   CORRECT (deferred)
Owner:         Programme Authority
Destination:   Successor correction work package
```

### R-05 — Registry CLI exits 0 on truthful-absence errors

```text
ID:            R-05
Capability:    Registry CLI (export, merge)
Risk Category: RTA-5 Narrative Misalignment / RTA-8 Demonstration Drift
Description:   sutarti registry export/merge print a 501 truthful-absence
               error envelope but exit 0 — shell scripts and demonstrations
               read success. Contrast: sutarti stop exits 1 on failure.
Evidence:      evidence/e-cli-registry-export.txt;
               evidence/e-cli-registry-merge.txt
Severity:      MEDIUM
Likelihood:    CERTAIN
Disposition:   CORRECT (deferred)
Owner:         Programme Authority
Destination:   Successor correction work package
```

### R-06 — Persona registry introspection shows empty while persona executes

```text
ID:            R-06
Capability:    Chorais cognition persona registry
Risk Category: RTA-9 Runtime Unknown
Description:   cognition inspect personas returns entry_count 0, yet
               cognition run resolves and executes analyst@1.0.0 and
               persists evidence. The inspection surface does not reflect
               the executing persona source.
Evidence:      evidence/e-cli-cognition-personas.txt;
               evidence/e-cli-cognition-run-default.txt
Severity:      MEDIUM
Likelihood:    CERTAIN
Disposition:   CORRECT (deferred — classify or align inspection surface)
Owner:         Programme Authority
Destination:   Successor correction work package
```

### R-07 — Presence renders stale initializing state

```text
ID:            R-07
Capability:    Presence surface
Risk Category: RTA-3 Evidence Misalignment
Description:   /api/presence reports health_status "initializing" while
               /api/health reports "healthy" for the same node — a stale
               snapshot rather than fabricated data.
Evidence:      evidence/e-live-presence.json vs evidence/e-live-1-health.json
Severity:      MEDIUM
Likelihood:    CERTAIN (post-startup)
Disposition:   CORRECT (deferred)
Owner:         Programme Authority
Destination:   Successor correction work package
```

### R-08 — Documentation claims working shutdown (4 files)

```text
ID:            R-08
Capability:    Operator documentation
Risk Category: RTA-5 Narrative Misalignment
Description:   docs/cli/sutarti/index.md, stop.md,
               docs/user/sutarti/01-getting-started.md,
               docs/guides/distributed-execution.md all document sutarti
               stop as gracefully shutting down the runtime. Observed: R-01/R-02.
Evidence:      AL5-WP1-NARRATIVE-REVIEW.md X-01
Severity:      HIGH (as narrative consequence of R-01/R-02)
Likelihood:    CERTAIN
Disposition:   CORRECT after R-01/R-02 (narrative follows runtime fix)
Owner:         Programme Authority
Destination:   Successor correction work package
```

### R-09 — Documentation claims working registry export/merge

```text
ID:            R-09
Capability:    Registry documentation
Risk Category: RTA-5 Narrative Misalignment
Description:   docs/cli/sutarti/registry.md and index.md document export and
               merge as working subcommands; the runtime truthfully returns
               501 under AD-DEMO-AL2-COMPOSITE-01 Q4.
Evidence:      AL5-WP1-NARRATIVE-REVIEW.md X-02;
               evidence/e-cli-registry-export.txt
Severity:      MEDIUM
Likelihood:    CERTAIN
Disposition:   CORRECT (narrative) — align docs to truthful absence, or
               implement under separate capability authority
Owner:         Programme Authority
Destination:   Successor correction work package
```

### R-10 — `--endpoint` placement variance

```text
ID:            R-10
Capability:    CLI global options
Risk Category: RTA-8 Demonstration Drift
Description:   --endpoint is accepted only as a global flag (before the
               subcommand); docs examples (e.g. stop.md "sutarti stop
               --endpoint http://127.0.0.1:9090") place it after the
               subcommand and fail with "unrecognized arguments".
Evidence:      evidence/server-startup.log (first attempt);
               AL5-WP1-NARRATIVE-REVIEW.md P-01
Severity:      LOW
Likelihood:    LIKELY (first-time operators)
Disposition:   CORRECT (narrative) (deferred)
Owner:         Programme Authority
Destination:   Successor correction work package
```

### R-11 — Browser-level e2e not exercised

```text
ID:            R-11
Capability:    Presence SPA end-to-end
Risk Category: RTA-9 Runtime Unknown
Description:   The Presence build was validated (E-BUILD PASS) but
               browser-level rendering was not exercised: Playwright e2e is
               infra-dependent and was dispositioned out of the offline
               validation environment per the validation plan.
Evidence:      evidence/e-build-presence.txt; AL5-WP1-VALIDATION-PLAN.md
Severity:      LOW
Likelihood:    N/A (scope)
Disposition:   DEFER — networked demonstration environment
Owner:         Programme Authority
Destination:   Networked demonstration scenario
```

### R-12 — External provider dependency (Ollama demo kit)

```text
ID:            R-12
Capability:    examples/demo six-beat kit; sky_blue.chord
Risk Category: RTA-9 Runtime Unknown
Description:   Declares external provider 192.168.68.86:11434 (Ollama); not
               executed under offline containment. Any demo utilising the kit
               requires that host to be reachable.
Evidence:      examples/demo/README.md; examples/chord/sky_blue.chord
Severity:      LOW
Likelihood:    N/A (scope)
Disposition:   DEFER — external-dependency scenario
Owner:         Programme Authority
Destination:   Networked demonstration scenario
```

### R-13 — Provenance default page size hides majority of corpus

```text
ID:            R-13
Capability:    Provenance surface
Risk Category: RTA-9 Runtime Unknown
Description:   GET /api/provenance/traces defaults to limit=100 while the
               corpus holds 151 traces; a default operator view silently
               shows 100. Pagination (limit/offset) is supported and the
               total is declared, so this is presentation posture, not
               fabrication.
Evidence:      evidence/e-live-provenance-traces.json (100) vs
               evidence/e-live-provenance-traces-full.json (151)
Severity:      LOW
Likelihood:    CERTAIN (default view)
Disposition:   ACCEPT (recorded; pagination exists and total is surfaced)
Owner:         Programme Authority
Destination:   Recorded observation
```

### R-14 — Operator seeding footgun: trailing newline in admin.pass

```text
ID:            R-14
Capability:    Operator credential seeding
Risk Category: RTA-9 Runtime Unknown
Description:   AdminPasswordFile reads the credential file verbatim; a
               trailing newline makes bcrypt.checkpw fail silently
               ("Invalid credentials") with no diagnostic hint. Real
               deployments generate the file themselves (no newline), so
               this bites only hand-seeded estates — as this validation's
               first seeding attempt did.
Evidence:      Session record; sutarti/web/security.py:482-502
Severity:      LOW
Likelihood:    POSSIBLE (manual seeding only)
Disposition:   ACCEPT (recorded; consider tolerant parsing or a seeding
               hint in successor work)
Owner:         Programme Authority
Destination:   Recorded observation
```

### R-15 — Carried defects from discovery (unchanged, untriggered)

```text
ID:            R-15
Capability:    CLI error handling / test hygiene
Risk Category: RTA-9 Runtime Unknown
Description:   (a) sutarti/cli/client.py:35 recursive _error_payload fallback
               in the non-HTTPStatusError branch; (b) orphaned vitest-style
               specs tests/presence.spec.ts, tests/darkmode_chaos.spec.ts
               with no vitest runner in presence/. Neither triggered during
               live validation.
Evidence:       AL5-WP1 discovery reports (pre-execution)
Severity:      LOW
Likelihood:    POSSIBLE
Disposition:   DEFER — carried to successor correction intake
Owner:         Programme Authority
Destination:   Successor correction work package
```

### R-16 — Environmental: unrelated Sutarti server on port 8377

```text
ID:            R-16
Capability:    Host environment
Risk Category: RTA-9 Runtime Unknown
Description:   A Sutarti server (PID 27267, endpoint :8377) predating this
               validation was observed running on the host. It was not
               started, used, or stopped by AL5-WP1.
Evidence:      pgrep capture in session record
Severity:      INFORMATIONAL
Disposition:   ACCEPT — outside validation scope; flagged to operator
Owner:         Operator
Destination:   Operator awareness
```

---

## 2. Heatmap

### Runtime alignment (68-capability inventory remains the AL:3 baseline; this register covers validation-delta findings only)

```text
Aligned Count:     13 surfaces/journeys validated aligned
Partial Count:      4 (P-01..P-04 narrative variances)
Misaligned Count:   2 material narrative mismatches (X-01, X-02)
Unknown Count:      2 scoped-out domains (R-11, R-12)
```

### Severity

```text
Critical Risks:  0
High Risks:      4  (R-01, R-02, R-03, R-08)
Total Risks:    16
```

### Disposition summary

```text
CORRECT (deferred):   9   (R-01..R-07, R-09, R-10)
DEFER:                3   (R-11, R-12, R-15)
ACCEPT (recorded):    3   (R-13, R-14, R-16)
RESOLVED in WP-1:     0   (per commission — Record First, Fix Second)
```

All four HIGH findings are **dispositioned** (recorded with named successor
destinations), satisfying commission AC-9. None was silently accepted.

## Provenance

- Evidence bundle: `AL5-WP1-DEMONSTRATION-EVIDENCE.md`
- Narrative classifications: `AL5-WP1-NARRATIVE-REVIEW.md`
- Risk structure authority: AD-DEMO-AL3-OPEN-01-A2
