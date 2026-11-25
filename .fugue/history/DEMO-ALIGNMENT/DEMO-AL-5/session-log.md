# DEMO-AL:5 Demonstration Validation — Tranche Session Log

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation (OPENED 2026-11-24, combined act
AD-AL3-CLOSE-01 + AD-DEMO-AL5-OPEN-01 Part II — see
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL3-CLOSE-01-AND-AD-DEMO-AL5-OPEN-01.md`)
**Record:** executor recording act only; FM-M7 Fugue-Fast Methodology

---

## §1 — AL5-WP1 Commission Receipt (2026-11-24)

### Authority Record

Commissioning act AL5-WP1-COMMISSION-01 received and filed verbatim at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AL5-WP1-COMMISSION-01.md`.

Note on lifecycle: AL5-WP1 was first commissioned by the combined act
(AD-DEMO-AL5-OPEN-01 Part III). This act restates and expands the commission
(9 deliverables including DEMONSTRATION-SCENARIOS, NARRATIVE-REVIEW and
RISK-REGISTER; AC-1..AC-12; canonical scenarios DS-1..DS-6; demonstration
evidence requirement prohibiting "trust me" validation). The expanded act
governs where the two differ.

### Commission Parameters (governing)

- **Mission:** Validation, not capability. Prove `Narrative = Demonstration =
  Runtime Reality` for all demonstration-critical surfaces.
- **Streams:** A operator journeys (Sutarti ops, Chord authoring/execution,
  governance, registry, fabric, telemetry & performance); B runtime evidence
  (Presence, Registry, Telemetry, Performance, authority surfaces, execution
  evidence); C narrative validation (CLI docs, walkthroughs, show-and-tell
  scripts, narrative materials, examples); D demonstration exercise (Chorais,
  Chord, Sutarti, Lattice fabric visualisation, authority & governance,
  distributed fabric behaviour); E confidence assessment (technical, operator,
  demonstration, governance, recovery).
- **Canonical scenarios:** DS-1 Operator Startup Journey · DS-2 Chord
  Authoring and Execution · DS-3 Registry and Fabric Visibility · DS-4
  Telemetry and Performance Review · DS-5 Authority & Governance Exercise ·
  DS-6 Lattice / Distributed Fabric Story (where technically available).
- **Evidence requirement:** every validated scenario produces Evidence /
  Outcome / Observed Behaviour / Issues Found / Disposition. "Trust me"
  validation prohibited.
- **Acceptance:** AC-1..AC-12 (expanded from the Part III AC-1..AC-8 — adds
  AC-3 scenarios, AC-9 HIGH-finding disposition, AC-10 no deletion breach,
  AC-11 no capability regression, AC-12 demonstrated estate = actual estate).
- **Constraint:** prefer Evidence / Validation / Observation over
  Implementation; "Record First, Fix Second" unless immediate remediation is
  required to preserve validation integrity.
- **Active controls:** DA-P1, AL3-P6, AL3-P7, AL3-P12, AL3-P13.
- **Completion posture:** one of READY FOR ALPHA DEMONSTRATION or NOT READY —
  with evidence; "We know exactly what can be demonstrated, what cannot yet be
  demonstrated, and why."

### Executor Actions

- Commission act filed verbatim.
- Tranche session log opened (this file).
- Work-package estate directory established:
  `tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP1/`.
- Beginning execution: estate discovery first (AL:3 runtime-alignment baseline
  consumed as entry inventory per SI-1), then validation plan, then streams.

**NEXT AUTHORITY EVENT:** AL5-WP1 Demonstration Validation Review.

---

## §2 — AL5-WP1 Execution and Completion (2026-11-24)

### Authority Receipt

- AL5-WP1 EXECUTION CHECKLIST (FM-M7 Execution Operations Sheet) received
  and followed: execution order E-LIVE → E-CLI → E-BUILD → E-STATIC →
  E-TEST → Confidence Assessment; "Record First, Disposition Second, Fix
  Only If Necessary" honoured throughout — no finding was fixed during WP-1.

### Execution Summary

- **E-LIVE** (hermetic runtime, `HOME=/tmp/al5wp1/home`, endpoint 18099,
  cwd repo root): 8 operator journeys — 7 PASS, 1 FAIL (Shutdown).
  Startup, auth (deny-by-default + governed token + CLI login/0600 store),
  registry (truthful 501s with authority citations), presence, telemetry,
  performance all validated live. Shutdown FAILED: `sutarti stop` → 404
  peer-proxy misroute; governed `POST /api/shutdown` sets state but never
  terminates the process (R-01/R-02). Runtime-mediated exec completes but
  persists no trace artefact (R-03); `/api/health` `active_executions`
  accumulates across completed runs (R-04).
- **E-CLI**: chord visualise/test/run/lint/fmt/explain/inspect(×4)/
  inheritance(×2) all PASS; `chord run` persisted a 11,713-byte
  `chord_run_trace`; `chorais cognition run` executed `analyst@1.0.0` and
  persisted a 111,520-byte trace (inspection-surface variance R-06).
  Registry snapshot PASS; export/merge truthful-501 with exit-0-on-error
  variance (R-05).
- **E-BUILD**: presence `npm run build` exit 0, bundle → `chorais/web/static/`.
- **E-STATIC**: 9 MATCH / 4 PARTIAL / 2 MISMATCH. MISMATCHes: shutdown
  semantics documented as working in 4 files (R-08); registry export/merge
  documented as working in 2 files (R-09). AL:3 Track C narrative
  corrections verified holding (no regression).
- **E-TEST**: 200 invariant + 7 fastlane + 80 operator-live + 17 HITL-2 =
  **304 passed, 0 failed**.
- **Confidence**: Technical HIGH · Operator MEDIUM · Demonstration MEDIUM ·
  Governance HIGH · **ALPHA READINESS: READY WITH RISKS** (risks named,
  bounded, recorded — R-01..R-16).

### Records Produced

- 10 deliverables in `tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP1/`
  (Validation Plan, E-LIVE gate, Operator Journeys, Demonstration
  Scenarios, Demonstration Evidence, Narrative Review, Risk Register,
  Confidence Assessment, Acceptance, Completion) + 63-file evidence bundle.
- Findings: 0 Critical / 4 High / 7 Medium / 4 Low / 1 Informational —
  all dispositioned (9 successor-correction, 3 networked-demo deferral,
  3 recorded observation, 0 fixed in WP-1).
- Capability ledger: UNCHANGED (validation read-only for capability;
  AL3-P12 gate holds, no REDUCED entry).

### Completion Determination (FM-M7 delegated)

```text
AL5-WP1 STATUS = COMPLETE
```

All 12 acceptance criteria PASS; completion recorded under delegated
authority. Tranche closure and successor commissioning remain Authority
events. Repository mutations were additive only (2 trace artefacts, presence
build output, WP-1 estate); no deletion (AL3-P6); real `~/.chorais` /
`~/.sutarti` never touched (hermetic redirection throughout).

**NEXT AUTHORITY EVENT:** AL5-WP1 Demonstration Validation Review.

---
## §3 — AL5-WP2 Execution and Completion (2026-11-24)

### Commission Received

AL5-WP2-COMMISSION-01 received: Demonstration Readiness Corrections,
corrective work package scoped to the WP-1 HIGH findings (R-01, R-02,
R-03, R-08) and state-truthfulness set (R-04..R-07, R-09, R-10).
R-11..R-16 out of scope. Commit restriction active (§8): no commit of
the WP-1 estate until WP-2 = COMPLETE; even then commit only on
explicit user instruction.

### Execution Summary

Three correction groups executed against the working tree (no commit):

- **Group A — Shutdown Journey (R-01, R-02, R-08):** stop command now
  POSTs `/api/shutdown` directly (no cluster-proxy misroute); shutdown
  handler sets `uvicorn_server.should_exit` via a server handle stored
  at startup; docs corrected (graceful-exit semantics, `--endpoint`
  placement). Live: `sutarti stop` exit 0, process exits, port closes —
  twice, across two server lifetimes. Before: exit with 404
  `Peer node local not found`, process survived.
- **Group B — Runtime Evidence Parity (R-03):** `_execute_via_chorais()`
  now invokes the AL3-WP-3 Stream B evidence writer after chord
  execution; `trace_artefact` recorded in the result; persistence
  failure is truthful (`None` + observability warning, never fabricated).
  Live: `/api/execute` over a real chord produced a `chord_run_trace`
  artefact with `runtime_canonical_digest`, served by
  `/api/provenance/traces` (HTTP 200).
- **Group C — State Truthfulness (R-04..R-07, R-09, R-10):**
  `active_execution_count()` helper (completed records retained as
  performance evidence — `performance.py` untouched); health,
  diagnostics, telemetry and presence-node surfaces report the
  genuinely-running count; presence renders live `health_status`
  without mutation-on-read; registry CLI exits 1 on structured error
  payloads; `cognition inspect personas` resolves executed personas;
  registry export/merge docs annotated truthful-absence (501, exit 1)
  with authority citations; `docs/guides/distributed-execution.md`
  inspected — no false claim, no edit required.

### Validation Evidence

- Proving suite `tests/unit/test_al5wp2_corrections.py`: 20/20 passed.
- Non-regression: 147 operator/security/authorisation/token/
  performance/telemetry/fabric tests + 247 HITL tests — all passing.
- Live journey reruns on hermetic estate (127.0.0.1:18099): startup,
  auth (incl. 401 enforcement probe), runtime-evidence, health-count,
  registry, presence, shutdown (×2) — all PASS. 13 capture files in
  `AL5-WP2/evidence/`.
- Out-of-scope R-11..R-16 untouched; the R-15 `_error_payload`
  recursion defect (sutarti/cli/client.py:35) deliberately avoided by
  the new shutdown error paths.

### Records Produced

- 5 deliverables in `tests/results/DEMO-ALIGNMENT/DEMO-AL-5/AL5-WP2/`
  (Corrections, Evidence, Capability Ledger, Acceptance, Completion)
  + 13-file evidence bundle.
- Capability ledger: 7 IMPROVED / 3 UNCHANGED / 0 REDUCED (AL3-P12
  gate holds; delegated authority never suspended).

### Completion Determination (FM-M7 delegated)

```text
AL5-WP2 STATUS = COMPLETE
```

All 8 acceptance criteria PASS; commission §7 completion criteria
met. Executor assessment: the four HIGH findings behind
`READY WITH RISKS` are corrected with evidence; formal ALPHA READINESS
determination remains an Authority act. Tranche DEMO-AL:5 remains
OPEN. No commit made (§8 restriction honoured); corrected estate
sits uncommitted in the working tree awaiting Authority instruction.

**NEXT AUTHORITY EVENT:** AL5-WP2 Completion Review.

---

## §4 — Closure and Programme Review (2026-11-25)

### AL5-WP1 Review (AD-AL5-WP1-REVIEW-01, 2026-11-25)

Issued in-session; filed verbatim 2026-11-25 at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL5-WP1-REVIEW-01.md`
(filing executed under AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01 RN-1; the
ruling was issued 2026-11-25 but not filed at issue — gap recorded in
`DEMO-ALIGNMENT-PROGRAMME-REVIEW.md` §8.1).

```text
AL5-WP1 = ACCEPTED, CLOSED
AC-1..AC-12 = PASS without variance
ALPHA READINESS = READY WITH RISKS
DEMO-AL:5 = REMAINS OPEN
Commit restriction: NO COMMIT for the AL5-WP1 estate (§8)
Successor direction: AL5-WP2 Demonstration Readiness Corrections
```

Four HIGH findings confirmed VALID and routed to corrective execution:
R-01, R-02, R-03, R-08.

### AL5-WP2 Review (AD-AL5-WP2-REVIEW-01, 2026-11-25)

Issued in-session; filed verbatim 2026-11-25 at
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL5-WP2-REVIEW-01.md`
(same RN-1 filing).

```text
AL5-WP2 = ACCEPTED, CLOSED
F-29..F-36 = SATISFIED (8/8)
AC-1..AC-8 = PASS (8/8)
Q-1..Q-7 = YES (7/7)
Capability ledger: 7 IMPROVED / 3 UNCHANGED / 0 REDUCED — AL3-P12
satisfied without escalation
R-15 = CARRIED RISK (bounded, non-blocking)
DEMONSTRATION READINESS GATE = PASSED
ALPHA READINESS = READY
DEMO-AL:5 = COMPLETE, CLOSED
Commit restriction (AD-AL5-WP1-REVIEW-01 §8) = LIFTED; COMMIT AUTHORISED
```

### AL5 Closure

DEMO-AL:5 closed by AD-AL5-WP2-REVIEW-01 §10 with the tranche
objectives (Validation · Confidence Assessment · Corrective Execution ·
Readiness Establishment) complete and no outstanding tranche objective.
Formal closure re-affirmed by the combined act AD-AL3-CLOSE-01 +
AD-DEMO-AL5-OPEN-01 Part I posture and, at programme level, by
AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01 §5 (DEMO-AL:5 = COMPLETE).

### Commit Receipt

Commit restriction lifted by AD-AL5-WP2-REVIEW-01 §11; commit executed
under delegated authority per the standing commit-control posture:

```text
Commit:   b3bdfc2c  "Close DEMO-AL:5: AL5-WP2 demonstration readiness corrections"
Scope:    AL5-WP1 estate + AL5-WP2 estate + corrective code/docs
          + proving tests + session records (103 files)
Excluded: chorais/web/static/ build churn (AD-AL5-WP2-REVIEW-01 §11)
          and the standing noise-file list (§11)
Push:     NOT PERFORMED — push authority reserved; origin remained at
          ae6b8135 ("Open DEMO-AL:5 demonstration validation tranche")
          at receipt of AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01
```

### Programme Review Reference

Programme-level closure readiness review executed under
PROGRAMME-REVIEW-DEMO-ALIGNMENT-01; deliverable
`.fugue/history/DEMO-ALIGNMENT/DEMO-ALIGNMENT-PROGRAMME-REVIEW.md`
(D-1…D-9; closure recommendation YES WITH FUTURE CONCERNS). The
Authority issued **AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01** (2026-11-25,
verbatim: `.fugue/history/DEMO-ALIGNMENT/programme-history/AUTHORITY-AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01.md`):

```text
MISSION ACHIEVED · O-1..O-6 ACHIEVED · CC-1..CC-7 SATISFIED
ALPHA READINESS = READY (adopted as programme terminal state)
DEMO-ALIGNMENT = COMPLETE · CLOSED · HISTORICAL
RN-1..RN-8 normalisation DIRECTED (this §4 records RN-2)
DA-FC-01..19 → Future Concerns & Open Questions Register
```

**NEXT AUTHORITY EVENT:** Future Concerns & Open Questions Register
Opening Determination.

---

*End of session log — DEMO-AL:5 Demonstration Validation.*
