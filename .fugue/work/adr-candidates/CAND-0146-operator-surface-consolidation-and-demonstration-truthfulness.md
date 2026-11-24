# CAND-0146 — Operator Surface Consolidation and Demonstration Truthfulness Architecture

**Candidate Number:** CAND-0146
**Revision:** D1 — architect re-draft (2026-11-23); supersedes draft r1 within this candidate
**Status:** Candidate — pre-promotion execution state (implementation authorised per AD-DA-01;
architectural ratification deferred)
**Created:** 2026-11-23
**Provenance:**
  Origin: DEMO-ALIGNMENT (DEMO-AL:1 Surface Alignment)
  Source Refs:
    - Architect re-draft directive (2026-11-23): D1–D7 decision statements, architectural model,
      validation requirements VR-1…VR-7, and promotion conditions supplied by authority and
      adopted here as the decision core
    - Analysis sidecar: `.fugue/work/adr-candidates/CAND-0146-operator-surface-consolidation-analysis-package.md`
      (file:line evidence at the 2026-11-23 baseline)
    - Prior draft r1: `CAND-0146-operator-surface-consolidation-into-sutarti-draft-r1.md`
      (superseded within this candidate; its options, consequences and risks are preserved here)
    - `docs/adr/0081-cli-boundary-split.md` (boundary clause amended by this decision)
    - Authority determinations AD-DA-01 / AD-DA-02 / AD-DA-03 (verbatim records in
      `.fugue/history/DEMO-ALIGNMENT/`)
  Supersedes: partial — amends the boundary clause of ADR-0081 ("`sutarti` must remain
  runtime-distributed only and contract-consumptive") for the operator HTTP surface; the
  remainder of ADR-0081 is unaffected
  Disposition Authority: external — recorded when dispositioned

---

## 1. Title

Operator Surface Consolidation and Demonstration Truthfulness Architecture

## 2. Status

Candidate. This ADR remains in pre-promotion state during DEMO-AL:1 execution: implementation,
validation, integration, burn-in, evidence collection and demonstration preparation are
authorised (AD-DA-01); no implementation activity under that authority constitutes architectural
ratification. Promotion conditions are defined in §14.

## 3. Context

The platform has successfully demonstrated capability, but demonstration planning has exposed a
gap between platform capability and demonstration truthfulness. The operator interaction estate
is split across two HTTP surfaces with divergent security postures:

- **`chorais web`** (port 8080): the historical web application — approximately 13,400 LOC, of
  which roughly 7,700 are dead in production (unmounted mesh module, plugins endpoints, routing
  endpoints, telemetry, and an unmounted security stack). It carries the platform's only
  authentication plane, yet also mounts routes that return fabricated values (hardcoded
  confidence scores, placeholder trace identifiers) and unmounted certification endpoints that
  report fabricated success.
- **`sutarti`** (port 8377): the distributed-runtime operator API — the real runtime surface
  (executions, summary, artifacts, cluster operations, live event channel) which already serves
  the built Presence SPA at `/`, but with no authentication: permissive CORS, no credentials,
  and unauthenticated shutdown and cluster-proxy endpoints.

Several operator-facing surfaces therefore exhibit characteristics inconsistent with the
platform's truthfulness principles: divergent operator entry points, surface duplication,
fabricated mounted values, simulated certification representations, and ambiguous ownership of
operator workflows. These conditions increase narrative complexity, operational risk,
demonstration fragility, and external credibility risk.

Separately, the security estate is fragmented — three CSRF implementations (one returning a
literal placeholder token), three session-fingerprint implementations, two RBAC layers whose
call-site signatures disagree at approximately 117 sites, and multiple rate-limiting strategies —
such that no single security policy can be stated or coherently enforced.

A recorded boundary decision (ADR-0081) reserved sutarti as "runtime-distributed only and
contract-consumptive"; recorded practice has since moved past that clause, with sutarti acting
as the de facto operator origin. The recorded boundary and recorded practice disagree, and this
decision resolves that disagreement explicitly (§ Supersedes in provenance).

## 4. Problem Statement

The platform currently presents multiple partially-overlapping operator surfaces.
Responsibility is distributed across Presence, Chorais Web, Sutarti, and associated runtime
surfaces without a single authoritative operator origin. As a result:

- Operators may interact with different views of the same capability.
- Runtime truth may diverge from displayed truth.
- Demonstration narratives require explanation.
- Surface ownership becomes unclear.

The platform must move toward one operator origin, one authoritative runtime view, and one
governable control surface, while preserving all governance and evidence guarantees.

## 5. Decision Drivers

1. **Truthfulness over appearance** — where visual appeal, convenience, or narrative simplicity
   conflict with truthfulness, traceability, or governance, truthfulness prevails.
2. **A single governable origin** — one HTTP surface to authenticate, authorise, rate-limit, and
   audit; recorded practice already treats sutarti as that origin.
3. **Reuse before rebuild** — the real runtime API already exists on sutarti; the auth plane
   already exists in chorais web; neither needs to be written from scratch.
4. **Preserve unwired capability** — unmounted does not mean worthless; mesh, telemetry,
   performance, and chaos have existing frontend adapters and should be wired where
   demonstrable, not discarded.
5. **Minimal churn during transition** — retirement is staged and reversible until burn-in
   completes; nothing is deleted during consolidation.
6. **A coherent security policy** — one CSRF/session module, one authorisation layer, and
   rate limiting as configurable policy rather than duplicated implementations.

## 6. Options Considered

1. **Keep both surfaces; authenticate at chorais web and proxy to sutarti.** No boundary
   amendment; auth stays where it is; but fabrication, dead code, and dual security estates are
   permanently preserved, and the proxy becomes load-bearing glue.
2. **Consolidate into sutarti (staged); retire chorais web after burn-in.** One origin, one
   security estate, truthful data; requires a staged migration and an explicit boundary
   amendment.
3. **Make chorais web the operator surface; strip sutarti to internal-only.** Preserves
   ADR-0081 verbatim but requires porting the real runtime API into the larger, mostly-dead
   surface — strictly more work for a worse outcome, and contrary to recorded practice.

## 7. Decision

The following decisions are adopted.

### D1 — Single Operator Origin

Sutarti shall become the authoritative operator origin. All operator workflows shall originate
from sutarti and its governed execution path. No alternative operator origin shall be presented
as authoritative.

### D2 — Presence as Authoritative Served Experience

Presence shall become the authoritative served user interface — the presentation layer through
which operator capability is exposed. Future demonstration-facing experiences shall
preferentially be delivered through Presence.

### D3 — Chorais Web Retirement

Chorais web shall be classified as a transitional surface. Following burn-in and validation,
retire / redirect / archive shall be evaluated. Retirement shall occur only when equivalent
capability exists, validation succeeds, and burn-in completes. During migration nothing is
deleted: unneeded routes are "not ported", not removed.

### D4 — Truthful Mounting Requirement

Every mounted value shall satisfy one of the following:

- **Category A** — derived directly from runtime state.
- **Category B** — derived directly from governance records.
- **Category C** — derived directly from evidence sources.
- **Category D** — rendered explicitly as unknown, unavailable, or not yet determined.

No fabricated value shall be displayed.

### D5 — Runtime Source Authority

Visual presentation shall never become the authoritative source. Authority flows
runtime → evidence → presentation, never presentation → runtime.

### D6 — Certification Truthfulness

Certification views shall be derived exclusively from recorded evidence, governed
determinations, and actual runtime results. Synthetic certification states are prohibited.

### D7 — Additive Migration

Migration shall follow add → validate → burn-in → retire. The programme shall not delete first,
replace first, or break existing paths.

### D8 — Governed Security Estate

The fragmented security implementations shall be collated into one config-driven module:

- **CSRF and sessions** — a single module whose behaviour (expiry, rotation, lockout, sliding
  timeout, optional fingerprint binding) is policy configuration, replacing the three CSRF and
  three session-fingerprint implementations. Implementations exhibiting placeholder behaviour
  (e.g. a CSRF module returning a literal token) are not ported.
- **Rate limiting** — algorithm choice per tier becomes policy configuration rather than
  parallel implementations.
- **Security headers** — absent today; the salvageable header middleware is ported as part of
  the module.

### D9 — Unified Authorisation

Authorisation shall be unified through a single enforcement layer:

- One RBAC layer through the existing permission enforcer; call-site signatures are corrected
  at port time.
- A role-management interface with a first file-backed role store (`~/.chorais/roles.yaml`),
  consistent with existing configuration-file conventions.
- A permission-vocabulary map reconciling the three existing role vocabularies (frontend
  `viewer|operator|admin`, the backend permission enumeration, and mesh-router string
  permissions).
- Authorisation derives from the authenticated session; caller-asserted unverified roles in
  request envelopes are retired at the surface.

## 8. Architectural Model

### Current State

```text
          Presence
               │
               │
       ┌───────┼────────┐
       │                │
  Chorais Web       Sutarti
       │                │
       └────────┬───────┘
                │
             Runtime
```

### Target State

```text
             Presence
                 │
                 │
             Sutarti
                 │
                 │
            Governance
                 │
                 │
             Runtime
                 │
                 │
             Evidence
```

## 9. Consequences

**Positive**

- **Truthfulness** — mounted surfaces align with the platform's truthfulness principles; every
  displayed value is traceable to runtime state, governance records, evidence, or an explicit
  unknown.
- **Operator clarity** — users learn a single operational pathway.
- **Demonstration simplicity** — narrative complexity reduces significantly.
- **Governance alignment** — authority chains become visible and defensible.
- **Auditability** — displayed values become traceable.
- **Security coherence** — one policy surface replaces seven fragmented implementations.

**Negative / Costs**

- **Migration cost** — consolidation work across the auth plane, security module, and endpoint
  porting, including signature correction of approximately 117 authorisation call sites.
- **Burn-in requirement** — parallel operation must exist temporarily, increasing operational
  surface during transition.
- **Behaviour change** — a formerly unauthenticated demonstration service gains mandatory
  authentication; existing demo tooling must carry credentials.
- **Session state** — sessions are in-memory at first; a restart logs users out until an
  external store is introduced.
- **Surface rationalisation** — legacy assumptions and documentation referencing the retired
  surface require revision.

**Trade-offs**

- Sutarti's simple recorded demonstration posture is exchanged for governed posture —
  deliberate, and sequenced before endpoint wiring.
- Policy configurability adds configuration surface that must be documented and tested.

## 10. Risks

- **Security regression during consolidation** — ported auth/CSRF code must be exercised against
  the real frontend paths before burn-in concludes; a broken CSRF handshake manifests as opaque
  login failures.
- **Certification evidence integrity** — certification scripts execute against the runtime
  execute path; all changes there must be additive and historical records are never edited.
- **Boundary reversal / silent capability loss** — if chorais web is retired before its useful
  routes are inventoried and dispositioned, capability is lost unnoticed; the route disposition
  inventory mitigates this.
- **Demonstration breakage** — wiring defects in recovered capabilities must be fixed at wire
  time; affected surfaces must stay dark rather than display fabricated activity.
- **Single-worker constraint** — in-memory sessions assume the current single-worker runtime;
  scaling requires an external session store (§13).

## 11. Alternatives Rejected

- **Option 1 (dual surface + proxy)** was rejected because it permanently preserves the
  fabrication, dead code, and dual security estates that motivated this decision, and converts a
  transitional arrangement into permanent architecture.
- **Option 3 (chorais web as operator surface)** was rejected because it requires porting the
  real runtime API into the larger and mostly-dead surface — strictly more work than the chosen
  option with a worse outcome — and contradicts recorded practice, in which the demonstration
  already operates against sutarti as its single operator origin.
- **Keeping sutarti permanently unauthenticated as a demo-only surface** was rejected: it leaves
  shutdown and cluster proxy open to any local process, prevents the live-data demonstration
  from being shown to third parties safely, and cements the mismatch between the recorded
  boundary and recorded practice.
- **Fabrication removal by deletion-only** (immediate removal of chorais web routes without the
  staged inventory) was rejected: it risks silently losing unwired-but-useful capability and
  violates the additive-migration constraint.

## 12. Non-Goals

This ADR does not:

- redesign the Chorais runtime
- redesign Presence architecture
- redesign governance architecture
- introduce new capabilities
- authorise ADR promotion
- override programme constraints

## 13. Follow-On Considerations

- Maintain a route disposition inventory (ported / not ported / retired) as the evidence
  artefact for retirement.
- Record the ADR-0081 amendment at promotion (supersession/amendment note on ADR-0081).
- Repair or remove the broken container entrypoint as part of retirement.
- If the runtime scales beyond a single worker, revisit in-memory sessions for an external
  store; the security module should be written so the store is swappable.
- Update frontend documentation that labels the fabricated operator endpoint as "reserved" — it
  is superseded by the live executions channel and not ported.
- A read-only rehearsal of the retirement checklist should precede retirement execution.

## 14. Validation Requirements and Promotion Conditions

Before promotion, evidence must demonstrate:

| # | Requirement |
|---|---|
| VR-1 | Single operator origin functioning |
| VR-2 | Presence operating as the authoritative served interface |
| VR-3 | No fabricated mounted values remain |
| VR-4 | Certification surfaces backed by real evidence |
| VR-5 | Independent walkthrough confirms provenance |
| VR-6 | Burn-in period completed successfully |
| VR-7 | DEMO-AL:1 closure review accepts the architecture |

**Promotion conditions.** This ADR remains in candidate (pre-promotion) state during DEMO-AL:1
execution. Promotion may be considered only when: surface alignment is complete; truthfulness
violations are dispositioned; burn-in evidence is available; operational validation is complete;
and the closure review has started.

**Authority notes.** Implementation is authorised through AD-DA-01; promotion is explicitly
deferred and remains an external authority act. The programme linkage (DEMO-ALIGNMENT, DEMO-AL:1,
DA-P1, CC-7) is provenance metadata about origin — the architectural argument above stands
independently of it.

---

*End of candidate. ADR-DRAFT wrote this file only to `.fugue/work/adr-candidates/`; disposition
remains reserved to external authority.*
