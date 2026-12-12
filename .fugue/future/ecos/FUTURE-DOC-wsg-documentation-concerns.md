# FUTURE-DOC — WS-G Documentation Preservation Future Concerns

> Source: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01 · Routing: AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-FUTURE-CONCERNS-ROUTING-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Recorded: 2026-12-12

Executor registration of the ten residual concerns identified by
DOCUMENTATION-PRESERVATION-01 (DP-D10 §3) and allocated by the Authority's
Future Concerns Routing Act. **Recording a future concern preserves the
obligation. It does not discharge the obligation or authorise its
implementation** (Disposition §6). Consumers are the Authority's allocation
of record; statuses follow the Routing Act §3/§4 and the Fugue status rules
(PRESERVED · ROUTED · AUTHORISED FOR CORRECTION · IN EXECUTION · EVIDENCED ·
CLOSED). No concern is closed merely because its originating commission has
closed (Routing Act §8).

## Allocation summary (Routing Act §3)

| Concern ID | Subject | Assigned consumer | Programme routing | Status of record |
|---|---|---|---|---|
| FUTURE-DOC-DP-1 | Generated Lens/MPV documentation | Documentation regeneration owner | ECOS-F documentation reconciliation | PRESERVED |
| FUTURE-DOC-DP-2 | Conditioning concept node | Documentation regeneration owner | ECOS-F documentation reconciliation | PRESERVED |
| FUTURE-DOC-DP-3 | Current/Historical Truth taxonomy page | Lattice documentation owner | ECOS-F documentation enrichment | PRESERVED |
| FUTURE-DOC-DP-4 | Generated corpus regeneration | Documentation pipeline owner | ECOS-F closure/transition | **PRIORITY CONCERN** |
| FUTURE-DOC-DP-5 | Dedicated Iceberg documentation | Lattice documentation owner | ECOS-F documentation enrichment | PRESERVED |
| FUTURE-DOC-DP-6 | Historical access documentation | WS-S | ECOS-F:18 | DEFERRED |
| FUTURE-DOC-DP-7 | Recovery limits correction | Authority-directed documentation executor | ECOS-F:17 corrective execution | **CLOSED** (AD-DP-1 ACCEPTED · COMPLETE) |
| FUTURE-DOC-DP-8 | Trust badge and structural-absence correction | Authority + regeneration owner | ECOS-F:17 corrective execution | **CLOSED** (AD-DP-2, AD-DP-3 ACCEPTED · COMPLETE) |
| FUTURE-DOC-DP-9 | Exchange implementation-register entry | Authority-directed register executor | ECOS-F:17 corrective execution | **CLOSED** (AD-DP-4 ACCEPTED · COMPLETE) |
| FUTURE-DOC-DP-10 | WS-S and federation-status wording | Documentation owner + WS-S | ECOS-F:18 documentation alignment | PRESERVED |

Per Routing Act §4, FUTURE-DOC-DP-7..9 received narrow corrective direction
under the Disposition (AD-DP-1..AD-DP-4). Corrective execution and
verification were subsequently recorded (WSG-C12, Closure Assessment session
records) and the Authority adjudicated AD-DP-1..AD-DP-4 **ACCEPTED ·
COMPLETE** under AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01-DISPOSITION-01
§4, closing FUTURE-DOC-DP-7..9 (Disposition §5). DP-4 remains PRESERVED ·
PRIORITY CONCERN; the remaining concerns retain their recorded consumers and
consumption conditions.

## Concern register (detail)

### FUTURE-DOC-DP-1 — Generated Lens/MPV documentation · PRESERVED

- **Originating commission:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 (obligation DP-1; DP-D10 §3)
- **Finding:** generated lens/conditioning concept pages (lens, perspective-execution, lens-chain-execution, lrv, understanding-*) predate the LRV2/MPV dispositions (graph regenerated 2026-11-30; dispositions 2026-12-10) and carry none of the accepted evidence
- **Evidence:** corpus grep — zero LRV2/MPV/perspective-set tokens; generation timestamp
- **Assigned consumer:** documentation regeneration owner (graphify/docs-generate pipeline)
- **Routing:** ECOS-F documentation reconciliation
- **Consumption condition:** regenerate the knowledge graph post-disposition
- **Required future decision:** confirm regenerated pages carry the accepted distinction between lens definition and realised behaviour
- **Closure evidence requirement:** LRV2/MPV references present in regenerated Lens pages; correct definition-vs-realised-behaviour distinction; no unsupported operational claims (Routing Act §5)

