# AUTHORITY-CHORAIS-MVP-DESTINATION-ASSESSMENT-01 — Assessment Package

> Executor: Zed. Commissioning Authority: Calum Shaw-Mackay.
> Classification: read-only assessment. No implementation was performed; no programme
> record was created or amended. This document is **Working State** (non-authoritative
> staging), produced for Authority review under the commission of record.
> Date: 2026-12-12. Overall confidence: **85/100 (HIGH)** — every load-bearing claim is
> line-cited or test-verified; residual uncertainty is itemised per deliverable.

---

## 0. Commission Premise Corrections (read first)

Three premises in the commission text are stale relative to ratified Authority acts:

| Commission premise | Ratified reality (evidence) |
|---|---|
| "ECOS successor tranches ECOS-G, ECOS-H, ECOS-I, ECOS-J" with G=providers/expansion, H=identity/trust, I=plugin consolidation | **AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01** (ratified 2026-12-11, `.fugue/history/ECOS-ecosystem-expansion/AUTHORITY-ECOS-PROGRAMME-TrANCHE-REALIGNMENT-01.md`): ECOS-G = **Knowledge & Content Providers**; ECOS-H = **Data & Flow**; ECOS-I = **Identity & Trust — consume/extend only**; ECOS-J = **Plugin Formalisation**. All four NOT OPENED. |
| ECOS-H owns identity/trust for the MVP | REALIGNMENT-CLARIFICATION-01 (ratified 2026-12-11) supersedes WS-S→ECOS-I routing: **ECOS-F owns the Trust Fabric core** (routed to **ECOS-F:18** per AUTHORITY-ECOS-F-17-TRANCHE-BOUNDARY-DISPOSITION-01 + PRESERVATION-AND-TRANSITION-01, both 2026-12-11). Rule of record: "ECOS-F completes the trust model. ECOS-I consumes and extends it." |
| GOV/DX/RC as programmes to examine "against the MVP destination" | GOV, DX and RC are a **closed historical lineage** (ECOS → HITL-4 → GOV → RC; roadmap §9) with deferred-concern registers at `.fugue/future/{gov,dx,rc}/`. Their registers are assessed (D7); the programmes themselves are not open. |

**Reconciliation note (not a contradiction):** WS-1 finds personas/clusters never execute
from Chord source; WS-2 finds multi-persona/cluster execution REALISED. Both are correct:
the ecosystem contains **two disconnected execution stacks** — the Chord-reachable
bootstrap loop (`chord/bootstrap/run_chord.py` → `chorais/chorais/scena/ast.py` →
`DefaultRuntimeLoop`) executes routing skeletons and unparameterised tool calls only,
while the persona/cluster/consensus machinery (`cognition/engine/orchestrator.py`,
`chorais/runtime/cluster_executor.py`, sutarti delegation bridge, Presence UI) is
reachable only programmatically. The MVP's central technical problem is **wiring stack A
to stack B through the Chord seam**.

---

## D1 — Current Repository and Capability Baseline

| Repository | Branch | HEAD | Working tree | Notes |
|---|---|---|---|---|
| chorais | main | `5ddbb88c` 2026-12-12 "preserve(ecos-f17): record WS-G post-baseline preservation SHAs" | 22 untracked (work artefacts, screenshots, logs; no source drift) | 52 commits since certified REGISTRY-ARCHITECTURE baseline `c588f9b7`; only runtime source change = `node_executor.py` chord-interpolation fail-closed + web assets. No drift on any registry/plugin/MCP surface. |
| lattice | main | `d50c2f8` 2026-12-12 "preserve(ecos-f17): accepted WS-G runtime baseline" | 27 untracked (design-concern interview sessions) | WS-G runtime baseline preserved. |
| tree-sitter-chord | main | `1ac2930` 2026-11-24 "Pin grammar rev to commit SHA" | clean | Grammar current. |
| website | main | `583d458` 2026-12-12 "publish accepted Lattice documentation" | 2 modified site.css | Docs site only. |
| fugue (methodology docs) | main | `cb03c2f` 2026-04-27 | 13 untracked assets | Not execution-relevant. |

**Programme state:** ECOS at tranche **ECOS-F:17** (OPEN · ACTIVE, opened 2026-12-10;
WS-G Applications & Runtime Surfaces + WS-S executed and **preserved → routed to
ECOS-F:18**; WS-G closure verification WSG-C12 executed, awaiting Authority
disposition). Registry: `.fugue/programmes/INDEX.md`; state domain: `.fugue/state/ecos/`.

**Test status (targeted, non-mutating runs during this assessment):** plugin-substrate /
provenance / resolution unit suites 170 PASS; `test_e2e_mcp_integration` 23 PASS;
admission-gate 4/4; tool-invoker/MCP/provider-tools 37/37; memory write pipeline 73/73;
ingress policy 57/57. **Known red:** ~23 tests across HITL-3 Batch O/P/M suites redden on
a stdlib persona-resolution mismatch (`analyst@1.0.0` vs registry key `core.Analyst@1.0`,
`cognition/registry/resolve.py:147`) — environmental, predates this assessment, **not**
diagnosed or fixed here (out of mandate). 10 consensus-surface tests in
`test_hitl_3_batch_o_o3_cluster_consensus_surface.py` FAIL on the same root cause.

**Capability classification master table** (aggregates WS-1..WS-9; full evidence in D2–D6):

