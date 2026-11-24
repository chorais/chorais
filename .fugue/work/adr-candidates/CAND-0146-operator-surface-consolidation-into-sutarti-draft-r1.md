# CAND-0146 — Consolidate Operator HTTP Surfaces into Sutarti and Retire Chorais Web

> **SUPERSEDED WITHIN CANDIDATE — draft r1 (archived 2026-11-23).** The current revision is
> `CAND-0146-operator-surface-consolidation-and-demonstration-truthfulness.md` (revision D1,
> architect re-draft). This file is retained per the revision discipline: superseded draft
> positions are recorded, not erased. Do not revise this file.

**Candidate Number:** CAND-0146
**Status:** Candidate
**Created:** 2026-11-23
**Provenance:**
  Origin: DEMO-ALIGNMENT (re-housed at programme open, 2026-11-23; originally drafted as
  strategic-work the same day — see revision note below)
  Source Refs:
    - Analysis sidecar: `.fugue/work/adr-candidates/CAND-0146-operator-surface-consolidation-analysis-package.md`
    - `docs/adr/0081-cli-boundary-split.md` (boundary clause amended by this decision)
    - `.fugue/history/ALPHA-DEMO/ALPHA-02/session-log.md` (L221/225 — single-operator-origin posture)
    - `.fugue/history/ALPHA-DEMO/programme-map.md` (programme closure; follow-on independence)
    - Code evidence with file:line locators recorded in the analysis sidecar (2026-11-23 baseline)
  Supersedes: partial — amends the boundary clause of ADR-0081 (line 47) for the operator HTTP surface
  Disposition Authority: external — recorded when dispositioned
  Revision history:
    - 2026-11-23 — drafted as strategic-work candidate.
    - 2026-11-23 — re-housed under the DEMO-ALIGNMENT programme on its opening (Authority
      Programme-Open Act, verbatim in
      `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-PROGRAMME-OPEN-DEMO-ALIGNMENT.md`). Staged phases
      re-mapped across tranches DEMO-AL:1/:3/:4 (see `.fugue/state/DEMO-ALIGNMENT/tranche-map.md`);
      decision content unchanged.
    - 2026-11-23 — **AD-DA-01** (`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-DA-01-PRE-PROMOTION-EXECUTION.md`):
      pre-promotion execution authority granted — implementation, validation, integration,
      burn-in, evidence collection authorised ahead of formal promotion. Promotion itself remains
      unauthorised by that act and is discharged on promotion or DEMO-AL:1 closure, whichever
      first. Decision content unchanged.

---

## 1. Title

Consolidate Operator HTTP Surfaces into Sutarti and Retire Chorais Web

## 2. Status

Candidate — awaiting external disposition.

## 3. Context

The platform currently operates two HTTP surfaces for operator and end-user interaction:

- **`chorais web`** (port 8080): the historical web application. 13,395 LOC, of which roughly
  7,700 are dead in production (unmounted mesh module, plugins endpoints, routing endpoints,
  telemetry, and an unmounted ~2,400-LOC security stack). It carries the platform's only auth
  plane (sessions + CSRF, in-memory), but also mounts routes returning fabricated values
  (hardcoded confidence scores and placeholder trace identifiers). Its docker entrypoint is
  broken (`uvicorn chorais.web.app:app` references a module-level `app` that does not exist).
- **`sutarti`** (port 8377): the distributed-runtime operator API. It serves the real runtime
  data — executions, summary, artifacts, cluster operations, and the live WebSocket channel —
  and already serves the built Presence SPA at `/`. It has no authentication: CORS is `*`,
  credentials are disallowed, and its documented posture is a recorded demonstration posture.
  It exposes unauthenticated shutdown and an open cluster proxy.

ADR-0081 recorded the CLI/surface boundary split and reserved `sutarti` as
"runtime-distributed only and contract-consumptive". In practice sutarti has since become the
de facto operator origin: the demonstration programme's session record designates it the single
operator origin, it serves the SPA, and the Presence UI's execution-traceability surface
consumes its live channel directly. The recorded boundary and the recorded practice now
disagree.

Separately, the security estate is fragmented: three CSRF implementations (one of which returns
a literal placeholder token), three session-fingerprint implementations, two RBAC layers whose
call-site signatures disagree at ~117 sites, and multiple rate-limiting strategies. Most of this
is unmounted and therefore unexercised.

Finally, several genuinely aligned capabilities (mesh topology, telemetry and WebSocket feeds,
performance views, chaos injection) are fully implemented on the backend and fully adapted on
the Presence frontend, yet mounted on neither live surface — orphaned wiring, not dead weight.

