# AL4-WP-1 EVIDENCE — Telemetry & Monitoring Recovery

**Work Package:** AL4-WP-1 (DEMO-AL:4 Capability Alignment)
**Authority Basis:** AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 §8
**Method:** FM-M7 Fugue-Fast (inventory → design → implementation →
verification → acceptance; exception-only escalation)

---

## 1. Implementation Artefacts

| Artefact | Change |
|----------|--------|
| `sutarti/web/telemetry.py` | NEW — `build_telemetry_summary(runtime)`: truthful aggregation over runtime state; `engine_telemetry` truthful-absence declaration |
| `sutarti/web/api.py` | `GET /api/telemetry/summary` route (READ-gated); module docstring updated |
| `sutarti/web/authorisation.py` | `("GET", "/api/telemetry/summary"): Permission.READ` registered; published via `/api/security/policy` |
| `tests/unit/test_sutarti_telemetry_surface_al4wp1.py` | NEW — 15 tests asserting AL4-T1..T6 by name |

No pre-existing historical record was modified. No deferred estate
(mesh, chaos, stress, performance) was touched. No engine estate was
modified or wired (recorded as truthful absence instead).

## 2. Verification Runs

| Run | Command | Result |
|-----|---------|--------|
| AL4 surface suite | `.venv/bin/python -m pytest tests/unit/test_sutarti_telemetry_surface_al4wp1.py` | 15/15 passed (`AL4-test-output.txt`) |
| Inherited invariants | authorisation suite (WS-1/WS-3 incl. unclassified-route invariant) + engine telemetry dark suites + DPI-WP-1 suite | 61 passed (`AL4-inherited-invariants-output.txt`) |

## 3. Acceptance Criteria Disposition

See `AL4-WP-1-ACCEPTANCE.md`. All six criteria PASS; no variance.

## 4. Recorded Residuals

- Engine telemetry estate remains unmounted at the origin; declared
  truthfully on every summary response. Successor candidate work item.
- Presence SPA telemetry presentation is not built (API-level surface
  only, consistent with DPI-WP-1 posture).
- Mesh, chaos, stress and performance recovery remain non-scope under
  the commission.

## 5. Authority Chain

- AD-P7-WP7-REVIEW-01 R-3 (telemetry preconditions) — honoured.
- AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 §7 preconditions — honoured.
- AD-DPI-WP1-CLOSE-AND-AL4-OPEN-01 §9 AL4-T1..T6 — all PASS.

## 6. Exception Triggers

None fired: no new capability scope beyond the commissioned telemetry
surface; no truthfulness conflict; no governance boundary exceeded; no
write capability introduced.

---

**Evidence Status:** COMPLETE
