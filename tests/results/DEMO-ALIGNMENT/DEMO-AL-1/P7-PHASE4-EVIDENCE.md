# P7 Phase 4 — Retirement Evidence Package

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Work Package:** P7 Retirement Readiness — Phase 4 Close-Out (Activity B)
**Commission:** P7-PHASE4-COMPLETION-BUNDLE-01
**Authority basis:** AD-P7-PHASE4-COMPOSITE-01 · AD-P7-WP7-REVIEW-01 ·
AD-P7-REVIEW-01 · P7-PHASE4-EXECUTION-INSTRUMENT.md
**Date:** 2026-11-24

---

## 1. Archive Creation (PH4-AC-2)

Two archive trees established **before** the corresponding retirements were
finalised in the live tree:

| Archive | Files | Content |
|---|---|---|
| `archive/DEMO-ALIGNMENT/` | 92 | Full retirement estate at mirrored paths: `chorais/distributed/` (39), `chorais/simulator/` (3), provider endpoint skins (4), duplicate web surfaces (`web/api`, `web/mesh` endpoints, `web/plugins/`, `plugin_metadata.py`, `plugin_ui_service.py`, `web/routes/auth_stub.py`), amended-package companions, and 35 estate-coupled test files (26 unit + 2 golden + 7 integration). `README.md` = disposition register + reinstatement guidance + hazards. |
| `archive/P7/` | 12 | Concept extracts per R-2/R-9: planner/scheduler concepts (4 files + 2 coupled test files under `distributed-concepts/`), stability-envelope-propagation extract, provider certification engine (3 modules). `README.md` per archive with completion notes and recorded residuals. |

Archive provenance: all files moved verbatim (no content edits); git history
at the pre-cutover commit is the secondary provenance trail
(AD-P7-REVIEW-01 Condition 4). `archive/` is excluded from pytest collection
(`norecursedirs`, `pyproject.toml`) — verified.