## 4. Problem Statement

The platform's operator interaction is split across two HTTP surfaces with different security
postures, only one of which is real and only one of which is authenticated. Fabricated data
remains mounted on the authenticated surface while truthful data lives on the unauthenticated
one. Maintaining both surfaces doubles security surface area, preserves ~7,700 lines of dead
code, and forces every frontend capability to choose which origin to trust. The security
implementations are fragmented such that no single policy can be stated or enforced
coherently. A decision is required on which surface is canonical and how the other retires
without losing genuinely useful, currently unwired capability.

## 5. Decision Drivers

1. **Truthful demonstration over fabricated completeness** — the strength of a live
   demonstration comes from real data; fabricated routes actively undermine it.
2. **A single governable origin** — one HTTP surface to authenticate, rate-limit, and audit;
   recorded practice already treats sutarti as that origin.
3. **Reuse before rebuild** — the real runtime API already exists on sutarti; the auth plane
   already exists in chorais web; neither needs to be written from scratch.
4. **Preserve unwired capability** — unmounted does not mean worthless; mesh, telemetry,
   performance and chaos are aligned with existing frontend adapters and should be wired, not
   discarded.
5. **Minimal churn during transition** — the retirement must be staged and reversible until
   burn-in completes; nothing is deleted during consolidation.
6. **Coherent security policy** — one CSRF/session module, one RBAC layer, rate limiting as a
   configurable policy choice rather than duplicated implementations.

## 6. Options Considered

**Option 1 — Keep both surfaces; authenticate at chorais web and proxy to sutarti.**
Chorais web remains the authenticated front door; sutarti stays internal. Pros: no boundary
amendment; auth stays where it is. Cons: permanently maintains two surfaces and a proxy layer;
fabricated routes remain mounted; dead code is preserved indefinitely; the proxy becomes
load-bearing glue that itself needs authentication discipline.

**Option 2 — Consolidate into sutarti (staged); retire chorais web after burn-in.**
Sutarti becomes the single operator origin. Port the auth plane into it; collate the security
estate into one config-driven module; unify RBAC through the existing enforcer with a
RoleManager interface backed by a roles file; mount the orphaned-but-aligned capabilities;
do not port fabricated or dead routes; burn in; then retire chorais web. Pros: one origin, one
security estate, truthful data, dead code retires, frontend adapters light up without frontend
changes. Cons: a formerly unauthenticated demonstration service gains an auth plane (behaviour
change to manage); ~117 RBAC call sites must be signature-corrected at port time; staged
execution spans several work phases.

**Option 3 — Make chorais web the operator surface; strip sutarti to internal-only.**
Port the real runtime API into chorais web and demote sutarti. Pros: preserves ADR-0081's
clause verbatim. Cons: requires porting the real runtime API into the larger, mostly-dead
surface — a bigger change than Option 2 in the opposite direction, and it contradicts the
recorded drift toward sutarti as operator origin.

## 7. Decision

**Option 2 is selected.** Sutarti is the single operator HTTP origin. Chorais web is retired
after a staged transition and burn-in. Specifically:

1. **Auth plane moves first** (P1): mount the authentication middleware and `/auth` router in
   sutarti with sessions and CSRF; tighten CORS; protect the previously open shutdown and
   cluster-proxy endpoints. Frontend POST paths adopt the existing CSRF-aware fetch helper.
2. **Security estate is collated into one config-driven module** (P2): CSRF and session
   behaviour (expiry, rotation, lockout, sliding timeout, optional fingerprint binding) become
   policy settings; rate-limiting algorithm choice per tier becomes policy configuration rather
   than parallel implementations.
3. **RBAC unifies through the existing enforcer** (P3): one layer, with a RoleManager interface
   and a first file-backed role store (`~/.chorais/roles.yaml`, consistent with existing
   config-file conventions). A permission-vocabulary map reconciles the three existing
   vocabularies (frontend `viewer|operator|admin`, the backend permission enum, and the
   mesh-router `"MONITOR"`-style strings). Caller-asserted unverified roles in the request
   envelope are retired at the surface in favour of session-derived roles.
4. **Orphaned-but-aligned capabilities are wired** (P4): mesh (with a truthful topology
   bridge — real node identity and registry-derived capabilities; unknown peer health rendered
   as unknown, never invented), telemetry and WebSocket feeds, performance views, and chaos
   injection. Known defects in these paths are fixed at wire time, not ported.
