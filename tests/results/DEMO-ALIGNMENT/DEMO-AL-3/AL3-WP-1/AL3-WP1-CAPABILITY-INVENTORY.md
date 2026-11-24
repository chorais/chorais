# AL3-WP1 — Capability Inventory

**Programme:** DEMO-ALIGNMENT
**Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-1 Runtime Path Inventory
**Authority Basis:** AD-DEMO-AL3-OPEN-01 · Addenda A1 (checklist), A2 (risk register), A3 (CLI correlation) · DA-P1
**Method:** Static analysis only. No server, CLI command or workflow was executed. Every behavioural claim below is grounded in a cited file/line or is explicitly marked UNKNOWN.
**Status:** COMPLETE (inventory only — AC-5: no implementation changes performed)

---

## 1. Purpose and Scope

This inventory maps every demonstrated capability of the DEMO-ALIGNMENT
platform to its demonstration surface, entry path, authority path, evidence
path, provenance visibility and final runtime verdict, using the
Runtime Alignment Checklist defined in AD-DEMO-AL3-OPEN-01-A1 (RA-C1..C10).

Sources consumed (read-only):

- the DEMO-AL:2 narrative estate (70 beats, final classifications);
- the ratified carried baselines (WS-1, WS-3, P6, P7, DPI-WP-1,
  AL4-WP-1 Telemetry, AL4-WP-4 Fabric, AL4-WP-5 Performance);
- direct static analysis of `sutarti/`, `presence/`, `chord/`, `chorais/`.

Items are reopened **only** where runtime evidence was never established by
a carried baseline. Closed dispositions (WS-1, WS-3, P6, P7, DPI-WP-1,
AL4 telemetry/fabric/performance) are consumed as baselines, not
re-litigated (AD-DEMO-AL3-OPEN-01 §8).

Excluded per §9: DX-FC-CHAOS-01 and DX-FC-STRESS-01.

---

## 2. Checklist Column Key

Per Addendum A1. The full RA-C3 runtime paths (Surface → API → Route →
Runtime → Execution Engine, every hop named) are recorded in
`AL3-WP1-RUNTIME-MAP.md`; this table carries the remaining checklist
fields in compact form to preserve rendering.

| Column | Meaning | Values |
|---|---|---|
| C1 | Demonstration surface | SPA / CLI / API / DOC / — |
| C2 | Entry path | REST / WS / CLI / module |
| C4 | Authority path | WS-3 (classified + enforced) / unclassified / local |
| C5 | Evidence path | trace / log / none |
| C6 | Provenance visibility | DPI / — |
| C7 | Narrative claim strength | PROVE / SHOW / EXPLAIN / (DEFER/REMOVE handled in AL:2) |
| C8 | Alternate execution path exists | Y / N |
| C9 | Legacy/duplicate surface exists | Y / N |
| C10 | Final runtime verdict | ALIGNED / PARTIAL / MISALIGNED / UNKNOWN |

Verdict semantics (AD-DEMO-AL3-OPEN-01 §4):

- **ALIGNED** — demonstration path and runtime path are the same.
- **PARTIAL** — core execution path is shared but supporting behaviour
  differs or is unverified under static analysis.
- **MISALIGNED** — the demonstrated path is not the path actually executed.
- **UNKNOWN** — insufficient static evidence; unknown preferred to inference.

---

## 3. Inventory — G1 Governance & Provenance (DPI-WP-1 baseline)

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G1-1 | Governance record surface (DPI-A, allow-listed `.fugue/` traversal: history/programmes/state/report) | SPA+API | REST | WS-3 ✓ | n/a | DPI | PROVE | N | N | ALIGNED |
| G1-2 | Provenance trace surface (DPI-B, `outputs/traces/*.json`) | SPA+API | REST | WS-3 ✓ | trace | DPI | PROVE | N | N | ALIGNED |
| G1-3 | Evidence-chain navigation (DPI-C) — 6 curated chains with live-resolved governance legs | SPA+API | REST | WS-3 ✓ | trace | DPI | PROVE | N | N | PARTIAL |
| G1-4 | Read-only guarantees (no mutation route in DPI surface) | API | REST | WS-3 ✓ | n/a | DPI | PROVE | N | N | ALIGNED |
| G1-5 | Unknown/Unavailable truthful rendering on DPI routes | SPA | REST | WS-3 ✓ | n/a | DPI | PROVE | N | N | ALIGNED |

