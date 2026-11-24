# AL3-WP1 — Runtime Map

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-1 Runtime Path Inventory
**Authority Basis:** AD-DEMO-AL3-OPEN-01 §10 (deliverable 2) · Addendum A1 (RA-C3) · Addendum A3 (CLI correlation matrix) · DA-P1
**Method:** Static analysis only; no execution. Locators cited from current estate (line numbers reflect the post-AL4 estate; AL:2-era citations have drifted and are noted where relevant).
**Status:** COMPLETE (inventory only — AC-5: no implementation changes performed)

---

## 1. Purpose

This document records, for every inventoried capability group, the full
RA-C3 runtime path:

```
Surface
  ↓
API
  ↓
Route
  ↓
Runtime
  ↓
Execution Engine
```

with every hop named, and the Addendum A3 CLI correlation matrix for every
demonstrated CLI command.

Group IDs and verdicts correspond to `AL3-WP1-CAPABILITY-INVENTORY.md`.

---

## 2. Governed Origin Execution Path (canonical)

The authoritative pathway for all governed runtime capability:

```
presence SPA / API client
  ↓
sutarti/web/api.py          FastAPI origin; ROUTE_PERMISSIONS classification
  ↓                          (require_permission(Permission.*) per route)
sutarti/core.py             SutartiRuntime
  ↓                          (topology authority — TA-1, ratified
  ↓                           AD-AL4-WP2-REVIEW-01 R-3)
chord lowering/synthesis    chord_to_scena → stage synthesis
  ↓                          (shared with chord visualise — E-3A single-sourcing)
DefaultRuntimeLoop /        execution engine
GovernorRuntime
  ↓
evidence: sutarti/core.py   RuntimeObservabilityEvent via _log_event
  ↓                         (core.py:442-466; memory-only log)
outputs/traces/             persisted trace artefacts
  ↓                         (persist_run_trace_artefact — congregation
  ↓                          path only, cognition_integration.py:362-483)
DPI surfaces                governance.py — DPI-B reads outputs/traces/*.json
```

Divergences from this canonical path are the substance of the misaligned
and partial findings.

---

## 3. Group Runtime Paths (RA-C3)

### G1 — Governance & Provenance (DPI baseline)

```
presence SPA (governance/provenance views)
  ↓
sutarti/web/api.py          governance routes
  ↓
sutarti/web/governance.py   allow-listed traversal roots:
                            .fugue/history | programmes | state | report
                            DPI-B: outputs/traces/*.json
  ↓
filesystem (read-only)      .fugue/ records · trace artefacts
```

- Authority hop: route classification + read-only traversal allow-list.
- Evidence hop: the records **are** the evidence; no execution engine hop.
- Deviation: none for G1-1/2/4/5. G1-3 evidence chains are a curated set
  (six hardcoded chains, governance legs live-resolved) — derivation is
  not universal.

### G2 — Telemetry (AL4-WP-1 baseline)

```
presence SPA (operator telemetry views)
  ↓
sutarti/web/api.py          /api/observe (REST tail) · /ws/live (WS feed)
  ↓                          /ws/live: ROUTE_PERMISSIONS entry + subscription RBAC
sutarti/core.py             RuntimeObservabilityEvent log · active_executions
  ↓
_log_event (core.py:442-466)   sole event producer
```

- Deviation G2-4: log and `active_executions` are memory-only; no
  persistence hop to disk exists for telemetry state.

### G3 — Fabric / Topology (AL4-WP-4 baseline)

```
presence SPA (mesh page)
  ↓
GET /api/mesh/topology      require_permission(Permission.READ)
  ↓
sutarti/web/topology.py     build_topology(runtime)
  ↓
SutartiRuntime              node state · mesh_peers · cluster_membership ·
                            declared manifests · registry convergence
```

- Single derivation function, stateless, no module-level store.
- Truthful-unknown: absent producer → `unknown`/`null`/`[]`/omitted +
  `unavailable` register (G3-2).
- Deviation: none. Archived `chorais/web/mesh` estate is not routed (C9 = N).

### G4 — Performance (AL4-WP-5 baseline)

```
performance API surface
  ↓
sutarti/web/api.py          performance routes (Permission.READ-governed)
  ↓
runtime evidence readers    observability records · trace artefacts ·
                            persisted runtime records
  ↓
SutartiRuntime (indirect)   all metrics derive from observed runtime activity
```

- Traceability hop required per metric: Metric → Evidence → Runtime Source
  (G4-2). No simulator/mock/caller-submitted source exists in the surface.

