# ECOS-F-CLOSE-D9 — Unassigned / Conflicting Destination Report

**Deliverable:** ECOS-F-CLOSE-D9 (Instrument 2 §8 — "Unassigned/conflicting destination report")
**Programme:** ECOS, Ecosystem Expansion — ECOS-F programme closure
**Governing instrument:** AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01 (ISSUED / OPERATIVE, EVIDENCE-ONLY)
**Status:** COMPLETE / EVIDENCE-ONLY / NO DESTINATION INVENTED
**Extraction basis:** D-EXTRACT-ECOS-F.md, D-EXTRACT-PRE-F-TRANCHES.md, D-EXTRACT-ECOS-E.md, D-EXTRACT-FUTURE-REGISTERS.md (Phase A, `.fugue/work/ECOS-F-PROGRAMME-CLOSURE/`); deliverables ECOS-F-CLOSE-D1..D8 of this package.

---

## 1. Purpose and scope

This deliverable reports every concern whose destination is UNASSIGNED and every recorded conflict between a live record's destination and the ratified realignment or the Authority's allocation framework. Per the zero-orphan rule, an unassigned destination is permitted only when the concern carries: (i) a stable identifier, (ii) an explicit accountable Authority determination queue, (iii) an originating evidence reference, (iv) a recorded reason why allocation is pending, and (v) a required next decision. Every entry below carries all five. **No destination is invented and no conflict is silently overwritten.**

## 2. DESTINATION UNASSIGNED — AUTHORITY DETERMINATION REQUIRED (9 items)

### 2.1 Summary table

| # | Stable ID | Subject | Disposition of record | Origin evidence | Pending reason | Required next decision |
|---|---|---|---|---|---|---|
| 1 | SEC-003 | CI-SEC-01..12 — operational CI security controls | LOW / SPECIFICATION-BOUND — accepted as reconciled, NOT certified as running controls | `.fugue/future/risks/LATTICE-F-18-SECURITY.md`; F18-5 CLI/CI security acceptance lineage | No pre-existing CI/platform future-concern owner was found in the read estate; the framework's "existing CI/platform future concern" routing could not be verified to any live record | Authority to assign the CI-controls concern to a chartered successor or a named operations owner when one exists |
| 2 | SEC-004 | Production transport / external-network exposure | MEDIUM / DEFERRED — not authorised by F18 acceptance | Same register; F18-5 production-readiness exclusion ledger (ECOS-F-CLOSE-D8 §3) | Production federation and external exposure are NOT AUTHORISED; no chartered successor owns transport hardening | Authority determination at next chartered successor (framework candidate: ECOS-I when chartered) |
| 3 | SEC-005 | Production node enrolment / attestation | MEDIUM / DEFERRED | Same register; F18-5 exclusions | Enrolment protocols not implemented by commission; no chartered owner | Authority determination at successor chartering (framework candidate: ECOS-I) |
| 4 | SEC-008 | Production registry quotas and rate limiting | LOW / DEFERRED | Same register; F18-5 exclusions | Not implemented by commission; not in the accepted scope | Authority determination at successor chartering |
| 5 | SEC-009 | Cross-node provenance enrichment (record integrity ≠ provenance) | LOW / CARRIED | Same register; F18-4 ADR conformance observation O-2 carried by the F18-4 Authority review | Deeper provenance enrichment reserved for successor work; no chartered owner | Authority determination at successor chartering (framework candidate: ECOS-I) |
| 6 | SEC-010 | Production federation controls | HIGH / NOT IMPLEMENTED / SUCCESSOR-REQUIRED | Same register; F18-5 threat model TM5-20; production-readiness exclusion ledger | Candidate destination "ECOS-G" is recorded in the register but ECOS-G is NOT OPENED / NOT CHARTERED; conflicts with the framework routing "production federation → ECOS-I" (see §3.2) | Authority must adjudicate the destination conflict and assign the concern when a successor is chartered |
| 7 | SEC-011 | Record-level publisher authenticity (SHA-256 = integrity only, never authenticity) | MEDIUM / CARRIED | Same register; F18-4 Authority review §5 and F18-5 mandatory authenticity test | No chartered successor owns record-authenticity standardisation | Authority determination at successor chartering (framework candidate: ECOS-I) |
| 8 | ED-31 | Stimulus Surface / Reinforcement / Memory Telemetry (legacy) | OPEN — FUTURE CONCERN (Unresolved, Not Scheduled) | `.fugue/future/future-concern-register.md` ED-31; AD-PRR-01-01 lineage | Destination record names "ECOS-F Part Two" with release **Unassigned**; no ECOS-F Part Two successor record exists in the read estate, and the register entry itself is the only record | Authority to assign a successor destination or record the concern as carried |
| 9 | ED-32 | Chorais / Lattice Event Model Consolidation (legacy, cross-part) | OPEN — FUTURE CONCERN (cross-part) | Same register, ED-32 | Destination record names "Cross-part" with release **Unassigned**; no destination record exists beyond the register entry | Authority to assign a successor destination or record the concern as carried |

### 2.2 Interim reciprocal (permitted)

For SEC-003/004/005/008/009/010/011, the unestablished holding note `.fugue/future/unestablished/future-concerns.md` is the **permitted interim reciprocal destination** under F18-5 ADDENDUM 01 §3 — recorded with "backlink condition remains OPEN". This holding note is not an invented destination; it is the recorded, authority-sanctioned interim location. For ED-31/ED-32 no destination record exists at all; the master-register entries themselves are the records of record, and their reciprocal gap is structural.

**None of the nine items is orphaned:** each has a stable identifier, an explicit Authority determination queue ("DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED"), originating evidence, a recorded pending reason, and a required next decision. They remain **visibly pending**, not resolved and not allocated.