G1-3 note: the chain set is curated (hardcoded chain definitions) rather
than derived; governance legs resolve live. Claim strength is PROVE for the
six recorded chains only; no claim is made of universal chain derivation.
Recorded as PARTIAL: shared path, supporting derivation behaviour differs
from a fully-derived model.

---

## 4. Inventory — G2 Telemetry (AL4-WP-1 baseline)

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G2-1 | Observability event ingestion and query (`/api/observe` tail) | API | REST | WS-3 ✓ | log | DPI | PROVE | N | N | ALIGNED |
| G2-2 | Live feed `/ws/live` (classified route + subscription RBAC) | SPA | WS | WS-3 ✓ | log | DPI | PROVE | N | Y (dual WS estates — see G6-3) | ALIGNED |
| G2-3 | Telemetry aggregation view (counts by type/level/component, execution totals) | SPA+API | REST | WS-3 ✓ | log | DPI | PROVE | N | N | ALIGNED |
| G2-4 | Observability persistence — event log and `active_executions` are memory-only | — | module | WS-3 ✓ | log (volatile) | — | EXPLAIN | N | N | PARTIAL |

G2-4 note: sole producer is `_log_event` (`sutarti/core.py:442-466`);
log and active-execution state do not survive restart. The demonstration
claim is EXPLAIN-strength and matches behaviour; PARTIAL reflects the
persistence gap relative to the evidence-chain expectation (risk R-22).

---

## 5. Inventory — G3 Fabric / Topology (AL4-WP-4 baseline)

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G3-1 | Runtime-derived topology endpoint `GET /api/mesh/topology` (source: SutartiRuntime only, ratified TA-1) | API | REST | WS-3 ✓ (Permission.READ) | trace | DPI | PROVE | N | N | ALIGNED |
| G3-2 | Truthful-unknown field mapping (no producer → `unknown`/`null`/`[]`/omitted + `unavailable` register) | API | REST | WS-3 ✓ | trace | DPI | PROVE | N | N | ALIGNED |
| G3-3 | Mesh SPA integration (mesh page consumes topology; truthful-unknown fetch path) | SPA | REST | WS-3 ✓ | trace | DPI | PROVE | N | N | ALIGNED |
| G3-4 | Deterministic payload hashing (`deterministic_hash`, `topology_hash`) | API | REST | WS-3 ✓ | trace | DPI | PROVE | N | N | ALIGNED |

No simulator-fed, archived or synthetic source is consumed (AL4-FABRIC-AC-2/3
verified in the AL4-WP-4 evidence baseline; source-scan test). C9 = N: the
archived `chorais/web/mesh` estate remains retired and is not routed.

---

## 6. Inventory — G4 Performance (AL4-WP-5 baseline)

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G4-1 | Performance evidence surface (metrics derived from runtime evidence only) | API | REST | WS-3 ✓ | trace | DPI | PROVE | N | N | ALIGNED |
| G4-2 | Metric traceability (Metric → Evidence → Runtime Source) | API | REST | WS-3 ✓ | trace | DPI | PROVE | N | N | ALIGNED |
| G4-3 | Unknown-state handling for absent metric producers | API | REST | WS-3 ✓ | trace | DPI | PROVE | N | N | ALIGNED |

No simulator metrics, caller-submitted metrics or mocked values are present
in the implemented surface (AL4-PERF-AC-2/3 verified in the AL4-WP-5
evidence baseline).

---

## 7. Inventory — G5 Authentication (WS-1 baseline)

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G5-1 | Login flow (SPA → `/auth/login`, session issue) | SPA+API | REST | WS-3 ✓ | log | — | PROVE | N | N | ALIGNED |
| G5-2 | Session validation `/auth/me` | API | REST | **unclassified** (no ROUTE_PERMISSIONS entry — Agent 2) | — | — | SHOW | N | N | UNKNOWN |
| G5-3 | Session cookie + CSRF enforcement on governed routes | API | REST | WS-3 ✓ | log | — | PROVE | Y (proxy exception → G8-3) | N | ALIGNED |

