# E8-R-D1 — Classification & Candidate Review (Sections A, B)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-8-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §3 Sections A/B, §4 checklists D1/D2 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-8 Discovery Behaviour · **Review areas:** Section A — Discovery Classification Model (WS-E-8-D1); Section B — Discovery Candidate Model (WS-E-8-D2)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/discovery.go` (`discoveryCategorySpecs`, `buildDiscoveryDeterminations`, `commissionedDiscoveryCategory`, `DiscoveryNomination`, `validateDiscoveryNomination`, `deriveDiscoveryDigest`) + additive `candidate.go` wiring; packs WS-E-8-D1, WS-E-8-D2; test battery 35/35 PASS (fresh run 2026-12-07)

---

## 1. Section A — Discovery Classification Model (WS-E-8-D1): checklist

- **DC-1 defined? — YES.** Relationship Discovery is determined Permitted over bases {RelationshipEstablished, RelationshipChanged, RelationshipDecayed} routed to F-4 — the family whose permitted space includes `Candidate`. Asserted by `TestWSER8DiscoveryModel` (PASS — catalogue order, names, statuses and family routings of record).
- **DC-2 defined? — YES.** Corroboration Discovery is Permitted over {DerivedAssertionProduced} routed to F-2. Same catalogue test; the F-2 route is exercised end-to-end by `TestRATE8G2CorroborationDiscoveryProducesCandidate` (PASS).
- **DC-3 defined? — YES.** Anomaly Discovery is Permitted over {ConfidenceShifted} routed to F-4 (`TestWSER8DiscoveryModel`, PASS; produced by `TestRATE8G3AnomalyDiscoveryProducesCandidate`, PASS).
- **DC-4 defined? — YES.** Conflict Discovery is Permitted over dual-family bases {DissonanceDetected → F-2, EvidenceContradicted → F-4} — the dual-family routing of record is explicitly asserted (`TestWSER8DiscoveryModel`; produced over both bases by `TestRATE8G4ConflictDiscoveryProducesCandidate`, PASS).
- **DC-5 dispositioned? — YES.** Trend Discovery is determined **NotPermitted**: its bases {KnowledgeAccessed, KnowledgeUtilised} route to F-1, which prohibits Candidate outcomes — one prohibited basis makes the whole category NotPermitted. The determination is computed from doctrine, not runtime configuration, and the category is observed and recorded, never self-candidated (WS-E8-P1).
- **DC-6 dispositioned? — YES.** Replay Discovery is determined **NotPermitted**: bases {ReplayOutcomeAssigned, SignalReplayCompleted} route to F-8, which prohibits Candidate outcomes. The cross-family refusal is exercised by `TestRATE8I7ReplayDiscoveryCrossFamily` (PASS — a DC-6 nomination over an F-4-served delivery refuses `WS-E8-P1`, nothing recorded) and the fabrication battery refuses DC-6 at replay (RAT-E8-F6, PASS).
- **Category vocabulary closed? — YES.** The vocabulary is closed over exactly DC-1..DC-6 (commission §5): an unknown category refuses at production with `WS-E8-T1` (`TestWSER8GuardUnknownCategoryRefused`, PASS — `DC-9` refused, zero candidates recorded) and at replay (`TestRATE8F6ReplayFabricatesDiscovery`, PASS). The closure is carried as a `VerifyDiscovery` scope disclosure (subject `Category Closure`, rule `WS-E8-T1`) — disclosed, not decorative.
- **Determinations doctrine-derived? — YES.** `buildDiscoveryDeterminations` computes once from `family.AdoptedRegistry()` — never from a runtime registry. Runtime drift cannot re-authorise, re-route or undershoot doctrine: registry re-homing F-4→F-2 refuses with `WS-E8-T1` plus a verification architecture defect on subject `DC-1` (`TestWSER8DriftRoutingReauthorisationRefused`, PASS), and a candidacy-prohibiting F-4 registry refuses registration with `WS-E8-P1` architecture defects (`TestWSER8DriftPermissionUndershootRefused`, PASS). The registry amendment remains the Authority's act alone (AC-E4-9 posture).

