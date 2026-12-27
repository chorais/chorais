# ECOS-F-CLOSE-D1 — Complete Programme and Tranche Instrument Inventory

| Field | Value |
|---|---|
| Deliverable ID | **ECOS-F-CLOSE-D1** |
| Deliverable title | Complete programme and tranche instrument inventory |
| Closure-instrument reference | Instrument 2 §8, deliverable D1 of ECOS-F-CLOSE-D1..D10 |
| Programme | **ECOS** — Ecosystem Expansion |
| Status | **COMPLETE / EVIDENCE-ONLY** |
| Authority instrument | **AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01** (ISSUED / OPERATIVE, EVIDENCE-ONLY) |
| Issuing Authority | figurativelycthulhu |
| Date of record | 2026-12-27 |
| Write scope | This file only (create-only). No other file staged, committed, modified or deleted. |

**Extraction basis:** this deliverable is self-contained and is derived exclusively from the Phase A read-only extraction ledgers produced under the same authority instrument:

1. `.fugue/work/ECOS-F-PROGRAMME-CLOSURE/D-EXTRACT-ECOS-F.md` (421 lines) — primary source (ECOS-F tranche inventory §1, programme-level instrument inventory §2, extraction-completeness note).
2. `.fugue/work/ECOS-F-PROGRAMME-CLOSURE/D-EXTRACT-PRE-F-TRANCHES.md` (187 lines) — pre-F lineage (ECOS-A/B/C/D/CORE/HELLO §1).
3. `.fugue/work/ECOS-F-PROGRAMME-CLOSURE/D-EXTRACT-ECOS-E.md` (187 lines) — ECOS-E inventory (§1).

The underlying extracts are read-verified against `.fugue/history/ECOS-ecosystem-expansion/` (top-level programme records and the full `ECOS-F/` subtree), `.fugue/future/` (root future-concern register, `ecos/`, `fcqr/`, `risks/`), and `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/`. Every claim below is taken from recorded programme records only; nothing is inferred. Where a count is not determinable from records, it is recorded **unknown** and never inferred.

---

## 1. ECOS-F Tranche Ladder of Record

Ladder of record (per `ECOS-F/state/tranche-map-ECOS-F-16-pre-refresh-451-snapshot.md` closure update 2026-11-27 and subsequent records):

**ECOS-F:1 … ECOS-F:7 → ECOS-F:POST-7-RESTART → ECOS-F:8 → ECOS-F:9 → ECOS-F:10 → ECOS-F:11 → ECOS-F:12 (conditional) → ECOS-F:13 → ECOS-F:14 → ECOS-F:15 → ECOS-F:16 → ECOS-F:17 → ECOS-F:18**

### 1.1 Tranche table

Per-tranche uniform-scheme instrument counts for F:1–F:7 are **NOT DETERMINABLE** under the uniform `AUTHORITY-ECOS-F-<N>-*` naming scheme (these tranches predate it; see §6) and are reported as **unknown**, never inferred.

