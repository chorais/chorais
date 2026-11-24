# DEMO-AL2 Narrative Register (Final Aligned)

**Work Item:** E2-W2 (Beat Classification Stream)
**Tranche:** DEMO-AL:2 Narrative Alignment
**Programme:** DEMO-ALIGNMENT
**Authority Basis:** AD-DEMO-AL2-COMPOSITE-01 (2026-11-24); DEMO-AL:2-E1; AD-DEMO-AL1-CLOSURE-01 §7
**Inputs:** `DEMO-AL2-BEAT-INVENTORY.md` (v1.0); `DEMO-AL2-METHODOLOGY-PROPOSAL.md` (RATIFIED per Q1); `DEMO-AL2-AUTHORITY-QUESTIONS.md` (ruled per Q2–Q7)
**Date:** 2026-11-24
**Amended (E-3, 2026-11-24):** DS-01 re-classed PROVE → DEFER and counts reconciled; line citations refreshed against the post-E2-W1 estate (every corrected line verified by direct read); evidence-locator and destination corrections — all under AD-DEMO-AL2-FINAL-CYCLE-01 §4 (E-3 Narrative Reconciliation). See §6.

---

## 1. Purpose and Basis of Classification

This register assigns the **final classification** for all 70 inventoried demonstration
beats, one primary class each, under the methodology ratified by Q1
(`DEMO-AL2-METHODOLOGY-PROPOSAL.md`): PROVE / SHOW / EXPLAIN / DEFER / REMOVE, with
first-failure precedence (capability → display → wording) and the mutuality matrix.

**DA-P1 is controlling.** No beat's class has been upgraded beyond its evidence. Where
a beat's state is genuinely unknowable from the inputs, it is recorded as an
EXPLAIN-candidate with an explicit Unknown note rather than assigned an unearned class.

**Rulings incorporated (AD-DEMO-AL2-COMPOSITE-01, 2026-11-24):**

| Ruling | Disposition | Effect on this register |
|---|---|---|
| Q1 | Methodology RATIFIED as proposed | Five definitions + precedence authoritative |
| Q2 | C11 story twin ARCHIVE FINAL; orphan export → DEMO-AL:4 intake | Not a beat; recorded in §5 residual register (DEMO-AL:4 intake) |
| Q3 | C9 CONFIRMED → DEMO-AL:4, scope expanded to all resurrection paths | DV-03, IN-03 (affordance half) → DEFER |
| Q4 | Registry export/merge REMOVE CLAIM / RETURN STRUCTURED NOT-IMPLEMENTED — execution authorised | OP-16, OP-17 → EXPLAIN (corrected under E2-W1; structured 501) |
| Q5 | Dormant OAuth clients REMOVE USER-FACING RESIDUE / ARCHIVE — executed | DV-04 → REMOVE (EXECUTED), archival reference |
| Q6a | Resurrection affordances DEFER TO DEMO-AL:4 under expanded C9 scope | DV-03, IN-03 |
| Q6b | Documentation corrections CORRECT IN-TRANCHE — executed by E2-W1 | IN-01 → EXPLAIN→resolved; IN-02 → SHOW→resolved |
| Q7 | Commit the untracked narrative estate — executed by E2-W1 | DS-02 → SHOW→resolved |

Provisional classes from the inventory are retained in every row where they differ
from the final class.

---

## 2. Final Register

### 2.1 Journey Class: Operator (26 beats)

