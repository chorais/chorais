# ECOS-F-CLOSE-D3 — Current Future-Concern Inventory

| Field | Value |
|---|---|
| Deliverable ID | ECOS-F-CLOSE-D3 |
| Deliverable | Current future-concern inventory (Instrument 2 §8) |
| Programme | ECOS — Ecosystem Expansion (`.fugue/history/ECOS-ecosystem-expansion/`) |
| Programme posture of record | ECOS programme OPEN · INTER-TRANCHE — ECOS-F:18 ACCEPTED GREEN AND CLOSED 2026-12-24 (refresh 495); STOP pending next authority commission. ECOS-G/H/I/J NOT OPENED / NOT CHARTERED. ECOS-F19 NOT OPENED. |
| Authority instrument | `AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01` — ISSUED / OPERATIVE |
| Status | EVIDENCE-ONLY — read-only snapshot; no register mutated, no destination invented, no disposition upgraded |
| Extraction basis | `.fugue/work/ECOS-F-PROGRAMME-CLOSURE/D-EXTRACT-FUTURE-REGISTERS.md` (primary; governs), `.fugue/work/ECOS-F-PROGRAMME-CLOSURE/D-EXTRACT-ECOS-F.md`, `D-EXTRACT-PRE-F-TRANCHES.md`, `D-EXTRACT-ECOS-E.md` |
| Snapshot posture | Self-contained snapshot of the live future-concern estate as of programme closure. This document does not require the reader to open any live register to reconstruct the estate. |

**Classification vocabulary (exact):** CLOSED / EVIDENCED · OPEN / ALLOCATED · OPEN / DESTINATION PENDING · CARRIED / ALLOCATED · BLOCKED · DUPLICATE / LINKED · SUPERSEDED · NOT A FUTURE CONCERN. Where a register records its own disposition label (e.g. "RETIRED — SUBSTANTIALLY EXPLAINED", "UNESTABLISHED — held"), that label is reported verbatim alongside the classification.

---

## 1. Namespace census

| Namespace | Range / count | Owner of record |
|---|---|---|
| ED- | ED-01..ED-34 (34) | `.fugue/future/future-concern-register.md` (master register; canonical owner) |
| GC- | GC-01..GC-07 (7) | `.fugue/future/gov/` (gov view authoritative; ECOS-E-12 lineage) |
| RC-E15- | RC-E15-1..RC-E15-3 (3) | `.fugue/future/rc/` (rc view authoritative; ECOS-E-15 lineage) |
| DX-FC- | DX-FC-ABYSS-001, DX-FC-CHAOS-01, DX-FC-STRESS-01 (3) | `.fugue/future/dx/` (separate record files; dx index lists only ED records) |
| FM-M6-CANDIDATE | 1 standalone record | `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md` |
| ECOSG-FC-01 | 1 (FCQR Stream H) | `.fugue/future/fcqr/INDEX.md` |
| DA-FC- / R- / FCQR-8- / FCQR-9- | FCQR register (see §4) | `.fugue/future/fcqr/` |
| SEC- | SEC-001..SEC-013 (13) | `.fugue/future/risks/LATTICE-F-18-SECURITY.md` |

All namespaces are disjoint. **Duplicates: 0** (verified by the extraction; see §8 for the FC-2 near-collision note, which is not a duplicate).

---

## 2. Master register — ED-01..ED-34 (`.fugue/future/future-concern-register.md`)

The master register is the canonical record of the Strategic-Review evidence-disposition estate; every ED record is the owner of record and the per-directory views (§3) are consumption audiences whose referencing is the recorded reciprocal direction. ED-01..ED-24 derive canonically from the 72 CF/EP/UP/SU/SF Strategic-Review records (24 CF · 14 EP · 12 UP · 10 SU · 12 SF) via the programme-mapping register. ED-24 carries PO-01..24, ST-01..08, ME-01..06 and AB-01..08 by canonical containers.