G5-2 note: the endpoint is reachable and used, but carries no route
classification. Insufficient static evidence to declare alignment without
executing the auth path. Recorded as UNKNOWN and escalated as risk R-20 and
authority question Q1. Unknown is preferred to inference (DA-P1).

---

## 8. Inventory — G6 Authorisation (WS-3 baseline)

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G6-1 | REST `ROUTE_PERMISSIONS` enforcement across governed origin (`sutarti/web/api.py`, ~29 GET + 6 POST) | API | REST | WS-3 ✓ | log | DPI | PROVE | N | N | ALIGNED |
| G6-2 | WS subscription RBAC on `/ws/live` | SPA | WS | WS-3 ✓ | log | DPI | PROVE | N | N | ALIGNED |
| G6-3 | HITL-2 WS channels `/ws/presence`, `/ws/observability`, `/ws/registry`, `/ws/cluster` — **no ROUTE_PERMISSIONS entry, no subscription RBAC, no producers** | API | WS | **unclassified** | none | — | SHOW | N | Y (dead HITL-2 estate) | MISALIGNED |
| G6-4 | Error-surface fidelity — HTTPException rewrap converts deliberate 4xx into 500 | API | REST | WS-3 ✓ | log | — | EXPLAIN | N | N | PARTIAL |

G6-3 is the single most significant authority finding of this inventory:
four live WebSocket endpoints exist outside the WS-3 classification model,
carry no authorisation gate, and have no data producers. They are
demonstrated in the narrative estate (SHOW) but do not execute through any
governed pathway. Escalated as risk R-02 (HIGH) and authority question Q1.

---

## 9. Inventory — G7 Registry Operations

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G7-1 | Registry export — structured 501 denial citing AL:2 Q4/D-D (fabricated success removed) | API | REST | WS-3 ✓ | log | DPI | PROVE | N | N | ALIGNED |
| G7-2 | Registry merge — structured 501 denial | API | REST | WS-3 ✓ | log | DPI | PROVE | N | N | ALIGNED |
| G7-3 | Registry local — structured 501 denial | API | REST | WS-3 ✓ | log | DPI | PROVE | N | N | ALIGNED |
| G7-4 | Distributed registry convergence status | API | REST | WS-3 ✓ | trace | DPI | EXPLAIN | N | N | PARTIAL |

G7-4 note: `last_sync` is never written (`sutarti/.../distributed.py:125`
declaration vs `:249` writer absence) and `converged` is vacuously true
under no-handshake conditions. The surface truthfully renders what the
runtime provides; PARTIAL reflects the dead field between declaration and
behaviour (risk R-05).

---

## 10. Inventory — G8 Cluster Operations

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G8-1 | Cluster join — local-only bookkeeping ("In real implementation, would make HTTP call", `sutarti/core.py:355-366`) | API | REST | WS-3 ✓ | log | DPI | EXPLAIN | N | N | PARTIAL |
| G8-2 | Cluster membership display — no network handshake; peer health `unknown`; convergence vacuously true | SPA+API | REST | WS-3 ✓ | log | DPI | EXPLAIN | N | N | PARTIAL |
| G8-3 | Cluster proxy routes — **drop session cookie and CSRF material** (`sutarti/web/api.py:877-882`) | API | REST | **bypasses** WS-3 session enforcement | log | — | SHOW | N | N | MISALIGNED |
| G8-4 | Cluster manifests — declared manifests separated from runtime membership | API | REST | WS-3 ✓ | trace | DPI | PROVE | N | N | ALIGNED |

G8-3 is an authority-path defect: the proxy is a demonstrated surface whose
execution path drops the authentication material that every other governed
route enforces. Escalated as risk R-07 (HIGH) and authority question Q3-adjacent.

---