| ID | Beat | Final Class | Evidence Chain / Notes |
|---|---|---|---|
| OP-01 | Login: authenticated session, role resolution, deny without authority | **PROVE** | Evidence chain: WS1-BURN-IN; WS3-BURN-IN BI3-1. `POST /auth/login` `sutarti/web/security.py:939` (auth router mounted at `sutarti/web/api.py:302`; pre-edit register cited `api.py:939` — refreshed under E-3, verified by direct read). Claim true as stated. |
| OP-02 | Logout / session check: governed session lifecycle | **PROVE** | Evidence chain: WS3-BURN-IN. `POST /auth/logout` `sutarti/web/security.py:962`; `GET /auth/me` `sutarti/web/security.py:972` (refreshed under E-3, verified by direct read). |
| OP-03 | Load console: observable security posture | **PROVE** | Evidence chain: WS3-BURN-IN BI3-4. `GET /api/security/policy` `api.py:316–336`; `authorisation.py:77–115`. |
| OP-04 | Runtime view: live runtime summary and artifacts | **PROVE** | Evidence chain: WS3-BURN-IN BI3-2. `GET /api/runtime/summary` `:394–403`; `/api/runtime/artifacts` `:405–414`; `/{name}` `:444–456`. |
| OP-05 | Live view: real execution events over WebSocket | **PROVE** | Evidence chain: WS3-BURN-IN BI3-3 (101 + executions channel). `WS /ws/live` `:358–378`; `GET /api/live/{channel}` `:380–392`. |
| OP-06 | Idle live channel: truthful idle, no fabricated activity | **PROVE** | Evidence chain: AL:1 implementation evidence. 204 truthful idle, `:380–392`. |
| OP-07 | View personas: registry-true persona catalogue | **PROVE** | Evidence chain: AL:1 session-log 200 (`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md:1044` — locator corrected under E-3: the 200 evidence sits in the AL:1 session log, not WS3-BURN-IN, per RISK-CLOSURE §3.1); ALPHA-03 F-1. `GET /api/personas` `:416–428`. |
| OP-08 | Execute persona action: delegated cognition, real events | **PROVE** | Evidence chain: WS3 burn-in; `WS /ws/live` events. `POST /api/execute` `:476–518`. |
| OP-09 | Governance outcome panel (confidence / dissent / arbitration) | **SHOW** | Provisional: SHOW → Final: SHOW (unchanged). Capability exists; display unfaithful — dissent/confidence are pipeline defaults, not live governance signals. Corrective: align display/labelling with ALPHA-03 F-1. Side-by-side required at next corrective pass: displayed labels vs pipeline defaults (`/personas` page, `presence/src/routes/personas/+page.svelte`; AD3-WP1-NARRATIVE-V1 §4.1). |
| OP-10 | Operator page tagline: "every event below originates from a real execution" | **EXPLAIN-candidate** | Provisional: PROVE (conditional) → Final: EXPLAIN-candidate. **Unknown:** the asserted claim has not been verified live (inventory §11.2; no fresh runtime run this session). DA-P1 forbids granting PROVE on unverified assertion. Capability and display exist; the wording overruns recorded evidence until live verification (assigned to DEMO-AL:3 Runtime Alignment per RISK-CLOSURE §3.4). If verification succeeds, upgrade to PROVE is justified; if it fails, the wording must be corrected (EXPLAIN) or the claim narrowed. |
| OP-11 | View providers: registry inspection | **PROVE** | Evidence chain: AL:1 session-log 200 (`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md:1044` — locator corrected under E-3, same session-log pattern as OP-07). `GET /api/registry/inspect` `:522–533`. |
| OP-12 | Plugins catalogue: truthful zero | **PROVE** | Evidence chain: P6 evidence (0 runtime plugins, no synthetic metadata). `GET /api/runtime/plugins` `:535–551`. |
| OP-13 | Plugin detail hot-reload view: absent endpoint renders Unknown | **EXPLAIN** | Truthful-Unknown by design (P6). Endpoint absent on origin; surface renders Unknown (`/plugins/[plugin]`). Narrative must state Unknown explicitly. D-1/D-4: never REMOVE. |
| OP-14 | Registry local view: truthful structured 501 | **EXPLAIN** | `GET /api/registry/local` `:553–581` returns structured 501 not-implemented per AD-P7-REVIEW-01 D-D. Narrative to present as designed truthful absence, not failure. |
| OP-15 | Registry distributed view | **PROVE** | Evidence chain: AL:1 implementation evidence. `GET /api/registry/distributed` `:585–600`. |
| OP-16 | Trigger registry export | **EXPLAIN** | Provisional: REMOVE-candidate `[A2]` → Final: **EXPLAIN** (corrected under E2-W1 per Q4; response now structured 501 not_implemented). Q4 authorised REMOVE CLAIM / RETURN STRUCTURED NOT-IMPLEMENTED; E2-W1 corrected the fabricated `{"status":"exported"}` stub (pre-edit `api.py:602–618`; corrected handler now `:602–635`) to the `/api/registry/local` structured-denial pattern (AD-P7-REVIEW-01 D-D). The truthful structured absence is the final state: narrative presents not-implemented as designed behaviour. A2-lineage touch executed as the recorded re-route (Q4 is that recorded re-route per debt register §A1 / R-3). Fabricated success is retired; no REMOVE of the surface. |
| OP-17 | Trigger registry merge | **EXPLAIN** | Provisional: REMOVE-candidate `[A2]` → Final: **EXPLAIN** (corrected under E2-W1 per Q4; response now structured 501 not_implemented). As OP-16; fabricated `{"status":"merged"}` stub (pre-edit `api.py:620–635`; corrected handler now `:637–669`) truth-corrected under Q4. |
| OP-18 | Observability view | **PROVE** | Evidence chain: AL:1 implementation evidence. `GET /api/observe` `:673–698` (refreshed under E-3, verified by direct read). |
| OP-19 | Presence view | **PROVE** | Evidence chain: AL:1 implementation evidence. `GET /api/presence` `:702–709`; `/api/presence/cluster` `:711–726` (refreshed under E-3, verified by direct read). |
| OP-20 | Join / leave cluster: gated topology mutation | **PROVE** | Evidence chain: WS3 permission mapping (CONFIGURE). `POST /api/cluster/join` `:730–746`; `/api/cluster/leave` `:748–758`; `/api/cluster/list` `:760–795` (paths and lines corrected under E-3 — the actual routes are `/api/cluster/*`; verified by direct read). |
| OP-21 | Cluster proxy action: permission-gated delegated execution | **PROVE** | Evidence chain: WS3 permission mapping (EXECUTE). `POST /api/cluster/proxy` `:797–838` (path and lines corrected under E-3, verified by direct read). |
| OP-22 | Shutdown: soft stub | **SHOW** | Provisional: SHOW → Final: SHOW (unchanged). `POST /api/shutdown` `:840–855` sets `shutting_down` but background shutdown is not implemented; the response implies a shutdown state the runtime does not reach. Capability partially exists; presentation not faithful to runtime → SHOW (step-2 failure). Corrective: display/disclose actual state; no functional change authorised by this class. |
| OP-23 | Diagnostics view | **PROVE** | Evidence chain: AL:1 implementation evidence. `GET /api/diagnostics` `:859–876` (refreshed under E-3, verified by direct read). |
| OP-24 | Health/ready probe: unauthenticated liveness | **EXPLAIN** | `:460–472` deliberately exempt (`authorisation.py:71–75`); AL:1 evidence. Narrative must present the exemption as design, not oversight. |
| OP-25 | Presence REST panels (nodes, node detail, health, observability) | **DEFER** | Provisional: DEFER-candidate → Final: DEFER. Endpoints exist and are truthful (`:944–1045`; fabricated avg_response_time already removed under AP-1 — removal note verified at `:1005–1009`) but no Presence page imports their clients — orphan capability. Destination: **DEMO-AL:4 telemetry intake**. Binding precondition: DEMO-AL:4 intake rules on orphan presence REST estate (with DV-05) — wire a consuming surface or retire; no interim façade. |
| OP-26 | Presence/observability/registry/cluster WebSockets | **DEFER** | Provisional: DEFER-candidate → Final: DEFER. Same orphan status as OP-25; channels auth-gated (close 1008), `:890–929` (`/ws/presence|observability|registry|cluster` decorators at `:890/:903/:916/:929`, verified by direct read), AL:1 evidence. Destination: **DEMO-AL:4 telemetry intake**. Binding precondition: intake rules on orphan live WS estate (with DV-05); truthfully dormant until then. |

