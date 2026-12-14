# Chorais Programme Estate — State of Play & Implementation-vs-Design Report

> Date: 2026-12-11 · Estate HEAD: `61975fda` (`main`; preservation baseline `d20827f4`, tag `ecos-f17-foundation-preservation-baseline`) · Lattice HEAD: `9528d12` (`main`, same tag, Go estate; 243 + 809 files preserved across the two estates)
> Scope: ECOS · DX · FCQR · GOV · RC programme work under Chorais, split into the three estate concerns **Chorais (runtime)**, **Chord (language)**, **Lattice (Go reference estate)**.
> Method: read-only survey of `.fugue/` governance records, `docs/`, code, and test estates, plus a targeted core-suite test run. Every claim cites a path; unverified items are marked UNVERIFIED.

---

## 1. Executive Summary

| Dimension | Position |
|---|---|
| Programmes in flight | Exactly one: **ECOS at ECOS-F:17** (Applications, Runtime Surfaces & Trust Foundations). WS-G **complete of record (2026-12-11)**: Registry Resolve REALISED (RegistryHub Phase-1 COMPLETE), Tension runtime implemented and accepted (TI-D1..D7), CF-PFR-2 closed — Discovery Influence NOT ESTABLISHED. Remaining F:17 backlog (TRANCHE-BOUNDARY-DISPOSITION-01): **P3 Operator Surface Completion · P4 Iceberg Preservation Package · Understanding Tension Derivation Surface · DP-1..DP-6**. **WS-S routed to ECOS-F:18** (ECOS-F ownership retained; preserved, not cancelled). **Realignment ratified (AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01, 2026-12-11)** and **F:17 preservation baseline executed on both estates** (tags `ecos-f17-foundation-preservation-baseline`; SHAs recorded in PRESERVATION-AND-TRANSITION-01 §Preservation Execution Record). Realigned frame remainder — **ECOS-G (Knowledge & Content Providers), ECOS-H (Data & Flow), ECOS-I (Cross-System Trust Expansion), ECOS-J (Plugin Formalisation)** — all NOT OPENED (§3.3, §3.4). |
| Programmes dormant | **ADR-GOV** (dormant since 2026-11-03; T1–T4 closed; ADR-GOV-0106 at REQUIRE ADDITIONAL EVIDENCE). |
| Standing registers | **FCQR** — active, authoritative, 29/31 items OPEN, four successor initiatives defined but uncommissioned. **Future Concern Register** — 34 ED records, all consumption-scoped, none scheduled as work. |
| RC programme | **Does not exist yet.** `RC-T*` is a recorded consumption theme, not a created tranche (`rc/future-concerns.md`). All RC-primary concerns (ED-05..ED-10, ED-16..ED-19, ED-24) are in a *Supported-scoped / Unsupported-as-claim* posture. |
| Code health | Core test slice green: **9,147 passed / 12 skipped** (`tests/unit`, `tests/chord`, `tests/replay_golden`, ~3 min). Lattice implementation register: **45/58 concepts Implemented, 6 Partial, 7 NotStarted**. SDK facade realised as code (7 impl files + 7 test files, `lattice/sdk/`). |
| Release posture | Beta in its own environment only. **CI retired**, **no LICENSE file**, **version incoherence** (pyproject `0.1.0` vs README "v0.14.x"), no release tags, no publication path. See §7. |
| Estate hygiene | **F:17 preservation executed**: all accepted F:17 authority records and Lattice realisation committed under the preservation baseline tag on both estates; INDEX 411–450 gap reconciled of record (refresh-453). Remaining hygiene: root litter (~47 junk files), scratch scripts, PNGs, `design-concerns/`, `.fugue/work/tranche-candidates/` — all excluded-of-record from the baseline, not resolved. |

**Honest headline:** the *engineering core* is RC-grade in its own environment; the *programme artefacts* that would let an outsider verify, trust, and consume it (CI, license, versioning, WS-S trust fabric, RC conformance evidence) are the actual remaining distance to release candidacy.

---

## 2. Programme Registry (all tracked programmes)

Source: `.fugue/programmes/INDEX.md` (L52–221). 10 programmes tracked.

| Programme | State | One-line purpose |
|---|---|---|
| **ECOS** | OPEN · ACTIVE-TRANCHE (F:17, opened 2026-12-10) | Ecosystem expansion: understanding lattice → applications, runtime surfaces, trust foundations |
| **ADR-GOV** | OPEN · DORMANT (2026-11-03) | Programme-governance evaluation; T1–T4 closed |
| REGISTRY-ARCHITECTURE | CLOSED · RETIRED (2026-11-26) | Registry architecture |
| DEMO-ALIGNMENT | CLOSED · RETIRED (2026-11-25) | Alpha demonstration readiness (ACHIEVED — ALPHA READINESS = READY) |
| ALPHA-DEMO | CLOSED · RETIRED (2026-11-25) | Historical Alpha demo record |
| HITL-3 | CLOSED · RETIRED (2026-10-14) | Human-in-the-loop; successor = ECOS |
| FM-M5 / FM-M6 | CLOSED · COMPLETE/SUCCESSFUL | Milestone programmes |
| ADR-SKILLS | CLOSED · COMPLETE (2026-11-04) | 8/8 ADR skills operational |
| Strategic Review | Historical evidence only | Not an operating programme |

Adjacent non-programme working domains: `fm-29-validation` (FM-29 is an **unapproved methodology finding** — PROPOSED, Approved: NO), retired-in-place state dirs (`ALPHA-DEMO`, `DEMO-ALIGNMENT`, `adr-skills`, `fm-m5`, `fm-m6`, `REGISTRY-ARCHITECTURE`).

> ⚠ Discrepancy of record: `REGISTRY-ARCHITECTURE` is **FORMALLY CLOSED** (AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01, 2026-11-26), despite some interim material describing it as READY. The closure record governs.

---

## 3. ECOS — Ecosystem Expansion Programme

### 3.1 Tranche map (all CLOSED except F:17)

| Tranche | Status | Delivered |
|---|---|---|
| ECOS-A/B/C/D | CLOSED | Stage & action semantics · lowering pipeline · registry unification · plugin formalisation |
| ECOS-CORE | CLOSED | Plugin foundation implementation; ADR-0101..0106 operational |
| ECOS-E | CLOSED | Provider expansion — cognition & memory |
| ECOS-F:1 | CLOSED | F-series opening |
| ECOS-F:2 | CLOSED | Persistence portability & provider validation |
| ECOS-F:3 | CLOSED | Register completion & knowledge model derivation |
| ECOS-F:4 | CLOSED | Domain model realisation |
| ECOS-F:5 | CLOSED | Behaviour & invariants |
| ECOS-F:6 | CLOSED | Discovery & query |
| ECOS-F:7 | CLOSED (2026-11-22) | Knowledge execution & determinations (ECOS then dormant) |
| ECOS-F:POST-7-RESTART | CLOSED (2026-11-27) | Reconciliation-only restart tranche |
| ECOS-F:8 | CLOSED | Understanding services |
| ECOS-F:9 | CLOSED | Re-evaluation and lifecycle services |
| ECOS-F:10 | CLOSED | Platform surfaces |
| ECOS-F:11 | CLOSED | Advanced repository capabilities |
| ECOS-F:12 | CLOSED | Topology & knowledge-system architecture (recharacterised: Foundational Completion Review Domain) |
| ECOS-F:13 | CLOSED | Integration, hardening & certification — **CERTIFIED** (ratified 2026-12-05) |
| ECOS-F:14 | CLOSED | Lattice 1.0 implementation realisation (WS-14-A/B; RC assessment) |
| ECOS-F:15 | CLOSED | Understanding realisation (WS-A..WS-E + LRV) |
| ECOS-F:16 | CLOSED (2026-12-10) | Operationalisation/validation — WS-F + LRV2; preservation tag on both estates |
| **ECOS-F:17** | **ACTIVE** | Applications, runtime surfaces & trust foundations — see §3.2 |
| ECOS-G | NOT OPENED | *Knowledge & Content Providers* (ratified re-lettering; originally *Data & Flow*): RAG, Confluence, Git providers against ECOS-D contracts, provider governance, content acquisition — realises in [C] Chorais; BC-5 reserve moves to ECOS-H (see §3.3, §3.4) |
| ECOS-H | NOT OPENED | *Data & Flow* (ratified re-lettering; originally *Identity & Trust*): transport, transformation, flow governance, **BC-5 resolution** — realises in [C] Chorais (see §3.3, §3.4) |
| ECOS-I | NOT OPENED | *Cross-System Trust Expansion* (ratified re-lettering; originally *Identity & Trust provider domain*, then *plugin formalisation second pass*): consumes and extends the completed ECOS-F trust outputs — see §3.3, §3.4 |
| ECOS-J | NOT OPENED | *Plugin Formalisation* — second-pass plugin formalisation; **freezes the RC plugin surface**; depends on ECOS-F completion + ECOS-G/H closure (see §3.3, §3.4) |

