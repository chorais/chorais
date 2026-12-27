# ECOS-F-CLOSE-D5 — Proposed Successor Programme / Tranche Allocation

| Field | Value |
|---|---|
| Deliverable | ECOS-F-CLOSE-D5 — Proposed successor programme/tranche allocation (Instrument 2 §8) |
| Programme | ECOS — Ecosystem Expansion (ECOS-F), full-lineage closure reconciliation |
| Status | EVIDENCE-ONLY — no destination determined, no charter opened, no implementation release authorised |
| Governing instrument | AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01 (ISSUED / OPERATIVE) — Instrument 2 §6 (allocation framework) and §8 (deliverables) |
| Authority | figurativelycthulhu |
| Executor | Zed (FM-M7 Fugue-Fast) |
| Extraction basis | `.fugue/work/ECOS-F-PROGRAMME-CLOSURE/D-EXTRACT-FUTURE-REGISTERS.md` (primary); `D-EXTRACT-ECOS-F.md` (§2, §3.11, §3.15, §3.16, §4); `D-EXTRACT-ECOS-E.md`; `D-EXTRACT-PRE-F-TRANCHES.md`; binding register `.fugue/future/risks/LATTICE-F-18-SECURITY.md` (read-only, unmodified); recorded-verbatim instrument texts in this package |
| Date | 2026-12-27 |

---

## 1. Purpose and method

Instrument 2 §6 sets out the Authority's initial allocation framework and directs:

> "Zed must validate it against existing future-concern records and the ratified programme realignment before recording final destinations."

This deliverable performs that validation. For every concern family in the §6 framework, it records (a) the proposed framework destination, (b) what the live records currently say, (c) a VERDICT, and (d) the required determination. No destination is invented; no recorded disposition is altered; where an existing authoritative allocation differs from the framework, the conflict is recorded rather than silently overwritten (Instrument 2 §6 allocation rule). The full conflict report is separately written as **ECOS-F-CLOSE-D9** and is cross-referenced here, not duplicated.

VERDICT vocabulary:

- **ALIGNS** — the live records agree with the framework destination.
- **CONFLICTS** — an existing authoritative allocation differs from the framework; the recorded allocation is preserved and the difference is reported.
- **UNASSIGNED** — no established destination exists in the live records (`DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED` as recorded); the framework proposal is noted but not adopted.

## 2. Allocation rule of record (Instrument 2 §6, verbatim)

> "A proposed destination is not an implementation release."

> "Where an existing authoritative allocation differs from this framework, Zed shall record the conflict rather than silently overwrite it."

> "If a concern spans multiple programmes, assign: One accountable primary destination. Explicit dependent destinations. A cross-programme acceptance obligation."

> "Avoid duplicate ownership without a designated accountable owner."

Accordingly: every allocation below identifies at most one accountable primary destination; dependent destinations and cross-programme acceptance obligations are recorded explicitly where a concern spans programmes; and no allocation in this deliverable constitutes a charter, opening, or implementation release.

## 3. Ratified realignment mapping of record

The ratified programme realignment is the mapping of record for successor-programme concern families. Quoted VERBATIM from `AUTHORITY-ECOS-PROGRAMME-TRANCHE-REALIGNMENT-01` (ratified 2026-12-11 via `AUTHORITY-ECOS-PROGRAMME-RATIFICATION-01`), as recorded in `D-EXTRACT-ECOS-F.md` §4.1:

> **ECOS-G — Knowledge & Content Providers (Chorais):** Provider Integration, Confluence, Git, RAG, Retrieval, Content Acquisition, Provider Governance.
>
> **ECOS-H — Data & Flow (Chorais):** Data Flow, Transport, Transformation, Flow Governance, BC-5 Resolution.
>
> **ECOS-I — Identity & Trust (Chorais·Lattice):** Identity, Authentication, Authorisation, RBAC, Service Trust, Federation, Trust Fabric.
>
> **ECOS-J — Plugin Formalisation (Chorais·Canonical Docs):** Plugin Contracts, Plugin Governance, Plugin Freeze, RC Surface Stabilisation.

All four successor programmes are recorded as **NOT OPENED / NOT CHARTERED** (programme-mapping register posture, `D-EXTRACT-FUTURE-REGISTERS.md` §3). Governing doctrine of record:

> "ECOS-F completes the trust model. ECOS-I consumes and extends the trust model."

Consistency notes:

- The §6 framework families for knowledge/content providers (ECOS-G), data movement/flow (ECOS-H), identity/trust (ECOS-I) and plugins (ECOS-J) **match** the ratified realignment. The framework is therefore validated against the realignment of record for those families.
- The dormancy-era record (`PROGRAMME-DORMANCY-ECOS-01`) carries an inverse topology (ECOS-G = data & flow, etc.). That text is superseded by the ratified realignment and is uncorrected by design (no-rewrite discipline); it is acknowledged as historical and is **not consumed** as current state.
- The programme-mapping register contains source→concern mappings only and **no programme destinations** (extraction finding I5); it is never cited here as evidence of a G/H/I/J destination.
- **"WS-I" disambiguation:** in WSG-C7 and F17-closure routing records, "WS-I" denotes the **ECOS-F:18 workstream** (Initial Distributed Registry / PoC Mesh), not programme ECOS-I. Correspondingly, several pre-realignment records (ECOS-D's "ECOS-I or successor plugin ADR", ECOS-E's "ECOS-I 2nd Pass", CR-005's secondary "ECOS-H (Identity & Trust)") use the superseded successor topology. Such destination names are recorded as-era; they are not silently remapped onto realignment ECOS-I/ECOS-H and any remapping requires an Authority determination.

## 4. Allocation validation table

| # | Concern family (Instrument 2 §6) | Proposed framework destination | What the live records currently say | VERDICT | Required determination |
|---|---|---|---|---|---|
| 1 | Knowledge providers and content ingestion | ECOS-G | Realignment of record assigns ECOS-G Knowledge & Content Providers; ECOS-G NOT OPENED / NOT CHARTERED; LR-C02 recorded as ECOS-G candidate (F17 preservation estate); mapping register holds no programme destinations | ALIGNS (charter dependency) | ECOS-G opening/charter by the Authority before any allocation takes effect |
| 2 | Provider discovery and content-source integration | ECOS-G, subject to security dependencies | ECOS-G NOT CHARTERED; DX-FC-ABYSS-001 recorded destination "ECOS-F scope (Abyss mechanics; future evolution belongs under DX / Knowledge / Content expansion)" — Abyss evolution requires successor routing; ECOS-E external-provider mechanics estates (assessed-only / implemented-only) deferred with non-specific destination "future tranches or provider-governance line" | ALIGNS (charter dependency; Abyss/provider-estate routing open) | ECOS-G charter to address the recorded security dependencies and to route DX-FC-ABYSS-001 evolution and the provider-mechanics estates |
| 3 | Data movement, transformation and flow | ECOS-H | Realignment of record assigns ECOS-H Data & Flow (incl. "BC-5 Resolution"); ECOS-H NOT CHARTERED; SEC-004 (production transport security, MEDIUM DEFERRED) is DESTINATION UNASSIGNED, with the register noting the production-federation successor candidate ECOS-G NOT OPENED | ALIGNS for the family; SEC-004 itself UNASSIGNED (see rows 6, 17 and D9) | ECOS-H charter; separate Authority determination for SEC-004's destination |
| 4 | Data-flow resilience and orchestration | ECOS-H | ECOS-H NOT CHARTERED; no dedicated independent live record found in the read estate beyond the realignment mapping; the F:18 workstream consumption floor DR-1..DR-10 was consumed by ECOS-F:18 (CLOSED-EVIDENCED) | ALIGNS (charter dependency) | ECOS-G/ECOS-H chartering (no separate determination identified) |
| 5 | Identity and credential extensions | ECOS-I | Realignment of record assigns ECOS-I Identity & Trust; ECOS-I NOT CHARTERED; pre-realignment trust records (e.g. ECOS-E CR-005 authentication-posture metadata, CARRIED-ALLOCATED, destination ECOS-I with secondary "ECOS-H (Identity & Trust)" under the superseded topology) require era-reconciliation, not silent remapping | ALIGNS (framework) with recorded naming-era caveat | ECOS-I charter; Authority reconciliation of superseded-topology destination names (incl. CR-005's secondary consumer) |
| 6 | Production authentication and federation | ECOS-I | LATTICE-F18-SEC-010 (HIGH, NOT IMPLEMENTED / SUCCESSOR-REQUIRED): destination recorded as "DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED — successor programme (candidate ECOS-G) NOT CHARTERED"; the register's recorded candidate is ECOS-G, the framework proposes ECOS-I; SEC-004 (production transport/external exposure) shares the production-federation framing and is likewise UNASSIGNED | **CONFLICTS** (SEC-010; recorded, not overwritten) | Authority determination of the production-federation destination (ECOS-G candidate as recorded vs ECOS-I as proposed); SEC-010 remains DESTINATION UNASSIGNED until determined — see D9 |
| 7 | Delegation and Trust Fabric extensions | ECOS-I | WS-S Trust Fabric remit consumed by ECOS-F:18 (F18-2 Delegation & Trust Fabric; F18-3 P5-R secure-service foundation); residual security risks carried in the binding register; doctrine "ECOS-I consumes and extends the trust model"; ECOS-I NOT CHARTERED | ALIGNS (charter dependency) | ECOS-I chartering; carried risks continue under the register's recorded destinations |
| 8 | Cross-node principal formalisation (TM4-08 / LATTICE-F18-SEC-001) | ECOS-I | SEC-001 recorded MEDIUM / CARRIED → ED-29 — Registry Family Federation Model (`.fugue/future/ED-29-registry-family-federation-model.md`); reciprocal back-reference COMPLETE (ED-29 cross-reference note, additive 2026-12-24); pending formal successor scheduling | **CONFLICTS** (existing authoritative allocation ED-29 differs from framework ECOS-I; ED-29 disposition preserved) | Authority to confirm whether the ED-29 residue routes onward to ECOS-I at charter time or remains with ED-29; no silent overwrite |
| 9 | Partition-induced stale trust and revocation (TM4-10 / LATTICE-F18-SEC-002) | ECOS-I | SEC-002 recorded MEDIUM / CARRIED → ED-29 — Registry Family Federation Model; reciprocal back-reference COMPLETE (additive 2026-12-24); pending formal successor scheduling | **CONFLICTS** (same basis as row 8; ED-29 disposition preserved) | Same determination as row 8; no silent overwrite |
| 10 | Production attestation and node enrolment | ECOS-I | SEC-005 recorded MEDIUM DEFERRED — DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED; candidate holding area `.fugue/future/unestablished`; backlink condition OPEN | **UNASSIGNED** (framework proposal ECOS-I noted, not adopted) | Destination determination required before any successor concern is created |
| 11 | Plugin contracts and formalisation | ECOS-J | Realignment of record assigns ECOS-J Plugin Formalisation; ECOS-J NOT OPENED / NOT CHARTERED; plugin-architecture ADR vehicle consumed (ADR-0101..0106 drafted/ratified tranche-externally, implemented by ECOS-CORE — CLOSED-EVIDENCED); the 34 plugin-architecture open questions are the authoritative consolidated carry-forward register | ALIGNS (charter dependency) | ECOS-J opening/charter (Chorais·Canonical Docs) |
| 12 | Plugin security and admission | ECOS-J, with ECOS-I dependency | ECOS-J NOT CHARTERED; P-4 (strip_injected_values DEFER) recorded destination "ECOS-I or successor plugin ADR" — pre-realignment naming requiring era-reconciliation; plugin-architecture identity/contract/security topics consumed via the ADR track | ALIGNS (framework), with recorded destination requiring era-reconciliation and cross-programme acceptance obligation | ECOS-J charter with explicit ECOS-I dependent destination and cross-programme acceptance obligation; Authority confirmation of P-4's destination under the realignment |
| 13 | Registry anti-entropy and synchronisation | "Existing registry successor concern; destination to verify" | SEC-006 recorded LOW DEFERRED → ED-29 — Registry Family Federation Model (Registry Lifecycle Model scope); reciprocal back-reference COMPLETE (additive 2026-12-24) | **ALIGNS** — destination verified: the existing ED-29 residue routing is the destination of record | None beyond recorded successor scheduling; ED-29 allocation stands |
| 14 | Advanced registry conflict resolution | "Existing registry successor concern; destination to verify" | SEC-007 recorded LOW DEFERRED → ED-29 — Registry Family Federation Model; reciprocal back-reference COMPLETE (additive 2026-12-24) | **ALIGNS** — destination verified: ED-29 | None beyond recorded successor scheduling |
| 15 | Registry quotas and scalability | "Existing registry successor concern; destination to verify" | SEC-008 recorded LOW DEFERRED — DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED; candidate holding area `.fugue/future/unestablished`; backlink condition OPEN | **UNASSIGNED** | Destination determination required |
| 16 | Operational CI security controls | "Existing CI/platform future concern; destination to verify" | SEC-003 recorded LOW SPECIFICATION-BOUND — DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED; **no pre-existing CI/platform concern owner was found anywhere in the read estate** (the framework's "existing CI/platform future concern" premise is not evidenced); backlink condition OPEN | **UNASSIGNED** — framework conflict noted | Destination determination required; the framework's premise of an existing owner is contradicted by the read estate (see D9) |
| 17 | Production deployment and disaster recovery | "Existing operations future concern; destination to verify" | No pre-existing operations/DR concern owner located in the read estate; nearest recorded production-operations risks: SEC-004 (transport/external exposure, UNASSIGNED) and the SEC-010 exclusion-ledger §16 items (availability/DR guarantees excluded from F18 scope) | **UNASSIGNED** — framework conflict noted | Destination determination required |
| 18 | AB-3 exclusion-plane failure | "Existing AB-3 owner; destination unchanged" | AB-3 (TestAbsenceGoldenEstate standing exclusion-plane condition) carried / NOT WAIVED from ECOS-F:14 through every accepted baseline incl. F18-5; the security register cross-references it (SEC-012) as cross-reference only — "the standing AB-3 condition's own disposition governs"; no security-side transfer proposed; the AB-3 disposition instrument itself was not located in the read estate (extraction anomaly 11) | **ALIGNS** (owner unchanged) | Programme closure to verify and name the AB-3 disposition instrument of record (per extraction anomaly 11); no security-side destination created |
| 19 | Protected surfaces and standing pauses | "Existing governing Authority; no automatic transfer" | 13 pauses + AB-3 preserved per CLOSE-AC-12 (pauses ledger = ECOS-F-CLOSE-D8); pre-ECOS-F standing items (ADR-RX-01 standing pause, cluster authority ungranted, P-R2 expired pause) are recorded as held by the Authority; no automatic transfer exists anywhere in the records | **ALIGNS** | None — governing Authority retains all pauses; no transfer |

## 5. Conflicts of record (explicit)

The following conflicts are recorded under the §6 allocation rule ("Zed shall record the conflict rather than silently overwrite it"). Each is reported; none is resolved by this deliverable. The full conflict report is **ECOS-F-CLOSE-D9** (separately written) — cross-referenced, not duplicated.

| # | Conflict | Recorded state | Disposition |
|---|---|---|---|
| C-1 | **SEC-010 — production federation destination.** Binding register: `DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED — successor programme (candidate ECOS-G) NOT CHARTERED`. Framework §6: "Production authentication and federation → ECOS-I". Realignment of record assigns Federation to ECOS-I; the register's recorded candidate is ECOS-G. | Conflict recorded; SEC-010 **stays DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED** (HIGH / NOT IMPLEMENTED / SUCCESSOR-REQUIRED; backlink OPEN). Framework difference not consumed. | Authority determination required (ECOS-G candidate vs ECOS-I proposal) |
| C-2 | **BC-5 — three-way recorded state.** The realignment maps "BC-5 Resolution" to ECOS-H; an ECOS-G reservation and ECOS-G precondition P-2 are also recorded against the BC-5 lineage (D-EXTRACT-ECOS-F §3.15/§4.2). | Conflict recorded; no allocation adopted here. | Authority determination required (primary accountable destination + dependent destinations per the allocation rule) |
| C-3 | **SEC-003 — CI security controls.** Framework presumes an "Existing CI/platform future concern"; **no pre-existing CI/platform concern owner was found in the read estate**. SEC-003 is recorded LOW SPECIFICATION-BOUND / DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED, backlink condition OPEN. | Conflict noted; SEC-003 stays UNASSIGNED. | Authority determination required |
| C-4 | **ED-31 / ED-32 — lapsed "ECOS-F Part Two" destination.** The recorded "ECOS-F Part Two" destination no longer exists as an openable vehicle (no F19; Instrument 1: "No F19 implementation milestone is required", "No additional ECOS-F product development is authorised"). | Conflict recorded; ED-31/ED-32 stay **UNASSIGNED** (held-by-record; not silently re-routed). | Authority determination required |

## 6. What this deliverable does not do

- It does **not** open, charter, or allocate work to ECOS-G/H/I/J — all four are NOT OPENED / NOT CHARTERED, and "a proposed destination is not an implementation release".
- It does **not** alter any recorded disposition, destination, or historical record; existing authoritative allocations (e.g. SEC-001/002/006/007 → ED-29) are preserved exactly.
- It does **not** resolve the conflicts in §5 — resolution authority rests with the Authority (see D9 for the consolidated report and D10 for the final zero-orphan recommendation).
- Zero-orphan posture: every concern shown UNASSIGNED retains a stable identifier, an originating evidence reference, a recorded reason why allocation is pending, and a required next decision, satisfying the Instrument 2 §9 pending-concern elements; such concerns remain visibly pending, not resolved or allocated.

---

*Prepared under AUTHORITY-ECOS-F-PROGRAMME-WIDE-FUTURE-CONCERN-RECONCILIATION-01. EVIDENCE-ONLY. No historical record rewritten; no other file modified.*

Sign-off: Zed (FM-M7 Fugue-Fast)