The authority refinement of 2026-11-24 (recorded session-log §38) is
honoured throughout: retirement is implemented as **archive-in-full rather
than deletion** ("aligning for the demo should not make the system appear
cleaner but functionally weaker").

## 2. Retirement Execution

### Stage 4A — orphan estate cutover

- `chorais/distributed/` retired in full to archive (D1, R-2).
- `chorais/simulator/` retired in full (D8, R-9).
- Provider endpoint HTTP skins retired (broken-auth pattern; D-A boundary
  respected — the OAuth backend and `providers/certification*.py` engine
  were **not** touched).
- Orphan web/mesh endpoint estates retired.
- **Stage-4A close-out completion (session-log §39):** the four
  planner/scheduler concept originals, left dormant by the interim pass,
  were removed after byte-identity verification of their archive copies and
  a zero-importer scan; their two coupled test files archived with the
  concepts. `chorais/runtime/distributed_routing_endpoints.py` and
  `chorais/routing/distributed_router.py` deliberately NOT retired (outside
  instrument scope; residual recorded).

### Stage 4B — duplicate surface cutover

- `chorais/web/app.py` rewritten: mounts only the stress + chaos routers
  (deferred DEMO-AL:4 surfaces); auth service/middleware machinery retained;
  truthful `/api` metadata; provenance header.
- Archived: `web/routes/{runtime,health}.py`, `web/live/routes.py`,
  `web/api/`, `web/plugins/`, `plugin_metadata.py`, `plugin_ui_service.py`,
  `web/mesh/{endpoints,live_ws,telemetry_endpoints,performance_endpoints}.py`,
  `web/routes/auth_stub.py`.
- Amended with provenance notes: `web/mesh/__init__.py` (no router export),
  `web/routes/__init__.py` (`__all__` emptied).
- Live probe at cutover: stress/chaos serve 200; retired routes 404;
  `/api` metadata truthful.

### Stage 4B close-out — estate-coupled test disposition (session-log §40)

Nine additional test files archived with their estates under the
estate-coupled test rule (subject was retired capability; green tests over
unmounted capability would be fabricated assurance, the DA-P1 analogue at
the test layer):

- `tests/integration/test_auth_{login_logout,me,rbac_enforcement,oauth_microsoft,oauth_google}_x27.py`
  (legacy `chorais.web.app` duplicate auth-session surface),
- `tests/integration/test_web_{standalone,embedded}_x27.py`
  (duplicate runtime/health/auth surfaces).

One hybrid amended in place: `tests/unit/test_alpha_demo_02_operator_live.py`
(`test_web_app_live_router_paths` removed with a provenance comment; the
remainder exercises sutarti machinery and passes).

Five false-positive candidates statically ruled out and left untouched
(session-log §40 for the enumeration).

## 3. Validation Runs

### Targeted runs (all green)

| Suite | Result |
|---|---|
| x146 governance suites (WS-1 security, WS-3 authorisation, P6 surface truthfulness, role manager) | 82 / 82 |
| Amended alpha-demo file + 8 retained auth unit files | 120 / 120 |
| Retained routing machinery (router/flow/golden/dark) | 68 / 68 |
| `tests/unit/runtime` + `tests/unit/web` | 842 / 842 |
| `tests/test_hitl_2_batch_g_unification.py` | 24 / 24 |
| Manifest/drift suites | 97 / 97 |
| Stage 4B burn-in (WS-1 + WS-3 + P6 x146 suites combined direct pytest) | 62 / 62 |

### Final full-suite classification (Stage 4C input)

`FASTLANE_SLA_SEC=8 python -m pytest tests/ -q --ignore=tests/results`
(full output `/tmp/al1-phase4-final2.txt`):

```text
18580 passed · 26 skipped · 91 failed · 1421 subtests passed  (7m32s)
```

All 91 failures are the two recorded **pre-existing** clusters — zero
Phase-4-induced failures:

- 89 subtest failures, `tests/mvp/test_xm8_lockdown.py` (frozen-manifest
  hash mismatches; `chorais/execution/*` untouched by the cutover);
- 2 failures, `tests/test_hitl_3_batch_m_provider_contract.py`
  (message mismatch; `chord/` carries pre-existing working-tree edits
  unrelated to this cutover).

Per the composite determination §6, burn-in evidence is combined across
stages while remaining attributable: Stage 4B burn-in (62/62) plus the final
full-suite run jointly cover Stages 4A, 4B and 4C.

## 4. Inventory Deltas

Full reconciliation in `P7-PHASE4-INVENTORY-RERUN.md` (Activity A). Summary:

```text
Call sites (enforce_permission string-alias pattern):
  pre-Phase-4  117 / 13 files
  post-Phase-4  40 /  4 files  (all DEMO-AL:4 deferred scope)
  retired          77 /  9 files  (exact per-file reconciliation, zero variance)

Test estate archived: 35 files (26 unit + 2 golden + 7 integration)
  + 2 concept-coupled tests under archive/P7 + 1 amended hybrid in place
```

## 5. Recorded Residuals (explicit, not hidden)

| Residual | Disposition |
|---|---|
| `chorais/runtime/distributed_routing_endpoints.py` (orphan skin, dead import of archived planner/scheduler) | Left in place — outside instrument scope; recorded in `archive/P7/distributed-concepts/README.md`; DEMO-AL:4 intake / successor authority note |
| Envelope machinery + dormant `caller_roles` field + middleware wiring | Retires at DEMO-AL:4 intake with the deferred stress/chaos surfaces (instrument §2.2) |
| Registry INDEX.md DEMO-ALIGNMENT row | Discharged under AD-P7-REVIEW-01 D-E at the next registry-affecting act |
| Pre-existing failure clusters (xm8 lockdown 89, hitl provider-contract 2) | Pre-existing concerns; not Phase-4 blockers; untouched-file evidence recorded |
| Presence working-tree deletions (7 files, `presence/src` congregation/providers pages) | Pre-existing; NOT part of this cutover; wire contract untouched (PH4-AC-6) |

## 6. Authority Acts Cited

- AD-P7-REVIEW-01 (D-A…D-H; Conditions 1–5 binding throughout)
- AD-P7-WP7-REVIEW-01 (R-1…R-11)
- AD-P7-PHASE4-COMPOSITE-01 (Stages 4A/4B/4C; PH4-AC-1..8; DP-PH4-1 = DEFER;
  FM-M7 completion delegation; authority-by-exception clause)
- P7-PHASE4-COMPLETION-BUNDLE-01 (this commission)
- Mid-execution authority refinement (session-log §38): archive-in-full

---

*End of P7-PHASE4-EVIDENCE.md*