| MVP capability | Class | Lead evidence |
|---|---|---|
| Chord authoring of personas/clusters/strategies/parallel/aggregation | REALISED (authored+validated) | `chord/grammar.js`, `chord/ir/effective_builder.py:2213–3360` |
| Chord→runtime semantic fidelity for those constructs | **ABSENT at one seam** | `chorais/chorais/scena/ast.py:217–371` drops them |
| Persona materialisation + full lifecycle | REALISED (host route) | `chorais/runtime/persona_executor.py:134–214` |
| Multi-persona → one attributable collective result | REALISED (delegated route) | `cognition/engine/orchestrator.py:716–782` |
| Consensus/dissent | REALISED | `cognition/consensus/engine.py:31–107` |
| Strategy-differentiated aggregation semantics | PARTIAL (weights only) | `cognition/weights/engine.py:184–188`; `consensus/engine.py:98` hardcoded |
| Genuine concurrent execution | **ABSENT** (sequential for-loop) | `chorais/runtime/cluster_executor.py:66–81` |
| Chord parallel constructs at runtime | CONTRACT-ONLY | `chord/ir/types.py:773–788` carried; zero runtime consumers; explicit refusal `stage_executor.py:283` |
| Plugin admission (manifest pipeline) | PRESENT-UNWIRED (no production sink) | `chorais/execution/plugin_admission.py:33–365` |
| Third-party provider registration via entry points | PARTIAL (version-carrier fail-closed) | `chorais/execution/admission.py:553–564` |
| Capability matching/selection/resolution | REALISED | `chorais/execution/capability_matching.py`, `resolution_stage.py` |
| Tool capability vocabulary | PARTIAL (closed vocabulary) | `chorais/runtime/provider_binding_v1.py:9–25` |
| MCP client | PARTIAL (in-memory transport only) | `chorais/runtime/mcp/client.py:12–43` |
| GitHub/Jira consumption | ABSENT (fixture declarations only) | `provider_backed_tools.py:621,38` |
| LLM providers (OpenAI/Ollama/vLLM/LMStudio/mock) | REALISED | `chorais/providers/*` |
| Classification provider (source→observations/assertion candidates) | **ABSENT** | WS-6 inventory |
| Governance refusal (negative path) | **REALISED + TESTED** | `runtime/tool_invoker.py:111–185`; `tests/test_hitl_3_batch_n_n2_governance_ingress.py:380` |
| Governance outcome presentation (admitted/refused/failed/…) | PRESENT-UNWIRED | `runtime/runtime_classes.py:530` collapses statuses |
| Lattice capabilities (discovery/synaptic/synthesis/understanding/engram) | REALISED at L1+L2 (in-process CLI/SDK) | `lattice/internal/*`, `cmd/lattice/*`, `sdk/*` |
| Lattice service exposure (network) | ABSENT (gated by AG-4, by design) | SDK-SEAM-01 "Service tier future, gated"; no ListenAndServe in lattice repo |
| Chorais→Lattice consumption | **ABSENT (both directions)** | zero cross-references (WS-8 exhaustive search) |
| Browser demo surface | PARTIAL (Presence personas route ~80% there; no chord-execution page) | `presence/src/routes/personas/+page.svelte:330–391`; `sutarti/web/api.py` |

---

## D2 — End-to-End Execution Boundary Map

**Pathway of record (the ONLY Chord-source execution path):**

```
Chord source (.chord)
  → tree-sitter grammar (tree-sitter-chord/grammar.js)
  → chord/ parser → AST → FileIR
  → chord/ir/effective_builder.py → EffectiveIR  [FAITHFUL: preserves personas,
     clusters, cognition, capabilities, parallel/aggregation/timeout qualifiers,
     providers, governance envelope — L2213–3360]
  → chord/bootstrap/chord_to_scena.py:274 → ScenaAST.from_effective_ir
     (chorais/chorais/scena/ast.py:217–371)      [⨯ THE SEAM: reads only
     invocations/transitions/governance-stage-type; drops personas, clusters,
     cognition, parallel, aggregation, providers, envelope]
  → canonical config → build_runtime_context (chorais/runtime/context_builder.py)
  → DefaultRuntimeLoop + DefaultStageExecutor
       • stage routing/transitions/error-class routing: honoured (PARTIAL-REALISED)
       • unanchored custom stages: silent no-ops (stage_executor.py:180–196)
       • anchored tool stages: execute WITHOUT authored args/provider
         (args→schema: stage_executor.py:296–340; provider_id forced "default": ast.py:318–319)
       • parallel stage kinds: refused (stage_executor.py:283)
```

**Disconnected stacks (exist, reachable only programmatically):**

```
Engine stack:  chorais/runtime/assembly_executor.py · persona_executor.py ·
               cluster_executor.py  (DAG fan-out/fan-in, cluster broadcast — test-only,
               stale-flagged in HITL-3 Batch-M STALE_SURFACES; unreachable from Chord)
Cognition stack: cognition/engine/orchestrator.py (delegated route: N provider
               invocations → epistemic scoring → weighted consensus → single
               ClusterExecutionResult + consensus record)
Operator route: sutarti/web/api.py POST /api/execute (chord_file OR persona/cluster
               actors) → sutarti/runtime/core.py:573–654 delegation bridge →
               cognition engine → Presence UI personas route
Lattice:       cmd/lattice CLI + sdk/ facade (in-process; no network) — no Chorais client
```

**Boundary verdict:** the compiler emits a richer artefact than the runtime consumes;
the runtime owns richer machinery than the compiler can address. Their intersection is a
state machine over no-op stages plus unparameterised tool calls. **Chorais does not
execute the composition Chord declares** (traced live: `examples/chord/basic.chord`
routes 3 stages, executes 0 declared invocations; `provider.chord`/`mcp.chord` governance
"dark path" demos produce zero tools/refusals because nothing executes to refuse).

---

## D3 — Cognitive Orchestration Assessment (WS-2/WS-3)

**Revalidated historical findings (all four remain materially true on current code):**

| Historical finding | Current status | Evidence |
|---|---|---|
| First-success arbitration | STILL TRUE, honestly relabelled `"first_non_empty"` (corrected, not upgraded; O-R10 forbids consensus→arbitration wiring) | `cluster_executor.py:83–98,239–250`; passing test asserts the label |
| Persona cognition loss / synthetic results | PARTIALLY TRUE: deterministic fan-out fabricates confidence=0.5 payloads by design (provider-backed override exists on the delegated route); config loss (`cognition={}`) at `cluster_executor.py:159` and `assembly_executor.py:474` | `cognition/engine/orchestrator.py:_execute_personas`; `sutarti/runtime/core.py:573–654` |
| Unexecuted cluster semantics | STILL TRUE: `clusters/alpha-personas.json` zero consumers; stdlib cluster behaviour-mode actions, aggregation_modes, signals, named hooks all record-only | `cognition/hooks/runtime.py:150–160`; `consensus/engine.py:98` |
| Missing inter-actor communication | STILL TRUE for in-cluster deliberation; only assembly-level value propagation exists | `assembly_executor.py:_propagate`; no `listens_to` consumers |

