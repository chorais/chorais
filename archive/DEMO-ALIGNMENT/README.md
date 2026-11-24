# DEMO-ALIGNMENT P7 Phase-4 Retirement Archive

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:1 Surface Alignment
**Authority basis:** AD-P7-PHASE4-COMPOSITE-01 (Stage 4A) as refined by the
Programme Authority during execution (2026-11-24): retirement is implemented
as **archive-in-full rather than deletion** — every retired item is moved to
this archive at its mirrored repository path so that reinstatement never
depends on reconstruction from git history and no development context is
lost.

Guiding statement (authority): *"Aligning for the demo should not make the
system appear cleaner but functionally weaker."* This archive preserves
reinstatement capability for every retired estate.

## Disposition register (source: AD-P7-WP7-REVIEW-01 / AD-P7-PHASE4-COMPOSITE-01)

| Estate | Disposition | Archived here |
|---|---|---|
| Distributed Execution (D1) | RETIRE → ARCHIVED IN FULL | `chorais/distributed/` |
| Simulator Estate (D8) | RETIRE → ARCHIVED IN FULL | `chorais/simulator/` |
| Provider endpoint HTTP skins (broken-auth) | RETIRE → ARCHIVED | `chorais/providers/*_endpoints.py` |
| Duplicate plugin web surface | RETIRE → ARCHIVED IN FULL | `chorais/web/plugins/`, `plugin_metadata.py`, `plugin_ui_service.py` |
| Orphan web/mesh endpoint surfaces | RETIRE → ARCHIVED | `chorais/web/mesh/{endpoints,live_ws,telemetry_endpoints,performance_endpoints}.py` |
| Duplicate routing surface (`web/api`) | RETIRE → ARCHIVED | `chorais/web/api/routing_endpoints.py` |
| Dead auth route stub | RETIRE → ARCHIVED | `chorais/web/routes/auth_stub.py` |
| Estate test suites | RETIRE → ARCHIVED WITH ESTATES | `tests/unit/…` (mirrored) |
| Integration auth suites (duplicate auth-session surface, Stage 4B) | RETIRE → ARCHIVED WITH ESTATE | `tests/integration/test_auth_{login_logout,me,rbac_enforcement,oauth_microsoft,oauth_google}_x27.py` |
| Web mode integration suites (duplicate runtime/health/auth surface, Stage 4B) | RETIRE → ARCHIVED WITH ESTATE | `tests/integration/test_web_{standalone,embedded}_x27.py` |

Companion archive: `archive/P7/` holds concept extracts (planner/scheduler/
stability-envelope-propagation, provider certification engine). Stage 4A
completion note (2026-11-24): the four planner/scheduler originals were
removed from the live tree after copy-identity verification and their two
coupled test files were archived with them (`archive/P7/distributed-concepts/
tests/`); see that archive's README for the residual recorded against
`chorais/runtime/distributed_routing_endpoints.py`.

### Test-archive provenance (2026-11-24, Stage 4A/4B close-out)

The `tests/integration/` entries above were archived under the estate-coupled test rule during Phase-4 close-out, not in the original
4A/4B passes: each file's assertions target retired routes (duplicate
auth-session surface, duplicate runtime/health surfaces) and returned
404 against the live tree. The retained auth machinery remains covered
in-tree by `tests/unit/test_auth_*.py` (120 pass) and the sutarti origin
suites; the archived integration files exercised the legacy
`chorais.web.app` surface, which no longer serves those routes.

## What was NOT retired (and why it is absent from this archive)

- `chorais/web/rbac/` + `chorais/web/live/` machinery — protected origin
  dependencies (D-B exclusion).
- `chorais/chaos/`, `chorais/stress/` — DEFERRED to DEMO-AL:4 intake
  (R-10); remain mounted.
- `chorais/runtime/chaos/{partition,governance}_endpoints.py` — DEFERRED
  (DP-PH4-1 ruling).
- OAuth backend (`web/auth/oauth.py`, `web/auth/providers/`) — preserved
  in place per D-A.
- Provider certification engine (`providers/certification*.py`) — retained
  in tree per R-9 ARCHIVE (copy at `archive/P7/provider-certification-engine/`).

## Reinstatement guidance

1. Reinstatement is a **governance act**, not a code operation: any estate
   recovered from this archive requires an authority determination (and, if
   it re-enters the operator origin, satisfaction of the binding
   preconditions recorded in P7-WP-7 §4 — governed `require_permission`
   authorisation, truthful data sourcing, published `ROUTE_PERMISSIONS`).
2. Copy the mirrored paths back to the repository root. Package `__init__`
   files that referenced retired modules were amended in the live tree
   (`chorais/web/mesh/__init__.py`, `chorais/web/routes/__init__.py`); the
   original pre-cutover versions are recoverable from git history at
   commit preceding the P7 Phase-4 cutover.
3. Known reinstatement hazards (from P7-WP-7 evidence — must be remediated
   before any mount):
   - distributed estate: synthetic success reporting
     (`endpoints/execution.py:253–263`), body-declared roles
     (`execution.py:91–92`), dead `enforce_permission(envelope, "string")`
     signature throughout;
   - simulator: fabricates mesh state by design (AP-1 liability);
   - provider endpoint skins: auth-optional pattern, orphaned routes;
   - deferred estates (`chorais/chaos/`, `chorais/stress/`) share the dead
     envelope auth signature and three RBAC vocabularies.

## Provenance

All 78 archived files moved verbatim (no content edits) during the P7
Phase-4 cutover on 2026-11-24, immediately after creation of this archive
(PH4-AC-2: archives recorded before retirement). Git history at the
pre-cutover commit is the secondary provenance trail (AD-P7-REVIEW-01
Condition 4).