### 2.2 Journey Class: User (15 beats)

| ID | Beat | Final Class | Evidence Chain / Notes |
|---|---|---|---|
| US-01 | Visit `/`: auth redirect | **PROVE** | Evidence chain: AL:1 implementation evidence. `presence/src/routes/+page.svelte`. |
| US-02 | Visit `/login` | **PROVE** | Evidence chain: WS1 burn-in walkthrough. `routes/login/+page.svelte`. |
| US-03 | Open `/runtime`: end-to-end console | **PROVE** | Evidence chain: WS3 burn-in (200 + 101). `routes/runtime/+page.svelte`. |
| US-04 | Open `/operator`: live operator event view | **EXPLAIN-candidate** | Provisional: PROVE (conditional) → Final: EXPLAIN-candidate. Tracks OP-10: the governed-determinism claim rests on the unverified operator tagline (inventory §11.2). DA-P1: no PROVE until live verification. Upgrade path: PROVE on successful DEMO-AL:3 live verification (per RISK-CLOSURE §3.4); EXPLAIN (wording correction) otherwise. |
| US-05 | Open `/personas` and execute: persona execution with governance outcomes | **SHOW** | Provisional: PROVE (execution) + SHOW (outcome display) → Final: **SHOW** (single primary class per first-failure precedence). Execution itself is true (OP-08, WS3 burn-in); the outcome display is unfaithful (pipeline defaults, OP-09) — step-2 failure dominates and sets the primary class. Corrective shared with OP-09 / GV-10 under ALPHA-03 F-1. |
| US-06 | Open `/providers` | **PROVE** | Evidence chain: AL:1 session-log 200 (`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md:1044`; locator corrected under E-3 — shares the OP-07/OP-11 session-log pattern per RISK-CLOSURE §3.2). `routes/providers/+page.svelte`. |
| US-07 | Open `/plugins`: truthful 0 catalogue | **PROVE** | Evidence chain: P6 evidence. `routes/plugins/+page.svelte`. |
| US-08 | Open `/plugins/[plugin]`: Unknown rendering | **EXPLAIN** | Absent origin endpoint → Unknown (P6). Truthful-Unknown by design; narrative should name it. |
| US-09 | Open `/background`: truthful-404 by design | **EXPLAIN** | P6 determination D-1 (Unknown rendering default). Narrative presents 404/Unknown as designed truthfulness. Never REMOVE (D-1/D-4). |
| US-10 | Open `/mesh`, `/mesh/[node]`, `/mesh/live` | **EXPLAIN** | P6 D-4 (DEMO-AL:4 boundary). Absent endpoints → Unknown via `lib/api/surface.ts:1–27` + SurfaceUnknown. Narrative must not imply near-term availability beyond the recorded DEMO-AL:4 deferral. |
| US-11 | Open `/chaos` + 5 scenario pages | **EXPLAIN** | P6 D-4; AD-P7-WP7-REVIEW-01 R-6. Absent endpoints → Unknown; deferred to DEMO-AL:4. |
| US-12 | Open `/performance` surfaces | **EXPLAIN** | P6 D-4. Dashboard already carries the strongest truthful-Unknown statement ("not served by the operator origin. No metrics are invented here."). Model wording for the other EXPLAIN beats. |
| US-13 | Open `/stability/*` (6 pages) | **EXPLAIN** | P6 D-4. Absent endpoints → Unknown; deferred DEMO-AL:4. |
| US-14 | Open `/darkmode` | **PROVE** | Evidence chain: implementation evidence. Cosmetic, harmless, true as stated. |
| US-15 | Open `/settings` | **EXPLAIN** | Static placeholder states "available in a future release" — a deferral, not a fabrication. Corrective: verify wording never implies present or imminent capability. If any element implies imminent availability, the beat escalates to DEFER classification; none is recorded, so EXPLAIN stands. |