| # | Tranche (identifier as recorded) | Directory (relative to `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`) | Status as recorded | Key closure record path | Uniform-scheme instrument count |
|---|---|---|---|---|---|
| 1 | ECOS-F:1 — "ECOS-F Tranche A — Implementation Delivery (Lattice Record Foundation)" | `Tranche-A/` | CLOSED WITH CONDITIONS (TA-09, 2026-11-19; TA-09A addendum completes work-unit disposition) | `Tranche-A/` (TA-09/TA-10 closure determinations, `reconciliation-report.md`, `session-log.md`, `DECOR.md`) | unknown |
| 2 | ECOS-F:2 | `Tranche-2-Persistence-Portability-Provider-Validation/` | CLOSED | `Tranche-2-*/` (tranche-closure-determination + `closure-record.md`) | unknown |
| 3 | ECOS-F:3 | `Tranche-3-Register-Completion-Knowledge-Model-Derivation/` | CLOSED | `Tranche-3-*/` (tranche-closure-determination + `closure-record.md`) | unknown |
| 4 | ECOS-F:4 | `Tranche-4-Domain-Model-Realisation/` | CLOSED | `Tranche-4-*/` (closure determination; G-2 IC2 final review dir) | unknown |
| 5 | ECOS-F:5 | `Tranche-5-Behaviour-Invariants/` | CLOSED | `Tranche-5-*/` (closure determination + `closure-record.md`) | unknown |
| 6 | ECOS-F:6 | `Tranche-6-Discovery-Query/` | CLOSED | `Tranche-6-*/` (closure determination + `closure-record.md`) | unknown |
| 7 | ECOS-F:7 | `Tranche-7-Knowledge-Execution-Determinations/` | CLOSED (pre-restart era); state preserved as `state/prior-tranche-ECOS-F-7-superseded.md`; restart-era copy separately preserved at `state/prior-tranche-ECOS-F-7-restart-era-superseded.md` | `Tranche-7-*/` (closure determination + `closure-record.md`) | unknown |
| — | ECOS-F:POST-7-RESTART (reconciliation-only tranche, inserted 2026-11-27) | `POST-7-RESTART/` | CLOSED — COMPLETE, ACCEPTED and CLOSED under `AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01` (rulings R-1..R-7; success conditions 5/5 PASS) | `POST-7-RESTART/` (`closure-record.md`, `SUCCESSOR-BOUNDARY-REVIEW-01.md`, `TRANCHE_CLOSE_SUMMARY.md`) | unknown |
| 8 | ECOS-F:8 — Understanding Services on the Certified Registry Architecture | `Tranche-8-Understanding-Services/` | CLOSED · COMPLETE · VALIDATED (2026-11-27); 8 validation challenges forwarded to FCQR | `Tranche-8-Understanding-Services/AUTHORITY-ECOS-F-8-CLOSURE-REVIEW-01.md` | 10 |
| 9 | ECOS-F:9 — Re-Evaluation and Lifecycle Services | `Tranche-9-Re-Evaluation-and-Lifecycle-Services/` | CLOSED · COMPLETE · VALIDATED · M-7 ACHIEVED (2026-11-30); 4 observations forwarded to FCQR | `Tranche-9-Re-Evaluation-and-Lifecycle-Services/AUTHORITY-ECOS-F-9-CLOSURE-REVIEW-01.md` | 17 |
| 10 | ECOS-F:10 — Platform Surfaces | `Tranche-10-Platform-Surfaces/` | CLOSED | `Tranche-10-Platform-Surfaces/AUTHORITY-ECOS-F-10-CLOSURE-REVIEW-01.md` | 17 |
| 11 | ECOS-F:11 — Advanced Repository Capabilities | `Tranche-11-Advanced-Repository-Capabilities/` | CLOSED | `Tranche-11-Advanced-Repository-Capabilities/AUTHORITY-ECOS-F-11-CLOSURE-REVIEW-01.md` | 18 |
| 12 | ECOS-F:12 (conditional) — Topology and Knowledge System Architecture | `Tranche-12-Topology-and-Knowledge-System-Architecture/` | CLOSED; mandate revised under `AUTHORITY-ECOS-F-12-MANDATE-REVISION-01.md`; terminal deferred-concern disposition `ECOS-F-12-8-d3-deferred-concern-disposition.md` | `Tranche-12-Topology-and-Knowledge-System-Architecture/AUTHORITY-ECOS-F-12-CLOSURE-REVIEW-01.md` + top-level `AUTHORITY-ECOS-F-12-MANDATE-REVISION-01.md` | 23 |
| 13 | ECOS-F:13 — Integration Hardening and Certification | `Tranche-13-Integration-Hardening-and-Certification/` | CLOSED (opening under `AUTHORITY-ECOS-F-13-OPENING-01.md` + `AUTHORITY-ECOS-F-13-RATIFICATION-01.md`; deferred concerns reconciled in `ECOS-F-13-1-d5-deferred-concern-reconciliation.md`) | `Tranche-13-Integration-Hardening-and-Certification/` | 8 |
| 14 | ECOS-F:14 — Lattice 1.0 Implementation Realisation | `Tranche-14-Lattice-1-0-Implementation-Realisation/` | CLOSED | `Tranche-14-Lattice-1-0-Implementation-Realisation/AUTHORITY-ECOS-F-14-CLOSURE-REVIEW-01.md` + `AUTHORITY-ECOS-F-14-CLOSURE-DISPOSITION-01.md` | 30 |
| 15 | ECOS-F:15 — Understanding Realisation | `Tranche-15-Understanding-Realisation/` | CLOSED (`AUTHORITY-ECOS-F-15-TRANCHE-CLOSURE-01.md` + closure-record / closure-authority-record / TRANCHE_CLOSURE_REPORT) | `Tranche-15-Understanding-Realisation/` | 277 |
| 16 | ECOS-F:16 — Operationalisation Validation | `Tranche-16-Operationalisation-Validation/` | CLOSED (`AUTHORITY-ECOS-F-16-TRANCHE-CLOSURE-01.md`; LRV2, MPV, WS-F, WS-G chains; governance realignment `AUTHORITY-ECOS-F-16-GOVERNANCE-REALIGNMENT-01.md`) | `Tranche-16-Operationalisation-Validation/` | 64 |
| 17 | ECOS-F:17 — Applications & Trust | `Tranche-17-Applications-Trust/` | CLOSED (final closure + F18 transition; preservation baseline executed) | `AUTHORITY-ECOS-F-17-FINAL-TRANCHE-CLOSURE-AND-F18-TRANSITION-01/` (F17-CL-CLOSURE-REPORT-01, INSTRUMENT-RECORDED-VERBATIM-01) + `AUTHORITY-REVIEW-ECOS-F-17-FINAL-CLOSURE-RECEIPT-01.md` (Tranche-17 dir); preservation baseline: top-level `AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md` | 36 |
| 18 | ECOS-F:18 — Trust Service Registry (milestones F18-0 … F18-5) | `Tranche-18-Trust-Service-Registry/` | CLOSED (F18-5 final acceptance and ECOS-F:18 closure, **2026-12-24**; SEC-013 CLOSED/MITIGATED; seven MEDIUM risk references confirmed CARRIED / NOT WAIVED). Brief entry only — fully reconciled in a prior milestone. | `Tranche-18-Trust-Service-Registry/` (AUTHORITY-ECOS-F-18-* dirs incl. F18-5 FINAL-ACCEPTANCE-AND-ECOS-F-18-CLOSURE); security-risk register: `.fugue/future/risks/LATTICE-F-18-SECURITY.md` (LATTICE-F18-SEC-001..013) | 22 |

### 1.2 Tranche-ladder notes of record

- **ECOS-F:12 "(conditional)" flag is historical.** The ladder of record marks ECOS-F:12 "(conditional)"; its mandate was revised by `AUTHORITY-ECOS-F-12-MANDATE-REVISION-01.md` before execution. The tranche closed; the condition flag is historical.
- **ECOS-F:POST-7-RESTART** is a reconciliation-only tranche inserted 2026-11-27 under `PROGRAMME-RESTART-ECOS-01.md`; closed under `AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01` with rulings R-1..R-7 and success conditions 5/5 PASS.
- **ECOS-F:18** comprises milestones F18-0 … F18-5; CLOSED at F18-5 final acceptance and ECOS-F:18 closure, 2026-12-24. Its concerns are inventoried by the binding register `.fugue/future/risks/LATTICE-F-18-SECURITY.md` (LATTICE-F18-SEC-001..013) with mandatory bidirectional traceability ("Unknown destinations are recorded as `DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED` — never invented"); that register governs and is carried here by pointer.
- **ECOS-F:7 state preservation:** two superseded-state records exist under `ECOS-F/state/` (`prior-tranche-ECOS-F-7-superseded.md`, `prior-tranche-ECOS-F-7-restart-era-superseded.md`) — one for the pre-restart era, one separately preserved for the restart era.

