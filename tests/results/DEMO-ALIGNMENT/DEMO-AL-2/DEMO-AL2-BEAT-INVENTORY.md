# DEMO-AL2 Beat Inventory

**Work Item:** E-1 (Beat Inventory & Narrative Methodology)
**Tranche:** DEMO-AL:2 Narrative Alignment
**Programme:** DEMO-ALIGNMENT
**Authority Basis:** DEMO-AL:2-E1 (COMMISSIONED); AD-DEMO-AL1-CLOSURE-01 §7
**Version:** 1.0 (DRAFT FOR AUTHORITY REVIEW)
**Date:** 2026-11-24
**Amended (E-3, 2026-11-24):** line citations refreshed against the post-E2-W1
estate (every corrected line verified by direct read; AD-DEMO-AL2-FINAL-CYCLE-01
§4, reconciling RISK-CLOSURE §1 U-3). Provisional classifications otherwise
unchanged (DS-01 re-class: §8 amendment note).

---

## 1. Purpose and Scope

This inventory catalogues every observable demonstration beat discoverable
through static analysis of the repository estate, per the E-1 commission.
Each beat records: initiating action · demonstrated capability · supporting
runtime path · supporting evidence source · narrative objective · provisional
classification.

**Constraints observed (DA-P1 controlling):** this document inventories only.
No disposition is executed. Provisional classifications are recommendations,
not decisions. DEFER/REMOVE classes require authority; classification-constrained
items are marked and must not be touched outside their recorded authority routes.

**Evidence basis:** static repository analysis only (file:line citations).
No server was started; no runtime behaviour was observed live this session.
Runtime claims below rest on recorded AL:1 burn-in evidence, cited per beat.

## 2. Classification Legend

| Class | Meaning (provisional; ratified only by AD-DEMO-AL2-METHOD-01) |
|---|---|
| PROVE | Claim true and evidenced; present evidence, prove it live |
| SHOW | Capability exists but presentation does not faithfully display real state; corrective |
| EXPLAIN | Capability + surface faithful; narrative wording or context diverges from recorded behaviour; explanatory/corrective |
| DEFER | Claimed capability not demonstrable now; recorded destination + preconditions + authority route |
| REMOVE | Retire the surface/claim; archival preferred (R-6) |

Secondary annotations (`→ Q4` etc.) mark pending authority questions.
`[A2]` marks A2-lineage debt: touching the beat is an explicit recorded
re-route under the debt register disposition rule (R-3).

## 3. Journey Class: Operator

Operator-origin beats served from the governed origin (`sutarti/web/api.py`
unless noted; SPA mounted from `chorais/web/static` at `sutarti/web/api.py:1013–1020`).