| ID | Title / subject | Category | Disposition | Destination | Security linkage | Reciprocal reference |
|---|---|---|---|---|---|---|
| ED-01 | Architectural identity & the execution boundary (project/product identity, runtime substitution) | DX | OPEN — live | DX (dx/future-concerns.md primary) | none | Yes — dx index primary |
| ED-02 | Registry hub role & boundaries (domain authority, admission, participation scope) | ECOS | OPEN — live | ECOS (ecos view primary) | none | Yes — ecos view primary; gov cross |
| ED-03 | Provider selection / binding / invocation (resolution, transport, causal execution) | ECOS | OPEN — live | ECOS primary; DX cross | none | Yes — ecos primary; dx/gov cross |
| ED-04 | Replay & governance input (approval, policy/backend/history/lifetime scope) | GOV | OPEN — live | GOV (gov view primary) | none | Yes — gov primary |
| ED-05 | Runtime neutrality / complete portable execution | RC | OPEN — live | RC (rc view primary) | none | Yes — rc primary |
| ED-06 | Independent conformance chain (whole declared chain, equality) | RC | OPEN — live | RC primary | none | Yes — rc primary |
| ED-07 | Execution/governance equivalence (hidden inherited semantics) | RC | OPEN — live | RC primary | none | Yes — rc primary |
| ED-08 | Determinism, identity & aggregate equality (comparator/role/bytes/seeds/version) | RC | OPEN — live | RC primary | none | Yes — rc primary |
| ED-09 | Comparator / equality evidence | RC | OPEN — live | RC primary | none | Yes — rc primary |
| ED-10 | Runtime / governance input determinism | RC | OPEN — live | RC primary | none | Yes — rc primary |
| ED-11 | Replay retrieval / commitment / comparator / approval distinctions | GOV | OPEN — live | GOV primary | none | Yes — gov primary |
| ED-12 | Replay/governance equivalence (input/lifetime relations) | GOV | OPEN — live | GOV primary | none | Yes — gov primary |
| ED-13 | Authority interpretation & memory (approval vs equivalence) | GOV | OPEN — live | GOV primary | none | Yes — gov primary |
| ED-14 | Federation / resolution interoperability (selection, binding, transport) | ECOS | OPEN — live | ECOS primary | none | Yes — ecos primary; rc/dx cross |
| ED-15 | Registry / participant / host boundaries | ECOS | OPEN — live | ECOS primary | none | Yes — ecos primary; gov cross |
| ED-16 | Evidence sufficiency / reference readiness | RC | OPEN — live | RC primary | none | Yes — rc primary |
| ED-17 | Constitutional-reference role (complete role declaration) | RC | OPEN — live | RC primary | none | Yes — rc primary |
| ED-18 | Compliance / stability / complete-validation closure claims | RC | OPEN — live | RC primary | none | Yes — rc primary |
| ED-19 | Adverse-evidence retention (historical erasure prohibition) | RC | OPEN — live | RC primary; DX cross | none | Yes — rc primary; dx cross |
| ED-20 | Comprehension / adoption evidence (rubric vs external observation) | DX | OPEN — live | DX primary | none | Yes — dx primary; gov cross |
| ED-21 | Operational / enterprise outcomes | DX | OPEN — live | DX primary | none | Yes — dx primary |
| ED-22 | Authority interpretation & inherited allocation (source ranks preserved) | GOV | OPEN — live | GOV primary | none | Yes — gov primary; dx cross |
| ED-23 | Inherited allocation / original source ranks & routes | GOV | OPEN — live | GOV primary | none | Yes — gov primary; ecos/dx cross |
| ED-24 | Canonical container registry (carries PO-01..24, ST-01..08, ME-01..06, AB-01..08 by canonical containers) | RC | OPEN — live | RC primary; cross-cutting (all views cross-reference) | none | Yes — rc primary; every directory view cross-references |
| ED-25 | Unestablished meaning (complete constitutional-reference role dependency) | UNESTABLISHED | UNESTABLISHED — held | UNESTABLISHED; no valid allocated programme; never allocated; no release | none | Yes — unestablished view (holding table) |
| ED-26 | Unestablished meaning (equality/procedure dependency) | UNESTABLISHED | UNESTABLISHED — held | UNESTABLISHED; never allocated; no release | none | Yes — unestablished view |
| ED-27 | Unestablished meaning (authority-interpretation dependency) | UNESTABLISHED | UNESTABLISHED — held | UNESTABLISHED; never allocated; no release | none | Yes — unestablished view |
| ED-28 | Unestablished meaning (taxonomy / reserved composition dependency) | UNESTABLISHED | UNESTABLISHED — held | UNESTABLISHED; never allocated; no release; ecos view explicitly records it stays UNESTABLISHED | none | Yes — unestablished view; ecos view note |
| ED-29 | Registry Family Federation Model | Legacy | RETIRED — SUBSTANTIALLY EXPLAINED (AD-PRR-01-01 §4) | Residue → Families ADR scope (ADR-FAM-01/02, Wave lineage); destination record says ECOS-F Part Two, release **Unassigned** (see ECOS-F-CLOSE-D9.md) | SEC-001 (TM4-08), SEC-002 (TM4-10), SEC-006 (anti-entropy), SEC-007 (conflict-resolution) — additive cross-reference note added 2026-12-24 | Risk-register backlinks ADDED; ED-29 record carries the additive note — reciprocal COMPLETE |
| ED-30 | Registry Identity / Addressability / Resolution | Legacy | RETIRED — PARTIALLY RESOLVED (AD-PRR-01-01 §5) | Residue → ADR-ID-01 / ADR-ADDR-01 / ADR-RES-01 (Families Wave 1); release Unassigned | none | Yes — residue routed to named ADR records |
| ED-31 | Stimulus Surface / Reinforcement / Memory Telemetry | Legacy | OPEN — FUTURE CONCERN (Unresolved, Not Scheduled) | "ECOS-F Part Two"; release **Unassigned** — no separate successor record exists (see ECOS-F-CLOSE-D9.md) | none | Destination record is the register itself — no separate successor record exists |
| ED-32 | Chorais / Lattice Event Model Consolidation | Legacy | OPEN — FUTURE CONCERN (cross-part) | Cross-part; release **Unassigned** — no separate successor record exists (see ECOS-F-CLOSE-D9.md) | none | No separate successor record exists |
| ED-33 | Registry Precedence-Overlay Reconciliation | Legacy | RETIRED — DISCHARGED (AD-ADR-RES-02-SUBMISSION-01 §17, via ADR-0154) | Discharged; ADR-0154 is the disposition record | none | Yes — discharged via named ADR |
| ED-34 | Confidence Recommendation Carriage Hardening | RC | OPEN — FUTURE CONCERN (Unresolved, Not Scheduled) | RC consumer (booked into rc view 2026-12-11) + POST-1.0 horizon (ECH-02); negative determination of record (recommendations remain optional) | none | Yes — rc view records the booking; post-1.0 lists ECH-02 |

