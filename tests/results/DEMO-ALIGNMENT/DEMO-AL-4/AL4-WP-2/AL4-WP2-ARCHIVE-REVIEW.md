# AL4-WP2 ARCHIVE RECOVERY ASSESSMENT

**Work Package:** AL4-WP-2 (DEMO-AL:4 Capability Alignment)
**Authority Basis:** AL4-WP2-COMMISSION-01 §6-B; AD-P7-WP7-REVIEW-01 R-4
**Classification:** Assessment Record (AL4-WP2-B)
**Method:** Full inventory of `archive/DEMO-ALIGNMENT/` and
`archive/P7/distributed-concepts/`; every file read or classified via
grep-verified survey (data source, authorisation pattern, size,
dependencies). Evidence quotes retained in the session record.

---

## 1. Cross-Cutting Findings

### AR-1 — Three competing authorisation vocabularies exist in the archive

1. Archived mesh skins: `enforce_permission(envelope, "MONITOR"/"read"/"write"/"admin")` — a **dead signature** (live signature is
   `enforce_permission(required_permission)`; `"MONITOR"` is not a live
   `Permission`), enforcement conditional on `if envelope:` (auth-optional).
2. Archived distributed estate: local `viewer/operator/admin` hierarchy
   with body-declared or hardcoded `[viewer]` roles ("TODO: Integrate
   with auth system") — the exact authority pattern ruled unacceptable
   under AD-P7-REVIEW-01 D-C.
3. Live central model: `chorais/web/rbac/enforcer.py` +
   `sutarti/web/authorisation.py` `ROUTE_PERMISSIONS` (READ/EXECUTE/
   CONFIGURE/ADMIN_ACTION), published at `/api/security/policy`.

No archived surface publishes to `ROUTE_PERMISSIONS`. **Any recovery
must re-enter through the live central model; no archived enforcement
code may be carried over** (AL4-MESH-AC-8).

### AR-2 — Silent-degradation-to-success is pervasive

Every distributed-endpoint integration is
`try: import … except ImportError: FEATURE_AVAILABLE = False`, after
which endpoints return `status="success"` with empty payloads or
`safe_to_execute=True` (fail-open). This is the AP-1 pattern the
programme exists to eliminate; endpoint skins carrying it are
non-recoverable.

### AR-3 — The reinstatement trap

`chorais/web/mesh/models.py`, `telemetry_adapter.py`,
`performance_models.py`, `telemetry_models.py` were **retained live** as
R-4 deferred recovery assets, so the archived endpoint skins are one
`__init__` amendment away from importing cleanly. Retaining the models
is correct (they are schema vocabulary); the skins remain retired.

## 2. Disposition Register

| # | Candidate | Data Source | Disposition | Basis |
|---|-----------|-------------|-------------|-------|
| 1 | `archive/DEMO-ALIGNMENT/chorais/simulator/` (mesh_simulator.py 420, mesh_endpoints.py 379, __init__.py 21) | Fabricates mesh state by design (health degradation, trust-rank changes, latency spikes; hardcoded `scenario_123000` default) | **RETIRE** | MP-1/MP-2. R-9 simulator ruling already final. No recovery path can launder this. |
| 2 | `archive/DEMO-ALIGNMENT/chorais/web/mesh/telemetry_endpoints.py` (393) | 14 ingestion endpoints for simulator-claimed metrics; docstring: "Triggering events (simulator integration)" | **RETIRE** | MP-1/MP-4. The API exists solely to inject fabricated telemetry (AL4-WP-1 already established the truthful telemetry surface). |
| 3 | `archive/DEMO-ALIGNMENT/chorais/web/mesh/live_ws.py` (201) | Streams the fabricated telemetry events | **RETIRE** | Downstream of #2; dead-signature auth. |
| 4 | `archive/DEMO-ALIGNMENT/chorais/web/mesh/endpoints.py` (514) | In-memory dict; topology **caller-posted**, unverified | **RETIRE** | MP-2/MP-4 violation; dead-signature conditional auth. REST-shape conventions (node → sub-resources) usable as design reference only. |
| 5 | `archive/DEMO-ALIGNMENT/chorais/web/mesh/performance_endpoints.py` (221) | Caller-posted metrics over live models | **RETIRE** | MP-2 violation; performance recovery is separately deferred with its own preconditions. |
| 6 | `archive/DEMO-ALIGNMENT/chorais/distributed/endpoints/execution.py` (366) | Synthetic success (`"executed_without_routing"`, lines 253–263); schema errors swallowed | **RETIRE** | R-2 execution-estate ruling: not authorised for recovery; body-declared roles (91–92). |
| 7 | `archive/DEMO-ALIGNMENT/chorais/distributed/endpoints/{routing,registry,governance,provenance,safety}.py` (1,885 total) | Backends **missing from live tree** → empty success payloads; safety fail-open | **RETIRE** | Dead wiring; AR-2; fail-open posture unacceptable. |
| 8 | `archive/DEMO-ALIGNMENT/chorais/distributed/endpoints/rbac.py` (250) + `schema/endpoints.py` role stubs | Hardcoded `[viewer]` TODO | **RETIRE** | Competing RBAC (AL4-MESH-AC-8). |
| 9 | `archive/DEMO-ALIGNMENT/chorais/distributed/endpoints/base.py` (338) + `contracts.py` (265) | None (models) | **ARCHIVE** (concept retained) | Wire-contract shapes with integrity hashing are genuinely reusable — **minus** `contracts.py`'s caller-supplied `caller_roles` field (D-C pattern). |
| 10 | `archive/DEMO-ALIGNMENT/chorais/distributed/endpoints/audit.py` (132) | Envelope-derived logging | **ARCHIVE** (concept retained) | Trivially reusable structured-audit pattern. |
| 11 | `archive/DEMO-ALIGNMENT/chorais/distributed/schema/` machinery (base, validator, versioning, compatibility — 1,287 lines) | None (deterministic, in-memory) | **ARCHIVE** | Genuinely valuable deterministic schema framework; but no live consumer today — recovery requires a real integration need, not orphan revival. |
| 12 | `archive/DEMO-ALIGNMENT/chorais/distributed/schema/envelope_versioning.py` (378) | None (self-contained `type@vN` registry + negotiation) | **ARCHIVE** | Reusable versioning concept. |
| 13 | `archive/DEMO-ALIGNMENT/chorais/distributed/stability_envelope_propagation.py` (473; byte-identical copy in P7) | In-memory, deterministic, hash-based | **ARCHIVE** | Highest-value concept (drift/skew/convergence model) — but its core types come from the empty `stability_envelope.py` stub; recovery would need re-grounding on live `chorais/runtime/stability_envelope*.py` engines. |
| 14 | `archive/DEMO-ALIGNMENT/chorais/distributed/{endpoints,schema,stability_envelope}.py` stubs (55 total) | — | **RETIRE** | Content-free placeholders; dead architecture. |
| 15 | `archive/DEMO-ALIGNMENT/chorais/distributed/versioning.py` (333) | In-memory; imports live natos versioning | **ARCHIVE** | Concept shape valuable; no mounted need. |
| 16 | `archive/P7/distributed-concepts/chorais/runtime/distributed_planner.py` (382) | Live `RouteNode/RouteEdge/RouteGraph/RoutePlan` types; caller-supplied nodes/roles | **ARCHIVE** | Node-scoring + deterministic primary/fallback plan model is reusable **once inputs are re-sourced from authenticated session + real registry state**. |
| 17 | `archive/P7/…/runtime/distributed_scheduler.py` (333) | `_execute_step` **simulated** (`asyncio.sleep(0.01)` "Simulate success") | **RETIRE** | Simulated execution = fabricated work (MP-2; R-2). Retry/failure-state machine bookkeeping noted as concept only. |
| 18 | `archive/P7/…/routing/distributed_planner.py` (393) | Body-declared `user_role`; RBAC passes trivially when unwired | **RETIRE** | Authority-unsafe variant; #16 is the stronger concept and it too must be re-sourced. |
| 19 | `archive/P7/…/routing/distributed_scheduler.py` (336) | Returns SUCCESS with no handler ("just return success (for testing)") | **RETIRE** | Fabricated success default. |
| 20 | `archive/P7/distributed-concepts/tests/` (534) | Fixtures | **RETIRE** | Coupled to retired modules; superseded by live test discipline. |
| 21 | `archive/DEMO-ALIGNMENT/presence/src/lib/stability/adapter.ts` (302) | Fetches `/api/stability/*` — **no live backend routes exist** | **RETIRE** (endpoint map dead); formatting/compliance helpers noted as trivially reusable if a successor surface wants them | DV-06 ruling stands. |
| 22 | `archive/DEMO-ALIGNMENT/presence/src/lib/api/auth.ts` (56) | Server session cookies | **RETIRE** | A trimmed live version already exists (`presence/src/lib/api/auth.ts`); OAuth backend preserved in place per D-A. |

## 3. Summary Counts

```text
RECOVER-AS-IS             0
RECOVER-WITH-AMENDMENT    0   (see §4 — amendment targets are
                               successor-act decisions)
REDESIGN (concept reuse)  4   (#9 envelope/contracts, #11 schema
                               framework, #13 envelope propagation,
                               #16 runtime planner)
ARCHIVE (retain as-is)    6   (#10, #12, #13, #15 + retained live
                               R-4 assets untouched)
RETIRE                   14
```

No archived artefact qualifies for RECOVER-AS-IS. Every recovered
capability requires either re-grounding on real data sources or
re-entry through the live authorisation model — i.e. **redesign, not
resurrection**, consistent with the commission's standing direction.

## 4. Recovery Recommendation

The four REDESIGN candidates (#9, #11, #13, #16) are pure/deterministic
concept code with no fabricated data paths of their own. They may be
cited by a successor execution act as *design inputs*, on conditions:

- inputs sourced exclusively from `SutartiRuntime` state and
  authenticated session (never caller-declared roles);
- re-entry through `ROUTE_PERMISSIONS` / central RBAC (no local
  hierarchies);
- deterministic frameworks recovered only against a real consumer.

---

**Deliverable Status:** COMPLETE