| ID | Initiating Action | Demonstrated Capability | Runtime Path | Evidence Source | Narrative Objective | Provisional Class |
|---|---|---|---|---|---|---|
| OP-01 | Enter credentials at `/login` | Authenticated session; role resolution; deny if no authority | `POST /auth/login` `sutarti/web/security.py:939` (router mounted `sutarti/web/api.py:302`; E-3 refresh) | WS1-BURN-IN; WS3-BURN-IN BI3-1 | Identity is earned, not assumed | PROVE |
| OP-02 | Logout / session check | Session lifecycle is governed | `POST /auth/logout` `sutarti/web/security.py:962`; `GET /auth/me` `sutarti/web/security.py:972` (E-3 refresh) | WS3-BURN-IN | Authority is session-scoped | PROVE |
| OP-03 | Load console | Security posture is observable, not hidden | `GET /api/security/policy` `api.py:316–336`; `authorisation.py:77–115` | WS3-BURN-IN BI3-4 | Governance is inspectable | PROVE |
| OP-04 | Open runtime view | Live runtime summary and artifacts | `GET /api/runtime/summary` `:394–403`; `/api/runtime/artifacts` `:405–414`; `/{name}` `:444–456` | WS3-BURN-IN BI3-2 | Runtime state is real and sourced | PROVE |
| OP-05 | Open live view | Real execution events over WebSocket | `WS /ws/live` `:358–378`; `GET /api/live/{channel}` `:380–392` (204 truthful idle) | WS3-BURN-IN BI3-3 (101 + executions channel) | Governed determinism you can watch | PROVE |
| OP-06 | Idle live channel | Truthful idle — no fabricated activity | `GET /api/live/{channel}` 204 `:380–392` | Implementation evidence (AL:1) | Absence of events is stated, not faked | PROVE |
| OP-07 | View personas | Persona catalogue | `GET /api/personas` `:416–428` | AL:1 session-log 200 (`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md:1044`; E-3 locator correction); ALPHA-03 F-1 | Persona identity is registry-true | PROVE |
| OP-08 | Execute a persona action | Delegated cognition produces real events | `POST /api/execute` `:476–518` | WS3 burn-in; WS /ws/live events | Execution happens, visibly | PROVE |
| OP-09 | Read governance outcome panel (confidence / dissent / arbitration labels) | Displayed governance outcomes | `/personas` page `presence/src/routes/personas/+page.svelte` | ALPHA-03 AD3-WP1-NARRATIVE-V1 §4.1 (pipeline defaults, F-1) | Visible consensus narrative | **SHOW** — presentation does not faithfully display real state; dissent/confidence are pipeline defaults, not live governance signals |
| OP-10 | Operator page read | Tagline: "every event below originates from a real execution" | `routes/operator/+page.svelte:95–99` | Static analysis only — runtime verification pending (recorded Unknown) | Truthful-origin claim asserted in UI | **PROVE** — conditional on live verification of the asserted claim; verification is an E-2 activity |
| OP-11 | View providers | Registry inspection | `GET /api/registry/inspect` `:522–533` | AL:1 session-log 200 (`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md:1044`; E-3 locator correction) | Provider state is inspectable | PROVE |
| OP-12 | View plugins catalogue | Registry-derived plugin list; truthful zero | `GET /api/runtime/plugins` `:535–551` | P6 evidence (0 runtime plugins, no synthetic metadata) | No fabricated capability | PROVE |
| OP-13 | Plugin detail hot-reload view | Plugin hot-reload state | `GET /api/runtime/plugins/{name}` — **absent on origin**; `/plugins/[plugin]` page requests it | P6-AUTHORITY-BRIEF (surface renders Unknown) | Missing capability renders Unknown | **EXPLAIN** — truthful-Unknown by design; narrative should say so explicitly |
| OP-14 | Registry local view | Local registry state | `GET /api/registry/local` `:553–581` — truthful structured 501 | AD-P7-REVIEW-01 D-D | Truthful absence of unimplemented capability | **EXPLAIN** — 501 signal is truthful; narrative should present it as designed behaviour, not failure |
| OP-15 | Registry distributed view | Distributed registry state | `GET /api/registry/distributed` `:585–600` | Implementation evidence (AL:1) | Registry breadth | PROVE |
| OP-16 | Trigger registry export | Registry export | `POST /api/registry/export` `:602–618` — **fabricated `{"status":"exported"}`** | Handoff discovery; debt register §A1 lineage | Export capability implied | **REMOVE-candidate** `[A2]` `→ Q4` — fabricated success; truth-correct to structured denial would be a Truthfulness Correction under AD-DA-02; touching = recorded re-route |
| OP-17 | Trigger registry merge | Registry merge | `POST /api/registry/merge` `:620–635` — **fabricated `{"status":"merged"}`** | Handoff discovery; debt register §A1 lineage | Merge capability implied | **REMOVE-candidate** `[A2]` `→ Q4` — as OP-16 |
| OP-18 | Open observability view | Runtime observation | `GET /api/observe` `:673–698` | Implementation evidence (AL:1) | Observability from governed path | PROVE |
| OP-19 | Open presence view | Presence status | `GET /api/presence` `:702–709`; `/api/presence/cluster` `:711–726` | Implementation evidence (AL:1) | Presence visibility | PROVE |
| OP-20 | Join / leave cluster | Topology mutation, gated | `POST /api/cluster/join` `:730–746`; `/leave` `:748–758`; list `:760–795` | WS3 permission mapping (CONFIGURE) | Topology change is authoritative and classified | PROVE |
| OP-21 | Cluster proxy action | Execute through the cluster | `POST /api/cluster/proxy` `:797–838` | WS3 permission mapping (EXECUTE) | Delegated execution is permission-gated | PROVE |
| OP-22 | Shutdown | System availability change | `POST /api/shutdown` `:840–855` — **soft stub** (sets `shutting_down`; background shutdown not implemented) | Handoff discovery | Authority-gated ADMIN_ACTION | **SHOW** — response implies shutdown state without implementing it; presentation not faithful to runtime |
| OP-23 | Diagnostics view | Operator diagnostics | `GET /api/diagnostics` `:859–876` | Implementation evidence (AL:1) | Health visibility | PROVE |
| OP-24 | Health/ready probe | Unauthenticated liveness | `:460–472` (deliberately exempt, `authorisation.py:71–75`) | AL:1 evidence | Health checks are open by design | EXPLAIN — deliberate exemption should be narrated as design, not oversight |
| OP-25 | Presence REST panels (nodes, node detail, health, observability) | HITL-2 presence REST estate | `:944–1045` (fabricated avg_response_time removed; AP-1) | AL:1 evidence | Node-level presence | **DEFER-candidate** — endpoints exist and are truthful, but no Presence page imports their clients (orphan capability); destination DEMO-AL:4 telemetry intake |
| OP-26 | Presence/observability/registry/cluster WebSockets | Live WS channels | `:890–929` (auth else close 1008) | Implementation evidence (AL:1) | Live presence channels | **DEFER-candidate** — same orphan status as OP-25 |

