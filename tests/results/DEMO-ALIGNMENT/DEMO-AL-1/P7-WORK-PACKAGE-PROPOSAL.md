# P7 Work Package Proposal — Retirement Readiness

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Package:** P7 Retirement Readiness (CAND-0146 P7)
**Authority Basis:** AD-P7-OPEN-01 (verbatim at `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-OPEN-01.md`) — "DETERMINATION: PREPARE FOR REVIEW · NEXT AUTHORITY EVENT: AD-P7-REVIEW-01"
**Governing Baseline:** Frozen P6 closure record (AD-P6-CLOSE-01) + `P6-MIGRATION-INVENTORY-RERUN.md` + `WS3-MIGRATION-INVENTORY.md`
**Status:** PROPOSAL — planning only. No execution authority exists. Every recommendation herein requires an explicit authority act before any retirement, migration, removal, consolidation, archival, deprecation, or replacement activity.
**Date:** 2026-11-24

---

# 1. Executive Summary

This proposal catalogues, evaluates, and proposes dispositions for the residual
implementation surfaces of the transitional chorais web layer and related
off-origin machinery, against the immutable P6 baseline. It is preparatory:
nothing herein executes, deletes, or modifies implementation artefacts.

Headline findings from the evidence pass conducted under AD-P7-OPEN-01:

1. **The call-site baseline verifies exactly.** The planning figure of
   "approximately 117" signature-broken `enforce_permission(envelope, "STRING")`
   call sites re-runs at **exactly 117 across 13 files** — zero variance.
   Ownership splits **24 call sites on mounted chorais-web surfaces**
   (chaos 13, stress 11) and **93 call sites in unmounted orphan modules**.
2. **"Chorais web retirement" must be re-scoped.** The sutarti operator origin
   **imports shared infrastructure from inside the chorais web package**:
   `chorais/web/rbac` (the unified enforcer layer — `Permission`,
   `permissions_for_role_strings`, `FileRoleManager`, `RoleManager`) and
   `chorais/web/live` (feed/websocket/polling/resilience machinery). These are
   load-bearing dependencies of the governed security estate, NOT retirement
   candidates. P7 retirement is therefore a **surface-layer retirement** with a
   separate authority decision on the shared library (retain in place, or
   relocate — relocation is an architectural act).
3. **A live coherence defect exists on the demonstration login surface.** The
   Presence login page renders "Continue with Microsoft / Continue with Google"
   buttons **unconditionally**, wired to `/auth/login/{provider}` — routes that
   exist only on the transitional web layer and **404 on the authoritative
   origin**. The surface promises capability the operator origin does not
   possess (DA-P1 exposure).
4. **`GET /api/registry/local` is an honest-but-hollow body with zero SPA
   consumers.** It returns `200 {"families": {}}` with an in-code admission
   ("Would populate from local registry"). The providers page consumes only
   `/api/registry/inspect`. Truthfulness disposition required (WP-5).
5. **The registry INDEX.md omission is confirmed.** `.fugue/programmes/INDEX.md`
   tracks 8 programmes; DEMO-ALIGNMENT is not among them (parked item,
   WP-6).

All six work packages mandated by AD-P7-OPEN-01 are catalogued in §3, with
retirement and deferred registers (§6–§7), sequencing (§8), acceptance
criteria (§9), and the authority decision matrix (§10).

---

# 2. Inventory Baseline

## 2.1 Governing references (immutable)

| Baseline | Artefact |
|---|---|
| P6 frozen evaluation record | `P6-EVIDENCE.md`, `P6-test-output.txt`, burn-in 19/19 (`P6-BURN-IN.*`) |
| P6 closure | AD-P6-CLOSE-01 (entered verbatim; `AUTHORITY-DEMO-AL-1-P6-CLOSURE-01.md`) |
| Disposition baseline | `P6-MIGRATION-INVENTORY-RERUN.md` (Category 1: 9 groups · Category 2: 17 routes + 5 WS + auth plane · Category 3: 6 groups · Not-Ported/Not-Created: 13) |
| Predecessor inventory | `WS3-MIGRATION-INVENTORY.md` |
| Tranche record | session-log §1–§29 |

## 2.2 Method of this proposal's evidence pass

Static analysis only — no code modified, nothing deleted, nothing executed
against live runtimes (DA-R2; AD-P7-OPEN-01 constraint). Sources:

- `chorais/web/app.py` mounted-router inventory (runtime, health, auth,
  stress, chaos, live, SPA static mount) — the complete transitional surface.
- Route introspection of `sutarti/web/api.py` + `ROUTE_PERMISSIONS`
  (`sutarti/web/authorisation.py`) for the authoritative origin.
- Call-site re-run: `grep -rn 'enforce_permission(envelope,'` across the
  chorais package — 117 occurrences in 13 files (per-file counts §3/WP-3).
- Consumer verification: grep of `presence/src` for wire dependencies.
- Import verification: grep of `sutarti/` for `chorais.web` dependencies.
- Reference verification: reverse-grep for each candidate module's importers.

## 2.3 Category re-statement at P7 planning time

```text
Category 1 — Still Served From Chorais Web:   9 surface groups (unchanged
                                              in code; dispositions proposed §6)
Category 2 — Already Served From Origin:      17 routes + 5 WS + auth plane
Category 3 — Not Yet Migrated:                6 groups (mesh/chaos/telemetry/
                                              performance/certification →
                                              DEMO-AL:4; OAuth → WP-1)
Category 4 — Explicitly Not Ported/Created:   13 recorded items
```

---

# 3. Work Package Catalogue

## P7-WP-1 — OAuth Surface Assessment

### Evidence

| Surface | Location | Mounted | Consumers |
|---|---|---|---|
| `GET /auth/login/{microsoft,google}` | `chorais/web/auth/endpoints.py` L340–377 | chorais web only (`/auth` prefix) | Presence `lib/api/auth.ts` `startOAuthFlow` → `routes/login/+page.svelte` |
| `GET /auth/callback/{microsoft,google}` | `chorais/web/auth/endpoints.py` L412–501+ | chorais web only | OAuth provider redirect |
| OAuth machinery | `chorais/web/auth/oauth.py` (state store, `OAuthFlow`, `OAuthIdentity`), `chorais/web/auth/providers/{microsoft,google}.py` | library for the above | — |
| OAuth configuration | `set_oauth_config(config.oauth)` — called **only** in `chorais/web/app.py` L87 | — | Origin has no OAuth config path |

**Live coherence finding:** `routes/login/+page.svelte` renders the two OAuth
buttons unconditionally (L118–147). On the consolidated origin these routes do
not exist; clicking either button produces a fetch failure surfaced as
`oauthError`. The authoritative operator origin therefore displays — on its own
served login page — an affordance for capability it does not have.

### Disposition recommendation

**RETIRE-FROM-DEMO-SURFACE (primary recommendation):** remove or
truthfully-gate the OAuth buttons on the Presence login page so the
authoritative surface displays only capability the origin possesses
(Alignment Correction under AD-DA-02; supports WS1-AC posture — one
authentication authority, which is the origin password plane).

**PORT-TO-ORIGIN (alternative, only if the demonstration requires an external
IdP):** re-implement the four routes + state store behind the origin's
governed pathway with `ROUTE_PERMISSIONS` + policy-surface publication. This
expands the origin's authentication plane and is **authority-sensitive**
(see below) — recommend against for DEMO-AL:1; revisit only on demonstration
need.

### Authority-sensitive components

- OAuth client IDs/secrets and redirect-URI configuration (credential
  material — never hardcoded; would require deployment-secrets handling on
  the origin).
- Session issuance on OAuth callback (creates sessions outside the
  password-file RoleManager pathway — would need explicit integration with
  the unified session/authorisation estate).

### Evidence gaps

- Whether any deployment configuration currently supplies `config.oauth`
  (grep shows the setter called only from `app.py` with `config.oauth`;
  the config source in active deployments unverified).
- Whether any non-Presence consumer uses the callback routes (none found in
  this pass; external IdP app registrations would be invisible to static
  analysis).

---

## P7-WP-2 — Chorais Web Residual Surface Review

### Mounted surface inventory (complete — `chorais/web/app.py`)