**Master-register posture totals:** 34 entries — 24 canonical OPEN consumption records (ED-01..24) · 3 legacy OPEN (ED-31, ED-32, ED-34) · 3 RETIRED (ED-29, ED-30, ED-33) · 4 UNESTABLISHED holding (ED-25..28).

**ED-29 security-note detail:** the ED-29 historical record was not rewritten; the 2026-12-24 additive cross-reference note (SEC-001/002/006/007) preserves original content — additive recording per the register's mutation discipline (CLOSE-AC-13: no historical Authority record rewritten; all recordings additive).

---

## 3. Per-directory concern records (`.fugue/future/{ecos,unestablished,gov,rc,dx,post-1.0}/` plus standalone)

Each directory view is a consumption audience over the master register plus locally registered concerns. "Primary" = view-specific concern; "cross" = ED records the view consumes as secondary audience.

### 3.1 ecos/ (`ecos/future-concerns.md`)

- **Primary:** ED-14 (federation/resolution interoperability), ED-15 (registry/participant/host boundaries).
- **Cross-consumption:** ED-01, ED-02, ED-03, ED-05, ED-07, ED-10, ED-20, ED-21, ED-23, ED-24.
- **Explicitly held:** ED-28 remains UNESTABLISHED — the ecos view does not allocate it.
- No ECOS-local concern IDs (GC / RC-E15 / DX-FC namespaces belong to other directories).

### 3.2 unestablished/ (`unestablished/future-concerns.md`)

