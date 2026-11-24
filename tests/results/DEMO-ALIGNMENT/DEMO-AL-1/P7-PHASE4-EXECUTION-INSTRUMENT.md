# P7-PHASE4 EXECUTION INSTRUMENT (DRAFT — FOR AUTHORITY ISSUANCE)
## DEMO-AL:1 Surface Alignment — Retirement Cutover

**Instrument ID:** P7-PHASE4-EXECUTION-INSTRUMENT-D1
**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1
**Work Package:** P7 Phase 4 — Structured Retirement Cutover
**Authority Basis:** AD-P7-REVIEW-01 (D-A, D-B, D-C, conditions 1–5) ·
AD-P7-WP7-REVIEW-01 (R-1–R-11) · AD-P6-CLOSE-01 (frozen baseline)
**Prepared By:** Zed (Technical Lead / Executor)
**Status:** DRAFT — execution is NOT authorised until issued at
**P7-PHASE4-EXECUTION-AUTHORITY-01**
**Date:** 2026-11-24

---

# 1. Purpose

This instrument implements the retirement rulings of AD-P7-REVIEW-01 and
AD-P7-WP7-REVIEW-01 as a single structured cutover, executed under DA-R2
(Add → Validate → Burn-In → Retire; never delete-first), with a complete
provenance trail (AD-P7-REVIEW-01 Condition 4) and per-phase burn-in
evidence (Condition 5).

It disposes the following estates:

1. **D-B** — Chorais web surface layer (surface items only; shared
   infrastructure excluded).
2. **D-C** — `caller_roles` pathway, retiring with its owning surface.
3. **R-2 (D1)** — Distributed execution estate; RETIRE with mandated
   ARCHIVE of planner, scheduler and stability-envelope-propagation
   concepts.
4. **R-9 (D8)** — Simulator estate RETIRE; provider certification engine
   ARCHIVE.

Nothing in this instrument touches the governed origin (`sutarti/`), the
Presence SPA source, or the Presence wire contract.

---

# 2. Retirement Scope

## 2.1 Web surface layer (D-B, option S1)

The following are retired from `chorais/web/app.py` and their owning
modules retired from the tree:

| # | Surface | Source | Basis |
|---|---------|--------|-------|
| 1–6 | `/api/runtime/summary`, `/api/runtime/artifacts[/{name}]`, `/api/runtime/story`, `/api/runtime/operator`, `/api/runtime/background`, `/api/runtime/plugins[/{name}]` | `web/routes/runtime.py` (whole module) | Duplicates or superseded views; origin serves authoritatively; P6 resolved background/plugins as Truthful Unknown |
| 7 | `/api/health`, `/api/ready` | `web/routes/health.py` (whole module) | Duplicate probes; origin serves equivalents |
| 8 | `/auth/login`, `/auth/logout`, `/auth/me` | `web/auth/endpoints.py` — session-store routes; OAuth backend modules (`oauth.py`, `providers/*`) remain **preserved in place** per D-A | Superseded; foreign session store was burn-in finding B-1 |
| 12 | `WS /ws/live`, `GET /api/live/{channel}` | `web/live/routes.py` (router only) | Truthful-but-idle duplicate; origin serves authoritative channels |
| 13 | SPA static mount `/` in `chorais/web/app.py` | mount entry only | Duplicate serving; **`chorais/web/static/` itself is NOT touched** — the origin mounts the same built SPA (`sutarti/web/api.py:1014–1020`) |

Unmounted orphan modules within the web package, retired as verified dead
code (34 orphaned call sites):

- `web/mesh/{endpoints,live_ws,telemetry_endpoints,performance_endpoints}.py`
- `web/plugins/`, `web/plugin_ui_service.py`, `web/plugin_metadata.py`
- `web/routes/auth_stub.py`
- `web/api/routing_endpoints.py` (never registered; verified zero importers)

## 2.2 caller_roles (D-C, option (a))

The `caller_roles` pathway retires with its owning surface:

- All live `caller_roles` call sites are inside `chorais/distributed/`
  (`execution.py`, `registry.py`, `audit.py`, `rbac.py`, `schema/`) — the
  estate retires in §2.3.
- `chorais/web/security/envelope.py` retains a dormant `caller_roles` field
  because the envelope machinery is coupled to the deferred stress/chaos
  surfaces (§3.3). Its retirement completes at DEMO-AL:4 intake when the
  envelope machinery retires. This residual is recorded, not hidden.
- The authority finding stands recorded: body-declared role authority is an
  unacceptable pattern; any future recovery must derive authority from
  authenticated session state.

## 2.3 Distributed execution estate (R-2 / D1) — RETIRE

- **Retire:** `chorais/distributed/` in full (~7,144 LOC, 39 files) except
  the archived components below; plus the 17 associated test files
  (~5,100 LOC).
- **ARCHIVE FOR FUTURE REFERENCE (mandated by R-2):**
  - `chorais/routing/distributed_planner.py`, `chorais/routing/distributed_scheduler.py`
  - `chorais/runtime/distributed_planner.py`, `chorais/runtime/distributed_scheduler.py`
  - `chorais/distributed/stability_envelope_propagation.py` (473 LOC, real, tested)
  - Archive copies placed under `archive/P7/distributed-concepts/` mirroring
    origin paths, with a README stating the archive basis (R-2) and that the
    execution endpoint estate is not authorised for recovery.

## 2.4 Simulator and provider certification (R-9 / D8)

