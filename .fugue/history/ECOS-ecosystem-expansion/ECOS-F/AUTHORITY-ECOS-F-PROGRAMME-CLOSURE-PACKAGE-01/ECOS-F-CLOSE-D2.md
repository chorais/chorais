# ECOS-F-CLOSE-D2 — Historical Concern Extraction Ledger

| Field | Value |
|---|---|
| **Deliverable** | ECOS-F-CLOSE-D2 — Historical concern extraction ledger (Instrument 2 §8) |
| **Programme** | ECOS-F (Ecosystem Expansion lineage closure; tranches ECOS-F:1 … ECOS-F:18 + POST-7-RESTART) with full pre-F and ECOS-E lineage coverage |
| **Status** | **EVIDENCE-ONLY** — this ledger records history; it determines nothing and dispositions nothing |
| **Authority instrument** | AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01 (ISSUED / OPERATIVE, EVIDENCE-ONLY) |
| **Extraction basis** | Recorded dispositions only, taken from the four read-verified closure extracts: `.fugue/work/ECOS-F-PROGRAMME-CLOSURE/D-EXTRACT-ECOS-F.md` (EX-F), `D-EXTRACT-PRE-F-TRANCHES.md` (EX-PRE), `D-EXTRACT-ECOS-E.md` (EX-E), `D-EXTRACT-FUTURE-REGISTERS.md` (EX-FR). Cited below as EX-F §n, EX-PRE §n, EX-E §n, EX-FR §n. Nothing is invented; where the record is silent or unknown, "unknown" is recorded. |
| **Extraction date** | 2026-12-27 |
| **Scope of this ledger** | Every historical concern discovered across the entire ECOS-F lineage (F:1..F:18 + POST-7-RESTART), the pre-F programmes (ECOS-A, ECOS-B, ECOS-C, ECOS-D, ECOS-CORE, ECOS-HELLO) and ECOS-E. Self-contained and authoritative for the zero-orphan verdict. |

## Classification vocabulary (binding)

`CLOSED-EVIDENCED` · `OPEN-ALLOCATED` · `OPEN-DESTINATION-PENDING` · `CARRIED-ALLOCATED` · `BLOCKED` · `DUPLICATE-LINKED` · `SUPERSEDED` · `NOT-A-FUTURE-CONCERN`.

Where the destination column reads **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED**, no recorded destination exists and the Authority must determine one; the concern is never silently abandoned.

**Stable identifier scheme:** `ECOSF-H-001` … numbered continuously across the whole document. The original in-record concern ID (TA-xx, DF-C, F12-C, R-xx, §B-row refs, ED-xx, U-Cx-x, S-xx, GAP-xx, P-xx, E-xx, O-xx, FC-xx, CED-xx, CR-xx, GC-xx, RC-xx, DP-xx, CF-xx, SEC-xx, etc.) is preserved in the "Original ID" column. Row-level attributions follow the extraction records; where the record does not attribute a row to a single tranche, the row is attributed programme-wide and that is stated.

**Counting discipline:** each underlying concern is dispositioned **once**. Bulk rows (pause estates, register-held populations, multi-item rows) are rowed as the extraction rows them. Duplicate-linked inventory rows are marked DUPLICATE-LINKED and are not re-dispositioned. The anomaly-disposition register (§12) rows anomalies and cross-references; anomaly rows are **not** double-counted in the programme tallies.

---

## §1 ECOS-F:1 … ECOS-F:7 (pre-restart tranches, incl. programme-wide corpora of record) — 51 rows

### 1.1 Tranche-A / ECOS-F:1 inheritance and open items (EX-F §3.1)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-001 | IC-1 (O-1) | ECOS-F:1 (Tranche-A; TA-09 D-2) | CCR-STAGE-1..42 items | CLOSED-EVIDENCED | Consumed through ECOS-F:2..F:7 tranche chains | EX-F §3.1 |
| ECOSF-H-002 | IC-2 (O-2) | ECOS-F:1 (Tranche-A) | CC-4 naming | CLOSED-EVIDENCED | Consumed by successor tranches | EX-F §3.1 |
| ECOSF-H-003 | IC-3 (O-3) | ECOS-F:1 (Tranche-A) | CC-5 / C-R7 / OC-5 | CLOSED-EVIDENCED | Consumed by successor tranches | EX-F §3.1 |
| ECOSF-H-004 | IC-4 (O-4) | ECOS-F:1 (Tranche-A) + F:2 open-items register | AQ-2 envelope evolution; related OP-13..OP-16 | CLOSED-EVIDENCED | ECOS-F:11 (OP-13..16 consumed via OP persistence-capabilities programme) | EX-F §3.1 |
| ECOSF-H-005 | IC-5 (S-1) | ECOS-F:1 (Tranche-A) | Results-capture discipline | CLOSED-EVIDENCED | Programme discipline (maintained through F:8+ closure records) | EX-F §3.1 |
| ECOSF-H-006 | WP-08 | ECOS-F:1 (Tranche-A reconciliation report; TA-09A D-4) | Work unit 8 | CLOSED-EVIDENCED | Recorded (M-01; SATISFIED BY SUCCESSOR ACTIVITY) | EX-F §3.1 |
| ECOSF-H-007 | OP-1..OP-16 | ECOS-F:2 open-items register | Outstanding persistence capabilities (bounded register) | CLOSED-EVIDENCED | ECOS-F:11 (consumed/realised by Advanced Repository Capabilities) | EX-F §3.1 |
| ECOSF-H-008 | CA-1 | ECOS-F:1 (capability assessment; reconcile report) | Capability assessment restart re-read | CLOSED-EVIDENCED | C-1 recorded CLOSED in F:2 open-items register | EX-F §3.1 |

### 1.2 Standing pauses and constraints — programme-wide, 13-pause canonical estate (EX-F §3.2)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-009 | PAUSE-01 | ECOS-F programme-wide (canonical list: ECOS-F:12 D-3; carried from ECOS-F:1 activation) | ADR-RX-01 IN FORCE | CARRIED-ALLOCATED | Successor governance (UNLIFTED through F:1–F:18) | EX-F §3.2 |
| ECOSF-H-010 | PAUSE-02 | ECOS-F programme-wide | Cluster execution/activation/unfencing authority ungranted | CARRIED-ALLOCATED | Successor governance | EX-F §3.2 |
| ECOSF-H-011 | PAUSE-03 | ECOS-F programme-wide (+ XM8-REFREEZE-EXECUTION-01, FCQR) | XM8 freeze discipline (re-frozen 2026-11-25, digest c9561e0689…; supersedes 72586f2b…) | CARRIED-ALLOCATED | Successor governance (re-freeze executed as governance event) | EX-F §3.2 |
| ECOSF-H-012 | PAUSE-04 | ECOS-F programme-wide | HITL-3 five-fixture parse/IR regression sentinel | CARRIED-ALLOCATED | Successor governance | EX-F §3.2 |
| ECOSF-H-013 | PAUSE-05 | ECOS-F programme-wide | O-R10 consensus-before-arbitration | CARRIED-ALLOCATED | Successor governance | EX-F §3.2 |
| ECOSF-H-014 | PAUSE-06 | ECOS-F programme-wide (AD-ECOS-D-5-CS-01) | Certified-surface authority requirement for ECOS provider-path/transport work | CARRIED-ALLOCATED | Successor governance | EX-F §3.2 |
| ECOSF-H-015 | PAUSE-07 | ECOS-F programme-wide | Deterministic-path byte-identity expectation | CARRIED-ALLOCATED | Successor governance | EX-F §3.2 |
| ECOSF-H-016 | PAUSE-08 | ECOS-F programme-wide | Federated six-peer-root shape (ECOS platform side) | CARRIED-ALLOCATED | Successor governance | EX-F §3.2 |
| ECOSF-H-017 | PAUSE-09 | ECOS-F programme-wide | Protected-area rules | CARRIED-ALLOCATED | Successor governance | EX-F §3.2 |
| ECOSF-H-018 | PAUSE-10 | ECOS-F programme-wide | SD-1 PostgreSQL | CARRIED-ALLOCATED | Successor governance | EX-F §3.2 |
| ECOSF-H-019 | PAUSE-11 | ECOS-F programme-wide | TA-01 D-7 sharding | CARRIED-ALLOCATED | Successor governance | EX-F §3.2 |
| ECOSF-H-020 | PAUSE-12 | ECOS-F programme-wide | ADR-0137 snapshot | CARRIED-ALLOCATED | Successor governance | EX-F §3.2 |
| ECOSF-H-021 | PAUSE-13 | ECOS-F programme-wide | IA-01 concurrency | CARRIED-ALLOCATED | Successor governance | EX-F §3.2 |
| ECOSF-H-022 | TA-R3 pauses ×10 | ECOS-F:1 activation (`state/active-tranche.md`) | Ten tranche-A R3 standing pauses: Discovery, Understanding, Governance Runtime, Collections, Relationships, Federation, Mesh, Placement, Recovery, Background Re-Evaluation ("binding until the assertion persistence path is proven") | CARRIED-ALLOCATED | Successor governance (assertion persistence path proven in later tranches; per-pause closure lifts not recorded in read records — recorded as unknown of record) | EX-F §3.2 |
| ECOSF-H-023 | P-CON-01..P-CON-07 | PROGRAMME-DORMANCY-ECOS-01 / PROGRAMME-RESTART-ECOS-01 | Seven binding programme conditions from dormancy/restart | CARRIED-ALLOCATED | Successor governance (binding through restart era; carried) | EX-F §3.2 |

### 1.3 Programme debt register (`programme-debt-register.md`) (EX-F §3.3)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-024 | §A1 | ECOS-F programme debt register | Entry-debt D1 (CLI Mode B) | CLOSED-EVIDENCED | RESOLVED via ECOS-D:5 | EX-F §3.3 |
| ECOSF-H-025 | §A2 | ECOS-F programme debt register | DP-7 boundary | CLOSED-EVIDENCED | — (boundary re-affirmed; closed of record) | EX-F §3.3 |
| ECOSF-H-026 | §A3 | ECOS-F programme debt register | P-S4..P-S8 | CLOSED-EVIDENCED | ECOS-D (re-adopted at opening, D-R5) | EX-F §3.3 |
| ECOSF-H-027 | §A4 / §A5 | ECOS-F programme debt register | Entry-debt rows | CLOSED-EVIDENCED | — (dispositioned per register text) | EX-F §3.3 |
| ECOSF-H-028 | §B1..§B16 | ECOS-F programme debt register | Entry-debt resolved rows | CLOSED-EVIDENCED | — (RESOLVED) | EX-F §3.3 |
| ECOSF-H-029 | §B17 / §B18 | ECOS-F programme debt register | FM-M1/M2/M3 | CLOSED-EVIDENCED | — (RESOLVED) | EX-F §3.3 |
| ECOSF-H-030 | §C1 | ECOS-F programme debt register | ADR-RX-01 pause constraint | CARRIED-ALLOCATED (DUPLICATE-LINKED to ECOSF-H-009) | Successor governance | EX-F §3.3 |
| ECOSF-H-031 | §C2 | ECOS-F programme debt register | XM8 freeze (re-frozen 2026-11-25) | CARRIED-ALLOCATED (DUPLICATE-LINKED to ECOSF-H-011) | Successor governance | EX-F §3.3 |
| ECOSF-H-032 | §C3 | ECOS-F programme debt register | O-R10 | CARRIED-ALLOCATED (DUPLICATE-LINKED to ECOSF-H-013) | Successor governance | EX-F §3.3 |
| ECOSF-H-033 | §C4..§C6 | ECOS-F programme debt register | Remaining standing constraints (HITL-3 sentinels etc.) | CARRIED-ALLOCATED | Successor governance | EX-F §3.3 |
| ECOSF-H-034 | §D | ECOS-F programme debt register | Resolved historical rows | CLOSED-EVIDENCED | — (resolved) | EX-F §3.3 |
| ECOSF-H-035 | §E1 / §E2 | ECOS-F programme debt register | Forward concerns | CARRIED-ALLOCATED | `.fugue/future` lineage | EX-F §3.3 |
| ECOSF-H-036 | §E3 | ECOS-F programme debt register | XM8 re-freeze | CLOSED-EVIDENCED | — (RESOLVED 2026-11-25 per restart record) | EX-F §3.3 |
| ECOSF-H-037 | §E4/§E6/§E7/§E8/§E9/§E10 | ECOS-F programme debt register | Forward concerns (statuses vary; carried visible) | CARRIED-ALLOCATED | Successor governance / `.fugue/future` | EX-F §3.3 |
| ECOSF-H-038 | §E5 | ECOS-F programme debt register | ADR-0074 status-line amendment — row "stays visible (not closed) until amendment lands" | OPEN-ALLOCATED | Governance maintenance (ADR-0074 amendment); §E5's stays-visible condition must be honoured — no bulk-close of §E rows | EX-F §3.3; EX-F §4.2 item 12 |

### 1.4 Programme-status carry-forwards and external matters (`AD-ECOS-PROGRAMME-STATUS-01.md`) (EX-F §3.4)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-039 | GAP-01..GAP-08 | AD-ECOS-PROGRAMME-STATUS-01 (origin: ECOS-HELLO gap report) | Non-blocking carry-forwards (8 gaps) | CARRIED-ALLOCATED (DUPLICATE-LINKED to ECOSF-H-232 / H-226-H-227 estate) | Successor programmes | EX-F §3.4 |
| ECOSF-H-040 | EXT-1 | AD-ECOS-PROGRAMME-STATUS-01 | XM8 lockdown refresh (ECOS-CORE closure follow-up) | CARRIED-ALLOCATED | Platform governance | EX-F §3.4 |
| ECOSF-H-041 | EXT-2 | AD-ECOS-PROGRAMME-STATUS-01 | HITL-3 Batch M failures | CARRIED-ALLOCATED | HITL-3 successor lane | EX-F §3.4 |
| ECOSF-H-042 | EXT-3 | AD-ECOS-PROGRAMME-STATUS-01 | M5S4A timeouts | CARRIED-ALLOCATED | Platform governance | EX-F §3.4 |
| ECOSF-H-043 | EXT-4 | AD-ECOS-PROGRAMME-STATUS-01 | Repository-wide operational debt | CARRIED-ALLOCATED | Platform governance | EX-F §3.4 |

### 1.5 Dormancy / restart residuals (EX-F §3.5)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-044 | DORM-RES-1 | PROGRAMME-DORMANCY-ECOS-01 (2026-11-22) | "Lattice Tranche 7:1 uncommitted working state" | CLOSED-EVIDENCED | — (post-dormancy state consumed at restart per tranche-map update) | EX-F §3.5 |
| ECOSF-H-045 | 13 pauses UNLIFTED (dormancy/restart inventory) | PROGRAMME-DORMANCY-ECOS-01 / PROGRAMME-RESTART-ECOS-01 | Dormancy/restart pause estate (inventory restatement of the §1.2 rows) | DUPLICATE-LINKED (CARRIED-ALLOCATED underlying) | Successor governance — closed once via ECOSF-H-009..H-023 | EX-F §3.5 |

### 1.6 Completion-model and realignment obligations (programme-wide) (EX-F §3.15)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-046 | O5 | programme-completion-model.md §2 | Provider implementations across all four recorded domain groups (cognition & memory; knowledge & content; data & flow; identity & trust) — original tranche-frame locus ECOS-E…H | CARRIED-ALLOCATED | ECOS-G/H/I successors (loci re-mapped by the ratified realignment: knowledge & content → ECOS-G; data & flow → ECOS-H; identity & trust → ECOS-I) | EX-F §3.15 |
| ECOSF-H-047 | O9 | programme-completion-model.md §2 | Unified ecosystem discovery model / capability negotiation hooks for HITL-4 validation | OPEN-ALLOCATED | Successor governance (no observed closure disposition in ECOS-F records) | EX-F §3.15; EX-F §4.2 item 16 |
| ECOSF-H-048 | WS-S routing chain | REALIGNMENT-01 → CLARIFICATION-01 → F17-PRESERVATION-01 → RATIFICATION-01 (SD-1..SD-3) | WS-S destination supersession chain | CLOSED-EVIDENCED | ECOS-F:18 (chain resolved by RATIFICATION-01; WS-S consumed by F:18) | EX-F §3.15; EX-F §4.2 item 3 |
| ECOSF-H-049 | BC-5 | ECOS-F:8 charter BC-1..BC-8; REALIGNMENT-01 / CLARIFICATION-01; ECOS-F17-STATE-OF-PLAY-BASELINE-01 | Provider onboarding reserved to ECOS-G (charter) / "BC-5 Resolution" routed to ECOS-H (realignment mapping) / ECOS-G opening precondition P-2 OUTSTANDING — recorded three ways | OPEN-DESTINATION-PENDING | ECOS-G opening precondition P-2 (disposition required before ECOS-G opens); recorded-destination divergence (ECOS-G vs ECOS-H) must be reconciled by authority | EX-F §3.15; EX-F §4.2 item 5 |
| ECOSF-H-050 | SRI | SINGLE-RESOLUTION-INTERPRETIVE-OBSERVATION.md | Single Resolution vs Single Chain interpretive consideration (O2) | NOT-A-FUTURE-CONCERN | — (non-binding interpretive consideration) | EX-F §3.15 |
| ECOSF-H-051 | ECOS-F remit | programme-map.md vs AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01 | Original ECOS-F remit "Provider Expansion: Knowledge & Content" vs realised "Knowledge Runtime Realisation" (18 tranches) | SUPERSEDED | — (superseded by the ratified realignment; P-3 no-rewrite rule preserves original text) | EX-F §3.15 |