### 2.3 Journey Class: Administrative (2 beats)

| ID | Beat | Final Class | Evidence Chain / Notes |
|---|---|---|---|
| AD-01 | Denied action with authority: structured 403 with named permission | **PROVE** | Evidence chain: WS3-BURN-IN BI3-5 (live 403 evidence across all three permission classes). ROUTE_PERMISSIONS `authorisation.py:77–115`. |
| AD-02 | Unknown subject / unknown permission: deny-by-default | **PROVE** | Evidence chain: WS3 closure F-3. Unknown is denied, not inferred. |

### 2.4 Journey Class: Developer (7 beats)

| ID | Beat | Final Class | Evidence Chain / Notes |
|---|---|---|---|
| DV-01 | Run verification suites (WS-1, WS-3, P6) | **PROVE** | Evidence chain: WS1/WS3/P6 test outputs — recorded AL:1 evidence. Every claim re-checkable. |
| DV-02 | Read route permission mapping as data | **PROVE** | Evidence chain: WS3 BI3-4. `authorisation.py:77–115`; `/api/security/policy`. |
| DV-03 | Run `chorais-web` CLI / `make docker-up`: retired-surface resurrection path | **DEFER** | Provisional: REMOVE-candidate → Final: **DEFER** (per Q3 CONFIRMED + Q6a). Destination: **DEMO-AL:4 intake review, expanded C9 scope** — full four-path resurrection set: broken Dockerfile entrypoint (`docker/web/Dockerfile:61–66, :81–85`, C9 proper), compose service (`docker/docker-compose.yml:82–110`), console script (`pyproject.toml:22–30`, script registered at `:27`), `app.py` stress/chaos mounts (`chorais/web/app.py:81–85`) — locations aligned to C9 intake R1/R2/R3/R5 and verified by direct read under E-3. Binding precondition: DEMO-AL:4 intake rules on the whole resurrection-path set (RISK-R5-5 is estate-wide, so review is estate-wide); paths remain dormant-but-reachable, no executor action, no interim façade. |
| DV-04 | OAuth front-end login attempt: dormant clients call non-existent origin routes | **REMOVE (EXECUTED)** | Provisional: REMOVE-candidate → Final: **REMOVE — executed under Q5**. E2-W1 removed `getOAuthLoginUrl`/`startOAuthFlow` from `presence/src/lib/api/auth.ts:41–52`; **archival reference: original archived under `archive/DEMO-ALIGNMENT/presence/`** (R-6 preserve-on-remove). Backend OAuth capability untouched per D-A (AD-P7-REVIEW-01). Provenance: removed under AD-DEMO-AL2-COMPOSITE-01 Q5, 2026-11-24. |
| DV-05 | Import presence REST / live WS client libraries | **DEFER** | Provisional: DEFER-candidate → Final: DEFER. Dormant clients (`lib/api/presence.ts:35+`; `lib/live/*_ws.ts` — five files, four dormant, `mesh_ws.ts` live per C9 intake D2) target truthful, live endpoints (OP-25/OP-26). Destination: **DEMO-AL:4 telemetry intake**. Binding precondition: intake rules on the paired endpoint+client estate; no deletion now — truthful code awaiting an owner (P7-WP-7). |
| DV-06 | Use stability adapter: second, divergent stability client | **REMOVE (PENDING AUTHORITY)** | Provisional: REMOVE-candidate → Final: REMOVE, **pending explicit authority act — not executed in-tranche**. `lib/stability/adapter.ts` (`StabilityEnvelopeAdapter` at `:13`, span per C9 intake D3) is unmounted with divergent paths (duplicate-surface risk). No ruling in Q1–Q7 covers it and no defensible recovery destination is recorded, so it does not classify DEFER. R-6 applies at execution: archival, not deletion; DA-R2 justification recorded at the authority act. Provenance trail required before closure of this class. |
| DV-07 | Use certification/envelope frontend modules | **REMOVE (PENDING AUTHORITY)** | Provisional: REMOVE-candidate → Final: REMOVE, **pending explicit authority act — not executed in-tranche**. `lib/security/{certification,envelope}.ts` (unused) present certification logic with no backend engine — fabricated-capability risk. No recorded destination (not DEFER). R-6 archival preference applies at execution; DA-R2 justification recorded at the authority act. |

