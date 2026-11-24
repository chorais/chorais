# P6 Closure Determination — DRAFT (For External Authority)

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Package:** P6 Burn-In Consolidation — CAND-0146 P6 (Truthful Surface Completion)
**Status:** DRAFT — this document proposes a disposition. The closure ACT itself is an external authority act and must be rendered verbatim by recorded authority. Nothing herein self-authorises closure.
**Date:** 2026-11-24
**Authority basis:** DEMO-AL:1-P6-OPEN-01 (session-log §21, verbatim: "P6: OPEN · EXECUTION: AUTHORISED · NEXT DELIVERABLE: P6 Consolidation Evidence Package"); DA-P1; AP-1; Truthful 404 Principle; D-1..D-4; P6-AC-1..AC-6 (determination set superseding the proposal set); AD-DA-01, AD-DA-02; DA-R1, DA-R2.

---

# 1. Purpose

To present the complete P6 evidence package and a proposed closure disposition
for authority determination, in discharge of the DEMO-AL:1-P6-OPEN-01 next
deliverable.

No implementation activity is requested. No new capability is proposed. This
document consumes recorded evidence by reference, and annexes the re-run
migration inventory (`P6-MIGRATION-INVENTORY-RERUN.md`) as the P7 retirement
input baseline.

---

# 2. Work Package Summary

P6 executed under DEMO-AL:1-P6-OPEN-01 as Truthful Surface Completion — not
surface completion. Every Presence surface touched by P6 now resolves to
served-truthful (Runtime / Governance / Evidence) or designed-Unknown; nothing
fabricated. Delivered as five work packages (session-log §22–§23):

- **P6-W1 Background jobs (D-1):** no origin runtime surface exists and none
  was created (creation would be scope expansion requiring separate
  authority). `BackgroundJobsPanel` renders `<SurfaceUnknown>` on the
  truthful origin 404 (live-verified `BI6-3-BACKGROUND-404`).
- **P6-W2 Plugin catalogue (D-2):** `GET /api/runtime/plugins` served as a
  READ-gated registry-derived catalogue — Registry State only, zero synthetic
  fields (no enabled/health/UI/hot-reload state). Route + `ROUTE_PERMISSIONS`
  + policy surface published simultaneously (P6-AC-2). Plugin detail surface
  declined under the Truthful 404 Principle; the Presence loader registers
  catalogue-only metadata and the plugin page renders `<SurfaceUnknown>`.
- **P6-W3 Unknown rendering strategy (P6-AC-3), incl. the W3b sweep:** the
  shared `SurfaceState<T>` / `<SurfaceUnknown>` convention (dashed
  structural-steel panel, mono UNKNOWN badge — visually distinct from error,
  unavailable, loading, and empty states), documented in
  `presence/DESIGN.md`. Applied across all DEMO-AL:4-targeted Presence pages:
  background, plugins, plugin detail, mesh, mesh/[node], chaos ×6,
  performance ×3, certification, stability ×6. The previously unguarded
  `.json()`-on-404 crash class was eliminated as a direct consequence.
- **P6-W4 Burn-in:** 19/19 checks passed against real uvicorn origins (see
  §3).
- **P6-W5 Migration inventory re-run (P6-AC-4):** annexed; Category 3 reduced
  9 → 6; Not-Ported/Not-Created records 11 → 13; P7 inputs forwarded.

Note on the annex: `P6-MIGRATION-INVENTORY-RERUN.md` §4 item 5 recorded the
chaos/performance/stability convention follow-through as outstanding; the W3b
sweep (session-log §23) subsequently completed it. The inventory is retained
verbatim as a point-in-time record; this draft records the completion.

Evidence categories emitted (per WS-1-pattern authority guidance):

- Runtime evidence: `P6-BURN-IN.json/.log` (19/19 live-origin checks, real
  execution + trace hash, origin 404 probes, live catalogue response)
- Configuration evidence: `ROUTE_PERMISSIONS` entry for
  `GET /api/runtime/plugins` published as data at `GET /api/security/policy`;
  deny-by-default role-store posture; `SUTARTI_ROLES_FILE` test-role
  configuration in the burn-in harness
