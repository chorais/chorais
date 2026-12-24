# EF-D1 — ECOS-F Baseline and Tranche Inventory (AUTHORITY-ECOS-F-17-STATE-OF-PLAY-AND-CLOSURE-REMAINDER-ASSESSMENT-01)

- Executor: Zed (FM-M7 Fugue-Fast) · Evidence-only assessment · 2026-12-24
- Parent: Instrument C §C1/C2 (EF-AC-01, EF-AC-02; EF-CK-02, EF-CK-05)
- Repository state of record: chorais `main` HEAD `9bbb164c` (Instrument B execution commit; local ahead of `origin/main` `c271dcd9`, NO push); lattice `main` HEAD `d50c2f8` == `origin/main` (tag `ecos-f17-wsg-accepted-preservation-baseline`)

## 1. Programme baseline

- **ECOS (Ecosystem Expansion): OPEN · ACTIVE-TRANCHE** — ECOS row, `.fugue/programmes/INDEX.md` (refresh 452 lineage; refresh 464 added resumption note; row lifecycle state unchanged).
- **ECOS-F:17 — Applications, Runtime Surfaces & Trust Foundations: RESUMED FOR GOVERNANCE AND REMAINING-WORK ASSESSMENT** (2026-12-24, Instrument B, commit `9bbb164c`; session-log §70; active-tranche.md dated-supersession section; tranche-map `:17-resumption-01`).
- **Sequencing history of record:** D-5 pause (paused-not-dormant) 2026-12-16 → MVP closure 2026-12-24 (`1c073967`, refresh 463) → resumption 2026-12-24 (refresh 464). Prior record preserved verbatim at `.fugue/state/ecos/active-tranche.md`.
- **Thirteen standing pauses: UNLIFTED and binding** (active-tranche.md :59-64; PATH-01 pause-gating binds).
- **Ratified planning model of record** (AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01, refresh 453): ECOS-F Knowledge Runtime (Lattice) · ECOS-G Content Providers (Chorais) · ECOS-H Data & Flow · ECOS-I Cross-System Trust Expansion · ECOS-J Plugin Formalisation. ECOS-G opening preconditions: P-1 DISCHARGED, P-3 DISCHARGED, **P-2 (BC-5 disposition) OUTSTANDING**. ECOS-G/H/I/J: RATIFIED, NOT OPENED.
- **Non-effects in force:** no ECOS-F:18 opening; no ECOS-G chartering; no WS-S activation; no implementation release under Instruments B/C.

## 2. ECOS-F tranche inventory (states of record; per C2 not re-litigated beyond the ratified baseline)

| Tranche | Title (directory of record) | State of record |
|---|---|---|
| ECOS-F:2 | Persistence, Portability, Provider Validation — `Tranche-2-Persistence-Portability-Provider-Validation/` | CLOSED · PRESERVED (historical) |
| ECOS-F:3 | Register Completion, Knowledge Model Derivation — `Tranche-3-Register-Completion-Knowledge-Model-Derivation/` | CLOSED · PRESERVED (historical) |
| ECOS-F:4 | Domain Model Realisation — `Tranche-4-Domain-Model-Realisation/` | CLOSED · PRESERVED (historical) |
| ECOS-F:5 | Behaviour Invariants — `Tranche-5-Behaviour-Invariants/` | CLOSED · PRESERVED (historical) |
| ECOS-F:6 | Discovery & Query — `Tranche-6-Discovery-Query/` | CLOSED · PRESERVED (historical) |
| ECOS-F:7 | Knowledge Execution Determinations — `Tranche-7-Knowledge-Execution-Determinations/` | CLOSED · PRESERVED (historical) |
| ECOS-F:8 | Understanding Services — `Tranche-8-Understanding-Services/` | CLOSED · PRESERVED (historical) |
| ECOS-F:9 | Re-Evaluation and Lifecycle Services — `Tranche-9-Re-Evaluation-and-Lifecycle-Services/` | CLOSED · PRESERVED (historical) |
| ECOS-F:10 | Platform Surfaces — `Tranche-10-Platform-Surfaces/` | CLOSED · PRESERVED (historical) |
| ECOS-F:11 | Advanced Repository Capabilities — `Tranche-11-Advanced-Repository-Capabilities/` | CLOSED · PRESERVED (historical) |
| ECOS-F:12 | Topology and Knowledge System Architecture — `Tranche-12-Topology-and-Knowledge-System-Architecture/` | CLOSED · PRESERVED (historical; F:12 mandate revision of record) |
| ECOS-F:13 | Integration Hardening and Certification — `Tranche-13-Integration-Hardening-and-Certification/` | CLOSED · PRESERVED (historical; origin of the standing pauses) |
| ECOS-F:14 | Lattice 1.0 Implementation Realisation — `Tranche-14-Lattice-1-0-Implementation-Realisation/` | CLOSED · PRESERVED (historical) |
| ECOS-F:15 | Understanding Realisation — `Tranche-15-Understanding-Realisation/` | **CLOSED → LATTICE REALISED (Proof Of Existence)** — active-tranche.md :20-21; EP-3/EP-4 |
| ECOS-F:16 | Operationalisation & Validation — `Tranche-16-Operationalisation-Validation/` | **CLOSED 2026-12-10 (COMPLETE · ACCEPTED · PRESERVED · RECONCILED · RATIFIED) → UNDERSTANDING OPERATIONALISED** — closure-record.md; INDEX refresh 451; active-tranche.md :34-38 |
| ECOS-F:17 | Applications, Runtime Surfaces & Trust Foundations — `Tranche-17-Applications-Trust/` | **OPEN · ACTIVE — RESUMED FOR GOVERNANCE AND REMAINING-WORK ASSESSMENT** (WS-G OPEN pending final closure; WS-S ACTIVE · uncommenced) |
| Tranche-A | `Tranche-A/` (historical tranche-family records) | Historical, preserved |