## AL:2 additions (2026-11-24, DEMO-AL:2 Final Cycle)

The following estates were archived under DEMO-AL:2 Narrative Alignment,
extending the register beyond the P7 Phase-4 boundary. The same
archive-in-full rule applies: reinstatement is a governance act requiring
an authority determination.

| Estate | Disposition | Authority basis | Archived here |
|---|---|---|---|
| `presence/src/lib/api/auth.ts` | ARCHIVE (user-facing OAuth residue removed; backend preservation unchanged per D-A) | AD-DEMO-AL2-COMPOSITE-01 Q5 | `presence/src/lib/api/auth.ts` |
| `presence/src/lib/stability/adapter.ts` | REMOVE → ARCHIVED (DV-06: unmounted, divergent, non-authoritative, no recovery destination) | AD-DEMO-AL2-FINAL-CYCLE-01 §2 | `presence/src/lib/stability/adapter.ts` |
| `chorais/runtime/user_runtime/story_mode.py` | ARCHIVE FINAL (C11 Story Twin, per Q2) | AD-DEMO-AL2-COMPOSITE-01 Q2; AD-DEMO-AL2-FINAL-CYCLE-01 §3 | `chorais/runtime/user_runtime/story_mode.py` |
| `tests/unit/test_user_runtime_story_mode_x27.py` | ARCHIVED WITH ESTATE (C11/D6 atomic archive) | AD-DEMO-AL2-COMPOSITE-01 Q2; C9-INTAKE D6 | `tests/unit/test_user_runtime_story_mode_x27.py` |

Notes: the Story Twin archive is atomic per C9-INTAKE D6 — the archive
copy was created and verified before live removal, and the one live
consumer beyond package imports (the integration test
`tests/integration/test_user_runtime_end_to_end_x27.py`) was reconciled
in the same pass (import, two scenario blocks, and the
`test_story_serialization` method retired with provenance comments).
The `story_mode.py` orphan export surface remains recorded as a candidate
for DEMO-AL:4 intake (Q2 ruling); reinstatement would additionally
require satisfaction of the P7-WP-7 §4 preconditions above.

## AL:3 additions (2026-11-24, AL3-WP-2 Runtime Alignment Corrections)

The following estates were archived under DEMO-AL:3 Runtime Alignment
(AL3-WP-2, Track A/D). The same archive-in-full rule applies (AL3-P7,
AL3-P13): every archive preserves provenance, authority chain, file
history, design intent and recovery possibility; reinstatement remains a
governance act requiring an authority determination.

| Estate | Disposition | Authority basis | Archived here |
|---|---|---|---|
| `sutarti/web/websocket_handlers.py` | ARCHIVE (Q1 classify-or-archive: no runtime producer and no strategic consumer for the 4 HITL-2 channels; `/ws/live` retained) | AD-AL3-WP1-REVIEW-01 Q1; AL3-WP2-COMMISSION-01 Track A (A-2) | `sutarti/web/websocket_handlers.py` |
| `presence/src/lib/api/presence.ts` | ARCHIVE (dormant client module; zero importers in live tree) | AL3-WP2-COMMISSION-01 Track D (R-20) | `presence/src/lib/api/presence.ts` |
| `presence/src/lib/live/presence_ws.ts` | ARCHIVE (dormant WebSocket client for archived `/ws/presence` channel) | AL3-WP2-COMMISSION-01 Track D (R-20) | `presence/src/lib/live/presence_ws.ts` |
| `presence/src/lib/live/cluster_ws.ts` | ARCHIVE (dormant WebSocket client for archived `/ws/cluster` channel) | AL3-WP2-COMMISSION-01 Track D (R-20) | `presence/src/lib/live/cluster_ws.ts` |
| `presence/src/lib/live/observability_ws.ts` | ARCHIVE (dormant WebSocket client for archived `/ws/observability` channel) | AL3-WP2-COMMISSION-01 Track D (R-20) | `presence/src/lib/live/observability_ws.ts` |
| `presence/src/lib/live/registry_ws.ts` | ARCHIVE (dormant WebSocket client for archived `/ws/registry` channel) | AL3-WP2-COMMISSION-01 Track D (R-20) | `presence/src/lib/live/registry_ws.ts` |
| `presence/src/lib/security/certification.ts` | ARCHIVE (dormant surface; its only importer `presence/tests/certification.spec.ts` archived atomically) | AL3-WP2-COMMISSION-01 Track D (R-20) | `presence/src/lib/security/certification.ts` |
| `presence/src/lib/security/envelope.ts` | ARCHIVE (dormant surface; zero importers in live tree) | AL3-WP2-COMMISSION-01 Track D (R-20) | `presence/src/lib/security/envelope.ts` |
| `presence/tests/certification.spec.ts` | ARCHIVED WITH ESTATE (atomic with `certification.ts`) | AL3-WP2-COMMISSION-01 Track D (R-20) | `presence/tests/certification.spec.ts` |

Notes: all AL:3 archives were moved verbatim (no content edits).
`presence/src/lib/live/mesh_ws.ts` was assessed and **retained in the
live tree** — it is wired to `presence/src/routes/mesh/live/+page.svelte`.
Full per-estate P13 records (original location, ownership history,
authority chain, disposition rationale, restoration instructions,
capability impact) are held in
`tests/results/DEMO-ALIGNMENT/DEMO-AL-3/AL3-WP-2/AL3-WP2-ARCHIVE-REGISTER.md`.
`ws_error_formatter.py` was assessed and retained: it is imported by two
retained test files and is not handler-coupled.