### FUTURE-DOC-DP-2 — Conditioning concept node · PRESERVED

- **Originating commission:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 (obligation DP-2)
- **Finding:** no conditioning concept node exists in the generated graph at all
- **Evidence:** corpus grep — no conditioning concept page
- **Assigned consumer:** documentation regeneration owner
- **Routing:** ECOS-F documentation reconciliation
- **Consumption condition:** create the conditioning concept node in the documentation graph with runtime anchors (`internal/lens/conditioning.go`)
- **Required future decision:** graph-side concept creation and lens-to-conditioning / conditioning-to-understanding relationship representation
- **Closure evidence requirement:** conditioning node exists and links from lens pages; runtime source references present; conditioning-to-understanding distinctions preserved. **No new conditioning runtime behaviour is authorised** (Routing Act §5)

### FUTURE-DOC-DP-3 — Truth taxonomy page · PRESERVED

- **Originating commission:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 (obligation DP-3)
- **Finding:** the four-truth taxonomy (Current / Historical / Superseded / Retired) has no user-facing page; the operative rule appears only inside corrected sentences
- **Evidence:** corpus grep — zero taxonomy framing
- **Assigned consumer:** Lattice documentation owner
- **Routing:** ECOS-F documentation enrichment
- **Consumption condition:** author a truth-taxonomy user page consistent with IPD-PD-10
- **Required future decision:** dedicated explanation of Current / Historical / Superseded / Retired Truth, preserving **Historical Truth DISCLOSED · Current Truth SERVED**
- **Closure evidence requirement:** page exists and links from evolution pages (Routing Act §6)

### FUTURE-DOC-DP-4 — Generated corpus regeneration · PRIORITY CONCERN

- **Originating commission:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 (DP-4 / systemic)
- **Finding:** the generated corpus (2,663 pages) predates the Implementation Register disposition, CCR rev 18 and the UT/Iceberg realisations; it systematically omits or conflicts with post-November doctrine
- **Evidence:** generation timestamp vs disposition dates; DP-UC-04/05/13
- **Assigned consumer:** documentation pipeline owner
- **Routing:** ECOS-F closure/transition (elevated priority per Routing Act §5 — the generated corpus predates several accepted runtime and doctrine determinations)
- **Consumption condition:** canonical source updates completed; regeneration executed through the sanctioned pipeline
- **Required future decision:** remove known contradictions and reconcile accepted doctrine — full future documentation enrichment is **not** required as part of this concern (Routing Act §5)
- **Closure evidence requirement:** regeneration evidence and resulting changes recorded; regenerated output inspected for known conflicts; zero unsupported federation-trust claims remain; Exchange Plane classification accurate; Lens, conditioning, preservation and tension coverage consistent with accepted doctrine; DP-UC greps re-run clean

### FUTURE-DOC-DP-5 — Dedicated Iceberg documentation · PRESERVED

- **Originating commission:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 (obligation DP-5)
- **Finding:** Iceberg preservation has one supplemented section on `recovery.html`; a dedicated user-facing preservation page is the natural next step
- **Evidence:** recovery.html structure
- **Assigned consumer:** Lattice documentation owner
- **Routing:** ECOS-F documentation enrichment
- **Consumption condition:** author a dedicated preservation page
- **Required future decision:** page scope — Preservation Catalogue, archival triggers, archival precedence, retention policies, rehydration, replay, historical reconstruction, Dark Tier, WS-S security dependencies (Routing Act §6)
- **Closure evidence requirement:** dedicated page covers the enumerated surface. Shall not automatically block WS-G closure if the Closure Assessment demonstrates accepted operational doctrine is already accurately represented (Routing Act §6)

### FUTURE-DOC-DP-6 — Historical access documentation · DEFERRED

