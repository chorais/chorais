# AL4-WP-4 Acceptance Record — Runtime-Derived Fabric Surface

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:4 Capability Alignment
**Work Package:** AL4-WP-4
**Acceptance Authority:** Delegated under FM-M7 (AL4-WP-4-COMMISSION-01 §9)
**Status:** ALL CRITERIA PASS — NO VARIANCE

---

| Criterion | Result | Evidence |
|---|---|---|
| AL4-FABRIC-AC-1 — Topology data derived solely from authorised runtime sources | **PASS** | `TestTopologyFromAuthorisedSources` (4 tests): nodes recomputed from local state + `mesh_peers` + `cluster_membership`; manifests from declared configuration; convergence from `distributed_registry` |
| AL4-FABRIC-AC-2 — No simulator-derived data appears | **PASS** | `TestNoSimulatorOrArchivedRevival`: source scan (no `simulator` references) + payload marker scan (`simulated/synthetic/fabricated/mock` absent) |
| AL4-FABRIC-AC-3 — No archived implementation reinstated | **PASS** | Source scan: no `archive` / `chorais.web.mesh` imports, no `enforce_permission` dead signature, no POST surface; caller-posted topology rejected (403/405) |
| AL4-FABRIC-AC-4 — Unknown state remains visible where evidence is absent | **PASS** | `TestUnknownStateRendering`: pre-startup health → unknown; posture/trust/port → unknown/null; `unavailable` register declared; `edges_present: false` with reason |
| AL4-FABRIC-AC-5 — Topology endpoint is READ-governed | **PASS** | `ROUTE_PERMISSIONS[("GET","/api/mesh/topology")] == Permission.READ`; 401 unauthenticated; 200 authenticated; policy published at `/api/security/policy` |
| AL4-FABRIC-AC-6 — Rendered values trace to runtime state | **PASS** | `TestValuesTraceToRuntimeState`: node + topology deterministic hashes recomputed independently; peer fields verbatim from `RuntimePresence`; authority declared as `SutartiRuntime` |
| AL4-FABRIC-AC-7 — Mesh visualisation functions without fabricating links | **PASS** | `TestNoFabricatedLinks`: two-peer mesh renders all `routing_edges_*` empty, `edges_present: false` |
| AL4-FABRIC-AC-8 — No competing topology authority introduced | **PASS** | `TestSingleTopologyAuthority`: no module-level topology store in source; `topology_authority == "SutartiRuntime"` (ratified R-3) |
| AL4-FABRIC-AC-9 — Existing WS-1, WS-3, P6 and DPI invariants remain passing | **PASS** | 109-test inherited run green (authorisation, telemetry, DPI, P6 truthfulness, fabric). One P6 pin superseded by commission sanction — recorded in AL4-WP4-EVIDENCE.md §2.3 |
| AL4-FABRIC-AC-10 — Surface strengthens the demonstration while remaining truthful | **PASS** | `TestDemonstrationValue`: the mesh page's fetch path now receives real runtime-derived data (mode, mesh_id, peers, membership, manifests, convergence) where it previously received truthful-unknown; absence still declared (`edges_present`, `unavailable`) |

## Suite Totals

- Primary suite: **30 passed** (`AL4-WP4-test-output.txt`)
- Inherited invariants: **109 passed** (`AL4-WP4-inherited-invariants-output.txt`)

## Variances

None open.

- The P6 `/api/mesh/topology` truthful-unknown pin change is a
  commission-sanctioned baseline supersession, documented with authority
  citation in test source and evidence bundle — not an acceptance failure.
- `node_port: null` vs SPA `number` type is a documented schema deviation
  preferred over fabricating a port (AL4-WP4-DESIGN.md §7).

## Exception Triggers

No exception trigger from AL4-WP-4-COMMISSION-01 fired:

- no new capability beyond commissioned scope;
- no truthfulness conflict (unknown preferred everywhere evidence is absent);
- no governance boundary exceeded (GET-only, READ-governed);
- no write capability introduced;
- no deferred estate modified.

## FM-M7 Completion Delegation

```
AL4-FABRIC-AC-1 .. AL4-FABRIC-AC-10 : ALL PASS
Exception triggers ................ : NONE FIRED
∴ AL4-WP-4 = COMPLETE (delegated, AL4-WP-4-COMMISSION-01 §9)
```