> **Frame note:** the original ECOS map (`.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md` §4) defined ECOS-E→H as four domain-affinity provider tranches — E = Cognition & Memory, **F = Knowledge & Content** (knowledge repositories: file, RAG, Confluence, Git; Abyss large-file storage), G = Data & Flow, H = Identity & Trust — with ECOS-I as the second-pass formalisation that re-pins the plugin architecture as the **frozen RC surface**. In execution, ECOS-F was expanded into the F:1..F:17 mega-tranche series, consuming far more than the Knowledge & Content provider scope. The unexecuted remainder of the original frame (the *Content portion of ECOS-F*, plus ECOS-G/H/I) remains open roadmap work — see §3.3.

### 3.2 ECOS-F:17 remaining work (the only live ECOS work)

**WS-G — Applications & Runtime Surfaces (T17-W1): complete of record (2026-12-11).**

| Item | Status |
|---|---|
| WS-G-COMMISSION-01 (definition package WSG-D1..D7) | ✅ Complete — ACCEPTED + disposition |
| WS-G-CANONICAL-01 | ✅ Complete — ACCEPTED |
| SDK-SEAM-01 (SDK-D1..D6 + M1; AC-SDK-1..6 SATISFIED) | ✅ Complete — ACCEPTED |
| SDK-REALISATION-01 (SDK-R1..R6; facade realised in `lattice/sdk/`) | ✅ Complete — ACCEPTED (P1..P5 READY, 41/41 SDK tests at disposition time) |
| SERVICE-REALISATION-01/-02 — RegistryHub Phase 1 | ✅ Complete — ACCEPTED (+addenda) |
| SERVICE-DESIGN/IMPLEMENTATION-03/04/05 — Synthesis & Synaptic | ✅ Complete — ACCEPTED (SYN-I05-D10: AC-1..AC-11 PASS; "RELATIONSHIP STEWARDSHIP REALISED") |
| ADR-0160 Tension Primitive | ✅ Ratified; TENSION-DEFINITION-01 accepted |
| TENSION-IMPLEMENTATION-DESIGN-01 (TDI-D1..D10) | ✅ Design complete — ACCEPTED · CLOSED ("TENSION RUNTIME DESIGN REALISED IN DESIGN; IMPLEMENTATION READY — YES") |
| Tension runtime implementation (`lattice/internal/tension`) | ✅ Complete — EXECUTED · ACCEPTED (TI-D1..D7 under TENSION-IMPLEMENTATION-01-DISPOSITION-01); release gate TI-R11 (Advisory Integrity) discharged. Realisation **committed and preserved** under `ecos-f17-foundation-preservation-baseline` (Lattice SHA `9528d125…`) |
| CF-PFR-2 (Pathfinder Discovery Influence) | ✅ Complete — CLOSED: **Discovery Influence NOT ESTABLISHED — retained on executed evidence** (PFR2-D4..D8; CF-PFR-2-DISPOSITION-01, 2026-12-11) |
| Registry Resolve (RegistryHub Phase-1 completion) | ✅ Complete — REALISED · ACCEPTED (RR-D1..D7; all release gates RR-G1..G8 PASS; "Resolution ≠ Discovery" demonstrated per RR-6/RR-D4); RegistryHub Phase-1 **COMPLETE** |
| Remaining F:17 backlog (TRANCHE-BOUNDARY-DISPOSITION-01) | P3 Operator Surface Completion · P4 Iceberg Preservation Package · Understanding Tension Derivation Surface · DP-1..DP-6 — the only active F:17 execution scope |
| **SDK release recommendation** | 🔶 Scheduled — pending Authority decision point (vs WS-S commencement) |
| P4 preservation / P5 service posture | ⏸ Deferred — gated behind WS-S via AG-4 |
| CF-LRV2-1..3 | ⏸ Deferred — future LRV2 scope, not F:17 work |

**WS-S — Security & Trust: ROUTED TO ECOS-F:18.** Per the accepted **AUTHORITY-ECOS-F-17-TRANCHE-BOUNDARY-DISPOSITION-01** (2026-12-11), the §42 posture ("READY · NOT YET COMMENCED") is refined to **ROUTED TO TRANCHE 18 — ECOS-F ownership retained; preserved, not cancelled, not deferred indefinitely**. WS-S is not F:17 execution backlog and is **not transferred to ECOS-I** (CLARIFICATION-01; PRESERVATION-AND-TRANSITION-01). Full scope: Trust Fabric, Identity, Authentication, Authorisation, RBAC, Secrets, Keys, Encryption, Federated Trust, Governance Stewardship, Governance Tension. P5 Service Interfaces remain AG-4-blocked and outside executable F:17 scope.

> **Update of record (2026-12-11, post-survey):** the programme record moved materially the day this report was produced — Registry Resolve, Tension implementation, and CF-PFR-2 were all executed and accepted; TRANCHE-BOUNDARY-DISPOSITION-01 fixed the F:17 backlog and routed WS-S to F:18; three authority instruments were filed and subsequently **RATIFIED** (REALIGNMENT-01, CLARIFICATION-01, PRESERVATION-AND-TRANSITION-01, under AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01 — §3.4); and the F:17 preservation baseline was executed on both estates. The earlier "lattice-focused WS-S / ECOS-I alignment" direction is superseded by the ratified instruments: **WS-S completes in ECOS-F (as F:18); ECOS-I consumes and extends the completed trust outputs.**

**Filing posture: DISCHARGED (2026-12-11).** All accepted F:17 records committed on both estates under the ratified preservation baseline (G-11/G-12 satisfied; chorais `d20827f4`, lattice `9528d12`; annotated tag `ecos-f17-foundation-preservation-baseline` on each). INDEX.md refresh-log gap 411–450 formally reconciled of record (refresh-453; no historical mutation). The governance estate is no longer mid-flight.

### 3.3 Original ECOS frame remainder — ECOS-G, ECOS-H, ECOS-I, and the Content portion of ECOS-F

> **Framing note (post-ratification):** this section records the **original** frame as surveyed. Under the ratified realignment (§3.4), the remaining scope is re-lettered: ECOS-G = Knowledge & Content Providers, ECOS-H = Data & Flow (incl. BC-5), ECOS-I = Cross-System Trust Expansion, ECOS-J = Plugin Formalisation. Item-level status assessments below remain valid; only the lettering/ownership has changed.