- Operator evidence: session-log §22–§23 execution records;
  `P6-BURN-IN.md` objective-by-objective record; manual UI walkthrough
  completed 2026-11-24 (P6-AC-6 — operator confirmation recorded verbatim
  at session-log §26)
- Governance evidence: this draft + `P6-EVIDENCE.md` +
  `P6-MIGRATION-INVENTORY-RERUN.md`; CAND-0146-D1 remains DRAFT, promotion
  DEFERRED

---

# 3. Burn-In Result

```text
BURN-IN RESULT: 19/19 checks passed
Run: 2026-11-24 (see P6-BURN-IN.json for per-check expected/observed/at)
Authority:  DEMO-AL:1-P6-OPEN-01
Harness:    P6-BURN-IN.py
Origins:    real SutartiRuntime + uvicorn — :8795 primary default posture
            (real delegation hub + deterministic provider, real trace
            persistence redirected to tmp; plugin catalogue NOT stubbed —
            BI6-2 observes the real registry load)
            :8796 negative origin under a Test Role Configuration
            (roles: [viewer]) — never a second production operator
Transport:  real HTTP + real WebSocket handshakes — not TestClient
Machine evidence: P6-BURN-IN.json
Transcript:       P6-BURN-IN.log
AC mapping:       P6-BURN-IN.md
```

Burn-in objective coverage:

- **BI6-1** governed pathway intact post-P6 (WS-1 regression: login 200,
  session-derived role resolution, `/auth/me`, runtime 200)
- **BI6-2** plugin catalogue Registry-State-only (D-2, P6-AC-1/AC-2):
  `source=registry; count=0`, every entry ⊆ the 8-key registry projection,
  route published at the policy surface
- **BI6-3** truthful Unknown paths (D-1/D-4/Truthful 404): background, mesh
  topology, chaos stats all return honest `404 {"detail":"Not Found"}` —
  never a payload shaped like data
- **BI6-4** live execution path still real end-to-end: WS upgrade, real
  `executions` frame with the real exec identity, persisted trace hash
- **BI6-5** security-policy observability: 9 mechanisms traced
  (runtime/policy/evidence), `deny_by_default=true`
- **BI6-6** viewer negative path (WS3-AC-7 regression): viewer catalogue READ
  200; viewer execute 403 with named permission; 401 vs 403 distinction held

Reopen conditions review: no evidence triggered a truthfulness violation,
fabricated payload, route/policy divergence, or authorisation regression.
The empty plugin catalogue (`count=0`) was classified truthful empty Registry
State, not a defect (DA-P1: absent truth is preferable to invented content).

---

# 4. Acceptance Criteria Disposition

Evaluated against observed live behaviour and the recorded test suites; no
criterion satisfied by inspection alone.

| Criterion | Statement (DEMO-AL:1-P6-OPEN-01 D-3) | Observation | Verdict |
|---|---|---|---|
| P6-AC-1 | Every mounted value resolves to Runtime / Governance / Evidence / Unknown — and nothing else | Catalogue = registry projection only (`BI6-2-REGISTRY-STATE-ONLY`); absent capabilities = honest 404 detail, never a payload (`BI6-3`); real execution identity + trace hash (`BI6-4`); forbidden-synthetic-key assertions in the unit suite | **MET** |
| P6-AC-2 | Every newly exposed route satisfies ROUTE_PERMISSIONS and security-policy visibility simultaneously | `published['GET /api/runtime/plugins'] = read` (`BI6-2-POLICY-PUBLISHED`); unit-verified classification + publication | **MET** |
| P6-AC-3 | Unknown rendering visually distinct from Error / Unavailable / Loading / Fabricated Data | `SurfaceUnknown.svelte` convention applied across all P6 exemplars and the W3b sweep (~18 pages); visually distinct from red error / amber unavailable / spinner / muted empty | **MET** (UI walkthrough = operational confidence) |
| P6-AC-4 | Migration inventory re-run completed | `P6-MIGRATION-INVENTORY-RERUN.md`; 33 origin paths re-verified by introspection; cross-checked against live burn-in | **MET** |
| P6-AC-5 | No truthfulness violation introduced | Zero synthetic fields on the catalogue (`BI6-2`); 404 ≠ payload (`BI6-3`); empty catalogue truthfully `count=0`; negative-field unit assertions | **MET** |
| P6-AC-6 | Operator walkthrough succeeds entirely through the consolidated path | Manual Presence UI walkthrough completed 2026-11-24: background/plugins panels, plugin-detail Unknown, mesh exemplar, chaos/performance/stability Unknown states, data paths. Operator confirmation recorded verbatim at session-log §26; no material contradiction reported | **MET** |