- **Originating commission:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 (DP-5 / WS-S)
- **Finding:** historical-access restrictions have no standing disclosure surface; pre-WS-S the restriction is "nothing granted" (fail-closed placeholders: DenyAllHistoricalAccess, NoEncryptionHook, NoRetentionDowngrade, MemoryAuditSink)
- **Evidence:** `internal/iceberg/hooks.go`; ISR-1..ISR-5
- **Assigned consumer:** WS-S (owner of hardening), with documentation support
- **Routing:** ECOS-F:18
- **Consumption condition:** WS-S realises the relevant historical-access and protection capabilities
- **Required future decision:** disclose real historical access control, entitlement model, audit behaviour and documentation matching realised trust capabilities
- **Closure evidence requirement:** actual access-control implementation; accepted policy behaviour; historical access entitlement model; audit behaviour. **No pre-emptive documentation of unimplemented trust behaviour is authorised** (Routing Act §7)

### FUTURE-DOC-DP-7 — Recovery limits correction · CLOSED

- **Originating commission:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 (DP-4; DP-D9 DP-UC-03)
- **Finding:** `website/lattice/custom/what-lattice-cannot-do.html` recovery-scope sentence narrows recovery to the LRV refusal/retry story, inconsistent with the accepted preservation-recovery model
- **Evidence:** page text vs `internal/iceberg/*`; IPD-PD-4; IR-D4
- **Assigned consumer:** Authority-directed documentation executor (executor of record)
- **Routing:** ECOS-F:17 corrective execution
- **Corrective direction:** AD-DP-1 (CORRECTION AUTHORISED) — distinguish LRV refusal/retry recovery from Iceberg operational recovery (preservation, rehydration, reconstruction, governed restoration); retired chains still cannot be restored; no accepted LRV limitation removed
- **Consumption condition:** correction executed and verified
- **Closure evidence requirement:** AD-DP-1-AC1 corrected page accurately describes both recovery domains; AD-DP-1-AC2 no unrestricted restoration implied; AD-DP-1-AC3 no accepted LRV limitation removed
- **Closure evidence:** correction executed and verified (AD-DP-1-AC1..AC3 pass; `what-lattice-cannot-do.html` distinguishes LRV refusal/retry recovery from Iceberg preservation, rehydration, reconstruction and governed restoration; retired-chain prohibition and LRV limits preserved). Adjudicated **ACCEPTED · COMPLETE**, WSG-C12; closed by AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01-DISPOSITION-01 §4/§5

### FUTURE-DOC-DP-8 — Trust badge and structural-absence correction · CLOSED

- **Originating commission:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 (DP-4; DP-D9 DP-UC-04, DP-UC-05)
- **Finding:** `generated/trust.html` carries an "Implemented" badge on a federation-trust concept over `internal/authoritytrust` (a Layer-A admission gate, not federation trust); `generated/structural-absence.html` contains exchange-exclusion wording conflicting with the realised Exchange Plane and cites LD-3.1 incorrectly (the exclusion is LD-2.3/MD-1)
- **Evidence:** DP-D9 rows; `internal/authoritytrust/gate_test.go` scope; OUV-4 acceptance; doctrine citation sources
- **Assigned consumer:** Authority + documentation regeneration owner
- **Routing:** ECOS-F:17 corrective execution
- **Corrective directions:** AD-DP-2 (CORRECTION REQUIRED — Layer-A Admission Gate ≠ Federated Trust Realisation; correct the canonical graph/registry source and regenerate; direct hand-editing of generated output not authorised) and AD-DP-3 (CORRECTION REQUIRED — Governed Exchange REALISED; Federation NOT IMPLIED; Mesh NOT IMPLIED; verify LD/MD citations; no LD/MD doctrine amendment authorised — stop and return to the Authority if reconciliation would require one)
- **Consumption condition:** source corrections executed and pages regenerated through the sanctioned pipeline
- **Closure evidence requirement:** AD-DP-2-AC1..3 (source classification reflects accepted evidence; regenerated documentation no longer misrepresents federation trust; Layer-A gate accurately documented) and AD-DP-3-AC1..3 (governed exchange no longer represented as absent; federation/mesh exclusions preserved; corrected citations resolve to canonical sources)
- **Closure evidence:** both corrections executed through the sanctioned pipeline and verified (AD-DP-2-AC1..3 pass — `generated/trust.html` now records Federated Trust NOT YET REALISED, ISR-1..ISR-5 PRESERVED · ROUTED, Layer-A gate as admission check only; AD-DP-3-AC1..3 pass — `generated/structural-absence.html` represents the realised governed Exchange Plane (OUV-4) within the preserved federation/mesh exclusions, LD/MD citations corrected). Historical wording routed under FUTURE-DOC-DP-4. Adjudicated **ACCEPTED · COMPLETE**, WSG-C12; closed by AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01-DISPOSITION-01 §4/§5