- **Holding table:** ED-25, ED-26, ED-27, ED-28 — all UNESTABLISHED, no valid allocated programme, never allocated, no release. Conditional consumption via TOC-HOLD-01 (`tranche-opening-constraints.md`; TOC-RC-01..06, TOC-GOV-01..03, TOC-ECOS-01..02, TOC-DX-02, TOC-HOLD-01; 88 ED-classification rows). Recorded intentionally — held by design, not orphaned.
- **Security-risk holding note (2026-12-24):** the view hosts the backlink condition for the security risks whose destinations are UNASSIGNED — SEC-003, SEC-004, SEC-005, SEC-008, SEC-009, SEC-010, SEC-011, all recorded with **"backlink condition remains OPEN"**; plus SEC-013 — **CLOSED / MITIGATED / AUTHORITY ACCEPTED 2026-12-24**, holding-note condition TERMINATED (no successor required). This is the permitted destination per ADDENDUM 01 §3 of the F18-5 instrument package — **no destination was invented.**

### 3.3 gov/ (`gov/future-concerns.md`, `gov/ECOS-E-12-concern-records.md`)

- **Primary (ED):** ED-02, ED-03, ED-04, ED-11, ED-12, ED-13, ED-22, ED-23.
- **Cross:** ED-01, ED-05, ED-08, ED-09, ED-10, ED-15, ED-17, ED-18, ED-20, ED-24.
- **Locally registered — GC-01..GC-07** (capability trust / verification / maturity / compliance / admissibility / certification / provider governance), all disposition **"Registered — not commissioned"**; GOV category lineage distinct from ED-*. GC-06 is explicitly sequenced to begin only after deployment ownership exists. Registered from the ECOS-E-12 concern records (ECOS-E tranche closure forwarded them to the GOV future-concern domain, severing dependence on ECOS-E successor tranches); ownership ratified at ECOS-E closure (ratification-record.md Ownership Ratification).

### 3.4 rc/ (`rc/future-concerns.md`, `rc/ECOS-E-15-concern-records.md`)

- **Primary (ED):** ED-05, ED-06, ED-07, ED-08, ED-09, ED-10, ED-16, ED-17, ED-18, ED-19, ED-24.
- **Cross:** ED-04, ED-11, ED-12, ED-13, ED-14, ED-15, ED-23.
- **ED-34:** booked into this view 2026-12-11 (confidence recommendation carriage hardening; negative determination of record — recommendations remain optional).
- **Locally registered — RC-E15-1, RC-E15-2, RC-E15-3** (file-path provider carriage; test-corpus hardening; harness reliability incl. ruff/canon-status), all **"Registered — not commissioned"**, disjoint from the ED namespace. Registered from the ECOS-E-15 concern records; ownership ratified at ECOS-E closure ("ECOS-E identified the concerns, RC owns future remediation").

### 3.5 dx/ (`dx/future-concerns.md`, plus records DX-FC-ABYSS-001, DX-FC-CHAOS-01, DX-FC-STRESS-01)

- **dx/future-concerns.md index — Primary:** ED-01, ED-20, ED-21. **Cross:** ED-03, ED-14, ED-19, ED-22, ED-23, ED-24.
- **DX-FC-ABYSS-001** — OPEN — origin ECOS-E-FC-002 (ECOS-E lineage; explicitly *not* absorbed by the FCQR register). Abyss provider expansion: can Abyss support multiple storage-provider implementations behind stable `abyss://`? Destination: DX (this directory). This is the most direct ECOS-E→ECOS-F-routed obligation lineage; its current live state is OPEN / ALLOCATED to the DX directory.
- **DX-FC-CHAOS-01** — OPEN — origin AD-AL4-CLOSE-01 (DEMO-ALIGNMENT lineage). Destination: DX.
- **DX-FC-STRESS-01** — OPEN — same origin (AD-AL4-CLOSE-01). Destination: DX.
- CHAOS-01 and STRESS-01 are the detailed records behind FCQR register items AD-FC-01/AD-FC-02 (FCQR INDEX adjacent-records section) — reciprocal reference recorded there.
- Known cosmetic inconsistency (informational, no mutation performed): the dx/future-concerns.md index itself lists only ED records; the DX-FC-* records are separate files referenced by the FCQR INDEX, not by the dx index.

### 3.6 post-1.0/ (`post-1.0/future-concerns.md`)

- **Horizon view only — NOT an owner.** Lists ED-05, ED-06, ED-07, ED-09, ED-10, ED-11, ED-12, ED-13, ED-15, ED-19, ED-21, ED-24, plus **ED-34 as ECH-02**.
- No locally registered concerns; no ownership transferred by listing.

### 3.7 Standalone — FM-M6-CANDIDATE (`future/FM-M6-CANDIDATE-project-scope-future-concern.md`)