---

## 2. Uniform-Scheme Instrument Counts per Tranche (F:8..F:18)

Counts of files named `AUTHORITY-ECOS-F-<N>-*.md` under `ECOS-F/` (top level + instrument dirs), as recorded in D-EXTRACT-ECOS-F §1.2:

| Tranche | F:8 | F:9 | F:10 | F:11 | F:12 | F:13 | F:14 | F:15 | F:16 | F:17 | F:18 | **Total** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Named instrument files | 10 | 17 | 17 | 18 | 23 | 8 | 30 | 277 | 64 | 36 | 22 | **522** |

Notes of record:

- **ECOS-F:15 dominates** the estate (277 of 522 files) due to the LRV / WS-B/C/D/E commission-and-disposition chains.
- These are **file counts, not distinct authority acts**.
- **F:1–F:7 are not counted**: pre-restart tranches predate the uniform `AUTHORITY-ECOS-F-<N>-*` naming scheme (they use `TA-xx` authority acts, `ECOS-F-<N>-*-authority-act.md` files and Tranche-level closure determinations), so a count under the uniform scheme is **not determinable from naming alone** — recorded as unknown (§6).
- **ECOS-F:POST-7-RESTART**: no uniform-scheme count is recorded in the extraction basis — **unknown**.

---

## 3. Programme-Level Instrument Inventory (`.fugue/history/ECOS-ecosystem-expansion/` top level)

### 3.1 Programme-level files

| File | Type | Relevance to ECOS-F closure (as recorded) |
|---|---|---|
| `programme-charter.md` | Charter | Programme charter; intended outcomes O1–O9 (§3) constrain ECOS-F completion posture |
| `programme-completion-model.md` | Completion model | Authoritative outcome table O1–O9 + acceptance rules AC1/CC1; O5 (four provider domain groups) and O9 (HITL-4 hooks) bear directly on ECOS-F / successor obligations |
| `programme-debt-register.md` | Debt register | Entry-debt §A1–A5, §B1–B18, constraints §C1–C6, §D resolved, forward concerns §E1–E10 — primary concern corpus for the closure |
| `programme-map.md` | Map | Original starting topology ECOS-A…I; records ECOS-F's ORIGINAL remit (Provider Expansion: Knowledge & Content) — superseded by the ratified realignment |
| `AD-ECOS-PROGRAMME-STATUS-01.md` | Advisory determination | GAP-01..GAP-08 non-blocking carry-forwards + external matters (XM8 lockdown refresh, HITL-3 Batch M failures, M5S4A timeouts, repo-wide operational debt) + standing constraints list |
| `AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01.md` | Authority instrument | Ratifies realignment + clarification + status; SD-1/SD-2/SD-3 supersession rulings; ECOS-F:18 routing PRESERVED · ROUTED · NOT CANCELLED · OWNERSHIP RETAINED; preconditions P-1/P-2/P-3; doctrine: **"ECOS-F completes the trust model. ECOS-I consumes and extends the trust model."** |
| `AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01.md` | Authority instrument (ratified 2026-12-11) | Re-interprets ECOS-F as "Knowledge Runtime Realisation" and defines ECOS-G/H/I/J remits |
| `AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-CLARIFICATION-01.md` | Authority instrument | Corrected Routing Model: C-1 closed determination, C-2 RegistryHub Phase-1 COMPLETE, C-3 tension realised; WS-S remains ECOS-F scope; Tranche Completion Rule; open scope preserved (WS-S, P3, P4, Understanding Tension Derivation Surface, DP-1..DP-6) |
| `PROGRAMME-DORMANCY-ECOS-01.md` | Lifecycle instrument (2026-11-22) | ECOS DORMANT at F:7 closure; residual "Lattice Tranche 7:1 uncommitted working state"; 13 ECOS-F standing pauses UNLIFTED; P-CON-01..P-CON-07 binding. **Its topology text conflicts with the ratified realignment** (dormancy text uncorrected, preserved verbatim under the P-3 no-rewrite rule) |
| `PROGRAMME-RESTART-ECOS-01.md` | Lifecycle instrument (2026-11-27) | Restart via R1+R3; opened POST-7-RESTART; 13 pauses carried UNLIFTED; ECOS-G/H/I NOT OPENED; FCQR 29 OPEN / 2 CLOSED at that time; XM8 re-frozen |
| `SINGLE-RESOLUTION-INTERPRETIVE-OBSERVATION.md` | Interpretive observation | Non-binding interpretive consideration (Single Resolution vs Single Chain for O2) — classified **NOT A FUTURE CONCERN** |
| `AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01.md` | Authority instrument | F17 preservation baseline (Chorais SHA d20827f4…, tag `ecos-f17-foundation-preservation-baseline`; Lattice 9528d125…); G-11/G-12 discharged; INDEX refresh 411–450 gap reconciled; RC-1..RC-4 corrections; P5 Service Interfaces blocked by AG-4; WS-S preserved not deferred |

### 3.2 Programme-level directories (top level)