**Required determinations:**
1. *Multiple personas → one collective cognitive result?* **YES** on the delegated/provider-backed route — real, attributable, with first-class consensus record and veto/dissent. Host route delivers only first-non-empty.
2. *Different strategies → materially different behaviour?* **PARTIAL** — differentiation = strategy-keyed dynamic weights (→ different ranking/selection). Aggregation semantics are strategy-invariant; arbitration inert by rule. Seven stdlib cluster strategies are declared but share one aggregation mechanism.
3. *Smallest coherent cluster enhancement:* (a) stop rebuilding personas with `cognition={}` on host/assembly routes; (b) emit declared strategy + per-strategy weight deltas into arbitration/consensus metadata; (c) bounded parallel fan-out (below). Defer behaviour-mode action execution, signal wiring, named-hook execution — each carries its own governance discipline.

**Parallel execution:** current "parallelism" is **multiple sequential provider calls**
(sorted for-loop; no ThreadPool/asyncio anywhere in the cognitive path). Chord `> parallel`
constructs are contract-only at runtime. Smallest bounded model: `ThreadPoolExecutor`
(≤ `RuntimeCeilings.max_cluster_fanout`, e.g. 4 workers) replacing only the scheduling
loop at `cluster_executor.py:66–81`, with deep-copied per-worker context (shared mutable
context metadata is unsafe under threads — prerequisite fix), deterministic post-join
merge by sorted key, fan-out-time delegation-counter allocation (D-8/DR-1 identity
determinism preserved). Zero semantic change to cognitive authority or result selection.
Cancellation: ABSENT. Stage-level timeout: ABSENT. Partial failure/retry/determinism/
replay/trace-correlation: REALISED.

---

## D4 — Plugin, MCP and Tool Integration Assessment (WS-4/WS-5)

Ratified corpus consumed: **ADR-0101–0106** (ECOS-D plugin architecture), ECOS-C
ADR-0095–0099, ECOS-E ADR-0112/0113/0114, REGISTRY-ARCHITECTURE corpus ADR-0151–0159
(closed 2026-11-26; realised in tree, no drift at HEAD).

**Can a new provider participate without bespoke runtime integration?** Provider: **YES,
today** — `chorus.providers` entry point → security/compatibility/provenance gates →
hub ingest → capability-keyed binding (`admission.py:394–623`,
`provider_binding_v1.py:203–211`). **Caveat:** the fail-closed version gate demands an
entry-point `version` that stock Python packaging does not carry (`admission.py:553–564`)
— real third-party participation is formally **BLOCKED pending an Authority ruling** on
the version carrier.

**Tool invocation:** tool ids are a **closed in-code vocabulary**
(`provider_binding_v1.py:9–25`); manifests cannot mint new tool ids; per-invocation
provider selection from Chord is discarded (D2). A new external tool requires either
mapping onto an existing id or a code change. This is the largest conformity break for
"external tools via manifest only".

**MCP:** client envelope/error layer REALISED (`runtime/mcp/`, 23 e2e tests green);
connection transport **ABSENT** (in-memory only; no stdio/HTTP/SSE; no MCP SDK dep);
resources ABSENT; credentials ABSENT; MCP providers registered programmatically outside
admission. Chorais-as-MCP-server realised; Chorais-as-MCP-client contract-only.

**GitHub/Jira today:** `github_issue_create` is a capability declaration + fixture spec
only (synthesised issue numbers, no network). No Jira anywhere. Neither is consumable
from a real external system through existing interfaces today.

**Explicit boundary distinctions:** plugin distribution (ADR-0101 manifest pipeline —
substrate realised, production sink unwired) ≠ provider implementation (entry-point
adapters — the sanctioned external-integration pathway) ≠ tool capability (closed
vocabulary + governance enforcer) ≠ MCP protocol adapter (envelope layer only) ≠
external MCP server (does not exist; `DeterministicMCPServer` is a fixture).

**Recommended smallest conformant approach (MVP):** existing provider interfaces, no wire
MCP — one `ProviderBackend` adapter (e.g. GitHub or file-based) via `chorus.providers`
entry point + fixture-backed mode behind `MCPTransportProtocol`/`DeterministicMCPServer`
(replay/error envelopes for free). Defer real MCP transport, credentials, Jira. A
"generic MCP client plugin" is **not currently constructible** without violating
ADR-0101 boundaries. Prerequisite Authority items: version-carrier ruling; tool-id
extension or capability-mapping ruling; production `PluginRegistrySink` wiring decision
(ECOS-J scope).

---

## D5 — Governance and Lattice Integration Assessment (WS-6/WS-7 + WS-8)

**Governance gates:** plugin admission REALISED (atomic, `AdmissionOutcome`);
registry admission REALISED (trust classes, decision log, rotated enforcement log);
capability resolution REALISED (non-selection is first-class); runtime execution
admission REALISED (`NOT_ADMITTED` first-class); tool invocation authorisation REALISED
(governance preflight **before** provider bind/invoke); knowledge admission REALISED
Chorais-internally (`MemoryWritePolicy` + `MemoryGovernanceEnforcer`), ABSENT
cross-system.

**Mandatory negative-path test: PASSES on evidence.** Unauthorised operation → refused
**before** execution (`tool_invoker.py:111–185`; blocked-provider test asserts
`call_count == 0`); attributable (ADMISSION_AUTHORIZATION_CODE diagnostics + trace
snapshot `provider_decisions[-1]["allowed"] is False` naming the gate); evidence retained
(adrission trace collection + rotated decision log + replay sealing); permitted execution
continues under the same enforcer (tested). FF-4 typed refusal realised on the **Lattice**
side (`lattice/internal/registryseam/seam.go`); WS-E-6 governance decision execution
(Lattice) realised and review-dispositioned PASS — **not yet consumed by Chorais**.