- **Status: CONSUMED-BY-FM-M8** for work-state and tranche-lifecycle scope (ADDENDUM 02, `AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01` §4/§5; disposition record RAT-D3) **+ RESIDUAL FUTURE CONCERN preserved in this record** (Project Scope as first-class model; Themes; project-level ownership for cross-cutting outputs; cross-cutting ADR representation; project-level provenance/discovery surfaces).
- Recorded; do not pursue pending the Recommended Future Trigger. Per the disposition's anti-duplication instruction the residual scope is deliberately held in the FM-M6 record itself — **no covering future concern exists elsewhere.** Design inputs (D-ACT-1 evidence, WR-D1..D12) linked by ADDENDUM 01.
- Live classification: CARRIED / ALLOCATED (residual held in-record by design; consumption of the work-state/tranche-lifecycle scope is CLOSED / EVIDENCED by FM-M8 ratification).

### 3.8 ECOSG-FC-01 (FCQR Stream H) — ECOS-G NOT OPENED

- **ECOSG-FC-01** — structured provider-content binding (hosted structured-input carriage F-4 consolidated into the same single-point concern) — entered FCQR Stream H 2026-12-16 by authority direction.
- **Destination ECOS-G NOT OPENED**; the entry confers no implementation authority; language-level changes route via the Chord language-evolution path (RC-WS3C-2 family).
- Live classification: OPEN / ALLOCATED (recorded FCQR candidate whose named successor programme is NOT OPENED / NOT CHARTERED). It is counted as a live directory-local concern; it is NOT absorbed by the ECOS-F closure (see ECOS-F-CLOSE-D4.md §12).

---

## 4. FCQR state (`.fugue/future/fcqr/INDEX.md`, `fcqr/FCQR-CURRENT-STATE.md`)

### 4.1 Streams A–H summary

- **Register structure:** Streams A–H. Base briefing 2026-11-25: **31 numbered DA-FC concerns + §B family; 29 OPEN / 2 CLOSED** (DA-FC-13, DA-FC-17).
- **Cycles:** **FCQR-1 COMPLETE**; **Opening Cycle COMPLETE · RATIFIED** (AD-FCQR-CYCLE-CLOSE-01); XM8 re-freeze complete (frozen digest `c9561e06…` supersedes `72586f2b…`).
- **Adjacent records (not superseded by the FCQR):** DX-FC records behind AD-FC-01/02; DX-FC-ABYSS-001 independent (ECOS-E lineage); the Strategic-Review ED register is a separate record family.
- **Historical note:** FCQR-CURRENT-STATE-AUTHORITY-RECEIPT (2026-11-25) recorded ECOS as OPEN · DORMANT with dormancy markers authoritative — superseded by the 2026-11-27 restart and subsequent F:8..F:18 execution. Closure evidence citations use the dated FCQR-CURRENT-STATE record, not the receipt.

### 4.2 FCQR-8-01..08 — tranche-closure forwarding cycle (2026-11-27, from ECOS-F:8 closure `AUTHORITY-ECOS-F-8-CLOSURE-REVIEW-01` §5 — validation challenges VL-9..12, VL-20..23)

| ID | Destination | Live classification |
|---|---|---|
| FCQR-8-01 | POST-1.0 (Replay Assurance Programme) | OPEN / ALLOCATED |
| FCQR-8-02 | POST-1.0 (Certification / Security Assurance) | OPEN / ALLOCATED |
| FCQR-8-03 | ECOS-F:9 (Future Provider Evolution) — executed | CLOSED / EVIDENCED (consumed) |
| FCQR-8-04 | DX | OPEN / ALLOCATED |
| FCQR-8-05 | RC | OPEN / ALLOCATED |
| FCQR-8-06 | GOV | OPEN / ALLOCATED |
| FCQR-8-07 | POST-1.0 | OPEN / ALLOCATED |
| FCQR-8-08 | RC | OPEN / ALLOCATED |

### 4.3 FCQR-9-01..04 — tranche-closure forwarding cycle (2026-11-30, from ECOS-F:9 closure `AUTHORITY-ECOS-F-9-CLOSURE-REVIEW-01` §4 — observations O-1..O-4)