| # | Surface | Source | Presence consumer | Recommendation |
|---|---|---|---|---|
| 1 | `GET /api/runtime/summary` | `web/routes/runtime.py` | migrated (origin serves) | **RETIRE** (duplicate) |
| 2 | `GET /api/runtime/artifacts[/{name}]` | `web/routes/runtime.py` | migrated | **RETIRE** (duplicate) |
| 3 | `GET /api/runtime/story` | `web/routes/runtime.py` | **none** (verified — zero grep hits) | **RETIRE** (superseded view model) |
| 4 | `GET /api/runtime/operator` | `web/routes/runtime.py` | **none** (verified) | **RETIRE** (superseded view model) |
| 5 | `GET /api/runtime/background` | `web/routes/runtime.py` | none post-P6 (panel renders Unknown) | **RETIRE** (D-1 resolved Unknown) |
| 6 | `GET /api/runtime/plugins[/{name}]` | `web/routes/runtime.py` | none post-P6 (origin catalogue) | **RETIRE** (D-2 superseded model) |
| 7 | `GET /api/health`, `GET /api/ready` | `web/routes/health.py` | probes (origin serves equivalents) | **RETIRE** (duplicate) |
| 8 | `POST /auth/login`, `POST /auth/logout`, `GET /auth/me` | `web/auth/endpoints.py` | wire contract — served by origin | **RETIRE** (superseded; foreign session store was burn-in finding B-1) |
| 9 | OAuth routes (4) | `web/auth/endpoints.py` + `auth/oauth.py` + `auth/providers/*` | login page buttons (defect) | **WP-1 disposition** (§3/WP-1) |
| 10 | `/api/mesh/stress/*` (11 routes) | `chorais/stress/stress_endpoints.py` (mounted via `stress/__init__`) | none found | **DEFER → DEMO-AL:4** (real engine backing: `mesh_stress_engine`, `stress_adapter`; capability recovery candidate) — or retire if :4 declines it |
| 11 | `/api/mesh/chaos/*` | `chorais/chaos/chaos_endpoints.py` (mounted via `chaos/__init__`) | chaos adapter (404 on origin) | **DEFER → DEMO-AL:4** (same rule as #10) |
| 12 | `WS /ws/live`, `GET /api/live/{channel}` | `web/live/routes.py` | none (truthful-but-idle duplicate; origin serves authoritative channels) | **RETIRE** (duplicate) |
| 13 | SPA static mount `/` | `web/app.py` L136 | served by origin (`sutarti/web/api.py` L1004–1010 mounts the same built SPA) | **RETIRE** (duplicate serving; verify origin serving during burn-in of the retirement) |

### Unmounted orphans within the web package (dormant code, zero routes)

| Module | Content | Call sites | Recommendation |
|---|---|---|---|
| `web/mesh/{endpoints,live_ws,telemetry_endpoints,performance_endpoints}.py` | mesh topology/telemetry/performance/WS surfaces | 34 | **RETIRE or ARCHIVE** (never mounted anywhere; telemetry/performance logic is a DEMO-AL:4 rewrite candidate, not a port) |
| `web/plugins/` + `web/plugin_ui_service.py` + `web/plugin_metadata.py` | duplicate plugin surface (UI-schema model) | — | **RETIRE** (superseded by origin registry catalogue — P6 D-2) |
| `web/routes/auth_stub.py` | empty placeholder router (CEIT-2.8.4.2 era), never mounted | — | **RETIRE** (dead placeholder) |
| `web/security/{envelope,envelope_adapter,middleware}.py` | legacy `SecurityEnvelopeRequest` machinery | consumed only by the 13 call-site files | **RETIRE WITH CALL SITES** (see WP-3/WP-4 — single coupled disposition) |
| `web/{csrf,session,rbac,live,telemetry,api,network,config}.py` | mixed: **shared origin dependencies + web-only remnants** | — | **SPLIT — see Dependency Assessment §5** |

### Recommendation summary

**RETIRE** the web surface layer (items 1–9, 12–13 + unmounted orphans) once
the WP-1 decision is taken and origin serving is burn-in verified. **DEFER**
mounted stress/chaos capability to DEMO-AL:4 intake. **SPLIT** the package's
shared infrastructure out of the retirement scope per §5. Retirement is
proposed as disposition records + a burn-in-verified cutover — never
delete-first (DA-R2).

---

## P7-WP-3 — Call-Site Inventory Reconciliation

### Re-run result: exact verification, zero variance

```text
Baseline (WS-3 Ruling 3 / P6 rerun):  ~117 call sites
P7 re-run:                            117 call sites (exact)
Variance:                             0
Method: grep 'enforce_permission(envelope,' — chorais package, *.py
```

### Per-file breakdown with ownership classification

| File | Call sites | Ownership | Retirement risk |
|---|---|---|---|
| `web/mesh/telemetry_endpoints.py` | 17 | **Orphan** (never mounted) | None — dead code |
| `simulator/mesh_endpoints.py` | 13 | **Orphan** (never mounted) | None — dead code |
| `chaos/chaos_endpoints.py` | 13 | **Mounted on chorais web** | Retires with surface #11 (or DEFER with it to :4) |
| `stress/stress_endpoints.py` | 11 | **Mounted on chorais web** | Retires with surface #10 (or DEFER with it to :4) |
| `web/mesh/endpoints.py` | 10 | **Orphan** | None — dead code |
| `providers/external_endpoints.py` | 9 | **Orphan** (zero importers) | None — dead code |
| `runtime/chaos/partition_endpoints.py` | 8 | **Orphan** (zero importers) | None — dead code |
| `runtime/chaos/governance_endpoints.py` | 8 | **Orphan** (zero importers) | None — dead code |
| `providers/governance_endpoints.py` | 8 | **Orphan** (zero importers) | None — dead code |
| `providers/certification_endpoints.py` | 8 | **Orphan** (zero importers) | None — dead code |
| `web/mesh/performance_endpoints.py` | 6 | **Orphan** | None — dead code |
| `providers/provenance_endpoints.py` | 5 | **Orphan** (zero importers) | None — dead code |
| `web/mesh/live_ws.py` | 1 | **Orphan** | None — dead code |
| **Total** | **117** | 24 mounted-web · 93 orphaned | — |

### Protected dependencies

- **None of the 13 files is imported by sutarti or by any mounted origin
  path.** The origin's authorisation flows through `chorais/web/rbac`
  directly — the legacy `enforce_permission(envelope, "STRING")` string-alias
  pattern exists nowhere on the authoritative path.
- The pattern's supporting machinery (`web/security/envelope.py`,
  `envelope_adapter.py`) is consumed only by these same files plus
  `web/security/middleware.py` — a single coupled retirement unit.