| Directory | Contents (as recorded) | Relevance to ECOS-F closure |
|---|---|---|
| `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/` | 9 records incl. `PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md` and five shared-understanding models | Six authority discussion topics + ADR programme record; establishes ADR boundaries / ordering for ADR-0101..0106 |
| `PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION/` | 15 records D1–D12 + commission | D1–D12 evidence reviews (identity, contract surface, capability, dependency, provenance, security/trust, integrity, governance, configuration, exposure) feeding the ADR track |
| `PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW/` | 1 record: `PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW-01.md` | Inventory and disposition of all 42 ADR-body open questions across ADR-0101..0106 — the authoritative consolidated carry-forward register for plugin-architecture deferrals |
| `ECOS-E-PREPARATORY-EVIDENCE-REVIEW/` | 9 records: commission + D1–D7 | Pre-ECOS-E evidence review; NATOS architecture recorded as a reserved concern; consumed by the ECOS-E opening |
| ADR-0101…ADR-0106 DRAFTING / RATIFICATION dirs | 12 directories | Out of this deliverable's primary scope (other agents cover ECOS-A..E); listed for completeness because their open questions are carried in the Plugin Architecture register |

### 3.3 Adjacent future-register instruments consumed by the closure estate (under `.fugue/future/`)

Recorded by D-EXTRACT-ECOS-F §2 as the programme-level future registers consumed by the closure extraction; listed here for inventory completeness (governed by pointer, not re-enumerated):

| Register | Identifier estate |
|---|---|
| `.fugue/future/future-concern-register.md` | ED-01..ED-34 |
| `.fugue/future/ecos/future-concerns.md` | ED-14 / ED-15 (primary ECOS concerns) + ED-28 (UNESTABLISHED) |
| `.fugue/future/ecos/FUTURE-IPD-iceberg-concerns.md` | FUTURE-IPD-001..006 |
| `.fugue/future/ecos/FUTURE-DOC-wsg-documentation-concerns.md` | DP-1..DP-10 |
| `.fugue/future/ecos/FUTURE-DOC-ECOS-J-DEVELOPER-DOCUMENTATION-01.md` | ECOS-J developer documentation concern (DOC-01..DOC-14 + DM-AC-01..16) |
| `.fugue/future/fcqr/INDEX.md` | FCQR-8-01..08, FCQR-9-01..04, ECOSG-FC-01 |
| `.fugue/future/risks/LATTICE-F-18-SECURITY.md` | LATTICE-F18-SEC-001..013 (binding ECOS-F:18 register) |
| `.fugue/future/gov/ECOS-E-12-concern-records.md` | GC-01…GC-07 (ECOS-E governance handoff, GOV-owned) |
| `.fugue/future/rc/ECOS-E-15-concern-records.md` | RC-E15-1..RC-E15-3 (ECOS-E verification / hardening handoff, RC-owned) |
| `.fugue/future/dx/DX-FC-ABYSS-001-abyss-provider-expansion.md` | DX-FC-ABYSS-001 (ECOS-E successor concern routed to ECOS-F scope) |

---

## 4. ECOS-F Subtree Inventory (directory enumeration, `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`)

All ECOS-F subdirectories, names exactly as recorded in the extraction's enumeration (52 directories listed). Approximately **2,242 markdown records** exist under `ECOS-F/` (extract-basis approximation); this inventory records the instrument-bearing and structure-bearing directories, not every file.

### 4.1 Tranche directories (19)

| Directory | Tranche |
|---|---|
| `Tranche-A/` | ECOS-F:1 |
| `Tranche-2-Persistence-Portability-Provider-Validation/` | ECOS-F:2 |
| `Tranche-3-Register-Completion-Knowledge-Model-Derivation/` | ECOS-F:3 |
| `Tranche-4-Domain-Model-Realisation/` | ECOS-F:4 |
| `Tranche-5-Behaviour-Invariants/` | ECOS-F:5 |
| `Tranche-6-Discovery-Query/` | ECOS-F:6 |
| `Tranche-7-Knowledge-Execution-Determinations/` | ECOS-F:7 |
| `POST-7-RESTART/` | ECOS-F:POST-7-RESTART |
| `Tranche-8-Understanding-Services/` | ECOS-F:8 |
| `Tranche-9-Re-Evaluation-and-Lifecycle-Services/` | ECOS-F:9 |
| `Tranche-10-Platform-Surfaces/` | ECOS-F:10 |
| `Tranche-11-Advanced-Repository-Capabilities/` | ECOS-F:11 |
| `Tranche-12-Topology-and-Knowledge-System-Architecture/` | ECOS-F:12 |
| `Tranche-13-Integration-Hardening-and-Certification/` | ECOS-F:13 |
| `Tranche-14-Lattice-1-0-Implementation-Realisation/` | ECOS-F:14 |
| `Tranche-15-Understanding-Realisation/` | ECOS-F:15 |
| `Tranche-16-Operationalisation-Validation/` | ECOS-F:16 |
| `Tranche-17-Applications-Trust/` | ECOS-F:17 |
| `Tranche-18-Trust-Service-Registry/` | ECOS-F:18 |

### 4.2 ECOS-F:17 / ECOS-F:18 authority directories (18 enumerated)