### 2.5 Journey Class: Governance (10 beats)

| ID | Beat | Final Class | Evidence Chain / Notes |
|---|---|---|---|
| GV-01 | Beat 0 — Cold open: programme framing | **PROVE** | Evidence chain: `tests/results/ALPHA-DEMO/ALPHA-03/AD3-WP1-NARRATIVE-V1.md` (v1.0 AUTHORITATIVE). |
| GV-02 | Beat 1 — Compiler Refuses to Guess | **PROVE** | Evidence chain: AD3-WP1-NARRATIVE-V1 Beat 1 (compiler/verification pathway). |
| GV-03 | Beat 2 — Same Source Same Hash | **PROVE** | Evidence chain: AD3-WP1-NARRATIVE-V1 Beat 2 (artifact pipeline). |
| GV-04 | Beat 3 — Denied Before the Model | **SHOW** + authority flag retained | Provisional: SHOW + flag → Final: SHOW, flag carried. Harness (`examples/demo/demo_harness.py`) uses "real production modules, mock backend" — presentation does not faithfully display production-backend governance state. **Unknown (recorded honestly, inventory §11.4):** whether mock-backend evidence violates the no-simulator-fed-evidence constraint is an authority call, not an executor call; no ruling in Q1–Q7 decided it. Flag remains open for authority; if the authority rules the mock backend disqualifying, the beat re-classes (DEFER with destination, or re-record with real backend). No self-classification beyond SHOW. |
| GV-05 | Beat 4 — Governed Congregation | **EXPLAIN** | Capability real (external LAN Ollama `192.168.68.86:11434` gemma4:12b, DP-7 pre-flight; AD3-WP1-NARRATIVE-V1 Beat 4) but narrative/runbook must disclose the external-network dependency — reproducibility is bound to a specific environment. Corrective is explanatory disclosure; no functional change. |
| GV-06 | Beat 5 — Lattice Governed Discovery Fabric | **PROVE** | Evidence chain: AD3-WP1-NARRATIVE-V1 Beat 5 (lattice fixtures; ET-1 fail-closed; three-store byte-identical). |
| GV-07 | Beat 6 — Close Re-verification | **PROVE** | Evidence chain: AD3-WP1-NARRATIVE-V1 Beat 6 (verification pathway). |
| GV-08 | Presenter runs guided demo | **PROVE** | Evidence chain: WP5 suite — `AD3-WP5-PRESENTER-GUIDE.md`, `AD3-WP5-OPERATOR-RUNBOOK.md` (C-2 applied :38–40/:112), `AD3-WP5-FALLBACK-MATRIX.md`, `AD3-WP5-AP1-CHECKLIST.md`. |
| GV-09 | Governance-present vs governance-absent comparison | **PROVE** | Evidence chain: AD3-WP1-NARRATIVE-V1 §4.3. Both states labelled; absence shown, not hidden. |
| GV-10 | Dissent / arbitration labelling | **SHOW** | Provisional: SHOW → Final: SHOW (unchanged). Labels displayed are pipeline defaults; ALPHA-03 F-1 relabelling amendments are pending. Binding note: verify F-1 applied before next demo. Corrective shared with OP-09 / US-05. |

### 2.6 Journey Class: Discovery (2 beats)