---

## §2 ECOS-F:POST-7-RESTART — 2 rows

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-052 | 13 pauses carried UNLIFTED (restart inventory; rulings R-1..R-7 context) | PROGRAMME-RESTART-ECOS-01 (2026-11-27; POST-7-RESTART closure review) | Restart-era carrying of the 13-pause estate UNLIFTED; ECOS-G/H/I NOT OPENED; FCQR 29 OPEN / 2 CLOSED at restart; XM8 re-frozen | DUPLICATE-LINKED (CARRIED-ALLOCATED underlying) | Successor governance — closed once via ECOSF-H-009..H-023; re-freeze consumed via ECOSF-H-011 / H-036 | EX-F §1.1; EX-F §3.5 |
| ECOSF-H-053 | DC-6 (RC-11-1..RC-11-3) | ECOS-F:12 D-3 disposition; executed by ECOS-F:POST-7-RESTART | Restart-chain binding | CLOSED-EVIDENCED | ECOS-F:POST-7-RESTART (chain executed; 5/5 success conditions PASS) | EX-F §3.7 |

POST-7-RESTART recorded no new open concern of its own beyond carrying the pause estate (as recorded in PROGRAMME-RESTART-ECOS-01 and the POST-7-RESTART closure review; rulings R-1..R-7 and SUCCESSOR-BOUNDARY-REVIEW-01 are dispositions, not concerns).

---

## §3 ECOS-F:8 … ECOS-F:18 — 109 rows

### 3.1 Tranche-concern IDs consumed by the root future register (ED-29..ED-34 dependencies) (EX-F §3.6)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-054 | F10-OQ1..OQ7 | ECOS-F:10 (terminal disposition ECOS-F-12-8-d3 D-3) | ECOS-F:10 open questions 1..7 | CARRIED-ALLOCATED (OQ3 explicitly DEFERRED / UNASSIGNED — sub-flag OPEN-DESTINATION-PENDING) | Future programme lane (governance-determined) | EX-F §3.6 |
| ECOSF-H-055 | F10-OQ8 | ECOS-F:10 (D-5) | ECOS-F:10 open question 8 | CARRIED-ALLOCATED | Governance (governance-owned standing) | EX-F §3.6 |
| ECOSF-H-056 | F10-FC2 / FC3 / FC4 | ECOS-F:10 records | ECOS-F:10 forward concerns 2/3/4 (dependencies of ED-29..ED-34) | CARRIED-ALLOCATED | `.fugue/future` concerns (consumed-by-reference by root future register) | EX-F §3.6 |
| ECOSF-H-057 | F9-FC5 | ECOS-F:9 records | ECOS-F:9 forward concern 5 (ED dependency) | CARRIED-ALLOCATED | `.fugue/future` concerns | EX-F §3.6 |
| ECOSF-H-058 | F5-FC1 / F5-OQ5 | ECOS-F:5 records | ECOS-F:5 forward concern 1 / open question 5 (ED dependency) | CARRIED-ALLOCATED | `.fugue/future` concerns | EX-F §3.6 |
| ECOSF-H-059 | F6-FC7 | ECOS-F:6 records | ECOS-F:6 forward concern 7 (ED dependency) | CARRIED-ALLOCATED | `.fugue/future` concerns | EX-F §3.6 |
| ECOSF-H-060 | F8-FC2 / F8-FC6 | ECOS-F:8 records | ECOS-F:8 forward concerns 2/6 (ED dependency) | CARRIED-ALLOCATED | `.fugue/future` concerns | EX-F §3.6 |
| ECOSF-H-061 | F11-FC12 | ECOS-F:11 records | ECOS-F:11 forward concern 12 (ED-32 dependency) | CARRIED-ALLOCATED | `.fugue/future` concerns | EX-F §3.6 |
| ECOSF-H-062 | F12-FC1 | ECOS-F:12 records | ECOS-F:12 forward concern 1 (ED-31 dependency) | CARRIED-ALLOCATED | `.fugue/future` concerns | EX-F §3.6 |
| ECOSF-H-063 | DA-FC1 | Discovery-architecture records | Discovery-architecture forward concern 1 (ED dependency) | CARRIED-ALLOCATED | `.fugue/future` concerns | EX-F §3.6 |
| ECOSF-H-064 | GC-01 | Governance records (ED dependency) | Governance forward concern 01 | CARRIED-ALLOCATED | `.fugue/future` concerns. **Note:** the ID "GC-01" is not disambiguated against the gov-directory namespace GC-01..07 (ECOS-E lineage, EX-FR §2.3); the record does not resolve the collision — recorded as recorded. | EX-F §3.6; EX-FR §6.3 |

### 3.2 ECOS-F:12 terminal deferred-concern disposition (`ECOS-F-12-8-d3-deferred-concern-disposition.md`) (EX-F §3.7)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-065 | D-1 | ECOS-F:12 D-3 disposition | Empty deferred class | NOT-A-FUTURE-CONCERN | — (recorded empty) | EX-F §3.7 |
| ECOSF-H-066 | DC-2 | ECOS-F:12 D-3 | DP-1 / DP-V-4 register act | CARRIED-ALLOCATED | Governance (governance-owned) | EX-F §3.7 |
| ECOSF-H-067 | DC-3 | ECOS-F:12 D-3 | FL-C-1 digest-depth POST-1.0 | CARRIED-ALLOCATED | POST-1.0 assurance (FCQR-8-02 / FCQR-9-01 lineage) | EX-F §3.7 |
| ECOSF-H-068 | DC-4 | ECOS-F:12 D-3 | FL-11-1 SP-4 | CARRIED-ALLOCATED | Governance | EX-F §3.7 |
| ECOSF-H-069 | DC-8 | ECOS-F:12 D-3 | SIF-1 CR-8 | CARRIED-ALLOCATED | Governance | EX-F §3.7 |
| ECOSF-H-070 | DC-9 | ECOS-F:12 D-3 | SIF-5 O(n) complexity | CARRIED-ALLOCATED | Future capability lane | EX-F §3.7 |
| ECOSF-H-071 | DC-5, DC-7, DC-10, DC-11, DC-12 | ECOS-F:12 D-3 | Discarded candidates | CLOSED-EVIDENCED | — (recorded discard by authority, D-4) | EX-F §3.7 |
| ECOSF-H-072 | HN-1..HN-3 | ECOS-F:12 D-3 | Discarded candidates | CLOSED-EVIDENCED | — (recorded discard, D-4) | EX-F §3.7 |
| ECOSF-H-073 | OP-7..OP-11 (F12 review obligations) | ECOS-F:12 D-3 | Review obligations | CLOSED-EVIDENCED | — (discharged, D-4) | EX-F §3.7 |
| ECOSF-H-074 | TR-10 / TR-7 / TR-3 | ECOS-F:12 D-3 | Topology-register standing items | CARRIED-ALLOCATED | Governance (D-5) | EX-F §3.7 |
| ECOSF-H-075 | L2-R-1..L2-R-4 | ECOS-F:12 D-3 | Layer-2 standing items | CARRIED-ALLOCATED | Governance (D-5) | EX-F §3.7 |
| ECOSF-H-076 | GA-1 | ECOS-F:12 D-3 | Identity issuance capability | CLOSED-EVIDENCED | Realised by ECOS-F:18 F18-1 (residual risks carried in LATTICE-F-18-SECURITY.md) | EX-F §3.7 |
| ECOSF-H-077 | GA-2 | ECOS-F:12 D-3 | Snapshot runtime capability | CARRIED-ALLOCATED | Future capability lane | EX-F §3.7 |
| ECOSF-H-078 | DF-C | ECOS-F:12 D-3 | Placement-doctrine commission — UNCOMMISSIONED; pause-listed | BLOCKED | Authority commission required (recorded) | EX-F §3.7 |
| ECOSF-H-079 | F12-C | ECOS-F:12 D-3 | Topology/knowledge-system realisation remainder — pause-gated | BLOCKED | Authority commission required (recorded) | EX-F §3.7 |
| ECOSF-H-080 | F12-RFC-REG-01 | ECOS-F:12 D-3 | Registry certification residuals → registry federation, registry families, taxonomy, cross-registry discovery, cross-estate interoperability | CARRIED-ALLOCATED | Registry Architecture corpus (ADR-0151..0159, formally closed 2026-11-26) + future realisation lane | EX-F §3.7 |

### 3.3 ECOS-F:13 deferred-concern reconciliation (EX-F §3.8)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-081 | F13-DC* | ECOS-F:13 (`ECOS-F-13-1-d5-deferred-concern-reconciliation.md`) | ECOS-F:13 deferred concerns (item-level IDs not re-enumerated in the extract; d5 instrument is the item-level authority) | CLOSED-EVIDENCED | Per d5 instrument (reconciled of record) | EX-F §3.8 |

### 3.4 ECOS-F:14 deferred and routed matrix (EX-F §3.9)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-082 | F14-DOM-1..F14-DOM-10 | ECOS-F:14 (`F14-RC-D3-deferred-and-routed-matrix.md`) | Ten deferred interpretive domains: Perspective Execution, Lens Execution, Interpretive Discovery, Understanding Generation, Understanding Services, Engram Production, Engram Maturity, Derived Assertions, Confidence-Aware Retrieval, Re-Evaluation | CLOSED-EVIDENCED | ECOS-F:15 (ADOPTED as F:15 scope under COND-B) | EX-F §3.9 |
| ECOSF-H-083 | PSU-004 | ECOS-F:14 matrix | Platform-surface divergence | CARRIED-ALLOCATED | Recorded destination in matrix | EX-F §3.9 |
| ECOSF-H-084 | G-3 / G-5 / G-7 | ECOS-F:14 matrix | Governance postures | CARRIED-ALLOCATED | Recorded destination in matrix | EX-F §3.9 |
| ECOSF-H-085 | WTW-10-R3 | ECOS-F:14 matrix | Work-the-work R3 additions | CARRIED-ALLOCATED | Recorded destination in matrix | EX-F §3.9 |
| ECOSF-H-086 | WTW-9 | ECOS-F:14 matrix | Numbering gap | NOT-A-FUTURE-CONCERN | — (numbering housekeeping of record) | EX-F §3.9 |
| ECOSF-H-087 | Mesh machinery (authorised-absent; ADR-0149/0150) | ECOS-F:14 matrix | Authorised-absent machinery (AB-1..AB-7 absence conditions); PoC mesh later realised by ECOS-F:18 F18-4 | CLOSED-EVIDENCED (PoC realised) with AB conditions carried | ADR-0149/0150 + ECOS-F:18 | EX-F §3.9 |
| ECOSF-H-088 | AB-1..AB-7 | ECOS-F:14 matrix | Absence conditions 1..7 | CARRIED-ALLOCATED | Carried condition estate | EX-F §3.9 |
| ECOSF-H-089 | AB-3 | ECOS-F:14 matrix; LATTICE-F-18-SECURITY.md §SEC-012 | Standing exclusion-plane condition (`TestAbsenceGoldenEstate` sole standing regression failure; "Realised-source absence") — carried / NOT WAIVED through F18-1..F18-5 baselines (byte-identical cause of record) | CARRIED-ALLOCATED | "The standing AB-3 condition's own disposition governs" (per LATTICE-F-18-SECURITY.md); **security-side destination: UNASSIGNED — AUTHORITY DETERMINATION REQUIRED**; the AB-3 disposition instrument itself was not located among files read — closure must verify it exists and name it | EX-F §3.9; EX-F §4.2 item 11; EX-FR §5 |

### 3.5 ECOS-F:15 / F:16 residuals (EX-F §3.10)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-090 | CF-LRV2-1..CF-LRV2-3 | Tranche-17-Applications-Trust (`WSG-C7-CARRY-FORWARD-AND-FUTURE-CONCERNS-REGISTER.md`) | LRV2 carry-forward items | CARRIED-ALLOCATED | Future LRV2 iterations (reserved) | EX-F §3.10 |
| ECOSF-H-091 | LRV2 coverage residuals | Tranche-16-Operationalisation-Validation (LRV2 chain) | LRV2 assessment/coverage enrichment residuals (F:16) | CLOSED-EVIDENCED | — (dispositioned through the F:16 LRV2 chain; closure recorded) | EX-F §3.10 |