| Directory | Association |
|---|---|
| `AUTHORITY-ECOS-F-17-FINAL-TRANCHE-CLOSURE-AND-F18-TRANSITION-01/` | F:17 final closure + F18 transition (F17-CL-CLOSURE-REPORT-01, INSTRUMENT-RECORDED-VERBATIM-01) |
| `AUTHORITY-ECOS-F-17-RESUMPTION-AND-GOVERNANCE-RECONCILIATION-01/` | F:17 resumption / governance reconciliation |
| `AUTHORITY-ECOS-F-17-STATE-OF-PLAY-AND-CLOSURE-REMAINDER-ASSESSMENT-01/` | F:17 state of play / closure remainder assessment |
| `AUTHORITY-ECOS-F-17-WSG-FINAL-WORKSTREAM-CLOSURE-01/` | F:17 WSG final workstream closure |
| `AUTHORITY-ECOS-F-18-CLI-CI-SECURITY-FOUNDATION-IMPLEMENTATION-01/` | F:18 |
| `AUTHORITY-ECOS-F-18-CLI-SECURITY-AND-TEST-ISOLATION-ASSESSMENT-01/` | F:18 |
| `AUTHORITY-ECOS-F-18-DISTRIBUTED-REGISTRY-ADR-AND-INTEROPERABILITY-ADDENDUM-01/` | F:18 |
| `AUTHORITY-ECOS-F-18-F18-1-IDENTITY-CREDENTIAL-AND-SERVICE-ACCOUNT-IMPLEMENTATION-01/` | F:18 milestone F18-1 |
| `AUTHORITY-ECOS-F-18-F18-2-CORRECTIVE-ACCEPTANCE-AND-MILESTONE-CLOSURE-01/` | F:18 milestone F18-2 |
| `AUTHORITY-ECOS-F-18-F18-2-DELEGATION-AND-TRUST-FABRIC-IMPLEMENTATION-01/` | F:18 milestone F18-2 |
| `AUTHORITY-ECOS-F-18-F18-2-PASSWORD-VERIFICATION-CORRECTIVE-RELEASE-01/` | F:18 milestone F18-2 |
| `AUTHORITY-ECOS-F-18-F18-3-P5-R-SECURE-SERVICE-FOUNDATION-IMPLEMENTATION-01/` | F:18 milestone F18-3 |
| `AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01/` | F:18 milestone F18-4 |
| `AUTHORITY-ECOS-F-18-F18-5-INTEGRATED-ACCEPTANCE-IMPLEMENTATION-COMMISSION-01/` | F:18 milestone F18-5 |
| `AUTHORITY-ECOS-F-18-MINIMUM-SECURE-SERVICE-CONTRACT-DIRECTION-01/` | F:18 |
| `AUTHORITY-ECOS-F-18-OPENING-01/` | F:18 opening |
| `AUTHORITY-ECOS-F-18-OPENING-ACCEPTANCE-CHECKLIST-01/` | F:18 opening acceptance |
| `AUTHORITY-ECOS-F-18-SECURITY-AND-IDENTITY-ADDENDUM-01/` | F:18 |

**Recorded discrepancy (not resolved here):** the ECOS-F:18 tranche row records "**18 ×** `AUTHORITY-ECOS-F-18-*` dirs incl. F18-5 FINAL-ACCEPTANCE-AND-ECOS-F-18-CLOSURE", while the extraction's directory enumeration lists **14** such directories and does not name the F18-5 FINAL-ACCEPTANCE-AND-ECOS-F-18-CLOSURE directory. Both statements are recorded as stated; the additional directory names are **unknown** from the extraction basis and are not invented. (F:18 is otherwise fully reconciled in a prior milestone via `.fugue/future/risks/LATTICE-F-18-SECURITY.md`.)

### 4.3 Charter-revision / evaluation / planning packages (9)

| Directory | Association |
|---|---|
| `ECOS-F-4-G-2-ic2-final-review/` | F:4 G-2 IC2 final review |
| `ECOS-F-4-charter-revision-package/` | F:4 charter revision |
| `ECOS-F-5-charter-revision-package/` | F:5 charter revision |
| `ECOS-F-6-charter-revision-package/` | F:6 charter revision |
| `ECOS-F-7-charter-evaluation-package/` | F:7 charter evaluation |
| `ECOS-F-8-charter-evaluation-package/` | F:8 charter evaluation |
| `ECOS-F-P-01-programme-completion-planning/` | ECOS-F planning (programme completion planning) |
| `ECOS-F-P-02-programme-decor-reconciliation/` | ECOS-F planning (programme DECOR reconciliation) |
| `ECOS-F-P-03-charter-evaluation-opening-readiness/` | ECOS-F planning (charter evaluation opening readiness) |

### 4.4 Support, review and state directories (6)

| Directory | Recorded contents / role |
|---|---|
| `RC-1-BASELINE-ALIGNMENT-REVIEW/` | RC-1 baseline alignment review (RC-1..RC-4 corrections executed at F17 preservation) |
| `adr-convergence/` | ADR convergence corpus |
| `implementation-architecture/` | Implementation-architecture corpus |
| `platform-decisions/` | Platform-decisions corpus |
| `shared-understanding/` | Shared-understanding model standings (F10-OQ detail authoritative pointer — see §7) |
| `state/` | Programme state records: `tranche-map-ECOS-F-16-pre-refresh-451-snapshot.md`; `prior-tranche-ECOS-F-7-superseded.md`; `prior-tranche-ECOS-F-7-restart-era-superseded.md`; `active-tranche.md`; registry-ecos-row-refresh-*-preservation.md preservation rows (~37 files: refresh 38, 39, 40, 148, 170, 410..451; 411–450 gap reconciled at F17 preservation via refresh-453) |

---

## 5. Pre-F Lineage Inventory Summary

### 5.1 ECOS-A / ECOS-B / ECOS-C / ECOS-D / ECOS-CORE / ECOS-HELLO

Structure of record: **one tranche per directory**, with work units numbered `ECOS-<X>:n` (FM-M2 identifier scheme). ECOS-HELLO is recorded as a **separate programme, not an ECOS tranche** (its own closure scope note states this explicitly); it is included because it sits within the estate and shares the gap-report lineage.

