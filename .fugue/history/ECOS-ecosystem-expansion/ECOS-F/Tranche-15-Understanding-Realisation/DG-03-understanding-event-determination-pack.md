# DG-03 — Understanding Event Determination Pack

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01 -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: DG-03 Decision Record — Authoritative Understanding Event Baseline -->
<!-- Dispositioned by: AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01 -->
<!-- Promotion recommended by: ECOS-F-15-WS-B-1-review-report.md §11 (first F:15 foundation package) -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-B/ (candidate original preserved) -->

<!-- DISPOSITION METADATA (ADDENDUM-02 §6 — additive only, content unaltered) -->
<!-- Status: DISPOSITIONED — DG-03 CLOSED by AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01 -->
<!-- Adopted: DP-UE-A=A, DP-UE-B=A, DP-UE-C=A, DP-UE-D=C, DP-UE-E=A, DP-UE-F=A, DP-UE-G=A -->
<!-- Promotion review pending (ADDENDUM-02 §6 mandatory promotion review; ADDENDUM-03 lifecycle) -->

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-4 "PACK FIRST"; §4 parallel authorisation)
**Gate:** DG-03 Understanding Event Gate (AUTHORITY-ECOS-F-15-OPENING-COMMISSION-ADDENDUM-01) — **CLOSED** (AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01)
**Binding inputs:** D1 DP-D (Option A — Understanding Events persisted, immutable); D3 SIG-5; D3 SIG-12
**Status:** DISPOSITIONED — all RECOMMENDED postures adopted (DP-UE-D adopted at Option C as recommended). WS-B-4 implementation authorised.
**Date:** 2026-12-03
**Evidence classification:** All findings re-verified this session at the cited file + locator. SILENT stated as SILENT. Analyst recommendations labelled RECOMMENDED.

---

## 1. The gate questions (ADDENDUM-01, DG-03)

> What is the exact structure of Understanding Event? Is it addressable? Discoverable? Replayable? Auditable? What is mandatory provenance? What identities must be recorded?

## D1 — Ground truth: contract complete, instance count zero, placeholder live

### D1.1 The contract is field-level complete

FA-UNDERSTANDING-EVENT (`lattice/contracts/families/fa-knowledge.yaml` L1067–1274): status `field-level-implemented`; `field_derivation: complete`; derived from ADR-0123 D-6's ratified 19-responsibility table. Fields (all verified at the cited locators):

| Field | Type / cardinality | Locator |
|---|---|---|
| Id | Identifier, exactly-one | L1091–1096 |
| Driving Perspective | RecordReference → FA-PERSPECTIVE, zero-or-one | L1097–1105 |
| Perspective Contributors | RecordReferenceSet, provenance only | L1106–1112 |
| Lens Chain | Sequence, applied lenses with version and declared position; deterministic composition order (F:4.4) | L1113–1121 |
| Reasoning Goal | StructuredRecord, exactly-one — **F6-OQ1 Open** (sub-structure deferred) | L1122–1129 |
| Understanding Strategy | StructuredRecord, exactly-one — **F6-OQ2 Open** (sub-structure deferred) | L1130–1137 |
| Understanding Provider | StructuredRecord, exactly-one — provider identity + model versions; "execution capability, not a Registry Artefact" | L1138–1145 |
| Input Knowledge | RecordReferenceSet → FA-ASSERTION/FA-RELATIONSHIP/FA-ENGRAM; recursive understanding valid | L1146–1155 |
| External Context | RecordReferenceSet, untyped, provenance-grade, "never as Knowledge" | L1156–1164 |
| Input State Reference | Text, exactly-one — knowledge-state reference for the execution | L1165–1169 |
| Conflict Record | StructuredRecord set — conflict classes per ADR-0121 D-6 pos 1 | L1170–1178 |
| Output Engram | RecordReference → FA-ENGRAM, zero-or-one (absent under Abort) | L1179–1186 |
| Candidate Outputs | RecordReferenceSet — candidate kinds per ADR-0123 D-2 (Assertion, Relationship, Confidence Adjustment, Metadata, Classification) | L1187–1197 |
| Determinism Profile | StructuredRecord, exactly-one (ADR-0123 D-7) | L1198–1202 |
| Provenance | StructuredRecord, exactly-one — illustrative classes (System Initiated, Human Initiated, Persona Requested, Replay), "NOT a closed set; never enumerated as a contract enum" | L1203–1210 |
| Attribution | StructuredRecord, exactly-one — Requested By, Executed By, Reviewed By, Approved By; refined by CAND-0126 | L1211–1217 |
| Replay Metadata | StructuredRecord, exactly-one — "Replay is an Event with provenance class Replay, not an edit" | L1218–1224 |
| Lifecycle | ClosedEnumValue — [Created, Executing, Completed, Failed, Superseded, Archived, Retired] (ADR-0123 D-8) | L1225–1236 |
| Metadata | Metadata, exactly-one — operational/carrying only, never semantic (ADR-0140 D-2) | L1237–1243 |