Required evidence: `TestWSER8DiscoveryModel` (PASS), `TestRATE8I7ReplayDiscoveryCrossFamily` (PASS), `TestWSER8DriftRoutingReauthorisationRefused` (PASS), `TestWSER8DriftPermissionUndershootRefused` (PASS). All present, all executable.

## 2. Section B — Discovery Candidate Model (WS-E-8-D2): checklist

- **Discovery evidence present? — YES.** `DiscoveryNomination.Evidence` is mandatory with at least one lawful item (`WS-E8-E1`): an evidence-free nomination refuses at production with nothing recorded (`TestRATE8F1DiscoveryWithoutEvidence`, PASS — zero candidates) and an evidence item citing no external source — including the producing handler's own delivery identity — refuses (`TestWSER8GuardNoSelfAuthorisingSource`, PASS). No evidence source is self-authorising (commission §6).
- **Discovery explanation present? — YES.** The human-readable rationale ("Why was this discovered?") is a mandatory non-empty field (`WS-E8-X1`): a whitespace-only explanation refuses at production before any candidacy is recorded (`TestWSER8GuardExplanationRequired`, PASS — zero candidates). Evidence polarity remains recorded, never resolved — conflicting indicators are carried verbatim (Section D; `TestRATE8D2ConflictingIndicators`, PASS).
- **Discovery digest present? — YES.** The replay identity is runtime-stamped: `deriveDiscoveryDigest` derives a sha256 digest over category, basis, explanation and every evidence item (the `Digest` field excluded from its own derivation), any handler-supplied value is replaced at production, and the digest never influences the candidate identity (RC-1). `TestWSER8GuardDigestStamping` (PASS) asserts the forged digest is replaced, identical proposals produce identical candidates, and the stamped nomination replays.
- **Discovery lineage present? — YES.** The recorded candidate embeds the RL-1 durable witness from the transient triggering signal: a lineage-free record refuses at the ledger (`TestRATE8F2CandidateWithoutLineage`, PASS — `RL-1` ET-1) and the dispatch trace carries the full lineage (`TestRATE8I1StimulusSignalHandlerCandidate`, PASS).
- **Discovery attribution present? — YES.** HR-5 attribution is preserved on carriage and governance metadata injected through the attribution/metadata path refuses at production (RC-4; `TestRATE8F5GovernanceMetadataInjected`, PASS).
- **Single-nomination discipline enforced? — YES.** At most one commissioned nomination per proposal — Discovery+ReEvaluation and Discovery+Maturity both refuse `WS-E5-M1` (`TestWSER8GuardSingleNominationPerProposal`, PASS); the re-evaluation, maturity and discovery postures remain distinct behavioural branches, never a combined claim.
- **Already-discovered collapse lawful? — YES.** A discovery nomination whose category of record already carries a recorded candidate over the same canonical subject set collapses onto it, recorded as a `CandidateSuppressed` dispatch-ledger disposition (Operational, RET-3 Historical) citing the existing candidacy — never a silent drop (`TestRATE8D5AlreadyDiscovered`, PASS; duplicate-trigger variant `TestRATE8D4DuplicateTrigger`, PASS).

Required evidence: `TestRATE8G1RelationshipDiscoveryProducesCandidate` (PASS), `TestRATE8G2CorroborationDiscoveryProducesCandidate` (PASS), `TestRATE8G3AnomalyDiscoveryProducesCandidate` (PASS), `TestRATE8G4ConflictDiscoveryProducesCandidate` (PASS), `TestWSER8GuardSingleNominationPerProposal` (PASS), `TestRATE8D5AlreadyDiscovered` (PASS). All present, all executable.

## 3. Findings

| # | Finding | Class |
|---|---|---|
| — | No defect of any commissioned class identified in Sections A or B | — |

**No DISCOVERY, REPLAY, AUDIT, GOVERNANCE, CONFORMANCE or DOCUMENTATION DEFECT identified in Sections A, B.** Every checklist item is evidenced by the named tests, all PASS.

*End of E8-R-D1.*
