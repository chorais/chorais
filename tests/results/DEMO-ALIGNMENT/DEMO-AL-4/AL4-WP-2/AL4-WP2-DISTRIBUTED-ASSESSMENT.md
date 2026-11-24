# AL4-WP2 DISTRIBUTED NODE RECOVERY ASSESSMENT

**Work Package:** AL4-WP-2 (DEMO-AL:4 Capability Alignment)
**Authority Basis:** AL4-WP2-COMMISSION-01 §6-D
**Classification:** Assessment Record (AL4-WP2-D)
**Mandate:** Explicitly separate **runtime reality** from **recovered
presentation** for every node-visibility, routing, planner and scheduler
candidate.

---

## 1. Runtime Reality (what actually exists today)

### DN-1 — The platform is a single-node origin

The serving `SutartiRuntime` is the only real node. Distributed
*reach* today consists of:

- `mesh_peers` / `cluster_membership` — **recorded intent** via
  `POST /api/cluster/join`; peers are stored with honest
  `health_status: "unknown"`; **no heartbeat or state-exchange protocol
  exists** (`core.py:339-377`).
- `distributed_registry` — a real registry tier with real convergence
  status (surfaced in `/api/health`).
- Real multi-actor execution *within* the node (cluster manifests →
  persona congregations) — genuinely mounted and demonstrated.

### DN-2 — The `sutarti.cluster` estate is real but unmounted

` sutarti/cluster/` (~1,800 lines: `ClusterTopology` with canonical hash
+ `CanonicalSigner`, `ClusterNode`, `routing`, `scheduling`,
`execution_envelopes`, `failover`, `load_balancing`, `retry`,
`verification`, `execution_runtime`, `registry`, `adapter`) is:

- deterministic and contract-driven (nondeterministic tokens rejected at
  the edge — `topology.py:31-40`);
- consumed **only** by its own dark/golden/fastlane tests and, at one
  point, `chorais/runtime/orchestration/chorus_core.py` (a separate
  relative `.cluster` import);
- **not imported by `sutarti/web` or `sutarti/runtime/core`** — no
  operator-origin pathway exists.

Classification: **RECOVER-WITH-AMENDMENT (deferred)** — a real,
truthful distributed-execution *engine* candidate, but mounting it would
be new capability scope (the distributed execution estate's recovery was
explicitly refused under R-2; this is a different, cleaner estate, yet
the same authority question applies: nothing demonstrates it end-to-end
today).

### DN-3 — `sutarti.mesh.clustering` is a concept library

421 lines of governance-aware membership/registry-propagation concepts,
consumed only by HITL-1 tests. **REDESIGN candidate** for any future
real mesh protocol; not an authority, not mounted.

### DN-4 — Planner/scheduler concepts

- **Live:** `chorais/routing/route_planner.py` + its test
  (`tests/unit/test_route_planner_x27.py`) — a live, mounted-capable
  planning concept.
- **Archived (P7):** the two planner variants and two scheduler
  variants — dispositions in AL4-WP2-ARCHIVE-REVIEW.md #16–#20
  (planner concept ARCHIVE; schedulers RETIRE for simulated/fabricated
  execution).

### DN-5 — Live-tree defect discovered

`chorais/runtime/distributed_routing_endpoints.py` — **unguarded imports
of two modules retired to the archive** (`chorais.runtime.distributed_planner`/`_scheduler`, lines 25–30): the module cannot import; it also carries
its own `get_user_roles_from_request` returning `request.state.user_roles
or ["viewer"]` (body/session-declared authority, D-C pattern), and
nothing live imports it. This is a **residual retirement defect**, not an
archive issue. Recorded for authority decision; no action taken under
this assessment-only WP.

### DN-6 — Dormant presence stability pages

`presence/src/routes/stability/*` fetch `/api/stability/*` (no live
backend). Existing C9 intake scope; recorded in
AL4-WP2-FABRIC-ASSESSMENT.md §4.

## 2. Recovered Presentation vs Runtime Reality

| Presentation Candidate | Runtime Reality Behind It | Verdict |
|------------------------|---------------------------|---------|
| Node list / presence views (SPA mesh page, `/api/presence*`) | Real local node + recorded peers | **PROVEN narrow** — present truthfully today; Unknown for peer health |
| Fabric graph with edges | No inter-node protocol | **REJECTED** — would be invention |
| Distributed execution display | No mounted distributed executor | **REJECTED** — R-2 stands |
| Planner visualisation | Live `route_planner.py` concept only, no mounted consumer | **DEFER** — possible future EXPLAIN surface once a real consumer exists |
| Cluster grouping views | Real `clusters/*.json` manifests + real in-node congregation execution | **PROVEN narrow** — already served (`/api/clusters`) |
| Stability/consistency dashboards | Live engines exist, no HTTP surface | **DEFER** — successor surface act; dormant pages route via C9 |

## 3. Chorais / Chord / Lattice Alignment (§7)

- **Chorais alignment:** the single-node truth + honest peer recording is
  consistent with the governed-origin identity; recovering the unmounted
  `sutarti.cluster` estate would strengthen platform claims **only after**
  end-to-end demonstration exists.
- **Chord alignment:** planner concepts map to Chord execution planning;
  the live `route_planner.py` is the honest starting point. No
  distributed Chord capability is claimed today.
- **Lattice alignment:** fabric visualisation, node relationships and
  authority propagation are the Lattice-facing future value (see
  AL4-WP2-FABRIC-ASSESSMENT.md §5). Cited as future direction; no
  current Lattice capability is claimed.

## 4. Authority Question for Successor Acts

> If the distributed capability did not exist today, would we
> intentionally build it as part of the Alpha demonstration programme?

For **node visibility and presence**: YES — already built, truthful,
keep. For **a real mesh protocol**: NOT YET — requires its own
demonstrable end-to-end value case. For **the `sutarti.cluster`
distributed executor**: OPEN — the estate is the strongest honest
candidate the programme possesses, but mounting it is new capability
scope and belongs to a dedicated recovery commission, not to mesh
presentation recovery.

---

**Deliverable Status:** COMPLETE