5. **Fabricated routes are not ported** (P5, standing rule): anything returning invented
   values — fabricated operator routes, certification endpoints that report fabricated success,
   inert simulator facades — is simply not copied. Real-data residuals (e.g. a truthful
   timeline derivation) are implemented or dropped, never faked.
6. **Burn-in on both surfaces** (P6), then **chorais web retires** (P7): CLI commands are
   deprecated, its tests retired, and the docker entrypoint is repaired or removed. Until P7,
   nothing is deleted — unneeded routes are merely not ported.

**Boundary amendment:** the clause of ADR-0081 restricting sutarti to
"runtime-distributed only and contract-consumptive" is amended so that sutarti is the
canonical operator HTTP origin, carrying authentication, the operator API, and the served
operator UI. The remainder of ADR-0081 (CLI boundary split, namespace reservation, editor
bindings) is unaffected.

## 8. Consequences

**Benefits**

- One authenticated, auditable operator origin; the open shutdown and cluster-proxy endpoints
  become protected.
- Fabricated data leaves the mounted surface; the demonstration strengthens because everything
  shown is real.
- Roughly 7,700 lines of dead code and two duplicate security estates exit the maintenance
  surface at retirement.
- Four frontend capability areas (mesh, telemetry, performance, chaos) light up through
  existing adapters with no frontend rewrite.

**Costs**

- Porting effort across the staged phases, including signature correction of ~117 RBAC call
  sites as each module is ported.
- A formerly unauthenticated demonstration service gains mandatory auth — existing demo
  tooling and scripts must carry credentials.
- Sessions are in-memory: a restart logs users out until (if ever) an external session store
  is introduced.
- Both surfaces must be run during burn-in, temporarily increasing operational surface.

**Trade-offs**

- Sutarti's simple recorded demo posture is exchanged for governed posture — deliberate, and
  the reason the security module lands before endpoint wiring.
- Rate-limiting and session policies gain configurability at the cost of more configuration
  surface to document and test.

## 9. Risks

- **Regression risk during consolidation**: ported auth/CSRF code must be exercised against
  the real frontend paths (GETs with credentials, POSTs via the CSRF helper) before burn-in
  concludes; a broken CSRF handshake manifests as opaque login failures.
- **Certification evidence integrity**: certification scripts ride on sutarti's execute
  endpoint. All changes there must be additive; historical records are never edited.
- **Boundary reversal risk**: if chorais web is retired before its genuinely useful routes are
  inventoried and dispositioned, capability is silently lost. The standing "do not delete,
  do not port the unneeded" rule plus a dispositioned route inventory mitigates this.
- **Demo-breakage risk**: the strengthened demonstration depends on live data; wiring defects
  (chaos metadata shape mismatches, unmounted WS handlers) must be fixed at wire time or the
  affected surfaces must stay dark rather than show fabricated activity.

## 10. Alternatives Rejected

- **Option 1 (dual surface + proxy)** was rejected because it permanently preserves the
  fabrication, dead code, and dual security estates that motivated this decision, and converts
  a transitional arrangement into permanent architecture.
- **Option 3 (chorais web as operator surface)** was rejected because it requires porting the
  real runtime API into the larger and mostly-dead surface — strictly more work than Option 2
  with worse outcome — and contradicts the recorded drift (the demonstration programme already
  operates against sutarti as its single operator origin).
- **Keeping sutarti unauthenticated as a permanent demo-only surface** was rejected: it leaves
  shutdown and cluster proxy open to any local process, prevents the strengthened live-data
  demonstration from being shown to third parties safely, and cements the mismatch between the
  recorded boundary and recorded practice.

## 11. Follow-On Considerations

- On promotion, record the ADR-0081 amendment (a supersession/amendment note on ADR-0081 or a
  pointer in its status section).
- Retire the docker entrypoint defect as part of P7 (repair against the surviving surface or
  remove the image target).
- Maintain the route disposition inventory (ported / not ported / retired) as the evidence
  artefact for P7 retirement.
- If sutarti ever scales beyond a single worker, revisit in-memory sessions for an external
  store; the policy module should be written so the store is swappable.
- Update Presence documentation that labels the fabricated operator endpoint as "reserved" —
  it is, more precisely, not ported and superseded by the live executions channel.
- A future read-only rehearsal of the retirement checklist should precede P7, mirroring the
  programme-close discipline.

---

*End of candidate. ADR-Draft wrote this file only to `.fugue/work/adr-candidates/`; disposition
remains reserved to external authority.*