### 3.6 ECOS-F:17 preservation estate (EX-F §3.11)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-092 | DP-1 (FUTURE-DOC-DP-1) | `.fugue/future/ecos/FUTURE-DOC-wsg-documentation-concerns.md`; Tranche-17 `DP-D10-FUTURE-CONCERNS-REGISTER.md` | Documentation concern 1 — PRESERVED (enrichment; does not block WS-G closure) | OPEN-ALLOCATED | ECOS-F documentation reconciliation/enrichment — **incumbent on THIS closure** | EX-F §3.11 |
| ECOSF-H-093 | DP-2 (FUTURE-DOC-DP-2) | same | Documentation concern 2 — PRESERVED | OPEN-ALLOCATED | ECOS-F documentation reconciliation | EX-F §3.11 |
| ECOSF-H-094 | DP-3 (FUTURE-DOC-DP-3) | same | Documentation concern 3 — PRESERVED | OPEN-ALLOCATED | ECOS-F documentation reconciliation | EX-F §3.11 |
| ECOSF-H-095 | DP-4 (FUTURE-DOC-DP-4) | same + `ECOS-F17-REMAINING-WORK-AND-CLOSURE-OPTIONS-01.md` §1.1 | Generated-corpus reconciliation — **PRIORITY CONCERN**; explicit, still-open Authority phase decision (closure/transition execution vs F:18 carry) | OPEN-ALLOCATED (Authority decision pending) | ECOS-F closure/transition (Authority decision point — direct input to THIS closure; must not be closed by silence) | EX-F §3.11; EX-F §4.2 item 7 |
| ECOSF-H-096 | DP-5 (FUTURE-DOC-DP-5) | same | Documentation concern 5 — PRESERVED | OPEN-ALLOCATED | ECOS-F documentation reconciliation | EX-F §3.11 |
| ECOSF-H-097 | DP-6 (FUTURE-DOC-DP-6) | same | Historical access-control documentation | CLOSED-EVIDENCED | ECOS-F:18 WS-S (consumed by F:18) | EX-F §3.11 |
| ECOSF-H-098 | DP-7 | DP-D10 register; debt §A2 | DP-7 boundary concern | CLOSED-EVIDENCED | — (boundary re-affirmed) | EX-F §3.11 |
| ECOSF-H-099 | DP-8 | DP-D10 register | DP-8 | CLOSED-EVIDENCED | — (closed) | EX-F §3.11 |
| ECOSF-H-100 | DP-9 | DP-D10 register | DP-9 | CLOSED-EVIDENCED | — (closed) | EX-F §3.11 |
| ECOSF-H-101 | DP-10 (FUTURE-DOC-DP-10) | DP-D10 register | Security/federation status alignment | CLOSED-EVIDENCED | ECOS-F:18 (routed ECOS-F docs owner + WS-S; consumed) | EX-F §3.11 |
| ECOSF-H-102 | CF-WSG-1..CF-WSG-3 | `WSG-C7-CARRY-FORWARD-AND-FUTURE-CONCERNS-REGISTER.md` | WSG carry-forwards 1..3 | CARRIED-ALLOCATED | Per WSG-C7 register (statuses as recorded) | EX-F §3.11 |
| ECOSF-H-103 | CF-WSG-4 / CF-WSG-5 | WSG-C7 + F17 closure §5.2 | WSG carry-forwards 4/5 — PRESERVED | CARRIED-ALLOCATED | ECOS-F transition / successor | EX-F §3.11 |
| ECOSF-H-104 | CF-PFR-1 | WSG-C7 + F17 closure §5.1 | Pathfinder follow-up | CLOSED-EVIDENCED | ECOS-F:18 WS-S (consumed) | EX-F §3.11 |
| ECOSF-H-105 | CF-SYN-1 | WSG-C7 | Synthesis Formation-Act SDK + Standalone Tension SDK — RESERVED TO AUTHORITY | OPEN-DESTINATION-PENDING | Authority reservation (no commissioning instrument yet) | EX-F §3.11; EX-F §4.2 item 9 |
| ECOSF-H-106 | Formulate Contract Family | WSG-C7 | Contract family formulation — DEFERRED · NOT REJECTED | CARRIED-ALLOCATED | Authority commissioning | EX-F §3.11 |
| ECOSF-H-107 | X-5 | WSG-C7 + F17 closure §5.2 | X-5 concern — PRESERVED PENDING AUTHORITY CONFIRMATION | OPEN-DESTINATION-PENDING | Authority (no commissioning instrument yet) | EX-F §3.11; EX-F §4.2 item 9 |
| ECOSF-H-108 | X-6 | same | X-6 concern — PRESERVED PENDING AUTHORITY CONFIRMATION | OPEN-DESTINATION-PENDING | Authority | EX-F §3.11; EX-F §4.2 item 9 |
| ECOSF-H-109 | G1 | same | G1 concern — PRESERVED PENDING AUTHORITY CONFIRMATION | OPEN-DESTINATION-PENDING | Authority | EX-F §3.11; EX-F §4.2 item 9 |
| ECOSF-H-110 | X-7 | WSG-C7 + F17 remaining-work §1.3 | X-7 concern — RESERVED TO AUTHORITY (RC Programme reservations) | OPEN-ALLOCATED | RC Programme / Authority (routed-with-destination; not an ECOS-F residual) | EX-F §3.11; EX-F §4.2 item 20 |
| ECOSF-H-111 | WSF-D1-OD1 | WSG-C7 | WSF-D1-OD1 item — RESERVED TO AUTHORITY (RC reservations) | OPEN-ALLOCATED | RC Programme | EX-F §3.11; EX-F §4.2 item 20 |
| ECOSF-H-112 | SB-8 | WSG-C7 | SB-8 item — RESERVED TO AUTHORITY (RC reservations) | OPEN-ALLOCATED | RC Programme | EX-F §3.11; EX-F §4.2 item 20 |
| ECOSF-H-113 | ISR-1..ISR-5 | `.fugue/future/ecos/FUTURE-IPD-iceberg-concerns.md`; F17 closure §5.1 | Iceberg security requirements (IPD-D10) | CLOSED-EVIDENCED | ECOS-F:18 WS-S (consumed) | EX-F §3.11 |
| ECOSF-H-114 | DR-1..DR-10 | WSG-C7; FUTURE-IPD file | Distributed-registry consumption floor | CLOSED-EVIDENCED | ECOS-F:18 WS-I workstream (consumed — **"WS-I" denotes the F:18 workstream, NOT programme ECOS-I**; disambiguation owed in the closure record) | EX-F §3.11; EX-F §4.2 item 4 |
| ECOSF-H-115 | Distributed Registry / Mesh | WSG-C7; SCD-PD-9 ("mesh reserved to ECOS-I") | Initial Distributed Registry + PoC Mesh delivered by F:18; production/federated mesh standardisation reserved | CARRIED-ALLOCATED (production mesh) | RC Programme reservations / successor (ECOS-I per RATIFICATION-01 doctrine) | EX-F §3.11 |
| ECOSF-H-116 | WS-S (Trust Fabric) | AUTHORITY-ECOS-F-15-WS-S-SCOPING-DECLARATION-01; F17 closure §5.1 | Trust Fabric realisation remit (Identity, AuthN, AuthZ, RBAC, Service Trust, Secrets, Keys, Encryption, Federated Trust) — ACTIVE/UNCOMMENCED at F:17 | CLOSED-EVIDENCED | ECOS-F:18 (realised by F18-2 / F18-3; residual security risks carried in LATTICE-F-18-SECURITY.md) | EX-F §3.11 |
| ECOSF-H-117 | WS-I (F:18 workstream) | F17 closure §5.1 (charter ratified) | Initial Distributed Registry, PoC Mesh, Cross-System Call Semantics | CLOSED-EVIDENCED | ECOS-F:18 (realised by F18-4; residual risks carried) | EX-F §3.11 |
| ECOSF-H-118 | P5 / P5-R | AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01 (blocked by AG-4); ECOS-F17-WSG-RECONCILIATION-01; SDK-D6-SDK-DETERMINATION-REPORT | Service Interfaces: registry write services, exchange import at scale, Synthesis service (OUTCOME-C) — P5-D design complete; P5-R foundation implemented by F18-3; Service API posture remains behind AG-4/P5 | BLOCKED (AG-4-gated) | AG-4 governance adjudication → future service commissioning (recorded unlock path) | EX-F §3.11; EX-F §4.2 item 10 |
| ECOSF-H-119 | LR-C02 | ECOS-F17-REMAINING-WORK-AND-CLOSURE-OPTIONS-01 §1.3 | Chorais-to-Lattice client integration | OPEN-ALLOCATED | ECOS-G (successor dependency) | EX-F §3.11 |
| ECOSF-H-120 | ECOS-G chartering | same §1.3; ECOS-F17-STATE-OF-PLAY-BASELINE-01 | ECOS-G integration and chartering — RATIFIED, NOT OPENED (P-1 DISCHARGED, P-3 DISCHARGED, **P-2 (BC-5 disposition) OUTSTANDING**) | OPEN-DESTINATION-PENDING | ECOS-G opening authority | EX-F §3.11; EX-F §4.2 item 5 |
| ECOSF-H-121 | MVP-21 (21-concern ledger incl. R-33, R-34) | F18-D7-INHERITED-OBLIGATIONS-AND-DECISION-REGISTER-01 (row: PRESERVED WITHOUT ACTIVATION, OWNER DESIGNATION PENDING); F17 closure §5.2; F18 DECOR | MVP successor handover | OPEN-DESTINATION-PENDING | MVP successor lane (MVP-CL-06, CHORAIS-MVP-ER-01 closure) — owner designation pending | EX-F §3.11; EX-F §4.2 item 8 |
| ECOSF-H-122 | WS-8 / WS-10 | F17 closure §5.2; RESUMPTION-EXECUTION-RECORD-01 | Future integration concerns (Chorais-side consumer routing of record) — PRESERVED WITHOUT ACTIVATION | CARRIED-ALLOCATED | Chorais-side consumer (MVP lane) | EX-F §3.11; EX-F §4.2 item 8 |
| ECOSF-H-123 | WS-11 | RESUMPTION-EXECUTION-RECORD-01 | WS-11 (MVP successor) — DEFERRED / ROUTED | CARRIED-ALLOCATED | MVP lane | EX-F §3.11 |
| ECOSF-H-124 | P3 | AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-CLARIFICATION-01 open-scope list | Operator Surface Completion | OPEN-ALLOCATED | ECOS-F completion / successor authority (must be explicitly re-scoped or dispositioned by THIS closure per the Tranche Completion Rule) | EX-F §3.11; EX-F §4.2 item 6 |
| ECOSF-H-125 | P4 | same | Iceberg Preservation Package | OPEN-ALLOCATED | ECOS-F completion / successor authority (same completion-rule obligation) | EX-F §3.11; EX-F §4.2 item 6 |
| ECOSF-H-126 | UTDS | same | Understanding Tension Derivation Surface | OPEN-ALLOCATED | ECOS-F completion / successor authority (same completion-rule obligation) | EX-F §3.11; EX-F §4.2 item 6 |
| ECOSF-H-127 | REG-REFRESH-38..451 | `ECOS-F/state/registry-ecos-row-refresh-*-preservation.md` | Registry INDEX refresh preservation rows (~37 files; 411–450 gap reconciled at F17 preservation, refresh-453) | CLOSED-EVIDENCED | — (gaps preserved as state records; reconciled) | EX-F §3.11 |
| ECOSF-H-128 | G-11 / G-12 | AUTHORITY-ECOS-F-17-PRESERVATION-AND-TRANSITION-01 | G-11, G-12 items | CLOSED-EVIDENCED | — (discharged) | EX-F §3.11 |
| ECOSF-H-129 | RC-1..RC-4 | same + `RC-1-BASELINE-ALIGNMENT-REVIEW/` | RC-1..RC-4 corrections | CLOSED-EVIDENCED | — (corrections executed at F17 preservation) | EX-F §3.11 |

### 3.7 FCQR records of ECOS-F origin (EX-F §3.12)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-130 | FCQR-8-01 | ECOS-F:8 closure review §5; FCQR-8-ECOS-F-8-FORWARDING | ECOS-F:8 V-01 MAJOR challenge (VL-9..12/20..23 set, item 1) | OPEN-ALLOCATED | POST-1.0 (Replay Assurance Programme) | EX-F §3.12 |
| ECOSF-H-131 | FCQR-8-02 | same | Same set, item 2 | OPEN-ALLOCATED | POST-1.0 (Certification/Security Assurance) | EX-F §3.12 |
| ECOSF-H-132 | FCQR-8-03 | same | Same set, item 3 | CLOSED-EVIDENCED | ECOS-F:9 (Future Provider Evolution — consumed by F:9) | EX-F §3.12 |
| ECOSF-H-133 | FCQR-8-04 | same | Same set, item 4 | OPEN-ALLOCATED | DX | EX-F §3.12 |
| ECOSF-H-134 | FCQR-8-05 | same | Same set, item 5 | OPEN-ALLOCATED | RC | EX-F §3.12 |
| ECOSF-H-135 | FCQR-8-06 | same | Same set, item 6 | OPEN-ALLOCATED | GOV | EX-F §3.12 |
| ECOSF-H-136 | FCQR-8-07 | same | Same set, item 7 | OPEN-ALLOCATED | POST-1.0 | EX-F §3.12 |
| ECOSF-H-137 | FCQR-8-08 | same | Same set, item 8 | OPEN-ALLOCATED | RC | EX-F §3.12 |
| ECOSF-H-138 | FCQR-9-01 | ECOS-F:9 closure review §4; FCQR-9-ECOS-F-9-FORWARDING | ECOS-F:9 observation O-1 lineage (digest-depth assurance) | OPEN-ALLOCATED | POST-1.0 (Assurance Programme) | EX-F §3.12 |
| ECOSF-H-139 | FCQR-9-02 | same | Degenerate monotonic reconstruction hardening | OPEN-ALLOCATED | RC (Lifecycle Assurance) | EX-F §3.12 |
| ECOSF-H-140 | FCQR-9-03 | same | Historical documentation observation | OPEN-ALLOCATED | GOV (Documentation Governance) | EX-F §3.12 |
| ECOSF-H-141 | FCQR-9-04 | same | Additional replay digest reference | OPEN-ALLOCATED | POST-1.0 (Replay Assurance) | EX-F §3.12 |
| ECOSF-H-142 | ECOSG-FC-01 | FCQR-CANDIDATE-ECOS-G-INTERPOLATION-SEMANTICS-01 (authority direction 2026-12-16, Stream H) | ECOS-G interpolation-semantics candidate (hosted structured-input carriage F-4 consolidated); ECOS-G NOT OPENED; entry confers no implementation authority | OPEN-ALLOCATED | ECOS-G (candidate; NOT CHARTERED — pre-opening candidate the closure should reference, not absorb) | EX-F §3.12; EX-FR §3.2, §4 |

### 3.8 Root future register / `.fugue/future/ecos/` concerns touching ECOS-F (EX-F §3.13)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-143 | ED-14 / ED-15 | `.fugue/future/ecos/future-concerns.md` | Primary ECOS concerns (registry/participation scope) | OPEN-ALLOCATED | Recorded in register (ecos view primary) | EX-F §3.13; EX-FR §1, §2.1 |
| ECOSF-H-144 | ED-28 | same | Cross-consumption concern — UNESTABLISHED, deliberately NOT assigned to ECOS; held via TOC-HOLD-01 | OPEN-DESTINATION-PENDING | UNESTABLISHED (permitted destination; backlink condition remains OPEN until a reciprocal reference exists) | EX-F §3.13; EX-F §4.2 item 13; EX-FR §1, §2.2 |
| ECOSF-H-145 | ED-29 | `.fugue/future/future-concern-register.md` | Registry Family Federation Model — RETIRED — SUBSTANTIALLY EXPLAINED (AD-PRR-01-01 §4); security linkage SEC-001/002/006/007 (additive cross-reference 2026-12-24) | CARRIED-ALLOCATED | Residue → Families ADR scope (ADR-FAM-01/ADR-FAM-02); destination record names "ECOS-F Part Two", release Unassigned — **lapsed destination of record** | EX-F §3.13; EX-FR §1, §6.1 G3 |
| ECOSF-H-146 | ED-30 | same | Registry Identity / Addressability / Resolution — RETIRED — PARTIALLY RESOLVED | CARRIED-ALLOCATED | Residue → ADR-ID-01 / ADR-ADDR-01 / ADR-RES-01 (Families Wave 1) | EX-F §3.13; EX-FR §1 |
| ECOSF-H-147 | ED-31 | same | Stimulus Surface / Reinforcement / Memory Telemetry — OPEN — FUTURE CONCERN (depends on F12-FC1) | OPEN-ALLOCATED | Future authority work. **No separate successor record exists; destination record names "ECOS-F Part Two" (lapsed) — closure must assign an authority-determined destination or record as carried (EX-FR §6.1 G3)** | EX-F §3.13; EX-FR §1, §6.1 G3 |
| ECOSF-H-148 | ED-32 | same | Chorais / Lattice Event Model Consolidation — OPEN — FUTURE CONCERN (depends on F11-FC12) | OPEN-ALLOCATED | Future authority work. **No separate successor record exists (lapsed "ECOS-F Part Two" destination) — same authority obligation as ED-31** | EX-F §3.13; EX-FR §1, §6.1 G3 |
| ECOSF-H-149 | ED-33 | same (ADR-0154) | Registry Precedence-Overlay Reconciliation — RETIRED — DISCHARGED; OB-2 / OB-4 / OB-7 deferred implementation-alignment remain | OPEN-ALLOCATED (OB items) | Future authority work (ADR-0154 is the discharge record) | EX-F §3.13; EX-FR §1 |
| ECOSF-H-150 | ED-34 | same | Confidence Recommendation Carriage Hardening (ECH-01..ECH-03) — OPEN — FUTURE CONCERN; negative determination of record (recommendations remain optional) | OPEN-ALLOCATED | RC Programme (booked into rc view 2026-12-11) + POST-1.0 horizon (ECH-02) | EX-F §3.13; EX-FR §1 |
| ECOSF-H-151 | ED-01..ED-27 (ECOS-F-cited dependencies) | root future register | Cross-consumption list — ECOS-F-originated dependencies enumerated in EX-F §3.6 (rows ECOSF-H-054..H-064) | CARRIED-ALLOCATED (register-held) | Per register (24 canonical OPEN consumption records + 3 UNESTABLISHED holding) | EX-F §3.13; EX-FR §1, §6.5 |
| ECOSF-H-152 | FUTURE-IPD-001 / 002 | `.fugue/future/ecos/FUTURE-IPD-iceberg-concerns.md` | Iceberg concerns 1/2 | CLOSED-EVIDENCED | ECOS-F:18 WS-S (consumed) | EX-F §3.13 |
| ECOSF-H-153 | FUTURE-IPD-003 / 004 / 005 | same | Iceberg concerns 3/4/5 | CLOSED-EVIDENCED | ECOS-F:18 WS-I workstream (consumed) | EX-F §3.13 |
| ECOSF-H-154 | FUTURE-IPD-006 | same | Iceberg concern 6 | OPEN-ALLOCATED | RC Programme (routed-with-destination) | EX-F §3.13; EX-F §4.2 item 20 |
| ECOSF-H-155 | ECOS-J-DEVELOPER-DOCUMENTATION-01 | `.fugue/future/ecos/FUTURE-DOC-ECOS-J-DEVELOPER-DOCUMENTATION-01.md`; origin AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 + ADDENDUM DOC-MATRIX-01 | Chord/Chorais developer documentation, examples, tutorials, walkthroughs (ESSENTIAL); no documentation production authorised by the recording; DOC-01..DOC-14 + DM-AC-01..16 acceptance requirements recorded | OPEN-ALLOCATED | ECOS-J commissioning (proposed owner ECOS-J, Plugin Formalisation; additive to RC-I11-1 / RC-P4-1 ECOS-J routing) | EX-F §3.13 |