**Presentation gap:** the six outcome distinctions (ADMITTED/REFUSED/FAILED/DEFERRED/
UNAVAILABLE/PARTIALLY) exist scattered per-subsystem but collapse at runtime surfaces
(`ToolInvocationResult.status` admits only success|error, `runtime_classes.py:530`).
PRESENT-UNWIRED at the presentation layer — distinguishable today only via evidence/trace
inspection, not via a consumer-facing field.

**Lattice (WS-8):** every Stage-F capability (RegistryHub, Pathfinder, Synaptic,
Synthesis, assertion admission, perspective-conditioned understanding, engram
construction/persistence/retrieval) is REALISED at L1 (implementation) and L2 (CLI/SDK
in-process exposure), with exemplary boundary discipline (admission-only writes, SDK-as-
facade, fail-closed ET-1/ET-2, Service tier explicitly "future, gated" under SDK-SEAM-01
and AG-4). **Chorais→Lattice consumption is ABSENT in both directions** (exhaustive
search: zero clients, zero imports, zero endpoints; Lattice exposes no network service).
Cross-execution engram reuse is ABSENT on both sides. **This is a pure integration gap,
not a realisation gap.**

**Minimum Stage-F path (Option C only):** Chorais-side adapter shelling the certified
`bin/lattice` CLI over a temp filesystem estate; `echo` provider for deterministic
understanding; `lattice pathfinder / assertion create / understand / engram` command
mapping; `LATTICE_ENABLED=false` default so orchestration remains independently
demonstrable; classify failures as ET-1/ET-2/NOT-REALISED, never fabricated. No wire API,
no store-file reverse engineering, no `internal/*` imports.

---

## D6 — Web Demonstration Assessment (WS-9)

**Existing surfaces:** Presence SvelteKit operator console (routes: runtime, personas,
plugins, mesh, governance-adjacent, telemetry, …) served by the Sutarti FastAPI origin
(`sutarti/web/api.py:1233–1241`) from `chorais/web/static`. Legacy `chorais/web`
operator surfaces retired. Docs sites are documentation only. Dashboards need
Grafana/Prometheus (not screenshare-friendly). CLIs: `chorais/cli/`, `sutarti/cli/`
(R-15 recursion defect live at `sutarti/cli/client.py:34` — CLI path only).

**Standout finding:** the Presence **personas route already implements the core MVP loop**
(prompt → governed persona/cluster delegation → answer, consensus ranking, governance
outcomes, confidence, dissent, trace hash, provider/model, failures-as-failures;
`+page.svelte:330–391`). It lacks chord-file execution and a live progress feed.

**Server-side APIs: sufficient with ZERO new endpoints.** `POST /api/execute` already
accepts `chord_file` OR persona/cluster actors; `WS /ws/live` + `/api/live/executions`
stream real observability events; `/api/personas`, `/api/clusters`, `/api/mesh/topology`,
`/api/governance/records`, `/api/governance/evidence-map`, `/api/provenance/traces/{id}`,
`/api/registry/inspect`, auth/RBAC/CSRF all exist.

**Recommendation: Option (b) — one additive Presence route** (e.g. `demo/execution/`):
prompt + persona/cluster selector + chord reference; live timeline from the
`executions` channel (the one true gap — no page subscribes to it today); panels fed by
existing endpoints; replay-from-recorded-trace fallback. ~1–2 days at repo fluency.
Option (a) mutates an accepted WS-G artefact mid-disposition; option (c) duplicates auth/
proxy/live-client conventions and would itself need WS-G justification. **No substantial
new frontend is justified.**

**Governance note:** the MVP demo page rides *already-delivered* ALPHA-DEMO/DEMO-ALIGNMENT
surfaces (consumption of realised capability). Opening any *new* Lattice network service
tier remains AG-4-gated and is NOT required for this demo.

---

## D7 — Programme and Future Concerns Alignment Matrix (WS-10)

### Tranche/programme rows

| Item | Status | MVP applicability | Priority | Authority action |
|---|---|---|---|---|
| ECOS-F:17 (active) | OPEN · ACTIVE; WS-S preserved→F:18; WS-G closure verification awaiting disposition | MVP consumes realised SDK facade, governance execution, typed refusal; cannot silently extend (R-17-4 serial commissioning) | MVP-ENABLER (host) | New WS commission if MVP rides F:17; else new tranche act |
| ECOS-F:18 (Trust Fabric) | NOT OPENED — WS-S routed here | External credential use is fail-closed (RejectAll/DenyAll) until this opens or an MVP-scoped re-scope is granted | **MVP-CRITICAL** (if real GitHub/Jira credentials wanted) | Opening act, or MVP-scoped trust re-scope |
| ECOS-G (Knowledge & Content Providers) | NOT OPENED; ratified realignment; preconditions P-1 discharged, P-2 (BC-5 disposition) outstanding | Owns external context acquisition (Confluence/Git/RAG/retrieval) | **MVP-CRITICAL** (for real acquisition; fixture mode covers Option A/B) | BC-5 disposition + ECOS-G opening act |
| ECOS-H (Data & Flow) | NOT OPENED | Transport/transformation of acquired context | MVP-HIGH | Opening act (may defer) |
| ECOS-I (Identity & Trust) | NOT OPENED; **consume/extend only** | Federated identity for external systems | MVP-ENABLER | Opening act post-F:18 |
| ECOS-J (Plugin Formalisation) | NOT OPENED | Plugin contract freeze, tool-vocabulary resolution, RC surface stabilisation — resolves the closed-tool-vocabulary and version-carrier questions properly | MVP-HIGH | Opening act |
| GOV lineage | Closed; register `.fugue/future/gov/` (GC-01..07 + E:9 backlog) | Visible admission/refusal already realised (FF-4, WS-E-6); GC-05 admissibility predicates + GC-01 trust evaluation strengthen tool admission | MVP-HIGH (GC-01/GC-05), rest MVP-ENABLER/OPTIONAL | No reopening needed to consume realised governance |
| DX lineage | Closed; register `.fugue/future/dx/` | Browser surface NOT DX-owned; only ABYSS/CHAOS/STRESS concerns | MVP-OPTIONAL / POST-MVP | None |
| RC lineage | Closed; register `.fugue/future/rc/`; **Lattice 1.0 RC assessment executed in F:14 — PASS WITH CONDITIONS** | MVP readiness ≠ RC readiness; RC-E15-1 (silent provider degradation) is an MVP-HIGH correctness concern | RC-E15-1 MVP-HIGH; programme RC-INDEPENDENT | None; consume conditions if release claims made |
| FCQR | OPEN · ACTIVE · AUTHORITATIVE (31 items; XM8 re-frozen) | DA-FC-03 Distributed Runtime + DA-FC-04 MeshPropagation are the recorded vehicle for MVP parallelism; DA-FC-09..12 authority-call governance debt feeds the visible-governance surface | DA-FC-03/04 MVP-HIGH; DA-FC-09..12 MVP-HIGH; DA-FC-14 AUTHORITY-RESERVED | Commissioning act for SI-1 |