### G5 — Authentication (WS-1 baseline)

```
presence SPA login view
  ↓
POST /auth/login            session issue (cookie + CSRF material)
  ↓
session middleware          enforcement on governed routes
  ↓
/auth/me                    session validation
```

- Deviation G5-2: `/auth/me` carries no ROUTE_PERMISSIONS classification
  (alignment UNKNOWN).
- Deviation via G8-3: cluster proxy drops cookie/CSRF (see below).

### G6 — Authorisation (WS-3 baseline)

```
any governed client
  ↓
ROUTE_PERMISSIONS           route-level classification (~29 GET, 6 POST)
  ↓
require_permission(...)     enforcement before handler
  ↓
WS channels                 /ws/live: classification + subscription RBAC ✓
                            /ws/presence|observability|registry|cluster:
                            NO classification · NO RBAC · NO producers (G6-3)
```

- Deviation G6-4: HTTPException rewrap converts deliberate 4xx responses
  into 500s on the way out, degrading error-surface fidelity.

### G7 — Registry Operations

```
registry API routes
  ↓
ROUTE_PERMISSIONS ✓         governed classification
  ↓
export / merge / local      structured 501 denials citing AL:2 Q4/D-D
  ↓                         (fabricated success removed — verified in code)
distributed_registry        convergence status
```

- Deviation G7-4: `last_sync` declared (`distributed.py:125`) but never
  written (no writer at `:249`); `converged` vacuously true with no
  handshake.

### G8 — Cluster Operations

```
cluster API routes
  ↓
ROUTE_PERMISSIONS ✓
  ↓
sutarti/core.py             join: local-only bookkeeping
                            ("In real implementation, would make HTTP call",
                            core.py:355-366) — no network handshake
  ↓
membership read surface     peer health "unknown" · convergence vacuously true
  ↓
cluster proxy routes        FORWARDS WITHOUT session cookie + CSRF
                            (api.py:877-882) — authority hop broken (G8-3)
  ↓
cluster manifests           declared manifests, separated from runtime
                            membership (G8-4)
```

### G9 — Presence

```
presence SPA page
  ↓
GET /api/presence           read route; handler MUTATES last_heartbeat (G9-1)
  ↓
sutarti/core.py             RuntimePresence node state (G9-2)
  ↓
presentation layer          hardcoded defaults: degraded_nodes: 0
                            (api.py:1081); local-node stub (api.py:1031-1039)
                            — values served without producers (G9-3)
```

### G10 — Chord CLI

```
chord run | chord test
  ↓
chord/cli.py                run_test_runner_pipeline
  ↓
runtime_adapter.execute_runtime
  ↓
chord/bootstrap/run_chord.py:612   run_chord_source
  ↓
chord_to_scena (lowering) → stage synthesis (both runtime paths:
                            lower_assembly_stages + _synthesize_default_stages)
  ↓
DefaultRuntimeLoop          ← NOT SutartiRuntime
  ↓
(no observability wiring · no trace persistence · no evidence artefact)
```

```
chord visualise (E-3A)
  ↓
chord/cli_helpers/visualiser.py
  ↓
chord_to_scena + _synthesize_default_stages   imported from run_chord itself
  ↓                                            (single-sourced plan — P1)
Mermaid render              zero-node → "[error]" + exit 1 (P3)
```

```
chord fmt | lint | graph | config | explain | inspect | inheritance
  ↓
chord/cli.py                local static operations; aligned; no evidence
                            artefact by design (SHOW/EXPLAIN strength)
```

- Deviation G10-1/2: execution real, evidence absent — RA-C5 failure.
- Deviation G10-7: `--output` (run/test) and global `--output-format`,
  `--envelope-version`, `--namespace` are parsed and never consumed.

### G11 — Sutarti CLI

```
sutarti/cli/main.py
  ↓
SutartiClient               sends NO login · NO session · NO CSRF
  ↓
sutarti/web/api.py          governed routes REQUIRE session + CSRF
  ↓
outcome: status / exec / registry / cluster / observe CANNOT PASS AUTH
         health (exempt) ✓ · start (local, no origin call) ✓
```

```
sutarti stop
  ↓
proxy to peer "local"       peer resolution runtime-dependent → UNKNOWN
```

```
sutarti exec --persona/--scenario
  ↓
sutarti/core.py:503-507     echo-only (no persona/scenario execution)
```

### G12 — Developer Evidence Journeys