## 4. Journey Class: User

Demonstration-facing surfaces a non-operator user encounters via the SPA.

| ID | Initiating Action | Demonstrated Capability | Runtime Path | Evidence Source | Narrative Objective | Provisional Class |
|---|---|---|---|---|---|---|
| US-01 | Visit `/` | Auth redirect to login | `presence/src/routes/+page.svelte` | Implementation evidence (AL:1) | Unauthenticated → directed, not exposed | PROVE |
| US-02 | Visit `/login` | Login surface | `routes/login/+page.svelte` | WS1 burn-in walkthrough | Entry point | PROVE |
| US-03 | Open `/runtime` | Runtime summary + artifacts + WS live client | `routes/runtime/+page.svelte` | WS3 burn-in (200 + 101) | The console works end to end | PROVE |
| US-04 | Open `/operator` | Live operator event view | `routes/operator/+page.svelte` | See OP-10 | Governed determinism, visible | PROVE (conditional — see OP-10) |
| US-05 | Open `/personas` and execute | Persona execution with governance outcomes | `routes/personas/+page.svelte` | See OP-08/OP-09 | Cognition under governance | PROVE (execution) + **SHOW** (outcome display — see OP-09) |
| US-06 | Open `/providers` | Provider registry inspect | `routes/providers/+page.svelte` | AL:1 session-log 200 (`session-log.md:1044`; E-3 locator correction) | Provider truthfulness | PROVE |
| US-07 | Open `/plugins` | Plugin catalogue (truthful 0) | `routes/plugins/+page.svelte` | P6 evidence | No invented plugins | PROVE |
| US-08 | Open `/plugins/[plugin]` | Plugin detail | `routes/plugins/[plugin]/+page.svelte` → absent origin endpoint → Unknown | P6 evidence | Missing detail renders Unknown | **EXPLAIN** |
| US-09 | Open `/background` | Background jobs surface | `routes/background/+page.svelte` — truthful-404 by design | P6 determination D-1 (Unknown rendering default) | Unknown is a first-class state | **EXPLAIN** — narrative should present 404/Unknown as designed truthfulness |
| US-10 | Open `/mesh`, `/mesh/[node]`, `/mesh/live` | Mesh surfaces | target absent endpoints → Unknown (`lib/api/surface.ts:1–27` + SurfaceUnknown) | P6 D-4 (DEMO-AL:4 boundary) | Capability not yet aligned renders Unknown | **EXPLAIN** — DEMO-AL:4 deferral; narrative wording must not imply near-term availability beyond recorded deferral |
| US-11 | Open `/chaos` + 5 scenario pages | Chaos surfaces | absent endpoints → Unknown | P6 D-4; AD-P7-WP7-REVIEW-01 R-6 | Same | **EXPLAIN** — deferred DEMO-AL:4 |
| US-12 | Open `/performance`, `/performance/[node]`, `/performance/certification` | Performance surfaces | absent endpoints → Unknown; dashboard already carries truthful statement ("not served by the operator origin. No metrics are invented here.") | P6 D-4; user-reported copy | Same | **EXPLAIN** — strongest existing example of truthful-Unknown narrative |
| US-13 | Open `/stability/*` (6 pages) | Stability surfaces | absent endpoints → Unknown | P6 D-4 | Same | **EXPLAIN** — deferred DEMO-AL:4 |
| US-14 | Open `/darkmode` | Theme toggle | `routes/darkmode/+page.svelte` | Implementation evidence | Cosmetic; harmless | PROVE |
| US-15 | Open `/settings` | Settings surface | static placeholder "available in a future release" | Handoff discovery | Future capability implied | **EXPLAIN** — wording states future release (deferral, not fabrication); verify wording never implies present capability; borderline candidate for DEFER-classification if any element implies imminent availability |