Supplementary test evidence: `tests/unit/test_sutarti_p6_surface_truthfulness_x146.py`
(13 passed); combined P6 + WS-3 authorisation + WS-1 security suites
(62 passed, `P6-test-output.txt`); full unit suite **9997 passed, 1
skipped**; `vite build` production build green with served artifacts
regenerated.

---

# 5. Findings

## F-1
### Truthful Surface Completion Achieved

The consolidated origin now exposes, truthfully, every capability it
possesses — and honestly reports absence where it does not. An observer can
no longer distinguish between What Exists and What Is Displayed on the P6
surfaces, because the two have become the same thing: mounted values resolve
exclusively to Runtime / Governance / Evidence / Unknown.

## F-2
### The Plugin Catalogue Is Registry State Only

`GET /api/runtime/plugins` is a projection of the merged registry's
`plugins` namespace and nothing else. No health, enabled, UI-schema, or
hot-reload state is synthesised; the unit suite asserts an exact 8-key
projection set with a forbidden-synthetic-key guard. Where the registry
exposes no entries, the catalogue truthfully reports `count=0` rather than
inventing content. The plugin detail surface was declined rather than
simulated — the absence is rendered as designed-Unknown, not as a stub.

## F-3
### The Truthful 404 Posture Holds Origin- and Client-Side

The origin never fabricates: absent capabilities return honest FastAPI error
detail (`404 {"detail":"Not Found"}`), verified live for background, mesh
topology and chaos stats. The Presence client maps 404 to the designed
UNKNOWN state via the `SurfaceState` convention rather than to an error
banner or fabricated fallback. Authority's ruling that a 404 shall not
automatically trigger implementation work was applied as policy, not
rhetoric: three consumer-side surfaces were resolved to Unknown with no
backend porting.

## F-4
### Unknown Rendering Is Now Structural, Not Corrective

The `SurfaceState<T>` / `<SurfaceUnknown>` convention is a shared frontend
infrastructure, not a per-page patch: applied across the mesh, chaos,
performance, certification and stability page sets in addition to the P6
exemplars. The previously observed crash class (unguarded `.json()` on 404
bodies, seen live on chaos pages) is eliminated structurally. This
implements the platform-preference principle recorded during DEMO-AL:1
interpretation guidance: Unknown is a first-class state; an unknown value is
not a defect, an unexplained one is.

## F-5
### DA-R2 Compliance Preserved Under Migration Pressure

Nothing was deleted and nothing was rewritten. Chorais web's transitional
surface is unchanged (verified: `web/routes/runtime.py` still mounts its own
`/background` and `/plugins` surfaces). Presence's wire dependencies on the
transitional surface reduced further — plugin catalogue, plugin detail,
background jobs, mesh, chaos, performance and stability fetches now resolve
entirely against the origin (200s or truthful 404s). The Not-Ported /
Not-Created records grew (11 → 13) precisely because P6 chose absence over
porting.

## F-6
### P6-AC-6 Discharged as Operational Confidence Evidence

The consolidated-path operator walkthrough — the final acceptance criterion —
was completed on 2026-11-24 and the operator confirmation recorded verbatim
at session-log §26 ("That seems to work fine"). No material contradiction
was reported; no reopen trigger fired. With this, all six acceptance
criteria are MET and no blocking open item remains.

---

# 6. Burn-In Assessment

```text
RESULT:              19/19 PASSED
REOPEN CONDITIONS:   NOT TRIGGERED
  Truthfulness violation:        none observed
  Fabricated payload:            none observed (404 probes honest)
  Route/policy divergence:       none observed (catalogue published)
  Authorisation regression:      none observed (BI6-6 WS3-AC-7 intact)
  Governance violation:          none observed
HARNESS / PLATFORM DEFECTS: none (contrast WS-3's single BI3-5 harness defect)
```