```
chorais cognition run | cognition file
  ↓
chorais/cli/cognition_integration.py:362-483
  ↓
persist_run_trace_artefact
  ↓
outputs/traces/             129 artefacts (116 UUID + 13 exec-N)
  ↓
DPI-B surface               consumable via governance.py
```

- Only CLI paths that terminate in evidence (RA-C5 satisfied).

### G13 — Operator Surfaces

```
operator | runtime | settings | background pages
  ↓
REST fetch paths            governed routes (WS-3 ✓)
  ↓
observability / runtime state (memory-backed)
```

- G13-4: background endpoint confirmed absent; page renders truthful
  unknown — P6 pin holds.
- G13-3: settings round-trip against runtime configuration not verified
  under static analysis (PARTIAL, method-limited).

### G14 — Demonstration & Narrative Surfaces

```
personas | plugins | providers | chaos pages
  ↓
REST fetch paths            governed routes; chaos page renders truthful
                            unknown (endpoint intentionally absent; DX-FC
                            excluded from AL:3)
```

- G14-6: documentation surface (`docs/cli/chord/visualise/index.md`,
  `docs/guides/mermaid-visualization.md`) describes pre-E-3A behaviour.

### G15 — Orphan & Dormant Surfaces

```
/darkmode/runtime           → WS /api/chaos/events   (ENDPOINT ABSENT;
                              no truthful-unknown handling)
/mesh/live                  → WS /api/mesh/telemetry/ws (ENDPOINT ABSENT)
/performance/[node]         ← linked only via broken
                              /performance/node/{id} links (UNREACHABLE)
```

```
dormant clients (zero importers — no execution path exists):
  lib/api/presence.ts
  lib/live/{presence,cluster,observability,registry}_ws.ts
  lib/security/{certification,envelope}.ts
  lib/stability/adapter.ts  (retired DV-06; archive verified)
```

### G16 — Legacy & Alternate Paths

```
LEGACY RESURRECTION PATH (outside governed origin):
  chorais/web/app.py  +  docker-compose estate
  ↓
separate serving path       NO WS-3 classification · NO evidence ·
                            NO provenance
```

```
LEGITIMATE ALTERNATE PRODUCER:
  chorais cognition run|file → persist_run_trace_artefact
  ↓
outputs/traces/ (same store) → DPI-B consumable ✓
```

### G17 — Declared-but-Unwired Estates

```
sutarti/cluster/* telemetry (declared)
  ↓
NO wiring to serving origin (execution flows through run_chord_file;
engine runtime unreachable from operator origin)
```

---

## 4. Addendum A3 — CLI Correlation Matrix

Scope per Addendum A3: every command surfaced in documentation,
demonstrations, playbooks, runbooks and operator guides, across chord CLI,
sutarti CLI and helper commands.

Legend — Demo: demonstrated in narrative estate (Y/N) · Entry: runtime
entry point · Runtime: primary runtime component · Auth: authority model ·
Evid: evidence output · Trace: trace output · Align: alignment status.

### 4.1 chord CLI

| Command | Purpose | Demo | Entry | Runtime | Auth | Evid | Trace | Align |
|---|---|---|---|---|---|---|---|---|
| `chord run` | execute a .chord scenario | Y | `run_test_runner_pipeline` | `run_chord_source` (run_chord.py:612) → DefaultRuntimeLoop | local (ungoverned) | none | none | PARTIAL |
| `chord test` | execute test pipeline | Y | same as run | same as run | local | none | none | PARTIAL |
| `chord visualise` | render execution plan | Y | `visualiser.py` | `chord_to_scena` + `_synthesize_default_stages` (single-sourced, E-3A) | local read-only | none (by design) | none | ALIGNED |
| `chord fmt` | format chord source | Y | local module | local | local | n/a | n/a | ALIGNED |
| `chord lint` | lint chord source | Y | local module | local | local | n/a | n/a | ALIGNED |
| `chord graph` | graph inspection | Y | local module | local | local | n/a | n/a | ALIGNED |
| `chord config` | configuration inspection | Y | local module | local | local | n/a | n/a | ALIGNED |
| `chord explain` | explain lowering/plan | Y | local module | local | local | n/a | n/a | ALIGNED |
| `chord inspect` | inspect chord artefacts | Y | local module | local | local | n/a | n/a | ALIGNED |
| `chord inheritance` | inheritance analysis | Y | local module | local | local | n/a | n/a | ALIGNED |

### 4.2 sutarti CLI