## 5. Journey Class: Administrative

| ID | Initiating Action | Demonstrated Capability | Runtime Path | Evidence Source | Narrative Objective | Provisional Class |
|---|---|---|---|---|---|---|
| AD-01 | Denied action with authority (EXECUTE/CONFIGURE/ADMIN_ACTION without permission) | Structured 403 with named permission | WS3 authorisation layer; ROUTE_PERMISSIONS `authorisation.py:77–115` | WS3-BURN-IN BI3-5 (live 403 evidence, all three classes) | Authenticated ≠ authorised | PROVE |
| AD-02 | Unknown subject / unknown permission attempt | Deny-by-default | WS3 authorisation layer | WS3 closure F-3 | Unknown is denied, not inferred | PROVE |

## 6. Journey Class: Developer

| ID | Initiating Action | Demonstrated Capability | Runtime Path | Evidence Source | Narrative Objective | Provisional Class |
|---|---|---|---|---|---|---|
| DV-01 | Run verification suites (WS-1, WS-3, P6) | Governed regression verification | test suites under `tests/` | WS1/WS3/P6 test outputs (recorded AL:1 evidence) | Every claim is re-checkable | PROVE |
| DV-02 | Read route permission mapping | Published permission map as data | `authorisation.py:77–115`; `/api/security/policy` | WS3 BI3-4 | Security posture is data, not lore | PROVE |
| DV-03 | Run `chorais-web` CLI / `make docker-up` | **Resurrection path**: retired SPA server restarts, resurrecting stress/chaos routers | `pyproject.toml:22–30`; `docker/docker-compose.yml:82–110`; `chorais/web/app.py:81–85` (mounts stress+chaos routers); `docker/web/Dockerfile:61–66, :81–85` (broken entrypoint = C9) — E-3 refresh per C9 intake R1/R2/R3/R5 | Handoff discovery; AD-P7-REVIEW-01 D-B | — | **REMOVE-candidate** `→ Q3/Q6` — retired-surface resurrection; C9 destination proposed DEMO-AL:4 intake review with expanded scope; authority-gated |
| DV-04 | OAuth front-end login attempt | Dormant OAuth clients call `/auth/login/{microsoft\|google}` | `presence/src/lib/api/auth.ts:41–52` — **no origin route** | AD-P7-REVIEW-01 D-A (front-end OAuth retired; backend retained) | — | **REMOVE-candidate** `→ Q5` — dormant client code contradicts D-A ruling surface posture; authority-gated |
| DV-05 | Import presence REST / live WS clients | Dormant client libraries | `lib/api/presence.ts:35+`; `lib/live/*_ws.ts` (5 files; 4 unused — `mesh_ws.ts` live, per C9 intake D2; E-3 refresh) | Handoff discovery | — | **DEFER-candidate** — unmounted, truthful endpoints exist (OP-25/26); destination DEMO-AL:4 intake |
| DV-06 | Use stability adapter | Second, divergent stability client | `lib/stability/adapter.ts` (`StabilityEnvelopeAdapter` at `:13`, span per C9 intake D3; E-3 refresh) | Handoff discovery | — | **REMOVE-candidate** — unmounted, divergent paths; duplicate-surface risk; authority-gated |
| DV-07 | Use certification/envelope frontend modules | Pure-frontend certification logic, no backend | `lib/security/{certification,envelope}.ts` (unused) | Handoff discovery | — | **REMOVE-candidate** — fabricated-capability risk (certification without engine); authority-gated |

## 7. Journey Class: Governance

Governance-recorded demonstration beats (ALPHA-DEMO narrative estate).

