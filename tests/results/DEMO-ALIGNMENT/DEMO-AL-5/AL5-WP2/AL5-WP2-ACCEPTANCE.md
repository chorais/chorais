# AL5-WP2 ACCEPTANCE RECORD
## Demonstration Readiness Corrections

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP2 Demonstration Readiness Corrections
**Commission:** AL5-WP2-COMMISSION-01
**Status:** COMPLETE — all acceptance criteria evaluated PASS

---

# 1. Acceptance Criteria Review

## AC-1 — R-01 corrected

```text
PASS
```

Stop journey rerun twice: exit 0, structured `shutting_down`
payload. Before: exit with 404 `Peer node local not found`.
Evidence: `AL5-WP2-EVIDENCE.md` J-7, `evidence/stop.out`,
`evidence/stop2.out`; proving tests R-01.

## AC-2 — R-02 corrected

```text
PASS
```

Server process exits on shutdown; port closes (connection refused).
TestClient-hosted apps unaffected (no-op verified by proving test).
Evidence: J-7, proving tests R-02.

## AC-3 — R-03 corrected

```text
PASS
```

Runtime `/api/execute` persists a `chord_run_trace` artefact with
`runtime_canonical_digest`, truthful actor reference, and the
artefact is served by `/api/provenance/traces`. Persistence failure
is truthful (`trace_artefact: None` + observability warning), never
fabricated. Evidence: J-3 and captured artefact; proving tests R-03.

## AC-4 — R-04 through R-10 dispositioned

```text
PASS
```

| Finding | Disposition |
|----------|-------------|
| R-04 | Corrected — all four surfaces report genuinely-running count (J-4) |
| R-05 | Corrected — truthful exit codes (J-5) |
| R-06 | Corrected — inspection resolves executed personas |
| R-07 | Corrected — live health_status, no mutation-on-read (J-6) |
| R-08 | Corrected — docs match runtime |
| R-09 | Corrected — truthful-absence annotations (J-5) |
| R-10 | Corrected — working `--endpoint` placement |

R-11..R-16 untouched per commission §3 (recorded in
`AL5-WP2-CORRECTIONS.md` §5).

## AC-5 — No capability regression introduced

```text
PASS
```

Capability ledger: 7 IMPROVED, 3 UNCHANGED, 0 REDUCED
(`AL5-WP2-CAPABILITY-LEDGER.md`). Non-regression suites:
147 + 247 passing. Performance-surface evidence (retained completed
records) preserved by design.

## AC-6 — Validation evidence captured

```text
PASS
```

13 captured files under `evidence/`, 20 proving tests, 391
non-regression tests, full journey transcripts in
`AL5-WP2-EVIDENCE.md`.

## AC-7 — Rerun of affected demonstration journeys passes

```text
PASS
```

Affected journeys rerun live on the hermetic estate:

| Journey | WP-1 Result | WP-2 Rerun |
|----------|--------------|-------------|
| Startup | PASS | PASS |
| Authentication | PASS | PASS (incl. 401 on unauthenticated probe) |
| Runtime evidence | FAIL (R-03) | PASS |
| Health/execution counts | FAIL (R-04) | PASS |
| Registry CLI | FAIL (R-05) | PASS |
| Presence | FAIL (R-07) | PASS |
| Shutdown | FAIL (R-01, R-02) | PASS (twice) |
| Telemetry / performance surfaces | PASS | PASS |

## AC-8 — Confidence assessment can be upgraded or confirmed

```text
PASS
```

The four HIGH findings that drove `READY WITH RISKS` (R-01, R-02,
R-03, R-08 per WP-1, with R-04..R-10 state-truthfulness items
supporting operator/demonstration confidence) are corrected with
captured evidence and proving tests. The confidence assessment can
be upgraded from `READY WITH RISKS` toward `READY` on the corrected
surfaces; the formal readiness determination remains an Authority
act. Supporting evidence: `AL5-WP2-COMPLETION.md` §4.

---

# 2. Constraint Compliance

| Constraint | Result |
|------------|--------|
| No fabricated producer introduced | CONFIRMED — every rendered value traces to runtime state, recorded evidence, or truthful absence |
| No fabricated evidence introduced | CONFIRMED — J-3 artefact is a genuine runtime product |
| No source deletion (AL3-P6) | CONFIRMED — zero deletions |
| Archive routing (AL3-P7) | N/A — no retirement disposition arose |
| Non-regression (AL3-P12) | CONFIRMED — 0 REDUCED |
| Restoration guarantee (AL3-P13) | N/A — no archive actions |
| Completion over retrenchment (AL3-P14) | CONFIRMED — R-03/R-06 completed capability rather than lowering narrative |
| Out-of-scope R-11..R-16 untouched | CONFIRMED — incl. deliberate avoidance of the R-15 `_error_payload` recursion path |

---

# 3. Acceptance Determination

All commissioned acceptance criteria pass. The work package is
submitted for FM-M7 delegated completion under
`AL5-WP2-COMPLETION.md`.

---
END OF ACCEPTANCE RECORD