| Directory | Tranche ID (as recorded) | Work units | Status (as recorded) | Closure authority | Closure record path |
|---|---|---|---|---|---|
| `ECOS-A/` | ECOS-A (DECOR anchor DECOR-ECOS.1) — "Stage & Action Semantics Unification" | WU-1..WU-10 + RET-1 | CLOSED 2026-10-19 (plain close, not with variance) | `closure-authority-record.md` | `ECOS-A/closure-record.md` (+ `closure-authority-record.md`, `reconciliation-report.md` §7 routed 14 items, `SUCCESSOR_INPUTS.md`) |
| `ECOS-B/` | ECOS-B (DECOR-ECOS.2) — "Lowering Pipeline Unification" | ECOS-B:1–ECOS-B:6 | CLOSED 2026-10-19 | closure authority recorded | `ECOS-B/SUCCESSOR_INPUTS.md` (6 routed rows); closure records in dir |
| `ECOS-C/` | ECOS-C (DECOR-ECOS.3) — "Registry Unification & Semantic Resolution" | ECOS-C:1–ECOS-C:6:C | CLOSED **WITH RECORDED RESERVATIONS** 2026-10-21 | closure authority recorded | `ECOS-C/SUCCESSOR_INPUTS.md` (7 routed rows + 5 reservations + U-C5-1); `closure-record.md` |
| `ECOS-D/` | ECOS-D (DECOR-ECOS.4) — "Plugin Formalisation 1st Pass" | ECOS-D:1–ECOS-D:7 | CLOSED 2026-10-22 (plain) | closure authority recorded | `ECOS-D/SUCCESSOR_INPUTS.md` (11 routed rows) |
| `ECOS-CORE/` | ECOS-CORE (DECOR-ECOS.5) — "Plugin Foundation Implementation" | CORE-D1–CORE-D7; operates under TIER-3 user-commission charter | CLOSED 2026-11-05 via **AD-ECOS-CORE-CLOSE-01** (SUCCESSFUL) | AD-ECOS-CORE-CLOSE-01 | `ECOS-CORE/SUCCESSOR_INPUTS.md` (S-1..S-10); **no TRANCHE_CLOSURE_REPORT / reconciliation / ratification records present** — session log serves as charter-of-record |
| `ECOS-HELLO/` | ECOS-HELLO — **separate programme, not an ECOS tranche** | EH-01..EH-06 | CLOSED 2026-11-05 via **AD-ECOS-HELLO-CLOSE-01** (SUCCESSFUL) | AD-ECOS-HELLO-CLOSE-01 | `ECOS-HELLO/closure-authority-record.md`, `session-log.md` (only two files in dir) |

Lineage notes of record:

- ECOS-A predates FM-M1 and has **no TRANCHE_OPEN_SUMMARY**; its anchor is the DECOR.
- **No reopening, dormancy, or blocked-closure events exist in any pre-F in-scope directory** (no `TRANCHE_CLOSURE_BLOCKED.md` in ECOS-A/B/C/CORE/D/HELLO; grep-verified). ECOS-A's close review mentions BLOCKED only hypothetically.
- Six ADRs (ADR-0101–0106) were drafted and ratified **tranche-externally** in the ECOS-D→ECOS-CORE gap; ECOS-CORE subsequently implemented all six.
- Programme-level dormancy/restart events post-date these tranches: `PROGRAMME-DORMANCY-ECOS-01` (2026-11-22, after ECOS-F:7) and `PROGRAMME-RESTART-ECOS-01` (2026-11-27, ECOS-F:POST-7-RESTART).
- Per-tranche instrument counts for ECOS-A/B/C/D/CORE/HELLO under any uniform scheme: **unknown** (no uniform scheme applies to this lineage; no count recorded in the extraction basis).

### 5.2 ECOS-E

**Estate:** 234 artefacts in `ECOS-ecosystem-expansion/ECOS-E/`; tranche opened 2026-11-05, closed 2026-11-06. **26 commissioned work units**, each carrying a terminal authority record (per `reconciliation-report.md` §6, class RECORDED each; confidence 45/45 HIGH). The inventory table below reproduces the extraction's work-unit rows (29 rows, including restructured sub-units, the map-update row and the FC directive chain).