Scope of record: roadmap §4.5–4.6 (`.fugue/history/RC-Journey/HITL-3-to-RC-Alignment.md`), BC-5 (provider onboarding reserve), programme-inputs S6. All NOT OPENED; opening requires its own authority act.

#### Content portion of ECOS-F (Knowledge & Content providers)

| Domain surface | Status | Evidence |
|---|---|---|
| Abyss large-file storage | 🟡 Partial — file backend + CLI (`abyss store/get/list`) implemented; single file backend only | `chorais/cli/abyss_commands.py`, `chorais/natos/abyss_backend_file.py` |
| Memory/vector stores (RAG substrate) | 🟡 Partial — sqlite, qdrant, redis, faiss, in-memory backends in the memory estate (ECOS-E adjacent) | `chorais/memory/backends/` |
| File knowledge repository | 🟡 Partial — file-backed Abyss + store surfaces; no unified repository-provider abstraction realised | code survey |
| RAG knowledge repository provider | 🔴 Not started as a provider — vector backends exist but no RAG repository provider against the ECOS-D contracts | no provider hits in survey |
| Confluence knowledge repository provider | 🔴 Not started — zero implementation hits | grep survey |
| Git knowledge repository provider | 🔴 Not started — zero implementation hits | grep survey |
| Contract-evolution deltas ratified back to the plugin architecture | 🔴 Not started — expected by roadmap §4.5 as part of each provider tranche | roadmap §4.5 |

#### ECOS-G — Data & Flow provider domain

| Item | Status | Evidence |
|---|---|---|
| Database connectivity providers | 🔴 Not started — zero postgres/mysql/sqlalchemy/database-provider hits in the runtime estate | grep survey |
| Interpolators as plugin providers | 🟡 Partial — interpolator semantics exist at the Chord IR level (`chord/ir/effective_builder.py`); no provider-domain realisation | `chord/ir/` |
| Pipes/filters as plugin providers | 🟡 Partial — pipe/filter registries exist at Chord IR level; no provider-domain realisation | `chord/ir/pipe_registry`, `filter_registry` |
| **Provider onboarding machinery** (BC-5 reserve) | 🔴 Not started — reserved to ECOS-G of record | `.fugue/state/ecos/tranche-map.md` L99 |

#### ECOS-H — Identity & Trust provider domain

| Item | Status | Evidence |
|---|---|---|
| Authentication & identity providers | 🟡 Partial — Google/Microsoft auth providers exist for the Presence operator dashboard only; no runtime identity-provider domain | `chorais/web/auth/providers/` |
| Service accounts / "on behalf of" invocation | 🔴 Not started | no implementation hits |
| Overlap with WS-S trust fabric (F:17) | 🔶 Scheduled — WS-S owns Trust Fabric/identity/secrets/keys (CF-WSS-1..2); ECOS-H owns the *provider-domain* realisation; sequencing between them is an Authority decision | §3.2, §4 |

#### ECOS-I — Plugin formalisation second pass (RC-gating)

| Item | Status | Evidence |
|---|---|---|
| Re-formalise plugin architecture after E–H implementations; capture/reconcile every protocol/interface evolution | 🔴 Not started — depends on ECOS-F content remainder + ECOS-G + ECOS-H closure | roadmap §4.6 |
| **Freeze plugin surface as the RC surface** | 🔴 Not started — this is the tranche that produces the frozen RC plugin contract | roadmap §4.6 |

**Readiness implication:** ECOS-I is a *prerequisite* for any plugin-surface conformance claim in RC terms — the RC lens cannot certify a plugin surface that is not yet frozen. The realistic RC sequencing is: complete F:17 (WS-S) → disposition the ECOS-F content remainder (or formally re-scope it) → ECOS-G → ECOS-H → ECOS-I → RC-T* conformance. Alternatively, the Authority may record a bounded RC scope that excludes unfrozen plugin domains — but that boundary decision does not yet exist of record.

### 3.4 Re-lettered frame — RATIFIED 2026-12-11 (realigned model now governs of record)

Three authority instruments were filed on 2026-12-11 at `.fugue/history/ECOS-ecosystem-expansion/` and are now **RATIFIED IN FORCE** under **AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01** (2026-12-11):

- `AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01` — RATIFIED. Tranche re-lettering and concurrent-execution authorisation (its WS-S routing clause is superseded per RATIFICATION-01 §SD-1..SD-3 — the CLARIFICATION-01 interpretation governs wherever the two conflict);
- `AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-CLARIFICATION-01` — RATIFIED. Status corrections C-1..C-3, WS-S routing clarification, programme rule "ECOS-F completes the trust model. ECOS-I consumes and extends the trust model.";
- `AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01` — RATIFIED. F:17 preservation baseline, reconciliation, and tag/commit execution authority — **executed 2026-12-11**: preservation commits and annotated tags on both estates, SHAs recorded in the act's Preservation Execution Record (chorais `d20827f4`, lattice `9528d12`, tag `ecos-f17-foundation-preservation-baseline`).

**The realigned planning model now governs of record** (§3.3 is retained as the historical original frame for traceability):

| New | Content | Old | Estate of realisation |
|---|---|---|---|
| ECOS-G | Knowledge & Content Providers (RAG, Confluence, Git vs ECOS-D contracts; provider governance) | ECOS-F Content portion | [C] Chorais runtime |
| ECOS-H | Data & Flow (transport, transformation, flow governance, BC-5 resolution) | ECOS-G | [C] Chorais runtime (Chord IR semantics [CD] are adjacents) |
| ECOS-I | Cross-System Trust Expansion — consumes and extends the completed ECOS-F trust outputs | ECOS-H | [C] Chorais + completed [L] trust outputs |
| ECOS-J | Plugin Formalisation — freezes the RC plugin surface | ECOS-I | [C]+[CD] surfaces |

Frame conditions as ratified:

1. **ECOS-F completes as the Knowledge Runtime tranche**: the remaining F:17 backlog is P3 Operator Surface Completion · P4 Iceberg Preservation Package · Understanding Tension Derivation Surface · DP-1..DP-6; **WS-S completes in ECOS-F as tranche 18** (ECOS-F ownership retained — not F:17 backlog, not ECOS-I; programme rule: "ECOS-F completes the trust model. ECOS-I consumes and extends the trust model.").
2. **Concurrent-tranche mode authorised**: REALIGNMENT-01 accepts concurrent execution as the programme operating model — new-ECOS-G may run in parallel with ECOS-F completion subject only to explicitly recorded interfaces. (Concurrent mode had no precedent — the ratified instrument supplies the missing authority act.)
3. **BC-5 disposition before provider-onboarding implementation (instrument precondition P-2)**: the onboarding machinery is reserved to ECOS-H (re-lettered), but the ECOS-G Content providers must register against the ECOS-D contracts and will hit that reserve immediately. Options: carve the onboarding foundation into the ECOS-G opening, run a foundation slice first, or explicitly permit ECOS-G to consume the BC-5 reserve with a scope note. **P-2 is the only ECOS-G opening precondition still OUTSTANDING** (P-1 discharged by the preservation baseline; P-3 discharged by the amended tranche map old→new mapping; the BC-5 disposition itself remains an Authority-directed act).
4. **Old→new mapping preserved (instrument precondition P-3)**: the re-lettering keeps an explicit old→new mapping table in the amended tranche map; no historical references are rewritten.
5. **In-flight F:17 records reconciled and committed before formal ECOS-G opening (instrument precondition P-1)** — **DISCHARGED (2026-12-11)**: the preservation baseline committed and tagged all accepted F:17 records on both estates, and the INDEX 411–450 gap was reconciled of record (§3.2 filing posture).

---

