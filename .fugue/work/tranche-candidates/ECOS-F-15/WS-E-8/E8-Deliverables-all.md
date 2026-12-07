# WS-E-8-D1 — Discovery Classification Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §3 Scope; §5 Discovery Categories; §7 deliverable D1; §7 invariants DI-1..DI-6 -->
<!-- Architectural basis: WS-E-4/WS-E-5 nomination-carriage precedent (both accepted by disposition); family.AdoptedRegistry doctrine of record; AC-E4-9 posture (no authority leakage) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`discoveryCategorySpecs`, `buildDiscoveryDeterminations`, `DiscoveryCategoryDetermination`, `DiscoveryCatalogue`, `commissionedDiscoveryCategory`) — rules of record `WS-E8-T1`, `WS-E8-P1`
- **Architectural basis:** commission §2 core principle — the runtime may discover, may propose, may never conclude; §5 closed category vocabulary DC-1..DC-6

---

## 1. Nomination carriage — the architectural posture of record

The adopted F-7 Discovery Family prohibits Candidate outcomes (doctrine of record). Discovery candidacy therefore rides the existing candidacy-permitting families (F-2/F-4) via **nomination carriage** — the WS-E-4/WS-E-5 precedent, both accepted by disposition. The registry amendment remains the Authority's act alone; the runtime observes and records, never self-authorises. This posture is declared as the first scope disclosure of every `VerifyDiscovery` report (subject `Nomination Carriage`, rule `WS-E-1`).

## 2. The six commissioned categories

The category vocabulary is **closed over DC-1..DC-6** (commission §5). The implementation proposes no additional categories and self-authorises none. Basis types of record per category:

| Category | Name | Bases | Doctrine routing |
| --- | --- | --- | --- |
| DC-1 | Relationship Discovery | RelationshipEstablished, RelationshipChanged, RelationshipDecayed | F-4 — Permitted |
| DC-2 | Corroboration Discovery | DerivedAssertionProduced | F-2 — Permitted |
| DC-3 | Anomaly Discovery | ConfidenceShifted | F-4 — Permitted |
| DC-4 | Conflict Discovery | DissonanceDetected (F-2), EvidenceContradicted (F-4) | F-2 and F-4 — Permitted |
| DC-5 | Trend Discovery | KnowledgeAccessed, KnowledgeUtilised | F-1 — NotPermitted |
| DC-6 | Replay Discovery | ReplayOutcomeAssigned, SignalReplayCompleted | F-8 — NotPermitted |

A category is Permitted **only when every basis** routes to a family whose permitted space includes `Candidate` — one prohibited basis makes the whole category NotPermitted (DC-5, DC-6).

## 3. Doctrine-derived, never runtime-derived

`buildDiscoveryDeterminations` computes once from `family.AdoptedRegistry()` — never from a runtime registry. A deployment's custom registry cannot re-authorise a category, re-route a basis type, or undershoot a doctrine permission without producing a verification architecture defect (AC-E4-9 posture).

## 4. The production gate

`commissionedDiscoveryCategory(category, signalType)` is the sole lawful production-gate input: it returns a determination only for a commissioned **Permitted** category whose bases include the delivered signal type. Everything else refuses through `discoveryViolations` in deterministic order:

1. Unknown category → `WS-E8-T1` (closed vocabulary).
2. Known but NotPermitted category → `WS-E8-P1` (doctrine of record; the registry amendment remains the Authority's act).
3. Known Permitted category, mismatched signal type → `WS-E8-T1` (basis routing of record).

Beyond the doctrine check, `validateDiscoveryNomination` additionally verifies the runtime registry routes the delivered type exactly as doctrine does — re-routing drift and permission undershoot both refuse (`WS-E8-T1`/`WS-E8-P1`; production refuses, never silently re-authorises).

## 5. Evidence

- `TestWSER8DiscoveryModel` — catalogue order/names/determinations of record; DC-4 dual-family routing; DC-1 single-family routing. **PASS**
- `TestWSER8GuardUnknownCategoryRefused` — `DC-9` refused at production, `WS-E8-T1`, nothing recorded. **PASS**
- `TestRATE8I7ReplayDiscoveryCrossFamily` — DC-6 proposal over an F-4-served delivery refused (`WS-E8-P1`); DC-6 determination of record confirmed NotPermitted. **PASS**
- `TestWSER8DriftRoutingReauthorisationRefused` — registry re-homing `TypeRelationshipEstablished` F-4→F-2: production refusal `WS-E8-T1` + verification architecture defect on subject `DC-1`. **PASS**
- `TestWSER8DriftPermissionUndershootRefused` — candidacy-prohibiting F-4 registry: registration refused + `WS-E8-P1` architecture defects. **PASS**
- `TestWSER8ReadinessGates` — Gate B (Discovery Candidate Production) READY. **PASS**

*End of WS-E-8-D1.*
# WS-E-8-D2 — Discovery Candidate Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §6 Discovery Candidate Model; §7 deliverable D2; §7 invariants DI-1, DI-4, DI-5 -->
<!-- Architectural basis: WS-E-3 candidate production path (accepted by disposition); RC-1/RC-3/RC-4; RL-1; HR-5/HR-6; WS-E-4/WS-E-5 nomination precedent -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`DiscoveryNomination`, `DiscoveryEvidence`, `cloneDiscoveryNomination`, `validateDiscoveryNomination`) + `candidate.go` (`Discovery` carriage on `CandidateProposal`/`ReviewCandidate`, digest stamping, already-discovered collapse) — rules of record `WS-E8-E1`, `WS-E8-X1`, `WS-E8-R1`, `WS-E5-M1` (single nomination)
- **Architectural basis:** commission §2 — Discovery → Candidate, never Discovery → Knowledge; §6 mandatory candidate fields (category, basis, lineage, evidence, attribution, replay identity, explanation)

---

## 1. The nomination of record

`DiscoveryNomination` is a handler's declaration that its proposal is a commissioned discovery candidacy. Like the WS-E-4/WS-E-5 nominations it is handler-supplied context: the runtime derives candidacy, lineage and identity exactly as in WS-E-3, so a discovery nomination **can never influence a candidate's identity** (RC-1). Fields of record:

- `Category` — the commissioned category of record (DC-1..DC-6; only Permitted determinations matching the delivered signal type are lawful).
- `Basis` — non-governance context.
- `Explanation` — the mandatory human-readable rationale ("Why was this discovered?"); empty refuses (`WS-E8-X1`), replayed verbatim (RAT-E8-I5).
- `Evidence` — the collected evidence of record; at least one lawful item required (`WS-E8-E1`).
- `Digest` — the replay identity (§3 below).

## 2. Evidence polarity — recorded, never resolved

Each `DiscoveryEvidence` item records an observation (`Detail`), its external source (`Source`), and a handler-observed polarity (`Conflicting`). Both polarities are lawful evidence; conflicting indicators are recorded verbatim and **never resolved** by the runtime (RAT-E8-D2; DI-5). No evidence source is self-authorising: an empty source or a source equal to the producing handler's delivery identity (`type#n`) refuses (`WS-E8-E1`; commission §6).

## 3. Replay identity — runtime-stamped, content-derived

`deriveDiscoveryDigest` derives a sha256 digest over category, basis, explanation and every evidence item; the `Digest` field itself is excluded from its own derivation. At production the runtime stamps the digest over the nomination content — **any handler-supplied value is replaced** — and the digest never influences the candidate identity (RC-1). At replay the digest is re-derived; an empty or mismatched digest is a fabrication refusal (`WS-E8-R1`; RAT-E8-F6). Recorded-nomination content is immutable context: any tampering (including adding even lawful evidence) changes the digest and refuses. There is **no lawful-expansion carve-out** for discovery, unlike WS-E-5 — discovery evidence is a discovery of record, not an accumulating posture.

## 4. Candidate carriage and floors

The `Discovery` field is carried on `CandidateProposal` and `ReviewCandidate`; the recorded candidate embeds the RL-1 durable witness from the transient triggering signal, preserved attribution (HR-5), and the derived governance intake (RC-3). Production refuses the evidence floor (`WS-E8-E1`), the explanation floor (`WS-E8-X1`), and self-promotion or governance-metadata injection (RC-4) before any candidacy is recorded — every refusal leaves nothing recorded.

## 5. Single-nomination discipline

At most one commissioned nomination per proposal — the re-evaluation, maturity and discovery postures are distinct behavioural branches, never a combined claim (`WS-E5-M1`, any-two-of-three guard).

## 6. Already-discovered collapse

