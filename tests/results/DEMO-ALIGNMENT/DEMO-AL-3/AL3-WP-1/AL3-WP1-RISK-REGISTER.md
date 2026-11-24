# AL3-WP1 — Runtime Alignment Risk Register

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-1 Runtime Path Inventory
**Authority Basis:** AD-DEMO-AL3-OPEN-01 §10 (deliverable 3) · Addendum A2 (risk categories, record structure, severity/disposition scales) · DA-P1
**Method:** Static analysis only; no execution. Every evidence locator is from the current estate.
**Status:** COMPLETE (inventory only — AC-5: no implementation changes performed)

---

## 1. Scope and Categories

Risks are classified per Addendum A2 into one or more of:

```
RTA-1  Runtime Misalignment
RTA-2  Authority Misalignment
RTA-3  Evidence Misalignment
RTA-4  Provenance Misalignment
RTA-5  Narrative Misalignment
RTA-6  Alternative Execution Path
RTA-7  Legacy Surface Leakage
RTA-8  Demonstration Drift
RTA-9  Runtime Unknown
```

Severity scale: CRITICAL / HIGH / MEDIUM / LOW / INFORMATIONAL.
Disposition scale: CORRECT / DEFER / ARCHIVE / REMOVE / ACCEPT.

Carried baselines (WS-1, WS-3, P6, P7, DPI-WP-1, AL4-WP-1/4/5) are not
reopened; risks below arise from AL:3's runtime-alignment lens on the
current estate. DX-FC-CHAOS-01 and DX-FC-STRESS-01 are excluded (§9 of the
opening determination).

---

## 2. Risk Records

Record structure per Addendum A2: ID · Capability · Risk Category ·
Description · Evidence · Runtime Path · Severity · Likelihood ·
Disposition · Owner · Destination.

---

### HIGH (5)

#### R-01 — Sutarti CLI cannot authenticate against the governed origin

| Field | Value |
|---|---|
| Capability | G11-3 `sutarti status/exec/registry/cluster/observe` |
| Category | RTA-2 |
| Description | `SutartiClient` sends no login, session or CSRF material. Every non-exempt command cannot pass governed-origin auth, so the demonstrated CLI journey to governed operations does not execute. |
| Evidence | `sutarti/cli/main.py` (client transport, no auth material); governed routes require session + CSRF |
| Runtime Path | `sutarti/cli/main.py → SutartiClient → sutarti/web/api.py` (blocked at auth hop) |
| Severity | HIGH |
| Likelihood | HIGH (deterministic — absence of auth material is structural) |
| Disposition | CORRECT (post-authority ruling) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q3** — credential-acquisition posture ruling required before any correction |

#### R-02 — HITL-2 WebSocket channels exist outside the WS-3 classification model

| Field | Value |
|---|---|
| Capability | G6-3 `/ws/presence`, `/ws/observability`, `/ws/registry`, `/ws/cluster` |
| Category | RTA-2 |
| Description | Four live WS endpoints have no `ROUTE_PERMISSIONS` entries, no subscription RBAC and no producers. Only `/ws/live` is classified and RBAC-gated. Narrative presents the channels (SHOW) but no governed pathway executes. |
| Evidence | `sutarti/web/api.py` WS route registrations vs `ROUTE_PERMISSIONS` table (no entries for the four channels) |
| Runtime Path | client → WS route (unclassified) → no producer |
| Severity | HIGH |
| Likelihood | MEDIUM (exposure depends on deployment surface) |
| Disposition | CORRECT (classify + gate or retire) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q1** — identity-plane classification ruling |

#### R-03 — Cluster proxy drops session cookie and CSRF material

| Field | Value |
|---|---|
| Capability | G8-3 cluster proxy routes |
| Category | RTA-2 |
| Description | The proxy forwarding path drops authentication material that every other governed route enforces, constituting an authority bypass on a demonstrated surface. |
| Evidence | `sutarti/web/api.py:877-882` |
| Runtime Path | client → proxy route → peer (cookie/CSRF dropped in transit) |
| Severity | HIGH |
| Likelihood | MEDIUM (requires proxy use) |
| Disposition | CORRECT |
| Owner | DEMO-AL:3 successor work package |
| Destination | Successor WP (grouped with Q1/Q3 identity-plane rulings) |

#### R-04 — Legacy resurrection path outside the governed origin