### 3.9 Plugin Architecture corpus (programme-level, ECOS scope) (EX-F §3.14)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-156 | 0101-OQ-1..4, 0102-OQ-1..8, 0103-OQ-*, 0104-OQ-*, 0105-OQ-*, 0106-OQ-* (34 surviving of 42) | `PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW/PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW-01.md` | ADR-body open questions (34 OPEN deliberate ratification-time deferrals) | CARRIED-ALLOCATED | Future plugin-architecture governance (successor remit: ECOS-J per realignment) | EX-F §3.14 |
| ECOSF-H-157 | 0101-OQ-5, 0103-OQ-5, 0103-OQ-6, 0104-OQ-5 | same §3 | Resolved-by-later-ADR questions | CLOSED-EVIDENCED | ADR-0104 / ADR-0105 (resolved via routing) | EX-F §3.14 |
| ECOSF-H-158 | 4 routed OQs | same | Routed to non-ADR destinations | CARRIED-ALLOCATED | Runtime estate concerns, tracked OQs, forward-concern registers (recorded destinations) | EX-F §3.14 |
| ECOSF-H-159 | 15 non-OQ items | same §1 | Estate conflicts, successor obligations, housekeeping (2 housekeeping non-questions closed; 8 implementation-class items routed to ECOS-E discharge — ECOS-E closed 2026-11-06; discharge verification against ECOS-E records owed) | CARRIED-ALLOCATED | ECOS-E (discharge point) / consolidated register | EX-F §3.14 |
| ECOSF-H-160 | U-C×4 (ECOS-D closure routing: U-C1-2 / U-C2-3 / U-C3-2 / U-C4-2) | ECOS-D closure (tranche-map update) | ECOS-D un-consumed candidates → Plugin-ADR | CLOSED-EVIDENCED | ADR-0101..0106 (ratified; consumed) | EX-F §3.14 |
| ECOSF-H-161 | NATOS | ECOS-E-PREPARATORY-EVIDENCE-REVIEW/D7-ECOS-E-READINESS-ASSESSMENT (P-6 stubs) | NATOS architecture reserved concern (ECOS-E consumed the enforcement seam without characterising NATOS) | CARRIED-ALLOCATED | Future architecture lane | EX-F §3.14 |

### 3.10 ECOS-F:18 security-risk register (aggregate; binding register owns per-entry detail) (EX-F §3.16)

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-162 | LATTICE-F18-SEC-001..SEC-013 | `.fugue/future/risks/LATTICE-F-18-SECURITY.md` (binding F18-5 deliverable; register instrument ADDENDUM 01 — AUTHORITY-ECOS-F-18-F18-5-SECURITY-RISK-REGISTER-AND-FUTURE-CONCERN-CROSS-REFERENCE-01) | ECOS-F:18 security-risk register (13 entries: TM4-08, TM4-10, CI-SEC-01..12 prerequisites, production transport/enrolment/registry residuals, provenance enrichment, production federation (HIGH, NOT IMPLEMENTED / SUCCESSOR-REQUIRED), publisher authenticity, standing AB-3 condition, duplicate-republication idempotency) | CARRIED-ALLOCATED (aggregate) | Per-entry destinations in the register; SEC-013 CLOSED/MITIGATED/AUTHORITY ACCEPTED 2026-12-24 (corrective implementation of record lattice e41f5ad); seven MEDIUM references confirmed CARRIED / NOT WAIVED; **SEC-003/004/005/008/009/010/011 destinations: UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (held in unestablished holding note, backlink conditions OPEN); SEC-010 additionally blocked on ECOS-G NOT CHARTERED. The register remains binding for successor governance; this ledger defers to it rather than duplicating it. | EX-F §3.16; EX-FR §5, §6.1 |

---

## §4 ECOS-A — "Stage & Action Semantics Unification" (pre-F) — 22 rows

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-163 | §A1 (CLI Mode B wiring) | ECOS-A/SUCCESSOR_INPUTS.md §1 row 1 | CLI Mode B wiring | CLOSED-EVIDENCED | ECOS-D (consumed as D-R3, executed in ECOS-D:5) | EX-PRE §2.1 |
| ECOSF-H-164 | E1 (S7 stale pin) | ECOS-A/SUCCESSOR_INPUTS.md §1 row 2 | S7 stale pin | CLOSED-EVIDENCED | ECOS-D (executed in ECOS-D:6; 25 pass / 0 fail) | EX-PRE §2.1 |
| ECOSF-H-165 | E2 (x4914 test failure) | ECOS-A/SUCCESSOR_INPUTS.md §1 row 3 | x4914 test failure — routed to external suite owner | OPEN-ALLOCATED (external) | Suite owner (outside ECOS) — **routed-external, consumption unverified** | EX-PRE §2.1 |
| ECOSF-H-166 | E3 (XM8 re-freeze, ledger item 77) | ECOS-A/SUCCESSOR_INPUTS.md §1 row 4 | XM8 re-freeze deferred to programme closure | CLOSED-EVIDENCED | ECOS programme close (XM8 re-frozen 2026-11-25 via FCQR) | EX-PRE §2.1 |
| ECOSF-H-167 | E4 (ADR index) | ECOS-A/SUCCESSOR_INPUTS.md §1 row 5 | ADR index — routed to external ADR process | OPEN-ALLOCATED (external) | External ADR process — **routed-external, consumption unverified** | EX-PRE §2.1 |
| ECOSF-H-168 | E5 (ADR-0074 amendment) | ECOS-A/SUCCESSOR_INPUTS.md §1 row 6 | ADR-0074 amendment | OPEN-ALLOCATED (external) | External ADR process — **routed-external, consumption unverified** | EX-PRE §2.1 |
| ECOSF-H-169 | E7 (X.11 blueprint) | ECOS-A/SUCCESSOR_INPUTS.md §1 row 7 | X.11 blueprint | OPEN-ALLOCATED (external) | External — **routed-external, consumption unverified** | EX-PRE §2.1 |
| ECOSF-H-170 | E10 (draft-ADR filing) | ECOS-A/SUCCESSOR_INPUTS.md §1 row 8 | Draft-ADR filing — **no consumption evidence found anywhere; draft remains DRAFT-NOT-RATIFIED in the ECOS-A directory** | OPEN-ALLOCATED (external) | External ADR process (recorded); **potential drop — see §14** | EX-PRE §2.1; EX-PRE §3 |
| ECOSF-H-171 | E6 residuals | ECOS-A/SUCCESSOR_INPUTS.md §1 row 9 | E6 residuals — reserved for authority decision per item | OPEN-DESTINATION-PENDING | ECOS authority — **routed-external/pending-authority, unverified** | EX-PRE §2.1 |
| ECOSF-H-172 | AD-63 (dormant-estate findings) | ECOS-A/SUCCESSOR_INPUTS.md §1 row 10 | Dormant-estate findings | OPEN-ALLOCATED | Endpoint estate work — **routed-external, consumption unverified** | EX-PRE §2.1 |
| ECOSF-H-173 | DependencyGraphBuilder | ECOS-A/SUCCESSOR_INPUTS.md §1 row 11 | DependencyGraphBuilder — deferred to programme close | OPEN-DESTINATION-PENDING | ECOS programme close — **no pickup evidence; potential-drop-adjacent (deferred-to-close)** | EX-PRE §2.1; EX-PRE §3 |
| ECOSF-H-174 | HITL-3 Part 7 unknowns | ECOS-A/SUCCESSOR_INPUTS.md §1 row 12 | HITL-3 Part 7 unknowns | OPEN-ALLOCATED (external) | External HITL process — **routed-external, consumption unverified** | EX-PRE §2.1 |
| ECOSF-H-175 | §B R2 / R3 suite drift | ECOS-A/SUCCESSOR_INPUTS.md §1 row 13 | Suite drift (owners recorded as B1/B2) | OPEN-ALLOCATED (external) | Suite owners | EX-PRE §2.1 |
| ECOSF-H-176 | §B V-3 + grammar gate | ECOS-A/SUCCESSOR_INPUTS.md §1 row 14 | V-3 + grammar gate | OPEN-ALLOCATED | Grammar-gate owner | EX-PRE §2.1 |
| ECOSF-H-177 | Q3 | ECOS-A/SUCCESSOR_INPUTS.md | Dormancy classifications — standing classification | OPEN-DESTINATION-PENDING | Authority | EX-PRE §2.1 |
| ECOSF-H-178 | F-5 / F-6 residuals | ECOS-A/SUCCESSOR_INPUTS.md | F-5 / F-6 residuals | CARRIED-ALLOCATED | Later ECOS tranches | EX-PRE §2.1 |
| ECOSF-H-179 | Uncommissioned candidate: envelope-evidence surfacing | ECOS-A/SUCCESSOR_INPUTS.md | Envelope-evidence surfacing — carried explicitly by ECOS-B §5; **not re-carried by ECOS-C, ECOS-D or ECOS-CORE** | OPEN-DESTINATION-PENDING | (was ECOS-B) — **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED; potential drop between ECOS-B and ECOS-C (see §14)** | EX-PRE §2.1; EX-PRE §3 |
| ECOSF-H-180 | Uncommissioned candidate: T2 classifier expansion | ECOS-A/SUCCESSOR_INPUTS.md | T2 classifier expansion — same carry history | OPEN-DESTINATION-PENDING | (was ECOS-B) — **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED; potential drop (see §14)** | EX-PRE §2.1; EX-PRE §3 |
| ECOSF-H-181 | ADR-RX-01 standing pause | ECOS-A/SUCCESSOR_INPUTS.md | ADR-RX-01 standing pause (ECOS-A-era statement) | OPEN-DESTINATION-PENDING | Authority — closed once via the canonical pause estate (ECOSF-H-009); ECOS-A statement is a pre-F antecedent | EX-PRE §2.1 |
| ECOSF-H-182 | Cluster authority ungranted | ECOS-A/SUCCESSOR_INPUTS.md | Cluster authority ungranted (ECOS-A-era statement) | OPEN-DESTINATION-PENDING | Authority — closed once via ECOSF-H-010 | EX-PRE §2.1 |
| ECOSF-H-183 | P-R2 expired | ECOS-A/SUCCESSOR_INPUTS.md | Expired pause | OPEN-DESTINATION-PENDING | Authority | EX-PRE §2.1 |
| ECOSF-H-184 | O-R10 binding | ECOS-A/SUCCESSOR_INPUTS.md | O-R10 binding standing record (ECOS-A-era statement) | OPEN-DESTINATION-PENDING | Authority — closed once via ECOSF-H-013 | EX-PRE §2.1 |

---

## §5 ECOS-B — "Lowering Pipeline Unification" (pre-F) — 10 rows

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-185 | C-2 (provenance remainder) | ECOS-B/SUCCESSOR_INPUTS.md row 1 | Provenance remainder | CLOSED-EVIDENCED | ECOS-C (granted Q2; re-scoped D-R4; executed ECOS-D:7) | EX-PRE §2.2 |
| ECOSF-H-186 | inheritance_sanity.py RETIRE CANDIDATE (RET-1 doctrine) | ECOS-B/SUCCESSOR_INPUTS.md row 2 | Retirement candidate — **still standing unretired across ECOS-C, ECOS-D, ECOS-CORE; never retired in any in-scope record** | OPEN-DESTINATION-PENDING | Later tranches / programme (recorded) — **potential drop; restated at ECOSF-H-196, H-219 (see §14)** | EX-PRE §2.2; EX-PRE §3 |
| ECOSF-H-187 | P-5 / P-8 | ECOS-B/SUCCESSOR_INPUTS.md row 3 | P-5 / P-8 | OPEN-ALLOCATED (external to ECOS) | DX Programme — **destination recorded, out of ECOS-F scope, consumption unverifiable from in-scope records** | EX-PRE §2.2; EX-PRE §3 |
| ECOSF-H-188 | P-6 | ECOS-B/SUCCESSOR_INPUTS.md row 4 | P-6 (version-aware lowering stub family) | OPEN-ALLOCATED | ECOS-E — **consumed at ECOS-E by RE-SCOPE disposition (ECOSF-H-264); execution-side residual ambiguity flagged (Anomaly A-2)** | EX-PRE §2.2; EX-PRE §3; EX-E §2 row 32 |
| ECOSF-H-189 | _diag_golden.py | ECOS-B/SUCCESSOR_INPUTS.md row 5 | Diagnostic script — left to programme discretion | OPEN-DESTINATION-PENDING | ECOS programme (recorded) — **restated through ECOS-C/ECOS-D (see §13 duplicates)** | EX-PRE §2.2 |
| ECOSF-H-190 | R-1..R-5 (census uncertainties) | ECOS-B/SUCCESSOR_INPUTS.md row 6 | Census uncertainties 1..5 | CARRIED-ALLOCATED | Later tranches | EX-PRE §2.2 |
| ECOSF-H-191 | FM-M1 / FM-M2 trial (register §B17/§B18) | ECOS-B/SUCCESSOR_INPUTS.md; debt-register | FM trial registers | CLOSED-EVIDENCED | — (resolved 2026-10-21 via AD-FM-M3-R1, AD-FM-M12-R1) | EX-PRE §2.2 |
| ECOSF-H-192 | ECOS-B unification premise | ECOS-B closure records | Unification premise superseded by the B-1..B-8 classification-first approach | SUPERSEDED | — | EX-PRE §2.2; EX-PRE §4 |
| ECOSF-H-193 | On-disk draft ECOS-B charter (inherited from ECOS-A) | ECOS-B closure records | Draft charter superseded by APPROVED-WITH-AMENDMENTS ruling | SUPERSEDED | — | EX-PRE §2.2; EX-PRE §4 |
| ECOSF-H-194 | C-1 / C-3 criteria | ECOS-B closure records | Closure criteria classified Already Satisfied | NOT-A-FUTURE-CONCERN | — | EX-PRE §2.2 |

---