| ID | Initiating Action | Demonstrated Capability | Runtime Path | Evidence Source | Narrative Objective | Provisional Class |
|---|---|---|---|---|---|---|
| GV-01 | Beat 0 — Cold open (0:00–0:30) | Programme framing | n/a (narrative) | `tests/results/ALPHA-DEMO/ALPHA-03/AD3-WP1-NARRATIVE-V1.md` (v1.0 AUTHORITATIVE) | Set the stage | PROVE |
| GV-02 | Beat 1 — Compiler Refuses to Guess | Compilation fails closed on ambiguity | compiler/verification pathway | AD3-WP1-NARRATIVE-V1 Beat 1 | Truthfulness begins at build | PROVE |
| GV-03 | Beat 2 — Same Source Same Hash | Deterministic artifact identity | artifact pipeline | AD3-WP1-NARRATIVE-V1 Beat 2 | Reproducibility | PROVE |
| GV-04 | Beat 3 — Denied Before the Model | Fail-closed denial before cognition | `examples/demo/demo_harness.py` — **"real production modules, mock backend"** | AD3-WP1-NARRATIVE-V1 Beat 3; `examples/demo/README.md` | Governance precedes the model | **SHOW** + flag `→ authority` — harness uses a mock backend (simulator-adjacent); whether this violates the "no simulator-fed evidence" constraint is an authority call, not an executor call |
| GV-05 | Beat 4 — Governed Congregation | Governed cluster formation | external LAN Ollama `192.168.68.86:11434` gemma4:12b (DP-7 pre-flight) | AD3-WP1-NARRATIVE-V1 Beat 4; `examples/demo/README.md` | Real congregation, real model | **EXPLAIN** + risk — reproducibility bound to specific external network; narrative and runbook must disclose the dependency |
| GV-06 | Beat 5 — Lattice Governed Discovery Fabric | Governed discovery; ET-1 fail-closed; three-store byte-identical | lattice fixtures | AD3-WP1-NARRATIVE-V1 Beat 5 | Lattice alignment | PROVE |
| GV-07 | Beat 6 — Close Re-verification | Re-verify earlier claims | verification pathway | AD3-WP1-NARRATIVE-V1 Beat 6 | Claims remain true at close | PROVE |
| GV-08 | Presenter runs guided demo | Presenter narrative fidelity | WP5 suite | `AD3-WP5-PRESENTER-GUIDE.md`; `AD3-WP5-OPERATOR-RUNBOOK.md` (C-2 applied :38–40/:112); `AD3-WP5-FALLBACK-MATRIX.md`; `AD3-WP5-AP1-CHECKLIST.md` | Disciplined storytelling | PROVE |
| GV-09 | Governance-present vs governance-absent state comparison | Both states labelled | narrative §4.3 | AD3-WP1-NARRATIVE-V1 §4.3 | Absence is shown, not hidden | PROVE |
| GV-10 | Dissent / arbitration labelling | Pipeline-default labels | narrative §4.1, §4.2 | ALPHA-03 F-1 (relabel, disclose, preserve) | Honest about defaults | **SHOW** — labelling amendments are pending from ALPHA-03 F-1; verify applied before next demo |

## 8. Journey Class: Discovery

| ID | Initiating Action | Demonstrated Capability | Runtime Path | Evidence Source | Narrative Objective | Provisional Class |
|---|---|---|---|---|---|---|
| DS-01 | Read defining message ("show me what you did, how you did it, and why it is true") | Platform identity claim | narrative estate | `examples/demo/README.md:3`; ~30 mapped occurrences (session discovery) | Governance-first identity | PROVE — but see RISK-R5 (duplicate narrative) |

> **AMENDMENT (2026-11-24, E2-W4 U-1):** the DS-01 evidence chain FAILED the
> E2-W4 PROVE-beat challenge: the defining message does not exist at
> `examples/demo/README.md:3` and a repo-wide search finds it in zero
> narrative surfaces (only in the AL:2 records themselves); the "~30 mapped
> occurrences" figure is not reproducible. DS-01 is re-classified PROVE →
> **DEFER** in the register (destination: defining-message estate re-mapping
> under C9 intake duplicate-narrative D-items / DEMO-AL:4; precondition:
> re-establish the message estate — likely variant phrasings incl. the
> operator tagline — or retire the beat). See
> `DEMO-AL2-RISK-CLOSURE.md` §3.3/§5 (U-1, U-2) and
> `DEMO-AL2-NARRATIVE-REGISTER.md` §2.6. Re-class recorded under E-3 authority
> (AD-DEMO-AL2-FINAL-CYCLE-01 §4); register counts reconciled (PROVE 33 /
> DEFER 7). |
| DS-02 | Open demo kit README | "Committed, versioned artefacts" claim | `examples/demo/README.md:5` | Handoff discovery: `examples/demo/` and `ALPHA-04/` **untracked**; `ALPHA-03/README.md` modified | Provenance of the kit itself | **SHOW** — claim not currently true for untracked files; corrective = commit (AP-6 additive discipline) `→ Q7` |

## 9. Journey Class: Installation / Setup

