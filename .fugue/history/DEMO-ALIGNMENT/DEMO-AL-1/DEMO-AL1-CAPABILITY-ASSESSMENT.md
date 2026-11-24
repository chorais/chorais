# Capability Assessment — DEMO-AL:1 Surface Alignment

**Record class:** Programme record — closure input (Tier 7, tranche-closure-input-contract v1.0)
**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:1 Surface Alignment
**Assessed:** 2026-11-24
**Assessed by:** Zed (Executor) — compiled exclusively from recorded evidence

---

## Method

Every capability claim below is classified per the capability-truth rules:

```text
PLANNED          described but not implemented
IMPLEMENTED      exists but not demonstrated
DEMONSTRATED     shown through evidence
OPERATIONAL      functions under real execution paths
PRODUCTION PROVEN validated against production-facing execution
```

No claim is promoted beyond what its cited evidence supports. Nothing in this
tranche is classified PRODUCTION PROVEN: all validation occurred in demonstration /
burn-in contexts (real uvicorn origins, real HTTP/WebSocket handshakes, hermetic
credential estates), never against production-facing execution.

---

## Capability Truth Table

| Capability | Before DEMO-AL:1 | After DEMO-AL:1 | Classification | Evidence (path + locator) |
|---|---|---|---|---|
| Governed authentication plane at the operator origin (sessions, CSRF, credential materialisation, fingerprint binding) | Absent — sutarti unauthenticated; open `/api/shutdown`, `/api/cluster/proxy` | Present, single governed pathway | **OPERATIONAL** (demonstration context) | `WS1-BURN-IN.{md,json,log}` 24/24 against real uvicorn origin (:8792) with real HTTP+WS handshakes; `WS1-EVIDENCE.md`; WS-1 closure determination (session-log §11) |
| Unified, config-driven security policy module (session/CSRF/rate-limit policies; `SUTARTI_SECURITY_POLICY` etc. overrides) | Triplicated strategies (C4) | Single module; policy self-description | **OPERATIONAL** (demonstration context) | session-log §7 (§7.1); `WS1-EVIDENCE.md`; exercised in WS-3/P6 suites |
| Security-policy observability (`/api/security/policy` — policy → runtime behaviour → operator observation) | Absent | Present, route-gated, policy-visible | **DEMONSTRATED** | `WS3-BURN-IN.md` (BI3-4); `P7-PHASE2-BURN-IN.{py,json}` check 3; P6-AC-2 |
| Unified authorisation layer (session-derived RBAC; RoleManager; `~/.chorais/roles.yaml` backend; permission-vocabulary map) | Dual RBAC, three vocabulary families, hardcoded roles (C4, C8) | Single enforcer pathway; session-derived authority | **OPERATIONAL** (demonstration context) | `WS3-BURN-IN.md` 20/20 incl. negative-authorisation (Test Role Configuration viewer origin :8794); `WS3-EVIDENCE.md`; WS-3 closure determination (§19) |
| Deny-by-default authorisation posture (unknown subject/permission/unassigned → deny; authenticated ≠ authorised) | Absent (inferred authority patterns) | Present and negatively evidenced | **DEMONSTRATED** | `WS3-BURN-IN.{md,json}` 403 structured denials across EXECUTE/CONFIGURE/ADMIN_ACTION; WS3-AC-7 (§16) |
| Single operator origin (consolidated surface; duplicate surfaces retired) | Dual surfaces + fabricated chorais-web routes | One governed origin; duplicates retired | **OPERATIONAL** (demonstration context) | Phase-4 cutover (session-log §39–§41); `P7-PHASE4-INVENTORY-RERUN.md` §4 residual state; P6-AC-6 walkthrough (§26); §14 walkthrough (§14) |
| Truthful-unknown surface convention (Unknown as first-class state; truthful 404; no fabricated values) | Fabricated values on mounted routes (C1, C2, C6) | Fabrication eliminated structurally | **DEMONSTRATED** | `P6-EVIDENCE.md` AC-1..AC-5; P6 determination truthful-404 ruling; `P6-MIGRATION-INVENTORY-RERUN.md` |
| Retirement & archival machinery (inventory methodology, byte-identical archive verification, estate-coupled test disposition) | Absent | Executed across P7 phases | **DEMONSTRATED** | `P7-PHASE4-{INVENTORY-RERUN,EVIDENCE,ACCEPTANCE-RECORD,COMPLETION-RECORD}.md`; §39–§41 |
| Registry governance (DEMO-ALIGNMENT row; storage-defect repair) | Row absent; one-character-per-line corruption | Row present (D-E discharged); corruption repaired content-preserving | **RECORDED** (governance capability) | session-log §33 Phase 1; `P7-PHASE1-registry-repair.py` |
| Presence as governed user-facing experience (OAuth advertising removed per D-A) | OAuth UI advertised unimplemented capability | OAuth front-end traces removed; backend helpers preserved unwired | **DEMONSTRATED** | session-log §33 Phase 3; built-surface scan zero OAuth UI traces; Presence build PASS |
| Distributed execution capability (D1 estate) | Present as synthetic-success, body-declared-authority code | Retired; planner/scheduler/envelope concepts ARCHIVED | **NOT ACHIEVED → RETIRED** (never Demonstrated; contained fabricated claims) | AD-P7-WP7-REVIEW-01 R-2; composite §3; archive register (§39–§41) |
| Simulator-fed certification (D8 simulator half) | Mounted simulator surfaces | Retired; provider certification engine ARCHIVED | **NOT ACHIEVED → RETIRED/ARCHIVED** | AD-P7-WP7-REVIEW-01 R-9; composite §3 |
| Telemetry / mesh topology / performance / chaos / stress recovery (D2–D6) | Dormant/deferred estates | Deferred with binding preconditions | **PLANNED** (DEMO-AL:4 intake) | AD-P7-WP7-REVIEW-01 R-3..R-7, R-10 |
| Governance & provenance operator surface (D7) | Absent | Authorised in principle | **PLANNED** (DPI-WP-1) | AD-P7-WP7-REVIEW-01 R-8 |
| `docker/web` deployment vehicle (retired chorais-web surface) | Broken entrypoint (C9) | Still broken — recorded residual | **NOT FUNCTIONAL (recorded residual)** | reconciliation-report §6 row 22; `docker/web/Dockerfile` L61–65, L80–84 |
| Narrative beats / story twin truthfulness (C11) | Fabricated twin present | Untouched; deferred | **PLANNED** (DEMO-AL:2) | DECOR routed table; AD-DEMO-AL1-CLOSURE-01 §7 |