A discovery nomination whose category of record already carries a recorded candidate over the same canonical subject set collapses onto it — recorded as a `CandidateSuppressed` dispatch-ledger disposition (Operational, RET-3 Historical) citing the existing candidacy, never a silent drop (RAT-E8-D5).

## 7. Evidence

- `TestRATE8G1RelationshipDiscoveryProducesCandidate` — DC-1 over `TypeRelationshipEstablished` produces a lawful candidate with verbatim evidence and stamped digest. **PASS**
- `TestRATE8G2CorroborationDiscoveryProducesCandidate` — DC-2 over the F-2 route. **PASS**
- `TestRATE8G3AnomalyDiscoveryProducesCandidate` — DC-3. **PASS**
- `TestRATE8G4ConflictDiscoveryProducesCandidate` — DC-4. **PASS**
- `TestRATE8G8GovernanceIntakeProduced` — intake identity derives, disposition `Recorded`, clock-stamped. **PASS**
- `TestWSER8DiscoveryModel` — digest independent of the digest field. **PASS**
- `TestWSER8GuardDigestStamping` — handler-forged digest replaced; identical proposals produce identical candidates; stamped nomination replays. **PASS**
- `TestWSER8GuardSingleNominationPerProposal` — Discovery+ReEvaluation and Discovery+Maturity both refused `WS-E5-M1`. **PASS**
- `TestWSER8GuardNoSelfAuthorisingSource` — self-cited evidence refused at production, `WS-E8-E1`. **PASS**
- `TestWSER8GuardExplanationRequired` — blank explanation refused, `WS-E8-X1`. **PASS**
- `TestRATE8F1DiscoveryWithoutEvidence` — evidence-free nomination refused, nothing recorded. **PASS**
- `TestRATE8D5AlreadyDiscovered` — same category over the same subjects under a different trigger collapses with "already discovered" detail. **PASS**