| ID | Beat | Final Class | Evidence Chain / Notes |
|---|---|---|---|
| DS-01 | Read defining message ("show me what you did, how you did it, and why it is true") | **DEFER** *(re-class executed under E-3 authority — AD-DEMO-AL2-FINAL-CYCLE-01 §4 — reconciling E2-W4 U-1; originally PROVE)* | Evidence chain FAILED the E2-W4 PROVE-beat challenge: the defining message does not exist at `examples/demo/README.md:3` and appears in zero narrative surfaces repo-wide (only in the AL:2 records); the "~30 mapped occurrences" figure is not reproducible (`DEMO-AL2-RISK-CLOSURE.md` §3.3/§5 U-1, U-2). Re-class reasoning (DA-P1): no beat may be classified stronger than its evidence — the PROVE chain failed independent verification, so DEFER with a bound destination is the evidence-supported ceiling. Destination: defining-message estate re-mapping under C9 intake duplicate-narrative D-items / DEMO-AL:4. Preconditions: re-establish the message estate (likely variant phrasings incl. the operator tagline "Governed determinism you can watch") with a real carrier, or retire the beat; re-establish (or retire) the duplicate count before any de-duplication act. Until re-mapping, DS-01 is not presentable as PROVE. |
| DS-02 | Open demo kit README: "committed, versioned artefacts" claim | **SHOW → resolved** | Provisional: SHOW → Final: **SHOW → resolved** (resolved under E2-W1 per Q7 — commit executed). E2-W1 committed the untracked narrative estate (`examples/demo/`, `tests/results/ALPHA-DEMO/ALPHA-04/`; `ALPHA-03/README.md` modification) under AP-6 additive discipline, making the claim at `examples/demo/README.md:5` true. Post-correction state is PROVE-eligible on next verification pass; recorded as resolved rather than upgraded, so the resolution rests on the executed commit (Q7) rather than an unverified re-inspection. |

### 2.7 Journey Class: Installation / Setup (3 beats)

| ID | Beat | Final Class | Evidence Chain / Notes |
|---|---|---|---|
| IN-01 | Follow README quickstart `cd chorais/web && python app.py` | **EXPLAIN → resolved** | Provisional: REMOVE/EXPLAIN → Final: **EXPLAIN → resolved** (corrected under E2-W1 per Q6b). The quickstart no-op (`chorais/web/app.py` has no `__main__`; `README.md:88–94`) was a stale instruction — documentation truthfulness defect. E2-W1 corrected the README. Q6b selected in-tranche doc correction over removal; the instruction's falsehood is retired, not the beat. |
| IN-02 | Follow README INSTALL link | **SHOW → resolved** | Provisional: SHOW → Final: **SHOW → resolved** (corrected under E2-W1 per Q6b). Broken link (`README.md:85` → actual `docs/installation-and-guides/INSTALL.md`) corrected by E2-W1. Doc-display defect fixed; underlying install guide existed all along. |
| IN-03 | Install via `install.sh`: console script verified | **DEFER** | Provisional: REMOVE-candidate → Final: **DEFER** (per Q6a, under expanded C9 scope per Q3). `install.sh:216` verifies the `chorais-web` console script (`pyproject.toml:22–30`) — a resurrection-path affordance. Destination: **DEMO-AL:4 intake review (expanded C9 scope)**. Binding precondition: DEMO-AL:4 rules on the console-script resurrection route; install verification remains dormant-but-reachable until ruled. |

### 2.8 Journey Class: Support (5 beats)

| ID | Beat | Final Class | Evidence Chain / Notes |
|---|---|---|---|
| SP-01 | Consult `docs/guides/web-ui.md` | **SHOW** | Provisional: SHOW → Final: SHOW (unchanged). Document describes retirement-era two-server topology (`chorais web` :8080 + `chorais presence` :5173; CLI verified `chorais/cli/main.py:835,845`) but the live estate is single-origin consolidated origin. Capability (docs) exists; display does not faithfully match runtime topology. Corrective in-tranche: update doc to consolidated-origin reality. |
| SP-02 | Run `scripts/mesh_health_validator.py` | **DEFER** | Provisional: DEFER/REMOVE-candidate → Final: DEFER. Targets `/api/mesh/topology` + `/api/mesh/nodes` (`:317,329`) — absent on origin; mesh endpoints are DEMO-AL:4 deferred scope (US-10, P6 D-4). Destination: **DEMO-AL:4 (mesh surface intake)**. Binding precondition: DEMO-AL:4 defines the mesh endpoint estate; the validator is then retargeted or retired per intake. No removal now — a recorded destination exists. |
| SP-03 | Consult drift-detection status doc | **EXPLAIN-candidate** | Provisional: EXPLAIN/REMOVE-candidate → Final: EXPLAIN-candidate, with explicit Unknown. `DRIFT_DETECTION_FRAMEWORK_STATUS.md:19, :287–293` claims `chorais.distributed` — absent from the estate; narrative references retired estate. **Unknown:** whether this doc is corrected (EXPLAIN corrective) or archived (REMOVE) is not resolved by any Q1–Q7 ruling, and docs/design modification is approval-gated. No destination for removal is recorded, so REMOVE is not self-executable; EXPLAIN-candidate is the truthful ceiling. Awaiting authority routing; REMOVE sub-option remains open under an explicit act. |
| SP-04 | Consult provider integration analysis | **EXPLAIN-candidate** | Provisional: EXPLAIN/REMOVE-candidate → Final: EXPLAIN-candidate, with explicit Unknown. `PROVIDER_INTEGRATION_ANALYSIS.md:17, :1194` claims `/chorais/distributed/endpoints/` + `chorais/observability/provider_telemetry.py` — both absent. Same posture as SP-03: approval-gated correction; REMOVE requires an authority act and a provenance trail; none recorded. Awaiting authority routing. |
| SP-05 | Read "visible consensus" claims | **SHOW** | Provisional: SHOW → Final: SHOW (unchanged). Displayed dissent/rank/veto are pipeline defaults (ALPHA-03 F-1); narrative over-promises vs displayed state (`AD3-WP1-NARRATIVE-V1` §4.1). Corrective: align narrative with F-1 relabelling — shared corrective family with OP-09 / US-05 / GV-10. |