---

## Capability Outcome Summary

**What emerged that did not exist before:** a governed operator estate in which
identity (WS-1) and authority (WS-3) are each enforced through exactly one pathway,
behaviour is externally observable through the security-policy surface, and
uncertainty is represented truthfully (Unknown / truthful 404) rather than
fabricated. The architecture no longer enables fabrication on the operator origin —
the structural success form recorded at opening (FM-M3 §3).

**What did not emerge:** no recovered capability (D2–D6, D7), no distributed
execution capability (D1 retired), no production-proven classification anywhere.
These are recorded dispositions, not hidden deficiencies.

**Capability posture at closure:**

```text
OPERATIONAL (demonstration context) ... 5  (auth plane · security module ·
                                            authorisation layer · single origin ·
                                            [policy observability DEMONSTRATED])
DEMONSTRATED .......................... 5
RECORDED (governance) ................. 1
PLANNED ............................... 4  (D2–D6 aggregate · D7 · C11 · AL:4 intake)
RETIRED / NOT ACHIEVED ................ 2  (D1 · D8 simulator)
NOT FUNCTIONAL (recorded residual) .... 1  (docker/web vehicle, C9)
PRODUCTION PROVEN ..................... 0  — none claimed
```

---

## Assessment Statement

This assessment consumes recorded evidence only. Where a classification could be
argued higher (e.g. OPERATIONAL vs DEMONSTRATED), the lower classification is used
unless real-execution-path evidence is cited. No silent promotion occurred.

**CAPABILITY OUTCOME: ASSESSED — foundation capabilities operational in
demonstration context; recovery capabilities planned; zero production-proven
claims.**