### FUTURE-DOC-DP-9 — Exchange implementation-register entry · CLOSED

- **Originating commission:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 (DP-4; DP-D9 DP-UC-06)
- **Finding:** `lattice/docs/contracts/implementation-register.md` has no exchange-plane row among the 58 registered concepts
- **Evidence:** register contents vs `internal/exchange/` realisation
- **Assigned consumer:** Authority-directed register executor (executor of record, under AD-DP-4)
- **Routing:** ECOS-F:17 corrective execution
- **Corrective direction:** AD-DP-4 (NARROW REGISTER RECONCILIATION AUTHORISED) — inspect the canonical register source and generation process, verify the Exchange Plane's accepted capability identity, add/amend the registration source, regenerate, and execute `go run ./cmd/registergen -verify`
- **Consumption condition:** register reconciliation executed and verified
- **Closure evidence requirement:** AD-DP-4-AC1 Exchange Plane accurately represented; AD-DP-4-AC2 registration follows the existing canonical taxonomy; AD-DP-4-AC3 register verification passes; AD-DP-4-AC4 no unrelated registration changes. Constraints: no invented concept class, no reclassification of unrelated concepts, no unsupported state changes, no register-governance bypass, no direct edit of generated register output
- **Closure evidence:** register reconciliation executed and verified (AD-DP-4-AC1..AC4 pass; Exchange Plane registered within the existing taxonomy; `go run ./cmd/registergen -verify` PASS with no verification differences). Adjudicated **ACCEPTED · COMPLETE**, WSG-C12; closed by AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01-DISPOSITION-01 §4/§5

### FUTURE-DOC-DP-10 — WS-S and federation-status wording · PRESERVED

- **Originating commission:** AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01 (DP-6; DP-D9 DP-UC-14, DP-UC-15)
- **Finding:** WS-S "not started" prose staleness vs IPD-D10 routing; federation-pause vs Wave-2 wording reconciliation
- **Evidence:** review flags; exact sentences to be confirmed at regeneration; both individually within accepted posture
- **Assigned consumer:** documentation owner + WS-S
- **Routing:** ECOS-F:18 documentation alignment
- **Consumption condition:** reconcile WS-S status terminology, Trust Fabric implementation status, federation-pause terminology and future mesh/integration boundaries at regeneration
- **Required future decision:** security-status prose corpus-wide consistency; documentation must not imply WS-S has completed merely because security requirements were routed to it
- **Closure evidence requirement:** consistent security-status prose corpus-wide (Routing Act §7). ECOS-F ownership and ECOS-F:18 execution preserved; no ownership transfer to ECOS-I authorised

## Closure Assessment consumption classes (Routing Act §9)

- **Mandatory corrective concerns:** FUTURE-DOC-DP-7, DP-8, DP-9 — subsequently executed, verified and **CLOSED** (Closure Assessment Disposition §5); remaining open per class below:
- **Generated-corpus consistency concern:** FUTURE-DOC-DP-4
- **Future enrichment or dependency concerns:** FUTURE-DOC-DP-1, DP-2, DP-3, DP-5 (enrichment) · DP-6, DP-10 (WS-S dependency)

The WS-G Closure Assessment shall determine which concerns are blocking,
non-blocking but preserved, already satisfied by corrective evidence, or
dependent on future WS-S work. No classification is assumed without
assessment.

## Provenance

- Identified by AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01
  (DP-D10 Future Concerns Register, session-log §63).
- Allocated by AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-FUTURE-CONCERNS-ROUTING-01.
- Registered by executor receipt of AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01
  (session-log §64) per the directed execution sequence (Disposition §6,
  Routing Act §2, Closure Assessment Phase 2).
- Status rules per Routing Act §8: a concern may close only when the assigned
  consumer has acted, required evidence exists, the outcome is verified and any
  necessary Authority disposition is recorded.
