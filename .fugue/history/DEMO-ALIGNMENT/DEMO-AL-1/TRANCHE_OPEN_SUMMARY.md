# DEMO-AL:1 — Surface Alignment

> Informational and non-authoritative (FM-M1). The authoritative records of this tranche
> remain the session log, DECOR, ADRs, and authority records.

## Purpose

ALPHA-DEMO proved the platform's capability. DEMO-AL:1 begins proving that what was
demonstrated is truthful. The platform currently exposes two operator HTTP surfaces with
divergent security postures, and some mounted surfaces return fabricated values. This tranche
consolidates all operator capability onto one governable origin (sutarti) — carrying
authentication, authorisation, and the served Presence UI — and eliminates fabricated values
structurally, so that every mounted value traces to runtime, governance, or evidence, or is
explicitly declared Unknown. The deeper objective (authority context, FM-M3) is authority
consolidation: many surfaces → one authority chain. Chorais web is not deleted; it is retired
only after burn-in proves the consolidated surface.

## Success Criteria

- Every operator-facing capability is served through the consolidated surface.
- Every mounted value is traceable to Runtime, Governance, or Evidence — or explicitly
  declared Unknown.
- The architecture no longer enables fabrication (structural prevention, not cleanup).
- Burn-in validation completed with evidence; chorais web reaches retirement readiness
  (not retirement itself).
- CAND-0146 phases P1, P2, P3, P6, P7 executed with evidence packages as primary outputs.

## In Scope

- WS-1 (P1): authentication plane into sutarti — AuthMiddleware, `/auth` router, CSRF,
  sessions, tightened CORS; protect `/api/shutdown` and `/api/cluster/proxy`.
- WS-2 (P2): unified, config-driven security module — one Python module; session and CSRF
  policies selectable via configuration; rate limiting as policy choice.
- WS-3 (P3): single RBAC layer through `rbac/enforcer.py`; RoleManager interface with a first
  backend in `~/.chorais/roles.yaml`; permission-vocabulary map.
- WS-4 (P6): burn-in — parallel operation under validation, evidence collected.
- WS-5 (P7): retirement readiness — route inventory disposition, Docker entrypoint defect,
  `/api/presence/cluster` double-registration fix; nothing deleted before burn-in completes.

## Out of Scope

- Narrative audit (DEMO-AL:2) · runtime path validation (DEMO-AL:3) · mesh/chaos/telemetry
  recovery (DEMO-AL:4) · ADR promotion (external authority act, deferred per AD-DA-01) · new
  capability development · platform expansion · inherited ALPHA-DEMO obligations A1–A3
  (destinations unchanged).

## Expected Deliverables

- One authenticated operator origin (sutarti) serving the Presence UI.
- Unified security module with config-selected session/CSRF/rate-limit policies.
- Enforcer-only RBAC with RoleManager and `~/.chorais/roles.yaml` backend plus a
  permission-vocabulary map.
- Fabricated/surrogate surfaces never ported (C1, C2, C6 and the recorded not-port list).
- Burn-in evidence package; route-inventory disposition record; retirement readiness record.

## Potential Follow-On Work

- DEMO-AL:2 Narrative Alignment (receives C11).
- DEMO-AL:3 Runtime Alignment (receives residual CAND-0146 P5 real-data work).
- DEMO-AL:4 Capability Alignment (receives C7 chaos wire-time defects; C10 topology-call
  wiring; CAND-0146 P4).
- CAND-0146 promotion — external authority act, evidence-time; DEMO-AL:1 assembles its
  evidence package.

## Executive Summary

DEMO-AL:1 is the first operational tranche of the DEMO-ALIGNMENT programme, opened 2026-11-24
under recorded authority following the PASS quality review of ADR candidate CAND-0146. Its
mandate is surface alignment: one authenticated operator origin (sutarti), one unified and
config-driven security estate, one authorisation layer, and the structural elimination of
fabricated values — executed additively (add → validate → burn-in → retire) so that chorais
web is superseded rather than deleted. Success is "truthful by construction": the architecture
no longer enables fabrication, Unknown is a first-class state, and every work package produces
evidence as a primary output in support of eventual ADR promotion and CC-7 demonstration
defensibility.
