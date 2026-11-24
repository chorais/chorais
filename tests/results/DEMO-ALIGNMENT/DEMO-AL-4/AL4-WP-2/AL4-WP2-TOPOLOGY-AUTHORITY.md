# AL4-WP2 TOPOLOGY AUTHORITY ASSESSMENT

**Work Package:** AL4-WP-2 (DEMO-AL:4 Capability Alignment)
**Authority Basis:** AL4-WP2-COMMISSION-01 §6-A; AD-P7-WP7-REVIEW-01 R-4
**Classification:** Assessment Record (AL4-WP2-A)
**Binding Preconditions:** MP-1..MP-6

---

## 1. The Authority Question

> What is the authoritative topology source?

## 2. Candidate Sources Evaluated

| Candidate | Location | Mounted? | Real Data? | Verdict as Authority |
|-----------|----------|----------|------------|----------------------|
| `SutartiRuntime.mesh_peers` / `cluster_membership` | `sutarti/runtime/core.py:113-119, 339-377` | YES (serving origin) | YES — peers recorded only via real `join_mesh` calls (`POST /api/cluster/join`); peer `health_status` is honestly `"unknown"` (`core.py:361`) until a real signal exists | **AUTHORITATIVE (current)** |
| Local node presence & health | `SutartiRuntime.presence`, `get_health()`, observability log | YES | YES — real lifecycle state, AP-1-corrected (fabricated `avg_response_time_ms` already removed under AD2-WP3.3) | **AUTHORITATIVE (current)** |
| Distributed registry convergence | `SutartiRuntime.distributed_registry.get_convergence_status()` | YES | YES — real registry-tier state, already surfaced in `/api/health` | AUTHORITATIVE for registry topology only |
| Declared cluster manifests | `clusters/*.json` scanned by `list_declared_clusters()` (`sutarti/web/api.py:119-151`) | YES | YES — real files with resolvable persona members; fails loudly at member resolution | AUTHORITATIVE for *declared cluster grouping* |
| `sutarti.cluster.ClusterTopology` | `sutarti/cluster/topology.py` | NO (dark/golden/fastlane tests only; not imported by `sutarti/web` or `sutarti/runtime`) | N/A — deterministic contract model with canonical hash + signer | NOT an authority; candidate *representation schema* |
| `sutarti.mesh.clustering` | `sutarti/mesh/clustering.py` (421 lines) | NO (HITL-1 test consumption only) | N/A — governance-aware membership/propagation concepts | NOT an authority; concept library |
| `chorais/web/mesh/models.py` + adapters | retained in-tree as R-4 deferred recovery assets (`chorais/web/mesh/__init__.py:2-4`) | YES as code, UNMOUNTED as surface | Models only — producers were the retired simulator skins | NOT an authority; retained schema vocabulary |
| Archived caller-posted topology store | `archive/DEMO-ALIGNMENT/chorais/web/mesh/endpoints.py:41-42` | NO | NO — in-memory dict fed by unverified `POST /api/mesh/topology` | REJECTED — violates MP-2/MP-4 |
| Mesh simulator | `archive/DEMO-ALIGNMENT/chorais/simulator/` | NO | NO — fabricates state by design | REJECTED — violates MP-1 |

## 3. Determination

### TA-1 — The topology authority is the serving `SutartiRuntime` itself

The operator origin's `SutartiRuntime` instance is the only mounted,
real-data topology authority. Any fabric view must be **derived from**
its state:

```text
nodes      := local node (real presence/health/observability)
            + mesh_peers (real recorded join events)
groupings  := mesh_id membership + declared cluster manifests
links      := NONE today (no real inter-node exchange protocol exists)
health     := real health_status; peers are "unknown" until real signal
convergence:= distributed_registry convergence status (real)
```

### TA-2 — No second authority may be created

Neither `sutarti.cluster.ClusterTopology` nor `chorais/web/mesh/models.py`
may become a competing authority. The former is a deterministic
*contract model* (suitable as the representation schema of a successor
fabric endpoint, RECOVER-WITH-AMENDMENT); the latter is a *schema
vocabulary* (retained R-4 asset). Both must be populated exclusively
from `SutartiRuntime` state.

### TA-3 — The absence of an inter-node protocol is a topology truth

`join_mesh` records peer intent; there is **no heartbeat or state-exchange
mechanism** in the live runtime. Therefore recorded peers carry
`health_status: "unknown"` and no edges exist. Under MP-6 the fabric view
must render exactly that: single-node reality, unknown-peer health, no
invented links. A real mesh protocol would be new capability scope and
requires its own authority act.

### TA-4 — What may NOT serve topology

Caller-posted topology (archived mesh skin), simulator-fed state
(archived simulator), and any presentation-layer invention are excluded.
The presence SPA mesh page already enforces this today: `/api/mesh/topology`
returns 404 and the page renders UNKNOWN (P6 D-4 truthful-unknown
exemplar, `presence/src/routes/mesh/+page.svelte:16-19`).

## 4. Recommendation

Adopt **a consolidated successor model**: `SutartiRuntime`-derived
topology, represented using the retained `chorais/web/mesh/models.py`
vocabulary (amended so every field without a real producer renders
Unknown/absent rather than default values). No separate topology service.
Implementation authority is not sought in this assessment; a successor
execution act would define the endpoint contract.

---

**Deliverable Status:** COMPLETE