## 11. Inventory — G9 Presence

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G9-1 | Presence heartbeat surface — `GET /api/presence` **mutates** `last_heartbeat` as a read side effect | SPA+API | REST | WS-3 ✓ | log | — | SHOW | N | N | PARTIAL |
| G9-2 | RuntimePresence node state (local node truth) | API | REST | WS-3 ✓ | log | DPI | PROVE | N | N | ALIGNED |
| G9-3 | Presence presentation defaults — **hardcoded** `degraded_nodes: 0` (`api.py:1081`) and local-node stub (`api.py:1031-1039`) | SPA+API | REST | WS-3 ✓ | none | — | SHOW | N | N | MISALIGNED |

G9-3 is a fabricated-presentation defect of the AL:1 class: values are
served without producers. Escalated as risk R-10 and authority question Q5.

---

## 12. Inventory — G10 Chord CLI (Addendum A3 correlation; full matrix in RUNTIME-MAP)

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G10-1 | `chord run` — executes via `run_test_runner_pipeline` → `runtime_adapter.execute_runtime` → `run_chord_source` (`chord/bootstrap/run_chord.py:612`) → **DefaultRuntimeLoop, not SutartiRuntime**; bypasses observability/trace recording; persists no evidence artefact | CLI | CLI | local (ungoverned) | **none** | — | PROVE | N | N | PARTIAL |
| G10-2 | `chord test` — same pathway as G10-1 | CLI | CLI | local | none | — | PROVE | N | N | PARTIAL |
| G10-3 | `chord visualise` — E-3A-fixed: single-sourced plan via `chord_to_scena` + `_synthesize_default_stages` imported from `run_chord` itself; zero-node loud `[error]` exit 1; no evidence artefact by design | CLI | CLI | local (read-only) | none (by design) | — | PROVE | N | N | ALIGNED |
| G10-4 | `chord fmt` / `chord lint` | CLI | CLI | local | none | — | SHOW | N | N | ALIGNED |
| G10-5 | `chord graph` / `chord config` | CLI | CLI | local | none | — | SHOW | N | N | ALIGNED |
| G10-6 | `chord explain` / `chord inspect` / `chord inheritance` | CLI | CLI | local | none | — | SHOW | N | N | ALIGNED |
| G10-7 | CLI flag contract — dead flags parsed and never consumed (`--output` on run/test; global `--output-format`, `--envelope-version`, `--namespace`) | CLI | CLI | local | none | — | SHOW | N | N | PARTIAL |

G10-1/G10-2 note: execution itself is real and reproducible; the divergence
is evidential — the chord path produces no trace, log or artefact, so the
demonstrated workflow does not terminate in evidence (RA-C5 failure).
Escalated as risk R-03 (MEDIUM) and authority question Q2 (correction vs
capability).

---

## 13. Inventory — G11 Sutarti CLI

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G11-1 | `sutarti health` — auth-exempt | CLI | REST | WS-3 ✓ (exempt) | log | — | SHOW | N | N | ALIGNED |
| G11-2 | `sutarti start` — local runtime bring-up | CLI | CLI | local | log | — | SHOW | N | N | ALIGNED |
| G11-3 | `sutarti status` / `exec` / `registry` / `cluster` / `observe` — **`SutartiClient` sends no login/session/CSRF; every governed command cannot pass governed-origin auth** | CLI | REST | **cannot pass** WS-3 | none | — | PROVE | N | N | MISALIGNED |
| G11-4 | `sutarti exec --persona/--scenario` — echo-only (`sutarti/core.py:503-507`) | CLI | REST | cannot pass | none | — | SHOW | N | N | PARTIAL |
| G11-5 | `sutarti stop` — proxies to peer `"local"`; peer resolution is runtime-dependent | CLI | REST | cannot pass | none | — | SHOW | N | N | UNKNOWN |
| G11-6 | Sutarti CLI documentation — omits authentication entirely | DOC | — | — | — | — | EXPLAIN | N | N | PARTIAL |
| G11-7 | Documented ghost commands — `chord audit`, `--determinism`, `--pin-versions`, `compile`/`validate`, unwired `upgrade` module | DOC | — | — | — | — | SHOW | N | N | MISALIGNED |