- **RETIRE:** `chorais/simulator/` (`mesh_simulator.py`, `mesh_endpoints.py`;
  13 orphaned call sites) plus its 2 test files. Fabrication-by-design; an
  AP-1 liability in-tree.
- **RETIRE (provider endpoint HTTP skins — orphaned, broken auth
  signature):** `providers/external_endpoints.py` (9), `providers/governance_endpoints.py` (8),
  `providers/provenance_endpoints.py` (5), `providers/certification_endpoints.py` (8).
- **ARCHIVE (real, tested engine per R-9):** the provider certification
  engine modules (`providers/certification.py`, its models and adapter) to
  `archive/P7/provider-certification-engine/`, with a README stating that
  evidence-backed certification recovery is blocked on D7 delivery.
- The mock-bearing performance-certification endpoint routes are never
  mounted and are not recovered (D4/R-5 exclusion).

## 2.5 Explicitly OUT of scope

- `chorais/web/rbac/` and the `chorais/web/live/` machinery
  (`events.py`, `manager.py`, `polling.py`, `resilience.py`, `websocket.py`,
  `__init__.py`) — protected origin dependencies (D-B exclusion; verified by
  sutarti import scan).
- `chorais/chaos/` and `chorais/stress/` mounted surfaces and their 24 call
  sites — deferred to DEMO-AL:4 intake per D-F / R-10; they remain mounted
  and are retired or recovered only after that intake concludes.
- `chorais/web/security/` envelope machinery and `AuthMiddleware` — coupled
  to the deferred stress/chaos surfaces; retires at DEMO-AL:4 intake.
- `chorais/runtime/chaos/partition_endpoints.py` and
  `governance_endpoints.py` (16 orphaned call sites) — **decision point for
  authority**: recommend DEFER with D5 to DEMO-AL:4 (capability-domain
  alignment with R-6/R-10), despite orphan status; alternative is retirement
  as authority-unsafe dead code. Default if unruled: DEFER.
- `sutarti/` — untouched.
- `presence/` — untouched; wire contract byte-identical.
- OAuth backend (`web/auth/oauth.py`, `web/auth/providers/*`) — preserved
  in place per D-A (backend retirement not authorised).

---

# 3. Sequencing (per AD-P7-REVIEW-01 Condition 5: burn-in after each phase)

## Stage 4a — Unmounted orphan cutover (zero-runtime-risk)

Retire §2.1 orphan modules, §2.3 distributed estate + tests, §2.4 simulator
+ tests + provider skins, creating archive copies first (§2.3, §2.4).
Full unit suite + WS-1/WS-3 suites + P6 harness re-run.

## Stage 4b — Web surface duplicate-route cutover

Remove mounts and owning modules for items 1–8, 12, 13 from
`chorais/web/app.py`; keep stress/chaos mounts, envelope machinery,
AuthMiddleware, and the static directory. Burn-in must verify:

- origin still serves the SPA, `/auth/*`, `/api/runtime/*`, `/api/live/*`,
  `/ws/live` (WS-1 suite 27 checks + P6 harness 19/19);
- chorais web app still serves `/api/mesh/stress/*` and `/api/mesh/chaos/*`
  under envelope auth (deferred surfaces unimpaired);
- zero regression in the full unit suite.

## Stage 4c — Verification and inventory reconciliation

- Re-run call-site inventory generation; expected residual: the 24
  stress/chaos sites (deferred) + envelope-machinery sites; all others at
  zero.
- Update the migration inventory (P6-AC-4 discipline) and produce the
  retirement-readiness statement.
- Record provenance trail: per-estate git commit references; archive
  READMEs.

---

# 4. Acceptance Criteria

| # | Criterion |
|---|-----------|
| PH4-AC-1 | Every retired estate has a git provenance reference; mandated archives exist with basis READMEs |
| PH4-AC-2 | `archive/P7/` contains distributed-concept and provider-certification-engine copies; origin trees no longer carry them |
| PH4-AC-3 | Origin serving verified unchanged: WS-1 suite, WS-3 suite, P6 harness all pass post-cutover |
| PH4-AC-4 | Deferred stress/chaos surfaces still served under envelope auth from chorais web |
| PH4-AC-5 | `chorais/web/static/` intact; Presence wire contract byte-identical |
| PH4-AC-6 | Call-site inventory re-run shows zero sites outside the recorded deferred/coupled residuals |
| PH4-AC-7 | No truthfulness violation introduced; no fabricated state re-introduced anywhere |
| PH4-AC-8 | Session-log execution record appended; no baseline rewritten |

---

# 5. Conditions Carried Forward (binding)

1. No shared-library relocation (S2 not authorised).
2. No OAuth port-to-origin activity.
3. Any newly discovered dependency invalidating the inventory baseline
   halts execution pending authority review.
4. Complete provenance trail for every retirement action.
5. Burn-in evidence recorded for every stage.
6. DA-R2: nothing is deleted before validation; the cutover is
   disposition-plus-verification, executed additively in reverse (retire
   only what burn-in proves redundant).
7. CAND-0146-D1 remains DRAFT; promotion DEFERRED; this instrument neither
   promotes nor ratifies it.

---

# 6. Authority Decision Point

**DP-PH4-1** — `chorais/runtime/chaos/{partition,governance}_endpoints.py`
(16 orphaned call sites): DEFER with D5 to DEMO-AL:4 (recommended) or
RETIRE as authority-unsafe dead code in stage 4a. If the determination is
silent, the instrument defaults to DEFER.

---

**DETERMINATION SOUGHT:** P7-PHASE4-EXECUTION-AUTHORITY-01

---
END OF INSTRUMENT DRAFT
