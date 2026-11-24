# P7 Phase 4 — Call-Site Inventory Re-Run

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Package:** P7 Retirement Readiness — Phase 4 Close-Out (Activity A)
**Commission:** P7-PHASE4-COMPLETION-BUNDLE-01
**Authority basis:** AD-P7-PHASE4-COMPOSITE-01 · AD-P7-WP7-REVIEW-01
**Baseline:** P7-WP-3 re-run (117 call sites, 13 files, zero variance against the
WS-3 Ruling-3 / P6 baseline)
**Date:** 2026-11-24
**Method:** identical to the WP-3 methodology — `grep -rn 'enforce_permission(envelope,'
across the chorais and sutarti packages (`*.py`), live tree only (`archive/` excluded,
as it is excluded from pytest collection). Supplemented by coupled scans:
`caller_roles` sites, envelope-machinery consumers, and governed-path signature audit.

---

## 1. Re-Run Result

```text
Baseline (WP-3, pre-Phase-4):   117 call sites / 13 files
Phase-4 re-run (live tree):      40 call sites /  4 files
Retired with their estates:      77 call sites /  9 files
Variance:                         0 (77 + 40 = 117, exact)
```

### Residual call sites (all remaining, per file)

| File | Call sites | Ownership | Attribution |
|---|---|---|---|
| `chorais/chaos/chaos_endpoints.py` | 13 | Mounted (chorais web; origin mounts the router) | **DEMO-AL:4 deferred recovery scope** (D-F / R-10) |
| `chorais/stress/stress_endpoints.py` | 11 | Mounted (chorais web; origin mounts the router) | **DEMO-AL:4 deferred recovery scope** (D-F / R-10) |
| `chorais/runtime/chaos/partition_endpoints.py` | 8 | Orphan (zero importers) | **DEMO-AL:4 deferred recovery scope** (DP-PH4-1 = DEFER) |
| `chorais/runtime/chaos/governance_endpoints.py` | 8 | Orphan (zero importers) | **DEMO-AL:4 deferred recovery scope** (DP-PH4-1 = DEFER) |
| **Total** | **40** | | |

### Retired-with-estate reconciliation (exact, per baseline per-file counts)

| Retired file | Baseline call sites | Phase-4 disposition |
|---|---|---|
| `web/mesh/telemetry_endpoints.py` | 17 | ARCHIVED (`archive/DEMO-ALIGNMENT/chorais/web/mesh/`) |
| `simulator/mesh_endpoints.py` | 13 | ARCHIVED (`archive/DEMO-ALIGNMENT/chorais/simulator/`) |
| `web/mesh/endpoints.py` | 10 | ARCHIVED (as above) |
| `providers/external_endpoints.py` | 9 | ARCHIVED (`archive/DEMO-ALIGNMENT/chorais/providers/`) |
| `providers/governance_endpoints.py` | 8 | ARCHIVED (as above) |
| `providers/certification_endpoints.py` | 8 | ARCHIVED (as above) |
| `web/mesh/performance_endpoints.py` | 6 | ARCHIVED (`archive/DEMO-ALIGNMENT/chorais/web/mesh/`) |
| `providers/provenance_endpoints.py` | 5 | ARCHIVED (`archive/DEMO-ALIGNMENT/chorais/providers/`) |
| `web/mesh/live_ws.py` | 1 | ARCHIVED (as above) |
| **Total** | **77** | |

The 77 retired call sites are recoverable verbatim from the archive at mirrored
paths (reinstatement remains a governance act, not a code operation).

## 2. Coupled Residual Scans

### 2.1 `caller_roles` (D-C disposition)

Live-tree sites:

| Location | Nature | Disposition |
|---|---|---|
| `chorais/web/security/envelope.py` | Dormant field declaration (9 references) | Retained by design — instrument §2.2: envelope machinery is coupled to the deferred stress/chaos surfaces; retires at DEMO-AL:4 intake. Recorded, not hidden. |
| `chorais/web/security/middleware.py` (3 references) | Machinery wiring within the deferred-surface AuthMiddleware | Same — retires with the envelope unit at DEMO-AL:4 intake. |

Zero live `caller_roles` call sites remain anywhere else: all body-declared
role-authority call sites lived in the archived `chorais/distributed/` estate.
The authority finding stands recorded: any future recovery must derive
authority from authenticated session state (AD-P7-REVIEW-01 D-C).

### 2.2 Envelope-machinery consumers (live tree)

| Consumer | Nature |
|---|---|
| `chorais/web/rbac/enforcer.py`, `rbac/__init__.py` | **Retained authoritative functionality** — the WS-3 governed path. Uses the session-derived `enforce_permission_via_envelope` form; the legacy `enforce_permission(envelope, "STRING")` string-alias pattern exists nowhere on the authoritative path. |
| `chorais/web/security/middleware.py` | Deferred-surface machinery (couples to stress/chaos mounts) — retires at DEMO-AL:4 intake with the envelope unit. |
| `chorais/chaos/chaos_endpoints.py`, `stress/stress_endpoints.py`, `runtime/chaos/{partition,governance}_endpoints.py` | The 40 residual call sites above — all DEMO-AL:4 deferred scope. |

### 2.3 Governed path audit (sutarti origin)

Zero `enforce_permission(envelope,` string-alias sites in `sutarti/`. The
origin's authorisation flows exclusively through the session-derived RBAC
enforcer established by WS-3 (`roles.yaml → RoleManager → Session →
RBAC Context → Enforcer`).

## 3. Reconciliation Against the Approved Retirement Register

| Register line (AD-P7-PHASE4-COMPOSITE-01 §3) | Phase-4 state |
|---|---|
| Distributed Execution — RETIRE | Archived in full (`chorais/distributed/`, 39 files) + Stage-4A completion removed the four planner/scheduler originals (archive copies verified byte-identical first) |
| Planner / Scheduler Concepts — ARCHIVE | `archive/P7/distributed-concepts/` authoritative; originals removed from tree |
| Stability Envelope Propagation — ARCHIVE | Archived (both `archive/DEMO-ALIGNMENT` full-estate copy and `archive/P7` concept extract) |
| Simulator Estate — RETIRE | Archived in full |
| Provider Certification Engine — ARCHIVE | `archive/P7/provider-certification-engine/` (engine modules); the four HTTP skins archived with the retirement estate |
| Telemetry / Mesh Topology / Performance / Chaos / Stress — DEFER DEMO-AL:4 | Residual 40 call sites + envelope/caller_roles unit — exactly the deferred scope; nothing else remains |
| Governance & Provenance — separate work package | Untouched in Phase 4; awaits DPI-WP-1 (R-8) |

## 4. Expected Residual State Check (Commission §3)

```text
Deferred DEMO-AL:4 surfaces (chaos, stress, telemetry, mesh, performance)
    → present and fully attributed (40 call sites + envelope/caller_roles unit)
Retained authoritative functionality
    → sutarti origin + chorais/web/rbac + web/live machinery + OAuth backend
      + stress/chaos mounts (deferred surfaces, mounted per D-F/R-10)
Archived concept estates
    → archive/DEMO-ALIGNMENT/ (92 files) + archive/P7/ (12 files)
Unattributed residuals
    → NONE
```

**Outcome: no unexplained residual estates. Zero variance. One recorded
residual observation** (not a variance): the orphan skin
`chorais/runtime/distributed_routing_endpoints.py` — unmounted, zero
importers, not named in the instrument's retire/archive lists, deliberately
left in place; recorded in `archive/P7/distributed-concepts/README.md` as a
disposition candidate for DEMO-AL:4 intake or a successor authority note.

---

*End of P7-PHASE4-INVENTORY-RERUN.md*
