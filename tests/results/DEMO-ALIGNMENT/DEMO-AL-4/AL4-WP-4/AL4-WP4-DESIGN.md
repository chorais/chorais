# AL4-WP-4 Design — Runtime-Derived Fabric Surface

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:4 Capability Alignment
**Work Package:** AL4-WP-4
**Authority Basis:** AL4-WP-4-COMMISSION-01 · AD-AL4-WP2-REVIEW-01 · DA-P1
**Status:** COMPLETE (design as implemented)

---

## 1. Design Principle

```
Show Reality, Not Possibility
```

The topology authority is the serving `SutartiRuntime` itself (ratified
AD-AL4-WP2-REVIEW-01 R-3, TA-1). Every rendered value derives exclusively
from authorised runtime sources; every value without a producer renders as
`unknown` / `null` / `[]` or is omitted, and its absence is declared in a
topology-level `unavailable` register rather than hidden.

## 2. Architecture

```
SutartiRuntime (topology authority)
    │  node state · mesh_peers · cluster_membership
    │  distributed_registry convergence · declared manifests
    ▼
sutarti/web/topology.py   build_topology(runtime)
    │  MeshTopology-compatible payload + honest extras
    ▼
GET /api/mesh/topology    (READ-governed, require_permission(Permission.READ))
    ▼
presence/src/routes/mesh/+page.svelte (SPA — existing truthful-unknown fetch
path now receives real runtime-derived data)
```

One derivation function, one endpoint, no module-level topology store, no
second derivation path. The SPA `MeshAdapter` contract is unchanged.

## 3. Route Placement and the Archived Estate

The endpoint path `GET /api/mesh/topology` is deliberately reused because the
SPA mesh page already fetches it and renders truthful-unknown on 404 (the P6
D-4 exemplar). Mounting this path is mesh-page **integration**, not archive
revival:

| Aspect | Archived estate (`chorais/web/mesh`) | AL4-WP-4 surface |
|---|---|---|
| Data source | caller-posted topology (POST body) | serving `SutartiRuntime` state only |
| Authorisation | dead-signature `enforce_permission(envelope, "MONITOR")` | unified WS-3 `require_permission(Permission.READ)` |
| Mutability | module-level topology store | stateless derivation; no store |
| Methods | GET + POST | GET only — no mutation pathway exists |

No archived implementation, endpoint skin, or authorisation model is
reinstated (AL4-FABRIC-AC-3, MP-1..MP-3). A source-scan test proves the
module imports nothing from `archive/`, `chorais.web.mesh`, or `simulator`
and contains no `enforce_permission` dead signature.

## 4. Truthfulness Mapping

| Field | Source | Producer absent → |
|---|---|---|
| `node_health` (local) | `runtime.health_status.value` | `initializing` (pre-startup lifecycle default) → `"unknown"` |
| `node_health` (peer) | `peer.health_status` verbatim | rendered verbatim (`"unknown"` is the real recorded value; no heartbeat protocol exists) |
| `node_health` (membership-only) | `cluster_membership` | `"unknown"` — membership is real, presence is unobservable |
| `node_posture`, `node_trust_rank` | — | `"unknown"` (R-5: rich fabric rejected until real producers exist) |
| `routing_edges_*` | — | `[]`; `edges_present: false` + reason |
| `node_capabilities` | — | `[]` (no node-level inventory producer) |
| `node_certification` / `node_fastlane` / `node_provenance` | — | **omitted entirely** (optional in SPA contract; omitting ≠ fabricating) |
| `node_host` | `endpoint` | `"unknown"` |
| `node_port` | — | `null` (**documented schema deviation**: SPA type says `number`; no producer exists and a fabricated port is worse than a schema deviation) |
| `last_heartbeat` | runtime/presence real value | `null` |
| `created_at` | `startup_time` (local) | `"unknown"` (peer join time is not recorded by the runtime) |
| `node_labels` | `runtime_mode` | real value |
| `deterministic_hash` | sha256 over sorted-keys canonical node projection | recomputed independently in tests |
| `topology_hash` | sha256 over whole payload excl. hash | recomputed independently in tests |
| `cluster_manifests` | declared manifests (cwd `clusters/*.json` with non-empty `persona_ids`) | real declarations; not presented as runtime membership |
| `registry_convergence` | `distributed_registry.get_convergence_status()` verbatim (incl. call-varying `local_hash`) | `"unknown"` on exception |

Topology-level honest extras: `source: "runtime_state"`,
`topology_authority: "SutartiRuntime"`, `mesh_id`, `runtime_mode`,
`edges_present` + `edges_absent_reason`, `cluster_membership`,
`cluster_manifests`, `registry_convergence`, `unavailable[]`.

## 5. SPA Amendments (WP4-C, minimal)

1. `SurfaceUnknown` detail text updated: the mesh page is no longer
   "scheduled for DEMO-AL:4" — the surface now exists and derives from
   runtime state; the truthful-unknown rendering on failure is unchanged.
2. Added an **Unknown** health stat so unknown-health nodes are counted:
   healthy + degraded + unhealthy + unknown now reconciles with the node
   total (previously unknown-health nodes silently disappeared from stats).
3. `getHealthBadgeClass` / `getTrustBadgeClass` / `getPostureIcon` already
   fall through to ghost/default on unknown — unchanged.
4. Node detail page (`/mesh/[node]`) fetches `/api/mesh/nodes/{id}` — **out
   of scope**, untouched; still renders its own truthful unknown.

## 6. Authorisation

- `("GET", "/api/mesh/topology"): Permission.READ` added to the published
  `ROUTE_PERMISSIONS` map (served at `GET /api/security/policy`, WS3-AC-5).
- Route wired with `require_permission(Permission.READ)` dependency.
- No POST route implemented anywhere in the module (MP-1..MP-3; the SPA's
  archived `updateTopology` POST helper remains unused client-side and
  receives 403/405 from the origin).

## 7. Known Consequences (accepted)

1. **P6 pin supersession.** The P6 truthful-unknown suite pinned
   `/api/mesh/topology` as an absent capability (404). AL4-WP-4 recovery
   supersedes that entry; the pin is updated with the authority citation and
   chaos/stats remains pinned. This is a deliberate, documented baseline
   change, not an invariant weakening.
2. **`node_port` schema deviation** (`null` vs TS `number`) — disclosed
   above; preferred to fabricating a port.
3. **Convergence snapshots are call-varying** (`local_hash` changes per
   call) — rendered verbatim; tests assert structural fidelity.
4. **Static SPA refresh churn** in `chorais/web/static/_app` — normal
   bundle refresh, disclosed in the commit.

## 8. Traceability

- Commission: AL4-WP-4-COMMISSION-01 (WP4-A/B/C/D)
- Ratified constraints: AD-AL4-WP2-REVIEW-01 R-3, R-4, R-5; MP-1..MP-6
- Acceptance: AL4-FABRIC-AC-1..10 — see AL4-WP4-ACCEPTANCE.md
- Runtime evidence: `AL4-WP4-test-output.txt`, `AL4-WP4-inherited-invariants-output.txt`