## 4. DX — Developer Experience (two streams: DX-Chorais · DX-Lattice)

> **Scope correction of record (2026-12-11):** the F:17 WS-G SDK commissions (SDK-D/R series) are **DX for the Lattice estate only**. DX for the **Chorais (Python) runtime** is a separate, substantial stream: extensive CLI surfaces and developer tooling exist, but there is no public Python SDK/API, and developer tooling + observability through Presence is **still an unfocused area** — the dashboard is operator-oriented, not developer-oriented.

### 4.1 DX-Chorais (Python runtime estate)

| Item | Status | Evidence |
|---|---|---|
| CLI estate — 9 console scripts: `chord` (10 commands), `chord-sanity`, `chord-test-all`, `chorais` (~25 command modules: abyss, governance, registry inspector, debug, profiling, dependency graph, security analyzer…), `chorais-web`, `sutarti`, `ensemble`, `cognition`, `cognition-ui` | ✅ Complete | `pyproject.toml` `[project.scripts]`; `chorais/cli/` |
| Diagnostics-first CLI design (`chord explain` / `inspect scena·ir·effective-ir`, staged pipeline diagnostics, `--no-color`) | ✅ Complete | `chord/cli.py`; README commands of record |
| Observability tooling (v1): `trace_viewer`, `replay_inspector`, `lineage_debugger`, `profiler`, `determinism_visualiser`, `distributed_visualiser` | ✅ Complete as v1 — all CLI-invoked; **none surfaced in the dashboard** | `chorais/observability/*_v1.py` |
| Cognition developer tools: `benchmark`, `trace_viewer`, `debug_personas`; debugger CLI with step-over/step-through | ✅ Complete | `cognition/tools/`, `cognition/debugger/` |
| LSP package (editor integration for Chord) | 🟡 Partial — package exists (`chorais/lsp/`); maturity UNVERIFIED, not documented as a developer entry point | `chorais/lsp/` |
| **Public Python SDK / importable API** | 🔴 Not started — same structural finding as Lattice pre-SDK: the CLI is the integration surface; no importable, documented, versioned Python API exists | code survey; cf. `SDK-D4 §2` |
| **Developer observability through Presence** | 🟡 Partial — 31 routes exist (runtime, mesh/live, plugins, providers, personas, performance, stability ×5, chaos ×5, telemetry, background) but the estate is **operator-oriented**; developer-facing surfaces (trace/replay inspection UI wired to runtime traces, live debugging, determinism visualisation in-dashboard) are not a focus area of record | `presence/src/routes/` (31 routes); user direction 2026-12-11 |
| Developer documentation path (getting-started → first Chord → SDK → debugging) | 🟡 Partial — fragments exist (`docs/chord/`, README quickstarts, `docs/cognition-*.md`); no coherent developer journey | docs survey |
| Telemetry export / aggregation standard (OpenTelemetry-style) | 🔴 Not started | code survey |
| Adoption/comprehension evidence for the Chorais DX (ED-20/21) | 🔴 Not started | Future Concern Register |

**DX-Chorais verdict:** the *tooling floor* is strong (CLI depth, diagnostics, observability v1, debugger, LSP) — but it is a **CLI-only estate**: nothing is importable, nothing is published, and the observability investment sits in operator-facing Presence rather than developer-facing surfaces. The DX-Chorais stream is the least-designed part of an otherwise heavily-designed programme.

### 4.2 DX-Lattice (Go estate — WS-G SDK commissions)

| Item | Status | Evidence |
|---|---|---|
| DX seam assessment (96 CLI surfaces classified; 42 `internal/` packages; 10 OUTCOME-B SDK capabilities identified) | ✅ Complete — ACCEPTED | `SDK-D6-SDK-DETERMINATION-REPORT.md` |
| SDK facade implementation (10 OUTCOME-B capabilities: query, inspection, import/export, understanding execution, executor flows, persist, exchange, registry read-side) | ✅ Complete — realised as Go code in `/Users/calum.shaw-mackay/dev/lattice/sdk/` (7 impl files, 2,090 lines; 7 test files, 2,025 lines; routes through `invocation.Runtime` — zero governance bypass, zero replay divergence) | `SDK-R6-SDK-DETERMINATION-REPORT.md`; disk verified |
| SDK↔CLI parity surfaces | ✅ Complete — 11 surfaces green at disposition | `SDK-R6` |
| OUTCOME-C service APIs (registry writes via SDK, exchange at scale, Synthesis service API) | 🟡 Partial — **designed only**; deferred behind AG-4/P5, awaiting future authority commission | `SDK-D6 §7` |
| SDK release recommendation | 🔶 Scheduled — Authority decision point outstanding | `SDK-R6 §10` |
| `internal/record` follow-up (removal-or-definition) | 🔶 Scheduled — flagged, not blockers | `SDK-R6 §10` |

**DX-Lattice verdict:** designed AND implemented for the narrow SDK; designed only for the service-API layer.

### 4.3 Cross-stream DX evidence gaps (both estates)

| Item | Status |
|---|---|
| Audience explanation evidence (13 profiles: 3 Good / 7 Partial / 3 Weak) | 🟡 Partial — comprehension claims Unsupported (ED-20) |
| Adoption / operational outcome evidence | 🔴 Not started — Unsupported, not absent (ED-21) |

**Overall DX verdict:** DX-Lattice has the cleanest designed-and-implemented story; DX-Chorais has the deepest *existing tooling* but no realisation programme of record — no Python SDK commission, no Presence developer-observability commission, no coherent developer journey. The DX estate's weakest flank across both streams is evidence about *actual external users* — which no amount of internal validation can supply.

---

## 5. FCQR — Future Concerns & Open Questions Register

Source: `.fugue/future/fcqr/FCQR-CURRENT-STATE.md`, `fcqr/INDEX.md`. A **standing register, not a formal programme**. OPEN · ACTIVE · AUTHORITATIVE.

| Item | Status |
|---|---|
| Register population (31 items: FC 19 / OQ 3 / TD 3 / EX 3; constraint family §B-1..9) | ✅ Complete — operational; 29 OPEN / 2 CLOSED (DA-FC-13, DA-FC-17) |
| P1 queue: DA-FC-14 (`_error_payload` recursion, `sutarti/cli/client.py:35` — never trigger, never fix without authority); DA-FC-18 (CAND-0146 ADR promotion); DA-FC-15 package (R-11 browser E2E, R-12 external Ollama) | 🔶 Scheduled — priority-queued, awaiting authority acts |
| P2 queue: Distributed Runtime (DA-FC-03), MeshPropagation (DA-FC-04), Chaos/Stress (AD-FC-01/02), A2, A3 | ⏸ Deferred — P2 priority |
| P3 queue: GOV-DEBT-1 bundle (DA-FC-08..12, FC-8, FC-9), DA-FC-16, DA-FC-05/06/07 | ⏸ Deferred — P3 priority |
| Successor Initiatives SI-1..SI-4 (Distributed Runtime, Demonstration Evolution, Governance Debt, DX Evolution) | 🔶 Scheduled — "valid, awaiting commissioning act"; none commissioned |
| Stream E standing constraints (external governance dependencies; XM8 freeze digest `c9561e06…93`) | ✅ Complete as recorded — dischargeable only by independent authority acts |

> ⚠ Staleness caveat: FCQR-CURRENT-STATE (2026-11-25) describes ECOS as OPEN · DORMANT — **stale**; ECOS restarted and is now ACTIVE at F:17. The register's programme framing needs a refresh pass.

---

## 6. GOV — Programme Governance (ADR-GOV)

Source: `.fugue/state/adr-gov/programme-dormancy.md`, `.fugue/history/governance/ADR-GOV/`.