---

## 3. Rulings Applied With No Beat Carrier

- **Q1 (methodology ratified):** governs every classification above.
- **Q2 (C11 story twin — ARCHIVE FINAL):** not itself a beat. The archived route
  (`archive/DEMO-ALIGNMENT/chorais/web/routes/runtime.py:67–98`) is closed; the orphan
  `StoryModeGenerator` export (`chorais/runtime/user_runtime/story_mode.py:51`,
  exported via `__init__.py:24–77`, live unit test
  `tests/unit/test_user_runtime_story_mode_x27.py`) is recorded in the residual
  register below as a **DEMO-AL:4 intake candidate** (SI-12 pattern; unit test carried
  alongside). No deletion in AL:2.

---

## 4. Summary Counts Per Class

| Class | Count | Beats |
|---|---|---|
| **PROVE** | 33 | OP-01–08, OP-11, OP-12, OP-15, OP-18–21, OP-23; US-01–03, US-06, US-07, US-14; AD-01, AD-02; DV-01, DV-02; GV-01–03, GV-06–09 |
| **SHOW** | 9 | OP-09, OP-22; US-05; GV-04, GV-10; DS-02 (→ resolved); IN-02 (→ resolved); SP-01, SP-05 |
| **EXPLAIN** | 18 | OP-10 (candidate), OP-13, OP-14, OP-16, OP-17, OP-24; US-04 (candidate), US-08–13, US-15; IN-01 (→ resolved); GV-05; SP-03 (candidate), SP-04 (candidate) |
| **DEFER** | 7 | OP-25, OP-26; DV-03, DV-05; IN-03; SP-02; DS-01 |
| **REMOVE** | 3 | DV-04 (EXECUTED); DV-06, DV-07 (PENDING AUTHORITY) |
| **Total** | **70** | |

Sub-counts: resolved-in-tranche correctives — IN-01 (EXPLAIN→resolved, Q6b), IN-02
(SHOW→resolved, Q6b), DS-02 (SHOW→resolved, Q7). Executed removals — DV-04 (Q5).
Executed truth-corrections absorbed into EXPLAIN — OP-16, OP-17 (Q4/E2-W1).

**E-3 amendment (AD-DEMO-AL2-FINAL-CYCLE-01 §4):** DS-01 re-classed PROVE → DEFER
per RISK-CLOSURE §5 U-1/U-2 — counts updated above (PROVE 34→33, DEFER 6→7);
total remains 70.

---

## 5. Residual DEFER / REMOVE Register

### DEFER (7 — all destination + precondition bound)

| Beat | Destination | Binding Precondition |
|---|---|---|
| OP-25 (presence REST panels) | DEMO-AL:4 telemetry intake | Intake rules on orphan presence REST estate (with DV-05): wire a consuming surface or retire; no interim façade |
| OP-26 (live WS channels) | DEMO-AL:4 telemetry intake | Intake rules on orphan live WS estate (with DV-05); truthfully dormant until ruled |
| DV-03 (resurrection path) | DEMO-AL:4 intake — expanded C9 scope per Q3/Q6a | Estate-wide ruling over all four resurrection paths (Dockerfile entrypoint, compose service, console script, app.py stress/chaos mounts); paths dormant-but-reachable, no executor action |
| DV-05 (dormant client libraries) | DEMO-AL:4 telemetry intake | Intake rules on endpoint+client estate paired with OP-25/OP-26; no deletion — truthful code awaiting an owner |
| IN-03 (install.sh console-script verification) | DEMO-AL:4 intake — expanded C9 scope per Q6a/Q3 | Ruling on the console-script resurrection route; verification stays dormant-but-reachable |
| SP-02 (mesh health validator) | DEMO-AL:4 (mesh surface intake, per US-10 / P6 D-4) | Mesh endpoint estate defined; validator then retargeted or retired per intake |
| DS-01 (defining-message beat) | C9 intake duplicate-narrative D-items / DEMO-AL:4 | Defining-message estate re-mapping must re-establish or retire the duplicate count against a real carrier before any de-duplication act |

### REMOVE (3)