One observation was recorded and dispositioned without action: the truthful
empty catalogue (`count=0`) — Registry State, not a defect. Three further
pre-existing observations were recorded for later truthfulness passes
(`P6-EVIDENCE.md` §5): the `darkmode/runtime` chaos-events WS subscription
(truthful connection error, DEMO-AL:4 disposition), the honest-but-hollow
`GET /api/registry/local` body (P7 truthfulness-pass candidate), and
pre-existing type noise not introduced by P6.

---

# 7. Scope and Governance Conditions

- All work executed under AD-DA-01 (Controlled Pre-Promotion Execution
  Authority). No act herein constitutes ADR Acceptance, Ratification, or
  Promotion. CAND-0146 remains DRAFT; promotion DEFERRED (external,
  evidence-time).
- AD-DA-02 admission rule: every P6 work item traced to Truthfulness
  Correction / Alignment Correction / Readiness Improvement / Defect
  Remediation / Evidence Generation / Governance Preservation. No new
  capability entered the programme; the baseline is preserved. The two
  `float`→`number` type corrections in `stability/consistency/+page.svelte`
  were Defect Remediation.
- D-1/D-4 boundaries held: no background-job runtime surface created, no mesh
  /chaos/telemetry/stability/certification wiring, no simulation, no interim
  implementation, no demonstration-specific façade. Truthful Unknown only.
- D-2 boundary held: registry-derived catalogue only; plugin simulation,
  synthetic status, fabricated capability and assumed health states all
  prohibited and absent.
- DA-R2 (Add → Validate → Burn-In → Retire) upheld throughout; "Do Not
  Delete First. Do Not Rewrite History. Do Not Port The Unneeded."
  re-affirmed in the inventory re-run.
- The Truthful 404 Principle applied as the first question of
  disposition: "Should this capability exist on the operator origin?" —
  answered No for three surfaces before any porting question arose.
- `presence/DESIGN.md` amended as implementation documentation, not a
  protected-area act. Protected areas untouched.
- ADR-RX-01 Pause and all Register Section B standing pauses remain in force
  and unmodified.

---

# 8. Strategic Assessment

P6 is the third realised implementation of Truthful By Construction, and the
first that is **architectural rather than reactive**:

```text
WS-1  →  Identity:      the platform cannot be operated anonymously
WS-3  →  Authority:     the platform can SHOW, as data, why it denies
P6    →  Truth:         the platform cannot DISPLAY what it does not possess
```

The deepest structural change is that fabrication is no longer merely
removed — it is now **structurally discouraged**. A Presence page that wants
to show a surface must go through the `SurfaceState` convention, whose
UNKNOWN state is a first-class rendered outcome rather than an error. A
backend route that wants to exist must be classified in `ROUTE_PERMISSIONS`
and published at the policy surface simultaneously. The architecture now
makes the truthful path the easy path — which is the strongest available
protection for DA-P1 going forward.

P6 also completes the practical precondition for P7: the operator origin is
no longer merely EMERGING but **demonstrably sufficient** for the
demonstration surfaces that Presence actually consumes. The re-run inventory
shows the remaining Not-Yet-Migrated category (6 groups) is dominated by
DEMO-AL:4-classified capability (mesh/chaos/telemetry/performance/stability)
and one genuine capability decision (OAuth flows) — all now explicitly
dispositioned rather than implicitly assumed.

With truthful surface completion achieved, the highest-value remaining
activity in DEMO-AL:1 is **retirement readiness**: converting the
transitional chorais web surface from "unchanged pending P7" into a
dispositioned, evidence-backed retirement candidate.

---

# 9. Proposed Closure Disposition (For Authority)

The following disposition is PROPOSED. It takes effect only if and as
rendered verbatim by recorded external authority.