| Item | Status |
|---|---|
| Tranches T1–T4 | ✅ Complete — CLOSED |
| ADR-GOV-0101..0105 | ✅ Complete — ACCEPTED GOVERNANCE, in force |
| **ADR-GOV-0106** | 🟡 Partial — REQUIRE ADDITIONAL EVIDENCE (DG-04, T4-D4) |
| D11 conditional-approval conditions | 🔴 Not started — undischarged |
| Unresolved populations: 39 active questions, IC-A..IC-E carried concerns, six ADR-GOV-0104 residual risks | 🔶 Scheduled — deferred to restart (conditions: R1 materially new evidence, or R2 authority-directed reopening; restart pathway PROGRAMME-RESTART-\<NN\>) |

**GOV verdict:** dormant, not closed. The dormant residue is governance-of-governance debt, not product debt — but ADR-GOV-0106 will matter before any external conformance claim, since RC claims are governance acts.

---

## 7. RC — Release Candidacy / Reference Conformance

**Status: register + triggers exist; no programme, no tranche, no workstream.**

Source: `.fugue/future/rc/future-concerns.md`, `.fugue/future/tranche-opening-constraints.md` §2, `.fugue/future/post-1.0/future-concerns.md`.

| Item | Status |
|---|---|
| RC consumption lens defined (primary concerns ED-05..ED-10, ED-16..ED-19, ED-24; cross-consumption ED-04, ED-11..ED-15, ED-23; holding ED-25/26) | ✅ Complete as a register |
| Trigger register TOC-RC-01..06 (+ TOC-GOV/ECOS/DX/HOLD) | ✅ Complete — conditional, non-enacting |
| RC-T* conformance tranche | 🔴 **Not started — not created**; "possible consumption theme" of record |
| Claim matrix (supported vs unsupported claims, pre-1.0) | 🔴 Not started |
| Pre-1.0 claim qualification (all 11 RC-primary concerns currently *Scoped-Supported / Claim-Unsupported*) | 🟡 Partial — boundaries documented, qualification evidence absent |
| Post-1.0 deferrals (12 concerns: ED-05, 06, 07, 09, 10, 11, 12, 13, 15, 19, 21, 24 — independent/cross-environment proof) | ⏸ Deferred by recorded horizon |
| ED-34 (confidence recommendation carriage hardening: ECH-01/02/03) | 🔶 Scheduled-as-concern — recorded 2026-12-11, not scheduled as work; binding negative determination (recommendation-never-decision) in force |

### External-release blockers of record (practical RC prerequisites)

| Blocker | Status |
|---|---|
| CI restoration (`.github/workflows/` is **empty**; workflows retired to `archive/github-workflows/`; README still claims CI-enforced API freeze) | 🔴 Not started — critical |
| LICENSE file (absent; README contains placeholder "MIT License (or your chosen license)") | 🔴 Not started — critical |
| Version coherence (pyproject `0.1.0` / README "Beta v0.14.x" / CHANGELOG all "Unreleased") | 🔴 Not started |
| Release tags / GitHub Release / publication path (no PyPI/publish tooling in Makefile/scripts) | 🔴 Not started |
| Repo hygiene (~47 root junk files, mostly workspace PNGs; `tmp_refresh_71..90.py` scratch; broken README link to nonexistent `PROJECT_STRUCTURE.md`) | 🟡 Partial — F:17 records are now committed under the preservation baseline; the remaining litter is excluded-of-record residue, hygiene pass still not executed |
| WS-S trust fabric (see §3.2) | 🔴 Not started |
| Newcomer path (`.fugue/` = 70MB / 4,229 md files; `docs/` = 1,151 md; no "start here" page; two-estate Chorais/Lattice map absent) | 🟡 Partial |

---

## 8. Estate Concerns — Chorais · Chord · Lattice

> These are the three **separate concerns** referenced by the ownership tags used throughout this report and in the §10 master register: **[CD] Chord (language)**, **[C] Chorais (runtime)**, **[L] Lattice (Go reference estate)**. An item's estate determines its repo, its score in §9.1, and who acts on it — programme work (ECOS/DX/FCQR/GOV/RC) *realises in* estates; it is not itself an estate.

### 8.1 Chord (language) [CD] — `/Users/calum.shaw-mackay/dev/chorais/chord` + `/Users/calum.shaw-mackay/dev/tree-sitter-chord`

| Deliverable / concern | Status | Evidence |
|---|---|---|
| Compiler pipeline: grammar → AST → IR → EffectiveIR → runtime (parser, expander, ir/builder+validator+effective_builder, lowering, emitter canonical/developer/common) | ✅ Complete | `chord/grammar/`, `chord/ir/`, `docs/chord/language_overview.md` |
| EBNF grammar spec (753 lines) + living language docs | ✅ Complete | `spec/chord.ebnf`, `docs/chord/` |
| CLI: `run`, `test`, `explain`, `inspect`, `inheritance`, `visualise`, `config`, `fmt`, `lint`, `graph` | ✅ Complete | `chord/cli.py` |
| Fail-closed interpolation + legacy colon-syntax deprecation (recent hardening) | ✅ Complete | commits `fad94969`, `e07ab448` |
| Examples validated (`examples/chord/`: basic, mcp, provider, replay_inspection) | ✅ Complete | consumed by example suites |
| **Dedicated chord test surface** (`tests/chord/` = 2 files; compiler exercised largely via other suites) | 🟡 Partial — thin at the dedicated level | `tests/chord/` |
| **Test-leak in production code** — CLI branches on monkey-patched test double | 🟡 Partial — functional but a debt marker | `chord/cli.py` ~L520 |
| TODO/NotImplemented markers in `chord/` | 🟡 Partial — 23 markers | grep survey |
| tree-sitter-chord Zed extension (grammar 549 lines, generated parser, highlights/outline/snippets, MIT) | 🟡 Partial — complete packaging, but **3 corpus test files only**; pass status UNVERIFIED | `/dev/tree-sitter-chord/test/corpus/` |

### 8.2 Chorais (runtime) [C] — `/Users/calum.shaw-mackay/dev/chorais` Python estate

| Deliverable / concern | Status | Evidence |
|---|---|---|
| Core runtime (orchestrator, registry, governance, provider, memory, admission, LSP, observability — 592 modules) | ✅ Complete | `chorais/`; entry points `chorais`, `chorais-web` |
| Sutarti server/CLI layer (cluster, engine, ir, mesh, persona, provider — 184 modules) | ✅ Complete | `sutarti/`; entry point `sutarti` |
| Cognition engine + UI (222 modules) + own contracts tree | ✅ Complete | `cognition/`; entry points `cognition`, `cognition-ui` |
| Ensemble CLI/runtime (38 modules) | ✅ Complete | `ensemble/`; entry point `ensemble` |
| Presence SvelteKit operator dashboard (45 .svelte components, 12 routes, admin auth, SPA at `/`) | ✅ Complete | `presence/`; CHANGELOG Unreleased section |
| Test estate (~1,200 test files; core slice 9,147 passed / 12 skipped / 565 deselected) | ✅ Complete | run of record, 2026-12-11 |
| Governance/provenance hardening (typed errors, replay sealing, admission wrap) | ✅ Complete | `tests/admission/`, `tests/runtime-contract-suite/` |
| **Implementation debt markers** — 68 NotImplementedError + 55 TODO across runtime packages | 🟡 Partial | grep survey |
| **Empty `tests/int/`** and 85 loose top-level test files | 🟡 Partial | `tests/` |
| **Docs entry-point coherence** (missing `PROJECT_STRUCTURE.md`; INDEX claims 798 files vs actual 1,151; stale README claims incl. retired `app.py` guidance) | 🟡 Partial | `README.md` |
| ADR corpus currency (164 ADRs: ~40 Ratified, ~33 Accepted, 41 Proposed; 11 superseded-by-AUTHORISED successors; convergence review 2026-12-02 declares corpus architecturally aligned) | ✅ Complete as governed corpus | `docs/adr/` |
| Distributed runtime / mesh federation runtime behaviour (Chorais side) | 🔴 Not started as executed work — FCQR P2 (DA-FC-03/04) | `fcqr/INDEX.md` |
| `_error_payload` recursion hardening (DA-FC-14) | 🔶 Scheduled — authority-gated, never trigger, never fix without authority | `sutarti/cli/client.py:35` |
| CI enforcement of frozen API surface | 🔴 Not started — workflows retired | `.github/workflows/` empty |