### Recommendation

Retire all 117 call sites with their owning modules under the WP-2/WP-4
dispositions: 24 with the chorais-web mounted surfaces (or alongside their
DEMO-AL:4 deferral), 93 as verified dead code. No repair (Ruling 3 upheld).
The reconciliation required no code change — inventory generation re-ran
clean.

---

## P7-WP-4 — envelope.caller_roles Review

### Current usage

`caller_roles` is a field of `DistributedRequestEnvelope`
(`chorais/distributed/endpoints/base.py`, `contracts.py`) consumed in:

- `distributed/endpoints/rbac.py` — `check_routing_rbac` /
  `check_registry_rbac` role-hierarchy checks off the envelope
- `distributed/endpoints/{execution,governance,provenance}.py` — envelope
  construction from `get_user_roles_from_request` or **request-body-declared
  roles**
- `distributed/endpoints/audit.py` — log entries
- Consumer modules of the envelope machinery: `web/security/envelope{,_adapter}.py`,
  `chorais/cli/sutarti_launcher.py`, `chorais/governance/{distributed_endpoint,integration_bridges}.py`

### Authority finding (must be recorded regardless of disposition)

`execution.py` L90–91: *"body-declared roles are authoritative; auth stub is
fallback"* — `caller_roles = exec_request.caller_roles or
get_user_roles_from_request(request)`. A client-supplied role list overrides
the authenticated identity. **This is an authority violation pattern.** It is
off-origin today (verified: nothing on the operator origin depends on
`caller_roles`), but it must never be ported, recovered, or mounted without
first removing the body-declaration trust path.

### Disposition recommendation

**RETIRE-WITH-SURFACE (recommended):** retire `caller_roles` usage together
with the distributed-endpoints/envelope machinery it belongs to, as one
coupled disposition with WP-3's 93 orphaned call sites. The role-authority
model of record is `roles.yaml → RoleManager → Session → RBAC Context →
Enforcer` (WS-3); a parallel envelope-borne role channel is a competing
authority path by construction.

**DEFER-TO-DEMO-AL:4 (alternative):** only if the distributed endpoint
surface is contemplated for capability recovery at :4 — in which case the
recovery must redesign role derivation through the session, and the
body-declared-roles defect becomes a blocking truthfulness item.

### Evidence gaps

- Whether `chorais/cli/sutarti_launcher.py` exercises the envelope path at
  runtime in any operational mode (static analysis shows the import; runtime
  invocation unverified — flagged for the executing work package, not
  resolvable by this proposal).

---

## P7-WP-5 — Registry Truthfulness Pass (`/api/registry/local`)

### Evidence

- Origin route: `sutarti/web/api.py` L553–571, READ-gated, published in
  `ROUTE_PERMISSIONS` — the route is fully governed in authorisation terms.
- Body: `{"node_id": …, "registry_type": "local", "families": {}}` with the
  in-code comment *"Would populate from local registry"* — a 200 response
  whose payload is structurally shaped like data but carries none.
- **Consumers: zero.** The Presence providers page fetches
  `/api/registry/inspect` only. `registry/local` and `registry/distributed`
  have no SPA wire dependency (verified by grep).

### Disposition recommendation

**TRUTHFUL RE-EXPRESSION (recommended), two acceptable forms:**

1. **Truthful implementation:** populate `families` from the real local
   registry state (the same registry the origin already loads for the plugin
   catalogue — precedent exists in `plugin_catalogue()`), OR
2. **Truthful absence:** return an explicit not-implemented signal (e.g.
   HTTP 501 or a body declaring `{"status": "unimplemented"}`) so the API
   cannot be mistaken for an empty registry.

What is NOT acceptable is the current state: `200` + empty payload + an
in-code admission of non-implementation. That is precisely the
"unexplained value" class DA-P1 prohibits.

Given zero SPA consumers, option 2 is lower-risk for DEMO-AL:1; option 1 is
preferable if registry inspection is to be demonstrated (the CLI-parity goal
recorded for the providers page used `inspect`, which already works).

### Authority traceability

Any body change must keep `ROUTE_PERMISSIONS` and the policy surface
consistent (P6-AC-2 posture). No new route is proposed.

---

## P7-WP-6 — Registry Maintenance Reconciliation

### Evidence

- `.fugue/programmes/INDEX.md` tracks 8 programmes (ADR-GOV, ALPHA-DEMO,
  FM-M5, FM-M6, ECOS, HITL-3, Strategic Review Programme, ADR-SKILLS).
  **DEMO-ALIGNMENT is absent** — confirmed by grep this pass.
- Parked per WS-1 authority guidance: *"Do not interrupt WS-1 to address it.
  Touch it at the next registry-affecting act."* — carried through WS-3 and
  P6 closures.

### Disposition recommendation

**INCORPORATE at the next registry-affecting act (recommended),** rather than
opening a registry edit inside P7 planning: the natural registry-affecting
acts immediately ahead are (a) DEMO-AL:1 closure and (b) the AD-P7-REVIEW-01
determination itself. Either is a legitimate trigger; the row should record
programme identity, status (OPEN · ACTIVE-TRANCHE), and pointers to the
programme charter and DEMO-AL:1 records, consistent with the INDEX.md row
format of the other 8 programmes.

**Deferred registry actions carried forward:** none beyond the INDEX.md row
itself were found in this pass; the carry-forward governance records are the
determination chain §21–§29 of the tranche session log, which the row should
reference.

---

# 4. Risk Assessment

| # | Risk | Affected WPs | Likelihood | Impact | Mitigation proposed |
|---|---|---|---|---|---|
| R-1 | **Shared-module mis-scoping** — retiring "chorais web" wholesale would break the origin's security estate (`web/rbac`) and live machinery (`web/live`) | WP-2 | Certain if unscoped | Critical | Retirement scoped to the surface layer; shared modules explicitly excluded (§5); relocation is a separate authority decision |
| R-2 | **Wire-contract regression** — Presence auth/session/CSRF contract must remain byte-identical on the origin after web retirement | WP-2 | Low (origin already serves it) | High | Burn-in of the retirement cutover re-running the WS-1/WS-3/P6 suites before any surface removal |
| R-3 | **OAuth button coherence defect** visible to demonstration observers | WP-1 | Certain (already live) | Medium (credibility) | WP-1 primary recommendation (retire-from-demo-surface) is small and truthfulness-positive |
| R-4 | **Authority violation pattern ported forward** — body-declared caller_roles re-entering any mounted path during :4 recovery | WP-4 | Low if recorded | Critical (authority) | Recorded as a blocking truthfulness item on any future recovery |
| R-5 | **Capability loss misread as regression** — stress/chaos mounted surfaces retire (or defer) and observers expect them | WP-2 | Medium | Low | Truthful-Unknown rendering already established (P6); DEMO-AL:4 intake records the recovery path |
| R-6 | **Registry governance sensitivity** — INDEX.md edit touches programme governance records | WP-6 | — | Medium | Edit only at a recognised registry-affecting act, per the parked ruling |
| R-7 | **Dead-code deletion vs governance discipline** — 93 orphaned call sites invite "just delete it" pressure | WP-3 | Medium | Medium | DA-R2: disposition records first, execution only under AD-P7-REVIEW-01 or successor act |

---

# 5. Dependency Assessment

## 5.1 Origin → chorais.web shared imports (verified — MUST NOT retire)

| sutarti module | Imports from chorais.web |
|---|---|
| `sutarti/web/authorisation.py` | `rbac.Permission`, `rbac.permissions_for_role_strings` |
| `sutarti/web/api.py` | `rbac.Permission`, `live.polling.get_polling_handler`, `live.websocket.get_websocket_live_manager` |
| `sutarti/web/security.py` | `rbac.roles.FileRoleManager`, `rbac.roles.RoleManager` |
| `sutarti/web/live.py` | `live.events.*`, `live.manager.get_live_feed_manager`, `live.websocket.get_websocket_live_manager` |
| `sutarti/web/websocket_handlers.py` | `live.resilience.*` |

**Consequence:** `chorais/web/rbac` and `chorais/web/live` are shared
infrastructure. Two clean end-states exist:

- **S1 — Retain in place:** the chorais web package persists as a library
  host; only its surface layer (app.py, routes/, mounted routers, static
  mount, orphans) retires. Lowest-risk; keeps the "chorais web" name alive
  as a module path.
- **S2 — Relocate:** move `rbac` + `live` to a neutral shared location
  (e.g. `chorais/security/` / `chorais/live/`), then retire the whole web
  package. Cleaner end-state; is an architectural act (import-path changes
  across the governed security estate) requiring its own authority decision
  and full regression evidence.

Recommendation: **S1 for DEMO-AL:1; S2 as a recorded future option** (not
committed).

## 5.2 Build-output dependency

The origin statically serves the Presence SPA from
`chorais/web/static` (`sutarti/web/api.py` L1008). This is a build-artefact
path dependency, not a code dependency — the retirement of web *code* does
not affect it, but the path should eventually be re-homed (recorded; not
urgent).

## 5.3 Coupled retirement unit

`web/security/envelope{,_adapter}.py` + `web/security/middleware.py` +
the 13 call-site files form one coupled unit: the envelope machinery has no
consumer outside that set. They retire together or not at all.

## 5.4 Test dependencies (evidence gap flagged)

The unit suite (9997 passing) necessarily imports many modules under
assessment (e.g. web auth, stress, chaos, distributed endpoints). Retirement
execution will require a test-migration pass — the executing work package
must enumerate affected test files before any removal. This proposal does
not attempt that enumeration (static scope only); it is an identified gap.

---

# 6. Retirement Candidate Register

| ID | Candidate | Evidence | Recommended disposition | Required authority act |
|---|---|---|---|---|
| RC-1 | `web/routes/runtime.py` story/operator view models | Zero Presence consumers (grep) | Retire (superseded by origin `executions` channel + `/api/runtime/summary`) | AD-P7-REVIEW-01 successor execution act |
| RC-2 | `web/routes/runtime.py` background/plugins surfaces | P6 D-1/D-2 dispositions; zero post-P6 wire deps | Retire (superseded model — not ported) | same |
| RC-3 | `web/routes/runtime.py` summary/artifacts duplicates | Origin serves truthfully (Category 2) | Retire duplicates | same |
| RC-4 | `web/routes/health.py` | Origin equivalents live | Retire duplicates | same |
| RC-5 | `web/auth/endpoints.py` password plane (`/auth/*` non-OAuth) | Origin auth plane is authority of record (WS-1) | Retire after cutover burn-in | same |
| RC-6 | OAuth routes + machinery | WP-1 | Retire-from-demo-surface (buttons) + retire web OAuth routes; port-to-origin declined for DEMO-AL:1 | WP-1 decision in AD-P7-REVIEW-01 |
| RC-7 | `web/live/routes.py` duplicate live channel | Truthful-but-idle; origin authoritative | Retire | execution act |
| RC-8 | Web SPA static mount | Origin serves same build output | Retire after origin-serving burn-in | execution act |
| RC-9 | `web/mesh/*` 4 modules (34 call sites) | Never mounted anywhere | Retire or archive; :4 rewrite candidate for telemetry/performance logic | execution act |
| RC-10 | `web/plugins/` + `plugin_ui_service.py` + `plugin_metadata.py` | Superseded by origin registry catalogue (P6 D-2) | Retire | execution act |
| RC-11 | `web/routes/auth_stub.py` | Empty placeholder, never mounted | Retire | execution act |
| RC-12 | `web/security/envelope{,_adapter,middleware}.py` + 93 orphaned call sites | Coupled unit, zero origin consumers | Retire as dead code | execution act |
| RC-13 | `DistributedRequestEnvelope.caller_roles` + consumers | WP-4 authority finding | Retire-with-surface; body-declared-roles defect recorded as blocking on any future recovery | WP-4 decision |
| RC-14 | Providers orphan endpoints (`providers/{external,governance,provenance,certification}_endpoints.py`, `runtime/chaos/{partition,governance}_endpoints.py` — 46 call sites) | Zero importers, never mounted | Retire as dead code (certification logic :4 rewrite candidate under D6 gate) | execution act |
| RC-15 | `simulator/mesh_endpoints.py` (13 call sites) | Simulation surface, never mounted | Retire (simulation ≠ operator capability) | execution act |

# 7. Deferred Candidate Register

| ID | Candidate | Destination | Condition |
|---|---|---|---|
| DC-1 | `/api/mesh/stress/*` (mounted, real engine) | DEMO-AL:4 | Recovery only where demonstrable; retire at :4 if declined |
| DC-2 | `/api/mesh/chaos/*` (mounted) | DEMO-AL:4 | Gated on real chaos-engine wiring |
| DC-3 | Mesh topology/telemetry/performance/WS capability | DEMO-AL:4 | Rewrite candidate, not a port |
| DC-4 | Certification surfaces | DEMO-AL:4 | D6 gate: recorded evidence only |
| DC-5 | Stability surfaces | DEMO-AL:4 at earliest | No web layer exists anywhere |
| DC-6 | `WS /api/chaos/events` client usage (`darkmode/runtime`) | DEMO-AL:4 or client retirement | Truthful connection error today |
| DC-7 | Shared-library relocation (S2) | Future architectural act | Only if authority prefers the cleaner end-state |
| DC-8 | Registry `INDEX.md` re-homing of the static build path | Future housekeeping act | Not urgent |

# 8. Proposed Sequencing Model

```text
PHASE 0 — Decisions (AD-P7-REVIEW-01)
    Authority rules on the §10 matrix: WP-1 OAuth path;
    WP-2 retirement scope (S1 vs S2); WP-4 caller_roles path;
    WP-5 truthfulness form; WP-6 registry trigger.

PHASE 1 — Evidence-only work packages (no behavioural change)
    WP-3 complete (this proposal — verified, no change needed).
    WP-6 INDEX.md row at the chosen registry-affecting act.
    WP-5 truthfulness re-expression (small, origin-only, fully gated).

PHASE 2 — Coherence correction (small, demo-visible)
    WP-1 primary recommendation: OAuth buttons removed/gated on the
    Presence login surface; web OAuth routes retired with the surface.

PHASE 3 — Retirement cutover (requires execution authority + burn-in)
    Sequence within WP-2: story/operator → background/plugins →
    duplicates (health, live, SPA mount) → auth password plane LAST
    (highest wire-contract sensitivity) → orphans (RC-9..RC-15).
    Burn-in after each step; WS-1/WS-3/P6 suites re-run; DA-R2:
    nothing deleted before its replacement is verified serving.

PHASE 4 — Closure inputs
    Migration inventory final re-run; retirement-readiness statement
    for DEMO-AL:1 closure review; CAND-0146 promotion evidence
    contribution (promotion itself remains external and deferred).
```

Rationale: information and coherence work precedes structural retirement;
the auth plane retires last because its wire contract is the most
sensitive; every removal step is preceded by verified origin equivalence
(Add → Validate → Burn-In → Retire, applied retrospectively).

# 9. Acceptance Criteria (proposed, for authority confirmation)

| Criterion | Statement |
|---|---|
| P7-AC-1 | Every identified surface is accounted for in §6/§7 — no unclassified residue remains |
| P7-AC-2 | Every retirement recommendation cites its supporting evidence (zero unevidenced recommendations) |
| P7-AC-3 | All authority-sensitive components explicitly flagged (OAuth credentials, session issuance, registry governance records, shared security estate) |
| P7-AC-4 | Proposed sequencing is internally consistent with DA-R2 and the frozen P6 baseline |
| P7-AC-5 | All deferred items formally recorded with destination + condition |
| P7-AC-6 | All required future authority acts identified in the §10 matrix |
| P7-AC-7 | No implementation activity is proposed as already approved; planning/execution distinction maintained throughout |
| P7-AC-8 | Call-site inventory verified with zero variance against the recorded baseline (117/117) |
| P7-AC-9 | No assumption or evidence gap is left unrecorded (§3 per-WP gaps + §5.4 + Assumptions below) |

# 10. Authority Decision Matrix

| ID | Decision | Options | Recommendation | Act required |
|---|---|---|---|---|
| D-A | OAuth surface (WP-1) | (a) retire-from-demo-surface · (b) port-to-origin · (c) defer | **(a)** — remove/gate buttons; retire web OAuth routes | AD-P7-REVIEW-01 ruling |
| D-B | Web surface retirement scope (WP-2) | (S1) retire surface layer, retain shared rbac/live in place · (S2) relocate shared libs then retire whole package · (c) defer retirement | **S1** for DEMO-AL:1; S2 recorded as future option | AD-P7-REVIEW-01 ruling + execution authorisation |
| D-C | `caller_roles` (WP-4) | (a) retire-with-surface · (b) defer to :4 with redesign condition | **(a)**; body-declared-roles defect recorded as blocking on recovery | AD-P7-REVIEW-01 ruling |
| D-D | `registry/local` (WP-5) | (a) truthful implementation · (b) explicit unimplemented signal · (c) defer | **(b)** for DEMO-AL:1 (zero consumers; lowest risk); (a) if registry inspection enters the demonstration | AD-P7-REVIEW-01 ruling |
| D-E | Registry INDEX.md row (WP-6) | (a) at DEMO-AL:1 closure · (b) at AD-P7-REVIEW-01 · (c) next scheduled refresh | **(a) or (b)** — first recognised registry-affecting act | Registry governance act |
| D-F | Mounted stress/chaos surfaces (WP-2 #10/#11) | (a) defer to DEMO-AL:4 · (b) retire now | **(a) defer** (real engine backing; :4 intake) | AD-P7-REVIEW-01 ruling |
| D-G | 93 orphaned call sites + coupled envelope unit (WP-3/RC-12/14/15) | (a) retire as dead code · (b) archive · (c) retain | **(a) retire**, under execution authority, with test-migration pass | Execution authorisation act |

---

# Assumptions

1. The demonstration does not require external IdP login (basis for WP-1
   primary recommendation). If it does, D-A flips to port-to-origin with
   credential handling as a new authority-sensitive component.
2. The origin password plane is the sole authentication authority for
   DEMO-AL:1 (established WS-1; unchanged by any evidence in this pass).
3. "Retire" in this proposal means disposition-approved removal after
   verified replacement — never delete-first (DA-R2).
4. DEMO-AL:4 retains first claim on capability recovery (stress, chaos,
   mesh, certification, stability) before any of those surfaces is
   considered permanently retired.

# Evidence Gaps (explicit)

1. Active-deployment OAuth config provenance (WP-1) — whether any
   deployment supplies `config.oauth`.
2. Runtime invocation of the envelope path via `cli/sutarti_launcher.py`
   (WP-4) — static import verified; runtime exercise unverified.
3. Test-file dependency enumeration for retirement execution (§5.4) —
   scoped to the executing work package.
4. External IdP app registrations possibly referencing the callback routes
   (invisible to static analysis; WP-1).

---

*End of proposal. This document is preparatory only: it authorises nothing,
executes nothing, and presumes no future authority approval. The next
authority event is AD-P7-REVIEW-01.*