### ED-01..ED-34 compact classification
(Register: `.fugue/future/future-concern-register.md`)

| MVP-CRITICAL | MVP-HIGH | MVP-ENABLER | MVP-OPTIONAL | POST-MVP | RC-INDEPENDENT | OUT-OF-SCOPE | AUTHORITY-RESERVED |
|---|---|---|---|---|---|---|---|
| — | ED-02, ED-03, ED-11, ED-13, ED-14, ED-15 | ED-04, ED-09, ED-10, ED-12, ED-22, ED-23, ED-30 (retired, doctrine consumable) | ED-08, ED-31, ED-32, ED-34 | ED-20, ED-21 | ED-05, ED-06, ED-07, ED-16, ED-17, ED-18, ED-19, ED-24 | ED-01, ED-29, ED-33 | ED-25, ED-26, ED-27, ED-28 (all HOLD/UNESTABLISHED) |

**Concern-satisfaction bundles (one activity → many concerns):** governed provider/tool
invocation surface (ED-02/14 + GC-01/05 + RC-E15-1 + ECOS-J prep); visible
admission/refusal stewardship (ED-03/11/13 + DA-FC-09..12 + GC-04); parallel fan-out
under a DA-FC-03/SI-1 commission (ED-15 evidence, cluster-machinery reuse); ECOS-G first
provider onboarding (ED-30 consumption + acquisition). **Bundling risk:** AG-4/browser
surface is the highest-risk bundle and is NOT required (demo rides delivered surfaces);
chaos/stress web-layer records must not be conflated with the governed-origin surface.

### ECOS-F:17 constraints that gate MVP work
R-17-4 serial commissioning; R-17-6 no-silent-disappearance (CF-LRV2-1..3, CF-WSG-1..5,
CF-WSS-1..2→F:18, DP-1..6 must be dispositioned by any first MVP charter); R-17-3 lrv
protection (RP-1..5, LC-1..9, AT-1..5); **13 standing pauses UNLIFTED** including
ADR-RX-01 implementation pause and the **post-closure cluster-execution authority gate**
(P-S1/P-S2 expired with Batch P) — the multi-persona/parallel MVP core sits behind an
explicit authority grant; **AG-4** blocks P5-R network service realisation (demo does not
need it); pre-WS-S fail-closed trust posture blocks credential-bearing access;
C1–C11 inherited constraints (O-R10 arbitration, XM8 freeze, deterministic-path
byte-identity).

---

## D8 — Consolidated Gap and Dependency Register

| # | Gap | Type | Blocks | Owner hypothesis | Effort |
|---|---|---|---|---|---|
| G-1 | Chord→runtime seam: personas/clusters/cognition/parallel/aggregation dropped at `scena/ast.py:217–371`; no runtime stage types to receive them; unanchored stages silent no-ops | Hard (technical) | DS-14, DS-01 via Chord, Stage A integrity | Chorais Cognitive Orchestration MVP | Largest single item |
| G-2 | Tool invocations execute without authored args/provider; `provider_id` forced "default" | Hard (technical) | DS-06/07 as declared | Same | Medium |
| G-3 | Genuine concurrent execution absent; shared-mutable context unsafe under threads | Hard (technical) | DS-05 | Same (bounded fan-out) | Small–medium |
| G-4 | Cognition carriage loss (`cognition={}`) on host/assembly routes | Hard (technical) | DS-04 materiality | Same | Small |
| G-5 | Strategy-differentiated aggregation semantics (weights only today) | Soft (technical) | DS-04 depth | Same | Medium |
| G-6 | Governance outcome presentation vocabulary collapsed at runtime surfaces | Integration | DS-08 visibility | DX/demo + Chorais runtime | Small |
| G-7 | Closed tool vocabulary; version-carrier fail-closed; production PluginRegistrySink unwired; no manifest loader | Authority + ECOS-J | DS-06/07 via manifest | ECOS-J + Authority ruling | Ruling first |
| G-8 | No external provider adapter (GitHub/Jira); no credential boundary | Hard + Authority (F:18 fail-closed posture) | Stage B real acquisition | ECOS-G + ECOS-F:18 | Medium |
| G-9 | Classification provider ABSENT (source→observations/assertion candidates) | Hard (technical) | DS-09 | Chorais MVP (deterministic) | Medium |
| G-10 | Chorais↔Lattice consumption ABSENT both directions | Integration | DS-10/11/12 | ECOS-F:17/F:18 surfaces exist; adapter needed | Small (CLI adapter) – medium |
| G-11 | Cross-execution engram reuse ABSENT (both sides) | Integration + demonstration | DS-12 | Adapter + rehearsal script | Small |
| G-12 | No demo route subscribing to `executions` live channel | Integration/demonstration | DS-13 | Presence (1 route) | ~1–2 days |
| G-13 | Stdlib persona-resolution regression (~23 red tests) | Corrective (pre-existing) | Test hygiene, not MVP-blocking | Chorais maintenance | Small, diagnose first |
| G-14 | Assembly Engine stack stale-flagged, unreachable from Chord | Design decision | Informs G-1 approach | Authority/architecture | Decision |