## §6 ECOS-C — "Registry Unification & Semantic Resolution" (pre-F; closed WITH RECORDED RESERVATIONS) — 19 rows

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-195 | C-2 (restated) | ECOS-C/SUCCESSOR_INPUTS.md row 1 | Provenance remainder — ADOPTED AS SUCCESSOR INPUT | CLOSED-EVIDENCED | ECOS-D (via ECOS-D:7) — DUPLICATE-LINKED to ECOSF-H-185 | EX-PRE §2.3 |
| ECOSF-H-196 | Carried items restated (P-5/P-8, P-6, inheritance_sanity.py, _diag_golden, §A5 suite-green) | ECOS-C/SUCCESSOR_INPUTS.md rows | Carried items restated unchanged | DUPLICATE-LINKED (CARRIED-ALLOCATED underlying) | ECOS-D and successors — closed once via ECOSF-H-187, H-188, H-186, H-189 | EX-PRE §2.3 |
| ECOSF-H-197 | U-C1-2 (unknown) | ECOS-C/SUCCESSOR_INPUTS.md FS-5 class | Unknown C1-2 | CLOSED-EVIDENCED | ECOS-D (censused by ECOS-D:2) | EX-PRE §2.3 |
| ECOSF-H-198 | U-C1A-1 (unknown) | ECOS-C/SUCCESSOR_INPUTS.md FS-5 class | Unknown C1A-1 | CLOSED-EVIDENCED | Closed in ECOS-C:2 (CANONICAL_EVALUATOR_ORDER) | EX-PRE §2.3 |
| ECOSF-H-199 | U-C2-3 (unknown) | ECOS-C/SUCCESSOR_INPUTS.md FS-5 class | Unknown C2-3 | CLOSED-EVIDENCED | ECOS-D (censused by ECOS-D:3) | EX-PRE §2.3 |
| ECOSF-H-200 | U-C3-1 (unknown) | ECOS-C/SUCCESSOR_INPUTS.md FS-5 class | Unknown C3-1 — ownership-fit class only; **not re-carried by ECOS-D or ECOS-CORE; directly relevant to the ECOS-F closure** | OPEN-DESTINATION-PENDING | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (recorded ownership-fit alignment to ECOS-F per class only; potential drop — see §14; must be surfaced to the closure authority) | EX-PRE §2.3; EX-PRE §3 |
| ECOSF-H-201 | U-C3-2 (unknown) | ECOS-C/SUCCESSOR_INPUTS.md FS-5 class | Unknown C3-2 | CLOSED-EVIDENCED | ECOS-D (censused by ECOS-D:4) | EX-PRE §2.3 |
| ECOSF-H-202 | U-C3-3 (unknown, Future RC) | ECOS-C/SUCCESSOR_INPUTS.md FS-5 class | Unknown C3-3 — ownership-fit class only; not re-carried by ECOS-D/CORE | OPEN-DESTINATION-PENDING | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (potential drop — see §14) | EX-PRE §2.3; EX-PRE §3 |
| ECOSF-H-203 | U-C3-4 (unknown) | ECOS-C/SUCCESSOR_INPUTS.md FS-5 class | Unknown C3-4 — ownership-fit class only; aligns ECOS-E per class; not re-carried | OPEN-DESTINATION-PENDING | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (potential drop — see §14) | EX-PRE §2.3; EX-PRE §3 |
| ECOSF-H-204 | U-C4-1 (unknown) | ECOS-C/SUCCESSOR_INPUTS.md FS-5 class | Unknown C4-1 — ownership-fit class only; aligns ECOS-E per class; not re-carried | OPEN-DESTINATION-PENDING | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (potential drop — see §14) | EX-PRE §2.3; EX-PRE §3 |
| ECOSF-H-205 | U-C4-2 (unknown) | ECOS-C/SUCCESSOR_INPUTS.md FS-5 class | Unknown C4-2 | CLOSED-EVIDENCED | ECOS-D (censused by ECOS-D:4) | EX-PRE §2.3 |
| ECOSF-H-206 | U-C5-1 (Authority Reserved) | ECOS-C/SUCCESSOR_INPUTS.md | Authority-reserved concern; no destination assigned | OPEN-DESTINATION-PENDING | ECOS authority — **surfaced to the closure authority alongside the potential drops (per EX-PRE §4 anomaly 8)** | EX-PRE §2.3; EX-PRE §4 |
| ECOSF-H-207 | 5 closure reservations | ECOS-C/SUCCESSOR_INPUTS.md reservations block | Five closure reservations (ECOS-C closed WITH RECORDED RESERVATIONS 2026-10-21) | OPEN-DESTINATION-PENDING | Programme record — **surfaced to the closure authority alongside the potential drops (per EX-PRE §4 anomaly 8)** | EX-PRE §2.3; EX-PRE §4 |
| ECOSF-H-208 | FS-5 register (20 entries) | ECOS-C closure records | FS-5 unknown-register carried forward | CARRIED-ALLOCATED | Later tranches | EX-PRE §2.3 |
| ECOSF-H-209 | Tension register (5) | ECOS-C closure records | Tension register | CARRIED-ALLOCATED | Later tranches | EX-PRE §2.3 |
| ECOSF-H-210 | Themes register (11) | ECOS-C closure records | Themes register | CARRIED-ALLOCATED | Later tranches | EX-PRE §2.3 |
| ECOSF-H-211 | Identity concerns (3) | ECOS-C closure records | Identity concerns | CARRIED-ALLOCATED | Later tranches | EX-PRE §2.3 |
| ECOSF-H-212 | Future-alignment items (6) | ECOS-C closure records | Future-alignment items | CARRIED-ALLOCATED | Later tranches | EX-PRE §2.3 |
| ECOSF-H-213 | Closure criterion (d) | ECOS-C closure records | Criterion (d) SATISFIED AS INTERPRETED (AN-ECOS-C-01) | NOT-A-FUTURE-CONCERN | — | EX-PRE §2.3 |

---

## §7 ECOS-D — "Plugin Formalisation 1st Pass" (pre-F) — 6 rows

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-214 | Plugin-architecture ADR vehicle (PG/DE/CA/FB registers + U-C1-2/U-C2-3/U-C3-2/U-C4-2) | ECOS-D/SUCCESSOR_INPUTS.md | Designated successor ADR vehicle — NOT commissioned by ECOS-D; consumed: ADR-0101–0106 drafted/ratified tranche-externally, implemented by ECOS-CORE | CLOSED-EVIDENCED | ADR-0101–0106 → ECOS-CORE (consumption evidenced) | EX-PRE §2.4; EX-PRE §3 chain 4 |
| ECOSF-H-215 | P-4 (strip_injected_values DEFER) | ECOS-D/SUCCESSOR_INPUTS.md | strip_injected_values — deferred explicitly | OPEN-ALLOCATED | ECOS-I or successor plugin ADR | EX-PRE §2.4 |
| ECOSF-H-216 | XM8 +1 (census 78F) | ECOS-D/SUCCESSOR_INPUTS.md | XM8 census increment — deferred to programme close | CLOSED-EVIDENCED | ECOS programme close (same FCQR re-freeze as E3; consumed 2026-11-25) | EX-PRE §2.4 |
| ECOSF-H-217 | §E1 note | ECOS-D/SUCCESSOR_INPUTS.md | Disposition note "proposed, never performed" — **the governance action it proposes was never executed** | OPEN-DESTINATION-PENDING | Programme-record governance — **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED (flagged potential drop — see §14)** | EX-PRE §2.4; EX-PRE §3 |
| ECOSF-H-218 | Plugin-ADR drafting | ECOS-D/SUCCESSOR_INPUTS.md | Plugin-ADR drafting reserved to protected-area authority | OPEN-DESTINATION-PENDING | Authority (recorded) — consumption evidenced via the external ADR-0101–0106 track (ECOSF-H-214) | EX-PRE §2.4 |
| ECOSF-H-219 | Carried obligations unchanged (§A5 suite-green, P-5/P-8, P-6, inheritance_sanity.py, _diag_golden) | ECOS-D/SUCCESSOR_INPUTS.md | Carried obligations restated | DUPLICATE-LINKED (CARRIED-ALLOCATED underlying) | ECOS-CORE / successors — closed once via ECOSF-H-186..H-189 | EX-PRE §2.4 |

---

## §8 ECOS-CORE — "Plugin Foundation Implementation" (pre-F; TIER-3 user-commission charter) — 12 rows

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-220 | S-1 (XM8 lockdown refresh) | ECOS-CORE/SUCCESSOR_INPUTS.md S-1 | XM8 lockdown refresh | CLOSED-EVIDENCED | Programme closure (XM8 re-frozen 2026-11-25, FCQR) — DUPLICATE-LINKED to ECOSF-H-166/H-216/H-011 estate | EX-PRE §2.5 |
| ECOSF-H-221 | S-2 (Batch M failures) | ECOS-CORE/SUCCESSOR_INPUTS.md S-2 | HITL-3 Batch M failures | OPEN-ALLOCATED | Later tranche / programme — DUPLICATE-LINKED to ECOSF-H-041 | EX-PRE §2.5 |
| ECOSF-H-222 | S-3 (M5S4A timeouts) | ECOS-CORE/SUCCESSOR_INPUTS.md S-3 | M5S4A timeouts | OPEN-ALLOCATED | Later tranche / programme — DUPLICATE-LINKED to ECOSF-H-042 | EX-PRE §2.5 |
| ECOSF-H-223 | S-4 (repo-wide operational debt) | ECOS-CORE/SUCCESSOR_INPUTS.md S-4 | Repository-wide operational debt | OPEN-ALLOCATED | Programme-wide — DUPLICATE-LINKED to ECOSF-H-043 | EX-PRE §2.5 |
| ECOSF-H-224 | S-5 (G-2/G-3/G-4) | ECOS-CORE/SUCCESSOR_INPUTS.md S-5 | G-2/G-3/G-4 items | OPEN-ALLOCATED | ECOS-E (recorded destination) | EX-PRE §2.5 |
| ECOSF-H-225 | S-6 (G-5) | ECOS-CORE/SUCCESSOR_INPUTS.md S-6 | G-5 item (hub.py docstring linkage review lineage) | OPEN-ALLOCATED | Architecture review — **also carried through the ECOS-E open summary (ECOSF-H-266); pre-existing destination governs** | EX-PRE §2.5; EX-E §2 row 34 |
| ECOSF-H-226 | S-7 (GAP-01/02/06/07/08) | ECOS-CORE/SUCCESSOR_INPUTS.md S-7 | GAP-01/02/06/07/08 routed to DX Programme | OPEN-ALLOCATED (DUPLICATE-LINKED with ECOS-HELLO gap report) | DX Programme — closed once via the underlying gap estate (ECOSF-H-039 / H-232) | EX-PRE §2.5; EX-PRE §4 |
| ECOSF-H-227 | S-8 (GAP-03/04/05) | ECOS-CORE/SUCCESSOR_INPUTS.md S-8 | GAP-03/04/05 routed to ECOS-E / platform | OPEN-ALLOCATED (DUPLICATE-LINKED with ECOS-HELLO gap report) | ECOS-E / platform — closed once via the underlying gap estate | EX-PRE §2.5; EX-PRE §4 |
| ECOSF-H-228 | S-9 (verb-guard referral) | ECOS-CORE/SUCCESSOR_INPUTS.md S-9 | Lexical verb guard referral | OPEN-ALLOCATED | Verb-guard owner — **also carried through the ECOS-E open summary (ECOSF-H-266)** | EX-PRE §2.5; EX-E §2 row 34 |
| ECOSF-H-229 | S-10 (topology) | ECOS-CORE/SUCCESSOR_INPUTS.md S-10 | Topology item | OPEN-ALLOCATED | Programme record | EX-PRE §2.5 |
| ECOSF-H-230 | FM-M6 Project Scope formalisation | ECOS-CORE closure session log | Project Scope as first-class model — recorded at ECOS-CORE as a future concern with no recorded destination; **current state of record: CONSUMED-BY-FM-M8 for work-state and tranche-lifecycle scope (ADDENDUM 02, AUTHORITY-FUGUE-FM-M8-RATIFICATION-AND-IMPLEMENTATION-DIRECTION-01 §4/§5; disposition record RAT-D3) + residual future concern (Project Scope model; Themes; project-level ownership; cross-cutting ADR representation; project-level provenance/discovery surfaces) deliberately held in the FM-M6 record itself by design (anti-duplication instruction) — no covering future concern exists elsewhere; not to be pursued pending the Recommended Future Trigger** | CLOSED-EVIDENCED (consumed by FM-M8; residual held in-record by design) — ECOS-CORE-era classification was OPEN-DESTINATION-PENDING | FM-M8 (consumed; RAT-D3); residual held in `future/FM-M6-CANDIDATE-project-scope-future-concern.md` by design | EX-PRE §2.5; EX-PRE §3; EX-FR §2.7 |
| ECOSF-H-231 | OQ-7 | ECOS-CORE closure records | OQ-7 — decided (Decision B) | CLOSED-EVIDENCED | — (decided) | EX-PRE §2.5 |

---

## §9 ECOS-HELLO — separate programme (not an ECOS tranche, per its own closure scope note) — 1 row

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-232 | GAP-01..GAP-08 (8 gaps, all NON-BLOCKING) | ECOS-HELLO/closure-authority-record.md | Eight non-blocking gaps routed to DX / ECOS-E / Platform Follow-Up | OPEN-ALLOCATED (DUPLICATE-LINKED with ECOS-CORE S-7 / S-8 — same underlying gap report, two ledger entries; closed once via the underlying gap estate with ECOSF-H-039) | DX / ECOS-E / Platform Follow-Up | EX-PRE §2.6; EX-PRE §4 |

---

## §10 ECOS-E — provider/memory expansion tranche family (E:1..E:15, FC-001..006, ECOS-I-CR-001..005) — 37 rows