Invariants INV-1..INV-5 (L1244–1268): execution artefact not Registry Artefact; references never embed; candidate discipline (execution never directly mutates Lattice/Synaptic state); context never becomes Knowledge; **completed immutability** ("Completed event records are immutable as history; supersession and replay never mutate Engram source knowledge, Assertions or Relationships" — ADR-0123 D-8). The Lifecycle notes (L1233–1236) record the same: "rebuild occurs through a new Event referencing the original in lineage."

This is exactly the D1 DP-D=A posture: persisted, immutable events — the mutability gate has already ratified the contract's own semantics.

### D1.2 Standing-pause declarations in the register

- `fa-knowledge.yaml` header L11–14: "Generation: only FA-ASSERTION is generated (TA-01 D-8 first milestone; Relationships, Collections, Understanding are standing pauses). All other entries: generation deferred, never silently lapsed (CC-4 discipline)."
- FA-UNDERSTANDING-EVENT deferral note L1271–1274: "Field-level derivation complete (ECOS-F:3:2). Code generation remains deferred — Understanding is a standing pause (TA-01 D-7 exclusion); deferral is recorded, never silently lapsed (CC-4)."

**Observed register tension (flagged, not resolved):** the entry header itself reads `generation: active` (L1069–1070), while the family header and deferral note declare Understanding a standing pause with generation deferred. The generated contract layer **does** contain the type (`lattice/internal/contract/gen/latticecontracts_gen.go` L291–295 "UnderstandingEvent is the generated contract type for class FA-UNDERSTANDING-EVENT…"; contract definition L1124–1128). The precise reading of `generation: active` (contract derivation active vs code generation authorised) is a register-hygiene question the Authority should resolve as part of the WS-B-4 contract work — it is recorded here, not interpreted away.

### D1.3 No instance has ever been materialised

- ECOS-F:8:8 D-3 (verified absences, `ECOS-F-8-8-d3-understanding-implementation-assessment.md` §4): no production machinery, no persistence path, no replay machinery, no consumption runtime; no `ecos/understanding` namespace. D-4 catalogues this as UUC-1 (specified only).
- F:14 scenario disclosure (`lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-4-scenarios.log` L453–457): "NOTE: engram create accepts -perspective/-knowledge references but the understanding-event link is a placeholder (fa-understanding-event-000); no discovery->understanding composition runs."
- F:14-DS SP-8 disclosure (same directory, `ECOS-F-14-DS-scenarios.log` L661–665; `ECOS-F-14-DS-scenarios.sh` L140–144): "engram creation is operator craft through the understanding-event placeholder (fa-understanding-event-000); no re-evaluation machinery exists."

### D1.4 The placeholder mechanism — and why it exists

- `lattice/internal/operator/craft.go` L290–300: engram craft hardcodes `ref("FA-UNDERSTANDING-EVENT", "fa-understanding-event-000")` as the Understanding Event reference on every crafted engram.
- The generated FA-ENGRAM contract requires the reference: `latticecontracts_gen.go` L1108–1112 — `{Name: "Understanding Event", Type: "RecordReference", ExactlyOne: true, TypedTargets: []string{"FA-UNDERSTANDING-EVENT"}}`.
- All generated engram fixtures (`lattice/tests/fixtures/generated/fa-engram-*.yaml`) carry the same placeholder identifier.

**Load-bearing fact:** the engram contract's exactly-one cardinality demands an Understanding Event referent that cannot exist (no production machinery), so operator craft satisfies it vacuously with a constant placeholder. The placeholder is therefore not sloppiness — it is the visible marker of the DG-03 gap itself. WS-B-4 must make real referents possible **and** retire the placeholder path without violating no-removal/mutability doctrine (see D3.3).

## D2 — Gate questions answered

**Structure** — D1.1: contract-complete, 19 fields, five invariants. No structural gap except the two routed below (signal carriage; confidence carriage).

**Addressable** — Yes by design: first-class `{FA-UNDERSTANDING-EVENT, id}` record identity (planning reconciliation §2.6; IR-1). RECOMMENDED: record-path identity, locally generatable, consistent with AA-3/AA-4 — no issuance.

**Discoverable** — RECOMMENDED yes, as a first-class discoverable record class. Note the interplay with DG-09 (visibility): the Event carries provenance-grade attribution and provider metadata whose visibility posture is DG-09 territory; DG-03 determines *that* Events are discoverable records, DG-09 determines *what of them is visible*.

**Replayable** — Yes by contract: Replay Metadata field (L1218–1224); "Replay is an Event with provenance class Replay, not an edit" (ADR-0123 D-7/D-8). Replay produces a **new** Event referencing the original in lineage — consistent with DP-D immutability and DP-F no-merge.