| # | Identifier | Title / scope | Terminal record (origin) | Recorded status |
|---|---|---|---|---|
| 1 | ECOS-E:1 | AI provider landscape discovery | `ECOS-E-1-AUTHORITY-CLOSURE-STATEMENT.md` | CLOSED — SUCCESSFUL |
| 2 | ECOS-E:2 | Engine discovery / AI provider object model v1 | `ECOS-E-2-AUTHORITY-CLOSURE-STATEMENT.md` | CLOSED — SUCCESSFUL |
| 3 | ECOS-E:3 | AI provider engine assessment | `ECOS-E-3-AUTHORITY-CLOSURE-STATEMENT.md` | CLOSED — SUCCESSFUL |
| 4 | ECOS-E:4 | Memory provider classification | `ECOS-E-4-AUTHORITY-CLOSURE-STATEMENT.md` | CLOSED — SUCCESSFUL |
| 5 | ECOS-E:5 | Memory provider object model v1 | `ECOS-E-5-AUTHORITY-CLOSURE-STATEMENT.md` | CLOSED — SUCCESSFUL |
| 6 | ECOS-E:6 | Reference AI providers (live validation; FC-001 consumer) | `ECOS-E-6-AUTHORITY-CLOSURE-STATEMENT.md` | CLOSED — SUCCESSFUL |
| 7 | ECOS-E:7 | Memory provider engine assessment (AE-6 retired; AE-7 REMAIN OPEN) | `ECOS-E-7-AUTHORITY-CLOSURE-STATEMENT.md` | CLOSED — SUCCESSFUL |
| 8 | ECOS-E:8 | Tranche map update (E:8 restructured into 8A/8B) | `ECOS-E-8-TRANCHE-MAP-UPDATE.md` | Recorded map update |
| 9 | ECOS-E:8A | Reference memory providers validated | `ECOS-E-8A-AUTHORITY-DISPOSITION.md` | CLOSED — SUCCESSFUL |
| 10 | ECOS-E:8B | Memory scope segmentation (INV-8B-1 answered: Historical Drift) | `ECOS-E-8B-AUTHORITY-CLOSURE-STATEMENT.md` | CLOSED — SUCCESSFUL |
| 11 | ECOS-E:8C | Composition & sharing model (CAND-0112 → ADR-0112) | `ECOS-E-8C-AUTHORITY-DISPOSITION.md` | CLOSED — SUCCESSFUL |
| 12 | ECOS-E:8D | Lifecycle, persistence & recovery model (ADR-0113) | `ECOS-E-8D-AUTHORITY-DISPOSITION.md` | CLOSED — SUCCESSFUL |
| 13 | ECOS-E:8E | Memory boundary realisation & lifecycle implementation | `ECOS-E-8E-AUTHORITY-DISPOSITION.md` | CLOSED — SUCCESSFUL |
| 14 | ECOS-E:8EA | Boundary ownership audit (8E addendum) | `ECOS-E-8EA-AUTHORITY-DISPOSITION.md` / `-DETERMINATION.md` | CLOSED — SUCCESSFUL |
| 15 | ECOS-E-FC-001 | Provider configuration, admissibility & configuration ownership (directive) | `ECOS-E-FC-001-provider-configuration-admissibility-and-configuration-ownership.md` | Directive Status: OPEN in file; answered by E:6; consumed via FC-003A→FC-004B chain (Anomaly A-1) |
| 16 | ECOS-E-FC-002 | Abyss / Memory boundary assessment | `ECOS-E-FC-002-DISPOSITION-AND-SUCCESSOR-ROUTING.md` | BOUNDED — CLOSED FOR ECOS-E; successor concern DX-FC-ABYSS-001 created |
| 17 | ECOS-E-FC-003A | Provider configuration consumption assessment | `ECOS-E-FC-003A-AUTHORITY-DISPOSITION.md` | CLOSED — SUCCESSFUL |
| 18 | ECOS-E-FC-003B | Provider configuration consumption implementation | `ECOS-E-FC-003B-AUTHORITY-CLOSURE-STATEMENT.md` | CLOSED — SUCCESSFUL (CED-21 closed) |
| 19 | ECOS-E-FC-004 | Provider configuration governance (+ directive update: Filtered posture) | `ECOS-E-FC-004-AUTHORITY-CLOSURE-STATEMENT.md`; `ECOS-E-FC-004-DIRECTIVE-UPDATE.md` | CLOSED — SUCCESSFUL (Filtered posture RESERVED) |
| 20 | ECOS-E-FC-004B | Provider configuration governance implementation | `ECOS-E-FC-004B-AUTHORITY-CLOSURE-STATEMENT.md` | CLOSED — SUCCESSFUL (GI-1..GI-5 complete) |
| 21 | ECOS-E-FC-005 | Execution memory boundary assessment (APS-MEM-001 adopted; Addendum A1 location disposition) | `ECOS-E-FC-005-AUTHORITY-CLOSURE-STATEMENT.md`; `ECOS-E-FC-005-MEMORY-BOUNDARY-REPORT-ADDENDUM-A1-LOCATION-DISPOSITION.md` | CLOSED — SUCCESSFUL |
| 22 | ECOS-E-FC-006 | Execution memory & persistence boundary architecture (ADR-0107–0111 ratified) | `ECOS-E-FC-006-AUTHORITY-DISPOSITION.md` | CLOSED — SUCCESSFUL |
| 23 | ECOS-E:9 | Capability governance (ADR-0114 ratified) | `ECOS-E-9-AUTHORITY-DISPOSITION.md` | CLOSED — SUCCESSFUL |
| 24 | ECOS-E:10 | Trust, evidence & evolution governance (P-6 disposition) | `ECOS-E-10-AUTHORITY-DISPOSITION.md`; `ECOS-E-10-P-6-DISPOSITION-REPORT.md` | CLOSED — SUCCESSFUL |
| 25 | ECOS-E:11 | Memory core realisation (35/35) | `ECOS-E-11-AUTHORITY-DISPOSITION.md` | CLOSED — SUCCESSFUL |
| 26 | ECOS-E:12 (+A1) | Governance surfaces (35/35) + governance handoff | `ECOS-E-12-AUTHORITY-DISPOSITION.md`; `ECOS-E-A1-governance-handoff-final-validation-posture.md` | CLOSED — SUCCESSFUL; A1 Status: ACTIVE (ownership transferred to GOV) |
| 27 | ECOS-E:13 | Capability consumption & runtime integration (35/35) | `ECOS-E-13-AUTHORITY-DISPOSITION.md` | CLOSED — SUCCESSFUL |
| 28 | ECOS-E:14 | Trust audit remediation & provider alignment (30/30) | `ECOS-E-14-AUTHORITY-DISPOSITION.md` | CLOSED — SUCCESSFUL |
| 29 | ECOS-E:15 | Programme verification & operational readiness (40/40; 79.0/100 READY WITH FINDINGS) | `ECOS-E-15-AUTHORITY-DISPOSITION.md` | CLOSED — SUCCESSFUL |

**ECOS-E closure authority chain (as recorded):**