| ID | Destination | Live classification |
|---|---|---|
| FCQR-9-01 | POST-1.0 (Assurance — Digest-Depth) | OPEN / ALLOCATED |
| FCQR-9-02 | RC (Lifecycle Assurance — Degenerate Monotonic Reconstruction Hardening) | OPEN / ALLOCATED |
| FCQR-9-03 | GOV (Documentation Governance) | OPEN / ALLOCATED |
| FCQR-9-04 | POST-1.0 (Replay Assurance) | OPEN / ALLOCATED |

### 4.4 Stream G addendum rows (through 2026-12-22) — OPEN rows

| Row | Concern | Status |
|---|---|---|
| R-13/14/15/16… | RC-WS4-1/4/5/6 | OPEN |
| R-17 | RC-WS5A-TOOL-BINDING-01 | OPEN |
| — | RC-FCP-1 (split A/B) | OPEN |
| R-27 | (as recorded) | OPEN |
| R-29 | RC-WS5C-STAGE-MODEL-PROVENANCE-01 | OPEN |
| R-30 | RC-WS5C-PROVIDER-IDENTITY-REPRESENTATION-01 | OPEN |
| — | C-8a | **OPEN — REQUIRED FOR WS-3** |
| — | C-8b | **OPEN — REQUIRED FOR WS-3** |
| — | RC-WS3D-1, RC-WS3C-2/3, RC-SUTARTI-1, RC-CLI-A16-1, RC-I11-1, RC-P4-1 | OPEN |
| R-31 | RC-WSLE-BRANCH-GOTO-01 | OPEN / DEFERRED |
| **R-32** (Stream G row 20) | RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY | **OPEN / DEFERRED — MEDIUM — deadline: "ECOS programme completion"** ← direct ECOS-F closure relevance |

**Stream G rows CLOSED of record:** R-28 (RC-WS5C-CLUSTER-MULTIPLICITY-01 — CLOSED 2026-12-17); C-7b (CLOSED 2026-12-16).

**Stream G prospective ECOS-J destination intents (recorded destination intents inside FCQR rows, not charter records):** RC-I11-1 and RC-P4-1 → "ECOS-J Plugin Formalisation"; RC-WS4-1 and RC-WS3C-2 → "ECOS-J consultation".

### 4.5 R-32 — the direct ECOS-F closure dependency

- **R-32 (Stream G row 20), RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY — OPEN / DEFERRED, MEDIUM, deadline "ECOS programme completion".**
- The deadline is **NOT reached**: the ECOS programme remains OPEN · INTER-TRANCHE. ECOS-F programme closure is not ECOS programme completion — the ECOS programme record survives this closure with successor programmes ECOS-G/H/I/J NOT OPENED / NOT CHARTERED.
- R-32 therefore **stays OPEN / DEFERRED, FCQR-owned**, and is **explicitly NOT consumed by this closure**. Its disposition is recorded visibly in ECOS-F-CLOSE-D4.md §5 (never by silence). No FCQR mutation is performed by this EVIDENCE-ONLY deliverable.

### 4.6 C-8a / C-8b — REQUIRED FOR WS-3

- C-8a and C-8b are both OPEN and both **REQUIRED FOR WS-3**. WS-3 belongs to CHORAIS-MVP-ER (CLOSED with qualifications). Closure verification must confirm no orphan linkage between the WS-3 requirement markers and the closed MVP programme; the rows themselves remain FCQR-owned and OPEN / ALLOCATED.

### 4.7 Pending FCQR events and queued state

- **NEXT AUTHORITY EVENT on file:** REGISTRY-ARCHITECTURE-01 (or explicit alternative authority opening act) — readiness READY, no blocker (ratified AD-FCQR-CYCLE-CLOSE-01). Queued P1 concerns: **GOV-DEBT-1 REVIEW → DA-FC-14**.
- **Standing recommendation (REGISTRY-ARCHITECTURE-01 or ECOS planning): recorded but UNADOPTED.** It is external to ECOS-F closure debt and is recorded here so it is neither adopted nor silently attributed to ECOS-F.
- These events are FCQR-owned forward state; ECOS-F closure neither adopts nor executes them.

---

## 5. Security-risk register summary (`.fugue/future/risks/LATTICE-F-18-SECURITY.md`)