### 8.3 Lattice (Go reference estate) [L] — `/Users/calum.shaw-mackay/dev/lattice`

Module `github.com/chorais/lattice`, Go 1.26.0, HEAD `9528d12` (2026-12-11, tag `ecos-f17-foundation-preservation-baseline`).

| Deliverable / concern | Status | Evidence |
|---|---|---|
| 15 cmd surfaces (`lattice`, `lattice-exchange`, `lrv`, `absencecheck`, `behaviourgen`, `certify`, `conformance`, `fidelitycheck`, `lifecycle`, `reeval`, `registergen`, `restartcheck`, `semantic-matrix`, `understanding`) | ✅ Complete — all compiled in `bin/` | `cmd/` |
| Concept implementation register — **45/58 Implemented** | ✅ Complete for the 45 | `docs/contracts/implementation-register.md` (Authority-dispositioned 2026-12-10) |
| 6 Partial concepts | 🟡 Partial | same register |
| **7 NotStarted concepts** | 🔴 Not started | same register |
| Crosswalk (register class → owning ADR → owning determination; Canonical Contract Register rev 18) | ✅ Complete — self-auditing traceability | `docs/contracts/generated/crosswalk.md` |
| LRV / LRV2 permanent reference instrument (persistence, evolution, real-provider behaviour, cross-service exchange, recovery, runtime behaviour — F:16 validation executed end-to-end) | ✅ Complete | Tranche-16 preservation records; one honest negative (MPV-01) recorded then closed |
| SDK facade (10 capabilities, 7 impl + 7 test files) | ✅ Complete — ACCEPTED | `sdk/`; `SDK-R6` |
| Tension runtime (`internal/tension`) | ✅ Complete — implemented and accepted (TI-D1..D7 under TENSION-IMPLEMENTATION-01-DISPOSITION-01; TI-R11 discharged); **committed and preserved** under `ecos-f17-foundation-preservation-baseline` (`9528d12`, `go build ./...` green) | §3.2; preservation baseline |
| Synthesis / Synaptic services | ✅ Complete — AC-1..AC-11 PASS | `SYN-I05-D10-ACCEPTANCE-REPORT.md` |
| RegistryHub Phase 1 | ✅ Complete | SERVICE-REALISATION-01/-02 |
| Test estate (181 `*_test.go`) | ✅ Complete | `internal/` |
| README currency (describes minimal WP-01 layout; estate is 15 cmds / 45+ internal packages — code ahead of README) | 🟡 Partial | `README.md` vs `cmd/` |
| Working-tree provenance (94 dirty files at register-disposition scan) | 🟡 Partial — register itself flags re-run needed | `implementation-register.md` |
| OUTCOME-C service APIs; P5 multi-consumer posture | ⏸ Deferred — behind AG-4 / WS-S | `SDK-D6 §7` |
| Standing-pause exclusions (TA-R3: Discovery/Understanding/Governance-Runtime/Collections/Relationships/Federation/Mesh/Placement/Recovery/Background-Processing until assertion persistence proven) | ⏸ Deferred — authority-gated | register tail |

---

## 9. Implementation vs Intended Design — Scores

Rubric: **0** not started · **1** designed only · **2** designed + implementation begun · **3** partially implemented · **4** implemented with minor debt · **5** implemented, test/evidence-verified, traceable to design of record.

### 9.1 Estate scores

| Estate | Design depth | Implementation fidelity | Weighted score | Rationale |
|---|---|---|---|---|
| **Chord** | 4.5 | 4.0 | **4.2** | Full pipeline + rich CLI + EBNF spec; debt = thin dedicated tests, Mock-leak, 23 TODO markers, 3-file corpus coverage in tree-sitter-chord |
| **Chorais runtime** | 5.0 | 4.0 | **4.4** | 164-ADR governed corpus, spec trees, green 9k-test suite, admission/replay/governance discipline; debt = 68 NotImplementedError + 55 TODO, empty `tests/int/`, docs drift, retired CI |
| **Lattice** | 5.0 | 4.5 | **4.7** | Machine-verifiable 58-concept register (45 implemented), self-auditing crosswalk, SDK realised, F:17 preservation baseline committed and tagged (`ecos-f17-foundation-preservation-baseline`, `9528d12`) with `go build ./...` green; debt = 7 NotStarted concepts, 6 partial, README currency, scratch/dirty residue excluded-of-record |

### 9.2 Programme scores (work remaining against intended programme design)

| Programme | Score | Position |
|---|---|---|
| **ECOS** | **4.2** | 21 of 22 *opened* tranches closed (incl. CERTIFIED F:13, preservation tags F:15/16). F:17 **WS-G complete of record and preserved** (2026-12-11 baseline on both estates) — remaining F:17 backlog is P3 Operator Surfaces · P4 Iceberg Preservation · Understanding Tension Derivation Surface · DP-1..DP-6 (TRANCHE-BOUNDARY-DISPOSITION-01); **WS-S routed to ECOS-F:18** (ECOS-F ownership retained; not ECOS-I) and is the largest remaining single block. Frame remainder = ECOS-G/H/I/J under the **RATIFIED** realignment (§3.4), of which the plugin-freeze tranche (ECOS-I of record / ECOS-J re-lettered) gates the RC plugin surface (§3.3, §3.4) |
| **DX** | **3.5** | SDK designed + implemented (narrow boundary held); service APIs designed-only; adoption/comprehension evidence Unsupported (ED-20/21) |
| **FCQR** | **2.5** | Register fully operational and authoritative; but 29/31 open, SI-1..4 uncommissioned, and the register's programme framing is stale (still says ECOS dormant) |
| **GOV** | **4.0** | T1–T4 closed, governance in force, dormant with defined restart conditions; residue = 0106 evidence gap + D11 conditions + 39 active questions |
| **RC** | **1.5** | Lens, triggers, and concern boundaries of record — excellent preparatory governance; zero conformance work, no RC tranche, claim matrix absent, CI/license/versioning blockers open. Additionally gated by the ECOS frame: the RC plugin surface is not frozen until **ECOS-I** closes (§3.3) |

---

## 10. Master Deliverable & Concern Register (by status)

**Estate ownership legend** (every item is attributed to exactly one estate or marked cross-estate):

- **[L]** Lattice — Go reference estate, `/dev/lattice`
- **[C]** Chorais — Python runtime estate, `/dev/chorais` (runtime, Sutarti, Cognition, Ensemble, Presence, CLI/observability tooling)
- **[CD]** Chord — language estate, `/dev/chorais/chord` + `/dev/tree-sitter-chord`
- **[X]** Cross-estate / programme-of-record item (governance, ECOS frame, release mechanics) — realises in one or more estates as noted inline