**Dependency typing:** G-1–G-5 hard technical; G-6/G-10/G-11/G-12 integration;
G-7/G-8 authority + ECOS-J/G/F:18; DS-13 has no hard dependencies (existing APIs);
ECOS-G opening has authority precondition P-2 (BC-5 disposition). Lattice work for the
MVP: **none required** (consume certified surfaces).

**Critical path (Option B):** G-1 seam wiring → G-2/G-3/G-4 (parallel + carriage + args)
→ one entry-point provider adapter + tool-id ruling → governance presentation (G-6) →
demo route (G-12) → end-to-end rehearsal (DS-14). G-8 credentials and G-10/G-11 Lattice
beats branch off the critical path and are only needed for Option C depth.

**Duplication risk flagged:** do NOT rebuild cluster/persona machinery (exists); do NOT
open a parallel plugin mechanism (forbidden); do NOT open Lattice service tier for the
demo (AG-4; unnecessary).

---

## D9 — MVP Delivery Options

**Option A — Minimum Credible MVP.**
Capabilities: one Chord composition that actually drives 2–3 personas through the
existing consensus/aggregation machinery; meaningful cluster behaviour (weights +
consensus record + attributable per-actor outputs); governed execution with visible
admission AND refusal (evidence-level presentation); ≥1 real capability invocation
(entry-point provider — local-file or mock GitHub fixture adapter); browser-visible
results (Presence demo route + replay fallback).
Exclusions: concurrency, MCP wire, external credentials, Lattice, classification.
Required implementation: G-1 (narrowed: wire persona/cluster execution through the seam
or extend assembly lowering to persona nodes), G-4, G-6, G-12, one provider adapter,
authorisation to execute personas/clusters from Chord (standing-pause grant).
Programme dependencies: ECOS-F:17 commissioning act; cluster-execution authority grant.
Future Concerns consumed: ED-02/03/11/13/14, DA-FC-09..12 (partially), RC-E15-1 pattern.
Risks: seam work may reveal the Engine-stack staleness decision (G-14) must be made
first. Complexity: **medium**. Acceptance: DS-01, DS-02, DS-03 (partial), DS-06 (in-
process), DS-08, DS-13, DS-14 (reduced). Demonstration value: shows declarative
composition + multi-actor cognition + governance, but **not** the distinctive collective
differentiation or concurrency claims. Architectural implications: minimal, conformant.

**Option B — Integrated Agentic MVP (RECOMMENDED).**
Adds: bounded parallel fan-out (genuine concurrency, stable join, unchanged selection
semantics); plugin-canonical provider/tool invocation through entry points + governance
gates; one genuine external integration via narrow adapter (GitHub API through an
entry-point ProviderBackend with a narrowly-scoped read capability, or Confluence/Git per
ECOS-G scope — credential posture per F:18 or explicit MVP re-scope); multiple cluster
strategies with strategy-visible metadata (DS-04 materiality); structured governance
evidence (unified outcome vocabulary, refusal evidence surface); fixture-backed mode.
Exclusions: MCP wire protocol, Lattice integration, external classification/assertion
admission, engram reuse.
Required implementation: A + G-2, G-3, G-5, G-7 rulings (version carrier, tool-id
extension), G-8 (one adapter), strategy metadata. Programme dependencies: as A + ECOS-J
rulings or F:17-scoped ruling acts + ECOS-G opening (or MVP-scoped provider commission).
Complexity: **medium-high**. Acceptance: DS-01..DS-08, DS-13, DS-14. Demonstration value:
substantiates the agentic proposition — declarative, multi-actor, concurrent, externally
grounded, governed, attributable. Architectural implications: none beyond conformant
realisation; several recorded Future Concerns discharged through one coherent activity.

**Option C — Full Destination Scenario.**
Adds: external classification provider (deterministic first); assertion-candidate
construction; Lattice knowledge admission through the certified CLI/SDK pathway;
perspective-conditioned understanding; engram production + cross-execution reuse;
comprehensive execution inspection (trace correlation UI).
Exclusions: wire APIs (AG-4), distributed execution, credential-heavy connectors beyond
one. Complexity: **high**. Acceptance: DS-01..DS-14 complete. Demonstration value: full
destination scenario including the knowledge/understanding loop — the most distinctive
claims. Architectural implications: new Chorais→Lattice seam (CLI-adapter sanctioned);
classification capability is genuinely new.

**Recommendation: Option B**, with Option C's Lattice beats (DS-10..DS-12) executed as a
fast-follow **once the seam work lands**, because the Lattice side needs zero
implementation and the adapter is small — the marginal cost of Stage F after Option B is
low, and the knowledge/understanding loop is where Chorais's proposition is most
distinctive. **Minimum viable implementation ≠ minimum credible demonstration:** Option A
alone cannot substantiate "collective cognitive behaviour coordinated under governance"
— the differentiation (DS-04) and concurrency (DS-05) claims are the ones a technical
audience will test.

---

## D10 — Recommended Implementation Sequence

Phase 0 — Authority acts (parallel, no code): cluster-execution authority grant +
standing-pause disposition; version-carrier ruling; tool-id extension ruling; BC-5
disposition; F:18 trust posture or MVP-scoped re-scope; decide G-14 (bootstrap-path
wiring vs assembly-lowering extension) with architecture input. Exit: rulings recorded.

Phase 1 — Composition execution core (critical path):
1. Chord seam: personas/clusters/cognition/aggregation/parallel carried through
   `ScenaAST.from_effective_ir` into runtime-executable forms; loud diagnostics for
   unexecuted constructs (no silent no-ops); golden tests extended to cover qualifier
   execution. Exit: a Chord composition drives N personas end-to-end with per-actor
   attribution (DS-01/02 via Chord).
2. Tool-call fidelity: authored args reach invocations; provider selection honoured.
   Exit: DS-06 as declared.
3. Cognition carriage fix (G-4) + strategy-visible aggregation metadata (G-5).
   Exit: DS-03/DS-04 with materiality evidence.

Phase 2 — Concurrency + governance presentation (parallel with Phase 1 items 2–3):
4. Bounded parallel fan-out with deep-copied context, deterministic join (G-3).
   Exit: DS-05 with determinism/replay evidence.