| Beat | Status | Archival Reference (R-6) | Outstanding |
|---|---|---|---|
| DV-04 (dormant OAuth front-end clients) | **EXECUTED** under Q5 by E2-W1 | Original `presence/src/lib/api/auth.ts` archived under `archive/DEMO-ALIGNMENT/presence/` | None. Backend capability preserved per D-A. |
| DV-06 (divergent stability adapter) | **PENDING AUTHORITY** — not executed | To be archived under `archive/DEMO-ALIGNMENT/` at execution | Explicit authority act + DA-R2 justification + provenance trail |
| DV-07 (certification/envelope frontend modules) | **PENDING AUTHORITY** — not executed | To be archived under `archive/DEMO-ALIGNMENT/` at execution | Explicit authority act + DA-R2 justification + provenance trail |

### DEMO-AL:4 intake candidates carried from rulings (non-beat)

- Orphan `StoryModeGenerator` export + unit test (Q2, SI-12 pattern).
- Expanded C9 resurrection-path set: compose service, console script, install.sh
  verification, app.py stress/chaos mounts, broken Dockerfile entrypoint (Q3/Q6a).
- Mesh surface estate (US-10 family / SP-02) and telemetry estate (OP-25/26, DV-05).
- Defining-message estate re-mapping and duplicate-count re-establishment
  (DS-01; RISK-CLOSURE U-1/U-2; re-classed under E-3). Note recorded honestly:
  `DEMO-AL2-C9-INTAKE.md` currently contains **no duplicate-narrative D-item**
  (its D-items cover dormant affordances D1–D6), so the C9-intake half of
  DS-01's destination resolves at the DEMO-AL:4 intake level — the intake
  should admit the item explicitly.

### Open authority flags (non-beat, carried honestly)

- **GV-04 mock-backend acceptability** — simulator-evidence constraint call remains
  with authority (inventory §11.4); beat held at SHOW, not self-cleared.
- **OP-10 / US-04 live tagline verification** — DEMO-AL:3 Runtime Alignment
  (per RISK-CLOSURE §3.4); PROVE upgrade or EXPLAIN correction pending
  verification.
- **SP-03 / SP-04 approval-gated doc dispositions** — EXPLAIN corrective vs REMOVE;
  awaiting authority routing.
- **Cross-cutting Unknowns** (inventory §11: static-build freshness, `/ws/live`
  channel catalogue, all runtime citations resting on AL:1 recorded evidence) carry
  forward into any live-verification pass.

---

## 6. Acceptance Statement

1. **Every beat is classified.** All 70 inventoried beats (26 operator, 15 user,
   2 administrative, 7 developer, 10 governance, 2 discovery, 3 installation,
   5 support) carry exactly one final primary class. None is dropped or renumbered.
2. **Every narrative claim has a disposition.** Each PROVE beat names its evidence
   chain (recorded AL:1 burn-in evidence or inventory citation); each SHOW/EXPLAIN
   beat names its divergence and corrective; each DEFER beat names its destination
   and binding precondition; each REMOVE beat states executed vs pending with
   archival reference where applicable.
3. **DA-P1 held throughout.** No class was upgraded beyond its evidence: OP-10 and
   US-04 were held at EXPLAIN-candidate rather than granted conditional PROVE;
   GV-04 was held at SHOW with its authority flag; SP-03/SP-04 were held at
   EXPLAIN-candidate rather than self-executed REMOVE; DV-06/DV-07 remain REMOVE
   pending authority with no fabrication of a provenance trail; DS-01 was
   re-classed DEFER (E-3) rather than left PROVE after its evidence chain
   failed verification.
4. **Rulings executed and reflected.** Q2, Q3, Q4, Q5, Q6a, Q6b, and Q7 are each
   reflected in the beat classes and the residual register; corrections performed by
   E2-W1 (OP-16/OP-17, DV-04, IN-01/IN-02, DS-02) are annotated verbatim.
5. **No unknown was invented into a class.** Where state was genuinely unknowable
   from the inputs, the beat is marked EXPLAIN-candidate with an explicit Unknown
   note (OP-10, US-04, GV-04, SP-03, SP-04).

**Register confidence:** HIGH for class assignment against the recorded evidence
basis (static analysis + AL:1 burn-in citations); live-runtime properties remain as
recorded in inventory §11 and are tracked in §5 above.

**Status:** FINAL for E2-W2 under AD-DEMO-AL2-COMPOSITE-01. This register classifies;
it executes nothing beyond the corrections already performed under the rulings.

**E-3 reconciliation (2026-11-24, AD-DEMO-AL2-FINAL-CYCLE-01 §4):** DS-01
re-classed PROVE → DEFER with counts reconciled (PROVE 33, DEFER 7, total 70);
all `api.py`/`security.py` line citations refreshed against the post-E2-W1 file
(every corrected line verified by direct read, 2026-11-24); OP-07/OP-11/US-06
evidence locators corrected to the AL:1 session log
(`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/session-log.md:1044`);
OP-10/US-04 verification destination aligned to DEMO-AL:3 (RISK-CLOSURE §3.4).
The FINAL status above refers to the E2-W2 baseline; classification content is
otherwise unchanged.