The binding F18 security-risk register — established as a binding F18-5 deliverable at refresh 491 (2026-12-24); instrument ADDENDUM 01 (`AUTHORITY-ECOS-F-18-F18-5-SECURITY-RISK-REGISTER-AND-FUTURE-CONCERN-CROSS-REFERENCE-01`). 13 entries. "Backlink" = whether the destination record references the risk (bidirectional reference). The register **remains binding for successor governance**; unassigned destinations **remain AUTHORITY DETERMINATION REQUIRED**. (Full reconciliation is ECOS-F-CLOSE-D6.md's subject; this section is the inventory summary.)

| Risk ID | Title / subject | Residual severity | Disposition | Destination | Backlink status |
|---|---|---|---|---|---|
| SEC-001 | TM4-08 — cross-node principal confusion | **MEDIUM** | CARRIED (NOT reduced to LOW; retained at F18-4 and re-affirmed at F18-5) | ED-29 (Registry Family Federation Model residue) | **ADDED** — ED-29 additive cross-reference note 2026-12-24; reciprocal COMPLETE |
| SEC-002 | TM4-10 — partition-induced stale trust | **MEDIUM** | CARRIED (NOT reduced to LOW) | ED-29 | **ADDED** — reciprocal COMPLETE |
| SEC-003 | CI-SEC-01..12 — CI security controls | LOW | SPEC-BOUND (accepted as reconciled, NOT certified as running CI controls) | **DESTINATION UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (PENDING) | Held in unestablished holding note — **backlink condition OPEN** |
| SEC-004 | Production transport / external exposure | MEDIUM | DEFERRED (not authorised by F18 acceptance) | **DESTINATION UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (PENDING) | Holding note — **backlink condition OPEN** |
| SEC-005 | Production enrolment / attestation | MEDIUM | DEFERRED | **DESTINATION UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (PENDING) | Holding note — **backlink condition OPEN** |
| SEC-006 | Anti-entropy scheduling expansion | LOW | DEFERRED | ED-29 | **ADDED** — reciprocal COMPLETE |
| SEC-007 | Conflict-resolution expansion | LOW | DEFERRED | ED-29 | **ADDED** — reciprocal COMPLETE |
| SEC-008 | Production rate limits / quotas | LOW | DEFERRED | **DESTINATION UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (PENDING) | Holding note — **backlink condition OPEN** |
| SEC-009 | Cross-node provenance enrichment (record integrity ≠ provenance) | LOW | CARRIED | **DESTINATION UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (PENDING) | Holding note — **backlink condition OPEN** |
| SEC-010 | Production federation controls | **HIGH** | NOT IMPLEMENTED / SUCCESSOR-REQUIRED | Candidate ECOS-G — **NOT CHARTERED** (PENDING) | Holding note — **backlink condition OPEN** |
| SEC-011 | Record-level publisher authenticity (SHA-256 = integrity only, never authenticity) | MEDIUM | CARRIED | **DESTINATION UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (PENDING) | Holding note — **backlink condition OPEN** |
| SEC-012 | Standing AB-3 exclusion-plane condition (TestAbsenceGoldenEstate) | LOW | CARRIED / NOT WAIVED (cross-reference only — the AB-3 disposition record is the owner; no new destination created) | Cross-reference to existing AB-3 disposition | N/A — cross-reference only; AB-3 carried unwaived through F18 closure (refresh 495: "AB-3 CARRIED / NOT WAIVED") |
| SEC-013 | Duplicate republication idempotency (distregistry Publish) | LOW | **CLOSED / MITIGATED / AUTHORITY ACCEPTED** 2026-12-24 (closure instrument §3, refresh 495); corrective implementation of record lattice `e41f5ad` | Closure instrument; holding-note condition TERMINATED (no successor required) | **RESOLVED BY CLOSURE** — register updated additively; original history intact; entry and provenance NOT deleted |

**Closure-relevant confirmations (refresh 495):** seven MEDIUM risk references **CARRIED / NOT WAIVED** — TM4-08, TM4-10, TM5-05, TM5-07, TM5-12, TM5-17, TM5-19 → SEC-001/002/009/011; no reduction to LOW.

**Register summary counts:** 2 MEDIUM CARRIED (SEC-001/002) · 1 MEDIUM DEFERRED (SEC-004) · 1 MEDIUM CARRIED (SEC-011) · 5 LOW DEFERRED (SEC-006/007/008 + — see register note) · 1 LOW SPEC-BOUND (SEC-003) · 1 LOW CARRIED (SEC-009) · 1 HIGH SUCCESSOR-REQUIRED (SEC-010) · 1 LOW cross-reference CARRIED (SEC-012) · 1 CLOSED (SEC-013).

---

## 6. Post-1.0 horizon view (`.fugue/future/post-1.0/future-concerns.md`)

- **Horizon view only — NOT an owner.** Lists ED-05, ED-06, ED-07, ED-09, ED-10, ED-11, ED-12, ED-13, ED-15, ED-19, ED-21, ED-24 as POST-1.0-relevant consumption, plus **ED-34 as ECH-02** (confidence recommendation carriage hardening).
- No locally registered concerns; no ownership transferred by listing. POST-1.0 is a horizon label, not a chartered programme.

---

## 7. Unestablished holding note

- **ED-25..ED-28** (4 records) are UNESTABLISHED by design: no valid allocated programme, never allocated, no release. They are held in `.fugue/future/unestablished/future-concerns.md` and consumed only conditionally via TOC-HOLD-01 with UNESTABLISHED disposition retained. Closure treats these as **held, not orphaned** — no destination is invented for them and no allocation is created by this deliverable.
- The unestablished view additionally hosts the **backlink condition for the seven destination-UNASSIGNED security risks** (SEC-003/004/005/008/009/010/011 — backlink conditions OPEN) and the terminated holding-note condition for SEC-013 (CLOSED / MITIGATED / AUTHORITY ACCEPTED 2026-12-24; no successor required).
- The programme-mapping register routes unresolved Strategic-Review meaning to ED-25..28 rather than to any programme; it contains **no** ECOS-G/H/I/J destination mappings (source→concern only — closure must not cite it for successor mappings).

---

## 8. Estate totals and integrity checks

| Population | Count |
|---|---|
| Master register ED records | **34** (24 canonical OPEN consumption · 3 legacy OPEN · 3 RETIRED · 4 UNESTABLISHED-held) |
| Directory-local live concerns | **15** — GC-01..07 (7) + RC-E15-1..3 (3) + DX-FC-ABYSS-001 / DX-FC-CHAOS-01 / DX-FC-STRESS-01 (3) + FM-M6-CANDIDATE residual (1, held in-record by design) + ECOSG-FC-01 (1) |
| Security-risk register entries | **13** (12 live after SEC-013 CLOSED / MITIGATED / AUTHORITY ACCEPTED 2026-12-24) |
| **Estate total** | **62 records** (34 ED + 15 directory-local + 13 SEC) |
| Duplicates | **0** — ED / GC / RC-E15 / DX-FC / SEC / FCQR (DA-FC, R-, FCQR-8-, FCQR-9-, ECOSG-FC-) / FM-M6 namespaces are disjoint; no true duplicate IDs found |
| Destination-UNASSIGNED population | 7 SEC risks + ED-31/ED-32 (lapsed "ECOS-F Part Two" destination) = **9 requiring authority determination** (see ECOS-F-CLOSE-D9.md) |
| Held-by-design population | 4 (ED-25..28, UNESTABLISHED via TOC-HOLD-01) |
| Missing-backlink population | The 7 SEC risks (holding-note reciprocal, condition OPEN) + ED-31/ED-32 (no destination record) |

**FC-2 near-collision note (not a duplicate):** the string "FC-2" is used by FCQR Stream F (ALPHA-DEMO FC-1..9 external delivery pathway) and by ED-31's dependency on "F10-FC2" (stimulus-surface lineage, ECOS-F:10 forward concern 2). These are different namespaces and different meanings. Closure cross-checks must not mis-join them: no FCQR-Stream-F item is consumed by ED-31, and no ED-31 dependency is a Stream-F row.

**Deliberately-not-in-master-register live concerns (counted once, per directory view authority):** GC-01..07 and RC-E15-1..3 are separate namespaces with disposition "Registered — not commissioned"; each directory view is authoritative and their absence from the ED register is by design, not a missing backlink.

---

*ECOS-F-CLOSE-D3 complete. EVIDENCE-ONLY: read-only snapshot under `AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01`; no live register was modified; no destination invented; ECOS-G/H/I/J NOT OPENED / NOT CHARTERED.*

**Sign-off: Zed (FM-M7 Fugue-Fast).**