Non-tranche record areas at ECOS-F/ (historical, no live state): ECOS-F-4..8 charter packages, ECOS-F-P-01..P-03 (programme planning/DECOR/opening-readiness), POST-7-RESTART, RC-1 baseline alignment review, `state/`, `implementation-architecture/`, `platform-decisions/`, `shared-understanding/`, `adr-convergence/`.

**Inventory observation (honest scope note):** states for F:2..F:14 are recorded as historical/closed per the ratified F:17 preservation-and-transition baseline and tranche-map lineage; this evidence-only assessment did not re-litigate each historical closure (assessment focus per C3/C4 is WS-G, WS-S/F:18 and readiness). No contradiction surfaced during reconciliation.

## 3. ECOS-F:17 workstream inventory (C2 fields per workstream)

### WS-G — Applications & Runtime Surfaces (T17-W1)

| Field | Value |
|---|---|
| Identifier / title | WS-G — Applications & Runtime Surfaces (Proof Of Usability) |
| Original remit | Operational CLI · Developer CLI · Operator Tooling · Knowledge Import/Export/Query · Engram Operations · Administrative Surfaces · Governance Interfaces · Runtime APIs · User-Facing Applications (INDEX ECOS row; WS-G-CHARTER-01) |
| Fugue status | OPEN — pending final Authority closure act |
| Implementation state | COMPLETE — capability realisation accepted (RegistryHub Phase-1, Pathfinder, Synthesis, Synaptic, Relationship Stewardship, Tension Primitive, Relationship Tension, Registry Resolve, Discovery Influence NOT ESTABLISHED·CLOSED, Understanding Tension, Iceberg Preservation Stewardship, Exchange Plane governed transfer, P3 operator surfaces, P5-D design complete / P5-R gated) |
| Acceptance state | ACCEPTED — DP-1..DP-6 ACCEPTED·COMPLETE; AD-DP-1..4 ACCEPTED·COMPLETE; Closure Assessment ACCEPTED (Outcome B); post-baseline preservation COMPLETE (WSG-CLOSE-P1 DISCHARGED; PRES-G1..G10 10/10) |
| Closure state | NOT CLOSED — conditional readiness discharged; final closure act pending with Authority |
| Dependencies | WS-S for trust/identity realisation (routed F:18); Exchange Plane security dependencies (IPD-D10) |
| Remaining deliverables | None implementation-side; final closure recording only |
| Open governance decisions | Final WS-G closure act (Authority); DP-4 priority-concern phase decision (closure/transition); X-5/X-6/G1 PRESERVED·RESERVED |
| Protected-surface restrictions | Lattice certified surfaces; lrv preservation regime (RP-1..RP-5, LC-1..LC-9, AT-1..AT-5); Layer-A admission gate |
| Recommended next action | Authority: issue final WS-G closure act; executor: record closure, no product changes |

### WS-S — Security & Trust (T17-W2)

| Field | Value |
|---|---|
| Identifier / title | WS-S — Security & Trust (Proof Of Trust) |
| Original remit | Trust Fabric · Identity · Authentication · Authorisation · RBAC · Service Trust · Secrets · Keys · Encryption · Federated Trust (INDEX ECOS row; scoping declaration §2) |
| Fugue status | ACTIVE · UNCOMMENCED (no commission issued) |
| Implementation state | NONE — no WS-S realisation exists (verified: no identity/authn/authz code in the accepted Lattice corpus) |
| Acceptance state | N/A — scoping declaration only (AUTHORITY-ECOS-F-15-WS-S-SCOPING-DECLARATION-01) |
| Closure state | NOT CLOSED; **routed to ECOS-F:18** (RATIFICATION-01 SD-2; ECOS-F ownership retained) |
| Dependencies | WS-G outputs (Exchange Plane security requirements IPD-D10; OSSD-D5 trust dependency matrix); FUTURE-DOC-DP-6, DP-10 (F:18) |
| Remaining deliverables | Full WS-S realisation scope (F:18); WS-I per ratified charter (F:18) |
| Open governance decisions | F:18 opening act (Authority-reserved); WS-S commissioning |
| Protected-surface restrictions | No pre-emptive documentation of unimplemented trust behaviour (DP-6 condition); retrofit prevention rule (scoping §5) |
| Recommended next action | None now — remain preserved for ECOS-F:18; do not open F:18 automatically |

## 4. Headline determination

ECOS-F:17 has no outstanding implementation obligation of record. Its two workstreams stand as: **WS-G — everything accepted and preserved, closure recording pending; WS-S — scoping recorded, realisation routed to ECOS-F:18.** The remaining-work picture (EF-D6) is therefore governance-sequencing, not implementation.