| Command | Purpose | Demo | Entry | Runtime | Auth | Evid | Trace | Align |
|---|---|---|---|---|---|---|---|---|
| `sutarti health` | origin health probe | Y | REST (exempt) | `sutarti/web/api.py` | exempt ✓ | log | — | ALIGNED |
| `sutarti start` | local runtime bring-up | Y | local module | `SutartiRuntime` | local | log | — | ALIGNED |
| `sutarti status` | runtime status | Y | REST | governed origin | **cannot pass** (no session/CSRF sent) | none | none | MISALIGNED |
| `sutarti exec` | execute command on runtime | Y | REST | governed origin | **cannot pass** | none | none | MISALIGNED |
| `sutarti registry` | registry operations | Y | REST | governed origin | **cannot pass** | none | none | MISALIGNED |
| `sutarti cluster` | cluster operations | Y | REST | governed origin | **cannot pass** | none | none | MISALIGNED |
| `sutarti observe` | observability access | Y | REST | governed origin | **cannot pass** | none | none | MISALIGNED |
| `sutarti stop` | stop runtime (proxied) | Y | REST proxy | peer `"local"` resolution | cannot pass | none | none | UNKNOWN |

(`exec --persona/--scenario` is echo-only — core.py:503-507.)

### 4.3 chorais / helper commands

| Command | Purpose | Demo | Entry | Runtime | Auth | Evid | Trace | Align |
|---|---|---|---|---|---|---|---|---|
| `chorais cognition run` | execute with trace persistence | Y | local module | congregation path → `persist_run_trace_artefact` | local | trace artefact | outputs/traces/ | ALIGNED |
| `chorais cognition file` | file-mode execution with traces | Y | local module | congregation path | local | trace artefact | outputs/traces/ | ALIGNED |

### 4.4 Documented-but-unwired commands (Addendum A3 CLI-6)

| Command / flag | Surfaced in | Runtime reality | Align |
|---|---|---|---|
| `chord audit` | documentation | no implementation | MISALIGNED |
| `--determinism` | documentation | parsed never consumed / absent | MISALIGNED |
| `--pin-versions` | documentation | not wired | MISALIGNED |
| `chord compile` / `chord validate` | documentation | no such commands | MISALIGNED |
| `upgrade` module | code module present | unwired to CLI | MISALIGNED |
| `--output` (run/test) | CLI help | parsed never consumed | PARTIAL |
| `--output-format`, `--envelope-version`, `--namespace` (global) | CLI help | parsed never consumed | PARTIAL |

---

## 5. Addendum A3 Mandatory Review Candidates — CLI Question Answers

| Question | `chord run` | `chord visualise` | cluster/telemetry/provenance/fabric/performance commands | sutarti governed commands |
|---|---|---|---|---|
| CLI-1 executes claimed path | Y (executes chord) | Y (post-E-3A) | Y | N (cannot auth) |
| CLI-2 invokes platform runtime | **N** — DefaultRuntimeLoop, not SutartiRuntime | Y (shared lowering) | Y | N (blocked at auth) |
| CLI-3 produces evidence | **N** | n/a (by design) | log only | none |
| CLI-4 correlates Runtime→Evidence→Provenance | **N** (no evidence leg) | n/a | partial (log, no trace) | **N** |
| CLI-5 richer demo path than executed | Y — narrative presents governed-runtime journey | N (post-E-3A docs stale — G14-6) | Y — SPA journeys richer than CLI | Y |
| CLI-6 relies on archived/simulated/disconnected paths | N (real execution; disconnected evidence) | N | N | N (client disconnected from auth, not simulated) |

---

## 6. Completion Criterion Check (Addendum A3)

> AL3-WP-1 shall not be considered complete until every demonstrated CLI
> command AND every demonstrated UI workflow has been correlated against
> the runtime estate and assigned an alignment disposition.

- Every demonstrated CLI command: correlated (§4.1–4.3) ✓
- Documented-but-unwired commands: recorded (§4.4) ✓
- Every demonstrated UI workflow: correlated via inventory groups G1–G9,
  G13–G15 with RA-C1..C10 checklists ✓
- Alignment dispositions assigned to 100% of inventoried items (68/68) ✓

The goal statement — *what the user runs = what the system executes = what
the evidence records* — is proven for the governed origin, the fabric,
performance, telemetry, provenance and cognition-evidence paths, and
**falsified** for: chord-run evidence parity (G10-1/2), sutarti governed
CLI commands (G11-3), HITL-2 WS channels (G6-3), cluster proxy auth
(G8-3), orphan SPA pages (G15-1/2) and the legacy resurrection path
(G16-1). These carry into the risk register and authority questions.

END OF DELIVERABLE