### ✅ Complete
1. **[X]** ECOS tranches F:1–F:16 (incl. F:13 CERTIFIED; F:15/16 preserved under tag) — realised in both estates; F:14/F:16 validation executed primarily in [L]
2. **[CD]** Chord compiler pipeline, EBNF spec, 10-command CLI, fail-closed interpolation hardening
3. **[C]** Chorais core runtime + Sutarti + Cognition + Ensemble + Presence dashboard
4. **[C]** Core test suite health (9,147 passed on surveyed slice; ~1,200 test files estate-wide)
5. **[L]** Lattice 15 cmd surfaces; 45/58 concepts Implemented; crosswalk traceability; 181 Go test files
6. **[L]** LRV / LRV2 reference instrument + F:16 operational validation domains
7. **[L]** SDK seam assessment (SDK-D1..D6) and SDK realisation (SDK-R1..R6) — facade as code in `lattice/sdk/` (Lattice DX stream, not Chorais DX)
8. **[L]** Synthesis/Synaptic services (AC-1..11 PASS) and RegistryHub Phase 1
9. **[L]** ADR-0160 Tension Primitive (ratified) + Tension implementation design (TDI-D1..D10 accepted) + **tension runtime implementation executed and accepted** (TI-D1..D7 under TENSION-IMPLEMENTATION-01-DISPOSITION-01; release gate TI-R11 discharged) — realisation **committed and preserved** under `ecos-f17-foundation-preservation-baseline` (lattice `9528d12`; §3.2)
10. **[X]** GOV programme T1–T4; ADR-GOV-0101..0105 in force (governance-of-record, estate-agnostic)
11. **[X]** FCQR register operational (31 items); Future Concern Register operational (34 ED records); TOC trigger register (14 triggers)
12. **[CD]** tree-sitter-chord grammar + Zed extension packaging
13. **[X]** DEMO-ALIGNMENT alpha readiness (READY)
14. **[C]** CLI/developer-tooling floor: 9 console scripts, diagnostics-first `chord` CLI, observability v1 tooling, cognition debugger (DX-Chorais stream — CLI-only; see §4.1)
15. **[L]** Registry Resolve — **RegistryHub Phase-1 COMPLETE** (RR-D1..D7; release gates RR-G1..G8 PASS; "Resolution ≠ Discovery" accepted per RR-6/RR-D4) and **CF-PFR-2 CLOSED** — Discovery Influence NOT ESTABLISHED, retained on executed evidence (PFR2-D4..D8; CF-PFR-2-DISPOSITION-01) — both accepted 2026-12-11 (§3.2)

### 🟡 Partial
1. **[C]** ECOS-F Content portion (Knowledge & Content providers) — Abyss file backend implemented in the Chorais runtime; RAG substrate exists as vector memory backends (`chorais/memory/backends/`); no unified repository-provider abstraction; contract-evolution deltas not yet ratified
2. **[CD]** ECOS-G adjacents — interpolator and pipe/filter semantics exist at the Chord IR level (`chord/ir/`); no provider-domain realisation (that realisation will land in [C])
3. **[C]** ECOS-H adjacents — Google/Microsoft auth providers exist for the Presence dashboard only (`chorais/web/auth/providers/`); no runtime identity-provider domain
4. **[L]** Lattice — 6 concepts Partial (per implementation register)
5. ~~**[L]** Tension runtime uncommitted~~ — **RESOLVED 2026-12-11**: committed under the ratified preservation baseline (`ecos-f17-foundation-preservation-baseline`, lattice `9528d12`); moved to ✅ item 9
6. **[CD]** Chord dedicated test surface; tree-sitter corpus coverage (3 files)
7. **[C]** Chorais docs entry-point coherence (broken links, stale counts, version drift)
8. **[L]** Lattice README currency (understates estate)
9. **[X]** ADR-GOV-0106 (REQUIRE ADDITIONAL EVIDENCE)
10. **[X]** ED-20 audience explanation evidence (3 Good / 7 Partial / 3 Weak)
11. **[X]** Estate hygiene — **F:17 scope RESOLVED (2026-12-11)**: accepted records committed and tagged on both estates; INDEX 411–450 reconciled of record. Remaining hygiene: root litter (~47 junk files, mostly PNGs), scratch scripts (`scripts-*`, `scripts/regen-*.py`), `.playwright-mcp/`, `design-concerns/` residue, `.fugue/work/tranche-candidates/` — all excluded-of-record from the baseline, still to be cleaned
12. **[X]** Pre-1.0 claim qualification (boundaries documented, evidence absent)
13. **[C]** DX-Chorais — LSP package maturity UNVERIFIED; developer documentation journey fragmentary; Presence is operator-oriented, not developer-oriented (§4.1)
14. **[L]** DX-Lattice OUTCOME-C service APIs — designed only, no implementation (§4.2)

### 🔶 Scheduled (defined and queued, awaiting act or instrument)
1. ~~**[L]** Tension runtime implementation commission~~ — **SUPERSEDED AND DISCHARGED 2026-12-11**: implementation executed and accepted (TI-D1..D7) and committed under the ratified preservation baseline (🟡 item 5 → ✅ item 9)
2. **[L]** SDK release recommendation decision point (vs WS-S commencement) — releases the Lattice facade
3. **[X]** ECOS-G / ECOS-H opening acts — each requires its own authority commission; not yet granted. ECOS-G realises in [C] (data/flow providers; Chord IR semantics [CD] are adjacents only); ECOS-H realises in [C] (identity/trust providers)
4. **[X]** WS-S commissioning — **ROUTED TO ECOS-F:18 of record** (TRANCHE-BOUNDARY-DISPOSITION-01): ECOS-F ownership retained; not F:17 execution backlog; **not transferred to ECOS-I** (CLARIFICATION-01; PRESERVATION-AND-TRANSITION-01 supersession). Trust scope completes the Lattice runtime capability ([L] primary substrate; [C] surfaces consume/align); [L] P4/P5 posture gates remain via AG-4
5. **[C]** FCQR P1 queue (DA-FC-14 `sutarti/cli/client.py`, DA-FC-18, DA-FC-15 package)
6. **[X]** Successor Initiatives SI-1..SI-4 (awaiting commissioning acts) — SI-1 Distributed Runtime is [C]; SI-4 DX Evolution spans [C]+[L]
7. **[X]** ED-34 ECH-01..03 (concern recorded 2026-12-11; ECH-02/03 contingent; not scheduled as work)
8. **[X]** ADR-GOV restart pathway (PROGRAMME-RESTART-\<NN\> on R1/R2 conditions)
9. **[X]** GOV-DEBT-1 authority-calls bundle (P3)