G11-3 is the highest-severity CLI finding: the demonstrated CLI journey for
governed operations is misaligned with the runtime it claims to drive —
the commands exist, the client cannot authenticate. Escalated as risk R-01
(HIGH) and authority question Q3. G11-5 remains UNKNOWN because peer
resolution depends on runtime `mesh_peers` state that static analysis
cannot observe (DA-P1: unknown over inference).

---

## 14. Inventory — G12 Developer Evidence Journeys

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G12-1 | `chorais cognition run` — congregation path persists traces via `persist_run_trace_artefact` (`chorais/cli/cognition_integration.py:362-483`) | CLI | CLI | local | trace | DPI | PROVE | N | N | ALIGNED |
| G12-2 | `chorais cognition file` — same persistence path | CLI | CLI | local | trace | DPI | PROVE | N | N | ALIGNED |
| G12-3 | Trace artefact store — `outputs/traces/` holds 129 artefacts (116 UUID + 13 exec-N naming generations) | FS | — | — | trace | DPI | PROVE | N | N | ALIGNED |

Cognition journeys are the only CLI paths that terminate in evidence. The
dual naming generations are recorded (risk R-25, LOW) but both are real
artefacts and both are DPI-consumable.

---

## 15. Inventory — G13 Operator Surfaces

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G13-1 | Operator page | SPA | REST | WS-3 ✓ | log | DPI | PROVE | N | N | ALIGNED |
| G13-2 | Runtime page | SPA | REST | WS-3 ✓ | log | DPI | PROVE | N | N | ALIGNED |
| G13-3 | Settings page | SPA | REST | WS-3 ✓ | log | — | SHOW | N | N | PARTIAL |
| G13-4 | Background page — endpoint confirmed absent; page renders truthful unknown (P6 pin holds) | SPA | REST | WS-3 ✓ | n/a | — | EXPLAIN | N | N | ALIGNED |

G13-3 note: static analysis did not verify the settings read/write round
trip against runtime configuration state; recorded PARTIAL with the
limitation explicit rather than inferred aligned (method constraint,
DA-P1).

---

## 16. Inventory — G14 Demonstration & Narrative Surfaces

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G14-1 | Personas page — AL:2 tagline concern resolved under DPI-WP-1 (AC-7) | SPA | REST | WS-3 ✓ | — | — | SHOW | N | N | ALIGNED |
| G14-2 | Plugins page — runtime plugin-inventory producer not verified under static analysis | SPA | REST | WS-3 ✓ | — | — | SHOW | N | N | PARTIAL |
| G14-3 | Providers page — runtime provider-state producer not verified under static analysis | SPA | REST | WS-3 ✓ | — | — | SHOW | N | N | PARTIAL |
| G14-4 | Chaos page — truthful unknown; DX-FC-CHAOS-01 excluded from AL:3 scope | SPA | REST | WS-3 ✓ | n/a | — | EXPLAIN | N | N | ALIGNED |
| G14-5 | Dormant stability surfaces (`presence/src/routes/stability/*`) — dispositioned under AL4-WP-5 housekeeping (HK-2) | SPA | REST | WS-3 ✓ | — | — | — | N | Y | ALIGNED |
| G14-6 | Visualise documentation (`docs/cli/chord/visualise/index.md`, `docs/guides/mermaid-visualization.md`) — stale, pre-E-3A behaviour | DOC | — | — | — | — | EXPLAIN | N | N | PARTIAL |

G14-5 note: residual surfaces were dispositioned (remove/archive with
provenance preserved) in the AL4 housekeeping track; no synthetic backend
was authorised. They are treated as no longer part of the demonstrated
estate; archival-execution verification is carried in the risk register
(R-21-adjacent) rather than re-litigated here.

---

## 17. Inventory — G15 Orphan & Dormant Surfaces

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G15-1 | Orphan WS-consuming pages — `/darkmode/runtime` (no truthful-unknown; fetches absent `WS /api/chaos/events`) and `/mesh/live` (fetches absent `WS /api/mesh/telemetry/ws`) | SPA | WS | none | none | — | SHOW | N | N | MISALIGNED |
| G15-2 | Unreachable detail view — `/performance/[node]` linked only via broken `/performance/node/{id}` links | SPA | REST | WS-3 ✓ | trace | — | SHOW | N | N | MISALIGNED |
| G15-3 | Dormant zero-importer clients — `lib/api/presence.ts`, `lib/live/{presence,cluster,observability,registry}_ws.ts`, `lib/security/{certification,envelope}.ts` | — | — | — | — | — | — | N | Y | ALIGNED |
| G15-4 | `lib/stability/adapter.ts` — retired under AL:2 DV-06; archive verified | — | — | — | — | — | — | N | Y | ALIGNED |

