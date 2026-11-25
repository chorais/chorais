# AL5-WP1-CONFIDENCE-ASSESSMENT — Stream E

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:5 Demonstration Validation
**Work Package:** AL5-WP1 Demonstration Validation
**Commission:** AL5-WP1-COMMISSION-01 (§4 Stream E; execution checklist CA-1..CA-5)
**Controls:** DA-P1 · AL3-P6 · AL3-P7 · AL3-P12 · AL3-P13
**Status:** COMPLETE

---

Every score below is evidence-backed; the cited evidence is listed with each
determination. "Evidence outweighs optimism" — scores are capped by the
worst verified observation in their domain.

---

## CA-1 — Technical Confidence

```text
Score: HIGH
```

Basis:

- 304/304 invariant and live-family tests pass (`e-test-invariant-200.txt`,
  `e-test-fastlane.txt`, `e-test-operator-live.txt`, `e-test-hitl2.txt`).
- Presence builds cleanly; static bundle produced (`e-build-presence.txt`).
- All governed API surfaces returned truthful, evidence-derived payloads
  live (`e-live-*.json`).
- No fabricated state was observed on any surface; unknowns carry authority
  citations.

Cap: none reached — no technical instability was observed. The estate
executes, records, and reports truthfully.

## CA-2 — Operator Confidence

```text
Score: MEDIUM
```

Basis:

- Startup, authentication, registry, telemetry, performance and execution
  journeys complete without undocumented intervention (Stream A, 7 of 8 PASS).
- Cap 1: the operator **cannot stop the runtime** through any documented
  command (R-01, R-02) — a fundamental lifecycle journey failure.
- Cap 2: CLI exit codes are inconsistent (registry export/merge exit 0 on
  error, R-05), which undermines scriptable operator trust.

## CA-3 — Demonstration Confidence

```text
Score: MEDIUM
```

Basis:

- The CLI-direct demonstration story is fully demonstrable with evidence:
  author → visualise (truthfully labelled) → test → run (artefact persisted)
  → inspect telemetry/performance derived from that evidence (DS-2, DS-4).
- Cap 1: the runtime-mediated path (`sutarti exec`) completes but leaves no
  persistent evidence (R-03), so the demonstration story must currently
  route through CLI-direct execution to keep the evidence chain intact.
- Cap 2: two material narrative mismatches (shutdown semantics, registry
  export/merge) would surface under operator scrutiny (X-01, X-02).

## CA-4 — Governance Confidence

```text
Score: HIGH
```

Basis:

- Authority enforcement verified live: 401 denials, governed token issue,
  RBAC role resolution, classified identity plane (`e-live-3-*`,
  `e-live-auth-me.json`).
- Truthful-absence discipline held everywhere: every unavailable surface
  returned 501/unknown with verbatim authority citations
  (AD-P7-REVIEW-01 D-D, AD-DEMO-AL2-COMPOSITE-01 Q4, AD-DPI-WP1 §7).
- Governance/provenance surfaces served the 2,194-record corpus and
  151-trace corpus read-only with T-1..T-5 declared (`e-live-governance-index.json`).
- No deletion, no fabricated producer, no evidence invention during
  validation (AL3-P6 honoured; capability non-regression maintained).

Cap: R-04 (surfaces disagreeing on `active_executions`) is a governance-
adjacent truthfulness blemish, MEDIUM severity — not enough to reduce the
score below HIGH.

## CA-5 — Alpha Readiness

```text
Outcome: READY WITH RISKS
```

Rationale:

The estate can be demonstrated truthfully today along its primary paths:
CLI authoring and execution with persisted evidence, live governed surfaces
(telemetry, performance, registry, mesh, governance, provenance, security,
identity), all under enforced authority, with 304 passing invariant tests
behind them. That is a demonstrable, defensible Alpha story.

The risks are named, bounded, and recorded — not speculative:

1. **Shutdown journey broken** (R-01/R-02/R-08): must be corrected before
   any demonstration in front of operators, or the stop step must be
   scripted out of the demo and the process terminated out-of-band.
2. **Runtime-exec evidence gap** (R-03): demonstrations should use
   CLI-direct `chord run` until the runtime path persists evidence; the
   "execute through the runtime" narrative must be qualified accordingly.
3. **Narrative mismatches** (R-08, R-09): four docs claims about stop and
   two about registry export/merge exceed reality.
4. **Smaller state-truthfulness variances** (R-04, R-05, R-06, R-07,
   R-10): individually LOW/MEDIUM; collectively noticeable under scrutiny.

None of these risks reduces platform capability (AL3-P12 gate holds: every
observed defect is a truthfulness/alignment defect, not a capability
regression). All have named dispositions and destinations.

## Readiness Verdict (per commission §9)

```text
We know exactly what can be demonstrated:
  - CLI-direct authoring/execution with a complete evidence chain
  - All governed surfaces, live, truthful, authority-enforced
  - Registry, mesh, governance and provenance visibility

We know exactly what cannot yet be demonstrated:
  - A working operator shutdown command
  - Persistent evidence from runtime-mediated execution
  - Working registry export/merge
  - Multi-peer distributed execution (environment-dependent)
  - Browser-level presence walkthrough (environment-dependent)

And we know why:
  - R-01..R-16, each with evidence, severity, and disposition.
```

**ALPHA READINESS: READY WITH RISKS** — readiness is conditional on the
four HIGH findings receiving successor correction before, or being
explicitly scripted around during, operator-facing demonstration.

## Provenance

- Evidence bundle: `AL5-WP1-DEMONSTRATION-EVIDENCE.md`
- Risk register: `AL5-WP1-RISK-REGISTER.md`
- Journey records: `AL5-WP1-OPERATOR-JOURNEYS.md`