5. Governance outcome vocabulary at runtime surfaces + refusal-evidence projection (G-6).
   Exit: DS-08 browser-visible.

Phase 3 — Integration (parallel):
6. One external provider adapter via entry points (governed, provenance-stamped);
   fixture-backed execution mode; loud-resolution posture (RC-E15-1 pattern). Exit: DS-06
   through the canonical pathway.
7. Presence demo route (G-12) — can start any time after Phase 1 item 1; zero backend
   changes. Exit: DS-13.

Phase 4 — Stage F fast-follow (post-Option B, low marginal cost):
8. Lattice CLI adapter (`LATTICE_ENABLED=false` default), classification provider
   (deterministic), assertion candidate → admission → understanding → engram → reuse
   rehearsal across two executions. Exit: DS-09..DS-12.

Exit criteria per phase are the DS scenarios; regression estates (WS-E 25/29/27/45/34/35
passing suites) must remain green unmodified; the 23-test stdlib-resolution red (G-13)
should be diagnosed and dispositioned before Phase 1 closes.

Parallel opportunities: Phase 2 ∥ Phase 1.2–1.3; Phase 3.6 ∥ 3.7; Phase 0 acts ∥
everything. What must NOT run in parallel: any Lattice behavioural change with the lrv
protection (RP/LC/AT classes); any new plugin mechanism; demo surface work that touches
accepted WS-G artefacts (additive route only).

---

## D11 — Proposed Implementation Commissions (none authorised by this document)

| Proposed commission | Scope | Owner programme | Exit evidence |
|---|---|---|---|
| C-1 Chord Composition Execution Enablement | Seam wiring (G-1/G-2), diagnostics, golden-test extension | Chorais Cognitive Orchestration MVP (new workstream under ECOS-F, per R-17-4, or successor tranche) | DS-01/02/06 via Chord; DS-14 (reduced) |
| C-2 Cluster Concurrency & Strategy Materiality | Bounded fan-out (G-3), cognition carriage (G-4), strategy metadata (G-5) | Same | DS-03/04/05 |
| C-3 Governed Provider & Tool Invocation | Entry-point adapter (G-8 narrow), loud-resolution, outcome vocabulary (G-6) | ECOS-G first work (post BC-5) or MVP-scoped commission | DS-06/07/08 |
| C-4 Demonstration Surface | Presence `demo/execution/` route + replay fallback | DX/demo under WS-G consumption posture | DS-13 |
| C-5 Lattice Knowledge Loop (fast-follow) | CLI adapter, classification provider, admission→understanding→engram→reuse rehearsal | ECOS-F surfaces + MVP integration | DS-09..DS-12 |
| A-1..A-6 Authority acts | Cluster-execution grant + pause dispositions; version carrier; tool vocabulary; BC-5; F:18 posture; G-14 architecture decision | ECOS Authority | Recorded rulings |
| M-1 Maintenance disposition | Stdlib persona-resolution regression diagnosis (G-13); DA-FC-14 `_error_payload` disposition | Chorais maintenance / FCQR | Disposition records |

---

## D12 — Executive Decision Briefing

**What works today?** LLM persona execution with full lifecycle and attribution; genuine
N-persona consensus with dissent/veto and one attributable collective result; a complete,
tested governance refusal pathway (refuse-before-execute, attributable, evidence
retained, permitted execution continues); plugin substrate (identity, manifests,
admission atomics, capability matching/selection/resolution, provenance, replay) proven
end-to-end by ECOS-HELLO; real LLM providers (Ollama/OpenAI/vLLM/LMStudio + deterministic
mock); Lattice's entire knowledge/understanding/engram estate realised in-process with
exemplary boundary discipline; a delivered web stack (Sutarti API + Presence) that
already renders the core MVP loop and needs zero new endpoints; observability and
deterministic replay.

**What is almost ready?** The browser demo (one additive route); cluster strategy
materiality (needs metadata carriage, not new mechanics); bounded concurrency (needs one
scheduling change plus a context-isolation fix); plugin-canonical provider participation
(needs an adapter and two rulings); governance visibility (needs a presentation
projection, not new governance).

**What is genuinely missing?** Chord→runtime semantic fidelity for personas/clusters/
parallel/aggregation (the single load-bearing gap — the system does not execute what
Chord declares); authored tool-call arguments/provider selection; genuine concurrent
execution; classification providers; any Chorais↔Lattice consumption; credentials and
external connectors.

**Which existing programmes contain the most useful work?** ECOS-F:15/16/17 (Lattice
behaviour layers, SDK facade, governance decision execution, typed refusal, WS-G
operator/developer surfaces) — consumable now; ECOS-G (acquisition channel — owns
Stage B); ECOS-J (owns the tool-vocabulary/version-carrier resolutions); ECOS-F:18
(owns any credential-bearing trust posture); GOV register GC-01/GC-05 (strengthen tool
admission); FCQR DA-FC-03/04 (the recorded vehicle for parallelism/distributed work).

**Which Future Concerns should be accelerated?** DA-FC-03 + DA-FC-04 (as the SI-1
parallelism vehicle — one commission discharges both); ED-02/03/11/13/14 (satisfied as
by-products of C-1/C-3); GC-01/GC-05 + RC-E15-1 (by C-3); DA-FC-09..12 (by the governance
presentation surface). Deferred: ED-20/21, ED-31/32, DX chaos/stress, ECOS-H flow work,
most GOV automation.

**What is the critical path?** Authority acts (cluster-execution grant, version carrier,
tool vocabulary, BC-5, trust posture) → Chord seam wiring → tool-call fidelity +
cognition carriage + parallel fan-out → one governed provider adapter → governance
presentation → demo route → rehearsal. Lattice beats are a low-cost fast-follow off the
critical path.

**Recommended MVP scope:** Option B (Integrated Agentic MVP) with Option C's Lattice
loop as fast-follow.

**What should be deferred?** MCP wire transport and credentials; Jira; ECOS-H; ECOS-I
beyond consumption; classification beyond one deterministic provider; distributed
execution; behaviour-mode action execution, signal wiring, named hooks (record-only
today, each carries its own governance discipline); chaos/stress recovery.