| Stable ID | Original ID | Origin | Subject | Classification | Destination of record | Citation |
|---|---|---|---|---|---|---|
| ECOSF-H-233 | ECOS-E-FC-001 | ECOS-E-FC-001 directive file | Provider Configuration, Admissibility & Configuration Ownership — directive Status: OPEN in file; answered by E:6; consumed-or-disclosed lineage completed by FC-003A→FC-004B ("shall not re-open") | CLOSED-EVIDENCED (via successor chain; **no standalone terminal authority record — record-shape gap, Anomaly A-1**) | Provider/engine families inherit configuration ownership via FC-004B blueprints | EX-E §2 row 1; EX-E §4 A-1 |
| ECOSF-H-234 | ECOS-E-FC-002 | ECOS-E-FC-002-DISPOSITION-AND-SUCCESSOR-ROUTING | Abyss / Memory Boundary Assessment — BOUNDED / CLOSED FOR ECOS-E | CLOSED-EVIDENCED | Successor concern DX-FC-ABYSS-001 created | EX-E §2 row 2 |
| ECOSF-H-235 | DX-FC-ABYSS-001 | Created by ECOS-E-FC-002 disposition; register `.fugue/future/dx/DX-FC-ABYSS-001-abyss-provider-expansion.md` | Abyss Provider Expansion (multiple storage-provider implementations behind stable `abyss://`) — **the most direct ECOS-E→ECOS-F routed obligation; consumption by ECOS-F not evidenced in ECOS-E records (ECOS-F not opened at ECOS-E closure); must be dispositioned at ECOS-F programme closure** | OPEN-ALLOCATED | ECOS-F scope (Abyss mechanics; "future evolution belongs under DX / Knowledge / Content expansion") per SUCCESSOR_INPUTS §1 row 12; DX directory holds the record | EX-E §2 row 3; EX-E §3 Chain 2; EX-FR §2.5 |
| ECOSF-H-236 | ECOS-E-FC-003A | ECOS-E-FC-003A-AUTHORITY-DISPOSITION | Configuration Consumption Assessment (Model v1) | CLOSED-EVIDENCED | Consumed by FC-003B / E:8 | EX-E §2 row 4 |
| ECOSF-H-237 | ECOS-E-FC-003B | ECOS-E-FC-003B-AUTHORITY-CLOSURE-STATEMENT | Configuration Consumption Implementation (CED-21 RESOLVED WITHIN BASELINE) | CLOSED-EVIDENCED | — (consumed; config path Declared→…→Observed) | EX-E §2 row 5 |
| ECOSF-H-238 | ECOS-E-FC-004 | ECOS-E-FC-004-AUTHORITY-CLOSURE-STATEMENT (+ DIRECTIVE-UPDATE, Filtered posture) | Provider Configuration Governance (Reject ADOPTED, Warn ADOPTED, Ignore PERMITTED conditional on disclosure; ADR-0068 SUPERSEDED documentation-only) | CLOSED-EVIDENCED | Governance outcomes implemented by FC-004B; inherited by future families | EX-E §2 row 6 |
| ECOSF-H-239 | FC-004 residual — "Filtered" configuration posture | ECOS-E-FC-004B-AUTHORITY-CLOSURE-STATEMENT / ledger §5 | "Filtered" posture — RECOGNISED, DISTINCT, RESERVED; adoption deferred pending (a) machine-readable consumed-configuration surface and (b) hydration→runtime enforcement seam; "no implementation authorised"; **not routed in SUCCESSOR_INPUTS** | OPEN-DESTINATION-PENDING | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (future home identified between hydration and provider runtime; "future authority action" — confirm a recorded home exists before ECOS-F closure; Anomaly A-4) | EX-E §2 row 7; EX-E §4 A-4 |
| ECOSF-H-240 | ECOS-E-FC-004B | ECOS-E-FC-004B-AUTHORITY-CLOSURE-STATEMENT | Configuration Governance Implementation (GI-1..GI-5 complete; acceptance matrix PASS) | CLOSED-EVIDENCED | Future provider/engine families inherit via onboarding template | EX-E §2 row 8 |
| ECOSF-H-241 | ECOS-E-FC-005 (+ Addendum A1) | ECOS-E-FC-005-AUTHORITY-CLOSURE-STATEMENT; APS-MEM-001 | Execution Memory Boundary Assessment (APS-MEM-001 ADOPTED) | CLOSED-EVIDENCED | Architecture realised by FC-006 | EX-E §2 row 9 |
| ECOSF-H-242 | ECOS-E-FC-006 | ECOS-E-FC-006-AUTHORITY-DISPOSITION | Execution Memory & Persistence Boundary Architecture (ADR-0107–0111 ratified) | CLOSED-EVIDENCED | — | EX-E §2 row 10 |
| ECOSF-H-243 | ECOS-I-CR-001 | ECOS-I-CR-001-transport-encoding-declaration | Transport / Encoding Declaration — ROUTED TO ECOS-I; retirement candidate confirmed (E:2 modelling position; CED-1 POSITION RECORDED); **closure never executed ("closure remains an authority act")** | OPEN-ALLOCATED | ECOS-I — outstanding authority act (status-field vs routing-table divergence recorded, not synchronised — Anomaly A-5) | EX-E §2 row 11; EX-E §4 A-5 |
| ECOSF-H-244 | ECOS-I-CR-002 | ECOS-I-CR-002-embedding-boundary | Embedding Boundary (AI/Memory/Knowledge) — OPEN / ROUTED TO ECOS-I; AI-side representation resolved by E:2; cross-family question deliberately untouched; CED-17 REMAIN OPEN | CARRIED-ALLOCATED | Recorded consumer set: ECOS-I; secondary: ECOS-F (Knowledge & Content) — **ECOS-F is a named consumer; obligation must be checked at ECOS-F closure** | EX-E §2 row 12; EX-E §3 Chain 4 |
| ECOSF-H-245 | ECOS-I-CR-003 | ECOS-I-CR-003-provider-identity-granularity | Provider Identity Granularity Under Multi-Protocol Surfaces — ROUTED TO ECOS-I; retirement candidate confirmed; closure never executed | OPEN-ALLOCATED | ECOS-I — outstanding authority act (Anomaly A-5) | EX-E §2 row 13 |
| ECOSF-H-246 | ECOS-I-CR-004 | ECOS-I-CR-004-deployment-gated-capability-semantics | Deployment-Gated Capability Semantics — conditional retirement recommended subject to E:6 validation (first closure branch satisfied at modelling level); closure act never executed | OPEN-ALLOCATED | ECOS-I — outstanding authority act (Anomaly A-5) | EX-E §2 row 14 |
| ECOSF-H-247 | ECOS-I-CR-005 | ECOS-I-CR-005-authentication-posture-metadata | Authentication Posture Metadata — REMAINS ROUTED; `auth-posture` declaration home recorded by E:2; contract-metadata adoption decision unsettled | CARRIED-ALLOCATED | ECOS-I; secondary: ECOS-H (Identity & Trust — trust architecture reserved, BC-3) | EX-E §2 row 15; EX-E §3 Chain 5 |
| ECOSF-H-248 | AE-6 | E:4 report; E:7 authority closure statement; CED-14 | Memory-space identity level (ladder L3) — RESOLVED WITHIN BASELINE / RETIRED by E:7 authority | CLOSED-EVIDENCED | — (Spaces slot; within ADR-0101 §5.3) | EX-E §2 row 16 |
| ECOSF-H-249 | AE-7 | E:7 authority closure statement (L154–180); CED-15 | Retrieval fidelity vs deterministic replay — REMAIN OPEN; escalation candidacy retained; fidelity conditions representable/discoverable but not consumed; "No ECOS-I concern record is authorised" | OPEN-ALLOCATED | ECOS-I candidate / authority — **candidacy retained, no filed concern record (Anomaly A-6); ECOS-I re-pin or ECOS-F closure must show where the candidacy was dispositioned** | EX-E §2 row 17; EX-E §4 A-6 |
| ECOSF-H-250 | PR-1 / CED-10 | contract-evolution-delta-ledger §4 (CED-10); E:6 validation record | Condition-evaluation / nested-declaration vocabulary in provider path — VALIDATED by E:6; REMAIN OPEN | OPEN-DESTINATION-PENDING | Recorded destination: "Consumption-guidance question owned by ECOS-E:6" (a **closed** unit) — **no successor-inputs row; UNASSIGNED — AUTHORITY DETERMINATION REQUIRED (Anomaly A-3)** | EX-E §2 row 18; EX-E §4 A-3 |
| ECOSF-H-251 | PR-2 / CED-11 | ledger §4 (CED-11); E:6 report DV-2…DV-6 | Declaration inertness at selection/invocation — REMAIN OPEN; strongest AI-track escalation candidate | OPEN-ALLOCATED | Authority / ECOS-I (SUCCESSOR_INPUTS §1 row 7: "mirrors AE-7 handling") — candidacy retained for authority (Anomaly A-6) | EX-E §2 row 19; EX-E §4 A-6 |
| ECOSF-H-252 | PR-3 / CED-12 | ledger §4 (CED-12); E:6 validation record | Per-surface capability reachability / streaming gate — VALIDATED by E:6; REMAIN OPEN (transport forces `stream:false` vs adapter `supports_streaming: true`, live-observed) | OPEN-DESTINATION-PENDING | Recorded destination: "Owned by E:6 (consumption-guidance)" (a **closed** unit) — **no successor-inputs row; UNASSIGNED — AUTHORITY DETERMINATION REQUIRED (Anomaly A-3)** | EX-E §2 row 20; EX-E §4 A-3 |
| ECOSF-H-253 | CED-9 (DE-2/DE-3) | ledger §4; SUCCESSOR_INPUTS §1 row 8 | Dependency-declaration format — OPEN, inherited at tranche open, untouched; no format decision authorised | CARRIED-ALLOCATED | ECOS-I 2nd Pass (delta reconciliation) / authority for any format decision | EX-E §2 row 21 |
| ECOSF-H-254 | CED-15 | ledger §4; E:5 position | Approximate-retrieval fidelity conditions vs protocol determinism vocabulary — REMAIN OPEN (representation resolved; protocol-vocabulary question open) | CARRIED-ALLOCATED | ECOS-I 2nd Pass | EX-E §2 row 22 |
| ECOSF-H-255 | CED-17 | ledger §4; E:5 Embedding Participation slot | Embedding ownership postures crossing the family boundary — REMAIN OPEN; postures A/B/C declared; no protocol-placement decision | CARRIED-ALLOCATED (DUPLICATE-LINKED to CR-002, ECOSF-H-244) | ECOS-I 2nd Pass / consumers ECOS-F, ECOS-I | EX-E §2 row 23; EX-E §4 A-7 |
| ECOSF-H-256 | CED-18 | ledger §4; E:6 report §5/§7 | Registry version hardcoded "1.0.0"; two registration paths with different enforcement depth | DUPLICATE-LINKED (same pressure as CR-003, ECOSF-H-245) | Linked to CR-003 retirement candidacy — no independent successor-inputs row | EX-E §2 row 24; EX-E §4 A-7 |
| ECOSF-H-257 | CED-19 | ledger §4; E:6 report DV-2…DV-6 | Capability declarations inert (supported_models unchecked; supports_tools ungated; streaming gate fail-open; certification engine unwired) | DUPLICATE-LINKED (same pressure as PR-1/PR-2, ECOSF-H-250/H-251) | Same pressure as PR-1/PR-2 — no independent successor-inputs row | EX-E §2 row 25; EX-E §4 A-7 |
| ECOSF-H-258 | CED-20 | ledger §4; E:6 authority closure statement §Contract Evolution Determination | Declarative bundle discovery disjoint from runtime invocation registry; compatibility schema stripped at hub ingestion (dead data) | OPEN-DESTINATION-PENDING | Recorded destination: "Consumer ECOS-E:7+ / authority" — **no consumption or successor-inputs row found; UNASSIGNED — AUTHORITY DETERMINATION REQUIRED (Anomaly A-3)** | EX-E §2 row 26; EX-E §4 A-3 |
| ECOSF-H-259 | GC-01…GC-07 | ECOS-E-12-AUTHORITY-DISPOSITION; ECOS-E-A1 addendum; registered `.fugue/future/gov/ECOS-E-12-concern-records.md` | Capability trust evaluation; verification governance; maturity governance; compliance governance; admissibility governance; provider certification; provider governance — registered, discoverable, authoritatively filed; ownership ratified; no GOV work commissioned by ECOS-E | OPEN-ALLOCATED | GOV — ratified ownership ("shall not remain ECOS-E concerns"); GC-06 explicitly sequenced to begin only after deployment ownership exists | EX-E §2 row 27; EX-FR §2.3 |
| ECOSF-H-260 | RC-E15-1 / RC-E15-2 / RC-E15-3 | ECOS-E-15-AUTHORITY-DISPOSITION (INV-E15-2/3/4); registered `.fugue/future/rc/ECOS-E-15-concern-records.md` | File-path provider carriage; test-corpus hardening & cohesion; harness reliability & tooling hygiene (ruff absent from venv; canon-status stale) — registered, not commissioned | OPEN-ALLOCATED | RC — ratified ownership | EX-E §2 row 28; EX-FR §2.4 |
| ECOSF-H-261 | INV-E14-5 / INV-E14-8 | ECOS-E-14-AUTHORITY-DISPOSITION (Outstanding Findings Determination) | Filter-key coverage asymmetry; continuity-class declaration gaps — explicit implementation inventory, unresolved; "no finding silently carried" | CARRIED-ALLOCATED | Implementation inventory — consumers: successor provider tranches and/or RC | EX-E §2 row 29 |
| ECOSF-H-262 | O9 / HITL-4 residual | ECOS-E-RECONCILIATION-AUTHORITY-DISPOSITIONS (Finding A); reconciliation-report §4; SUCCESSOR_INPUTS §3 row 2 | Multi-node validation execution (inputs prepared, never commissioned) — Finding A reconciled by mapping (5 realised O9 hook surfaces; 6 governance-facing HITL-4 input structures) | OPEN-ALLOCATED (execution pending; mapping closed) | GOV / future HITL-4 programme — execution remains out of scope per DECOR Non-Goals | EX-E §2 row 30; EX-E §3 Chain 9 |
| ECOSF-H-263 | Contract Evolution Delta Ledger discipline (Finding B) | ECOS-E-RECONCILIATION-AUTHORITY-DISPOSITIONS (Finding B); ledger §5 tail | Ledger-discipline gap — PARTIAL-RECORDED → ACCEPTED as Administrative Gap; explicit recorded instruction that successor tranches must not assume ledger §4 discipline self-resumes | OPEN-ALLOCATED (obligation routed; gap itself accepted/closed) | ECOS-F/G/H charters + ECOS-I (SUCCESSOR_INPUTS §3 row 1) | EX-E §2 row 31; EX-E §3 Chain 10 |
| ECOSF-H-264 | P-6 (version-aware lowering stub family, `chorais/execution/versioning.py:73-146`) | ECOS-E-10-P-6-DISPOSITION-REPORT | RE-SCOPE (not Adopt/Reject/Defer): original consumption premise revoked; capability-versioning half superseded by ADR-0114 Determination 7; RETAIN-PENDING chain (ECOS-B §8 → ECOS-C → ECOS-D → ECOS-E) "terminates with this formal disposition" | CLOSED-EVIDENCED (dispositioned; **residual implementation-debt ambiguity flagged — Anomaly A-2: P6-5 names "the E:11+ implementation sweep" gated by unresolved U2 dynamic-dispatch reachability, but reconciliation §8 and SUCCESSOR_INPUTS row 11 record "DISPOSITIONED / Closed route — no successor dependency"; no in-corpus record evidences the sweep consuming the stub inventory; the memory-programme stake is closed, the execution-side stub debt's owner at ECOS-E closure is unrecorded — verify it was not silently abandoned**) | Recorded in P6-5 as "routes to the E:11+ implementation sweep" vs "DISPOSITIONED / Closed route — no successor dependency" (both recorded; see Anomaly A-2) | EX-E §2 row 32; EX-E §4 A-2; EX-E §3 Chain 11 |
| ECOSF-H-265 | External provider mechanics (D-25 assessed-only memory providers: Redis, PostgreSQL/pgvector, S3, Qdrant, mem0; D-26 implemented-only AI providers beyond Ollama) | BATCH_ECOS-E_CAPABILITY_ASSESSMENT §2/§6; SUCCESSOR_INPUTS §2 rows 7–8, §4 item 1 | Assessed-only / implemented-only estates — explicitly NOT inherited as capability ("landscape evidence exists; platform mechanics were not built") | OPEN-DESTINATION-PENDING | Recorded: "future tranches or provider-governance line" (**non-specific destination** — confirm ECOS-F's charter/consumption covers or explicitly re-routes these estates; Anomaly A-10) | EX-E §2 row 33; EX-E §4 A-10 |
| ECOSF-H-266 | S-6 / S-7 / S-9 (inherited routed items, pre-ECOS-E) | ECOS-E TRANCHE_OPEN_SUMMARY | Inherited carried items noted as remaining with their recorded destinations — untouched by ECOS-E | CARRIED-ALLOCATED (inherited; not ECOS-E-created) | Their pre-existing recorded destinations (ECOS-CORE rows ECOSF-H-225 / H-226 / H-228) — **verify those destinations at programme closure, not via ECOS-E records (Anomaly A-12)** | EX-E §2 row 34; EX-E §4 A-12 |
| ECOSF-H-267 | Closed verification items (aggregate: INV-8B-1; F-8A-1; INV-9-6, INV-9-10, INV-9-12; INV-E13-7; INV-E15-1) | E:8B/8E/13/14/15 authority records; reconciliation §8 | Historical Drift, repair, Faiss misadvertisement, silent filter discard, silent delete success, MemoryAdapter typing, CLI Mode B golden drift — all CLOSED with recorded determinations | CLOSED-EVIDENCED | — (closed via E:13/E:14 capability gating, E:14, E:15 Golden Verification Determination) | EX-E §2 row 35 |
| ECOSF-H-268 | ADR-0068 | ledger §5 (FC-004 narrative); CORE-D2 record | Certification engine placement — confirmed never ratified; documentation-only by own Decision; no replacement catalogue introduced | SUPERSEDED | — | EX-E §2 row 36 |
| ECOSF-H-269 | Reconciliation Findings A / B / C (evidence-gap findings) | ECOS-E-RECONCILIATION-AUTHORITY-DISPOSITIONS; reconciliation-report §3–§5 | Evidence-gap findings — all dispositioned by authority and ratified (A: PARTIAL-RECORDED, reconcile by mapping; B: PARTIAL-RECORDED, ACCEPTED; C: UNRECORDED, ECOS-HELLO executed — 7 passed / 0 failed) | CLOSED-EVIDENCED | — (in-tranche resolution; Finding A residual → ECOSF-H-262; Finding B residual → ECOSF-H-263) | EX-E §2 row 37 |

ECOS-E programme posture of record: ECOS-E CLOSED 2026-11-06 (programme closure act; 11 outcomes ESTABLISHED; governing corpus ADR-0093 + ADR-0107–0114 valid — No ADR Amendment / No Extension / No Successor ADR; operational readiness 79.0/100 READY WITH FINDINGS — deductions are verification/test/tooling hygiene, not architecture defects; ownership: GOV owns GC-01..GC-07, RC owns verification/hardening). The 2026-11-06 blocked-closure event (missing Tiers 5/6/7) was RESOLVED by the remediation authority direction and ratification — no BLOCKED concern remains open from that event; `TRANCHE_CLOSURE_BLOCKED.md` is retained as evidence, not an open blocker (Anomaly A-8).

---

## §11 Tallies

Recorded extraction tallies are preserved approximately as recorded. Where the ledger rows support exact counts, the row-level derivation is given alongside. Divergence between the recorded approximations and the row-level derivation is expected: the recorded tallies were compiled before row-level enumeration, and bulk rows (pause estates, register-held populations, multi-item rows, duplicate-linked restatements) are counted per-row here.

### ECOS-F lineage (F:1..F:7 + POST-7-RESTART + F:8..F:18) — 162 ledger rows (ECOSF-H-001..H-162)

| Classification | Recorded tally (approximate, as recorded) | Ledger-row-derived count |
|---|---|---|
| CLOSED-EVIDENCED | ~40 | 45 |
| OPEN-ALLOCATED | ~27 | 32 |
| OPEN-DESTINATION-PENDING | ~9 | 8 |
| CARRIED-ALLOCATED | ~45 | 70 |
| BLOCKED | 3 (DF-C, F12-C, P5·AG-4) | 3 (ECOSF-H-078 DF-C, H-079 F12-C, H-118 P5/P5-R) |
| DUPLICATE-LINKED (inventory restatements, underlying carried) | — (counted once via canonical rows) | 2 (H-045, H-052) |
| SUPERSEDED | 1 | 1 (H-051) |
| NOT-A-FUTURE-CONCERN | — | 3 (H-050 SRI, H-065 D-1, H-086 WTW-9) |

Sub-group split (derived): **F:1..F:7 + programme-wide (51 rows):** 18 CLOSED / 2 OPEN-ALLOCATED / 1 OPEN-DESTINATION-PENDING / 28 CARRIED / 0 BLOCKED / 1 SUPERSEDED / 1 NOT-A-FUTURE-CONCERN. **POST-7-RESTART (2 rows):** 1 CLOSED / 1 DUPLICATE-LINKED. **F:8..F:18 (109 rows):** 26 CLOSED / 30 OPEN-ALLOCATED / 7 OPEN-DESTINATION-PENDING / 41 CARRIED / 3 BLOCKED / 2 NOT-A-FUTURE-CONCERN.

### Pre-F programmes (ECOS-A, ECOS-B, ECOS-C, ECOS-D, ECOS-CORE, ECOS-HELLO) — 70 ledger rows (ECOSF-H-163..H-232)

| Classification | Recorded tally (as recorded) | Ledger-row-derived count |
|---|---|---|
| CLOSED-EVIDENCED | 15 | 15 |
| OPEN-ALLOCATED | 22 | 22 |
| OPEN-DESTINATION-PENDING | 18 | 20 |
| CARRIED-ALLOCATED | 8 | 9 |
| BLOCKED | 0 | 0 |
| SUPERSEDED | 2 | 2 (H-192, H-193) |
| NOT-A-FUTURE-CONCERN | — | 2 (H-194, H-213) |
| Duplicate groups | 3 | 3 (see §13: gap-report group; carried-obligation restatement group; XM8 re-freeze restatement group) |

Per programme (derived): ECOS-A 3/9/9/1/0/0 (+0 NAFC) = 22 · ECOS-B 2/2/2/1/0/2 (+1 NAFC) = 10 · ECOS-C 6/0/6/6/0/0 (+1 NAFC) = 19 · ECOS-D 2/1/2/1/0/0 = 6 · ECOS-CORE 2/9/1/0/0/0 = 12 · ECOS-HELLO 0/1/0/0/0/0 = 1. (ECOS-C's 6 OPEN-DESTINATION-PENDING include the 4 potential-drop unknowns U-C3-1/U-C3-3/U-C3-4/U-C4-1 — the source of the +2 divergence from the recorded 18.)

### ECOS-E — 37 ledger rows (ECOSF-H-233..H-269)

| Classification | Recorded tally (exact of record) | Ledger-row-derived count |
|---|---|---|
| CLOSED-EVIDENCED | 12 | 12 |
| OPEN-ALLOCATED | 10 | 10 |
| OPEN-DESTINATION-PENDING | 5 | 5 |
| CARRIED-ALLOCATED | 7 | 7 |
| BLOCKED | 0 (2026-11-06 closure blocker RESOLVED) | 0 |
| DUPLICATE-LINKED | 2 rows | 2 rows (H-256 CED-18↔CR-003; H-257 CED-19↔PR-1/PR-2) + CED-17 (H-255) carried with dup-linkage to CR-002 |
| SUPERSEDED | 1 | 1 (H-268 ADR-0068) |
| NOT-A-FUTURE-CONCERN | 0 | 0 |

### Grand totals

| Group | Ledger rows |
|---|---|
| ECOS-F lineage (F:1..F:18 + POST-7-RESTART) | 162 |
| Pre-F programmes | 70 |
| ECOS-E | 37 |
| Anomaly-disposition register (§12 — cross-references, not double-counted) | 40 |
| **Total stable rows** | **309 (ECOSF-H-001..H-309)** |

---

## §12 Conflict/anomaly disposition register — 40 rows (ECOSF-H-270..H-309)

Each conflict/anomaly from each extraction ledger's anomaly section is dispositioned here by its own row or a cross-reference to the ledger row where it is dispositioned. Anomaly rows are cross-references and are **not** double-counted in the §11 tallies.

### 12.1 ECOS-F extraction conflicts/anomalies 1..20 (EX-F §4.2) — ECOSF-H-270..H-289

| Stable ID | Anomaly | Subject | Classification | Disposition / cross-reference | Citation |
|---|---|---|---|---|---|
| ECOSF-H-270 | EX-F §4.2 item 1 | Dormancy-topology conflict: PROGRAMME-DORMANCY-ECOS-01 topology text is the inverse of the ratified realignment mapping (ECOS-G = data & flow / ECOS-H = identity & trust / ECOS-I = second-pass plugin in the dormancy text); uncorrected under the P-3 no-rewrite rule | NOT-A-FUTURE-CONCERN (record-integrity acknowledgment) | The closure record must acknowledge the conflict so the dormancy text is not consumed as current topology; realignment of 2026-12-11 governs | EX-F §4.2 item 1 |
| ECOSF-H-271 | EX-F §4.2 item 2 | Original ECOS-F remit vs realised remit; the letter ECOS-G reused with a new remit — standing ambiguity for any record citing "ECOS-G" without a date | NOT-A-FUTURE-CONCERN | Cross-reference ECOSF-H-051 (SUPERSEDED) | EX-F §4.2 item 2 |
| ECOSF-H-272 | EX-F §4.2 item 3 | WS-S three-way routing supersession (REALIGNMENT-01 → CLARIFICATION-01 → F17-PRESERVATION → RATIFICATION-01 SD-1..SD-3) | CLOSED-EVIDENCED | Cross-reference ECOSF-H-048; the closure record should cite SD-1..SD-3 explicitly when disposing WS-S | EX-F §4.2 item 3 |
| ECOSF-H-273 | EX-F §4.2 item 4 | "WS-I" namespace ambiguity (F:18 workstream vs programme ECOS-I; "mesh reserved to ECOS-I per SCD-PD-9" also in corpus) | NOT-A-FUTURE-CONCERN (disambiguation obligation) | Cross-reference ECOSF-H-114 / H-115 / H-117; closure record must disambiguate explicitly | EX-F §4.2 item 4 |
| ECOSF-H-274 | EX-F §4.2 item 5 | BC-5 recorded three ways (onboarding-reservation vs resolution-routing vs opening-precondition) — the clearest recorded-destination-vs-realignment tension in the corpus | OPEN-DESTINATION-PENDING | Cross-reference ECOSF-H-049; must be reconciled by authority before ECOS-G opens | EX-F §4.2 item 5 |
| ECOSF-H-275 | EX-F §4.2 item 6 | ECOS-F completion-rule scope at closure: WS-S/Trust Fabric/Identity/AuthN/AuthZ/RBAC consumed by F:18 (with carried security risks); P3, P4, UTDS and DP-1..DP-6 (DP-6 consumed) remain and must be explicitly re-scoped or dispositioned by THIS closure | OPEN-ALLOCATED | Cross-references ECOSF-H-116 (WS-S, consumed), H-124 (P3), H-125 (P4), H-126 (UTDS), H-092..H-097 (DP-1..DP-6); disposition obligation incumbent on this closure | EX-F §4.2 item 6 |
| ECOSF-H-276 | EX-F §4.2 item 7 | DP-4 pending Authority determination (PRIORITY CONCERN; explicit still-open Authority phase decision) | OPEN-ALLOCATED | Cross-reference ECOSF-H-095; must not be closed by silence | EX-F §4.2 item 7 |
| ECOSF-H-277 | EX-F §4.2 item 8 | Owner-designation-pending items (R-33 / R-34 / MVP-21 "PRESERVED WITHOUT ACTIVATION … OWNER DESIGNATION PENDING"; WS-8 / WS-10 preserved with Chorais-side consumer routing) | OPEN-DESTINATION-PENDING | Cross-references ECOSF-H-121 (MVP-21), H-122 (WS-8/WS-10), H-123 (WS-11) | EX-F §4.2 item 8 |
| ECOSF-H-278 | EX-F §4.2 item 9 | X-5 / X-6 / G1 / CF-SYN-1 reserved to Authority with no commissioning instrument yet — none may be silently abandoned at closure | OPEN-DESTINATION-PENDING | Cross-references ECOSF-H-105, H-107, H-108, H-109 | EX-F §4.2 item 9 |
| ECOSF-H-279 | EX-F §4.2 item 10 | P5 / AG-4 gate (Service API posture remains AG-4-gated after F18-3 delivered P5-R) | BLOCKED | Cross-reference ECOSF-H-118; carry as BLOCKED with the AG-4 adjudication as the recorded unlock path | EX-F §4.2 item 10 |
| ECOSF-H-280 | EX-F §4.2 item 11 | AB-3 standing failure: carried NOT WAIVED through every accepted baseline from F18-1 onward; security register records its security-side destination as UNASSIGNED while stating "the standing AB-3 condition's own disposition governs"; **the AB-3 disposition instrument was not located among files read** | OPEN-ALLOCATED (verification incumbent on closure) | Cross-reference ECOSF-H-089 / H-162 (SEC-012); the closure should verify the AB-3 disposition instrument exists and name it | EX-F §4.2 item 11 |
| ECOSF-H-281 | EX-F §4.2 item 12 | Debt-register §E5 stays-visible rule ("stays visible (not closed) until amendment lands") — do not bulk-close §E rows without honoring §E5's condition | OPEN-ALLOCATED | Cross-reference ECOSF-H-038 | EX-F §4.2 item 12 |
| ECOSF-H-282 | EX-F §4.2 item 13 | ED-28 UNESTABLISHED — deliberately not assigned to ECOS; `.fugue/future/unestablished` is an allowed destination with the backlink condition remaining OPEN until a reciprocal reference exists | OPEN-DESTINATION-PENDING | Cross-reference ECOSF-H-144 | EX-F §4.2 item 13 |
| ECOSF-H-283 | EX-F §4.2 item 14 | F:1–F:7 authority-instrument-count indeterminacy (non-uniform instrument naming; no count determinable from records) | NOT-A-FUTURE-CONCERN | Unknown of record, recorded as unknown rather than inferred | EX-F §4.2 item 14 |
| ECOSF-H-284 | EX-F §4.2 item 15 | ECOS-F:12 conditional status — mandate revised by AUTHORITY-ECOS-F-12-MANDATE-REVISION-01 before execution; tranche closed; condition flag is historical | NOT-A-FUTURE-CONCERN | Historical flag; no open concern | EX-F §4.2 item 15 |
| ECOSF-H-285 | EX-F §4.2 item 16 | Completion-model O9 (HITL-4 hooks) — no observed closure disposition in ECOS-F records; O5 likewise re-homed to the ECOS-G/H/I remits by the realignment | OPEN-ALLOCATED | Cross-references ECOSF-H-047 (O9), H-046 (O5) | EX-F §4.2 item 16 |
| ECOSF-H-286 | EX-F §4.2 item 17 | Duplicated pause inventories — the 13 standing pauses appear in at least four corpora (Tranche-A activation, F12 canonical list, dormancy record, restart record); F12 canonical list treated as authoritative | DUPLICATE-LINKED | Closed once via ECOSF-H-009..H-023; inventory restatements H-045 / H-052; duplicates section §13 item 1 | EX-F §4.2 item 17 |
| ECOSF-H-287 | EX-F §4.2 item 18 | FCQR standing recommendation unadopted (REGISTRY-ARCHITECTURE-01 or ECOS planning; queued: FCQR Refresh Review → GOV-DEBT-1 → DA-FC-14) — external to ECOS-F, surfaced at ECOS-F:8/9 closure | NOT-A-FUTURE-CONCERN | Noted so it is not attributed to ECOS-F closure debt; external FCQR standing state (EX-FR §4) | EX-F §4.2 item 18 |
| ECOSF-H-288 | EX-F §4.2 item 19 | ECOSG-FC-01 precedes ECOS-G opening (recorded 2026-12-16 while ECOS-G NOT opened; no dormancy record consumed; opening ECOS-G remains a separate authority act) | OPEN-ALLOCATED | Cross-reference ECOSF-H-142; the closure should reference, not absorb, the pre-opening FCQR candidate | EX-F §4.2 item 19 |
| ECOSF-H-289 | EX-F §4.2 item 20 | X-7 / WSF-D1-OD1 / SB-8 / FUTURE-IPD-006 → RC Programme (outside ECOS-F) — record as routed-with-destination rather than ECOS-F-residual | OPEN-ALLOCATED (routed-with-destination) | Cross-references ECOSF-H-110, H-111, H-112, H-154 | EX-F §4.2 item 20 |

### 12.2 Pre-F extraction anomalies 1..8 (EX-PRE §4) — ECOSF-H-290..H-297

| Stable ID | Anomaly | Subject | Classification | Disposition / cross-reference | Citation |
|---|---|---|---|---|---|
| ECOSF-H-290 | EX-PRE §4 item 1 | Framing discrepancy: task framed tranche identifiers as "ECOS-B:1, ECOS-B:2" etc.; records show one tranche per directory with work units `ECOS-<X>:n` | NOT-A-FUTURE-CONCERN | Recorded IDs used throughout this ledger | EX-PRE §4 |
| ECOSF-H-291 | EX-PRE §4 item 2 | ECOS-A has no TRANCHE_OPEN_SUMMARY — predates FM-M1; DECOR-ECOS.1 is the anchor | NOT-A-FUTURE-CONCERN | Record-shape observation | EX-PRE §4 |
| ECOSF-H-292 | EX-PRE §4 item 3 | ECOS-CORE lacks TRANCHE_CLOSURE_REPORT, reconciliation-report and ratification records — TIER-3 charter-of-record is the session log; AD-ECOS-CORE-CLOSE-01 is the closure authority | NOT-A-FUTURE-CONCERN | Record-shape observation | EX-PRE §4 |
| ECOSF-H-293 | EX-PRE §4 item 4 | ECOS-HELLO is a separate programme, not an ECOS tranche, per its own closure scope note | NOT-A-FUTURE-CONCERN | Rowed separately at §9 for lineage completeness | EX-PRE §4 |
| ECOSF-H-294 | EX-PRE §4 item 5 | Six ADRs (ADR-0101–0106) drafted and ratified tranche-externally in the ECOS-D→ECOS-CORE gap, then implemented by ECOS-CORE — governance event outside any single tranche's record | NOT-A-FUTURE-CONCERN | Consumption evidenced via ECOSF-H-214 | EX-PRE §4 |
| ECOSF-H-295 | EX-PRE §4 item 6 | No blocked-closure / reopening / dormancy events in any in-scope pre-F directory (no TRANCHE_CLOSURE_BLOCKED.md; grep-verified) | NOT-A-FUTURE-CONCERN | Absence of record, recorded as absence | EX-PRE §4 |
| ECOSF-H-296 | EX-PRE §4 item 7 | Programme-level dormancy/restart post-date these tranches; XM8 resolution evidence lives in the restart record, not in any tranche record | CLOSED-EVIDENCED | Cross-reference XM8 estate: ECOSF-H-166 / H-216 / H-220 / H-011 / H-036 (consumed 2026-11-25) | EX-PRE §4 |
| ECOSF-H-297 | EX-PRE §4 item 8 | ECOS-C closed WITH RECORDED RESERVATIONS — the 5 reservations plus U-C5-1 remain open at the programme level and should be surfaced to the closure authority alongside the potential drops | OPEN-DESTINATION-PENDING | Cross-references ECOSF-H-207 (5 reservations), H-206 (U-C5-1) | EX-PRE §4 |

### 12.3 ECOS-E extraction anomalies A-1..A-12 (EX-E §4) — ECOSF-H-298..H-309

| Stable ID | Anomaly | Subject | Classification | Disposition / cross-reference | Citation |
|---|---|---|---|---|---|
| ECOSF-H-298 | A-1 | FC-001 has no standalone terminal authority record (directive file retains Status: OPEN; closure effected implicitly via E:6 and the FC-003B/FC-004B chain) | CLOSED-EVIDENCED (record-shape gap, not an open concern) | Cross-reference ECOSF-H-233 | EX-E §4 A-1 |
| ECOSF-H-299 | A-2 | P-6 destination ambiguity (P6-5 "E:11+ implementation sweep" gated by unresolved U2 vs reconciliation §8 / SUCCESSOR_INPUTS row 11 "DISPOSITIONED / Closed route — no successor dependency"); stubs remain in `chorais/execution/versioning.py` as dormant implementation debt with no recorded owner at ECOS-E closure | OPEN-ALLOCATED (verification incumbent on ECOS-F closure — verify the execution-side stub debt was not silently abandoned) | Cross-reference ECOSF-H-264 (dispositioned concern) and ECOSF-H-188 (ECOS-B origin row) | EX-E §4 A-2; EX-E §3 Chain 11 |
| ECOSF-H-300 | A-3 | Ledger-row / successor-inputs coverage mismatch: PR-1, PR-3, CED-18, CED-19, CED-20 have no successor-inputs row; their only recorded consumers are "owned by E:6" (a closed unit) or "ECOS-E:7+ / authority" | OPEN-DESTINATION-PENDING (PR-1, PR-3, CED-20); DUPLICATE-LINKED (CED-18, CED-19) | Cross-references ECOSF-H-250, H-252, H-256, H-257, H-258; risk of silent abandonment unless explicitly dispositioned | EX-E §4 A-3 |
| ECOSF-H-301 | A-4 | FC-004 "Filtered" posture reserved with no filed destination (not routed in SUCCESSOR_INPUTS) | OPEN-DESTINATION-PENDING | Cross-reference ECOSF-H-239; confirm a recorded home exists before ECOS-F closure | EX-E §4 A-4 |
| ECOSF-H-302 | A-5 | Status-field vs routing-table divergence on CR-001/003/004 (headers retain Status: OPEN / ROUTED TO ECOS-I; reconciliation §8 records "retirement candidates confirmed — closure remains an authority act"); not a contradiction, but the records are not synchronised | OPEN-ALLOCATED | Cross-references ECOSF-H-243, H-245, H-246; retirement-closure authority acts remain outstanding; destination recorded (ECOS-I) | EX-E §4 A-5 |
| ECOSF-H-303 | A-6 | AE-7 / PR-2 destinations are candidacies, not filed concerns ("No ECOS-I concern record is authorised"); routing exists as retained status | OPEN-ALLOCATED | Cross-references ECOSF-H-249, H-251; ECOS-I re-pin (or ECOS-F closure) must show where the retained candidacies were dispositioned | EX-E §4 A-6 |
| ECOSF-H-304 | A-7 | Duplicate identifier pairs: CED-18↔CR-003, CED-19↔PR-1/PR-2, CED-17↔CR-002 — same pressures under ledger-row and concern-record identifiers | DUPLICATE-LINKED | Counted once (ECOSF-H-255, H-256, H-257); duplicates section §13 | EX-E §4 A-7 |
| ECOSF-H-305 | A-8 | TRANCHE_CLOSURE_BLOCKED.md remains in the directory as the historical record of the blocked first closure attempt — superseded by ratification ("Closure Blocker RESOLVED"), retained as evidence | NOT-A-FUTURE-CONCERN | No action; do not re-open | EX-E §4 A-8 |
| ECOSF-H-306 | A-9 | Locator cosmetics (reconciliation §8 cites "ECOS-E/ECOS-I/" while CR files sit at the ECOS-E root; FC-002 routing names `.fugue/futures/DX` vs SUCCESSOR_INPUTS `.fugue/future/dx/` — register verified present either way) | NOT-A-FUTURE-CONCERN | Cosmetic only; destinations verified | EX-E §4 A-9 |
| ECOSF-H-307 | A-10 | Assessed-only estates explicitly not inherited (D-25 external memory providers; D-26 external AI providers beyond Ollama) — deferred with a non-specific destination | OPEN-DESTINATION-PENDING | Cross-reference ECOSF-H-265; confirm ECOS-F's charter/consumption covers or explicitly re-routes these estates | EX-E §4 A-10 |
| ECOSF-H-308 | A-11 | Cosmetic DECOR mirror divergence (staging vs promoted O6 parenthetical) — non-substantive; promoted record governs | NOT-A-FUTURE-CONCERN | None | EX-E §4 A-11 |
| ECOSF-H-309 | A-12 | Inherited carried items S-6/S-7/S-9 — pre-ECOS-E routed items inside ECOS-E's declared carry set, outside ECOS-E origin | CARRIED-ALLOCATED | Cross-references ECOSF-H-266 and the ECOS-CORE origin rows ECOSF-H-225 / H-226 / H-228; verify their recorded (pre-existing) destinations at programme closure | EX-E §4 A-12 |

---

## §13 Duplicates register

Underlying concerns appearing in multiple records are dispositioned **once** (canonical row), with the other occurrences DUPLICATE-LINKED.

| # | Duplicate group | Occurrences | Canonical / disposition |
|---|---|---|---|
| 1 | ECOS-F 13 standing pauses — four inventories | Tranche-A activation (`state/active-tranche.md`), ECOS-F:12 canonical list, PROGRAMME-DORMANCY-ECOS-01, PROGRAMME-RESTART-ECOS-01 | F12 canonical list authoritative; rowed once as ECOSF-H-009..H-023 (+ H-022 TA-R3 estate, H-023 P-CON estate); dormancy/restart inventory restatements DUPLICATE-LINKED at ECOSF-H-045 and H-052. Closed once, not four times. |
| 2 | ECOS-HELLO gap report ≡ ECOS-CORE S-7 / S-8 | ECOSF-H-232 (GAP-01..08) ≡ ECOSF-H-226 / H-227; also consumed programme-wide at ECOSF-H-039 (AD-ECOS-PROGRAMME-STATUS-01) | One underlying gap report; identical gap IDs, shared destination set (DX / ECOS-E / Platform). Closed once via the underlying gap estate. |
| 3 | Carried-obligation restatement chain (ECOS-B → ECOS-C → ECOS-D) | P-5/P-8 (H-187 → H-196 → H-219), P-6 (H-188 → H-196 → H-219), _diag_golden.py (H-189 → H-196 → H-219), inheritance_sanity.py RETIRE CANDIDATE (H-186 → H-196 → H-219), §A5 suite-green (inside H-196 → H-219) | Each underlying concern dispositioned once at its ECOS-B origin row; restatements DUPLICATE-LINKED. |
| 4 | XM8 re-freeze restatements | E3 (ECOS-A, H-166), XM8 +1 census 78F (ECOS-D, H-216), S-1 (ECOS-CORE, H-220), §C2 / PAUSE-03 (ECOS-F, H-031 / H-011) | One underlying governance event — FCQR XM8 re-freeze executed 2026-11-25 (digest c9561e0689… supersedes 72586f2b…). Closed once. |
| 5 | ECOS-E duplicate identifier pairs | CED-18↔CR-003 (H-256↔H-245), CED-19↔PR-1/PR-2 (H-257↔H-250/H-251), CED-17↔CR-002 (H-255↔H-244) | Same pressures under ledger-row and concern-record identifiers; counted once per underlying pressure (Anomaly A-7). |
| 6 | ECOS-E inherited carry set ≡ ECOS-CORE rows | ECOS-E row 34 (S-6/S-7/S-9, H-266) ≡ ECOS-CORE S-6 / S-7 / S-9 (H-225 / H-226 / H-228) | Pre-ECOS-E routed items carried through ECOS-E's declared carry set; underlying destinations pre-existing — verify at programme closure (Anomaly A-12). |
| 7 | ECOS-D un-consumed candidates ≡ Plugin-ADR OQ estate | ECOSF-H-160 (U-C×4 routing) overlaps ECOSF-H-197 / H-199 / H-201 / H-205 (the same U-C IDs censused by ECOS-D:2/:3/:4) | The ECOS-D closure routing row and the FS-5 censused rows describe the same four unknowns at different lifecycle points; consumed (ADR-0101–0106). |
| 8 | Near-collisions (NOT duplicates — flagged so cross-checks do not mis-join) | "GC-01" in EX-F §3.6 (H-064) vs gov-directory GC-01..07 namespace (ECOS-E lineage, H-259); "FC-2" in FCQR Stream F (ALPHA-DEMO FC-1..9) vs "F10-FC2" (stimulus-surface lineage, H-056) | Different namespaces and meanings; recorded as recorded (EX-FR §6.3). |

**Namespace census:** the live `.fugue/future/` namespaces (ED-01..34, GC-01..07, RC-E15-1..3, DX-FC-*, FM-M6-CANDIDATE, ECOSG-FC-01, DA-FC-*, R-*, FCQR-8-*, FCQR-9-*, SEC-001..013) are disjoint — no true duplicate IDs found in the future-register estate (EX-FR §6.3).

---

## §14 Potential-drops register

Every potential drop from the pre-F handforward analysis (EX-PRE §3) and the ECOS-F-side verification obligations, rowed explicitly — never silently absorbed. "Routed-external" items are not drops in the strict sense but are unverified from in-scope records.

| # | Item | Stable ID(s) | Recorded state | Status of record | Authority action required |
|---|---|---|---|---|---|
| 1 | ECOS-A uncommissioned candidate: envelope-evidence surfacing | ECOSF-H-179 | Carried explicitly by ECOS-B §5; **not re-carried by ECOS-C, ECOS-D or ECOS-CORE** | Potential drop between ECOS-B and ECOS-C | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** |
| 2 | ECOS-A uncommissioned candidate: T2 classifier expansion | ECOSF-H-180 | Same carry history as item 1 | Potential drop between ECOS-B and ECOS-C | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** |
| 3 | ECOS-C FS-5 unknown U-C3-1 | ECOSF-H-200 | Ownership-fit class only (aligns ECOS-F per class); not re-carried by ECOS-D/CORE | Potential drop; **directly relevant to the ECOS-F closure** and must be surfaced to the closure authority | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** |
| 4 | ECOS-C FS-5 unknown U-C3-3 (Future RC) | ECOSF-H-202 | Ownership-fit class only; not re-carried | Potential drop | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** |
| 5 | ECOS-C FS-5 unknown U-C3-4 | ECOSF-H-203 | Ownership-fit class only (aligns ECOS-E per class); not re-carried | Potential drop | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** |
| 6 | ECOS-C FS-5 unknown U-C4-1 | ECOSF-H-204 | Ownership-fit class only (aligns ECOS-E per class); not re-carried | Potential drop | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** |
| 7 | E10 draft-ADR filing (ECOS-A) | ECOSF-H-170 | No consumption evidence anywhere; draft remains DRAFT-NOT-RATIFIED in the ECOS-A directory | Potential drop (unconsumed external routing) | Authority determination (external ADR process pickup or recorded lapse) |
| 8 | Externally-owned items: E2 (x4914), E4 (ADR index), E5 (ADR-0074), E7 (X.11), E6 residuals, AD-63, DependencyGraphBuilder, HITL-3 Part 7 | ECOSF-H-165, H-167, H-168, H-169, H-171, H-172, H-173, H-174 | Routed to external owners or pending authority; no ECOS-side pickup evidence | Routed-external — unverified, not drops in the strict sense | External-owner confirmation or recorded lapse; DependencyGraphBuilder additionally deferred-to-programme-close (ECOSF-H-173) and requires explicit close-time disposition |
| 9 | §E1 disposition note (ECOS-D) | ECOSF-H-217 | Recorded as "proposed, never performed"; the programme-record governance action it proposes was never executed | Never-performed disposition note | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** |
| 10 | FM-M6 Project Scope formalisation (ECOS-CORE) | ECOSF-H-230 | Recorded at ECOS-CORE as a future concern with no destination anywhere in scope; **current state: CONSUMED-BY-FM-M8 (RAT-D3) + residual deliberately held in the FM-M6 record itself by design (anti-duplication instruction; no covering future concern exists elsewhere); not to be pursued pending the Recommended Future Trigger** | Resolved by later authority action — no ECOS-F residual; do **not** create a covering concern | None (record-verified; preserve the in-record holding per the anti-duplication instruction) |
| 11 | inheritance_sanity.py RETIRE CANDIDATE (RET-1) | ECOSF-H-186 (restated H-196, H-219) | Standing since ECOS-B; restated through ECOS-C and ECOS-D but never retired in any in-scope record | Standing unretired | **UNASSIGNED — AUTHORITY DETERMINATION REQUIRED** (retire, or record continued standing) |
| 12 | P-6 → ECOS-E; P-5/P-8 → DX Programme | ECOSF-H-188; ECOSF-H-187 | Destinations recorded but out of ECOS-F scope; consumption unverifiable from in-scope records. P-6 was dispositioned at ECOS-E by RE-SCOPE (ECOSF-H-264) — memory-programme stake closed; execution-side stub debt owner unrecorded (Anomaly A-2). P-5/P-8 consumption by the DX Programme unverifiable. | Flagged unverifiable (chain 8) | Programme-closure verification of the P-6 execution-side stub estate; DX-Programme pickup confirmation for P-5/P-8 |
| 13 | AB-3 disposition instrument (ECOS-F side) | ECOSF-H-089; ECOSF-H-280 | Carried NOT WAIVED through F18-1..F18-5 baselines; security register cross-references it; **the AB-3 disposition instrument itself was not located among the files read** | Verification obligation | The closure should verify the AB-3 disposition instrument exists and name it |
| 14 | ECOS-F PRIORITY: DP-4 Authority phase determination | ECOSF-H-095; ECOSF-H-276 | PRIORITY CONCERN routed to ECOS-F closure/transition with an explicit, still-open Authority phase decision (closure/transition execution vs F:18 carry) | Direct, named input to THIS closure — must not be closed by silence | Authority determination incumbent on this closure |
| 15 | Completion-rule open scope: P3, P4, UTDS, DP-1..DP-5 | ECOSF-H-124, H-125, H-126, H-092..H-096 | Remain un-dispositioned under the Tranche Completion Rule (WS-S consumed by F:18; DP-6 consumed) | Must be explicitly re-scoped or dispositioned by THIS closure to satisfy the rule | Authority determination incumbent on this closure |

---

## §15 Zero-orphan posture notes (cross-reference to EX-FR)

- The live future-register estate at closure: ED register 34 entries (27 OPEN incl. 3 legacy-open; 3 RETIRED; 4 UNESTABLISHED-held); directory-local live concerns GC-01..07 (7) + RC-E15-1..3 (3) + DX-FC-ABYSS-001/CHAOS-01/STRESS-01 (3) + FM-M6 residual (1) + ECOSG-FC-01 (1) = 15; security risks 13 (12 live at closure after SEC-013 closed 2026-12-24). Duplicates: 0; true duplicate IDs: none (EX-FR §6.5).
- Destination-UNASSIGNED population requiring authority determination at closure: 7 SEC risks (SEC-003/004/005/008/009/010/011) + ED-31/ED-32 (lapsed "ECOS-F Part Two" destination) = 9 register-estate items, plus the UNASSIGNED rows flagged in this ledger (ECOSF-H-089 security-side, H-179, H-180, H-200, H-202, H-203, H-204, H-217, H-239, H-250, H-252, H-258, H-265).
- ED-25..28 are UNESTABLISHED **held-by-design** (never allocated; conditional consumption via TOC-HOLD-01) — recorded as held, not orphaned (EX-FR §6.1 G2).
- ECOS-H / ECOS-I: named only in collective NOT-OPENED statements; no concern routes to them; no destination obligations attach (EX-FR §6.1 G4).
- R-32 (RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY) carries deadline "ECOS programme completion" — a direct closure dependency recorded in the FCQR; ECOS-F closure must disposition this row rather than leave it silently pending (EX-FR §4). Rowed here by reference: the concern lives in the FCQR (outside this ledger's programme-scoped rows); recorded so it is not orphaned by closure.

---

## §16 Completeness statement

- Every concern class found in the four extraction ledgers is rowed in this document: ECOS-F lineage 162 rows (§1–§3), pre-F programmes 70 rows (§4–§9), ECOS-E 37 rows (§10), plus 40 anomaly-disposition rows (§12) covering every conflict/anomaly from EX-F §4.2 (20), EX-PRE §4 (8) and EX-E §4 A-1..A-12 (12).
- Corpora deliberately not re-enumerated item-by-item, with their authoritative pointers preserved of record: (a) ECOS-F:18 concerns → `.fugue/future/risks/LATTICE-F-18-SECURITY.md` (aggregate row ECOSF-H-162); (b) ECOS-F:13 item-level deferred concerns → `Tranche-13-*/ECOS-F-13-1-d5-deferred-concern-reconciliation.md` (ECOSF-H-081); (c) the 34 plugin-architecture open questions → `PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW/PLUGIN-ARCHITECTURE-OPEN-QUESTIONS-REVIEW-01.md` (ECOSF-H-156); (d) shared-understanding model standings (F10-OQ detail) → `ECOS-F/shared-understanding/` models; (e) ECOS-E item-level verification records per the citations in §10.
- Nothing in this ledger is invented. Where a record is silent, conflicting or unknown, the silence, conflict or unknown is recorded (e.g. ECOSF-H-022 per-pause closure lifts unknown; H-064 GC-01 namespace ambiguity; H-264 P-6 dual-recorded routing; H-283 instrument-count indeterminacy).

---

**Sign-off:** Zed (FM-M7 Fugue-Fast)

*ECOS-F-CLOSE-D2 — EVIDENCE-ONLY. This ledger is the historical extraction record for deliverable D2 of AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01. It dispositions nothing; the zero-orphan verdict and all destination determinations rest with the Authority.*
