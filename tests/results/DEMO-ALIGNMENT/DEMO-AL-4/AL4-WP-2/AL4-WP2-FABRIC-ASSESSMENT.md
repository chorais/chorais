# AL4-WP2 FABRIC VISUALISATION ASSESSMENT

**Work Package:** AL4-WP-2 (DEMO-AL:4 Capability Alignment)
**Authority Basis:** AL4-WP2-COMMISSION-01 §6-C
**Classification:** Assessment Record (AL4-WP2-C)
**Question:** Can a truthful fabric visualisation be produced from
runtime state?

---

## 1. Verdict

```text
PROVEN  — narrow, runtime-derived fabric view (single-node truthful core)
REJECTED — rich fabric view (posture/trust/latency/certification/routing
           flows) until real producers exist
```

Both halves are assessed against the four required properties
(observable, traceable, governed, truthful).

## 2. What Is PROVEN — the runtime-derived fabric core

Every element below originates from mounted, real runtime state, is
already observable through governed READ routes, and renders Unknown
where evidence is absent:

| Fabric Element | Real Source | Existing Governed Surface |
|----------------|-------------|---------------------------|
| Local node (identity, health, uptime, mode, version) | `SutartiRuntime.presence`, `get_health()`, `startup_time` | `/api/presence`, `/api/health`, `/api/runtime/summary`, `/api/telemetry/summary` (AL4-WP-1) |
| Recorded peers | `mesh_peers` (real `join_mesh` events; `health_status: "unknown"` honestly reported) | `/api/presence/nodes`, `/api/presence/cluster` |
| Cluster membership | `cluster_membership`, `mesh_id` | `/api/presence/cluster`, `/api/cluster/list` |
| Declared cluster groupings | `clusters/*.json` manifests (real files, resolvable members) | `/api/clusters` |
| Registry topology posture | `distributed_registry.get_convergence_status()` | `/api/health` (`registry_convergence`) |
| Node activity signals | `observability_log` (real events) | `/api/observe`, `/api/telemetry/summary`, `/ws/live` |
| Execution evidence | `active_executions`, persisted traces | `/api/runtime/artifacts`, `/api/provenance/traces` (DPI-WP-1) |

**Presentation path exists today:** the presence SPA mesh page
(`presence/src/routes/mesh/+page.svelte`) already implements the
truthful-Unknown exemplar — it fetches `/api/mesh/topology`, renders
UNKNOWN on 404, and never synthesises topology. A successor execution
act could mount a runtime-derived topology endpoint (per
AL4-WP2-TOPOLOGY-AUTHORITY.md TA-1/TA-2) and the page would render real
fabric state with zero fabrication risk. This is the narrow PROVEN path:
**observable** (live routes), **traceable** (every value maps to a
runtime field), **governed** (READ-permissioned, published policy),
**truthful** (Unknown preserved).

## 3. What is REJECTED — until real producers exist

| Fabric Element | Why Rejected Today |
|----------------|-------------------|
| Node posture / trust rank / certification state | The only producers were simulator skins (`mesh_simulator.py` fabricates health degradation, trust-rank changes, certification expiry). No runtime producer exists → MP-1/MP-2. |
| Inter-node latency / throughput / cache metrics | Simulator-fed caller-claimed values only (archived `telemetry_endpoints.py`). No measurement source → MP-4. |
| Routing flows / execution propagation between nodes | No real inter-node execution path exists (`join_mesh` records intent only; no heartbeat/state-exchange protocol). Edges would be invention → MP-3/MP-6. |
| Performance overlays | Separately deferred under R-5 with own preconditions; AL4-WP-1 records performance as evidence-derived-only. |
| Health-degradation visualisation for peers | Recorded peers carry honest `"unknown"` health; a red/green health map would fabricate. |

The presence SPA's existing honest behaviour is the proof of rejection:
those surfaces currently render UNKNOWN, and this assessment confirms
there is **no truthful data source that could replace the Unknown today**.

## 4. Dormant-Affordance Finding (C9 intake)

`presence/src/routes/stability/{envelope,drift,consistency,slo,manifest}/`
fetch `/api/stability/*` — routes with **no live backend**. Live
stability-envelope engines exist (`chorais/runtime/stability_envelope_*.py`)
but are not HTTP-mounted. These pages are dormant affordances fetching
nonexistent endpoints; they belong to the C9 resurrection-path intake
already ruled into AL:4 scope (AD-DEMO-AL2-COMPOSITE-01 Q3/Q6a). Recorded
here for intake completeness; no action authorised under this WP.

## 5. Lattice Alignment (§7 requirement)

- **Visual fabric representation**: the narrow PROVEN path establishes
  the honest foundation a Lattice fabric visualisation would extend —
  genuine future value; **current Lattice capability is not claimed**.
- **Node relationships**: today's truthful answer is "no inter-node
  edges exist"; the archived deterministic plan/edge models
  (`RouteNode/RouteEdge/RoutePlan`, live `chorais/routing/route_planner.py`)
  are the concept vocabulary a future real mesh protocol would reuse.
- **Flow / execution / authority propagation**: the archived
  stability-envelope-propagation and envelope-versioning concepts (see
  AL4-WP2-ARCHIVE-REVIEW.md #12, #13) are the highest-value Lattice-aligned
  design inputs — cited as future direction, not present capability.

## 6. Roadmap Position

1. *(successor execution act)* Mount runtime-derived topology endpoint
   (TA-1-derived), extend mesh page to render it; Unknown preserved.
2. *(future, own authority)* Real mesh protocol (heartbeat/state
   exchange) → edges become real.
3. *(future, own authority)* Stability-envelope HTTP surface →
   dormant stability pages become truthful.
4. *(DEMO-AL:4 later / Lattice)* Fabric visualisation richness grows only
   as real producers land.

---

**Deliverable Status:** COMPLETE