### 🔴 Not started
1. **[X]** WS-S Trust Fabric in full — Trust Fabric, Identity, Authentication, Authorisation, RBAC, Secrets, Keys, Encryption, Federated Trust, Governance Stewardship, Governance Tension — **ROUTED TO ECOS-F:18** (TRANCHE-BOUNDARY-DISPOSITION-01): ECOS-F ownership retained, not ECOS-I; ECOS-I (re-lettered: Cross-System Trust Expansion) consumes and extends the completed trust outputs; [L] P4/P5 service posture is gated behind it via AG-4
2. **[X]** RC-T* conformance tranche (not created) and the pre-1.0 claim matrix — conformance evidence drawn from all three estates
3. **[C]** ECOS-G (Data & Flow provider domain) — database connectivity (zero provider hits); provider-onboarding machinery (BC-5 reserve)
4. **[C]** ECOS-H (Identity & Trust provider domain) — service accounts / "on behalf of" invocation; runtime identity providers
5. **[C]** ECOS-I second-pass plugin formalisation — captures all E–H contract evolutions and **freezes the RC plugin surface**; RC-gating (§3.3); plugin contracts span [C]+[CD] surfaces
6. **[C]** ECOS-F Content remainder — RAG, Confluence, and Git knowledge-repository providers against the ECOS-D contracts (§3.3)
7. **[X]** ECOS-H ↔ WS-S sequencing decision (Authority act required; boundary does not yet exist of record)
8. **[C]** CI restoration (`.github/workflows/` empty) — re-grounds the "frozen API, CI-enforced" README claim; gates release of all estates
9. **[X]** LICENSE file; version unification; release tags; publication path — applies to [C]/[CD] (chorais repo) and [L] (lattice repo) independently
10. **[L]** Lattice — 7 NotStarted concepts (per register)
11. **[L]** OUTCOME-C service APIs implementation (designed only)
12. **[L]** P5 multi-consumer service posture (behind AG-4)
13. ~~**[L]** CF-PFR-2 (Pathfinder Discovery Influence)~~ — **CLOSED 2026-12-11** (Discovery Influence NOT ESTABLISHED — retained on executed evidence); moved to ✅ item 15
14. **[X]** Adoption/operational outcome evidence (ED-21); comprehension claims (ED-20)
15. **[C]** Chorais-side distributed runtime execution work (FCQR P2: DA-FC-03/04, chaos/stress AD-FC-01/02)
16. **[X]** Newcomer onboarding path ("start here", estate map, `.fugue/` framing) — must cover all three estates
17. **[C]** DX-Chorais realisation programme — public Python SDK (not started), developer-facing Presence observability surfaces (not started), telemetry export standard (not started); none has a commission of record (§4.1)

### ⏸ Deferred (recorded horizons or holding boundaries)
1. **[X]** Post-1.0 evidence horizons — 12 concerns (ED-05, 06, 07, 09, 10, 11, 12, 13, 15, 19, 21, 24): independent/cross-environment/operational-scale proof
2. **[X]** Holding concerns ED-25..ED-28 — UNESTABLISHED meanings; no release destination until separately resolved
3. **[C]** ED-31 (stimulus/memory telemetry) and ED-32 (event model consolidation) — unresolved, unscheduled, cross-part
4. **[L]** CF-LRV2-1..3 — future LRV2 scope
5. **[X]** FCQR P2/P3 queues (beyond the GOV-DEBT-1 bundle) — mixed [C] runtime and [X] governance items
6. **[L]** P4 preservation posture — gated behind WS-S via AG-4
7. **[L]** TA-R3 standing-pause exclusions (until assertion persistence proven)
8. **[X]** ADR-GOV unresolved populations (39 questions, IC-A..IC-E, six residual risks) — dormant

---

## 11. Caveats & Discrepancies of Record

1. **REGISTRY-ARCHITECTURE** is FORMALLY CLOSED (2026-11-26) — any interim material calling it READY is superseded.
2. **FCQR staleness** — FCQR-CURRENT-STATE (2026-11-25) still frames ECOS as dormant; needs a refresh pass against the F:17 opening.
3. **SDK line-count drift** — SDK-R6 records ~2,353 impl / ~1,678 test lines; disk holds 2,090 / 2,025 (file counts match exactly, 7+7). Reconciliation UNVERIFIED.
4. **SDK test pass claim** (41/41) is as recorded at disposition 2026-12-10 — not re-executed in this survey (read-only).
5. ~~INDEX.md refresh-log gap 411–450~~ — **RECONCILED OF RECORD (2026-12-11)**: refresh-453 reconciles the gap as a log-keeping condition by reference to tranche-map `:16-preservation-01/02` (citing REFRESH 449/450) with no back-fill and no historical mutation; the preservation baseline is the point at which this debt is discharged (PRESERVATION-AND-TRANSITION-01 §Reconciliation Requirement).
6. **Lattice working tree** — was 94 dirty files at implementation-register disposition; the accepted F:17 realisation (809 files) is now committed under the preservation baseline (`9528d12`); remaining dirty/untracked items are excluded-of-record residue (scratch scripts, `design-concerns/`).
7. `docs/contracts/` does not exist in the Chorais repo (contracts live in `cognition/contracts/` and the Lattice estate).
8. **Post-survey record movement (2026-12-11)** — the programme record moved materially on the day of the survey: Registry Resolve, tension implementation, and CF-PFR-2 closure were all executed and accepted; TRANCHE-BOUNDARY-DISPOSITION-01 fixed the F:17 backlog and routed WS-S to F:18; three realignment/preservation instruments were filed and then **RATIFIED** (AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01), and the F:17 preservation baseline was executed on both estates (chorais `d20827f4`, lattice `9528d12`, tag `ecos-f17-foundation-preservation-baseline`). This report was refreshed to the post-ratification state; any figures carried from earlier drafts (e.g. "WS-G ~80% executed") describe the **pre-refresh** survey state and are superseded by §3.2.

---

## 12. Priority Path to Release Candidacy (synthesis)

1. ~~**[X]** Commit/reconcile in-flight state on both estates~~ — **DONE (2026-12-11)**: ratified preservation baseline executed — F:17 authority records committed in [C] (`d20827f4`) and the accepted Lattice realisation committed in [L] (`9528d12`), both tagged `ecos-f17-foundation-preservation-baseline`; INDEX 411–450 reconciled of record.
2. **[C]** Restore CI (lint + core suite + example suite + golden replay, PR-blocking) — re-grounds the project's central claim; the chorais repo hosts the CI that gates all estates.
3. **[X]** Release mechanics — LICENSE file, one version number, CHANGELOG discipline, first annotated tag + GitHub Release (per repo: [C]/[CD] and [L]).
4. **[X]** Visitor path — fix broken README links, root-litter pass, single "Start Here" page with the Chorais/Chord/Lattice estate map and `.fugue/` framing note.
5. **[L]** SDK promotion — move the accepted Lattice facade from tranche deliverable to documented, released public surface (decision point already queued).

### Full-RC path (beyond public reviewability)

6. **[X]** Commission WS-S as **ECOS-F:18 of record** (TRANCHE-BOUNDARY-DISPOSITION-01) — trust fabric; the last large ECOS-F block and the first thing external reviewers probe. Ownership is ECOS-F (not F:17 backlog, not ECOS-I); ECOS-I under the **RATIFIED** realignment consumes and extends the completed trust outputs (programme rule: "ECOS-F completes the trust model. ECOS-I consumes and extends the trust model." — CLARIFICATION-01, ratified).
7. **[C]** Disposition the ECOS frame remainder — under the §3.4 proposed frame: re-letter to new-G (Content), new-H (Data & Flow + BC-5), new-I (Identity & Trust + WS-S downstream alignment), new-J (plugin freeze); new-G may run concurrently with ECOS-F completion subject to the §3.4 conditions (BC-5 disposition, recorded concurrent mode, prior reconciliation). Under the original frame: sequential G→H→I with an explicit ECOS-H ↔ WS-S boundary ruling.
8. **[C]** Run the plugin formalisation second pass (new-J under §3.4 / ECOS-I of record) — captures every E–H contract evolution and **freezes the plugin surface as the RC surface**. RC conformance of the plugin domain cannot precede this.
9. **[X]** Create the RC consumption tranche (RC-T*) against ED-05..ED-24 + ED-34, producing the explicit claim matrix (Supported-scoped vs Claim-Unsupported) — with the plugin freeze either complete or explicitly bounded-out by authority act — then declare candidacy.

### Practical option of record (needs an authority act to become valid)

A **bounded RC scope** that excludes unfrozen plugin domains (Content/G/H providers) would allow candidacy after WS-S + ECOS-I scoping without waiting for the full E–H provider build-out — but no such boundary decision exists of record today; absent one, the honest default is the full sequence above.

*Report generated 2026-12-11 from read-only survey evidence; all path citations in body.*