- Block (2026-11-06): `TRANCHE_CLOSURE_BLOCKED.md` — Programme Closure Act received and recorded verbatim, but closure NOT effected (mandatory closure-input-contract Tiers 5/6/7 missing; no substitute evidence fabricated; state not retired; tranche map unchanged).
- Resolution instrument: `ECOS-E-CLOSURE-REMEDIATION-AUTHORITY-DIRECTION.md` — four-step remediation: (1) reconcile → (2) ratify → (3) capability assessment → (4) closure re-run consuming the recorded Act.
- Execution: `reconciliation-report.md` (COMPLETE, 45/45 HIGH; Findings A/B/C dispositioned via `ECOS-E-RECONCILIATION-AUTHORITY-DISPOSITIONS.md`) → `ratification-record.md` (RATIFIED FOR CLOSURE; **Closure Blocker RESOLVED**; ownership ratification) → `BATCH_ECOS-E_CAPABILITY_ASSESSMENT.md` (5 Operational / 19 Demonstrated / 1 Implemented / 1 Assessed / 0 Production-Proven; no L4/L5) → closure consumed under `closure-authority-record.md`.
- Resolution status: **RESOLVED** — no BLOCKED concern remains open from this event. (`TRANCHE_CLOSURE_BLOCKED.md` remains in the directory as historical evidence; superseded by ratification; do not re-open.)
- Programme closure act: `ECOS-E-PROGRAMME-CLOSURE-ACT.md` (verbatim, 2026-11-06) — ECOS-E CLOSED; 11 programme outcomes ESTABLISHED; governing corpus ADR-0093 + ADR-0107–0114 valid and unchanged (No ADR Amendment / No Extension / No Successor ADR); operational readiness 79.0/100 READY WITH FINDINGS (deductions are verification/test/tooling hygiene and operational hardening, not architecture defects); ownership: GOV owns GC-01…GC-07; RC owns verification/hardening concerns; programme-level closure (XM8 re-freeze) a separate authority event.

---

## 6. Naming-Uniformity Note

- **F:1–F:7 use non-uniform naming.** These pre-restart tranches predate the uniform `AUTHORITY-ECOS-F-<N>-*` naming scheme; their instruments take the form of `TA-xx` authority acts, `ECOS-F-<N>-*-authority-act.md` files and Tranche-level closure determinations. A per-tranche instrument count under the uniform scheme is therefore **not determinable from records for F:1–F:7** and is reported as **unknown rather than inferred** (D-EXTRACT-ECOS-F §4 anomaly 14).
- **F:8–F:18 use the uniform scheme**; counts are file counts of `AUTHORITY-ECOS-F-<N>-*.md` (§2), not distinct authority acts.
- **ECOS-F:POST-7-RESTART** and the pre-F lineage (ECOS-A/B/C/D/CORE/HELLO, ECOS-E) have no uniform-scheme counts recorded in the extraction basis; recorded as unknown where a count would otherwise be expected.

---

## 7. Extraction-Completeness Note (carried from D-EXTRACT-ECOS-F)

Corpora deliberately **not** re-enumerated item-by-item in the extraction — cited by pointer rather than re-enumeration — and carried here by the same pointers:

| Corpus | Authoritative pointer |
|---|---|
| (a) ECOS-F:18 concerns | `.fugue/future/risks/LATTICE-F-18-SECURITY.md` (LATTICE-F18-SEC-001..013; binding register with mandatory bidirectional traceability) |
| (b) ECOS-F:13 item-level deferred concerns | `Tranche-13-Integration-Hardening-and-Certification/ECOS-F-13-1-d5-deferred-concern-reconciliation.md` |
| (c) The 34 plugin-architecture open questions | `PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW/PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW-01.md` |
| (d) Shared-understanding model standings (F10-OQ detail) | `ECOS-F/shared-understanding/` models |

Per the extraction: every other concern class found in the read corpus is rowed in its Section 3; this inventory carries those pointers forward unchanged.

---

## 8. Inventory Observations and Recorded Unknowns

| # | Observation | Record basis |
|---|---|---|
| 1 | F:1–F:7 per-tranche uniform-scheme instrument counts: **unknown** (non-uniform naming predating the scheme; never inferred). | D-EXTRACT-ECOS-F §1.2, §4 item 14 |
| 2 | ECOS-F:POST-7-RESTART uniform-scheme instrument count: **unknown** (no count recorded in the extraction basis). | D-EXTRACT-ECOS-F §1.1 (no count given) |
| 3 | F18 authority directories: tranche row records **18 ×** `AUTHORITY-ECOS-F-18-*` dirs; the extraction's enumeration lists **14**. Both recorded as stated; the additional directory names are unknown and are not invented. | D-EXTRACT-ECOS-F §1.1 row 18 vs §1 enumeration |
| 4 | Total markdown records under `ECOS-F/`: **approximately 2,242** (extract-basis approximation; inventories the concern-bearing instruments and registers, not every file). | D-EXTRACT-ECOS-F extraction-basis note |
| 5 | Pre-F lineage (ECOS-A/B/C/D/CORE/HELLO) and ECOS-E: no uniform-scheme instrument counts recorded; ECOS-E estate recorded as **234 artefacts / 26 commissioned work units**. | D-EXTRACT-PRE-F-TRANCHES §1; D-EXTRACT-ECOS-E §1 |
| 6 | ADR-0101…ADR-0106 DRAFTING/RATIFICATION directories (12) sit at the programme top level but are out of this deliverable's primary scope (covered by other agents for ECOS-A..E); listed for completeness. | D-EXTRACT-ECOS-F §1.3 |
| 7 | ECOS-F:12's "(conditional)" ladder flag is historical; mandate revised by `AUTHORITY-ECOS-F-12-MANDATE-REVISION-01.md` before execution; tranche closed. | D-EXTRACT-ECOS-F §1.1, §4 item 15 |
| 8 | ECOS-F:18 CLOSED 2026-12-24 (F18-5 final acceptance); concerns governed by pointer to `.fugue/future/risks/LATTICE-F-18-SECURITY.md`. | D-EXTRACT-ECOS-F §1.1, §3.16 |

---

*ECOS-F-CLOSE-D1 — complete. Self-contained; derived exclusively from the Phase A extraction ledgers cited in the header. No record, path or count invented; unknowns recorded as unknown. This file is the only artefact written.*

Zed (FM-M7 Fugue-Fast)