| Field | Value |
|---|---|
| Capability | G16-1 `chorais/web/app.py` + `docker-compose` estate |
| Category | RTA-6, RTA-7 |
| Description | An alternate, runnable serving path exists outside the governed origin with no WS-3 classification, no evidence and no provenance. It would produce a materially different (ungoverned) result for the same demonstrated capabilities. |
| Evidence | `chorais/web/app.py`; docker-compose estate |
| Runtime Path | `chorais/web/app.py` serving path (parallel to `sutarti/web/api.py`) |
| Severity | HIGH |
| Likelihood | LOW (unmounted in demonstrated journeys; resurrection vector remains) |
| Disposition | ARCHIVE (ownership previously routed to AL:4/C9 intake) |
| Owner | DEMO-AL:4/C9 intake (per AD-DEMO-AL2-COMPOSITE-01 Q3/C9 scope — includes retired-estate reactivation vectors) |
| Destination | Authority question **Q6** — ownership confirmation; AL:3 performs no archival execution |

#### R-05 — Sutarti CLI documentation omits authentication entirely

| Field | Value |
|---|---|
| Capability | G11-6 sutarti CLI documentation |
| Category | RTA-5 |
| Description | Operator/developer documentation presents governed CLI journeys with no authentication precondition, in direct conflict with R-01 runtime reality. |
| Evidence | sutarti CLI docs (all non-exempt commands presented without auth) |
| Runtime Path | n/a (narrative surface) |
| Severity | HIGH |
| Likelihood | HIGH (any reader attempting the documented journey hits R-01) |
| Disposition | CORRECT (batched with Q4 narrative corrections) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q4** |

---

### MEDIUM (14)

#### R-06 — chord run/test produces no evidence artefact

| Field | Value |
|---|---|
| Capability | G10-1, G10-2 |
| Category | RTA-3 |
| Description | Execution is real but flows through `DefaultRuntimeLoop` rather than `SutartiRuntime`, bypassing observability and trace recording. The demonstrated workflow does not terminate in evidence (RA-C5 failure). |
| Evidence | `chord/cli.py` → `runtime_adapter.execute_runtime` → `run_chord.py:612`; no persistence call on the chord path |
| Runtime Path | chord CLI → run_chord chain → DefaultRuntimeLoop (no evidence leg) |
| Severity | MEDIUM |
| Likelihood | HIGH (every invocation) |
| Disposition | CORRECT or ACCEPT (correction-vs-capability ruling required) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q2** |

#### R-07 — HITL-2 WS channels have no producers

