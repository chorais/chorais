# WS-E-1-D1 — Signal Family Registry

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 (COMMISSIONED) §4, deliverable D1 -->
<!-- Checklist: AUTHORITY-ECOS-F-15-WS-E-1-COMMISSION-01 ADDENDUM-01 §2 (D1) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-1 Signal Family Contracts
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance
- **Realisation:** `lattice/internal/stimulus/family` (module `github.com/chorais/lattice`) — `family.go` (`Family`, `Registry`, `AdoptedRegistry`, `adoptedFamilies`), type labels as `Type*` constants
- **Architectural basis:** RETENTION-DISPOSITION-01 §§2–8 (adopted); ARCHITECTURE-ADOPTION-01 §§2–9 (adopted); WS-E-SR-D1 §6 (amended, APPROVED/IMPLEMENTATION-READY)

---

## 1. Registry of record

Eight signal families, exactly as adopted (`adoptedFamilies`, `family.go`). Registration is F-1..F-8 in doctrine order; `AdoptedRegistry()` is the executable registry (GOLDEN RAT-E1-G1 verifies registration, order, routing and refusal semantics).

| # | Family | Purpose | Scope | Ownership | Outcome classes | Retention | Replay |
|---|---|---|---|---|---|---|---|
| F-1 | **Usage** | Signals describing utilisation of knowledge by consumers | IA-05 descriptive utilisation + IA-06 usage observations; reinforcement-as-evidence vocabulary, no counter-surface | Usage emitters; IA-05 §11.2 | Obs | RET-2 | SUMMARY / Aggregate |
| F-2 | **Interpretation** | Understanding-runtime progress and outputs (signals carry, never interpret) | Understanding Runtime progress, derived-assertion and dissonance carriage; FA-UNDERSTANDING-EVENT projection | Understanding Runtime | Obs · Cand | RET-2 | HISTORICAL / Derivation |
| F-3 | **Lifecycle** | Signals from machinery and record-lifecycle transitions | ST-9 closed seven-class machinery; SCR-9-2 fail-closed exactly-one; ECOS-LIFECYCLE materialisation | ST-9 machinery (SIG-4) | Gov · Cand · Op (closed set) | RET-4 records · RET-3 failures | AUTHORITATIVE / Persisted |
| F-4 | **Review** | Signals nominating knowledge for review — decay, maturity evidence, dissonance, confidence | ADR-0136 D1 six-state observation; candidacy ONLY | Review/maturity surfaces | Cand · Obs | RET-4 candidates · RET-2 observations | AUTHORITATIVE / Persisted |
| F-5 | **Runtime** | Signals of runtime orchestration, dispatch and handler outcomes | Stimulus Surface delivery, failure, unrouted escalation (DG-10; CONC-1..4) | Stimulus Surface runtime (WS-B-4) | Obs · Op | RET-1 traces · RET-3 ledger | HISTORICAL / Persisted |
| F-6 | **Governance** | Signals observing governance acts — telemetry and candidate inputs, never governance itself | Observation of the governance plane (DP-DA-C) | Governance observation | Obs · Gov | RET-2 telemetry · RET-4 records | AUTHORITATIVE / Persisted |
| F-7 | **Discovery** | Telemetry of discovery and visibility admissions | DG-09 chain observation; DP-2=A; ADR-0131 no admissibility feedback | Discovery telemetry (deferred stratum) | Obs | RET-2 | SUMMARY / Aggregate |
| F-8 | **Replay** | Signals of replay and audit: requests, outcomes RO-1..5, audit trails | Replay request/completion/outcome/audit carriage; source discipline | Replay and audit (DG-10) | Obs · Op | RET-1 requests · RET-3 outcomes/audit | HISTORICAL / Persisted |

## 2. Signal type routing (derivation authority, WS-E-SR-D1 §5)

Types derive from families; the registry owns the type→family map (`Registry.FamilyForType`). Existing Stimulus Surface constants are reused verbatim; no new spelling is minted where one exists:

| Family | Types (realised labels) | Source of spelling |
|---|---|---|
| F-1 | `KnowledgeAccessed`, `KnowledgeUtilised` | New WS-E-1 constants (`family.go`) |
| F-2 | `UnderstandingStarted`, `UnderstandingCompleted`, `UnderstandingFailed` (existing `stimulus.Signal*`), `DissonanceDetected`, `DerivedAssertionProduced` | Existing + new |
| F-3 | *(none — SIF-9-1..6-typed machinery)* | Disclosed §4 |
| F-4 | `MaturityEvidenceObserved`, `EvidenceContradicted`, `ConfidenceShifted`, `RelationshipEstablished`, `RelationshipChanged`, `RelationshipDecayed`, `KnowledgeStaleObserved` | New |
| F-5 | `HandlerDelivered`, `HandlerFailed`, `DispatchUnrouted` | New |
| F-6 | `GovernanceActObserved`, `EngramPromotedObserved` | New |
| F-7 | `DiscoveryAdmissionObserved`, `VisibilityChangeObserved` | New |
| F-8 | `ReplayRequested`, `ReplayCompleted` (existing `stimulus.Signal*`), `ReplayOutcomeAssigned`, `AuditTrailRequested` | Existing + new |

Note: the WS-E-SR packs carry review-level SNAKE_CASE spellings (`MATURITY_EVIDENCE_OBSERVED`); the realised CamelCase labels above are the registry vocabulary. The WS-E-SR-D3 type catalogue is not invalidated — labels reconcile 1:1.

Categories (`CategoryUsage`..`CategoryRuntime`, `envelope.go`) remain non-registry grouping labels (DP-UE-C). Several F-2/F-8 types carry `CategoryRuntime` in existing emissions; family assignment is by type mapping, never by category — consistent with the adopted model.

## 3. Checklist disposition (ADDENDUM-01 §2, D1)

- [x] F-1 Usage — declared (`adoptedFamilies[0]`)
- [x] F-2 Interpretation — declared
- [x] F-3 Lifecycle — declared
- [x] F-4 Review — declared
- [x] F-5 Runtime — declared
- [x] F-6 Governance — declared
- [x] F-7 Discovery — declared
- [x] F-8 Replay — declared

For every family:
- [x] Family Purpose — `Family.Purpose` (§1 table, governing question per WS-E-SR-D1 §3)
- [x] Family Scope — `Family.Scope`
- [x] Family Ownership — `Family.Ownership`
- [x] Family Outcome Classes — `Permitted/Required/Prohibited` (D2 pack)
- [x] Family Retention Class — `DefaultRetention` + `RetentionByOutcome` (D3 pack)
- [x] Family Replay Guarantee — `Replay` + `Satisfaction` (D4 pack)

Acceptance:
- [x] AC-E1-1 satisfied — outcome spaces declared and closed (D2; RAT-E1-G2)
- [x] AC-E1-2 satisfied — retention declared per family (D3; RAT-E1-G3)
- [x] AC-E1-3 satisfied — replay guarantee declared per family (D4; RAT-E1-G4)

## 4. Disclosures of record

- **F-3 type routing:** ST-9 lifecycle machinery is SIF-9-1..6-typed; no code-level signal type labels exist at WS-E-1. Family contracts are declared without type routing (commission §2 scope: contracts only). Declared in `Family.Disclosures` and honoured by verification (no defect raised; the family is served by contract-only fixtures, D5). **DISCLOSED ACCEPTABLE DIFFERENCE.**
- **F-7 emission status:** discovery telemetry formality deferred (F12-FC2); the family is contracted ahead of emission. Declared in `Family.Disclosures`. **DISCLOSED ACCEPTABLE DIFFERENCE.**
- **F-1 materialised evidence:** evidence materialisations are retained RET-3 by the emitting evidence contract, outside the WS-E-1 family retention declaration (recorded in `ReplayDetail`). No code is invalidated; noted for the D3 reconciliation.

## 5. Boundaries preserved (WS-E-SR-D1 §§2, 7)

Families are never registry classes (SIG-2, DP-UE-C), never governance authorities, never a ranking surface, never a tenth knowledge surface (ED-31 §7; ADR-0128). Stratification (SIG-1) is untouched: the package holds no mutation path — registration and verification are read-only over declarations; handler binding delegates to the unchanged WS-B-4 dispatcher.

## 6. Test evidence

`go test ./internal/stimulus/family/` — RAT-E1-G1 (family registration, duplicate-ID refusal, invalid-family refusal CLOSURE, routing-conflict refusal) PASS. Full `go test ./...` green (no regressions).

*End of WS-E-1-D1.*