| ID | Initiating Action | Demonstrated Capability | Runtime Path | Evidence Source | Narrative Objective | Provisional Class |
|---|---|---|---|---|---|---|
| IN-01 | Follow README quickstart `cd chorais/web && python app.py` | Working install | **no-op** — `chorais/web/app.py` has no `__main__` | Handoff discovery | Install works | **REMOVE/EXPLAIN** — stale instruction; must be corrected or removed (documentation truthfulness) `→ Q6` |
| IN-02 | Follow README INSTALL link | Install guide | broken link (README.md:85 → actual `docs/installation-and-guides/INSTALL.md`) | Handoff discovery | Discoverable docs | **SHOW** — broken link is a truthful-docs defect; corrective in-tranche |
| IN-03 | Install via `install.sh` | Console script verified | `install.sh:216` verifies `chorais-web` | Handoff discovery | Install verifies itself | **REMOVE-candidate** — verification targets a resurrection-path script (DV-03); authority-gated `→ Q6` |

## 10. Journey Class: Support

| ID | Initiating Action | Demonstrated Capability | Runtime Path | Evidence Source | Narrative Objective | Provisional Class |
|---|---|---|---|---|---|---|
| SP-01 | Consult `docs/guides/web-ui.md` | Web UI guidance | documents `chorais web` :8080 + `chorais presence` :5173 (CLI verified `chorais/cli/main.py:835,845`) | Handoff discovery | Support docs match reality | **SHOW** — document describes retirement-era topology (two servers); consolidated origin is single-origin; corrective in-tranche |
| SP-02 | Run `scripts/mesh_health_validator.py` | Mesh health validation | targets `/api/mesh/topology` + `/api/mesh/nodes` — absent on origin (`:317,329`) | Handoff discovery | Support tooling works | **DEFER/REMOVE-candidate** — target endpoints are DEMO-AL:4 deferred scope; authority-gated |
| SP-03 | Consult drift-detection status doc | Framework status | claims `chorais.distributed` module — **absent** (`DRIFT_DETECTION_FRAMEWORK_STATUS.md:19, :287–293`) | Handoff discovery | Design docs reflect reality | **EXPLAIN/REMOVE-candidate** — stale narrative referencing retired estate; docs/design modification is approval-gated |
| SP-04 | Consult provider integration analysis | Provider integration status | claims `/chorais/distributed/endpoints/` + `chorais/observability/provider_telemetry.py` — **absent** (`PROVIDER_INTEGRATION_ANALYSIS.md:17, :1194`) | Handoff discovery | Same | **EXPLAIN/REMOVE-candidate** — approval-gated |
| SP-05 | Read "visible consensus" claims | Rank/dissent/veto visibility | displayed dissent = pipeline defaults (ALPHA-03 F-1) | AD3-WP1-NARRATIVE-V1 §4.1; F-1 | Governance is visible | **SHOW** — narrative over-promises vs displayed state; align with F-1 relabelling |

## 11. Cross-Cutting Unknowns (recorded honestly)

1. **Static-build freshness** — whether `chorais/web/static` build output matches current `presence/` source is Unknown this session (no build executed). Affects every US-class beat's display fidelity.
2. **Runtime tagline verification (OP-10)** — asserted claim not yet verified live. Unknown.
3. **`/ws/live` full channel catalogue** — executions channel evidenced (WS3 BI3-3); complete channel inventory not enumerated this session. Unknown.
4. **Beat GV-04 mock-backend acceptability** — classification flagged, not decided (authority call).
5. **All runtime-path citations** rest on AL:1 recorded burn-in evidence, not fresh live runs.

## 12. Acceptance Statement

- Every discoverable demonstration beat is inventoried: 26 operator, 15 user, 2 administrative, 7 developer, 10 governance, 2 discovery, 3 installation, 5 support — **70 beats**.
- Every beat carries a provisional classification.
- No disposition executed (E-1 constraint met).
- Q2 (C11 story twin) and Q3 (C9) material referenced: C11 twin is archived and unmounted (`archive/DEMO-ALIGNMENT/chorais/web/routes/runtime.py:67–98`; orphan export `chorais/runtime/user_runtime/story_mode.py:51`); disposition recommendation in `DEMO-AL2-AUTHORITY-QUESTIONS.md`.
- Classification-constrained items (`[A2]`, `→ Q#`) are flagged, not actioned.

**Inventory Confidence:** 68 (MEDIUM). Static analysis complete and internally consistent; all live-runtime properties remain Unknown pending verification (§11); beat count is bounded by discoverable evidence, and an unlisted beat may exist where no route, page, or document references it.