## 3. Recorded destination CONFLICTS (not overwritten)

### 3.1 BC-5 — three-way recorded destination (clearest conflict in the corpus)

- (a) ECOS-F:8 charter: provider onboarding **reserved to ECOS-G** (BC-5 boundary clause).
- (b) Ratified realignment mapping: "BC-5 Resolution" listed under **ECOS-H (Data & Flow)**.
- (c) ECOS-G opening precondition P-2: "BC-5 disposition" recorded OUTSTANDING.
- **Disposition:** OPEN / DESTINATION PENDING. The three records are not necessarily contradictory (onboarding-reservation vs resolution-routing vs opening-precondition), but the recorded destination for the BC-5 concern itself diverges (ECOS-G vs ECOS-H). **Reconciliation requires an explicit Authority determination before ECOS-G opens.** Not resolved by this closure; conflict preserved.

### 3.2 SEC-010 destination conflict

Register candidate destination "ECOS-G" (NOT CHARTERED / PENDING) vs the Authority framework row "production authentication and federation → ECOS-I". **Conflict recorded; SEC-010 remains UNASSIGNED**; adjudication is queued with the successor-chartering decision (§2.1 item 6).

### 3.3 SEC-003 framework conflict

The framework routes "operational CI security controls" to "existing CI/platform future concern; destination to verify". No such pre-existing owner was found in the read estate. **Conflict noted; SEC-003 remains UNASSIGNED** (§2.1 item 1).

### 3.4 Dormancy-topology text conflict (superseded, unedited)

`PROGRAMME-DORMANCY-ECOS-01.md` (2026-11-22) records a topology that inverts the ratified realignment (ECOS-G = data & flow; ECOS-H = identity & trust; ECOS-I = second-pass plugin). The ratified realignment (2026-12-11) supersedes it; the dormancy text is preserved verbatim under the no-rewrite rule and **must not be consumed as current topology**. Acknowledged in ECOS-F-CLOSE-D4 and this report; no dormancy-record edit performed.

### 3.5 ED-29 lapsed destination naming

ED-29's destination record names "ECOS-F Part Two, release Unassigned", while its substantive residue is routed to the Families ADR scope (realised as ADR-0158/0159, which carry the reciprocal residue reference — verified in ECOS-F-CLOSE-D7). The lapsed name is historical; the operative residue routing is the ADR records. Recorded; no register rewrite.

### 3.6 Naming-era ambiguities (informational conflicts)

- **ECOS-G letter reuse:** `programme-map.md` records the original ECOS-F remit as "Provider Expansion: Knowledge & Content" with the letter ECOS-G reused post-realignment for Knowledge & Content Providers. Any record citing "ECOS-G" without a date is ambiguous; the realignment governs.
- **"WS-I" designator:** denotes the ECOS-F:18 workstream (Initial Distributed Registry / PoC Mesh), NOT programme ECOS-I; production mesh standardisation remains an ECOS-I/reserved matter. Disambiguated in D4/D5.
- **WS-S routing chain:** REALIGNMENT-01 → ECOS-I; CLARIFICATION-01 → ECOS-F scope; F17 preservation → routed to ECOS-F:18; RATIFICATION-01 SD-1/SD-2/SD-3 supersession rulings resolve the chain (WS-S consumed by ECOS-F:18). Recorded as resolved via the recorded rulings — not an open conflict.

## 4. Held-by-design items (NOT conflicts, NOT orphans)

- **ED-25..ED-28 (UNESTABLISHED):** held by design in `.fugue/future/unestablished/` with conditional consumption via TOC-HOLD-01; never allocated; no release. Held-by-design under TOC-HOLD-01 — not pending determination, not orphaned.
- **FM-M6 residual:** CONSUMED-BY-FM-M8 with the residual scope deliberately preserved in the FM-M6 record itself (anti-duplication instruction of the disposition); no covering concern elsewhere. By design.
- **GC-01..07 / RC-E15-1..3:** deliberately namespace-disjoint from the ED master register ("Registered — not commissioned"); the directory views are authoritative owners. By design (10 live items).

## 5. Cross-programme boundary statements

- **ECOS-H and ECOS-I:** named only in collective NOT-OPENED statements (restart record R-5; repeated tranche-ladder statements) and the realignment mapping. **No destination obligations attach to ECOS-H/ECOS-I from ECOS-F closure** beyond the framework families recorded in D5 (which require successor chartering before implementation authority exists).
- **ECOSG-FC-01:** a pre-opening FCQR candidate for ECOS-G (entered 2026-12-16, Stream H, destination ECOS-G NOT OPENED). Not absorbed by this closure; ECOS-G opening remains a separate authority act; structural backlink gap recorded (successor not chartered).
- **ECOS-G opening precondition P-2 (BC-5 disposition OUTSTANDING)** stands; closure does not satisfy or waive it.

## 6. Verdict

**9 items UNASSIGNED / AUTHORITY DETERMINATION REQUIRED** (7 SEC + ED-31 + ED-32), all zero-orphan compliant and visibly pending. **3 substantive destination conflicts recorded without resolution** (BC-5, SEC-010, SEC-003), plus superseded/informational conflicts acknowledged (§3.4–3.6). **Zero unaccounted concerns**: every unassigned or conflicting item is identified, classified, evidenced, queued for Authority determination, and reciprocally referenced to the extent the estate permits. Final determination of the nine pending destinations and the BC-5/SEC-010/SEC-003 adjudications is reserved to the Authority; this closure invents no destinations and records no false resolutions.

Signed: Zed (FM-M7 Fugue-Fast)