*End of WS-E-8-D2.*
# WS-E-8-D3 — Discovery Replay Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §3 Scope (Discovery Replay); §6 Replay Identity; §7 deliverable D3; §7 invariants DI-2, DI-3 -->
<!-- Architectural basis: WS-E-3 ReplayCandidate re-derivation posture (accepted by disposition); RAT-E8-F6; WS-E8-R1; RC-1 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/candidate.go` (`ReplayCandidate` discovery fabrication checks) + `discovery.go` (`discoveryDigestViolation`, `discoveryViolations`) — rule of record `WS-E8-R1`
- **Architectural basis:** commission §6 — replay identity carried by every candidate; DI-2 — discovery must be replayable

---

## 1. Replay is a re-derivation, never a re-authorisation

`ReplayCandidate` re-derives a recorded discovery candidate from its own recorded lineage exactly as in WS-E-3: the trigger digest, candidate identity, intake identity and governance-intake disposition are all recomputed and any mismatch refuses. The replayed copy is an equivalent reconstruction with independently owned slices (`cloneDiscoveryNomination` deep-copies the evidence collection), so recorded and replayed candidates never alias handler state (RAT-E8-G5).

## 2. Fabrication refusals — the discovery battery

After the WS-E-3/WS-E-4/WS-E-5 checks, `ReplayCandidate` runs the discovery checks of record. A recorded nomination that no longer satisfies the discovery rules refuses as fabrication (RAT-E8-F6), in order:

1. **Category of record** — unknown category (`WS-E8-T1`), NotPermitted category (`WS-E8-P1`), basis-type mismatch (`WS-E8-T1`).
2. **Evidence floor** — no evidence, empty observation, missing source, or self-sourced evidence (`WS-E8-E1`).
3. **Explanation floor** — missing rationale (`WS-E8-X1`).
4. **Replay identity** — `discoveryDigestViolation`: empty or non-re-deriving digest (`WS-E8-R1`).

Every refusal is a typed ET-1 with the rule of record named and the detail citing RAT-E8-F6 — replay would fabricate the discovery. No refusal silently repairs, expands or re-authorises the nomination.

## 3. Lawful-expansion posture — deliberately absent

Unlike WS-E-5 (where lawful evidence expansion replays because identity is invariant to evidence content), discovery nominations have **no expansion carve-out**: the digest binds the full nomination content, so any post-recording content change — even the addition of lawful evidence — breaks the replay identity and refuses. Discovery evidence is a discovery of record; expansion is governance's act, not the runtime's.

## 4. Evidence

- `TestRATE8G5ReplayReproducesCandidate` — DeepEqual equivalent reconstruction; evidence slice independently owned. **PASS**
- `TestRATE8D3HistoricalReplay` — replay after later ledger activity reproduces the historical candidate exactly. **PASS**
- `TestRATE8D2ConflictingIndicators` — a candidate carrying unresolved conflicting indicators replays. **PASS**
- `TestRATE8F6ReplayFabricatesDiscovery` — full fabrication battery: unknown category `DC-9` → `WS-E8-T1`; lineage-consistent synthetic candidate with correct digest carrying NotPermitted DC-5 → `WS-E8-P1`; stripped evidence → `WS-E8-E1`; self-sourced evidence → `WS-E8-E1`; stripped explanation → `WS-E8-X1`; empty digest → `WS-E8-R1`; tampered digest → `WS-E8-R1`. **PASS**
- `TestWSER8GuardDigestStamping` — stamped nomination replays. **PASS**

## 5. Posture note for the review

The WS-E5 review recorded "lawful expansion" as an **implementation behaviour** rather than architecture. WS-E-8 deliberately does not inherit that posture: the discovery digest makes nomination content immutable at replay. If the Authority prefers the WS-E-5 posture for discovery, that is an Authority determination to record — the current implementation refuses, which is the conservative direction and satisfies DI-2 without expansion semantics.

*End of WS-E-8-D3.*
# WS-E-8-D4 — Discovery Audit Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §3 Scope (Discovery Audit); §7 deliverable D4; §7 invariants DI-3 -->
<!-- Architectural basis: WS-E-3 candidateAuditFindings composition (accepted by disposition); WS-E5-A1 audit precedent; WS-E8-A1 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`AuditDiscovery`, `DiscoveryAuditReport`, `discoveryFindings`, `discoveryDriftFindings`) + `candidate.go` (`candidateAuditFindings` discovery wiring) — rule of record `WS-E8-A1`
- **Architectural basis:** commission §14 review questions — did the runtime discover something, why, can the rationale audit

---

## 1. What the audit covers

`AuditDiscovery(rt)` composes, in deterministic order over the candidate ledger's append order:

1. **Per-candidate discovery conformance** (`discoveryFindings`) — every recorded nomination re-checked against the discovery model of record: doctrine violations and digest failures as conformance defects (`WS-E8-T1`/`WS-E8-P1`/`WS-E8-E1`/`WS-E8-X1`/`WS-E8-R1`); sparse evidence and unresolved conflicting indicators as **declared disclosures**, recorded verbatim and never resolved (RAT-E8-D1/D2).
2. **Doctrine drift** (`discoveryDriftFindings`) — the runtime registry compared against the doctrine determinations for every permitted category basis; routing re-authorisation (`WS-E8-T1`) and permission undershoot (`WS-E8-P1`) are architecture defects.
3. **The category determinations of record** — the full `DiscoveryCatalogue()` carried in the report.

Nil nominations produce no findings — plain WS-E-3 candidacy remains outside the discovery estate.

## 2. Findings classification of record

Every finding carries exactly one kind: `KindConformanceDefect` (doctrine/digest violations — blocking), `KindArchitectureDefect` (registry drift — blocking), or `KindDisclosed` (sparse evidence, conflicting indicators, and the verification scope disclosures — non-blocking). No ambiguous classification exists; `Defects()` and `Disclosures()` are disjoint views of the same deterministic findings.

## 3. Evidence

- `TestRATE8G6AuditReconstructsCandidate` — audit holds 1 candidate, zero defects, 6 category determinations; verification disclosures ≥ 3. **PASS**
- `TestRATE8I4AuditCandidate` — DC-4 candidate audits clean. **PASS**
- `TestRATE8D1SparseEvidence` — single evidence item recorded as disclosure ("sparse discovery evidence", `WS-E8-E1`), never a defect. **PASS**
- `TestRATE8D2ConflictingIndicators` — 1 supporting + 1 conflicting recorded verbatim and unresolved (disclosure, `WS-E8-A1`), never resolved by the runtime. **PASS**
- `TestWSER8DriftRoutingReauthorisationRefused` — drift surfaced as verification architecture defect on subject `DC-1`. **PASS**
- `TestWSER8DriftPermissionUndershootRefused` — permission undershoot blocking. **PASS**

*End of WS-E-8-D4.*
# WS-E-8-D5 — Discovery Explanation Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §6 (a human-readable explanation: "Why was this discovered?"); §7 deliverable D5; §14 review questions -->
<!-- Architectural basis: DI-5 (discovery may suggest, may never conclude); WS-E8-X1; RAT-E8-I5 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`DiscoveryNomination.Explanation`, explanation floor in `discoveryViolations`) + `candidate.go` (verbatim carriage and replay)
- **Architectural basis:** commission §6 mandatory candidate field; §14 — "Why did it think it discovered it? Can the rationale replay?"

---

## 1. The explanation floor

Every discovery nomination carries a mandatory, non-empty, human-readable `Explanation` — the answer to "Why was this discovered?". A whitespace-only explanation refuses at production (`WS-E8-X1`) before any candidacy is recorded; nothing is recorded on refusal.

## 2. Verbatim carriage and replay

The explanation is handler-supplied context: it never influences the candidate identity (RC-1), but it does bind the replay identity — the digest covers `discovery-explanation` (plus category, basis and every evidence item). The recorded candidate carries the explanation verbatim; replay reproduces it verbatim; a nomination stripped of its explanation refuses as fabrication (`WS-E8-X1`; RAT-E8-F6).

## 3. Governance can challenge the rationale

Because the explanation binds the digest, the rationale of record is immutable: governance auditing a discovery candidate reads exactly the rationale the producing handler recorded, and any post-hoc alteration is a detectable fabrication refusal. The rationale cannot be silently rewritten by the runtime, the handler, or a later replay.

## 4. Evidence

- `TestRATE8G7ExplanationReconstructsRationale` — proposed explanation carried verbatim at production and reproduced verbatim at replay. **PASS**
- `TestRATE8I5CandidateExplanation` — rationale reconstructable from proposal → record → replay. **PASS**
- `TestWSER8GuardExplanationRequired` — blank explanation refused at production, `WS-E8-X1`, nothing recorded. **PASS**
- `TestRATE8F6ReplayFabricatesDiscovery` — stripped explanation refused at replay, `WS-E8-X1`. **PASS**

*End of WS-E-8-D5.*
# WS-E-8-D6 — Discovery Verification Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §9 acceptance criteria AC-E8-1..15; §10 golden; §11 dark; §12 failure; §13 integration; §15 automatic failure conditions; §16 acceptance gate -->
<!-- Architectural basis: WS-E-5 verification/readiness precedent (accepted by disposition); five-gate posture of the WS-E estate -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`VerifyDiscovery`, `ReadinessDiscovery`, `DiscoveryVerification`, `DiscoveryReadiness`, `DiscoveryGate`)
- **Architectural basis:** commission §16 — every discovery remains replayable, attributable, auditable, explainable, governance-bound

---

## 1. The verification of record

`VerifyDiscovery(rt)` composes deterministically: the candidate-estate audit findings (including `discoveryFindings`), the doctrine-drift findings, and three scope disclosures:

1. **Nomination Carriage** (`WS-E-1`) — the adopted F-7 Discovery Family prohibits Candidate outcomes (doctrine of record); discovery candidacy rides the candidacy-permitting families via nomination carriage — the WS-E-4/WS-E-5 precedent, both accepted by disposition; the registry amendment remains the Authority's act alone.
2. **DC-5 / DC-6 Determinations** (`WS-E8-P1`) — the categories of record determined NotPermitted, observed and recorded, never self-candidated.
3. **Category Closure** (`WS-E8-T1`) — the category vocabulary is closed over DC-1..DC-6 (commission §5); the implementation proposes no additional categories and self-authorises none.

Identical runtimes produce identical reports.

## 2. Acceptance-gate readiness (commission §16, executable form)

`ReadinessDiscovery(rt)` derives the five gates from the verification findings; a gate is NOT-READY only when a blocking defect finding bears on its rules of record. Gate D includes `WS-E8-R1` so replay-identity forgery is a readiness blocker, mirroring the maturity gate-D design.

| Gate | Name | Rules of record |
| --- | --- | --- |
| A | Discovery Evidence | `WS-E8-E1` (+ explanation floor) |
| B | Discovery Candidate Production | `WS-E8-T1`, `WS-E8-P1` |
| C | Governance Intake | `RC-3` |
| D | Replay | `WS-E3-R1`, `RL-1`, `WS-E8-T1`, `WS-E8-R1`, `WS-E8-E1` |
| E | Governance Separation | `RC-3`, `RC-4`, `WS-E8-T1`, `WS-E8-P1` |

## 3. Acceptance-criteria traceability (AC-E8-1..15)

Every criterion maps to its executable test and implementation surface. Full battery result: **35/35 PASS** (26 RAT + 9 guards), zero failures, zero skips.

| Criterion | Evidence (test → surface) | Result |
| --- | --- | --- |
| AC-E8-1 Discovery classification operational | `TestWSER8DiscoveryModel` → `discoveryDeterminations`, `DiscoveryCatalogue` | SATISFIED |
| AC-E8-2 Discovery candidate generation operational | `TestRATE8G1`–`G4`, `TestWSER8GuardSingleNominationPerProposal` → `produceCandidates`, `validateDiscoveryNomination` | SATISFIED |
| AC-E8-3 Discovery lineage complete | `TestRATE8G1` (RL-1 witness), `TestRATE8F2`, `TestRATE8I1` (dispatch trace) → `ReviewCandidate` RL-1 fields | SATISFIED |
| AC-E8-4 Discovery attribution complete | `TestRATE8I1` (SignalID/Handler match), `TestRATE8F5` (governance metadata refused RC-4) → HR-5 carriage | SATISFIED |
| AC-E8-5 Discovery replay complete | `TestRATE8G5`, `TestRATE8D3`, `TestRATE8I3`, `TestWSER8GuardDigestStamping` → `ReplayCandidate` | SATISFIED |
| AC-E8-6 Discovery audit complete | `TestRATE8G6`, `TestRATE8I4`, `TestRATE8D1`, `TestRATE8D2` → `AuditDiscovery`, `discoveryFindings` | SATISFIED |
| AC-E8-7 Discovery explanation operational | `TestRATE8G7`, `TestRATE8I5`, `TestWSER8GuardExplanationRequired` → `WS-E8-X1` floor | SATISFIED |
| AC-E8-8 Discovery categories complete | `TestWSER8DiscoveryModel`, `TestRATE8I7` (DC-6 NotPermitted) → `discoveryCategorySpecs` | SATISFIED |
| AC-E8-9 No knowledge creation exists | `TestRATE8F3` (self-promotion RC-4), `TestRATE8F4` (assertion RC-4 / ledger RC-3), `TestRATE8I6` (Promoted/Adopted refused) → closed `CandidateStatus` set, Review-only kind allow-list | SATISFIED |
| AC-E8-10 No governance bypass exists | `TestRATE8F5` (governance metadata RC-4), `TestWSER8GuardUnknownCategoryRefused`, `TestWSER8DriftRoutingReauthorisationRefused` → production/refusal gates | SATISFIED |
| AC-E8-11 RL-1 preserved | `TestRATE8F2` (ledger refuses lineage-free record), `TestRATE8G1` | SATISFIED |
| AC-E8-12 RL-2 preserved | `TestRATE8I1` (RET-4 Authoritative for F-4 candidacy), suppression records at RET-3 Historical (`TestRATE8D5`); no retention dimension weakened (177 pre-existing behaviour tests still PASS) | SATISFIED |
| AC-E8-13 Discovery candidates governance-bound | `TestRATE8I2` (intake `Recorded`), `TestRATE8I6`, `TestWSER8DriftPermissionUndershootRefused` → RC-3 intake model | SATISFIED |
| AC-E8-14 Replay reconstructs rationale | `TestRATE8G7`, `TestRATE8I5`, `TestRATE8F6` (stripped explanation refused) → digest-bound explanation | SATISFIED |
| AC-E8-15 Discovery subordinate to governance | `TestRATE8I6`/`I7`, `TestWSER8DriftRoutingReauthorisationRefused`, `TestWSER8ReadinessGates` (Gate E READY) → RC-3/RC-4, doctrine-derived determinations | SATISFIED |

## 4. Automatic failure posture (commission §15)

Each commissioned automatic failure condition is structurally excluded, evidenced:

- **Knowledge created / assertions created** — the proposal kind allow-list admits `Review` only (RC-4; `TestRATE8F3`, `TestRATE8F4`); the candidate ledger refuses every state beyond GovernanceIntake/Recorded (RC-3; `TestRATE8F5`, `TestRATE8I6`).
- **Governance decisions created** — the intake records the handoff with disposition `Recorded` and no decision (`TestRATE8G8`, `TestRATE8I2`).
- **Lineage lost / evidence lost** — RL-1 enforced at dispatch, at production and at the ledger (`TestRATE8F2`); evidence floors enforced at production and replay (`TestRATE8F1`, `TestRATE8F6`).
- **Discovery without rationale** — `WS-E8-X1` floor at production and replay (`TestWSER8GuardExplanationRequired`, `TestRATE8F6`).
- **Replay fabrication** — full battery of digest/lineage/evidence/category refusals (`TestRATE8F6`, `TestWSER8GuardDigestStamping`).

## 5. Capability-map treatment (WS-E-5-D6 inputs)

The WS-E-5 capability-map observations were consumed without scope inflation: CP-1 (Retention & Replay Conformance Surveillance) and CP-2 (Escalation & Dead-Letter) remain served by the existing F-5/F-8 estate and are **not** re-implemented here; CP-3/CP-4 (Family & Contract / Suppression lifecycles) remain future workstream scope. Discovery adds only its commissioned observation surface. This treatment is recorded for the Authority's review determination.

*End of WS-E-8-D6.*
# WS-E-8-D7 — Discovery Catalogue

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §5 categories; §7 deliverable D7 -->
<!-- Architectural basis: WS-E8-D1 determinations of record; VerifyDiscovery scope disclosures -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`DiscoveryCatalogue`, `DiscoveryCategoryDetermination`) — the catalogue is the executable form of the commission §5 category list
- **Architectural basis:** commission §5 — the vocabulary is closed; additional categories may be proposed to the Authority but are never self-authorised

---

## 1. The catalogue of record

`DiscoveryCatalogue()` returns the six doctrine determinations of record, computed once from `family.AdoptedRegistry()` and carried verbatim in every audit and verification report:

| # | Category | Name | Status | Bases | Families | Determination basis |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | DC-1 | Relationship Discovery | Permitted | RelationshipEstablished, RelationshipChanged, RelationshipDecayed | F-4 | F-4 permits Candidate outcomes |
| 2 | DC-2 | Corroboration Discovery | Permitted | DerivedAssertionProduced | F-2 | F-2 permits Candidate outcomes |
| 3 | DC-3 | Anomaly Discovery | Permitted | ConfidenceShifted | F-4 | F-4 permits Candidate outcomes |
| 4 | DC-4 | Conflict Discovery | Permitted | DissonanceDetected, EvidenceContradicted | F-2, F-4 | both families permit Candidate outcomes |
| 5 | DC-5 | Trend Discovery | NotPermitted | KnowledgeAccessed, KnowledgeUtilised | F-1 | F-1 prohibits Candidate outcomes — observed and recorded, never self-candidated |
| 6 | DC-6 | Replay Discovery | NotPermitted | ReplayOutcomeAssigned, SignalReplayCompleted | F-8 | F-8 prohibits Candidate outcomes — observed and recorded, never self-candidated |

## 2. Closure and non-self-authorisation

- The vocabulary is closed: an unknown category refuses at production and at replay (`WS-E8-T1`; `TestWSER8GuardUnknownCategoryRefused`, `TestRATE8F6`).
- A NotPermitted category refuses at production and at replay regardless of trigger lawfulness, lineage completeness or digest correctness (`WS-E8-P1`; `TestRATE8I7`, `TestRATE8F6` DC-5 synthetic battery).
- The runtime registry cannot re-authorise or undershoot the catalogue; any drift is an architecture defect surfaced by every audit and verification run (`TestWSER8DriftRoutingReauthorisationRefused`, `TestWSER8DriftPermissionUndershootRefused`).

## 3. Evidence

- `TestWSER8DiscoveryModel` — catalogue order, names, statuses and family routings of record. **PASS**
- `TestRATE8I7ReplayDiscoveryCrossFamily` — DC-6 determination of record NotPermitted; production refusal. **PASS**
- `TestRATE8G6AuditReconstructsCandidate` — the audit report carries the full six-category catalogue. **PASS**
- `TestWSER8ReadinessGates` — Gate B basis names the permitted categories of record. **PASS**

*End of WS-E-8-D7.*