**What must be decided before implementation?** (1) cluster-execution authority grant +
standing-pause dispositions; (2) entry-point version-carrier ruling; (3) tool-vocabulary
extension or capability-mapping ruling; (4) BC-5 disposition (gates ECOS-G); (5) F:18
trust posture vs MVP-scoped fail-closed re-scope; (6) seam architecture decision (G-14:
bootstrap wiring vs assembly-lowering extension); (7) whether the MVP rides an ECOS-F:17
workstream commission or a successor tranche; (8) DA-FC-14 disposition before CLI-path
demo work.

**How close are we to a convincing demonstration?** All the ingredients exist; the dish
has not been assembled. The dominant risk is the Chord seam: if the Engine stack is too
stale to carry the MVP, Phase 0's G-14 decision becomes a re-architecture gate. With
rulings in place, Option B is a bounded multi-week effort concentrated in one subsystem;
the demo surface itself is ~1–2 days.

---

## Final Readiness Determination

# MVP DESTINATION READINESS DETERMINATION: **PARTIALLY READY**

*(Significant but identifiable implementation work remains. NOT NEAR-READY because the
central composition-execution seam requires new runtime wiring, not correction;
NOT NOT-READY because every required capability class exists somewhere in the ecosystem
with direct evidence.)*

**A. Current capability** — multi-persona consensus, governance refusal (negative path
tested), plugin substrate, LLM providers, Lattice estate, delivered web stack, replay/
determinism. Demonstrable immediately: persona/cluster cognition and governed refusal via
the operator route (Sutarti/Presence) — but not as a Chord composition.

**B. Technical gap** — G-1..G-9, G-12 above; dominated by the Chord seam and bounded
concurrency.

**C. Programme gap** — ECOS-G opening (post BC-5), ECOS-J rulings, ECOS-F:18 trust
posture, FCQR SI-1 commissioning; F:17 commissioning vehicle for MVP work under R-17-4/
R-17-6.

**D. Authority gap** — the eight decisions listed in D12 (cluster-execution grant,
version carrier, tool vocabulary, BC-5, trust posture, G-14, commissioning vehicle,
DA-FC-14).

**E. Delivery recommendation** — Option B per D9/D10; Option C's Lattice loop as
fast-follow.

**F. Greatest risk** — the G-14 architecture decision: if the stale-flagged Engine stack
cannot be the target, the seam work becomes a runtime re-architecture and the timeline
doubles. Secondary risk: the 13 unlifted standing pauses and R-17-6 condition handling
slowing commissioning.

**G. Highest-value next action** — the cluster-execution authority grant + G-14 seam
architecture decision, taken together in one Authority sitting: everything else on the
critical path is blocked or shaped by them.

---

## Contradictions Record (per Governance Core §5)

| Conflict | Sources | Resolution status |
|---|---|---|
| `active-tranche.md` displays "WS-G ACTIVE, WS-S ACTIVE" vs ratified 2026-12-11 acts routing WS-S to ECOS-F:18 | `.fugue/state/ecos/active-tranche.md` vs AUTHORITY-ECOS-F-17-TRANCHE-BOUNDARY-DISPOSITION-01 / PRESERVATION-AND-TRANSITION-01 | Unresolved (state-vs-act divergence). Ratified acts win on precedence; recommend a registry/state refresh under R-4. No MVP impact — the fail-closed trust posture is assumed in this assessment. |
| Registry/tranche-map header "ECOS-G…I NOT OPENED" predates the 2026-12-11 re-lettering | `.fugue/state/ecos/tranche-map.md` header vs REALIGNMENT-01 | Unresolved (stale labelling only); opening status is accurate; scopes corrected in §0. Recommend refresh. |
| Commission premise (ECOS-H=identity/trust; ECOS-J pre-existing) vs ratified realignment | Commission §6 vs REALIGNMENT-01/CLARIFICATION-01 | Resolved by this assessment (§0); recorded for the Authority. |
| WS-1 "personas never execute" vs WS-2 "multi-persona execution REALISED" | WS-1 vs WS-2 evidence | Reconciled: two disconnected execution stacks (see §0). Not a contradiction; the disconnection is the finding. |
| FCQR-CURRENT-STATE (2026-11-25) vs F:17 preservation events (2026-12-11) | `.fugue/future/fcqr/FCQR-CURRENT-STATE.md` vs preservation acts | Unresolved (staleness); underlying records win; no MVP impact. |

## Acceptance Criteria trace (AC-01..AC-24)

AC-01 D1 ✓ · AC-02 D1 master table ✓ · AC-03 D3 revalidation table ✓ · AC-04 D2 trace ✓ ·
AC-05 D3 ✓ · AC-06 D3 determination 2 ✓ · AC-07 D3 (explicit sequential-vs-concurrent
answer) ✓ · AC-08 D4 boundary distinctions ✓ · AC-09 D4 corpus consumed ✓ · AC-10 D5
negative-path ✓ · AC-11 D5 four-level service-boundary assessment ✓ · AC-12 D6 ✓ ·
AC-13 D7 tranches ✓ · AC-14 D7 GOV/DX/RC ✓ · AC-15 D7 ED/FCQR tables ✓ · AC-16 D7/D11
ownership preserved, no changes made ✓ · AC-17 D8 dependency typing ✓ · AC-18 D8 critical
path ✓ · AC-19 D9 ✓ · AC-20 D9/D10 exit criteria ✓ · AC-21 D11 boundaries + exit
evidence ✓ · AC-22 confidence scores + caveats throughout ✓ · AC-23 no implementation
changes (verified: only this assessment package written to Working State) ✓ · AC-24 D12
readiness determination distinguishes the three feasibilities ✓.

**Overall confidence: 85/100.** Deductions: WS-2 residual on the 33 red tests' root cause
(reported, not diagnosed); WS-9 static-inspection-only on refusal-render semantics;
WS-10 residual on standing-pause name itemisation and FCQR item-level reads; WS-1
residual on Engine-stack live behaviour (test-only route). All deductions are itemised in
the respective workstream findings and none alters the determination.

*End of assessment package.*