**Auditable** — Yes by contract: Attribution (four roles), Provenance (invocation class, unclosed set), Determinism Profile, Input State Reference, Understanding Provider with model versions. Together these satisfy the WS-B-4 exit criterion "Replay and provenance complete".

**Mandatory provenance** — RECOMMENDED mandatory set: Provenance (invocation class), Attribution (Requested/Executed/Reviewed/Approved By), Determinism Profile, Understanding Provider (identity + versions), Input State Reference, Lens Chain (versions + positions), Reasoning Goal and Understanding Strategy (with versions). All are already exactly-one/required in the contract except where zero-or-one is ratified (Driving Perspective, Output Engram under Abort).

**Identities recorded** — per DG-08 pack D2: Event id (first-class); referenced Engram/Assertion/Relationship ids; principal identities inside Attribution; provider identity inside the Provider record; **no** System Invocation or Provider Execution record classes (DP-ID-B/C recommended postures).

## D3 — Determination points (RECOMMENDED options)

| ID | Question | Options | RECOMMENDED |
|---|---|---|---|
| DP-UE-A | Event structure baseline | (A) adopt the existing 19-field contract as the materialisation structure, unchanged. (B) amend structure during materialisation | **A** — the contract is field-level complete and mutability-ratified; amendments only for the two routed gaps (DP-UE-C, DP-UE-D) |
| DP-UE-B | Discoverability | (A) Events are first-class discoverable records. (B) Events are provenance-only, not discoverable | **A** — replay, audit and provenance-completeness exit criteria presuppose addressable, retrievable Events; visibility detail routes to DG-09 |
| DP-UE-C | Signal carriage (SIG-12 gap) | (A) add a signal-carriage field/sub-structure to FA-UNDERSTANDING-EVENT (register amendment). (B) carry signals only inside Provenance/Metadata | **A** — D3 SIG-12 routes this to WS-B-4-D4 as contract completion, not taxonomy; B would smuggle signal semantics into never-semantic Metadata (ADR-0140 D-2 Metadata rule, L1237–1243). SIG-11 governs content: IA-05 + ACA-09 D-2 |
| DP-UE-D | Understanding Confidence carriage (DP-5/DP-E) | (A) add an Understanding Confidence field to FA-UNDERSTANDING-EVENT; copy at construction. (B) carry UC only on the Engram Candidate. (C) both, with the Event copy authoritative | **C** — DP-E requires construction-time copy into "Engram Candidate and/or Understanding Event"; persisting on the immutable Event preserves the value after the transient result is discarded, while engram carriage serves retrieval. Register amendment required either way |
| DP-UE-E | Placeholder retirement | (A) replace the placeholder path in craft/materialisation code; regenerate fixtures; forbid `fa-understanding-event-000` in any newly persisted record; the placeholder remains only as historical F:14 evidence. (B) leave the placeholder alongside real events | **A** — fixtures and code constants are test/craft artefacts, not records, so replacement is not history rewriting (MUT-8/DP-H protect records, not code). B would leave a permanently ambiguous identity space. Every persisted engram must reference a materialised Event (WS-B-4 exit criterion) |
| DP-UE-F | Engram→Event cardinality during transition | (A) engram creation without a real Event is refused once WS-B-4 materialisation lands. (B) placeholder tolerated indefinitely | **A** — WS-B-4 exit criteria: "No placeholder event identifiers. Every Engram references a materialised Understanding Event" |
| DP-UE-G | Register `generation` flag hygiene | (A) Authority clarifies the `generation: active` reading as part of WS-B-4 contract work. (B) leave as-is | **A** — D1.2 tension; CC-4 demands recorded, unambiguous deferral posture |

## D4 — Routed / open items

| Item | Route | Basis |
|---|---|---|
| F6-OQ1 / F6-OQ2 (Reasoning Goal / Strategy sub-structure) | Remains Open; sub-structure "deferred, not elaborated" | fa-knowledge.yaml L1122–1137 |
| Understanding Signals content reconciliation | SIG-11: IA-05 + ACA-09 D-2 prevails until reconciliation act | D3 disposition §9 |
| Visibility of Event content (attribution, provider, provenance) | DG-09 Visibility Gate | Out of DG-03 scope |
| Derived Assertion materialisation | DG-04 (separate gate) | WS-B-5 deferral |
| Register amendments (DP-UE-C, DP-UE-D) | Authority register act (GR-7); contract layer regenerated, never hand-edited | GR-7 |
| Provider framework ownership | F9-FC6 — unowned, Authority disposition required before WS-D | ECOS-F:8:8 D-4 UUC-5 |

## D5 — What this pack does not do

- It does not implement or materialise anything (pack-first discipline).
- It does not close DG-03 — only the Authority disposition does.
- It does not touch generated contract files, fixtures or code.
- It does not assert Understanding Layer behaviour as realised (COND-CLOSE-3).

*End of DG-03 pack.*