| Field | Value |
|---|---|
| Capability | G6-3 (producer dimension, distinct from R-02's authority dimension) |
| Category | RTA-9 |
| Description | Even if classified and gated, the four WS channels have no data producers; they can never emit truthful content in the current estate. |
| Evidence | No producer code paths feeding the four channels; only `_log_event` (`core.py:442-466`) feeds `/ws/live` estate |
| Runtime Path | no producer → channel |
| Severity | MEDIUM |
| Likelihood | HIGH (structural absence) |
| Disposition | REMOVE or DEFER |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q1** (single ruling covers R-02 + R-07) |

#### R-08 — Registry convergence status is vacuous / `last_sync` dead

| Field | Value |
|---|---|
| Capability | G7-4 |
| Category | RTA-3, RTA-9 |
| Description | `last_sync` is declared but never written; `converged` reports true under no-handshake conditions. The surface truthfully renders runtime output, but the runtime output itself is degenerate. |
| Evidence | `distributed.py:125` (declaration) vs `:249` (no writer) |
| Runtime Path | `distributed_registry.get_convergence_status()` → surface |
| Severity | MEDIUM |
| Likelihood | HIGH (deterministic) |
| Disposition | CORRECT (render unknown rather than vacuous converged) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Successor WP (grouped with presence/fabric unknown-state corrections) |

#### R-09 — Cluster join performs no network handshake

| Field | Value |
|---|---|
| Capability | G8-1, G8-2 |
| Category | RTA-8 |
| Description | Join is local-only bookkeeping; peer health remains `unknown`; convergence is vacuously true. Demonstrated cluster journeys imply multi-node behaviour that does not execute. |
| Evidence | `sutarti/core.py:355-366` ("In real implementation, would make HTTP call") |
| Runtime Path | join route → local membership record only |
| Severity | MEDIUM |
| Likelihood | HIGH (deterministic) |
| Disposition | CORRECT (narrative wording) or DEFER (capability to future tranche) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q4** (wording) / future capability intake (behaviour) |

#### R-10 — Shutdown semantics diverge from narrative

| Field | Value |
|---|---|
| Capability | lifecycle wording (join/shutdown narrative claims) |
| Category | RTA-8 |
| Description | Runtime winds down but the server keeps serving after shutdown, diverging from the demonstrated stop semantics. |
| Evidence | `sutarti/web/api.py:904` (post-wind-down serving) |
| Runtime Path | shutdown handler → runtime wind-down; server continues |
| Severity | MEDIUM |
| Likelihood | MEDIUM (visible only after shutdown) |
| Disposition | CORRECT (narrative wording) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q4** |

#### R-11 — Presence read route mutates state

| Field | Value |
|---|---|
| Capability | G9-1 `GET /api/presence` |
| Category | RTA-1 |
| Description | A read-classified route mutates `last_heartbeat` as a side effect, violating read semantics and DPI read-only expectations for GET surfaces. |
| Evidence | presence route handler mutation of `last_heartbeat` |
| Runtime Path | GET /api/presence → handler → presence state mutation |
| Severity | MEDIUM |
| Likelihood | HIGH (every poll) |
| Disposition | CORRECT |
| Owner | DEMO-AL:3 successor work package |
| Destination | Successor WP |

#### R-12 — Presence presentation serves hardcoded defaults

| Field | Value |
|---|---|
| Capability | G9-3 |
| Category | RTA-5 |
| Description | `degraded_nodes: 0` hardcoded and a local-node stub are served without producers — fabricated presentation values of the AL:1 class on an AL:3 surface. |
| Evidence | `api.py:1081` (`degraded_nodes: 0`), `api.py:1031-1039` (local-node stub) |
| Runtime Path | presentation layer → hardcoded values (no producer) |
| Severity | MEDIUM |
| Likelihood | HIGH (every render) |
| Disposition | CORRECT (render unknown/remove) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q5** |

#### R-13 — HTTPException rewrap converts deliberate 4xx into 500

| Field | Value |
|---|---|
| Capability | G6-4 error surface |
| Category | RTA-1 |
| Description | Deliberate client-error responses (including the structured 501 registry denials) are rewrapped as 500s on egress, degrading error-surface fidelity for operators and tests. |
| Evidence | HTTPException rewrap in the API layer (observed during route-behaviour analysis) |
| Runtime Path | handler → HTTPException → rewrap → 500 |
| Severity | MEDIUM |
| Likelihood | MEDIUM (affects deliberate-denial paths) |
| Disposition | CORRECT |
| Owner | DEMO-AL:3 successor work package |
| Destination | Successor WP |

#### R-14 — Orphan WS-consuming SPA pages

| Field | Value |
|---|---|
| Capability | G15-1 `/darkmode/runtime`, `/mesh/live` |
| Category | RTA-7 |
| Description | Pages fetch WS endpoints that do not exist (`WS /api/chaos/events`, `WS /api/mesh/telemetry/ws`); `/darkmode/runtime` additionally lacks truthful-unknown handling, presenting failure as silence rather than Unknown. |
| Evidence | `presence/src/routes/darkmode/runtime`, `presence/src/routes/mesh/live` fetch targets vs absence in `api.py` WS registrations |
| Runtime Path | SPA page → absent WS endpoint (no truthful-unknown) |
| Severity | MEDIUM |
| Likelihood | MEDIUM (reachable by URL) |
| Disposition | CORRECT (truthful-unknown) or REMOVE |
| Owner | DEMO-AL:3 successor work package |
| Destination | Successor WP (pattern: `lib/api/surface.ts:34-86` + `SurfaceUnknown.svelte` is the established mechanism) |

#### R-15 — Unreachable performance detail view

| Field | Value |
|---|---|
| Capability | G15-2 `/performance/[node]` |
| Category | RTA-7 |
| Description | The detail view is linked only via broken `/performance/node/{id}` links, making a demonstrated journey unreachable. |
| Evidence | broken link generation in performance page links |
| Runtime Path | listing page → broken link → dead route |
| Severity | MEDIUM |
| Likelihood | HIGH (every navigation attempt) |
| Disposition | CORRECT (fix links) or REMOVE (if detail view is not a claimed journey) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q7** (SPA presentation for AL4 surfaces) |

#### R-16 — Narrative documentation drift batch

| Field | Value |
|---|---|
| Capability | G11-7 ghost commands; G10-7 dead flags; G14-6 stale visualise docs |
| Category | RTA-5 |
| Description | Documentation surfaces claims without runtime: `chord audit`, `--determinism`, `--pin-versions`, `compile`/`validate`, unwired `upgrade`; dead flags (`--output`, `--output-format`, `--envelope-version`, `--namespace`) parsed never consumed; visualise docs describe pre-E-3A behaviour. |
| Evidence | `docs/cli/chord/visualise/index.md`, `docs/guides/mermaid-visualization.md`, CLI help text, unwired `upgrade` module |
| Runtime Path | n/a (narrative surfaces) |
| Severity | MEDIUM |
| Likelihood | HIGH (any doc-following journey) |
| Disposition | CORRECT (narrative corrections; no capability implied) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q4** |

#### R-17 — `/auth/me` unclassified

| Field | Value |
|---|---|
| Capability | G5-2 |
| Category | RTA-2 |
| Description | A live identity-plane endpoint carries no ROUTE_PERMISSIONS classification; alignment is UNKNOWN rather than inferred. |
| Evidence | absence of `/auth/me` entry in `ROUTE_PERMISSIONS` |
| Runtime Path | client → `/auth/me` (unclassified) |
| Severity | MEDIUM |
| Likelihood | MEDIUM (used by SPA session flows) |
| Disposition | CORRECT (classify) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q1** |

#### R-18 — Engine telemetry declared but not wired to the serving origin

| Field | Value |
|---|---|
| Capability | G17-1 (`sutarti/cluster/*` telemetry estate) |
| Category | RTA-9 |
| Description | Declared telemetry capability is unreachable from the operator origin; execution flows through `run_chord_file`. Recorded as truthful absence, not recovered under AL:3. |
| Evidence | execution path analysis (origin → core → run_chord chain; engine runtime not reachable) |
| Runtime Path | engine telemetry module (no wiring) |
| Severity | MEDIUM |
| Likelihood | HIGH (structural) |
| Disposition | ACCEPT (truthful absence) / DEFER (future capability) |
| Owner | Future capability intake |
| Destination | Future-tranche evaluation (consistent with AL4-WP-1 treatment) |

#### R-19 — Observability persistence is memory-only

| Field | Value |
|---|---|
| Capability | G2-4 |
| Category | RTA-3 |
| Description | The event log and `active_executions` do not survive restart; evidence exists only in-memory. Trace artefacts (the durable evidence leg) are produced solely by the congregation path. |
| Evidence | `_log_event` (`core.py:442-466`); no persistence calls for log/active executions |
| Runtime Path | observability state (memory) — no disk leg |
| Severity | MEDIUM |
| Likelihood | HIGH (every restart) |
| Disposition | CORRECT or ACCEPT (ruling required on whether EXPLAIN-strength claim suffices) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Grouped with authority question **Q2** (evidence parity family) |

---

### LOW (6)

#### R-20 — Dormant zero-importer client modules

| Field | Value |
|---|---|
| Capability | G15-3 |
| Category | RTA-7 |
| Description | Unmounted modules (`lib/api/presence.ts`, `lib/live/*_ws.ts`, `lib/security/{certification,envelope}.ts`) with zero importers. No divergence executes because no demonstration path reaches them. |
| Evidence | import-graph analysis (zero importers) |
| Runtime Path | none (unmounted) |
| Severity | LOW |
| Likelihood | LOW |
| Disposition | ARCHIVE or REMOVE (housekeeping) |
| Owner | DEMO-AL:3 successor work package (housekeeping track) |
| Destination | Successor WP housekeeping |

#### R-21 — `sutarti exec --persona/--scenario` is echo-only

| Field | Value |
|---|---|
| Capability | G11-4 |
| Category | RTA-5 |
| Description | Flags are accepted and echoed without persona/scenario execution (`core.py:503-507`). |
| Evidence | `sutarti/core.py:503-507` |
| Runtime Path | exec route → echo |
| Severity | LOW |
| Likelihood | MEDIUM (only when flags used) |
| Disposition | CORRECT (narrative wording) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Authority question **Q4** |

#### R-22 — `sutarti stop` peer resolution unknown

| Field | Value |
|---|---|
| Capability | G11-5 |
| Category | RTA-9 |
| Description | Stop proxies to peer `"local"` whose presence in `mesh_peers` is runtime-dependent; static analysis cannot determine the resolution outcome. Unknown recorded, not inferred. |
| Evidence | `sutarti/cli/main.py` stop proxy path |
| Runtime Path | stop → peer `"local"` resolution (runtime-dependent) |
| Severity | LOW |
| Likelihood | MEDIUM |
| Disposition | ACCEPT (until runtime observation is possible) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Runtime verification in a successor WP |

#### R-23 — Trace store dual naming generations

| Field | Value |
|---|---|
| Capability | G12-3 |
| Category | RTA-4 |
| Description | `outputs/traces/` holds 129 artefacts across two naming generations (116 UUID, 13 exec-N). Both are real and DPI-consumable; consumers must handle both forms. |
| Evidence | trace store listing (129 files) |
| Runtime Path | two producer generations → single store |
| Severity | LOW |
| Likelihood | LOW |
| Disposition | ACCEPT |
| Owner | DEMO-AL:3 successor work package (documentation-level) |
| Destination | Recorded; no action commissioned |

#### R-24 — Cognition path is a legitimate second trace producer

| Field | Value |
|---|---|
| Capability | G16-2 |
| Category | RTA-4 |
| Description | `chorais cognition run/file` writes the same `outputs/traces/` store via `persist_run_trace_artefact` — legitimate and evidenced, but provenance consumers must attribute both producers correctly. |
| Evidence | `chorais/cli/cognition_integration.py:362-483` |
| Runtime Path | congregation path → shared trace store |
| Severity | LOW |
| Likelihood | LOW |
| Disposition | ACCEPT |
| Owner | DPI-WP-1 baseline consumers |
| Destination | Recorded; DPI-B already consumes the store |

#### R-25 — SPA page producer verification gap (method-limited)

| Field | Value |
|---|---|
| Capability | G13-3 settings, G14-2 plugins, G14-3 providers |
| Category | RTA-9 |
| Description | Static analysis could not verify the runtime producers behind three SPA surfaces. Recorded PARTIAL with explicit limitation rather than inferred alignment. |
| Evidence | absence of verified producer paths in static analysis |
| Runtime Path | SPA → governed routes → producer (unverified) |
| Severity | LOW |
| Likelihood | LOW |
| Disposition | ACCEPT (until runtime verification) |
| Owner | DEMO-AL:3 successor work package |
| Destination | Runtime verification in a successor WP |

---

### INFORMATIONAL (2)

#### R-26 — AL:2 register citation drift

| Field | Value |
|---|---|
| Capability | cross-tranche provenance |
| Category | RTA-9 |
| Description | AL:2-era line citations against `api.py` have drifted (AL:4 routes added since). Re-verified against the current estate during this WP; drift is documentary, not behavioural. |
| Evidence | current `api.py` route table vs AL:2 register locators |
| Runtime Path | n/a |
| Severity | INFORMATIONAL |
| Likelihood | n/a |
| Disposition | ACCEPT |
| Owner | Programme record |
| Destination | Recorded in session log; registers to cite current locators going forward |

#### R-27 — Post-register estate drift (observed, not re-litigated)

| Field | Value |
|---|---|
| Capability | cross-tranche provenance |
| Category | RTA-9 |
| Description | `lib/stability/adapter.ts` removal executed after the AL:2 register snapshot (DV-06; archive verified, G15-4); story twin / `story_mode.py` archived beyond the register's "no deletion in AL:2" statement. C11 ARCHIVE FINAL (Q2) remains authoritative. |
| Evidence | archive locations verified during discovery |
| Runtime Path | n/a |
| Severity | INFORMATIONAL |
| Likelihood | n/a |
| Disposition | ACCEPT |
| Owner | Programme record |
| Destination | Recorded in inventory §20; no disposition reopened |

---

## 3. Category Coverage

| Category | Risks |
|---|---|
| RTA-1 Runtime Misalignment | R-11, R-13 |
| RTA-2 Authority Misalignment | R-01, R-02, R-03, R-17 |
| RTA-3 Evidence Misalignment | R-06, R-08, R-19 |
| RTA-4 Provenance Misalignment | R-23, R-24 |
| RTA-5 Narrative Misalignment | R-05, R-12, R-16, R-21 |
| RTA-6 Alternative Execution Path | R-04 |
| RTA-7 Legacy Surface Leakage | R-04, R-14, R-15, R-20 |
| RTA-8 Demonstration Drift | R-09, R-10 |
| RTA-9 Runtime Unknown | R-07, R-08, R-18, R-22, R-25, R-26, R-27 |

All nine RTA categories are exercised.

---

## 4. Runtime Alignment Heatmap

| Metric | Count |
|---|---|
| Aligned | 41 |
| Partial | 17 |
| Misaligned | 8 |
| Unknown | 2 |
| **Total capabilities** | **68** |
| | |
| Critical risks | 0 |
| High risks | 5 |
| Total risks | 27 |

Severity distribution: 0 CRITICAL · 5 HIGH (R-01..R-05) · 14 MEDIUM ·
6 LOW · 2 INFORMATIONAL.

Readiness note: the five HIGH risks cluster into three authority questions
(Q1 identity-plane/WS classification, Q3 sutarti CLI auth posture, Q6
legacy-path ownership) plus two narrative corrections (Q4). No HIGH risk
indicates fabricated success on a PROVE-classified governed surface; the
governed origin, fabric, performance, telemetry and provenance paths
remain clean under the runtime-alignment lens.

END OF DELIVERABLE