G15-1/G15-2 are narrative misalignments: pages are demonstrated (or linked)
as functional journeys while their data pathways do not exist. G15-3 are
unmounted modules making no claims; no divergence exists because no
demonstration path reaches them. G15-4 records the observed post-register
drift (see §20).

---

## 18. Inventory — G16 Legacy & Alternate Paths

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G16-1 | Legacy resurrection path — `chorais/web/app.py` + `docker-compose` estate remains runnable outside the governed origin | — | module | **outside WS-3** | none | — | — | **Y** | Y | MISALIGNED |
| G16-2 | `chorais cognition` alternate execution path — legitimate, evidenced, writes the same `outputs/traces/` store | CLI | CLI | local | trace | DPI | PROVE | Y (legitimate second producer) | N | ALIGNED |

G16-1 is a legacy-surface-leakage finding (RTA-7/RTA-6): an alternate
execution path exists which would produce a materially different
(ungoverned) result. Ownership was previously routed to AL:4/C9 intake;
escalated as risk R-11 (HIGH) and authority question Q6.

---

## 19. Inventory — G17 Declared-but-Unwired Estates

| ID | Capability | C1 | C2 | C4 | C5 | C6 | C7 | C8 | C9 | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| G17-1 | Engine telemetry subsystem (`sutarti/cluster/*` telemetry) — declared, not wired to the serving origin | — | module | — | none | — | EXPLAIN | N | N | PARTIAL |

G17-1 note: declared capability without a runtime producer. Recorded as
truthful absence (consistent with the AL4-WP-1 treatment of
`sutarti/engine/telemetry`); risk R-21. No recovery is authorised under
AL:3.

---

## 20. Observed Register-vs-Estate Drift (recorded, not re-litigated)

Two divergences between the AL:2 narrative register and the current estate
were observed during discovery and are recorded here as provenance notes:

1. **`lib/stability/adapter.ts`** — DV-06 removal was executed after the
   register snapshot; archive verified present (G15-4). Line-level
   citations against the register have drifted accordingly.
2. **Story twin / `story_mode.py`** — archived beyond the register's
   "no deletion in AL:2" statement; C11 ARCHIVE FINAL ruling (Q2) remains
   authoritative and is not reopened.

---

## 21. Heatmap Summary

| Verdict | Count |
|---|---|
| RUNTIME-ALIGNED | 41 |
| RUNTIME-PARTIAL | 17 |
| RUNTIME-MISALIGNED | 8 |
| RUNTIME-UNKNOWN | 2 |
| **Total inventoried** | **68** |

Misaligned items: G6-3, G8-3, G9-3, G11-3, G11-7, G15-1, G15-2, G16-1.
Unknown items: G5-2, G11-5.

The complete risk classification of every finding above, including
severity, likelihood, disposition and ownership, is recorded in
`AL3-WP1-RISK-REGISTER.md`. Authority questions arising from this
inventory are recorded in `AL3-WP1-AUTHORITY-QUESTIONS.md`.

---

**AL3-WP1-AC-1** — every demonstrated capability inventoried: **PASS** (68 items, G1–G17).
**AL3-WP1-AC-2** — every capability mapped to a runtime path: **PASS** (see RUNTIME-MAP).
**AL3-WP1-AC-3** — every capability has an identified evidence source: **PASS** (including explicit `none` where no evidence path exists).
**AL3-WP1-AC-4** — potential runtime mismatches recorded: **PASS** (8 misaligned, 2 unknown, 27 risks).
**AL3-WP1-AC-5** — no implementation changes performed: **PASS** (read-only static analysis throughout).

END OF DELIVERABLE