```text
P6 CLOSURE DETERMINATION

STATUS:
    PROPOSED — AWAITING AUTHORITY

BURN-IN:
    PASSED 19/19 (DEMO-AL:1-P6-OPEN-01 evidence phase)
    REOPEN CONDITIONS: NOT TRIGGERED

ACCEPTANCE CRITERIA:
    P6-AC-1  MET
    P6-AC-2  MET
    P6-AC-3  MET
    P6-AC-4  MET
    P6-AC-5  MET
    P6-AC-6  MET (operator walkthrough completed 2026-11-24,
             session-log §26)

OPEN ITEMS:
    NONE BLOCKING
    (registry INDEX.md row parked — Governance Preservation
     Opportunity, next registry-affecting act;
     deferrals recorded: ~117 off-origin call sites → P7;
     envelope.caller_roles → P7;
     /api/registry/local hollow body → next truthfulness pass)

P6 CLOSURE:
    PROPOSED: APPROVED

CAND-0146 STATUS:
    UNCHANGED — DRAFT
    PROMOTION: DEFERRED

NEXT TARGET:
    P7 — Retirement Readiness
```

---

# 10. Next Work Package Recommendation

Per the authority trajectory recorded at WS-3 closure and continued through
the P6 opening determination:

```text
CAND-0146
P7 — Retirement Readiness
```

P7 planning consumes the annexed re-run inventory
(`P6-MIGRATION-INVENTORY-RERUN.md`) as its authoritative disposition
baseline:

- **Category 1 (Still Served From Chorais Web, 9 groups):** unchanged in
  code per DA-R2, but Presence's wire dependencies on the transitional
  surface have now reduced to the residual set. Retirement evaluation (not
  porting) is the P7 mandate.
- **Superseded model:** chorais web's plugin UI-schema model is superseded
  by the origin registry catalogue for demonstration purposes — a retirement
  (not port) candidate.
- **OAuth flows** (`/auth/login/{microsoft,google}` + callbacks): the one
  genuine capability decision — port-to-origin or record-retirement.
- **~117 deferred call sites + `envelope.caller_roles`:** unchanged,
  disposition at P7 per Ruling 3.
- **`/api/runtime/story` + `/api/runtime/operator`** web-only view models,
  `/api/distributed/*` routing endpoints, mesh simulator,
  duplicate `web/plugins/endpoints.py`: prior Not-Ported dispositions
  re-affirmed; final retirement classification at P7.
- **Truthfulness pass candidates:** `GET /api/registry/local` hollow body;
  registry `INDEX.md` DEMO-ALIGNMENT row (parked — touch at the next
  registry-affecting act).

Prior art from WS-1/WS-3 applies: retirement proceeds under DA-R2 sequencing
retrospectively applied — the Add and Validate phases are complete; Burn-In
evidence now exists for the consolidated path; Retire decisions may be
prepared as evidence-backed disposition records for authority determination.

---

# 11. Evidence Index

All paths relative to `chorais/tests/results/DEMO-ALIGNMENT/DEMO-AL-1/`:

| Artefact | Role |
|---|---|
| `P6-BURN-IN.json` | Machine evidence — 19 per-check expected/observed/at |
| `P6-BURN-IN.log` | Timestamped run transcript |
| `P6-BURN-IN.md` | BI6-1..6 → live-observation mapping + reopen review |
| `P6-BURN-IN.py` | Reproducible harness (real origins, hermetic estate, Test Role Configuration) |
| `P6-EVIDENCE.md` | AC → runtime → test mapping; 4 evidence categories; observations §5 |
| `P6-MIGRATION-INVENTORY-RERUN.md` | P6-AC-4 inventory re-run (annex; P7 baseline) |
| `P6-AUTHORITY-BRIEF.md` | Non-authoritative authority review companion (verbatim; accuracy-verified against this record) |
| `P6-WORK-PACKAGE-PROPOSAL.md` | Original proposal (superseded where D-3 amended the AC set) |
| `P6-test-output.txt` | Combined suite output (62 passed: P6 + WS-3 + WS-1 suites) |
| `tests/unit/test_sutarti_p6_surface_truthfulness_x146.py` | P6 truthfulness unit suite (13 passed) |
| `presence/DESIGN.md` §Surface State Convention | Implementation documentation for P6-AC-3 |
| Session-log §21 | P6 authority determination (verbatim) |
| Session-log §22 | Execution record — P6 opened, implementation commenced |
| Session-log §23 | Execution record — P6 implementation complete, burn-in passed |
| Session-log §24 | Closure draft preparation record |
| Session-log §25 | P6 authority brief receipt + accuracy verification |
| Session-log §26 | P6-AC-6 operator walkthrough confirmation (verbatim) |
